"""delete-runs.py: only the chosen runs go, and only with --delete.

  python3.12 -m unittest discover -s tests
"""

import contextlib
import importlib.util
import io
import re
import subprocess
import tempfile
import textwrap
import tomllib
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("delete_runs", ROOT / "delete-runs.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)

OLD, REFERENCE, REPORT, NEW = ("20261201-080000_dev_aaaaaaaa", "20261202-080000_dev_bbbbbbbb",
                               "20261203-080000_dev_cccccccc", "20261204-080000_feat+x_dddddddd")


class DeleteRuns(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name, value in (("ROOT", self.root), ("RESULTS", self.root / "results")):
            patch = mock.patch.object(tool, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        (self.root / "suite.toml").write_text(f'[results]\nkeep = ["{REFERENCE}"]\n')
        for name in (OLD, REFERENCE, REPORT, NEW):
            run = self.root / "results" / "juice-shop" / "standard" / name
            run.mkdir(parents=True)
            (run / "run-juice-shop-standard.json").write_text("{}")
            if name != NEW:
                (run / "appsec-assessment-juice-shop-standard.html").write_text("x")
        dvwa = self.root / "results" / "dvwa" / "quick" / OLD
        dvwa.mkdir(parents=True)
        (dvwa / "x.yaml").write_text("x")
        self.git("init", "-q")
        self.git("config", "user.name", "t")
        self.git("config", "user.email", "t@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.git("add", ".")
        self.git("commit", "-qm", "start")

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, check=True, text=True, capture_output=True).stdout

    def call(self, *args):
        out = io.StringIO()
        with mock.patch("sys.argv", ["delete-runs.py", *args]), contextlib.redirect_stdout(out), \
                contextlib.redirect_stderr(out):
            tool.main()
        return out.getvalue()

    def left(self):
        return sorted(f"{run.parent.parent.name}/{run.name}" for run in tool.published())

    def test_without_delete_nothing_goes(self):
        before = self.left()
        self.assertNotIn("would be deleted", self.call())
        self.assertIn(f"`{REPORT}` | juice-shop | standard | 0 MB | yes | **would be deleted**", self.call(REPORT))
        self.assertIn("2 to delete", self.call(REPORT, NEW))
        self.assertEqual(self.left(), before)
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_the_named_run_goes_in_one_commit(self):
        (self.root / "suite.toml").write_text((self.root / "suite.toml").read_text() + "# local edit\n")
        self.call(REPORT[:15], "--delete")
        self.assertEqual(self.left(), [f"dvwa/{OLD}", *(f"juice-shop/{name}" for name in (OLD, REFERENCE, NEW))])
        self.assertIn(REPORT, self.git("log", "-1", "--format=%B"))
        self.assertEqual(self.git("status", "--porcelain"), " M suite.toml\n")

    def test_cleaning_up_leaves_the_last_successful_run_and_those_since(self):
        quick = self.root / "results" / "juice-shop" / "quick" / OLD  # another depth of the same app
        quick.mkdir(parents=True)
        (quick / "x.yaml").write_text("x")
        self.git("add", ".")
        self.git("commit", "-qm", "quick")
        self.call("--clean-up", "--delete")
        # NEW has no report, dvwa no successful run at all, REFERENCE is protected.
        self.assertEqual(self.left(), [f"dvwa/{OLD}", *(f"juice-shop/{name}" for name in (REFERENCE, REPORT, NEW))])
        self.assertIn("0 deleted", self.call("--clean-up", "--delete"))

    def test_older_than_spares_recent_runs(self):
        now = tool.datetime.datetime(2026, 12, 8, 8, 0, 1, tzinfo=tool.datetime.timezone.utc)
        with mock.patch.object(tool.datetime, "datetime", mock.Mock(now=lambda tz: now)):
            self.assertIn("1 to delete", self.call("--clean-up", "--older-than", "7"))
            self.assertIn("0 to delete", self.call("--clean-up", "--older-than", "8"))

    def test_what_is_refused(self):
        before = self.left()
        for args in ((REFERENCE, "--delete"), ("20269999-000000", "--delete"), ("../juice-shop", "--delete"),
                     (OLD, "--delete"),  # two apps have a run of that name
                     ("--delete",), ("--older-than", "7"),
                     ("--clean-up", "--older-than", "0", "--delete"), (NEW, "--clean-up", "--delete")):
            with self.subTest(args=args), self.assertRaises(SystemExit) as stop:
                self.call(*args)
            self.assertNotIn(stop.exception.code, (0, None))
        self.assertEqual(self.left(), before)

    def test_the_protected_runs_exist(self):
        keep = tomllib.loads((ROOT / "suite.toml").read_text())["results"]["keep"]
        published = {run.name for run in (ROOT / "results").glob("*/*/*")}
        self.assertLessEqual(set(keep), published)

    def test_the_workflow_checks_its_inputs_and_the_website_follows_it(self):
        workflows = ROOT / ".github" / "workflows"
        text = (workflows / "delete-runs.yml").read_text()
        step = text.split("- name: Check the inputs", 1)[1].split("run: |\n", 1)[1].split("\n\n", 1)[0]
        for runs, taken in (("", True), (f"{OLD} {NEW}", True), ("x; id", False), ("$(id)", False),
                            ("--delete", False), ("a --clean-up", False)):
            with self.subTest(runs=runs):
                done = subprocess.run(["bash", "-e", "-c", textwrap.dedent(step)], env={"RUNS": runs},
                                      capture_output=True)
                self.assertEqual(done.returncode == 0, taken)
        name = re.search(r"^name: (.+)$", text, re.M)[1]
        self.assertRegex((workflows / "pages.yml").read_text(), rf"workflows: \[.*{re.escape(name)}\]")


if __name__ == "__main__":
    unittest.main()
