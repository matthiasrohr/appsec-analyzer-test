"""combine-verifications.py: which run's result a finding shows, and which runs count."""
import importlib.util
import json
import os
import tempfile
import time
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "combine_verifications", Path(__file__).resolve().parent.parent / "combine-verifications.py")
combine = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(combine)

SLUG = "juice-shop-standard"
ZONE = os.environ.get("TZ")


def setUpModule():
    os.environ["TZ"] = "CET-1CEST,M3.5.0,M10.5.0/3"     # as in the workflows
    time.tzset()


def tearDownModule():
    os.environ.pop("TZ") if ZONE is None else os.environ.update(TZ=ZONE)
    time.tzset()


def doc(*rows, digest="d"):
    return {"meta": {"source_assessment_sha256": digest},
            "results": [{"finding_ref": {"id": i}, "verdict": v, "checked": v in ("confirmed", "blocked-by-control")}
                        for i, v in rows]}


def source(started, branch="main", image="img", digest="d", name=".", selection=None):
    return {"name": name, "href": f"{name}/x.html", "doc": doc(digest=digest),
            "manifest": {"started": started, "selection": selection, "app": {"image": image},
                         "verifier": {"branch": branch, "commit": "abcdef0123"}}}


class Choose(unittest.TestCase):
    def chosen(self, *docs):
        return combine.choose(list(docs), lambda row: row["checked"])

    def test_an_undecided_or_skipped_result_never_replaces_a_definite_one(self):
        first = doc(("T-1", "confirmed"), ("T-2", "blocked-by-control"), ("T-3", "inconclusive"))
        later = doc(("T-1", "inconclusive"), ("T-2", "not-attempted"), ("T-3", "not-attempted"))
        self.assertEqual(self.chosen(first, later), {"T-1": 0, "T-2": 0, "T-3": 0})

    def test_otherwise_the_newest_result_counts(self):
        first = doc(("T-1", "confirmed"), ("T-2", "not-attempted"), ("T-3", "inconclusive"), ("T-4", "not-attempted"))
        later = doc(("T-1", "blocked-by-control"), ("T-2", "confirmed"), ("T-3", "inconclusive"),
                    ("T-4", "not-attempted"), ("T-5", "inconclusive"))
        self.assertEqual(self.chosen(first, later), dict.fromkeys(("T-1", "T-2", "T-3", "T-4", "T-5"), 1))

    def test_a_confirmation_without_a_checked_proof_is_not_definite(self):
        unchecked = doc(("T-1", "confirmed"))
        unchecked["results"][0]["checked"] = False
        self.assertEqual(self.chosen(doc(("T-1", "blocked-by-control")), unchecked), {"T-1": 0})

    def test_the_variants_of_a_finding_come_from_one_run(self):
        first = doc(("T-1", "inconclusive"), ("T-1", "confirmed"))
        self.assertEqual(self.chosen(first, doc(("T-1", "inconclusive"))), {"T-1": 0})


class Sources(unittest.TestCase):
    def test_other_branches_images_and_assessments_are_left_out_with_the_reason(self):
        good = source("2026-12-22T11:00:00+00:00")
        others = [source("2026-12-22T09:00:00+00:00", image="old"), source("2026-12-22T10:00:00+00:00", digest="x"),
                  source("2026-12-22T13:00:00+00:00", branch="claude/x", image="new")]
        kept, left = combine.usable([others[0], others[1], good, others[2]], "d")
        self.assertEqual(kept, [good])
        self.assertEqual([reason for _, reason in left],
                         ["another app image", "another state of the assessment", "verifier branch claude/x"])

    def test_runs_of_verifier_dev_and_main_count_together(self):
        runs = [source("2026-12-22T11:00:00+00:00", branch="main"), source("2026-12-22T12:00:00+00:00", branch="dev")]
        self.assertEqual(combine.usable(runs, "d"), (runs, []))

    def test_a_new_full_verification_replaces_the_published_one_and_a_selection_does_not(self):
        with tempfile.TemporaryDirectory() as tmp:
            results, run = Path(tmp) / "results", Path(tmp) / "verification"
            for directory, started, report in ((results, "2026-12-22T11:00:00+00:00", f"verification-{SLUG}.yaml"),
                                               (results / "verify-1", "2026-12-22T12:00:00+00:00",
                                                f"verification-{SLUG}.yaml"),
                                               (run, "2026-12-22T13:00:00+00:00", "verification.yaml")):
                directory.mkdir()
                (directory / report).write_text("x")
                (directory / f"run-verification-{SLUG}.json").write_text(json.dumps({"started": started}))

            def names(*args):
                return [s["name"] for s in combine.load_sources(results, SLUG, *args)]

            self.assertEqual(names(), [".", "verify-1"])
            self.assertEqual(names(run, "."), ["verify-1", "."])
            self.assertEqual(names(run, "verify-2"), [".", "verify-1", "verify-2"])


class Page(unittest.TestCase):
    PAGE = ('<div class="ver-summary"><div class="ver-filters"></div><div class="ver-grid"><table><tbody>'
            '<tr class="a"><td>F-1 one<small class="ver-context">variant</small></td></tr>\n'
            '<tr><td>F-2 two<small class="ver-context">none</small></td></tr></tbody></table></div></div>'
            '<div id="t-1-verification">\n<p class="ver-head">verified</p>\n<p>proof</p></div>')
    FINDINGS = [("T-1", "t-1-verification", True), ("T-2", "t-2-verification", False)]
    KEPT = [source("2026-12-22T13:00:00+02:00"),
            source("2026-12-22T12:00:00+00:00", name="verify-1", selection="findings T-1,T-3")]

    def test_every_finding_names_its_run_and_a_result_links_to_its_report(self):
        left = [(source("2026-12-22T10:00:00+00:00"), "verifier branch <x>")]
        page = combine.name_runs(self.PAGE, self.FINDINGS, self.KEPT, left, {"T-1": 1, "T-2": 0})
        self.assertIn("variant · Run 2026-12-22 13:00 CET</small>", page)
        self.assertIn("none · Run 2026-12-22 12:00 CET</small>", page)
        self.assertIn('</p>\n<p><strong>Run:</strong> <a href="verify-1/x.html#t-1-verification">', page)
        self.assertIn("<td>2 selected</td><td>1</td>", page)
        self.assertIn("verifier branch &lt;x&gt;", page)

    def test_a_page_of_another_form_is_refused_instead_of_labelled_wrongly(self):
        for page, findings in ((self.PAGE, self.FINDINGS[:1]),
                               (self.PAGE.replace("ver-context", "other"), self.FINDINGS),
                               (self.PAGE.replace("ver-head", "other"), self.FINDINGS),
                               (self.PAGE.replace("ver-filters", "other"), self.FINDINGS)):
            with self.subTest(page[:80]), self.assertRaises(ValueError):
                combine.name_runs(page, findings, self.KEPT, [], {"T-1": 1, "T-2": 0})


if __name__ == "__main__":
    unittest.main()
