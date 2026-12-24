"""score-suite.py: what counts as a real score, the expectations of score.toml, the
comparison of vulnerable against reference apps, pinning commits, publishing a run, and that
score.toml, the Makefile and the workflow cover every target of suite.toml.

  python3.12 -m unittest discover -s tests
"""

import contextlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("score_suite", ROOT / "score-suite.py")
score = importlib.util.module_from_spec(spec)
sys.modules["score_suite"] = score
spec.loader.exec_module(score)


def area(id, value, applicable=True):
    rating = "Not assessed" if value is None else "Bad"
    return {"id": id, "score": value, "rating": rating if applicable else "Not applicable",
            "applicable": applicable, "reason": "r"}


def result(verdict="assessed", overall="Bad", **values):
    areas = {a: 50 for a in score.AREAS} | values
    subscores = [v if isinstance(v, dict) else area(a, v) for a, v in areas.items()]
    return {"verdict": verdict, "overall": {"rating": overall}, "subscores": subscores,
            "findings": [{"rule": "JS-SQL", "severity": "high", "file": "a.js", "line": 3}],
            "source_errors": []}


def digest(res, name="juice-shop"):
    return score.digest(res, name, {"repo": "https://example.invalid/r.git"}, "a" * 40, "v")


class RealScore(unittest.TestCase):
    def test_a_number_for_overall_and_every_area_passes(self):
        self.assertEqual(score.check(digest(result()), {}), [])

    def test_the_overall_number_is_the_lowest_area_as_the_cli_prints_it(self):
        self.assertEqual(digest(result(data=12))["overall"]["score"], 12)
        self.assertIsNone(digest(result(overall="Not assessed"))["overall"]["score"])

    def test_incomplete_processing_with_an_overall_number_passes(self):
        self.assertEqual(score.check(digest(result(verdict="incomplete")), {}), [])

    def test_limited_coverage_with_every_number_passes(self):
        self.assertEqual(score.check(digest(result(verdict="limited")), {}), [])

    def test_a_not_assessed_overall_fails_and_not_assessed_areas_do_not(self):
        problems = score.check(digest(result(overall="Not assessed", deployment=None, ai=None)), {})
        self.assertEqual(problems, ["overall Not assessed"])
        self.assertEqual(score.check(digest(result(deployment=None)), {}), [])

    def test_not_applicable_only_where_score_toml_allows_it(self):
        res = result(ai=area("ai", None, applicable=False))
        self.assertEqual(score.check(digest(res), {}), ["Not applicable: AI"])
        self.assertEqual(score.check(digest(res), {"not_applicable": ["ai"]}), [])

    def test_not_assessed_passes_where_not_applicable_is_allowed(self):
        # Unread or unsupported sources can leave an optional area open instead of absent.
        self.assertEqual(score.check(digest(result(ai=None)), {"not_applicable": ["ai"]}), [])

    def test_a_score_where_not_applicable_was_expected_fails(self):
        problems = score.check(digest(result()), {"not_applicable": ["ai"]})
        self.assertEqual(problems, ["AI expected Not applicable, got 50"])


class Display(unittest.TestCase):
    def test_scores_are_colored_by_their_rating(self):
        with mock.patch.object(score, "COLOR", True):
            self.assertEqual(score.rated("12", "Very bad", 3), "\x1b[31m 12\x1b[0m")
            self.assertEqual(score.rated("65", "OK", 3), "\x1b[33m 65\x1b[0m")
            self.assertEqual(score.rated("90", "Good", 3), "\x1b[32m 90\x1b[0m")
            self.assertEqual(score.rated("–", None, 3), "\x1b[2m  –\x1b[0m")

    def test_status_counts_the_deciding_area_by_severity_and_how_sure_the_score_is(self):
        res = result(data=12)
        res["subscores"][2]["breakdown"] = [
            {"severity": "medium", "title": "Weak hash"},
            {"severity": "high", "title": "SQL built from request data", "review": True},
            {"severity": "high", "title": "SQL built from request data", "review": True}]
        res["overall"].update(partial=True)
        res["exclusions"] = [{"file": "a.js", "reason": "source file limit"},
                             {"file": "a.test.js", "reason": "test or example"}]
        with mock.patch.object(score, "COLOR", False):
            self.assertEqual(score.headline(digest(res)), " 12/100 (Bad)".ljust(27))
            self.assertEqual(score.status(digest(res), 200),
                             "Data   2 high unconfirmed · 1 medium  e.g. SQL built from request data"
                             "  indicative · 1 unread")
            # Only a terminal without room cuts the text; the notes stay.
            self.assertEqual(score.status(digest(res), 60),
                             "Data   2 high unconfirmed · 1 medium…  indicative · 1 unread")

    def test_status_gives_an_example_only_for_a_high_or_critical_finding(self):
        res = result(dependencies=12)
        res["subscores"][3]["breakdown"] = [{"severity": "medium", "title": "Mutable action"}] * 7
        with mock.patch.object(score, "COLOR", False):
            self.assertEqual(score.status(digest(res), 200), "Deps   7 medium")

    def test_the_example_is_the_most_severe_finding_confirmed_before_a_hint(self):
        self.assertEqual(score.weakness_summary([
            {"severity": "high", "title": "Hint", "review": True},
            {"severity": "high", "title": "Confirmed", "review": False},
            {"severity": "critical", "title": "Critical hint", "review": True}]),
            ("1 critical unconfirmed · 1 high · 1 high unconfirmed", "Critical hint"))

    def test_status_without_findings_shows_the_area_reason(self):
        res = result(data=12)
        res["subscores"][2]["reason"] = "Recognized controls found; the evidence is incomplete."
        with mock.patch.object(score, "COLOR", False):
            self.assertEqual(score.status(digest(res), 200),
                             "Data   Recognized controls found; the evidence is incomplete")

    def test_only_the_score_and_rating_carry_the_color(self):
        res = result(data=12)
        res["overall"]["reason"] = "Data & processing: SQL built from request data."
        with mock.patch.object(score, "COLOR", True):
            self.assertTrue(score.headline(digest(res)).startswith("\x1b[31m 12/100 (Bad)"))
            self.assertNotIn("\x1b[31m", score.status(digest(res), 100))


class ChangeColumn(unittest.TestCase):
    def test_only_real_differences_are_shown(self):
        self.assertEqual(score.shown_change("new"), "")
        self.assertEqual(score.shown_change("same"), "")
        self.assertEqual(score.shown_change("48→52, +JS-SQL"), "48→52, +JS-SQL")

    def test_summary_counts_changes_against_the_published_results(self):
        rows = [{"changes": c} for c in ("same", "48→52", "new", "")]
        self.assertEqual(score.change_summary(rows),
                         "1 of 2 targets changed since the published results, 1 not published yet")
        self.assertIn("No published results", score.change_summary([{"changes": "new"}, {"changes": ""}]))


class Expectations(unittest.TestCase):
    def test_ranges_of_overall_and_areas(self):
        d = digest(result(data=20))
        self.assertEqual(score.check(d, {"overall": {"max": 40}, "areas": {"data": {"max": 30}}}), [])
        self.assertEqual(score.check(d, {"overall": {"min": 30}}), ["overall 20 outside {'min': 30}"])
        self.assertEqual(score.check(d, {"areas": {"identity": {"max": 40}}}),
                         ["Ident 50 outside {'max': 40}"])

    def test_rules_that_must_be_found(self):
        d = digest(result())
        self.assertEqual(score.check(d, {"rules": ["JS-SQL"]}), [])
        self.assertEqual(score.check(d, {"rules": ["JS-SQL", "JS-EVAL"]}), ["rules not found: JS-EVAL"])

    def test_the_digest_keeps_no_local_path(self):
        res = result() | {"scope": {"repository": "/home/someone/.work/score/src/juice-shop"}}
        self.assertNotIn("/home/", json.dumps(digest(res)))


class Separation(unittest.TestCase):
    targets = {"v1": {}, "v2": {}, "r1": {"vulnerable": False}, "r2": {"vulnerable": False}}

    def rows(self, **scores):
        return [{"name": n, "d": {"overall": {"score": s}}} for n, s in scores.items()]

    def test_vulnerable_apps_below_reference_apps_pass(self):
        ok, _ = score.separation(self.rows(v1=10, v2=30, r1=60, r2=80), self.targets)
        self.assertTrue(ok)

    def test_vulnerable_apps_at_the_reference_median_fail(self):
        ok, text = score.separation(self.rows(v1=70, v2=80, r1=60, r2=80), self.targets)
        self.assertFalse(ok)
        self.assertIn("2 of 2 vulnerable at or above the reference median", text)

    def test_without_scores_on_both_sides_nothing_is_decided(self):
        ok, _ = score.separation(self.rows(v1=10, v2=None, r1=None, r2=None), self.targets)
        self.assertIsNone(ok)


class ToolSource(unittest.TestCase):
    def test_a_url_stays_and_a_local_path_becomes_absolute(self):
        url = "https://github.com/appsec-foundry/appsec-tools.git"
        self.assertEqual(score.tool_source(url), url)
        self.assertTrue(Path(score.tool_source("relative/tools")).is_absolute())

    def test_score_toml_takes_the_tool_from_github(self):
        self.assertEqual(score.load()[1]["tool"]["checkout"],
                         "https://github.com/appsec-foundry/appsec-tools.git")


class Pin(unittest.TestCase):
    def test_pin_replaces_the_commit_and_adds_a_missing_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp) / "score.toml"
            config.write_text('[tool]\ncheckout = "x"\n\n[targets.a]\ncommit = "' + "0" * 40
                              + '"\nnot_applicable = ["ai"]\n')
            targets = {"a": {"repo": "ra"}, "b": {"repo": "rb"}}
            heads = {"ra": "1" * 40, "rb": "2" * 40}
            with mock.patch.object(score, "CONFIG", config), \
                    mock.patch.object(score, "git", lambda *a, **k: f"{heads[a[1]]}\tHEAD"), \
                    contextlib.redirect_stdout(io.StringIO()):
                score.pin(["a", "b"], targets)
            text = config.read_text()
        self.assertIn('[targets.a]\ncommit = "' + "1" * 40 + '"\nnot_applicable = ["ai"]\n', text)
        self.assertTrue(text.endswith('[targets.b]\ncommit = "' + "2" * 40 + '"\n'))


class Publish(unittest.TestCase):
    def test_the_latest_run_goes_to_results_in_one_commit_and_not_twice(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "--quiet", str(root)], check=True)
            for key, value in (("user.name", "t"), ("user.email", "t@example.invalid")):
                subprocess.run(["git", "-C", str(root), "config", key, value], check=True)
            run = root / ".work" / "score" / "runs" / "20260101-000000"
            run.mkdir(parents=True)
            (run / "summary.json").write_text(json.dumps({"tool": "v1", "passed": 1, "scanned": 2}))
            (run / "juice-shop.digest.json").write_text(json.dumps(digest(result())))
            patches = [mock.patch.object(score, "ROOT", root),
                       mock.patch.object(score, "WORK", root / ".work" / "score"),
                       mock.patch.object(score, "RESULTS", root / "results" / "score")]
            with contextlib.ExitStack() as stack:
                for p in patches:
                    stack.enter_context(p)
                stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
                score.publish(["juice-shop", "dvwa"])
                score.publish(["juice-shop", "dvwa"])
            log = subprocess.run(["git", "-C", str(root), "log", "--format=%s", "--name-only"],
                                 check=True, text=True, stdout=subprocess.PIPE).stdout.split()
        self.assertEqual(" ".join(log),
                         "security-score v1: 1 of 2 targets with a real score "
                         "results/score/juice-shop.json")


class Coverage(unittest.TestCase):
    def setUp(self):
        self.targets, self.config = score.load()

    def test_score_toml_pins_every_target_of_suite_toml(self):
        self.assertEqual(list(self.config["targets"]), list(self.targets))
        for name, entry in self.config["targets"].items():
            with self.subTest(target=name):
                self.assertRegex(entry["commit"], score.SHA)
                self.assertLessEqual(set(entry), {"commit", "not_applicable", "overall", "areas", "rules"})
                self.assertLessEqual(set(entry.get("not_applicable", [])), set(score.AREAS))
                self.assertLessEqual(set(entry.get("areas", {})), set(score.AREAS))

    def test_the_workflow_offers_every_target_of_suite_toml(self):
        text = (ROOT / ".github" / "workflows" / "score-run.yml").read_text()
        block = text.split("      app:\n", 1)[1].split("      tools:", 1)[0]
        options = [line.strip()[2:] for line in block.splitlines() if line.strip().startswith("- ")]
        self.assertEqual(options, ["all", *sorted(self.targets)])

    def test_make_runs_every_target_or_one(self):
        def dry(target):
            return subprocess.run(["make", "-n", target], cwd=ROOT, text=True, check=True,
                                  stdout=subprocess.PIPE).stdout.split()
        # Exit 1 (missed expectations, already in the summary) does not fail make.
        ok = ["||", "[", "$?", "-le", "1", "]"]
        self.assertEqual(dry("score-all"), ["./score-suite.py", "--tools", "main", *ok])
        self.assertEqual(dry("dvwa-score"), ["./score-suite.py", "--tools", "main", "dvwa", *ok])

    def test_make_passes_missed_expectations_and_fails_on_a_crash(self):
        for code, fails in ((0, False), (1, False), (2, True)):
            with self.subTest(code=code):
                done = subprocess.run(["sh", "-c", f"(exit {code}) || [ $? -le 1 ]"])
                self.assertEqual(done.returncode != 0, fails)


if __name__ == "__main__":
    unittest.main()
