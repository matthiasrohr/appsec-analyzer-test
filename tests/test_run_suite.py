"""run-suite.py: the token file, the credential check before a verifier run, intrusive mode,
colours in the analyzer's console log, the steps each scan shows before it starts, the run
directories under .work/runs.

  python3.12 -m unittest discover -s tests
"""

import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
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
                mock.patch.object(suite.Suite, "analyzer", return_value=mock.Mock(stdout="appsec-analyzer x")), \
                contextlib.redirect_stdout(io.StringIO()):
            runner = suite.Suite(suite.load_suite(), "dev", False, suite.Steps([("Analyzer", "")]))
        self.assertNotIn("NO_COLOR", runner.env)
        self.assertEqual(runner.env["FORCE_COLOR"], "1")

    def test_containers_get_only_force_color(self):
        runner = suite.Suite.__new__(suite.Suite)  # no clone, no image build
        runner.cfg, runner.image, runner.user = {"python": "python3"}, "img", "1000:0"
        with mock.patch.dict(os.environ, {"NO_COLOR": "1"}):
            command = runner.command(["assess"])
        self.assertIn("FORCE_COLOR=1", command)
        self.assertFalse(any("NO_COLOR" in part for part in command))


class Plan(unittest.TestCase):
    """The steps a scan lists up front are those it runs, in that order."""

    ASSESS = ["Assessment", "Check results", "Publish", "Commit"]

    def titles(self, name="juice-shop", container=True, verify=True, assess=True, dry_run=False):
        runner = types.SimpleNamespace(image="img" if container else None) if assess else None
        verifier = types.SimpleNamespace(intrusive=lambda name: True) if verify else None
        plan = suite.scan_plan(suite.load_suite(), name, "standard", runner, verifier, dry_run, False)
        return [title for title, _ in plan]

    def test_full_test_starts_the_app_once_before_the_assessment(self):
        self.assertEqual(self.titles(), ["App", *self.ASSESS, "Source", "Setup", "Verification",
                                         "Publish", "Commit"])

    def test_a_local_analyzer_leaves_the_app_to_the_verifier(self):
        self.assertEqual(self.titles(container=False),
                         [*self.ASSESS, "Source", "App", "Setup", "Verification", "Publish", "Commit"])

    def test_assessment_only(self):
        self.assertEqual(self.titles(verify=False), self.ASSESS)

    def test_a_target_without_an_app_gets_no_verification(self):
        self.assertEqual(self.titles(name="webgoat"), self.ASSESS)

    def test_verify_only_and_its_dry_run(self):
        self.assertEqual(self.titles(assess=False),
                         ["Source", "App", "Setup", "Verification", "Publish", "Commit"])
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
        self.assertEqual(command[command.index("--output") + 1], str(run / "assessment"))
        self.assertEqual((run / suite.BRANCH_FILE).read_text(), "dev\n")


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


if __name__ == "__main__":
    unittest.main()
