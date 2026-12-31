# Shortcuts for run-suite.py, see README.md.
#
# Form: make <target>-<action> [ANALYZER=branch] [DEPTH=depth] [PROFILE=name] [ARGS=options]
#   ANALYZER  analyzer branch of /home/mrohr/appsec-analyzer   default dev
#   DEPTH     quick, standard or thorough                      default standard
#   PROFILE   analyzer model profile, e.g. codex               default claude (suite.toml)
#             (GPT via OpenAI API, needs OPENAI_API_KEY); results get the suffix _codex
#   ARGS      more run-suite.py options; --commit puts the run into results/ and
#             commits it, --resume continues an interrupted run
#
# Most used:
#
#   make juice-shop-assess DEPTH=quick                 Juice Shop with dev, quick; stays in .work/runs
#   make juice-shop-assess DEPTH=quick ARGS=--commit   the same, then into results/ and committed
#   make juice-shop-assess ANALYZER=feat/analyzer-module-boundaries DEPTH=quick ARGS=--commit
#                                                      the same with a feature branch of the analyzer
#   ./compare-runs.py juice-shop feat/analyzer-module-boundaries --depth quick
#                                                      that run against the newest dev run, quick
#   make juice-shop-assess DEPTH=quick PROFILE=codex ARGS=--commit
#                                                      the same with GPT through the OpenAI API
#   ./compare-runs.py juice-shop dev --profile codex --depth quick
#                                                      that run against the newest dev run with Claude
#   make branches                                      feature branches and which to test next
#   make publish-all                                   every finished run in .work/runs not yet in
#                                                      results/: copied there and committed; then git push
#   make site                                          results/ as a website in .work/site, as on GitHub Pages
#
# All shortcuts:
#
#   make list                         the targets; ✓ under App: verifiable
#   make branches                      the analyzer's feature branches and which to test next
#   make juice-shop-full               full-test, then the Claude review; local only
#   make juice-shop-review             the Claude review of the latest complete run
#   make juice-shop-full-test          assessment, app and verifier, all in Docker
#   make dvwa-full-test DEPTH=quick
#   make juice-shop-assess             only the assessment, in Docker; starts no app
#   make juice-shop-assess-base-url    only the assessment, against the app in Docker:
#                                      the analyzer gets --base-url; no verifier
#   make juice-shop-assess ARGS=--sca  the assessment with the check of the app's dependencies;
#                                      also with -full-test and -assess-base-url
#   make juice-shop-verify             only the verifier, against results/
#   make juice-shop-full-test ARGS="--verify-minutes 100"
#                                      the verification with 100 minutes instead of 120 (standard)
#   make juice-shop-verify ARGS="--verify-findings T-026,T-068"
#                                      only these findings, or a class with --verify-category xss;
#                                      published beside the assessment's full verification
#   make juice-shop-check              app, setup and logins; tests no finding
#   make juice-shop-full-test-browser  as full-test, the verifier from a venv with its proof
#                                      browser; also -verify-browser and -check-browser
#   make juice-shop-publish            the latest complete run to results/, committed
#
# Runs stay in .work/runs until they are published; the summary at the end
# names the command.
#
# Per application. A full test needs an app in suite.toml, ✓ in make list:
#
#   make juice-shop-full-test          OWASP Juice Shop: TypeScript, Express, Angular
#   make dvwa-full-test                DVWA: PHP, MariaDB
#   make vampi-full-test               VAmPI: Python, Flask REST API
#   make dvws-node-full-test           DVWS-Node: Node.js, REST, GraphQL, SOAP
#   make aspgoat-full-test             AspGoat: C#, ASP.NET Core MVC
#   make vulnerable-symfony-full-test  VulnerableSymfony: PHP, Symfony, MySQL
#   make vampi-check                   VAmPI: app, /createdb and logins only
#   make dvwa-full-test DEPTH=thorough
#
# The other targets have no app; they get the assessment only:
#
#   make webgoat-assess                OWASP WebGoat: Java, Spring Boot
#   make nodegoat-assess               OWASP NodeGoat: Node.js, Express, MongoDB
#   make crapi-assess                  OWASP crAPI: API microservices
#   make pygoat-assess DEPTH=quick     PyGoat: Python, Django
#   make dvla-assess                   Damn Vulnerable LLM Agent
#   make dvmcp-assess                  Damn Vulnerable MCP Server
#   make terragoat-assess              TerraGoat: Terraform
#   make insecure-spring-app-assess        Java, Spring Boot
#   make insecure-large-spring-app-assess  Java, Spring Boot, 50 services
#   make insecure-python-app-assess        Python, FastAPI, Django
#   make insecure-ai-app-assess            Python, FastAPI, LangGraph agent
#   make dvsa-assess                   OWASP DVSA: serverless on AWS
#   make vulnerable-mcp-lab-assess     Vulnerable MCP Servers Lab
#   make dvrestaurant-assess           Damn Vulnerable RESTaurant: FastAPI
#   make kubernetes-goat-assess        Kubernetes Goat
#   make dvwp-assess                   Damn Vulnerable WordPress
#
# Reference targets, not intentionally vulnerable:
#
#   make spring-petclinic-assess      Java, Spring Boot
#   make jhipster-sample-app-assess   Java, Spring Boot, Angular
#   make eshop-assess                 C#, ASP.NET Core microservices
#   make lobsters-assess              Ruby on Rails
#   make miniflux-assess              Go, PostgreSQL
#   make linkding-assess              Python, Django
#   make umami-assess                 Next.js, Prisma
#   make saleor-assess                Python, Django, GraphQL API
#   make ory-kratos-assess            Go, REST API, identity
#   make github-mcp-server-assess     Go, MCP server
#   make online-boutique-assess       gRPC microservices, Kubernetes
#   make wagtail-assess               Python, Django CMS
#   make strapi-assess                TypeScript, headless CMS
#   make ghost-assess                 TypeScript, Node.js CMS
#   make wordpress-assess             PHP, CMS
#   make bookstack-assess             PHP, Laravel
#
# The summary at the end shows the total cost, split into assessment and
# verification after a full test.
#
# Security score: security-score from appsec-tools against every target at the
# commit score.toml pins; no model calls, no cost. A target passes when
# security-score prints an overall number for it.
#
#   make score-all                     every target
#   make score-ref                     only the reference apps (vulnerable = false)
#   make juice-shop-score              one target
#   make score-all TOOLS=some-branch   another appsec-tools branch
#   make score-publish                 the latest run to results/score, committed
#   make score-pin                     every target to its latest commit; PIN="dvwa" for one
#
# Compatibility run: the chosen targets up to the end of the phase controls,
# one line each; details only for a scan that did not get there.
#
#   make compat COMPAT="juice-shop dvwa"
#   make compat COMPAT="'*goat'" PAUSE_AFTER=architecture ANALYZER=main
#   make compat COMPAT=dvwa ANALYZER=feature/x   a feature branch of the analyzer
#   make compat-all                    every target in COMPAT_ALL below

DEPTH ?= standard
ANALYZER ?= dev
# Empty: the profile from suite.toml. codex-cli and copilot-cli need their CLI login and do not
# run in the container that -assess and -full-test use; start them with ./run-suite.py, see README.md.
PROFILE ?=
PROFILE_ARG = $(if $(PROFILE),--profile $(PROFILE))
VERIFIER ?= dev
# Extra run-suite.py options, as the GitHub workflow passes them.
ARGS ?=
# make compat: the targets or patterns, the phase to stop after and the depth.
COMPAT ?=
# PAUSE_AFTER: the phase after which the analyzer stops, in run order:
#   reconnaissance, architecture, trust-boundaries, controls, threat-analysis,
#   consolidation, abuse-cases
# controls is the last phase that runs once for the whole system; from
# threat-analysis on, work and cost grow with the number of components.
PAUSE_AFTER ?= controls
COMPAT_DEPTH ?= quick
# Budget of each app in USD; most of it stays unused when the run stops early.
COMPAT_BUDGET ?= 40
# make compat-all: every target of suite.toml by name; tests/test_run_suite.py
# fails when a target is missing here.
COMPAT_ALL = \
	juice-shop dvwa webgoat vulnerableapp nodegoat crapi vampi dvga dvws-node pygoat \
	railsgoat govwa oopssec-store aspgoat vulnerable-symfony dvla finbot dvmcp terragoat \
	wrongsecrets androgoat \
	insecure-spring-app insecure-large-spring-app insecure-python-app insecure-ai-app \
	dvsa vulnerable-mcp-lab dvrestaurant kubernetes-goat dvwp \
	spring-petclinic jhipster-sample-app eshop lobsters miniflux linkding umami \
	saleor ory-kratos github-mcp-server online-boutique wagtail strapi ghost \
	wordpress bookstack
COMPAT_RUN = ./run-suite.py --container --compact --pause-after $(PAUSE_AFTER) --analyzer $(ANALYZER) $(PROFILE_ARG) --depth $(COMPAT_DEPTH) --budget $(COMPAT_BUDGET) $(ARGS)

# appsec-tools branch for the security score.
TOOLS ?= main
PIN ?=

.PHONY: list branches publish-all site compat compat-all score-all score-ref score-publish score-pin
list:
	./run-suite.py --list

branches:
	./run-suite.py --branches

# Every complete run of every target and depth that is not published yet, oldest first.
publish-all:
	./run-suite.py --publish --all-runs --depth all '*'

site:
	@./build-site.py

compat:
	@test -n "$(COMPAT)" || { echo 'make compat needs COMPAT="target ..."; all targets: make compat-all'; exit 2; }
	$(COMPAT_RUN) $(COMPAT)

compat-all:
	$(COMPAT_RUN) $(COMPAT_ALL)

# score-suite.py exits 1 when targets miss their expectations, which its summary
# already reports; only a failure of the suite itself (exit 2 or more) fails make.
SCORE_OK = || [ $$? -le 1 ]

score-all:
	@./score-suite.py --tools $(TOOLS) $(ARGS) $(SCORE_OK)

score-ref:
	@./score-suite.py --tools $(TOOLS) --kind ref $(ARGS) $(SCORE_OK)

score-publish:
	./score-suite.py --publish

score-pin:
	./score-suite.py --pin $(PIN)

%-score:
	@./score-suite.py --tools $(TOOLS) $(ARGS) $* $(SCORE_OK)

%-full-test:
	./run-suite.py --container --verify --analyzer $(ANALYZER) $(PROFILE_ARG) --verifier $(VERIFIER) --depth $(DEPTH) $(ARGS) $*

%-assess:
	./run-suite.py --container --analyzer $(ANALYZER) $(PROFILE_ARG) --depth $(DEPTH) $(ARGS) $*

%-assess-base-url:
	./run-suite.py --container --with-base-url --analyzer $(ANALYZER) $(PROFILE_ARG) --depth $(DEPTH) $(ARGS) $*

%-verify:
	./run-suite.py --verify-only --analyzer $(ANALYZER) $(PROFILE_ARG) --verifier $(VERIFIER) --depth $(DEPTH) $(ARGS) $*

%-check:
	./run-suite.py --verify-only --dry-run --analyzer $(ANALYZER) $(PROFILE_ARG) --verifier $(VERIFIER) --depth $(DEPTH) $(ARGS) $*

%-full-test-browser:
	./run-suite.py --container --verify --local-verifier --analyzer $(ANALYZER) $(PROFILE_ARG) --verifier $(VERIFIER) --depth $(DEPTH) $(ARGS) $*

%-verify-browser:
	./run-suite.py --verify-only --local-verifier --analyzer $(ANALYZER) $(PROFILE_ARG) --verifier $(VERIFIER) --depth $(DEPTH) $(ARGS) $*

%-check-browser:
	./run-suite.py --verify-only --dry-run --local-verifier --analyzer $(ANALYZER) $(PROFILE_ARG) --verifier $(VERIFIER) --depth $(DEPTH) $(ARGS) $*

%-publish:
	./run-suite.py --publish --depth $(DEPTH) $*

# Interactive: Claude with this machine's login; not for the GitHub workflows.
%-full:
	$(MAKE) --no-print-directory $*-full-test
	$(MAKE) --no-print-directory $*-review

%-review:
	./run-suite.py --review --depth $(DEPTH) $*
