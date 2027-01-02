"""run-suite.py: the token file, the credential check before a verifier run, intrusive mode,
colours in the analyzer's console log, the steps each scan shows before it starts, the run
directories under .work/runs, publishing a run to results/ and the summary after the scans.

  python3.12 -m unittest discover -s tests
"""

import contextlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
import types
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

    def test_the_header_names_the_targets_before_anything_starts(self):
        code, _, out = self.main("--verify-only", "juice-shop")
        self.assertEqual(code, 2)
        self.assertLess(out.index("OWASP Juice Shop"), out.index("Preparation"))
        self.assertIn("up to USD 30", out)

    def test_verifier_with_a_readable_file_stops_without_showing_the_token(self):
        self.write(TOKEN, 0o644)
        code, verifier, out = self.main("--verify-only", "--dry-run", "juice-shop")
        self.assertEqual(code, 2)
        verifier.assert_not_called()
        self.assertIn("chmod 600", out)
        self.assertNotIn(TOKEN, out)
        self.assertNotIn(VAR, os.environ)


class ListTargets(unittest.TestCase):
    def test_only_vulnerable_false_marks_a_normal_app(self):
        config = {"defaults": {"targets": [], "depths": ["standard"]},
                  "budget": {"quick": 1, "standard": 2, "thorough": 3},
                  "targets": {"goat": {"about": "Goat"},
                              "shop": {"about": "Shop", "vulnerable": False},
                              "odd": {"about": "Odd", "vulnerable": "false"}}}
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            suite.list_targets(config)
        kinds = {line.split()[0]: line.split()[-2] for line in out.getvalue().splitlines()
                 if line.split()[:1] and line.split()[0] in config["targets"]}
        self.assertEqual(kinds, {"goat": "vulnerable", "shop": "normal", "odd": "vulnerable"})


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


class WebStorage(unittest.TestCase):
    """Where the app keeps its login token goes into the verifier's scope, without a token."""

    def scope(self, web_storage):
        with tempfile.TemporaryDirectory() as tmp:
            path = suite.write_scope(Path(tmp), "http://127.0.0.1:3000", None, "app", "quick", web_storage)
            return json.loads(path.read_text())

    def test_declared_storage_is_written_as_is(self):
        entries = suite.load_suite()["targets"]["juice-shop"]["app"]["web_storage"]
        self.assertEqual([e["value"] for e in entries], ["{token}"])
        self.assertEqual(self.scope(entries)["web_storage"], entries)

    def test_an_app_without_it_has_no_entry(self):
        self.assertNotIn("web_storage", self.scope(None))


class ConsoleColours(unittest.TestCase):
    def test_the_local_analyzer_gets_force_color_and_no_no_color(self):
        with mock.patch.dict(os.environ, {"NO_COLOR": "1"}), \
                mock.patch.object(suite, "isolate_work_dir"), \
                mock.patch.object(suite, "prepare_clone", return_value=Path("/clone")), \
                mock.patch.object(suite, "git", return_value="0" * 40), \
                mock.patch.object(suite.Suite, "analyzer", return_value=mock.Mock(stdout="appsec-analyzer x")), \
                contextlib.redirect_stdout(io.StringIO()):
            runner = suite.Suite(suite.load_suite(), "dev", False, suite.Steps([("Analyzer", "")]))
        self.assertNotIn("NO_COLOR", runner.env)
        self.assertEqual(runner.env["FORCE_COLOR"], "1")

    def test_containers_get_only_force_color(self):
        runner = suite.Suite.__new__(suite.Suite)  # no clone, no image build
        runner.cfg, runner.image, runner.user = {"python": "python3"}, "img", "1000:0"
        runner.profile = "claude"
        with mock.patch.dict(os.environ, {"NO_COLOR": "1"}):
            command = runner.command(["assess"])
        self.assertIn("FORCE_COLOR=1", command)
        self.assertFalse(any("NO_COLOR" in part for part in command))

    def test_a_container_gets_a_terminal_only_when_asked(self):
        runner = suite.Suite.__new__(suite.Suite)  # no clone, no image build
        runner.cfg, runner.image, runner.user = {"python": "python3"}, "img", "1000:0"
        runner.profile = "claude"
        self.assertNotIn("--tty", runner.command(["assess"]))
        command = runner.command(["assess"], tty=True)
        self.assertLess(command.index("--tty"), command.index("img"))
        runner.image = None  # the local analyzer inherits the terminal itself
        self.assertNotIn("--tty", runner.command(["assess"], tty=True))

    def test_a_verifier_container_gets_a_terminal_only_when_asked(self):
        verifier = suite.Verifier.__new__(suite.Verifier)
        verifier.local, verifier.image, verifier.user = False, "vimg", "1000:0"
        app = mock.Mock(container="abc")
        self.assertNotIn("--tty", verifier.command(["verify"], app, [], []))
        command = verifier.command(["verify"], app, [], [], tty=True)
        self.assertLess(command.index("--tty"), command.index("vimg"))

    def test_containers_take_the_hosts_time_zone_only_when_set(self):
        runner = suite.Suite.__new__(suite.Suite)  # no clone, no image build
        runner.cfg, runner.image, runner.user = {"python": "python3"}, "img", "1000:0"
        runner.profile = "claude"
        verifier = suite.Verifier.__new__(suite.Verifier)
        verifier.local, verifier.image, verifier.user = False, "vimg", "1000:0"
        app = mock.Mock(container="abc")
        for tz, expected in (("CET-1CEST,M3.5.0,M10.5.0/3", True), ("", False), (None, False)):
            env = {k: v for k, v in os.environ.items() if k != "TZ"}
            if tz is not None:
                env["TZ"] = tz
            with mock.patch.dict(os.environ, env, clear=True):
                for command in (runner.command(["assess"]), verifier.command(["verify"], app, [], [])):
                    # By name only: the value comes from the environment, not the command line.
                    self.assertIs("--env=TZ" in command, expected, tz)
                    self.assertFalse(any(part.startswith("--env=TZ=") for part in command))


class Plan(unittest.TestCase):
    """The steps a scan lists up front are those it runs, in that order."""

    ASSESS = ["Assessment", "Check results", "Exports"]

    def titles(self, name="juice-shop", container=True, verify=True, assess=True, dry_run=False,
               commit=False, with_base_url=False):
        runner = types.SimpleNamespace(image="img" if container else None) if assess else None
        verifier = types.SimpleNamespace(intrusive=lambda name: True) if verify else None
        plan = suite.scan_plan(suite.load_suite(), name, "standard", runner, verifier, dry_run, False,
                               commit, with_base_url)
        return [title for title, _ in plan]

    def test_with_base_url_starts_the_app_and_runs_no_verifier(self):
        self.assertEqual(self.titles(verify=False, with_base_url=True), ["App", *self.ASSESS])
        self.assertEqual(self.titles(verify=False, with_base_url=True, commit=True),
                         ["App", *self.ASSESS, "Publish"])

    def test_with_base_url_and_no_app_is_an_assessment_only(self):
        self.assertEqual(self.titles(name="webgoat", verify=False, with_base_url=True), self.ASSESS)

    def test_full_test_starts_the_app_once_before_the_assessment(self):
        self.assertEqual(self.titles(), ["App", *self.ASSESS, "Source", "Setup", "Verification"])

    def test_a_local_analyzer_leaves_the_app_to_the_verifier(self):
        self.assertEqual(self.titles(container=False),
                         [*self.ASSESS, "Source", "App", "Setup", "Verification"])

    def test_only_commit_publishes_at_the_end_of_a_scan(self):
        self.assertEqual(self.titles(commit=True)[-2:], ["Verification", "Publish"])
        self.assertEqual(self.titles(verify=False, commit=True), [*self.ASSESS, "Publish"])
        self.assertNotIn("Publish", self.titles(dry_run=True, commit=True))

    def test_assessment_only(self):
        self.assertEqual(self.titles(verify=False), self.ASSESS)

    def test_a_target_without_an_app_gets_no_verification(self):
        self.assertEqual(self.titles(name="webgoat"), self.ASSESS)

    def test_verify_only_and_its_dry_run(self):
        self.assertEqual(self.titles(assess=False), ["Source", "App", "Setup", "Verification"])
        self.assertEqual(self.titles(assess=False, dry_run=True), ["Source", "App", "Setup", "Preflight"])

    def test_dry_run_of_both(self):
        self.assertEqual(self.titles(dry_run=True), ["Preflight", "Source", "App", "Setup", "Preflight"])

    def test_the_app_step_names_the_path_it_waits_for(self):
        for assess in (True, False):
            with self.subTest(assess=assess):
                runner = types.SimpleNamespace(image="img") if assess else None
                verifier = types.SimpleNamespace(intrusive=lambda name: True)
                plan = dict(suite.scan_plan(suite.load_suite(), "juice-shop", "standard", runner,
                                            verifier, False, False))
                self.assertIn("wait until /rest/admin/application-version answers", plan["App"])

    def test_steps_start_by_title_and_name_what_did_not_run(self):
        steps = suite.Steps([(t, "") for t in ("App", "Assessment", "Check results", "Publish")])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            steps.begin("Assessment")  # no app to start
            steps.end(False, "exit 1")
            steps.skip_rest()
        self.assertIn("2/4", out.getvalue())
        self.assertIn("not run: Check results, Publish", out.getvalue())


class AppStart(unittest.TestCase):
    """The App step shows the status the app's ready path answered with."""

    def app(self):
        return suite.App("juice-shop", {"compose": "apps/juice-shop/compose.yaml", "service": "app",
                                        "port": 3000, "ready": "/rest/admin/application-version"})

    def test_start_returns_the_status_the_ready_path_answered_with(self):
        app = self.app()
        answer = types.SimpleNamespace(
            stdout="http://127.0.0.1:3000/rest/admin/application-version answered 200\n")
        with mock.patch.object(app, "up"), mock.patch.object(app, "probe", return_value=answer) as probe:
            self.assertEqual(app.start(mock.Mock()), "200")
        probe.assert_called_once_with(mock.ANY, "wait",
                                      "http://127.0.0.1:3000/rest/admin/application-version", "300")

    def test_a_running_app_is_not_started_again(self):
        app = self.app()
        app.container = "abc123"
        with mock.patch.object(app, "up") as up, mock.patch.object(app, "probe") as probe:
            self.assertEqual(app.start(mock.Mock()), "")
        up.assert_not_called()
        probe.assert_not_called()


class WithBaseUrl(unittest.TestCase):
    """--with-base-url: the app starts for the analyzer's --base-url, and no verifier runs."""

    def main(self, *args):
        out = io.StringIO()
        outcome = suite.Outcome("juice-shop", "standard", "complete")
        with mock.patch.object(sys, "argv", ["run-suite.py", *args]), \
                mock.patch.dict(os.environ, {"CLAUDE_CODE_OAUTH_TOKEN": "test-token"}), \
                mock.patch.object(suite, "Suite") as runner, mock.patch.object(suite, "App") as app, \
                mock.patch.object(suite, "Verifier") as verifier, \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            runner.return_value.rerun = "./run-suite.py --container"
            runner.return_value.image = "img"
            runner.return_value.run.return_value = outcome
            try:
                code = suite.main()
            except SystemExit as exit:
                code = exit.code
        return code, runner.return_value, app, verifier, out.getvalue()

    def test_the_assessment_gets_the_app_and_no_verifier_runs(self):
        code, runner, app, verifier, out = self.main("--container", "--with-base-url", "juice-shop")
        self.assertEqual(code, 0)
        verifier.assert_not_called()
        app.assert_called_once()
        name, depth, resume, dry_run, steps, given_verifier, given_app = runner.run.call_args.args[:7]
        self.assertIsNone(given_verifier)
        self.assertIs(given_app, app.return_value)
        app.return_value.down.assert_called_once()
        self.assertIn("--base-url http://app:3000", suite.ANSI.sub("", out))
        self.assertTrue(runner.rerun.endswith(" --with-base-url"))

    def test_a_target_without_an_app_runs_without_base_url(self):
        code, runner, app, _, out = self.main("--container", "--with-base-url", "webgoat")
        self.assertEqual(code, 0)
        app.assert_not_called()
        self.assertIsNone(runner.run.call_args.args[6])
        self.assertIn("no app, no --base-url", suite.ANSI.sub("", out))

    def test_it_needs_the_container(self):
        code, runner, app, _, out = self.main("--with-base-url", "juice-shop")
        self.assertEqual(code, 2)
        runner.run.assert_not_called()
        self.assertIn("--with-base-url needs --container", out)

    def test_it_runs_no_verifier(self):
        for flag in ("--verify", "--verify-only", "--compact"):
            with self.subTest(flag):
                code, runner, _, verifier, _ = self.main("--container", "--with-base-url", flag, "juice-shop")
                self.assertEqual(code, 2)
                runner.run.assert_not_called()
                verifier.assert_not_called()

    def test_the_analyzer_image_probes_the_app(self):
        analyzer = types.SimpleNamespace(local=False, image="appsec-analyzer-suite:abc", user="1000:1000")
        app = suite.App("juice-shop", {"compose": "apps/juice-shop/compose.yaml", "service": "app",
                                       "port": 3000})
        app.container = "c1"
        with mock.patch.object(suite, "docker") as docker:
            app.probe(analyzer, "wait", "http://127.0.0.1:3000/", "300")
        args = docker.call_args.args
        self.assertIn("container:c1", args)
        self.assertIn("appsec-analyzer-suite:abc", args)
        self.assertEqual(args[args.index("--entrypoint") + 1], "python3")


class Summary(unittest.TestCase):
    """The summary after the scans ends with their total cost."""

    def summary(self, *outcomes):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            suite.print_summary(list(outcomes))
        return suite.ANSI.sub("", out.getvalue())

    def outcome(self, kind="assessment", status="committed", cost="", seconds=60):
        return suite.Outcome("juice-shop", "standard", status, kind=kind, cost=cost, seconds=seconds)

    def test_a_full_test_adds_assessment_and_verification(self):
        out = self.summary(self.outcome(cost="USD 19.37"), self.outcome("verification", cost="USD 8.03"))
        self.assertRegex(out, r"Total cost\s+USD 27\.40 \(assessment 19\.37 \+ verification 8\.03\)\n")

    def test_one_kind_of_run_shows_no_split(self):
        out = self.summary(self.outcome(cost="USD 19.37"), self.outcome(cost="USD 10.00"))
        self.assertRegex(out, r"Total cost\s+USD 29\.37\n")

    def test_a_failed_run_is_named_as_not_counted(self):
        out = self.summary(self.outcome(cost="USD 19.37"), self.outcome("verification", status="failed"))
        self.assertRegex(out, r"Total cost\s+USD 19\.37 · failed runs not counted")

    def test_each_scan_ends_with_its_results_and_the_command_to_publish_it(self):
        assessment = suite.Outcome(
            "juice-shop", "standard", "complete", findings="114 · Critical 4 · High 52", cost="USD 17.39",
            seconds=1980, summary=["Verdict: critical security concerns", "Mitigations: 141 · 6 fix first (P1)"],
            phases=[{"name": "Reconnaissance", "seconds": 67, "usd": 0.16},
                    {"name": "Finalization", "seconds": None, "usd": None}],
            files=[("Report", ".work/runs/juice-shop/standard/1/assessment/report.html")])
        verification = suite.Outcome(
            "juice-shop", "standard", "complete", kind="verification", cost="USD 13.59", seconds=1795,
            verdicts="2 verified · 11 undecided",
            verified=[{"id": "T-008", "severity": "Critical", "title": "SQL injection"},
                      {"id": "T-041", "severity": "High → Critical", "title": "x" * 300}],
            phases=[{"name": "Verification", "seconds": 1795, "usd": 13.59}],
            files=[("Verification", ".work/runs/juice-shop/standard/1/verification/verification.md")])
        out = self.summary(assessment, verification)
        for expected in (r"Verdict\s+critical security concerns",
                         r"Findings\s+114 findings \(Critical 4 · High 52\)",
                         r"Mitigations\s+141 · 6 fix first \(P1\)",
                         r"Verified\s+2 verified · 11 undecided\n\s+T-008  Critical\s+SQL injection\n",
                         r"T-041  High → Critical  x+…\n",
                         r"Phases\s+Reconnaissance   1m 07s  USD   0\.16\n\s+Finalization\s+\?\n"
                         r"\s+Verification\s+29m 55s  USD  13\.59\n",
                         r"Report\s+\.work/runs/juice-shop/standard/1/assessment/report\.html",
                         r"Verification \.work/runs/juice-shop/standard/1/verification/verification\.md",
                         r"Publish\s+\./run-suite\.py --publish juice-shop --depth standard"):
            self.assertRegex(out, expected)
        self.assertTrue(all(len(line) <= 100 for line in out.splitlines()))

    def test_no_publish_hint_after_commit_or_failure(self):
        out = self.summary(self.outcome(status="committed"), self.outcome(status="failed"))
        self.assertNotIn("--publish", out)

    def test_no_cost_line_without_spending(self):
        out = self.summary(self.outcome(status="dry run", seconds=None),
                           self.outcome(status="failed", seconds=None))  # failed before it started
        self.assertNotIn("Total cost", out)



class RunDirs(unittest.TestCase):
    """Assessment and verification of a run share its directory under .work/runs/<target>/<depth>/."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        patch = mock.patch.object(suite, "WORK", Path(tmp.name))
        patch.start()
        self.addCleanup(patch.stop)
        self.runs = Path(tmp.name) / "runs" / "juice-shop" / "standard"

    def run_of(self, stamp, branch=None):
        run = self.runs / stamp
        run.mkdir(parents=True)
        if branch:
            (run / suite.BRANCH_FILE).write_text(branch + "\n")
        return run

    def test_resume_takes_the_latest_run_of_the_same_analyzer_branch(self):
        dev = self.run_of("20261206-100000", "dev")
        main = self.run_of("20261206-110000", "main")
        self.run_of("20261206-120000")  # --verify-only: no assessment to resume
        self.assertEqual(suite.latest_run("juice-shop", "standard", "dev"), dev)
        self.assertEqual(suite.latest_run("juice-shop", "standard", "main"), main)

    def test_resume_takes_the_latest_run_of_the_same_profile(self):
        claude = self.run_of("20261206-100000", "dev")  # older runs have no profile file: Claude's
        codex = self.run_of("20261206-110000", "dev")
        (codex / suite.PROFILE_FILE).write_text("codex\n")
        self.assertEqual(suite.latest_run("juice-shop", "standard", "dev"), claude)
        self.assertEqual(suite.latest_run("juice-shop", "standard", "dev", "codex"), codex)
        self.assertIsNone(suite.latest_run("juice-shop", "standard", "dev", "codex-cli"))

    def test_no_run_to_resume(self):
        self.run_of("20261206-100000", "main")
        self.assertIsNone(suite.latest_run("juice-shop", "standard", "dev"))
        self.assertIsNone(suite.latest_run("dvwa", "quick", "dev"))

    def test_the_verification_goes_next_to_the_assessment(self):
        run = self.run_of("20261206-100000", "dev")
        self.assertEqual(suite.verification_dir(run, "juice-shop", "standard"), run / "verification")

    def test_verify_only_and_a_second_verification_get_a_run_of_their_own(self):
        run = self.run_of("20261206-100000", "dev")
        (run / "verification").mkdir()
        for given in (None, run):
            with self.subTest(given=given):
                outdir = suite.verification_dir(given, "juice-shop", "standard")
                self.assertEqual(outdir.name, "verification")
                self.assertEqual(outdir.parent.parent, self.runs)
                self.assertNotEqual(outdir.parent, run)

    def test_the_analyzer_container_sees_only_its_run(self):
        earlier = self.run_of("20261206-100000", "dev")
        runner = suite.Suite.__new__(suite.Suite)  # no clone, no image build
        runner.suite = suite.load_suite()
        runner.cfg, runner.branch, runner.image, runner.user = runner.suite["analyzer"], "dev", "img", "1000:0"
        runner.profile = "claude"
        runner.clone, runner.env, runner.rerun = Path("/clone"), {}, "./run-suite.py"
        with mock.patch.object(suite.subprocess, "Popen") as popen, \
                contextlib.redirect_stdout(io.StringIO()):
            popen.return_value.wait.return_value = 1
            outcome = runner.run("juice-shop", "standard", False, False, suite.Steps([("Assessment", "")]))
        self.assertEqual(outcome.status, "failed")
        [run] = [p for p in self.runs.iterdir() if p != earlier]
        command = popen.call_args.args[0]
        volumes = [command[i + 1] for i, part in enumerate(command) if part == "--volume"]
        self.assertEqual(volumes, [f"{run}:{run}"])
        # Named, so the watchdog can stop the container and not just the docker client.
        self.assertRegex(command[command.index("--name") + 1], r"^appsec-suite-[0-9a-f]{8}$")
        self.assertEqual(command[command.index("--output") + 1], str(run / "assessment"))
        self.assertEqual((run / suite.BRANCH_FILE).read_text(), "dev\n")

    def export_with(self, image, fail=False, folder="", stamp="20261206-100000"):
        """export() with an analyzer whose svg export writes two diagrams into folder of its
        output, or fails with fail."""
        run = self.run_of(stamp, "dev")
        (run / "assessment").mkdir()
        runner = suite.Suite.__new__(suite.Suite)
        runner.cfg, runner.image, runner.user, runner.profile = {"python": "py"}, image, "1000:0", "claude"
        runner.clone, runner.env = Path("/clone"), {}
        calls = []

        def fake(command, **kwargs):
            calls.append(command)
            output = Path(command[command.index("--output") + 1])
            fmt = command[command.index("--formats") + 1]
            output.mkdir()  # export makes its destination before it converts
            if fail:
                return subprocess.CompletedProcess(command, 1, "", "\x1b[31mappsec-analyzer: error: "
                                                                   "export conversion failed\x1b[0m\n")
            (output / folder).mkdir(exist_ok=True)
            for name in ("data-flow-F-001.svg", "abuse-case-AC-1.svg"):
                (output / folder / name).write_text("<svg/>")
            return subprocess.CompletedProcess(command, 0, "{}", "")

        with mock.patch.object(suite.subprocess, "run", side_effect=fake):
            names, failures = runner.export(run / "assessment", run, "juice-shop-standard")
        return run, calls, names, failures

    def test_exports_are_svg_only_and_named_with_the_slug(self):
        for stamp, folder in (("20261206-100000", ""), ("20261206-110000", suite.DIAGRAM_DIR)):
            with self.subTest(folder=folder):  # older analyzers write the diagrams flat
                self.check_svg_export(*self.export_with("img", folder=folder, stamp=stamp))

    def check_svg_export(self, run, calls, names, failures):
        self.assertEqual([c[c.index("--formats") + 1] for c in calls], ["svg"])
        self.assertEqual(names, ["appsec-assessment-juice-shop-standard.abuse-case-AC-1.svg",
                                 "appsec-assessment-juice-shop-standard.data-flow-F-001.svg"])
        self.assertEqual(sorted(p.name for p in (run / suite.EXPORT_DIR).iterdir()), names)
        self.assertEqual(failures, [])
        self.assertEqual(sorted(p.name for p in run.iterdir() if p.name.startswith(".export")), [])

    def test_a_failed_export_is_reported_and_leaves_no_files(self):
        run, calls, names, failures = self.export_with("img", fail=True)
        self.assertEqual(names, [])
        self.assertEqual(failures, ["svg: appsec-analyzer: error: export conversion failed"])
        self.assertEqual(sorted(p.name for p in run.iterdir() if p.name.startswith(".export")), [])

    def test_the_container_exports_into_its_run_and_a_local_analyzer_outside_git(self):
        run, calls, _, _ = self.export_with("img")
        volumes = [calls[0][i + 1] for i, part in enumerate(calls[0]) if part == "--volume"]
        self.assertEqual(volumes, [f"{run}:{run}"])
        self.assertEqual(Path(calls[0][calls[0].index("--output") + 1]).parent, run)
        shutil.rmtree(run)
        run, calls, names, _ = self.export_with(None)
        self.assertEqual(calls[0][:4], ["py", "-m", "appsec_analyzer", "export"])
        output = Path(calls[0][calls[0].index("--output") + 1])
        self.assertNotIn(suite.WORK, output.parents)
        self.assertEqual(len(names), 2)


CONSOLE = """\
\x1b[90m12:51:34\x1b[0m  1/8 Reconnaissance    done   planning       1m    ~39m  1m07s · 1 repository · ≈ USD 0.16 · 107k tokens · USD 0.16 of 20.00 used at API prices
13:04:44  5/8 Threat analysis   ·          ~41%      14m    ~21m  Survey    done · 9 components · 8m57s · ≈ USD 6.68 · USD 8.20 of 20.00 used at API prices
13:11:28  5/8 Threat analysis   done       ~75%      21m     ~7m  16m01s · Survey 8m57s · ≈ USD 11.62 · USD 13.15 of 20.00 used at API prices
13:15:38  6/8 Consolidation     done       ~81%      25m     ~6m  4m09s · 113 of 147 findings · ≈ USD 0.86 · USD 14.01 of 20.00 used at API prices
13:23:35  8/8 Finalization      done       100%      33m          6m55s · report published · ≈ USD 2.44 · USD 17.39 of 20.00 used at API prices
13:40:00  6/8 Consolidation     done       ~81%      45m     ~6m  1m02s · after the resume · ≈ USD 0.50 · USD 14.51 of 20.00 used at API prices
"""
# The coloured form, whose columns and wrapped lines differ.
COLOURED_CONSOLE = """\
\x1b[90m11:09:11\x1b[0m  \x1b[32m✓\x1b[0m \x1b[13G\x1b[32;1mReconnaissance done\x1b[0m     1 repository · ≈ USD 0.16    1m23s    ~3%
                                                      105k tokens
                                                      total USD 0.16 of 30.00 used at API prices
11:30:47  ✓ Survey done                               100 findings · 9 components · ≈ USD 10.59           15m54s   ~40%
11:39:33  ✓ Threat analysis done                      Survey 15m54s · Verify 8m26s · 9 components         23m48s   ~76%
                                                      survey 1, verification 3) · ≈ USD 16.20
                                                      total USD 17.68 of 30.00 used at API prices

11:53:20  ✓ Consolidation done                        134 of 167 findings in the report                   1h02m07s ~81%
12:04:03  ✓ Finalization done                         report published                                     9m37s   100%
                                                      management summary 1) · ≈ USD 1.87 · 944k tokens
✓ Security assessment of juice-shop written in 57m · standard · claude-sonnet-5-5

  Verdict      critical security concerns
  Findings     137 · 71 risks, counting a repeated practice once
               Critical   9  ━━━                         3 risks
               High      63  ━━━━━━━━━━━━━━━━━━━━━━━━   29 risks
               Medium    64  ━━━━━━━━━━━━━━━━━━━━━━━━   39 risks
               Low        1  ━                           0 risks
  Fix first    5 mitigations (P1) · then 48 P2 · 92 P3
  Verification 270 check results · 37 with findings
  Cost         ≈ USD 23.33 at API prices · 257 model calls
  Report       /x/appsec-assessment.html
"""

VERIFICATION_MD = """\
## Summary

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-008](#t-008) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break raised an engine error. |
| 🟥 **Verified (2 variants)** | [T-013](#t-013) · SQL injection in login query\x1b[2J — routes/login.ts:34 | 🔴 Critical | Same. |
| 🟨 Undecided | [T-031](#t-031) · NoSQL $where injection | 🟠 High | Prerequisite not met. |
| 🟥 **Verified** | [T-041](#t-041) · Unauthenticated memories listing | **🟠 High → 🔴 Critical** | Without a login the same answer. |
| 🟥 **Verified** | [T-008](#t-008) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | Listed twice. |
"""


class ResultsOfARun(unittest.TestCase):
    """Phases from the analyzer's console.log, verified findings from verification.md."""

    def write(self, text):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "file"
        path.write_text(text)
        return path

    def test_each_phase_with_its_time_and_cost_the_last_end_after_a_resume(self):
        self.assertEqual(suite.analyzer_phases(self.write(CONSOLE)), [
            {"name": "Reconnaissance", "seconds": 67, "usd": 0.16},
            {"name": "Threat analysis", "seconds": 961, "usd": 11.62},
            {"name": "Consolidation", "seconds": 62, "usd": 0.5},
            {"name": "Finalization", "seconds": 415, "usd": 2.44}])

    def test_phases_of_a_coloured_log_with_the_cost_on_the_line_or_below(self):
        self.assertEqual(suite.analyzer_phases(self.write(COLOURED_CONSOLE)), [
            {"name": "Reconnaissance", "seconds": 83, "usd": 0.16},
            {"name": "Threat analysis", "seconds": 1428, "usd": 16.2},
            {"name": "Consolidation", "seconds": 3727, "usd": None},
            {"name": "Finalization", "seconds": 577, "usd": 1.87}])

    def test_the_coloured_closing_summary_gives_the_rows_of_the_plain_one(self):
        self.assertEqual(suite.closing_summary(self.write(COLOURED_CONSOLE)), [
            "Security assessment of juice-shop written in 57m · standard · claude-sonnet-5-5",
            "Verdict: critical security concerns", "Findings: 137 · Critical 9 · High 63 · Medium 64 · Low 1",
            "Risks: 71 · Critical 3 · High 29 · Medium 39",
            "Mitigations: 145 · 5 fix first (P1) · 48 P2 · 92 P3",
            "Verification: 270 check results · 37 with findings", "Cost: ≈ USD 23.33 at API prices · 257 model calls"])

    def test_a_coloured_summary_without_risks_of_their_own_or_urgent_mitigations(self):
        self.assertEqual(suite.closing_summary(self.write(
            "✓ Security assessment of demo written in 3m\n\n"
            "  Findings     2\n               Medium     2  ━━━━━━━━\n  Mitigations  2 · 1 P2 · 1 P3\n")), [
                "Security assessment of demo written in 3m", "Findings: 2 · Medium 2", "Mitigations: 2 · 1 P2 · 1 P3"])

    def test_the_code_checks_row_of_analyzers_from_0_3(self):
        self.assertEqual(suite.closing_summary(self.write(
            "✓ Security assessment of demo written in 3m\n\n  Code checks  270 check results · 37 with findings\n")), [
                "Security assessment of demo written in 3m", "Code checks: 270 check results · 37 with findings"])

    def test_the_verifier_rows_are_the_same_with_and_without_colour(self):
        verdicts = "Verdicts: 15 verified · 2 undecided · 66 unsupported or incomplete"
        run = "Run: 2h00m · 610 model calls · $12.25 of $30.00 at API prices"
        self.assertEqual(suite.verifier_summary(self.write(
            "  Usage            3 of 4 accounts\n\x1b[1mVerification finished in 2h00m\x1b[0m\n\n"
            "  \x1b[90mVerdicts                 \x1b[0m \x1b[31m15 verified\x1b[0m\n"
            "                             2 undecided\n                            66 unsupported or incomplete\n"
            "  Review                    T-050 (2 open evidence issues)\n"
            "                            T-040 (Technical QA needs attention)\n"
            "  Usage                     610 model calls · $12.25 of $30.00 at API prices\n"
            "  Status                    Partial\n")), [verdicts, run])
        self.assertEqual(suite.verifier_summary(self.write(
            "\x1b[1mVerification of juice-shop finished in 2h00m · claude-sonnet-5-5\x1b[0m\n\n"
            "  \x1b[90mFindings    \x1b[0m \x1b[1m83\x1b[0m\x1b[90m · \x1b[0m17 tested\n"
            "               \x1b[31mverified                 \x1b[0m  15\n"
            "               undecided                   2\n               unsupported or incomplete  66\n"
            "  Review       T-050 (2 open evidence issues)\n               T-040 (Technical QA needs attention)\n"
            "  Cost         ≈ USD 12.25 of 30.00 at API prices · 610 model calls\n"
            "  Details      Evidence review: 3 model calls · 4.00s\n"
            "  Next steps   appsec-analyzer verify --resume\n")), [verdicts, run])
        self.assertEqual(suite.verifier_summary(self.write(
            "  Run           : 2h00m · 610 model calls · $12.25 of $30.00 at API prices\n"
            "  Verdicts      : 15 verified · 2 undecided ·\n                  66 unsupported or incomplete\n")),
            [run, verdicts])

    def test_no_phases_without_a_console_log(self):
        self.assertEqual(suite.analyzer_phases(Path("/nonexistent/console.log")), [])

    def test_verified_findings_once_each_with_a_changed_rating_and_no_control_characters(self):
        self.assertEqual(suite.verified_findings(self.write(VERIFICATION_MD)), [
            {"id": "T-008", "severity": "Critical",
             "title": "SQL injection in product search query — routes/search.ts:23"},
            {"id": "T-013", "severity": "Critical",
             "title": "SQL injection in login query[2J — routes/login.ts:34"},
            {"id": "T-041", "severity": "High → Critical", "title": "Unauthenticated memories listing"}])

    def test_a_limit_of_single_tests_is_not_reported_as_the_end_of_the_run(self):
        for status, expected in (
                ("- **Status** Partial · time limit reached\n",
                 ("time limit reached", "the run ended early; not every finding was tested")),
                ("- **Undecided** 1 limit reached (by attempt)\n",
                 ("single tests reached a limit", "the run itself was not cut short"))):
            with self.subTest(status):
                self.assertEqual(suite.limit_note(self.write("# Verification\n\n" + status)), expected)

    def test_spans(self):
        for text, seconds in (("51s", 51), ("16m01s", 961), ("1h 02m", 3720), ("1m", 60),
                              ("~7m", None), ("", None), ("planning", None)):
            with self.subTest(text):
                self.assertEqual(suite.span_seconds(text), seconds)


class Publish(unittest.TestCase):
    """--publish and --commit copy a complete run to results/ and commit only those files."""

    SLUG = "juice-shop-standard"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for patch in (mock.patch.object(suite, "ROOT", self.root),
                      mock.patch.object(suite, "RESULTS", self.root / "results"),
                      mock.patch.object(suite, "WORK", self.root / ".work")):
            patch.start()
            self.addCleanup(patch.stop)
        self.git("init", "--quiet")
        self.git("config", "user.name", "Suite Test")
        self.git("config", "user.email", "suite-test@example.invalid")
        (self.root / "README").write_text("x\n")
        self.git("add", "README")
        self.git("commit", "--quiet", "-m", "start")
        self.results = self.root / "results" / "juice-shop"

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, check=True, text=True,
                              stdout=subprocess.PIPE).stdout.strip()

    def run_of(self, stamp, assessment=True, verification=False, branch="dev",
               tested="results/x.yaml", profile="claude"):
        run = self.root / ".work" / "runs" / "juice-shop" / "standard" / stamp
        if assessment:
            outdir = run / "assessment"
            outdir.mkdir(parents=True)
            names = [f"appsec-assessment-{self.SLUG}.yaml", f"appsec-assessment-{self.SLUG}.html",
                     f"appsec-assessment-{self.SLUG}.md", f"appsec-assessment-{self.SLUG}.figure1.svg",
                     "appsec-assessment.yaml"]
            for name in names:
                (outdir / name).write_text(f"{stamp} {name}\n")
            (outdir / "console.log").write_text("log\n")
            suite.manifests(run, self.SLUG)[0].write_text(json.dumps({
                "target": {"repo": "https://example.invalid/juice-shop.git", "commit": "c" * 40},
                "analyzer": {"branch": branch, "commit": "a" * 40, "version": "appsec-analyzer 1"},
                "budget_usd": 20, "profile": profile, "deliverables": names,
                "summary": ["Security assessment of juice-shop", "Findings: 114 · Critical 4 · High 52"]}))
        if verification:
            outdir = run / "verification"
            outdir.mkdir(parents=True)
            (outdir / "verification.md").write_text("report\n")
            (outdir / "verification.yaml").write_text("data\n")
            (outdir / f"appsec-assessment-{self.SLUG}.annotated.html").write_text("annotated\n")
            (outdir / f"appsec-assessment-{self.SLUG}.annotated.yaml").write_text("annotated\n")
            suite.manifests(run, self.SLUG)[1].write_text(json.dumps({
                "target": {"commit": "c" * 40}, "assessment": tested,
                "verifier": {"branch": "main", "commit": "b" * 40, "version": "v1", "mode": "local"},
                "app": {"image": "img@sha256:0"}, "cost_limit_usd": 30, "profile": "claude",
                "summary": ["Verdicts: 6 verified · 11 undecided"]}))
        return run

    DEV_DIR = "results/juice-shop/standard/20261206-100000_dev_aaaaaaaa"

    def test_the_run_goes_to_results_in_one_commit_of_its_files_only(self):
        run = self.run_of("20261206-100000", verification=True)
        (self.root / "other.txt").write_text("staged work\n")
        self.git("add", "other.txt")
        with contextlib.redirect_stdout(io.StringIO()):
            sha, count, dest = suite.publish_run(run, "juice-shop", "standard")
        self.assertEqual(sha, self.git("rev-parse", "--short", "HEAD"))
        self.assertEqual(dest, self.root / self.DEV_DIR)
        # 4 deliverables, console, manifest; report, data, 2 annotated, manifest
        self.assertEqual(count, 11)
        self.assertEqual(self.git("log", "-1", "--format=%s"),
                         "juice-shop standard (dev aaaaaaaa): 114 · Critical 4 · High 52 · 6 verified")
        self.assertIn(f"Results: {self.DEV_DIR}/", self.git("log", "-1", "--format=%b"))
        committed = self.git("show", "--name-only", "--format=", "HEAD").splitlines()
        self.assertNotIn("other.txt", committed)
        self.assertIn(f"{self.DEV_DIR}/verification-{self.SLUG}.md", committed)
        self.assertIn(f"{self.DEV_DIR}/run-{self.SLUG}.json", committed)
        self.assertIn(f"{self.DEV_DIR}/appsec-assessment-{self.SLUG}.html", committed)
        self.assertNotIn(f"{self.DEV_DIR}/appsec-assessment.yaml", committed)
        self.assertEqual(self.git("diff", "--cached", "--name-only"), "other.txt")
        self.assertEqual((run / suite.PUBLISHED_FILE).read_text(), sha + "\n")

    def test_a_feature_branch_gets_its_own_directory_with_data_only(self):
        run = self.run_of("20261206-100000", verification=True, branch="feature/x")
        _, count, dest = suite.publish_run(run, "juice-shop", "standard")
        self.assertEqual(dest, self.root / "results/juice-shop/standard/20261206-100000_feature+x_aaaaaaaa")
        self.assertEqual(sorted(p.name for p in dest.iterdir()), [
            f"appsec-assessment-{self.SLUG}.annotated.yaml", f"appsec-assessment-{self.SLUG}.yaml",
            f"console-{self.SLUG}.log", f"run-{self.SLUG}.json", f"run-verification-{self.SLUG}.json",
            f"verification-{self.SLUG}.yaml"])
        self.assertEqual(count, 6)

    def with_exports(self, run):
        names = [f"appsec-assessment-{self.SLUG}.pdf", f"appsec-assessment-{self.SLUG}.data-flow-F-001.svg"]
        (run / suite.EXPORT_DIR).mkdir()
        for name in names:
            (run / suite.EXPORT_DIR / name).write_text("export\n")
        manifest = suite.manifests(run, self.SLUG)[0]
        manifest.write_text(json.dumps({**json.loads(manifest.read_text()), "exports": names}))
        return names

    def test_the_exports_are_published_with_the_reports(self):
        run = self.run_of("20261206-100000")
        names = self.with_exports(run)
        with contextlib.redirect_stdout(io.StringIO()):
            _, count, dest = suite.publish_run(run, "juice-shop", "standard")
        self.assertEqual(count, 4 + 1 + 1 + 2)  # deliverables, console, manifest, exports
        pdf, svg = names
        self.assertEqual((dest / pdf).read_text(), "export\n")
        self.assertEqual((dest / suite.DIAGRAM_DIR / svg).read_text(), "export\n")
        self.assertFalse((dest / svg).exists())
        committed = self.git("show", "--name-only", "--format=", "HEAD").split()
        self.assertIn(str((dest / suite.DIAGRAM_DIR / svg).relative_to(self.root)), committed)

    def test_republishing_replaces_the_earlier_diagrams(self):
        run = self.run_of("20261206-100000")
        self.with_exports(run)
        with contextlib.redirect_stdout(io.StringIO()):
            _, _, dest = suite.publish_run(run, "juice-shop", "standard")
        stale = dest / suite.DIAGRAM_DIR / f"appsec-assessment-{self.SLUG}.abuse-case-AC-9.svg"
        stale.write_text("old\n")
        with contextlib.redirect_stdout(io.StringIO()):
            suite.publish_run(run, "juice-shop", "standard")
        self.assertFalse(stale.exists())

    def test_a_feature_branch_publishes_no_exports(self):
        run = self.run_of("20261206-100000", branch="feature/x")
        names = self.with_exports(run)
        _, _, dest = suite.publish_run(run, "juice-shop", "standard")
        for name in names:
            self.assertFalse((dest / name).exists())
        self.assertFalse((dest / suite.DIAGRAM_DIR).exists())

    def test_a_run_without_a_valid_branch_commit_or_time_is_not_published(self):
        for stamp, analyzer in (("20261206-100000", {"branch": "../x", "commit": "a" * 40}),
                                ("20261206-100000", {"branch": "dev", "commit": "a" * 8}),
                                ("20261206-100000", {"branch": "dev"}),
                                ("latest", {"branch": "dev", "commit": "a" * 40})):
            with self.subTest(stamp=stamp, analyzer=analyzer), self.assertRaises(ValueError):
                suite.result_dir("juice-shop", "standard", Path(stamp), analyzer)

    def test_the_same_files_again_make_no_commit(self):
        run = self.run_of("20261206-100000")
        suite.publish_run(run, "juice-shop", "standard")
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(suite.publish_run(run, "juice-shop", "standard")[0], "")
        self.assertEqual(self.git("rev-parse", "HEAD"), head)

    def test_a_new_assessment_keeps_the_runs_before_it(self):
        suite.publish_run(self.run_of("20261206-100000", verification=True), "juice-shop", "standard")
        suite.publish_run(self.run_of("20261206-110000"), "juice-shop", "standard")
        self.assertTrue((self.root / self.DEV_DIR / f"verification-{self.SLUG}.md").is_file())
        self.assertEqual(sorted(p.name for p in (self.results / "standard").iterdir()),
                         ["20261206-100000_dev_aaaaaaaa", "20261206-110000_dev_aaaaaaaa"])
        self.assertEqual(self.git("status", "--porcelain"), "?? .work/")

    def test_verify_only_publishes_into_the_directory_of_the_tested_assessment(self):
        suite.publish_run(self.run_of("20261206-100000"), "juice-shop", "standard")
        tested = f"{self.DEV_DIR}/appsec-assessment-{self.SLUG}.yaml"
        run = self.run_of("20261206-120000", assessment=False, verification=True, tested=tested)
        sha, count, dest = suite.publish_run(run, "juice-shop", "standard")
        self.assertEqual(dest, self.root / self.DEV_DIR)
        self.assertTrue((dest / f"verification-{self.SLUG}.md").is_file())
        self.assertTrue((dest / f"appsec-assessment-{self.SLUG}.yaml").is_file())
        self.assertEqual(sorted(p.name for p in (self.results / "standard").iterdir()),
                         ["20261206-100000_dev_aaaaaaaa"])
        self.assertRegex(self.git("log", "-1", "--format=%s"), r"^juice-shop standard verification \(main ")

    def test_a_verification_of_selected_findings_leaves_the_full_one_in_place(self):
        suite.publish_run(self.run_of("20261206-100000"), "juice-shop", "standard")
        tested = f"{self.DEV_DIR}/appsec-assessment-{self.SLUG}.yaml"
        full = self.run_of("20261206-120000", assessment=False, verification=True, tested=tested)
        suite.publish_run(full, "juice-shop", "standard")
        run = self.run_of("20261206-140000", assessment=False, verification=True, tested=tested)
        (run / "verification" / "verification.md").write_text("selected\n")
        manifest = suite.manifests(run, self.SLUG)[1]
        manifest.write_text(json.dumps({**json.loads(manifest.read_text()), "selection": "findings T-026,T-068"}))
        _, _, dest = suite.publish_run(run, "juice-shop", "standard")
        self.assertEqual(dest, self.root / self.DEV_DIR / "verify-20261206-140000")
        self.assertEqual((dest / f"verification-{self.SLUG}.md").read_text(), "selected\n")
        self.assertTrue((dest / f"run-verification-{self.SLUG}.json").is_file())
        self.assertEqual((dest.parent / f"verification-{self.SLUG}.md").read_text(), "report\n")
        self.assertEqual(sorted(p.name for p in (self.results / "standard").iterdir()),
                         ["20261206-100000_dev_aaaaaaaa"])
        self.assertRegex(self.git("log", "-1", "--format=%s"),
                         r"^juice-shop standard verification of findings T-026,T-068 \(main ")
        committed = self.git("show", "--name-only", "--format=", "HEAD").split()
        self.assertIn(str((dest / f"verification-{self.SLUG}.md").relative_to(self.root)), committed)

    def test_the_combined_report_goes_beside_the_assessment_and_never_stays_outdated(self):
        suite.publish_run(self.run_of("20261206-100000"), "juice-shop", "standard")
        tested = f"{self.DEV_DIR}/appsec-assessment-{self.SLUG}.yaml"
        combined = self.root / self.DEV_DIR / f"appsec-assessment-{self.SLUG}.combined.html"

        def publish(stamp, text=None, **changes):
            run = self.run_of(stamp, assessment=False, verification=True, tested=tested)
            manifest = suite.manifests(run, self.SLUG)[1]
            manifest.write_text(json.dumps({**json.loads(manifest.read_text()), **changes}))
            if text:
                (run / "verification" / suite.COMBINED_FILE).write_text(text)
            return suite.publish_run(run, "juice-shop", "standard")

        publish("20261206-120000", "both", selection="findings T-026")
        self.assertEqual(combined.read_text(), "both")
        self.assertIn(str(combined.relative_to(self.root)),
                      self.git("show", "--name-only", "--format=", "HEAD").split())
        # A trial of another verifier branch is no part of it and leaves it alone.
        publish("20261206-130000", "trial", verifier={"branch": "claude/x", "commit": "b" * 40,
                                                       "version": "v1", "mode": "local"})
        self.assertEqual(combined.read_text(), "both")
        # A run whose combined report failed: the old one would lack its results.
        publish("20261206-140000", selection="findings T-068")
        self.assertFalse(combined.exists())

    def test_a_verification_by_another_verifier_branch_leaves_the_full_one_in_place(self):
        """A measuring run of a verifier branch before its merge goes beside the reference, like a selection."""
        suite.publish_run(self.run_of("20261206-100000"), "juice-shop", "standard")
        tested = f"{self.DEV_DIR}/appsec-assessment-{self.SLUG}.yaml"
        suite.publish_run(self.run_of("20261206-120000", assessment=False, verification=True, tested=tested),
                          "juice-shop", "standard")
        run = self.run_of("20261206-140000", assessment=False, verification=True, tested=tested)
        (run / "verification" / "verification.md").write_text("trial\n")
        manifest = suite.manifests(run, self.SLUG)[1]
        data = json.loads(manifest.read_text())
        manifest.write_text(json.dumps({**data, "verifier": {**data["verifier"], "branch": "claude/x"}}))
        _, _, dest = suite.publish_run(run, "juice-shop", "standard")
        self.assertEqual(dest, self.root / self.DEV_DIR / "verify-20261206-140000")
        self.assertEqual((dest / f"verification-{self.SLUG}.md").read_text(), "trial\n")
        self.assertEqual((dest.parent / f"verification-{self.SLUG}.md").read_text(), "report\n")
        self.assertRegex(self.git("log", "-1", "--format=%s"), r"^juice-shop standard verification \(claude/x ")

    def test_a_verification_after_resume_publishes_the_assessment_of_the_run_before_it(self):
        self.run_of("20261206-100000", branch="feature/x")
        tested = f".work/runs/juice-shop/standard/20261206-100000/assessment/appsec-assessment-{self.SLUG}.yaml"
        run = self.run_of("20261206-120000", assessment=False, verification=True, tested=tested)
        _, _, dest = suite.publish_run(run, "juice-shop", "standard")
        self.assertEqual(dest, self.root / "results/juice-shop/standard/20261206-100000_feature+x_aaaaaaaa")
        self.assertTrue((dest / f"appsec-assessment-{self.SLUG}.yaml").is_file())
        self.assertTrue((dest / f"verification-{self.SLUG}.yaml").is_file())
        self.assertFalse((dest / f"appsec-assessment-{self.SLUG}.html").exists())

    def test_verify_only_refuses_an_assessment_outside_its_results_directory(self):
        suite.publish_run(self.run_of("20261206-100000"), "juice-shop", "standard")
        head = self.git("rev-parse", "HEAD")
        for tested in ("results/juice-shop/appsec-assessment-juice-shop-standard.yaml",
                       f"{self.DEV_DIR}/../../../../outside/appsec-assessment-{self.SLUG}.yaml",
                       f"results/juice-shop/quick/20261206-100000_dev_aaaaaaaa/appsec-assessment-{self.SLUG}.yaml",
                       "results/juice-shop/standard/20261206-090000_dev_aaaaaaaa/x.yaml",
                       f".work/runs/juice-shop/quick/20261206-100000/assessment/appsec-assessment-{self.SLUG}.yaml",
                       f".work/runs/juice-shop/standard/20261206-090000/assessment/appsec-assessment-{self.SLUG}.yaml",
                       None):
            with self.subTest(tested=tested):
                run = self.run_of(f"20261206-12000{len(str(tested)) % 10}", assessment=False,
                                  verification=True, tested=tested)
                with self.assertRaises(ValueError):
                    suite.publish_run(run, "juice-shop", "standard")
                shutil.rmtree(run)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertFalse((self.root / "outside").exists())

    def test_verify_only_takes_the_newest_assessment_of_the_analyzer_branch(self):
        self.assertIsNone(suite.published_assessment("juice-shop", "standard", "dev"))
        model = f"appsec-assessment-{self.SLUG}.yaml"
        old = suite.publish_run(self.run_of("20261206-100000"), "juice-shop", "standard")[2]
        new = suite.publish_run(self.run_of("20261206-110000"), "juice-shop", "standard")[2]
        feature = suite.publish_run(self.run_of("20261206-120000", branch="feature/x"),
                                    "juice-shop", "standard")[2]
        self.assertNotEqual(old, new)
        self.assertEqual(suite.published_assessment("juice-shop", "standard", "dev"), new / model)
        self.assertEqual(suite.published_assessment("juice-shop", "standard", "feature/x"), feature / model)
        self.assertIsNone(suite.published_assessment("juice-shop", "standard", "main"))

    def test_another_profile_gets_its_own_directory_and_names_it_in_the_commit(self):
        _, _, dest = suite.publish_run(self.run_of("20261206-100000", profile="codex"), "juice-shop", "standard")
        self.assertEqual(dest, self.root / (self.DEV_DIR + "_codex"))
        self.assertRegex(self.git("log", "-1", "--format=%s"), r"^juice-shop standard \(dev aaaaaaaa, codex\): ")

    def test_a_run_with_an_invalid_profile_is_not_published(self):
        for profile in ("../x", "Codex", "", None):
            with self.subTest(profile=profile), self.assertRaises(ValueError):
                suite.result_dir("juice-shop", "standard", Path("20261206-100000"),
                                 {"branch": "dev", "commit": "a" * 40}, profile)

    def test_verify_only_takes_the_newest_assessment_of_the_branch_and_profile(self):
        model = f"appsec-assessment-{self.SLUG}.yaml"
        claude = suite.publish_run(self.run_of("20261206-100000"), "juice-shop", "standard")[2]
        codex = suite.publish_run(self.run_of("20261206-110000", profile="codex"), "juice-shop", "standard")[2]
        self.assertEqual(suite.published_assessment("juice-shop", "standard", "dev"), claude / model)
        self.assertEqual(suite.published_assessment("juice-shop", "standard", "dev", "codex"), codex / model)
        self.assertIsNone(suite.published_assessment("juice-shop", "standard", "dev", "codex-cli"))

    def test_the_newest_complete_run_is_published(self):
        self.assertIsNone(suite.publishable_run("juice-shop", "standard"))
        complete = self.run_of("20261206-100000")
        self.run_of("20261206-110000", assessment=False)  # failed: no manifest
        (self.root / ".work/runs/juice-shop/standard/20261206-110000").mkdir(parents=True)
        self.assertEqual(suite.publishable_run("juice-shop", "standard"), complete)
        verified = self.run_of("20261206-120000", assessment=False, verification=True)
        self.assertEqual(suite.publishable_run("juice-shop", "standard"), verified)

    def main(self, *args):
        shutil.copyfile(ROOT / "suite.toml", self.root / "suite.toml")
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(sys, "argv", ["run-suite.py", *args]), \
                mock.patch.object(suite, "Suite") as runner, mock.patch.object(suite, "Verifier") as verifier, \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = suite.main()
            except SystemExit as exit:
                code = exit.code
        runner.assert_not_called()
        verifier.assert_not_called()
        return code, suite.ANSI.sub("", out.getvalue() + err.getvalue())

    def test_publish_runs_nothing_and_skips_what_it_published_before(self):
        code, out = self.main("--publish", "juice-shop", "dvwa")
        self.assertEqual(code, 0)
        self.assertRegex(out, r"juice-shop · standard  no complete run in \.work/runs/juice-shop/standard")
        run = self.run_of("20261206-100000")
        code, out = self.main("--publish", "juice-shop")
        self.assertEqual(code, 0)
        self.assertIn("(assessment) → results/juice-shop/standard/20261206-100000_dev_aaaaaaaa/", out)
        self.assertIn("committed " + self.git("rev-parse", "--short", "HEAD"), out)
        code, out = self.main("--publish", "juice-shop")
        self.assertIn(f"{run.relative_to(self.root)} published already", out)

    def test_commit_publishes_a_complete_scan_and_nothing_after_a_failure(self):
        shutil.copyfile(ROOT / "suite.toml", self.root / "suite.toml")
        run = self.run_of("20261206-100000")
        cases = (("skipped", "(no app in suite.toml)", True), ("failed", "(exit 1)", False))
        for status, detail, publishes in cases:
            with self.subTest(status), mock.patch.object(suite, "publish_run",
                                                         return_value=("abc1234", 4, self.root / "results")) as publish, \
                    mock.patch.object(sys, "argv", ["run-suite.py", "--commit", "--verify", "--local-verifier",
                                                    "webgoat"]), \
                    mock.patch.object(suite, "Suite") as runner, mock.patch.object(suite, "Verifier") as verifier, \
                    mock.patch.object(suite, "TOKEN_FILE", self.root / "no-token"), \
                    contextlib.redirect_stdout(io.StringIO()) as out:
                runner.return_value.run.return_value = suite.Outcome("webgoat", "standard", "complete", run_dir=run)
                verifier.return_value.run.return_value = suite.Outcome(
                    "webgoat", "standard", status, detail, kind="verification")
                suite.main()
                self.assertEqual(publish.called, publishes)
                self.assertEqual("committed abc1234" in suite.ANSI.sub("", out.getvalue()), publishes)

    def test_all_runs_publishes_every_complete_run_not_published_yet_oldest_first(self):
        self.assertIn("is published already", self.main("--publish", "--all-runs", "--depth", "all", "*")[1])
        first = self.run_of("20261206-100000")
        suite.publish_run(first, "juice-shop", "standard")
        self.run_of("20261206-110000", assessment=False)  # failed: no manifest
        (self.root / ".work/runs/juice-shop/standard/20261206-110000").mkdir(parents=True)
        older, newer = self.run_of("20261206-120000"), self.run_of("20261206-130000", branch="feature/x")
        self.assertEqual(suite.unpublished_runs("juice-shop", "standard"), [older, newer])
        code, out = self.main("--publish", "--all-runs", "--depth", "all", "*")
        self.assertEqual(code, 0)
        self.assertLess(out.index("20261206-120000_dev_aaaaaaaa"), out.index("20261206-130000_feature+x_aaaaaaaa"))
        self.assertNotIn("dvwa", out)  # scans without a run stay unmentioned
        self.assertEqual(int(self.git("rev-list", "--count", "HEAD")), 4)  # start + 3 runs
        code, out = self.main("--publish", "--all-runs", "--depth", "all", "*")
        self.assertIn("Every complete run in .work/runs/ is published already.", out)

    def test_all_runs_goes_with_publish_only(self):
        code, out = self.main("--all-runs", "juice-shop")
        self.assertEqual(code, 2)
        self.assertIn("--all-runs goes with --publish", out)

    def test_publish_takes_only_targets_and_depths(self):
        for option in ("--verify", "--commit", "--dry-run", "--container", "--resume"):
            with self.subTest(option):
                code, out = self.main("--publish", option, "juice-shop")
                self.assertEqual(code, 2)
                self.assertIn("--publish runs nothing", out)


class Review(unittest.TestCase):
    """--review opens appsec-analyzer review on the newest complete assessment and runs nothing else."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for patch in (mock.patch.object(suite, "ROOT", self.root),
                      mock.patch.object(suite, "WORK", self.root / ".work")):
            patch.start()
            self.addCleanup(patch.stop)
        shutil.copyfile(ROOT / "suite.toml", self.root / "suite.toml")
        self.runs = self.root / ".work" / "runs" / "juice-shop" / "standard"

    def run_of(self, stamp, complete=True, branch="dev", verified=False):
        run = self.runs / stamp
        (run / "assessment").mkdir(parents=True)
        (run / suite.BRANCH_FILE).write_text(branch + "\n")
        if complete:
            suite.manifests(run, "juice-shop-standard")[0].write_text("{}")
        if verified:
            (run / "verification").mkdir()
            (run / "verification" / suite.EVIDENCE_FILE).write_text("{}")
        return run

    def main(self, *args):
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["run-suite.py", *args]), \
                mock.patch.object(suite, "Suite") as runner, mock.patch.object(suite, "Verifier") as verifier, \
                mock.patch.object(suite.subprocess, "run", return_value=mock.Mock(returncode=0)) as run, \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                code = suite.main()
            except SystemExit as exit:
                code = exit.code
        runner.assert_not_called()
        verifier.assert_not_called()
        return code, suite.ANSI.sub("", out.getvalue()), run

    def test_the_newest_complete_assessment_opens_from_the_clone_of_its_branch(self):
        (self.root / ".work" / "analyzer" / "main" / ".git").mkdir(parents=True)
        self.run_of("20261206-100000", branch="dev")
        newest = self.run_of("20261206-110000", branch="main", verified=True)
        self.run_of("20261206-120000", complete=False)  # interrupted: no manifest
        code, out, run = self.main("--review", "juice-shop")
        self.assertEqual(code, 0)
        command = run.call_args.args[0]
        self.assertEqual(command[-5:], ["appsec_analyzer", "review", str(newest / "assessment"),
                                        "--with", "claude"])
        self.assertEqual(run.call_args.kwargs["env"]["PYTHONPATH"], str(self.root / ".work/analyzer/main"))
        self.assertIn(f"verification/{suite.EVIDENCE_FILE}", out)

    def test_a_feature_branch_run_opens_from_its_own_clone(self):
        (self.root / ".work" / "analyzer" / "feature+x" / ".git").mkdir(parents=True)
        self.run_of("20261206-100000", branch="feature/x")
        code, out, run = self.main("--review", "juice-shop")
        self.assertEqual(code, 0)
        self.assertEqual(run.call_args.kwargs["env"]["PYTHONPATH"], str(self.root / ".work/analyzer/feature+x"))

    def test_without_a_complete_assessment_nothing_starts(self):
        self.run_of("20261206-100000", complete=False)
        code, out, run = self.main("--review", "juice-shop")
        self.assertEqual(code, 1)
        self.assertIn("No complete assessment", out)
        run.assert_not_called()

    def test_without_the_analyzer_clone_nothing_starts(self):
        self.run_of("20261206-100000")
        code, out, run = self.main("--review", "juice-shop")
        self.assertEqual(code, 1)
        self.assertIn("analyzer clone", out)
        run.assert_not_called()

    def test_review_takes_one_scan_and_no_run_options(self):
        cases = (("--verify", "juice-shop"), ("--container", "juice-shop"), ("--publish", "juice-shop"),
                 ("juice-shop", "dvwa"), ("--depth", "all", "juice-shop"))
        for args in cases:
            with self.subTest(args):
                code, out, run = self.main("--review", *args)
                self.assertEqual(code, 2)
                self.assertIn("--review", out)
                run.assert_not_called()


class VerifyTheRunsAssessment(unittest.TestCase):
    """--verify tests the assessment of its own run, --verify-only the one in results/."""

    def test_the_verifier_reads_and_mounts_the_assessment_of_its_run(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        run = Path(tmp.name) / "run"
        model = run / "assessment" / "appsec-assessment-juice-shop-standard.yaml"
        model.parent.mkdir(parents=True)
        model.write_text("meta: {}\n")
        verifier = suite.Verifier.__new__(suite.Verifier)
        verifier.suite = suite.load_suite()
        app = mock.Mock()
        app.check.return_value = "stop here"
        with mock.patch.object(suite, "scanned_commit", return_value=("", "")) as scanned, \
                contextlib.redirect_stdout(io.StringIO()):
            outcome = verifier.run("juice-shop", "standard", False,
                                   suite.Steps([("Source", ""), ("App", "")]), app, run)
        scanned.assert_called_once_with(model)
        self.assertEqual(outcome.detail, "(compose file)")

    def test_without_a_run_the_published_assessment_counts(self):
        verifier = suite.Verifier.__new__(suite.Verifier)
        verifier.suite = suite.load_suite()
        with mock.patch.object(suite, "RESULTS", Path("/nonexistent")), \
                contextlib.redirect_stdout(io.StringIO()):
            outcome = verifier.run("juice-shop", "standard", False, suite.Steps([("Source", "")]))
        self.assertEqual(outcome.detail, "(no assessment)")

    def test_the_published_assessment_names_the_analyzer_that_made_it(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        results = Path(tmp.name)
        manifest = results / "run-juice-shop-standard.json"
        manifest.write_text(json.dumps({"analyzer": {"branch": "dev", "commit": "743fa22356638b7b"}}))
        self.assertEqual(suite.assessment_analyzer(results, "juice-shop-standard"), "dev 743fa223")
        manifest.write_text("{not json")
        self.assertEqual(suite.assessment_analyzer(results, "juice-shop-standard"), "")
        manifest.unlink()
        self.assertEqual(suite.assessment_analyzer(results, "juice-shop-standard"), "")


class ReviewContext(unittest.TestCase):
    """After a verification: appsec-verifier export and the review context of the analyzer's workflow runner."""

    ASSESSMENT = "threats:\n- id: T-001\n  title: one\n- id: T-002\n  title: two\n"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.outdir = Path(tmp.name) / "verification"
        self.outdir.mkdir()
        self.assessment = Path(tmp.name) / "appsec-assessment-juice-shop-standard.yaml"
        self.assessment.write_text(self.ASSESSMENT)
        self.digest = suite.hashlib.sha256(self.ASSESSMENT.encode()).hexdigest()
        self.verifier = suite.Verifier.__new__(suite.Verifier)
        self.verifier.local, self.verifier.venv = False, None
        self.verifier.user, self.verifier.image = "1000:1000", "appsec-verifier-suite:abc"

    def export(self, rows, **meta):
        document = {"meta": {"schema_version": 1, "source_assessment_sha256": self.digest,
                             "target": {"base_url": "http://user@app:3000/path?q=1", "environment": "local",
                                        "build_match": "match"}, **meta},
                    "annotations": rows}
        return json.dumps(document) if not isinstance(rows, str) else rows

    def run_export(self, text, returncode=0):
        def fake(command, **kwargs):
            if text is not None:
                (self.outdir / suite.EXPORT_FILE).write_text(text)
            return subprocess.CompletedProcess(command, returncode, "", "export failed")

        with mock.patch.object(suite.subprocess, "run", side_effect=fake) as run, \
                contextlib.redirect_stdout(io.StringIO()):
            result = self.verifier.review_context(self.outdir, self.assessment)
        return result, run.call_args.args[0]

    def test_the_verdicts_become_review_context_of_the_assessment(self):
        rows = [{"finding_id": "T-1", "verdict": "confirmed"},
                {"finding_id": "T-002", "verdict": "not-reproducible", "retained": True}]
        result, command = self.run_export(self.export(rows))
        self.assertEqual(result, "")
        evidence = json.loads((self.outdir / suite.EVIDENCE_FILE).read_text())
        self.assertEqual(evidence["assessment_sha256"], self.digest)
        # Only the origin of the tested URL, no user name, path or query.
        self.assertEqual(evidence["target"], {"build_match": "match", "environment": "local",
                                              "origin": "http://app:3000"})
        self.assertEqual(evidence["annotations"], [
            {"finding_id": "T-001", "verdict": "confirmed", "tested_build_match": "match", "retained": False},
            # A retained verdict comes from an older run and does not take this run's build match.
            {"finding_id": "T-002", "verdict": "not-reproducible", "tested_build_match": "unknown",
             "retained": True}])
        # Export contacts nothing: no network, the image's rights as for verify.
        self.assertEqual(command[command.index("--network") + 1], "none")
        self.assertIn("no-new-privileges", command)
        self.assertEqual(command[-5:], ["export", "--verification", "verification.yaml",
                                        "--output", suite.EXPORT_FILE])

    def test_an_export_that_does_not_fit_leaves_no_review_context(self):
        ok = {"finding_id": "T-001", "verdict": "confirmed"}
        cases = {
            "checksum": self.export([ok], source_assessment_sha256="0" * 64),
            "outside the assessment": self.export([{"finding_id": "T-099", "verdict": "confirmed"}]),
            "unsupported verdict": self.export([{"finding_id": "T-001", "verdict": "pwned"}]),
            "invalid finding ID": self.export([{"finding_id": "../T-001", "verdict": "confirmed"}]),
            "build metadata": self.export([{**ok, "retained": "yes"}]),
            "duplicate JSON key": '{"meta": {}, "meta": {}}',
            "at most": self.export([ok], schema_version=2),
            "4 MiB": " " * (suite.EXPORT_LIMIT + 1),
            "no review context": "{not json",
        }
        for reason, text in cases.items():
            with self.subTest(reason):
                result, _ = self.run_export(text)
                self.assertIn(reason, result)
                self.assertFalse((self.outdir / suite.EVIDENCE_FILE).exists())

    def test_a_failed_export_is_named_and_the_verification_still_counts(self):
        result, _ = self.run_export(None, returncode=2)
        self.assertIn("appsec-verifier export failed", result)
        self.assertFalse((self.outdir / suite.EVIDENCE_FILE).exists())

    def test_the_local_verifier_exports_from_its_venv(self):
        self.verifier.local, self.verifier.venv = True, Path("/venv")
        _, command = self.run_export(self.export([]))
        self.assertEqual(command[0], "/venv/bin/appsec-verifier")

    def run_analysis(self, results):
        """results: (returncode, stdout) per call of analyze-run, in order."""
        calls, pending = [], list(results)

        def fake(command, **kwargs):
            calls.append(command)
            code, out = pending.pop(0)
            return subprocess.CompletedProcess(command, code, out, "unrecognized arguments: --reasons")

        with mock.patch.object(suite.subprocess, "run", side_effect=fake), \
                contextlib.redirect_stdout(io.StringIO()):
            return self.verifier.analysis(self.outdir), calls

    def test_the_run_analysis_is_saved_with_the_reasons_of_refused_steps(self):
        result, (command,) = self.run_analysis([(0, "Agent events  1 tool refusals\n")])
        self.assertEqual(result, "")
        self.assertEqual((self.outdir / suite.ANALYSIS_FILE).read_text(), "Agent events  1 tool refusals\n")
        # The analysis contacts nothing and only reads the run's files.
        self.assertEqual(command[command.index("--network") + 1], "none")
        self.assertIn(f"{self.outdir}:{self.outdir}:ro", command)
        self.assertEqual(command[-3:], ["analyze-run", ".", "--reasons"])

    def test_a_verifier_without_the_reasons_option_gets_the_analysis_without_them(self):
        result, calls = self.run_analysis([(2, ""), (0, "Agent events unavailable\n")])
        self.assertEqual(result, "")
        self.assertEqual([c[-2:] for c in calls], [[".", "--reasons"], ["analyze-run", "."]])
        self.assertTrue((self.outdir / suite.ANALYSIS_FILE).is_file())

    def test_a_failed_or_oversized_analysis_is_named_and_leaves_no_file(self):
        for results, reason in (([(2, ""), (2, "")], "analyze-run failed"),
                                ([(0, ""), (0, "  ")], "analyze-run failed"),      # printed nothing
                                ([(0, "x" * (suite.ANALYSIS_LIMIT + 1))], "larger than 1 MiB")):
            with self.subTest(reason):
                result, _ = self.run_analysis(results)
                self.assertIn(reason, result)
                self.assertFalse((self.outdir / suite.ANALYSIS_FILE).exists())

    def test_the_local_verifier_analyzes_from_its_venv(self):
        self.verifier.local, self.verifier.venv = True, Path("/venv")
        _, (command,) = self.run_analysis([(0, "ok\n")])
        self.assertEqual(command, ["/venv/bin/appsec-verifier", "analyze-run", ".", "--reasons"])

    def run_combined(self, branch="main", selection="findings T-001", published=True, page=True, returncode=0):
        slug = "juice-shop-standard"
        suite.manifests(self.outdir.parent, slug)[1].write_text(
            json.dumps({"verifier": {"branch": branch}, "selection": selection}))
        # Results of their own: in setUp the assessment lies above the run directory.
        results = self.outdir.parent / "results"
        results.mkdir(exist_ok=True)
        assessment = results / self.assessment.name
        for path, wanted in ((results / f"run-verification-{slug}.json", published),
                             (assessment.with_suffix(".html"), page)):
            path.write_text("{}") if wanted else path.unlink(missing_ok=True)
        done = subprocess.CompletedProcess([], returncode, "", "ValueError: no place")
        with mock.patch.object(suite.subprocess, "run", return_value=done) as run:
            return self.verifier.combined(self.outdir, assessment, slug), run

    def test_the_combined_report_is_written_without_network_or_write_access_to_results(self):
        result, run = self.run_combined()
        command = run.call_args.args[0]
        results = self.outdir.parent / "results"
        self.assertEqual(result, "")
        self.assertEqual(command[command.index("--network") + 1], "none")
        self.assertIn(f"{results}:{results}:ro", command)
        self.assertEqual(command[-2:], ["--run-name", f"verify-{self.outdir.parent.name}"])
        self.assertEqual(self.run_combined(selection=None)[1].call_args.args[0][-1], ".")

    def test_the_local_verifier_combines_with_the_python_of_its_venv(self):
        self.verifier.local, self.verifier.venv = True, Path("/venv")
        self.assertEqual(self.run_combined()[1].call_args.args[0][:2],
                         ["/venv/bin/python", str(suite.COMBINE_SCRIPT)])

    def test_a_run_of_verifier_dev_is_combined_as_one_of_main(self):
        for branch in ("dev", "dev-0.3"):
            self.run_combined(branch=branch)[1].assert_called_once()

    def test_the_development_branch_of_a_version_counts_as_dev_and_a_feature_branch_does_not(self):
        for branch in ("main", "dev", "dev-0.3", "dev-1.10"):
            self.assertTrue(suite.FULL_BRANCH.fullmatch(branch), branch)
        for branch in ("dev-x", "dev-0.3-fix", "feature/dev-0.3", "development", ""):
            self.assertFalse(suite.FULL_BRANCH.fullmatch(branch), branch)
        # combine-verifications.py keeps its own copy.
        self.assertIn(f'FULL_VERIFIER_BRANCH = re.compile(r"{suite.FULL_BRANCH.pattern}")',
                      suite.COMBINE_SCRIPT.read_text())

    def test_no_combined_report_for_a_trial_a_first_verification_or_without_the_html_report(self):
        for case in ({"branch": "claude/x"}, {"published": False}, {"page": False}):
            with self.subTest(case):
                result, run = self.run_combined(**case)
                self.assertEqual(result, "")
                run.assert_not_called()

    def test_a_failed_combined_report_is_named(self):
        self.assertIn("no place", self.run_combined(returncode=1)[0])

    def test_both_files_are_published_with_the_slug(self):
        for name in (*suite.VERIFIER_FILES, suite.EXPORT_FILE, suite.EVIDENCE_FILE):
            (self.outdir / name).write_text("x")
        dest = self.outdir.parent / "results"
        written = suite.publish_verification(self.outdir, dest, "juice-shop-standard")
        self.assertIn("verification-juice-shop-standard.analyzer.json", written)
        self.assertIn("verification-juice-shop-standard.review-evidence.json", written)
        self.assertIn("verification-juice-shop-standard.analysis.txt", written)


class LocalVerifier(unittest.TestCase):
    """--local-verifier: a venv on this machine, the app's port on 127.0.0.1 only, this machine's login."""

    CFG = {"compose": "apps/juice-shop/compose.yaml", "service": "app", "port": 3000}

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        for patch in (mock.patch.object(suite, "WORK", self.work), mock.patch.dict(os.environ)):
            patch.start()
            self.addCleanup(patch.stop)
        for name in suite.CREDENTIALS:
            os.environ.pop(name, None)

    def main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        outcome = suite.Outcome("juice-shop", "standard", "dry run", kind="verification")
        with mock.patch.object(sys, "argv", ["run-suite.py", *args]), \
                mock.patch.object(suite, "TOKEN_FILE", self.work / "no-token"), \
                mock.patch.object(suite, "Verifier") as verifier, mock.patch.object(suite, "App") as app, \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            verifier.return_value.run.return_value = outcome
            try:
                code = suite.main()
            except SystemExit as exit:
                code = exit.code
        return code, verifier, app, out.getvalue() + err.getvalue()

    def test_it_needs_no_token_and_publishes_the_port(self):
        code, verifier, app, out = self.main("--verify-only", "--dry-run", "--local-verifier", "juice-shop")
        self.assertEqual(code, 0)
        self.assertNotIn("Credentials", out)
        self.assertTrue(verifier.call_args.args[3])
        self.assertTrue(app.call_args.args[2])
        self.assertIn("port published on 127.0.0.1 only", out)
        self.assertIn("out-of-band findings", out)

    def test_the_container_verifier_still_needs_a_token(self):
        code, verifier, _, out = self.main("--verify-only", "--dry-run", "juice-shop")
        self.assertEqual(code, 2)
        verifier.assert_not_called()
        self.assertIn("no images", out)

    def test_verifier_checkout_replaces_the_one_in_suite_toml(self):
        code, verifier, _, _ = self.main("--verify-only", "--dry-run", "--local-verifier",
                                         "--verifier-checkout", "/elsewhere/verifier", "juice-shop")
        self.assertEqual(code, 0)
        self.assertEqual(verifier.call_args.args[0]["verifier"]["checkout"], "/elsewhere/verifier")

    def test_it_needs_a_verifier_run(self):
        code, verifier, _, out = self.main("--local-verifier", "juice-shop")
        self.assertEqual(code, 2)
        verifier.assert_not_called()
        self.assertIn("--local-verifier needs --verify or --verify-only", out)

    def test_the_port_is_published_on_loopback_only_and_checked_without_it(self):
        app = suite.App("juice-shop", self.CFG, publish=True)
        override = Path(app.compose[app.compose.index("--file", 4) + 1])
        self.assertEqual(json.loads(override.read_text()),
                         {"services": {"app": {"ports": ["127.0.0.1::3000"]}}})
        config = mock.Mock(stdout=json.dumps({"services": {"app": {}}}))
        with mock.patch.object(suite, "docker", return_value=config) as docker:
            self.assertEqual(app.check(), "")
        self.assertNotIn(str(override), docker.call_args.args)
        self.assertNotIn("--file", suite.App("juice-shop", self.CFG).compose[4:])

    def test_the_url_takes_the_published_port(self):
        app = suite.App("juice-shop", self.CFG, publish=True)
        info = {"Config": {"Image": "img", "Labels": {}}, "NetworkSettings": {"Networks": {"net": {}}}}
        answers = {"ps": "abc\n", "inspect": json.dumps(info), "port": "127.0.0.1:49153\n"}

        def docker(*args):
            return mock.Mock(stdout=next((v for k, v in answers.items() if k in args), ""))

        with mock.patch.object(suite, "docker", side_effect=docker), mock.patch.object(app, "down"):
            app.up()
        self.assertEqual(app.url, "http://127.0.0.1:49153")

    def test_probe_and_verifier_run_on_this_machine(self):
        verifier = suite.Verifier.__new__(suite.Verifier)
        verifier.local, verifier.venv = True, Path("/venv")
        self.assertEqual(verifier.command(["verify"], mock.Mock(), [(Path("/r"), True)], []),
                         ["/venv/bin/appsec-verifier", "verify"])
        with mock.patch.object(suite, "checked") as checked:
            suite.App("juice-shop", self.CFG).probe(verifier, "wait", "http://127.0.0.1:1/", "300")
        self.assertEqual(checked.call_args.args[:3], (sys.executable, "-I", str(suite.APPS / "probe.py")))

    def test_the_venv_installs_hash_checked_once_per_commit(self):
        def checked_side_effect(*command):
            if command[1:3] == ("-m", "venv"):
                Path(command[3]).mkdir(parents=True)

        with mock.patch.object(suite, "checked", side_effect=checked_side_effect) as checked, \
                mock.patch.object(suite, "git") as git:
            venv = suite.prepare_venv(Path("/clone"), "a" * 40)
            commands = [call.args for call in checked.call_args_list]
            self.assertIn("--require-hashes", commands[1])
            self.assertIn("/clone/requirements.lock", commands[1])
            self.assertEqual(commands[2][-3:], ("--no-deps", "--no-build-isolation", "/clone"))
            git.assert_called_once_with("clean", "-ffdxq", cwd=Path("/clone"))
            checked.reset_mock()
            self.assertEqual(suite.prepare_venv(Path("/clone"), "a" * 40), venv)
            checked.assert_not_called()


class VerifierInTheAnalyzerRepository(unittest.TestCase):
    """The verifier is verifier/ in the analyzer's repository; older branches are in its former one."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.checkout = self.root / "analyzer"
        (self.checkout / "verifier").mkdir(parents=True)
        self.git("init", "--quiet", "--initial-branch", "old")
        self.git("commit", "--quiet", "--allow-empty", "-m", "before the move")
        self.git("checkout", "--quiet", "-b", "feature/new")
        for name in ("setup.py", "Dockerfile", "requirements.lock"):
            (self.checkout / "verifier" / name).write_text("")
        self.git("add", "--all")
        self.git("commit", "--quiet", "-m", "move")
        self.cfg = {"checkout": str(self.checkout), "former_checkout": "/former"}

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.test", "-c", "commit.gpgsign=false",
                        *args], cwd=self.checkout, check=True)

    def test_the_branch_decides_which_checkout_is_used(self):
        self.assertEqual(suite.verifier_checkout(self.cfg, "feature/new"), str(self.checkout))
        self.assertEqual(suite.verifier_checkout(self.cfg, "old"), "/former")
        self.assertEqual(suite.verifier_checkout(self.cfg, "only-in-the-former-one"), "/former")
        # --verifier-checkout names the checkout: nothing else is looked at.
        self.assertEqual(suite.verifier_checkout({"checkout": "/named"}, "old"), "/named")

    def test_image_and_venv_are_built_from_the_directory_of_the_verifier(self):
        root = suite.verifier_root(self.checkout)
        self.assertEqual(root, self.checkout / "verifier")
        self.assertEqual(suite.verifier_root(Path("/clone")), Path("/clone"))
        with mock.patch.object(suite, "docker") as docker, \
                mock.patch.object(suite.subprocess, "run", return_value=mock.Mock(returncode=1)):
            suite.build_image(self.checkout, "a" * 40, "v", root)
            suite.build_image(Path("/clone"), "b" * 40, "v")
        # The context stays the whole clone: the Dockerfile reads the version from its Git directory.
        self.assertEqual(docker.call_args_list[0].args[-3:], ("--file", str(root / "Dockerfile"), str(self.checkout)))
        self.assertEqual(docker.call_args_list[1].args[-3:], ("--file", "/clone/Dockerfile", "/clone"))

        def checked(*command):
            if command[1:3] == ("-m", "venv"):
                Path(command[3]).mkdir(parents=True)

        with mock.patch.object(suite, "WORK", self.root / "work"), mock.patch.object(suite, "git"), \
                mock.patch.object(suite, "checked", side_effect=checked) as calls:
            suite.prepare_venv(self.checkout, "a" * 40)
        self.assertIn(str(root / "requirements.lock"), calls.call_args_list[1].args)
        self.assertEqual(calls.call_args_list[2].args[-1], str(root))


if __name__ == "__main__":
    unittest.main()


PAUSE_STOP = "\x1b[33m⏸ Assessment paused as requested after phase 4/8 Controls\x1b[0m\n" \
    "  Status       finished steps are kept\n" \
    "  Used         USD 1.37 of 12.00 used at API prices; a call still running is not counted\n" \
    "  Continue     run the same command again with --resume\n"
BUDGET_STOP = "⏸ Assessment paused\n  Reason       budget exhausted\n" \
    "  Used         USD 12.00 of 12.00 used at API prices\n"


class PauseAfter(unittest.TestCase):
    """--pause-after: a run that stops where it was asked (exit 4) passes; any other stop fails."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        patch = mock.patch.object(suite, "WORK", Path(tmp.name))
        patch.start()
        self.addCleanup(patch.stop)
        self.runner = suite.Suite.__new__(suite.Suite)
        self.runner.suite = suite.load_suite()
        self.runner.cfg, self.runner.branch, self.runner.image = self.runner.suite["analyzer"], "dev", None
        self.runner.profile = "claude"
        self.runner.clone, self.runner.env, self.runner.rerun = Path("/clone"), {}, "./run-suite.py"

    def run_with(self, code, console, pause_after="controls", quiet=False):
        """The analyzer writes console as its console.log and ends with code."""
        calls = []

        def popen(command, **kwargs):
            calls.append((command, kwargs))
            outdir = Path(command[command.index("--output") + 1])
            outdir.mkdir(parents=True, exist_ok=True)
            (outdir / "console.log").write_text(console)
            if kwargs.get("stdout"):
                kwargs["stdout"].write(console)
            proc = mock.Mock()
            proc.wait.return_value = code
            return proc

        with mock.patch.object(suite.subprocess, "Popen", side_effect=popen), \
                contextlib.redirect_stdout(io.StringIO()):
            outcome = self.runner.run("juice-shop", "quick", False, False, suite.SilentSteps([]),
                                      pause_after=pause_after, quiet=quiet)
        return outcome, calls

    def test_a_pause_at_the_asked_phase_passes_with_its_cost(self):
        outcome, [(command, _)] = self.run_with(4, "12:00:00  start\n" + PAUSE_STOP)
        self.assertEqual((outcome.status, outcome.ok), ("paused", True))
        self.assertEqual(outcome.detail, "after phase 4/8 Controls")
        self.assertEqual(outcome.cost, "USD 1.37")
        self.assertEqual(command[command.index("--pause-after") + 1], "controls")
        self.assertNotIn("--progress-file", command)

    def test_a_budget_stop_or_a_failure_fails(self):
        for code, console in ((3, BUDGET_STOP), (1, "✗ Assessment failed\n"), (2, "usage: …\n")):
            with self.subTest(code=code):
                outcome, _ = self.run_with(code, console)
                self.assertEqual((outcome.status, outcome.ok), ("failed", False))
                self.assertEqual(outcome.detail, f"(exit {code})")

    def test_a_crash_names_its_signal_and_that_the_analyzer_left_no_stop_message(self):
        outcome, _ = self.run_with(139, "12:00:00  1/7 Reconnaissance\n")
        self.assertEqual((outcome.status, outcome.detail), ("failed", "(exit 139 · SIGSEGV, no stop message)"))

    def test_a_scan_past_its_minutes_is_stopped_and_shows_as_timed_out(self):
        with mock.patch.object(suite, "watch", return_value=(130, True)) as watched:
            outcome, _ = self.run_with(130, "12:00:00  1/7 Reconnaissance\n")
        self.assertEqual((outcome.status, outcome.ok), ("timed out", False))
        self.assertEqual(outcome.detail, "(still running after 60 minutes; stopped)")
        self.assertEqual(watched.call_args.args[1], 60 * 60)  # [minutes] quick in suite.toml

    def test_the_phase_name_when_the_console_does_not_tell_it(self):
        outcome, _ = self.run_with(4, "")
        self.assertEqual((outcome.status, outcome.detail), ("paused", "after controls"))

    def test_without_pause_after_exit_4_fails(self):
        outcome, [(command, _)] = self.run_with(4, PAUSE_STOP, pause_after=None)
        self.assertEqual(outcome.status, "failed")
        self.assertNotIn("--pause-after", command)

    def test_quiet_sends_the_output_and_the_progress_into_the_run(self):
        outcome, [(command, kwargs)] = self.run_with(4, PAUSE_STOP, quiet=True)
        self.assertEqual(Path(command[command.index("--progress-file") + 1]),
                         outcome.run_dir / suite.PROGRESS_FILE)
        self.assertEqual(kwargs["stderr"], suite.subprocess.STDOUT)
        self.assertIn("paused as requested after phase 4/8", (outcome.run_dir / suite.OUTPUT_FILE).read_text())

    def test_it_applies_to_assessments_only(self):
        for args in (["--compact", "--verify"], ["--pause-after", "controls", "--verify-only"],
                     ["--pause-after", "controls", "--dry-run"], ["--pause-after", "4"]):
            with self.subTest(args=args), mock.patch.object(sys, "argv", ["run-suite.py", *args]), \
                    contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                suite.main()


class Profile(unittest.TestCase):
    """--profile: the analyzer's model profile, its credentials in the container and nothing more."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        for patch in (mock.patch.object(suite, "WORK", self.work), mock.patch.dict(os.environ)):
            patch.start()
            self.addCleanup(patch.stop)
        for name in (*suite.CREDENTIALS, "OPENAI_API_KEY"):
            os.environ.pop(name, None)

    def main(self, *args):
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["run-suite.py", *args]), \
                mock.patch.object(suite, "TOKEN_FILE", self.work / "no-token"), \
                mock.patch.object(suite, "Suite") as runner, mock.patch.object(suite, "Verifier"), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            runner.return_value.rerun = "./run-suite.py"
            runner.return_value.run.return_value = suite.Outcome("juice-shop", "quick", "dry run")
            try:
                code = suite.main()
            except SystemExit as exit:
                code = exit.code
        return code, runner, suite.ANSI.sub("", out.getvalue())

    def test_the_profile_goes_to_the_analyzer(self):
        code, runner, out = self.main("--dry-run", "--profile", "codex-cli", "--depth", "quick", "juice-shop")
        self.assertEqual(code, 0)
        self.assertEqual(runner.call_args.args[4], "codex-cli")
        self.assertIn("profile codex-cli", out)

    def test_without_it_the_profile_of_suite_toml_counts(self):
        code, runner, _ = self.main("--dry-run", "--depth", "quick", "juice-shop")
        self.assertEqual(code, 0)
        self.assertEqual(runner.call_args.args[4], suite.load_suite()["analyzer"]["profile"])

    def test_a_cli_profile_does_not_run_in_the_container(self):
        for profile in ("codex-cli", "copilot-cli"):
            with self.subTest(profile=profile):
                code, runner, out = self.main("--container", "--profile", profile, "juice-shop")
                self.assertEqual(code, 2)
                runner.assert_not_called()
                self.assertIn("leave out --container", out)

    def test_codex_in_the_container_needs_its_key_and_no_claude_token(self):
        os.environ["ANTHROPIC_API_KEY"] = "synthetic-anthropic-not-valid"
        code, runner, out = self.main("--container", "--dry-run", "--profile", "codex", "juice-shop")
        self.assertEqual(code, 2)
        runner.assert_not_called()
        self.assertIn("needs OPENAI_API_KEY", out)
        os.environ["OPENAI_API_KEY"] = "synthetic-openai-not-valid"
        code, _, out = self.main("--container", "--dry-run", "--profile", "codex", "juice-shop")
        self.assertEqual(code, 0)
        self.assertIn("OPENAI_API_KEY from the environment", out)
        self.assertNotIn("synthetic", out)

    def test_the_container_gets_only_the_key_of_its_profile(self):
        os.environ.update(ANTHROPIC_API_KEY="synthetic-a", CLAUDE_CODE_OAUTH_TOKEN="synthetic-c",
                          OPENAI_API_KEY="synthetic-o")
        runner = suite.Suite.__new__(suite.Suite)  # no clone, no image build
        runner.cfg, runner.image, runner.user = {"python": "python3"}, "img", "1000:0"
        for profile, given in (("codex", ["--env=OPENAI_API_KEY"]),
                               ("claude", ["--env=ANTHROPIC_API_KEY", "--env=CLAUDE_CODE_OAUTH_TOKEN"])):
            with self.subTest(profile=profile):
                runner.profile = profile
                command = runner.command(["assess"])
                self.assertEqual([part for part in command
                                  if part.startswith("--env=") and part != "--env=TZ"], given)
                self.assertFalse(any("synthetic" in part for part in command))

    def test_a_profile_name_is_checked(self):
        for name in ("../x", "Codex", "codex;id", "-x"):
            with self.subTest(name=name):
                self.assertEqual(self.main("--profile", name, "juice-shop")[0], 2)


class Budget(unittest.TestCase):
    def test_budget_replaces_the_one_in_suite_toml_for_every_scan(self):
        out = io.StringIO()
        argv = ["run-suite.py", "--compact", "--budget", "40", "--depth", "thorough", "juice-shop", "dvwa"]
        with mock.patch.object(sys, "argv", argv), mock.patch.object(suite, "Suite") as runner, \
                mock.patch.object(suite, "run_compact", return_value=0), contextlib.redirect_stdout(out):
            runner.return_value.rerun = "./run-suite.py"
            suite.main()
        self.assertRegex(suite.ANSI.sub("", out.getvalue()), r"Depth\s+thorough · budget USD 40 per app\n")
        loaded = runner.call_args.args[0]
        self.assertEqual(suite.budget(loaded, "juice-shop", "thorough"), 40)  # 50 in suite.toml

    def test_it_takes_an_amount_above_0(self):
        with mock.patch.object(sys, "argv", ["run-suite.py", "--budget", "0"]), \
                contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            suite.main()


class VerifyMinutes(unittest.TestCase):
    def test_without_the_option_the_verifier_keeps_its_own_limits(self):
        self.assertEqual(suite.verify_limits({}), [])

    def test_suite_toml_sets_the_time_by_depth_and_the_option_replaces_it(self):
        loaded = suite.load_suite()
        self.assertEqual([suite.verify_minutes(loaded, depth) for depth in ("quick", "standard", "thorough")],
                         [60, 120, 180])
        self.assertEqual(suite.verify_limits(loaded, "standard"), ["--max-duration", "7200", "--max-calls", "2000"])
        loaded["verify_minutes"] = 20
        self.assertEqual(suite.verify_limits(loaded, "thorough"), ["--max-duration", "1200"])

    def test_the_workflow_leaves_the_time_to_suite_toml(self):
        text = (ROOT / ".github" / "workflows" / "scan-suite.yml").read_text()
        block = text.split("      verify_minutes:\n", 1)[1].split("      verify_category:", 1)[0]
        self.assertIn('default: ""', block)
        minutes = suite.load_suite()["verifier"]["minutes"]
        self.assertIn(", ".join(f"{depth} {value}" for depth, value in minutes.items()), block)
        step = text.split("- name: Check the verification time limit", 1)[1].split("run: |\n", 1)[1]
        script = textwrap.dedent(step.split("\n\n", 1)[0])
        for value, taken in (("", True), ("1", True), ("300", True), ("0", False), ("301", False), ("5; id", False)):
            with self.subTest(value=value):
                done = subprocess.run(["bash", "-e", "-c", script], env={"VERIFY_MINUTES": value}, capture_output=True)
                self.assertEqual(done.returncode == 0, taken)

    def test_the_time_goes_to_the_verifier_in_seconds(self):
        self.assertEqual(suite.verify_limits({"verify_minutes": 10}), ["--max-duration", "600"])
        self.assertEqual(suite.verify_limits({"verify_minutes": 30}), ["--max-duration", "1800"])

    def test_above_the_default_time_the_model_calls_grow_in_proportion(self):
        self.assertEqual(suite.verify_limits({"verify_minutes": 100}),
                         ["--max-duration", "6000", "--max-calls", "1667"])

    def test_it_needs_a_verification_and_a_time_above_0(self):
        for argv in (["--verify-minutes", "60", "juice-shop"], ["--verify", "--verify-minutes", "0", "juice-shop"]):
            with self.subTest(argv=argv), mock.patch.object(sys, "argv", ["run-suite.py", *argv]), \
                    contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                suite.main()


class DependencyCheck(unittest.TestCase):
    """--sca reaches the analyzer, only where an assessment runs and only a branch that has it."""

    def runner(self, sca):
        runner = suite.Suite.__new__(suite.Suite)  # no clone, no image build
        runner.suite = {**suite.load_suite(), "sca": sca}
        runner.cfg, runner.branch, runner.image, runner.user = runner.suite["analyzer"], "dev", "img", "1000:0"
        runner.profile, runner.clone, runner.env, runner.rerun = "claude", Path("/clone"), {}, "./run-suite.py"
        return runner

    def test_the_assessment_gets_the_option_only_when_asked(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(suite, "WORK", Path(tmp)):
            for sca in (True, False):
                with mock.patch.object(suite.subprocess, "Popen") as popen, \
                        mock.patch.object(suite, "new_run_dir", return_value=Path(tmp) / f"run-{sca}"), \
                        contextlib.redirect_stdout(io.StringIO()):
                    popen.return_value.wait.return_value = 1
                    self.runner(sca).run("vampi", "quick", False, False, suite.Steps([("Assessment", "")]))
                self.assertEqual("--sca" in popen.call_args.args[0], sca)

    def prepare(self, help_text, *argv):
        def analyzer(_self, *args, **kwargs):
            return mock.Mock(stdout=help_text if "--help" in args else "appsec-analyzer x")
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["run-suite.py", *argv, "vampi"]), \
                mock.patch.object(suite, "isolate_work_dir"), mock.patch.object(suite, "git", return_value="0" * 40), \
                mock.patch.object(suite, "prepare_clone", return_value=Path("/clone")), \
                mock.patch.object(suite.Suite, "analyzer", analyzer), \
                mock.patch.object(suite.Suite, "run", autospec=True,
                                  return_value=suite.Outcome("vampi", "standard", "failed")) as run, \
                contextlib.redirect_stdout(out):
            code = suite.main()
        return code, run, suite.ANSI.sub("", out.getvalue())

    def test_a_branch_without_the_check_stops_before_the_first_scan(self):
        code, run, out = self.prepare("--base-url URL  --scan-profile", "--sca")
        self.assertEqual(code, 2)
        run.assert_not_called()
        self.assertIn("has no dependency check", " ".join(out.split()))

    def test_a_scan_names_the_check_and_how_to_continue_with_it(self):
        _, run, out = self.prepare("--base-url URL  --sca  Check", "--sca")
        self.assertTrue(run.call_args.args[0].suite["sca"])
        self.assertTrue(run.call_args.args[0].rerun.endswith(" --sca"))
        self.assertIn("(--sca)", out)
        _, run, out = self.prepare("")  # without the option even an old branch runs
        run.assert_called_once()
        self.assertNotIn("sca", out)

    def test_it_needs_an_assessment(self):
        for option in ("--verify-only", "--publish", "--review"):
            with self.subTest(option=option), \
                    mock.patch.object(sys, "argv", ["run-suite.py", "--sca", option, "vampi"]), \
                    contextlib.redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
                suite.main()
            self.assertIn("--sca applies to assessments", err.getvalue())

    def summary(self, dependencies):
        with tempfile.TemporaryDirectory() as tmp:
            console = Path(tmp) / "console.log"
            console.write_text(f"""\
✓ Security assessment of VAmPI written in 12m · standard
  Findings     20 · Critical 1 · High 13 · Medium 6
  Risks        15 · Critical 1
               A practice found in several places counts once.
  Verification 96 check results · 10 with findings
               76 not applicable
  Dependencies {dependencies}
  Cost         ≈ USD 2.84 at API prices
               claude-x    49 calls
  Report       /x/appsec-assessment.html
""")
            return suite.closing_summary(console)[1:]

    def test_the_summary_keeps_the_whole_wrapped_result(self):
        # As the analyzer printed it for VAmPI: it breaks between two parts and drops their separator.
        self.assertEqual(self.summary(
            "2 packages with known vulnerabilities to update (F-020) · no reported malware\n"
            "               1 file not or only partly checked"), [
                "Findings: 20 · Critical 1 · High 13 · Medium 6", "Risks: 15 · Critical 1",
                "Verification: 96 check results · 10 with findings",
                "Dependencies: 2 packages with known vulnerabilities to update (F-020) · no reported malware · "
                "1 file not or only partly checked", "Cost: ≈ USD 2.84 at API prices"])

    def test_the_reason_of_a_failed_check_stays_one_sentence(self):
        self.assertIn("Dependencies: not checked: the vulnerability database could not be downloaded and no saved "
                      "one could be used", self.summary(
                          "not checked: the vulnerability database could not be downloaded and\n"
                          "               no saved one could be used"))

    def test_the_workflow_passes_the_check_only_to_an_assessment(self):
        text = (ROOT / ".github" / "workflows" / "scan-suite.yml").read_text()
        step = text.split("- name: Run the Makefile target", 1)[1].split("        run: |\n", 1)[1]
        script = textwrap.dedent(step.split("\n\n", 1)[0])
        with tempfile.TemporaryDirectory() as tmp:
            for name, body in (("make", 'echo "$@"'), ("git", ":")):
                stub = Path(tmp) / name
                stub.write_text(f"#!/bin/sh\n{body}\n")
                stub.chmod(0o755)
            for action, sca, passed in (("full-test-browser", "true", True), ("assess", "true", True),
                                        ("assess-base-url", "true", True), ("verify-browser", "true", False),
                                        ("check", "true", False), ("full-test", "false", False)):
                with self.subTest(action=action, sca=sca):
                    env = {"PATH": f"{tmp}:{os.environ['PATH']}", "RUNNER_TEMP": tmp, "TARGET": f"vampi-{action}",
                           "SCA": sca, "DEPTH": "quick", "ANALYZER": "dev", "VERIFIER": "main", "DRY_RUN": "false",
                           "VERIFY_MINUTES": "", "VERIFY_CATEGORY": "all", "VERIFY_FINDINGS": "",
                           "ANTHROPIC_API_KEY": "", "CLAUDE_CODE_OAUTH_TOKEN": ""}
                    done = subprocess.run(["bash", "-e", "-c", script], env=env, text=True, capture_output=True)
                    self.assertEqual(done.returncode, 0, done.stderr)
                    self.assertEqual("--sca" in done.stdout, passed)


class VerifySelection(unittest.TestCase):
    def test_without_the_options_the_verifier_tests_every_finding(self):
        self.assertEqual(suite.verify_selection({}), [])
        self.assertEqual(suite.selection_label({}), "")

    def test_a_category_and_findings_go_to_the_verifier(self):
        self.assertEqual(suite.verify_selection({"verify_category": "xss,sqli"}), ["--category", "xss,sqli"])
        self.assertEqual(suite.verify_selection({"verify_findings": "T-026,T-068"}), ["--only", "T-026,T-068"])
        self.assertEqual(suite.selection_label({"verify_category": "xss"}), "category xss")

    def test_findings_override_the_category(self):
        both = {"verify_category": "xss", "verify_findings": "T-026"}
        self.assertEqual(suite.verify_selection(both), ["--only", "T-026"])
        self.assertEqual(suite.selection_label(both), "findings T-026")

    def test_it_needs_a_verification_and_the_form_the_verifier_takes(self):
        for argv in (["--verify-findings", "T-026", "juice-shop"],
                     ["--verify-category", "xss", "juice-shop"],
                     ["--verify", "--verify-findings", "T-026;id", "juice-shop"],
                     ["--verify", "--verify-findings", "26", "juice-shop"],
                     ["--verify", "--verify-findings", "T-026, T-068", "juice-shop"],
                     ["--verify", "--verify-findings", "", "juice-shop"],
                     ["--verify", "--verify-category", "xss --allow-intrusive", "juice-shop"],
                     ["--verify", "--verify-category", "--yes", "juice-shop"],
                     ["--verify", "--verify-category=-x", "juice-shop"]):
            with self.subTest(argv=argv), mock.patch.object(sys, "argv", ["run-suite.py", *argv]), \
                    contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                suite.main()


class ExitText(unittest.TestCase):
    def test_an_end_by_signal_is_named_whichever_way_it_is_reported(self):
        self.assertEqual(suite.exit_text(1), "exit 1")
        self.assertEqual(suite.exit_text(128), "exit 128")
        self.assertEqual(suite.exit_text(139), "exit 139 · SIGSEGV, no stop message")
        self.assertEqual(suite.exit_text(137), "exit 137 · SIGKILL, no stop message")
        self.assertEqual(suite.exit_text(-11), "exit -11 · SIGSEGV, no stop message")
        self.assertEqual(suite.exit_text(255), "exit 255 · signal 127, no stop message")


class FailureText(unittest.TestCase):
    CMD = ["docker", "build", "--quiet", "--tag", "x:1", "/clone"]

    def test_a_docker_hub_rate_limit_is_named(self):
        err = subprocess.CalledProcessError(1, self.CMD, "", (
            "failed to fetch oauth token: unexpected status from POST request to "
            "https://auth.docker.io/token: 429 Too Many Requests: too many failed login attempts"))
        self.assertEqual(suite.failure(err, 2), "docker build failed with exit 1; Docker Hub refused "
                         "the image pull (429, rate limit for this IP address); try again later or "
                         "on another runner")

    def test_refused_docker_hub_credentials_are_named(self):
        err = subprocess.CalledProcessError(1, self.CMD, "", (
            "failed to fetch oauth token: unexpected status from GET request to "
            "https://auth.docker.io/token: 401 Unauthorized: incorrect username or password"))
        self.assertEqual(suite.failure(err, 2), "docker build failed with exit 1; Docker Hub refused "
                         "the credentials in the Docker config (401); log in again or run docker "
                         "logout to pull anonymously")

    def test_any_other_failure_shows_only_the_command_and_its_exit(self):
        err = subprocess.CalledProcessError(1, self.CMD, "", "no space left on device")
        self.assertEqual(suite.failure(err), "docker build --quiet --tag x:1 /clone failed with exit 1")
        self.assertEqual(suite.failure(subprocess.CalledProcessError(2, ["git", "fetch"])),
                         "git fetch failed with exit 2")


class ScanMinutes(unittest.TestCase):
    def test_a_target_overrides_single_depths_of_suite_toml(self):
        loaded = suite.load_suite()
        self.assertEqual(suite.scan_minutes(loaded, "juice-shop", "standard"), loaded["minutes"]["standard"])
        loaded["targets"]["juice-shop"]["minutes"] = {"standard": 5}
        self.assertEqual(suite.scan_minutes(loaded, "juice-shop", "standard"), 5)
        self.assertEqual(suite.scan_minutes(loaded, "juice-shop", "quick"), loaded["minutes"]["quick"])
        del loaded["minutes"]
        self.assertEqual(suite.scan_minutes(loaded, "dvwa", "thorough"), suite.SCAN_MINUTES["thorough"])


class Watch(unittest.TestCase):
    """The watchdog with real child processes: it interrupts a hanging scan and kills one that ignores it."""

    def child(self, code):
        return subprocess.Popen([sys.executable, "-c", code])

    def test_a_scan_that_ends_in_time_keeps_its_code(self):
        ticks = []
        self.assertEqual(suite.watch(self.child("raise SystemExit(3)"), 30, tick=lambda: ticks.append(1)),
                         (3, False))

    def test_a_hanging_scan_gets_an_interrupt_and_ends_on_its_own(self):
        code = ("import signal, sys, time\n"
                "signal.signal(signal.SIGINT, lambda *a: sys.exit(130))\n"
                "time.sleep(60)")
        proc = self.child(code)
        time.sleep(0.5)  # the handler is in place
        started = time.monotonic()
        self.assertEqual(suite.watch(proc, 0.2), (130, True))
        self.assertLess(time.monotonic() - started, 10)

    def test_a_scan_that_ignores_the_interrupt_is_killed_after_the_grace(self):
        code = "import signal, time\nsignal.signal(signal.SIGINT, signal.SIG_IGN)\ntime.sleep(60)"
        proc = self.child(code)
        time.sleep(0.5)
        with mock.patch.object(suite, "STOP_GRACE", 0.5):
            self.assertEqual(suite.watch(proc, 0.2), (-9, True))

    def test_a_container_is_signalled_through_docker_by_its_name(self):
        proc = mock.Mock()
        proc.wait.side_effect = [subprocess.TimeoutExpired("x", 1), 130]
        with mock.patch.object(suite.subprocess, "run") as run:
            self.assertEqual(suite.watch(proc, 0, "appsec-suite-1"), (130, True))
        self.assertEqual(run.call_args.args[0], ["docker", "kill", "--signal", "INT", "appsec-suite-1"])
        proc.send_signal.assert_not_called()


class CompatAll(unittest.TestCase):
    def test_make_compat_all_names_every_target_of_suite_toml(self):
        done = subprocess.run(["make", "-n", "compat-all"], cwd=ROOT, text=True, check=True,
                              stdout=subprocess.PIPE)
        named = done.stdout.split("--budget 40", 1)[1].split()
        self.assertEqual(named, list(suite.load_suite()["targets"]))


class KnownFailures(unittest.TestCase):
    def test_each_known_failure_in_suite_toml_names_what_to_match_and_why(self):
        targets = suite.load_suite()["targets"]
        known = {name: t["known_failure"] for name, t in targets.items() if "known_failure" in t}
        for name, entry in known.items():
            with self.subTest(target=name):
                self.assertEqual(set(entry), {"match", "why"})
                self.assertTrue(all(isinstance(v, str) and v.strip() for v in entry.values()))

    def test_compact_gets_the_known_failures_of_the_selected_targets(self):
        argv = ["run-suite.py", "--compact", "--pause-after", "controls", "juice-shop", "wagtail"]
        loaded = suite.load_suite()
        loaded["targets"]["wagtail"]["known_failure"] = {"match": "context limit", "why": "packet size"}
        with mock.patch.object(sys, "argv", argv), mock.patch.object(suite, "Suite") as runner, \
                mock.patch.object(suite, "load_suite", return_value=loaded), \
                mock.patch.object(suite, "run_compact", return_value=0) as run, \
                contextlib.redirect_stdout(io.StringIO()):
            runner.return_value.rerun = "./run-suite.py"
            suite.main()
        view = run.call_args.args[3]
        self.assertEqual(list(view.known), ["wagtail"])


class CompatWorkflow(unittest.TestCase):
    def test_the_workflow_offers_every_target_of_suite_toml(self):
        text = (ROOT / ".github" / "workflows" / "compat-run.yml").read_text()
        block = text.split("      app:\n", 1)[1].split("      pause_after:", 1)[0]
        options = [line.strip()[2:] for line in block.splitlines() if line.strip().startswith("- ")]
        self.assertEqual(options, ["all", *sorted(suite.load_suite()["targets"])])

    def scan_workflow(self):
        return (ROOT / ".github" / "workflows" / "scan-suite.yml").read_text()

    def test_the_scan_workflow_offers_the_apps_it_can_verify_first(self):
        block = self.scan_workflow().split("      app:\n", 1)[1].split("      action:", 1)[0]
        options = [line.strip()[2:] for line in block.splitlines() if line.strip().startswith("- ")]
        targets = suite.load_suite()["targets"]
        verifiable = [name for name in targets if targets[name].get("app")]
        self.assertEqual(options, verifiable + sorted(set(targets) - set(verifiable)))
        self.assertIn(f"{', '.join(verifiable[:-1])} and {verifiable[-1]} can be", block)

    def test_every_action_of_the_scan_workflow_is_a_make_target(self):
        text = self.scan_workflow()
        actions = text.split("      action:\n", 1)[1].split("options: [", 1)[1].split("]", 1)[0].split(", ")
        rules = (ROOT / "Makefile").read_text()
        for action in actions:
            self.assertIn(f"\n%-{action}:", rules)
            if not action.startswith("assess"):  # as in the workflow's TARGET
                self.assertIn(f"\n%-{action}-browser:", rules)

    def test_the_scan_workflow_refuses_an_action_the_app_cannot_take(self):
        step = self.scan_workflow().split("- name: Check that the app takes the action", 1)[1]
        script = textwrap.dedent(step.split("run: |\n", 1)[1].split("\n\n", 1)[0])
        for app, action, taken, target in (
                ("juice-shop", "full-test", True, ""), ("aspgoat", "full-test", True, ""),
                ("webgoat", "assess", True, ""), ("webgoat", "full-test", True, "TARGET=webgoat-assess\n"),
                ("webgoat", "assess-base-url", False, ""), ("ghost", "verify", False, ""),
                ("ghost", "check", False, "")):
            with self.subTest(app=app, action=action), tempfile.TemporaryDirectory() as tmp:
                changed = Path(tmp) / "env"
                changed.touch()
                done = subprocess.run(["bash", "-e", "-c", script], cwd=ROOT, text=True, capture_output=True,
                                      env={**os.environ, "APP": app, "ACTION": action, "GITHUB_ENV": str(changed)})
                self.assertEqual(done.returncode == 0, taken, done.stderr)
                self.assertEqual("::error::" in done.stderr, not taken)
                self.assertEqual("::warning::" in done.stdout, bool(target))
                self.assertEqual(changed.read_text(), target)

    def test_the_workflow_offers_every_phase(self):
        text = (ROOT / ".github" / "workflows" / "compat-run.yml").read_text()
        line = text.split("      pause_after:", 1)[1].split("options: [", 1)[1].split("]", 1)[0]
        self.assertEqual(sorted(line.split(", ")), sorted(suite.PAUSE_PHASES))

    # Both workflows take any analyzer branch and check its name first.
    BRANCH_WORKFLOWS = ("compat-run.yml", "scan-suite.yml")

    def test_the_analyzer_branch_is_free_text_checked_before_anything_uses_it(self):
        for workflow in self.BRANCH_WORKFLOWS:
            with self.subTest(workflow):
                text = (ROOT / ".github" / "workflows" / workflow).read_text()
                block = text.split("      analyzer:\n", 1)[1].split("\n\n", 1)[0]
                self.assertIn("type: string", block)
                check = text.index("Check the analyzer branch name")
                self.assertLess(check, text.index("ref: ${{ inputs.analyzer }}"))
                self.assertLess(check, text.index("ANALYZER: ${{ inputs.analyzer }}", check + 1))

    def test_the_selection_of_findings_is_checked_before_anything_uses_it(self):
        text = (ROOT / ".github" / "workflows" / "scan-suite.yml").read_text()
        check = text.index("Check the selection of findings")
        self.assertLess(check, text.index("actions/checkout@"))
        # Each input reaches a script only through an environment variable, never as text of the script.
        for name in ("verify_category", "verify_findings"):
            uses = [line.strip() for line in text.splitlines() if "inputs." + name + " " in line]
            self.assertEqual({u for u in uses if not u.startswith("run-name:")},
                             {f"{name.upper()}: ${{{{ inputs.{name} }}}}"})
        options = text.split("      verify_category:\n", 1)[1].split("      verify_findings:", 1)[0]
        names = [line.split("- ", 1)[1] for line in options.splitlines() if line.startswith("          - ")]
        self.assertIn("all", names)
        for option in names:
            self.assertTrue(option == "all" or suite.CATEGORIES.fullmatch(option), option)

    def test_the_verifier_branch_is_free_text_checked_before_anything_uses_it(self):
        text = (ROOT / ".github" / "workflows" / "scan-suite.yml").read_text()
        block = text.split("      verifier:\n", 1)[1].split("      verify_minutes:", 1)[0]
        self.assertIn("type: string", block)
        self.assertIn("default: dev", block)
        check = text.index("Check the verifier branch name")
        self.assertLess(check, text.index("ref: ${{ inputs.verifier }}"))
        self.assertLess(check, text.index("VERIFIER: ${{ inputs.verifier }}", check + 1))
        self.assertIn('VERIFIER="$VERIFIER"', text)
        step = text.split("- name: Check the verifier branch name", 1)[1].split("run: |\n", 1)[1]
        script = textwrap.dedent(step.split("\n\n", 1)[0])
        for name in (*BranchName.GOOD, *BranchName.BAD):
            with self.subTest(name=name):
                done = subprocess.run(["bash", "-e", "-c", script], env={"VERIFIER": name},
                                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                self.assertEqual(done.returncode == 0, name in BranchName.GOOD)

    def test_the_workflow_check_takes_the_same_names_as_run_suite(self):
        for workflow in self.BRANCH_WORKFLOWS:
            text = (ROOT / ".github" / "workflows" / workflow).read_text()
            step = text.split("- name: Check the analyzer branch name", 1)[1].split("run: |\n", 1)[1]
            script = textwrap.dedent(step.split("\n\n", 1)[0])
            for name in (*BranchName.GOOD, *BranchName.BAD):
                with self.subTest(workflow=workflow, name=name):
                    done = subprocess.run(["bash", "-e", "-c", script], env={"ANALYZER": name},
                                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    self.assertEqual(done.returncode == 0, name in BranchName.GOOD)


class Branches(unittest.TestCase):
    """--branches: the analyzer's branches beyond dev, local and from origin, and the next to test."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        patch = mock.patch.object(suite, "RESULTS", self.root / "results")
        patch.start()
        self.addCleanup(patch.stop)
        self.env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
                    "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"}
        self.stamp = 1_800_000_000
        origin = self.root / "origin"
        self.git(self.root, "init", "--quiet", "--initial-branch=dev", str(origin))
        self.commit(origin, "start")
        for name in ("pushed", "merged", "bad;name"):
            self.git(origin, "branch", name)
        self.git(origin, "checkout", "--quiet", "pushed")
        self.commit(origin, "pushed work")
        self.git(origin, "checkout", "--quiet", "dev")
        self.checkout = self.root / "checkout"
        self.git(self.root, "clone", "--quiet", str(origin), str(self.checkout))
        self.git(self.checkout, "checkout", "--quiet", "-b", "local-only")
        self.commit(self.checkout, "local work one")
        self.commit(self.checkout, "local work two")
        self.git(self.checkout, "checkout", "--quiet", "dev")

    def git(self, cwd, *args):
        return subprocess.run(["git", *args], cwd=cwd, env=self.env, check=True, text=True,
                              stdout=subprocess.PIPE).stdout.strip()

    def commit(self, repo, message):
        self.stamp += 3600
        env = {**self.env, "GIT_AUTHOR_DATE": f"{self.stamp} +0000", "GIT_COMMITTER_DATE": f"{self.stamp} +0000"}
        subprocess.run(["git", "commit", "--quiet", "--allow-empty", "-m", message], cwd=repo, env=env, check=True)

    def test_branches_beyond_dev_newest_first_with_where_they_are(self):
        branches = {e["name"]: e for e in suite.analyzer_branches(self.checkout)}
        self.assertEqual(sorted(branches), ["local-only", "merged", "pushed"])  # no dev, main or bad name
        self.assertEqual([e["name"] for e in suite.analyzer_branches(self.checkout)][0], "local-only")
        self.assertEqual(branches["local-only"]["ahead"], 2)
        self.assertNotIn("origin", branches["local-only"])
        self.assertEqual(branches["pushed"]["ahead"], 1)
        self.assertNotIn("local", branches["pushed"])
        self.assertTrue(suite.merged(branches["merged"]))
        self.assertEqual(branches["pushed"]["subject"], "pushed work")

    def test_a_published_run_marks_the_branch_current_until_it_gets_new_commits(self):
        head = self.git(self.checkout, "rev-parse", "origin/pushed")
        run = self.root / "results" / "juice-shop" / "quick" / "20261213-100000_pushed_0000000a"
        run.mkdir(parents=True)
        (run / "run-juice-shop-quick.json").write_text(json.dumps(
            {"analyzer": {"branch": "pushed", "commit": head}}))
        branches = suite.analyzer_branches(self.checkout)
        tested = next(e for e in branches if e["name"] == "pushed")
        self.assertEqual(tested["since"], 0)
        self.assertEqual(tested["tested"]["target"], "juice-shop")
        self.assertEqual(branches[-1]["name"], "pushed")  # tested and current: suggested last
        (run / "run-juice-shop-quick.json").write_text(json.dumps(
            {"analyzer": {"branch": "pushed", "commit": self.git(self.checkout, "rev-parse", "dev")}}))
        tested = next(e for e in suite.analyzer_branches(self.checkout) if e["name"] == "pushed")
        self.assertEqual(tested["since"], 1)

    def test_the_listing_suggests_the_next_branch_and_how_to_get_it(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = suite.list_branches({"analyzer": {"checkout": str(self.checkout)},
                                        "defaults": {"targets": ["juice-shop"]}})
        text = suite.ANSI.sub("", out.getvalue())
        self.assertEqual(code, 0)
        self.assertIn("Already in dev, not listed: 1 branch (merged)", text)
        self.assertIn("make juice-shop-assess ANALYZER=local-only DEPTH=quick ARGS=--commit", text)
        self.assertNotIn("gh workflow run", text)  # local-only is not on GitHub
        self.assertNotIn("bad;name", text)


class BranchName(unittest.TestCase):
    """--analyzer takes dev, main or a feature branch, but no name a shell, git or a path could misread."""

    GOOD = ("dev", "main", "feature/pause-after", "fix/issue_12.v2")
    BAD = ("", "-x", "--upload-pack=x", "..", "a/../b", "a;b", "$(id)", "`id`", "a b", "dev\nmain",
           "x|y", "x&y", "x>y", "~x", "x:y")

    def test_branch_names(self):
        for name in self.GOOD:
            self.assertEqual(suite.branch_name(name), name)
        for name in self.BAD:
            with self.subTest(name=name), self.assertRaises(suite.argparse.ArgumentTypeError):
                suite.branch_name(name)

    def test_main_rejects_a_bad_name_before_anything_runs(self):
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["run-suite.py", "--analyzer", "x;id", "juice-shop"]), \
                mock.patch.object(suite, "Suite") as runner, contextlib.redirect_stderr(out), \
                self.assertRaises(SystemExit) as exit:
            suite.main()
        self.assertEqual(exit.exception.code, 2)
        runner.assert_not_called()

    def test_a_feature_branch_gets_its_own_clone_beside_the_others(self):
        self.assertEqual(suite.clone_dir("analyzer", "feature/x"), suite.WORK / "analyzer" / "feature+x")
        self.assertEqual(suite.clone_dir("analyzer", "dev"), suite.WORK / "analyzer" / "dev")


class CompactView(unittest.TestCase):
    """--compact: one line per scan; details only below one that failed."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.run = Path(tmp.name)

    def test_the_phase_and_the_cost_so_far_from_the_progress_file(self):
        progress = self.run / suite.PROGRESS_FILE
        self.assertEqual(suite.live_state(progress), ("", "", ""))
        progress.write_text(
            '{"event": "run_start", "lines": ["Budget  model calls stop at $12.00"]}\n'
            '{"event": "phase_done", "phase": "Reconnaissance", "number": 1, "total": 8, '
            '"detail": "1m07s · ≈ USD 0.16 · USD 0.16 of 12.00 used at API prices"}\n'
            '{"event": "phase_start", "phase": "Architecture", "number": 2, "total": 8, "left": "~21m", '
            '"detail": "x"}\n'
            '{"event": "progr')  # still being written
        self.assertEqual(suite.live_state(progress), ("2/8 Architecture", "USD 0.16", "~21m"))
        progress.write_text('{"event": "run_start", "lines": []}\n')
        self.assertEqual(suite.live_state(progress), ("starting the analysis", "", ""))

    def lines(self, outcomes, output=None):
        out = io.StringIO()
        view = suite.Compact([(o.name, o.depth) for o in outcomes])
        with contextlib.redirect_stdout(out), mock.patch.object(suite, "TTY", False):
            for outcome in outcomes:
                view.begin(outcome.name, outcome.depth)
                view.end(outcome, output)
        return suite.ANSI.sub("", out.getvalue())

    def test_a_passed_scan_is_one_line_with_cost_and_time(self):
        out = self.lines([suite.Outcome("juice-shop", "quick", "paused", "after phase 4/8 Controls",
                                        cost="USD 1.37", seconds=252)])
        self.assertRegex(out, r"\n  ✓ \[1/1\] juice-shop  after phase 4/8 Controls\s+USD 1\.37\s+4m 12s\n$")

    def test_a_failed_scan_shows_its_phase_the_end_of_the_output_and_how_to_continue(self):
        (self.run / suite.PROGRESS_FILE).write_text(
            '{"event": "phase_start", "phase": "Architecture", "number": 2, "total": 8}\n')
        output = self.run / suite.OUTPUT_FILE
        output.write_text("noise\n" * 20 + "\x1b[31m✗ Assessment failed\x1b[0m\n  Reason   ValueError: x\n")
        failed = suite.Outcome("webgoat", "quick", "failed", "(exit 1)", seconds=160, run_dir=self.run,
                               notes=[("Continue", "./run-suite.py --resume webgoat --depth quick")])
        out = self.lines([failed], output)
        self.assertRegex(out, r"✗ \[1/1\] webgoat  failed in 2/8 Architecture \(exit 1\)")
        self.assertIn("      ✗ Assessment failed\n        Reason   ValueError: x\n", out)
        self.assertNotIn("noise", out)  # from the stop headline on
        self.assertRegex(out, r"Continue\s+\./run-suite\.py --resume webgoat --depth quick")

    def test_a_stop_message_of_many_lines_keeps_its_headline_and_reason(self):
        output = self.run / suite.OUTPUT_FILE
        stop = ["✗ Assessment stopped", "  Reason       Result rejected after 3 attempt(s)",
                *[f"  Attempts     {n}: violation" for n in range(1, 13)],
                "  Diagnostics  events.jsonl"]
        output.write_text("12:00:00  1/7 Reconnaissance  start\n" + "\n".join(stop) + "\n")
        out = self.lines([suite.Outcome("spring-petclinic", "quick", "failed", "(exit 1)", seconds=26)],
                         output)
        details = out.split("26s\n", 1)[1]
        self.assertTrue(details.startswith("      ✗ Assessment stopped\n        Reason "))
        self.assertIn("Attempts     12: violation", details)
        self.assertIn("Diagnostics  events.jsonl", details)
        self.assertNotIn("Reconnaissance  start", details)

    def test_without_a_stop_headline_the_last_eight_lines(self):
        output = self.run / suite.OUTPUT_FILE
        output.write_text("".join(f"line {n}\n" for n in range(20)))
        out = self.lines([suite.Outcome("dvwa", "quick", "failed", "(exit 2)", seconds=1)], output)
        self.assertEqual(out.count("line "), 8)
        self.assertIn("line 19", out)

    def test_a_stop_message_beyond_its_limit_is_cut_and_says_where_the_rest_is(self):
        output = self.run / suite.OUTPUT_FILE
        extra = suite.STOP_LINES + 5
        output.write_text("✗ Assessment stopped\n" + "".join(f"  row {n}\n" for n in range(extra)))
        out = self.lines([suite.Outcome("dvwa", "quick", "failed", "(exit 1)", seconds=1)], output)
        self.assertEqual(out.count("row "), suite.STOP_LINES - 1)
        self.assertIn("… 6 more lines in Output", out)
        self.assertRegex(out, r"Output\s+\S+")

    def compact_run(self, outcomes, known):
        """run_compact over outcomes, each failed one with its analyzer output."""
        runner = mock.Mock(branch="dev", rerun="./run-suite.py --compact")
        runner.run.side_effect = outcomes
        view = suite.Compact([(o.name, o.depth) for o in outcomes], known=known)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(suite, "TTY", False):
            code = suite.run_compact([(o.name, o.depth) for o in outcomes], runner,
                                     types.SimpleNamespace(resume=False, pause_after="controls"), view)
        return code, suite.ANSI.sub("", out.getvalue())

    def failed(self, name, console):
        run = self.run / name
        run.mkdir()
        (run / suite.OUTPUT_FILE).write_text(console)
        return suite.Outcome(name, "quick", "failed", "(exit 1)", seconds=30, run_dir=run)

    def test_a_known_failure_shows_why_and_does_not_fail_the_run(self):
        known = {"wagtail": {"match": "Assessment packet exceeds its context limit",
                             "why": "the packet lists every file"}}
        # The analyzer wraps the message across lines.
        wagtail = self.failed("wagtail", "\x1b[31m✗ Assessment stopped\x1b[0m\n  Reason   job-1: "
                                         "Assessment packet exceeds\n           its context limit\n")
        passed = suite.Outcome("juice-shop", "quick", "paused", "after phase 4/7 Controls", seconds=60)
        code, out = self.compact_run([passed, wagtail], known)
        self.assertEqual(code, 0)
        self.assertEqual(wagtail.status, suite.KNOWN)
        self.assertRegex(out, r"! \[2/2\] wagtail\s+known failure \(exit 1\)")
        self.assertRegex(out, r"Known\s+the packet lists every file")
        self.assertIn("✗ Assessment stopped", out)
        self.assertRegex(out, r"1 passed · 1 known failure · ")
        self.assertNotIn("Passed despite", out)

    def test_another_failure_of_a_target_with_a_known_one_still_fails_the_run(self):
        known = {"strapi": {"match": "Model input still contained a known or detected secret value",
                            "why": "masking leaves part of an identifier"}}
        strapi = self.failed("strapi", "✗ Assessment stopped\n  Reason   ValueError: x\n")
        code, out = self.compact_run([strapi], known)
        self.assertEqual((code, strapi.status), (1, "failed"))
        self.assertRegex(out, r"✗ \[1/1\] strapi\s+failed \(exit 1\)")
        self.assertNotIn("Known", out)

    def test_a_target_that_passes_despite_a_known_failure_is_named_at_the_end(self):
        known = {"saleor": {"match": "Assessment packet exceeds its context limit", "why": "x"}}
        saleor = suite.Outcome("saleor", "quick", "paused", "after phase 4/7 Controls", seconds=60)
        code, out = self.compact_run([saleor], known)
        self.assertEqual(code, 0)
        self.assertRegex(out, r"1 passed · .*\n  Passed despite a known failure: saleor; remove its "
                              r"known_failure from suite.toml")

    def test_a_long_error_message_wraps_and_keeps_every_word(self):
        output = self.run / suite.OUTPUT_FILE
        message = "appsec-analyzer assess: error: argument --pause-after: invalid choice: '4' " \
                  "(choose from reconnaissance, architecture, trust-boundaries, controls, " \
                  "threat-analysis, consolidation, abuse-cases)"
        output.write_text(message + "\n")
        out = self.lines([suite.Outcome("dvwa", "quick", "failed", "(exit 2)", seconds=1)], output)
        details = out.split("1s\n", 1)[1].split("      Output")[0]
        self.assertEqual(" ".join(details.split()), message)
        self.assertTrue(all(len(line) <= 100 for line in out.splitlines()))

    def test_ctrl_c_ends_the_line_names_the_resume_and_stops_the_suite(self):
        runner = mock.Mock(branch="dev", rerun="./run-suite.py --container --analyzer dev --compact")
        done = suite.Outcome("juice-shop", "quick", "paused", "after phase 4/8 Controls",
                             cost="USD 1.37", seconds=252)
        runner.run.side_effect = [done, KeyboardInterrupt()]
        opts = types.SimpleNamespace(resume=False, pause_after="controls")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(suite, "TTY", False), \
                mock.patch.object(suite, "latest_run", return_value=None):
            code = suite.run_compact([("juice-shop", "quick"), ("dvwa", "quick"), ("vampi", "quick")],
                                     runner, opts)
        text = suite.ANSI.sub("", out.getvalue())
        self.assertEqual(code, 130)
        self.assertEqual(runner.run.call_count, 2)  # vampi does not start
        self.assertRegex(text, r"⏸ \[2/3\] dvwa\s+interrupted")
        self.assertIn("--compact --resume dvwa --depth quick", text)
        self.assertRegex(text, r"1 passed · 1 interrupted · 1 not run · USD 1\.37")

    def test_in_a_log_each_app_reports_its_start_and_every_new_phase(self):
        progress = Path(self.run) / suite.PROGRESS_FILE
        view = suite.Compact([("juice-shop", "quick")])
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(suite, "TTY", False):
            view.begin("juice-shop", "quick")
            for phase in ("Reconnaissance", "Reconnaissance", "Architecture"):
                progress.write_text(json.dumps({"event": "phase_start", "phase": phase, "number": 1,
                                                "total": 7}) + "\n")
                view.polled = 0.0
                view.tick(progress)
            view.end(suite.Outcome("juice-shop", "quick", "paused", "after phase 4/7 Controls"), None)
        lines = [line for line in out.getvalue().splitlines() if "juice-shop" in line]
        self.assertEqual([line.split("juice-shop")[1].split()[:2] for line in lines],
                         [["pre-run", "checks"], ["1/7", "Reconnaissance"], ["1/7", "Architecture"],
                          ["after", "phase"]])
        self.assertTrue(all(line.startswith("  ▸ ") for line in lines[:3]))

    def test_on_a_terminal_every_scan_shows_from_the_start(self):
        view = suite.Compact([("juice-shop", "quick"), ("dvwa", "quick"), ("vampi", "quick")])
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(suite, "TTY", True):
            view.begin("juice-shop", "quick")
            view.tick(None)
            view.end(suite.Outcome("juice-shop", "quick", "paused", "after phase 4/8 Controls",
                                   cost="USD 1.37", seconds=252), None)
            view.begin("dvwa", "quick")
        raw = out.getvalue()  # no colours in tests, only the cursor movements
        text = suite.ANSI.sub("", raw)
        first = raw.split("\x1b[")[0]  # before the first redraw
        self.assertRegex(first, r"━━ Apps ━+\n\s+App\s+Result\s+Cost\s+Time\n.*pre-run checks.*\n"
                                r"  · \[2/3\] dvwa\n  · \[3/3\] vampi\n\n  3 to go · 0s\n")
        last = raw.rsplit("\x1b[J", 1)[1]
        self.assertRegex(text, r"✓ \[1/3\] juice-shop  after phase 4/8 Controls")
        self.assertRegex(last, r"\[2/3\] dvwa\s+pre-run checks.*\n  · \[3/3\] vampi\n\n  1 passed · 2 to go · USD 1\.37")

    def test_before_the_first_scan_the_list_shows_every_app_with_what_it_is(self):
        view = suite.Compact([("juice-shop", "quick"), ("dvwa", "quick")],
                             {"juice-shop": "OWASP Juice Shop: TypeScript", "dvwa": "DVWA: PHP, MariaDB"})
        steps = suite.CompactSteps([("Analyzer", "")], view)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(suite, "TTY", True):
            view.draw()
            steps.begin("Analyzer", "dev 846b2601: building its container image")
            steps.end(True, "dev · 846b2601")
        raw = out.getvalue()
        self.assertIn("building its container image\n\n━━ Apps", raw)
        last = raw.rsplit("\x1b[J", 1)[1]
        self.assertRegex(last, r"^  Analyzer     dev · 846b2601\n\n━━ Apps ━+\n.*\n"
                               r"  · \[1/2\] juice-shop  OWASP Juice Shop: TypeScript\n"
                               r"  · \[2/2\] dvwa        DVWA: PHP, MariaDB\n\n  2 to go")


class CompactHeader(unittest.TestCase):
    def test_its_own_head_and_no_preparation_block(self):
        out = io.StringIO()
        argv = ["run-suite.py", "--compact", "--pause-after", "controls", "--depth", "quick", "juice-shop", "dvwa"]
        with mock.patch.object(sys, "argv", argv), mock.patch.object(suite, "Suite") as runner, \
                mock.patch.object(suite, "run_compact", return_value=0) as run, \
                contextlib.redirect_stdout(out):
            runner.return_value.rerun = "./run-suite.py --analyzer dev"
            self.assertEqual(suite.main(), 0)
        text = suite.ANSI.sub("", out.getvalue())
        self.assertTrue(text.startswith("━━ appsec-analyzer compatibility run ━"))
        self.assertRegex(text, r"Test\s+2 apps up to the end of the phase controls; passed when the analyzer "
                               r"stops there\n")
        self.assertRegex(text, r"Depth\s+quick · budget USD 12 per app\n")
        for normal in ("Preparation", "Targets", "Assessment"):
            self.assertNotIn(normal, text)
        self.assertEqual(run.call_args.args[0], [("juice-shop", "quick"), ("dvwa", "quick")])
        self.assertEqual(runner.return_value.rerun, "./run-suite.py --analyzer dev --compact --pause-after controls")

    def test_a_preparation_step_is_one_row_or_its_failure(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(suite, "TTY", False):
            steps = suite.CompactSteps([("Credentials", ""), ("Analyzer", "")])
            steps.begin("Credentials")
            steps.end(True, "CLAUDE_CODE_OAUTH_TOKEN from the environment")
            steps.begin("Analyzer", "building")
            steps.update("still building")
            steps.end(False, "docker build failed with exit 1")
        text = suite.ANSI.sub("", out.getvalue())
        self.assertEqual(text, "  Credentials  CLAUDE_CODE_OAUTH_TOKEN from the environment\n"
                               "  Analyzer     ✗ docker build failed with exit 1\n")
