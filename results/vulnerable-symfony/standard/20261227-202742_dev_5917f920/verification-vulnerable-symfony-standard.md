# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/vulnerable-symfony/standard/20261227-202742/assessment/appsec-assessment-vulnerable-symfony-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-vulnerable-symfony-standard.html)
- **Run:** 2026-12-27 21:49 CET · AppSec Verifier 0.1.0a1 (49e9ec3d, 2026-12-27) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-27 21:48 CET
- **Run plan:** made by the model before the first test, see [the plan](#run-plan)
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 13/13 scheduled findings started (100%) · 14/14 runs including variants
- **Confirmed in code, no runtime result** 3 other · 2 limit reached · 1 insufficient evidence · 1 no progress (by attempt)
- **Weakness only in code, no runtime result** 3 no progress · 2 other · 1 insufficient evidence (by attempt)
- **Test agent** 104 model calls · 923.74s · $1.6506 at API prices
- **Technical QA** 10 model calls · 110.00s · $0.3582 at API prices
- **Presentation** 3 model calls · 18.00s · $0.0286 at API prices
- **Evidence QA** 3 model calls · 24.75s · $0.0606 at API prices

## Summary

🟥 **1 verified** · 🟦 6 confirmed in code · ⚪ 6 weakness only · 24 unsupported or incomplete · 37 of 37 findings selected · no rating changed

**Confirmed by assessment severity** 1 high

**Findings requiring review (4)**

- [T-003](#t-003) · Technical QA needs attention
- [T-002](#t-002) · Technical QA needs attention
- [T-004](#t-004) · Technical QA needs attention
- [T-018](#t-018) · 2 open evidence issues

**Coverage gaps** 24 unsupported or incomplete

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Weakness only | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| Command injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Template injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Access control | 5 | 5 | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| Path traversal | 2 | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| Server-Side Request Forgery (SSRF) | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Cross-Site Scripting (XSS) | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Other | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for. Weakness only covers findings the static analysis showed as a weakness without a self-standing exploit, where the runtime test gave no result.

### SQL injection · 0 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code · Technical QA needs attention | [T-003](#t-003) · SQL injection in login query — UserRepository.php:74 | 🔴 Critical | Runtime test: no result. No proof: the agent's confirmation failed the proof check: repeat every declared control at least twice using distinct requests; so far baseline 1 of 2, positive 1 of 2, negative 1 of 2, positive |
| 🟦 Confirmed in code | [T-012](#t-012) · SQL injection in blog search — PostRepository.php:64 | 🔴 Critical | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |

### Command injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code (2 locations) · Technical QA needs attention | [T-002](#t-002) · OS command injection | 🔴 Critical | Runtime test: no result. Not possible: the input is the Referer header, and the Verifier sends no custom headers. |

### Template injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code · Technical QA needs attention | [T-004](#t-004) · Server-side template injection — TemplateFromStringExtension.php:22 | 🔴 Critical | Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |

### Access control · 0 of 5 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| ⚪ Weakness only | [T-005](#t-005) · Missing authorization on admin and role routes — AdminController.php:32 | 🔴 Critical | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further. |
| ⚪ Weakness only | [T-025](#t-025) · Admin routes show no role check — AdminController.php:53 | 🟠 High | Runtime test: no result. No proof: the test ran, but without credentials: the request as admin-1 was not answered with content; with the privileged account: the privileged account's request was not answered with content. |
| ⚪ Weakness only | [T-024](#t-024) · Missing object-level authorization on user routes — UserController.php:41 | 🟠 High | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further. |
| ⚪ Weakness only | [T-035](#t-035) · Avatar deletion lacks ownership check — UserController.php:159 | 🟡 Medium | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further. |
| ⚪ Weakness only | [T-031](#t-031) · Publicly exposed phpinfo page — public/info.php:2 | 🟡 Medium | Runtime test: no result. Agent's assessment: The access-control proof for this CWE-200 finding requires the operator to declare a test_resources entry giving a request route this finding's CWE can use. |

### Path traversal · 1 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 2 open evidence issues | [T-018](#t-018) · Path traversal in legal content endpoint — BlogController.php:95 | 🟠 High | The response contained the content of the marker file. |
| ⚪ Weakness only | [T-019](#t-019) · Avatar URL fetch reads arbitrary files and URLs — Avatar.php:18 | 🟠 High | Runtime test: no result. Agent's assessment: Source confirms Avatar.php:18 passes url directly to file_get_contents with no validation, and UserController.php defines POST /[redacted]/avatar/url/{id} calling this sink (s |

### Server-Side Request Forgery (SSRF) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-022](#t-022) · Server-side request forgery — Avatar.php:18 | 🟠 High | Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |

### Cross-Site Scripting (XSS) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-011](#t-011) · Stored cross-site scripting in comments — post.html.twig:40 | 🟠 High | Runtime test: no result. Agent's assessment: Source confirms the sink: templates/blog/post.html.twig:40 renders comment.content with the raw filter (no escaping), and BlogController.php declares POST /post/{post}/comment |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · ⚪ weakness only in the static analysis of AppSec Analyzer, without a result of the runtime test; its exploitability stays open · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-006"></a>T-006 · Mass assignment of privileged user fields — User.php:59 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-026"></a>T-026 · Profile edit binds the whole request body to the user — UserController.php:239 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-007"></a>T-007 · Hardcoded trivial MySQL root password — docker-compose.yml:8 | 🟠 High | no test method for CWE-798 |
| <a id="t-008"></a>T-008 · Password change lacks current password and ownership — UserController.php:41 | 🟠 High | no test method for CWE-620 |
| <a id="t-009"></a>T-009 · Reset link disclosure — Mail.php:31 | 🟠 High | no test method for CWE-640 |
| <a id="t-010"></a>T-010 · Hard-coded default credentials — BlogInitCommand.php:91 | 🟠 High | no test method for CWE-798 |
| <a id="t-013"></a>T-013 · Missing CSRF tokens on state-changing user forms — index.html.twig:35 | 🟠 High | no test method for CWE-352 |
| <a id="t-014"></a>T-014 · Unrestricted avatar file upload — UserController.php:99 | 🟠 High | no test method for CWE-434 |
| <a id="t-015"></a>T-015 · Unsafe unserialize of USER_PREF cookie — UserPref.php:36 | 🟠 High | no test method for CWE-502 |
| <a id="t-016"></a>T-016 · MySQL port published on all host interfaces — docker-compose.yml:15 | 🟠 High | no test method for CWE-668 |
| <a id="t-017"></a>T-017 · Hardcoded Secret in Compose Environment — docker-compose.yml:8 | 🟠 High | no test method for CWE-798 |
| <a id="t-020"></a>T-020 · MySQL port published on host — docker-compose.override.yml:7 | 🟠 High | no test method for CWE-668 |
| <a id="t-021"></a>T-021 · Unsalted MD5 password hashing with no strength policy — LoginController.php:106 | 🟠 High | no test method for CWE-916 |
| <a id="t-023"></a>T-023 · Client IP trust for local admin routes — LocalController.php:22 | 🟠 High | no test method for CWE-290 |
| <a id="t-037"></a>T-037 · Dependencies with known vulnerabilities | 🟠 High | no test method for CWE-1395 |
| <a id="t-001"></a>T-001 · Broken MD5/SHA-1 Hash Usage | 🟡 Medium | no test method for CWE-328 |
| <a id="t-027"></a>T-027 · State-changing GET routes without CSRF protection — UserController.php:159 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-028"></a>T-028 · Unpinned Container Base Image — Dockerfile:1 | 🟡 Medium | no test method for CWE-1104 |
| <a id="t-029"></a>T-029 · No audit logging of privileged changes — AdminController.php:33 | 🟡 Medium | no test method for CWE-778 |
| <a id="t-030"></a>T-030 · Data or Admin Port Published on All Interfaces | 🟡 Medium | no test method for CWE-668 |
| <a id="t-032"></a>T-032 · User enumeration in registration and reset — LoginController.php:78 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-033"></a>T-033 · No brute-force protection on login and reset — LoginController.php:26 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-034"></a>T-034 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-036"></a>T-036 · Deployment lacks browser or transport protections | 🟡 Medium | no test method for CWE-693 |

## Tested findings

### SQL injection

<a id="t-003"></a>
#### 🟦 T-003 · SQL injection in login query — UserRepository.php:74

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-89 · injection | needs-attention | 2026-12-27 21:52 CET | [F-003](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-003) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: repeat every declared control at least twice using distinct requests; so far baseline 1 of 2, positive 1 of 2, negative 1 of 2, positive_other 0 of 2, negative_other 0 of 2.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** Could not complete the required two-repetition control set (positive_other/negative_other not sent) due to exhausted decision budget.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `POST /login` | anonymous | 200, 1471 bytes |
| 5 | `GET /admin` | anonymous | 302, 358 bytes |
| 6 | `POST /login` | anonymous | 200, 1471 bytes |
| 7 | `GET /admin` | anonymous | 302, 358 bytes |
| 8 | `POST /login` | anonymous | 200, 1471 bytes |
| 9 | `GET /admin` | anonymous | 302, 358 bytes |
| 10 | `POST /login` | anonymous | 200, 1471 bytes |
| 11 | `GET /admin` | anonymous | 302, 358 bytes |
| 12 | `POST /login` | anonymous | 200, 1471 bytes |
| 13 | `GET /admin` | anonymous | 302, 358 bytes |
| 14 | `POST /login` | anonymous | 200, 1471 bytes |
| 15 | `GET /admin` | anonymous | 302, 358 bytes |
| 16 | `POST /login` | anonymous | 200, 1471 bytes |
| 17 | `GET /admin` | anonymous | 302, 358 bytes |
| 18 | `POST /login` | anonymous | 200, 1471 bytes |
| … | 12 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-11f129e893c3ad4d-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 32** (baseline input) · `POST /login` as anonymous → 200, 1471 bytes

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=%5Bcredential+withheld%5D&email=vrf82b9e77b_nonexistent%40example.com

⟦HTTP/1.1 200 OK⟧
set-cookie: USER_PREF=[admin-1 session]; expires=Mon, 27-Dec-2027 20:50:32 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…]
<html>
<head>
    <meta charset="UTF-8">
    ⟦<title>Login</title>⟧

            
                    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/water.css@2/out/light.css">
                <link rel="stylesheet" href="/css/styles.css">

    
            
    </head>
[…]
[…] excerpt; full record in HAR
```

**Attack · step 33** (true condition) · `POST /login` as anonymous → 302, 250 bytes

```text
input, decoded: vrf82b9e77b_nonexistent@example.com'+OR+(478908=478908)+--+
Compared with the false condition in step 38: status 302 instead of 200; the answer differs (1471 → 250 characters).
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=%5Bcredential+withheld%5D&email=⟦vrf82b9e77b_nonexistent%40example.com%27+OR+%28478908%3D478908%29+--+⟧

⟦HTTP/1.1 302 Found⟧
location: /
set-cookie: PHPSESSID=[session cookie]; path=/
content-type: text/html; charset=utf-8

<!DOCTYPE html>
<html>
    <head>
        <meta charset="UTF-8" />
        <meta http-equiv="refresh" content="0;url='/'" />

        ⟦<title>Redirecting to /</title>⟧
    </head>
    <body>
        Redirecting to <a href="/">/</a>.
    </body>
</html>
```

**Attack · step 38** (false condition) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf82b9e77b_nonexistent@example.com'+OR+(478908=481908)+--+
Compared with the normal request in step 32: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=%5Bcredential+withheld%5D&email=⟦vrf82b9e77b_nonexistent%40example.com%27+OR+%28478908%3D481908%29+--+⟧

⟦HTTP/1.1 200 OK⟧
set-cookie: USER_PREF=[admin-1 session]; expires=Mon, 27-Dec-2027 20:51:38 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…]
<html>
<head>
    <meta charset="UTF-8">
    ⟦<title>Login</title>⟧

            
                    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/water.css@2/out/light.css">
                <link rel="stylesheet" href="/css/styles.css">

    
            
    </head>
[…]
[…] excerpt; full record in HAR
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/login` as code.
- **Test** — Recorded 27 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 33, where control 'true #1' was redirected (HTTP 302) and did not reach the handler.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: repeat every declared control at least twice using distinct requests; so far baseline 1 of 2, positive 1 of 2, negative 1 of 2, positive_other 0 of 2, negative_other 0 of 2.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /login
Responses  baseline 200, 1471 B; crafted 200 · 302 · 302, 250 B

the agent said: "The email field is concatenated unescaped into the SQL literal at UserRepository.php:74; a true OR-predicate makes the query match the first user row and the controller redirects to app_blog (login success), while a false predicate keeps rendering the login page like baseline."

experiment check: the controls stopped at step 33, where control 'true #1' was redirected (HTTP 302) and did not reach the handler
verdict not accepted: repeat every declared control at least twice using distinct requests; so far baseline 1 of 2, positive 1 of 2, negative 1 of 2, positive_other 0 of 2, negative_other 0 of 2
```

</details>

Cross-run key `src/repository/userrepository.php|CWE-89` · files: `evidence/T-003-11f129e893c3ad4d-poc.har`, `evidence/T-003-11f129e893c3ad4d-sql-injection-in-login-query-http-1.png` · [test details](#details-t-003)

<a id="t-012"></a>
#### 🟦 T-012 · SQL injection in blog search — PostRepository.php:64

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-27 21:52 CET | [F-012](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-012) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /search?s=zzzznomatch%27` | anonymous | 500, 1017 bytes |
| 4 | `GET /search?s=zzzznomatch%27%27` | anonymous | 200, 1291 bytes |
| 5 | `GET /search?s=zzzznomatch%22` | anonymous | 200, 1290 bytes |
| 6 | `GET /search?s=zzzznomatch%22%22` | anonymous | 200, 1291 bytes |
| 7 | `GET /search?s=zzzznomatch%60` | anonymous | 200, 1290 bytes |
| 8 | `GET /search?s=zzzznomatch%60%60` | anonymous | 200, 1291 bytes |
| 9 | `GET /search?s=zzzznomatch%27` | anonymous | 500, 1017 bytes |
| 10 | `GET /search?s=zzzznomatch%27%27` | anonymous | 200, 1291 bytes |
| 11 | `GET /search?s=zzzznomatch%22` | anonymous | 200, 1290 bytes |
| 12 | `GET /search?s=zzzznomatch%22%22` | anonymous | 200, 1291 bytes |
| 13 | `GET /search?s=zzzznomatch%60` | anonymous | 200, 1290 bytes |
| 14 | `GET /search?s=zzzznomatch%60%60` | anonymous | 200, 1291 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/search` as code.
- **Test** — Recorded 12 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — no syntax break raised a database error.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /search
Responses  crafted 500 · 200

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"

experiment check: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof  (plain: no syntax break raised a database error)
```

</details>

Cross-run key `src/repository/postrepository.php|CWE-89` · files: `evidence/T-012-1b4129b569f54db3-poc.har` · [test details](#details-t-012)

### Command injection

<a id="t-002"></a>
#### 🟦 T-002 · OS command injection

**Confirmed in code** (AppSec Analyzer, static analysis) · 🔴 Critical, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Not possible: the input is the Referer header, and the Verifier sends no custom headers.

**Limits:** 2 of 2 locations tested. Undecided at `src/Services/Analytics.php:32`, `src/Controller/UserController.php:195`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-002)

##### 🟦 Location src/Services/Analytics.php:32 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-78 · injection | needs-attention | 2026-12-27 21:53 CET | [F-002](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-002) |

Runtime test: no result. Not possible: the input is the Referer header, and the Verifier sends no custom headers.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Not possible: the input is the Referer header, and the Verifier sends no custom headers.

Cross-run key `src/services/analytics.php|CWE-78`

##### 🟦 Location src/Controller/UserController.php:195

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-78 · injection | clear | 2026-12-27 22:07 CET | [F-002](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-002) |

Runtime test: no result. Agent's assessment: The evidenced sink (UserController.php:195, resizeAvatar) runs shell_exec on a filename ($avatar) built from the stored avatar field.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The evidenced sink (UserController.php:195, resizeAvatar) runs shell_exec on a filename ($avatar) built from the stored avatar field.

Cross-run key `src/services/analytics.php|CWE-78`

### Template injection

<a id="t-004"></a>
#### 🟦 T-004 · Server-side template injection — TemplateFromStringExtension.php:22

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-1336 · injection | needs-attention | 2026-12-27 21:55 CET | [F-004](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-004) |

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

Cross-run key `src/twig/templatefromstringextension.php|CWE-1336` · [test details](#details-t-004)

### Access control

<a id="t-005"></a>
#### ⚪ T-005 · Missing authorization on admin and role routes — AdminController.php:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-862 · access control | not-reviewed | 2026-12-27 21:56 CET | [F-005](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-005) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused.

Cross-run key `src/controller/admincontroller.php|CWE-862` · [test details](#details-t-005)

<a id="t-025"></a>
#### ⚪ T-025 · Admin routes show no role check — AdminController.php:53

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-27 21:58 CET | [F-025](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-025) |

Runtime test: no result. No proof: the test ran, but without credentials: the request as admin-1 was not answered with content; with the privileged account: the privileged account's request was not answered with content.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /admin` | account-1 | 403, 993 bytes |
| 4 | `GET /admin/delete/1` | account-1 | 403, 993 bytes |
| **7** | `GET /admin/delete/1` | admin-1 | 302, 270 bytes |
| **8** | `GET /admin/delete/1` | account-1 | 403, 993 bytes |
| **9** | `GET /admin/delete/1` | account-2 | 403, 993 bytes |
| **10** | `GET /admin/delete/1` | anonymous | 302, 358 bytes |
| 11 | `GET /admin/delete/vrf6604beb3d9c0e5a5` | anonymous | 302, 358 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-025-21f745a9b8dc1f1f-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 7** · `GET /admin/delete/1` as admin-1 → 302, 270 bytes

```http
GET /admin/delete/1 HTTP/1.1

HTTP/1.1 302 Found
location: /admin
content-type: text/html; charset=utf-8

[body not kept: compared in code only (VER-057), 270 bytes]
```

**Step 8** · `GET /admin/delete/1` as account-1 → 403, 993 bytes

```http
GET /admin/delete/1 HTTP/1.1

HTTP/1.1 403 Forbidden
content-type: text/html; charset=UTF-8

[body not kept: compared in code only (VER-057), 993 bytes]
```

**Step 9** · `GET /admin/delete/1` as account-2 → 403, 993 bytes

```http
GET /admin/delete/1 HTTP/1.1

HTTP/1.1 403 Forbidden
content-type: text/html; charset=UTF-8

[body not kept: compared in code only (VER-057), 993 bytes]
```

**Step 10** · `GET /admin/delete/1` as anonymous → 302, 358 bytes

```http
GET /admin/delete/1 HTTP/1.1

HTTP/1.1 302 Found
location: http://127.0.0.1:32768/login
set-cookie: PHPSESSID=[session cookie]; path=/
content-type: text/html; charset=utf-8

<!DOCTYPE html>
<html>
    <head>
        <meta charset="UTF-8" />
        <meta http-equiv="refresh" content="0;url='http://127.0.0.1:32768/login'" />

        <title>Redirecting to http://127.0.0.1:32768/login</title>
    </head>
    <body>
        Redirecting to <a href="http://127.0.0.1:32768/login">http://127.0.0.1:32768/login</a>.
    </body>
</html>
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/admin/delete/1` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses.
- **Result** — without credentials: the request as admin-1 was not answered with content; with the privileged account: the privileged account's request was not answered with content.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but without credentials: the request as admin-1 was not answered with content; with the privileged account: the privileged account's request was not answered with content.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /admin/delete/1
Responses  crafted 302, 270 B · 403, 993 B · 302, 358 B

the agent said: "The /admin/delete/{id} route has no role check in code; a non-admin or unauthenticated caller may reach it the same as an admin, unless an external firewall rule blocks it."

experiment check: without credentials: the request as admin-1 was not answered with content; with the privileged account: the privileged account's request was not answered with content
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
verdict not accepted: negative proof must contain answered requests to the planned target; step 11 is not one: cite only steps 7-11
```

</details>

Cross-run key `src/controller/admincontroller.php|CWE-862` · files: `evidence/T-025-21f745a9b8dc1f1f-poc.har`, `evidence/T-025-21f745a9b8dc1f1f-admin-routes-show-no-role-check-http-1.png` · [test details](#details-t-025)

<a id="t-024"></a>
#### ⚪ T-024 · Missing object-level authorization on user routes — UserController.php:41

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-27 21:59 CET | [F-024](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-024) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused.

Cross-run key `src/controller/usercontroller.php|CWE-639` · [test details](#details-t-024)

<a id="t-035"></a>
#### ⚪ T-035 · Avatar deletion lacks ownership check — UserController.php:159

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | not-reviewed | 2026-12-27 22:01 CET | [F-035](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-035) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send.

Cross-run key `src/controller/usercontroller.php|CWE-639` · [test details](#details-t-035)

<a id="t-031"></a>
#### ⚪ T-031 · Publicly exposed phpinfo page — public/info.php:2

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2026-12-27 22:06 CET | [F-031](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-031) |

Runtime test: no result. Agent's assessment: The access-control proof for this CWE-200 finding requires the operator to declare a test_resources entry giving a request route this finding's CWE can use.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The access-control proof for this CWE-200 finding requires the operator to declare a test_resources entry giving a request route this finding's CWE can use.

Cross-run key `public/info.php|CWE-200` · [test details](#details-t-031)

### Path traversal

<a id="t-018"></a>
#### 🟥 T-018 · Path traversal in legal content endpoint — BlogController.php:95

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-22 · path traversal | not-reviewed | 2026-12-27 22:01 CET | [F-018](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-018) | 2 open evidence issues |

**What the test showed:** Path traversal, because the answer holds the content of the operator's marker file.

- ✓ **Why this proves it:** The answer holds the content of the operator's marker file, which the request must not be able to read.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `GET /legal/content?p=..%2F..%2F..%2F..%2F..%2F..%2Ftmp%2Fverifier-marker.txt` | anonymous | 200, 32 bytes |

##### Evidence images

![Evidence image evidence/T-018-2117300da31c8db2-path-traversal-in-legal-content-endpoint-http-2.png](evidence/T-018-2117300da31c8db2-path-traversal-in-legal-content-endpoint-http-2.png)

![Evidence image evidence/T-018-2117300da31c8db2-path-traversal-in-legal-content-endpoint-explanation-1.png](evidence/T-018-2117300da31c8db2-path-traversal-in-legal-content-endpoint-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-018-2117300da31c8db2-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 1, which is not an exact quote from its recorded answer; mark 1, which is not in the URL-decoded request of step 1; mark 2, which is not in the answer shown of step 1.

```text
Test agent's account: An unauthenticated attacker sends a path-traversal value in the p parameter of /legal/content; the server responds 200 OK with the body being the contents of an operator-planted marker file located outside the legal templates directory, confirming arbitrary file read.
```

**Attack · step 1** · `GET /legal/content?p=..%2F..%2F..%2F..%2F..%2F..%2Ftmp%2Fverifier-marker.txt` as anonymous → 200, 32 bytes

```text
Test agent: Unauthenticated traversal request to legal content endpoint
Verifier's observation: marker file read
```

```http
GET /legal/content?p=../../../../../../tmp/verifier-marker.txt HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — The response contained the content of the marker file.
- **Verdict** — 🔴 **Verified.**

Cross-run key `src/controller/blogcontroller.php|CWE-22` · files: `evidence/T-018-2117300da31c8db2-exchanges.json`, `evidence/T-018-2117300da31c8db2-poc.har`, `evidence/T-018-2117300da31c8db2-path-traversal-in-legal-content-endpoint-http-2.png`, `evidence/T-018-2117300da31c8db2-path-traversal-in-legal-content-endpoint-explanation-1.png` · [test details](#details-t-018)

<a id="t-019"></a>
#### ⚪ T-019 · Avatar URL fetch reads arbitrary files and URLs — Avatar.php:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-22 · path traversal | clear | 2026-12-27 22:04 CET | [F-019](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-019) |

Runtime test: no result. Agent's assessment: Source confirms Avatar.php:18 passes url directly to file_get_contents with no validation, and UserController.php defines POST /[redacted]/avatar/url/{id} calling this sink (steps 2,10).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** Could not execute the planned POST with file:// marker path because the tool framework refused the write/derive_request citing insufficient evidence format, despite source clearly showing the route and sink.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /profile` | account-1 | 404, 993 bytes |
| 4 | `GET /` | account-1 | 200, 13404 bytes |
| 5 | `GET /user` | account-1 | 200, 3357 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms Avatar.php:18 passes url directly to file_get_contents with no validation, and UserController.php defines POST /[redacted]/avatar/url/{id} calling this sink (steps 2,10).

Cross-run key `src/services/avatar.php|CWE-22` · files: `evidence/T-019-poc.har`, `evidence/T-019-avatar-url-fetch-reads-arbitrary-files-and-urls-http-1.png` · [test details](#details-t-019)

### Server-Side Request Forgery (SSRF)

<a id="t-022"></a>
#### 🟦 T-022 · Server-side request forgery — Avatar.php:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | not-reviewed | 2026-12-27 22:03 CET | [F-022](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-022) |

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /profile` | account-1 | 404, 993 bytes |
| 6 | `GET /` | account-1 | 200, 13404 bytes |
| 8 | `GET /mon-compte` | account-1 | 404, 993 bytes |
| 11 | `GET /user` | account-1 | 200, 3357 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 4 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

Cross-run key `src/services/avatar.php|CWE-918` · files: `evidence/T-022-poc.har`, `evidence/T-022-server-side-request-forgery-http-1.png` · [test details](#details-t-022)

### Cross-Site Scripting (XSS)

<a id="t-011"></a>
#### 🟦 T-011 · Stored cross-site scripting in comments — post.html.twig:40

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-27 22:05 CET | [F-011](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-011) |

Runtime test: no result. Agent's assessment: Source confirms the sink: templates/blog/post.html.twig:40 renders comment.content with the raw filter (no escaping), and BlogController.php declares POST /post/{post}/comment which stores request.get('comment') unsanitized via CommentRepo….

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /` | account-1 | 200, 13404 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Source confirms the sink: templates/blog/post.html.twig:40 renders comment.content with the raw filter (no escaping), and BlogController.php declares POST /post/{post}/comment which stores request.get('comment') unsanit….

Cross-run key `templates/blog/post.html.twig|CWE-79` · files: `evidence/T-011-poc.har`, `evidence/T-011-stored-cross-site-scripting-in-comments-http-1.png` · [test details](#details-t-011)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-003"></a>
<details>
<summary>T-003: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /login
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 31
  path: /login
  hypothesis: The email field is concatenated unescaped into the SQL literal at UserRepository.php:74; a true OR-predicate
    makes the query match the first user row and the controller redirects to app_blog (login success), while a false
    predicate keeps rendering the login page like baseline.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: Source confirms raw string concatenation of the email parameter into SQL at UserRepository.php:74 with no escaping. Behavioral testing showed baseline (plain non-existent email) and the false SQL predicate variant both return identical 200 login pages, while the true predicate variant returned a 302 redirect to '/' consistent with a successful login bypass. However, the Verifier's proof protocol requires each generated control (baseline, positive, negative, positive_other, negative_other) to be sent twice to establish a stable two-class split; due to budget exhaustion only one baseline, one positive, and one negative request were sent, and positive_other/negative_other were never sent. The proof_feedback step explicitly reported the control set as incomplete/insufficient. Without the full repeated control set, the behavioral difference observed, while suggestive, does not meet the confirmation bar. Earlier proof attempt was not accepted: repeat every declared control at least twice using distinct requests; so far baseline 1 of 2, positive 1 of 2, negative 1 of 2, positive_other 0 of 2, negative_other 0 of 2
```

**Other observations** (not verified)

```text
UserRepository.php:74 concatenates $email directly into raw SQL with no binding, confirmed by source read.
Baseline and false-predicate requests both yielded 200 OK login pages of identical length (1471 bytes).
True-predicate request yielded a 302 redirect to '/', differing from baseline/false, suggestive of injection-driven login bypass but not confirmed under the full required control repetition.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 33, where control 'true #1' was redirected (HTTP 302) and did not reach the handler
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 33 (open). True-predicate injection (' OR (478908=478908) -- ) produced a 302 redirect to '/' versus the baseline's 200 login page render, a behavioral difference that was not further investigated (no cookie/session check, no negative-predicate comparison) before concluding inconclusive.
QA interpretation from review 1. Step 32 (observed). Baseline POST with a non-injected nonexistent email returns HTTP 200 rendering the login page, establishing the 'failure' behavior to compare against.
QA interpretation from review 2. Step 33 (observed). True-predicate injection (OR 478908=478908) produced a 302 redirect to '/' , differing from baseline.
QA interpretation from review 2. Step 38 (observed). False-predicate injection (OR 478908=481908) produced a 200 response with body hash identical to the baseline (step 32), showing the SQL logic—not mere syntax—drives the behavioral difference.
QA interpretation from review 2. Step 33 (open). Whether a session cookie was actually set and which account it authenticates was never checked; redirect target alone does not confirm login identity.
QA interpretation from review 2. Step 39 (open). Proof contract flags missing repeated controls (2x each) and missing positive_other/negative_other runs, leaving the confirmation bar formally unmet despite the clear single-pass behavioral split.

Steps 32/33/38 show a clean three-way split consistent with the hypothesis: baseline (200, login page, hash 61a8...) and false-predicate (200, identical hash 61a8... to baseline, step 38) both fail, while true-predicate (step 33) alone produces a 302 redirect to '/'. This is strong behavioral evidence, but the proof_contract requires each control sent twice and positive_other/negative_other were never sent, so the protocol's repetition bar is not met and budget is exhausted (remaining_steps=1).
Follow-up question: Given budget exhaustion, can the single-repetition evidence (baseline/false identical, true distinct) be weighed as partial confirmation rather than fully inconclusive, or does the contract strictly require the second repetition and positive_other/negative_other before any non-inconclusive verdict?

No request ever captured or tested the session cookie from the true-predicate response (step 33). The redirect to '/' is consistent with security->login() having been called, but nothing confirms a session was actually established nor which account was logged in (admin vs account-1).
Follow-up question: Is there budget to issue one more request using the Set-Cookie from step 33's response against a role-gated route (e.g., /admin) to confirm an authenticated session was created and identify the account, or must the verdict stand on the redirect-only signal alone?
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
- step: 17
  path: /search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Other observations** (not verified)

```text
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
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
<summary>T-002 · location src/Services/Analytics.php:32 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
This variant requires setting a custom Referer header on GET /, which the available http_request tool cannot do (no header parameter), and no browser-navigation action is available in this run's toolset to indirectly trigger it. check_prerequisite cannot determine trackingEnabled either, since it only inspects recorded runtime answers and no request reaching Analytics::track() with an observable tracking side-effect has been made. Source review (step 1) confirms the sink exists (shell_exec with unescaped Referer) but without a way to control the Referer header, the attack cannot be exercised against the running target in this environment.
```

**Other observations** (not verified)

```text
src/Services/Analytics.php confirms unescaped Referer concatenated into shell_exec at line 32, validated only by FILTER_VALIDATE_URL which does not block shell metacharacters.
No tool in this session supports setting custom HTTP headers or browser navigation to indirectly set Referer, so the finding's required input vector (header) is unavailable for testing.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). Source review confirms the sink: HTTP_REFERER is read, validated only by FILTER_VALIDATE_URL, concatenated unescaped into a curl command string, and executed via shell_exec, gated behind trackingEnabled.
QA interpretation from review 1. Step 1 (open). Whether trackingEnabled is true in the running target configuration remains unchecked and unverified at runtime.
QA interpretation from review 2. Step 1 (observed). Source confirms sink: shell_exec runs curl with unescaped $_SERVER['HTTP_REFERER'] value validated only by filter_var FILTER_VALIDATE_URL, gated by trackingEnabled flag whose runtime value is unknown.

The inconclusive verdict rests only on http_request lacking a header parameter, but capabilities.browser is true. A browser navigation to a page/link whose URL itself is the crafted payload would cause the browser to naturally send that value as the Referer header on the subsequent request to GET /, without needing a custom-header API. This route was not attempted before concluding the variant untestable.
Follow-up question: Can the browser capability be driven to navigate such that the Referer header sent to GET / contains the command-substitution payload, with the callback capability used to detect out-of-band execution?

The run_plan lists confirming trackingEnabled as a need, and check_prerequisite is an available action, yet it was never invoked. Declaring the variant inconclusive without first checking the one prerequisite the plan itself flagged leaves an available, low-cost verification step unused.
Follow-up question: Was check_prerequisite run against trackingEnabled before concluding inconclusive, and if not, what prevented running it first?
```

</details>
<details>
<summary>T-002 · location src/Controller/UserController.php:195: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The evidenced sink (UserController.php:195, resizeAvatar) runs shell_exec on a filename ($avatar) built from the stored avatar field. The only path that gives an attacker control over arbitrary characters in that filename is the multipart file upload (POST /user/avatar/{id}), where the extension is derived verbatim from the client-supplied filename via getClientOriginalExtension() (seen in the source comment directly above resizeAvatar, demonstrating a shell-metacharacter-laden extension). The URL-based avatar route fixes the extension to '.png', so it cannot deliver the payload. The available http_request tool only supports form/urlencoded or JSON bodies, not multipart file uploads with a crafted filename/Content-Disposition, so there is no way with the available tooling to place an attacker-controlled, metacharacter-containing value into the stored avatar field that reaches line 195. Without that capability the sink cannot be reached and no request/control proving command execution can be sent. The assessment's own description (Referer header injection on / and /post/{post}) does not match this evidence location either, so it cannot substitute. This is a missing capability (no multipart/filename control in the tool), not merely a missing recipe, so the finding remains unverified for this specific location.
```

**Other observations** (not verified)

```text
Source confirms shell_exec($command) at line ~195 concatenates an unsanitized $avatar filename into a convert command.
The attacker-controlled extension needed to inject shell metacharacters is only settable via multipart file upload (uploadAvatar, line ~99), which the available http_request tool cannot perform (no multipart/filename support).
The SSRF-based avatar-from-url route fixes the extension to '.png', preventing injection through that path.
The assessment's described vector (Referer header on / and /post/{post}) is a different code location than the cited UserController.php:195 evidence location and was not evaluated here per instructions to test only the cited location.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Confirms the shell_exec sink at line 195 builds its command from the stored avatar field with no escaping.
QA interpretation from review 1. Step 3 (observed). Shows uploadAvatar derives the stored filename extension from getClientOriginalExtension(), the only path giving attacker-controlled metacharacters into the field read at line 195.
QA interpretation from review 1. Step 5 (observed). Shows the URL-based avatar route fixes the extension to '.png', so it cannot deliver a metacharacter payload to the sink, narrowing the reachable path to multipart upload only.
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

<a id="details-t-004"></a>
<details>
<summary>T-004: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 2 (observed). Source confirms sink: template_from_string registered is_safe html with needs_environment, and post.html.twig line 37 calls template_from_string(comment.author.aboutMe), establishing the static chain but not runtime reachability.
QA interpretation from review 1. Step 10 (open). The about() POST endpoint and comment endpoint were located via source search, but no actual HTTP request was sent to exercise them, leaving reachability and rendering behavior unverified.

All 10 steps performed were read_source/search_source only; no http_request was ever attempted to POST a payload to /[redacted]/about/, submit a comment, or view the post page. The proposed verdict claims budget was exhausted 'before the required write+comment+observation chain could be carried out,' but no attempt at any runtime step was made at all, and remaining_test_steps still shows 1 available.
Follow-up question: Given at least one test step remains, can the agent attempt the POST to /{account}/about/ with a benign marker payload (e.g. {{7*7}}) as account-1, then comment and view the post, to get an actual runtime observation rather than reporting budget exhaustion without having tried?

Confirmation for this finding requires runtime evidence per proof_contract (confirming_inputs expression_template), but zero http_request actions were issued. The rationale conflates 'did not attempt' with 'budget exhausted'; these are different and the report should be precise about which occurred.
Follow-up question: Was any http_request tool call issued and rejected, or was the chain simply never attempted? Please clarify in the rationale whether the limiting factor was an actual call failure or a planning choice to stop after static analysis.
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

<a id="details-t-025"></a>
<details>
<summary>T-025: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /admin/delete/1
  hypothesis: The /admin/delete/{id} route has no role check in code; a non-admin or unauthenticated caller may
    reach it the same as an admin, unless an external firewall rule blocks it.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: negative proof must contain answered requests to the planned target; step 11 is not one: cite only steps 7-11. Agent's claim: The source at AdminController.php:53 shows no explicit role check in code, matching the finding's claim. However, runtime testing shows an external/framework-level access control is in effect: admin-1 (privileged) received 302 (success, redirected to /admin) while account-1 and account-2 (non-admin, logged-in) both received 403 Forbidden on the identical GET /admin/delete/1 request. An unauthenticated request was redirected to /login (requiring sign-in). This is the exact blocked-by-control pattern: non-admin accounts are refused with 403 while the privileged account succeeds, showing a control outside the controller code (e.g. a firewall/voter rule) enforces admin-only access despite the missing in-code check.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /admin, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /admin/delete/1, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: without credentials: the request as admin-1 was not answered with content; with the privileged account: the privileged account's request was not answered with content
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). admin-1 (privileged) signed-in session received 302 redirect to /admin on GET /admin/delete/1, indicating the action was permitted for an admin account.
QA interpretation from review 1. Step 8 (observed). account-1 (non-admin, signed-in) received 403 Forbidden on the identical GET /admin/delete/1 request, showing non-admin access is refused at runtime despite no in-code role check.
QA interpretation from review 1. Step 9 (observed). account-2 (non-admin, signed-in) likewise received 403 Forbidden on GET /admin/delete/1, corroborating the differential result across two independent non-admin identities.
QA interpretation from review 1. Step 10 (observed). An unauthenticated request to the same path was redirected to /login rather than reaching the handler, consistent with an authentication gate upstream of the controller.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-024"></a>
<details>
<summary>T-024: test plan, the test agent's explanation, evidence review</summary>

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

<a id="details-t-035"></a>
<details>
<summary>T-035: test plan, the test agent's explanation, evidence review</summary>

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

<a id="details-t-031"></a>
<details>
<summary>T-031: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The access-control proof for this CWE-200 finding requires the operator to declare a test_resources entry giving a request route this finding's CWE can use. No such test_resources entry exists for T-031 (context.test_resources is empty), and plan_test for /info.php was refused on that basis ('for this finding's CWE your own requests reach only an operator-declared test_resources entry... report the missing test resource as a prerequisite'). Without an accepted plan_test, the required cross-identity-contrast comparison (same answer with vs without credentials) cannot be executed, so the finding cannot be confirmed or ruled out through the mandated proof mechanism. No write was attempted since none applies to this read-only disclosure finding.
```

**Other observations** (not verified)

```text
plan_test for GET /info.php (unauthenticated vs account-1) was refused: no declared test_resources entry for this finding, so its file path supplies no permitted request route.
This is a missing prerequisite (undeclared test resource), not a negative result; per instructions missing prerequisites remain open and should be reported as inconclusive rather than confirmed or not-reproducible.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (open). plan_test for /info.php was refused because no operator-declared test_resources entry exists for this CWE-200 finding, leaving the mandated access-control contrast (signed-in vs unauthenticated) unexecutable through the available proof mechanism.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-018"></a>
<details>
<summary>T-018: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Unauthenticated GET /legal/content?p=../../../../../../tmp/verifier-marker.txt returned the marker file contents, proving path traversal outside templates/legal directory.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-018-2117300da31c8db2-path-traversal-in-legal-content-endpoint-http-1.png`, `evidence/T-018-2117300da31c8db2-path-traversal-in-legal-content-endpoint-http-2.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- variant-001: The decisive evidence is the response body containing the marker file's content, but the response panel/image only shows status line and headers (HTTP/1.1 200 OK, content-type) with no body text at all.
- variant-001: The disclosed left-out items (excerpt not an exact quote, marks not matching the decoded request/answer) are acknowledged but not resolved in the presentation; the reader is told evidence was adjusted/omitted without being shown what the a…
```

</details>

<a id="details-t-019"></a>
<details>
<summary>T-019: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source confirms Avatar.php:18 passes url directly to file_get_contents with no validation, and UserController.php defines POST /[redacted]/avatar/url/{id} calling this sink (steps 2,10). However, the controller refused both the direct write attempt (step 8) and derive_request attempts (steps 9,11) citing the route as lacking recorded evidence in the form required by this session, and the decision budget is now exhausted before a permitted write could be sent. No marker_read=true request was executed, so arbitrary file read via this endpoint was not proven at runtime despite strong source-level evidence.
```

**Other observations** (not verified)

```text
Avatar.php:18 getFromUrl() calls file_get_contents($url) with no scheme/host/path validation (step 10).
UserController.php:111-130 defines POST /[redacted]/avatar/url/{id} which takes form field 'url' and passes it to getFromUrl (step 2).
The rendered account page confirms this form exists and posts to /[redacted]/avatar/url/2 (step 7).
The controller repeatedly refused the write request and derive_request calls for this route as lacking required evidence format, preventing a runtime proof attempt within the allotted decision budget.
Prerequisite read: GET /profile, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /user, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Source confirms the POST /[redacted]/avatar/url/{id} route reads the 'url' form field and passes it unvalidated to Avatar::getFromUrl, then writes the fetched content as the [redacted]'s avatar.
QA interpretation from review 1. Step 10 (observed). Avatar.php:18 confirms file_get_contents($url) is called directly with no scheme/host restriction, matching the finding's sink claim.
QA interpretation from review 1. Step 8 (open). A direct POST with file:// payload to the avatar/url endpoint was refused by the test harness's routing rules, so no marker_read=true runtime confirmation of file read was obtained.
QA interpretation from review 1. Step 11 (open). derive_request attempts citing the sink source were refused for lacking a recorded prior request to that exact path, leaving runtime reachability of the vulnerable code path unproven within this session's budget.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-022"></a>
<details>
<summary>T-022: test plan, the test agent's explanation, evidence review</summary>

**Other observations** (not verified)

```text
Prerequisite read: GET /profile, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /mon-compte, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /user, a request this finding's test needed but the assessment does not name (VER-047).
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

<a id="details-t-011"></a>
<details>
<summary>T-011: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source confirms the sink: templates/blog/post.html.twig:40 renders comment.content with the raw filter (no escaping), and BlogController.php declares POST /post/{post}/comment which stores request.get('comment') unsanitized via CommentRepository, matching the finding's described stored XSS mechanism. However, every attempt to actually send the required write (POST /post/6/comment with the proof payload) was refused by the controller as having no matching route for this finding, and three separate derive_request attempts citing the controller route declaration and the post.html.twig form were also refused for lacking qualifying evidence (no prior recorded POST to that path). Without a permitted route to create the stored comment, the payload could not be stored, and therefore browser_check could not observe any script execution. This is a missing prerequisite (no evidenced/permitted write route), not a negative test of the application's behavior, so no reproducibility conclusion can be drawn either way.
```

**Other observations** (not verified)

```text
Source read confirms sink at post.html.twig:40 using the raw filter on comment.content, and the comment-creation route at BlogController.php lines 44-57 stores the comment content unsanitized.
All attempts (direct http_request and three derive_request calls citing the controller declaration and the template's form) to POST to /post/{post}/comment were refused by the controller as not matching this finding's declared/evidenced routes.
No comment could be stored with the proof-of-concept payload, so no browser_check for script execution was possible.
Prerequisite read: GET /, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms the sink: comment.content rendered with raw filter at post.html.twig:40, and BlogController.php declares POST /post/{post}/comment storing request.get('comment') unsanitized, matching the finding's mechanism.
QA interpretation from review 1. Step 4 (open). Direct http_request to POST /post/6/comment was refused as having no matching route in this finding's permitted set, blocking creation of the stored payload needed for browser_check.
QA interpretation from review 1. Step 6 (open). Repeated derive_request attempts citing the controller route declaration and the template's form action were refused for lacking a recorded prior POST to that path, exhausting available correction attempts without reaching a permitted write.
QA interpretation from review 1. Step 9 (observed). Final retry of the direct POST also refused, confirming no available route/capability combination in this variant could store the XSS payload, so execution could not be observed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="run-plan"></a>

## Appendix: run plan

Made by the model before the first test. It set the order and gave each test agent a starting point; it is not evidence.

Run tests in order of severity and ease: unauthenticated critical SQLi/RCE/traversal first, then authenticated privilege-escalation and IDOR findings grouped by shared account setup, then lower-severity XSS/SSRF/info-exposure. No results are claimed; this only sets the test order and prerequisites.

Shared preparation:

- Two non-admin test accounts (account-1 as caller, account-2 as victim/promotion target), both logged in via proof_browser where needed.: T-005, T-025, T-024, T-035
- A single logged-in account-1 session for actions against the attacker's own resources (about field, comment, avatar URL).: T-004, T-011, T-022, T-019

| Finding | Approach | Needs | After |
| --- | --- | --- | --- |
| T-003 SQL injection in login query — UserRepository.php:74 | As unauthenticated [redacted], POST /login with email=' OR 1=1 -- and any password; observe whether a session is created and for which account (check /admin or profile to see identity). | - | - |
| T-012 SQL injection in blog search — PostRepository.php:64 | As unauthenticated [redacted], GET /search?s= with a UNION-based SQLi payload; observe whether response includes [redacted] table data (emails/hashes) not belonging to posts. | - | - |
| T-002 OS command injection | As unauthenticated [redacted], GET / with Referer header containing a command-substitution payload reaching the callback listener (e.g. curl to listener); observe callback listener hit confirming command execution as web [redacted]. | confirmation trackingEnabled is true in this deployment | - |
| T-004 Server-side template injection — TemplateFromStringExtension.php:22 | As account-1, POST a Twig SSTI payload (e.g. {{7*7}} or file_excerpt read of marker_file) to /[redacted]/about/, then comment on a post; view post page as account-2 and observe rendered output or marker_file contents. | - | - |
| T-005 Missing authorization on admin and role routes — AdminController.php:32 | As account-1, POST /[redacted]/role/{account-1 id} with role=1; then check if account-1 can access admin-only pages (e.g. /admin). Decides on unauthorized self-promotion. | - | - |
| T-025 Admin routes show no role check — AdminController.php:53 | As account-1 (now possibly self-promoted, or as plain non-admin if T-005 blocked), GET /admin and POST /admin/delete/{account-2 id}/ and /admin/create; observe whether listing/deletion/creation succeeds without admin role. | - | T-005 |
| T-024 Missing object-level authorization on user routes — UserController.php:41 | As account-1, POST /[redacted]/password/{account-2 id} with new password; then attempt login as account-2 with that password to confirm takeover without ownership check. | - | - |
| T-035 Avatar deletion lacks ownership check — UserController.php:159 | As account-1, with account-2 having a set avatar, GET /[redacted]/avatar/delete/{account-2 id}; observe whether account-2's avatar is removed without ownership check. | - | T-024 |
| T-018 Path traversal in legal content endpoint — BlogController.php:95 | As unauthenticated [redacted], GET /legal/content?p=../../.env (or similar traversal); observe whether response body contains file contents outside templates/legal. | - | - |
| T-022 Server-side request forgery — Avatar.php:18 | As account-1, POST to /[redacted]/avatar/url/{own id} with an internal/local URL or callback listener URL; observe whether the server fetches it, indicated by a callback listener hit. | - | - |
| T-019 Avatar URL fetch reads arbitrary files and URLs — Avatar.php:18 | As account-1, POST to /[redacted]/avatar/url/{own id} with file:///etc/passwd or path to marker_file; download resulting saved avatar and check if it contains file contents, confirming arbitrary file read via same endpoint as T-022. | - | T-022 |
| T-011 Stored cross-site scripting in comments — post.html.twig:40 | As account-1, post a comment containing a script tag that calls the callback listener; view the post page in proof_browser as account-2 and observe whether the script executes (callback hit or visible alert). | - | - |
| T-031 Publicly exposed phpinfo page — public/info.php:2 | As unauthenticated [redacted], GET /info.php; observe whether phpinfo output is returned, disclosing PHP configuration. Low severity, test last. | - | - |
