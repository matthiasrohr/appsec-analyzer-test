"""push-progress.py against the console output of published runs."""

import importlib.util
import re
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()
