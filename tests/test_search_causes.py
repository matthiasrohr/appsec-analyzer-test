"""search-causes.py: what Claude may do and gets, and what is made of its answer. No model is called."""
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("search_causes", ROOT / "search-causes.py")
causes = importlib.util.module_from_spec(SPEC)
sys.modules["search_causes"] = causes
SPEC.loader.exec_module(causes)
WORKFLOWS = ROOT / ".github" / "workflows"


def proposal(**change):
    return {"title": "T", "signals": [], "certainty": "shown", "repository": "verifier", "cause": "c", "fix": "f",
            "evidence": [{"file": "verifier/a.py", "line": 2, "shows": "s"}], "apps": ["dvwa", "vampi"], "risks": "r",
            "test": "t", **change}


class Call(unittest.TestCase):
    def ask(self, **done):
        seen = {}

        def run(command, **options):
            seen.update(options, command=command)
            if "error" in done:
                raise done["error"]
            return SimpleNamespace(returncode=done.get("code", 0), stdout=done.get("out", ""), stderr="")
        with mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": "key", "GITHUB_TOKEN": "t", "PUSHWARD_TOKEN": "t"}):
            return causes.ask("claude", "sonnet", 3, Path("ws"), [{"key": "k"}], run=run), seen

    def test_claude_only_reads_and_has_a_cost_limit(self):
        _, seen = self.ask()
        command = seen["command"]
        for option, value in (("--tools", "Read,Grep,Glob"), ("--allowedTools", "Read,Grep,Glob"),
                              ("--max-budget-usd", "3.00"), ("--permission-mode", "dontAsk"),
                              ("--setting-sources", "")):
            self.assertEqual(command[command.index(option) + 1], value)
        for option in ("--restricted", "--safe-mode", "--strict-mcp-config", "--no-session-persistence"):
            self.assertIn(option, command)
        self.assertEqual(seen["env"].get("ANTHROPIC_API_KEY"), "key")
        self.assertFalse({"GITHUB_TOKEN", "PUSHWARD_TOKEN"} & set(seen["env"]))

    def test_an_answer_with_its_cost(self):
        answer = {"summary": "s", "proposals": []}
        result = {"type": "result", "total_cost_usd": 1.5, "structured_output": answer}
        for out in (result, [{"type": "system"}, result]):
            self.assertEqual(self.ask(out=json.dumps(out))[0], (answer, 1.5, ""))

    def test_no_answer_says_why(self):
        spent = json.dumps({"type": "result", "subtype": "error_max_budget_usd", "is_error": True, "total_cost_usd": 3.01})
        for done, why in (({"out": spent, "code": 1}, "Limit von 3.00 USD"), ({"out": "oops", "code": 2}, "Status 2"),
                          ({"error": subprocess.TimeoutExpired("claude", 1)}, "keine Antwort"),
                          ({"error": OSError()}, "nicht gestartet")):
            with self.subTest(why):
                (answer, _, problem), _ = self.ask(**done)
                self.assertIsNone(answer)
                self.assertIn(why, problem)
                self.assertIn("Kein Ergebnis", causes.report(None, [], None, problem, 3))


class Answer(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.workspace = Path(tmp.name) / "ws"
        (self.workspace / "verifier").mkdir(parents=True)
        (self.workspace / "verifier" / "a.py").write_text("1\n2\n")
        (Path(tmp.name) / "outside").write_text("1\n")

    def reviewed(self, **change):
        return causes.reviewed({"proposals": [proposal(**change)]}, self.workspace, {"dvwa", "vampi"})[0]

    def test_citations_must_exist(self):
        for file, line in (("verifier/a.py", 3), ("verifier/b.py", 1), ("../outside", 1), ("verifier", 1)):
            with self.subTest(file=file, line=line):
                found = self.reviewed(evidence=[{"file": file, "line": line, "shows": "s"}])
                self.assertEqual((found["evidence"], found["dropped_evidence"], found["certainty"]), ([], 1, "open"))
        self.assertEqual(self.reviewed()["certainty"], "shown")

    def test_a_cause_of_one_app_is_marked(self):
        for apps, marked in ((["dvwa", "vampi"], False), (["dvwa"], True), (["dvwa", "invented"], True)):
            with self.subTest(apps):
                text = causes.report({"summary": "s"}, [self.reviewed(apps=apps)], 1.0, "", 3)
                self.assertEqual("Nur in höchstens einer App" in text, marked)


class Signals(unittest.TestCase):
    def test_new_ones_first_and_known_ones_only_when_shared(self):
        rows = [{"key": "a", "status": "known", "apps": ["x"]}, {"key": "b", "status": "known", "apps": []},
                {"key": "c", "status": "new", "apps": []}]
        self.assertEqual([s["key"] for s in causes.chosen({"runs": [{"app": "y", "signals": rows}]})], ["c", "a"])


class Workflows(unittest.TestCase):
    SEARCH = (WORKFLOWS / "search-causes.yml").read_text()
    SCAN = (WORKFLOWS / "scan-suite.yml").read_text()

    def test_the_search_cannot_write_and_is_limited(self):
        self.assertEqual(re.findall(r"^ *(\w+): write", self.SEARCH, re.M), [])
        self.assertEqual(self.SEARCH.count("actions/checkout@"), self.SEARCH.count("persist-credentials: false"))
        self.assertIn('MAX_USD: "3"', self.SEARCH)

    def test_it_offers_the_apps_of_the_scan(self):
        def options(text):
            return re.search(r"      app:\n(?:        .*\n)*?        options:\n((?:          - .*\n)+)", text).group(1)
        self.assertEqual(options(self.SEARCH), options(self.SCAN))

    def test_a_scan_searches_only_for_something_new(self):
        job = self.SCAN.split("\n  causes:\n", 1)[1]
        self.assertIn("inputs.causes && needs.scan.outputs.search == 'true'", job)
        step = self.SCAN.split("- name: Check for errors", 1)[1].split("\n\n", 1)[0]
        self.assertIn("continue-on-error: true", step)
        self.assertIn("!inputs.dry_run", step)


if __name__ == "__main__":
    unittest.main()
