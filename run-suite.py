#!/usr/bin/env python3.12
"""Run full appsec-analyzer assessments from suite.toml and commit their reports.

  ./run-suite.py --list
  ./run-suite.py                              # all scans, analyzer branch dev
  ./run-suite.py --analyzer main 'juice-shop-*'
  ./run-suite.py --dry-run                    # prepare and preflight, no model calls
  ./run-suite.py --resume juice-shop-thorough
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
    ids = [scan["id"] for scan in suite["scans"]]
    if len(ids) != len(set(ids)):
        sys.exit("suite.toml: scan ids must be unique")
    for scan in suite["scans"]:
        if scan["target"] not in suite["targets"]:
            sys.exit(f"suite.toml: scan {scan['id']} names unknown target {scan['target']}")
    return suite


def select(scans: list[dict], patterns: list[str]) -> list[dict]:
    unmatched = [p for p in patterns
                 if not any(fnmatch.fnmatchcase(s["id"], p) for s in scans)]
    if unmatched:
        sys.exit(f"no scan matches {', '.join(unmatched)}; see --list")
    if not patterns:
        return scans
    return [s for s in scans if any(fnmatch.fnmatchcase(s["id"], p) for p in patterns)]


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


def prepare_target(name: str, target: dict) -> Path:
    """Clean checkout of the pinned target commit."""
    clone = WORK / "sources" / name
    commit = target["commit"]
    if not (clone / ".git").exists():
        clone.parent.mkdir(parents=True, exist_ok=True)
        git("clone", "--quiet", "--no-checkout", "--filter=blob:none",
            target["repo"], str(clone))
    known = subprocess.run(["git", "cat-file", "-e", f"{commit}^{{commit}}"],
                           cwd=clone, stderr=subprocess.DEVNULL).returncode == 0
    if not known:
        git("fetch", "--quiet", "origin", commit, cwd=clone)
    git("checkout", "--quiet", "--force", "--detach", commit, cwd=clone)
    git("clean", "--quiet", "-ffdx", cwd=clone)
    return clone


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

    def analyzer(self, *args: str, capture: bool = False) -> subprocess.CompletedProcess:
        return subprocess.run([self.cfg["python"], "-m", "appsec_analyzer", *args],
                              cwd=self.clone, env=self.env, text=True,
                              stdout=subprocess.PIPE if capture else None)

    def run(self, scan: dict, resume: bool, dry_run: bool) -> str:
        depth = scan.get("depth", "standard")
        target = self.suite["targets"][scan["target"]]
        source = prepare_target(scan["target"], target)
        runs = WORK / "runs" / self.branch / scan["id"]
        if resume:
            earlier = sorted(p for p in runs.glob("*") if p.is_dir())
            if not earlier:
                return "no earlier run to resume"
            outdir = earlier[-1]
        else:
            runs.mkdir(parents=True, exist_ok=True)
            outdir = runs / now().strftime("%Y%m%d-%H%M%S")
        args = ["assess", "--repo", str(source), "--output", str(outdir),
                "--profile", self.cfg["profile"], "--assessment-depth", depth,
                "--budget", str(scan["budget"]), "--non-interactive",
                "--console-log", "color",
                *self.cfg.get("args", []), *scan.get("args", [])]
        if resume:
            args.append("--resume")
        print("$ appsec-analyzer " + shlex.join(args), flush=True)

        if dry_run:
            check = self.analyzer("preflight", "--repo", str(source),
                                  "--profile", self.cfg["profile"],
                                  "--assessment-depth", depth,
                                  "--budget", str(scan["budget"]))
            return "dry run" if check.returncode == 0 else f"preflight failed (exit {check.returncode})"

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
                  f"Continue with: ./run-suite.py --analyzer {self.branch} --resume {scan['id']}",
                  flush=True)
            return f"failed (exit {code}, status {results.get('assessment_status', 'unknown')})"

        dest = RESULTS / self.branch / scan["id"]
        publish(outdir, dest, list(results.get("deliverables", {})))
        summary = closing_summary(outdir / "console.log")
        manifest = {
            "scan": scan["id"],
            "analyzer": {"branch": self.branch, "commit": self.commit,
                         "version": self.version},
            "target": {"name": scan["target"], "repo": target["repo"],
                       "commit": target["commit"]},
            "depth": depth,
            "budget_usd": scan["budget"],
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
                f"Target: {target['repo']} @ {target['commit']}",
                f"Depth: {depth}, budget USD {scan['budget']}, profile {self.cfg['profile']}"]
        git("add", "--all", "--", rel)
        git("commit", "--quiet",
            "-m", f"{scan['id']} ({self.branch} {self.commit[:8]}): {findings}",
            "-m", "\n".join(body), "--", rel)
        return f"committed {git('rev-parse', '--short', 'HEAD')}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("scans", nargs="*", metavar="SCAN",
                        help="scan ids or patterns such as 'juice-shop-*' (default: all)")
    parser.add_argument("--analyzer", choices=("dev", "main"), default="dev",
                        help="analyzer branch of the local checkout (default: dev)")
    parser.add_argument("--list", action="store_true", help="list the scans and exit")
    parser.add_argument("--dry-run", action="store_true",
                        help="prepare sources and run the analyzer preflight; no model calls")
    parser.add_argument("--resume", action="store_true",
                        help="continue the latest run of each selected scan")
    opts = parser.parse_args()

    suite = load_suite()
    scans = select(suite["scans"], opts.scans)
    if opts.list:
        for scan in scans:
            target = suite["targets"][scan["target"]]
            print(f"{scan['id']:<22} {scan.get('depth', 'standard'):<9} USD {scan['budget']:>3}  "
                  f"{target['repo']} @ {target['commit'][:12]}")
        return 0

    runner = Suite(suite, opts.analyzer)
    print(f"Analyzer: {runner.version} from {runner.clone}", flush=True)
    outcomes = []
    for scan in scans:
        print(f"\n=== {scan['id']} ({scan.get('depth', 'standard')}, analyzer {opts.analyzer}) ===", flush=True)
        try:
            outcomes.append((scan["id"], runner.run(scan, opts.resume, opts.dry_run)))
        except KeyboardInterrupt:
            print(f"\nInterrupted. Continue with: ./run-suite.py --analyzer {opts.analyzer} "
                  f"--resume {scan['id']}", file=sys.stderr)
            return 130

    print("\n=== Summary ===")
    for scan_id, outcome in outcomes:
        print(f"{scan_id:<22} {outcome}")
    ok = all(o == "dry run" or o.startswith("committed") for _, o in outcomes)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
