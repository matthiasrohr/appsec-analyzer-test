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
    kind: str = "assessment"  # or verification
    verdicts: str = ""  # the verifier's tally, e.g. '7 confirmed · 1 inconclusive'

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


def build_image(clone: Path, commit: str, name: str = "appsec-analyzer-suite") -> str:
    """Build the analyzer's or verifier's own image from its Dockerfile in the clone."""
    tag = f"{name}:{commit[:12]}"
    say(paint(f"Building container image {tag} …", DIM))
    subprocess.run(["docker", "build", "--quiet", "--tag", tag, str(clone)],
                   check=True, stdout=subprocess.DEVNULL)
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
    done = subprocess.run(["docker", *args], text=True, capture_output=True)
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
    def __init__(self, suite: dict, branch: str, container: bool) -> None:
        self.suite = suite
        self.cfg = suite["analyzer"]
        self.branch = branch
        isolate_work_dir()
        self.clone = prepare_clone("analyzer", self.cfg, branch)
        self.commit = git("rev-parse", "HEAD", cwd=self.clone)
        self.image = build_image(self.clone, self.commit) if container else None
        self.user = container_user() if container else None
        self.rerun = f"./run-suite.py{' --container' if container else ''} --analyzer {branch}"
        # FORCE_COLOR keeps the colours in console.log when stdout is no terminal. NO_COLOR
        # would win over it and leave the published log without colours, so it stays out.
        self.env = {**{k: v for k, v in os.environ.items() if k != "NO_COLOR"},
                    "PYTHONPATH": str(self.clone), "FORCE_COLOR": "1"}
        self.version = self.analyzer("--version", capture=True).stdout.strip()

    def command(self, args: list[str] | tuple[str, ...], mount: Path | None = None,
                network: str | None = None) -> list[str]:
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
        if network:
            run += ["--network", network]
        return [*run, self.image, *args]

    def analyzer(self, *args: str, capture: bool = False,
                 mount: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(self.command(args, mount), cwd=self.clone, env=self.env, text=True,
                              stdout=subprocess.PIPE if capture else None)

    def run(self, name: str, depth: str, resume: bool, dry_run: bool,
            verifier: Verifier | None = None, app: App | None = None) -> Outcome:
        target = self.suite["targets"][name]
        # The app of a run with the verifier also serves the analyzer's HTTPS check, from its container.
        app = app if self.image and not dry_run else None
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
        if app:
            args += ["--base-url", app.service_url, "--expected-exposure", "internal"]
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
        if app and (problem := app.check()):
            steps.end(False, problem)
            return Outcome(name, depth, "failed", "(compose file)")
        if app:
            app.start(verifier)
            say(f"  {' ' * LABEL_WIDTH} {paint(f'app {app.image} at {app.service_url}', DIM)}")
        say(f"  {' ' * LABEL_WIDTH} {command}")
        say()
        runs.mkdir(parents=True, exist_ok=True)
        started = now()
        proc = subprocess.Popen(self.command(args, mount=runs, network=app.network if app else None),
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


class App:
    """A target application in Docker, from its compose file under apps/.

    The compose file publishes no port. The verifier and apps/probe.py run in
    the network namespace of the app's container and reach it on 127.0.0.1:
    no other host can reach the intentionally vulnerable application, and it
    can reach the verifier's loopback listener for SSRF proofs. The analyzer's
    HTTPS check refuses loopback addresses, so during an assessment its container
    joins the app's network instead and uses the service name.
    """

    def __init__(self, name: str, cfg: dict) -> None:
        self.cfg = cfg
        self.compose = ["compose", "--project-name", f"appsec-suite-{name}",
                        "--file", str(ROOT / cfg["compose"])]
        self.url = f"http://127.0.0.1:{cfg['port']}"
        self.service_url = f"http://{cfg['service']}:{cfg['port']}"
        self.network = ""
        self.container = ""
        self.image = ""
        self.labels: dict[str, str] = {}

    def check(self) -> str:
        """Why the compose file must not start, or '' when it may."""
        config = json.loads(docker(*self.compose, "config", "--format", "json").stdout)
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

    def start(self, verifier: Verifier) -> None:
        """Start the app and wait until its ready path answers; once it runs, nothing to do."""
        if self.container:
            return
        self.up()
        self.probe(verifier, "wait", self.url + self.cfg.get("ready", "/"), "300")

    def down(self) -> None:
        subprocess.run(["docker", *self.compose, "down", "--volumes", "--remove-orphans",
                        "--timeout", "5"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def probe(self, verifier: Verifier, *args: str) -> subprocess.CompletedProcess:
        """apps/probe.py with the verifier image's Python, in the app's network namespace."""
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
    """appsec-verifier in its own container image, against a target app in Docker."""

    def __init__(self, suite: dict, branch: str) -> None:
        self.suite = suite
        self.cfg = suite["verifier"]
        self.branch = branch
        isolate_work_dir()
        self.clone = prepare_clone("verifier", self.cfg, branch)
        self.commit = git("rev-parse", "HEAD", cwd=self.clone)
        self.image = build_image(self.clone, self.commit, "appsec-verifier-suite")
        self.user = container_user()
        self.version = docker("run", "--rm", self.image, "--version").stdout.strip()

    def limit(self, name: str) -> float:
        app = self.suite["targets"][name].get("app")
        return app.get("cost_limit", self.cfg["cost_limit"]) if app else 0

    def intrusive(self, name: str) -> bool:
        """Whether verify may send write requests: [verifier] intrusive, which an app can override."""
        app = self.suite["targets"][name].get("app", {})
        return app.get("intrusive", self.cfg.get("intrusive", False)) is True

    def command(self, args: list[str], app: App, mounts: list[tuple[Path, bool]],
                env_names: list[str]) -> list[str]:
        """The verifier command in its image, inside the app's network namespace.

        The rights as for the analyzer's container. The container sees the
        target's results and source read-only and its own output directory, each
        under the same path, so paths in args hold.
        """
        names = [n for n in CREDENTIALS if os.environ.get(n)] + env_names
        run = ["docker", "run", "--rm", "--network", f"container:{app.container}",
               "--user", self.user, "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
               "--env", "FORCE_COLOR=1", *(f"--env={name}" for name in names)]
        for path, read_only in mounts:
            run += ["--volume", f"{path}:{path}{':ro' if read_only else ''}"]
        return [*run, self.image, *args]

    def run(self, name: str, depth: str, dry_run: bool, app: App | None = None) -> Outcome:
        target = self.suite["targets"][name]
        cfg = target.get("app")
        if not cfg:
            return Outcome(name, depth, "skipped", "(no app in suite.toml)", kind="verification")
        slug = f"{name}-{depth}"
        dest = RESULTS / name
        assessment = dest / f"appsec-assessment-{slug}.yaml"
        limit = self.limit(name)
        say()
        field("Verify", f"{shown(assessment)} · app {cfg['compose']}"
                        + ("" if dry_run else f" · USD {limit:g}"))
        say()
        steps = Steps(("Source", "App", "Setup", "Preflight") if dry_run else
                      ("Source", "App", "Setup", "Verification", "Publish", "Commit"))
        if not assessment.is_file():
            steps.begin()
            steps.end(False, f"no assessment yet; run one first, e.g. make {name}-full-test")
            return Outcome(name, depth, "skipped", "(no assessment)", kind="verification")
        commit, _ = scanned_commit(assessment)

        steps.begin()
        source = checkout_source(target["repo"], commit, name) if commit else None
        steps.end(True, f"{shown(source)} @ {commit[:12]}" if source else
                  "scanned commit unknown; the agent gets no --source")

        problem = app.check()
        if problem:
            steps.begin()
            steps.end(False, problem)
            return Outcome(name, depth, "failed", "(compose file)", kind="verification")
        outdir = WORK / "verify" / self.branch / name / depth / now().strftime("%Y%m%d-%H%M%S")
        notes = []
        started = now()
        try:
            reused = bool(app.container)
            steps.begin(f"starting {cfg['compose']}")
            app.start(self)
            steps.end(True, f"{app.image} · {'running since the assessment' if reused else 'ready'}")
            revision = app.labels.get("org.opencontainers.image.revision", "")
            if revision and commit and not (revision.startswith(commit[:7])
                                            or commit.startswith(revision[:7])):
                notes.append(("Version", paint(f"app image built from {revision[:12]}, "
                                               f"assessment scanned {commit[:12]}", YELLOW)))

            steps.begin()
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
            steps.begin("appsec-verifier preflight (tests no finding)" if dry_run else
                        f"running in its container, working files in {shown(outdir)}",
                        output_follows=True)
            say(f"  {' ' * LABEL_WIDTH} {paint(wrapped(shown('appsec-verifier ' + shlex.join(args))), DIM)}")
            say()
            proc = subprocess.Popen(self.command(args, app, mounts, list(env)),
                                    env={**os.environ, **env})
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

        steps.begin()
        written = publish_verification(outdir, dest, slug)
        summary = verifier_summary(outdir / "console.log")
        manifest = {
            "target": {"name": name, "repo": target["repo"], "commit": commit},
            "depth": depth,
            "assessment": shown(assessment),
            "verifier": {"branch": self.branch, "commit": self.commit,
                         "version": self.version, "image": self.image},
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

        steps.begin()
        verdicts = summary_value(summary, "Verdicts")
        body = [*summary, "",
                f"Verifier: {self.version} ({self.commit})",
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
    opts = parser.parse_args()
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

    say(paint("appsec-analyzer test suite", BOLD))
    say()
    if opts.container or verifying:
        problem = load_token_file()
        if problem:
            say(paint(f"✗ {problem}", RED, BOLD))
            return 2
    # Also for a dry run: the verifier's preflight checks the model first, and a JSON login the
    # assessment names costs one model call for its field names.
    if verifying and not any(os.environ.get(n) for n in CREDENTIALS):
        say(paint(f"✗ The verifier runs in a container and needs {' or '.join(CREDENTIALS)}, "
                  f"or the token from claude setup-token in {TOKEN_FILE}; "
                  "a claude login does not carry into it.", RED, BOLD))
        return 2
    what = f"Analyzer {opts.analyzer}"
    try:
        runner = None if opts.verify_only else Suite(suite, opts.analyzer, opts.container)
        what = f"Verifier {opts.verifier}"
        verifier = Verifier(suite, opts.verifier) if verifying else None
    except subprocess.CalledProcessError as err:
        say(paint(f"✗ {what} not ready: {shlex.join(err.cmd)} "
                  f"failed with exit {err.returncode}", RED, BOLD))
        return 2
    except FileNotFoundError as err:
        say(paint(f"✗ {what} not ready: {err.filename} not found", RED, BOLD))
        return 2
    if runner and verifier:
        runner.rerun += f" --verify --verifier {opts.verifier}"  # a resumed run keeps its HTTPS check
    if runner:
        field("Analyzer", f"{paint(opts.analyzer, BOLD)} · {runner.version.removeprefix('appsec-analyzer ')}")
        if runner.image:
            field("Container", runner.image)
    if verifier:
        field("Verifier", f"{paint(opts.verifier, BOLD)} · {verifier.version} · {verifier.image}")
    field("Targets", wrapped(", ".join(targets)))
    field("Depths", ", ".join(depths))
    limits = sum(budget(suite, n, d) for n, d in scans) if runner else 0
    if verifier:
        limits += sum(verifier.limit(n) for n, _ in scans)
    field("Scans", f"{len(scans)} · up to USD {limits:g} in total")
    if opts.dry_run:
        field("Mode", paint("dry run: preflight only, no model calls", YELLOW))
    elif opts.resume:
        field("Mode", paint("resume the latest run of each scan", YELLOW))
    elif opts.verify_only:
        field("Mode", paint("verify only: the assessments already in results/", YELLOW))
    field("Results", shown(RESULTS) + "/<target>/*-<target>-<depth>.*")

    outcomes = []

    def report(outcome: Outcome) -> None:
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
        app = App(name, target["app"]) if verifier and "app" in target else None
        try:
            if runner:
                report(runner.run(name, depth, opts.resume, opts.dry_run, verifier, app))
            if verifier and (not runner or outcomes[-1].ok):
                kind = "verification"
                report(verifier.run(name, depth, opts.dry_run, app))
        except KeyboardInterrupt:
            say()
            if kind == "assessment":
                say(paint("Interrupted.", YELLOW, BOLD) + " Continue with: "
                    f"{runner.rerun} --resume {name} --depth {depth}")
            else:
                say(paint("Interrupted.", YELLOW, BOLD) + " The app container is removed; "
                    "the verifier's files stay in .work/verify/.")
            return 130
        except subprocess.CalledProcessError as err:
            report(Outcome(name, depth, "failed",
                           f"({shlex.join(err.cmd[:2])} exit {err.returncode})", kind=kind))
        finally:
            if app:
                app.down()

    print_summary(outcomes)
    return 0 if all(o.ok for o in outcomes) else 1


if __name__ == "__main__":
    sys.exit(main())
