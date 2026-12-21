# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-21 21:24 UTC · AppSec Verifier 0.1.0a1 (b9f88441, 2026-12-21) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-21 21:24 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 6/6 scheduled findings started (100%) · 7/7 runs including variants
- **Undecided** 3 insufficient evidence · 3 other · 1 no progress (by attempt)
- **Test agent** 77 model calls · 640.15s · $1.7941 at API prices
- **Technical QA** 8 model calls · 111.44s · $0.5150 at API prices
- **Presentation** 2 model calls · 26.76s · $0.0872 at API prices

## Summary

🟨 6 undecided · 6 of 110 findings selected · no rating changed

**Confirmed by assessment severity** none

**Findings requiring review (3)**

- [T-013](#t-013) · Technical QA needs attention
- [T-004](#t-004) · Technical QA needs attention
- [T-058](#t-058) · Technical QA needs attention · Technical QA stopped

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Access control | 6 | 6 | 0 | 0 | 6 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### Access control · 0 of 6 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided · Technical QA needs attention | [T-013](#t-013) · Broken authorization | 🔴 Critical | No proof: the agent's negative verdict failed the proof check: cite the owner's answered write that carries the marker. |
| 🟨 Undecided · Technical QA needs attention | [T-004](#t-004) · Systemic IDOR Missing Ownership Checks | 🟠 High | No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟨 Undecided (2 variants) · Technical QA needs attention · Technical QA stopped | [T-058](#t-058) · Missing authorization on generated product and basket item — server.ts:538 | 🟠 High | No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET o |
| 🟨 Undecided | [T-053](#t-053) · Any user can edit any product review — routes/updateProductReviews.ts:18 | 🟠 High | No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟨 Undecided | [T-114](#t-114) · Any authenticated user can list all complaints — server.ts:411 | 🟡 Medium | Agent's assessment: The finding claims GET /api/Complaints lacks per-user filtering, allowing any authenticated user to read others' complaints. |
| 🟨 Undecided | [T-107](#t-107) · Address update lacks ownership check on record id — server.ts:480 | 🟡 Medium | Agent stuck: it kept repeating a step it had already taken. A new run may get further. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

## Tested findings

### Access control

<a id="t-013"></a>
#### 🟨 T-013 · Broken authorization

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🔴 Critical, unchanged | CWE-639 · access control | needs-attention | 2026-12-21 21:27 UTC | [F-013](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-013) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: cite the owner's answered write that carries the marker.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **4** | `POST /rest/memories` | account-1 | 400, 30 bytes |
| **10** | `POST /rest/memories` | account-1 | 400, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-013-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (owner creates the record) · `POST /rest/memories` as account-1 → 400, 30 bytes

```http
POST /rest/memories HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/x-www-form-urlencoded

caption=vrf81bd5fc3&UserId=2

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"File is not passed"}
```

**Normal request · step 10** (owner creates the record) · `POST /rest/memories` as account-1 → 400, 30 bytes

```http
POST /rest/memories HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/x-www-form-urlencoded

caption=vrf81bd5fc3&UserId=2&image=data%3Aimage%2Fpng%3Bbase64%2CiVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk%2BA8AAQUBAScY42YAAAAASUVORK5CYII%3D

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"File is not passed"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/memories` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's negative verdict failed the proof check: cite the owner's answered write that carries the marker.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/memories

the agent said: "GET /rest/memories returns all users' memory records without filtering by session identity, and POST /rest/memories trusts a client-supplied UserId instead of the session user, allowing cross-account creation and reading."
verdict not accepted: cite the owner's answered write that carries the marker
```

</details>

Cross-run key `routes/memory.ts|CWE-639` · files: `evidence/T-013-poc.har`, `evidence/T-013-broken-authorization-http-1.png` · [test details](#details-t-013)

<a id="t-004"></a>
#### 🟨 T-004 · Systemic IDOR Missing Ownership Checks

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-21 21:29 UTC | [F-004](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-004) |

**Why not confirmed:** No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The evidence does not establish a conclusive result for this finding.
- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /api/BasketItems` | account-1 | 200, 1045 bytes |
| 4 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 5 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 7 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 8 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 9 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 10 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 11 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 8 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems/:id

the agent said: "PUT /api/BasketItems/:id lacks ownership check so another account can modify a basket item it does not own"
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-004-poc.har`, `evidence/T-004-systemic-idor-missing-ownership-checks-http-1.png` · [test details](#details-t-004)

<a id="t-058"></a>
#### 🟨 T-058 · Missing authorization on generated product and basket item — server.ts:538

**Undecided** · confidence low · 🟠 High, unchanged

**Review** Technical QA needs attention · Technical QA stopped

**Limits:** 2 of 2 variants tested. The evidence does not establish a conclusive result for this finding.

[test details](#details-t-058)

##### 🟨 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-862 · access control | stopped | 2026-12-21 21:31 UTC | [F-058](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-058) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /api/BasketItems lists while the other account's GET of it does not hold it; cite both.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /api/BasketItems` | account-1 | 200, 1045 bytes |
| **3** | `GET /api/BasketItems` | account-2 | 200, 1045 bytes |
| 4 | `GET /rest/basket` | account-1 | 500, 2425 bytes |
| **5** | `GET /api/BasketItems/4` | account-1 | 200, 154 bytes |
| **6** | `GET /api/BasketItems/4` | anonymous | 401, 972 bytes |
| **7** | `GET /api/BasketItems/4` | account-2 | 200, 154 bytes |
| **10** | `GET /api/BasketItems/1` | account-1 | 200, 154 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-058-95d9293fed279b85-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 2** (owner lists its records) · `GET /api/BasketItems` as account-1 → 200, 1045 bytes

```http
GET /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/data/0/id: 1
/data/1/id: 2
/data/2/id: 3
/data/3/id: 4
/data/4/id: 5
/data/5/id: 6
/data/6/id: 7
```

**Normal request · step 3** (another account lists its records) · `GET /api/BasketItems` as account-2 → 200, 1045 bytes

```http
GET /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/data/0/id: 1
/data/1/id: 2
/data/2/id: 3
/data/3/id: 4
/data/4/id: 5
/data/5/id: 6
/data/6/id: 7
```

**Normal request · step 5** (owner reads its record) · `GET /api/BasketItems/4` as account-1 → 200, 154 bytes

```http
GET /api/BasketItems/4 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"ProductId":4,"BasketId":2,"id":4,"quantity":2,"createdAt":"2026-12-21T21:24:32.602Z","updatedAt":"2026-12-21T21:24:32.602Z"}}
```

**Normal request · step 10** (owner reads its record) · `GET /api/BasketItems/1` as account-1 → 200, 154 bytes

```http
GET /api/BasketItems/1 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"ProductId":1,"BasketId":1,"id":1,"quantity":2,"createdAt":"2026-12-21T21:24:32.602Z","updatedAt":"2026-12-21T21:24:32.602Z"}}
```

**Attack · step 7** (another account reads the owner's record) · `GET /api/BasketItems/4` as account-2 → 200, 154 bytes

```text
Compared with the normal request in step 5: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /api/BasketItems/4 HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"ProductId":4,"BasketId":2,"id":4,"quantity":2,"createdAt":"2026-12-21T21:24:32.602Z","updatedAt":"2026-12-21T21:24:32.602Z"}}
```

**Control · step 6** (without login) · `GET /api/BasketItems/4` as anonymous → 401, 972 bytes

```http
GET /api/BasketItems/4 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Visible text: UnauthorizedError: No Authorization header was found OWASP Juice Shop (Express ^4.22.1) 401 UnauthorizedError: No Authorization header was found
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses. Request entries without a recorded response: 1.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /api/BasketItems ….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems/:id

the agent said: "An authenticated user can read another user's basket item via GET /api/BasketItems/:id since there is no owner check."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /api/BasketItems lists while the other account's GET of it does not hold it; cite both
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /api/BasketItems lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-058-95d9293fed279b85-poc.har`, `evidence/T-058-95d9293fed279b85-missing-authorization-on-generated-product-and-basket-ite…`

##### 🟨 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2026-12-21 21:33 UTC | [F-058](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-058) |

**What the test showed:** Missing authorization not confirmed, although another account changed the record that account-1 created.

- ✓ **Access shown:** account-2 got the answer (step 6).
- ✓ **Rule:** Only the account that owns the record may read or change it. Source: assumed by the Verifier for finding T-058; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Products` | account-1 | 201, 255 bytes |
| **3** | `GET /api/Products/57` | account-1 | 200, 255 bytes |
| **6** | `PUT /api/Products/57` | account-2 | 200, 262 bytes |
| **7** | `GET /api/Products/57` | account-1 | 200, 262 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-058-7e7fdafbdcc665f4-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the outcome role of step 7, since the verdict is inconclusive; shown as an attack.

```text
Test agent's account: account-1 created a product; account-2, a different account with no ownership of that product, sent PUT /api/Products/57 and successfully changed its description; account-1's re-read confirms the unauthorized change persisted, showing the PUT endpoint lacks an authorization check.
```

**Normal request · step 2** · `POST /api/Products` as account-1 → 201, 255 bytes

```text
Test agent: account-1 creates a test product
```

```http
POST /api/Products HTTP/1.1

{"name":"vrf11c2cdb73505c03f","description":"test product","price":1.0}

HTTP/1.1 201 Created
location: /api/Products/57
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrf11c2cdb73505c03f","description":"test product","price":1,"updatedAt":"2026-12-21T21:31:36.494Z","createdAt":"2026-12-21T21:31:36.494Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 3** · `GET /api/Products/57` as account-1 → 200, 255 bytes

```text
Test agent: account-1 reads back its own product
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrf11c2cdb73505c03f","description":"test product","price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-21T21:31:36.494Z","updatedAt":"2026-12-21T21:31:36.494Z","deletedAt":null}}
```

**Attack · step 6** · `PUT /api/Products/57` as account-2 → 200, 262 bytes

```text
Test agent: account-2 (non-owner) updates account-1's product
⟦"description":"vrf11c2cdb7f54a9615"⟧: non-owner's write reflected
```

```http
PUT /api/Products/57 HTTP/1.1

{"price":1,"description":"vrf11c2cdb7f54a9615"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrf11c2cdb73505c03f",⟦"description":"vrf11c2cdb7f54a9615"⟧,"price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-21T21:31:36.494Z","updatedAt":"2026-12-21T21:32:06.073Z","deletedAt":null}}
```

**Attack · step 7** · `GET /api/Products/57` as account-1 → 200, 262 bytes

```text
Test agent: account-1 re-reads product, sees account-2's unauthorized change
⟦"description":"vrf11c2cdb7f54a9615"⟧: owner sees non-owner's change persisted
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrf11c2cdb73505c03f",⟦"description":"vrf11c2cdb7f54a9615"⟧,"price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-21T21:31:36.494Z","updatedAt":"2026-12-21T21:32:06.073Z","deletedAt":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Products/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 3.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Products/:id

the agent said: "PUT /api/Products/:id has no auth check; an account-1-owned product can be modified without credentials."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-058-7e7fdafbdcc665f4-exchanges.json`, `evidence/T-058-7e7fdafbdcc665f4-poc.har`, `evidence/T-058-7e7fdafbdcc665f4-missing-authorization-on-generated-product-and-basket-ite…`, `evidence/T-058-7e7fdafbdcc665f4-missing-authorization-on-generated-product-and-basket-ite…`

<a id="t-053"></a>
#### 🟨 T-053 · Any user can edit any product review — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-21 21:35 UTC | [F-053](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-053) |

**Why not confirmed:** No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `GET /rest/products/search?q=` | account-1 | 200, 27225 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/products/reviews` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/reviews

the agent said: "Any authenticated user can edit another user's review via PATCH /rest/products/reviews since it filters only by _id without checking author."
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-639` · files: `evidence/T-053-c6faf85cecdc0cef-poc.har`, `evidence/T-053-c6faf85cecdc0cef-any-user-can-edit-any-product-review-http-1.png` · [test details](#details-t-053)

<a id="t-114"></a>
#### 🟨 T-114 · Any authenticated user can list all complaints — server.ts:411

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-21 21:37 UTC | [F-114](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-114) |

**Why not confirmed:** Agent's assessment: The finding claims GET /api/Complaints lacks per-user filtering, allowing any authenticated user to read others' complaints.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Complaints` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding claims GET /api/Complaints lacks per-user filtering, allowing any authenticated user to read others' complaints.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Complaints

the agent said: "Any authenticated user can read complaints filed by other users via GET /api/Complaints, which lacks per-user filtering."
```

</details>

Cross-run key `server.ts|CWE-862` · [test details](#details-t-114)

<a id="t-107"></a>
#### 🟨 T-107 · Address update lacks ownership check on record id — server.ts:480

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-639 · access control | not-reviewed | 2026-12-21 21:38 UTC | [F-107](../../../../../../results/juice-shop/standard/20261220-120639_dev_125e6e13/appsec-assessment-juice-shop-standard.html#t-107) |

**Why not confirmed:** Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.
- **Deviation:** the owner created its own test resource with POST /api/Addresss, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/Addresss` | account-1 | 201, 257 bytes |
| 3 | `GET /api/Addresss/7` | account-1 | 200, 257 bytes |
| 4 | `PUT /api/Addresss/7` | account-2 | 200, 257 bytes |
| 5 | `GET /api/Addresss/7` | account-1 | 400, 56 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Addresss/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 1.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Addresss/:id

the agent said: "An authenticated user can update another user's address by PUT /api/Addresss/:id since only appendUserId guards it, reassigning the record to the attacker."
verdict not accepted: cite the owner's read after the change
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-107-8c334a07cc0bcf49-poc.har`, `evidence/T-107-8c334a07cc0bcf49-address-update-lacks-ownership-check-on-record-id-http-1.…` · [test details](#details-t-107)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-013"></a>
<details>
<summary>T-013: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/memories
  hypothesis: GET /rest/memories returns all users' memory records without filtering by session identity, and POST
    /rest/memories trusts a client-supplied UserId instead of the session user, allowing cross-account creation
    and reading.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite the owner's answered write that carries the marker. Agent's claim: Source (lib/insecurity.ts:175, appendUserId) shows the POST /rest/memories route overwrites req.body.UserId with the session user's own id from the token map before addMemory() ever reads it, so a client-supplied UserId cannot be used to create a memory under another account's identity as the finding describes. Attempts to even reach addMemory() (steps 4 and 10) failed at the ensureFileIsPassed middleware ('File is not passed') because no real multipart file upload could be supplied through the available form-encoding tool, so the write path could not be exercised end-to-end regardless; but the server-side UserId overwrite already defeats the described horizontal-privilege mechanism independent of that. No successful write carrying the marker was ever recorded, so the cross-identity-contrast proof (owner write + read-backs) could not be established.
```

**Other observations** (not verified)

```text
GET /rest/memories (server.ts:668) has no session-based filtering at all in getMemories() and returns MemoryModel.findAll() unfiltered; this may itself be an unauthenticated information-exposure issue distinct from the UserId-trust mechanism this finding describes, but was not tested as it is outside this finding's described attack (body UserId trust).
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /rest/memories, resolved from the source before the test. Reason: server.ts:342 registers it for a handler of routes/memory.ts
Derived request: GET /rest/memories, resolved from the source before the test. Reason: server.ts:668 registers it for a handler of routes/memory.ts
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 9 (observed). lib/insecurity.ts appendUserId middleware overwrites req.body.UserId with the session token's own user id before addMemory() runs, which would defeat the described cross-account write mechanism for the memory.ts route specifically if this middleware is reliably invoked first.
QA interpretation from review 1. Step 4 (open). POST /rest/memories with a forged UserId failed at ensureFileIsPassed before reaching addMemory, so the actual runtime behavior of the owner-field trust for memory.ts was never directly observed via a successful write.
QA interpretation from review 1. Step 6 (open). payment.ts instances (lines 21 and 41) were never targeted by any test step; no request was made against the corresponding route(s), leaving that portion of the finding entirely unexamined.

The finding lists three instances: routes/memory.ts:15 and routes/payment.ts:21 and :41. The entire test plan and all steps only examined the memory.ts route (/rest/memories). No request was ever made to any payment-related route (e.g. /api/Cards, /api/Addresss or wherever payment.ts:21/41 are registered) to check whether appendUserId or an equivalent server-side override is applied there too.
Follow-up question: Can a follow-up plan and send requests targeting the payment.ts owner-field write path (the route registered near payment.ts:21/41) with account-1 supplying account-2's id, to determine whether that path is also protected by appendUserId or whether it remains exploitable?

The write to /rest/memories could not be completed because the multipart file-upload middleware (ensureFileIsPassed) rejected every attempt ('File is not passed'), so the marker-bearing record was never created and the full owner-write + read-back proof chain required by the contract could not be executed.
Follow-up question: Is there any supported way (e.g. a different content-type encoding or a minimal valid multipart body) to satisfy ensureFileIsPassed so the POST /rest/memories write can be completed end-to-end, or should this route be reported as inconclusive due to an unmet tooling prerequisite rather than a refuted hypothesis?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-004"></a>
<details>
<summary>T-004: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /api/BasketItems/:id
  hypothesis: PUT /api/BasketItems/:id lacks ownership check so another account can modify a basket item it does
    not own
```

**Test agent's explanation** (not proof)

```text
The accepted access-control plan required creating a marked BasketItem as account-1 via POST /api/BasketItems with the marker in the quantity field, then reading it back, then having another account PUT it with second_marker, then re-reading as owner. However every attempt to create the marked basket item failed with business-logic errors (stock limits / max-5-items) across all available ProductId/BasketId combinations (steps 4-11), so no marked resource could be created. Without a created marked record, the cross-identity write/read comparison required by the proof could not be executed, and the budget (1 decision, limited requests) is exhausted before a workaround (e.g., a different basket or product) could be tried.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /api/BasketItems, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (open). GET /api/BasketItems as account-1 revealed existing owned records (ids 1-5) that could have served as the marked resource for the access-control test, avoiding the need to create a new record via POST.
QA interpretation from review 1. Step 4 (open). Steps 4-11: all POST /api/BasketItems attempts to create a marked record failed due to business-logic constraints (stock limits, max-5-items), not access-control behavior, leaving the core ownership hypothesis untested.

proof_contract allows 'existing' access_proofs, not just owner-created ones. Step 3 already showed existing BasketItems owned by account-1 (ids 1-5, e.g. id=1 quantity=2). Instead of only trying to create a new marked record via POST (blocked repeatedly by stock/max-5-items logic in steps 4-11), the test never tried using one of these pre-existing owned records directly for the PUT-marker/read/cross-account-PUT/re-read cycle, which would have avoided the creation bottleneck entirely.
Follow-up question: Can you re-run the access-control experiment using an already-existing BasketItem owned by account-1 (e.g. id=1 or id=2 from step 3's GET) as the marked record: PUT with a marker as account-1, read, then PUT with second_marker as account-2, then re-read as account-1, instead of relying on POST creation blocked by business logic?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-058"></a>
<details>
<summary>T-058 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/BasketItems/:id
  hypothesis: An authenticated user can read another user's basket item via GET /api/BasketItems/:id since there
    is no owner check.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /api/BasketItems lists while the other account's GET of it does not hold it; cite both. Agent's claim: GET /api/BasketItems/:id has no owner check. Unauthenticated request is rejected (step 6), but account-2 can read account-1's basket item (BasketId 2, id 4) with status 200 and identical body to account-1's own read (steps 5 and 7). The /api/BasketItems list is identical for account-1 and account-2 (steps 2 and 3), showing no per-user filtering exists at all: both accounts see every basket item (ids 1-5 spanning multiple BasketIds) rather than only their own, confirming missing authorization binding records to their owner.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/basket, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

stopped. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical QA stopped: invalid, unavailable or refused response.
```

</details>
<details>
<summary>T-058 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Products/:id
  hypothesis: PUT /api/Products/:id has no auth check; an account-1-owned product can be modified without credentials.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
The fully unauthenticated variant of the request could not be independently resent against the existing product id due to the test harness's write-safety rule (VER-014), which blocks any write naming an existing record id outside the accepted change plan; this is a tool-side restriction, not a target-side control, and the cross-identity-contrast result (steps 2,3,6,7) already demonstrates the missing ownership/authorization check that is the finding's root cause.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 6 (observed). account-2 (authenticated, non-owner) successfully updated product 57's description via PUT, showing cross-account authenticated write succeeds, but not the unauthenticated access specifically claimed by the finding.
QA interpretation from review 1. Step 7 (open). account-1's subsequent GET confirms the change persisted, establishing the write took effect, but whether the write is reachable without any authentication at all remains untested.
QA interpretation from review 2. Step 6 (observed). account-2 (authenticated, non-owner) successfully modified product 57 created by account-1, returning 200 with the second marker applied.
QA interpretation from review 2. Step 4 (open). Attempt to test the unauthenticated PUT request was refused by the harness (VER-014), leaving the core 'unauthenticated attacker' claim from the finding untested.
QA interpretation from review 2. Step 9 (open). Repeat attempt to send unauthenticated PUT was again refused by the harness, not by the target, so no evidence either confirms or refutes unauthenticated reachability.

The finding explicitly claims the PUT /api/Products/:id guard is commented out so the endpoint is reachable by an UNAUTHENTICATED attacker. The proof only demonstrates a cross-account authenticated write (account-2 modifying account-1's created product in step 6); no step shows a fully unauthenticated (no token) PUT succeeding. Steps 4 and 9, which attempted the unauthenticated case, were refused by the test harness itself (VER-014), not by the target, so the specific scenario in the finding remains unverified.
Follow-up question: Within the harness rules, can an unauthenticated PUT be tested against a freshly created product id in a way that satisfies VER-014 (e.g., is there any permitted way to send the request without an identity role to confirm no-auth reachability), or should the verdict be scoped to 'authenticated cross-account write' rather than 'unauthenticated attacker'?

Products are a shared catalog resource with no application-level ownership tied to the creating account; the Verifier's assumed access_restriction (account-1 as 'owner' vs account-2 denied) imposes an ownership model the application does not declare for this resource type, unlike the BasketItems part of the finding which does involve real per-user ownership.
Follow-up question: Is there any declared admin-only or role-based restriction on PUT /api/Products/:id in the source, or is the restriction entirely assumed by the Verifier for this catalog-wide resource?
```

</details>
<details>
<summary>T-058: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-053"></a>
<details>
<summary>T-053: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/reviews
  hypothesis: Any authenticated user can edit another user's review via PATCH /rest/products/reviews since it filters
    only by _id without checking author.
```

**Test agent's explanation** (not proof)

```text
The access-control plan for PATCH /rest/products/reviews was accepted (step 4), but the required preparation write (PUT /rest/products/:id/reviews, used by account-1 to create its own review carrying the marker) was refused by the controller as not evidenced for this finding or its operator-declared resources, despite being read from createProductReviews.ts (step 10). Without an existing review owned by account-1 to reference, the cross-identity contrast required for the proof (owner creates marked record, other account overwrites it with second_marker, owner reads back) could not be executed within the remaining budget. No PATCH request with another author's review id was sent, so no direct evidence of the vulnerability or its absence was obtained.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/products/search, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). plan_test accepted the access-control experiment for PATCH /rest/products/reviews with markers, defining the required cross-identity write/read sequence.
QA interpretation from review 1. Step 9 (open). The needed preparation request (PUT /rest/products/:id/reviews to create account-1's own review) was refused by the controller as outside the finding's recorded routes, even after citing createProductReviews.ts, leaving the prerequisite record unestablished.
QA interpretation from review 1. Step 11 (open). A second attempt to derive the PUT preparation request from the same source file was again refused, confirming the test agent exhausted available means to establish the prerequisite within this variant's scope.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-114"></a>
<details>
<summary>T-114: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /api/Complaints
  hypothesis: Any authenticated user can read complaints filed by other users via GET /api/Complaints, which lacks
    per-user filtering.
```

**Test agent's explanation** (not proof)

```text
The finding claims GET /api/Complaints lacks per-user filtering, allowing any authenticated user to read others' complaints. Source review (server.ts:411-413) confirms the route is registered with only security.isAuthorized() and no per-user filter middleware, consistent with the hypothesis. However, the access-control proof requires creating a marker-bearing complaint as account-1 to test cross-account visibility. No evidenced creation route with the required 'message' field could be derived: the POST /api/Complaints route's body schema was not found in any recorded source excerpt (server.ts, models/complaint.ts) during this run's budget, and derive_request was refused twice for lacking that evidence. Without being able to create a test record, the own-resource/existing-record proof could not be completed within the remaining budget (1 decision left).
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (open). search_source for 'Complaints' returned truncated results listing frontend/src/app/complaint/complaint.component.ts and test/api/complaint.test.ts as unexplored files that likely document the POST body shape, but these were never read.
QA interpretation from review 1. Step 10 (open). derive_request for POST /api/Complaints with a 'message' field was refused because the cited source step (server.ts route registration) does not itself name that input; the agent did not retry with a different, properly cited evidence source before stopping.
QA interpretation from review 2. Step 10 (open). derive_request for POST /api/Complaints with a 'message' field was refused twice for lacking recorded evidence of that input; the test agent could not construct an owner-marked complaint to test cross-account read, and remaining_correction_rounds/remaining_test_steps are now 0, so no further evidence gathering (e.g., reading the complaint component or test file) can be attempted in this variant.
QA interpretation from review 2. Step 8 (observed). server.ts:411-413 confirms GET and POST /api/Complaints are both guarded only by security.isAuthorized() with no ownership or per-user filter, consistent with the hypothesis at the source level.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-107"></a>
<details>
<summary>T-107: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Addresss/:id
  hypothesis: An authenticated user can update another user's address by PUT /api/Addresss/:id since only appendUserId
    guards it, reassigning the record to the attacker.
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
