#!/usr/bin/env python3.12
"""Run full appsec-analyzer assessments of predefined targets and commit the reports.

  ./run-suite.py --list
  ./run-suite.py                              # [defaults] targets and depths
  ./run-suite.py juice-shop dvwa --depth quick
  ./run-suite.py '*goat' --depth all --analyzer main
  ./run-suite.py --dry-run '*'                # preflight only, no model calls
  ./run-suite.py --resume juice-shop --depth thorough
  ./run-suite.py --container juice-shop       # analyzer in its own container image
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import fnmatch
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import textwrap

if sys.version_info < (3, 12):
    sys.exit(f"run-suite.py needs Python 3.12; python {sys.version.split()[0]} started it.\n"
             "Start it as ./run-suite.py, which uses python3.12, or with python3.12 run-suite.py.")

import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORK = ROOT / ".work"
RESULTS = ROOT / "results"
DEPTHS = ("quick", "standard", "thorough")
# Published next to the slugged deliverables, renamed with the slug: the console
# output and the list of optional checks that failed. Other private working
# files stay in .work.
EXTRA_FILES = {"console.log": "console-{slug}.log", ".run-issues.json": "run-issues-{slug}.json"}
SUMMARY_LABELS = ("Verdict", "Findings", "Risks", "Mitigations", "Verification",
                  "Abuse cases", "Cost")
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
SUMMARY_ROW = re.compile(r"\s+(\S.*?)\s{2,}(\S.*)$")
SEVERITY = re.compile(r"(Critical|High|Medium|Low) (\d+)")
USD = re.compile(r"USD\s*([0-9]+(?:\.[0-9]+)?)")
# meta.git in appsec-assessment.yaml: the commit the analyzer cloned and its branch.
GIT_META = re.compile(r"^  git:\n    commit_sha: ([0-9a-f]{7,40})\n(?:    branch: (\S+))?", re.M)
# Model credentials the container receives when they are set; a Claude login on
# this machine does not carry into it.
CREDENTIALS = ("ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN")

# --- console output ----------------------------------------------------------

TTY = sys.stdout.isatty()
COLOR = not os.environ.get("NO_COLOR") and (TTY or bool(os.environ.get("FORCE_COLOR")))
BOLD, DIM, RED, GREEN, YELLOW, CYAN = "1", "90", "31", "32", "33", "36"
SEVERITY_COLOR = {"Critical": RED, "High": YELLOW}
LABEL_WIDTH = 10


def paint(text: str, *codes: str) -> str:
    codes = tuple(c for c in codes if c)
    if not COLOR or not codes:
        return text
    return f"\x1b[{';'.join(codes)}m{text}\x1b[0m"


def say(text: str = "") -> None:
    print(text, flush=True)


def width() -> int:
    return min(shutil.get_terminal_size((100, 24)).columns, 100)


def rule(title: str) -> None:
    bar = "━" * max(width() - len(title) - 4, 3)
    say()
    say(f"{paint('━━', CYAN)} {paint(title, BOLD)} {paint(bar, CYAN)}")


def field(label: str, value: str) -> None:
    say(f"  {paint(label.ljust(LABEL_WIDTH), DIM)} {value}")


def wrapped(text: str) -> str:
    indent = " " * (LABEL_WIDTH + 3)
    return textwrap.fill(text, width() - 2, subsequent_indent=indent, initial_indent=indent,
                         break_on_hyphens=False, break_long_words=False)[len(indent):]


class Steps:
    """Numbered steps of one scan: '▸' while running, then '✓' or '✗'."""

    def __init__(self, titles: tuple[str, ...]) -> None:
        self.titles = titles
        self.index = 0
        self.pending = False

    def _line(self, mark: str, detail: str) -> str:
        number = paint(f"{self.index}/{len(self.titles)}", DIM)
        title = self.titles[self.index - 1].ljust(max(map(len, self.titles)))
        return f"  {mark} {number}  {paint(title, BOLD)}  {detail}".rstrip()

    def begin(self, detail: str = "", output_follows: bool = False) -> None:
        """Start the next step; a short step's line is replaced when it ends."""
        self.index += 1
        line = self._line(paint("▸", CYAN, BOLD), detail)
        if output_follows:
            say(line)
        elif TTY:
            print(line, end="", flush=True)
            self.pending = True

    def end(self, ok: bool, detail: str = "") -> None:
        mark = paint("✓", GREEN, BOLD) if ok else paint("✗", RED, BOLD)
        prefix = "\r\x1b[K" if self.pending else ""
        self.pending = False
        say(prefix + self._line(mark, detail))


def visible(text: str) -> int:
    return len(ANSI.sub("", text))


def pad(text: str, size: int) -> str:
    return text + " " * (size - visible(text))


def table(headers: tuple[str, ...], rows: list[tuple[str, ...]]) -> None:
    sizes = [max(visible(cell) for cell in column) for column in zip(headers, *rows)]
    say("  " + "  ".join(paint(pad(h, s), DIM) for h, s in zip(headers, sizes)).rstrip())
    for row in rows:
        say("  " + "  ".join(pad(c, s) for c, s in zip(row, sizes)).rstrip())


def shown(text: Path | str) -> str:
    """Paths below this repository, shown relative to it."""
    return str(text).replace(f"{ROOT}/", "")


def duration(seconds: int) -> str:
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f"{hours}h {minutes:02d}m"
    if minutes:
        return f"{minutes}m {secs:02d}s"
    return f"{secs}s"


def findings_text(raw: str, compact: bool = False) -> str:
    """'118 · Critical 4 · High 51' from the analyzer summary, coloured by severity."""
    if not raw:
        return ""
    total = raw.split(" ", 1)[0]
    counts = SEVERITY.findall(raw)
    if compact:
        parts = [paint(f"{name[0]}{n}", SEVERITY_COLOR.get(name, "")) for name, n in counts]
        return " ".join([total, *parts])
    parts = [paint(f"{name} {n}", SEVERITY_COLOR.get(name, "")) for name, n in counts]
    return f"{total} findings" + (f" ({' · '.join(parts)})" if parts else "")


@dataclasses.dataclass
class Outcome:
    name: str
    depth: str
    status: str  # committed, dry run, failed, skipped
    detail: str = ""
    findings: str = ""
    cost: str = ""
    seconds: int | None = None
    notes: list[tuple[str, str]] = dataclasses.field(default_factory=list)

    @property
    def ok(self) -> bool:
        return self.status in ("committed", "dry run")

    def status_text(self) -> str:
        colour = {"committed": GREEN, "dry run": YELLOW}.get(self.status, RED)
        mark = "✓" if self.ok else "✗"
        return paint(f"{mark} {self.status} {self.detail}".rstrip(), colour)

    def line(self) -> str:
        parts = [paint(self.status_text(), BOLD), findings_text(self.findings), self.cost,
                 duration(self.seconds) if self.seconds is not None else ""]
        return paint(" · ", DIM).join(p for p in parts if p)


# --- suite -------------------------------------------------------------------

def git(*args: str, cwd: Path = ROOT) -> str:
    done = subprocess.run(["git", *args], cwd=cwd, check=True, text=True,
                          stdout=subprocess.PIPE)
    return done.stdout.strip()


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def load_suite() -> dict:
    with open(ROOT / "suite.toml", "rb") as fh:
        suite = tomllib.load(fh)
    unknown = [t for t in suite["defaults"]["targets"] if t not in suite["targets"]]
    if unknown:
        sys.exit(f"suite.toml: unknown default targets: {', '.join(unknown)}")
    if not set(suite["defaults"]["depths"]) <= set(DEPTHS):
        sys.exit(f"suite.toml: default depths must be among {', '.join(DEPTHS)}")
    return suite


def select_targets(suite: dict, patterns: list[str]) -> list[str]:
    names = list(suite["targets"])
    if not patterns:
        return list(suite["defaults"]["targets"])
    unmatched = [p for p in patterns if not fnmatch.filter(names, p)]
    if unmatched:
        sys.exit(f"no target matches {', '.join(unmatched)}; see --list")
    return [n for n in names if any(fnmatch.fnmatchcase(n, p) for p in patterns)]


def select_depths(suite: dict, chosen: list[str] | None) -> list[str]:
    if not chosen:
        return list(suite["defaults"]["depths"])
    if "all" in chosen:
        return list(DEPTHS)
    return [d for d in DEPTHS if d in chosen]


def budget(suite: dict, name: str, depth: str) -> float:
    return suite["targets"][name].get("budget", {}).get(depth, suite["budget"][depth])


def isolate_work_dir() -> None:
    """Make .work a Git repository of its own.

    The analyzer adds a .gitignore rule for its output directory to the
    repository that contains it and does not see that /.work/ already covers
    it. With .work as that repository the rules land in .work/.gitignore
    instead of piling up in this repository's .gitignore.
    """
    if not (WORK / ".git").exists():
        WORK.mkdir(exist_ok=True)
        git("init", "--quiet", str(WORK))


def prepare_analyzer(cfg: dict, branch: str) -> Path:
    """Clone the local checkout once, then move to the tip of its branch."""
    clone = WORK / "analyzer" / branch
    checkout = str(Path(cfg["checkout"]).expanduser())
    if not (clone / ".git").exists():
        clone.parent.mkdir(parents=True, exist_ok=True)
        git("clone", "--quiet", "--no-checkout", checkout, str(clone))
    git("remote", "set-url", "origin", checkout, cwd=clone)  # --checkout may name another one
    git("fetch", "--quiet", "--prune", "origin", cwd=clone)
    git("checkout", "--quiet", "--force", "-B", branch, f"origin/{branch}", cwd=clone)
    return clone


def build_image(clone: Path, commit: str) -> str:
    """Build the analyzer's own image from its Dockerfile in the clone."""
    tag = f"appsec-analyzer-suite:{commit[:12]}"
    say(paint(f"Building container image {tag} …", DIM))
    subprocess.run(["docker", "build", "--quiet", "--tag", tag, str(clone)],
                   check=True, stdout=subprocess.DEVNULL)
    return tag


def container_user() -> str:
    """The user that owns the mounted run directory, as in the analyzer's docs/container.md.

    Docker as a system service: your own user ID in group 0. Rootless Docker:
    root, which is then your own user.
    """
    info = subprocess.run(["docker", "info", "--format", "{{.SecurityOptions}}"],
                          check=True, text=True, stdout=subprocess.PIPE).stdout
    return "0:0" if "rootless" in info else f"{os.getuid()}:0"


def scanned_commit(model: Path) -> tuple[str, str]:
    """Commit and branch the analyzer cloned, from the report's meta.git."""
    if model.is_file():
        with model.open(encoding="utf-8", errors="replace") as fh:
            head = fh.read(64 * 1024)
        found = GIT_META.search(head)
        if found:
            return found.group(1), found.group(2) or ""
    return "", ""


def closing_summary(console: Path) -> list[str]:
    """Headline and key rows of the analyzer's closing summary in console.log."""
    if not console.is_file():
        return []
    lines = [ANSI.sub("", line).rstrip()
             for line in console.read_text(errors="replace").splitlines()]
    heads = [i for i, line in enumerate(lines) if "Security assessment of" in line]
    if not heads:
        return []
    summary = [lines[heads[-1]].lstrip("✓ ").strip()]
    for line in lines[heads[-1] + 1:]:
        row = SUMMARY_ROW.match(line)
        if row and row.group(1) == "Report":
            break
        if row and row.group(1) in SUMMARY_LABELS:
            summary.append(f"{row.group(1)}: {row.group(2)}")
    return summary


def summary_value(summary: list[str], label: str) -> str:
    return next((s.split(": ", 1)[1] for s in summary if s.startswith(f"{label}: ")), "")


def publish(outdir: Path, dest: Path, slug: str, deliverables: list[str]) -> list[str]:
    """Replace this slug's files in dest with the slugged copies of the run."""
    dest.mkdir(parents=True, exist_ok=True)
    for old in dest.glob(f"*-{slug}.*"):
        if old.is_file():
            old.unlink()
    copies = {name: name for name in deliverables if f"-{slug}." in name}
    copies.update({src: dst.format(slug=slug) for src, dst in EXTRA_FILES.items()})
    written = []
    for src_name, dst_name in copies.items():
        src = outdir / src_name
        if src.is_file() and not src.is_symlink():
            shutil.copyfile(src, dest / dst_name)
            written.append(dst_name)
    return written


class Suite:
    def __init__(self, suite: dict, branch: str, container: bool) -> None:
        self.suite = suite
        self.cfg = suite["analyzer"]
        self.branch = branch
        isolate_work_dir()
        self.clone = prepare_analyzer(self.cfg, branch)
        self.commit = git("rev-parse", "HEAD", cwd=self.clone)
        self.image = build_image(self.clone, self.commit) if container else None
        self.user = container_user() if container else None
        self.rerun = f"./run-suite.py{' --container' if container else ''} --analyzer {branch}"
        # FORCE_COLOR keeps the colours in console.log when stdout is no terminal.
        self.env = {**os.environ, "PYTHONPATH": str(self.clone), "FORCE_COLOR": "1"}
        self.version = self.analyzer("--version", capture=True).stdout.strip()

    def command(self, args: list[str] | tuple[str, ...], mount: Path | None = None) -> list[str]:
        """The analyzer command, run from the clone or in its container image."""
        if not self.image:
            return [self.cfg["python"], "-m", "appsec_analyzer", *args]
        # The rights from the analyzer's docs/container.md. The container sees only
        # the run directories of one scan, under the same path, so paths in args hold.
        run = ["docker", "run", "--rm", "--user", self.user, "--cap-drop", "ALL",
               "--security-opt", "no-new-privileges", "--env", "FORCE_COLOR=1",
               *(f"--env={name}" for name in CREDENTIALS if os.environ.get(name))]
        if mount:
            run += ["--volume", f"{mount}:{mount}"]
        return [*run, self.image, *args]

    def analyzer(self, *args: str, capture: bool = False,
                 mount: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(self.command(args, mount), cwd=self.clone, env=self.env, text=True,
                              stdout=subprocess.PIPE if capture else None)

    def run(self, name: str, depth: str, resume: bool, dry_run: bool) -> Outcome:
        target = self.suite["targets"][name]
        limit = budget(self.suite, name, depth)
        slug = f"{name}-{depth}"
        field("Target", f"{paint(name, BOLD, CYAN)}  {paint(target['repo'], DIM)}")
        field("Budget", f"USD {limit:g}")
        field("Slug", slug)
        say()
        steps = Steps(("Preflight",) if dry_run else
                      ("Assessment", "Check results", "Publish", "Commit"))

        runs = WORK / "runs" / self.branch / name / depth
        if resume:
            earlier = sorted(p for p in runs.glob("*") if p.is_dir())
            if not earlier:
                steps.begin()
                steps.end(False, "no earlier run to resume")
                return Outcome(name, depth, "skipped", "(no earlier run)")
            outdir = earlier[-1]
        else:
            outdir = runs / now().strftime("%Y%m%d-%H%M%S")
        # The analyzer clones the latest commit of the default branch itself.
        args = ["assess", "--repo", target["repo"], "--output", str(outdir),
                "--profile", self.cfg["profile"], "--assessment-depth", depth,
                "--budget", str(limit), "--non-interactive", "--console-log", "color",
                "--slug", slug, *self.cfg.get("args", []), *target.get("args", [])]
        if resume:
            args.append("--resume")
        command = paint(wrapped(shown("appsec-analyzer " + shlex.join(args))), DIM)

        if dry_run:
            steps.begin("appsec-analyzer preflight (no model calls)", output_follows=True)
            say(f"  {' ' * LABEL_WIDTH} {command}")
            say()
            check = self.analyzer("preflight", "--repo", target["repo"],
                                  "--profile", self.cfg["profile"],
                                  "--assessment-depth", depth, "--budget", str(limit))
            say()
            steps.end(check.returncode == 0, f"exit {check.returncode}")
            if check.returncode:
                return Outcome(name, depth, "failed", f"(preflight exit {check.returncode})")
            return Outcome(name, depth, "dry run")

        verb = "resuming" if resume else "running"
        steps.begin(f"{verb}, working files in {shown(outdir)}", output_follows=True)
        say(f"  {' ' * LABEL_WIDTH} {command}")
        say()
        runs.mkdir(parents=True, exist_ok=True)
        started = now()
        proc = subprocess.Popen(self.command(args, mount=runs), cwd=self.clone, env=self.env)
        try:
            code = proc.wait()
        except KeyboardInterrupt:
            proc.wait()  # the analyzer got the interrupt too and stops on its own
            raise
        finished = now()
        seconds = round((finished - started).total_seconds())
        say()
        steps.end(code == 0, f"exit {code} after {duration(seconds)}")
        failed = Outcome(name, depth, "failed", seconds=seconds,
                         notes=[("Files", shown(outdir)),
                                ("Continue", f"{self.rerun} --resume {name} --depth {depth}")])
        if code != 0:
            failed.detail = f"(exit {code})"
            return failed

        steps.begin()
        listing = self.analyzer("results", "--output", str(outdir), capture=True, mount=runs)
        try:
            results = json.loads(listing.stdout)
        except json.JSONDecodeError:
            results = {}
        status = results.get("assessment_status", "unknown")
        deliverables = list(results.get("deliverables", {}))
        slugged = [n for n in deliverables if f"-{slug}." in n]
        if status != "complete" or not slugged:
            reason = f"status {status}" if status != "complete" else f"no deliverables named *-{slug}.*"
            steps.end(False, reason)
            failed.detail = f"({reason})"
            return failed
        commit, branch = scanned_commit(outdir / f"appsec-assessment-{slug}.yaml")
        on = f" · {commit[:12]} ({branch or 'default branch'})" if commit else ""
        steps.end(True, f"complete · {len(slugged)} deliverables{on}")

        steps.begin()
        dest = RESULTS / name
        written = publish(outdir, dest, slug, deliverables)
        summary = closing_summary(outdir / "console.log")
        manifest = {
            "target": {"name": name, "repo": target["repo"], "branch": branch, "commit": commit},
            "depth": depth,
            "analyzer": {"branch": self.branch, "commit": self.commit,
                         "version": self.version, "image": self.image},
            "budget_usd": limit,
            "profile": self.cfg["profile"],
            "command": ["appsec-analyzer", *args],
            "started": started.isoformat(timespec="seconds"),
            "finished": finished.isoformat(timespec="seconds"),
            "duration_seconds": seconds,
            "run_id": results.get("run_id"),
            "summary": summary,
        }
        (dest / f"run-{slug}.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        rel = str(dest.relative_to(ROOT))
        steps.end(True, f"{rel}/ · {len(written) + 1} files *-{slug}.*")

        steps.begin()
        findings = summary_value(summary, "Findings")
        body = [*summary, "",
                f"Analyzer: {self.version} ({self.commit})",
                f"Target: {target['repo']} @ {commit or 'unknown commit'}",
                f"Depth: {depth}, budget USD {limit}, profile {self.cfg['profile']}"]
        files = f":(glob){rel}/*-{slug}.*"
        try:
            git("add", "--all", "--", files)
            git("commit", "--quiet",
                "-m", f"{name} {depth} ({self.branch} {self.commit[:8]}): {findings or 'complete'}",
                "-m", "\n".join(body), "--", files)
        except subprocess.CalledProcessError as err:
            steps.end(False, f"git {err.cmd[1]} failed with exit {err.returncode}")
            return Outcome(name, depth, "failed", "(commit)", seconds=seconds,
                           notes=[("Results", f"{rel}/ (not committed)")])
        sha = git("rev-parse", "--short", "HEAD")
        steps.end(True, sha)
        cost = USD.search(summary_value(summary, "Cost"))
        report = dest / f"appsec-assessment-{slug}.html"
        if not report.is_file():
            report = dest / f"appsec-assessment-{slug}.md"
        return Outcome(name, depth, "committed", sha,
                       findings=findings, cost=f"USD {cost.group(1)}" if cost else "",
                       seconds=seconds, notes=[("Report", shown(report))])


def list_targets(suite: dict) -> None:
    defaults = suite["defaults"]["targets"]
    rows = []
    for name, target in suite["targets"].items():
        mark = paint("●", GREEN) if name in defaults else " "
        limits = " / ".join(f"{budget(suite, name, d):g}" for d in DEPTHS)
        rows.append((mark, paint(name, BOLD) if name in defaults else name,
                     limits, target["about"]))
    say(paint("Predefined targets", BOLD))
    say()
    table(("", "Target", "Budget USD", "Application"), rows)
    say()
    say(paint(f"  ● default target · default depth: {', '.join(suite['defaults']['depths'])}"
              f" · budget per depth: {' / '.join(DEPTHS)}", DIM))
    say(paint("  The analyzer clones the latest commit of each repository's default branch.", DIM))


def print_summary(outcomes: list[Outcome]) -> None:
    rule("Summary")
    rows = [(o.name, o.depth, o.status_text(), findings_text(o.findings, compact=True),
             o.cost, duration(o.seconds) if o.seconds is not None else "")
            for o in outcomes]
    table(("Target", "Depth", "Result", "Findings", "Cost", "Time"), rows)
    totals = []
    for status, colour in (("committed", GREEN), ("dry run", YELLOW),
                           ("failed", RED), ("skipped", RED)):
        count = sum(o.status == status for o in outcomes)
        if count:
            totals.append(paint(f"{count} {status}", colour))
    spent = [float(USD.search(o.cost).group(1)) for o in outcomes if o.cost]
    if spent:
        totals.append(f"USD {sum(spent):.2f}")
    seconds = sum(o.seconds or 0 for o in outcomes)
    if seconds:
        totals.append(duration(seconds))
    say()
    say("  " + paint(" · ", DIM).join(totals))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("targets", nargs="*", metavar="TARGET",
                        help="predefined targets or patterns such as '*goat' "
                             "(default: [defaults] targets in suite.toml)")
    parser.add_argument("--depth", action="append", choices=(*DEPTHS, "all"),
                        help="assessment depth, repeatable (default: [defaults] depths)")
    parser.add_argument("--analyzer", choices=("dev", "main"), default="dev",
                        help="analyzer branch of the local checkout (default: dev)")
    parser.add_argument("--container", action="store_true",
                        help="run the analyzer in its own container image, built from the branch; "
                             f"needs Docker and {' or '.join(CREDENTIALS)}")
    parser.add_argument("--checkout", type=Path,
                        help="analyzer checkout to clone (default: [analyzer] checkout in suite.toml)")
    parser.add_argument("--list", action="store_true", help="list the predefined targets")
    parser.add_argument("--dry-run", action="store_true",
                        help="run only the analyzer preflight (repository access, provider setup); no model calls")
    parser.add_argument("--resume", action="store_true",
                        help="continue the latest run of each selected scan")
    opts = parser.parse_args()

    suite = load_suite()
    if opts.checkout:
        suite["analyzer"]["checkout"] = str(opts.checkout.resolve())
    if opts.list:
        list_targets(suite)
        return 0

    targets = select_targets(suite, opts.targets)
    depths = select_depths(suite, opts.depth)
    scans = [(name, depth) for name in targets for depth in depths]

    say(paint("appsec-analyzer test suite", BOLD))
    say()
    try:
        runner = Suite(suite, opts.analyzer, opts.container)
    except subprocess.CalledProcessError as err:
        say(paint(f"✗ Analyzer {opts.analyzer} not ready: {shlex.join(err.cmd)} "
                  f"failed with exit {err.returncode}", RED, BOLD))
        return 2
    except FileNotFoundError as err:
        say(paint(f"✗ Analyzer {opts.analyzer} not ready: {err.filename} not found", RED, BOLD))
        return 2
    field("Analyzer", f"{paint(opts.analyzer, BOLD)} · {runner.version.removeprefix('appsec-analyzer ')}")
    if runner.image:
        field("Container", runner.image)
    field("Targets", wrapped(", ".join(targets)))
    field("Depths", ", ".join(depths))
    field("Scans", f"{len(scans)} · up to USD {sum(budget(suite, n, d) for n, d in scans):g} in total")
    if opts.dry_run:
        field("Mode", paint("dry run: preflight only, no model calls", YELLOW))
    elif opts.resume:
        field("Mode", paint("resume the latest run of each scan", YELLOW))
    field("Results", shown(RESULTS) + "/<target>/*-<target>-<depth>.*")

    outcomes = []
    for index, (name, depth) in enumerate(scans, 1):
        rule(f"[{index}/{len(scans)}] {name} · {depth}")
        try:
            outcome = runner.run(name, depth, opts.resume, opts.dry_run)
        except KeyboardInterrupt:
            say()
            say(paint("Interrupted.", YELLOW, BOLD) + " Continue with: "
                f"{runner.rerun} --resume {name} --depth {depth}")
            return 130
        except subprocess.CalledProcessError as err:
            outcome = Outcome(name, depth, "failed",
                              f"({shlex.join(err.cmd[:2])} exit {err.returncode})")
        say()
        say("  " + outcome.line())
        for label, value in outcome.notes:
            field(label, value)
        outcomes.append(outcome)

    print_summary(outcomes)
    return 0 if all(o.ok for o in outcomes) else 1


if __name__ == "__main__":
    sys.exit(main())
