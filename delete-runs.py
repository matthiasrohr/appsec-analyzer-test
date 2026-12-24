#!/usr/bin/env python3
"""List the published runs in results/ and delete old ones.

  ./delete-runs.py                              every run, deletes nothing
  ./delete-runs.py 20261220-080606              what would go; the run's time or its whole directory name
  ./delete-runs.py --keep 3                     the same for all but the newest 3 of each app and depth
  ./delete-runs.py 20261220-080606 --delete     deletes the run and commits that; does not push

The runs in suite.toml under [results] keep are never deleted. With --keep, the newest run with a report
stays as well. Git's history keeps what is deleted here. The workflow .github/workflows/delete-runs.yml
runs this on GitHub.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
DEPTHS = ("quick", "standard", "thorough")
RUN = re.compile(r"[0-9]{8}-[0-9]{6}(_[A-Za-z0-9._+-]+)?")


def published() -> list[Path]:
    """Every run directory results/<app>/<depth>/<time>_<branch>_<commit>/, the newest first."""
    runs = [run for depth in DEPTHS for run in RESULTS.glob(f"*/{depth}/*")
            if run.is_dir() and RUN.fullmatch(run.name)
            and not any(path.is_symlink() for path in (run, run.parent, run.parent.parent))]
    return sorted(runs, key=lambda run: (run.name, str(run)), reverse=True)


def has_report(run: Path) -> bool:
    return (run / f"appsec-assessment-{run.parent.parent.name}-{run.parent.name}.html").is_file()


def named(runs: list[Path], names: list[str]) -> list[Path]:
    chosen = []
    for name in names:
        found = [run for run in runs if name in (run.name, run.name[:15])]
        if len(found) != 1:
            sys.exit(f"error: {name!r}: " + ("no such run" if not found else "more than one run of that time; "
                                             "give the whole directory name"))
        chosen += found
    return chosen


def older(runs: list[Path], keep: int) -> list[Path]:
    """All but the newest runs of each app and depth, and but the newest one with a report."""
    old = []
    for group in {run.parent for run in runs}:
        own = [run for run in runs if run.parent == group]
        report = next((run for run in own if has_report(run)), None)
        old += [run for run in own[keep:] if run != report]
    return old


def git(*args: str) -> None:
    subprocess.run(["git", *args], cwd=ROOT, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("runs", nargs="*", metavar="RUN", help="time or directory name of a run")
    parser.add_argument("--keep", type=int, metavar="N", help="choose all but the newest N runs of each app and depth")
    parser.add_argument("--delete", action="store_true", help="delete the chosen runs and commit; without it only list")
    opts = parser.parse_args()
    if opts.runs and opts.keep is not None:
        parser.error("give runs or --keep, not both")
    if opts.keep is not None and opts.keep < 1:
        parser.error("--keep takes 1 or more")
    if opts.delete and not opts.runs and opts.keep is None:
        parser.error("--delete needs runs or --keep")

    with open(ROOT / "suite.toml", "rb") as file:
        protected = set(tomllib.load(file).get("results", {}).get("keep", []))
    runs = published()
    chosen = named(runs, opts.runs) if opts.runs else older(runs, opts.keep) if opts.keep else []
    if opts.runs and (refused := [run.name for run in chosen if run.name in protected]):
        sys.exit(f"error: {', '.join(refused)}: kept by [results] keep in suite.toml")
    going = [run for run in runs if run in chosen and run.name not in protected]

    print("| Run | App | Depth | Size | Report | |\n| --- | --- | --- | --- | --- | --- |")
    for run in runs:
        size = sum(path.stat().st_size for path in run.rglob("*") if path.is_file() and not path.is_symlink())
        state = ("**deleted**" if opts.delete else "**would be deleted**") if run in going else (
            "protected" if run.name in protected else "")
        print(f"| `{run.name}` | {run.parent.parent.name} | {run.parent.name} | {size / 1e6:.0f} MB "
              f"| {'yes' if has_report(run) else 'data only'} | {state} |")
    print(f"\n{len(runs)} runs, {len(going)} {'deleted' if opts.delete else 'to delete'}.", flush=True)
    if opts.delete and going:
        paths = [str(run.relative_to(ROOT)) for run in going]
        git("rm", "-r", "--quiet", "--", *paths)
        git("commit", "--quiet", "-m", f"results: delete {len(going)} old run{'s' * (len(going) != 1)}",
            "-m", "\n".join(paths), "--", *paths)
    return 0


if __name__ == "__main__":
    sys.exit(main())
