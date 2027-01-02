"""Tests for verifier-repository.py and its use in the workflows; no request leaves the machine."""

import importlib.util
import contextlib
import io
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("verifier_repository", ROOT / "verifier-repository.py")
finder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(finder)


def http_error(code):
    return urllib.error.HTTPError("https://api.github.com", code, "x", {}, io.BytesIO())


class Repository(unittest.TestCase):
    def test_a_branch_with_the_directory_is_taken_from_the_analyzer(self):
        with mock.patch.object(finder.urllib.request, "urlopen") as urlopen:
            self.assertEqual(finder.repository("feature/a&b"), finder.REPOSITORY)
        self.assertTrue(urlopen.call_args.args[0].full_url.endswith("/verifier/setup.py?ref=feature%2Fa%26b"))

    def test_a_branch_without_it_is_in_the_former_repository(self):
        with mock.patch.object(finder.urllib.request, "urlopen", side_effect=http_error(404)):
            self.assertEqual(finder.repository("old"), finder.FORMER_REPOSITORY)

    def test_a_failed_request_selects_nothing(self):
        for error in (http_error(403), http_error(500), urllib.error.URLError("no network")):
            out = io.StringIO()
            with self.subTest(str(error)), mock.patch.object(sys, "argv", ["x", "dev"]), \
                    mock.patch.object(finder.urllib.request, "urlopen", side_effect=error), \
                    contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(finder.main(), 1)
                self.assertEqual(out.getvalue(), "")

    def test_both_workflows_ask_before_they_check_out_the_verifier(self):
        for name in ("scan-suite.yml", "search-causes.yml"):
            with self.subTest(name):
                text = (ROOT / ".github" / "workflows" / name).read_text()
                self.assertNotIn("repository: appsec-foundry/appsec-verifier", text)
                self.assertLess(text.index("verifier-repository.py"),
                                text.index("repository: ${{ steps.verifier.outputs.repository }}"))


if __name__ == "__main__":
    unittest.main()
