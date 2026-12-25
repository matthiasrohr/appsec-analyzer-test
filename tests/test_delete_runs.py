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

    def add(self, app, depth, name, successful, verified=False):
        run = self.root / "results" / app / depth / name
        run.mkdir(parents=True)
        (run / (f"appsec-assessment-{app}-{depth}." + ("html" if successful else "yaml"))).write_text("x")
        if verified:
            (run / f"run-verification-{app}-{depth}.json").write_text("{}")
        self.git("add", ".")
        self.git("commit", "-qm", name)

    def vampi(self):
        """Successful on day 1, 3, 4 and 6; unsuccessful on day 2, 5, 7 and 8."""
        for day in range(1, 9):
            self.add("vampi", "standard", f"2026120{day}-080000_dev_eeeeeeee", day in (1, 3, 4, 6))

    def test_cleaning_up_leaves_three_successful_runs_and_the_unsuccessful_since(self):
        self.vampi()
        before = [name for name in self.left() if not name.startswith("vampi/")]
        self.call("--clean-up", "--delete")
        self.assertEqual([name[13] for name in self.left() if name.startswith("vampi/")], list("34678"))
        # juice-shop has only three successful runs, dvwa none.
        self.assertEqual([name for name in self.left() if not name.startswith("vampi/")], before)
        self.assertIn("0 deleted", self.call("--clean-up", "--delete"))

    def test_cleaning_up_counts_each_depth_on_its_own(self):
        for day in range(1, 6):
            self.add("vampi", "thorough", f"2026120{day}-070000_dev_eeeeeeee", day != 2)
        self.add("vampi", "quick", "20261201-060000_dev_eeeeeeee", False)
        self.vampi()  # the newer standard runs displace none of the others
        self.call("--clean-up", "--delete")
        left = {depth: [run.name[7] for run in sorted((self.root / "results/vampi" / depth).iterdir())]
                for depth in ("quick", "standard", "thorough")}
        self.assertEqual(left, {"quick": ["1"], "standard": list("34678"), "thorough": list("345")})

    def test_cleaning_up_leaves_the_last_complete_run_behind_newer_assessments(self):
        for day in range(1, 9):
            self.add("vampi", "standard", f"2026120{day}-080000_dev_eeeeeeee", day != 8, verified=day in (1, 2))
        self.call("--clean-up", "--delete")
        self.assertEqual([name[13] for name in self.left() if name.startswith("vampi/")], list("25678"))
        self.add("vampi", "standard", "20261209-080000_dev_eeeeeeee", True, verified=True)
        self.call("--clean-up", "--delete")  # the newer complete one takes its place
        self.assertEqual([name[13] for name in self.left() if name.startswith("vampi/")], list("679"))

    def test_the_last_complete_standard_and_thorough_run_never_goes(self):
        for depth, hour in (("quick", 6), ("standard", 7), ("thorough", 9)):
            for day, verified in ((1, True), (2, True), (3, False)):
                self.add("vampi", depth, f"2026120{day}-0{hour}0000_dev_eeeeeeee", True, verified)
        before = self.left()
        for hour, depth in ((7, "standard"), (9, "thorough")):
            for option in ((), ("--delete",)):
                with self.subTest(depth=depth, option=option), self.assertRaises(SystemExit) as stop:
                    self.call(f"20261201-0{hour}0000", f"20261202-0{hour}0000", *option)
                self.assertIn(f"20261202-0{hour}0000_dev_eeeeeeee: the last complete {depth} report of vampi",
                              stop.exception.code)
        self.assertEqual(self.left(), before)
        self.call("20261202-070000", "20261203-070000", "--delete")  # an older complete one is left
        self.call("20261201-060000", "20261202-060000", "20261203-060000", "--delete")  # quick is not covered
        self.assertEqual(len(self.left()), len(before) - 5)

    def test_without_a_complete_run_the_last_report_stays(self):
        self.add("vampi", "standard", "20261201-070000_dev_eeeeeeee", True)
        self.add("vampi", "standard", "20261202-070000_dev_eeeeeeee", False)
        with self.assertRaises(SystemExit):
            self.call("20261201-070000", "--delete")
        self.call("20261202-070000", "--delete")
        self.assertIn("vampi/20261201-070000_dev_eeeeeeee", self.left())

    def test_cleaning_up_leaves_the_protected_runs(self):
        for day in (5, 6, 7):
            self.add("juice-shop", "standard", f"2026120{day}-080000_dev_eeeeeeee", True)
        self.call("--clean-up", "--delete")
        self.assertEqual([name for name in self.left() if name.startswith("juice-shop/")], [
            f"juice-shop/{REFERENCE}", *(f"juice-shop/2026120{day}-080000_dev_eeeeeeee" for day in (5, 6, 7))])

    def test_older_than_spares_recent_runs(self):
        self.vampi()  # day 1, 2 and 5 would go
        now = tool.datetime.datetime(2026, 12, 9, 8, 0, 1, tzinfo=tool.datetime.timezone.utc)
        with mock.patch.object(tool.datetime, "datetime", mock.Mock(now=lambda tz: now)):
            for days, gone in (("4", 3), ("5", 2), ("7", 2), ("8", 1), ("9", 0)):
                self.assertIn(f"{gone} to delete", self.call("--clean-up", "--older-than", days))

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
