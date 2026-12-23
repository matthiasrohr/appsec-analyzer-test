#!/usr/bin/env python3
"""Build the website with the published reports from results/, for GitHub Pages.

  ./build-site.py        writes .work/site/; open .work/site/index.html in a browser

Copies the HTML and SVG files of every published run, under their path in results/, and writes
an overview of all runs, newest first per application, and a page with the diagrams of each run.
Everything else stays on GitHub; each run links to its directory there. The workflow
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
LIMIT = 1_000_000_000  # bytes; what GitHub Pages takes for one site

# In the order of the links of a run; the suffix follows appsec-assessment-<target>-<depth>.
REPORTS = (("annotated.html", "Report with Verification (AppSec Analyzer + Verifier)"),
           ("html", "Report without Verification (only AppSec Analyzer)"))
COMBINED = (("combined.html", "All verifications combined (AppSec Verifier)"),)

STYLE = """
:root { color-scheme: light dark; --bg: #f6f7f9; --card: #fff; --text: #1c2330; --muted: #5b6575;
  --line: #d9dee6; --accent: #1f5fbf; }
@media (prefers-color-scheme: dark) { :root { --bg: #12161d; --card: #1b212b; --text: #e4e8ee;
  --muted: #9aa5b5; --line: #323b49; --accent: #86b3f7; } }
* { box-sizing: border-box; }
body { margin: 0 auto; max-width: 60rem; padding: 1.5rem 1rem 4rem; background: var(--bg); color: var(--text);
  font: 1rem/1.5 system-ui, sans-serif; overflow-wrap: anywhere; }
a { color: var(--accent); }
h1 { font-size: 1.6rem; margin: 0 0 .25rem; }
h2 { font-size: 1.25rem; margin: 2.5rem 0 .75rem; }
h3 { font-size: 1rem; margin: 0; }
p { margin: .25rem 0; }
.muted, dt { color: var(--muted); }
nav, .links { display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; margin-top: .75rem; }
article, figure { background: var(--card); border: 1px solid var(--line); border-radius: .5rem;
  padding: 1rem; margin: 0 0 .75rem; }
dl { display: grid; grid-template-columns: max-content 1fr; gap: .1rem 1rem; margin: .5rem 0 0; }
dd { margin: 0; }
details { margin-top: .75rem; }
summary { cursor: pointer; }
li { margin: .5rem 0; }
figcaption { margin-bottom: .75rem; }
figure img { display: block; max-width: 100%; height: auto; }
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


def link(href: str, text: str) -> str:
    return f'<a href="{html.escape(href)}">{html.escape(text)}</a>'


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


def when(manifest: dict, directory: Path) -> datetime.datetime | None:
    """The start of a run in UTC; without one in the manifest, the time in the directory's name."""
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
    return f"{time:%Y-%m-%d %H:%M}" if time else directory.name


def tool(manifest: dict, key: str) -> str:
    """Branch and short commit of the analyzer or verifier."""
    build = part(manifest, key)
    return " ".join(str(value) for value in (build.get("branch"), str(build.get("commit") or "")[:8]) if value)


def subdirectories(directory: Path) -> list[Path]:
    if directory.is_symlink() or not directory.is_dir():
        return []
    return sorted(path for path in directory.iterdir() if path.is_dir() and not path.is_symlink())


def copy(run: Path) -> list[Path]:
    """The run's HTML and SVG files, copied to the site; their paths relative to the run."""
    copied = []
    for directory, names, files in os.walk(run):  # does not follow links to directories
        names.sort()
        for name in sorted(files):
            source = Path(directory, name)
            if source.suffix not in (".html", ".svg") or source.is_symlink():
                continue
            target = SITE / source.relative_to(RESULTS)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            copied.append(source.relative_to(run))
    return copied


def report_links(directory: Path, slug: str, reports: tuple = REPORTS) -> list[str]:
    base = directory.relative_to(RESULTS).as_posix()
    return [link(quote(f"{base}/appsec-assessment-{slug}.{suffix}"), text) for suffix, text in reports
            if (SITE / base / f"appsec-assessment-{slug}.{suffix}").is_file()]


def source_link(directory: Path) -> str:
    path = quote(directory.relative_to(RESULTS.parent).as_posix())
    return link(f"https://github.com/{REPOSITORY}/tree/main/{path}", "All files on GitHub")


def caption(name: str) -> str:
    """figure1b.svg: Figure 1b; data-flow-F-004.svg: Data flow F-004; abuse-case-AC-B-001_F-030.svg:
    Abuse case AC-B-001 · F-030."""
    name = name.removesuffix(".svg").replace("_", " · ")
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
    # The report's figures first, then diagrams/.
    for name in sorted(names, key=lambda name: ("/" in name, name)):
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
        body = "\n".join([f"<h1>{html.escape(title)}</h1>", f"<p>{link(up + 'index.html', 'All reports')}</p>",
                          "<h2>Diagrams</h2>", *figures])
        (SITE / run.relative_to(RESULTS) / "diagrams.html").write_text(page(title, body), encoding="utf-8")
    return len(figures)


def rows(pairs: list[tuple[str, str]]) -> str:
    return "<dl>" + "".join(f"<dt>{html.escape(key)}</dt><dd>{html.escape(value)}</dd>"
                            for key, value in pairs if value) + "</dl>"


def partial(directory: Path, slug: str) -> str:
    """A verification of selected findings, or by another verifier branch, as a list item."""
    manifest = load(directory / f"run-verification-{slug}.json")
    links = [*report_links(directory, slug), source_link(directory)]
    return (f"<li>{html.escape(shown(when(manifest, directory), directory))}"
            + rows([("Selection", str(manifest.get("selection") or "").replace(",", ", ")),
                    ("Verdicts", summary(manifest, "Verdicts")), ("Verifier", tool(manifest, "verifier"))])
            + f'<div class="links">{"".join(links)}</div></li>')


def entry(target: str, depth: str, run: Path) -> tuple[str, str]:
    """A run's sort key and its card for the overview."""
    slug = f"{target}-{depth}"
    manifest = load(run / f"run-{slug}.json")
    verification = load(run / f"run-verification-{slug}.json")
    time = when(manifest, run)
    title = f"{shown(time, run)} · {depth}"
    files = copy(run)
    count = diagrams(run, slug, files, f"{target} · {title}")
    base = run.relative_to(RESULTS).as_posix()

    links = report_links(run, slug)
    prefix = f"appsec-assessment-{slug}."
    names = {path.as_posix() for path in files}
    if f"{prefix}figure1.svg" in names:
        links.append(link(quote(f"{base}/{prefix}figure1.svg"),
                          f"{first_figure(names, prefix)}: architecture and threats"))
    links += report_links(run, slug, COMBINED)
    if count:
        links.append(link(quote(f"{base}/diagrams.html"), f"Diagrams ({count})"))
    links.append(source_link(run))
    profile = manifest.get("profile")
    analyzer = tool(manifest, "analyzer") + (f" · {profile}" if profile not in (None, "claude") else "")
    card = [f"<article><h3>{html.escape(title)}</h3>",
            rows([("Findings", summary(manifest, "Findings")), ("Verdicts", summary(verification, "Verdicts")),
                  ("Analyzer", analyzer), ("Verifier", tool(verification, "verifier"))]),
            f'<div class="links">{"".join(links)}</div>']
    if count == 0 and len(links) == 1:
        card.append('<p class="muted">Data only: runs of analyzer branches other than dev and main '
                    "keep no report.</p>")
    more = [partial(path, slug) for path in reversed(subdirectories(run)) if path.name.startswith("verify-")]
    if more:
        card.append(f"<details><summary>Further verifications ({len(more)})</summary>"
                    f'<ul>{"".join(more)}</ul></details>')
    card.append("</article>")
    return (time.isoformat() if time else "") + run.name, "".join(card)


def build() -> int:
    """Write the site; the number of runs on it."""
    if SITE.is_symlink():
        raise SystemExit(f"error: {SITE} is a symbolic link")
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir(parents=True)

    sections, names, total = [], [], 0
    for target in subdirectories(RESULTS):
        runs = [entry(target.name, depth, run) for depth in DEPTHS for run in subdirectories(target / depth)]
        if not runs:
            continue
        total += len(runs)
        names.append(link(f"#{quote(target.name)}", f"{target.name} ({len(runs)})"))
        sections.append(f'<h2 id="{html.escape(target.name)}">{html.escape(target.name)}</h2>')
        sections += [card for _, card in sorted(runs, reverse=True)]
    body = "\n".join([
        "<h1>AppSec Analyzer test reports</h1>",
        '<p class="muted">Assessments of deliberately vulnerable applications and reference projects, '
        "newest first. Times are UTC.</p>",
        f'<nav>{"".join(names)}</nav>', *(sections or ["<p>No published runs.</p>"])])
    (SITE / "index.html").write_text(page("AppSec Analyzer test reports", body), encoding="utf-8")
    return total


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
