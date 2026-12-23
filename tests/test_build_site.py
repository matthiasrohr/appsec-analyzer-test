"""build-site.py: the website with the published reports.

  python3.12 -m unittest discover -s tests
"""

import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_site", ROOT / "build-site.py")
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)

SLUG = "juice-shop-standard"


class BuildSite(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.results, self.site = self.root / "results", self.root / ".work" / "site"
        for name, value in (("RESULTS", self.results), ("SITE", self.site)):
            patch = mock.patch.object(site, name, value)
            patch.start()
            self.addCleanup(patch.stop)

    def publish(self, name, files=(), manifest=None, verification=None):
        run = self.results / "juice-shop" / "standard" / name
        for file in files:
            path = run / file
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(file)
        run.mkdir(parents=True, exist_ok=True)
        for kind, data in (("run", manifest), ("run-verification", verification)):
            if data is not None:
                (run / f"{kind}-{SLUG}.json").write_text(json.dumps(data))
        return run

    def index(self):
        site.build()
        return (self.site / "index.html").read_text()

    def test_every_local_link_leads_to_a_file(self):
        self.publish("20261220-080606_feat+x_4bd36fec",
                     [f"appsec-assessment-{SLUG}.{end}" for end in
                      ("html", "annotated.html", "combined.html", "figure1.svg", "figure1-dark.svg", "yaml")]
                     + [f"diagrams/appsec-assessment-{SLUG}.data-flow-F-004.svg",
                        f"verify-20261221-061340/appsec-assessment-{SLUG}.annotated.html"])
        self.index()
        count = 0
        for file in self.site.rglob("*.html"):
            for target in re.findall(r'(?:href|src|srcset)="([^"#]+)"', file.read_text()):
                if not target.startswith("https://"):
                    count += 1
                    self.assertTrue((file.parent / unquote(target)).is_file(), f"{file}: {target}")
        self.assertEqual(count, 6 + 1 + 5)  # reports, figure 1 and diagrams; back to the overview; two diagrams

    def test_the_links_of_a_run_in_their_order(self):
        run = self.publish("20261220-080606_dev_4bd36fec",
                           [f"appsec-assessment-{SLUG}.{end}" for end in
                            ("html", "annotated.html", "combined.html", "figure1.svg", "figure1b.svg")])
        links = re.findall(r'<a href="([^"#]+)">([^<]+)</a>', self.index())
        base = f"{run.relative_to(self.results)}/appsec-assessment-{SLUG}"
        self.assertEqual(links[:3], [
            (f"{base}.annotated.html", "Report with Verification (AppSec Analyzer + Verifier)"),
            (f"{base}.html", "Report without Verification (only AppSec Analyzer)"),
            (f"{base}.figure1.svg", "Figure 1a: architecture and threats")])
        self.assertEqual([text for _, text in links[3:]],
                         ["All verifications combined (AppSec Verifier)", "Diagrams (2)", "All files on GitHub"])

    def test_the_first_figure_is_linked_under_the_number_in_its_title(self):
        figure = f"appsec-assessment-{SLUG}.figure1.svg"
        first = self.publish("20261220-080606_dev_aaaaaaaa", [figure])
        second = self.publish("20261221-080606_dev_bbbbbbbb", [figure, f"appsec-assessment-{SLUG}.figure1b.svg"])
        text = self.index()
        for run, number in ((first, "1"), (second, "1a")):
            path = run.relative_to(self.results)
            self.assertIn(f'<a href="{path}/{figure}">Figure {number}: architecture and threats</a>', text)
            self.assertIn(f'<a href="{figure}">Figure {number}</a>', (self.site / path / "diagrams.html").read_text())

    def test_only_html_and_svg_reach_the_site(self):
        run = self.publish("20261220-080606_dev_4bd36fec",
                           [f"appsec-assessment-{SLUG}.{end}" for end in ("html", "md", "yaml", "sarif.json")]
                           + [f"console-{SLUG}.log"])
        secret = self.root / "secret.html"
        secret.write_text("secret")
        (run / "linked.html").symlink_to(secret)
        self.index()
        self.assertEqual([path.name for path in self.site.rglob("*") if path.is_file() and path.name != "index.html"],
                         [f"appsec-assessment-{SLUG}.html"])

    def test_newest_run_first_with_its_figures(self):
        self.publish("20261220-080606_dev_aaaaaaaa", manifest={"summary": ["Findings: 65 · High 29"]})
        self.publish("20261222-214156_dev_bbbbbbbb",
                     manifest={"started": "2026-12-22T22:42:06+01:00", "summary": ["Findings: 123 · High 52"],
                               "analyzer": {"branch": "dev", "commit": "b" * 40}, "profile": "codex"},
                     verification={"summary": ["Verdicts: 14 verified"], "verifier": {"branch": "main"}})
        text = self.index()
        self.assertLess(text.index("2026-12-22 21:42"), text.index("2026-12-20 08:06"))
        for expected in ("123 · High 52", "65 · High 29", "14 verified", "dev bbbbbbbb · codex"):
            self.assertIn(expected, text)

    def test_a_run_without_a_report_says_so(self):
        self.publish("20261213-061308_feat+x_c05623fa", [f"appsec-assessment-{SLUG}.yaml"], manifest={})
        text = self.index()
        self.assertIn("Data only", text)
        self.assertIn("/tree/main/results/juice-shop/standard/20261213-061308_feat%2Bx_c05623fa", text)

    def test_text_from_a_run_is_escaped(self):
        self.publish("20261220-080606_dev_aaaaaaaa", manifest={"summary": ["Findings: <script>x</script>"]},
                     verification={"verifier": {"branch": "<b>"}})
        text = self.index()
        self.assertNotIn("<script>", text)
        self.assertNotIn("<b>", text)

    def test_broken_manifests_do_not_stop_the_build(self):
        run = self.publish("oddly-named", manifest={"started": 5, "summary": "x", "analyzer": []})
        (run / f"run-verification-{SLUG}.json").write_text("{")
        self.assertIn("oddly-named", self.index())

    def test_a_removed_run_leaves_the_site(self):
        run = self.publish("20261220-080606_dev_aaaaaaaa", [f"appsec-assessment-{SLUG}.html"])
        self.index()
        (run / f"appsec-assessment-{SLUG}.html").unlink()
        self.index()
        self.assertEqual([path.name for path in self.site.rglob("*.html")], ["index.html"])

    def test_the_workflow_follows_the_scan_workflow(self):
        workflows = ROOT / ".github" / "workflows"
        name = re.search(r"^name: (.+)$", (workflows / "scan-suite.yml").read_text(), re.M)[1]
        self.assertIn(f"workflows: [{name}]", (workflows / "pages.yml").read_text())


if __name__ == "__main__":
    unittest.main()
