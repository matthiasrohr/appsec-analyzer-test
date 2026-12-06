# Shortcuts for run-suite.py, see README.md.
#
#   make list                          the targets; ✓ under App: verifiable
#   make juice-shop-full-test          assessment, app and verifier, all in Docker
#   make dvwa-full-test DEPTH=quick
#   make juice-shop-assess             only the assessment, in Docker; starts no app
#   make juice-shop-verify             only the verifier, against results/
#   make juice-shop-check              app, setup and logins; tests no finding

DEPTH ?= standard
ANALYZER ?= dev
VERIFIER ?= main

.PHONY: list
list:
	./run-suite.py --list

%-full-test:
	./run-suite.py --container --verify --analyzer $(ANALYZER) --verifier $(VERIFIER) --depth $(DEPTH) $*

%-assess:
	./run-suite.py --container --analyzer $(ANALYZER) --depth $(DEPTH) $*

%-verify:
	./run-suite.py --verify-only --verifier $(VERIFIER) --depth $(DEPTH) $*

%-check:
	./run-suite.py --verify-only --dry-run --verifier $(VERIFIER) --depth $(DEPTH) $*
