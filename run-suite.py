#!/usr/bin/env python3.12
"""Run full appsec-analyzer assessments of predefined targets and commit the reports.

  ./run-suite.py --list
  ./run-suite.py                              # [defaults] targets and depths
  ./run-suite.py juice-shop dvwa --depth quick
  ./run-suite.py '*goat' --depth all --analyzer main
  ./run-suite.py --dry-run '*'                # prepare and preflight, no model calls
  ./run-suite.py --resume juice-shop --depth thorough
"""

from __future__ import annotations

import argparse
import datetime as dt
import fnmatch
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORK = ROOT / ".work"
RESULTS = ROOT / "results"
DEPTHS = ("quick", "standard", "thorough")
# Published next to the deliverables: the console output and the list of
# optional checks that failed. Other private working files stay in .work.
EXTRA_FILES = ("console.log", ".run-issues.json")
SUMMARY_LABELS = ("Verdict", "Findings", "Risks", "Mitigations", "Verification",
                  "Abuse cases", "Cost")
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
SUMMARY_ROW = re.compile(r"\s+(\S.*?)\s{2,}(\S.*)$")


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


def prepare_analyzer(cfg: dict, branch: str) -> Path:
    """Clone the local checkout once, then move to the tip of its branch."""
    clone = WORK / "analyzer" / branch
    if not (clone / ".git").exists():
        clone.parent.mkdir(parents=True, exist_ok=True)
        git("clone", "--quiet", "--no-checkout",
            str(Path(cfg["checkout"]).expanduser()), str(clone))
    git("fetch", "--quiet", "--prune", "origin", cwd=clone)
    git("checkout", "--quiet", "--force", "-B", branch, f"origin/{branch}", cwd=clone)
    return clone


def prepare_target(name: str, target: dict, update: bool) -> tuple[Path, str]:
    """Clean checkout of the latest commit of the target's branch.

    Without update (for --resume) the clone stays at the commit of the
    interrupted run.
    """
    clone = WORK / "sources" / name
    if not (clone / ".git").exists():
        clone.parent.mkdir(parents=True, exist_ok=True)
        git("clone", "--quiet", "--no-checkout", "--filter=blob:none",
            target["repo"], str(clone))
        update = True
    if update:
        git("fetch", "--quiet", "--force", "origin", target.get("branch", "HEAD"), cwd=clone)
        git("checkout", "--quiet", "--force", "--detach", "FETCH_HEAD", cwd=clone)
    git("clean", "--quiet", "-ffdx", cwd=clone)
    return clone, git("rev-parse", "HEAD", cwd=clone)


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


def publish(outdir: Path, dest: Path, deliverables: list[str]) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for name in [*deliverables, *EXTRA_FILES]:
        src = outdir / name
        if src.is_file() and not src.is_symlink():
            (dest / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dest / name)


class Suite:
    def __init__(self, suite: dict, branch: str) -> None:
        self.suite = suite
        self.cfg = suite["analyzer"]
        self.branch = branch
        self.clone = prepare_analyzer(self.cfg, branch)
        self.commit = git("rev-parse", "HEAD", cwd=self.clone)
        # FORCE_COLOR keeps the colours in console.log when stdout is no terminal.
        self.env = {**os.environ, "PYTHONPATH": str(self.clone), "FORCE_COLOR": "1"}
        self.version = self.analyzer("--version", capture=True).stdout.strip()
        self.sources: dict[str, tuple[Path, str]] = {}

    def analyzer(self, *args: str, capture: bool = False) -> subprocess.CompletedProcess:
        return subprocess.run([self.cfg["python"], "-m", "appsec_analyzer", *args],
                              cwd=self.clone, env=self.env, text=True,
                              stdout=subprocess.PIPE if capture else None)

    def run(self, name: str, depth: str, resume: bool, dry_run: bool) -> str:
        target = self.suite["targets"][name]
        limit = budget(self.suite, name, depth)
        # Every depth of a target scans the same commit within one suite run.
        if name not in self.sources:
            self.sources[name] = prepare_target(name, target, update=not resume)
        source, source_commit = self.sources[name]
        print(f"Target: {target['repo']} @ {source_commit}", flush=True)
        runs = WORK / "runs" / self.branch / name / depth
        if resume:
            earlier = sorted(p for p in runs.glob("*") if p.is_dir())
            if not earlier:
                return "no earlier run to resume"
            outdir = earlier[-1]
        else:
            outdir = runs / now().strftime("%Y%m%d-%H%M%S")
        args = ["assess", "--repo", str(source), "--output", str(outdir),
                "--profile", self.cfg["profile"], "--assessment-depth", depth,
                "--budget", str(limit), "--non-interactive", "--console-log", "color",
                *self.cfg.get("args", []), *target.get("args", [])]
        if resume:
            args.append("--resume")
        print("$ appsec-analyzer " + shlex.join(args), flush=True)

        if dry_run:
            check = self.analyzer("preflight", "--repo", str(source),
                                  "--profile", self.cfg["profile"],
                                  "--assessment-depth", depth, "--budget", str(limit))
            return "dry run" if check.returncode == 0 else f"preflight failed (exit {check.returncode})"

        runs.mkdir(parents=True, exist_ok=True)
        started = now()
        proc = subprocess.Popen([self.cfg["python"], "-m", "appsec_analyzer", *args],
                                cwd=self.clone, env=self.env)
        try:
            code = proc.wait()
        except KeyboardInterrupt:
            proc.wait()  # the analyzer got the interrupt too and stops on its own
            raise
        finished = now()

        listing = self.analyzer("results", "--output", str(outdir), capture=True)
        try:
            results = json.loads(listing.stdout)
        except json.JSONDecodeError:
            results = {}
        if code != 0 or results.get("assessment_status") != "complete":
            print(f"Not committed. Working files: {outdir}\n"
                  f"Continue with: ./run-suite.py --analyzer {self.branch} "
                  f"--resume {name} --depth {depth}", flush=True)
            return f"failed (exit {code}, status {results.get('assessment_status', 'unknown')})"

        dest = RESULTS / self.branch / name / depth
        publish(outdir, dest, list(results.get("deliverables", {})))
        summary = closing_summary(outdir / "console.log")
        manifest = {
            "target": {"name": name, "repo": target["repo"],
                       "branch": target.get("branch", "default"), "commit": source_commit},
            "depth": depth,
            "analyzer": {"branch": self.branch, "commit": self.commit,
                         "version": self.version},
            "budget_usd": limit,
            "profile": self.cfg["profile"],
            "command": ["appsec-analyzer", *args],
            "started": started.isoformat(timespec="seconds"),
            "finished": finished.isoformat(timespec="seconds"),
            "duration_seconds": round((finished - started).total_seconds()),
            "run_id": results.get("run_id"),
            "summary": summary,
        }
        (dest / "run.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")

        rel = str(dest.relative_to(ROOT))
        findings = next((s.split(": ", 1)[1] for s in summary if s.startswith("Findings: ")),
                        "complete")
        body = [*summary, "",
                f"Analyzer: {self.version} ({self.commit})",
                f"Target: {target['repo']} @ {source_commit}",
                f"Depth: {depth}, budget USD {limit}, profile {self.cfg['profile']}"]
        git("add", "--all", "--", rel)
        git("commit", "--quiet",
            "-m", f"{name} {depth} ({self.branch} {self.commit[:8]}): {findings}",
            "-m", "\n".join(body), "--", rel)
        return f"committed {git('rev-parse', '--short', 'HEAD')}"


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
    parser.add_argument("--list", action="store_true", help="list the predefined targets")
    parser.add_argument("--dry-run", action="store_true",
                        help="prepare sources and run the analyzer preflight; no model calls")
    parser.add_argument("--resume", action="store_true",
                        help="continue the latest run of each selected scan")
    opts = parser.parse_args()

    suite = load_suite()
    if opts.list:
        defaults = suite["defaults"]["targets"]
        for name, target in suite["targets"].items():
            mark = "*" if name in defaults else " "
            limits = "/".join(f"{budget(suite, name, d):g}" for d in DEPTHS)
            branch = target.get("branch", "default")
            print(f"{mark} {name:<14} {branch:<8} USD {limits:<9} {target['about']}")
        print(f"\n* default target; default depth: {', '.join(suite['defaults']['depths'])}; "
              f"branch: default = the repository's default branch; "
              f"budgets quick/standard/thorough")
        return 0

    scans = [(name, depth) for name in select_targets(suite, opts.targets)
             for depth in select_depths(suite, opts.depth)]
    runner = Suite(suite, opts.analyzer)
    print(f"Analyzer: {runner.version} from {runner.clone}", flush=True)
    outcomes = []
    for name, depth in scans:
        print(f"\n=== {name} {depth} (analyzer {opts.analyzer}) ===", flush=True)
        try:
            outcomes.append((name, depth, runner.run(name, depth, opts.resume, opts.dry_run)))
        except KeyboardInterrupt:
            print(f"\nInterrupted. Continue with: ./run-suite.py --analyzer {opts.analyzer} "
                  f"--resume {name} --depth {depth}", file=sys.stderr)
            return 130

    print("\n=== Summary ===")
    for name, depth, outcome in outcomes:
        print(f"{name:<14} {depth:<9} {outcome}")
    ok = all(o == "dry run" or o.startswith("committed") for _, _, o in outcomes)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
