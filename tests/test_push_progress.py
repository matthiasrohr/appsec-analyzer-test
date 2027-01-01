"""push-progress.py against the console output of published runs."""

import contextlib
import datetime
import importlib.util
import io
import json
import os
import re
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("push_progress", ROOT / "push-progress.py")
push = importlib.util.module_from_spec(spec)
spec.loader.exec_module(push)

ASSESSMENT = """\
\x1b[36m━━\x1b[0m \x1b[36;1m1/8 Reconnaissance\x1b[0m \x1b[90m━━━━━━\x1b[0m
16:38:03  ✓ Reconnaissance done      1 repository      1m04s
\x1b[36m━━\x1b[0m \x1b[36;1m2/8 Architecture\x1b[0m \x1b[90m━━━━━━\x1b[0m
\x1b[90m16:39:37\x1b[0m  \x1b[32m✓\x1b[0m \x1b[13GArchitecture done   1 repository  \x1b[90m 1m34s    ~9%\x1b[0m
━━ 5/8 Threat analysis ━━━━━━
17:09:44  ✓ Verify done      ≈ USD 5.78      9m24s   ~76%
━━ 8/8 Finalization ━━━━━━
17:29:31  ✓ Finalization done      report published      6m56s   100%
"""
VERIFICATION = """\
Test plan     2 of 3 findings will be tested (4 runs with their locations and variants)
── 1/2 T-006 · SQL injection — routes/login.ts:34 ──────
── 2/2 T-007 · 50% off — routes/search.ts:23 ──────
── 1/2 T-006 · SQL injection — routes/other.ts:1 ──────
"""


def replay(target, text, depth="standard"):
    """Every content that would be sent."""
    progress, sent, contents = push.Progress(target, depth), None, []
    for line in text.splitlines():
        progress.line(line)
        if push.due(progress, sent):
            contents.append(progress.content())
            sent = progress.phase, progress.done
    return progress, contents


class PushProgressTest(unittest.TestCase):
    def test_a_full_test_counts_assessment_and_verification(self):
        _, sent = replay("juice-shop-full-test-browser", ASSESSMENT + VERIFICATION)
        self.assertEqual([c["state"] for c in sent], [
            "0 % · Reconnaissance (1/8)", "0 % · Architecture (2/8)", "3 % · Threat analysis (5/8)",
            "25 % · Threat analysis (5/8)", "25 % · Finalization (8/8)", "33 % · Finalization (8/8)",
            "33 % · Verifikation, 4 Tests", "50 % · Verifikation, Test 2 von 4",
            "66 % · Verifikation, Test 3 von 4"])
        self.assertEqual(sent[-1]["progress"], 0.66)

    def test_one_part_alone_takes_the_whole_bar(self):
        self.assertEqual(replay("dvga-assess", ASSESSMENT)[1][-1]["progress"], 1.0)
        self.assertEqual(replay("vampi-verify", VERIFICATION)[1][-1]["progress"], 0.5)

    def test_all_depths_share_the_bar(self):
        progress, _ = replay("vampi-full-test", (ASSESSMENT + VERIFICATION) * 2, "all")
        self.assertEqual(progress.scan, 1)
        self.assertEqual(progress.content()["progress"], 0.55)

    def test_nothing_is_sent_without_a_known_line_and_no_text_of_the_app(self):
        self.assertEqual(replay("vampi-check", "12:00:00  50%\n── 1/2 T-006 · x ──\n")[1], [])
        states = [c["state"] for c in replay("vampi-verify", VERIFICATION)[1]]
        self.assertFalse(any("injection" in s or "off" in s for s in states))

    def test_a_published_full_test_gets_far_into_the_verification_in_few_updates(self):
        run = max((ROOT / "results/juice-shop/standard").glob("*_dev_*/console-verification-*.log")).parent
        text = "".join(re.sub(r"\r", "", (run / f"console-{kind}juice-shop-standard.log").read_text())
                       for kind in ("", "verification-"))
        progress, sent = replay("juice-shop-full-test-browser", text)
        # Not 0.9: a time limit may end the verification before its last test.
        self.assertGreater(progress.done, 0.7)
        self.assertLess(len(sent), 35)
        values = [c["progress"] for c in sent]
        self.assertEqual(values, sorted(values))

    def test_the_workflows_agree_on_the_activity_and_keep_the_token_from_the_scan(self):
        scan = (ROOT / ".github/workflows/scan-suite.yml").read_text()
        monitor = (ROOT / ".github/workflows/pushward.yml").read_text()
        self.assertIn('--slug "gha-$GITHUB_RUN_ID-$GITHUB_RUN_ATTEMPT"', scan)
        self.assertIn("slug = f\"gha-{run_id}-{run['run_attempt']}\"", monitor)
        # Analyzer and verifier write their progress to standard error, which a plain pipe leaves out.
        self.assertRegex(scan, r'make "\$TARGET" [^|]* 2>&1 \\\n\s+\| tee "\$RUNNER_TEMP/scan.log"')
        self.assertLess(scan.index("unset PUSHWARD_TOKEN"), scan.index('make "$TARGET"'))
        name = re.search(r"^name: (.+)$", scan, re.M)[1]
        self.assertIn('run["path"].startswith(".github/workflows/scan-suite.yml")', monitor)
        self.assertIn(name, monitor)


class MonitorTest(unittest.TestCase):
    """The script in pushward.yml, against a fake GitHub and a fake PushWard."""

    def monitor(self, looks, path=".github/workflows/scan-suite.yml", reports=None):
        """The states sent. looks: per look the running step and the minutes it runs, None once the run is over;
        reports: {look: state the scan itself sends after it}."""
        text = (ROOT / ".github/workflows/pushward.yml").read_text()
        script = textwrap.dedent(re.search(r"<<'PY'\n(.*?)\n +PY\n", text, re.S)[1])
        sent, shown, look = [], {}, [0]

        def urlopen(request, timeout):
            url, now = request.full_url, looks[min(look[0], len(looks) - 1)]
            answer = {}
            if "pushward" in url:
                if request.method == "PATCH":
                    shown.update(json.loads(request.data)["content"])
                    sent.append(shown["state"])
                answer = {"content": dict(shown)}
            elif url.endswith("per_page=100"):
                steps = []
                if now:
                    start = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(minutes=now[1])
                    steps = [{"name": now[0], "status": "in_progress", "started_at": f"{start:%Y-%m-%dT%H:%M:%SZ}"}]
                answer = {"jobs": [{"name": "Scan", "status": "in_progress" if now else "completed", "steps": steps}]}
            else:
                answer = {"status": "in_progress" if now else "completed", "conclusion": None if now else "success"}
            return io.BytesIO(json.dumps(answer).encode())

        def sleep(seconds):
            if reports and look[0] in reports:
                shown["state"] = reports[look[0]]
            look[0] += 1

        with tempfile.TemporaryDirectory() as directory:
            event = Path(directory) / "event.json"
            event.write_text(json.dumps({"workflow_run": {"id": 1, "run_attempt": 1, "name": "x", "path": path}}))
            env = {"GITHUB_EVENT_PATH": str(event), "GITHUB_REPOSITORY": "o/r", "GH_TOKEN": "g", "PUSHWARD_TOKEN": "p"}
            with mock.patch.dict(os.environ, env), mock.patch("urllib.request.urlopen", urlopen), \
                    mock.patch("time.sleep", sleep), contextlib.redirect_stdout(io.StringIO()):
                exec(compile(script, "pushward.yml", "exec"), {})
        return sent

    def test_a_scan_that_reports_nothing_names_its_long_step_once(self):
        sent = self.monitor([("Check out", 0), ("Measure", 1), ("Measure", 4), ("Measure", 4), None])
        self.assertEqual([re.sub(r"\d\d:\d\d", "HH:MM", s) for s in sent],
                         ["Vorbereitung", "Läuft seit HH:MM: Measure", "success"])

    def test_the_phase_a_scan_reports_stays(self):
        sent = self.monitor([("Run", 0), ("Run", 4), ("Later", 5), None], reports={0: "5 % · Controls (4/8)"})
        self.assertEqual(sent, ["Vorbereitung", "success"])

    def test_other_workflows_show_their_job(self):
        self.assertEqual(self.monitor([("Run", 9), None], path=".github/workflows/score-run.yml"), ["Scan", "success"])


if __name__ == "__main__":
    unittest.main()
