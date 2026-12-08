#!/usr/bin/env python3.12
"""Run security-score from appsec-tools against the targets of suite.toml and check the results.

Each target is scanned at the commit score.toml pins for it, so a change in a result comes from
the tool, not from the target. A target passes when security-score gives it an overall number,
as the CLI prints it; an incomplete verdict or a Not assessed area does not fail it. An area may
be Not applicable only where score.toml says so for the target. Optional expectations
in score.toml (score ranges, rules that must be found) add to that. Over all targets, the
intentionally vulnerable apps must score lower than the reference apps (median).

Runs stay under .work/score/runs; --publish takes the latest one to results/score and commits
it, and the next run shows its changes against that.
"""

import argparse
import datetime as dt
import fnmatch
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import time
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORK = ROOT / ".work" / "score"
RESULTS = ROOT / "results" / "score"
CONFIG = ROOT / "score.toml"
AREAS = {"architecture": "Arch", "identity": "Ident", "data": "Data",
         "dependencies": "Deps", "deployment": "Deploy", "ai": "AI"}
SCAN_TIMEOUT = 900
SHA = re.compile(r"^[0-9a-f]{40}$")

COLOR = not os.environ.get("NO_COLOR") and (sys.stdout.isatty() or bool(os.environ.get("FORCE_COLOR")))
RED, GREEN, YELLOW, CYAN, DIM, BOLD = "31", "32", "33", "36", "2", "1"


def paint(text: str, *codes: str) -> str:
    return f"\x1b[{';'.join(codes)}m{text}\x1b[0m" if COLOR and codes else text


# The tool's rating labels; a score is colored by the rating it carries.
RATING_COLORS = {"Very good": GREEN, "Good": GREEN, "OK": YELLOW, "Needs improvement": YELLOW,
                 "Bad": RED, "Very bad": RED}
SCOPE_REASONS = {"excluded or unsupported", "test or example"}


def rated(text: str, rating: str | None, width: int = 0) -> str:
    """Text right-aligned to width, in the color of the rating; dim without one."""
    padded = text.rjust(width)
    return paint(padded, RATING_COLORS[rating]) if rating in RATING_COLORS else paint(padded, DIM)


def rule(title: str) -> None:
    print(f"\n{paint('━━', CYAN)} {paint(title, BOLD)} {paint('━' * max(94 - len(title), 3), CYAN)}",
          flush=True)


def fail(message: str):
    """Stop on a usage or configuration error: status 2, unlike missed expectations (1)."""
    print(message, file=sys.stderr)
    sys.exit(2)


def git(*args: str, cwd: Path = ROOT) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()


# --- configuration -----------------------------------------------------------

def load() -> tuple[dict, dict]:
    """The targets of suite.toml and score.toml; every target needs a pinned commit."""
    with open(ROOT / "suite.toml", "rb") as fh:
        targets = tomllib.load(fh)["targets"]
    with open(CONFIG, "rb") as fh:
        config = tomllib.load(fh)
    unknown = sorted(set(config.get("targets", {})) - set(targets))
    if unknown:
        fail(f"score.toml: not in suite.toml: {', '.join(unknown)}")
    return targets, config


def select(targets: dict, patterns: list[str]) -> list[str]:
    if not patterns:
        return list(targets)
    unmatched = [p for p in patterns if not fnmatch.filter(targets, p)]
    if unmatched:
        fail(f"no target matches {', '.join(unmatched)}")
    return [n for n in targets if any(fnmatch.fnmatchcase(n, p) for p in patterns)]


def pin(names: list[str], targets: dict) -> int:
    """Write the latest commit of each target's default branch into score.toml."""
    text = CONFIG.read_text()
    for name in names:
        head = git("ls-remote", targets[name]["repo"], "HEAD").split()[0]
        header = f"[targets.{name}]"
        if header in text:
            start = text.index(header)
            end = text.find("\n[", start + len(header))
            end = len(text) if end < 0 else end
            section = re.sub(r'(?m)^commit = "[0-9a-f]*"$', f'commit = "{head}"', text[start:end])
            if 'commit = "' not in section:
                section = section.replace(header, f'{header}\ncommit = "{head}"', 1)
            text = text[:start] + section + text[end:]
        else:
            text = text.rstrip("\n") + f'\n\n{header}\ncommit = "{head}"\n'
        print(f"  {name:<28} {head[:12]}", flush=True)
    CONFIG.write_text(text)
    return 0


# --- scanning ----------------------------------------------------------------

def tool_source(value: str | Path) -> str:
    """A repository URL as it is; a local checkout as an absolute path."""
    value = str(value)
    return value if "://" in value else str(Path(value).expanduser().resolve())


def prepare_tool(checkout: str, branch: str) -> tuple[Path, str]:
    """A clone of the committed state of the appsec-tools branch, never its working tree."""
    clone = WORK / "tools" / branch
    if not (clone / ".git").exists():
        clone.parent.mkdir(parents=True, exist_ok=True)
        git("clone", "--quiet", "--no-checkout", checkout, str(clone))
    git("remote", "set-url", "origin", checkout, cwd=clone)
    git("fetch", "--quiet", "--prune", "origin", cwd=clone)
    git("checkout", "--quiet", "--force", "-B", branch, f"origin/{branch}", cwd=clone)
    git("clean", "-ffdxq", cwd=clone)
    script = clone / "security-score" / "scripts" / "score.py"
    version = subprocess.run([sys.executable, "-B", str(script), "--version"], text=True,
                             check=True, stdout=subprocess.PIPE).stdout.strip()
    return script, version


def fetch_source(name: str, repo: str, commit: str) -> Path:
    """The target at its pinned commit, shallow; fetched again only when the pin changes."""
    src = WORK / "src" / name
    if (src / ".git").exists() and git("rev-parse", "HEAD", cwd=src) == commit:
        return src
    shutil.rmtree(src, ignore_errors=True)
    src.mkdir(parents=True)
    git("init", "--quiet", cwd=src)
    git("fetch", "--quiet", "--depth", "1", repo, commit, cwd=src)
    git("checkout", "--quiet", "FETCH_HEAD", cwd=src)
    return src


def scan(script: Path, src: Path, out: Path) -> tuple[dict | None, int, str]:
    """security-score --json on the source: its result, exit status and error text."""
    try:
        done = subprocess.run([sys.executable, "-B", str(script), str(src), "--json"], text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=SCAN_TIMEOUT)
    except subprocess.TimeoutExpired:
        return None, -1, f"no result after {SCAN_TIMEOUT}s"
    out.write_text(done.stdout)
    try:
        return json.loads(done.stdout), done.returncode, ""
    except json.JSONDecodeError:
        tail = (done.stderr.strip().splitlines() or ["no output"])[-1]
        return None, done.returncode, f"exit {done.returncode}: {tail}"


def overall_score(result: dict) -> int | None:
    """The number security-score prints: the lowest area score, none when overall is Not assessed."""
    values = [s["score"] for s in result.get("subscores", []) if s.get("score") is not None]
    rated = result.get("overall", {}).get("rating") not in (None, "Not assessed")
    return min(values) if values and rated else None


def digest(result: dict, name: str, target: dict, commit: str, version: str) -> dict:
    """What results/score keeps of a result: scores and finding locations, no local paths."""
    return {
        "target": name,
        "repo": target["repo"],
        "commit": commit,
        "tool": version,
        "verdict": result.get("verdict"),
        "overall": {"score": overall_score(result),
                    "rating": result.get("overall", {}).get("rating"),
                    "partial": bool(result.get("overall", {}).get("partial")),
                    "reason": result.get("overall", {}).get("reason")},
        "files_checked": result.get("coverage", {}).get("files_checked"),
        "unread": sum(1 for row in result.get("exclusions", [])
                      if row.get("reason") not in SCOPE_REASONS),
        "areas": {s["id"]: {"score": s.get("score"), "rating": s.get("rating"),
                            "applicable": s.get("applicable"), "reason": s.get("reason"),
                            "weaknesses": [{"severity": w.get("severity"), "title": w.get("title"),
                                            "review": bool(w.get("review"))}
                                           for w in s.get("breakdown", [])]}
                  for s in result.get("subscores", [])},
        "source_errors": len(result.get("source_errors", [])),
        "findings": sorted(({"rule": f.get("rule"), "severity": f.get("severity"),
                             "file": f.get("file"), "line": f.get("line")}
                            for f in result.get("findings", [])),
                           key=lambda f: (f["rule"] or "", f["file"] or "", f["line"] or 0)),
    }


# --- checks ------------------------------------------------------------------

def in_range(value, bounds: dict) -> bool:
    return value is not None and bounds.get("min", 0) <= value <= bounds.get("max", 100)


def check(d: dict, expect: dict) -> list[str]:
    """Why the result is no real score or misses an expectation; empty when it passes."""
    problems = []
    if d["overall"]["score"] is None:
        problems.append("overall Not assessed")
    allowed = set(expect.get("not_applicable", []))
    unexpected = []
    for area, s in d["areas"].items():
        label = AREAS.get(area, area)
        if s["score"] is not None:
            if area in allowed:
                problems.append(f"{label} expected Not applicable, got {s['score']}")
        elif s["applicable"] is False:
            if area not in allowed:
                unexpected.append(label)
    if unexpected:
        problems.append(f"Not applicable: {', '.join(unexpected)}")
    if "overall" in expect and d["overall"]["score"] is not None \
            and not in_range(d["overall"]["score"], expect["overall"]):
        problems.append(f"overall {d['overall']['score']} outside {expect['overall']}")
    for area, bounds in expect.get("areas", {}).items():
        score = d["areas"].get(area, {}).get("score")
        if score is not None and not in_range(score, bounds):
            problems.append(f"{AREAS.get(area, area)} {score} outside {bounds}")
    found = {f["rule"] for f in d["findings"]}
    missing = [r for r in expect.get("rules", []) if r not in found]
    if missing:
        problems.append(f"rules not found: {', '.join(missing)}")
    return problems


def separation(rows: list[dict], targets: dict) -> tuple[bool | None, str]:
    """Intentionally vulnerable apps must score lower than reference apps, by median."""
    vuln = [r["d"]["overall"]["score"] for r in rows if r["d"] and r["d"]["overall"]["score"] is not None
            and targets[r["name"]].get("vulnerable", True)]
    ref = [r["d"]["overall"]["score"] for r in rows if r["d"] and r["d"]["overall"]["score"] is not None
           and not targets[r["name"]].get("vulnerable", True)]
    if not vuln or not ref:
        return None, "not checked: needs scored vulnerable and reference apps"
    mv, mr = statistics.median(vuln), statistics.median(ref)
    above = sum(v >= mr for v in vuln)
    text = (f"median vulnerable {mv:g} ({len(vuln)} apps) · reference {mr:g} ({len(ref)} apps) · "
            f"{above} of {len(vuln)} vulnerable at or above the reference median")
    return mv < mr, text


def changes(d: dict, name: str) -> str:
    """Score and finding changes against the published result."""
    old_file = RESULTS / f"{name}.json"
    if not old_file.is_file():
        return "new"
    old = json.loads(old_file.read_text())
    parts = []
    a, b = old["overall"]["score"], d["overall"]["score"]
    if a != b:
        parts.append(f"{a if a is not None else '–'}→{b if b is not None else '–'}")
    for area, s in d["areas"].items():
        before = old["areas"].get(area, {}).get("score")
        if before != s["score"]:
            parts.append(f"{AREAS.get(area, area)} {before if before is not None else '–'}"
                         f"→{s['score'] if s['score'] is not None else '–'}")
    rules_old = {f["rule"] for f in old["findings"]}
    rules_new = {f["rule"] for f in d["findings"]}
    parts += [f"+{r}" for r in sorted(rules_new - rules_old)]
    parts += [f"-{r}" for r in sorted(rules_old - rules_new)]
    return ", ".join(parts) or "same"


def shown_change(change: str) -> str:
    """The Change column holds only real differences: nothing for new or same."""
    return "" if change in ("new", "same") else change


def change_summary(rows: list[dict]) -> str:
    """How the run compares with the published results, in one line."""
    compared = [r for r in rows if r["changes"] and r["changes"] != "new"]
    if not compared:
        return "No published results to compare with yet"
    changed = sum(r["changes"] != "same" for r in compared)
    new = sum(r["changes"] == "new" for r in rows)
    text = f"{changed} of {len(compared)} targets changed since the published results"
    return text + (f", {new} not published yet" if new else "")


def cell(value) -> str:
    return "–" if value is None else str(value)


SEVERITIES = ("critical", "high", "medium", "low")


def weakness_summary(weaknesses: list[dict]) -> tuple[str, str]:
    """Count per severity, unconfirmed review hints apart, and an example when one is high or worse.

    e.g. ("2 high unconfirmed · 1 medium", "SQL execution receives a constructed expression").
    """
    counts = []
    for severity in SEVERITIES:
        for review in (False, True):
            n = sum(1 for w in weaknesses if w["severity"] == severity and w["review"] == review)
            if n:
                counts.append(f"{n} {severity}" + (" unconfirmed" if review else ""))
    serious = [w for w in weaknesses if w["severity"] in SEVERITIES[:2]]
    # The most severe one, a confirmed one before a review hint.
    example = min(serious, key=lambda w: (SEVERITIES.index(w["severity"]), w["review"]),
                  default={}).get("title") or ""
    return " · ".join(counts), example


def area_cell(s: dict | None, width: int = 7) -> str:
    """An area's score in its rating color; n/a where it does not apply."""
    if s and s.get("applicable") is False and s.get("score") is None:
        return paint("n/a".rjust(width), DIM)
    return rated(cell(s and s.get("score")), s and s.get("rating"), width)


def headline(d: dict) -> str:
    """The overall score as the CLI shows it, e.g. 12/100 (Very bad), in its rating color."""
    o = d["overall"]
    if o["score"] is None:
        return paint("Not assessed".ljust(27), DIM)
    return rated(f"{o['score']:>3}/100 ({o['rating']})".ljust(27), o["rating"])


def status(d: dict, width: int) -> str:
    """Deciding area, its findings by severity with an example when one is high or worse,
    then how sure the number is, within width characters.

    The text is cut only where the terminal has no room; it is never colored by rating.
    """
    o = d["overall"]
    if o["score"] is None:
        return ""
    # The lowest rated area decides, the first one on a tie, as security-score picks it.
    rated_areas = [(a, s) for a, s in d["areas"].items() if s.get("score") is not None]
    area, s = min(rated_areas, key=lambda p: p[1]["score"])
    counts, example = weakness_summary(s.get("weaknesses", []))
    finding = (f"{counts}  e.g. {example}" if example else counts) \
        or (s.get("reason") or "").split(" (")[0].rstrip(".")
    area = AREAS.get(area, "")
    notes = []
    if o.get("partial"):
        notes.append("indicative")
    if d.get("unread"):
        notes.append(f"{d['unread']} unread")
    tail = f"  {' · '.join(notes)}" if notes else ""
    room = max(width - 7 - len(tail), 20)
    if len(finding) > room:
        finding = finding[:room - 1] + "…"
    return f"{paint(area.ljust(6), DIM)} {finding}{paint(tail, DIM)}"


def terminal_width() -> int:
    """Columns of the terminal; a wide default when the output goes to a file or log."""
    return shutil.get_terminal_size((160, 24)).columns


# --- publish -----------------------------------------------------------------

def publish(names: list[str]) -> int:
    """The latest run's results for the selected targets to results/score, in one commit."""
    runs = sorted((WORK / "runs").glob("*/summary.json"))
    if not runs:
        fail("no run to publish under .work/score/runs")
    run = runs[-1].parent
    summary = json.loads(runs[-1].read_text())
    RESULTS.mkdir(parents=True, exist_ok=True)
    written = []
    for name in names:
        digest_file = run / f"{name}.digest.json"
        if digest_file.is_file():
            shutil.copyfile(digest_file, RESULTS / f"{name}.json")
            written.append(RESULTS / f"{name}.json")
    if not written:
        fail(f"the run {run.name} has none of the selected targets")
    git("add", "--", *map(str, written), cwd=ROOT)
    if not git("diff", "--cached", "--name-only", "--", *map(str, written), cwd=ROOT):
        print("results/score already has these results.")
        return 0
    message = (f"security-score {summary['tool']}: {summary['passed']} of {summary['scanned']} "
               f"targets with a real score")
    git("commit", "--quiet", "-m", message, "--", *map(str, written), cwd=ROOT)
    print(f"Committed {len(written)} results: {message}")
    return 0


# --- main --------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("targets", nargs="*", metavar="TARGET",
                        help="targets or patterns from suite.toml; all when none")
    parser.add_argument("--tools", default="main", metavar="BRANCH",
                        help="appsec-tools branch whose committed state runs (default main)")
    parser.add_argument("--tools-checkout", type=Path, metavar="PATH",
                        help="local appsec-tools checkout or repository URL instead of the one in "
                             "score.toml, e.g. for commits not pushed yet")
    parser.add_argument("--pin", action="store_true",
                        help="pin the latest commit of each selected target in score.toml; scans nothing")
    parser.add_argument("--publish", action="store_true",
                        help="commit the latest run's results to results/score; scans nothing")
    parser.add_argument("--kind", choices=("vuln", "ref"),
                        help="only intentionally vulnerable (vuln) or reference (ref) apps")
    opts = parser.parse_args()
    targets, config = load()
    names = select(targets, opts.targets)
    if opts.kind:
        names = [n for n in names if targets[n].get("vulnerable", True) == (opts.kind == "vuln")]
    if opts.pin:
        return pin(names, targets)
    if opts.publish:
        return publish(names)
    expectations = config.get("targets", {})
    unpinned = [n for n in names if not SHA.match(expectations.get(n, {}).get("commit", ""))]
    if unpinned:
        fail(f"score.toml: no pinned commit for {', '.join(unpinned)}; run ./score-suite.py --pin "
             + " ".join(unpinned))

    checkout = tool_source(opts.tools_checkout or config["tool"]["checkout"])
    rule("Security score")
    script, version = prepare_tool(checkout, opts.tools)
    print(f"  {paint('Tool'.ljust(10), DIM)} {version} · {opts.tools} of {checkout}")
    print(f"  {paint('Targets'.ljust(10), DIM)} {len(names)}, each at its commit in score.toml")
    run = WORK / "runs" / dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M%S")
    run.mkdir(parents=True)
    print(f"  {paint('Results'.ljust(10), DIM)} {run.relative_to(ROOT)}/\n", flush=True)

    rows = []
    for name in names:
        expect = expectations[name]
        started = time.monotonic()
        try:
            src = fetch_source(name, targets[name]["repo"], expect["commit"])
            result, code, error = scan(script, src, run / f"{name}.json")
        except subprocess.CalledProcessError as exc:
            result, code, error = None, None, f"fetch failed: {(exc.stderr or '').strip()[-200:]}"
        seconds = time.monotonic() - started
        d = digest(result, name, targets[name], expect["commit"], version) if result else None
        if d:
            (run / f"{name}.digest.json").write_text(json.dumps(d, indent=1) + "\n")
        problems = check(d, expect) if d else [error]
        rows.append({"name": name, "d": d, "problems": problems,
                     "changes": changes(d, name) if d else "", "seconds": seconds})
        mark = paint("✓", GREEN) if not problems else paint("✗", RED)
        head = headline(d) if d else paint("no result".ljust(27), DIM)
        kind = "vuln" if targets[name].get("vulnerable", True) else "ref"
        prefix = f"  {mark} {name:<26} {kind:<5}{head} {paint(f'{seconds:>3.0f}s', DIM)}  "
        room = terminal_width() - (4 + 26 + 1 + 5 + 27 + 1 + 4 + 2)
        print(prefix + (status(d, room) if d else paint(problems[0], RED)), flush=True)

    rule("Targets")
    # Without published results there is nothing to compare: no Change column at all.
    compare = any(r["changes"] and r["changes"] != "new" for r in rows)
    header = f"  {'':2}{'Target':<28}{'Kind':<5}{'Score':>6}" + "".join(f"{a:>7}" for a in AREAS.values())
    print(paint(header + ("   Change" if compare else ""), DIM))
    for r in rows:
        d = r["d"]
        kind = "vuln" if targets[r["name"]].get("vulnerable", True) else "ref"
        mark = paint("✓", GREEN) if not r["problems"] else paint("✗", RED)
        if d:
            areas = "".join(area_cell(d["areas"].get(a)) for a in AREAS)
            total = rated(cell(d["overall"]["score"]), d["overall"]["rating"], 6)
            change = f"   {shown_change(r['changes'])}" if compare else ""
            print(f"  {mark} {r['name']:<28}{kind:<5}{total}{areas}{change}".rstrip())
        else:
            print(f"  {mark} {r['name']:<28}{kind:<5}{'–':>6}")
    failed = [r for r in rows if r["problems"]]
    if failed:
        rule("No real score or missed expectation")
        for r in failed:
            print(f"  {r['name']:<28}{' · '.join(r['problems'])}")
    ok, text = separation(rows, targets)
    rule("Vulnerable against reference apps")
    print(f"  {paint('–', DIM) if ok is None else paint('✓', GREEN) if ok else paint('✗', RED)} {text}")

    passed = len(rows) - len(failed)
    summary = {"tool": version, "branch": opts.tools, "scanned": len(rows), "passed": passed,
               "separation": {"ok": ok, "text": text},
               "targets": {r["name"]: {"problems": r["problems"], "changes": r["changes"]} for r in rows}}
    (run / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    rule("Summary")
    print(f"  {passed} of {len(rows)} targets with a real score and their expectations met")
    print(f"  {change_summary(rows)}")
    print(f"  Publish: ./score-suite.py --publish" + (f" {' '.join(opts.targets)}" if opts.targets else ""))
    return 0 if not failed and ok is not False else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:  # a crash must not look like missed expectations (status 1)
        import traceback
        traceback.print_exc()
        sys.exit(2)
