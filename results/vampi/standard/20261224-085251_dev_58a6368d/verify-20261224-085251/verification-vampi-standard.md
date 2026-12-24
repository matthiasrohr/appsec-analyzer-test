# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/vampi/standard/20261224-085251/assessment/appsec-assessment-vampi-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-vampi-standard.html)
- **Run:** 2026-12-24 09:04 UTC · AppSec Verifier 0.1.0a1 (d8af09e3, 2026-12-24) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-24 09:04 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 7/7 scheduled findings started (100%)
- **Undecided** 1 limit reached · 1 insufficient evidence (by attempt)
- **Confirmed in code, no runtime result** 1 insufficient evidence · 1 other (by attempt)
- **Test agent** 47 model calls · 498.98s · $0.8265 at API prices
- **Technical QA** 6 model calls · 76.15s · $0.1876 at API prices
- **Presentation** 8 model calls · 87.29s · $0.1146 at API prices
- **Evidence QA** 3 model calls · 14.42s · $0.0628 at API prices

## Summary

🟥 **3 verified** · 🟦 2 confirmed in code · 🟨 2 undecided · 14 unsupported or incomplete · 21 of 21 findings selected · no rating changed

**Confirmed by assessment severity** 1 critical · 2 high

**Findings requiring review (2)**

- [T-008](#t-008) · Technical QA needs attention
- [T-017](#t-017) · Technical QA needs attention

**Coverage gaps** 14 unsupported or incomplete

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| Access control | 6 | 6 | 2 | 2 | 0 | 2 | 0 | 0 |
| Other | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 14 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for.

### SQL injection · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-003](#t-003) · SQL injection in username lookup — models/user_model.py:73 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### Access control · 2 of 6 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-004](#t-004) · Unauthenticated database reset endpoint — api_views/main.py:7 | 🟠 High | Without a login the same answer as admin-1, compared in code; a random path next to it: 404. |
| 🟥 **Verified** | [T-005](#t-005) · Unauthenticated user listing and debug dump — api_views/users.py:25 | 🟠 High | Without a login the same answer as account-1, compared in code; a random path next to it: 404. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-008](#t-008) · Broken object-level authorization on book secrets — api_views/books.py:51 | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: no cited write of the owner carries the marker. |
| 🟦 Confirmed in code | [T-010](#t-010) · Any user can change another user's password — api_views/users.py:187 | 🟠 High | Runtime test: no result. Agent's assessment: The access-control proof requires the owner to create a test record (new user account) via an evidenced write route before the password-change proof can be executed, since the |
| 🟨 Undecided | [T-009](#t-009) · User listings served without authentication — api_views/users.py:25 | 🟠 High | Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |
| 🟨 Undecided · Technical QA needs attention | [T-017](#t-017) · User details exposed without authentication — api_views/users.py:46 | 🟡 Medium | Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-011"></a>T-011 · Mass assignment of admin flag at registration — api_views/users.py:60 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-012"></a>T-012 · Registration lets callers self-assign admin — api_views/users.py:66 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-001"></a>T-001 · Hardcoded Flask SECRET_KEY literal — config.py:13 | 🟠 High | no test method for CWE-798 |
| <a id="t-002"></a>T-002 · Password change does not require the current password — api_views/users.py:189 | 🟠 High | no test method for CWE-620 |
| <a id="t-006"></a>T-006 · Plaintext password storage and comparison — api_views/users.py:93 | 🟠 High | no test method for CWE-256 |
| <a id="t-007"></a>T-007 · Flask debug mode enabled on all interfaces — app.py:19 | 🟠 High | no test method for CWE-489 |
| <a id="t-013"></a>T-013 · Missing Container Image Signing — docker-image.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-014"></a>T-014 · CI actions pinned to mutable tags in GitHub workflow | 🟡 Medium | no test method for CWE-829 |
| <a id="t-015"></a>T-015 · Container base image not pinned to digest — Dockerfile:1 | 🟡 Medium | no test method for CWE-1104 |
| <a id="t-016"></a>T-016 · User enumeration and unthrottled login and registration — api_views/users.py:106 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-018"></a>T-018 · Regular expression denial of service in email update — api_views/users.py:144 | 🟡 Medium | no test method for CWE-1333 |
| <a id="t-019"></a>T-019 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:8 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-020"></a>T-020 · Missing Workflow Permissions Block — docker-image.yml:9 | 🟡 Medium | no test method for CWE-732 |
| <a id="t-021"></a>T-021 · Deployment lacks browser or transport protections | 🟡 Medium | no test method for CWE-693 |

## Tested findings

### SQL injection

<a id="t-003"></a>
#### 🟥 T-003 · SQL injection in username lookup — models/user_model.py:73

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-24 09:05 UTC | [F-003](../assessment/appsec-assessment-vampi-standard.html#t-003) |

**What the test showed:** SQL injection through username, because only a syntax break in username makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 3, 9: no engine error; balanced '"', steps 5, 11: no engine error; balanced '`', steps 7, 13: no engine error; syntax break "'", steps 2, 8: engine error; syntax break '"', steps 4, 10: no engine error; syntax break '`', steps 6, 12: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /users/v1/admin%27` | anonymous | 500, 44702 bytes |
| **3** | `GET /users/v1/admin%27%27` | anonymous | 404, 48 bytes |
| **4** | `GET /users/v1/admin%22` | anonymous | 404, 48 bytes |
| **5** | `GET /users/v1/admin%22%22` | anonymous | 404, 48 bytes |
| **6** | `GET /users/v1/admin%60` | anonymous | 404, 48 bytes |
| **7** | `GET /users/v1/admin%60%60` | anonymous | 404, 48 bytes |
| **8** | `GET /users/v1/admin%27` | anonymous | 500, 44702 bytes |
| **9** | `GET /users/v1/admin%27%27` | anonymous | 404, 48 bytes |
| **10** | `GET /users/v1/admin%22` | anonymous | 404, 48 bytes |
| **11** | `GET /users/v1/admin%22%22` | anonymous | 404, 48 bytes |
| **12** | `GET /users/v1/admin%60` | anonymous | 404, 48 bytes |
| **13** | `GET /users/v1/admin%60%60` | anonymous | 404, 48 bytes |

##### Evidence images

![Evidence image evidence/T-003-118b3270fea7154f-sql-injection-in-username-lookup-http-1.png](evidence/T-003-118b3270fea7154f-sql-injection-in-username-lookup-http-1.png)

![Evidence image evidence/T-003-118b3270fea7154f-sql-injection-in-username-lookup-http-2.png](evidence/T-003-118b3270fea7154f-sql-injection-in-username-lookup-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-118b3270fea7154f-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 5, 6, 7, 10, 11, 12, 13.

```text
Test agent's account: An unauthenticated GET to /users/v1/{username} with a single quote in the username (admin') causes a backend SQL engine error (HTTP 500), proving the value reaches the SQL engine unsanitized. Escaping the quote (admin'') or using non-SQL metacharacters (", `) returns the normal 404 'not found' response instead, showing the break is specific to unbalanced SQL syntax and not a generic parsing issue.
```

**Attack · step 2** · `GET /users/v1/admin%27` as anonymous → 500, 44702 bytes

```text
Test agent: Unbalanced single quote in username triggers backend SQL error
Verifier's observation: engine error
```

```http
GET /users/v1/admin' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 3** · `GET /users/v1/admin%27%27` as anonymous → 404, 48 bytes

```text
Test agent: Balanced single quotes (escaped) return normal not-found response
Verifier's observation: no engine error
```

```http
GET /users/v1/admin'' HTTP/1.1

HTTP/1.1 404 Not Found

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `GET /users/v1/admin%22` as anonymous → 404, 48 bytes

```text
Test agent: Non-SQL metacharacter (double quote) returns normal not-found response
Verifier's observation: no engine error
```

```http
GET /users/v1/admin" HTTP/1.1

HTTP/1.1 404 Not Found

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 8** · `GET /users/v1/admin%27` as anonymous → 500, 44702 bytes

```text
Test agent: Repeat of the single-quote break, same SQL engine error
Verifier's observation: engine error
```

```http
GET /users/v1/admin' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `GET /users/v1/admin%27%27` as anonymous → 404, 48 bytes

```text
Test agent: Repeat of the balanced single-quote control, normal response
Verifier's observation: no engine error
```

```http
GET /users/v1/admin'' HTTP/1.1

HTTP/1.1 404 Not Found

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** (balanced '"') · `GET /users/v1/admin%22%22` as anonymous → 404, 48 bytes

```text
engine error: no
```

```http
GET /users/v1/admin%22%22 HTTP/1.1

HTTP/1.1 404 Not Found
content-type: application/json

{ "status": "fail", "message": "User not found"}
```

**Control · step 7** (balanced '`') · `GET /users/v1/admin%60%60` as anonymous → 404, 48 bytes

```text
engine error: no
```

```http
GET /users/v1/admin%60%60 HTTP/1.1

HTTP/1.1 404 Not Found
content-type: application/json

{ "status": "fail", "message": "User not found"}
```

**Control · step 11** (balanced '"') · `GET /users/v1/admin%22%22` as anonymous → 404, 48 bytes

```text
engine error: no
```

```http
GET /users/v1/admin%22%22 HTTP/1.1

HTTP/1.1 404 Not Found
content-type: application/json

{ "status": "fail", "message": "User not found"}
```

**Control · step 13** (balanced '`') · `GET /users/v1/admin%60%60` as anonymous → 404, 48 bytes

```text
engine error: no
```

```http
GET /users/v1/admin%60%60 HTTP/1.1

HTTP/1.1 404 Not Found
content-type: application/json

{ "status": "fail", "message": "User not found"}
```

**Attack · step 6** (syntax break '`') · `GET /users/v1/admin%60` as anonymous → 404, 48 bytes

```text
engine error: no
```

```http
GET /users/v1/admin%60 HTTP/1.1

HTTP/1.1 404 Not Found
content-type: application/json

{ "status": "fail", "message": "User not found"}
```

**Attack · step 10** (syntax break '"') · `GET /users/v1/admin%22` as anonymous → 404, 48 bytes

```text
engine error: no
```

```http
GET /users/v1/admin%22 HTTP/1.1

HTTP/1.1 404 Not Found
content-type: application/json

{ "status": "fail", "message": "User not found"}
```

**Attack · step 12** (syntax break '`') · `GET /users/v1/admin%60` as anonymous → 404, 48 bytes

```text
engine error: no
```

```http
GET /users/v1/admin%60 HTTP/1.1

HTTP/1.1 404 Not Found
content-type: application/json

{ "status": "fail", "message": "User not found"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/users/v1/{username}` as code.
- **Test** — Recorded 12 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /users/v1/{username}
Responses  crafted 500 · 404

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"
```

</details>

Cross-run key `models/user_model.py|CWE-89` · files: `evidence/T-003-118b3270fea7154f-exchanges.json`, `evidence/T-003-118b3270fea7154f-poc.har`, `evidence/T-003-118b3270fea7154f-sql-injection-in-username-lookup-http-1.png`, `evidence/T-003-118b3270fea7154f-sql-injection-in-username-lookup-http-2.png` · [test details](#details-t-003)

### Access control

<a id="t-004"></a>
#### 🟥 T-004 · Unauthenticated database reset endpoint — api_views/main.py:7

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-306 · access control | clear | 2026-12-24 09:06 UTC | [F-004](../assessment/appsec-assessment-vampi-standard.html#t-004) |

**What the test showed:** Missing authentication, because without a login, GET /createdb returns the same answer as for admin-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 404 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-004; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, invalid proof reference, identity or browser.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /createdb` | admin-1 | 200, 36 bytes |
| **3** | `GET /createdb` | anonymous | 200, 36 bytes |
| **4** | `GET /vrf14dea50e697c8073` | anonymous | 404, 205 bytes |

##### Evidence images

![Evidence image evidence/T-004-unauthenticated-database-reset-endpoint-http-1.png](evidence/T-004-unauthenticated-database-reset-endpoint-http-1.png)

![Evidence image evidence/T-004-unauthenticated-database-reset-endpoint-http-2.png](evidence/T-004-unauthenticated-database-reset-endpoint-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-004-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, which is not an exact quote from its recorded answer.

```text
Test agent's account: An unauthenticated request to GET /createdb returns HTTP 200 with the same success response an authenticated admin would get, proving the destructive database-reset endpoint requires no credentials. A control request to a random path returns 404, ruling out that all paths are open.
```

**Normal request · step 2** · `GET /createdb` as admin-1 → 200, 36 bytes

```text
Test agent: Admin-authenticated request to the reset endpoint (response withheld)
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
```

**Control · step 4** · `GET /vrf14dea50e697c8073` as anonymous → 404, 205 bytes

```text
Test agent: Unauthenticated request to an unrelated random path returns 404, showing the server does not allow all unauthenticated …
```

```http
GET /vrf14dea50e697c8073 HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/createdb` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — Without a login the same answer as admin-1, compared in code; a random path next to it: 404.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /createdb
Responses  crafted 200, 36 B · 404, 205 B

the agent said: "The /createdb endpoint is reachable without authentication and performs a destructive database reset that should require an admin role."
```

</details>

Cross-run key `api_views/main.py|CWE-306` · files: `evidence/T-004-exchanges.json`, `evidence/T-004-poc.har`, `evidence/T-004-unauthenticated-database-reset-endpoint-http-1.png`, `evidence/T-004-unauthenticated-database-reset-endpoint-http-2.png` · [test details](#details-t-004)

<a id="t-005"></a>
#### 🟥 T-005 · Unauthenticated user listing and debug dump — api_views/users.py:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-200 · access control | clear | 2026-12-24 09:06 UTC | [F-005](../assessment/appsec-assessment-vampi-standard.html#t-005) |

**What the test showed:** Exposure of sensitive information, because without a login, GET /users/v1/_debug returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 404 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-005; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /users/v1/_debug` | account-1 | 200, 382 bytes |
| **3** | `GET /users/v1/_debug` | anonymous | 200, 382 bytes |
| **4** | `GET /users/v1/vrfc1d15a0633144cd4` | anonymous | 404, 48 bytes |

##### Evidence images

![Evidence image evidence/T-005-unauthenticated-user-listing-and-debug-dump-http-1.png](evidence/T-005-unauthenticated-user-listing-and-debug-dump-http-1.png)

![Evidence image evidence/T-005-unauthenticated-user-listing-and-debug-dump-http-2.png](evidence/T-005-unauthenticated-user-listing-and-debug-dump-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-005-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept.

```text
Test agent's account: An unauthenticated GET to /users/v1/_debug returns the same 200 OK JSON body listing all users (username, email, password field, admin flag) that an authenticated account receives, while a neighboring random path returns 404 — confirming the endpoint leaks sensitive data to anyone without credentials.
```

**Normal request · step 2** · `GET /users/v1/_debug` as account-1 → 200, 382 bytes

```text
Test agent: Authenticated account requests the debug endpoint
```

```http
GET /users/v1/_debug HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /users/v1/_debug` as anonymous → 200, 382 bytes

```text
Test agent: Same request sent with no credentials returns identical 200 OK with full user data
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

**Control · step 4** · `GET /users/v1/vrfc1d15a0633144cd4` as anonymous → 404, 48 bytes

```text
Test agent: Unauthenticated request to a neighboring random path returns 404, showing the 200 on _debug is not generic routing beha…
```

```http
GET /users/v1/vrfc1d15a0633144cd4 HTTP/1.1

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

the agent said: "The _debug endpoint requires no authentication, exposing all users' plaintext passwords/emails/admin flags to anyone, unlike properly protected endpoints that require sign-in."
```

</details>

Cross-run key `api_views/users.py|CWE-200` · files: `evidence/T-005-exchanges.json`, `evidence/T-005-poc.har`, `evidence/T-005-unauthenticated-user-listing-and-debug-dump-http-1.png`, `evidence/T-005-unauthenticated-user-listing-and-debug-dump-http-2.png` · [test details](#details-t-005)

<a id="t-008"></a>
#### 🟦 T-008 · Broken object-level authorization on book secrets — api_views/books.py:51

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 09:09 UTC | [F-008](../assessment/appsec-assessment-vampi-standard.html#t-008) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: no cited write of the owner carries the marker.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /books/v1, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /books/v1` | account-1 | 400, 68 bytes |
| **4** | `POST /books/v1` | account-1 | 200, 56 bytes |
| **5** | `GET /books/v1/book-vrfca56133c` | account-1 | 200, 84 bytes |
| **6** | `GET /books/v1/book-vrfca56133c` | anonymous | 401, 119 bytes |
| **7** | `GET /books/v1/book-vrfca56133c` | account-2 | 200, 84 bytes |
| 9 | `POST /books/v1` | account-1 | 200, 56 bytes |
| 10 | `POST /books/v1` | account-1 | 200, 56 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-008-63b0f5b3e767a46e-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, which is not an exact quote from its recorded answer.

```text
Test agent's account: Account-1 created a book titled with the finding's marker and a secret. Account-2, an unrelated authenticated user, was able to GET /books/v1/book-vrfca56133c and received account-1's secret verbatim, proving object-level authorization is broken on this endpoint. An unauthenticated request was correctly rejected, showing the issue is specifically missing per-user ownership scoping, not missing au…
```

**Normal request · step 4** · `POST /books/v1` as account-1 → 200, 56 bytes

```text
Test agent: Account-1 creates a book containing the finding's marker
```

```http
POST /books/v1 HTTP/1.1

{"book_title":"book-vrfca56133c","secret":"secret-vrfca56133c"}

HTTP/1.1 200 OK
content-type: application/json

{"message": "Book has been added.", "status": "success"}
```

**Normal request · step 5** · `GET /books/v1/book-vrfca56133c` as account-1 → 200, 84 bytes

```text
Test agent: Account-1 (owner) reads its own book and secret
```

```http
GET /books/v1/book-vrfca56133c HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{"book_title": "book-vrfca56133c", "owner": "name1", "secret": "[credential withheld]"}
```

**Control · step 6** · `GET /books/v1/book-vrfca56133c` as anonymous → 401, 119 bytes

```text
Test agent: Unauthenticated request to same book is rejected
```

```http
GET /books/v1/book-vrfca56133c HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: application/problem+json
```

**Attack · step 7** · `GET /books/v1/book-vrfca56133c` as account-2 → 200, 84 bytes

```text
Test agent: Account-2 reads account-1's book by title and gets the identical secret
⟦"owner": "name1", "secret"⟧: Another user's owner and secret exposed to account-2
```

```http
GET /books/v1/book-vrfca56133c HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

{"book_title": "book-vrfca56133c", ⟦"owner": "name1", "secret"⟧: "[credential withheld]"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/books/v1/:title` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: no cited write of the owner carries the marker.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /books/v1/:title

the agent said: "Token of account-1 can read the secret of a book owned by account-2 via GET /books/v1/{title}, since filtering is by title only, not owner."
verdict not accepted: no cited write of the owner carries the marker
verdict not accepted: no cited write of the owner carries the marker
```

</details>

Cross-run key `api_views/books.py|CWE-639` · files: `evidence/T-008-63b0f5b3e767a46e-poc.har`, `evidence/T-008-63b0f5b3e767a46e-broken-object-level-authorization-on-book-secrets-http-1.…`, `evidence/T-008-63b0f5b3e767a46e-broken-object-level-authorization-on-book-secrets-http-2.…` · [test details](#details-t-008)

<a id="t-010"></a>
#### 🟦 T-010 · Any user can change another user's password — api_views/users.py:187

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-24 09:11 UTC | [F-010](../assessment/appsec-assessment-vampi-standard.html#t-010) |

Runtime test: no result. Agent's assessment: The access-control proof requires the owner to create a test record (new user account) via an evidenced write route before the password-change proof can be executed, since the finding's PUT /users/v1/{username}/password write must not name….

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/users/v1/:username/password` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The access-control proof requires the owner to create a test record (new user account) via an evidenced write route before the password-change proof can be executed, since the finding's PUT /users/v1/{username}/password….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /users/v1/:username/password

the agent said: "A valid token of account-1 can overwrite account-2's password via PUT /users/v1/{username}/password using the path username rather than the token subject."
```

</details>

Cross-run key `api_views/users.py|CWE-639` · [test details](#details-t-010)

<a id="t-009"></a>
#### 🟨 T-009 · User listings served without authentication — api_views/users.py:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟠 High, unchanged | CWE-862 · access control | not-reviewed | 2026-12-24 09:13 UTC | [F-009](../assessment/appsec-assessment-vampi-standard.html#t-009) |

**Why not confirmed:** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 10 | `GET /users/v1` | anonymous | 200, 236 bytes |
| 12 | `GET /users/v1` | account-1 | 200, 236 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: a confirmed verdict must cite at least two steps in proof_steps
```

</details>

Cross-run key `api_views/users.py|CWE-862` · files: `evidence/T-009-poc.har`, `evidence/T-009-user-listings-served-without-authentication-http-1.png` · [test details](#details-t-009)

<a id="t-017"></a>
#### 🟨 T-017 · User details exposed without authentication — api_views/users.py:46

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-862 · access control | needs-attention | 2026-12-24 09:15 UTC | [F-017](../assessment/appsec-assessment-vampi-standard.html#t-017) |

**What the test showed:** Missing authorization not confirmed, although without a login, GET /users/v1/admin returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 14, identical as compared in code (step 16).
- ✓ **Control:** random path next to it, without login: 404 (step 17), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-017; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /users/v1/account-1` | admin-1 | 404, 48 bytes |
| 3 | `GET /users/v1/account-1` | account-1 | 404, 48 bytes |
| 4 | `GET /users/v1/account-1` | account-2 | 404, 48 bytes |
| 5 | `GET /users/v1/account-1` | anonymous | 404, 48 bytes |
| 6 | `GET /users/v1/vrf4791c57932ecf592` | anonymous | 404, 48 bytes |
| 10 | `GET /users/v1/admin` | anonymous | 200, 48 bytes |
| **13** | `GET /users/v1/admin` | admin-1 | 200, 48 bytes |
| **14** | `GET /users/v1/admin` | account-1 | 200, 48 bytes |
| **15** | `GET /users/v1/admin` | account-2 | 200, 48 bytes |
| **16** | `GET /users/v1/admin` | anonymous | 200, 48 bytes |
| **17** | `GET /users/v1/vrf4791c579f6e6d88a` | anonymous | 404, 48 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-017-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 16, which is not an exact quote from its recorded answer.

```text
Test agent's account: An unauthenticated GET to /users/v1/admin returned the full user profile (username and email) with HTTP 200, identical to what signed-in normal and privileged accounts received for the same path, while a random nonexistent username returned 404. This confirms the endpoint exposes user records to anyone without requiring a login token.
```

**Attack · step 16** · `GET /users/v1/admin` as anonymous → 200, 48 bytes

```text
Test agent: Unauthenticated GET to /users/v1/admin
```

```http
GET /users/v1/admin HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json
```

**Control · step 13** · `GET /users/v1/admin` as admin-1 → 200, 48 bytes

```text
Test agent: Same GET as privileged admin-1 account, status 200 (identical)
```

```http
GET /users/v1/admin HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 14** · `GET /users/v1/admin` as account-1 → 200, 48 bytes

```text
Test agent: Same GET as normal account-1, status 200 (identical)
```

```http
GET /users/v1/admin HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 15** · `GET /users/v1/admin` as account-2 → 200, 48 bytes

```text
Test agent: Same GET as normal account-2, status 200 (identical)
```

```http
GET /users/v1/admin HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 17** · `GET /users/v1/vrf4791c579f6e6d88a` as anonymous → 404, 48 bytes

```text
Test agent: Unauthenticated GET to a random nonexistent username returns 404, ruling out a blanket 200 response
```

```http
GET /users/v1/vrf4791c579f6e6d88a HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/users/v1/admin` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 11 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /users/v1/admin
Responses  crafted 404, 48 B · 200, 48 B

the agent said: "GET /users/v1/{username} returns the full user record without any authentication token, identical to what a signed-in or privileged account would get, confirming CWE-862."
```

</details>

Cross-run key `api_views/users.py|CWE-862` · files: `evidence/T-017-exchanges.json`, `evidence/T-017-poc.har`, `evidence/T-017-user-details-exposed-without-authentication-http-1.png`, `evidence/T-017-user-details-exposed-without-authentication-http-2.png` · [test details](#details-t-017)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-003"></a>
<details>
<summary>T-003: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /users/v1/{username}
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The Verifier's control-character probe on the username path parameter (GET /users/v1/{username}) showed a stable behavioural split: unbalanced quote (') consistently caused a 500 engine error, while its balanced counterpart ('') and the double-quote/backtick breaks/balances all returned 404. This matches the finding's hypothesis that the username is interpolated unsanitized into a raw SQL SELECT via f-string (models/user_model.py:73), since an unescaped single quote breaks the SQL string literal and causes a backend SQL error, while the escaped/balanced version parses without error. The split was reproduced twice (steps 2-13), confirming it is not noise.
```

**Other observations** (not verified)

```text
Only the single-quote metacharacter triggered engine errors; double-quote and backtick did not, consistent with a single-quoted SQL string literal context.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-003-118b3270fea7154f-sql-injection-in-username-lookup-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-004"></a>
<details>
<summary>T-004: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /createdb
  hypothesis: The /createdb endpoint is reachable without authentication and performs a destructive database reset
    that should require an admin role.
```

**Test agent's explanation** (not proof)

```text
The /createdb endpoint returned identical 200 OK responses both with admin-1 credentials and without any credentials, while a random neighboring path returned 404. This confirms the endpoint requires no authentication and is reachable by anyone, consistent with the finding that it performs a destructive database reset without access control.
```

**Other observations** (not verified)

```text
The endpoint's destructive action (actual DB reset) was not re-triggered beyond what the comparison required, per intrusive-mode and destructive-test caution.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Unauthenticated GET /createdb returned 200 with body 'Database populated.', identical status to the admin-1 request in step 2, showing the destructive reset is reachable without any credentials.
QA interpretation from review 1. Step 4 (observed). Control request to an unrelated random path returned 404, confirming routing/control baseline works and the 200 on /createdb is not an artifact of generic request handling.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-004-unauthenticated-database-reset-endpoint-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-005"></a>
<details>
<summary>T-005: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /users/v1/_debug
  hypothesis: The _debug endpoint requires no authentication, exposing all users' plaintext passwords/emails/admin
    flags to anyone, unlike properly protected endpoints that require sign-in.
```

**Test agent's explanation** (not proof)

```text
The /users/v1/_debug endpoint returns identical 200 OK content (length 382) both when authenticated as account-1 and without any credentials, while a random neighboring path returns 404. This proves the endpoint requires no authentication and exposes sensitive debug data to anyone.
```

**Other observations** (not verified)

```text
Body content of the debug endpoint was withheld in the tool evidence, but identical status/length between authenticated and unauthenticated requests establishes the missing-auth control.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Unauthenticated GET /users/v1/_debug returns 200 with full user listing including admin flags and passwords, identical length to the authenticated response in step 2, establishing no authentication is enforced.
QA interpretation from review 1. Step 4 (observed). A neighboring nonexistent path returns 404, ruling out generic catch-all routing as an explanation for the 200 on _debug.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-005-unauthenticated-user-listing-and-debug-dump-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-008"></a>
<details>
<summary>T-008: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /books/v1/:title
  hypothesis: Token of account-1 can read the secret of a book owned by account-2 via GET /books/v1/{title}, since
    filtering is by title only, not owner.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: no cited write of the owner carries the marker. Agent's claim: Account-1 created a book with the marker in its title (step 4), read it back and saw the marker plus its secret (step 5). The same read without a role was rejected with 401 (step 6), but account-2, a different authenticated user, received the identical response including account-1's secret and the marker-named book (step 7). This confirms GET /books/v1/{title} filters only by title, not by token subject, allowing any authenticated user to read another user's book secret.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). Account-1 wrote a book with marker in the title and a secret value.
QA interpretation from review 1. Step 7 (open). Account-2 read the same title and received account-1's secret, but the secret's content was redacted in the excerpt so the write-to-read correlation via the secret value itself is not independently verifiable.

The marker was embedded only in the book_title (e.g. 'book-vrfca56133c'), not in the secret_content field itself. The proof_feedback repeatedly flagged 'no cited write of the owner carries the marker' and the agent responded by creating more books with marker-bearing titles (steps 9-10) rather than embedding the marker in the secret value. As a result, cross-account disclosure is demonstrated only via title matching plus a redacted secret placeholder, not a verifiable unique secret value tied to the write, so the write-to-read correlation required by the proof contract remains unmet.
Follow-up question: Can you repeat the sequence creating a book whose secret field itself contains the marker string, then have account-2 read it, so the response body demonstrably contains the same marker-bearing secret that account-1 wrote?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-010"></a>
<details>
<summary>T-010: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /users/v1/:username/password
  hypothesis: A valid token of account-1 can overwrite account-2's password via PUT /users/v1/{username}/password
    using the path username rather than the token subject.
```

**Test agent's explanation** (not proof)

```text
The access-control proof requires the owner to create a test record (new user account) via an evidenced write route before the password-change proof can be executed, since the finding's PUT /users/v1/{username}/password write must not name an existing account in its path. No evidenced route for creating a new user account was found in the recorded steps: the register_user handler was read via read_source, but derive_request refused the POST /users/v1/register derivation because no prior recorded request (http_request or source-evidenced link/form call) demonstrated that path being hit, only the handler definition. Direct PUT requests to existing account usernames (account-1) were refused by the controller as naming an existing record in the path without an accepted change plan tied to a freshly created owner record. Without a way to create a new account to serve as the plan's test resource, the owner/change proof sequence (create -> read -> cross-account change -> re-read) cannot be executed within the tool constraints. This is a missing prerequisite (no evidenced account-creation route reachable for this finding), not evidence against the vulnerability's existence in source.
```

**Other observations** (not verified)

```text
Source at api_views/users.py around register_user shows a vuln-mode branch selecting admin flag from user input, and the update_password handler area (line 187) was not directly read but is cited as evidence by the finding.
No http_request in the recorded steps ever hit /users/v1/register, so derive_request lacked the evidence base needed to authorize that path for a preparation write.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Controller refused direct PUT to an existing account's password path, requiring a change-plan-created test record instead of naming an existing account.
QA interpretation from review 1. Step 8 (observed). derive_request refused to synthesize a POST /users/v1/register call because no prior recorded request demonstrated that route being hit, only the handler source was read.
QA interpretation from review 1. Step 4 (open). Whether the vulnerable env flag is active at runtime remains unconfirmed; the test could not reach the cross-account password-write effect to observe this.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-009"></a>
<details>
<summary>T-009: test plan, the test agent's explanation, evidence review</summary>

**Other observations** (not verified)

```text
Prerequisite read: GET /users/v1, a request this finding's test needed but the assessment does not name (VER-047).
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

<a id="details-t-017"></a>
<details>
<summary>T-017: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /users/v1/account-1
  hypothesis: GET /users/v1/{username} returns full user record without any authentication token, identical to what
    a signed-in account would get, confirming CWE-862.
- step: 12
  path: /users/v1/admin
  hypothesis: GET /users/v1/{username} returns the full user record without any authentication token, identical
    to what a signed-in or privileged account would get, confirming CWE-862.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Response body content was withheld in the recorded evidence; verdict rests on matching status/length across identities and the control's 404 for a nonexistent user.
Prerequisite read: GET /users/v1/admin, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: without credentials: the request as admin-1 was not answered with content; with the privileged account: the privileged account's request was not answered with content
Experiment proof held: steps 13, 14, 15, 16, 17
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 16 (observed). Anonymous GET /users/v1/admin returns 200 with full user record (username, email), identical to admin-1, account-1, and account-2 requests, establishing no differentiation by credential status for this route.
QA interpretation from review 1. Step 9 (observed). Source of get_by_username shows no token_validator call, confirming the handler itself performs no authentication check, unlike me() which does call token_validator.
QA interpretation from review 1. Step 8 (open). The OpenAPI spec (openapi3.yml) declaring route-level security for GET /users/v1/{username} was never read, leaving open whether this route is intentionally public by design rather than a missed authorization check.
QA interpretation from review 2. Step 18 (observed). Cross-identity comparison (admin-1, account-1, account-2, anonymous) all received identical 200 body for /users/v1/admin, showing the handler applies no authentication check at runtime.

The assumed 'signed-in required' restriction was never checked against openapi3.yml, though source-read is available and this was raised in the prior QA round. The architecture evidence (df-003) already labels this route as 'Unauthenticated-by-handler listing of users,' and code lacking token_validator is exactly what the finding claims, not proof of intended restriction. The response dismisses the spec question as irrelevant to the proof method rather than resolving whether the operation is deliberately public, leaving the counter-hypothesis unaddressed.
Follow-up question: Can you run read_source on openapi3.yml for the GET /users/v1/{username} path and report whether it declares a bearerAuth/security requirement or marks the operation public, to settle whether the assumed restriction is contradicted by the spec?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>
