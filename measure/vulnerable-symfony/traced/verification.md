# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.yaml · [the Analyzer's report](../../../../../../results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.html)
- **Run:** 2027-01-01 14:46 CET · AppSec Verifier 0.1.2.dev0 (5a292a10, 2027-01-01) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2027-01-01 14:45 CET
- **Run plan:** made by the model before the first test, see [the plan](#run-plan)
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 8/8 scheduled findings started (100%) · 9/9 runs including variants
- **Confirmed in code, no runtime result** 3 other · 1 insufficient evidence · 1 no progress (by attempt)
- **Weakness only in code, no runtime result** 1 model failure · 1 other · 1 no progress · 1 limit reached (by attempt)
- **Test agent** 106 model calls · 1031.93s · $1.6529 at API prices
- **Technical QA** 10 model calls · 116.62s · $0.4179 at API prices

## Summary

🟦 4 confirmed in code · ⚪ 4 weakness only · 8 of 31 findings selected · no rating changed

**Confirmed by assessment severity** none

**Findings requiring review (3)**

- [T-012](#t-012) · Technical QA needs attention
- [T-005](#t-005) · Technical QA needs attention
- [T-002](#t-002) · Technical QA needs attention

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Weakness only | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| Access control | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| Server-Side Request Forgery (SSRF) | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Cross-Site Scripting (XSS) | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Template injection | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Command injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for. Weakness only covers findings the static analysis showed as a weakness without a self-standing exploit, where the runtime test gave no result.

### SQL injection · 0 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-003](#t-003) · SQL injection in login credential lookup — UserRepository.php:74 | 🔴 Critical | Runtime test: no result. No proof: the test ran, but the true and false conditions got the same answer, so the answer does not show the injected condition. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-012](#t-012) · SQL injection in blog search — PostRepository.php:64 | 🔴 Critical | Runtime test: no result. Agent stuck: it used the finding's three test plans without a proof. A new run may get further. |

### Access control · 0 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| ⚪ Weakness only · Technical QA needs attention | [T-005](#t-005) · Admin operations lack a role check — AdminController.php:32 | 🔴 Critical | Runtime test: no result. Model call failed: Claude CLI call failed: action_called_as_tool. A new run may get further. |
| ⚪ Weakness only | [T-020](#t-020) · Missing ownership checks on user account routes — UserController.php:41 | 🟠 High | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |

### Server-Side Request Forgery (SSRF) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-017](#t-017) · SSRF — Avatar.php:18 | 🟠 High | Runtime test: no result. Agent's assessment: The finding's declared route POST /user/avatar/url/{user} requires the caller's own existing user id in the path (the controller's self-check at line 118 rejects any id other  |

### Cross-Site Scripting (XSS) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| ⚪ Weakness only | [T-011](#t-011) · Stored XSS in post comments — post.html.twig:40 | 🟠 High | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |

### Template injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| ⚪ Weakness only | [T-006](#t-006) · Server-side template injection — TemplateFromStringExtension.php:22 | 🔴 Critical | Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |

### Command injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code (2 locations) · Technical QA needs attention | [T-002](#t-002) · Shell command injection | 🔴 Critical | Runtime test: no result. Agent's assessment: The finding instructs verifying only the Analytics.php:32 sink, which requires sending a crafted HTTP Referer header containing shell metacharacters in a GET / request. |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · ⚪ weakness only in the static analysis of AppSec Analyzer, without a result of the runtime test; its exploitability stays open · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

## Tested findings

### SQL injection

<a id="t-003"></a>
#### 🟦 T-003 · SQL injection in login credential lookup — UserRepository.php:74

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-89 · injection | clear | 2027-01-01 14:48 CET | [F-003](../../../../../../results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.html#t-003) |

Runtime test: no result. No proof: the test ran, but the true and false conditions got the same answer, so the answer does not show the injected condition.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /login` | anonymous | 200, 1471 bytes |
| 4 | `POST /login` | anonymous | 200, 1471 bytes |
| 5 | `POST /login` | anonymous | 200, 1471 bytes |
| 6 | `POST /login` | anonymous | 200, 1471 bytes |
| 7 | `POST /login` | anonymous | 200, 1471 bytes |
| 8 | `POST /login` | anonymous | 200, 1471 bytes |
| 9 | `POST /login` | anonymous | 200, 1471 bytes |
| 10 | `POST /login` | anonymous | 200, 1471 bytes |
| 11 | `POST /login` | anonymous | 200, 1471 bytes |
| 12 | `POST /login` | anonymous | 200, 1471 bytes |
| 13 | `POST /login` | anonymous | 200, 1471 bytes |
| 14 | `POST /login` | anonymous | 200, 1471 bytes |
| 22 | `POST /login` | anonymous | 200, 1471 bytes |
| 23 | `POST /login` | anonymous | 200, 1471 bytes |
| 24 | `POST /login` | anonymous | 200, 1471 bytes |
| … | 7 more in the HAR file | | |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/login` as code.
- **Test** — Recorded 22 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — the true and false conditions got the same answer, so the answer does not show the injected condition.
- **Runtime test** — no result. No proof: the test ran, but the true and false conditions got the same answer, so the answer does not show the injected condition.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /login
Responses  baseline 200, 1471 B; crafted 200 · 200, 1471 B

the agent said: "The email field is concatenated unescaped into the raw SQL login query (UserRepository.php:74); appending a true predicate after closing the string literal makes the WHERE clause match a row and log in, while a false predicate returns no row and shows an 'Invalid credentials' flash error."

experiment check: the true and false predicates did not separate the observation into two classes; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first  (plain: the true and false conditions got the same answer, so the answer does not show the injected condition)
```

</details>

Cross-run key `src/repository/userrepository.php|CWE-89` · files: `evidence/T-003-ce3d7c025922dc20-poc.har` · [test details](#details-t-003)

<a id="t-012"></a>
#### 🟦 T-012 · SQL injection in blog search — PostRepository.php:64

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-89 · injection | needs-attention | 2027-01-01 14:50 CET | [F-012](../../../../../../results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.html#t-012) |

Runtime test: no result. Agent stuck: it used the finding's three test plans without a proof. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /search?s=test%27` | anonymous | 500, 1017 bytes |
| 4 | `GET /search?s=test%27%27` | anonymous | 200, 1284 bytes |
| 5 | `GET /search?s=test%22` | anonymous | 200, 1283 bytes |
| 6 | `GET /search?s=test%22%22` | anonymous | 200, 1284 bytes |
| 7 | `GET /search?s=test%60` | anonymous | 200, 1283 bytes |
| 8 | `GET /search?s=test%60%60` | anonymous | 200, 1284 bytes |
| 9 | `GET /search?s=test%27` | anonymous | 500, 1017 bytes |
| 10 | `GET /search?s=test%27%27` | anonymous | 200, 1284 bytes |
| 11 | `GET /search?s=test%22` | anonymous | 200, 1283 bytes |
| 12 | `GET /search?s=test%22%22` | anonymous | 200, 1284 bytes |
| 13 | `GET /search?s=test%60` | anonymous | 200, 1283 bytes |
| 14 | `GET /search?s=test%60%60` | anonymous | 200, 1284 bytes |
| 17 | `GET /search?s=test` | anonymous | 200, 5028 bytes |
| 18 | `GET /search?s=%27++UNION+SELECT+NULL%2C%276c875f685d3a%27%7C%7C%276b84f0f9da88%27%2CNULL%…` | anonymous | 500, 1017 bytes |
| 21 | `GET /search?s=test` | anonymous | 200, 5028 bytes |
| … | 13 more in the HAR file | | |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/search` as code.
- **Test** — Recorded 28 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — the generated marker did not return through the query channel for its control.
- **Runtime test** — no result. Agent stuck: it used the finding's three test plans without a proof.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /search
Responses  baseline 200, 5028 B; crafted 500 · 200 · 500, 1017 B · 200, 13044 B · 200, 13045 B

the agent said: "The s parameter is concatenated unescaped into a raw SQL UNION query; using CONCAT() instead of || (which MySQL treats as logical OR) will let the marker string appear intact in the title field at column 2."

experiment check: the generated marker did not return through the query channel for its control
```

</details>

Cross-run key `src/repository/postrepository.php|CWE-89` · files: `evidence/T-012-ff654812a285bc53-poc.har` · [test details](#details-t-012)

### Access control

<a id="t-005"></a>
#### ⚪ T-005 · Admin operations lack a role check — AdminController.php:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-862 · access control | needs-attention | 2027-01-01 14:53 CET | [F-005](../../../../../../results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.html#t-005) |

Runtime test: no result. Model call failed: Claude CLI call failed: action_called_as_tool. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/user/role/{user}` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Model call failed: Claude CLI call failed: action_called_as_tool.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /user/role/{user}

the agent said: "An authenticated non-admin account-1 can POST role=1 to /user/role/{own id} with no role check, self-promoting to admin."
```

</details>

Cross-run key `src/controller/admincontroller.php|CWE-862` · [test details](#details-t-005)

<a id="t-020"></a>
#### ⚪ T-020 · Missing ownership checks on user account routes — UserController.php:41

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2027-01-01 14:58 CET | [F-020](../../../../../../results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.html#t-020) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /user` | account-1 | 200, 3357 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/user/password/{user}` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /user/password/{user}

the agent said: "POST /user/password/{user} changes the target user's password without checking that {user} matches the logged-in session, allowing account-1 to overwrite account-2's password."
```

</details>

Cross-run key `src/controller/usercontroller.php|CWE-639` · files: `evidence/T-020-fede9781994cd874-poc.har` · [test details](#details-t-020)

### Server-Side Request Forgery (SSRF)

<a id="t-017"></a>
#### 🟦 T-017 · SSRF — Avatar.php:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | clear | 2027-01-01 14:59 CET | [F-017](../../../../../../results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.html#t-017) |

Runtime test: no result. Agent's assessment: The finding's declared route POST /user/avatar/url/{user} requires the caller's own existing user id in the path (the controller's self-check at line 118 rejects any id other than the authenticated user's own).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /user/profile` | account-1 | 404, 993 bytes |
| 2 | `GET /user/me` | account-1 | 404, 993 bytes |
| 4 | `GET /user` | account-1 | 200, 3357 bytes |
| 6 | `GET /user` | account-1 | 200, 3357 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding's declared route POST /user/avatar/url/{user} requires the caller's own existing user id in the path (the controller's self-check at line 118 rejects any id other than the authenticated user's own).

Cross-run key `src/services/avatar.php|CWE-918` · files: `evidence/T-017-88139813df1fe74d-poc.har`, `evidence/T-017-88139813df1fe74d-ssrf-http-1.png` · [test details](#details-t-017)

### Cross-Site Scripting (XSS)

<a id="t-011"></a>
#### ⚪ T-011 · Stored XSS in post comments — post.html.twig:40

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2027-01-01 15:00 CET | [F-011](../../../../../../results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.html#t-011) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /` | account-1 | 200, 13404 bytes |
| 2 | `GET /` | account-1 | 200, 13404 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it kept repeating a step it had already taken.

Cross-run key `templates/blog/post.html.twig|CWE-79` · files: `evidence/T-011-9bbdf120f1a14023-poc.har`, `evidence/T-011-9bbdf120f1a14023-stored-xss-in-post-comments-http-1.png` · [test details](#details-t-011)

### Template injection

<a id="t-006"></a>
#### ⚪ T-006 · Server-side template injection — TemplateFromStringExtension.php:22

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-1336 · injection | not-reviewed | 2027-01-01 15:01 CET | [F-006](../../../../../../results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.html#t-006) |

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /` | account-1 | 200, 13404 bytes |
| 3 | `GET /post/1` | account-1 | 200, 5852 bytes |
| 11 | `POST /user/about/` | account-1 | 302, 266 bytes |
| 12 | `GET /post/1` | account-1 | 200, 6038 bytes |
| 13 | `POST /user/about/` | account-1 | 302, 266 bytes |
| 14 | `GET /post/1` | account-1 | 200, 6036 bytes |
| 15 | `POST /user/about/` | account-1 | 302, 266 bytes |
| 16 | `GET /post/1` | account-1 | 500, 1017 bytes |
| 17 | `POST /user/about/` | account-1 | 302, 266 bytes |
| 18 | `GET /post/1` | account-1 | 200, 6036 bytes |
| 19 | `POST /user/about/` | account-1 | 302, 266 bytes |
| 20 | `GET /post/1` | account-1 | 200, 6038 bytes |
| 21 | `POST /user/about/` | account-1 | 302, 266 bytes |
| 22 | `GET /post/1` | account-1 | 200, 6036 bytes |
| 23 | `POST /user/about/` | account-1 | 302, 266 bytes |
| … | 39 more in the HAR file | | |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/user/about/` as code.
- **Test** — Recorded 54 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — fresh arithmetic results were not returned in the controls' answers.
- **Verdict** — 🟡 **Undecided.** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /user/about/
Responses  baseline 302, 266 B · 200, 6034 B; crafted 302 · 200 · 500 · 302, 266 B · 200, 6032 B

the agent said: "The about field is stored unsanitized and later compiled by template_from_string, so a Twig arithmetic expression stored via POST /user/about/ will be evaluated server-side, producing a fresh computed value shown when the post the author commented on is viewed, rather than the literal expression text."

experiment check: fresh arithmetic results were not returned in the controls' answers
```

</details>

Cross-run key `src/twig/templatefromstringextension.php|CWE-1336` · files: `evidence/T-006-69e0b1b49ee9ff0f-poc.har`, `evidence/T-006-69e0b1b49ee9ff0f-server-side-template-injection-http-1.png` · [test details](#details-t-006)

### Command injection

<a id="t-002"></a>
#### 🟦 T-002 · Shell command injection

**Confirmed in code** (AppSec Analyzer, static analysis) · 🔴 Critical, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Agent's assessment: The finding instructs verifying only the Analytics.php:32 sink, which requires sending a crafted HTTP Referer header containing shell metacharacters in a GET / request.

**Limits:** 2 of 2 locations tested. Undecided at `src/Services/Analytics.php:32`, `src/Controller/UserController.php:195`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-002)

##### 🟦 Location src/Services/Analytics.php:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-78 · injection | needs-attention | 2027-01-01 15:04 CET | [F-002](../../../../../../results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.html#t-002) |

Runtime test: no result. Agent's assessment: The finding instructs verifying only the Analytics.php:32 sink, which requires sending a crafted HTTP Referer header containing shell metacharacters in a GET / request.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding instructs verifying only the Analytics.php:32 sink, which requires sending a crafted HTTP Referer header containing shell metacharacters in a GET / request.

Cross-run key `src/services/analytics.php|CWE-78`

##### 🟦 Location src/Controller/UserController.php:195 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-78 · injection | clear | 2027-01-01 15:05 CET | [F-002](../../../../../../results/vulnerable-symfony/standard/20270101-090501_dev_5b69b232/appsec-assessment-vulnerable-symfony-standard.html#t-002) |

Runtime test: no result. Agent's assessment: This finding's variant-001 only declares GET /user/avatar/resize/{user} as the request in scope.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: This finding's variant-001 only declares GET /user/avatar/resize/{user} as the request in scope.

Cross-run key `src/services/analytics.php|CWE-78`

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-003"></a>
<details>
<summary>T-003: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /login
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 21
  path: /login
  hypothesis: The email field is concatenated unescaped into the raw SQL login query (UserRepository.php:74); appending
    a true predicate after closing the string literal makes the WHERE clause match a row and log in, while a false
    predicate returns no row and shows an 'Invalid credentials' flash error.
```

**Test agent's explanation** (not proof)

```text
The source shows raw SQL string concatenation of the email parameter without parameter binding (UserRepository.php:74), consistent with the reported vulnerability mechanism. However, runtime verification did not confirm exploitability: the Verifier's control-character probe (steps 3-14) found no engine error difference between break and balance variants, and the boolean true/false predicate experiment (steps 22-31) could not establish a distinguishable response split because the baseline email matched no stored user record, so both true and false predicates returned identical 'no row' responses. QA feedback suggested retrying with a real test-identity email as baseline, but the remaining controller budget (2 decisions) is insufficient to declare and run a new plan_test with send_controls and confirm results. Without a successful behavioural-difference control set or an auth-artifact proof against a protected resource, the injection cannot be confirmed at runtime, though the source-level pattern remains a valid concern worth re-testing with more budget.
```

**Other observations** (not verified)

```text
UserRepository.php:74 builds raw SQL with string interpolation of $email and executes via executeQuery([]) with no bound parameters, matching the reported sink.
Control-character probe (steps 3-14) showed no engine_error differences between break/balance variants for quote/backtick characters.
Boolean predicate test (steps 21-31) failed to produce a true/false split because baseline email matched no existing row; both classes returned identical length-1471 responses.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the true and false predicates did not separate the observation into two classes; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 32 (open). True and false SQL predicates produced identical responses because the baseline email matched no stored user row, so no behavioral split could be observed; this does not refute the hypothesis but leaves it unconfirmed at runtime.
QA interpretation from review 1. Step 1 (observed). Source confirms the email parameter is concatenated unescaped into a raw SQL string with an empty bound-parameter array in getUserLogin, matching the described injection mechanism.
QA interpretation from review 2. Step 32 (observed). Boolean true/false predicate test used a baseline email matching no stored row, so both branches returned identical 'no row' responses; this establishes the test did not reach a distinguishing effect, not that injection is absent.
QA interpretation from review 2. Step 15 (observed). Error-probe with quote/backtick metacharacters produced no backend engine error difference, which is consistent with but does not rule out the concatenation vulnerability (errors may be swallowed by the catch block).
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-012"></a>
<details>
<summary>T-012: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 16
  path: /search
  hypothesis: The s parameter is concatenated unescaped into a raw SQL LIKE query, allowing UNION-based injection
    to read arbitrary data via a marker column.
- step: 20
  path: /search
  hypothesis: The s parameter is concatenated unescaped into a raw SQL LIKE query, allowing UNION-based injection
    to read arbitrary data via a marker column.
- step: 24
  path: /search
  hypothesis: The s parameter is concatenated unescaped into a raw SQL LIKE query, allowing UNION-based injection
    to read arbitrary data via a marker column.
- step: 37
  path: /search
  hypothesis: The s parameter is concatenated unescaped into a raw SQL UNION query; the marker appears in the title
    field if placed at the correct column index matching the post table's actual column order (id, title, content,
    image, date, author_id).
- step: 46
  path: /search
  hypothesis: The s parameter is concatenated unescaped into a raw SQL UNION query; using CONCAT() instead of ||
    (which MySQL treats as logical OR) will let the marker string appear intact in the title field at column 2.
```

**Other observations** (not verified)

```text
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 18, where control 'true #1' got HTTP 500: the template does not form a valid statement there
Experiment without proof: the controls stopped at step 22, where control 'true #1' got HTTP 500: the template does not form a valid statement there
Experiment without proof: the generated marker did not return through the query channel for its control
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 26 (observed). 6-column UNION payload returns HTTP 200 with length 13044 vs 5028 baseline, establishing the payload altered the query structure without a DB error.
QA interpretation from review 1. Step 32 (open). The injected marker string was not found in the visible excerpt of the response; whether the extra bytes correspond to a distinguishable injected row, and where the marker landed, was not confirmed.

The 6-column UNION payload grew response length from 5028 to 13044 bytes (steps 25-30) but the marker string was never located in the read excerpts (steps 32-34). The rationale assumes the injected NULL-date row is pushed out by ORDER BY date DESC, but MySQL DESC typically sorts NULL first, not last, so the row should appear near the top, not be hidden. The real column order of the post table and exact marker placement were not verified against source before concluding exclusion.
Follow-up question: Can you locate the specific anomalous article block introduced by the UNION row (e.g. blank title/image/date) in the full response body, and confirm the real post table column order, rather than assuming the row was excluded by sort order?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-005"></a>
<details>
<summary>T-005: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /user/role/{user}
  hypothesis: An authenticated non-admin account-1 can POST role=1 to /user/role/{own id} with no role check, self-promoting
    to admin.
```

**Test agent's explanation** (not proof)

```text
Claude CLI call failed: action_called_as_tool
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). read_source shows changeRole() sets admin flag directly from request 'role' param with no authorization check in the visible handler code.
QA interpretation from review 1. Step 2 (open). search_source confirms isAdmin flag usage across codebase but does not establish whether the runtime request to the route succeeds for a non-admin caller; actual HTTP execution against the target is still required.
QA interpretation from review 2. Step 1 (observed). Source confirms changeRole() at AdminController.php:27-33 sets admin flag from 'role' form field with no visible authorization check in the handler.
QA interpretation from review 2. Step 5 (open). plan_test for the access-control experiment was accepted but no actual http_request proving the role flip at runtime has been executed or reported yet.

The test has only read source and planned the experiment (plan_test at step 5); no http_request has actually been sent and no marker/second_marker confirmation has been observed. The proof contract requires an authenticated account-1 write that sets the marker, a read showing it, the role-change attempt, and the owner's follow-up read, each as an answered request after the plan. None of that runtime evidence exists yet.
Follow-up question: Will you now send the account-1-authenticated POST to /user/role/{account-1 id} with role=1, then read back account-1's own record/admin-only access to confirm the marker flipped, completing the four required steps of the access-control proof?

Even once the request succeeds, the result should be checked for a rejection (403/redirect to login) rather than a flash success message alone, since Symfony could enforce access control via a firewall/voter not visible in AdminController.php.
Follow-up question: When you send the POST, will you confirm the HTTP response status and any redirect target, not just the rendered flash message, to rule out an out-of-band security.yaml/voter block?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-020"></a>
<details>
<summary>T-020: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /user/password/{user}
  hypothesis: POST /user/password/{user} changes the target user's password without checking that {user} matches
    the logged-in session, allowing account-1 to overwrite account-2's password.
- step: 9
  path: /user/password/{user}
  hypothesis: POST /user/password/{user} changes the target user's password without checking that {user} matches
    the logged-in session, allowing account-1 to overwrite account-2's password.
```

**Test agent's explanation** (not proof)

```text
The accepted access-control plan requires account-1 to first create/own a record whose read-back displays the finding's marker in a text field (write-proof protocol), then have account-2 overwrite that field via POST /user/password/{user} with second_marker, then re-read as account-1. However /user/password/{user} only sets a password hash (md5), which is never echoed back in any GET response (the /user page shows username/email/about, not password), so no readable field exists to carry the marker or second_marker. No alternate creation route or readable field was evidenced for this finding's route, so the required marker read-back chain cannot be constructed within the declared proof protocol. Source inspection (step 1) confirms the handler lacks an ownership check (no comparison of $user to $this->getUser(), unlike uploadAvatar which does compare), consistent with the reported vulnerability, but this is a source observation, not a runtime-proven cross-identity read/write marker chain as required. Budget for further plan_test/http_request attempts is exhausted.
```

**Other observations** (not verified)

```text
Source at UserController.php:41 shows changePassword() has no ownership/identity check comparing {user} to the session user, unlike uploadAvatar() which explicitly checks $user !== $this->getUser() and rejects otherwise.
The password field is never rendered back in any GET response, preventing construction of the required marker-based read-back proof for this route within the session budget.
Prerequisite read: GET /user, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms changePassword(User $user) never compares $user to $this->getUser(), unlike uploadAvatar which explicitly checks $user !== $this->getUser() and rejects with a flash message, establishing the missing-ownership-check pattern asymmetry.
QA interpretation from review 1. Step 6 (observed). GET /user as account-1 shows only username/first/last name/email/admin flag and a change-password form posting to /user/password/{id}; no field renders the password value, so no marker placed via a password write could ever be read back.
QA interpretation from review 1. Step 8 (open). Attempt to use /user/about/ as a marker-bearing substitute route was refused as out of scope for this finding's declared routes, leaving the write-read-overwrite-reread marker chain unbuildable for the password endpoint specifically.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-017"></a>
<details>
<summary>T-017: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding's declared route POST /user/avatar/url/{user} requires the caller's own existing user id in the path (the controller's self-check at line 118 rejects any id other than the authenticated user's own). Attempting this write with account-1's own id (2, confirmed via the password-change form action in the /user page, step 4/7) was refused by the run controller under VER-014 ('must not name an existing record in its path'), and the same happened with id 1. There is no way to invoke this route without naming an existing (the caller's own) record identifier, since the application itself enforces that the path id must equal the logged-in user. This is a structural conflict between the route's required shape and the write-restriction rule, not a missing technical capability on the target side, so the SSRF callback could not be attempted. No out-of-band callback was observed.
```

**Other observations** (not verified)

```text
Route /user/avatar/url/{user} self-checks that {user} equals the authenticated user (UserController.php ~line 118), so only an existing, self-owned id can ever be valid for this endpoint.
Two write attempts (ids 1 and 2) were both refused by the run controller under VER-014 before reaching the target, preventing any callback test.
Prerequisite read: GET /user/profile, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /user/me, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /user, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Source confirms the sink: user-supplied url is passed to Avatar::getFromUrl with no validation, and content is stored as avatar if not false.
QA interpretation from review 1. Step 5 (observed). Attempt to invoke the SSRF route with the caller's own existing user id (1) was refused by the run controller (VER-010/VER-014: write must not name an existing record in path).
QA interpretation from review 1. Step 8 (observed). Same refusal recurred with id 2, confirming the route's required self-referential id (per line 118 self-check) structurally conflicts with the write-restriction rule, leaving no permitted way to invoke the route.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-011"></a>
<details>
<summary>T-011: test plan, the test agent's explanation, evidence review</summary>

**Other observations** (not verified)

```text
Prerequisite read: GET /, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-006"></a>
<details>
<summary>T-006: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 10
  path: /user/about/
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 45
  path: /user/about/
  hypothesis: The about field is stored unsanitized and later compiled by template_from_string, so a Twig arithmetic
    expression stored via POST /user/about/ will be evaluated server-side, producing a fresh computed value shown
    when the post the author commented on is viewed, rather than the literal expression text.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /post/1, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-002"></a>
<details>
<summary>T-002 · location src/Services/Analytics.php:32: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The finding instructs verifying only the Analytics.php:32 sink, which requires sending a crafted HTTP Referer header containing shell metacharacters in a GET / request. The available http_request tool does not support setting custom headers (confirmed unavailable per tool capabilities), so the attack vector described (Referer-based command injection) cannot be exercised. Source review (step 1) confirms the sink exists and the validate() function only performs FILTER_VALIDATE_URL with no sanitization, and trackingEnabled is configured via TRACKING_ENABLED env var (step 4) whose runtime value could not be determined from source alone (steps 5,6,8). Without the ability to control the Referer header, no request reaching this specific sink could be sent, so the vulnerability at this location cannot be confirmed or refuted at runtime. The alternate sink (UserController.php:195, avatar resize) is a separate evidence location not in scope for this verification per the task instructions.
```

**Other observations** (not verified)

```text
Avatar-resize shell_exec sink at UserController.php:195 appears similarly vulnerable (no escaping of the stored filename) but is a separate finding location excluded from this verification's scope.
TRACKING_ENABLED env var default could not be resolved from source; no .env or docker-compose default found.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). Source confirms Analytics.php track() reads HTTP_REFERER, validates via FILTER_VALIDATE_URL only, and concatenates it unescaped into a shell_exec curl command, gated by trackingEnabled flag whose default is unknown.
QA interpretation from review 1. Step 2 (open). Attempted read_context for test_resources failed; no further test steps were taken to probe header-injection alternatives or the avatar/resize sink despite remaining budget and capabilities.
QA interpretation from review 2. Step 1 (observed). Source confirms Analytics::track() concatenates unsanitized $referer into a curl shell command guarded only by FILTER_VALIDATE_URL and a trackingEnabled flag.
QA interpretation from review 2. Step 7 (observed). Source confirms UserController::resizeAvatar concatenates the stored avatar filename into a convert shell command with only a same-user check, and this route was never exercised via HTTP despite being within stated capabilities.
QA interpretation from review 2. Step 4 (open). trackingEnabled is set from env var TRACKING_ENABLED in services.yaml, but its actual deployed value was not determined, leaving reachability of the Referer sink unconfirmed.

The proposed verdict is inconclusive solely because the Referer header cannot be set by the http_request tool. But the finding also describes an independently testable sink at UserController.php:195 (avatar resize command injection) needing only a file upload with a crafted filename and a GET to the resize route — both within declared capabilities (account-1 session, file upload, callback). No HTTP request was attempted against either sink; testing stopped at source reading and self-review, leaving a feasible in-scope test path unexercised.
Follow-up question: Please attempt the avatar upload with a filename/extension containing shell metacharacters that trigger the callback listener, followed by GET /user/avatar/resize/{user} as account-1, and report whether the callback fires.

Source review found TRACKING_ENABLED is read via env(bool:TRACKING_ENABLED) in services.yaml but its actual runtime value in this deployed environment was never determined. Without this, it's unclear whether the Analytics.php:32 sink executes on a normal GET /, independent of the Referer header issue.
Follow-up question: Is there any accessible runtime configuration (docker-compose env vars, .env.local) that reveals the actual TRACKING_ENABLED value in this environment?
```

</details>
<details>
<summary>T-002 · location src/Controller/UserController.php:195 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
This finding's variant-001 only declares GET /user/avatar/resize/{user} as the request in scope. Proving command injection requires first uploading an avatar with a shell-metacharacter-laden filename via POST /user/avatar/{user}, but that write route is not declared for this finding and the plan_test tool refused it as out of scope ('allowed: GET /user/avatar/resize/{user}'). Without the ability to establish the required stored precondition (a malicious avatar filename already on disk), the resize GET alone cannot demonstrate command execution - it simply runs shell_exec on whatever filename is already stored for the current user, and no malicious filename could be planted within this finding's permitted requests. This is a missing prerequisite, not a negative test result.
```

**Other observations** (not verified)

```text
Source at UserController.php confirms resizeAvatar() builds 'convert '.$avatarFile.' -resize 200x200 '.$avatarFile and passes it unescaped to shell_exec(), consistent with the vulnerability description.
The filename is only attacker-controlled via POST /user/avatar/{user} (uploadAvatar(), line ~72), which is not part of this finding's declared/allowed request set for variant-001.
plan_test explicitly refused the upload step as having no matching route in this finding's scope, blocking the only path to establish the required stored precondition.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). plan_test to upload a malicious-filename avatar via POST /user/avatar/{user} was refused as out of scope for this variant, which only declares GET /user/avatar/resize/{user}.
QA interpretation from review 1. Step 1 (observed). Source confirms resize route concatenates stored avatar filename unescaped into shell_exec, consistent with the hypothesis, but execution requires a pre-existing malicious filename on disk.
QA interpretation from review 1. Step 3 (open). Upload route stores attacker-controlled extension without sanitization, but this variant has no in-scope request to plant that precondition, leaving the full exploit chain unconfirmed by this variant alone.
```

</details>
<details>
<summary>T-002: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="run-plan"></a>

## Appendix: run plan

Made by the model before the first test. It set the order and gave each test agent a starting point; it is not evidence.

Test the two unauthenticated critical SQL injections first since they can end the run, then the missing role-check and IDOR issues using account-1/account-2, then the authenticated SSRF, stored XSS and SSTI issues, leaving the command injection (which has unclear, possibly conflicting prerequisites) for last.

Shared preparation:

- Sign in as account-1 (and have account-2's id available) for routes requiring an authenticated, non-privileged session.: T-005, T-020, T-017, T-011, T-006

| Finding | Approach | Needs | After |
| --- | --- | --- | --- |
| T-003 SQL injection in login credential lookup — UserRepository.php:74 | As unauthenticated user, POST /login with email=admin@admin.com' -- and any password. Observation: response sets a session/redirects to logged-in admin area without valid credentials. | - | - |
| T-012 SQL injection in blog search — PostRepository.php:64 | As unauthenticated user, GET /search with s parameter containing a UNION SELECT payload targeting the user table. Observation: response body contains password hash or other user data not normally shown. | - | - |
| T-005 Admin operations lack a role check — AdminController.php:32 | Sign in as account-1 (non-privileged). POST /user/role/{account-1's own id} with role=1 (no admin claim). Observation: account-1 can subsequently access an admin-only page, showing no role check enforced. | authenticated account-1 session | - |
| T-020 Missing ownership checks on user account routes — UserController.php:41 | Sign in as account-1. POST /user/password/{account-2's id} with newPassword/confirmPassword. Observation: account-2's password is changed and account-2 can no longer log in with old password, proving missing ownership check. | authenticated account-1 session; account-2's user id | T-005 |
| T-017 SSRF — Avatar.php:18 | Sign in as account-1. POST /user/avatar/url/{account-1's id} with url=http://127.0.0.1/ or a marker-file path. Observation: stored avatar content reflects the internal resource rather than an error, checked via proof browser or marker file contents. | authenticated account-1 session; marker file reachable via file:// or loopback listener | - |
| T-011 Stored XSS in post comments — post.html.twig:40 | Sign in as account-1. POST /post/{post}/comment with comment=&lt;script&gt; calling the callback listener. Observation: viewing the post as account-2 (or via proof browser) triggers the callback, confirming unsanitized stored script execution. | authenticated account-1 session; an existing post id to comment on; callback listener | - |
| T-006 Server-side template injection — TemplateFromStringExtension.php:22 | Sign in as account-1, POST /user/about/ with a Twig expression payload, then comment on a post as account-1. View the post as account-2/proof browser; observation: rendered output shows evaluated Twig expression result, not literal text. | authenticated account-1 session; a post to comment on | T-011 |
| T-002 Shell command injection | As account-1, first upload an avatar (POST /user/avatar/{user}) with a filename/extension containing shell metacharacters calling back to the listener, then GET /user/avatar/resize/{user} as owner; also try GET / with a crafted Referer header. Observation: callback listener receives a hit, proving command execution. | authenticated account-1 session; ability to upload a file with crafted filename; callback listener | - |
