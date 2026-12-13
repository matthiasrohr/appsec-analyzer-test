#!/usr/bin/env python3.12
"""Compare the newest published runs of two analyzer branches for one target and depth.

  ./compare-runs.py juice-shop feature/x                  feature/x against dev, standard
  ./compare-runs.py juice-shop feature/x --depth quick --base main
  ./compare-runs.py juice-shop dev --profile codex        dev with codex against dev with claude

Reads results/<target>/<depth>/<time>_<branch>_<commit>[_<profile>]/: the key figures from run-<slug>.json,
the findings from the SARIF file and the verified findings from run-verification-<slug>.json.
A finding counts as the same in both runs when its rule, file and line match, so the comparison
holds only when both runs scanned the same target commit; the output says when they did not.
"""

from __future__ import annotations

import argparse
import collections
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("run_suite", ROOT / "run-suite.py")
suite = importlib.util.module_from_spec(spec)
sys.modules["run_suite"] = suite
spec.loader.exec_module(suite)

ROWS = ("Findings", "Risks", "Mitigations", "Abuse cases")


def load(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def findings(directory: Path, slug: str) -> tuple[collections.Counter, dict]:
    """The SARIF results of a run counted by (rule, file, line), and a line with level and short
    title for each key; one key can hold several results."""
    sarif = load(directory / f"appsec-assessment-{slug}.sarif.json")
    counts, titles = collections.Counter(), {}
    for run in sarif.get("runs", []) if isinstance(sarif.get("runs"), list) else []:
        rules = {r.get("id"): r for r in run.get("tool", {}).get("driver", {}).get("rules", [])
                 if isinstance(r, dict)}
        for result in run.get("results", []):
            if not isinstance(result, dict):
                continue
            rule = str(result.get("ruleId", ""))
            try:
                where = result["locations"][0]["physicalLocation"]
                uri, line = str(where["artifactLocation"]["uri"]), int(where.get("region", {}).get("startLine", 0))
            except (KeyError, IndexError, TypeError, ValueError):
                uri, line = "", 0
            title = (rules.get(rule, {}).get("shortDescription", {}).get("text")
                     or result.get("message", {}).get("text", ""))
            counts[(rule, uri, line)] += 1
            titles[(rule, uri, line)] = f"{result.get('level', ''):<8} {rule}  {title}" + \
                (f" — {uri}:{line}" if uri else "")
    return counts, titles


def clip(text: str, width: int = 110) -> str:
    text = suite.CONTROL.sub(" ", text)  # line breaks and escape sequences from report data
    return text if len(text) <= width else text[:width - 1] + "…"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], allow_abbrev=False)
    parser.add_argument("target")
    parser.add_argument("branch", type=suite.branch_name, help="analyzer branch to compare")
    parser.add_argument("--base", type=suite.branch_name, default="dev", help="branch to compare with (dev)")
    parser.add_argument("--depth", choices=suite.DEPTHS, default="standard")
    parser.add_argument("--profile", type=suite.profile_name, default=suite.PLAIN_PROFILE,
                        help=f"model profile of the branch's run ({suite.PLAIN_PROFILE})")
    parser.add_argument("--base-profile", type=suite.profile_name, default=suite.PLAIN_PROFILE,
                        help=f"model profile of the base's run ({suite.PLAIN_PROFILE})")
    opts = parser.parse_args()
    if opts.target not in suite.load_suite()["targets"]:
        parser.error(f"unknown target {opts.target}; ./run-suite.py --list shows them")
    if (opts.branch, opts.profile) == (opts.base, opts.base_profile):
        parser.error(f"{opts.branch} is the base already; name another branch, --base or --profile")
    slug = f"{opts.target}-{opts.depth}"

    runs = []
    for branch, profile in ((opts.base, opts.base_profile), (opts.branch, opts.profile)):
        model = suite.published_assessment(opts.target, opts.depth, branch, profile)
        plain = profile == suite.PLAIN_PROFILE
        if not model:
            print(f"No published run of analyzer {branch}{'' if plain else ' with profile ' + profile} in "
                  f"{suite.shown(suite.RESULTS / opts.target / opts.depth)}/. Run and publish one with:\n"
                  f"  make {opts.target}-assess ANALYZER={branch} DEPTH={opts.depth} "
                  f"{'' if plain else 'PROFILE=' + profile + ' '}ARGS=--commit",
                  file=sys.stderr)
            return 1
        directory = model.parent
        # A column per run: the branch, and its profile when the two runs differ in it.
        label = branch if opts.profile == opts.base_profile else f"{branch} · {profile}"
        runs.append((label, directory, load(directory / f"run-{slug}.json"),
                     load(directory / f"run-verification-{slug}.json")))

    print(f"{opts.target} · {opts.depth}")
    table = [("", *(branch for branch, *_ in runs)),
             ("Run", *(directory.name for _, directory, *_ in runs))]
    commits = [str(manifest.get("target", {}).get("commit") or "unknown") for _, _, manifest, _ in runs]
    table.append(("Target commit", *(c[:12] for c in commits)))
    for label in ROWS:
        values = [suite.summary_value(manifest.get("summary", []), label) for _, _, manifest, _ in runs]
        if any(values):
            table.append((label, *(v or "–" for v in values)))
    cost = [suite.summary_value(manifest.get("summary", []), "Cost").split(" · ")[0] for _, _, manifest, _ in runs]
    table.append(("Cost", *(c or "–" for c in cost)))
    table.append(("Duration", *(suite.duration(m["duration_seconds"]) if isinstance(m.get("duration_seconds"), int)
                                else "–" for _, _, m, _ in runs)))
    verdicts = [suite.summary_value(v.get("summary", []), "Verdicts") for *_, v in runs]
    if any(verdicts):
        table.append(("Verification", *(v or "not verified" for v in verdicts)))
    width = min(max(len(row[1]) for row in table), 44) + 3
    for label, a, b in table:
        print(f"  {label:<14}{clip(a, width - 3):<{width}}{clip(b, 44)}")
    if "unknown" in commits or commits[0] != commits[1]:
        print("\n  ! The runs scanned different or unknown target commits; differences in the findings "
              "may come from the target, not the analyzer.")

    (base, base_dir, *_), (branch, branch_dir, *_) = runs
    (old, old_titles), (new, new_titles) = findings(base_dir, slug), findings(branch_dir, slug)
    both = sum((old & new).values())
    print(f"\n  Findings by rule, file and line: {both} in both · {old.total() - both} only in {base}"
          f" · {new.total() - both} only in {branch}")
    for label, extra, titles in ((f"Only in {branch}", new - old, new_titles),
                                 (f"Only in {base}", old - new, old_titles)):
        if extra:
            print(f"\n  {label}:")
            for key in sorted(extra):
                print(f"    {clip(titles[key])}" + (f"  ×{extra[key]}" if extra[key] > 1 else ""))
    for (name, _, _, verification) in runs:
        verified = verification.get("verified")
        if isinstance(verified, list) and verified:
            print(f"\n  Verified in {name}:")
            for item in verified:
                if isinstance(item, dict):
                    print(f"    {item.get('id', '')}  {item.get('severity', ''):<16} {clip(str(item.get('title', '')), 90)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
