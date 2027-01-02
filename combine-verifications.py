#!/usr/bin/env python3
"""One HTML report with the results of all published verifications of an assessment.

run-suite.py calls it after a verification, with the Python of the verifier (its venv or image),
since appsec-verifier writes the report. By hand, for results that are published already:

  .work/verifier-venv/<commit>/bin/python combine-verifications.py \\
      results/juice-shop/standard/<run>/ juice-shop-standard --output combined.html

Each finding shows the result of one run: of the runs with a definite, checked verdict the newest;
without one, the newest that tested it; otherwise the newest that lists it. It starts no test, makes
no model call and changes no other report. Runs of other verifier branches than dev, dev-X.Y and main, of
another assessment or against another app image are left out.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROW = re.compile(r"<tr\b.*?</tr>", re.S)
# As in run-suite.py, which this script does not import: it runs in the verifier's image or venv.
FULL_VERIFIER_BRANCH = re.compile(r"main|dev(?:-[0-9]+\.[0-9]+)?")
CONTEXT = re.compile(r'(<small class="ver-context">.*?)(</small>)', re.S)


def load_sources(results: Path, slug: str, run: Path | None = None, name: str = ".") -> list[dict]:
    """The verifications of the assessment in results, oldest first: the published ones and run, which
    will be published as name ('.' replaces the full verification beside the assessment)."""
    sources = []
    for directory in [results, *sorted(results.glob("verify-*"))]:
        label = "." if directory == results else directory.name
        manifest = directory / f"run-verification-{slug}.json"
        report = directory / f"verification-{slug}.yaml"
        if (run and label == name) or not manifest.is_file() or not report.is_file():
            continue
        sources.append({"name": label, "report": report, "manifest": json.loads(manifest.read_text())})
    if run:
        sources.append({"name": name, "report": run / "verification.yaml",
                        "manifest": json.loads((run / f"run-verification-{slug}.json").read_text())})
    for source in sources:
        page = f"appsec-assessment-{slug}.annotated.html"
        source["href"] = page if source["name"] == "." else f"{source['name']}/{page}"
    return sorted(sources, key=lambda s: s["manifest"]["started"])


def usable(sources: list[dict], digest: str) -> tuple[list[dict], list[tuple[dict, str]]]:
    """The sources that describe the same test as the newest one of verifier dev, dev-X.Y or main, and the others with the reason."""
    kept, left = [], []
    image = next((s["manifest"]["app"]["image"] for s in reversed(sources)
                  if FULL_VERIFIER_BRANCH.fullmatch(s["manifest"]["verifier"]["branch"])), None)
    for source in sources:
        manifest = source["manifest"]
        if not FULL_VERIFIER_BRANCH.fullmatch(manifest["verifier"]["branch"]):
            left.append((source, f"verifier branch {manifest['verifier']['branch']}"))
        elif source["doc"]["meta"].get("source_assessment_sha256") != digest:
            left.append((source, "another state of the assessment"))
        elif manifest["app"]["image"] != image:
            left.append((source, "another app image"))
        else:
            kept.append(source)
    return kept, left


def choose(docs: list[dict], definite) -> dict[str, int]:
    """For each finding the index of the run whose result counts; docs are oldest first."""
    best: dict[str, tuple[int, int]] = {}
    for index, doc in enumerate(docs):
        rows: dict[str, list[dict]] = {}
        for row in doc["results"]:
            rows.setdefault(row["finding_ref"]["id"], []).append(row)
        for finding, own in rows.items():
            rank = (2 if any(definite(r) for r in own) else
                    1 if any(r["verdict"] != "not-attempted" for r in own) else 0)
            best[finding] = max(best.get(finding, (0, 0)), (rank, index))
    return {finding: index for finding, (_, index) in best.items()}


def when(source: dict) -> str:
    """Start of the run as the report prints times, in local time: 2026-12-22 12:29 CET."""
    import datetime as dt

    started = dt.datetime.fromisoformat(source["manifest"]["started"]).astimezone()
    return f"{started:%Y-%m-%d %H:%M %Z}"


def sources_html(kept: list[dict], left: list[tuple[dict, str]], chosen: dict[str, int]) -> str:
    out = ["<p><strong>Combined report.</strong> Each finding shows the result of one run: the newest definite result, "
           "or without one the newest test. The runs can differ in verifier version and time. Screenshots are in the "
           "report of the run, linked at each result.</p>",
           "<table><thead><tr><th>Run</th><th>Verifier</th><th>Selection</th><th>Findings shown from it</th></tr></thead>",
           "<tbody>"]
    for index, source in enumerate(kept):
        manifest = source["manifest"]
        count = len((manifest.get("selection") or "").split(","))
        selection = f"{count} selected" if manifest.get("selection") else "all findings"
        out.append(f'<tr><td><a href="{html.escape(source["href"])}">{when(source)}</a></td>'
                   f"<td>{html.escape(manifest['verifier']['commit'][:8])}</td><td>{selection}</td>"
                   f"<td>{sum(i == index for i in chosen.values())}</td></tr>")
    out.append("</tbody></table>")
    if left:
        out.append("<p>Left out: " + " · ".join(f"{when(s)} ({html.escape(reason)})" for s, reason in left) + "</p>")
    return "\n".join(out) + "\n"


def once(page: str, old: str, new: str) -> str:
    if page.count(old) != 1:
        raise ValueError(f"the verifier's report has {page.count(old)} places for {old[:60]!r}, expected 1")
    return page.replace(old, new)


def name_runs(page: str, findings: list[tuple[str, str, bool]], kept: list[dict], left: list[tuple[dict, str]],
              chosen: dict[str, int]) -> str:
    """Put the runs into the verifier's page: the table of runs, and at each finding the run its result is from.
    findings: ID, anchor of its result and whether it was tested, in the order of the summary's rows."""
    start = page.index('<div class="ver-grid">')
    end = page.index("</tbody>", start)
    body = page.index("<tbody>", start)
    rows = ROW.findall(page[body:end])
    if len(rows) != len(findings):
        raise ValueError(f"the verifier's report lists {len(rows)} findings, expected {len(findings)}")
    marked = []
    for row, (finding, _, _) in zip(rows, findings):
        if finding in chosen:
            row, count = CONTEXT.subn(lambda m, i=chosen[finding]: f"{m[1]} · Run {when(kept[i])}{m[2]}", row, count=1)
            if not count:
                raise ValueError(f"no place for the run of {finding} in the verifier's report")
        marked.append(row)
    page = page[:body] + "<tbody>\n" + "\n".join(marked) + "\n" + page[end:]
    for finding, anchor, tested in findings:
        if tested and finding in chosen:
            source = kept[chosen[finding]]
            box = re.search(rf'id="{re.escape(anchor)}">\s*<p class="ver-head">.*?</p>', page, re.S)
            if not box:
                raise ValueError(f"no result of {finding} in the verifier's report")
            link = (f'\n<p><strong>Run:</strong> <a href="{html.escape(source["href"])}#{html.escape(anchor)}">'
                    f"{when(source)}</a></p>")
            page = page[:box.end()] + link + page[box.end():]
    return once(page, '<div class="ver-filters">', sources_html(kept, left, chosen) + '<div class="ver-filters">')


def combine(results: Path, slug: str, output: Path, run: Path | None = None, name: str = ".") -> str:
    """Write the combined report to output; returns one line about it."""
    import hashlib
    import tempfile

    import yaml
    from appsec_verifier.verify.annotated_report import _section_id, annotate_html
    from appsec_verifier.verify.annotation_view import findings as display
    from appsec_verifier.verify.report import annotate_assessment, checked_verdict, merge_reports, read_report

    assessment = results / f"appsec-assessment-{slug}.yaml"
    body = assessment.read_bytes()
    sources = load_sources(results, slug, run, name)
    for source in sources:
        source["doc"], errors = read_report(source["report"])
        if errors:
            raise ValueError(f"{source['report'].name} of {source['name']}: {errors[0]}")
    kept, left = usable(sources, hashlib.sha256(body).hexdigest())
    if len(kept) < 2:
        return "not written: fewer than two verifications to combine"
    chosen = choose([s["doc"] for s in kept], checked_verdict)
    merged = None
    for index, source in enumerate(kept):
        doc = {"meta": source["doc"]["meta"],
               "results": [r for r in source["doc"]["results"] if chosen[r["finding_ref"]["id"]] == index]}
        merged = merge_reports(merged or {"meta": {}, "results": []}, doc)
    annotated = annotate_assessment(yaml.load(body, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)), merged,
                                    verification_report="")
    for threat in annotated.get("threats") or []:
        block = threat.get("dynamic_verification")
        if block and threat["id"] in chosen:  # the version that tested the finding, not the newest one
            block["verifier_version"] = kept[chosen[threat["id"]]]["doc"]["meta"].get("verifier_version")
    page = assessment.with_suffix(".html").read_text(encoding="utf-8")
    # An empty directory: screenshots have the same file names in every run, so none may be picked up from one.
    with tempfile.TemporaryDirectory() as empty:
        page = annotate_html(page, annotated, merged, Path(empty))
    entries = [(t["id"], _section_id(t), t["dynamic_verification"]["tested"]) for t in display(annotated, merged)[1]]
    output.write_text(name_runs(page, entries, kept, left, chosen), encoding="utf-8")
    return f"{len(chosen)} findings from {len(kept)} runs"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("results", type=Path, help="directory of the published assessment")
    parser.add_argument("slug", help="<target>-<depth>, e.g. juice-shop-standard")
    parser.add_argument("--output", type=Path, required=True, metavar="FILE", help="the HTML report to write")
    parser.add_argument("--run", type=Path, metavar="DIR", help="verification not published yet")
    parser.add_argument("--run-name", default=".", metavar="NAME",
                        help="with --run: the directory it is published in, '.' for a full verification")
    opts = parser.parse_args()
    try:
        print(combine(opts.results.resolve(), opts.slug, opts.output, opts.run, opts.run_name))
    except (OSError, ValueError, KeyError, ImportError) as error:
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
