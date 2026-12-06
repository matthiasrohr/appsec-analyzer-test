#!/usr/bin/env python3.12
"""Run full appsec-analyzer assessments of predefined targets and commit the reports.

  ./run-suite.py --list
  ./run-suite.py                              # [defaults] targets and depths
  ./run-suite.py juice-shop dvwa --depth quick
  ./run-suite.py '*goat' --depth all --analyzer main
  ./run-suite.py --dry-run '*'                # preflight only, no model calls
  ./run-suite.py --resume juice-shop --depth thorough
  ./run-suite.py --container juice-shop       # analyzer in its own container image
  ./run-suite.py --container --verify juice-shop   # then the verifier against the app in Docker
  ./run-suite.py --verify-only juice-shop     # verifier only, against the assessment in results/
  ./run-suite.py --verify-only --local-verifier juice-shop  # verifier from a venv, with the proof browser
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import fnmatch
import json
import os
import re
import secrets
import shlex
import shutil
import subprocess
import sys
import tempfile
import textwrap

if sys.version_info < (3, 12):
    sys.exit(f"run-suite.py needs Python 3.12; python {sys.version.split()[0]} started it.\n"
             "Start it as ./run-suite.py, which uses python3.12, or with python3.12 run-suite.py.")

import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORK = ROOT / ".work"
RESULTS = ROOT / "results"
# In each run directory: the analyzer branch that started it, so --resume picks a run of the same branch.
BRANCH_FILE = "analyzer-branch"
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
DOLLARS = re.compile(r"\$([0-9]+(?:\.[0-9]+)?) of \$")
# Published verifier files, renamed with the slug; its annotated copies of the
# assessment carry the slug already. Evidence and the agent log stay in .work.
VERIFIER_FILES = {"verification.md": "verification-{slug}.md",
                  "verification.yaml": "verification-{slug}.yaml",
                  "console.log": "console-verification-{slug}.log"}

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
    status: str  # committed, dry run, failed, skipped
    detail: str = ""
    findings: str = ""
    cost: str = ""
    seconds: int | None = None
    notes: list[tuple[str, str]] = dataclasses.field(default_factory=list)
    kind: str = "assessment"  # or verification
    verdicts: str = ""  # the verifier's tally, e.g. '7 confirmed · 1 inconclusive'
    run_dir: Path | None = None  # of a committed assessment: its verification goes there too

    @property
    def ok(self) -> bool:
        return self.status in ("committed", "dry run")

    def status_text(self) -> str:
        colour = {"committed": GREEN, "dry run": YELLOW}.get(self.status, RED)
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


def cost_limit(suite: dict, name: str) -> float:
    """The verifier's cost limit for the target's app; 0 without an app."""
    app = suite["targets"][name].get("app")
    return app.get("cost_limit", suite["verifier"]["cost_limit"]) if app else 0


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


def latest_run(name: str, depth: str, branch: str) -> Path | None:
    """The newest run of this scan whose assessment the analyzer branch started, for --resume."""
    marks = sorted((WORK / "runs" / name / depth).glob(f"*/{BRANCH_FILE}"), reverse=True)
    return next((mark.parent for mark in marks if mark.read_text().strip() == branch), None)


def verification_dir(run: Path | None, name: str, depth: str) -> Path:
    """verification/ next to the run's assessment; in a run of its own for --verify-only
    or when the run was verified before."""
    if not run or (run / "verification").exists():
        run = new_run_dir(name, depth)
    return run / "verification"


def prepare_clone(kind: str, cfg: dict, branch: str) -> Path:
    """Clone the local analyzer or verifier checkout once, then move to the tip of its branch."""
    clone = WORK / kind / branch
    checkout = str(Path(cfg["checkout"]).expanduser())
    if not (clone / ".git").exists():
        clone.parent.mkdir(parents=True, exist_ok=True)
        git("clone", "--quiet", "--no-checkout", checkout, str(clone))
    git("remote", "set-url", "origin", checkout, cwd=clone)  # --checkout may name another one
    git("fetch", "--quiet", "--prune", "origin", cwd=clone)
    git("checkout", "--quiet", "--force", "-B", branch, f"origin/{branch}", cwd=clone)
    return clone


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
    checked(*pip, "--require-hashes", "-r", str(clone / "requirements.lock"))
    # setup.py copies whole runtime directories; as in the verifier's image, only tracked files go in.
    git("clean", "-ffdxq", cwd=clone)
    checked(*pip, "--no-deps", "--no-build-isolation", str(clone))
    (venv / "complete").touch()
    return venv


def build_image(clone: Path, commit: str, name: str = "appsec-analyzer-suite") -> str:
    """Build the analyzer's or verifier's own image from its Dockerfile in the clone."""
    tag = f"{name}:{commit[:12]}"
    docker("build", "--quiet", "--tag", tag, str(clone))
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


def write_scope(outdir: Path, url: str, marker: dict | None, name: str, depth: str) -> Path:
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
    path = outdir / "scope.yaml"
    path.touch(mode=0o600)
    path.write_text(json.dumps(scope, indent=2) + "\n")
    return path


def verifier_summary(console: Path) -> list[str]:
    """The Verdicts and Run rows of the verifier's closing block in console.log."""
    if not console.is_file():
        return []
    rows, open_row = [], False
    for line in console.read_text(errors="replace").splitlines():
        line = ANSI.sub("", line).rstrip()
        row = VERIFIER_ROW.match(line)
        if row:
            rows.append(f"{row.group(1)}: {row.group(2).strip()}")
        elif open_row and line.startswith(" " * 15):
            rows[-1] += " " + line.strip()  # a long value wraps under its column
            continue
        open_row = bool(row)
    return rows


def publish_verification(outdir: Path, dest: Path, slug: str) -> list[str]:
    """Replace this slug's verifier files in dest with those of the run."""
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
        if src.is_file() and not src.is_symlink():
            shutil.copyfile(src, dest / dst_name)
            written.append(dst_name)
    return written


class Suite:
    def __init__(self, suite: dict, branch: str, container: bool, steps: Steps) -> None:
        self.suite = suite
        self.cfg = suite["analyzer"]
        self.branch = branch
        steps.begin("Analyzer", f"{branch}: fetching the branch from {self.cfg['checkout']}")
        isolate_work_dir()
        self.clone = prepare_clone("analyzer", self.cfg, branch)
        self.commit = git("rev-parse", "HEAD", cwd=self.clone)
        if container:
            steps.update(f"{branch} {self.commit[:8]}: building its container image; "
                         "the first build takes a few minutes")
        self.image = build_image(self.clone, self.commit) if container else None
        self.user = container_user() if container else None
        self.rerun = f"./run-suite.py{' --container' if container else ''} --analyzer {branch}"
        # FORCE_COLOR keeps the colours in console.log when stdout is no terminal. NO_COLOR
        # would win over it and leave the published log without colours, so it stays out.
        self.env = {**{k: v for k, v in os.environ.items() if k != "NO_COLOR"},
                    "PYTHONPATH": str(self.clone), "FORCE_COLOR": "1"}
        self.version = self.analyzer("--version", capture=True).stdout.strip()
        steps.end(True, " · ".join(filter(None, (branch, self.version.removeprefix("appsec-analyzer "),
                                                 self.image, steps.elapsed()))))

    def command(self, args: list[str] | tuple[str, ...], mount: Path | None = None,
                network: str | None = None) -> list[str]:
        """The analyzer command, run from the clone or in its container image."""
        if not self.image:
            return [self.cfg["python"], "-m", "appsec_analyzer", *args]
        # The rights from the analyzer's docs/container.md. The container sees only
        # the directory of its run, under the same path, so paths in args hold.
        run = ["docker", "run", "--rm", "--user", self.user, "--cap-drop", "ALL",
               "--security-opt", "no-new-privileges", "--env", "FORCE_COLOR=1",
               *(f"--env={name}" for name in CREDENTIALS if os.environ.get(name))]
        if mount:
            run += ["--volume", f"{mount}:{mount}"]
        if network:
            run += ["--network", network]
        return [*run, self.image, *args]

    def analyzer(self, *args: str, capture: bool = False,
                 mount: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(self.command(args, mount), cwd=self.clone, env=self.env, text=True,
                              stdout=subprocess.PIPE if capture else None)

    def run(self, name: str, depth: str, resume: bool, dry_run: bool, steps: Steps,
            verifier: Verifier | None = None, app: App | None = None) -> Outcome:
        target = self.suite["targets"][name]
        # The app of a run with the verifier also serves the analyzer's HTTPS check, from its container.
        app = app if self.image and not dry_run else None
        limit = budget(self.suite, name, depth)
        slug = f"{name}-{depth}"

        run_dir = latest_run(name, depth, self.branch) if resume else new_run_dir(name, depth)
        if not run_dir:
            steps.begin("Assessment")
            steps.end(False, "no earlier run to resume")
            return Outcome(name, depth, "skipped", "(no earlier run)")
        outdir = run_dir / "assessment"
        # The analyzer clones the latest commit of the default branch itself.
        args = ["assess", "--repo", target["repo"], "--output", str(outdir),
                "--profile", self.cfg["profile"], "--assessment-depth", depth,
                "--budget", str(limit), "--non-interactive", "--console-log", "color",
                "--slug", slug, *self.cfg.get("args", []), *target.get("args", [])]
        if app:
            args += ["--base-url", app.service_url, "--expected-exposure", "internal"]
        if resume:
            args.append("--resume")
        command = paint(wrapped(shown("appsec-analyzer " + shlex.join(args))), DIM)

        if dry_run:
            steps.begin("Preflight", "appsec-analyzer preflight (no model calls)", output_follows=True)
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

        if app:
            steps.begin("App", f"starting {app.cfg['compose']}")
            if problem := app.check():
                steps.end(False, problem)
                return Outcome(name, depth, "failed", "(compose file)")
            status = app.start(verifier)
            steps.end(True, f"{app.short_image} · answered {status} · the analyzer reaches it at "
                            f"{app.service_url} · {steps.elapsed()}")
        verb = "resuming" if resume else "running"
        steps.begin("Assessment", f"{verb}, working files in {shown(outdir)}", output_follows=True)
        say(f"  {' ' * LABEL_WIDTH} {command}")
        say()
        run_dir.mkdir(parents=True, exist_ok=True)
        (run_dir / BRANCH_FILE).write_text(self.branch + "\n")
        started = now()
        proc = subprocess.Popen(self.command(args, mount=run_dir, network=app.network if app else None),
                                cwd=self.clone, env=self.env)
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

        steps.begin("Publish")
        dest = RESULTS / name
        written = publish(outdir, dest, slug, deliverables)
        summary = closing_summary(outdir / "console.log")
        manifest = {
            "target": {"name": name, "repo": target["repo"], "branch": branch, "commit": commit},
            "depth": depth,
            "analyzer": {"branch": self.branch, "commit": self.commit,
                         "version": self.version, "image": self.image},
            "app": {"compose": app.cfg["compose"], "image": app.image} if app else None,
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

        steps.begin("Commit")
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
                       seconds=seconds, notes=[("Report", shown(report))], run_dir=run_dir)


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

    def start(self, verifier: Verifier) -> str:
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

    def probe(self, verifier: Verifier, *args: str) -> subprocess.CompletedProcess:
        """apps/probe.py with the verifier image's Python, in the app's network namespace;
        for a local verifier with this Python, against the published port."""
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
        steps.begin("Verifier", f"{branch}: fetching the branch from {self.cfg['checkout']}")
        isolate_work_dir()
        self.clone = prepare_clone("verifier", self.cfg, branch)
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
            self.image = build_image(self.clone, self.commit, "appsec-verifier-suite")
            self.user = container_user()
            self.version = docker("run", "--rm", self.image, "--version").stdout.strip()
        steps.end(True, f"{branch} · {self.version} · {self.image or shown(self.venv)} · {steps.elapsed()}")

    @property
    def mode(self) -> str:
        """How the verifier ran, for the console, the manifest and the commit."""
        return "local, with the proof browser" if self.local else "container, without the proof browser"

    def intrusive(self, name: str) -> bool:
        """Whether verify may send write requests: [verifier] intrusive, which an app can override."""
        app = self.suite["targets"][name].get("app", {})
        return app.get("intrusive", self.cfg.get("intrusive", False)) is True

    def command(self, args: list[str], app: App, mounts: list[tuple[Path, bool]],
                env_names: list[str]) -> list[str]:
        """The verifier command in its image, inside the app's network namespace.

        The rights as for the analyzer's container. The container sees the
        target's results and source read-only and its own output directory, each
        under the same path, so paths in args hold. A local verifier runs from its venv.
        """
        if self.local:
            return [str(self.venv / "bin" / "appsec-verifier"), *args]
        names = [n for n in CREDENTIALS if os.environ.get(n)] + env_names
        run = ["docker", "run", "--rm", "--network", f"container:{app.container}",
               "--user", self.user, "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
               "--env", "FORCE_COLOR=1", *(f"--env={name}" for name in names)]
        for path, read_only in mounts:
            run += ["--volume", f"{path}:{path}{':ro' if read_only else ''}"]
        return [*run, self.image, *args]

    def run(self, name: str, depth: str, dry_run: bool, steps: Steps,
            app: App | None = None, run_dir: Path | None = None) -> Outcome:
        target = self.suite["targets"][name]
        cfg = target.get("app")
        if not cfg:
            return Outcome(name, depth, "skipped", "(no app in suite.toml)", kind="verification")
        say()
        slug = f"{name}-{depth}"
        dest = RESULTS / name
        assessment = dest / f"appsec-assessment-{slug}.yaml"
        limit = cost_limit(self.suite, name)
        if not assessment.is_file():
            steps.begin("Source")
            steps.end(False, f"no assessment yet; run one first, e.g. make {name}-full-test")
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
            scope = write_scope(outdir, app.url, marker, name, depth)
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
                        "--console-log", "color", "--overwrite",
                        *(["--allow-intrusive"] if self.intrusive(name) else []),
                        *self.cfg.get("args", []), *cfg.get("args", [])]
            mounts = [(dest, True), (outdir, False)] + ([(source, True)] if source else [])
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
            proc = subprocess.Popen(self.command(args, app, mounts, list(env)), env=run_env)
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

        # Exit 3: a limit ended the run; the report holds what was tested until then.
        ok = code in (0, 3) and (outdir / "verification.yaml").is_file()
        steps.end(ok, f"exit {code} after {duration(seconds)}"
                      + (" · limit reached" if code == 3 else ""))
        if not ok:
            return Outcome(name, depth, "failed", f"(exit {code})", seconds=seconds,
                           kind="verification", notes=[*notes, ("Files", shown(outdir))])

        steps.begin("Publish")
        written = publish_verification(outdir, dest, slug)
        summary = verifier_summary(outdir / "console.log")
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
            "profile": self.cfg["profile"],
            "command": ["appsec-verifier", *args],
            "started": started.isoformat(timespec="seconds"),
            "finished": finished.isoformat(timespec="seconds"),
            "duration_seconds": seconds,
            "exit_code": code,
            "summary": summary,
        }
        (dest / f"run-verification-{slug}.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        rel = str(dest.relative_to(ROOT))
        steps.end(True, f"{rel}/ · {len(written) + 1} files")

        steps.begin("Commit")
        verdicts = summary_value(summary, "Verdicts")
        body = [*summary, "",
                f"Verifier: {self.version} ({self.commit}), {self.mode}",
                f"App: {app.image}",
                f"Assessment: {shown(assessment)}, target @ {commit or 'unknown commit'}",
                f"Cost limit USD {limit:g}, profile {self.cfg['profile']}"]
        files = f":(glob){rel}/*-{slug}.*"
        try:
            git("add", "--all", "--", files)
            git("commit", "--quiet",
                "-m", f"{name} {depth} verification ({self.branch} {self.commit[:8]}): "
                      f"{verdicts or 'complete'}",
                "-m", "\n".join(body), "--", files)
        except subprocess.CalledProcessError as err:
            steps.end(False, f"git {err.cmd[1]} failed with exit {err.returncode}")
            return Outcome(name, depth, "failed", "(commit)", seconds=seconds, kind="verification",
                           notes=[*notes, ("Results", f"{rel}/ (not committed)")])
        sha = git("rev-parse", "--short", "HEAD")
        steps.end(True, sha)
        cost = DOLLARS.search(summary_value(summary, "Run"))
        if code == 3:
            notes.append(("Limit", "a limit ended the run; not every finding was tested"))
        return Outcome(name, depth, "committed", sha, verdicts=verdicts,
                       cost=f"USD {cost.group(1)}" if cost else "", seconds=seconds,
                       kind="verification",
                       notes=[*notes, ("Report", shown(dest / f"verification-{slug}.md"))])


def list_targets(suite: dict) -> None:
    defaults = suite["defaults"]["targets"]
    rows = []
    for name, target in suite["targets"].items():
        mark = paint("●", GREEN) if name in defaults else " "
        limits = " / ".join(f"{budget(suite, name, d):g}" for d in DEPTHS)
        app = paint("✓", GREEN) if "app" in target else ""
        rows.append((mark, paint(name, BOLD) if name in defaults else name,
                     limits, app, target["about"]))
    say(paint("Predefined targets", BOLD))
    say()
    table(("", "Target", "Budget USD", "App", "Application"), rows)
    say()
    say(paint(f"  ● default target · default depth: {', '.join(suite['defaults']['depths'])}"
              f" · budget per depth: {' / '.join(DEPTHS)}", DIM))
    say(paint("  The analyzer clones the latest commit of each repository's default branch.", DIM))
    say(paint("  ✓ App: starts in Docker for --verify, from apps/<target>/compose.yaml.", DIM))


def scan_plan(suite: dict, name: str, depth: str, runner: Suite | None, verifier: Verifier | None,
              dry_run: bool, resume: bool) -> list[tuple[str, str]]:
    """The steps of one scan in the order they run, each with what it does."""
    app = suite["targets"][name].get("app") if verifier else None
    dest = f"{shown(RESULTS / name)}/"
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
                 ("Publish", f"copy the report to {dest}"),
                 ("Commit", "commit the assessment")]
    if app:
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
            plan += [("Verification", "appsec-verifier sends requests to the app to confirm or "
                                      f"refute each finding{writes}"),
                     ("Publish", f"copy the verification and the annotated report to {dest}"),
                     ("Commit", "commit the verification")]
    return plan


def scan_header(suite: dict, name: str, depth: str, assess: bool, verify: bool,
                dry_run: bool, local: bool = False) -> None:
    """What one scan tests: code, app, budget and where the results go."""
    target = suite["targets"][name]
    app = target.get("app") if verify else None
    field("Target", f"{paint(name, BOLD, CYAN)}  {paint(target['about'], DIM)}")
    field("Code", target["repo"] + paint(", latest commit of the default branch" if assess else
                                         ", the commit the assessment in results/ scanned", DIM))
    if app:
        users = len(app.get("accounts", []))
        logins = [f"{users} user account{'s' * (users != 1)}"] if users else []
        if app.get("admin"):
            logins.append("an admin")
        port = "port published on 127.0.0.1 only" if local else "no published port"
        field("App", wrapped(f"{app['compose']} in Docker, {port}"
                             + (f" · logins: {' and '.join(logins)}" if logins else "")))
    elif verify:
        field("App", paint("none in suite.toml, so no verification", YELLOW))
    budgets = ([f"assessment USD {budget(suite, name, depth):g}"] if assess else []) + \
              ([f"verification USD {cost_limit(suite, name):g}"] if app else [])
    if budgets and not dry_run:
        field("Budget", " · ".join(budgets))
    field("Results", f"{shown(RESULTS / name)}/*-{name}-{depth}.*")


def print_summary(outcomes: list[Outcome]) -> None:
    rule("Summary")
    rows = [(o.name, o.depth, o.kind, o.status_text(),
             o.verdicts.split(" · ")[0] if o.verdicts else findings_text(o.findings, compact=True),
             o.cost, duration(o.seconds) if o.seconds is not None else "")
            for o in outcomes]
    table(("Target", "Depth", "Run", "Result", "Findings", "Cost", "Time"), rows)
    totals = []
    for status, colour in (("committed", GREEN), ("dry run", YELLOW),
                           ("failed", RED), ("skipped", RED)):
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
    uncounted = any(o.status == "failed" and o.seconds and not o.cost for o in outcomes)
    if spent or uncounted:
        split = " + ".join(f"{kind} {usd:.2f}" for kind, usd in spent.items())
        field("Total cost", f"USD {sum(spent.values()):.2f}"
              + (f" ({split})" if len(spent) > 1 else "")
              + (paint(" · failed runs not counted", YELLOW) if uncounted else ""))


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
                             f"needs Docker and {' or '.join(CREDENTIALS)} (or {TOKEN_FILE})")
    parser.add_argument("--checkout", type=Path,
                        help="analyzer checkout to clone (default: [analyzer] checkout in suite.toml)")
    parser.add_argument("--list", action="store_true", help="list the predefined targets")
    parser.add_argument("--dry-run", action="store_true",
                        help="run only the analyzer preflight (repository access, provider setup); no model calls")
    parser.add_argument("--resume", action="store_true",
                        help="continue the latest run of each selected scan")
    parser.add_argument("--verify", action="store_true",
                        help="after each committed assessment, start the target app in Docker and "
                             "run the verifier against it; needs [targets.<name>.app] in suite.toml "
                             f"and {' or '.join(CREDENTIALS)} (or {TOKEN_FILE})")
    parser.add_argument("--verify-only", action="store_true",
                        help="run only the verifier, against the assessments already in results/")
    parser.add_argument("--verifier", default="main", metavar="BRANCH",
                        help="verifier branch of the local checkout (default: main)")
    parser.add_argument("--local-verifier", action="store_true",
                        help="run the verifier from a venv on this machine instead of its container "
                             "image, so its proof browser (Google Chrome) takes screenshots and HTTP "
                             "images and confirms XSS findings; the app's port is published on "
                             "127.0.0.1, so SSRF and out-of-band findings stay unconfirmed")
    opts = parser.parse_args()
    if opts.local_verifier and not (opts.verify or opts.verify_only):
        parser.error("--local-verifier needs --verify or --verify-only")
    if opts.verify and opts.verify_only:
        parser.error("--verify and --verify-only exclude each other")
    if opts.verify_only and (opts.resume or opts.container):
        parser.error("--verify-only runs no analyzer; --resume and --container apply to the analyzer")
    verifying = opts.verify or opts.verify_only

    suite = load_suite()
    if opts.checkout:
        suite["analyzer"]["checkout"] = str(opts.checkout.resolve())
    if opts.list:
        list_targets(suite)
        return 0

    targets = select_targets(suite, opts.targets)
    depths = select_depths(suite, opts.depth)
    scans = [(name, depth) for name in targets for depth in depths]

    # Printed before anything starts: what the suite tests, and how.
    say(paint("appsec-analyzer test suite", BOLD))
    say()
    size = max(map(len, targets))
    rows = []
    for name in targets:
        row = f"{paint(name.ljust(size), BOLD)}  {paint(suite['targets'][name]['about'], DIM)}"
        if verifying and "app" not in suite["targets"][name]:
            row += paint(" · no app, not verified", YELLOW)
        rows.append(row)
    field("Targets", ("\n" + " " * (LABEL_WIDTH + 3)).join(rows))
    field("Depths", ", ".join(depths))
    if not opts.verify_only:
        place = "in its container image" if opts.container else "from its local clone"
        field("Assessment", wrapped(f"appsec-analyzer {opts.analyzer}, {place}: reads each "
                                    "target's code and writes a report with its findings"))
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
    if opts.dry_run:
        field("Mode", paint("dry run: preflight only, no model calls", YELLOW))
    elif opts.resume:
        field("Mode", paint("resume the latest run of each scan", YELLOW))
    elif opts.verify_only:
        field("Mode", paint("verify only: the assessments already in results/", YELLOW))
    field("Results", shown(RESULTS) + "/<target>/*-<target>-<depth>.*")

    rule("Preparation")
    # A local verifier uses this machine's claude login, as the local analyzer does.
    needs_token = opts.container or (verifying and not opts.local_verifier)
    prep = Steps([(title, "") for title, needed in (
        ("Credentials", needs_token), ("Analyzer", not opts.verify_only),
        ("Verifier", verifying)) if needed])
    if needs_token:
        prep.begin("Credentials")
        given = next((n for n in CREDENTIALS if os.environ.get(n)), "")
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
        prep.end(True, f"{given} from the environment" if given else
                 f"CLAUDE_CODE_OAUTH_TOKEN from {TOKEN_FILE}" if os.environ.get("CLAUDE_CODE_OAUTH_TOKEN")
                 else paint("none set; a claude login does not carry into the container", YELLOW))
    try:
        runner = None if opts.verify_only else Suite(suite, opts.analyzer, opts.container, prep)
        verifier = Verifier(suite, opts.verifier, prep, opts.local_verifier) if verifying else None
    except subprocess.CalledProcessError as err:
        prep.end(False, paint(f"{shlex.join(err.cmd)} failed with exit {err.returncode}", RED))
        return 2
    except FileNotFoundError as err:
        prep.end(False, paint(f"{err.filename} not found", RED))
        return 2
    if runner and verifier:
        runner.rerun += (f" --verify --verifier {opts.verifier}"  # a resumed run keeps its HTTPS check
                         + (" --local-verifier" if opts.local_verifier else ""))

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
        app = App(name, target["app"], opts.local_verifier) if verifier and "app" in target else None
        steps = Steps(scan_plan(suite, name, depth, runner, verifier, opts.dry_run, opts.resume))
        scan_header(suite, name, depth, bool(runner), bool(verifier), opts.dry_run, opts.local_verifier)
        if steps.plan:
            say()
            steps.show()
            say()
        try:
            run_dir = None
            if runner:
                report(runner.run(name, depth, opts.resume, opts.dry_run, steps, verifier, app), steps)
                run_dir = outcomes[-1].run_dir
            if verifier and (not runner or outcomes[-1].ok):
                kind = "verification"
                report(verifier.run(name, depth, opts.dry_run, steps, app, run_dir), steps)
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
                steps.end(False, f"{shlex.join(err.cmd[:2])} failed with exit {err.returncode}")
            report(Outcome(name, depth, "failed",
                           f"({shlex.join(err.cmd[:2])} exit {err.returncode})", kind=kind), steps)
        finally:
            if app:
                app.down()

    print_summary(outcomes)
    return 0 if all(o.ok for o in outcomes) else 1


if __name__ == "__main__":
    sys.exit(main())
