"""Readiness and setup requests for a target app, for run-suite.py --verify.

Runs with the Python of the verifier image, in the network namespace of the
app's container, so 127.0.0.1 is the app. With --local-verifier it runs with
the suite's Python against the port published on 127.0.0.1. Standard library only.

  probe.py wait URL SECONDS       wait until URL answers with a status below 400
  probe.py setup BASE_URL STEPS   send the setup requests of [targets.<name>.app]

A setup step is {"path": "/...", "method": "GET" or "POST", "form": {...},
"csrf": "field", "expect": "text"}. Without method, a step with a form is a
POST, else a GET. With csrf, the step first reads path and adds the hidden
input of that name to the form. With expect, the response must contain that
text. Cookies carry over from step to step.
"""

import html
import http.cookiejar
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

TIMEOUT = 10  # seconds per request
LIMIT = 1 << 20  # bytes read of a response


def fetch(opener: urllib.request.OpenerDirector, url: str, data: bytes | None = None) -> tuple[int, str]:
    try:
        with opener.open(url, data=data, timeout=TIMEOUT) as response:
            return response.status, response.read(LIMIT).decode("utf-8", "replace")
    except urllib.error.HTTPError as err:
        return err.code, err.read(LIMIT).decode("utf-8", "replace")


def wait(url: str, seconds: int) -> int:
    opener = urllib.request.build_opener()
    deadline = time.monotonic() + seconds
    last = "no answer"
    while time.monotonic() < deadline:
        try:
            status, _ = fetch(opener, url)
            if status < 400:
                print(f"{url} answered {status}")
                return 0
            last = f"status {status}"
        except OSError as err:
            last = str(err)
        time.sleep(2)
    print(f"{url} not ready after {seconds}s: {last}", file=sys.stderr)
    return 1


def hidden_value(page: str, name: str) -> str | None:
    tag = re.search(r"<input[^>]*\bname=[\"']%s[\"'][^>]*>" % re.escape(name), page, re.I)
    value = tag and re.search(r"\bvalue=[\"']([^\"']*)[\"']", tag.group(0), re.I)
    return html.unescape(value.group(1)) if value else None


def setup(base: str, steps: list[dict]) -> int:
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    for step in steps:
        url = base + step["path"]
        form = dict(step.get("form", {}))
        if step.get("csrf"):
            _, page = fetch(opener, url)
            token = hidden_value(page, step["csrf"])
            if token is None:
                print(f"{step['path']}: no hidden input {step['csrf']}", file=sys.stderr)
                return 1
            form[step["csrf"]] = token
        method = step.get("method", "POST" if form else "GET")
        data = urllib.parse.urlencode(form).encode() if method == "POST" else None
        status, body = fetch(opener, url, data)
        if status >= 400 or step.get("expect", "") not in body:
            missing = f", without {step['expect']!r}" if status < 400 else ""
            print(f"{method} {step['path']}: status {status}{missing}", file=sys.stderr)
            return 1
        print(f"{method} {step['path']}: status {status}")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) == 3 and argv[0] == "wait":
        return wait(argv[1], int(argv[2]))
    if len(argv) == 3 and argv[0] == "setup":
        return setup(argv[1].rstrip("/"), json.loads(argv[2]))
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
