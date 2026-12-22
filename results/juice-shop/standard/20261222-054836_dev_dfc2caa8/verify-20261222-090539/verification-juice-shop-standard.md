# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-22 09:06 UTC · AppSec Verifier 0.1.0a1 (f97663b9, 2026-12-22) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-22 09:06 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 5/5 scheduled findings started (100%)
- **Undecided** 2 other · 2 insufficient evidence (by attempt)
- **Test agent** 42 model calls · 322.05s · $1.0732 at API prices
- **Technical QA** 4 model calls · 29.78s · $0.2205 at API prices
- **Presentation** 5 model calls · 59.48s · $0.1735 at API prices
- **Evidence QA** 5 model calls · 53.96s · $0.1683 at API prices

## Summary

🟥 **1 verified** · 🟨 4 undecided · 5 of 120 findings selected · no rating changed

**Confirmed by assessment severity** 1 high

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cross-Site Scripting (XSS) | 5 | 5 | 1 | 0 | 4 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### Cross-Site Scripting (XSS) · 1 of 5 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-030](#t-030) · DOM XSS from search query bound as trusted HTML — search-result.component.ts:146 | 🟠 High | The injected script ran in the browser. |
| 🟨 Undecided | [T-027](#t-027) · Stored XSS — about.component.ts:120 | 🟠 High | Agent's assessment: The only permitted write attempt to POST /api/Feedbacks/ with the XSS marker payload failed with HTTP 500 because the captchaId/captcha fields were required and not satisfied in that single allowed wr |
| 🟨 Undecided | [T-028](#t-028) · Stored XSS — administration.component.ts:74 | 🟠 High | No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt. |
| 🟨 Undecided | [T-029](#t-029) · Stored XSS — search-result.component.ts:113 | 🟠 High | Agent's assessment: Source confirms product descriptions are rendered via bypassSecurityTrustHtml in search-result.component.ts:113, and a product with an HTML/script payload was successfully stored via POST /api/Product |
| 🟨 Undecided | [T-077](#t-077) · Unsanitized HTML written to new window in data — data-export.component.ts:72 | 🟡 Medium | No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

## Tested findings

### Cross-Site Scripting (XSS)

<a id="t-030"></a>
#### 🟥 T-030 · DOM XSS from search query bound as trusted HTML — search-result.component.ts:146

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-22 09:07 UTC | [F-030](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html#t-030) |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /#/search?q=<img src=x onerror="alert('vrfa3c8f484'.concat('7129b456'))">` | anonymous | 200, 9984 bytes, marker executed, 42 requests |

##### Exploit in the application

![Application screenshot evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html.png](evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 1. View as anonymous. Dialog drawn from the recorded execution event.
```

```text
Test agent's explanation: Screenshot shows the alert dialog with the marker value triggered from the search page.
```


##### Evidence images

![Evidence image evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html-http-3.png](evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html-http-3.png)

![Evidence image evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html-explanation-2.png](evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html-explanation-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-030-94627ca3e45de7bb-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 1, which is not an exact quote from its recorded answer; the second entry of step 1.

```text
Test agent's account: Attacker sends a link to /#/search with a script payload in q; app renders it as trusted HTML, executing JS (alert with random marker) in victim's browser. Verdict confirmed via code-checked marker execution in live browser; the only recorded HTTP excerpt is a plain GET / lacking the payload/marker text.
```

**Control · step 1** · `GET /#/search?q=<img src=x onerror="alert('vrfa3c8f484'.concat('7129b456'))">` as anonymous → 200, 9984 bytes, marker executed, 42 requests

```text
Test agent: Recorded root GET traffic (no payload/marker present)
Verifier's observation: marker executed
⟦HTTP/1.1 200 OK⟧: No q parameter, payload, or marker appears in this response
```

```http
GET / HTTP/1.1

⟦HTTP/1.1 200 OK⟧
content-type: text/html; charset=UTF-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — The injected script ran in the browser.
- **Verdict** — 🔴 **Verified.**

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html.json`, `evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html.png`, `evidence/T-030-94627ca3e45de7bb-poc.har`, `evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html-http-3.png`, `evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html-explanati…` · [test details](#details-t-030)

<a id="t-027"></a>
#### 🟨 T-027 · Stored XSS — about.component.ts:120

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-22 09:09 UTC | [F-027](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html#t-027) |

**Why not confirmed:** Agent's assessment: The only permitted write attempt to POST /api/Feedbacks/ with the XSS marker payload failed with HTTP 500 because the captchaId/captcha fields were required and not satisfied in that single allowed write (step 3).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /api/Feedbacks/` | anonymous | 500, 2310 bytes |
| 5 | `GET /rest/captcha` | anonymous | 200, 49 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-027-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Attack · step 3** (carries the XSS payload) · `POST /api/Feedbacks/` as anonymous → 500, 2310 bytes

```http
POST /api/Feedbacks/ HTTP/1.1
content-type: application/json

{"comment":"<img src=x onerror=\"alert('⟦vrfcb100440⟧'.concat('7161f0f3'))\">","rating":1}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The only permitted write attempt to POST /api/Feedbacks/ with the XSS marker payload failed with HTTP 500 because the captchaId/captcha fields were required and not satisfied in that single allowed write (step 3).

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-027-poc.har`, `evidence/T-027-stored-xss-http-1.png` · [test details](#details-t-027)

<a id="t-028"></a>
#### 🟨 T-028 · Stored XSS — administration.component.ts:74

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-22 09:11 UTC | [F-028](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html#t-028) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `POST /api/Users` | anonymous | 201, 363 bytes |
| **7** | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker not executed, 26 requests |
| **8** | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker not executed, 26 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-028-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 7** (without the XSS payload) · `GET /#/administration` as admin-1 → 200, 9984 bytes, marker not executed, 26 requests

```text
opened in the browser: /#/administration
XSS payload ran in the browser: no
```

The page's first request below; the part after # stays in the browser.

```http
GET / HTTP/1.1
authorization: [identity admin-1]

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**Normal request · step 8** (without the XSS payload) · `GET /#/administration` as admin-1 → 200, 9984 bytes, marker not executed, 26 requests

```text
opened in the browser: /#/administration
XSS payload ran in the browser: no
```

The page's first request below; the part after # stays in the browser.

```http
GET / HTTP/1.1
authorization: [identity admin-1]

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**Attack · step 6** (carries the XSS payload) · `POST /api/Users` as anonymous → 201, 363 bytes

```text
Compared with the normal request in step 7: status 201 instead of 200; the answer differs (9984 → 363 characters).
```

```http
POST /api/Users HTTP/1.1
content-type: application/json

{"email":"<img src=x onerror=\"alert('⟦vrf251580bc⟧'.concat('eaf43937'))\">@test.com","password":"Test1234!","passwordRepeat":"Test1234!","role":"customer"}

HTTP/1.1 201 Created
location: /api/Users/26
content-type: application/json; charset=utf-8

{"status":"success","data":{"username":"","deluxeToken":"","lastLoginIp":"0.0.0.0","profileImage":"/assets/public/images/uploads/default.svg","isActive":true,"id":26,"email":"<img src=x onerror=\"alert('⟦vrf251580bc⟧'.concat('eaf43937'))\">@test.com","role":"customer","updatedAt":"2026-12-22T09:10:06.379Z","createdAt":"2026-12-22T09:10:06.379Z","deletedAt":null}}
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
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
verdict not accepted: the browser did not complete an unblocked execution attempt
```

</details>

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · files: `evidence/T-028-poc.har`, `evidence/T-028-stored-xss-http-1.png` · [test details](#details-t-028)

<a id="t-029"></a>
#### 🟨 T-029 · Stored XSS — search-result.component.ts:113

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-22 09:14 UTC | [F-029](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html#t-029) |

**Why not confirmed:** Agent's assessment: Source confirms product descriptions are rendered via bypassSecurityTrustHtml in search-result.component.ts:113, and a product with an HTML/script payload was successfully stored via POST /api/Products (step 6, marker vrf61b83d60).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `POST /api/Products` | account-1 | 201, 298 bytes |
| **7** | `browser GET /#/search?q=vrf61b83d60` | anonymous | 200, 9984 bytes, marker not executed, 41 requests |
| **8** | `browser GET /#/search?q=vrf61b83d60` | anonymous | 200, 9984 bytes, marker not executed, 41 requests |
| **9** | `browser GET /#/search?q=vrf61b83d60` | anonymous | 200, 9984 bytes, marker not executed, 41 requests |
| **10** | `browser GET /#/search` | anonymous | 200, 9984 bytes, marker not executed, 50 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-029-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, which is not an exact quote from its recorded answer; the outcome role of step 7, since the verdict is inconclusive; shown as an attack. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 8, 9, 10.

```text
Test agent's account: A product was created via POST /api/Products with description containing an img onerror payload carrying the finding's marker; the API stored it unsanitized, but subsequent browser checks of the search page did not render the Angular app in time to observe script execution, so exploitation could not be confirmed.
```

**Attack · step 6** · `POST /api/Products` as account-1 → 201, 298 bytes

```text
Test agent: POST /api/Products with HTML payload in description
```

```http
POST /api/Products HTTP/1.1

{"name":"vrf61b83d60","description":"<img src=x onerror=\"alert('vrf61b83d60'.concat('104a4c28'))\">","price":1,"quantity":1}

HTTP/1.1 201 Created
location: /api/Products/57
content-type: application/json; charset=utf-8
```

**Attack · step 7** · `GET /#/search?q=vrf61b83d60` as anonymous → 200, 9984 bytes, marker not executed, 41 requests

```text
Test agent: Browser check of search page did not render app or show execution
Verifier's observation: marker not executed
```

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

<!doctype html>
<html lang="en" data-beasties-container>
<head>
  <meta charset="utf-8">
  <title>OWASP Juice Shop</title>
```

**Normal request · step 10** (without the XSS payload) · `GET /#/search` as anonymous → 200, 9984 bytes, marker not executed, 50 requests

```text
opened in the browser: /#/search
XSS payload ran in the browser: no
```

The page's first request below; the part after # stays in the browser.

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**Attack · step 8** (carries the XSS payload) · `GET /#/search?q=vrf61b83d60` as anonymous → 200, 9984 bytes, marker not executed, 41 requests

```text
opened in the browser: /#/search?q=vrf61b83d60
XSS payload ran in the browser: no
Compared with the normal request in step 10: same status 200, the identical answer.
```

The page's first request below; the part after # stays in the browser.

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**Attack · step 9** (carries the XSS payload) · `GET /#/search?q=vrf61b83d60` as anonymous → 200, 9984 bytes, marker not executed, 41 requests

```text
opened in the browser: /#/search?q=vrf61b83d60
XSS payload ran in the browser: no
Compared with the normal request in step 10: same status 200, the identical answer.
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
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms product descriptions are rendered via bypassSecurityTrustHtml in search-result.component.ts:113, and a product with an HTML/script payload was successfully stored via POST /api/Products (step 6, marker v….

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-029-poc.har`, `evidence/T-029-stored-xss-http-1.png` · [test details](#details-t-029)

<a id="t-077"></a>
#### 🟨 T-077 · Unsanitized HTML written to new window in data — data-export.component.ts:72

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-22 09:16 UTC | [F-077](../../../../../../results/juice-shop/standard/20261222-054836_dev_dfc2caa8/appsec-assessment-juice-shop-standard.html#t-077) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

</details>

Cross-run key `frontend/src/app/data-export/data-export.component.ts|CWE-79` · [test details](#details-t-077)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-030"></a>
<details>
<summary>T-030: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The q query parameter is rendered unsanitized as innerHTML via bypassSecurityTrustHtml at search-result.component.ts:146. A payload in the q parameter executed JavaScript in the browser context, proving DOM XSS.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 2 of 2 correction rounds and 3 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html-http-1.png`, `evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html-http-2.png`, `evidence/T-030-94627ca3e45de7bb-dom-xss-from-search-query-bound-as-trusted-html-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-027"></a>
<details>
<summary>T-027: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The only permitted write attempt to POST /api/Feedbacks/ with the XSS marker payload failed with HTTP 500 because the captchaId/captcha fields were required and not satisfied in that single allowed write (step 3). A follow-up with a valid captcha was refused by the controller as the one-write budget for this finding was already consumed. No stored record with the payload was ever created, so there is nothing to render for a browser_check proof of execution.
```

**Other observations** (not verified)

```text
Feedback creation requires a valid captchaId/captcha pair (GET /rest/captcha), discovered via the 500 error on step 3.
The single write attempt permitted by the controller for this finding failed due to the missing captcha, and no further write could be sent.
Own test record: created with POST /api/Feedbacks/, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/captcha, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /#/about, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:90 registers this page for a component of frontend/src/app/about/about.component.ts
Derived request: POST /api/Feedbacks/, resolved from the source for the write the agent sends or names. Reason: server.ts:432 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). The first permitted write to POST /api/Feedbacks/ with the XSS marker failed with HTTP 500 because required captchaId/captcha fields were missing, so no record containing the payload was ever stored.
QA interpretation from review 1. Step 6 (open). A corrected write with a valid captcha was refused because the one-write budget for this finding was already consumed by the failed attempt; whether the sink actually executes the marker remains unobserved.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-028"></a>
<details>
<summary>T-028: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: Stored payload (img onerror with marker) was successfully created via POST /api/Users (step 6), confirming the sink accepts and stores unsanitized HTML in the email field. However, two browser_check attempts against the admin page (steps 7, 8) both failed to complete an unblocked execution attempt - the headless browser's requests were blocked/timed out on socket.io polling, preventing confirmation that the payload actually executed via bypassSecurityTrustHtml/innerHTML. Without an observed alert execution, the proof requirement for this XSS finding (browser-execution) is not met. Earlier proof attempt was not accepted: the browser did not complete an unblocked execution attempt
```

**Other observations** (not verified)

```text
POST /api/Users accepted and stored an email value containing the marker-bearing payload <img src=x onerror=...> without server-side rejection (step 6).
Two browser_check attempts on /#/administration as admin-1 did not report executed:true; both were disrupted by socket.io polling blocks/timeouts in the proof browser, not by payload failure (steps 7, 8).
Own test record: created with POST /api/Users, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: GET /#/administration, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:80 registers this page for a component of frontend/src/app/administration/administration.component.ts
Derived request: POST /api/Users, resolved from the source for the write the agent sends or names. Reason: server.ts:438 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). POST /api/Users accepted an email containing an img onerror marker payload unsanitized, confirming the stored input reaches the vulnerable field.
QA interpretation from review 1. Step 7 (open). browser_check on /#/administration failed to complete because socket.io polling requests were blocked/timed out in safe/read-only mode, preventing observation of script execution.
QA interpretation from review 1. Step 8 (open). A second browser_check attempt with longer wait also failed for the same socket.io blocking reason, so execution of the payload via bypassSecurityTrustHtml/innerHTML remains unconfirmed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-029"></a>
<details>
<summary>T-029: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source confirms product descriptions are rendered via bypassSecurityTrustHtml in search-result.component.ts:113, and a product with an HTML/script payload was successfully stored via POST /api/Products (step 6, marker vrf61b83d60). However, repeated browser_check attempts against /#/search with the stored payload (steps 7-10) did not observe the payload executing (executed:false) within the available time, and the tool reported timeouts/blocked resources preventing full page load verification. Budget for further browser_check attempts is exhausted per controller limits (2 identical checks already used, plus variants), so execution could not be confirmed or ruled out definitively.
```

**Other observations** (not verified)

```text
Product creation with embedded <img onerror> payload succeeded (HTTP 201) via POST /api/Products as account-1, marker vrf61b83d60 stored in description field.
Four browser_check attempts against the search page (with query and without) all returned executed:false, with socket.io polling timeouts and blocked resource loads suggesting the search results may not have fully rendered within the check window.
Could not confirm whether the stored script actually executes in the rendered search grid due to environment/timing issues in the proof browser, not due to a payload rejection or filter.
Own test record: created with POST /api/Products, declared in data/static/codefixes/changeProductChallenge_1.ts, a request outside this finding's file (VER-008).
Derived request: GET /#/search, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:179 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: GET /#/hacking-instructor, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:183 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: data/static/codefixes/changeProductChallenge_1.ts:16 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). A product with an HTML/script payload (marker vrf61b83d60) was successfully stored via POST /api/Products using account-1, confirming the write path and attacker-controllable description exists.
QA interpretation from review 1. Step 10 (open). Repeated browser_check attempts against /#/search timed out loading supporting resources (socket.io, continue-code) and never confirmed execution of the stored marker; executed:false in all attempts, leaving actual script execution unconfirmed within the available budget.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-077"></a>
<details>
<summary>T-077: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: The sink (document.write of data.userData in data-export.component.ts:72) is confirmed by source as unsanitized. The server-side source (routes/dataExport.ts) confirms review.message is included verbatim in userData, and server.ts:671 declares PUT /rest/products/:id/reviews -> createProductReviews which stores req.body.message verbatim into reviewsCollection, giving a plausible stored-XSS chain. However, the remaining tool/decision budget was exhausted before the required write (storing the payload via the review route) and the subsequent browser_check against the data-export page could be executed. Per the proof rules for XSS, confirmed requires an observed browser execution of the marker payload, which was not obtained. No contradicting evidence was found either. Earlier proof attempt was not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

**Other observations** (not verified)

```text
Source confirms sink at data-export.component.ts:72 uses document.write with no sanitization.
Source confirms routes/dataExport.ts includes review.message verbatim in exported userData.
Source confirms server.ts:671 declares PUT /rest/products/:id/reviews -> createProductReviews storing req.body.message verbatim.
Budget exhausted before the store-then-export-then-browser_check proof chain could be executed.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Confirms the sink: data.userData from API response is written via document.write into a new window without encoding (data-export.component.ts:72).
QA interpretation from review 1. Step 4 (observed). Server-side dataExport.ts maps review.message verbatim into userData.reviews, establishing a plausible stored-XSS data path from review storage to the vulnerable sink.
QA interpretation from review 1. Step 6 (observed). createProductReviews.ts stores req.body.message verbatim with no sanitization, supporting that attacker-controlled review text could reach the export.
QA interpretation from review 1. Step 8 (open). Attempt to write a marker payload via PUT /rest/products/1/reviews was refused as out of the finding's declared route scope, so the test agent could not store a payload and run browser_check to observe execution; confirmation per the proof contract (observed marker execution) was not obtained.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>
