"""compare-runs.py: the newest published runs of two analyzer branches side by side.

  python3.12 -m unittest discover -s tests
"""

import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("compare_runs", ROOT / "compare-runs.py")
compare = importlib.util.module_from_spec(spec)
spec.loader.exec_module(compare)

SLUG = "juice-shop-quick"


def result(rule, uri, line, level="error"):
    return {"ruleId": rule, "level": level, "message": {"text": f"{rule} message"},
            "locations": [{"physicalLocation": {"artifactLocation": {"uri": uri},
                                                "region": {"startLine": line}}}]}


class CompareRuns(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.results = Path(tmp.name)
        patch = mock.patch.object(compare.suite, "RESULTS", self.results)
        patch.start()
        self.addCleanup(patch.stop)

    def publish(self, name, branch, target_commit, results, verified=None, profile=None):
        directory = self.results / "juice-shop" / "quick" / name
        directory.mkdir(parents=True)
        (directory / f"appsec-assessment-{SLUG}.yaml").write_text("meta: {}\n")
        (directory / f"run-{SLUG}.json").write_text(json.dumps({
            "target": {"commit": target_commit}, "analyzer": {"branch": branch, "commit": "a" * 40},
            "duration_seconds": 1260, **({"profile": profile} if profile else {}),
            "summary": ["Findings: 3 · High 3", "Cost: ≈ USD 8.40 at API prices · 90 model calls"]}))
        rules = [{"id": "TC-A", "shortDescription": {"text": "Rule A"}}]
        (directory / f"appsec-assessment-{SLUG}.sarif.json").write_text(json.dumps(
            {"runs": [{"tool": {"driver": {"rules": rules}}, "results": results}]}))
        if verified:
            (directory / f"run-verification-{SLUG}.json").write_text(json.dumps({
                "summary": ["Verdicts: 1 verified · 2 not tested"], "verified": verified}))

    def main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(sys, "argv", ["compare-runs.py", *args]), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = compare.main()
            except SystemExit as exit:
                code = exit.code
        return code, out.getvalue(), err.getvalue()

    def test_findings_only_in_one_run_and_shared_ones_counted_by_rule_file_and_line(self):
        self.publish("20261213-100000_dev_aaaaaaaa", "dev", "c" * 40,
                     [result("TC-A", "a.ts", 1), result("TC-A", "a.ts", 1), result("TC-B", "b.ts", 2)])
        self.publish("20261213-110000_feature+x_aaaaaaaa", "feature/x", "c" * 40,
                     [result("TC-A", "a.ts", 1), result("TC-C", "c.ts", 3, "warning")],
                     verified=[{"id": "T-001", "severity": "High", "title": "Rule A finding"}])
        code, out, _ = self.main("juice-shop", "feature/x", "--depth", "quick")
        self.assertEqual(code, 0)
        self.assertIn("1 in both · 2 only in dev · 1 only in feature/x", out)
        only_feature = out.split("Only in feature/x:", 1)[1].split("Only in dev:", 1)[0]
        self.assertIn("warning  TC-C  TC-C message — c.ts:3", only_feature)
        only_dev = out.split("Only in dev:", 1)[1]
        self.assertIn("error    TC-A  Rule A — a.ts:1", only_dev)
        self.assertIn("TC-B  TC-B message — b.ts:2", only_dev)
        self.assertIn("Verified in feature/x:", out)
        self.assertIn("1 verified · 2 not tested", out)
        self.assertIn("21m 00s", out)
        self.assertNotIn("different or unknown target commits", out)

    def test_different_target_commits_are_named(self):
        self.publish("20261213-100000_dev_aaaaaaaa", "dev", "c" * 40, [])
        self.publish("20261213-110000_feature+x_aaaaaaaa", "feature/x", "d" * 40, [])
        _, out, _ = self.main("juice-shop", "feature/x", "--depth", "quick")
        self.assertIn("different or unknown target commits", out)

    def test_the_newest_run_of_each_branch_counts(self):
        self.publish("20261213-090000_dev_aaaaaaaa", "dev", "c" * 40, [result("TC-OLD", "o.ts", 1)])
        self.publish("20261213-100000_dev_aaaaaaaa", "dev", "c" * 40, [])
        self.publish("20261213-110000_feature+x_aaaaaaaa", "feature/x", "c" * 40, [])
        _, out, _ = self.main("juice-shop", "feature/x", "--depth", "quick")
        self.assertIn("20261213-100000_dev_aaaaaaaa", out)
        self.assertNotIn("TC-OLD", out)

    def test_a_missing_run_names_the_command_that_makes_it(self):
        self.publish("20261213-100000_dev_aaaaaaaa", "dev", "c" * 40, [])
        code, _, err = self.main("juice-shop", "feature/x", "--depth", "quick")
        self.assertEqual(code, 1)
        self.assertIn("make juice-shop-assess ANALYZER=feature/x DEPTH=quick ARGS=--commit", err)

    def test_the_same_branch_with_another_profile(self):
        self.publish("20261213-100000_dev_aaaaaaaa", "dev", "c" * 40, [result("TC-A", "a.ts", 1)])
        self.publish("20261213-110000_dev_aaaaaaaa_codex", "dev", "c" * 40, [result("TC-B", "b.ts", 2)],
                     profile="codex")
        code, out, _ = self.main("juice-shop", "dev", "--profile", "codex", "--depth", "quick")
        self.assertEqual(code, 0)
        self.assertIn("20261213-110000_dev_aaaaaaaa_codex", out)
        self.assertIn("0 in both · 1 only in dev · claude · 1 only in dev · codex", out)

    def test_a_missing_run_of_a_profile_names_the_command_that_makes_it(self):
        self.publish("20261213-100000_dev_aaaaaaaa", "dev", "c" * 40, [])
        code, _, err = self.main("juice-shop", "dev", "--profile", "codex", "--depth", "quick")
        self.assertEqual(code, 1)
        self.assertIn("make juice-shop-assess ANALYZER=dev DEPTH=quick PROFILE=codex ARGS=--commit", err)

    def test_bad_arguments_are_refused(self):
        for args in (("juice-shop", "x;id"), ("juice-shop", "dev"), ("no-such-target", "feature/x"),
                     ("juice-shop", "feature/x", "--base", "../dev"),
                     ("juice-shop", "dev", "--profile", "claude"), ("juice-shop", "dev", "--profile", "../x")):
            with self.subTest(args=args):
                self.assertEqual(self.main(*args)[0], 2)


if __name__ == "__main__":
    unittest.main()
