"""build-site.py: the website with the published reports.

  python3.12 -m unittest discover -s tests
"""

import importlib.util
import json
import os
import re
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_site", ROOT / "build-site.py")
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)

SLUG = "juice-shop-standard"
ANALYZER = ("https://github.com/appsec-foundry/appsec-analyzer", "AppSec Analyzer")
VERIFIER = ("https://github.com/appsec-foundry/appsec-verifier", "AppSec Verifier")
ZONE = os.environ.get("TZ")
LINK = re.compile(r'<a href="([^"]+)"[^>]*>([^<]+)</a>')


def setUpModule():
    os.environ["TZ"] = "CET-1CEST,M3.5.0,M10.5.0/3"     # as in the workflows
    time.tzset()


def tearDownModule():
    os.environ.pop("TZ") if ZONE is None else os.environ.update(TZ=ZONE)
    time.tzset()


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

    def test_a_dependency_check_has_its_own_part_with_the_sbom(self):
        row = "Dependencies: 27 packages with known <b> vulnerabilities to update (F-131) · no reported malware"
        report, sbom = f"appsec-assessment-{SLUG}.html", f"sbom-{SLUG}.cdx.json"
        run = self.publish("20261225-080606_dev_6e960b14", [report, sbom], {"summary": ["Findings: 131 · High 5", row]})
        (run / sbom).write_text(json.dumps({"components": [{}] * 1679}))
        base = run.relative_to(self.results).as_posix()
        _, static, dependencies = re.findall(r"<section.*?</section>", self.index())
        self.assertNotIn("SBOM", static)
        self.assertIn("1,679 package versions", dependencies)
        self.assertIn("27 packages with known &lt;b&gt; vulnerabilities", dependencies)
        self.assertEqual(LINK.findall(dependencies)[1:], [(f"{base}/{report}#f-131", "F-131"),
                                                          (f"{base}/{sbom}", "SBOM")])
        self.assertEqual((self.site / base / sbom).read_text(), (run / sbom).read_text())
        # A run of a feature branch has no report the finding could lead to.
        (run / report).unlink()
        self.assertIn("to update (F-131)", self.index())

    def test_a_failed_dependency_check_has_no_sbom_and_a_run_without_it_no_part(self):
        run = self.publish("20261225-080606_dev_6e960b14", (), {"summary": ["Dependencies: not checked: no network"]})
        dependencies = re.findall(r"<section.*?</section>", self.index())[2]
        self.assertIn("not checked: no network", dependencies)
        self.assertNotIn("SBOM", dependencies)
        (run / f"run-{SLUG}.json").write_text(json.dumps({"summary": ["Findings: 130 · High 4"]}))
        self.assertEqual(len(re.findall(r"<section.*?</section>", self.index())), 2)

    def test_the_verification_stands_above_the_static_assessment(self):
        run = self.publish("20261220-080606_dev_4bd36fec",
                           [f"appsec-assessment-{SLUG}.{end}" for end in
                            ("html", "annotated.html", "figure1.svg", "figure1b.svg")])
        verification, static = re.findall(r"<section.*?</section>", self.index())
        base = f"{run.relative_to(self.results)}/appsec-assessment-{SLUG}"
        self.assertIn(">Dynamic Verification<", verification)
        self.assertEqual(LINK.findall(verification), [VERIFIER, (f"{base}.annotated.html", "Report")])
        self.assertIn(">Static Assessment<", static)
        self.assertEqual(LINK.findall(static), [
            ANALYZER,
            (f"{base}.html", "Report"), (f"{base}.figure1.svg", "Figure 1a"),
            (f"{run.relative_to(self.results)}/diagrams.html", "Diagrams (2)")])

    def test_a_verification_without_html_leads_to_its_markdown(self):
        self.publish("20261206-165748_dev_63965279", [f"appsec-assessment-{SLUG}.annotated.md"], verification={})
        self.assertRegex(self.index(), r'/blob/main/results/[^"]+\.annotated\.md"[^>]*>Report \(Markdown\)</a>')

    def test_a_run_without_verification_says_so(self):
        self.publish("20261206-194330_dev_00397ae0", [f"appsec-assessment-{SLUG}.html"], manifest={})
        verification = re.search(r"<section.*?</section>", self.index())[0]
        self.assertIn("Not run", verification)
        self.assertEqual(LINK.findall(verification), [VERIFIER])

    def test_more_verifications_are_listed_under_the_verification(self):
        run = self.publish("20261220-080606_dev_4bd36fec", [f"appsec-assessment-{SLUG}.combined.html"])
        for name, selection in (("verify-20261221-061340", "findings T-001,T-002"),
                                ("verify-20261221-072048", "findings " + ",".join(f"T-{n:03}" for n in range(1, 36)))):
            (run / name).mkdir()
            (run / name / f"run-verification-{SLUG}.json").write_text(json.dumps({"selection": selection}))
        verification = re.search(r"<section.*?</section>", self.index())[0]
        for expected in ("More verifications (2)", "All verifications in one report", ">T-001, T-002<",
                         ">T-001, T-002, T-003, T-004 and 31 more<"):
            self.assertIn(expected, verification)

    def test_the_verdicts_of_a_summary(self):
        text = "13 verified · 1 undecided · supporting evidence · 37 not tested 53 unsupported or incomplete"
        self.assertEqual(site.verdicts({"summary": [f"Verdicts: {text}"]}), [
            ("13", "verified"), ("1", "undecided · supporting evidence"), ("37", "not tested"),
            ("53", "unsupported or incomplete")])

    def test_the_newest_run_with_a_report_is_shown_and_the_others_folded(self):
        self.publish("20261220-080606_dev_aaaaaaaa", [f"appsec-assessment-{SLUG}.html"])
        self.publish("20261221-080606_dev_bbbbbbbb", [f"appsec-assessment-{SLUG}.html"])
        self.publish("20261222-080606_feat+x_cccccccc", manifest={})
        shown, folded = self.index().split('<details class="others">')
        self.assertIn("2026-12-21 09:06 CET · standard", shown)
        self.assertIn("Other runs (2)", folded)
        self.assertLess(folded.index("2026-12-22 09:06"), folded.index("2026-12-20 09:06"))

    def test_runs_sort_by_their_real_start_when_the_clock_goes_back(self):
        for hour in ("0030", "0110"):        # 02:30 CEST, then 02:10 CET
            self.publish(f"20261025-{hour}00_dev_aaaaaaaa", [f"appsec-assessment-{SLUG}.html"])
        text = self.index()
        self.assertLess(text.index("2026-10-25 02:10 CET"), text.index("2026-10-25 02:30 CEST"))

    def test_the_first_figure_is_linked_under_the_number_in_its_title(self):
        figure = f"appsec-assessment-{SLUG}.figure1.svg"
        first = self.publish("20261220-080606_dev_aaaaaaaa", [figure])
        second = self.publish("20261221-080606_dev_bbbbbbbb", [figure, f"appsec-assessment-{SLUG}.figure1b.svg"])
        text = self.index()
        for run, number in ((first, "1"), (second, "1a")):
            path = run.relative_to(self.results)
            self.assertIn((f"{path}/{figure}", f"Figure {number}"), LINK.findall(text))
            self.assertIn(f'<a href="{figure}">Figure {number}</a>', (self.site / path / "diagrams.html").read_text())

    def test_the_threat_overview_comes_first(self):
        run = self.publish("20270102-080606_dev_aaaaaaaa", [
            f"appsec-assessment-{SLUG}.{end}" for end in ("figure1.svg", "threats.svg", "threats-dark.svg")])
        self.index()
        text = (self.site / run.relative_to(self.results) / "diagrams.html").read_text()
        self.assertEqual(re.findall(r"<figcaption><a[^>]*>([^<]+)</a>", text), ["Threat overview", "Figure 1"])
        self.assertIn(f'srcset="appsec-assessment-{SLUG}.threats-dark.svg"', text)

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

    def test_finding_cards_are_open_on_the_site_and_unchanged_in_results(self):
        name = f"appsec-assessment-{SLUG}.html"
        source = self.publish("20261220-080606_dev_4bd36fec", [name]) / name
        folded = ('<details class="card medium">\r\n<details>x</details></details>'
                  '<details class="card low" open></details><code>&lt;details class="card low"&gt;</code>').encode()
        source.write_bytes(folded)
        self.index()
        self.assertEqual((self.site / source.relative_to(self.results)).read_bytes(),
                         folded.replace(b'medium">', b'medium" open>'))
        self.assertEqual(source.read_bytes(), folded)

    def test_newest_run_first_with_its_figures(self):
        self.publish("20261220-080606_dev_aaaaaaaa", manifest={"summary": ["Findings: 65 · High 29"]})
        self.publish("20261222-214156_dev_bbbbbbbb",
                     manifest={"started": "2026-12-22T22:42:06+01:00", "summary": ["Findings: 123 · High 52"],
                               "analyzer": {"branch": "dev", "commit": "b" * 40}, "profile": "codex"},
                     verification={"summary": ["Verdicts: 14 verified"], "verifier": {"branch": "main"}})
        text = self.index()
        self.assertLess(text.index("2026-12-22 22:42 CET"), text.index("2026-12-20 09:06 CET"))
        for expected in ("123 findings", "52 High", "65 findings", "14 verified", "dev · bbbbbbbb", "codex"):
            self.assertIn(expected, text)

    def test_costs_per_run_and_in_total(self):
        run = self.publish("20261220-080606_dev_aaaaaaaa",
                           manifest={"summary": ["Cost: ≈ USD 20.21 at API prices · 198 model calls"]},
                           verification={"summary": ["Run: 50m02s · 271 model calls · $9.75 of $30.00 at API prices"]})
        (run / "verify-20261221-061340").mkdir()
        (run / "verify-20261221-061340" / f"run-verification-{SLUG}.json").write_text(
            json.dumps({"summary": ["Run: 5m · $1.50 of $30.00"]}))
        self.publish("20261221-080606_dev_bbbbbbbb", manifest={"summary": ["Cost: USD 1000.00"]})
        self.publish("20261222-080606_dev_cccccccc", manifest={})
        text = self.index()
        for expected in ("$1,031.46 model costs", "$11.25 Dynamic Verification (2)", "$1,020.21 Static Assessment (3)",
                         "; 1 without an amount.", ">$31.46 in total<", ">$20.21<", ">$9.75<", ">$1.50<"):
            self.assertIn(expected, text)
        self.assertEqual(text.count(" in total<"), 2)

    def test_without_costs_none_are_shown(self):
        self.publish("20261220-080606_dev_aaaaaaaa", manifest={}, verification={})
        self.assertNotIn("$", self.index())

    def test_the_head_links_to_the_repository(self):
        repository = f"https://github.com/{site.REPOSITORY}"
        head = self.index().partition("</header>")[0]
        self.assertEqual(LINK.findall(head), [
            (repository, "GitHub repository"), (f"{repository}/tree/main/results", "All results"),
            (f"{repository}/actions", "Workflow runs")])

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
        self.assertIn(f"workflows: [{name}, ", (workflows / "pages.yml").read_text())

    def test_the_workflows_are_numbered_and_explained_in_the_readme(self):
        names = [re.search(r"^name: (.+)$", path.read_text(), re.M)[1]
                 for path in (ROOT / ".github" / "workflows").glob("*.yml")]
        self.assertEqual([name.split()[0] for name in sorted(names)], [str(n + 1) for n in range(len(names))])
        readme = (ROOT / "README.md").read_text()
        for name in names:
            self.assertIn(f"| `{name}` |", readme)


if __name__ == "__main__":
    unittest.main()
