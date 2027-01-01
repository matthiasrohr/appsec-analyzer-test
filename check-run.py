#!/usr/bin/env python3
"""Look for errors and weak spots in a run of the suite and compare them with earlier runs. No model calls.

  ./check-run.py juice-shop                     the newest published run in results/, standard
  ./check-run.py juice-shop --depth quick
  ./check-run.py --runs .work/runs --log scan.log --output .work/check     what the workflows call

Nothing here knows an app, a framework or a message by heart. A signal is a stop, an entry of the
analyzer's run issues, a limit, a refused step of the verifier, a finding without a request to test, or
a result that got lost; its text comes from the run, with names, paths and numbers taken out, so the same
cause counts as the same signal in every app. A signal is "new" when no earlier published run of any app
shows it and at least two findings have it, where it is a matter of findings; "more" when clearly more findings have it than in the previous run of the same app.

Writes check.json and check.md to --output, with the files of the run a search for causes needs
(search-causes.py). The exit status is 0 whatever the run looks like: the check reports, it does not fail a run.
"""

from __future__ import annotations

import argparse
import collections
import dataclasses
import html
import importlib.util
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("run_suite", ROOT / "run-suite.py")
suite = importlib.util.module_from_spec(spec)
sys.modules["run_suite"] = suite
spec.loader.exec_module(suite)

# "More" than in the previous run: at least this many findings more, and this much of a higher share.
MORE_FINDINGS, MORE_SHARE = 3, 1.5
# Fewer findings than this share of the previous run's is a signal of its own.
FEWER_FINDINGS = 0.6
# A single finding with a new signal is the model's usual variation; it is listed, but not called new.
NEW_FINDINGS = 2
EXAMPLES, ANNOTATIONS, TEXT, KEY = 5, 5, 300, 110
MANY_RUNS = 3       # with more runs than this, those without anything new share one line
NEW, MORE, KNOWN = "new", "more", "known"

UNAVAILABLE = re.compile(r"no such tool|\btool(?:s|ing)?\b[^.;]{0,60}\b(?:became|were|was|is|are) "
                         r"(?:unavailable|not available)", re.I)
REFUSED_FINDING = re.compile(r"  ((?:[TF]-\d+)|Finding \d+)  (\S+) · (.+?) · \d+$")
REFUSED_REASON = re.compile(r"    \d+× (.+)$")
ERROR_NAME = re.compile(r"\b[A-Za-z_]\w*(?:Error|Exception|Interrupt)\b(?:: .*)?$")


@dataclasses.dataclass
class Signal:
    key: str
    text: str
    count: int = 1
    of: int = 0                 # findings it could have affected; 0 when it is no matter of findings
    examples: list[str] = dataclasses.field(default_factory=list)
    status: str = KNOWN
    before: int | None = None   # in the previous run of the same app
    apps: list[str] = dataclasses.field(default_factory=list)  # other apps whose newest run shows it


@dataclasses.dataclass
class Run:
    """One run, in .work/runs or in results/: the directories of its assessment and its verification."""
    app: str
    depth: str
    name: str
    assessment: Path | None
    verification: Path | None
    published: bool = True
    signals: dict[str, Signal] = dataclasses.field(default_factory=dict)
    confirmed: dict[str, str] = dataclasses.field(default_factory=dict)  # place and weakness: finding
    reported: set[str] = dataclasses.field(default_factory=set)
    findings: int = 0
    partial: bool = False       # a verification of selected findings
    verified_at: str = ""       # when its verification started

    @property
    def slug(self) -> str:
        return f"{self.app}-{self.depth}"

    def add(self, key: str, text: str, example: str = "", of: int = 0) -> None:
        """Count a signal once per finding."""
        signal = self.signals.get(key)
        if not signal:
            self.signals[key] = Signal(key, text, of=of, examples=[example] if example else [])
        elif example not in signal.examples or not example:
            signal.count += 1
            signal.examples.append(example)


def clean(text: object, limit: int = TEXT) -> str:
    text = " ".join(suite.CONTROL.sub(" ", suite.ANSI.sub("", str(text))).split())
    return text if len(text) <= limit else text[:limit - 1] + "…"


def general(text: str) -> str:
    """The text without what belongs to one app or one run: quoted values, paths, addresses, names with
    digits and numbers. Only its first clause, since what follows lists the choices of that one case."""
    text = clean(text, 2000)
    text = re.sub(r"(?<!\w)'[^']*'|\"[^\"]*\"|`[^`]*`|\[[^\]]*\]|\([^)]*\)", "…", text)
    text = re.sub(r"\b\w+://\S+|(?<![\w.])/?(?:[\w.@{}:*-]+/)+[\w.@{}:*-]*", "…", text)
    text = re.split(r"; |: (?:allowed|available)\b", text)[0]
    text = re.sub(r"\S*\d\S*", "N", text)
    return " ".join(re.sub(r"(?:… ?){2,}", "… ", text).split())[:KEY].strip(" .,:…")


def load_json(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def load_yaml(path: Path | None) -> dict:
    import yaml
    if not path or not path.is_file():
        return {}
    try:
        data = yaml.load(path.read_text(encoding="utf-8"), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
    except (OSError, ValueError, yaml.YAMLError):
        return {}
    return data if isinstance(data, dict) else {}


def dicts(value: object) -> list[dict]:
    return [item for item in value if isinstance(item, dict)] if isinstance(value, list) else []


def first_file(directory: Path | None, *names: str) -> Path | None:
    return next((directory / n for n in names if directory and (directory / n).is_file()), None)


def console_lines(path: Path | None) -> list[str]:
    try:
        return [suite.ANSI.sub("", line).rstrip() for line in
                path.read_text(encoding="utf-8", errors="replace").splitlines()] if path else []
    except OSError:
        return []


def stop_reason(lines: list[str]) -> str:
    """The last stop message: its headline with the lines it wraps to, for a traceback the error alone."""
    heads = [i for i, line in enumerate(lines) if line.startswith(suite.STOP_MARKS)]
    if not heads:
        return ""
    headline = [lines[heads[-1]]]
    for line in lines[heads[-1] + 1:]:
        if not line.strip() or re.match(r"  [A-Z][\w ]{1,14}  +\S", line):  # a labelled row
            break
        headline.append(line.strip())
    text = " ".join(headline).lstrip("✗⏸ ").strip()
    if "Traceback" in text and (error := ERROR_NAME.search(text)):
        text = text.split("Traceback", 1)[0].strip() + " " + error.group(0)
    return clean(text)


def place(finding: dict) -> str:
    """Which weakness where, the same in every run: the verifier's match key, else file and CWE."""
    if finding.get("match_key"):
        return str(finding["match_key"]).lower()
    return f"{str(finding.get('instance') or '').rsplit(':', 1)[0]}|{finding.get('cwe')}".lower()


def read_assessment(run: Run) -> None:
    directory, slug = run.assessment, run.slug
    if not directory:
        return
    console = first_file(directory, "console.log", f"console-{slug}.log")
    complete = (directory / f"run-{slug}.json").is_file()
    if not complete and not (console and suite.paused_at(console)):
        reason = stop_reason(console_lines(console)) or "the assessment ended without a stop message"
        run.add(f"assessment stopped: {general(reason)}", reason if reason.startswith("Assessment") else f"Assessment stopped: {reason}")
    issues = first_file(directory, f"run-issues-{slug}.json", ".run-issues.json", "run-issues.json")
    for issue in dicts(load_json(issues).get("issues")) if issues else []:
        title = clean(issue.get("title", ""))
        run.add(f"analyzer issue: {general(title)}", f"Analyzer {issue.get('severity', 'issue')}: {title}")
    model = load_yaml(first_file(directory, f"appsec-assessment-{slug}.yaml", "appsec-assessment.yaml"))
    threats = dicts(model.get("threats"))
    run.findings = len(threats)
    testable = [t for t in threats if isinstance(t.get("verification_context"), dict)]
    for threat in testable:
        if not threat.get("route_ids") and not threat["verification_context"].get("variants"):
            run.add("finding without route and test request", "Findings name neither a route nor a request to test",
                    str(threat.get("id", "")), len(testable))


def read_verification(run: Run) -> None:
    directory, slug = run.verification, run.slug
    if not directory:
        return
    console = first_file(directory, "console.log", f"console-verification-{slug}.log")
    manifest = load_json(directory / f"run-verification-{slug}.json")
    run.partial, run.verified_at = bool(manifest.get("selection")), str(manifest.get("started") or "")
    if not manifest:
        reason = stop_reason(console_lines(console)) or "the verification ended without a stop message"
        run.add(f"verification stopped: {general(reason)}", reason if reason.startswith("Verification") else f"Verification stopped: {reason}")
    doc = load_yaml(first_file(directory, "verification.yaml", f"verification-{slug}.yaml"))
    results = dicts(doc.get("results"))
    started = {str((r.get("finding_ref") or {}).get("id")) for r in results if r.get("verdict") != "not-attempted"}
    dynamic = {str((r.get("finding_ref") or {}).get("id")) for r in results
               if (r.get("eligibility") or {}).get("status") == "dynamic"}
    for result in results:
        finding = result.get("finding_ref") or {}
        number, where = str(finding.get("id", "")), place(finding)
        run.reported.add(where)
        verdict, rationale = result.get("verdict"), clean(result.get("rationale") or "", 2000)
        if verdict == "confirmed":
            run.confirmed[where] = f"{number} {clean(finding.get('title', ''), 120)}"
        elif verdict == "not-attempted":
            # After "not tested:" the verifier names its reason; details may follow a second colon. Without
            # it the test agent wrote the text, in other words every time.
            reason = rationale.removeprefix("not tested: ").split(": ")[0]
            if number in dynamic and rationale.startswith("not tested: "):
                run.add(f"not tested: {general(reason)}", f"Findings not tested: {clean(reason)}", number, len(dynamic))
            elif number in dynamic:
                run.add("not tested: reason of the test agent",
                        f"Findings the test agent did not test, such as: {clean(rationale)}", number, len(dynamic))
        # Without a confidence the verifier itself ended the test and wrote the reason, not the model.
        elif not result.get("confidence") and rationale:
            run.add(f"test ended: {general(rationale)}", f"Tests ended early: {clean(rationale)}", number, len(started))
        prose = [rationale, *map(str, result.get("observations") or [])]
        if verdict != "confirmed" and any(UNAVAILABLE.search(text) for text in prose):
            run.add("model takes its tools for unavailable",
                    "The test agent reports its tools as unavailable and gives up", number, len(started))
    confirmed = {example.split(" ", 1)[0] for example in run.confirmed.values()}
    number = tool = None
    for line in console_lines(first_file(directory, "run-analysis.txt", f"verification-{slug}.analysis.txt")):
        if row := REFUSED_FINDING.match(line):
            number, tool = row.group(1), row.group(2)
        elif number and (reason := REFUSED_REASON.match(line)):
            if number in confirmed:     # the refusal did its work: the agent corrected itself
                continue
            run.add(f"refused step: {general(reason.group(1))}", f"Verifier refused {tool}: {clean(reason.group(1))}",
                    number, len(started))
        elif not line.startswith("  "):
            number = None


def read(run: Run) -> Run:
    read_assessment(run)
    read_verification(run)
    return run


def published_runs(results: Path, app: str | None = None, depth: str | None = None) -> list[Run]:
    """The runs in results/, oldest first, each with the full verification of its assessment."""
    runs = []
    for directory in sorted(results.glob(f"{app or '*'}/{depth or '*'}/*"), key=lambda p: (p.name, p.parts)):
        name, level = directory.parts[-3], directory.parts[-2]
        slug = f"{name}-{level}"
        if level not in suite.DEPTHS or not (directory / f"run-{slug}.json").is_file():
            continue
        verified = (directory / f"run-verification-{slug}.json").is_file()
        runs.append(Run(name, level, directory.name, directory, directory if verified else None))
    return runs


def work_runs(directory: Path) -> list[Run]:
    """The runs under .work/runs/<app>/<depth>/<time>/, also those that stopped."""
    runs = []
    for path in sorted(directory.glob("*/*/*")):
        parts = {name: path / name if (path / name).is_dir() else None for name in ("assessment", "verification")}
        if path.is_dir() and path.parts[-2] in suite.DEPTHS and any(parts.values()):
            runs.append(Run(path.parts[-3], path.parts[-2], path.name, **parts, published=False))
    return runs


def compare(run: Run, earlier: list[Run]) -> Run | None:
    """Rate the run's signals against the published runs before it; returns the run it was compared with."""
    newest = {}
    for other in earlier:
        newest[other.app] = other
    seen = {key for other in earlier for key in other.signals}
    same = [o for o in earlier if (o.app, o.depth) == (run.app, run.depth)]
    # A verification is compared with a verification, and an assessment alone with any.
    previous = next((o for o in reversed(same) if o.verification or not run.verification), None)
    if previous and run.findings and previous.findings and run.findings < FEWER_FINDINGS * previous.findings:
        run.signals["fewer findings"] = Signal(
            "fewer findings", "Far fewer findings than in the previous run", run.findings, 0, [], MORE, previous.findings)
    if run.verification and not run.partial and not any(k.startswith("verification stopped") for k in run.signals):
        # Confirmed in both of the two runs before: a single miss is the model's usual variation.
        verified = [o for o in same if o.verification and not o.partial][-2:]
        stable = set.intersection(*(set(o.confirmed) for o in verified)) if len(verified) == 2 else set()
        for where in sorted(stable - set(run.confirmed)):
            reported = where in run.reported
            kind = "reported, but not confirmed" if reported else "not reported"
            run.add(f"lost confirmation: {kind}", f"Confirmed in the two runs before, now {kind}",
                    f"{verified[-1].confirmed[where]} ({verified[-1].name})", len(stable))
    for key, signal in run.signals.items():
        signal.apps = sorted(app for app, other in newest.items() if app != run.app and key in other.signals)
        before = previous.signals.get(key) if previous else None
        if previous:
            signal.before = previous.findings if key == "fewer findings" else before.count if before else 0
        if key not in seen and key != "fewer findings":
            signal.status = NEW if not signal.of or signal.count >= NEW_FINDINGS else KNOWN
        elif previous and signal.of and not run.partial and signal.status != MORE:
            share = before.count / before.of if before and before.of else 0
            if signal.count >= signal.before + MORE_FINDINGS and signal.count / signal.of >= MORE_SHARE * share:
                signal.status = MORE
    return previous


def log_signals(log: Path | None, expected: bool) -> list[Signal]:
    """What the suite itself says went wrong, for a run that left no run directory."""
    lines = console_lines(log)
    found = {}
    for line in lines:
        text = clean(line)
        if text.startswith("✗ ") or "::error::" in text:
            text = text.split("::error::")[-1].removeprefix("✗ ")
            found.setdefault(general(text), Signal(f"suite: {general(text)}", f"Suite: {text}", status=NEW))
    if not found and expected:
        last = next((clean(line) for line in reversed(lines) if line.strip()), "no output")
        found[""] = Signal("suite: no run", f"The suite left no run; its last line: {last}", status=NEW)
    return list(found.values())


def order(signal: Signal) -> tuple:
    return ([NEW, MORE, KNOWN].index(signal.status), bool(signal.of), -signal.count, signal.key)


def md(text: object) -> str:
    """Text of a run as plain table text: no markup, links, mentions or line breaks of its own."""
    return re.sub(r"([\\`*\[\]|~@])", lambda m: f"&#{ord(m.group(1))};", html.escape(clean(text, 2000), quote=False))


def table(signals: list[Signal], previous: Run | None) -> list[str]:
    rows = ["| What | Findings | Before | Also in | For example |", "| --- | --- | --- | --- | --- |"]
    for s in signals:
        count = f"{s.count} of {s.of}" if s.of else str(s.count)
        examples = "<br>".join(md(e) for e in s.examples[:EXAMPLES] if e)
        rows.append(f"| {md(s.text)} | {count} | {s.before if previous else '–'} | {md(', '.join(s.apps)) or '–'} "
                    f"| {examples or '–'} |")
    return rows


def report(run: Run, previous: Run | None, earlier: list[Run]) -> str:
    signals = sorted(run.signals.values(), key=order)
    striking = [s for s in signals if s.status != KNOWN]
    known = [s for s in signals if s.status == KNOWN]
    apps = len({o.app for o in earlier} - {run.app})
    lines = [f"## Check for errors: {md(run.app)} · {run.depth}", "",
             (f"Compared with {md(previous.name)}" if previous else "No earlier run of this app; compared")
             + f"{' and' if previous else ''} with the published runs of {apps} other app{'s' * (apps != 1)}. No model calls.", ""]
    if striking:
        lines += ["New, or in clearly more findings than before:", "", *table(striking, previous), ""]
    else:
        lines += ["Nothing new, and nothing in clearly more findings than before.", ""]
    if known:
        lines += [f"<details><summary>{len(known)} more: known from earlier runs, or in a single finding</summary>", "", *table(known, previous), "",
                  "</details>", ""]
    return "\n".join(lines)


def annotation(signal: Signal) -> str:
    text = f"{signal.text}" + (f" ({signal.count} of {signal.of} findings)" if signal.of else "")
    return "::warning title=Check for errors::" + text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def as_data(run: Run, previous: Run | None) -> dict:
    signals = []
    for signal in sorted(run.signals.values(), key=order):
        signals.append({**dataclasses.asdict(signal), "examples": signal.examples[:20]})
    return {"app": run.app, "depth": run.depth, "run": run.name, "previous": previous.name if previous else None,
            "signals": signals}


def keep_files(run: Run, directory: Path) -> None:
    """Copy what a search for causes reads: reports as data, consoles and the analyzer's own notes on failed
    jobs. Not the evidence, which is large and holds the app's answers."""
    for part, source in (("assessment", run.assessment), ("verification", run.verification)):
        if not source:
            continue
        slug, dest = run.slug, directory / run.app / run.depth / part
        names = ([f"appsec-assessment-{slug}.yaml", "console.log", f"console-{slug}.log", f"run-issues-{slug}.json"]
                 if part == "assessment" else
                 ["verification.yaml", f"verification-{slug}.yaml", "console.log", f"console-verification-{slug}.log",
                  "run-analysis.txt", f"verification-{slug}.analysis.txt", "failed-findings.json"])
        files = [source / name for name in names]
        if part == "assessment":
            files += sorted(source.glob(".assessment-work/diagnostics/*/failed-jobs.json"))[-1:]
        for file in files:
            if file.is_file() and not file.is_symlink():
                dest.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(file, dest / file.name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], allow_abbrev=False)
    parser.add_argument("app", nargs="?", help="check the newest published run of this app")
    parser.add_argument("--depth", choices=suite.DEPTHS, default="standard")
    parser.add_argument("--run", help="with an app: this directory in results/<app>/<depth>/ instead of the newest")
    parser.add_argument("--runs", type=Path, help="check every run in this directory, as .work/runs")
    parser.add_argument("--log", type=Path, help="with --runs: the suite's console output")
    parser.add_argument("--results", type=Path, default=suite.RESULTS, help="the published runs to compare with")
    parser.add_argument("--output", type=Path, help="write check.json, check.md and the runs' files here")
    parser.add_argument("--github", action="store_true",
                        help="also write warnings, the summary page and the output 'search' of a workflow step")
    opts = parser.parse_args()
    if bool(opts.app) == bool(opts.runs):
        parser.error("name an app or --runs")
    try:
        import yaml  # noqa: F401
    except ImportError:
        parser.error("PyYAML is missing (apt: python3-yaml)")

    published = [read(r) for r in published_runs(opts.results)]
    if opts.app:
        own = [r for r in published if (r.app, r.depth) == (opts.app, opts.depth) and opts.run in (None, r.name)]
        if not own:
            print(f"No published run of {opts.app} {opts.depth}{' named ' + opts.run if opts.run else ''}.",
                  file=sys.stderr)
            return 1
        runs = own[-1:]
    else:
        runs = [read(r) for r in work_runs(opts.runs)]

    pages, data, quiet = [], [], []
    for run in runs:
        # A published run starts with the time the suite gave it under .work/runs. A verification alone
        # goes to the directory of an older assessment, which then holds this run and is left out.
        earlier = [r for r in published if r.name.split("_")[0] < run.name.split("_")[0]
                   and not (r.verified_at and r.verified_at == run.verified_at)]
        previous = compare(run, earlier)
        if len(runs) > MANY_RUNS and not any(s.status != KNOWN for s in run.signals.values()):
            quiet.append(f"{run.app} {run.depth}")
        else:
            pages.append(report(run, previous, earlier))
        data.append(as_data(run, previous))
        if opts.output:
            keep_files(run, opts.output / "run")
    if quiet:
        pages.append(f"## Check for errors\n\nNothing new in: {md(', '.join(quiet))}.\n")
    # A failed step of the suite, such as an app that did not start, leaves no trace in a run's own files.
    stopped = any(" stopped: " in key for run in runs for key in run.signals)
    signals = log_signals(opts.log, not runs) if opts.runs and not stopped else []
    if signals:
        note = "The suite reports a failed step." if runs else "The suite left no run to check."
        pages.append("\n".join(["## Check for errors: suite", "", note, "", *table(signals, None), ""]))
        data.append({"app": None, "depth": None, "run": None, "previous": None,
                     "signals": [dataclasses.asdict(s) for s in signals]})

    text = "\n".join(pages)
    print(text)
    striking = [s for entry in data for s in entry["signals"] if s["status"] != KNOWN]
    if opts.output:
        opts.output.mkdir(parents=True, exist_ok=True)
        (opts.output / "check.json").write_text(json.dumps({"runs": data}, indent=2, ensure_ascii=False) + "\n")
        (opts.output / "check.md").write_text(text)
    if opts.github:
        for signal in striking[:ANNOTATIONS]:
            print(annotation(Signal(**signal)))
        for variable, value in (("GITHUB_STEP_SUMMARY", text + "\n"),
                                ("GITHUB_OUTPUT", f"search={'true' if striking and runs else 'false'}\n")):
            if os.environ.get(variable):
                with open(os.environ[variable], "a", encoding="utf-8") as file:
                    file.write(value)
    return 0


if __name__ == "__main__":
    sys.exit(main())
