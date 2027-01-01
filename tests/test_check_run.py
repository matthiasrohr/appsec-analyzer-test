"""check-run.py: what counts as a signal, when it is new, and what a stopped run leaves."""
import contextlib
import importlib.util
import io
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("check_run", ROOT / "check-run.py")
check = importlib.util.module_from_spec(SPEC)
sys.modules["check_run"] = check
SPEC.loader.exec_module(check)

try:
    import yaml  # noqa: F401
    YAML = True
except ImportError:
    YAML = False    # the workflow 7 Tests installs it

TITLE_STOP = """\
✗ Assessment stopped: validate_intermediate.py failed with exit 1: INVALID: threats[3].title: 'DOM XSS' is too short
  Check        _run_script (appsec_analyzer/scripts/orchestrator/orchestration_controller.py:386)
  Debug file   the error that stopped the run; private
"""
WRAPPED_STOP = """\
\x1b[1;31m✗ Assessment stopped: Model input still contained a known or detected secret value, or could not be checked for
  secrets; the request was withheld\x1b[0m
  Check        check_request (appsec_analyzer/scripts/runtime/model_secrets.py:542)
"""
TRACEBACK_STOP = """\
✗ Assessment stopped: build_threat_model_yaml.py failed with exit 1: Traceback (most recent call last):   File
  "/usr/local/lib/python3.12/site-packages/appsec_analyzer/scripts/model/build.py", line 3647, in
  _read_pyproject_toml     for d in deps[:5]:              ~~~~^^^^ KeyError: slice(None, 5, None)
  Check        _run_script (appsec_analyzer/scripts/orchestrator/orchestration_controller.py:386)
"""


def finding(number, verdict="inconclusive", rationale="the agent's view", confidence="low", status="dynamic", **more):
    return {"finding_ref": {"id": number, "match_key": f"src/{number}.x|CWE-89", "title": f"Finding {number}"},
            "verdict": verdict, "rationale": rationale, "confidence": confidence, "observations": [],
            "eligibility": {"status": status}, **more}


class Texts(unittest.TestCase):
    def test_the_same_cause_in_two_apps_is_one_signal(self):
        for one, other in (
                ("request has no matching route in this finding; allowed: POST /rest/a, GET /b",
                 "request has no matching route in this finding; allowed: no route in this finding"),
                ("path '/products/1%27/reviews' is ambiguous", "path '/x//y' is ambiguous"),
                ("a write must carry vrfee65b0a8 in its path", "a write must carry vrf7544f0e3 in its path"),
                ("threats[3].title: 'DOM XSS' is too short", "threats[11].title: 'IDOR' is too short"),
                ("evidence review job evidence:component-33e5f36ce72c8a16:follow-up was replaced",
                 "evidence review job evidence:component-aa12:follow-up was replaced")):
            with self.subTest(one):
                self.assertEqual(check.general(one), check.general(other))

    def test_different_causes_stay_apart(self):
        self.assertNotEqual(check.general("a write must name its marker"), check.general("a read must name its marker"))

    def test_an_apostrophe_is_no_quote(self):
        self.assertEqual(check.general("the finding's record is the owner's own"),
                         "the finding's record is the owner's own")

    def test_a_stop_gives_its_reason_without_the_rows_below(self):
        self.assertEqual(check.stop_reason(TITLE_STOP.splitlines()),
                         "Assessment stopped: validate_intermediate.py failed with exit 1: INVALID: "
                         "threats[3].title: 'DOM XSS' is too short")
        lines = [check.suite.ANSI.sub("", line) for line in WRAPPED_STOP.splitlines()]
        self.assertTrue(check.stop_reason(lines).endswith("could not be checked for secrets; the request was withheld"))

    def test_a_traceback_gives_the_error(self):
        self.assertEqual(check.stop_reason(TRACEBACK_STOP.splitlines()),
                         "Assessment stopped: build_threat_model_yaml.py failed with exit 1: "
                         "KeyError: slice(None, 5, None)")

    def test_the_text_of_a_run_is_no_markup(self):
        text = check.md("a|b [x](https://e.example) <img src=x> @user `c`\n## d")
        for mark in "|[<@`\n":
            self.assertNotIn(mark, text)

    def test_an_annotation_stays_one_command(self):
        line = check.annotation(check.Signal("k", "50%\n::error::x"))
        self.assertEqual(line, "::warning title=Check for errors::50%25%0A::error::x")


class Comparison(unittest.TestCase):
    def run_of(self, app, name, verified=True, **signals):
        run = check.Run(app, "standard", name, Path("a"), Path("v") if verified else None)
        for key, (count, of) in signals.items():
            run.signals[key] = check.Signal(key, key, count, of)
        return run

    def status(self, run, earlier):
        check.compare(run, earlier)
        return {key: signal.status for key, signal in run.signals.items()}

    def test_new_is_what_no_app_had(self):
        other = self.run_of("b", "1", known=(5, 20))
        run = self.run_of("a", "2", known=(4, 20), fresh=(2, 20), once=(1, 20), stop=(1, 0))
        self.assertEqual(self.status(run, [other]),
                         {"known": check.KNOWN, "fresh": check.NEW, "once": check.KNOWN, "stop": check.NEW})
        self.assertEqual(run.signals["known"].apps, ["b"])

    def test_more_needs_more_findings_and_a_higher_share(self):
        before = self.run_of("a", "1", grown=(1, 20), same=(5, 20), few=(1, 20), bigger_run=(5, 20))
        run = self.run_of("a", "2", grown=(6, 20), same=(6, 20), few=(3, 20), bigger_run=(10, 40))
        self.assertEqual(self.status(run, [before]), {"grown": check.MORE, "same": check.KNOWN, "few": check.KNOWN,
                                                      "bigger_run": check.KNOWN})
        self.assertEqual(run.signals["grown"].before, 1)

    def test_a_confirmation_is_lost_only_after_two_runs_had_it(self):
        first, second = self.run_of("a", "1"), self.run_of("a", "2")
        first.confirmed = {"x": "T-001 X", "y": "T-002 Y"}
        second.confirmed = {"x": "T-009 X"}
        run = self.run_of("a", "3")
        run.reported = {"x"}
        check.compare(run, [first, second])
        self.assertEqual([(s.key, s.examples) for s in run.signals.values()],
                         [("lost confirmation: reported, but not confirmed", ["T-009 X (2)"])])
        for change in ({"partial": True}, {"verification": None}, {"confirmed": {"x": "T-003 X"}}):
            with self.subTest(change):
                run = self.run_of("a", "3")
                for name, value in change.items():
                    setattr(run, name, value)
                check.compare(run, [first, second])
                self.assertFalse(run.signals)

    def test_far_fewer_findings_are_a_signal(self):
        before, run = self.run_of("a", "1"), self.run_of("a", "2")
        before.findings, run.findings = 100, 30
        self.assertEqual(self.status(run, [before]), {"fewer findings": check.MORE})


@unittest.skipUnless(YAML, "PyYAML is missing")
class Runs(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.results, self.work = self.root / "results", self.root / "runs"
        self.results.mkdir()
        self.work.mkdir()

    def assessment(self, directory, slug, threats=(), issues=(), stop=None):
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "console.log").write_text(stop or "")
        if stop is None:
            (directory / f"run-{slug}.json").write_text("{}")
            (directory / f"appsec-assessment-{slug}.yaml").write_text(json.dumps({"threats": list(threats)}))
        (directory / f"run-issues-{slug}.json").write_text(json.dumps({"issues": list(issues)}))

    def verification(self, directory, slug, results, analysis="", started="s", selection=None):
        directory.mkdir(parents=True, exist_ok=True)
        (directory / f"verification-{slug}.yaml").write_text(json.dumps({"results": results}))
        (directory / f"verification-{slug}.analysis.txt").write_text(analysis)
        (directory / f"run-verification-{slug}.json").write_text(
            json.dumps({"started": started, "selection": selection}))

    def main(self, *args, env=None):
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["check-run.py", *map(str, args)]), \
                mock.patch.dict(os.environ, env or {}), contextlib.redirect_stdout(out):
            self.assertEqual(check.main(), 0)
        return out.getvalue()

    def check_work(self, *args):
        summary, output = self.root / "summary", self.root / "output"
        for path in (summary, output):
            path.write_text("")
        text = self.main("--runs", self.work, "--results", self.results, "--output", self.root / "check", "--github",
                         *args, env={"GITHUB_STEP_SUMMARY": str(summary), "GITHUB_OUTPUT": str(output)})
        self.assertIn("## Check for errors", summary.read_text())
        return text, output.read_text(), json.loads((self.root / "check" / "check.json").read_text())["runs"]

    def test_a_stopped_assessment_is_new_and_searched(self):
        for stop, reason in ((TITLE_STOP, "is too short"), (TRACEBACK_STOP, "KeyError"), ("", "without a stop message")):
            with self.subTest(reason):
                self.assessment(self.work / "app" / "standard" / "20270101-000000" / "assessment", "app-standard",
                                stop=stop)
                text, output, runs = self.check_work()
                self.assertEqual(output, "search=true\n")
                self.assertIn(reason, runs[0]["signals"][0]["text"])
                self.assertIn("::warning title=Check for errors::Assessment stopped", text)

    def test_a_paused_run_did_not_stop(self):
        self.assessment(self.work / "app" / "quick" / "20270101-000000" / "assessment", "app-quick",
                        stop="⏸ Assessment paused as requested after phase 4/8 Controls\n")
        _, output, runs = self.check_work()
        self.assertEqual((output, runs[0]["signals"]), ("search=false\n", []))

    def test_no_run_reports_what_the_suite_said(self):
        log = self.root / "scan.log"
        log.write_text("  ✗ 1/4  Source     no assessment of analyzer dev in results/\n")
        text, output, runs = self.check_work("--log", log)
        self.assertIn("no assessment of analyzer dev", text)
        self.assertEqual(output, "search=false\n")      # nothing of the tools to search

    def test_a_failed_step_after_a_complete_assessment_is_reported(self):
        self.assessment(self.work / "app" / "standard" / "20270101-000000" / "assessment", "app-standard")
        log = self.root / "scan.log"
        log.write_text("  ✓ 2/8  Assessment     exit 0\n  ✗ 6/8  App            did not answer\n")
        self.assertIn("did not answer", self.check_work("--log", log)[0])
        log.write_text("  ✓ 2/8  Assessment     exit 0\n")
        self.assertNotIn("suite", self.check_work("--log", log)[0])

    def test_what_a_verification_shows(self):
        slug, work = "app-standard", self.work / "app" / "standard" / "20270101-000000"
        self.assessment(work / "assessment", slug, issues=[{"severity": "error", "title": "job x1 was replaced"}], threats=[
            {"id": "T-001", "verification_context": {"variants": []}},
            {"id": "T-002", "route_ids": ["r"], "verification_context": {"variants": []}},
            {"id": "T-003", "verification_context": {"variants": [{}]}}, {"id": "T-004"}])
        self.verification(work / "verification", slug, [
            finding("T-001", "confirmed"),
            finding("T-002", rationale="every call returned 'no such tool'"),
            finding("T-003", confidence=None, rationale="step budget exhausted without a verdict"),
            finding("T-004", "not-attempted", "not tested: no proof browser", None),
            finding("T-005", "not-attempted", "not tested: the review contradicts this finding: words of a model", None),
            finding("T-006", "not-attempted", "I did not test it", "low"),
            finding("T-007", "not-attempted", "no proof method", None, "unsupported")],
            "Refused steps by finding (action · kind · count)\n"
            "  T-001  http_request · refused by a rule · 1\n    1× corrected and then confirmed\n"
            "  T-002  http_request · refused by a rule · 3\n    2× no route; allowed: GET /a\n    1× no route; allowed: GET /b\n"
            "Selected  7 findings\n")
        signals = {s["key"]: s for s in self.check_work()[2][0]["signals"]}
        self.assertEqual(set(signals), {
            "analyzer issue: job N was replaced", "finding without route and test request",
            "model takes its tools for unavailable", "test ended: step budget exhausted without a verdict",
            "not tested: no proof browser", "not tested: the review contradicts this finding",
            "not tested: reason of the test agent", "refused step: no route"})
        route = signals["finding without route and test request"]
        self.assertEqual((route["count"], route["of"], route["examples"]), (1, 3, ["T-001"]))
        self.assertEqual(signals["refused step: no route"]["count"], 1)     # findings, not steps

    def test_the_published_copy_of_the_run_is_not_an_earlier_run(self):
        slug, rows = "app-standard", [finding(f"T-00{n}", confidence=None, rationale="stopped: x") for n in range(1, 4)]
        old, new = (self.results / "app" / "standard" / f"{day}-000000_dev_abc" for day in ("20261231", "20270101"))
        self.assessment(old, slug)
        # A full verification alone replaces the files beside the assessment it tested.
        self.verification(old, slug, rows, started="now")
        self.verification(self.work / "app" / "standard" / "20270101-000000" / "verification", slug, rows, started="now")
        self.assessment(new, slug)
        _, output, runs = self.check_work()
        self.assertEqual((output, runs[0]["previous"]), ("search=true\n", None))

    def test_the_files_for_a_search_leave_out_the_evidence(self):
        work = self.work / "app" / "standard" / "20270101-000000"
        self.assessment(work / "assessment", "app-standard", stop=TITLE_STOP)
        jobs = work / "assessment" / ".assessment-work" / "diagnostics" / "attempt-1"
        jobs.mkdir(parents=True)
        (jobs / "failed-jobs.json").write_text("{}")
        self.verification(work / "verification", "app-standard", [])
        (work / "verification" / "evidence").mkdir()
        (work / "verification" / "evidence" / "T-001.har").write_text("{}")
        self.check_work()
        kept = {p.name for p in (self.root / "check" / "run").rglob("*") if p.is_file()}
        self.assertIn("failed-jobs.json", kept)
        self.assertNotIn("T-001.har", kept)

    def test_many_quiet_runs_share_one_line(self):
        for app in "abcde":
            self.assessment(self.work / app / "quick" / "20270101-000000" / "assessment", f"{app}-quick",
                            stop=TITLE_STOP if app == "a" else None)
        text, *_ = self.check_work()
        self.assertEqual(len(re.findall(r"^## Check for errors: ", text, re.M)), 1)
        self.assertIn("Nothing new in: b quick, c quick, d quick, e quick.", text)


if __name__ == "__main__":
    unittest.main()
