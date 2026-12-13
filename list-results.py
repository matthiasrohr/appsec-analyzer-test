#!/usr/bin/env python3
"""List published suite artifacts as paths relative to the repository root."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
DEPTHS = ("quick", "standard", "thorough")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    for extension in ("yaml", "html", "md"):
        parser.add_argument(
            f"--{extension}",
            dest="suffixes",
            action="append_const",
            const=f".{extension}",
            help=f"include .{extension} artifacts",
        )
    suffixes = parser.parse_args().suffixes

    if RESULTS.is_symlink():
        return

    # One directory per published run: results/<target>/<depth>/<time>_<branch>_<commit>/.
    for target in sorted(RESULTS.glob("*")):
        if target.is_symlink() or not target.is_dir():
            continue
        for depth in DEPTHS:
            runs = target / depth
            if runs.is_symlink() or not runs.is_dir():
                continue
            for run in sorted(runs.iterdir()):
                if run.is_symlink() or not run.is_dir():
                    continue
                # The publisher uses *-<target>-<depth>.* for its artifacts.
                for path in sorted(run.iterdir()):
                    if suffixes and path.suffix not in suffixes:
                        continue
                    if f"-{target.name}-{depth}." not in path.name:
                        continue
                    relative = str(path.relative_to(ROOT))
                    if relative.isprintable() and not path.is_symlink() and path.is_file():
                        print(relative)


if __name__ == "__main__":
    main()
