#!/usr/bin/env python3
"""Print the GitHub repository that holds the verifier at a branch, for the workflows.

The verifier is the directory verifier/ of appsec-analyzer. Branches from before its move have no such
directory there; the same branch name then means the former repository appsec-verifier.
"""

import argparse
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

REPOSITORY = "appsec-foundry/appsec-analyzer"
FORMER_REPOSITORY = "appsec-foundry/appsec-verifier"


def repository(branch: str) -> str:
    """REPOSITORY when its branch has verifier/, else FORMER_REPOSITORY. Any answer of GitHub but
    found and not found raises, so that a failed request never selects the former repository."""
    query = urllib.parse.urlencode({"ref": branch})
    request = urllib.request.Request(f"https://api.github.com/repos/{REPOSITORY}/contents/verifier/setup.py?{query}",
                                     headers={"Accept": "application/vnd.github+json"})
    if token := os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30):
            return REPOSITORY
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return FORMER_REPOSITORY
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("branch")
    try:
        print(repository(parser.parse_args().branch))
    except (OSError, ValueError) as err:
        print(f"cannot ask GitHub where the verifier is: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
