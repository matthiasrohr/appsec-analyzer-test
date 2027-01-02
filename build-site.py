#!/usr/bin/env python3
"""Build the website with the published reports from results/, for GitHub Pages.

  ./build-site.py        writes .work/site/; open .work/site/index.html in a browser

Copies the HTML and SVG files and the SBOM of every published run, under their path in results/, with
the finding cards of the reports unfolded, and writes an overview and a page with the diagrams of each
run. The overview shows per application the newest run and folds the others; each run has its verification
above the static assessment it builds on, and below it the check of its dependencies with the SBOM, where
it had one. Both of the first show what the models cost, and the head of the page adds it up over all
runs. Everything else stays on GitHub; each run links to its directory there. The workflow
.github/workflows/pages.yml publishes the result.
"""

from __future__ import annotations

import datetime
import html
import json
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
SITE = ROOT / ".work" / "site"
DEPTHS = ("quick", "standard", "thorough")
RUN_TIME = re.compile(r"(?:verify-)?([0-9]{8}-[0-9]{6})(?:_|$)")
REPOSITORY = os.environ.get("GITHUB_REPOSITORY") or "matthiasrohr/appsec-analyzer-test"
REPOSITORY_URL = f"https://github.com/{REPOSITORY}"
ANALYZER = ("AppSec Analyzer", "https://github.com/appsec-foundry/appsec-analyzer")
VERIFIER = ("AppSec Verifier", "https://github.com/appsec-foundry/appsec-verifier")
SCANNER = ("OSV-Scanner", "https://github.com/google/osv-scanner")  # the analyzer runs it with --sca
LIMIT = 1_000_000_000  # bytes; what GitHub Pages takes for one site

# A finding's card that an older report folds: a link to the finding stops at its closed title.
FOLDED_CARD = re.compile(rb'(<details class="card [a-z]+")>')

SEVERITIES = re.compile(r"(Critical|High|Medium|Low) (\d+)")
# "14 verified · 1 undecided · supporting evidence · 37 not tested 53 unsupported": each number with its text.
VERDICTS = re.compile(r"(\d+) (.+?)(?=(?:\s*·)?\s+\d+ |$)")
# What the models cost: "≈ USD 20.21 at API prices · …" of the analyzer, "… · $9.75 of $30.00 at API prices"
# of the verifier.
ANALYZER_COST = re.compile(r"USD (\d+(?:\.\d+)?)")
VERIFIER_COST = re.compile(r"\$(\d+(?:\.\d+)?) of \$")

STYLE = """
:root { color-scheme: light dark; --bg: #f4f6f9; --card: #fff; --text: #1a2230; --muted: #5a6475;
  --line: #d8dee7; --static: #2459b3; --static-bg: #f1f5fc; --verified: #13734a; --verified-bg: #edf8f2;
  --dependencies: #6a46a8; --dependencies-bg: #f6f2fc;
  --critical: #a4161a; --high: #d1480f; --medium: #b98900; --low: #5a7d9a; }
@media (prefers-color-scheme: dark) { :root { --bg: #11151b; --card: #1a2029; --text: #e5e9ef;
  --muted: #9ba6b6; --line: #313a47; --static: #8db5f5; --static-bg: #1a2433; --verified: #6fd0a0;
  --dependencies: #c0a5f0; --dependencies-bg: #231e30; --verified-bg: #172a23; --critical: #ff7b7f; --high: #ff9a62; --medium: #e6bd4a; --low: #9dbbd3; } }
* { box-sizing: border-box; }
body { margin: 0 auto; max-width: 64rem; padding: 2rem 1rem 4rem; background: var(--bg); color: var(--text);
  font: .9375rem/1.5 system-ui, sans-serif; overflow-wrap: anywhere; }
a { color: var(--static); }
h1 { font-size: 1.6rem; line-height: 1.25; margin: 0; }
h2 { font-size: 1.3rem; margin: 2.5rem 0 .75rem; }
h3 { font-size: 1rem; margin: 0; }
p { margin: .25rem 0; }
.muted { color: var(--muted); }
.small { font-size: .8125rem; }
nav { display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; margin-top: 1rem; }
.top { padding: 0; }
.top .links { --tone: var(--static); }
.costs { display: flex; flex-wrap: wrap; align-items: baseline; gap: .1rem 1.25rem; margin-top: 1.25rem; }
.legend { display: grid; grid-template-columns: repeat(auto-fit, minmax(17rem, 1fr)); gap: .75rem; margin-top: 1rem; }
.legend p { margin: 0; padding: .1rem 0 .1rem .75rem; border-left: .25rem solid var(--tone); }
article, figure { background: var(--card); border: 1px solid var(--line); border-radius: .6rem;
  margin: 0 0 1rem; overflow: hidden; }
header { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: .25rem 1rem; padding: .7rem 1rem; }
.verification { --tone: var(--verified); --tone-bg: var(--verified-bg); }
.static { --tone: var(--static); --tone-bg: var(--static-bg); }
.dependencies { --tone: var(--dependencies); --tone-bg: var(--dependencies-bg); }
.layer { display: grid; grid-template-columns: 12rem 1fr auto; gap: .5rem 1.25rem; align-items: center;
  padding: .8rem 1rem .8rem .75rem; border-top: 1px solid var(--line); border-left: .25rem solid var(--tone);
  background: var(--tone-bg); }
.none { background: none; border-left-style: dashed; }
.name { color: var(--tone); font-weight: 650; }
.layer span.small { display: block; }
.layer span.small a, .legend a { color: inherit; }
.count { font-size: 1.15rem; font-weight: 650; }
.parts { display: flex; flex-wrap: wrap; gap: 0 1rem; }
.parts b::before { content: ""; display: inline-block; width: .6em; height: .6em; border-radius: 50%;
  margin-right: .4em; background: var(--level); }
.critical { --level: var(--critical); } .high { --level: var(--high); }
.medium { --level: var(--medium); } .low { --level: var(--low); }
.links { display: flex; flex-wrap: wrap; gap: .4rem; }
.links a { padding: .25rem .7rem; border: 1px solid var(--tone); border-radius: .4rem; color: var(--tone);
  text-decoration: none; white-space: nowrap; }
.links a.main { background: var(--tone); color: var(--card); font-weight: 600; }
.links a:hover { text-decoration: underline; }
.layer details { grid-column: 1 / -1; }
summary { cursor: pointer; }
.more { list-style: none; margin: .5rem 0 0; padding: 0; }
.more li { display: grid; grid-template-columns: 8.5rem 1fr 1fr auto; gap: .1rem 1rem; padding: .4rem 0;
  border-top: 1px solid var(--line); }
.others[open] > summary { margin-bottom: 1rem; }
figure { padding: 1rem; }
figcaption { margin-bottom: .75rem; }
figure img { display: block; max-width: 100%; height: auto; }
@media (max-width: 46rem) { .layer, .more li { grid-template-columns: 1fr; } }
"""


def page(title: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>{STYLE}</style>
</head>
<body>
{body}
</body>
</html>
"""


def link(href: str, text: str, title: str = "", main: bool = False) -> str:
    """A link; the title says in full what a short text stands for."""
    more = (f' title="{html.escape(title)}"' if title else "") + (' class="main"' if main else "")
    return f'<a href="{html.escape(href)}"{more}>{html.escape(text)}</a>'


def load(path: Path) -> dict:
    if path.is_symlink():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def part(manifest: dict, key: str) -> dict:
    value = manifest.get(key)
    return value if isinstance(value, dict) else {}


def summary(manifest: dict, label: str) -> str:
    """The text after "<label>: " in the summary a manifest keeps, or nothing."""
    lines = manifest.get("summary")
    for line in lines if isinstance(lines, list) else []:
        if isinstance(line, str) and line.startswith(f"{label}: "):
            return line.partition(": ")[2]
    return ""


def cost(manifest: dict, label: str, pattern: re.Pattern) -> float | None:
    """What the models of a run cost in USD, from its summary; None where it has no amount."""
    match = pattern.search(summary(manifest, label))
    return float(match[1]) if match else None


def costs(run: Path, slug: str) -> tuple[float | None, list[float | None]]:
    """What the static assessment of a run cost, and each of its verifications."""
    verifications = [load(directory / f"run-verification-{slug}.json") for directory in
                     (run, *(path for path in subdirectories(run) if path.name.startswith("verify-")))]
    return (cost(load(run / f"run-{slug}.json"), "Cost", ANALYZER_COST),
            [cost(manifest, "Run", VERIFIER_COST) for manifest in verifications if manifest])


def total(amounts: list[float | None]) -> float:
    return sum(amount for amount in amounts if amount is not None)


def dollars(amount: float | None) -> str:
    return "" if amount is None else f"${amount:,.2f}"


def when(manifest: dict, directory: Path) -> datetime.datetime | None:
    """The start of a run in UTC, which also sorts the runs; without one in the manifest, the time in the directory's name."""
    try:
        started = datetime.datetime.fromisoformat(manifest["started"])
        return started.astimezone(datetime.timezone.utc)
    except (KeyError, TypeError, ValueError):
        pass
    match = RUN_TIME.match(directory.name)
    try:
        return datetime.datetime.strptime(match[1], "%Y%m%d-%H%M%S").replace(tzinfo=datetime.timezone.utc)
    except (TypeError, ValueError):
        return None


def shown(time: datetime.datetime | None, directory: Path) -> str:
    """The start in the time zone of the system that builds the site; pages.yml sets the one of the scans."""
    return f"{time.astimezone():%Y-%m-%d %H:%M %Z}" if time else directory.name


def tool(manifest: dict, key: str) -> str:
    """Branch and short commit of the analyzer or verifier."""
    build = part(manifest, key)
    return " · ".join(str(value) for value in (build.get("branch"), str(build.get("commit") or "")[:8]) if value)


def subdirectories(directory: Path) -> list[Path]:
    if directory.is_symlink() or not directory.is_dir():
        return []
    return sorted(path for path in directory.iterdir() if path.is_dir() and not path.is_symlink())


def copy(run: Path) -> list[Path]:
    """The run's HTML and SVG files, copied to the site; their paths relative to the run. Finding cards
    are open in the copy, so that links and the browser's search reach their text."""
    copied = []
    for directory, names, files in os.walk(run):  # does not follow links to directories
        names.sort()
        for name in sorted(files):
            source = Path(directory, name)
            if source.suffix not in (".html", ".svg") or source.is_symlink():
                continue
            target = SITE / source.relative_to(RESULTS)
            target.parent.mkdir(parents=True, exist_ok=True)
            if source.suffix == ".html":
                target.write_bytes(FOLDED_CARD.sub(rb"\1 open>", source.read_bytes()))
            else:
                shutil.copyfile(source, target)
            copied.append(source.relative_to(run))
    return copied


def report(directory: Path, slug: str, suffix: str) -> str:
    """The address of one of the reports on the site, or '' without it."""
    path = f"{directory.relative_to(RESULTS).as_posix()}/appsec-assessment-{slug}.{suffix}"
    return quote(path) if (SITE / path).is_file() else ""


def on_github(path: Path, kind: str = "tree") -> str:
    return f"{REPOSITORY_URL}/{kind}/main/{quote(path.relative_to(RESULTS.parent).as_posix())}"


def caption(name: str) -> str:
    """threats.svg: Threat overview; figure1b.svg: Figure 1b; data-flow-F-004.svg: Data flow F-004;
    abuse-case-AC-B-001_F-030.svg: Abuse case AC-B-001 · F-030."""
    name = name.removesuffix(".svg").replace("_", " · ")
    if name == "threats":
        return "Threat overview"
    name = re.sub(r"^figure(?=\d)", "Figure ", name)
    return re.sub(r"^(data-flow|abuse-case)-", lambda m: m[1].replace("-", " ").capitalize() + " ", name)


def first_figure(names: set[str], prefix: str) -> str:
    """The number of figure1.svg as its own title has it: 1a beside a figure1b.svg, otherwise 1."""
    return "Figure 1a" if f"{prefix}figure1b.svg" in names else "Figure 1"


def diagrams(run: Path, slug: str, files: list[Path], title: str) -> int:
    """diagrams.html for a run with diagrams; how many it shows. A -dark file is the same diagram
    for dark mode, not one of its own."""
    prefix = f"appsec-assessment-{slug}."
    names = {path.as_posix() for path in files if path.suffix == ".svg"}
    figures = []
    # The report's figures in its order, the threat overview first, then diagrams/.
    for name in sorted(names, key=lambda name: ("/" in name, not name.startswith(f"{prefix}threats"), name)):
        light = name.removesuffix("-dark.svg") + ".svg"
        if name.endswith("-dark.svg") and light in names:
            continue
        dark = name.removesuffix(".svg") + "-dark.svg"
        text = (first_figure(names, prefix) if name == f"{prefix}figure1.svg"
                else caption(name.rpartition("/")[2].removeprefix(prefix)))
        source = (f'<source media="(prefers-color-scheme: dark)" srcset="{html.escape(quote(dark))}">'
                  if dark in names else "")
        figures.append(f'<figure><figcaption>{link(quote(name), text)}</figcaption><picture>{source}'
                       f'<img src="{html.escape(quote(name))}" alt="{html.escape(text)}" loading="lazy">'
                       "</picture></figure>")
    if figures:
        up = "../" * len(run.relative_to(RESULTS).parts)
        body = "\n".join([f"<h1>{html.escape(title)}</h1>", f"<p>{link(up + 'index.html', 'All reports')} · {link(on_github(run), 'All files on GitHub')}</p>",
                          "<h2>Diagrams</h2>", *figures])
        (SITE / run.relative_to(RESULTS) / "diagrams.html").write_text(page(title, body), encoding="utf-8")
    return len(figures)


def dependency_layer(run: Path, slug: str, manifest: dict) -> str:
    """The dependency check of a run with its SBOM, which the site serves itself; nothing without the check."""
    text, name = html.escape(summary(manifest, "Dependencies")), f"sbom-{slug}.cdx.json"
    components = load(run / name).get("components")
    if not text and not isinstance(components, list):
        return ""
    if href := report(run, slug, "html"):
        text = re.sub(r"\bF-\d+\b", lambda found: link(f"{href}#{found[0].lower()}", found[0]), text)
    figures, links = f'<div class="small">{text}</div>', []
    if isinstance(components, list):
        target = SITE / run.relative_to(RESULTS) / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(run / name, target)
        links.append(link(quote(f"{run.relative_to(RESULTS).as_posix()}/{name}"), "SBOM",
                          "Software bill of materials: every package version found (CycloneDX, JSON)", main=True))
        figures = f'<span class="count">{len(components):,} package versions</span>{figures}'
    return layer("dependencies", "Dependencies (SCA)", SCANNER, [], figures, links)


def verdicts(manifest: dict) -> list[tuple[str, str]]:
    return VERDICTS.findall(summary(manifest, "Verdicts"))


def layer(kind: str, name: str, source: tuple[str, str], details: list[str], figures: str, links: list[str],
          more: str = "") -> str:
    """One of the two parts of a run: what was done by which tool, its figures and its links."""
    small = f'<span class="small">{link(source[1], source[0])}</span>' + "".join(f'<span class="small muted">{html.escape(text)}</span>' for text in details if text)
    return (f'<section class="layer {kind}"><div><span class="name">{name}</span>{small}</div>'
            f'<div>{figures}</div><div class="links">{"".join(links)}</div>{more}</section>')


def partial(directory: Path, slug: str) -> str:
    """A verification of selected findings, or by another verifier branch, as a list item."""
    manifest = load(directory / f"run-verification-{slug}.json")
    selection = str(manifest.get("selection") or "all findings").removeprefix("findings ")
    ids = selection.split(",")
    if len(ids) > 6:
        selection = f"{', '.join(ids[:4])} and {len(ids) - 4} more"
    else:
        selection = ", ".join(ids)
    href = report(directory, slug, "annotated.html")
    target = (link(href, "Report", "Report with verification: AppSec Analyzer + AppSec Verifier") if href
              else link(on_github(directory), "Files"))
    result = " · ".join(f"{number} {text}" for number, text in verdicts(manifest))
    details = " · ".join(filter(None, (tool(manifest, "verifier"), dollars(cost(manifest, "Run", VERIFIER_COST)))))
    return (f"<li><span>{html.escape(shown(when(manifest, directory), directory))}</span>"
            f"<span>{html.escape(selection)}</span>"
            f'<span>{html.escape(result)}<span class="small muted">{html.escape(details)}</span>'
            f"</span><span>{target}</span></li>")


def verification_layer(run: Path, slug: str) -> str:
    manifest = load(run / f"run-verification-{slug}.json")
    links = []
    href, markdown = report(run, slug, "annotated.html"), run / f"appsec-assessment-{slug}.annotated.md"
    title = "Report with verification: AppSec Analyzer + AppSec Verifier"
    if href:
        links.append(link(href, "Report", title, main=True))
    elif markdown.is_file() and not markdown.is_symlink():  # older verifiers wrote no HTML
        links.append(link(on_github(markdown, "blob"), "Report (Markdown)", title, main=True))

    items = [partial(path, slug) for path in reversed(subdirectories(run)) if path.name.startswith("verify-")]
    combined = report(run, slug, "combined.html")
    more = ""
    if items or combined:
        head = f"<p>{link(combined, 'All verifications in one report')}</p>" if combined else ""
        more = (f"<details><summary>More verifications ({len(items)})</summary>{head}"
                f'<ul class="more">{"".join(items)}</ul></details>')

    found = verdicts(manifest)
    if not manifest and not links:
        return layer("verification none", "Dynamic Verification", VERIFIER, [], '<span class="muted">Not run in full</span>' if items
                     else '<span class="muted">Not run</span>', [], more)
    first = next((number for number, text in found if text == "verified"), "0")
    rest = "".join(f"<span>{number} {html.escape(text)}</span>" for number, text in found if text != "verified")
    figures = (f'<span class="count">{first} verified</span><div class="parts small muted">{rest}</div>'
               if found else "")
    return layer("verification", "Dynamic Verification", VERIFIER, [tool(manifest, "verifier"), dollars(cost(manifest, "Run", VERIFIER_COST))], figures, links, more)


def static_layer(run: Path, slug: str, manifest: dict, files: list[Path], count: int) -> str:
    links = []
    href = report(run, slug, "html")
    if href:
        links.append(link(href, "Report", "Report without verification: only AppSec Analyzer", main=True))
    prefix = f"appsec-assessment-{slug}."
    names = {path.as_posix() for path in files}
    if f"{prefix}figure1.svg" in names:
        links.append(link(report(run, slug, "figure1.svg"), first_figure(names, prefix),
                          "Architecture and threat overview"))
    if count:
        links.append(link(quote(f"{run.relative_to(RESULTS).as_posix()}/diagrams.html"), f"Diagrams ({count})"))


    text = summary(manifest, "Findings")
    total = re.match(r"\d+", text)
    levels = "".join(f'<span class="{level.lower()}"><b></b>{number} {level}</span>'
                     for level, number in SEVERITIES.findall(text))
    figures = f'<span class="count">{total[0]} findings</span>' if total else ""
    figures += f'<div class="parts small">{levels}</div>' if levels else ""
    if not href:
        figures += ('<p class="small muted">Data only: runs of analyzer branches other than dev, dev-X.Y and main '
                    "keep no report.</p>")
    profile = manifest.get("profile")
    return layer("static", "Static Assessment", ANALYZER,
                 [tool(manifest, "analyzer"), str(profile) if profile not in (None, "claude") else "",
                  dollars(cost(manifest, "Cost", ANALYZER_COST))],
                 figures, links)


def cost_overview(amounts: list[tuple[float | None, list[float | None]]]) -> str:
    """What the models of all runs on the page cost, or nothing where no run has an amount."""
    static = [assessment for assessment, _ in amounts]
    dynamic = [verification for _, verifications in amounts for verification in verifications]
    known = [amount for amount in static + dynamic if amount is not None]
    if not known:
        return ""
    missing = len(static + dynamic) - len(known)
    note = "At API prices, over all runs on this page" + (f"; {missing} without an amount" if missing else "") + "."
    return (f'<p class="costs"><span class="count">{dollars(total(known))} model costs</span>'
            f"<span>{dollars(total(dynamic))} Dynamic Verification ({len(dynamic)})</span>"
            f"<span>{dollars(total(static))} Static Assessment ({len(static)})</span>"
            f'<span class="small muted">{note}</span></p>')


def entry(target: str, depth: str, run: Path) -> tuple[str, bool, str]:
    """A run's sort key, whether it has a report, and its card for the overview: the verification
    above the static assessment it builds on."""
    slug = f"{target}-{depth}"
    manifest = load(run / f"run-{slug}.json")
    time = when(manifest, run)
    title = f"{shown(time, run)} · {depth}"
    files = copy(run)
    count = diagrams(run, slug, files, f"{target} · {title}")
    assessment, verifications = costs(run, slug)
    spent = dollars(total([assessment, *verifications]) or None)
    spent = f'<span title="Model costs at API prices, with all verifications">{spent} in total</span> · ' if spent else ""
    card = (f'<article><header><h3>{html.escape(title)}</h3>'
            f'<span class="small">{spent}{link(on_github(run), "All files on GitHub")}</span></header>'
            f"{verification_layer(run, slug)}{static_layer(run, slug, manifest, files, count)}"
            f"{dependency_layer(run, slug, manifest)}</article>")
    return (time.isoformat() if time else "") + run.name, bool(report(run, slug, "html")), card


def build() -> int:
    """Write the site; the number of runs on it."""
    if SITE.is_symlink():
        raise SystemExit(f"error: {SITE} is a symbolic link")
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir(parents=True)

    targets, amounts = [], []
    for target in subdirectories(RESULTS):
        amounts += [costs(run, f"{target.name}-{depth}") for depth in DEPTHS for run in subdirectories(target / depth)]
        runs = [entry(target.name, depth, run) for depth in DEPTHS for run in subdirectories(target / depth)]
        if runs:
            targets.append((target.name, sorted(runs, reverse=True)))
    # The application with the newest run first; of each the newest run with a report, the others folded.
    targets.sort(key=lambda item: item[1][0][0], reverse=True)
    sections, names = [], []
    for name, runs in targets:
        names.append(link(f"#{quote(name)}", name))
        first = next((run for run in runs if run[1]), runs[0])
        others = [card for run in runs if run is not first for card in run[2:]]
        sections += [f'<h2 id="{html.escape(name)}">{html.escape(name)}</h2>', first[2]]
        if others:
            sections.append(f'<details class="others"><summary>Other runs ({len(others)})</summary>'
                            f'{"".join(others)}</details>')
    body = "\n".join([
        '<header class="top"><h1>AppSec Analyzer test reports</h1><div class="links">'
        f'{link(REPOSITORY_URL, "GitHub repository", REPOSITORY, main=True)}'
        f'{link(on_github(RESULTS), "All results")}'
        f'{link(f"{REPOSITORY_URL}/actions", "Workflow runs")}</div></header>',
        '<div class="legend">'
        f'<p class="verification"><span class="name">Dynamic Verification</span><br>{link(*reversed(VERIFIER))} tests '
        "the findings of the static assessment against the running application. Its report is the assessment "
        "report with the results.</p>"
        f'<p class="static"><span class="name">Static Assessment</span><br>{link(*reversed(ANALYZER))} reads the source '
        "code and reports architecture, threats and findings.</p></div>",
        cost_overview(amounts),
        f'<nav>{"".join(names)}</nav>', *(sections or ["<p>No published runs.</p>"])])
    (SITE / "index.html").write_text(page("AppSec Analyzer test reports", body), encoding="utf-8")
    return sum(len(runs) for _, runs in targets)


def main() -> int:
    total = build()
    size = sum(path.stat().st_size for path in SITE.rglob("*") if path.is_file())
    print(f"{total} runs, {size / 1e6:.0f} MB of the {LIMIT / 1e6:.0f} MB GitHub Pages takes: {SITE / 'index.html'}")
    if size > LIMIT:
        print("error: too large for GitHub Pages; remove old runs from results/", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
