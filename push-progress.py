#!/usr/bin/env python3
"""Reports the progress of a scan to PushWard while it runs, for `.github/workflows/scan-suite.yml`.

Follows the console output of the Makefile target: the analyzer prints its phase and its own estimate of
the work completed, the verifier its test plan and a heading per test. Only phase names, counts and a
percentage are sent, no text from the scanned app. pushward.yml creates the Live Activity and ends it; until
it exists, PushWard answers 404 and the next look tries again. A failure here never fails the scan.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.pushward.app/activities"
LOOK_SECONDS = 20
# PushWard's free plan has 250 updates a month: a new phase is sent, within one only every so many points.
STEP = 5
# The assessment's part of a full test; in published Juice Shop runs the verification took about twice as long.
ASSESS_PART = 1 / 3
ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")
PHASE = re.compile(r"^━━ (\d)/(\d) (Reconnaissance|Architecture|Trust boundaries|Controls|Threat analysis"
                   r"|Consolidation|Abuse cases|Finalization) ━")
ESTIMATE = re.compile(r"^\d\d:\d\d:\d\d .*\s~?(\d{1,3})%\s*$")
# "Test plan     53 of 69 findings will be tested (72 runs with their locations and variants)"
PLAN = re.compile(r"^Test plan\s+(\d+) of \d+ findings will be tested(?: \((\d+) runs)?")
TEST = re.compile(r"^── \d+/\d+ T-\d+ · ")


class Progress:
    """How far the scans of a job are, from the lines of their console output."""

    def __init__(self, target: str, depth: str) -> None:
        full = "-full-test" in target
        self.assess = full or "-assess" in target
        self.verify = full or "-verify" in target
        self.scans = 3 if depth == "all" else 1
        self.scan = -1          # the running scan, counted from 0
        self.phase = ""         # what is shown; a change of it is sent at once
        self.detail = ""
        self.tests = self.test = 0
        self.done = 0.0         # of all scans, 0 to 1; never goes back

    def _at(self, part: float, verifying: bool) -> None:
        if self.assess and self.verify:
            part = ASSESS_PART + part * (1 - ASSESS_PART) if verifying else part * ASSESS_PART
        self.done = max(self.done, min((max(self.scan, 0) + part) / self.scans, 1.0))

    def line(self, text: str) -> None:
        text = ANSI.sub("", text).rstrip()
        if found := PHASE.match(text):
            if found[1] == "1":
                self.scan += 1
            self.phase = self.detail = f"{found[3]} ({found[1]}/{found[2]})"
            self.tests = 0
            self._at(0.0, False)
        elif found := PLAN.match(text):
            if not self.assess:
                self.scan += 1
            self.tests, self.test = int(found[2] or found[1]), 0
            self.phase, self.detail = "Verifikation", f"Verifikation, {self.tests} Tests"
            self._at(0.0, True)
        elif self.tests and TEST.match(text):
            self.test = min(self.test + 1, self.tests)
            self.detail = f"Verifikation, Test {self.test} von {self.tests}"
            self._at((self.test - 1) / self.tests, True)
        elif self.phase and not self.tests and (found := ESTIMATE.match(text)):
            self._at(min(int(found[1]), 100) / 100, False)

    def content(self) -> dict:
        percent = int(self.done * 100)
        return {"progress": percent / 100, "state": f"{percent} % · {self.detail}"}


def due(progress: Progress, sent: tuple[str, float] | None) -> bool:
    return bool(progress.phase) and (
        sent is None or progress.phase != sent[0] or progress.done - sent[1] >= STEP / 100)


def send(slug: str, token: str, content: dict) -> None:
    request = urllib.request.Request(
        f"{API}/{slug}", method="PATCH",
        data=json.dumps({"content": {"template": "generic", **content}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/merge-patch+json",
                 "Accept": "application/json", "User-Agent": "pushward-monitor"})
    with urllib.request.urlopen(request, timeout=30) as answer:
        answer.read()


def main() -> int:
    parser = argparse.ArgumentParser(description="Reports the progress of a scan to PushWard.")
    parser.add_argument("log", type=Path, help="console output of the scan, still being written")
    parser.add_argument("--slug", required=True, help="the Live Activity, as pushward.yml names it")
    parser.add_argument("--target", required=True, help="Makefile target, e.g. juice-shop-full-test-browser")
    parser.add_argument("--depth", default="standard")
    opts = parser.parse_args()
    token = os.environ.get("PUSHWARD_TOKEN")
    if not token:
        return 0
    progress, sent, rest = Progress(opts.target, opts.depth), None, ""
    with open(opts.log, encoding="utf-8", errors="replace") as log:
        while True:
            *lines, rest = (rest + log.read()).split("\n")
            for line in lines:
                progress.line(line)
            if due(progress, sent):
                try:
                    send(opts.slug, token, progress.content())
                    sent = progress.phase, progress.done
                except urllib.error.HTTPError as error:
                    if error.code not in (404, 429) and error.code < 500:
                        print(f"PushWard refused the progress: HTTP {error.code}; no more is sent", file=sys.stderr)
                        return 0
                except OSError:
                    pass  # the next look tries again
            time.sleep(LOOK_SECONDS)


if __name__ == "__main__":
    sys.exit(main())
