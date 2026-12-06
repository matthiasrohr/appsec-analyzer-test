"""run-suite.py: the token file, the credential check before a verifier run, intrusive mode,
colours in the analyzer's console log.

  python3.12 -m unittest discover -s tests
"""

import contextlib
import importlib.util
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("run_suite", ROOT / "run-suite.py")
suite = importlib.util.module_from_spec(spec)
sys.modules["run_suite"] = suite  # dataclasses look up their module
spec.loader.exec_module(suite)

TOKEN = "synthetic-token-not-valid"
VAR = "CLAUDE_CODE_OAUTH_TOKEN"


class TokenFile(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "oauth-token"
        for patch in (mock.patch.object(suite, "TOKEN_FILE", self.file), mock.patch.dict(os.environ)):
            patch.start()
            self.addCleanup(patch.stop)
        for name in suite.CREDENTIALS:
            os.environ.pop(name, None)

    def write(self, text, mode=0o600):
        self.file.write_text(text)
        self.file.chmod(mode)

    def main(self, *args):
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["run-suite.py", *args]), \
                mock.patch.object(suite, "Verifier") as verifier, contextlib.redirect_stdout(out):
            code = suite.main()
        return code, verifier, out.getvalue()

    def test_the_file_sets_the_token(self):
        self.write(TOKEN + "\n")
        self.assertEqual(suite.load_token_file(), "")
        self.assertEqual(os.environ[VAR], TOKEN)

    def test_a_set_variable_wins_over_the_file(self):
        self.write("from-file", 0o644)  # not even read
        for name in suite.CREDENTIALS:
            with self.subTest(name), mock.patch.dict(os.environ, {name: "synthetic-value"}):
                self.assertEqual(suite.load_token_file(), "")
                self.assertEqual(os.environ.get(VAR, "synthetic-value"), "synthetic-value")

    def test_no_variable_and_no_file_sets_nothing(self):
        self.assertEqual(suite.load_token_file(), "")
        self.assertNotIn(VAR, os.environ)

    def test_a_file_others_can_read_or_write_is_refused(self):
        for mode in (0o640, 0o604, 0o620):
            with self.subTest(oct(mode)):
                self.write(TOKEN, mode)
                self.assertIn("chmod 600", suite.load_token_file())
                self.assertNotIn(VAR, os.environ)

    def test_an_empty_file_is_refused(self):
        self.write("\n")
        self.assertIn("is empty", suite.load_token_file())
        self.assertNotIn(VAR, os.environ)

    def test_verifier_without_credentials_stops_before_anything_starts(self):
        code, verifier, out = self.main("--verify-only", "juice-shop")
        self.assertEqual(code, 2)
        verifier.assert_not_called()
        self.assertIn(str(self.file), out)

    def test_verifier_with_a_readable_file_stops_without_showing_the_token(self):
        self.write(TOKEN, 0o644)
        code, verifier, out = self.main("--verify-only", "--dry-run", "juice-shop")
        self.assertEqual(code, 2)
        verifier.assert_not_called()
        self.assertIn("chmod 600", out)
        self.assertNotIn(TOKEN, out)
        self.assertNotIn(VAR, os.environ)


class Intrusive(unittest.TestCase):
    def verifier(self, verifier_cfg, app):
        verifier = suite.Verifier.__new__(suite.Verifier)  # no image build
        verifier.suite = {"verifier": verifier_cfg, "targets": {"t": {"app": app}}}
        verifier.cfg = verifier_cfg
        return verifier

    def test_the_verifier_setting_applies_to_an_app(self):
        self.assertTrue(self.verifier({"intrusive": True}, {}).intrusive("t"))

    def test_an_app_overrides_the_verifier_setting(self):
        self.assertFalse(self.verifier({"intrusive": True}, {"intrusive": False}).intrusive("t"))
        self.assertTrue(self.verifier({"intrusive": False}, {"intrusive": True}).intrusive("t"))

    def test_off_without_a_setting_or_with_anything_but_true(self):
        self.assertFalse(self.verifier({}, {}).intrusive("t"))
        for value in ("true", "yes", 1):
            with self.subTest(value=value):
                self.assertFalse(self.verifier({"intrusive": value}, {}).intrusive("t"))
                self.assertFalse(self.verifier({"intrusive": True}, {"intrusive": value}).intrusive("t"))

    def test_on_for_every_app_in_suite_toml(self):
        config = suite.load_suite()
        verifier = suite.Verifier.__new__(suite.Verifier)
        verifier.suite, verifier.cfg = config, config["verifier"]
        apps = [name for name, target in config["targets"].items() if "app" in target]
        self.assertTrue(apps)
        for name in apps:
            with self.subTest(name):
                self.assertTrue(verifier.intrusive(name))


class ConsoleColours(unittest.TestCase):
    def test_the_local_analyzer_gets_force_color_and_no_no_color(self):
        with mock.patch.dict(os.environ, {"NO_COLOR": "1"}), \
                mock.patch.object(suite, "isolate_work_dir"), \
                mock.patch.object(suite, "prepare_clone", return_value=Path("/clone")), \
                mock.patch.object(suite, "git", return_value="0" * 40), \
                mock.patch.object(suite.Suite, "analyzer", return_value=mock.Mock(stdout="appsec-analyzer x")):
            runner = suite.Suite(suite.load_suite(), "dev", container=False)
        self.assertNotIn("NO_COLOR", runner.env)
        self.assertEqual(runner.env["FORCE_COLOR"], "1")

    def test_containers_get_only_force_color(self):
        runner = suite.Suite.__new__(suite.Suite)  # no clone, no image build
        runner.cfg, runner.image, runner.user = {"python": "python3"}, "img", "1000:0"
        with mock.patch.dict(os.environ, {"NO_COLOR": "1"}):
            command = runner.command(["assess"])
        self.assertIn("FORCE_COLOR=1", command)
        self.assertFalse(any("NO_COLOR" in part for part in command))


if __name__ == "__main__":
    unittest.main()
