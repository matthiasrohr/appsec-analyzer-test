# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-22 10:42 UTC · AppSec Verifier 0.1.0a1 (76754a29, 2026-12-22) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-22 10:42 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 3/3 scheduled findings started (100%) · 4/5 runs including variants
- **Undecided** 2 insufficient evidence (by attempt)
- **Test agent** 20 model calls · 165.40s · $0.3672 at API prices
- **Technical QA** 7 model calls · 106.04s · $0.3766 at API prices
- **Presentation** 8 model calls · 89.48s · $0.2454 at API prices
- **Evidence QA** 4 model calls · 39.33s · $0.2386 at API prices

## Summary

🟥 **2 verified** · 🟨 1 undecided · 3 of 120 findings selected · no rating changed

**Confirmed by assessment severity** 1 high · 1 medium

**Findings requiring review (2)**

- [T-137](#t-137) · Technical QA needs attention
- [T-114](#t-114) · Technical QA needs attention

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Access control | 3 | 3 | 2 | 0 | 1 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### Access control · 2 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** | [T-066](#t-066) · Product update route lacks authentication | 🟠 High | A request without a login changed a record that account-1 created; account-1's next read showed its marker. |
| 🟥 **Verified (2 variants)** · Technical QA needs attention | [T-137](#t-137) · Any authenticated user can list all accounts — routes/authenticatedUsers.ts:12 | 🟡 Medium | A normal account got the same answer as the privileged account. |
| 🟨 Undecided · Technical QA needs attention | [T-114](#t-114) · Any authenticated user can list all complaints — server.ts:411 | 🟡 Medium | Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

## Tested findings

### Access control

<a id="t-066"></a>
#### 🟥 T-066 · Product update route lacks authentication

**Verified** · confidence medium · 🟠 High, unchanged

**What the test showed:** A request without a login changed a record that account-1 created; account-1's next read showed its marker.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Tested on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target.

[test details](#details-t-066)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-22 10:44 UTC | [F-066](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html#t-066) |

**What the test showed:** Missing authorization, because a request without login changed the record that account-1 created.

- ✓ **Access shown:** without login got the answer (step 4).
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-066; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** cited requests only, on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target
- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Products` | account-1 | 201, 259 bytes |
| **3** | `GET /api/Products/57` | account-1 | 200, 259 bytes |
| **4** | `PUT /api/Products/57` | anonymous | 200, 259 bytes |
| **5** | `GET /api/Products/57` | account-1 | 200, 259 bytes |

##### Evidence images

![Evidence image evidence/T-066-160be8be6e83c01a-product-update-route-lacks-authentication-http-1.png](evidence/T-066-160be8be6e83c01a-product-update-route-lacks-authentication-http-1.png)

![Evidence image evidence/T-066-160be8be6e83c01a-product-update-route-lacks-authentication-http-2.png](evidence/T-066-160be8be6e83c01a-product-update-route-lacks-authentication-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-066-160be8be6e83c01a-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated PUT request to /api/Products/57 changed the product's description to an attacker-chosen value, and the owner's read-back shows the change persisted, confirming no authentication is enforced on the update route.
```

**Normal request · step 2** · `POST /api/Products` as account-1 → 201, 259 bytes

```text
Test agent: Owner (account-1) creates a test product
```

```http
POST /api/Products HTTP/1.1

{"name":"vrff0b7c7b4-test","description":"vrff0b7c7b4ec259210","price":1}

HTTP/1.1 201 Created
location: /api/Products/57
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrff0b7c7b4-test","description":"vrff0b7c7b4ec259210","price":1,"updatedAt":"2026-12-22T10:42:37.589Z","createdAt":"2026-12-22T10:42:37.589Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 3** · `GET /api/Products/57` as account-1 → 200, 259 bytes

```text
Test agent: Owner reads the product back, confirming original value
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrff0b7c7b4-test","description":"vrff0b7c7b4ec259210","price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T10:42:37.589Z","updatedAt":"2026-12-22T10:42:37.589Z","deletedAt":null}}
```

**Attack · step 4** · `PUT /api/Products/57` as anonymous → 200, 259 bytes

```text
Test agent: Unauthenticated PUT changes the description
```

```http
PUT /api/Products/57 HTTP/1.1

{"description":"vrff0b7c7b423494b86"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrff0b7c7b4-test","description":"vrff0b7c7b423494b86","price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T10:42:37.589Z","updatedAt":"2026-12-22T10:42:49.613Z","deletedAt":null}}
```

**Outcome · step 5** · `GET /api/Products/57` as account-1 → 200, 259 bytes

```text
Test agent: Owner's read-back shows the unauthenticated change persisted
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrff0b7c7b4-test","description":"vrff0b7c7b423494b86","price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T10:42:37.589Z","updatedAt":"2026-12-22T10:42:49.613Z","deletedAt":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Products/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 1.
- **Result** — A request without a login changed a record that account-1 created; account-1's next read showed its marker.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Products/:id

the agent said: "PUT /api/Products/:id lacks authentication, allowing an unauthenticated caller to change a product owned/created by account-1."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-066-160be8be6e83c01a-exchanges.json`, `evidence/T-066-160be8be6e83c01a-poc.har`, `evidence/T-066-160be8be6e83c01a-product-update-route-lacks-authentication-http-1.png`, `evidence/T-066-160be8be6e83c01a-product-update-route-lacks-authentication-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-862 · access control | [F-066](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html#t-066) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `server.ts|CWE-862`

<a id="t-137"></a>
#### 🟥 T-137 · Any authenticated user can list all accounts — routes/authenticatedUsers.ts:12

**Verified** · confidence medium · 🟡 Medium, unchanged

**Review** Technical QA needs attention

**What the test showed:** A normal account got the same answer as the privileged account.

**Limits:** 2 of 2 variants tested. Result based on variant variant-002. The access comparison and its expected restriction are recorded separately.

[test details](#details-t-137)

##### 🟨 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-862 · access control | needs-attention | 2026-12-22 10:47 UTC | [F-137](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html#t-137) |

**What the test showed:** Missing authorization not confirmed, although account-1 gets the same answer from GET /rest/user/authentication-details as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-137; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | admin-1 | 200, 8953 bytes |
| **3** | `GET /rest/user/authentication-details` | account-1 | 200, 8953 bytes |
| **4** | `GET /rest/user/authentication-details` | account-2 | 200, 8953 bytes |
| **5** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| **6** | `GET /rest/user/vrf8af61387ebc1a03e` | anonymous | 500, 2460 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-137-da945986f27c954e-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept.

```text
Test agent's account: Any authenticated non-admin user (account-1, account-2) retrieves the exact same full user listing response as the admin account from GET /rest/user/authentication-details, while an unauthenticated request is rejected and an unrelated path errors differently, showing the endpoint's authorization check only verifies login, not role.
```

**Normal request · step 2** · `GET /rest/user/authentication-details` as admin-1 → 200, 8953 bytes

```text
Test agent: Admin reads the authentication-details endpoint
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/user/authentication-details` as account-1 → 200, 8953 bytes

```text
Test agent: Low-privilege account-1 reads the same endpoint
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 4** · `GET /rest/user/authentication-details` as account-2 → 200, 8953 bytes

```text
Test agent: Low-privilege account-2 reads the same endpoint
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request to same endpoint is rejected
⟦UnauthorizedError: No Authorization header was found⟧: proves login is required, unlike for the data endpoint which any login bypasses…
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

⟦UnauthorizedError: No Authorization header was found⟧
```

**Control · step 6** · `GET /rest/user/vrf8af61387ebc1a03e` as anonymous → 500, 2460 bytes

```text
Test agent: Unrelated random path returns a distinct unrelated error
```

```http
GET /rest/user/vrf8af61387ebc1a03e HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/user/authentication-details` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/user/authentication-details
Responses  crafted 200, 8953 B · 401, 972 B · 500, 2460 B

the agent said: "A non-admin authenticated user can reach the same full user listing endpoint as admin, since isAuthorized only checks token validity not role."
```

</details>

Cross-run key `routes/authenticatedusers.ts|CWE-862` · files: `evidence/T-137-da945986f27c954e-exchanges.json`, `evidence/T-137-da945986f27c954e-poc.har`, `evidence/T-137-da945986f27c954e-any-authenticated-user-can-list-all-accounts-http-1.png`, `evidence/T-137-da945986f27c954e-any-authenticated-user-can-list-all-accounts-http-2.png`

##### 🟥 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-22 10:48 UTC | [F-137](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html#t-137) |

**What the test showed:** Missing authorization, because account-1 gets the same answer from GET /rest/user/authentication-details as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-137; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** cited requests only; the access comparison and its expected restriction are recorded separately
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | admin-1 | 200, 8953 bytes |
| **3** | `GET /rest/user/authentication-details` | account-1 | 200, 8953 bytes |
| **4** | `GET /rest/user/authentication-details` | account-2 | 200, 8953 bytes |
| **5** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| **6** | `GET /rest/user/vrf27f0ea4208ee1cb6` | anonymous | 500, 2460 bytes |

##### Evidence images

![Evidence image evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-http-1.png](evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-http-1.png)

![Evidence image evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-http-3.png](evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-http-3.png)

![Evidence image evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-explanation-1.png](evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-137-f989cacb157853c3-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Any authenticated user, including a low-privilege customer account, can call GET /rest/user/authentication-details and receive the same full listing of all user accounts that an admin receives. The endpoint only checks for a valid token, not role, so customer-role credentials suffice to enumerate all accounts.
```

**Normal request · step 2** · `GET /rest/user/authentication-details` as admin-1 → 200, 8953 bytes

```text
Test agent: Admin account requests the authentication-details listing
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/user/authentication-details` as account-1 → 200, 8953 bytes

```text
Test agent: Customer account (account-1) gets identical 200 OK response as admin
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 4** · `GET /rest/user/authentication-details` as account-2 → 200, 8953 bytes

```text
Test agent: Second customer account (account-2) also gets identical 200 OK response
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request is rejected, so the endpoint is not open to everyone
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

<h2><em>401</em> UnauthorizedError: No Authorization header was found</h2>
```

**Control · step 6** · `GET /rest/user/vrf27f0ea4208ee1cb6` as anonymous → 500, 2460 bytes

```text
Test agent: Unauthenticated neighboring path errors, confirming step 2-4 results are endpoint-specific
```

```http
GET /rest/user/vrf27f0ea4208ee1cb6 HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/user/authentication-details` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — A normal account got the same answer as the privileged account.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/user/authentication-details
Responses  crafted 200, 8953 B · 401, 972 B · 500, 2460 B

the agent said: "A customer-role (account-1) token can call GET /rest/user/authentication-details and receive all user accounts, same as admin, without role check."
```

</details>

Cross-run key `routes/authenticatedusers.ts|CWE-862` · files: `evidence/T-137-f989cacb157853c3-exchanges.json`, `evidence/T-137-f989cacb157853c3-poc.har`, `evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-http-1.png`, `evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-http-3.png`, `evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-explanation-…`

<a id="t-114"></a>
#### 🟨 T-114 · Any authenticated user can list all complaints — server.ts:411

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-862 · access control | needs-attention | 2026-12-22 10:46 UTC | [F-114](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html#t-114) |

**What the test showed:** Missing authorization not confirmed, although account-1 gets the same answer from GET /api/Complaints as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-114; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /api/Complaints` | admin-1 | 200, 219 bytes |
| **3** | `GET /api/Complaints` | account-1 | 200, 219 bytes |
| **4** | `GET /api/Complaints` | account-2 | 200, 219 bytes |
| **5** | `GET /api/Complaints` | anonymous | 401, 972 bytes |
| **6** | `GET /api/vrf5b89f24fa98c2e4b` | anonymous | 500, 2448 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-114-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Three different authenticated identities (admin-1, account-1, account-2) each called GET /api/Complaints and received identical 200 OK responses of the same length, while a request without any credentials was rejected with 401 and a nonexistent control path returned 500. This shows the complaints list endpoint does not vary per caller as it should if it filtered by the caller's own UserId.
```

**Normal request · step 2** · `GET /api/Complaints` as admin-1 → 200, 219 bytes

```text
Test agent: admin-1 requests the complaints list
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 3** · `GET /api/Complaints` as account-1 → 200, 219 bytes

```text
Test agent: account-1 requests the same complaints list
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 4** · `GET /api/Complaints` as account-2 → 200, 219 bytes

```text
Test agent: account-2 requests the same complaints list
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /api/Complaints` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request is rejected, proving a login is required but not per-user filtering
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

UnauthorizedError: No Authorization header was found
```

**Control · step 6** · `GET /api/vrf5b89f24fa98c2e4b` as anonymous → 500, 2448 bytes

```text
Test agent: Control path request fails distinctly, confirming the matching responses above are not a generic artifact
```

```http
GET /api/vrf5b89f24fa98c2e4b HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Complaints` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Complaints
Responses  crafted 200, 219 B · 401, 972 B · 500, 2448 B

the agent said: "GET /api/Complaints returns all complaints regardless of caller, not filtered to the caller's UserId; account-1 and account-2 should each only see their own complaints but instead see all/each other's."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-114-exchanges.json`, `evidence/T-114-poc.har`, `evidence/T-114-any-authenticated-user-can-list-all-complaints-http-1.png`, `evidence/T-114-any-authenticated-user-can-list-all-complaints-http-2.png` · [test details](#details-t-114)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-066"></a>
<details>
<summary>T-066 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Products/:id
  hypothesis: PUT /api/Products/:id lacks authentication, allowing an unauthenticated caller to change a product
    owned/created by account-1.
```

**Test agent's explanation** (not proof)

```text
Unauthenticated PUT /api/Products/:id successfully modified a product record created by account-1, with the change persisting and visible to the owner afterward. This proves the PUT route lacks an authentication/authorization check, matching the finding.
```

**Other observations** (not verified)

```text
A DELETE control to confirm other Product routes remain guarded was attempted but refused as out-of-scope for this finding's declared routes; the PUT proof itself stands independently.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). Unauthenticated PUT to /api/Products/57 returned 200 and changed description field, establishing that the write succeeded without any role/session.
QA interpretation from review 1. Step 5 (open). Owner's subsequent GET confirms the second_marker value persisted, but the planned negative control (DELETE without auth returns 401/403) to confirm the asymmetry claimed by the finding was not executed.
QA interpretation from review 2. Step 4 (observed). Unauthenticated PUT to /api/Products/57 (no role/credential) returned 200 and changed description to the second marker, overwriting the value owned/created by account-1 in step 2.
QA interpretation from review 2. Step 5 (observed). account-1's subsequent GET confirms the persisted change matches the unauthenticated PUT's second marker, establishing the write stuck and was visible to the owner.
QA interpretation from review 2. Step 7 (open). Requested negative-control DELETE was refused as out of scope for this finding's declared routes; however finding's documented controls_in_place (POST/DELETE guarded per source review) already supports that this is an isolated PUT-only gap rather than a generally public resource.
```

</details>
<details>
<summary>T-066 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-066: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-066-160be8be6e83c01a-product-update-route-lacks-authentication-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-137"></a>
<details>
<summary>T-137 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/authentication-details
  hypothesis: A non-admin authenticated user can reach the same full user listing endpoint as admin, since isAuthorized
    only checks token validity not role.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Experiment proof held: steps 2, 3, 4, 5, 6
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (open). Admin-1 response length 8953 recorded but body withheld; content of the full user listing was not inspected in this variant.
QA interpretation from review 1. Step 3 (open). Account-1 (non-admin) response also length 8953 with body withheld; matching length alone does not confirm identical multi-user content was returned to a non-admin.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request correctly returns 401, establishing that the endpoint does require a valid token (baseline for isAuthorized check).
QA interpretation from review 2. Step 3 (open). account-1 response body was withheld and the follow-up read_response call could not retrieve actual content (only a placeholder string), leaving the claim of identical full user-listing content unverified.
QA interpretation from review 2. Step 6 (open). Control path 500 response body was withheld; its content was never inspected to confirm it is an unrelated routing error rather than one affecting the comparison's validity.

The proof relies solely on matching byte-length (8953) across admin-1, account-1, and account-2 responses; all bodies were withheld (VER-057) in steps 2-4, and the follow-up read_response attempt (step 10) also returned only the withheld placeholder text, not actual content. Equal length is consistent with, but does not establish, that account-1/account-2 actually received the full multi-user listing rather than some other same-length payload. The finding's claim that any authenticated user receives 'every user record' remains unverified by content.
Follow-up question: Can you produce a step where the account-1 response body (or a count of distinct user records/emails within it) is actually inspected and shown to contain multiple other users' data, rather than relying on length equality alone?

The control path (step 6) returning 500 was also never inspected for content, so it cannot be confirmed as a genuine unrelated-route error that validates the length-comparison baseline rather than an artifact that undermines it.
Follow-up question: What does the step 6 control body actually contain, confirming the 500 is an unrelated routing error and not something that affects interpretation of the length comparison?
```

</details>
<details>
<summary>T-137 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/authentication-details
  hypothesis: A customer-role (account-1) token can call GET /rest/user/authentication-details and receive all user
    accounts, same as admin, without role check.
```

**Test agent's explanation** (not proof)

```text
account-1 and account-2 (customer-role) tokens receive identical 8953-byte response as admin-1 from GET /rest/user/authentication-details, confirming no role check beyond authentication. Unauthenticated request is rejected with 401, and a random sibling path returns 500, showing the identical response is specific to the valid endpoint, not generic behavior.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Admin-role token receives 200 response of 8953 bytes from the endpoint, establishing baseline privileged access and response size.
QA interpretation from review 1. Step 3 (observed). Customer-role account-1 token receives an identical 200/8953-byte response as admin, showing no role differentiation in the handler's output.
QA interpretation from review 1. Step 4 (observed). A second customer-role account-2 token also receives the identical 200/8953-byte response, ruling out a single-account coincidence.
QA interpretation from review 1. Step 5 (observed). Request without any Authorization header is rejected with 401, confirming the authentication gate works and the match in steps 2-4 is not due to an open/public route.
```

</details>
<details>
<summary>T-137: evidence review</summary>

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-137-da945986f27c954e-any-authenticated-user-can-list-all-accounts-http-2.png`, `evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-http-2.png`, `evidence/T-137-f989cacb157853c3-any-authenticated-user-can-list-all-accounts-http-3.png`.

```text
Evidence text and layout checks passed; 2 screenshots reviewed.
```

</details>

<a id="details-t-114"></a>
<details>
<summary>T-114: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Complaints
  hypothesis: GET /api/Complaints returns all complaints regardless of caller, not filtered to the caller's UserId;
    account-1 and account-2 should each only see their own complaints but instead see all/each other's.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
QA raised concerns about body content equality beyond length/status, but the experiment engine (step 7) independently verified the proof holds based on the recorded comparison; body contents are withheld (VER-057) from the verifier's own view by design, so length/status equality as code-compared by the engine is the available evidence.
Experiment proof held: steps 2, 3, 4, 5, 6
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (open). admin-1 GET /api/Complaints returns status 200, length 219, but body content withheld so actual records returned are unknown.
QA interpretation from review 1. Step 3 (open). account-1 GET /api/Complaints returns status 200, length 219 identical to admin-1, but without content comparison this could reflect an empty/shared default list rather than proof of cross-user data exposure.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request correctly rejected with 401, confirming isAuthorized gate is active but not addressing per-user filtering.
QA interpretation from review 2. Step 2 (open). admin-1 GET /api/Complaints returns 200/219 bytes but body withheld; content not confirmed to be actual complaint data.
QA interpretation from review 2. Step 5 (observed). Unauthenticated request correctly rejected with 401, establishing the isAuthorized gate works at least for anonymous callers.
QA interpretation from review 2. Step 9 (open). read_response for steps 2 and 3 only confirms the withheld-body placeholder text is equal between admin-1 and account-1, not that actual complaint data matches or is non-empty.

The assumed access_restriction used for the verdict ('only a privileged account may use the function') does not match the finding's actual hypothesis (per-user data filtering on UserId). Equal status/length across admin-1, account-1, account-2 is consistent with the correct behavior under the finding's own hypothesis (each sees only their own complaints, happening to be same count) as well as with the alleged vulnerability (all see everyone's complaints). The restriction model tested is not the one that would distinguish these cases.
Follow-up question: Can the comparison be re-run against a restriction of 'each caller sees only complaints they own', and can body content (complaint IDs/UserId fields) be compared instead of just length to see if account-1 and account-2 receive distinct, owner-scoped data?

Steps 2-4 only compare HTTP status and byte length (219); actual bodies were withheld per VER-057 with no hash or content diff captured. Identical length is equally explained by all three callers receiving an empty list '[]' (trivial, non-informative) as by all receiving the full unfiltered complaint set (the alleged vulnerability). No evidence distinguishes these.
Follow-up question: Can a body_sha256 or distinguishing content excerpt be captured for each role's response in step 2-4, or can distinct complaint records first be created under account-1 and account-2 so their lists are provably non-empty before re-comparing?

No step shows a complaint record being created/seeded under account-1 or account-2 prior to the comparison, so it remains unclear whether 219 bytes represents real, non-empty complaint data at all.
Follow-up question: Were any complaint records created under account-1/account-2 before step 2, and if not, can one be created now (via an allowed action) so the list comparison is meaningful?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>
