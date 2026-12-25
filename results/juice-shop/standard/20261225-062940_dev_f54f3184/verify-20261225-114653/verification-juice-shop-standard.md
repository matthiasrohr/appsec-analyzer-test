# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261225-062940_dev_f54f3184/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261225-062940_dev_f54f3184/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-25 11:47 UTC · AppSec Verifier 0.1.0a1 (ac85e0f9, 2026-12-25) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-25 11:47 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 8/8 scheduled findings started (100%)
- **Undecided** 1 no progress · 1 other (by attempt)
- **Confirmed in code, no runtime result** 1 insufficient evidence (by attempt)
- **Weakness only in code, no runtime result** 3 insufficient evidence · 1 other (by attempt)
- **Test agent** 56 model calls · 432.35s · $0.8044 at API prices
- **Technical QA** 8 model calls · 84.66s · $0.3009 at API prices
- **Presentation** 5 model calls · 41.26s · $0.0625 at API prices
- **Evidence QA** 1 model call · 5.51s · $0.0214 at API prices

## Summary

🟥 **1 verified** · 🟦 1 confirmed in code · ⚪ 4 weakness only · 🟨 2 undecided · 8 of 117 findings selected

**Confirmed by assessment severity** 1 high

**Findings requiring review (2)**

- [T-059](#t-059) · Technical QA needs attention
- [T-079](#t-079) · Technical QA needs attention

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Weakness only | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Access control | 3 | 3 | 0 | 1 | 1 | 0 | 1 | 0 | 0 |
| Cross-Site Scripting (XSS) | 4 | 4 | 1 | 0 | 2 | 0 | 1 | 0 | 0 |
| NoSQL injection | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for. Weakness only covers findings the static analysis showed as a weakness without a self-standing exploit, where the runtime test gave no result.

### Access control · 0 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code · Technical QA needs attention | [T-059](#t-059) · Encryption keys and logs served without authentication — server.ts:301 | 🟠 High | Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| ⚪ Weakness only | [T-100](#t-100) · Whoami returns arbitrary requested user fields — routes/currentUser.ts:31 | 🟡 Medium | Runtime test: no result. No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never i |
| 🟨 Undecided | [T-068](#t-068) · Sensitive REST route registered without authentication — server.ts:705 | 🟠 High | Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further. |

### Cross-Site Scripting (XSS) · 1 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-027](#t-027) · User email rendered as trusted HTML in admin — administration.component.ts:74 | **🟠 High → 🔴 Critical** | The injected script ran in the browser. |
| ⚪ Weakness only | [T-078](#t-078) · Model setters skip sanitization when flags enabled — models/product.ts:54 | 🟡 Medium | Runtime test: no result. No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt. |
| ⚪ Weakness only · Technical QA needs attention | [T-079](#t-079) · DOM XSS — data-export.component.ts:72 | 🟡 Medium | Runtime test: no result. Agent's assessment: Source confirms the sink: data-export.component.ts:72 passes data.userData unescaped to document.write. |
| 🟨 Undecided | [T-131](#t-131) · Challenge descriptions trusted as HTML on score — score-board.component.ts:103 | 🟢 Low | Agent's assessment: The sink (bypassSecurityTrustHtml on challenge.description, score-board.component.ts:103) is confirmed in source, but no evidenced route allows writing/altering a challenge description to deliver a pa |

### NoSQL injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| ⚪ Weakness only | [T-087](#t-087) · NoSQL operator injection in review likes — routes/likeProductReviews.ts:25 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: proof must be collected after the declared plan (VER-011): step 14 precedes the plan in step 16 and must be repeated. |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · ⚪ weakness only in the static analysis of AppSec Analyzer, without a result of the runtime test; its exploitability stays open · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-027](#t-027) confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

## Tested findings

### Access control

<a id="t-059"></a>
#### 🟦 T-059 · Encryption keys and logs served without authentication — server.ts:301

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2026-12-25 11:48 UTC | [F-059](../../../../../../results/juice-shop/standard/20261225-062940_dev_f54f3184/appsec-assessment-juice-shop-standard.html#t-059) |

Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**What the test showed:** Missing authorization not confirmed, although without a login, GET /encryptionkeys/premium.key returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 4, identical as compared in code (step 6).
- ✓ **Control:** random path next to it, without login: 404 (step 7), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-059; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /encryptionkeys/premium.key` | admin-1 | 200, 50 bytes |
| **4** | `GET /encryptionkeys/premium.key` | account-1 | 200, 50 bytes |
| **5** | `GET /encryptionkeys/premium.key` | account-2 | 200, 50 bytes |
| **6** | `GET /encryptionkeys/premium.key` | anonymous | 200, 50 bytes |
| **7** | `GET /encryptionkeys/vrfc59a1d3ca69c9db2` | anonymous | 404, 1074 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-059-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An attacker without any login can fetch encryption key files directly; the response status and length are identical to that returned to signed-in normal and admin accounts, proving no auth check gates this route.
```

**Control · step 3** · `GET /encryptionkeys/premium.key` as admin-1 → 200, 50 bytes

```text
Test agent: Admin account requests key file, response withheld but recorded status 200
```

```http
GET /encryptionkeys/premium.key HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 4** · `GET /encryptionkeys/premium.key` as account-1 → 200, 50 bytes

```text
Test agent: Normal account-1 requests same key file, recorded status 200
```

```http
GET /encryptionkeys/premium.key HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 5** · `GET /encryptionkeys/premium.key` as account-2 → 200, 50 bytes

```text
Test agent: Normal account-2 requests same key file, recorded status 200
```

```http
GET /encryptionkeys/premium.key HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 6** · `GET /encryptionkeys/premium.key` as anonymous → 200, 50 bytes

```text
Test agent: Unauthenticated request to key file, recorded status 200, same as all authenticated roles
```

```http
GET /encryptionkeys/premium.key HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**Control · step 7** · `GET /encryptionkeys/vrfc59a1d3ca69c9db2` as anonymous → 404, 1074 bytes

```text
Test agent: Unauthenticated request to unrelated random path, recorded status 404, showing the 200 above is not a generic catch-all
```

```http
GET /encryptionkeys/vrfc59a1d3ca69c9db2 HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/encryptionkeys/premium.key` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /encryptionkeys/premium.key
Responses  crafted 200, 50 B · 404, 1074 B

the agent said: "Encryption key files are served without requiring any authenticated session, unlike a properly protected route."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-059-exchanges.json`, `evidence/T-059-poc.har`, `evidence/T-059-encryption-keys-and-logs-served-without-authentication-http-1.png`, `evidence/T-059-encryption-keys-and-logs-served-without-authentication-http-2.png` · [test details](#details-t-059)

<a id="t-100"></a>
#### ⚪ T-100 · Whoami returns arbitrary requested user fields — routes/currentUser.ts:31

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2026-12-25 11:49 UTC | [F-100](../../../../../../results/juice-shop/standard/20261225-062940_dev_f54f3184/appsec-assessment-juice-shop-standard.html#t-100) |

Runtime test: no result. No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /rest/user/whoami?fields=password` | account-1 | 200, 56 bytes |
| **4** | `GET /rest/user/whoami?fields=password` | anonymous | 200, 11 bytes |
| **5** | `GET /rest/user/vrf12fc4e995998f7c0?fields=password` | anonymous | 500, 2492 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-100-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 3** (signed-in account) · `GET /rest/user/whoami?fields=password` as account-1 → 200, 56 bytes

```http
GET /rest/user/whoami?fields=password HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[body not kept: compared in code only (VER-057), 56 bytes]
```

**Attack · step 4** (without login) · `GET /rest/user/whoami?fields=password` as anonymous → 200, 11 bytes

```text
Compared with the normal request in step 3: same status 200, a different answer, compared in code over the whole body, which is not kept.
```

```http
GET /rest/user/whoami?fields=password HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"user":{}}
```

**Control · step 5** (random path next to it, without login) · `GET /rest/user/vrf12fc4e995998f7c0?fields=password` as anonymous → 500, 2492 bytes

```http
GET /rest/user/vrf12fc4e995998f7c0?fields=password HTTP/1.1

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[body not kept: compared in code only (VER-057), 2492 bytes]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/user/whoami` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a ….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/user/whoami
Responses  crafted 200, 56 B · 200, 11 B · 500, 2492 B

the agent said: "whoami endpoint allows selecting arbitrary fields like password; this requires a signed-in account, so the response should not be available without credentials"

experiment check: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it
```

</details>

Cross-run key `routes/currentuser.ts|CWE-200` · files: `evidence/T-100-poc.har`, `evidence/T-100-whoami-returns-arbitrary-requested-user-fields-http-1.png` · [test details](#details-t-100)

<a id="t-068"></a>
#### 🟨 T-068 · Sensitive REST route registered without authentication — server.ts:705

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟠 High, unchanged | CWE-862 · access control | not-reviewed | 2026-12-25 11:49 UTC | [F-068](../../../../../../results/juice-shop/standard/20261225-062940_dev_f54f3184/appsec-assessment-juice-shop-standard.html#t-068) |

**Why not confirmed:** Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send.

Cross-run key `server.ts|CWE-862` · [test details](#details-t-068)

### Cross-Site Scripting (XSS)

<a id="t-027"></a>
#### 🟥 T-027 · User email rendered as trusted HTML in admin — administration.component.ts:74

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | **🟠 High → 🔴 Critical** | CWE-79 · XSS | not-reviewed | 2026-12-25 11:51 UTC | [F-027](../../../../../../results/juice-shop/standard/20261225-062940_dev_f54f3184/appsec-assessment-juice-shop-standard.html#t-027) |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/Users` | anonymous | 201, 374 bytes |
| **3** | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker executed, 33 requests |

##### Exploit in the application

![Application screenshot evidence/T-027-user-email-rendered-as-trusted-html-in-admin.png](evidence/T-027-user-email-rendered-as-trusted-html-in-admin.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 3. View as admin-1. Dialog drawn from the recorded execution event.
```

```text
Test agent's explanation: Screenshot shows the administration page triggering an alert dialog containing the marker, proving stored XSS executed in admin session.
```


##### Evidence images

![Evidence image evidence/T-027-user-email-rendered-as-trusted-html-in-admin-http-1.png](evidence/T-027-user-email-rendered-as-trusted-html-in-admin-http-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-027-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, which is not an exact quote from its recorded answer; mark 1, which is not in the URL-decoded request of step 2; mark 2, which is not in the answer shown of step 3.

```text
Test agent's account: An attacker registered an account whose email field contained an HTML/script payload with marker vrf26085574014ae832. When an administrator opened the administration page, the stored email was rendered as trusted HTML and the injected script executed, popping an alert with the marker value, proving stored XSS in the admin user list.
```

**Attack · step 2** · `POST /api/Users` as anonymous → 201, 374 bytes

```text
Test agent: Register account with HTML payload in email field
```

```http
POST /api/Users HTTP/1.1

{"email":"vrf26085574<img src=x onerror=\"alert('vrf26085574'.concat('014ae832'))\">@test.com","password":"Test1234!","passwordRepeat":"Test1234!"}

HTTP/1.1 201 Created
location: /api/Users/26
content-type: application/json; charset=utf-8

"email":"vrf26085574<img src=x onerror=\"alert('vrf26085574'.concat('014ae832'))\">@test.com"
```

**Outcome · step 3** · `GET /#/administration` as admin-1 → 200, 9984 bytes, marker executed, 33 requests

```text
Test agent: Admin opens administration page; payload executes as alert dialog
Verifier's observation: marker executed
```

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — The injected script ran in the browser.
- **Verdict** — 🔴 **Verified.**

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · files: `evidence/T-027-user-email-rendered-as-trusted-html-in-admin.json`, `evidence/T-027-user-email-rendered-as-trusted-html-in-admin.png`, `evidence/T-027-poc.har`, `evidence/T-027-user-email-rendered-as-trusted-html-in-admin-http-1.png` · [test details](#details-t-027)

<a id="t-078"></a>
#### ⚪ T-078 · Model setters skip sanitization when flags enabled — models/product.ts:54

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-25 11:53 UTC | [F-078](../../../../../../results/juice-shop/standard/20261225-062940_dev_f54f3184/appsec-assessment-juice-shop-standard.html#t-078) |

Runtime test: no result. No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **8** | `POST /api/Products` | account-1 | 201, 306 bytes |
| **9** | `browser GET /#/search?q=vrf08e44c19-product` | anonymous | 200, 9984 bytes, marker not executed, 29 requests |
| **10** | `browser GET /#/search?q=vrf08e44c19` | anonymous | 200, 9984 bytes, marker not executed, 29 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-078-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Attack · step 8** (carries the XSS payload) · `POST /api/Products` as account-1 → 201, 306 bytes

```http
POST /api/Products HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"name":"⟦vrf08e44c19⟧-product","description":"<img src=x onerror=\"alert('⟦vrf08e44c19⟧'.concat('73c82616'))\">","price":1}

HTTP/1.1 201 Created
location: /api/Products/57
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"⟦vrf08e44c19⟧-product","description":"<img src=x onerror=\"alert('⟦vrf08e44c19⟧'.concat('73c82616'))\">","price":1,"updatedAt":"2026-12-25T11:52:27.534Z","createdAt":"2026-12-25T11:52:27.534Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Attack · step 9** (carries the XSS payload) · `GET /#/search?q=vrf08e44c19-product` as anonymous → 200, 9984 bytes, marker not executed, 29 requests

```text
opened in the browser: /#/search?q=vrf08e44c19-product
XSS payload ran in the browser: no
```

The page's first request below; the part after # stays in the browser.

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**Attack · step 10** (carries the XSS payload) · `GET /#/search?q=vrf08e44c19` as anonymous → 200, 9984 bytes, marker not executed, 29 requests

```text
opened in the browser: /#/search?q=vrf08e44c19
XSS payload ran in the browser: no
```

The page's first request below; the part after # stays in the browser.

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: the browser did not complete an unblocked execution attempt
```

</details>

Cross-run key `models/product.ts|CWE-79` · files: `evidence/T-078-poc.har`, `evidence/T-078-model-setters-skip-sanitization-when-flags-enabled-http-1.png` · [test details](#details-t-078)

<a id="t-079"></a>
#### ⚪ T-079 · DOM XSS — data-export.component.ts:72

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | needs-attention | 2026-12-25 11:55 UTC | [F-079](../../../../../../results/juice-shop/standard/20261225-062940_dev_f54f3184/appsec-assessment-juice-shop-standard.html#t-079) |

Runtime test: no result. Agent's assessment: Source confirms the sink: data-export.component.ts:72 passes data.userData unescaped to document.write.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms the sink: data-export.component.ts:72 passes data.userData unescaped to document.write.

Cross-run key `frontend/src/app/data-export/data-export.component.ts|CWE-79` · [test details](#details-t-079)

<a id="t-131"></a>
#### 🟨 T-131 · Challenge descriptions trusted as HTML on score — score-board.component.ts:103

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟢 Low, unchanged | CWE-79 · XSS | clear | 2026-12-25 11:56 UTC | [F-131](../../../../../../results/juice-shop/standard/20261225-062940_dev_f54f3184/appsec-assessment-juice-shop-standard.html#t-131) |

**Why not confirmed:** Agent's assessment: The sink (bypassSecurityTrustHtml on challenge.description, score-board.component.ts:103) is confirmed in source, but no evidenced route allows writing/altering a challenge description to deliver a payload into that sink.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The sink (bypassSecurityTrustHtml on challenge.description, score-board.component.ts:103) is confirmed in source, but no evidenced route allows writing/altering a challenge description to deliver a payload into that sin….

Cross-run key `frontend/src/app/score-board/score-board.component.ts|CWE-79` · [test details](#details-t-131)

### NoSQL injection

<a id="t-087"></a>
#### ⚪ T-087 · NoSQL operator injection in review likes — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-25 11:58 UTC | [F-087](../../../../../../results/juice-shop/standard/20261225-062940_dev_f54f3184/appsec-assessment-juice-shop-standard.html#t-087) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: proof must be collected after the declared plan (VER-011): step 14 precedes the plan in step 16 and must be repeated.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 6 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 7 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 8 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 9 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 13 | `POST /rest/products/reviews` | account-1 | 200, 316 bytes |
| **14** | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |
| **17** | `POST /rest/products/reviews` | account-1 | 200, 476 bytes |
| **18** | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |
| **21** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-087-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 17** (baseline input) · `POST /rest/products/reviews` as account-1 → 200, 476 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrf2d538000","id":⟦"5SDY6tTbavfkZs9Dp"}⟧

⟦HTTP/1.1 200 OK⟧
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":[],"_id":"5SDY6tTbavfkZs9Dp"}],"updated":[{"message":"Great! We'll have an apple party.⟧ Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"5SDY6tTbavfkZs9Dp"}]}
```

**Attack · step 18** (true condition) · `POST /rest/products/reviews` as account-1 → 403, 23 bytes

```text
Compared with the false condition in step 21: status 403 instead of 404; /error has "Not found" there and "Not allowed" here.
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrf2d538000","id":⟦{⟧"$in":["⟦5SDY6tTbavfkZs9Dp⟧"]}}

⟦HTTP/1.1 403 Forbidden⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not allowed"}⟧
```

**Attack · step 21** (false condition) · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
Compared with the normal request in step 17: status 404 instead of 200; 13 of 13 JSON values differ, e.g. /modified: 1 → absent; /original/0/message: "Great! We'll have an apple party. Everyone brings an apple  → absent.
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrf2d538000","id":⟦{⟧"$in":["⟦vrf6a0f83a591c928610972e5c72ee3f4a6⟧"]}}

⟦HTTP/1.1 404 Not Found⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not found"}⟧
```

**Step 14** · `POST /rest/products/reviews` as account-1 → 403, 23 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrf2d538000","id":⟦{⟧"$in":["⟦BmhcZLoScw5hPkf88⟧"]}}

⟦HTTP/1.1 403 Forbidden⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not allowed"}⟧
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 10 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 18, where control 'true #1' was refused (HTTP 403).
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: proof must be collected after the declared plan (VER-011): step 14 precedes the plan in step 16 and must be repeated.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 200, 316 B · 200, 476 B; crafted 400 · 404 · 403, 23 B

the agent said: "The id field in POST /rest/products/reviews is passed unvalidated into findOne/update as _id, so a NoSQL operator object like {"$in":[...]} matches an arbitrary review (success) instead of none (404), proving operator injection, using a review account-1 has not yet liked to avoid the already-liked 403 collision."

experiment check: the controls stopped at step 18, where control 'true #1' was refused (HTTP 403)
verdict not accepted: proof must be collected after the declared plan (VER-011): step 13 precedes the plan in step 16 and must be repeated
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-087-poc.har`, `evidence/T-087-nosql-operator-injection-in-review-likes-http-1.png` · [test details](#details-t-087)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-059"></a>
<details>
<summary>T-059: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /encryptionkeys/premium.key
  hypothesis: Encryption key files are served without requiring any authenticated session, unlike a properly protected
    route.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Finding also names /support/logs/:file as affected by the same missing guard, not separately tested but sharing identical route registration pattern.
Experiment proof held: steps 3, 4, 5, 6, 7
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 6 (observed). Unauthenticated GET to /encryptionkeys/premium.key returns 200 with body content, identical status/length to admin-1, account-1 and account-2 requests, establishing that the route serves key material regardless of authentication state.
QA interpretation from review 1. Step 7 (observed). Unauthenticated request to an unrelated random path under /encryptionkeys/ returns 404, serving as a control confirming the 200 on premium.key is not a generic catch-all response.
QA interpretation from review 1. Step 9 (open). submit_verdict call failed with a schema error, so no valid confirmed verdict was actually persisted for this variant despite the supportive comparison data.
QA interpretation from review 2. Step 6 (observed). Unauthenticated GET to /encryptionkeys/premium.key returns 200 with body content (length 50), identical status/length to signed-in account-1, account-2, and admin-1 requests in steps 3-5, establishing the file is served without any session check.
QA interpretation from review 2. Step 7 (observed). Unauthenticated GET to a random sibling path under /encryptionkeys/ returns 404, serving as a control confirming the 200 on premium.key is not a generic catch-all response but specific successful file retrieval.

The submit_verdict call in step 9 was rejected by schema validation ('50' is too short) and never accepted, so no valid confirmed verdict artifact exists for this variant despite the supportive comparison evidence gathered in steps 3-7. The qa_feedback step already flagged this but it has not yet been resolved with a successfully accepted submission.
Follow-up question: Please resubmit submit_verdict with the length field and other values formatted per the schema (e.g. as correctly-typed strings/numbers meeting minimum length) so that a valid confirmed verdict is actually recorded, citing proof_steps [3,4,5,6,7].
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-100"></a>
<details>
<summary>T-100: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/user/whoami
  hypothesis: whoami endpoint allows selecting arbitrary fields like password; this requires a signed-in account,
    so the response should not be available without credentials
```

**Test agent's explanation** (not proof)

```text
The access-control comparison required an identical 2xx answer for the signed-in account and the unauthenticated request, differing only from a random path. Step 3 (account-1, status 200, length 56, body withheld) and step 4 (no credentials, status 200, length 11) differ in length, so they are not identical answers; the proof condition explicitly states an answer that changes between requests is never identical. This means the comparison cannot confirm that unauthenticated access exposes the same whoami field-selection data. No further evidenced route or test_resource was available to retry the comparison, and writes are not applicable to this read-only exposure finding. Given the controller's rule that the comparison supports no negative verdict either, the correct outcome is inconclusive rather than confirmed or not-reproducible.
```

**Other observations** (not verified)

```text
Step 3 vs step 4 responses differ in length (56 vs 11 bytes), so they are not the identical answer required by the proof method.
Step 5 (random path) returned a 500 error, distinct from both, which is consistent with but not sufficient to prove the exposure without an identical-answer match.
The underlying code-level concern (whoami exposing arbitrary fields via ?fields=) could not be exercised directly since the controller blocks ad-hoc requests for this exposure finding outside the declared access-control comparison.
Experiment without proof: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). Unauthenticated request to whoami?fields=password returned status 200 with empty body {"user":{}}, establishing that no data is exposed without credentials.
QA interpretation from review 1. Step 3 (open). Authenticated account-1 request returned status 200 length 56 (body withheld for comparison), differing from the unauthenticated response, so the required identical-answer comparison could not confirm cross-identity exposure.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-068"></a>
<details>
<summary>T-068: test plan, the test agent's explanation, evidence review</summary>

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

<a id="details-t-027"></a>
<details>
<summary>T-027: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Registered a user with email containing an img onerror XSS payload marked with the finding's marker via POST /api/Users (step 2). When admin-1 loaded the administration page, the email was rendered as trusted HTML and the payload executed, triggering the alert with the required concatenated marker, confirmed by browser_check (step 3) with executed:true and a marker dialog.
```

**Other observations** (not verified)

```text
Own test record: created with POST /api/Users, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: GET /#/administration, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:80 registers this page for a component of frontend/src/app/administration/administration.component.ts
Derived request: POST /api/Users, resolved from the source for the write the agent sends or names. Reason: server.ts:438 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no screenshot was cleared: its page text held a credential value or marker-file content, or could not be read).
```

</details>

<a id="details-t-078"></a>
<details>
<summary>T-078: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: The POST /api/Products write (step 8) stored the payload unescaped in the description field, consistent with restfulXssChallenge being enabled (no sanitization applied to the raw <img onerror> payload). However, the two browser_check attempts against the search page (steps 9-10) did not demonstrate execution: no execution_contexts or dialogs were recorded, and the checks were disrupted by blocked/timed-out socket.io polling requests rather than a clean render. Without an executed marker alert observed in the browser, confirmed status cannot be granted per the XSS proof requirement. No further browser_check budget remains to retry with a different route or wait parameters. Earlier proof attempt was not accepted: the browser did not complete an unblocked execution attempt
```

**Other observations** (not verified)

```text
Step 8 shows the Product description stored raw/unsanitized, matching the finding's described vulnerable setter behavior under restfulXssChallenge.
Steps 9 and 10 attempted to render the stored payload via the search page but did not observe script execution (executed:false, no dialogs, no execution_contexts).
Socket.io polling requests were blocked or timed out during both browser checks, which may have interfered with full page rendering.
Own test record: created with POST /api/Products, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /#/search?q=vrf08e44c19-product, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /#/search?q=vrf08e44c19, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: server.ts:399 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). POST /api/Products with account-1 stored the <img onerror> payload verbatim in the description field (201, unsanitized echo), consistent with restfulXssChallenge enabling the unsanitized setter branch at models/product.ts:54.
QA interpretation from review 1. Step 9 (open). browser_check against the search page did not record execution_contexts or dialogs; socket.io polling requests were blocked/timed out, so the render/execution of the stored payload was not actually observed.
QA interpretation from review 1. Step 10 (open). Second browser_check attempt (different query) also failed to complete an unblocked render cycle, leaving execution of the marker payload unconfirmed and no further browser_check budget available.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-079"></a>
<details>
<summary>T-079: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source confirms the sink: data-export.component.ts:72 passes data.userData unescaped to document.write. Server-side (routes/dataExport.ts) composes userData from username, email, orders, reviews, and memories. The only evidenced attacker-writable field (review message/author via routes/createProductReviews.ts) was refused by the controller as out of this finding's declared scope (no route declared for this finding, and a derive_request citing that file was also refused as not a recorded local import of the finding's evidence file data-export.component.ts). No evidenced in-scope write route exists for username, email, or memory caption fields either. Without a permitted write to seed an attacker-controlled value into userData, the document.write sink cannot be exercised via browser_check, so execution cannot be proven.
```

**Other observations** (not verified)

```text
Sink confirmed in source: data-export.component.ts:72 document.write(this.userData) unescaped.
Server composition of userData traced to reviews/memories/username/email in routes/dataExport.ts.
Attempted write via /rest/products/1/reviews (evidenced in routes/createProductReviews.ts) was refused by the controller as outside this finding's declared scope.
No evidenced in-scope write route exists for the other userData-contributing fields.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). Confirms the sink: userData from export response is written unescaped via window.open().document.write(), with no sanitization applied.
QA interpretation from review 1. Step 4 (observed). Server composes userData from username, email, orders, reviews (message/author), and memories (caption), establishing candidate injection points.
QA interpretation from review 1. Step 7 (open). Attempt to derive a request to the review-creation route to seed a payload was refused as outside this finding's declared evidence/routes, leaving the exploit unconfirmed.
QA interpretation from review 2. Step 4 (observed). routes/dataExport.ts composes userData from username, email, memories (caption), and reviews, all flowing unescaped into the client-side document.write sink.
QA interpretation from review 2. Step 7 (open). derive_request to seed reviews via createProductReviews.ts was refused as out of scope, leaving the reachability of the sink with attacker-controlled content untested via any route.
QA interpretation from review 2. Step 8 (open). http_request POST to /rest/products/1/reviews was refused as having no matching route in this finding, so no payload reached the sink in this variant.

The test only attempted to seed data.userData via the review-creation route, which was refused as out of scope. It did not check whether username (set at registration/profile update) or memory caption (set via memory creation) could be set to an attacker-controlled payload through an in-scope route, even though both fields flow unescaped into the same document.write sink per the routes/dataExport.ts trace in step 4.
Follow-up question: Is there an in-scope route for updating username or creating a memory caption with attacker-controlled HTML/script that could be used to seed data.userData, allowing a browser_check against the document.write sink in data-export.component.ts:72?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-131"></a>
<details>
<summary>T-131: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The sink (bypassSecurityTrustHtml on challenge.description, score-board.component.ts:103) is confirmed in source, but no evidenced route allows writing/altering a challenge description to deliver a payload into that sink. The only matching API path, /api/Challenges/:id, is explicitly protected by security.denyAll() for all methods (server.ts:404), meaning no PUT/PATCH/POST exists to modify a challenge's description at runtime. No form, admin panel, or other write path to challenge descriptions was found in source. Without an evidenced write path, the finding's own unknown ('No attacker write path to challenge descriptions is evidenced') stands confirmed as a gap: we cannot inject the marker payload into a challenge description to test execution via browser_check, and sending an unrelated write would not satisfy the finding's proof requirements (stored payload via a POST that creates/alters the targeted record, per finding route evidence). This is a missing-prerequisite situation rather than a disproof of the sanitizer-bypass sink itself.
```

**Other observations** (not verified)

```text
Sink confirmed at score-board.component.ts:103 via bypassSecurityTrustHtml(challenge.description)
/api/Challenges/:id is denyAll() for all methods per server.ts:404, blocking any write to challenge descriptions
No alternate route found in source for modifying challenge description data
Derived request: GET /#/score-board, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:187 registers this page for a component of frontend/src/app/score-board/score-board.component.ts
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Confirms the sanitizer-bypass sink exists at score-board.component.ts: challenge.description is passed through bypassSecurityTrustHtml.
QA interpretation from review 1. Step 4 (observed). Confirms /api/Challenges/:id is blocked by security.denyAll() for all methods, so no evidenced write path exists to alter a challenge description via that route.
QA interpretation from review 1. Step 1 (open). No other write path (admin panel, alternate route) to challenge descriptions was found in source search, leaving the question of reachability unresolved rather than disproven.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-087"></a>
<details>
<summary>T-087: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 12
  path: /rest/products/reviews
  hypothesis: The id field in POST /rest/products/reviews is passed unvalidated into findOne/update as _id, so a
    NoSQL operator object like {"$ne":-1} matches an arbitrary review instead of none, producing a success JSON
    response vs a 404 error for a genuinely non-matching plain id.
- step: 16
  path: /rest/products/reviews
  hypothesis: The id field in POST /rest/products/reviews is passed unvalidated into findOne/update as _id, so a
    NoSQL operator object like {"$in":[...]} matches an arbitrary review (success) instead of none (404), proving
    operator injection, using a review account-1 has not yet liked to avoid the already-liked 403 collision.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: proof must be collected after the declared plan (VER-011): step 14 precedes the plan in step 16 and must be repeated. Agent's claim: The id field of POST /rest/products/reviews is used unsanitized as the MongoDB _id predicate in findOne/update. Sending id as a NoSQL operator object such as {"$in":["<realId>"]} causes the query to match the targeted review (confirmed by the backend returning 403 'Not allowed' - the already-liked-by-this-user branch - rather than 404), exactly as a plain equality match would, while a non-matching value wrapped in the same $in operator ({"$in":["<marker-based-nonexistent-id>"]}) returns 404 'Not found'. This is a stable behavioural split: 403 (document found via operator predicate) vs 404 (operator predicate found nothing), observed consistently across two independently accepted plans (steps 14 and 18 for the true/matching operator object, step 21 for the false/non-matching one), demonstrating that req.body.id is interpreted as a query operator rather than a literal id value, i.e. NoSQL operator injection at the findOne/update _id sink as described in the finding.
```

**Other observations** (not verified)

```text
The already-liked check causes true-matching operator injections to surface as 403 rather than 200, but this still proves the operator was evaluated as a query predicate matching the real document, since non-matching operator objects consistently return 404 instead.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 14, where control 'true #1' was refused (HTTP 403)
Experiment without proof: the controls stopped at step 18, where control 'true #1' was refused (HTTP 403)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 13 (observed). Plain-id baseline against review BmhcZLoScw5hPkf88 returns 200 with modified:1, establishing normal findOne/update behavior for a literal _id.
QA interpretation from review 1. Step 14 (observed). Same id wrapped in {$in:[...]} returns 403 'Not allowed' (already-liked branch) rather than 404, indicating the operator object was accepted as a query predicate matching the document, but this reuses a pre-existing like state rather than the plan's declared positive/negative success-vs-404 split.
QA interpretation from review 1. Step 18 (observed). Second attempt with a fresh review (5SDY6tTbavfkZs9Dp) wrapped in $in again yields 403 instead of the declared 200 success control, so the plan's own positive control never completed as specified.
QA interpretation from review 1. Step 21 (observed). A genuinely non-matching marker-based id wrapped in $in correctly returns 404 'Not found', confirming the operator predicate is evaluated against the collection rather than ignored, but this alone does not complete the matched-document success control required by the plan.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>
