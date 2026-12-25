#!/usr/bin/env python3
"""List the published runs in results/ and delete old ones.

  ./delete-runs.py                              every run, deletes nothing
  ./delete-runs.py 20261220-080606              what would go; the run's time or its whole directory name
  ./delete-runs.py --clean-up                   the same for the runs of every app that cleaning up removes
  ./delete-runs.py --clean-up --older-than 7    of these only the ones older than 7 days
  ./delete-runs.py 20261220-080606 --delete     deletes the run and commits that; does not push

The runs in suite.toml under [results] keep are never deleted. A run is successful when it has its HTML
report, and complete when a full verification belongs to it too. --clean-up leaves of each app and depth
the last three successful runs, the last complete one and the unsuccessful ones since the last successful.
The last complete standard and thorough run of an app is not deleted by name either, nor, where none is
complete, its last successful one. Git's history keeps what is deleted here. The workflow
.github/workflows/delete-runs.yml runs this on GitHub.
"""

from __future__ import annotations

import argparse
import datetime
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
SUCCESSFUL = 3  # runs of each app and depth that --clean-up leaves
DEPTHS = ("quick", "standard", "thorough")
ALWAYS = ("standard", "thorough")  # depths of which an app never loses its last complete run
RUN = re.compile(r"[0-9]{8}-[0-9]{6}(_[A-Za-z0-9._+-]+)?")


def published() -> list[Path]:
    """Every run directory results/<app>/<depth>/<time>_<branch>_<commit>/, the newest first."""
    runs = [run for depth in DEPTHS for run in RESULTS.glob(f"*/{depth}/*")
            if run.is_dir() and RUN.fullmatch(run.name)
            and not any(path.is_symlink() for path in (run, run.parent, run.parent.parent))]
    return sorted(runs, key=lambda run: (run.name, str(run)), reverse=True)


def has_report(run: Path) -> bool:
    return (run / f"appsec-assessment-{run.parent.parent.name}-{run.parent.name}.html").is_file()


def is_complete(run: Path) -> bool:
    """With its report and a full verification; one of selected findings lies in a directory of its own."""
    return has_report(run) and (run / f"run-verification-{run.parent.parent.name}-{run.parent.name}.json").is_file()


def named(runs: list[Path], names: list[str]) -> list[Path]:
    chosen = []
    for name in names:
        found = [run for run in runs if name in (run.name, run.name[:15])]
        if len(found) != 1:
            sys.exit(f"error: {name!r}: " + ("no such run" if not found else "more than one run of that time; "
                                             "give the whole directory name"))
        chosen += found
    return chosen


def outdated(runs: list[Path]) -> list[Path]:
    """Of each app and depth all but the last successful runs, the last complete one and the unsuccessful
    ones since the last successful."""
    old = []
    successful: dict[Path, int] = {}
    complete: set[Path] = set()
    for run in runs:  # the newest first
        count = successful.get(run.parent, 0)
        if has_report(run):
            successful[run.parent] = count + 1
            last_complete = is_complete(run) and run.parent not in complete
            if last_complete:
                complete.add(run.parent)
            if count >= SUCCESSFUL and not last_complete:
                old.append(run)
        elif count:
            old.append(run)
    return old


def last_ones(runs: list[Path], going: list[Path]) -> list[Path]:
    """Of the runs to go those whose app would have no complete run of that depth left; where it has none
    now, no successful one."""
    lost = []
    for depth in dict.fromkeys(run.parent for run in going if run.parent.name in ALWAYS):
        of_depth = [run for run in runs if run.parent == depth]
        best = [run for run in of_depth if is_complete(run)] or [run for run in of_depth if has_report(run)]
        if best and all(run in going for run in best):
            lost.append(best[0])
    return lost


def before(runs: list[Path], days: int) -> list[Path]:
    limit = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=days)
    return [run for run in runs if run.name[:15] < f"{limit:%Y%m%d-%H%M%S}"]


def git(*args: str) -> None:
    subprocess.run(["git", *args], cwd=ROOT, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("runs", nargs="*", metavar="RUN", help="time or directory name of a run")
    parser.add_argument("--clean-up", action="store_true",
                        help="choose the runs of each app and depth but the last three successful, the last "
                             "complete and the unsuccessful since")
    parser.add_argument("--older-than", type=int, metavar="DAYS",
                        help="with --clean-up, spare the runs of the last DAYS")
    parser.add_argument("--delete", action="store_true", help="delete the chosen runs and commit; without it only list")
    opts = parser.parse_args()
    if opts.runs and opts.clean_up:
        parser.error("give runs or --clean-up, not both")
    if opts.older_than is not None and (not opts.clean_up or opts.older_than < 1):
        parser.error("--older-than takes 1 or more days and needs --clean-up")
    if opts.delete and not opts.runs and not opts.clean_up:
        parser.error("--delete needs runs or --clean-up")

    with open(ROOT / "suite.toml", "rb") as file:
        protected = set(tomllib.load(file).get("results", {}).get("keep", []))
    runs = published()
    chosen = named(runs, opts.runs) if opts.runs else outdated(runs) if opts.clean_up else []
    if opts.older_than:
        chosen = before(chosen, opts.older_than)
    if opts.runs and (refused := [run.name for run in chosen if run.name in protected]):
        sys.exit(f"error: {', '.join(refused)}: kept by [results] keep in suite.toml")
    going = [run for run in runs if run in chosen and run.name not in protected]
    if last := last_ones(runs, going):
        sys.exit("error: " + ", ".join(f"{run.name}: the last {'complete ' if is_complete(run) else ''}"
                                       f"{run.parent.name} report of {run.parent.parent.name}" for run in last) + "; it always stays")

    print("| Run | App | Depth | Size | Report | |\n| --- | --- | --- | --- | --- | --- |")
    for run in runs:
        size = sum(path.stat().st_size for path in run.rglob("*") if path.is_file() and not path.is_symlink())
        state = ("**deleted**" if opts.delete else "**would be deleted**") if run in going else (
            "protected" if run.name in protected else "")
        print(f"| `{run.name}` | {run.parent.parent.name} | {run.parent.name} | {size / 1e6:.0f} MB "
              f"| {'verified' if is_complete(run) else 'yes' if has_report(run) else 'data only'} | {state} |")
    print(f"\n{len(runs)} runs, {len(going)} {'deleted' if opts.delete else 'to delete'}.", flush=True)
    if opts.delete and going:
        paths = [str(run.relative_to(ROOT)) for run in going]
        git("rm", "-r", "--quiet", "--", *paths)
        git("commit", "--quiet", "-m", f"results: delete {len(going)} old run{'s' * (len(going) != 1)}",
            "-m", "\n".join(paths), "--", *paths)
    return 0


if __name__ == "__main__":
    sys.exit(main())
