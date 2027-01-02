#!/usr/bin/env python3.12
"""Run full appsec-analyzer assessments of predefined targets; publish and commit the reports on request.

  ./run-suite.py --list
  ./run-suite.py                              # [defaults] targets and depths
  ./run-suite.py juice-shop dvwa --depth quick
  ./run-suite.py '*goat' --depth all --analyzer main
  ./run-suite.py --dry-run '*'                # preflight only, no model calls
  ./run-suite.py --resume juice-shop --depth thorough
  ./run-suite.py --container juice-shop       # analyzer in its own container image
  ./run-suite.py --container --verify juice-shop   # then the verifier against the app in Docker
  ./run-suite.py --container --with-base-url juice-shop  # assessment only, --base-url of the app in Docker
  ./run-suite.py --verify-only juice-shop     # verifier only, against the assessment in results/
  ./run-suite.py --verify-only --local-verifier juice-shop  # verifier from a venv, with the proof browser
  ./run-suite.py --publish juice-shop         # copy the latest complete run to results/ and commit it
  ./run-suite.py --commit juice-shop          # publish and commit each complete run right away
"""

from __future__ import annotations

import argparse
import contextlib
import dataclasses
import datetime as dt
import fnmatch
import hashlib
import json
import math
import os
import re
import secrets
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import textwrap
import time

if sys.version_info < (3, 12):
    sys.exit(f"run-suite.py needs Python 3.12; python {sys.version.split()[0]} started it.\n"
             "Start it as ./run-suite.py, which uses python3.12, or with python3.12 run-suite.py.")

import tomllib
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
WORK = ROOT / ".work"
RESULTS = ROOT / "results"
# In each run directory: the analyzer branch that started it, so --resume picks a run of the same branch.
BRANCH_FILE = "analyzer-branch"
# Next to it: the model profile, so --resume picks a run of the same profile; a run without it is Claude's.
PROFILE_FILE = "analyzer-profile"
# --profile: an analyzer model profile such as claude, codex or codex-cli. Only these characters,
# since the name reaches a directory name under results/.
PROFILE_NAME = re.compile(r"[a-z][a-z0-9-]*")
# Results of this profile keep the directory name <run>_<branch>_<commit>; every other profile
# appends _<profile>, so runs of different models never pass for each other.
PLAIN_PROFILE = "claude"
# --analyzer: dev, main or a feature branch. Only these characters, since the name reaches
# a shell through make, a git command line and a directory name; no leading '-', no '..'.
BRANCH_NAME = re.compile(r"(?!-)(?!.*\.\.)[A-Za-z0-9._/-]+")
# In each run directory of --compact: the analyzer's progress events and its console output.
PROGRESS_FILE = "progress.jsonl"
OUTPUT_FILE = "analyzer-output.log"
# In each run directory once --publish or --commit published it: the commit.
PUBLISHED_FILE = "published"
# results/<target>/<depth>/<run>_<branch>_<commit>/: the run is the time its .work directory has.
RUN_NAME = re.compile(r"[0-9]{8}-[0-9]{6}")
COMMIT = re.compile(r"[0-9a-f]{40}")
# main, dev and the development branch of a coming version such as dev-0.3. Runs of other analyzer
# branches publish only data: no HTML, Markdown, PDF or diagrams.
FULL_BRANCH = re.compile(r"main|dev(?:-[0-9]+\.[0-9]+)?")
# A verification by another verifier branch is a trial: it goes beside the full one. combine-verifications.py has the same.
FULL_VERIFIER_BRANCH = FULL_BRANCH
REPORT_SUFFIXES = (".html", ".md", ".svg", ".pdf")
# After a complete assessment, appsec-analyzer export writes these formats, one call each; the
# HTML report comes from assess --html. The run keeps them in EXPORT_DIR, named with the slug.
EXPORT_FORMATS = ("svg",)
EXPORT_DIR = "exports"
# Published exported diagrams go into this subfolder of the result, apart from the reports.
DIAGRAM_DIR = "diagrams"
DEPTHS = ("quick", "standard", "thorough")
# Published next to the slugged deliverables, renamed with the slug: the console
# output and the list of optional checks that failed. Other private working
# files stay in .work.
EXTRA_FILES = {"console.log": "console-{slug}.log", ".run-issues.json": "run-issues-{slug}.json"}
# "Code checks" is called "Verification" in the console of analyzers before 0.3.
SUMMARY_LABELS = ("Verdict", "Findings", "Risks", "Mitigations", "Code checks", "Verification",
                  "Abuse cases", "Dependencies", "Cost")
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
# The longest labels fill their column, so one space separates them from the value.
SUMMARY_ROW = re.compile(r"\s+(Verification(?= )|Dependencies(?= )|\S.*?(?=\s{2}))\s+(\S.*)$")
# In colour the closing summary draws the findings and risks per severity on lines of their own, with a bar,
# and names the mitigations by priority: "Fix first    5 mitigations (P1) · then 48 P2 · 92 P3".
SEVERITY_LINE = re.compile(r"\s{10,}(Critical|High|Medium|Low|Info)\s+(\d+)(?:\s+━*(?:\s+(\d+) risks?)?)?$")
FIX_FIRST = re.compile(r"(\d+) mitigations? \(P1\)(?: · then (.*))?$")
SEVERITY = re.compile(r"(Critical|High|Medium|Low) (\d+)")
USD = re.compile(r"USD\s*([0-9]+(?:\.[0-9]+)?)")
# meta.git in appsec-assessment.yaml: the commit the analyzer cloned and its branch.
GIT_META = re.compile(r"^  git:\n    commit_sha: ([0-9a-f]{7,40})\n(?:    branch: (\S+))?", re.M)
# Model credentials the container receives when they are set; a Claude login on
# this machine does not carry into it.
CREDENTIALS = ("ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN")
# The credentials of each profile that runs in the analyzer's container; the container gets only
# those of its profile. The CLI profiles (codex-cli, copilot-cli) need their CLI and its login,
# which the image does not have.
CONTAINER_CREDENTIALS = {"claude": CREDENTIALS, "codex": ("OPENAI_API_KEY",)}
# When neither is set, a container run takes CLAUDE_CODE_OAUTH_TOKEN from this
# file: the token from claude setup-token, which bills the Claude subscription.
TOKEN_FILE = Path.home() / ".config" / "appsec-suite" / "oauth-token"
# Compose files of the target apps for --verify, and apps/probe.py.
APPS = ROOT / "apps"
# The scope the suite writes for each verifier run expires after this; the
# verifier then sends nothing more.
VERIFY_WINDOW = dt.timedelta(hours=12)
# Rows of the verifier's closing block in its console.log.
VERIFIER_ROW = re.compile(r"^\s+(Verdicts|Run)\s*:\s*(\S.*)$")
# The same block in colour: a headline with the duration, then rows without a colon, one verdict per line.
# From 0.3 it names the project and the model: "Verification of juice-shop finished in 11m24s · claude-sonnet-5-5".
VERIFIER_END = re.compile(r"^Verification(?: of \S+)? (?:finished|interrupted)(?: (?:in|after) (\S.*?))?(?: · .*)?$")
VERIFIER_COLOURED_ROW = re.compile(r"^  (Verdicts|Findings|Usage|Cost)\s{2,}(\S.*)$")
# From 0.3 the count follows the verdict, and the cost comes first: "≈ USD 6.55 of 10.00 at API prices · 111 …".
VERDICT_COUNT = re.compile(r"(\S.*?)\s{2,}(\d+)$")
COST_FIRST = re.compile(r"≈ USD ([\d.]+) of ([\d.]+)([^·]*?) · (.*)$")
DOLLARS = re.compile(r"\$([0-9]+(?:\.[0-9]+)?) of \$")
# The end of an analyzer phase in its console.log:
# "13:15:38  6/8 Consolidation     done   ~81%   25m   ~6m  4m09s · … · ≈ USD 0.86 · …"
PHASE_DONE = re.compile(r"^\d\d:\d\d:\d\d\s+\d+/\d+ (\S+(?: \S+)*)\s{2,}done\s+(.*)$")
# The same end in colour, where cost and tokens may stand on the indented lines below; the survey and
# other methods end with a line of the same form, so the phase is named here:
# "11:39:33  ✓ Threat analysis done     Survey 15m54s · …     23m48s   ~76%"
PHASE_DONE_COLOURED = re.compile(
    r"^\d\d:\d\d:\d\d\s+✓ (Reconnaissance|Architecture|Trust boundaries|Controls|Threat analysis|Consolidation"
    r"|Abuse cases|Finalization) done(?:\s{2,}(.*))?$")
PHASE_TIME = re.compile(r"\s{2,}(\d+[hms][\dhms ]*?)(?:\s+~?\d+%)?$")
PHASE_COST = re.compile(r"≈ USD ([0-9]+(?:\.[0-9]+)?)")
SPAN = re.compile(r"^(?:(\d+)h ?)?(?:(\d+)m)?(?:(\d+)s)?$")
# The phases after which the analyzer's --pause-after can stop a run, in run order. A run that
# stopped there exits with 4, apart from failures, budget stops and interruptions, and its
# console.log names the phase: "⏸ Assessment paused as requested after phase 4/8 Controls".
PAUSE_PHASES = ("reconnaissance", "architecture", "trust-boundaries", "controls",
                "threat-analysis", "consolidation", "abuse-cases")
PAUSED_EXIT = 4
# Minutes a scan may run when suite.toml sets none for its depth. A scan that is still
# running then is stopped: an analyzer can hang without a word, as strapi and ghost did
# for 17 minutes until a crash in the compatibility run of December 2026.
SCAN_MINUTES = {"quick": 60, "standard": 180, "thorough": 360}
# Seconds a stopped scan gets to end after the interrupt, before it is killed.
STOP_GRACE = 90
PAUSED = re.compile(r"Assessment paused as requested after phase (\d+)/(\d+) (\S.*?)\s*$", re.M)
# What a stopped run spent, from its stop message: "Used  USD 0.21 of 20.00 used at API prices".
USED = re.compile(r"^\s+Used\s+USD ([0-9]+(?:\.[0-9]+)?) of ", re.M)
# The running total in a progress record: "… · USD 8.20 of 20.00 used at API prices".
SPENT = re.compile(r"USD ([0-9]+(?:\.[0-9]+)?) of [0-9.]+ used")
SPINNER = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
# A verified finding in a summary table of verification.md:
# "| 🟥 **Verified** | [T-008](#t-008) · Title | 🔴 Critical | What the test showed |"
VERIFIED_ROW = re.compile(r"^\| [^|]*\*\*Verified[^|]*\| \[([A-Z]+-\d+)\]\([^)]*\) · (.*?) \| (.*?) \|")
CONTROL = re.compile(r"[\x00-\x1f\x7f]")
# --compact: a failed scan's details start at the analyzer's last stop headline.
STOP_MARKS = ("✗ ", "⏸ ")
STOP_LINES = 40
# The status of a compact scan that failed as known_failure in suite.toml expects.
KNOWN = "known failure"
# Published verifier files, renamed with the slug; its annotated copies of the
# assessment carry the slug already. Evidence and the agent log stay in .work.
VERIFIER_FILES = {"verification.md": "verification-{slug}.md",
                  "verification.yaml": "verification-{slug}.yaml",
                  "console.log": "console-verification-{slug}.log",
                  "analyzer-verification.json": "verification-{slug}.analyzer.json",
                  "review-evidence.json": "verification-{slug}.review-evidence.json",
                  "run-analysis.txt": "verification-{slug}.analysis.txt"}
# The verdicts as `appsec-verifier export` writes them for AppSec Analyzer, and the review
# context made of them as in the analyzer's examples/workflow-runner/verification.py.
EXPORT_FILE, EVIDENCE_FILE = "analyzer-verification.json", "review-evidence.json"
# What `appsec-verifier analyze-run --reasons` prints for the run: coverage, times, and the steps
# the verifier refused per finding with their recorded reasons.
ANALYSIS_FILE, ANALYSIS_LIMIT = "run-analysis.txt", 1024 * 1024
# combine-verifications.py: one report with the results of all verifications of the assessment.
COMBINE_SCRIPT, COMBINED_FILE = ROOT / "combine-verifications.py", "combined.html"
EXPORT_LIMIT, EXPORT_ROWS = 4 * 1024 * 1024, 4000
VERDICTS = ("confirmed", "shown-without-exploit", "not-reproducible", "blocked-by-control",
            "inconclusive", "not-attempted")
# A finding ID in the assessment: "  id: T-001".
FINDING_ID = re.compile(r"^\s*(?:-\s+)?id:\s*['\"]?([TF]-\d{1,9})['\"]?\s*$", re.M)

# --- console output ----------------------------------------------------------

TTY = sys.stdout.isatty()
COLOR = not os.environ.get("NO_COLOR") and (TTY or bool(os.environ.get("FORCE_COLOR")))
BOLD, DIM, RED, GREEN, YELLOW, CYAN = "1", "90", "31", "32", "33", "36"
SEVERITY_COLOR = {"Critical": RED, "High": YELLOW}
LABEL_WIDTH = 12


def paint(text: str, *codes: str) -> str:
    codes = tuple(c for c in codes if c)
    if not COLOR or not codes:
        return text
    return f"\x1b[{';'.join(codes)}m{text}\x1b[0m"


def say(text: str = "") -> None:
    if Steps.open_line:  # other output goes below the line of a running step
        print(flush=True)
        Steps.open_line = False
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
    """Numbered steps, listed with what each does before the first one starts.

    '▸' marks the running step, then '✓' or '✗' its end. On a terminal the line
    of a short step stays open and its end replaces it.
    """

    open_line = False  # shared with say(), which ends an open line before other output

    def __init__(self, plan: list[tuple[str, str]]) -> None:
        self.plan = plan  # (title, what the step does)
        self.size = max((len(title) for title, _ in plan), default=0)
        self.index = 0
        self.title = ""
        self.running = False
        self.started = now()

    def show(self) -> None:
        """The plan: each step with what it does."""
        digits = len(str(len(self.plan)))
        indent = " " * (digits + self.size + 6)
        for number, (title, about) in enumerate(self.plan, 1):
            about = textwrap.fill(about, width() - 2, initial_indent=indent, subsequent_indent=indent,
                                  break_on_hyphens=False, break_long_words=False)[len(indent):]
            say(f"  {paint(str(number).rjust(digits), DIM)}  {title.ljust(self.size)}  {paint(about, DIM)}")

    def _line(self, mark: str, detail: str) -> str:
        total = len(self.plan)
        number = paint(f"{self.index}/{total}".rjust(2 * len(str(total)) + 1), DIM)
        return f"  {mark} {number}  {paint(self.title.ljust(self.size), BOLD)}  {detail}".rstrip()

    def begin(self, title: str, detail: str = "", output_follows: bool = False) -> None:
        """Start the next planned step with this title; a short step's line is replaced when it ends."""
        later = [t for t, _ in self.plan[self.index:]]
        self.index += later.index(title) + 1 if title in later else 1
        self.title, self.running, self.started = title, True, now()
        line = self._line(paint("▸", CYAN, BOLD), detail)
        if output_follows:
            say(line)
        elif TTY:
            print(line, end="", flush=True)
            Steps.open_line = True

    def update(self, detail: str) -> None:
        """New detail on the open line of the running step."""
        if Steps.open_line:
            print("\r\x1b[K" + self._line(paint("▸", CYAN, BOLD), detail), end="", flush=True)

    def end(self, ok: bool, detail: str = "") -> None:
        mark = paint("✓", GREEN, BOLD) if ok else paint("✗", RED, BOLD)
        prefix = "\r\x1b[K" if Steps.open_line else ""
        Steps.open_line = False
        self.running = False
        say(prefix + self._line(mark, detail))

    def elapsed(self) -> str:
        """Time since the running step began."""
        return duration(round((now() - self.started).total_seconds()))

    def skip_rest(self) -> None:
        """Name the planned steps that do not run after a failure."""
        later = [title for title, _ in self.plan[self.index:]]
        if later:
            total, first = len(self.plan), self.index + 1
            numbers = f"{first}/{total}" if first == total else f"{first}–{total}/{total}"
            say(paint(f"  – {numbers}  not run: {', '.join(later)}", DIM))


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
    status: str  # complete, committed, dry run, paused, failed, known failure, skipped, interrupted
    detail: str = ""
    findings: str = ""
    cost: str = ""
    seconds: int | None = None
    notes: list[tuple[str, str]] = dataclasses.field(default_factory=list)
    kind: str = "assessment"  # or verification
    verdicts: str = ""  # the verifier's tally, e.g. '7 confirmed · 1 inconclusive'
    run_dir: Path | None = None  # of a complete run: a verification goes there too, --commit publishes it
    summary: list[str] = dataclasses.field(default_factory=list)  # the analyzer's closing rows
    phases: list[dict] = dataclasses.field(default_factory=list)  # name, seconds, usd
    verified: list[dict] = dataclasses.field(default_factory=list)  # id, severity, title
    files: list[tuple[str, str]] = dataclasses.field(default_factory=list)  # the central results

    @property
    def ok(self) -> bool:
        return self.status in ("complete", "committed", "dry run", "paused")

    def status_text(self) -> str:
        colour = {"complete": GREEN, "committed": GREEN, "paused": GREEN,
                  "dry run": YELLOW}.get(self.status, RED)
        mark = "✓" if self.ok else "✗"
        return paint(f"{mark} {self.status} {self.detail}".rstrip(), colour)

    def line(self) -> str:
        parts = [paint(self.status_text(), BOLD), self.verdicts or findings_text(self.findings), self.cost,
                 duration(self.seconds) if self.seconds is not None else ""]
        return paint(" · ", DIM).join(p for p in parts if p)


# --- suite -------------------------------------------------------------------

def git(*args: str, cwd: Path = ROOT) -> str:
    done = subprocess.run(["git", *args], cwd=cwd, check=True, text=True,
                          stdout=subprocess.PIPE)
    return done.stdout.strip()


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def container_tz() -> list[str]:
    """The host's TZ for a container, whose console shows local times; without it, UTC."""
    return ["--env=TZ"] if os.environ.get("TZ") else []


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
    if "budget_override" in suite:  # --budget
        return suite["budget_override"]
    return suite["targets"][name].get("budget", {}).get(depth, suite["budget"][depth])


def scan_minutes(suite: dict, name: str, depth: str) -> float:
    """Minutes the scan may run before it is stopped: the target's minutes, else [minutes] in suite.toml."""
    default = suite.get("minutes", {}).get(depth, SCAN_MINUTES[depth])
    return suite["targets"][name].get("minutes", {}).get(depth, default)


def exit_text(code: int) -> str:
    """The exit code, with the signal that ended the process: Docker and shells report it as
    128 + its number, Popen as the negative number. Such an end is a crash or a kill, so the
    analyzer wrote no stop message."""
    number = -code if code < 0 else code - 128 if code > 128 else 0
    try:
        name = signal.Signals(number).name if number else ""
    except ValueError:
        name = f"signal {number}"
    return f"exit {code}" + (f" · {name}, no stop message" if name else "")


def cost_limit(suite: dict, name: str) -> float:
    """The verifier's cost limit for the target's app; 0 without an app."""
    app = suite["targets"][name].get("app")
    return app.get("cost_limit", suite["verifier"]["cost_limit"]) if app else 0


# The verifier's own defaults (its docs/cli.md): 30 minutes and 500 model calls per run.
VERIFY_MINUTES = 30
VERIFY_CALLS = 500


def verify_minutes(suite: dict, depth: str) -> float | None:
    """The time limit of a verification: --verify-minutes, else [verifier] minutes in suite.toml for the
    depth of the assessment; None where neither names one."""
    return suite.get("verify_minutes", suite.get("verifier", {}).get("minutes", {}).get(depth))


def verify_limits(suite: dict, depth: str = "standard") -> list[str]:
    """The verifier's time limit; nothing where the suite sets none, so its defaults hold.
    Above its default time the limit of model calls grows in proportion, or it would end the run
    first. The cost limit stays as it is."""
    minutes = verify_minutes(suite, depth)
    if minutes is None:
        return []
    limits = ["--max-duration", str(round(minutes * 60))]
    if minutes > VERIFY_MINUTES:
        limits += ["--max-calls", str(math.ceil(VERIFY_CALLS * minutes / VERIFY_MINUTES))]
    return limits


CATEGORIES = re.compile(r"[a-z][a-z0-9-]*(,[a-z][a-z0-9-]*)*")
FINDINGS = re.compile(r"T-\d+(,T-\d+)*")


def verify_selection(suite: dict) -> list[str]:
    """The verifier's selection from --verify-findings and --verify-category; nothing without
    them, so it tests every finding it can. Finding numbers override the category, as the
    verifier's --only does."""
    if suite.get("verify_findings"):
        return ["--only", suite["verify_findings"]]
    if suite.get("verify_category"):
        return ["--category", suite["verify_category"]]
    return []


def selection_label(suite: dict) -> str:
    """The selection as the header and the manifest name it, or '' for every finding."""
    if suite.get("verify_findings"):
        return f"findings {suite['verify_findings']}"
    if suite.get("verify_category"):
        return f"category {suite['verify_category']}"
    return ""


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


def new_run_dir(name: str, depth: str) -> Path:
    """A new directory for one run of a scan: assessment/ and verification/ side by side."""
    return WORK / "runs" / name / depth / now().strftime("%Y%m%d-%H%M%S")


def run_profile(run: Path) -> str:
    """The model profile that started the assessment of a run under .work/runs."""
    mark = run / PROFILE_FILE
    return mark.read_text().strip() if mark.is_file() else PLAIN_PROFILE


def latest_run(name: str, depth: str, branch: str, profile: str = PLAIN_PROFILE) -> Path | None:
    """The newest run of this scan whose assessment the analyzer branch started with this
    profile, for --resume."""
    marks = sorted((WORK / "runs" / name / depth).glob(f"*/{BRANCH_FILE}"), reverse=True)
    return next((mark.parent for mark in marks if mark.read_text().strip() == branch
                 and run_profile(mark.parent) == profile), None)


def verification_dir(run: Path | None, name: str, depth: str) -> Path:
    """verification/ next to the run's assessment; in a run of its own for --verify-only
    or when the run was verified before."""
    if not run or (run / "verification").exists():
        run = new_run_dir(name, depth)
    return run / "verification"


def profile_name(value: str) -> str:
    """--profile: a profile name made only of PROFILE_NAME's characters."""
    if not PROFILE_NAME.fullmatch(value):
        raise argparse.ArgumentTypeError(f"not a profile name: {value!r} (lowercase letters, digits, '-')")
    return value


def branch_name(value: str) -> str:
    """--analyzer: a branch name made only of BRANCH_NAME's characters."""
    if not BRANCH_NAME.fullmatch(value):
        raise argparse.ArgumentTypeError(f"not a branch name this suite takes: {value!r} "
                                         "(letters, digits, '.', '_', '/', '-'; no leading '-', no '..')")
    return value


def clone_dir(kind: str, branch: str) -> Path:
    """The clone of one branch; feature/x in feature+x, so it never lands inside the clone of feature."""
    return WORK / kind / branch.replace("/", "+")


def prepare_clone(kind: str, cfg: dict, branch: str) -> Path:
    """Clone the local analyzer or verifier checkout once, then move to the tip of its branch."""
    clone = clone_dir(kind, branch)
    checkout = str(Path(cfg["checkout"]).expanduser())
    if not (clone / ".git").exists():
        clone.parent.mkdir(parents=True, exist_ok=True)
        git("clone", "--quiet", "--no-checkout", checkout, str(clone))
    git("remote", "set-url", "origin", checkout, cwd=clone)  # --checkout may name another one
    git("fetch", "--quiet", "--prune", "origin", cwd=clone)
    git("checkout", "--quiet", "--force", "-B", branch, f"origin/{branch}", cwd=clone)
    return clone


def verifier_checkout(cfg: dict, branch: str) -> str:
    """The checkout that holds the verifier at this branch: the analyzer's, where it is the directory
    verifier/, or for a branch from before its move [verifier] former_checkout."""
    checkout, former = cfg["checkout"], cfg.get("former_checkout")
    if not former:
        return checkout
    found = subprocess.run(["git", "cat-file", "-e", f"refs/heads/{branch}:verifier/setup.py"],
                           cwd=Path(checkout).expanduser(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return former if found.returncode else checkout


def verifier_root(clone: Path) -> Path:
    """The verifier's directory in a clone: verifier/, or the clone itself from before its move."""
    return clone / "verifier" if (clone / "verifier" / "setup.py").is_file() else clone


def prepare_venv(clone: Path, commit: str) -> Path:
    """A venv with the verifier at commit, as its README installs from a checkout: every package
    pinned and hash-checked in requirements.lock, then the clone without dependencies. Reused
    for the same commit."""
    venv = WORK / "verifier-venv" / commit[:12]
    if (venv / "complete").is_file():
        return venv
    shutil.rmtree(venv, ignore_errors=True)
    checked(sys.executable, "-m", "venv", str(venv))
    pip = [str(venv / "bin" / "python"), "-m", "pip", "install", "--quiet", "--disable-pip-version-check"]
    checked(*pip, "--require-hashes", "-r", str(verifier_root(clone) / "requirements.lock"))
    # setup.py copies whole runtime directories; as in the verifier's image, only tracked files go in.
    git("clean", "-ffdxq", cwd=clone)
    checked(*pip, "--no-deps", "--no-build-isolation", str(verifier_root(clone)))
    (venv / "complete").touch()
    return venv


def build_image(clone: Path, commit: str, name: str = "appsec-analyzer-suite", root: Path | None = None) -> str:
    """Build the analyzer's or verifier's own image from the clone, with the Dockerfile in root (default:
    the clone); an image this suite built for the same commit before is used again."""
    tag = f"{name}:{commit[:12]}"
    known = subprocess.run(["docker", "image", "inspect", tag], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL)
    if known.returncode:
        docker("build", "--quiet", "--tag", tag, "--file", str((root or clone) / "Dockerfile"), str(clone))
    return tag


def load_token_file() -> str:
    """Set CLAUDE_CODE_OAUTH_TOKEN from TOKEN_FILE when no credential is set; why not, or ''.

    Like an SSH key, the file must belong to the user and be readable by no one else.
    """
    if any(os.environ.get(n) for n in CREDENTIALS) or not TOKEN_FILE.is_file():
        return ""
    info = TOKEN_FILE.stat()
    if info.st_uid != os.getuid() or info.st_mode & 0o077:
        return f"{TOKEN_FILE} must belong to you and be readable only by you: chmod 600 {TOKEN_FILE}"
    token = TOKEN_FILE.read_text().strip()
    if not token:
        return f"{TOKEN_FILE} is empty"
    os.environ["CLAUDE_CODE_OAUTH_TOKEN"] = token
    return ""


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


def analyzer_of(directory: Path, slug: str) -> dict:
    """The analyzer of the assessment in a results directory, from its run-<slug>.json; {} without one."""
    try:
        analyzer = json.loads((directory / f"run-{slug}.json").read_text(encoding="utf-8"))["analyzer"]
    except (OSError, ValueError, KeyError, TypeError):
        return {}
    return analyzer if isinstance(analyzer, dict) else {}


def assessment_analyzer(directory: Path, slug: str) -> str:
    """Branch and commit of the analyzer that made the assessment in a results directory."""
    analyzer = analyzer_of(directory, slug)
    try:
        return f"{analyzer['branch']} {analyzer['commit'][:8]}"
    except (KeyError, TypeError):
        return ""


def result_dir(name: str, depth: str, run: Path, analyzer: dict, profile: str = PLAIN_PROFILE) -> Path:
    """results/<target>/<depth>/<run>_<branch>_<commit>/: one directory per published run;
    feature/x is feature+x, as its clone. A profile other than PLAIN_PROFILE adds _<profile>."""
    branch, commit = analyzer.get("branch"), analyzer.get("commit")
    if not (isinstance(branch, str) and BRANCH_NAME.fullmatch(branch)
            and isinstance(commit, str) and COMMIT.fullmatch(commit) and RUN_NAME.fullmatch(run.name)
            and isinstance(profile, str) and PROFILE_NAME.fullmatch(profile)):
        raise ValueError(f"{shown(run)}: no valid run time, analyzer branch, commit and profile for results/")
    suffix = "" if profile == PLAIN_PROFILE else f"_{profile}"
    return RESULTS / name / depth / f"{run.name}_{branch.replace('/', '+')}_{commit[:8]}{suffix}"


def profile_of(directory: Path, slug: str) -> str:
    """The model profile of the assessment in a results directory, from its run-<slug>.json."""
    try:
        profile = json.loads((directory / f"run-{slug}.json").read_text(encoding="utf-8")).get("profile")
    except (OSError, ValueError, AttributeError):
        return ""
    return profile if isinstance(profile, str) else PLAIN_PROFILE


def published_assessment(name: str, depth: str, branch: str, profile: str = PLAIN_PROFILE) -> Path | None:
    """The newest assessment of the analyzer branch with this profile in results/<target>/<depth>/,
    for --verify-only."""
    base, slug = RESULTS / name / depth, f"{name}-{depth}"
    runs = sorted((p for p in base.iterdir() if p.is_dir()), reverse=True) if base.is_dir() else []
    for run in runs:
        model = run / f"appsec-assessment-{slug}.yaml"
        if model.is_file() and analyzer_of(run, slug).get("branch") == branch \
                and profile_of(run, slug) == profile:
            return model
    return None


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
    column = 0
    severities: list[tuple[str, str, str | None]] = []
    for line in lines[heads[-1] + 1:]:
        if severity := SEVERITY_LINE.match(line):
            severities.append(severity.groups())
            continue
        if column and line.startswith(" " * column):
            # A long value wraps under its column, between its parts without their "·"; a reason has no parts.
            summary[-1] += (" " if ": not checked: " in summary[-1] else " · ") + line.strip()
            continue
        row = SUMMARY_ROW.match(line)
        # Below other rows stand remarks of their own, which do not belong to the value.
        column = row.start(2) if row and row.group(1) == "Dependencies" else 0
        if row and row.group(1) == "Report":
            break
        if row and row.group(1) in SUMMARY_LABELS:
            summary.append(f"{row.group(1)}: {row.group(2)}")
        elif row and row.group(1) == "Fix first" and (first := FIX_FIRST.match(row.group(2))):
            later = first.group(2) or ""
            total = int(first.group(1)) + sum(int(n) for n in re.findall(r"(\d+) P\d", later))
            summary.append(" · ".join([f"Mitigations: {total}", f"{first.group(1)} fix first (P1)",
                                       *([later] if later else [])]))
    return plain_counts(summary, severities) if severities else summary


def plain_counts(summary: list[str], severities: list[tuple[str, str, str | None]]) -> list[str]:
    """The summary with the counts of the coloured severity lines in the form of the plain rows:
    'Findings: 137 · Critical 9 · High 63' and 'Risks: 71 · Critical 3 · High 29'."""
    rows = []
    for row in summary:
        if not row.startswith("Findings: "):
            rows.append(row)
            continue
        findings = [f"{name} {n}" for name, n, _ in severities if int(n)]
        rows.append(" · ".join([row.split(" · ", 1)[0], *findings]))
        risks = [(name, int(n)) for name, _, n in severities if n and int(n)]
        if risks:
            rows.append(" · ".join([f"Risks: {sum(n for _, n in risks)}", *(f"{name} {n}" for name, n in risks)]))
    return rows


def summary_value(summary: list[str], label: str) -> str:
    return next((s.split(": ", 1)[1] for s in summary if s.startswith(f"{label}: ")), "")


def span_seconds(text: str) -> int | None:
    """Seconds of '1h 02m', '16m01s' or '51s'; None for anything else."""
    found = SPAN.match(text)
    if not found or not any(found.groups()):
        return None
    hours, minutes, secs = (int(part or 0) for part in found.groups())
    return hours * 3600 + minutes * 60 + secs


def analyzer_phases(console: Path) -> list[dict]:
    """Name, duration and cost of each phase the analyzer finished, from its console.log;
    after a resume the last end of a phase counts."""
    if not console.is_file():
        return []
    phases: dict[str, dict] = {}
    open_phase = None  # a coloured end whose cost may follow on the indented lines below
    for line in console.read_text(errors="replace").splitlines():
        line = ANSI.sub("", line).rstrip()
        if coloured := PHASE_DONE_COLOURED.match(line):
            text = "  " + (coloured.group(2) or "")
            time, cost = PHASE_TIME.search(text), PHASE_COST.search(text)
            open_phase = phases[coloured.group(1)] = {
                "name": coloured.group(1), "seconds": span_seconds(time.group(1)) if time else None,
                "usd": float(cost.group(1)) if cost else None}
            continue
        if open_phase and line.startswith(" " * 15):
            if open_phase["usd"] is None and (cost := PHASE_COST.search(line)):
                open_phase["usd"] = float(cost.group(1))
            continue
        open_phase = None
        found = PHASE_DONE.match(line)
        if not found:
            continue
        columns = found.group(2).split(" · ", 1)[0].split()
        cost = PHASE_COST.search(found.group(2))
        phases[found.group(1)] = {"name": found.group(1),
                                  "seconds": span_seconds(columns[-1]) if columns else None,
                                  "usd": float(cost.group(1)) if cost else None}
    return list(phases.values())


def paused_at(console: Path) -> tuple[int, int, str] | None:
    """Phase number, total and name where --pause-after stopped the run, from its console.log."""
    try:
        match = PAUSED.search(ANSI.sub("", console.read_text(encoding="utf-8", errors="replace")))
    except OSError:
        return None
    return (int(match.group(1)), int(match.group(2)), match.group(3)) if match else None


def spent_text(console: Path) -> str:
    """'USD 1.23': what a run that stopped spent, from its stop message, else from its phases."""
    try:
        text = ANSI.sub("", console.read_text(encoding="utf-8", errors="replace"))
    except OSError:
        return ""
    if used := USED.findall(text):
        return f"USD {float(used[-1]):.2f}"
    costs = [p["usd"] for p in analyzer_phases(console) if p.get("usd") is not None]
    return f"USD {sum(costs):.2f}" if costs else ""


def verified_findings(report: Path) -> list[dict]:
    """The findings verification.md lists as verified: id, severity and title."""
    if not report.is_file():
        return []
    found: dict[str, dict] = {}
    for line in report.read_text(errors="replace").splitlines():
        row = VERIFIED_ROW.match(line)
        if row and row.group(1) not in found:
            # "**🟠 High → 🔴 Critical**": the rating changed after verification
            severity = " ".join(re.sub(r"[^\w→ ]", "", row.group(3)).split())
            found[row.group(1)] = {"id": row.group(1), "severity": severity,
                                   "title": CONTROL.sub("", row.group(2)).strip()}
    return list(found.values())


def limit_note(report: Path) -> tuple[str, str]:
    """What a limit (exit 3) stopped, from verification.md: the run, or only single tests at their own limit."""
    text = report.read_text(errors="replace") if report.is_file() else ""
    if stopped := re.search(r"^- \*\*Status\*\* Partial · (.+)$", text, re.M):
        return CONTROL.sub("", stopped.group(1)).strip(), "the run ended early; not every finding was tested"
    return "single tests reached a limit", "the run itself was not cut short"


def publish(outdir: Path, dest: Path, slug: str, deliverables: list[str], full: bool = True) -> list[str]:
    """Replace this slug's files in dest with the slugged copies of the run; without full, no reports."""
    dest.mkdir(parents=True, exist_ok=True)
    for old in dest.glob(f"*-{slug}.*"):
        if old.is_file():
            old.unlink()
    copies = {name: name for name in deliverables if f"-{slug}." in name}
    copies.update({src: dst.format(slug=slug) for src, dst in EXTRA_FILES.items()})
    written = []
    for src_name, dst_name in copies.items():
        src = outdir / src_name
        if not full and dst_name.endswith(REPORT_SUFFIXES):
            continue
        if src.is_file() and not src.is_symlink():
            shutil.copyfile(src, dest / dst_name)
            written.append(dst_name)
    return written


def publish_exports(exports: Path, dest: Path, slug: str, names: list[str], full: bool = True) -> list[str]:
    """Copy the run's exports to dest after publish() replaced the slug's files there, diagrams
    into dest/DIAGRAM_DIR in place of the slug's earlier ones; without full, none: all of them
    are reports."""
    diagrams = dest / DIAGRAM_DIR
    for old in diagrams.glob(f"*-{slug}.*"):
        if old.is_file():
            old.unlink()
    written = []
    for name in names:
        src = exports / name
        if f"-{slug}." not in name or "/" in name or (not full and name.endswith(REPORT_SUFFIXES)):
            continue
        if src.is_file() and not src.is_symlink():
            target = diagrams if name.endswith(".svg") else dest
            target.mkdir(exist_ok=True)
            shutil.copyfile(src, target / name)
            written.append(name)
    return written


def docker(*args: str) -> subprocess.CompletedProcess:
    """A docker command whose output is shown only when it fails."""
    return checked("docker", *args)


def checked(*command: str) -> subprocess.CompletedProcess:
    """A command whose output is shown only when it fails."""
    done = subprocess.run(command, text=True, capture_output=True)
    if done.returncode:
        say(paint((done.stderr.strip() or done.stdout.strip())[-2000:], DIM))
        raise subprocess.CalledProcessError(done.returncode, done.args, done.stdout, done.stderr)
    return done


def failure(err: subprocess.CalledProcessError, words: int | None = None) -> str:
    """What a failed command shows: the command, its exit status and, where its output names a
    cause the reader can act on, that cause."""
    text = f"{shlex.join(err.cmd[:words])} failed with exit {err.returncode}"
    if "429 Too Many Requests" in (err.stderr or "") or "toomanyrequests" in (err.stderr or ""):
        text += ("; Docker Hub refused the image pull (429, rate limit for this IP address);"
                 " try again later or on another runner")
    elif "401 Unauthorized: incorrect username or password" in (err.stderr or ""):
        text += ("; Docker Hub refused the credentials in the Docker config (401);"
                 " log in again or run docker logout to pull anonymously")
    return text


def checkout_source(repo: str, commit: str, name: str) -> Path:
    """The target's source at the scanned commit, for the verifier's --source."""
    dest = WORK / "sources" / name / commit
    if dest.is_dir():
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=dest, text=True,
                              capture_output=True).stdout.strip()
        if head == commit:
            return dest
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    git("init", "--quiet", cwd=dest)
    git("fetch", "--quiet", "--depth", "1", repo, commit, cwd=dest)
    git("checkout", "--quiet", "--detach", "FETCH_HEAD", cwd=dest)
    return dest


def account_options(app: dict) -> tuple[dict[str, str], list[str]]:
    """Verifier options for the app's test accounts, and the variables with their passwords.

    The passwords are the target's public seed data. They reach the verifier's
    container only as environment variables, never on a command line, in
    run-verification-*.json or in a commit message.
    """
    env, options = {}, []
    for number, account in enumerate(app.get("accounts", []), 1):
        var = f"SUITE_ACCOUNT_{number}_PASSWORD"
        env[var] = account["password"]
        options += ["--account", f"{account['user']}={var}"]
    if admin := app.get("admin"):
        env["SUITE_ADMIN_PASSWORD"] = admin["password"]
        options += ["--admin-account", f"{admin['user']}=SUITE_ADMIN_PASSWORD"]
    return env, options


def write_scope(outdir: Path, url: str, marker: dict | None, name: str, depth: str,
                web_storage: list[dict] | None = None) -> Path:
    """The verifier's scope for one run: only the app, only for VERIFY_WINDOW.

    JSON is valid YAML. The file holds the marker token, which the model never
    sees, so only its owner may read it.
    """
    start = now()
    stamp = "%Y-%m-%dT%H:%M:%SZ"
    scope = {
        "schema_version": 1,
        "base_url": url,
        "window": {"from": (start - dt.timedelta(minutes=5)).strftime(stamp),
                   "until": (start + VERIFY_WINDOW).strftime(stamp)},
        "owner": {"name": "appsec-analyzer-test suite", "reference": f"{name} {depth}"},
        "environment": "local",
        "notes": "Disposable container started by run-suite.py and removed after the run.",
    }
    if marker:
        scope["marker_file"] = marker
    if web_storage:
        scope["web_storage"] = web_storage  # the verifier fills in {token}, so no token is written here
    path = outdir / "scope.yaml"
    path.touch(mode=0o600)
    path.write_text(json.dumps(scope, indent=2) + "\n")
    return path


def verifier_summary(console: Path) -> list[str]:
    """The Verdicts and Run rows of the verifier's closing block in console.log."""
    if not console.is_file():
        return []
    rows, open_row = [], False
    lines = [ANSI.sub("", line).rstrip() for line in console.read_text(errors="replace").splitlines()]
    ends = [i for i, line in enumerate(lines) if VERIFIER_END.match(line)]
    if ends:
        took = VERIFIER_END.match(lines[ends[-1]]).group(1)
        for line in lines[ends[-1] + 1:]:
            if row := VERIFIER_COLOURED_ROW.match(line):
                if row.group(1) in ("Usage", "Cost"):
                    used = COST_FIRST.sub(r"\4 · $\1 of $\2\3", row.group(2))
                    rows.append("Run: " + " · ".join([*([took] if took else []), used]))
                else:  # "Findings" holds only the total, the verdicts follow
                    rows.append("Verdicts: " + (row.group(2) if row.group(1) == "Verdicts" else ""))
            elif open_row and line.startswith(" " * 15):
                # Each verdict has a line of its own; a long usage wraps between its parts.
                text = VERDICT_COUNT.sub(r"\2 \1", line.strip())
                rows[-1] += text if rows[-1].endswith(": ") else " · " + text
                continue
            open_row = bool(row)
        return rows
    for line in lines:
        row = VERIFIER_ROW.match(line)
        if row:
            rows.append(f"{row.group(1)}: {row.group(2).strip()}")
        elif open_row and line.startswith(" " * 15):
            rows[-1] += " " + line.strip()  # a long value wraps under its column
            continue
        open_row = bool(row)
    return rows


def unique_object(items: list[tuple[str, object]]) -> dict:
    data = dict(items)
    if len(data) != len(items):
        raise ValueError("duplicate JSON key")
    return data


def finding_number(value: object) -> int:
    found = re.fullmatch(r"[TFtf]-([0-9]{1,9})", value) if isinstance(value, str) else None
    if not found:
        raise ValueError("invalid finding ID")
    return int(found.group(1))


def build_match(value: object) -> str:
    return value if value in ("match", "mismatch") else "unknown"


def target_summary(target: dict) -> dict:
    """Build match, environment and only the origin of the tested URL."""
    result = {"build_match": build_match(target.get("build_match"))}
    environment = target.get("environment")
    if isinstance(environment, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._ /-]{0,63}", environment):
        result["environment"] = environment
    try:
        parts = urlsplit(target["base_url"]) if isinstance(target.get("base_url"), str) else None
        port = parts.port if parts else None
    except ValueError:
        parts = None
    if parts and parts.scheme in ("http", "https") and parts.hostname \
            and re.fullmatch(r"[a-z0-9._:-]+", parts.hostname):
        host = f"[{parts.hostname}]" if ":" in parts.hostname else parts.hostname
        result["origin"] = f"{parts.scheme}://{host}{f':{port}' if port is not None else ''}"
    return result


def review_evidence(export: Path, assessment: Path) -> dict:
    """The review context of the analyzer's examples/workflow-runner: each finding's verdict and
    tested build, bound to the assessment by its SHA-256. ValueError when the export does not fit."""
    with export.open("rb") as fh:
        raw = fh.read(EXPORT_LIMIT + 1)
    if len(raw) > EXPORT_LIMIT:
        raise ValueError("the export exceeds 4 MiB")
    document = json.loads(raw, object_pairs_hook=unique_object)
    meta = document.get("meta") if isinstance(document, dict) else None
    rows = document.get("annotations") if isinstance(document, dict) else None
    if not isinstance(meta, dict) or type(meta.get("schema_version")) is not int \
            or meta["schema_version"] != 1 or not isinstance(rows, list) or len(rows) > EXPORT_ROWS:
        raise ValueError(f"not an annotations export with at most {EXPORT_ROWS} rows")
    text = assessment.read_bytes()
    digest = hashlib.sha256(text).hexdigest()
    if meta.get("source_assessment_sha256") != digest:
        raise ValueError("the export's checksum does not match the assessment")
    target = meta.get("target")
    if target is not None and not isinstance(target, dict):
        raise ValueError("invalid target metadata")
    target = target_summary(target or {})
    findings = {finding_number(i): i for i in FINDING_ID.findall(text.decode("utf-8", "replace"))}
    annotations = []
    for row in rows:
        if not isinstance(row, dict) or row.get("verdict") not in VERDICTS:
            raise ValueError("a row has an unsupported verdict")
        identifier = findings.get(finding_number(row.get("finding_id")))
        if identifier is None:
            raise ValueError("a row names a finding outside the assessment")
        retained, tested = row.get("retained", False), row.get("tested_build")
        if type(retained) is not bool or (tested is not None and not isinstance(tested, dict)):
            raise ValueError("a row has invalid build metadata")
        # A retained row can come from an older run and must not inherit the latest build match.
        match = tested.get("build_match") if tested else None
        if match is None and not retained:
            match = target["build_match"]
        annotations.append({"finding_id": identifier, "verdict": row["verdict"],
                            "tested_build_match": build_match(match), "retained": retained})
    return {"schema_version": 1, "assessment_sha256": digest, "target": target,
            "annotations": annotations}


PARTIAL_PREFIX = "verify-"  # under an assessment's results: a verification of selected findings or another verifier branch


def publish_verification(outdir: Path, dest: Path, slug: str, full: bool = True) -> list[str]:
    """Replace this slug's verifier files in dest with those of the run; without full, no reports."""
    dest.mkdir(parents=True, exist_ok=True)
    for pattern in (f"verification-{slug}.*", f"console-verification-{slug}.log",
                    f"run-verification-{slug}.json", f"*-{slug}.annotated.*"):
        for old in dest.glob(pattern):
            if old.is_file():
                old.unlink()
    copies = {src: dst.format(slug=slug) for src, dst in VERIFIER_FILES.items()}
    copies.update({p.name: p.name for p in outdir.glob(f"*-{slug}.annotated.*")})
    written = []
    for src_name, dst_name in copies.items():
        src = outdir / src_name
        if not full and dst_name.endswith(REPORT_SUFFIXES):
            continue
        if src.is_file() and not src.is_symlink():
            shutil.copyfile(src, dest / dst_name)
            written.append(dst_name)
    return written


def publish_combined(outdir: Path, dest: Path, slug: str, full: bool = True) -> int:
    """Replace the combined report beside the assessment with the run's; without one, remove it, since it
    would lack this run. Returns the number of files copied."""
    combined, target = outdir / COMBINED_FILE, dest / f"appsec-assessment-{slug}.combined.html"
    target.unlink(missing_ok=True)
    if not full or combined.is_symlink() or not combined.is_file():
        return 0
    shutil.copyfile(combined, target)
    return 1


def manifests(run: Path, slug: str) -> tuple[Path, Path]:
    """Where a run keeps the manifests of its assessment and its verification. Each is written
    only when its part completed, so they mark what --publish may publish."""
    return (run / "assessment" / f"run-{slug}.json",
            run / "verification" / f"run-verification-{slug}.json")


def publishable_run(name: str, depth: str) -> Path | None:
    """The newest run of this scan with a complete assessment or verification."""
    runs = WORK / "runs" / name / depth
    candidates = sorted((p for p in runs.iterdir() if p.is_dir()), reverse=True) if runs.is_dir() else []
    slug = f"{name}-{depth}"
    return next((run for run in candidates if any(m.is_file() for m in manifests(run, slug))), None)


def reviewable_run(name: str, depth: str) -> Path | None:
    """The newest run of this scan with a complete assessment, for --review."""
    runs = WORK / "runs" / name / depth
    candidates = sorted((p for p in runs.iterdir() if p.is_dir()), reverse=True) if runs.is_dir() else []
    return next((run for run in candidates if manifests(run, f"{name}-{depth}")[0].is_file()), None)


def tested_assessment(verification: Path, name: str, depth: str) -> tuple[Path | None, Path]:
    """For a run with only a verification: the complete assessment in another run under .work it
    tested, published with it, and its results directory; or None and the directory of the
    assessment in results/ that --verify-only tested."""
    slug = f"{name}-{depth}"
    tested = json.loads(verification.read_text())["assessment"]
    path = Path(os.path.normpath(ROOT / tested)) if isinstance(tested, str) else None
    if path and path.parent.name == "assessment" and path.parent.parent.parent == WORK / "runs" / name / depth:
        run = path.parent.parent
        manifest = manifests(run, slug)[0]
        if manifest.is_file():
            data = json.loads(manifest.read_text())
            return manifest, result_dir(name, depth, run, data["analyzer"], data.get("profile", PLAIN_PROFILE))
    base = RESULTS / name / depth
    if not path or path.parent.parent != base or not (path.parent / f"run-{slug}.json").is_file():
        raise ValueError(f"{shown(verification)} tested no complete assessment in {shown(WORK / 'runs')}/ "
                         f"or {shown(base)}/")
    return None, path.parent


def publish_run(run: Path, name: str, depth: str) -> tuple[str, int, Path]:
    """Copy the complete parts of a run to its own directory under results/<target>/<depth>/
    and commit only that directory.

    Returns the short commit, or '' when results/ held the same files already, the number
    of files copied and the directory. A run with an assessment gets a directory named after
    its time, analyzer branch and commit, so publishing it again replaces the same files; a
    run with only a verification goes to the directory of the assessment it tested. Analyzer branches
    other than dev, dev-X.Y and main publish no HTML, Markdown or diagrams.
    """
    slug = f"{name}-{depth}"
    assessment, verification = manifests(run, slug)
    subject, body, count = "", [], 0
    if assessment.is_file():
        manifest = json.loads(assessment.read_text())
        dest = result_dir(name, depth, run, manifest["analyzer"], manifest.get("profile", PLAIN_PROFILE))
    elif verification.is_file():
        tested, dest = tested_assessment(verification, name, depth)
        if tested:  # a verification after --resume: its assessment is in the run before it
            assessment, manifest = tested, json.loads(tested.read_text())
    else:
        raise ValueError(f"{shown(run)} has no complete assessment or verification")
    branch = analyzer_of(assessment.parent if assessment.is_file() else dest, slug).get("branch")
    full = FULL_BRANCH.fullmatch(branch or "") is not None
    if assessment.is_file():
        count += len(publish(assessment.parent, dest, slug, manifest["deliverables"], full)) + 1
        count += len(publish_exports(assessment.parent.parent / EXPORT_DIR, dest, slug,
                                     manifest.get("exports", []), full))
        shutil.copyfile(assessment, dest / assessment.name)
        analyzer, target = manifest["analyzer"], manifest["target"]
        profile = manifest.get("profile", PLAIN_PROFILE)
        subject = (f"{name} {depth} ({analyzer['branch']} {analyzer['commit'][:8]}"
                   f"{'' if profile == PLAIN_PROFILE else ', ' + profile}): "
                   f"{summary_value(manifest['summary'], 'Findings') or 'complete'}")
        body += [*manifest["summary"], "",
                 f"Analyzer: {analyzer['version']} ({analyzer['commit']})",
                 f"Target: {target['repo']} @ {target['commit'] or 'unknown commit'}",
                 f"Depth: {depth}, budget USD {manifest['budget_usd']}, profile {manifest['profile']}"]
    if verification.is_file():
        manifest = json.loads(verification.read_text())
        # A verification of selected findings, or by a verifier branch other than dev, dev-X.Y and main, is no
        # replacement for the full one of its assessment: it goes beside it.
        selection = manifest.get("selection")
        trial = not FULL_VERIFIER_BRANCH.fullmatch(manifest["verifier"]["branch"])
        vdest = dest / f"{PARTIAL_PREFIX}{run.name}" if selection or trial else dest
        count += len(publish_verification(verification.parent, vdest, slug, full)) + 1
        shutil.copyfile(verification, vdest / verification.name)
        if not trial:
            count += publish_combined(verification.parent, dest, slug, full)
        verifier = manifest["verifier"]
        verdicts = summary_value(manifest["summary"], "Verdicts")
        if subject:
            subject += f" · {verdicts.split(' · ')[0]}" if verdicts else ""
        else:
            subject = (f"{name} {depth} verification{' of ' + selection if selection else ''} "
                       f"({verifier['branch']} {verifier['commit'][:8]}): {verdicts or 'complete'}")
        body += ([""] if body else []) + [
            *manifest["summary"], "",
            f"Verifier: {verifier['version']} ({verifier['commit']}), {verifier['mode']}",
            f"App: {manifest['app']['image']}",
            f"Assessment: {manifest['assessment']}, target @ {manifest['target']['commit'] or 'unknown commit'}",
            f"Cost limit USD {manifest['cost_limit_usd']:g}, profile {manifest['profile']}"]
    body += ["", f"Results: {shown(vdest if verification.is_file() else dest)}/"]
    files = f":(glob){dest.relative_to(ROOT)}/**/*-{slug}.*"  # with DIAGRAM_DIR
    git("add", "--all", "--", files, cwd=ROOT)
    sha = ""
    if subprocess.run(["git", "diff", "--cached", "--quiet", "--", files], cwd=ROOT).returncode:
        git("commit", "--quiet", "-m", subject, "-m", "\n".join(body), "--", files, cwd=ROOT)
        sha = git("rev-parse", "--short", "HEAD", cwd=ROOT)
    (run / PUBLISHED_FILE).write_text((sha or "unchanged") + "\n")
    return sha, count, dest if assessment.is_file() or not verification.is_file() else vdest


class MissingOption(Exception):
    """The analyzer branch does not have an option this run needs."""


class Suite:
    def __init__(self, suite: dict, branch: str, container: bool, steps: Steps,
                 profile: str | None = None) -> None:
        self.suite = suite
        self.cfg = suite["analyzer"]
        self.branch = branch
        self.profile = profile or self.cfg["profile"]
        steps.begin("Analyzer", f"{branch}: fetching the branch from {self.cfg['checkout']}")
        isolate_work_dir()
        self.clone = prepare_clone("analyzer", self.cfg, branch)
        self.commit = git("rev-parse", "HEAD", cwd=self.clone)
        if container:
            steps.update(f"{branch} {self.commit[:8]}: building its container image; "
                         "the first build takes a few minutes")
        self.image = build_image(self.clone, self.commit) if container else None
        self.user = container_user() if container else None
        self.local = False  # App.probe: without a verifier, the analyzer's image probes the app
        self.rerun = (f"./run-suite.py{' --container' if container else ''} --analyzer {branch}"
                      + (f" --profile {self.profile}" if self.profile != self.cfg["profile"] else ""))
        # FORCE_COLOR keeps the colours in console.log when stdout is no terminal. NO_COLOR
        # would win over it and leave the published log without colours, so it stays out.
        self.env = {**{k: v for k, v in os.environ.items() if k != "NO_COLOR"},
                    "PYTHONPATH": str(self.clone), "FORCE_COLOR": "1"}
        self.version = self.analyzer("--version", capture=True).stdout.strip()
        # Older branches do not have it: said here, not by a scan that fails.
        if suite.get("sca") and not re.search(r"--sca\b", self.analyzer("assess", "--help", capture=True).stdout):
            raise MissingOption(f"{branch} {self.commit[:8]} has no dependency check (assess --sca); "
                                "take a newer branch or leave out --sca")
        steps.end(True, " · ".join(filter(None, (branch, self.version.removeprefix("appsec-analyzer "),
                                                 self.image, steps.elapsed()))))

    def command(self, args: list[str] | tuple[str, ...], mount: Path | None = None,
                network: str | None = None, container_name: str | None = None,
                tty: bool = False) -> list[str]:
        """The analyzer command, run from the clone or in its container image; a named
        container can be stopped from outside. tty gives the container a terminal, so that the
        analyzer draws its live status line, as it does when it runs locally in one."""
        if not self.image:
            return [self.cfg["python"], "-m", "appsec_analyzer", *args]
        # The rights from the analyzer's docs/container.md. The container sees only
        # the directory of its run, under the same path, so paths in args hold.
        run = ["docker", "run", "--rm", "--user", self.user, "--cap-drop", "ALL",
               "--security-opt", "no-new-privileges", "--env", "FORCE_COLOR=1", *container_tz(),
               *(f"--env={name}" for name in CONTAINER_CREDENTIALS.get(self.profile, ())
                 if os.environ.get(name))]
        if mount:
            run += ["--volume", f"{mount}:{mount}"]
        if network:
            run += ["--network", network]
        if container_name:
            run += ["--name", container_name]
        if tty:
            run.append("--tty")
        return [*run, self.image, *args]

    def analyzer(self, *args: str, capture: bool = False,
                 mount: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(self.command(args, mount), cwd=self.clone, env=self.env, text=True,
                              stdout=subprocess.PIPE if capture else None)

    def export(self, outdir: Path, run_dir: Path, slug: str) -> tuple[list[str], list[str]]:
        """EXPORT_FORMATS of the complete assessment in outdir, into run_dir/EXPORT_DIR, each file
        named with the slug as the deliverables are; (file names, one line per failed format).

        export writes only to a new directory outside Git checkouts. The container sees only
        run_dir, so it writes there; locally .work is a Git repository, so a temporary directory
        takes it."""
        exports = run_dir / EXPORT_DIR
        shutil.rmtree(exports, ignore_errors=True)  # of an earlier export of a resumed run
        exports.mkdir()
        names, failures = [], []
        with tempfile.TemporaryDirectory(prefix="appsec-suite-export-") as tmp:
            parent = run_dir if self.image else Path(tmp)
            for fmt in EXPORT_FORMATS:
                work = parent / f".export-{fmt}"
                shutil.rmtree(work, ignore_errors=True)
                done = subprocess.run(
                    self.command(["export", "--assessment", str(outdir), "--output", str(work),
                                  "--formats", fmt], run_dir),
                    cwd=self.clone, env=self.env, text=True, capture_output=True)
                if done.returncode:
                    last = (done.stderr.strip().splitlines() or [exit_text(done.returncode)])[-1]
                    failures.append(f"{fmt}: {CONTROL.sub('', ANSI.sub('', last))}")
                    shutil.rmtree(work, ignore_errors=True)
                    continue
                # Newer analyzers put the diagrams into the export's DIAGRAM_DIR, older ones next to the rest.
                found = [*work.iterdir(), *(work / DIAGRAM_DIR).glob("*")]
                for path in sorted((p for p in found if p.is_file() and not p.is_symlink()), key=lambda p: p.name):
                    name = path.name
                    if f"-{slug}." not in name:
                        rest = name.removeprefix("appsec-assessment.")
                        name = f"appsec-assessment-{slug}.{rest}"
                    shutil.move(path, exports / name)
                    names.append(name)
                shutil.rmtree(work, ignore_errors=True)
        return names, failures

    def run(self, name: str, depth: str, resume: bool, dry_run: bool, steps: Steps,
            verifier: Verifier | None = None, app: App | None = None, pause_after: str | None = None,
            quiet: bool = False, tick=None) -> Outcome:
        """One assessment. Quiet, the analyzer writes its console to OUTPUT_FILE in the run directory
        instead of to this terminal, and a progress file next to it; tick(progress file) runs while
        it works."""
        target = self.suite["targets"][name]
        # The app of a run with the verifier also serves the analyzer's HTTPS check, from its container.
        app = app if self.image and not dry_run else None
        limit = budget(self.suite, name, depth)
        slug = f"{name}-{depth}"

        run_dir = latest_run(name, depth, self.branch, self.profile) if resume else new_run_dir(name, depth)
        if not run_dir:
            steps.begin("Assessment")
            steps.end(False, "no earlier run to resume")
            return Outcome(name, depth, "skipped", "(no earlier run)")
        outdir = run_dir / "assessment"
        # The analyzer clones the latest commit of the default branch itself.
        args = ["assess", "--repo", target["repo"], "--output", str(outdir),
                "--profile", self.profile, "--assessment-depth", depth,
                "--budget", str(limit), "--non-interactive", "--console-log", "color",
                "--slug", slug, *self.cfg.get("args", []), *target.get("args", [])]
        if self.suite.get("sca"):
            args.append("--sca")
        if app:
            args += ["--base-url", app.service_url, "--expected-exposure", "internal"]
        if resume:
            args.append("--resume")
        if pause_after:
            args += ["--pause-after", pause_after]
        output = run_dir / OUTPUT_FILE if quiet else None
        if output:
            args += ["--progress-file", str(run_dir / PROGRESS_FILE)]
        command = paint(wrapped(shown("appsec-analyzer " + shlex.join(args))), DIM)

        if dry_run:
            steps.begin("Preflight", "appsec-analyzer preflight (no model calls)", output_follows=True)
            say(f"  {' ' * LABEL_WIDTH} {command}")
            say()
            check = self.analyzer("preflight", "--repo", target["repo"],
                                  "--profile", self.profile,
                                  "--assessment-depth", depth, "--budget", str(limit))
            say()
            steps.end(check.returncode == 0, f"exit {check.returncode}")
            if check.returncode:
                return Outcome(name, depth, "failed", f"(preflight exit {check.returncode})")
            return Outcome(name, depth, "dry run")

        if app:
            steps.begin("App", f"starting {app.cfg['compose']}")
            if problem := app.check():
                steps.end(False, problem)
                return Outcome(name, depth, "failed", "(compose file)")
            status = app.start(verifier or self)
            steps.end(True, f"{app.short_image} · answered {status} · the analyzer reaches it at "
                            f"{app.service_url} · {steps.elapsed()}")
        verb = "resuming" if resume else "running"
        steps.begin("Assessment", f"{verb}, working files in {shown(outdir)}", output_follows=True)
        if not output:
            say(f"  {' ' * LABEL_WIDTH} {command}")
            say()
        run_dir.mkdir(parents=True, exist_ok=True)
        (run_dir / BRANCH_FILE).write_text(self.branch + "\n")
        (run_dir / PROFILE_FILE).write_text(self.profile + "\n")
        started = now()
        minutes = scan_minutes(self.suite, name, depth)
        container = f"appsec-suite-{secrets.token_hex(4)}" if self.image else None
        with open(output, "w") if output else contextlib.nullcontext() as out:
            proc = subprocess.Popen(self.command(args, mount=run_dir, network=app.network if app else None,
                                                 container_name=container, tty=TTY and not out),
                                    cwd=self.clone, env=self.env, stdout=out,
                                    stderr=subprocess.STDOUT if out else None)
            try:
                code, timed_out = watch(proc, minutes * 60, container,
                                        (lambda: tick(run_dir / PROGRESS_FILE)) if tick else None)
            except KeyboardInterrupt:
                proc.wait()  # the analyzer got the interrupt too and stops on its own
                raise
        finished = now()
        seconds = round((finished - started).total_seconds())
        if not output:
            say()
        paused = code == PAUSED_EXIT and bool(pause_after) and not timed_out
        steps.end(code == 0 and not timed_out or paused,
                  (f"stopped after {duration(seconds)}, its limit is {minutes:g} minutes" if timed_out
                   else f"{exit_text(code)} after {duration(seconds)}")
                  + (" · paused as --pause-after asked" if paused else ""))
        failed = Outcome(name, depth, "failed", seconds=seconds, run_dir=run_dir,
                         cost=spent_text(outdir / "console.log"),
                         notes=[("Files", shown(outdir)),
                                ("Continue", f"{self.rerun} --resume {name} --depth {depth}")])
        if paused:
            stop = paused_at(outdir / "console.log")
            failed.status = "paused"
            failed.detail = f"after phase {stop[0]}/{stop[1]} {stop[2]}" if stop else f"after {pause_after}"
            failed.phases = analyzer_phases(outdir / "console.log")
            return failed
        if timed_out:
            failed.status = "timed out"
            failed.detail = f"(still running after {minutes:g} minutes; stopped)"
            return failed
        if code != 0:
            failed.detail = f"({exit_text(code)})"
            return failed

        steps.begin("Check results")
        listing = self.analyzer("results", "--output", str(outdir), capture=True, mount=run_dir)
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

        steps.begin("Exports", ", ".join(EXPORT_FORMATS))
        exports, failures = self.export(outdir, run_dir, slug)
        # A failed export leaves the assessment complete: it is shown, not a failed scan.
        steps.end(not failures, " · ".join([f"{len(exports)} files", *failures]))

        summary = closing_summary(outdir / "console.log")
        phases = analyzer_phases(outdir / "console.log")
        manifest = {
            "target": {"name": name, "repo": target["repo"], "branch": branch, "commit": commit},
            "depth": depth,
            "analyzer": {"branch": self.branch, "commit": self.commit,
                         "version": self.version, "image": self.image},
            "app": {"compose": app.cfg["compose"], "image": app.image} if app else None,
            "budget_usd": limit,
            "profile": self.profile,
            "sca": bool(self.suite.get("sca")),
            "command": ["appsec-analyzer", *args],
            "started": started.isoformat(timespec="seconds"),
            "finished": finished.isoformat(timespec="seconds"),
            "duration_seconds": seconds,
            "run_id": results.get("run_id"),
            "summary": summary,
            "phases": phases,
            "deliverables": deliverables,
            "exports": exports,
        }
        # Written last: it marks the assessment as complete for --publish.
        manifests(run_dir, slug)[0].write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        cost = USD.search(summary_value(summary, "Cost"))
        report = outdir / f"appsec-assessment-{slug}.html"
        if not report.is_file():
            report = outdir / f"appsec-assessment-{slug}.md"
        return Outcome(name, depth, "complete", findings=summary_value(summary, "Findings"),
                       cost=f"USD {cost.group(1)}" if cost else "", seconds=seconds, run_dir=run_dir,
                       summary=summary, phases=phases,
                       files=[("Report", shown(report)), ("Console", shown(outdir / "console.log"))])


def watch(proc: subprocess.Popen, limit: float, container: str | None = None,
          tick=None) -> tuple[int, bool]:
    """Wait for the scan; (exit code, whether it ran past limit seconds and was stopped).

    tick runs about ten times a second while the scan works. Past the limit the scan gets an
    interrupt, as from Ctrl-C, so it ends on its own and keeps its finished steps; after
    STOP_GRACE seconds it is killed. A container gets both through Docker by its name."""
    deadline = time.monotonic() + limit
    while True:
        try:
            return proc.wait(timeout=min(0.1 if tick else 5, max(deadline - time.monotonic(), 0.01))), False
        except subprocess.TimeoutExpired:
            if tick:
                tick()
            if time.monotonic() >= deadline:
                break
    signal_scan(proc, container, "INT")
    try:
        return proc.wait(timeout=STOP_GRACE), True
    except subprocess.TimeoutExpired:
        signal_scan(proc, container, "KILL")
        return proc.wait(), True


def signal_scan(proc: subprocess.Popen, container: str | None, name: str) -> None:
    if container:
        subprocess.run(["docker", "kill", "--signal", name, container],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if name == "KILL" or not container:
        with contextlib.suppress(ProcessLookupError):
            proc.send_signal(getattr(signal, "SIG" + name))


class App:
    """A target application in Docker, from its compose file under apps/.

    The compose file publishes no port. The verifier and apps/probe.py run in
    the network namespace of the app's container and reach it on 127.0.0.1:
    no other host can reach the intentionally vulnerable application, and it
    can reach the verifier's loopback listener for SSRF proofs. The analyzer's
    HTTPS check refuses loopback addresses, so during an assessment its container
    joins the app's network instead and uses the service name.

    With publish (--local-verifier) the suite adds a compose file of its own that
    publishes the port on a free port of this machine's 127.0.0.1, never on
    another interface. The verifier and apps/probe.py then run on this machine;
    the app cannot reach their loopback, so SSRF and out-of-band proofs fail.
    """

    def __init__(self, name: str, cfg: dict, publish: bool = False) -> None:
        self.cfg = cfg
        self.base = ["compose", "--project-name", f"appsec-suite-{name}",
                     "--file", str(ROOT / cfg["compose"])]
        self.compose = list(self.base)
        self.publish = publish
        if publish:
            override = WORK / "apps" / f"{name}-publish.yaml"
            override.parent.mkdir(parents=True, exist_ok=True)
            # JSON is valid YAML. "127.0.0.1::PORT": a free host port, on loopback only.
            override.write_text(json.dumps({"services": {cfg["service"]: {
                "ports": [f"127.0.0.1::{cfg['port']}"]}}}, indent=2) + "\n")
            self.compose += ["--file", str(override)]
        self.url = f"http://127.0.0.1:{cfg['port']}"
        self.service_url = f"http://{cfg['service']}:{cfg['port']}"
        self.network = ""
        self.container = ""
        self.image = ""
        self.labels: dict[str, str] = {}

    @property
    def short_image(self) -> str:
        """The image without its digest, for the console."""
        return self.image.split("@")[0]

    def check(self) -> str:
        """Why the compose file must not start, or '' when it may; without the suite's own port."""
        config = json.loads(docker(*self.base, "config", "--format", "json").stdout)
        services = config.get("services", {})
        if self.cfg["service"] not in services:
            return f"no service {self.cfg['service']} in {self.cfg['compose']}"
        for name, service in services.items():
            if service.get("ports"):
                return f"{self.cfg['compose']}: service {name} publishes ports"
            if service.get("network_mode") == "host" or service.get("privileged"):
                return f"{self.cfg['compose']}: service {name} uses the host network or privileged mode"
        return ""

    def up(self) -> None:
        self.down()  # a container left by an interrupted run would keep its state
        docker(*self.compose, "up", "--detach", "--quiet-pull", "--wait", "--wait-timeout", "600")
        self.container = docker(*self.compose, "ps", "--quiet", self.cfg["service"]).stdout.strip()
        info = json.loads(docker("inspect", "--format", "{{json .}}", self.container).stdout)
        self.image = info["Config"].get("Image", "")
        self.labels = info["Config"].get("Labels") or {}
        self.network = next(iter(info["NetworkSettings"]["Networks"]), "")
        if self.publish:  # "127.0.0.1:49153"
            address = docker(*self.compose, "port", self.cfg["service"], str(self.cfg["port"])).stdout
            self.url = f"http://127.0.0.1:{address.split()[0].rpartition(':')[2]}"

    def start(self, verifier: Verifier | Suite) -> str:
        """Start the app and wait until its ready path answers; the HTTP status it answered with,
        or '' when it runs already."""
        if self.container:
            return ""
        self.up()
        answer = self.probe(verifier, "wait", self.url + self.cfg.get("ready", "/"), "300")
        return answer.stdout.split()[-1]  # probe.py prints "URL answered STATUS"

    def down(self) -> None:
        subprocess.run(["docker", *self.compose, "down", "--volumes", "--remove-orphans",
                        "--timeout", "5"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def probe(self, verifier: Verifier | Suite, *args: str) -> subprocess.CompletedProcess:
        """apps/probe.py with the verifier image's Python, in the app's network namespace;
        for a local verifier with this Python, against the published port. With --with-base-url
        no verifier runs, and the analyzer's image, which has Python too, takes its place."""
        if verifier.local:
            return checked(sys.executable, "-I", str(APPS / "probe.py"), *args)
        return docker("run", "--rm", "--network", f"container:{self.container}",
                      "--user", verifier.user, "--cap-drop", "ALL",
                      "--security-opt", "no-new-privileges",
                      "--volume", f"{APPS / 'probe.py'}:/probe.py:ro",
                      "--entrypoint", "python3", verifier.image, "-I", "/probe.py", *args)

    def place_marker(self, path: str) -> dict:
        """A file with a random token at path in the app's container, for path-traversal proofs."""
        token = secrets.token_hex(16)
        with tempfile.TemporaryDirectory() as tmp:
            marker = Path(tmp) / "marker"
            marker.write_text(token)
            marker.chmod(0o644)  # the app reads it under its own user
            docker("cp", str(marker), f"{self.container}:{path}")
        return {"path": path, "content": token}


class Verifier:
    """appsec-verifier against a target app in Docker: in its own container image, or with
    local (--local-verifier) from a venv on this machine, where its proof browser takes
    screenshots and HTTP images and confirms XSS findings."""

    def __init__(self, suite: dict, branch: str, steps: Steps, local: bool = False) -> None:
        self.suite = suite
        self.cfg = suite["verifier"]
        self.branch = branch
        self.local = local
        checkout = verifier_checkout(self.cfg, branch)
        steps.begin("Verifier", f"{branch}: fetching the branch from {checkout}")
        isolate_work_dir()
        self.clone = prepare_clone("verifier", {"checkout": checkout}, branch)
        self.commit = git("rev-parse", "HEAD", cwd=self.clone)
        self.image = self.user = self.venv = None
        if local:
            steps.update(f"{branch} {self.commit[:8]}: installing it into a venv from "
                         "requirements.lock; the first install takes a few minutes")
            self.venv = prepare_venv(self.clone, self.commit)
            self.version = checked(str(self.venv / "bin" / "appsec-verifier"), "--version").stdout.strip()
        else:
            steps.update(f"{branch} {self.commit[:8]}: building its container image; "
                         "the first build takes a few minutes")
            self.image = build_image(self.clone, self.commit, "appsec-verifier-suite", verifier_root(self.clone))
            self.user = container_user()
            self.version = docker("run", "--rm", self.image, "--version").stdout.strip()
        steps.end(True, f"{branch} · {self.version} · {self.image or shown(self.venv)} · {steps.elapsed()}")

    def intrusive(self, name: str) -> bool:
        """Whether verify may send write requests: [verifier] intrusive, which an app can override."""
        app = self.suite["targets"][name].get("app", {})
        return app.get("intrusive", self.cfg.get("intrusive", False)) is True

    def command(self, args: list[str], app: App, mounts: list[tuple[Path, bool]],
                env_names: list[str], tty: bool = False) -> list[str]:
        """The verifier command in its image, inside the app's network namespace; tty gives the
        container a terminal, as for the analyzer.

        The rights as for the analyzer's container. The container sees the
        target's results and source read-only and its own output directory, each
        under the same path, so paths in args hold. A local verifier runs from its venv.
        """
        if self.local:
            return [str(self.venv / "bin" / "appsec-verifier"), *args]
        names = [n for n in CREDENTIALS if os.environ.get(n)] + env_names
        run = ["docker", "run", "--rm", "--network", f"container:{app.container}",
               "--user", self.user, "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
               "--env", "FORCE_COLOR=1", *container_tz(), *(f"--env={name}" for name in names)]
        for path, read_only in mounts:
            run += ["--volume", f"{path}:{path}{':ro' if read_only else ''}"]
        if tty:
            run.append("--tty")
        return [*run, self.image, *args]

    def review_context(self, outdir: Path, assessment: Path) -> str:
        """Export the verdicts for AppSec Analyzer and make the review context of them, as the
        analyzer's examples/workflow-runner does after its verify step. '' when both files are
        written, otherwise why not; the verification counts either way."""
        args = ["export", "--verification", "verification.yaml", "--output", EXPORT_FILE]
        if self.local:
            command = [str(self.venv / "bin" / "appsec-verifier"), *args]
        else:  # export contacts nothing, so no network at all
            command = ["docker", "run", "--rm", "--network", "none", "--user", self.user,
                       "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
                       "--volume", f"{outdir}:{outdir}", "--workdir", str(outdir), self.image, *args]
        try:
            done = subprocess.run(command, cwd=outdir, text=True, capture_output=True,
                                  stdin=subprocess.DEVNULL, timeout=300)
        except (OSError, subprocess.SubprocessError) as error:
            return f"appsec-verifier export did not run: {error}"
        if done.returncode or not (outdir / EXPORT_FILE).is_file():
            say(paint((done.stderr.strip() or done.stdout.strip())[-2000:], DIM))
            return f"appsec-verifier export failed ({exit_text(done.returncode)})"
        try:
            evidence = review_evidence(outdir / EXPORT_FILE, assessment)
        except (OSError, ValueError, RecursionError) as error:
            return f"no review context: {error}"
        (outdir / EVIDENCE_FILE).write_text(json.dumps(evidence, indent=2) + "\n")
        return ""

    def analysis(self, outdir: Path) -> str:
        """Save what `appsec-verifier analyze-run --reasons` prints for the run as ANALYSIS_FILE,
        for a later look at what the verifier refused and why. A verifier branch without
        --reasons gets the analysis without them. '' when the file is written, otherwise why
        not; the verification counts either way."""
        for extra in (["--reasons"], []):
            args = ["analyze-run", ".", *extra]
            if self.local:
                command = [str(self.venv / "bin" / "appsec-verifier"), *args]
            else:  # the analysis reads the run's files and contacts nothing
                command = ["docker", "run", "--rm", "--network", "none", "--user", self.user,
                           "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
                           "--volume", f"{outdir}:{outdir}:ro", "--workdir", str(outdir),
                           self.image, *args]
            try:
                done = subprocess.run(command, cwd=outdir, text=True, capture_output=True,
                                      stdin=subprocess.DEVNULL, timeout=300)
            except (OSError, subprocess.SubprocessError) as error:
                return f"appsec-verifier analyze-run did not run: {error}"
            if done.returncode == 0 and done.stdout.strip():
                if len(done.stdout.encode()) > ANALYSIS_LIMIT:
                    return "the run analysis is larger than 1 MiB"
                (outdir / ANALYSIS_FILE).write_text(done.stdout)
                return ""
        say(paint((done.stderr.strip() or done.stdout.strip())[-2000:], DIM))
        return f"appsec-verifier analyze-run failed ({exit_text(done.returncode)})"

    def combined(self, outdir: Path, assessment: Path, slug: str) -> str:
        """Write COMBINED_FILE from this run and the published verifications of the same assessment,
        with the verifier's own report code. '' when it is written or there is nothing to combine,
        otherwise why not; the verification counts either way."""
        results = assessment.parent
        manifest = json.loads(manifests(outdir.parent, slug)[1].read_text())
        published = [p for p in results.glob(f"**/run-verification-{slug}.json") if p.is_file()]
        if not FULL_VERIFIER_BRANCH.fullmatch(manifest["verifier"]["branch"]) or not published \
                or not assessment.with_suffix(".html").is_file():
            return ""
        name = f"{PARTIAL_PREFIX}{outdir.parent.name}" if manifest.get("selection") else "."
        args = [str(COMBINE_SCRIPT), str(results), slug, "--output", str(outdir / COMBINED_FILE),
                "--run", str(outdir), "--run-name", name]
        if self.local:
            command = [str(self.venv / "bin" / "python"), *args]
        else:  # it reads the runs' files and contacts nothing
            command = ["docker", "run", "--rm", "--network", "none", "--user", self.user,
                       "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
                       "--volume", f"{results}:{results}:ro", "--volume", f"{outdir}:{outdir}",
                       "--volume", f"{COMBINE_SCRIPT}:{COMBINE_SCRIPT}:ro",
                       "--entrypoint", "python", self.image, *args]
        try:
            done = subprocess.run(command, cwd=outdir, text=True, capture_output=True,
                                  stdin=subprocess.DEVNULL, timeout=300)
        except (OSError, subprocess.SubprocessError) as error:
            return f"no combined report: {error}"
        if done.returncode:
            return f"no combined report: {(done.stderr.strip() or exit_text(done.returncode))[-300:]}"
        return ""

    def run(self, name: str, depth: str, dry_run: bool, steps: Steps,
            app: App | None = None, run_dir: Path | None = None, analyzer: str = "dev",
            profile: str = PLAIN_PROFILE) -> Outcome:
        target = self.suite["targets"][name]
        cfg = target.get("app")
        if not cfg:
            return Outcome(name, depth, "skipped", "(no app in suite.toml)", kind="verification")
        say()
        slug = f"{name}-{depth}"
        # With --verify the run's own assessment, with --verify-only the newest one the analyzer
        # branch published in results/.
        assessment = (run_dir / "assessment" / f"appsec-assessment-{slug}.yaml" if run_dir
                      else published_assessment(name, depth, analyzer, profile))
        limit = cost_limit(self.suite, name)
        if not assessment or not assessment.is_file():
            steps.begin("Source")
            steps.end(False, f"no assessment yet; run one first, e.g. make {name}-full-test" if run_dir else
                      f"no assessment of analyzer {analyzer}"
                      + (f" with profile {profile}" if profile != PLAIN_PROFILE else "")
                      + f" in {shown(RESULTS / name / depth)}/; publish one first, e.g. make {name}-full-test "
                      + (f"PROFILE={profile} " if profile != PLAIN_PROFILE else "") + "ARGS=--commit")
            return Outcome(name, depth, "skipped", "(no assessment)", kind="verification")
        commit, _ = scanned_commit(assessment)

        steps.begin("Source")
        source = checkout_source(target["repo"], commit, name) if commit else None
        steps.end(True, f"{shown(source)} @ {commit[:12]}" if source else
                  "scanned commit unknown; the agent gets no --source")

        problem = app.check()
        if problem:
            steps.begin("App")
            steps.end(False, problem)
            return Outcome(name, depth, "failed", "(compose file)", kind="verification")
        outdir = verification_dir(run_dir, name, depth)
        notes = []
        if not run_dir:  # the annotated reports copy the HTML and Markdown of that analyzer
            made_by = assessment_analyzer(assessment.parent, slug)
            notes.append(("Assessment", f"analyzer {made_by or '(unknown)'}; the annotated reports keep "
                                        "the reports it wrote"))
        started = now()
        try:
            if not app.container:  # otherwise running since the assessment
                steps.begin("App", f"starting {cfg['compose']}")
                status = app.start(self)
                steps.end(True, f"{app.short_image} · answered {status} · {steps.elapsed()}")
            revision = app.labels.get("org.opencontainers.image.revision", "")
            if revision and commit and not (revision.startswith(commit[:7])
                                            or commit.startswith(revision[:7])):
                notes.append(("Version", paint(f"app image built from {revision[:12]}, "
                                               f"assessment scanned {commit[:12]}", YELLOW)))

            steps.begin("Setup")
            marker = app.place_marker(cfg["marker"]) if cfg.get("marker") else None
            setup = cfg.get("setup", [])
            if setup:
                app.probe(self, "setup", app.url, json.dumps(setup))
            done = [f"{len(setup)} setup request{'s' * (len(setup) != 1)}"] if setup else []
            if marker:
                done.append(f"marker {marker['path']}")
            steps.end(True, ", ".join(done) or "nothing to do")

            outdir.mkdir(parents=True)
            scope = write_scope(outdir, app.url, marker, name, depth, cfg.get("web_storage"))
            env, accounts = account_options(cfg)
            common = ["--assessment", str(assessment), "--scope", str(scope), "--url", app.url,
                      "--profile", self.cfg["profile"], "--non-interactive", "--yes", *accounts]
            if source:
                common += ["--source", str(source)]
            if cfg.get("login"):
                common += ["--login-url", app.url + cfg["login"]]
            if dry_run:
                args = ["preflight", *common]
            else:
                args = ["verify", *common, "--output", str(outdir), "--cost-limit", f"{limit:g}",
                        *verify_limits(self.suite, depth), *verify_selection(self.suite),
                        "--console-log", "color", "--overwrite",
                        *(["--allow-intrusive"] if self.intrusive(name) else []),
                        *self.cfg.get("args", []), *cfg.get("args", [])]
            mounts = [(assessment.parent, True), (outdir, False)] + ([(source, True)] if source else [])
            steps.begin("Preflight" if dry_run else "Verification",
                        "appsec-verifier preflight (tests no finding)" if dry_run else
                        f"running {'from its venv' if self.local else 'in its container'}, "
                        f"working files in {shown(outdir)}",
                        output_follows=True)
            say(f"  {' ' * LABEL_WIDTH} {paint(wrapped(shown('appsec-verifier ' + shlex.join(args))), DIM)}")
            say()
            # As for the local analyzer: FORCE_COLOR keeps the colours in console.log, NO_COLOR
            # would win over it. The container gets FORCE_COLOR from command().
            run_env = {**{k: v for k, v in os.environ.items() if k != "NO_COLOR"}, **env}
            if self.local:
                run_env["FORCE_COLOR"] = "1"
            proc = subprocess.Popen(self.command(args, app, mounts, list(env), tty=TTY), env=run_env)
            try:
                code = proc.wait()
            except KeyboardInterrupt:
                proc.wait()  # the verifier got the interrupt too and still writes its report
                raise
        finally:
            app.down()
        finished = now()
        seconds = round((finished - started).total_seconds())
        say()
        if dry_run:
            steps.end(code == 0, f"exit {code}")
            if code:
                return Outcome(name, depth, "failed", f"(preflight exit {code})",
                               kind="verification", notes=notes)
            return Outcome(name, depth, "dry run", kind="verification", notes=notes)

        # Exit 3: a limit ended the run or single tests; the report holds what was tested.
        ok = code in (0, 3) and (outdir / "verification.yaml").is_file()
        steps.end(ok, f"{exit_text(code)} after {duration(seconds)}"
                      + (f" · {limit_note(outdir / 'verification.md')[0]}" if code == 3 else ""))
        if not ok:
            return Outcome(name, depth, "failed", f"({exit_text(code)})", seconds=seconds,
                           kind="verification", notes=[*notes, ("Files", shown(outdir))])

        summary = verifier_summary(outdir / "console.log")
        cost = DOLLARS.search(summary_value(summary, "Run"))
        if missing := self.review_context(outdir, assessment):
            notes.append(("Review", paint(missing, YELLOW)))
        if missing := self.analysis(outdir):
            notes.append(("Analysis", paint(missing, YELLOW)))
        manifest = {
            "target": {"name": name, "repo": target["repo"], "commit": commit},
            "depth": depth,
            "assessment": shown(assessment),
            "verifier": {"branch": self.branch, "commit": self.commit, "version": self.version,
                         "mode": "local" if self.local else "container", "image": self.image},
            "app": {"compose": cfg["compose"], "image": app.image,
                    "revision": revision or None,
                    "version": app.labels.get("org.opencontainers.image.version")},
            "accounts": [a["user"] for a in cfg.get("accounts", [])],
            "admin": cfg.get("admin", {}).get("user"),
            "cost_limit_usd": limit,
            "time_limit_minutes": verify_minutes(self.suite, depth) or VERIFY_MINUTES,
            "selection": selection_label(self.suite) or None,
            "profile": self.cfg["profile"],
            "command": ["appsec-verifier", *args],
            "started": started.isoformat(timespec="seconds"),
            "finished": finished.isoformat(timespec="seconds"),
            "duration_seconds": seconds,
            "exit_code": code,
            "summary": summary,
            "verified": verified_findings(outdir / "verification.md"),
        }
        # Written last: it marks the verification as complete for --publish.
        manifests(outdir.parent, slug)[1].write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        if missing := self.combined(outdir, assessment, slug):
            notes.append(("Combined", paint(missing, YELLOW)))
        if code == 3:
            notes.append(("Limit", " · ".join(limit_note(outdir / "verification.md"))))
        files = [("Verification", shown(outdir / "verification.md"))]
        annotated = outdir / f"appsec-assessment-{slug}.annotated.html"
        if annotated.is_file():
            files.append(("Annotated", shown(annotated)))
        if (outdir / COMBINED_FILE).is_file():
            files.append(("Combined", shown(outdir / COMBINED_FILE)))
        if (outdir / EVIDENCE_FILE).is_file():
            files.append(("Review", shown(outdir / EVIDENCE_FILE)))
        if (outdir / ANALYSIS_FILE).is_file():
            files.append(("Analysis", shown(outdir / ANALYSIS_FILE)))
        return Outcome(name, depth, "complete", verdicts=summary_value(summary, "Verdicts"),
                       cost=f"USD {cost.group(1)}" if cost else "", seconds=seconds,
                       kind="verification", notes=notes, run_dir=outdir.parent,
                       verified=manifest["verified"], files=files,
                       phases=[{"name": "Verification", "seconds": seconds,
                                "usd": float(cost.group(1)) if cost else None}])


def published_tests() -> dict[str, dict]:
    """The newest published run of each analyzer branch: run directory, target, depth and commit."""
    newest: dict[str, dict] = {}
    for run in RESULTS.glob("*/*/*/"):
        name, depth = run.parent.parent.name, run.parent.name
        analyzer = analyzer_of(run, f"{name}-{depth}")
        branch, commit = analyzer.get("branch"), analyzer.get("commit")
        if isinstance(branch, str) and isinstance(commit, str) and depth in DEPTHS \
                and run.name > newest.get(branch, {}).get("run", ""):
            newest[branch] = {"run": run.name, "target": name, "depth": depth, "commit": commit}
    return newest


def analyzer_branches(checkout: Path, base: str = "dev") -> list[dict]:
    """The branches of the analyzer checkout, local and from origin, without dev, dev-X.Y and main: newest
    commit, its age and subject, commits ahead of base, where the branch is and its newest
    published run. Names the suite cannot take are left out. Reads the checkout, fetches nothing."""
    out = git("for-each-ref", "--sort=-committerdate",
              "--format=%(refname)%00%(objectname)%00%(committerdate:unix)%00%(contents:subject)",
              "refs/heads", "refs/remotes/origin", cwd=checkout)
    refs: dict[str, dict] = {}
    for line in out.splitlines():
        ref, sha, stamp, subject = (line.split("\0") + ["", "", ""])[:4]
        kind, _, name = ref.removeprefix("refs/").partition("/")
        if kind == "remotes":
            name = name.removeprefix("origin/")
        if FULL_BRANCH.fullmatch(name) or name == "HEAD" or not BRANCH_NAME.fullmatch(name) or not stamp.isdigit():
            continue
        entry = refs.setdefault(name, {"name": name, "time": int(stamp), "subject": CONTROL.sub(" ", subject)})
        entry["local" if kind == "heads" else "origin"] = sha
        if int(stamp) > entry["time"]:
            entry.update(time=int(stamp), subject=CONTROL.sub(" ", subject))

    def count(range_: str) -> int | None:
        done = subprocess.run(["git", "rev-list", "--count", range_, "--"], cwd=checkout, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        return int(done.stdout) if done.returncode == 0 and done.stdout.strip().isdigit() else None

    base_ref = next((ref for ref in (f"refs/heads/{base}", f"refs/remotes/origin/{base}")
                     if count(ref) is not None), None)
    tested = published_tests()
    for entry in refs.values():
        head = entry.get("local") or entry["origin"]
        entry["ahead"] = count(f"{base_ref}..{head}") if base_ref else None
        entry["unpushed"] = count(f"{entry['origin']}..{entry['local']}") if "local" in entry and "origin" in entry else 0
        entry["tested"] = tested.get(entry["name"])
        if entry["tested"]:
            entry["since"] = count(f"{entry['tested']['commit']}..{head}")
    # Suggested first: never tested, or new commits since the last test; then the newest.
    return sorted(refs.values(), key=lambda e: (e["tested"] is not None and e.get("since") == 0, -e["time"]))


def merged(entry: dict) -> bool:
    """No commit beyond dev: testing it would test dev."""
    return entry["ahead"] == 0


def age(seconds: float) -> str:
    for unit, size in (("d", 86400), ("h", 3600), ("min", 60)):
        if seconds >= size:
            return f"{int(seconds // size)} {unit}"
    return "now"


def list_branches(suite: dict) -> int:
    """--branches: the analyzer's feature branches and which of them to test next."""
    checkout = Path(suite["analyzer"]["checkout"]).expanduser()
    try:
        branches = analyzer_branches(checkout)
    except (subprocess.CalledProcessError, OSError) as err:
        say(paint(f"Cannot read the branches of {checkout}: {err}", RED))
        return 1
    say(paint(f"appsec-analyzer branches in {checkout}", BOLD) + paint(
        "  (origin as last fetched; git fetch there for the newest state)", DIM))
    say()
    current = now().timestamp()
    done = [e["name"] for e in branches if merged(e)]
    branches = [e for e in branches if not merged(e)]
    rows = []
    for e in branches:
        where = ("local+origin" if "local" in e and "origin" in e else "local only" if "local" in e
                 else "origin only")
        if e["unpushed"]:
            where += f", {e['unpushed']} unpushed"
        test = e["tested"]
        if not test:
            last = paint("never", YELLOW)
        else:
            last = f"{test['target']} {test['depth']} {test['run'][:8]}"
            since = e.get("since")
            last += paint(" ✓ current", GREEN) if since == 0 else paint(
                f", {since} commit{'s' * (since != 1)} newer" if since else ", newer commits", YELLOW)
        rows.append((e["name"], age(current - e["time"]), "?" if e["ahead"] is None else f"+{e['ahead']}",
                     where, last, e["subject"]))
    head = ("Branch", "Age", "vs dev", "Where")
    widths = [max(len(r[i]) for r in [head, *rows]) for i in range(4)]
    if not rows:
        say("No branches with commits beyond dev.")
    say("  " + "  ".join(paint(f"{h:<{w}}", DIM) for h, w in zip(head, widths)) + "  " + paint("Last test", DIM))
    for row in rows:
        say("  " + "  ".join(f"{v:<{w}}" for v, w in zip(row, widths)) + f"  {row[4]}")
        say("  " + paint(" " * (widths[0] + 2) + clip_text(row[5], 90), DIM))
    if done:
        say()
        say(paint(f"  Already in dev, not listed: {len(done)} branch{'es' * (len(done) != 1)} "
                  f"({clip_text(', '.join(done), 120)})", DIM))
    if not branches:
        return 0
    first = branches[0]
    if first["tested"] and first.get("since") == 0:
        return 0
    target = suite["defaults"]["targets"][0]
    say()
    field("Next", f"{first['name']}")
    if "local" in first:
        field("Run", f"make {target}-assess ANALYZER={first['name']} DEPTH=quick ARGS=--commit")
    else:
        field("Run", f"git -C {checkout} branch --track {first['name']} origin/{first['name']}")
        say(" " * (LABEL_WIDTH + 3) + f"make {target}-assess ANALYZER={first['name']} DEPTH=quick ARGS=--commit")
    if "origin" in first:
        field("On GitHub", f"gh workflow run scan-suite.yml -f app={target} -f action=assess -f depth=quick "
                           f"-f analyzer={first['name']}")
    field("Compare", f"./compare-runs.py {target} {first['name']} --depth quick")
    return 0


def clip_text(text: str, width: int) -> str:
    return text if len(text) <= width else text[:width - 1] + "…"


def list_targets(suite: dict) -> None:
    defaults = suite["defaults"]["targets"]
    rows = []
    for name, target in suite["targets"].items():
        mark = paint("●", GREEN) if name in defaults else " "
        limits = " / ".join(f"{budget(suite, name, d):g}" for d in DEPTHS)
        app = paint("✓", GREEN) if "app" in target else ""
        kind = "normal" if target.get("vulnerable", True) is False else "vulnerable"
        rows.append((mark, paint(name, BOLD) if name in defaults else name,
                     limits, app, kind, target["about"]))
    say(paint("Predefined targets", BOLD))
    say()
    table(("", "Target", "Budget USD", "App", "Kind", "Application"), rows)
    say()
    say(paint(f"  ● default target · default depth: {', '.join(suite['defaults']['depths'])}"
              f" · budget per depth: {' / '.join(DEPTHS)}", DIM))
    say(paint("  The analyzer clones the latest commit of each repository's default branch.", DIM))
    say(paint("  ✓ App: starts in Docker for --verify, from apps/<target>/compose.yaml.", DIM))
    say(paint("  Kind: vulnerable on purpose, or a normal app (vulnerable = false in suite.toml).", DIM))


def scan_plan(suite: dict, name: str, depth: str, runner: Suite | None, verifier: Verifier | None,
              dry_run: bool, resume: bool, commit: bool = False,
              with_base_url: bool = False) -> list[tuple[str, str]]:
    """The steps of one scan in the order they run, each with what it does."""
    app = suite["targets"][name].get("app") if verifier or with_base_url else None
    plan = []
    if runner and dry_run:
        plan.append(("Preflight", "appsec-analyzer preflight: repository access and provider "
                                  "setup; no model calls"))
    elif runner:
        if app and runner.image:
            plan.append(("App", f"start {app['compose']} and wait until {app.get('ready', '/')} "
                                "answers; the analyzer's HTTPS check reads the headers it sets"))
        plan += [("Assessment", "appsec-analyzer continues the latest run" if resume else
                                "appsec-analyzer reads the code and writes the report with its findings"),
                 ("Check results", f"the run is complete and wrote *-{name}-{depth}.*"),
                 ("Exports", "appsec-analyzer export writes the SVG diagrams")]
    if app and verifier:
        plan.append(("Source", "check out the scanned commit, read-only for the verifier"))
        if not (runner and runner.image and not dry_run):  # else it runs since the assessment
            plan.append(("App", f"start {app['compose']} and wait until {app.get('ready', '/')} answers"))
        count = len(app.get("setup", []))
        setup = [f"send {count} setup request{'s' * (count != 1)}"] if count else []
        if app.get("marker"):
            setup.append("place a marker file for path-traversal proofs")
        plan.append(("Setup", ", ".join(setup) or "nothing to prepare"))
        if dry_run:
            plan.append(("Preflight", "appsec-verifier preflight: app, setup and logins; "
                                      "tests no finding"))
        else:
            writes = (", with marked write requests where only a write shows it"
                      if verifier.intrusive(name) else "")
            plan.append(("Verification", "appsec-verifier sends requests to the app to confirm or "
                                         f"refute each finding{writes}"))
    if commit and not dry_run:
        plan.append(("Publish", f"copy the results to {shown(RESULTS / name / depth)}/<time>_<branch>_<commit>/ "
                                "and commit them"))
    return plan


def scan_header(suite: dict, name: str, depth: str, assess: bool, verify: bool,
                dry_run: bool, local: bool = False, with_base_url: bool = False) -> None:
    """What one scan tests: code, app, budget and where the results go."""
    target = suite["targets"][name]
    app = target.get("app") if verify or with_base_url else None
    field("Target", f"{paint(name, BOLD, CYAN)}  {paint(target['about'], DIM)}")
    field("Code", target["repo"] + paint(", latest commit of the default branch" if assess else
                                         ", the commit the assessment in results/ scanned", DIM))
    if app:
        users = len(app.get("accounts", []))
        logins = [f"{users} user account{'s' * (users != 1)}"] if users else []
        if app.get("admin"):
            logins.append("an admin")
        port = "port published on 127.0.0.1 only" if local else "no published port"
        if verify:
            field("App", wrapped(f"{app['compose']} in Docker, {port}"
                                 + (f" · logins: {' and '.join(logins)}" if logins else "")))
        else:
            field("App", wrapped(f"{app['compose']} in Docker, {port} · the analyzer gets "
                                 f"--base-url http://{app['service']}:{app['port']}"))
    elif verify:
        field("App", paint("none in suite.toml, so no verification", YELLOW))
    elif with_base_url:
        field("App", paint("none in suite.toml, so no --base-url", YELLOW))
    if assess and suite.get("sca") and not dry_run:
        field("Dependencies", "versions checked for known vulnerabilities and malware (--sca)")
    budgets = ([f"assessment USD {budget(suite, name, depth):g}"] if assess else []) + \
              ([f"verification USD {cost_limit(suite, name):g}"] if app and verify else [])
    if app and verify and (minutes := verify_minutes(suite, depth)) is not None:
        budgets.append(f"verification time {minutes:g} minutes")
    if app and verify and selection_label(suite):
        field("Verifies", f"only {selection_label(suite)}")
    if budgets and not dry_run:
        field("Budget", " · ".join(budgets))
    field("Results", f"{shown(WORK / 'runs' / name / depth)}/<time>/")


def print_summary(outcomes: list[Outcome]) -> None:
    rule("Summary")
    rows = [(o.name, o.depth, o.kind, o.status_text(),
             o.verdicts.split(" · ")[0] if o.verdicts else findings_text(o.findings, compact=True),
             o.cost, duration(o.seconds) if o.seconds is not None else "")
            for o in outcomes]
    table(("Target", "Depth", "Run", "Result", "Findings", "Cost", "Time"), rows)
    totals = []
    for status, colour in (("complete", GREEN), ("committed", GREEN), ("dry run", YELLOW),
                           ("failed", RED), ("timed out", RED), ("skipped", RED)):
        count = sum(o.status == status for o in outcomes)
        if count:
            totals.append(paint(f"{count} {status}", colour))
    seconds = sum(o.seconds or 0 for o in outcomes)
    if seconds:
        totals.append(duration(seconds))
    say()
    say("  " + paint(" · ", DIM).join(totals))
    spent: dict[str, float] = {}
    for o in outcomes:
        if o.cost:
            spent[o.kind] = spent.get(o.kind, 0) + float(USD.search(o.cost).group(1))
    # A run that failed after it started has spent money but reports no cost.
    uncounted = any(o.status in ("failed", "timed out") and o.seconds and not o.cost for o in outcomes)
    if spent or uncounted:
        split = " + ".join(f"{kind} {usd:.2f}" for kind, usd in spent.items())
        field("Total cost", f"USD {sum(spent.values()):.2f}"
              + (f" ({split})" if len(spent) > 1 else "")
              + (paint(" · failed runs not counted", YELLOW) if uncounted else ""))
    scans = list(dict.fromkeys((o.name, o.depth) for o in outcomes))
    for name, depth in scans:
        scan_details([o for o in outcomes if (o.name, o.depth) == (name, depth)])
    unpublished = [(o.name, o.depth) for o in outcomes if o.status == "complete"]
    if unpublished:
        names = " ".join(dict.fromkeys(n for n, _ in unpublished))
        depths = " ".join(f"--depth {d}" for d in dict.fromkeys(d for _, d in unpublished))
        say()
        field("Publish", f"./run-suite.py --publish {names} {depths}")
        say(" " * (LABEL_WIDTH + 3) + paint("copies these runs to results/ and commits them", DIM))


def scan_details(outcomes: list[Outcome]) -> None:
    """One scan's results without scrolling back: verdict, verified findings, cost and time
    of each phase, and where the central files are."""
    assessment = next((o for o in outcomes if o.kind == "assessment"), None)
    verification = next((o for o in outcomes if o.kind == "verification"), None)
    if not any(o.summary or o.verdicts or o.phases or o.files or o.notes for o in outcomes):
        return
    say()
    first = outcomes[0]
    say(f"  {paint(first.name, BOLD, CYAN)} {paint('·', DIM)} {paint(first.depth, BOLD)}")
    indent = " " * (LABEL_WIDTH + 3)
    if assessment and assessment.summary:
        if verdict := summary_value(assessment.summary, "Verdict"):
            field("Verdict", verdict)
        if assessment.findings:
            field("Findings", findings_text(assessment.findings))
        if mitigations := summary_value(assessment.summary, "Mitigations"):
            field("Mitigations", mitigations)
    if verification and verification.verdicts:
        field("Verified", verification.verdicts)
        rows = verification.verified
        if rows:
            ids = max(len(r["id"]) for r in rows)
            levels = max(len(r["severity"]) for r in rows)
            room = max(width() - len(indent) - ids - levels - 4, 20)
            for r in rows:
                title = r["title"] if len(r["title"]) <= room else r["title"][:room - 1] + "…"
                level = paint(r["severity"].ljust(levels), SEVERITY_COLOR.get(r["severity"].split()[-1], ""))
                say(f"{indent}{r['id'].ljust(ids)}  {level}  {title}")
    phases = [p for o in outcomes for p in o.phases]
    if phases:
        names = max(len(p["name"]) for p in phases)
        lines = []
        for p in phases:
            spent = duration(p["seconds"]) if p["seconds"] is not None else "?"
            cost = f"USD {p['usd']:6.2f}" if p["usd"] is not None else ""
            lines.append(f"{p['name'].ljust(names)}  {spent.rjust(7)}  {cost}".rstrip())
        field("Phases", ("\n" + indent).join(lines))
    for o in outcomes:
        for label, value in [*o.files, *o.notes]:
            field(label, value)


def unpublished_runs(name: str, depth: str) -> list[Path]:
    """Every run of this scan with a complete assessment or verification that is not published
    yet, oldest first, so a verification follows the assessment it tested."""
    runs = WORK / "runs" / name / depth
    slug = f"{name}-{depth}"
    return [run for run in sorted(p for p in runs.iterdir() if p.is_dir())
            if any(m.is_file() for m in manifests(run, slug)) and not (run / PUBLISHED_FILE).is_file()] \
        if runs.is_dir() else []


def publish_scans(scans: list[tuple[str, str]], every: bool = False) -> int:
    """--publish: the newest complete run of each scan to results/, one commit per run; with every
    (--all-runs), each complete run not published yet, and scans without one stay unmentioned."""
    say(paint("appsec-analyzer test suite · publish", BOLD))
    say()
    failed, published = False, 0
    for name, depth in scans:
        label = f"{paint(name, BOLD)} · {depth}"
        if every:
            work = unpublished_runs(name, depth)
        else:
            run = publishable_run(name, depth)
            if not run:
                say(f"  {paint('–', DIM)} {label}  "
                    f"{paint('no complete run in ' + shown(WORK / 'runs' / name / depth), DIM)}")
                continue
            if (run / PUBLISHED_FILE).is_file():
                say(f"  {paint('–', DIM)} {label}  {paint(f'{shown(run)} published already', DIM)}")
                continue
            work = [run]
        for run in work:
            failed |= not publish_one(run, name, depth, label)
            published += 1
    if every and not published:
        say(f"  Every complete run in {shown(WORK / 'runs')}/ is published already.")
    return 1 if failed else 0


def publish_one(run: Path, name: str, depth: str, label: str) -> bool:
    """Publish one run and report it in one line; False when it failed."""
    parts = " + ".join(kind for kind, path in zip(("assessment", "verification"),
                                                  manifests(run, f"{name}-{depth}")) if path.is_file())
    try:
        sha, count, dest = publish_run(run, name, depth)
    except (subprocess.CalledProcessError, OSError, ValueError, KeyError) as err:
        say(f"  {paint('✗', RED, BOLD)} {label}  {shown(run)}: {paint(str(err), RED)}")
        return False
    say(f"  {paint('✓', GREEN, BOLD)} {label}  {shown(run)} ({parts}) → {shown(dest)}/ · "
        f"{count} files · " + (f"committed {sha}" if sha else "unchanged, nothing to commit"))
    return True


def review_scan(cfg: dict, name: str, depth: str) -> int:
    """--review: open appsec-analyzer review with Claude on the newest complete assessment of the
    scan, from the clone of the analyzer branch that made it. Starts no app; the verifier's
    verdicts come from the run's review context."""
    say(paint("appsec-analyzer test suite · review", BOLD))
    say()
    run = reviewable_run(name, depth)
    if not run:
        say(paint(f"No complete assessment in {shown(WORK / 'runs' / name / depth)}/. "
                  f"Start one with make {name}-full.", RED))
        return 1
    branch_file = run / BRANCH_FILE
    branch = branch_file.read_text().strip() if branch_file.is_file() else "dev"
    clone = clone_dir("analyzer", branch)
    if not (clone / ".git").exists():
        say(paint(f"The analyzer clone {shown(clone)} is missing; a scan with --analyzer {branch} creates it.", RED))
        return 1
    field("Run", shown(run))
    field("Analyzer", f"{branch}, from {shown(clone)}")
    evidence = run / "verification" / EVIDENCE_FILE
    field("Verifier", f"review context {shown(evidence)}; give Claude this path for the verdicts"
          if evidence.is_file() else paint("no review context: this run was not verified", YELLOW))
    say()
    env = {**os.environ, "PYTHONPATH": str(clone)}
    command = [cfg["analyzer"]["python"], "-m", "appsec_analyzer", "review", str(run / "assessment"),
               "--with", "claude"]
    return subprocess.run(command, env=env, check=False).returncode


# --- compact view ------------------------------------------------------------

def live_state(progress: Path) -> tuple[str, str, str]:
    """The phase a running assessment is in ('3/8 Trust boundaries'), what it has spent so far and
    the analyzer's guess of the time left ('~21m'), from its progress file; empty before the
    first record."""
    phase = spent = left = ""
    try:
        lines = progress.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return phase, spent, left
    for line in lines:
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            continue  # the analyzer may be writing it right now
        if not isinstance(record, dict):
            continue
        if record.get("event") == "run_start" and not phase:
            phase = "starting the analysis"
        if record.get("phase") and record.get("number") and record.get("total"):
            phase = f"{record['number']}/{record['total']} {record['phase']}"
            left = str(record.get("left") or "")
        if found := SPENT.search(str(record.get("detail", ""))):
            spent = f"USD {float(found.group(1)):.2f}"
    return phase, spent, CONTROL.sub("", left)[:12]


class SilentSteps(Steps):
    """Steps that print nothing: the compact view shows one line per scan instead."""

    def begin(self, title: str, detail: str = "", output_follows: bool = False) -> None:
        self.running = True

    def update(self, detail: str) -> None:
        pass

    def end(self, ok: bool, detail: str = "") -> None:
        self.running = False

    def skip_rest(self) -> None:
        pass


class CompactSteps(Steps):
    """The preparation in the compact header: a spinner above the list of apps while a step runs,
    then one row for it."""

    def __init__(self, plan: list[tuple[str, str]], view: Compact | None = None) -> None:
        super().__init__(plan)
        self.view = view
        self.spinner = None

    def begin(self, title: str, detail: str = "", output_follows: bool = False) -> None:
        self.title, self.detail, self.running, self.started = title, detail, True, now()
        if TTY and self.view:
            self.view.prep = self
            self.stop = threading.Event()
            self.spinner = threading.Thread(target=self._spin, daemon=True)
            self.spinner.start()

    def _spin(self) -> None:
        while True:
            self.view.frame += 1
            self.view.draw()
            if self.stop.wait(0.1):
                return

    def update(self, detail: str) -> None:
        self.detail = detail

    def end(self, ok: bool, detail: str = "") -> None:
        if self.spinner:
            self.stop.set()
            self.spinner.join()
            self.spinner = None
        if self.view:
            self.view.prep = None
            self.view.clear()
        self.running = False
        field(self.title, detail if ok else paint(f"✗ {detail}", RED))
        if ok and self.view:
            self.view.draw()

    def skip_rest(self) -> None:
        pass


def compact_header(suite: dict, scans: list[tuple[str, str]], depths: list[str],
                   opts: argparse.Namespace) -> None:
    """The head of the compact view: what it tests and how; the preparation adds its rows."""
    title = "appsec-analyzer compatibility run" if opts.pause_after else "appsec-analyzer test suite"
    say(rule_text(title))
    say()
    apps = len(dict.fromkeys(name for name, _ in scans))
    if opts.pause_after:
        field("Test", f"{apps} app{'s' * (apps != 1)} up to the end of the phase "
                      f"{paint(opts.pause_after, BOLD)}; passed when the analyzer stops there")
    else:
        field("Test", f"{apps} app{'s' * (apps != 1)}, complete assessments")
    limits = sorted({budget(suite, n, d) for n, d in scans})
    each = f"USD {limits[0]:g}" if len(limits) == 1 else f"USD {limits[0]:g} to {limits[-1]:g}"
    field("Depth", f"{', '.join(depths)} · budget {each} per app")
    if suite.get("sca"):
        field("Dependencies", "checked too (--sca)")
    profile = getattr(opts, "profile", None)
    if profile and profile != suite["analyzer"]["profile"]:
        field("Profile", profile)
    if opts.resume:
        field("Mode", paint("resume the latest run of each app", YELLOW))
    field("Runs", f"{shown(WORK / 'runs')}/<app>/<depth>/<time>/")


def rule_text(title: str) -> str:
    bar = "━" * max(width() - len(title) - 4, 3)
    return f"{paint('━━', CYAN)} {paint(title, BOLD)} {paint(bar, CYAN)}"


class Compact:
    """All scans as a list under their own rule, shown from the start, one line each: ✓ or ✗ for
    the finished, a spinner with phase, cost and time for the running one, · and what the app is
    for those still to come, and the totals below. While the suite prepares, its running step
    shows above the list. Details only below a scan that did not get where it should. On no
    terminal only the finished lines and the totals."""

    def __init__(self, scans: list[tuple[str, str]], about: dict[str, str] | None = None,
                 known: dict[str, dict] | None = None) -> None:
        self.scans = scans
        self.about = about or {}
        self.known = known or {}  # known_failure of a target in suite.toml: match, why
        self.gone: list[str] = []  # targets with a known failure that passed
        self.begun = False  # the rule and the column names stay once the first scan starts
        self.prep: CompactSteps | None = None  # the running preparation step
        self.lock = threading.Lock()  # the preparation's spinner draws from its own thread
        several = len({depth for _, depth in scans}) > 1
        self.labels = [f"{name} {depth}" if several else name for name, depth in scans]
        self.size = max(map(len, self.labels))
        self.digits = len(str(len(scans)))
        self.index = 0  # of the running scan, from 1
        self.outcomes: list[Outcome] = []
        self.live = 0  # lines of the part that is drawn again
        self.started = time.monotonic()
        self.frame = 0
        self.polled = 0.0
        self.state = ("", "", "")

    def heading(self) -> str:
        """The column names above the rows."""
        number = " " * (2 * self.digits + 3)
        return paint(f"    {number} {'App'.ljust(self.size)}  {'Result'.ljust(36)} {'Cost'.rjust(10)} "
                     f"{'Time'.rjust(7)}", DIM)

    def row(self, index: int, mark: str, text: str = "", cost: str = "",
            seconds: int | None = None) -> str:
        number = paint(f"[{index:>{self.digits}}/{len(self.scans)}]", DIM)
        line = f"  {mark} {number} {paint(self.labels[index - 1].ljust(self.size), BOLD)}"
        if text or cost or seconds is not None:
            line += f"  {pad(text, 36)} {paint(cost.rjust(10), DIM)}" \
                    + (f" {paint(duration(seconds).rjust(7), DIM)}" if seconds is not None else "")
        return line.rstrip()

    def totals(self, final: bool = False) -> str:
        parts = []
        passed = sum(o.ok for o in self.outcomes)
        for count, label, colour in (
                (passed, "passed", GREEN),
                (sum(o.status == "failed" or o.status == "skipped" for o in self.outcomes), "failed", RED),
                (sum(o.status == "timed out" for o in self.outcomes), "timed out", RED),
                (known := sum(o.status == KNOWN for o in self.outcomes),
                 "known failure" + "s" * (known != 1), YELLOW),
                (sum(o.status == "interrupted" for o in self.outcomes), "interrupted", YELLOW),
                (len(self.scans) - len(self.outcomes), "not run" if final else "to go", "")):
            if count:
                parts.append(paint(f"{count} {label}", colour))
        usd = sum(float(USD.search(o.cost).group(1)) for o in self.outcomes if o.cost)
        if not final and self.state[1]:
            usd += float(USD.search(self.state[1]).group(1))
        if usd:
            parts.append(f"USD {usd:.2f}")
        parts.append(duration(round(time.monotonic() - self.started)))
        return "  " + paint(" · ", DIM).join(parts)

    def clear(self) -> None:
        """Remove the part that is drawn again, so a line for good can take its place."""
        with self.lock:
            if self.live:
                print(f"\x1b[{self.live}F\x1b[J", end="")
                self.live = 0

    def waiting_row(self, index: int) -> str:
        about = self.about.get(self.scans[index - 1][0], "")
        room = width() - visible(self.row(index, "·")) - 3
        if len(about) > room:
            about = about[:max(room - 1, 0)] + "…"
        return self.row(index, paint("·", DIM), paint(about, DIM))

    def draw(self) -> None:
        """The preparation's step or the running scan, those to come as far as the terminal has
        room, and the totals."""
        if not TTY:
            return
        spin = paint(SPINNER[self.frame % len(SPINNER)], CYAN, BOLD)
        lines = []
        if not self.begun:
            if prep := self.prep:
                detail = f"{prep.title.ljust(LABEL_WIDTH - 2)} {paint(prep.detail, DIM)}"
                lines.append(f"  {spin} {detail}")
            lines += ["", rule_text("Apps"), self.heading()]
            waiting = list(range(1, len(self.scans) + 1))
        else:
            phase, spent, left = self.state
            text = (phase or "pre-run checks") + (f" · {left} left" if left else "")
            lines = [self.row(self.index, spin, paint(text, CYAN), spent,
                              round(time.monotonic() - self.scan_started))]
            waiting = list(range(self.index + 1, len(self.scans) + 1))
        room = max(shutil.get_terminal_size((100, 24)).lines - len(lines) - 4, 1)
        rows = waiting if len(waiting) <= room else waiting[:room - 1]
        lines += [self.waiting_row(i) for i in rows]
        if len(rows) < len(waiting):
            lines.append(paint(f"      … {len(waiting) - len(rows)} more", DIM))
        lines += ["", self.totals()]
        self.clear()
        with self.lock:
            print("\n".join(lines), flush=True)
            self.live = len(lines)

    def begin(self, name: str, depth: str) -> None:
        if not self.begun:
            self.clear()
            print("\n" + rule_text("Apps") + "\n" + self.heading(), flush=True)
            self.begun = True
        self.index += 1
        self.scan_started, self.state, self.polled = time.monotonic(), ("", "", ""), 0.0
        self.reported = ""
        if not TTY:  # a log: the start of each app and each new phase, as lines of their own
            self.report("pre-run checks")
        self.draw()

    def report(self, text: str) -> None:
        """A progress line in a log, marked ▸; the result line of the app follows at its end."""
        print(self.row(self.index, "▸", text, self.state[1], round(time.monotonic() - self.scan_started)),
              flush=True)

    def tick(self, progress: Path | None) -> None:
        if progress and time.monotonic() - self.polled >= (1 if TTY else 5):
            self.polled, self.state = time.monotonic(), live_state(progress)
        if not TTY:
            if self.state[0] and self.state[0] != self.reported:
                self.reported = self.state[0]
                self.report(self.state[0])
            return
        self.frame += 1
        self.draw()

    def end(self, outcome: Outcome, output: Path | None) -> None:
        """The scan's line for good, with the details of a failure below it."""
        mark = paint("✓", GREEN, BOLD) if outcome.ok else paint("✗", RED, BOLD)
        if outcome.status == "paused":
            text = paint(outcome.detail, GREEN)
        elif outcome.ok:
            text = paint(outcome.status, GREEN)
        else:
            phase = live_state(outcome.run_dir / PROGRESS_FILE)[0] if outcome.run_dir else ""
            text = paint(f"{outcome.status}{' in ' + phase if phase else ''} {outcome.detail}".rstrip(),
                         YELLOW if outcome.status in ("interrupted", KNOWN) else RED)
            if outcome.status == "interrupted":
                mark = paint("⏸", YELLOW, BOLD)
            elif outcome.status == KNOWN:
                mark = paint("!", YELLOW, BOLD)
        if outcome.ok and outcome.name in self.known:
            self.gone.append(outcome.name)
        self.clear()
        self.state = ("", "", "")
        self.outcomes.append(outcome)
        print(self.row(self.index, mark, text, outcome.cost, outcome.seconds), flush=True)
        if not outcome.ok:
            self.details(outcome, output)

    def details(self, outcome: Outcome, output: Path | None) -> None:
        """The analyzer's stop message, from its headline (✗ or ⏸) to the end of the output, then
        where to look on; without a headline the last eight lines. Long lines wrap; a message is
        cut only after STOP_LINES lines, and the line that says so names the output file."""
        indent = " " * 6
        try:
            lines = [ANSI.sub("", line).rstrip() for line in
                     output.read_text(encoding="utf-8", errors="replace").splitlines()] if output else []
        except OSError:
            lines = []
        lines = [CONTROL.sub("", line) for line in lines if line.strip()]
        heads = [i for i, line in enumerate(lines) if line.lstrip().startswith(STOP_MARKS)]
        tail = lines[heads[-1]:] if heads else lines[-8:]
        if len(tail) > STOP_LINES:
            tail = [*tail[:STOP_LINES], f"… {len(tail) - STOP_LINES} more lines in Output"]
        for line in tail:
            lead = indent + " " * (len(line) - len(line.lstrip()))
            print(paint(textwrap.fill(line.strip(), max(width() - 2, 40), initial_indent=lead,
                                      subsequent_indent=lead + "  ", break_on_hyphens=False,
                                      break_long_words=True), DIM))
        rows = [*outcome.notes, *([("Output", shown(output))] if tail else [])]
        for label, value in rows:
            print(f"{indent}{paint(label.ljust(LABEL_WIDTH), DIM)} {value}")
        print(flush=True)

    def finish(self) -> None:
        self.clear()
        print()
        print(self.totals(final=True), flush=True)
        if self.gone:
            print(paint(f"  Passed despite a known failure: {', '.join(self.gone)}; remove its "
                        "known_failure from suite.toml once the analyzer fix is confirmed", YELLOW),
                  flush=True)


def run_compact(scans: list[tuple[str, str]], runner: Suite, opts: argparse.Namespace,
                view: Compact | None = None) -> int:
    view = view or Compact(scans)
    for name, depth in scans:
        view.begin(name, depth)
        try:
            outcome = runner.run(name, depth, opts.resume, False, SilentSteps([]),
                                 pause_after=opts.pause_after, quiet=True, tick=view.tick)
        except KeyboardInterrupt:
            # The analyzer got the interrupt too, stopped on its own and kept its finished steps.
            run = latest_run(name, depth, runner.branch, runner.profile)
            stopped = Outcome(name, depth, "interrupted", run_dir=run,
                              seconds=round(time.monotonic() - view.scan_started),
                              cost=spent_text(run / "assessment" / "console.log") if run else "",
                              notes=[("Continue", f"{runner.rerun} --resume {name} --depth {depth}")])
            view.end(stopped, None)
            view.finish()
            return 130
        except subprocess.CalledProcessError as err:
            outcome = Outcome(name, depth, "failed", f"({shlex.join(err.cmd[:2])} exit {err.returncode})")
        output = outcome.run_dir / OUTPUT_FILE if outcome.run_dir else None
        known = view.known.get(name)
        if known and outcome.status == "failed" and shows_known_failure(known, output):
            outcome.status = KNOWN
            outcome.notes.insert(0, ("Known", known["why"]))
        view.end(outcome, output)
    view.finish()
    return 0 if all(o.ok or o.status == KNOWN for o in view.outcomes) else 1


def shows_known_failure(known: dict, output: Path | None) -> bool:
    """Whether the analyzer's output holds the message of a known failure; the analyzer wraps
    long lines, so line breaks and runs of spaces do not count."""
    try:
        text = output.read_text(encoding="utf-8", errors="replace") if output else ""
    except OSError:
        return False
    return " ".join(known["match"].split()) in " ".join(ANSI.sub("", text).split())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("targets", nargs="*", metavar="TARGET",
                        help="predefined targets or patterns such as '*goat' "
                             "(default: [defaults] targets in suite.toml)")
    parser.add_argument("--depth", action="append", choices=(*DEPTHS, "all"),
                        help="assessment depth, repeatable (default: [defaults] depths)")
    parser.add_argument("--analyzer", type=branch_name, default="dev", metavar="BRANCH",
                        help="analyzer branch of the local checkout: dev, main or a feature branch "
                             "(default: dev)")
    parser.add_argument("--container", action="store_true",
                        help="run the analyzer in its own container image, built from the branch; "
                             f"needs Docker and {' or '.join(CREDENTIALS)} (or {TOKEN_FILE}), "
                             "with --profile codex OPENAI_API_KEY")
    parser.add_argument("--profile", type=profile_name, metavar="NAME",
                        help="analyzer model profile, such as codex (OpenAI API) or codex-cli (Codex CLI "
                             "with a ChatGPT login, not with --container); the verifier keeps its own "
                             "(default: [analyzer] profile in suite.toml)")
    parser.add_argument("--checkout", type=Path,
                        help="analyzer checkout to clone (default: [analyzer] checkout in suite.toml)")
    parser.add_argument("--list", action="store_true", help="list the predefined targets")
    parser.add_argument("--branches", action="store_true",
                        help="list the analyzer's feature branches, which are untested or changed since "
                             "their last published run, and the commands to test the next one")
    parser.add_argument("--dry-run", action="store_true",
                        help="run only the analyzer preflight (repository access, provider setup); no model calls")
    parser.add_argument("--resume", action="store_true",
                        help="continue the latest run of each selected scan")
    parser.add_argument("--verify", action="store_true",
                        help="after each complete assessment, start the target app in Docker and "
                             "run the verifier against it; needs [targets.<name>.app] in suite.toml "
                             f"and {' or '.join(CREDENTIALS)} (or {TOKEN_FILE})")
    parser.add_argument("--verify-only", action="store_true",
                        help="run only the verifier, against the assessments already in results/")
    parser.add_argument("--with-base-url", action="store_true",
                        help="with --container: start the target app in Docker before the assessment "
                             "and pass the analyzer its --base-url, as --verify does, but run no "
                             "verifier; needs [targets.<name>.app] in suite.toml")
    parser.add_argument("--sca", action="store_true",
                        help="let the analyzer also check the versions in each target's lockfiles for known "
                             "vulnerabilities and malware and write an SBOM; no model calls, at most two "
                             "more findings, and a download of up to a few hundred MB per scan in its container")
    parser.add_argument("--verifier", default="dev", metavar="BRANCH",
                        help="verifier branch of the local checkout (default: dev)")
    parser.add_argument("--verifier-checkout", type=Path, metavar="PATH",
                        help="verifier checkout to clone (default: [verifier] checkout in suite.toml)")
    parser.add_argument("--local-verifier", action="store_true",
                        help="run the verifier from a venv on this machine instead of its container "
                             "image, so its proof browser (Google Chrome) takes screenshots and HTTP "
                             "images and confirms XSS findings; the app's port is published on "
                             "127.0.0.1, so SSRF and out-of-band findings stay unconfirmed")
    parser.add_argument("--publish", action="store_true",
                        help="run nothing; copy the newest complete run of each selected scan from "
                             ".work/runs to results/ and commit it")
    parser.add_argument("--all-runs", action="store_true",
                        help="with --publish: every complete run not published yet, not only the newest")
    parser.add_argument("--pause-after", choices=PAUSE_PHASES, metavar="PHASE",
                        help="let the analyzer stop before the phase after PHASE, a cheap compatibility "
                             "run; a scan that stops there passes, and --resume continues it. PHASE is "
                             "one of: " + ", ".join(PAUSE_PHASES))
    parser.add_argument("--budget", type=float, metavar="USD",
                        help="budget of each assessment in USD instead of the one in suite.toml")
    parser.add_argument("--verify-minutes", type=float, metavar="MINUTES",
                        help="time limit of each verification instead of the one in suite.toml; above "
                             f"{VERIFY_MINUTES} minutes the verifier's limit of model calls grows in "
                             "proportion, the cost limit stays")
    parser.add_argument("--verify-category", metavar="LIST",
                        help="verify only these classes or techniques, comma-separated as the "
                             "verifier's --category takes them, e.g. xss,sqli; the result is "
                             "published beside the assessment's full verification")
    parser.add_argument("--verify-findings", metavar="IDS",
                        help="verify only these findings, comma-separated, e.g. T-026,T-068; "
                             "overrides --verify-category")
    parser.add_argument("--compact", action="store_true",
                        help="one line per scan with its phase, cost and time; the analyzer's output "
                             "goes to its run directory and shows only when a scan fails")
    parser.add_argument("--commit", action="store_true",
                        help="publish and commit each scan right after it completed, as --publish does")
    parser.add_argument("--review", action="store_true",
                        help="run nothing; open appsec-analyzer review with Claude on the newest complete "
                             "assessment of one target and depth in .work/runs")
    opts = parser.parse_args()
    if opts.review and (opts.publish or opts.commit or opts.verify or opts.verify_only
                        or opts.with_base_url or opts.resume
                        or opts.dry_run or opts.container or opts.local_verifier or opts.pause_after
                        or opts.compact):
        parser.error("--review runs nothing; it takes only one target and --depth")
    if opts.publish and (opts.commit or opts.verify or opts.verify_only or opts.with_base_url
                         or opts.resume
                         or opts.dry_run or opts.container or opts.local_verifier):
        parser.error("--publish runs nothing; it takes only targets and --depth")
    if opts.all_runs and not opts.publish:
        parser.error("--all-runs goes with --publish")
    if opts.local_verifier and not (opts.verify or opts.verify_only):
        parser.error("--local-verifier needs --verify or --verify-only")
    if opts.verify and opts.verify_only:
        parser.error("--verify and --verify-only exclude each other")
    if opts.with_base_url and (opts.verify or opts.verify_only):
        parser.error("--with-base-url runs no verifier; --verify starts the app for the analyzer already")
    if opts.with_base_url and not opts.container:
        parser.error("--with-base-url needs --container: the analyzer's HTTPS check refuses loopback "
                     "addresses, so only its container reaches the app, on the app's network")
    if opts.verify_only and (opts.resume or opts.container):
        parser.error("--verify-only runs no analyzer; --resume and --container apply to the analyzer")
    if opts.sca and (opts.verify_only or opts.publish or opts.review):
        parser.error("--sca applies to assessments; not with --verify-only, --publish or --review")
    if (opts.pause_after or opts.compact) and (opts.verify or opts.verify_only or opts.dry_run
                                               or opts.publish or opts.with_base_url):
        parser.error("--pause-after and --compact apply to assessments only; not with --verify, "
                     "--verify-only, --with-base-url, --dry-run or --publish")
    verifying = opts.verify or opts.verify_only
    if opts.verify_minutes is not None and not verifying:
        parser.error("--verify-minutes needs --verify or --verify-only")
    if opts.verify_minutes is not None and opts.verify_minutes <= 0:
        parser.error("--verify-minutes takes a time above 0")
    for option, value, pattern, form in (
            ("--verify-category", opts.verify_category, CATEGORIES, "names such as xss,sqli"),
            ("--verify-findings", opts.verify_findings, FINDINGS, "numbers such as T-026,T-068")):
        if value is not None and not verifying:
            parser.error(f"{option} needs --verify or --verify-only")
        if value is not None and not pattern.fullmatch(value):
            parser.error(f"{option} takes comma-separated {form}")

    suite = load_suite()
    if opts.budget is not None:
        if opts.budget <= 0:
            parser.error("--budget takes an amount above 0")
        suite["budget_override"] = opts.budget
    suite["sca"] = opts.sca
    if opts.verify_minutes is not None:
        suite["verify_minutes"] = opts.verify_minutes
    if opts.verify_category:
        suite["verify_category"] = opts.verify_category
    if opts.verify_findings:
        suite["verify_findings"] = opts.verify_findings
    if opts.checkout:
        suite["analyzer"]["checkout"] = str(opts.checkout.resolve())
    if opts.verifier_checkout:
        suite["verifier"]["checkout"] = str(opts.verifier_checkout.resolve())
        suite["verifier"].pop("former_checkout", None)
    opts.profile = opts.profile or suite["analyzer"]["profile"]
    if opts.container and opts.profile not in CONTAINER_CREDENTIALS:
        parser.error(f"profile {opts.profile} does not run in the analyzer's container, which has only "
                     f"the credentials of {', '.join(CONTAINER_CREDENTIALS)} and no Codex or Copilot CLI; "
                     "leave out --container")
    if opts.list:
        list_targets(suite)
        return 0
    if opts.branches:
        return list_branches(suite)

    targets = select_targets(suite, opts.targets)
    depths = select_depths(suite, opts.depth)
    scans = [(name, depth) for name in targets for depth in depths]
    if opts.publish:
        return publish_scans(scans, opts.all_runs)
    if opts.review:
        if len(scans) != 1:
            parser.error("--review opens one review; name one target and at most one --depth")
        return review_scan(suite, *scans[0])

    # Printed before anything starts: what the suite tests, and how.
    view = None
    if opts.compact:
        view = Compact(scans, {name: suite["targets"][name]["about"] for name, _ in scans},
                       {name: suite["targets"][name]["known_failure"] for name, _ in scans
                        if "known_failure" in suite["targets"][name]})
        compact_header(suite, scans, depths, opts)
        view.draw()
    else:
        say(paint("appsec-analyzer test suite", BOLD))
        say()
        size = max(map(len, targets))
        rows = []
        for name in targets:
            row = f"{paint(name.ljust(size), BOLD)}  {paint(suite['targets'][name]['about'], DIM)}"
            if verifying and "app" not in suite["targets"][name]:
                row += paint(" · no app, not verified", YELLOW)
            elif opts.with_base_url and "app" not in suite["targets"][name]:
                row += paint(" · no app, no --base-url", YELLOW)
            rows.append(row)
        field("Targets", ("\n" + " " * (LABEL_WIDTH + 3)).join(rows))
        field("Depths", ", ".join(depths))
        if not opts.verify_only:
            place = "in its container image" if opts.container else "from its local clone"
            field("Assessment", wrapped(f"appsec-analyzer {opts.analyzer}, profile {opts.profile}, "
                                        f"{place}: reads each target's code and writes a report "
                                        "with its findings"
                                        + ("; checks the headers of the target's app, started in "
                                           "Docker, through --base-url" if opts.with_base_url else "")))
        if verifying:
            how = ("from a venv on this machine, with the proof browser; SSRF and out-of-band findings "
                   "stay unconfirmed, the app cannot reach its callback" if opts.local_verifier
                   else "in its container image, without the proof browser: no images, no XSS proofs")
            field("Verification", wrapped(f"appsec-verifier {opts.verifier}: starts each target's app "
                                          f"in Docker and tests the findings against it; {how}"))
        assess = 0 if opts.verify_only else sum(budget(suite, n, d) for n, d in scans)
        verify = sum(cost_limit(suite, n) for n, _ in scans) if verifying else 0
        split = f" (assessment {assess:g} + verification {verify:g})" if assess and verify else ""
        field("Scans", f"{len(scans)} · up to USD {assess + verify:g} in total{split}")
        if opts.pause_after:
            field("Pause", f"after {opts.pause_after}; a scan that gets there passes")
        if opts.dry_run:
            field("Mode", paint("dry run: preflight only, no model calls", YELLOW))
        elif opts.resume:
            field("Mode", paint("resume the latest run of each scan", YELLOW))
        elif opts.verify_only:
            field("Mode", paint(f"verify only: the newest assessments of analyzer {opts.analyzer}, "
                                f"profile {opts.profile}, in results/", YELLOW))
        field("Results", f"{shown(WORK / 'runs')}/<target>/<depth>/<time>/; "
              + ("copied to results/ and committed after each scan" if opts.commit and not opts.dry_run
                 else "--publish copies them to results/ and commits them"))

    if not opts.compact:
        rule("Preparation")
    # A local verifier uses this machine's claude login, as the local analyzer does.
    analyzer_keys = CONTAINER_CREDENTIALS[opts.profile] if opts.container and not opts.verify_only else ()
    # The verifier in its container always uses Claude; the analyzer's container only with that profile.
    needs_claude = analyzer_keys is CREDENTIALS or (verifying and not opts.local_verifier)
    other_keys = () if analyzer_keys is CREDENTIALS else analyzer_keys
    needs_token = needs_claude or bool(other_keys)
    plan = [(title, "") for title, needed in (
        ("Credentials", needs_token), ("Analyzer", not opts.verify_only),
        ("Verifier", verifying)) if needed]
    prep = CompactSteps(plan, view) if opts.compact else Steps(plan)
    if needs_token:
        prep.begin("Credentials")
        found = [n for n in other_keys if os.environ.get(n)]
        problem = (f"profile {opts.profile} in the analyzer's container needs {' or '.join(other_keys)}"
                   if other_keys and not found else "")
        given = next((n for n in CREDENTIALS if os.environ.get(n)), "")
        if needs_claude and not problem:
            problem = load_token_file()
        # Also for a dry run: the verifier's preflight checks the model first, and a JSON login
        # the assessment names costs one model call for its field names.
        if not problem and verifying and not opts.local_verifier \
                and not any(os.environ.get(n) for n in CREDENTIALS):
            problem = (f"the verifier runs in a container and needs {' or '.join(CREDENTIALS)}, "
                       f"or the token from claude setup-token in {TOKEN_FILE}; "
                       "a claude login does not carry into it")
        if problem:
            prep.end(False, paint(problem, RED))
            return 2
        shown_keys = [f"{n} from the environment" for n in found]
        if needs_claude:
            shown_keys.append(
                f"{given} from the environment" if given else
                f"CLAUDE_CODE_OAUTH_TOKEN from {TOKEN_FILE}" if os.environ.get("CLAUDE_CODE_OAUTH_TOKEN")
                else paint("none set; a claude login does not carry into the container", YELLOW))
        prep.end(True, " · ".join(shown_keys))
    try:
        runner = None if opts.verify_only else Suite(suite, opts.analyzer, opts.container, prep,
                                                     opts.profile)
        verifier = Verifier(suite, opts.verifier, prep, opts.local_verifier) if verifying else None
    except subprocess.CalledProcessError as err:
        prep.end(False, paint(failure(err), RED))
        return 2
    except FileNotFoundError as err:
        prep.end(False, paint(f"{err.filename} not found", RED))
        return 2
    except MissingOption as err:
        prep.end(False, paint(str(err), RED))
        return 2
    except KeyboardInterrupt:  # docker build and git got it too and stopped
        prep.end(False, "interrupted")
        return 130
    if runner and verifier:
        runner.rerun += (f" --verify --verifier {opts.verifier}"  # a resumed run keeps its HTTPS check
                         + (" --local-verifier" if opts.local_verifier else ""))
    if runner and opts.with_base_url:
        runner.rerun += " --with-base-url"  # a resumed run keeps its HTTPS check
    if runner and opts.sca:
        runner.rerun += " --sca"

    if opts.compact or opts.pause_after:
        runner.rerun += (" --compact" if opts.compact else "") \
                        + (f" --pause-after {opts.pause_after}" if opts.pause_after else "")
    if opts.compact:
        return run_compact(scans, runner, opts, view)

    outcomes = []

    def report(outcome: Outcome, steps: Steps) -> None:
        if not outcome.ok:
            steps.skip_rest()
        say()
        say("  " + outcome.line())
        for label, value in outcome.notes:
            field(label, value)
        outcomes.append(outcome)

    for index, (name, depth) in enumerate(scans, 1):
        rule(f"[{index}/{len(scans)}] {name} · {depth}")
        kind = "assessment"
        # One app for both runs: started by the first that needs it, removed after both.
        target = suite["targets"][name]
        app = (App(name, target["app"], opts.local_verifier)
               if (verifier or opts.with_base_url) and "app" in target else None)
        steps = Steps(scan_plan(suite, name, depth, runner, verifier, opts.dry_run, opts.resume,
                                opts.commit, opts.with_base_url))
        first = len(outcomes)
        scan_header(suite, name, depth, bool(runner), bool(verifier), opts.dry_run, opts.local_verifier,
                    opts.with_base_url)
        if steps.plan:
            say()
            steps.show()
            say()
        try:
            run_dir = None
            if runner:
                report(runner.run(name, depth, opts.resume, opts.dry_run, steps, verifier, app,
                                  pause_after=opts.pause_after), steps)
                run_dir = outcomes[-1].run_dir
            if verifier and (not runner or outcomes[-1].ok):
                kind = "verification"
                report(verifier.run(name, depth, opts.dry_run, steps, app, run_dir, opts.analyzer,
                                            opts.profile), steps)
            # Not after a failure; a verification skipped for want of an app does not count as one.
            complete = [o for o in outcomes[first:] if o.status == "complete"]
            if opts.commit and complete and not any(o.status in ("failed", "timed out") for o in outcomes[first:]):
                kind = "publish"
                steps.begin("Publish")
                sha, count, dest = publish_run(complete[-1].run_dir, name, depth)
                steps.end(True, f"{shown(dest)}/ · {count} files · "
                                + (f"committed {sha}" if sha else "unchanged, nothing to commit"))
                for outcome in complete:
                    outcome.status, outcome.detail = "committed", sha
        except KeyboardInterrupt:
            say()
            if kind == "assessment":
                say(paint("Interrupted.", YELLOW, BOLD) + " Continue with: "
                    f"{runner.rerun} --resume {name} --depth {depth}")
            else:
                say(paint("Interrupted.", YELLOW, BOLD) + " The app container is removed; "
                    f"the verifier's files stay in {shown(WORK / 'runs' / name / depth)}/.")
            return 130
        except subprocess.CalledProcessError as err:
            if steps.running:
                steps.end(False, failure(err, 2))
            report(Outcome(name, depth, "failed",
                           f"({shlex.join(err.cmd[:2])} exit {err.returncode})", kind=kind), steps)
        finally:
            if app:
                app.down()

    print_summary(outcomes)
    return 0 if all(o.ok for o in outcomes) else 1


if __name__ == "__main__":
    sys.exit(main())
