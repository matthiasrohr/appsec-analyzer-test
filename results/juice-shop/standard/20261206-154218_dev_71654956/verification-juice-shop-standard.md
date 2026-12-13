# Verification report

- **Target:** http://127.0.0.1:3000 (local) · build unknown
- **Assessment:** /home/mrohr/appsec-analyzer-test/.work/runs/juice-shop/standard/20261206-154218/assessment/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-06 16:21 UTC · AppSec Verifier 0.1.0a1 (3c9d039b, 2026-12-06) · model claude-sonnet-5-5
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-06 16:21 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## Summary

🟥 **3 verified** · ⬜ 1 not verified: not reproduced · 🟨 7 undecided · ▫ 107 not tested · 118 of 118 findings selected · no rating changed

### SQL injection · 2 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** | [T-008](#t-008) · SQL injection in product search — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified (3 variants)** | [T-007](#t-007) · SQL injection in login query allows authentication bypass — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### NoSQL injection · 1 of 4 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-038](#t-038) · NoSQL operator injection in review update — routes/updateProductReviews.ts:18 | 🟠 High | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| ⬜ Not verified: not reproduced | [T-036](#t-036) · NoSQL JavaScript injection — routes/showProductReviews.ts:36 | 🟠 High | – |
| 🟨 Undecided | [T-037](#t-037) · NoSQL $where injection in order tracking — routes/trackOrder.ts:18 | 🟠 High | Prerequisite not met: the target did not show that The reflectedXssChallenge is disabled, so trackOrder.ts strips non-word characters from id instead of only truncating to 60 chars, preventing the $where injection payloa |
| 🟨 Undecided | [T-099](#t-099) · NoSQL operator injection — routes/likeProductReviews.ts:35 | 🟡 Medium | No proof: the test ran, but the controls stopped at step 13, where control 'baseline #1' got no answer. |

### Code injection · 0 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided | [T-009](#t-009) · Server-side eval of stored username in profile — routes/userProfile.ts:65 | 🔴 Critical | No proof: the test ran, but the controls stopped at step 25, where control 'baseline #1' got HTTP 500: the template does not form a valid statement there. |
| 🟨 Undecided | [T-053](#t-053) · Order lines evaluated by notevil in vm context — routes/b2bOrder.ts:23 | 🟠 High | No proof: the test ran, but no syntax break raised a database error. |

### Access control · 0 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided | [T-034](#t-034) · Product update endpoint has authorization guard disabled — server.ts:538 | 🔴 Critical | Agent's assessment: Source shows the guard for PUT /api/Products/:id is commented out in server.ts (step 8), while POST has isAuthorized and DELETE has denyAll. |
| 🟨 Undecided | [T-001](#t-001) · Systemic IDOR Missing Ownership Checks | 🔴 Critical | No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟨 Undecided (6 variants) | [T-005](#t-005) · Missing object ownership checks on basket, address and order routes | 🟠 High | Limit reached: the run's time limit; raise it with --max-duration. |

🟥 verified, also without exploit · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-020"></a>T-020 · Hardcoded JWT private signing key in source — lib/insecurity.ts:21 | 🔴 Critical | no test method for CWE-798 |
| <a id="t-002"></a>T-002 · Security Question Account Recovery | 🟠 High | no test method for CWE-640 |
| <a id="t-003"></a>T-003 · Angular trusted-HTML sanitizer bypass causing XSS | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-004"></a>T-004 · JWT Stored in Script-Accessible Storage | 🟠 High | no test method for CWE-922 |
| <a id="t-015"></a>T-015 · Non-cryptographic RNG for a secret/token — lib/insecurity.ts:53 | 🟠 High | no test method for CWE-330 |
| <a id="t-017"></a>T-017 · JWT verification without pinned algorithm or expiry check | 🟠 High | no test method for CWE-347 |
| <a id="t-018"></a>T-018 · Password reset accepts a security-question answer | 🟠 High | no test method for CWE-640 |
| <a id="t-019"></a>T-019 · Password reset relies on guessable security — routes/resetPassword.ts:41 | 🟠 High | no test method for CWE-640 |
| <a id="t-021"></a>T-021 · OAuth access token sent in URL and userinfo trusted — user.service.ts:68 | 🟠 High | no test method for CWE-598 |
| <a id="t-022"></a>T-022 · Password derived from public OAuth email — oauth.component.ts:31 | 🟠 High | no test method for CWE-1391 |
| <a id="t-025"></a>T-025 · Passkey login issues session despite failed verification — routes/passkey.ts:222 | 🟠 High | no test method for CWE-347 |
| <a id="t-026"></a>T-026 · Password change does not require current password — routes/changePassword.ts:39 | 🟠 High | no test method for CWE-640 |
| <a id="t-027"></a>T-027 · Stored XSS — about.component.ts:120 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-028"></a>T-028 · Stored XSS — administration.component.ts:74 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-029"></a>T-029 · Stored XSS — administration.component.ts:92 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-030"></a>T-030 · DOM XSS — search-result.component.ts:146 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-031"></a>T-031 · Unvalidated wallet top-up amount credits balance — routes/wallet.ts:27 | 🟠 High | no test method for CWE-20 |
| <a id="t-032"></a>T-032 · File read through attacker-controlled render layout and path traversal | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-033"></a>T-033 · Zip Slip path traversal in complaint upload extraction — routes/fileUpload.ts:34 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-039"></a>T-039 · Template injection — routes/userProfile.ts:90 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-040"></a>T-040 · XML external entity processing enabled | 🟠 High | no test method for CWE-611 |
| <a id="t-041"></a>T-041 · XML parser enables external entities and DTD loading — lib/xml.ts:38 | 🟠 High | no test method for CWE-611 |
| <a id="t-042"></a>T-042 · Any authenticated user can list all user accounts — server.ts:638 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-043"></a>T-043 · Session token cookie set without HttpOnly, Secure — lib/insecurity.ts:192 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-044"></a>T-044 · Session token stored in localStorage — login.component.ts:150 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-045"></a>T-045 · Passwords hashed with unsalted MD5 | 🟠 High | no test method for CWE-328 |
| <a id="t-046"></a>T-046 · FTP file allow-list bypass — routes/fileServer.ts:32 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-047"></a>T-047 · Key, log and quarantine files served — routes/keyServer.ts:14 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-049"></a>T-049 · Hardcoded TLS private key in Terraform | 🟠 High | no test method for CWE-798 |
| <a id="t-050"></a>T-050 · Server-side request forgery — routes/profileImageUrlUpload.ts:24 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-051"></a>T-051 · Session token cookie set without HttpOnly — routes/updateUserProfile.ts:42 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-052"></a>T-052 · Coupon tool lacks server-side discount limit — routes/chat.ts:185 | 🟠 High | no test method for CWE-20 |
| <a id="t-054"></a>T-054 · Basket ownership bypass — routes/basketItems.ts:42 | 🟠 High | no test method for CWE-235 |
| <a id="t-059"></a>T-059 · Basket items are readable and deletable by any authenticated — server.ts:538 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-060"></a>T-060 · Deluxe upgrade without payment for unknown payment mode — routes/deluxe.ts:43 | 🟠 High | no test method for CWE-840 |
| <a id="t-061"></a>T-061 · Key, log and quarantine files served without authentication — server.ts:301 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-062"></a>T-062 · Sensitive Routes Registered Without Authentication Middleware | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-063"></a>T-063 · Any authenticated user can list all users — server.ts:393 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-065"></a>T-065 · Any authenticated user can delete any feedback — server.ts:538 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-066"></a>T-066 · Hint update route is open without authentication — server.ts:538 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-067"></a>T-067 · Product update route has no authorization guard — server.ts:538 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-068"></a>T-068 · Passkey registration overwrites another user's — routes/passkey.ts:142 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-069"></a>T-069 · Registration passes client-supplied role to user creation — routes/verify.ts:54 | 🟠 High | no test method for CWE-915 |
| <a id="t-070"></a>T-070 · Registration accepts a caller-supplied role — server.ts:450 | 🟠 High | no test method for CWE-915 |
| <a id="t-071"></a>T-071 · Registration accepts a client-supplied role — server.ts:452 | 🟠 High | no test method for CWE-915 |
| <a id="t-087"></a>T-087 · Mutable tag or branch references for GitHub Actions | 🟠 High | no test method for CWE-829 |
| <a id="t-161"></a>T-161 · Token flow accepts a stolen bearer token without binding — lib/insecurity.ts:189 | 🟠 High | no test method for CWE-287 |
| <a id="t-006"></a>T-006 · Floating Dependency Installs in CI | 🟡 Medium | no test method for CWE-829 |
| <a id="t-072"></a>T-072 · Second factor verification throttled only per client address — server.ts:489 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-073"></a>T-073 · Login route has no attempt limiting — server.ts:633 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-074"></a>T-074 · Password reset accepts any non-empty password — routes/resetPassword.ts:26 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-075"></a>T-075 · Redirect allowlist uses substring matching — lib/insecurity.ts:136 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-076"></a>T-076 · Session tokens cannot be revoked server-side — lib/insecurity.ts:54 | 🟡 Medium | no test method for CWE-613 |
| <a id="t-077"></a>T-077 · OAuth implicit flow without state, nonce or PKCE — login.component.ts:173 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-078"></a>T-078 · Hardcoded HMAC key for security answers — models/securityAnswer.ts:45 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-079"></a>T-079 · Review author taken from request body — routes/createProductReviews.ts:26 | 🟡 Medium | no test method for CWE-290 |
| <a id="t-080"></a>T-080 · Password change enforces no strength policy — routes/changePassword.ts:19 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-081"></a>T-081 · Hardcoded cookie signing secret — server.ts:319 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-082"></a>T-082 · Unsanitized client IP header persisted — routes/saveLoginIp.ts:32 | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-083"></a>T-083 · DOM XSS from JWT lastLoginIp claim rendered — last-login-ip.component.ts:40 | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-084"></a>T-084 · Missing Container Image Signing — ci.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-085"></a>T-085 · Unverified remote installer piped to shell in deploy job — ci.yml:352 | 🟡 Medium | no test method for CWE-494 |
| <a id="t-086"></a>T-086 · Untrusted npm Install/Postinstall Scripts Enabled | 🟡 Medium | no test method for CWE-506 |
| <a id="t-088"></a>T-088 · Container base images not pinned by digest | 🟡 Medium | no test method for CWE-1104 |
| <a id="t-089"></a>T-089 · Outdated vulnerable authentication and sanitizer dependencies — package.json:122 | 🟡 Medium | no test method for CWE-1395 |
| <a id="t-090"></a>T-090 · Product description stored without sanitization — models/product.ts:54 | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-091"></a>T-091 · Unsanitized user email and legacy username sanitizer — models/user.ts:60 | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-092"></a>T-092 · Cookie-authenticated state changes lack CSRF — routes/updateUserProfile.ts:17 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-093"></a>T-093 · Cross-site request forgery on profile update — routes/updateUserProfile.ts:38 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-094"></a>T-094 · Cookie-authenticated profile routes lack CSRF protection — server.ts:705 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-095"></a>T-095 · Password change without current-password — routes/changePassword.ts:39 | 🟡 Medium | no test method for CWE-620 |
| <a id="t-096"></a>T-096 · Product review author taken from request — routes/createProductReviews.ts:26 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-097"></a>T-097 · Basket item update lets the body set BasketId — routes/basketItems.ts:70 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-098"></a>T-098 · Security answer creation accepts owner id from the body — server.ts:538 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-100"></a>T-100 · Client-supplied chat history and roles passed to model — routes/chat.ts:207 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-101"></a>T-101 · Hardcoded wallet mnemonic in source — routes/checkKeys.ts:10 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-102"></a>T-102 · Passwords sent in GET query string — user.service.ts:54 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-103"></a>T-103 · Payment card numbers stored unencrypted — models/card.ts:38 | 🟡 Medium | no test method for CWE-312 |
| <a id="t-104"></a>T-104 · Null-byte bypass of FTP file type allowlist — routes/fileServer.ts:32 | 🟡 Medium | no test method for CWE-158 |
| <a id="t-105"></a>T-105 · Chatbot accepts caller-controlled history and holds — routes/chat.ts:207 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-106"></a>T-106 · Unauthenticated memories listing exposes user records — routes/memory.ts:24 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-107"></a>T-107 · Security question endpoint reveals registered — routes/securityQuestion.ts:21 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-108"></a>T-108 · Metrics endpoint served without authentication — server.ts:769 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-109"></a>T-109 · Unauthenticated log directory listing and download — server.ts:304 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-110"></a>T-110 · Compute Resource With a Public IP Address | 🟡 Medium | no test method for CWE-668 |
| <a id="t-111"></a>T-111 · Unauthenticated recycle record lookup by id — routes/recycles.ts:14 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-112"></a>T-112 · Unbounded wallet address set growth from request body — routes/web3Wallet.ts:16 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-113"></a>T-113 · Reset rate limiter keyed on spoofable forwarded address — server.ts:376 | 🟡 Medium | no test method for CWE-307 |
| <a id="t-114"></a>T-114 · Profile memory disk upload without size limit — server.ts:738 | 🟡 Medium | no test method for CWE-409 |
| <a id="t-115"></a>T-115 · Unauthenticated chat endpoint without consumption bounds — routes/chat.ts:204 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-116"></a>T-116 · Unbounded unvalidated content stored — routes/profileImageUrlUpload.ts:30 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-117"></a>T-117 · Disk upload without file size limit — server.ts:738 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-118"></a>T-118 · Unvalidated socket payload types can crash — registerWebsocketEvents.ts:40 | 🟡 Medium | no test method for CWE-248 |
| <a id="t-119"></a>T-119 · Container Runs as Root — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-120"></a>T-120 · Missing Workflow Permissions Block | 🟡 Medium | no test method for CWE-732 |
| <a id="t-121"></a>T-121 · Product creation lacks an administrator role check — server.ts:399 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-122"></a>T-122 · Basket item creation checks first BasketId but stores — routes/basketItems.ts:42 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-123"></a>T-123 · Data export finds orders by a masked e-mail address — routes/dataExport.ts:33 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-124"></a>T-124 · Order history matches orders by masked email — routes/orderHistory.ts:17 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-125"></a>T-125 · Complaint owner taken from request body — server.ts:412 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-126"></a>T-126 · Recycle records readable by any caller by ID — server.ts:418 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-127"></a>T-127 · Deluxe upgrade succeeds without a payment check — routes/deluxe.ts:43 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-128"></a>T-128 · Any authenticated user can list all complaints — server.ts:411 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-129"></a>T-129 · Admin configuration route has no authorization — server.ts:644 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-130"></a>T-130 · Metrics endpoint is served without authentication — server.ts:714 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-131"></a>T-131 · Privacy request creation accepts caller-supplied UserId — server.ts:474 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-132"></a>T-132 · Chatbot coupon tool lacks server-side discount limit — routes/chat.ts:185 | 🟡 Medium | no test method for CWE-1427 |

## Tested findings

### SQL injection

<a id="t-008"></a>
#### 🟥 T-008 · SQL injection in product search — routes/search.ts:23 · variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-06 16:22 UTC | [F-008](../assessment/appsec-assessment-juice-shop-standard.html#t-008) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 4, 10: no engine error; balanced '"', steps 6, 12: no engine error; balanced '`', steps 8, 14: no engine error; syntax break "'", steps 3, 9: engine error; syntax break '"', steps 5, 11: no engine error; syntax break '`', steps 7, 13: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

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

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-008-1a6516490c80f7b4-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; the excerpt of step 12, whose answer is withheld .

```text
Test agent's account: An unauthenticated GET to /rest/products/search?q=apple' triggers a backend SQL engine error (HTTP 500), while the balanced/escaped equivalent q=apple'' returns normally (HTTP 200), proving the q parameter is concatenated unescaped into a raw SQL statement and can break out of the LIKE clause, consistent with the UNION-based data exfiltration described in the finding.
```

**Attack · step 3** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Unbalanced single quote in q breaks SQL syntax
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 9** · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

```text
Test agent: Repeat of the same single-quote break control
Verifier's observation: engine error
```

```http
GET /rest/products/search?q=apple' HTTP/1.1

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Normal request · step 4** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Balanced double single-quote does not break syntax
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 10** · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

```text
Test agent: Repeat of the balanced single-quote control
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple'' HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Double-quote break control (non-SQL-delimiter, no error)
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

```text
Test agent: Double-quote balance control
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple"" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 7** · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
Test agent: Backtick break control (non-SQL-delimiter, no error)
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

```text
Test agent: Backtick balance control
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple`` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 11** · `GET /rest/products/search?q=apple%22` as anonymous → 200, 30 bytes

```text
Test agent: Repeat double-quote break control
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 12** · `GET /rest/products/search?q=apple%22%22` as anonymous → 200, 30 bytes

```text
Test agent: Repeat double-quote balance control
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple"" HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 13** · `GET /rest/products/search?q=apple%60` as anonymous → 200, 30 bytes

```text
Test agent: Repeat backtick break control
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 14** · `GET /rest/products/search?q=apple%60%60` as anonymous → 200, 30 bytes

```text
Test agent: Repeat backtick balance control
Verifier's observation: no engine error
```

```http
GET /rest/products/search?q=apple`` HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-008-1a6516490c80f7b4-exchanges.json`, `evidence/T-008-1a6516490c80f7b4-poc.har` · [test details](#details-t-008)

#### ▫ T-008 · SQL injection in product search — routes/search.ts:23 · variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-008](../assessment/appsec-assessment-juice-shop-standard.html#t-008) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/search.ts|CWE-89`

<a id="t-007"></a>
#### 🟥 T-007 · SQL injection in login query allows authentication bypass — routes/login.ts:34 · variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-06 16:22 UTC | [F-007](../assessment/appsec-assessment-juice-shop-standard.html#t-007) |

**What the test showed:** SQL injection through email, because only a syntax break in email makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 4, 10: no engine error; balanced '"', steps 6, 12: no engine error; balanced '`', steps 8, 14: no engine error; syntax break "'", steps 3, 9: engine error; syntax break '"', steps 5, 11: no engine error; syntax break '`', steps 7, 13: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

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

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-007-0e6a42bbccafc9e0-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Control · step 4** (balanced "'") · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com⟧'⟦'"}⟧

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Control · step 6** (balanced '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com``⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Control · step 10** (balanced "'") · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com⟧'⟦'"}⟧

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

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com``⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 3** (syntax break "'") · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
engine error: yes
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com⟧'⟦"}⟧

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error OWASP Juice Shop (Express ^4.22.1) 500 Error at Database.<anonymous> (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:185:27) at /juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:50 at new Promise (<anonymous>) at Query.run (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:12) at /juice-shop/node_modules/sequelize/lib/sequeli
[…] excerpt; full record in HAR
```

**Attack · step 5** (syntax break '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com\⟧"⟦"}⟧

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

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com`⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 9** (syntax break "'") · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
engine error: yes
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com⟧'⟦"}⟧

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error OWASP Juice Shop (Express ^4.22.1) 500 Error at Database.<anonymous> (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:185:27) at /juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:50 at new Promise (<anonymous>) at Query.run (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:12) at /juice-shop/node_modules/sequelize/lib/sequeli
[…] excerpt; full record in HAR
```

**Attack · step 11** (syntax break '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com\⟧"⟦"}⟧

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

{"password":"[credential withheld]","email":"⟦vrf0f898173@example.com`⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-007-0e6a42bbccafc9e0-exchanges.json`, `evidence/T-007-0e6a42bbccafc9e0-poc.har` · [test details](#details-t-007)

#### ▫ T-007 · SQL injection in login query allows authentication bypass — routes/login.ts:34 · variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-007](../assessment/appsec-assessment-juice-shop-standard.html#t-007) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

#### ▫ T-007 · SQL injection in login query allows authentication bypass — routes/login.ts:34 · variant variant-003

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-007](../assessment/appsec-assessment-juice-shop-standard.html#t-007) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

### NoSQL injection

<a id="t-038"></a>
#### 🟥 T-038 · NoSQL operator injection in review update — routes/updateProductReviews.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-06 16:30 UTC | [F-038](../assessment/appsec-assessment-juice-shop-standard.html#t-038) |

**What the test showed:** NoSQL injection through id, because only a syntax break in id makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '$regex', steps 6, 8: no engine error; syntax break '$regex', steps 5, 7: engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `PATCH /rest/products/reviews` | account-1 | 500, 2673 bytes |
| **6** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |
| **7** | `PATCH /rest/products/reviews` | account-1 | 500, 2669 bytes |
| **8** | `PATCH /rest/products/reviews` | account-1 | 200, 41 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-038-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, whose answer is withheld or not kept; the excerpt of step 6, whose answer is withheld or not kept; the excerpt of step 7, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept.

```text
Test agent's account: Claim: id in PATCH /rest/products/reviews is passed unsanitized as a Mongo _id operator. An unbalanced $regex value in id triggers a 500 engine error; the same operator syntax balanced returns 200, showing id is parsed as a live operator not a literal id. Not shown: a $ne:-1/multi:true payload matching multiple reviews.
```

**Attack · step 5** · `PATCH /rest/products/reviews` as account-1 → 500, 2673 bytes

```text
Test agent: Unbalanced $regex in id field (trial 1)
Verifier's observation: engine error
⟦"id":{"$regex":"(vrf0fac19369d8091d4"}⟧: Unbalanced regex operator value in id field causing engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf0fac1936",⟦"id":{"$regex":"(vrf0fac19369d8091d4"}⟧}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 6** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Balanced $regex in id field (trial 1)
Verifier's observation: no engine error
⟦"id":{"$regex":"vrf0fac19369d8091d4"}⟧: Same operator syntax with the unbalanced character removed, which succeeds
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf0fac1936",⟦"id":{"$regex":"vrf0fac19369d8091d4"}⟧}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 7** · `PATCH /rest/products/reviews` as account-1 → 500, 2669 bytes

```text
Test agent: Unbalanced $regex in id field (trial 2)
Verifier's observation: engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf0fac1936","id":{"$regex":"(vrf0fac19369d8091d4"}}

HTTP/1.1 500 Internal Server Error

[answer withheld from models; kept for the operator in the HAR file]
```

**Outcome · step 8** · `PATCH /rest/products/reviews` as account-1 → 200, 41 bytes

```text
Test agent: Balanced $regex in id field (trial 2) confirms operator evaluation
Verifier's observation: no engine error
```

```http
PATCH /rest/products/reviews HTTP/1.1

{"message":"vrf0fac1936","id":{"$regex":"vrf0fac19369d8091d4"}}

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

Cross-run key `routes/updateproductreviews.ts|CWE-943` · files: `evidence/T-038-exchanges.json`, `evidence/T-038-poc.har` · [test details](#details-t-038)

<a id="t-036"></a>
#### ⬜ T-036 · NoSQL JavaScript injection — routes/showProductReviews.ts:36

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⬜ **Not verified: not reproduced**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | clear | 2026-12-06 16:25 UTC | [F-036](../assessment/appsec-assessment-juice-shop-standard.html#t-036) |

**Why it was flagged:** the assessment's finding at `routes/showProductReviews.ts:36, CWE-943`.

**Tested:** `GET /rest/products/1/reviews`, `GET /rest/products/1%20%7C%7C%20true/reviews`, `GET /rest/products/1%20%7C%7C%20false/reviews`, `GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D378973%29/reviews`, `GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D387436%29/reviews`, `GET /rest/products/1%20%26%26%20%28387436%21%3D%3D378973%29/reviews`, `GET /rest/products/1%20%26%26%20%28387436%21%3D%3D387436%29/reviews`.

**Not tested:** other requests of this finding; no write request was sent. Not verified means these requests did not show the weakness, not that it is absent.

- **Limits:** The true and false controls answered alike in 2 declared contexts (step 4: 1 || true / 1 || false; step 13: 1 && {{predicate}}); a syntax error the target answers like an empty result is not excluded.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **5** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **6** | `GET /rest/products/1%20%7C%7C%20true/reviews` | account-1 | 200, 30 bytes |
| **7** | `GET /rest/products/1%20%7C%7C%20false/reviews` | account-1 | 200, 30 bytes |
| **8** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **9** | `GET /rest/products/1%20%7C%7C%20true/reviews` | account-1 | 200, 30 bytes |
| **10** | `GET /rest/products/1%20%7C%7C%20false/reviews` | account-1 | 200, 30 bytes |
| **14** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D378973%29/reviews` | account-1 | 200, 30 bytes |
| **16** | `GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D387436%29/reviews` | account-1 | 200, 30 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28387436%21%3D%3D378973%29/reviews` | account-1 | 200, 30 bytes |
| **18** | `GET /rest/products/1%20%26%26%20%28387436%21%3D%3D387436%29/reviews` | account-1 | 200, 30 bytes |
| **19** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **20** | `GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D378973%29/reviews` | account-1 | 200, 30 bytes |
| **21** | `GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D387436%29/reviews` | account-1 | 200, 30 bytes |
| … | 2 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-036-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 5** (baseline input) · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"9exTo4acMgzviQErM"},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"YtuYTQfRy29YgAiAL"}]}
```

**Normal request · step 8** (baseline input) · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"9exTo4acMgzviQErM"},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"YtuYTQfRy29YgAiAL"}]}
```

**Normal request · step 14** (baseline input) · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"9exTo4acMgzviQErM"},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"YtuYTQfRy29YgAiAL"}]}
```

**Normal request · step 19** (baseline input) · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"9exTo4acMgzviQErM"},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"YtuYTQfRy29YgAiAL"}]}
```

**Attack · step 15** (true condition) · `GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D378973%29/reviews` as account-1 → 200, 30 bytes

```text
Compared with the false condition in step 16: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D378973%29/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 16** (false condition) · `GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D387436%29/reviews` as account-1 → 200, 30 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D387436%29/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 17** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28387436%21%3D%3D378973%29/reviews` as account-1 → 200, 30 bytes

```text
Compared with the false condition, second form in step 18: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28387436%21%3D%3D378973%29/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 18** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28387436%21%3D%3D387436%29/reviews` as account-1 → 200, 30 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28387436%21%3D%3D387436%29/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 20** (true condition) · `GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D378973%29/reviews` as account-1 → 200, 30 bytes

```text
Compared with the false condition in step 21: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D378973%29/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 21** (false condition) · `GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D387436%29/reviews` as account-1 → 200, 30 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28378973%3D%3D%3D387436%29/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 22** (true condition, second form) · `GET /rest/products/1%20%26%26%20%28387436%21%3D%3D378973%29/reviews` as account-1 → 200, 30 bytes

```text
Compared with the false condition, second form in step 23: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%20%26%26%20%28387436%21%3D%3D378973%29/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 23** (false condition, second form) · `GET /rest/products/1%20%26%26%20%28387436%21%3D%3D387436%29/reviews` as account-1 → 200, 30 bytes

```text
Compared with the normal request in step 5: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%20%26%26%20%28387436%21%3D%3D387436%29/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 6** · `GET /rest/products/1%20%7C%7C%20true/reviews` as account-1 → 200, 30 bytes

```http
GET /rest/products/1%20%7C%7C%20true/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 7** · `GET /rest/products/1%20%7C%7C%20false/reviews` as account-1 → 200, 30 bytes

```http
GET /rest/products/1%20%7C%7C%20false/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 9** · `GET /rest/products/1%20%7C%7C%20true/reviews` as account-1 → 200, 30 bytes

```http
GET /rest/products/1%20%7C%7C%20true/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 10** · `GET /rest/products/1%20%7C%7C%20false/reviews` as account-1 → 200, 30 bytes

```http
GET /rest/products/1%20%7C%7C%20false/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

Cross-run key `routes/showproductreviews.ts|CWE-943` · files: `evidence/T-036-exchanges.json`, `evidence/T-036-poc.har` · [test details](#details-t-036)

<a id="t-037"></a>
#### 🟨 T-037 · NoSQL $where injection in order tracking — routes/trackOrder.ts:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | needs-attention | 2026-12-06 16:29 UTC | [F-037](../assessment/appsec-assessment-juice-shop-standard.html#t-037) |

**Why not confirmed:** Prerequisite not met: the target did not show that The reflectedXssChallenge is disabled, so trackOrder.ts strips non-word characters from id instead of only truncating to 60 chars, preventing the $where injection payload from reaching the backend intact.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/track-order/1` | account-1 | 200, 45 bytes |
| **6** | `GET /rest/track-order/1` | anonymous | 200, 45 bytes |
| **7** | `GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D414503%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 59 bytes |
| **8** | `GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D420192%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 59 bytes |
| **9** | `GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D414503%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 59 bytes |
| **10** | `GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D420192%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 59 bytes |
| **11** | `GET /rest/track-order/1` | anonymous | 200, 45 bytes |
| **12** | `GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D414503%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 59 bytes |
| **13** | `GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D420192%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 59 bytes |
| **14** | `GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D414503%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 59 bytes |
| **15** | `GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D420192%29%20%26%26%20%271%27%3D%3…` | anonymous | 200, 59 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-037-f960be00ee5973d2-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 6** (baseline input) · `GET /rest/track-order/1` as anonymous → 200, 45 bytes

```http
GET /rest/track-order/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1"}]}
```

**Normal request · step 11** (baseline input) · `GET /rest/track-order/1` as anonymous → 200, 45 bytes

```http
GET /rest/track-order/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"1"}]}
```

**Attack · step 7** (true condition) · `GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D414503%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 59 bytes

```text
Compared with the false condition in step 8: same status 200; /data/0/orderId has "141450342019211" there and "141450341450311" here; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D414503%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"141450341450311"}]}
```

**Attack · step 8** (false condition) · `GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D420192%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 59 bytes

```text
Compared with the normal request in step 6: same status 200; /data/0/orderId has "1" there and "141450342019211" here.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D420192%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"141450342019211"}]}
```

**Attack · step 9** (true condition, second form) · `GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D414503%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 59 bytes

```text
Compared with the false condition, second form in step 10: same status 200; /data/0/orderId has "142019242019211" there and "142019241450311" here; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D414503%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"142019241450311"}]}
```

**Attack · step 10** (false condition, second form) · `GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D420192%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 59 bytes

```text
Compared with the normal request in step 6: same status 200; /data/0/orderId has "1" there and "142019242019211" here.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D420192%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"142019242019211"}]}
```

**Attack · step 12** (true condition) · `GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D414503%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 59 bytes

```text
Compared with the false condition in step 13: same status 200; /data/0/orderId has "141450342019211" there and "141450341450311" here; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D414503%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"141450341450311"}]}
```

**Attack · step 13** (false condition) · `GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D420192%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 59 bytes

```text
Compared with the normal request in step 6: same status 200; /data/0/orderId has "1" there and "141450342019211" here.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28414503%3D%3D%3D420192%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"141450342019211"}]}
```

**Attack · step 14** (true condition, second form) · `GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D414503%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 59 bytes

```text
Compared with the false condition, second form in step 15: same status 200; /data/0/orderId has "142019242019211" there and "142019241450311" here; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D414503%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"142019241450311"}]}
```

**Attack · step 15** (false condition, second form) · `GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D420192%29%20%26%26%20%271%27%3D%3…` as anonymous → 200, 59 bytes

```text
Compared with the normal request in step 6: same status 200; /data/0/orderId has "1" there and "142019242019211" here.
```

```http
GET /rest/track-order/1%27%20%26%26%20%28420192%21%3D%3D420192%29%20%26%26%20%271%27%3D%3D%271 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"142019242019211"}]}
```

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-037-f960be00ee5973d2-poc.har` · [test details](#details-t-037)

<a id="t-099"></a>
#### 🟨 T-099 · NoSQL operator injection — routes/likeProductReviews.ts:35

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-06 16:34 UTC | [F-099](../assessment/appsec-assessment-juice-shop-standard.html#t-099) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 13, where control 'baseline #1' got no answer.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **7** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **8** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **9** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **10** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-099-6992516d42eee63a-poc.har`.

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

{"id":{"$regex":"⟦(vrf041c7712de224e1a⟧"}}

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

{"id":{"$regex":"⟦vrf041c7712de224e1a⟧"}}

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

{"id":{"$regex":"⟦(vrf041c7712de224e1a⟧"}}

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

{"id":{"$regex":"⟦vrf041c7712de224e1a⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-099-6992516d42eee63a-poc.har` · [test details](#details-t-099)

### Code injection

<a id="t-009"></a>
#### 🟨 T-009 · Server-side eval of stored username in profile — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🔴 Critical, unchanged | CWE-95 · injection | clear | 2026-12-06 16:38 UTC | [F-009](../assessment/appsec-assessment-juice-shop-standard.html#t-009) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 25, where control 'baseline #1' got HTTP 500: the template does not form a valid statement there.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **7** | `POST /profile` | account-1 | 500, 2460 bytes |
| 8 | `POST /profile` | account-1 | 500, 2460 bytes |
| 9 | `POST /profile` | account-1 | 500, 2460 bytes |
| 10 | `POST /profile` | account-1 | 500, 2460 bytes |
| 11 | `POST /profile` | account-1 | 500, 2460 bytes |
| 12 | `POST /profile` | account-1 | 500, 2460 bytes |
| 13 | `POST /profile` | account-1 | 500, 2460 bytes |
| 14 | `POST /profile` | account-1 | 500, 2460 bytes |
| 15 | `POST /profile` | account-1 | 500, 2460 bytes |
| 16 | `POST /profile` | account-1 | 500, 2460 bytes |
| 17 | `POST /profile` | account-1 | 500, 2460 bytes |
| 18 | `POST /profile` | account-1 | 500, 2460 bytes |
| 19 | `POST /profile` | account-1 | 500, 2460 bytes |
| 20 | `POST /profile` | account-1 | 500, 2460 bytes |
| 21 | `POST /profile` | account-1 | 500, 2460 bytes |
| … | 3 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-009-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 25** (baseline input) · `POST /profile` as account-1 → 500, 2460 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrf49988214_baseline⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…]^4.22.1)</h1>
      <h2><em>500</em> Error: Blocked illegal activity by ::ffff:127.0.0.1</h2>
      ⟦<ul id="stacktrace"><li> &nbsp; &nbsp;at /juice-shop/build/routes/updateUserProfile.js:54:18</li><li> &nbsp; &nbsp;at /juice-shop/build/lib/utils.js:275:26</li><li> &nbsp; &nbsp;at Layer.handle [as handle_request] (/juice-shop/node_modules/express/lib/router/layer.js:95:5)</li><li> &nbsp; &nbsp;at⟧ next (/juice-shop/node_modules/express/lib/router/route.js:149:13)</li><li> &nbsp; &nbsp;at Route.dispatch (/juice-shop/node_modules/express/lib/router/route.js:119:3)</li><li> &nbsp; &nbsp;at Layer.handle [as handle_request] (/juice-shop/node_modules/express/lib/router/layer.js:95:5)</li><li> &nbsp; &nbsp;at /juice-shop/node_modules/express/lib/router/index.js:284:15</li><li> &nbsp; &nbsp;at router.process_params (/juice-shop/node_modules/express/lib/router/index.js:346:12)</li><li> &nbsp; &nbsp;at next (/juice-shop/node_modules/express/lib/router/index.js:280:10)</li><li> &nbsp; &nbsp;at /jui
[…] excerpt; full record in HAR
```

**Step 7** · `POST /profile` as account-1 → 500, 2460 bytes

```text
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/json

⟦{⟧"username":"⟦vrf49988214_baseline${⟧"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error: Blocked illegal activity by ::ffff:127.0.0.1 OWASP Juice Shop (Express ^4.22.1) 500 Error: Blocked illegal activity by ::ffff:127.0.0.1 at /juice-shop/build/routes/updateUserProfile.js:54:18 at /juice-shop/build/lib/utils.js:275:26 at Layer.handle [as handle_request] (/juice-shop/node_modules/express/lib/router/layer.js:95:5) at next (/juice-shop/node_modules/express/lib/route
[…] excerpt; full record in HAR
```

**Step 27** · `GET /profile` as account-1 → 500, 1041 bytes

```http
GET /profile HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

[…]r: Blocked illegal activity by ::ffff:127.0.0.1</h2>
      <ul id="stacktrace"><li> &nbsp; &nbsp;at ⟦/juice-shop/build/routes/userProfile.js:69:18</li></ul>⟧
    </div>
  </body>
</html>
```

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-009-poc.har` · [test details](#details-t-009)

<a id="t-053"></a>
#### 🟨 T-053 · Order lines evaluated by notevil in vm context — routes/b2bOrder.ts:23

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-94 · injection | needs-attention | 2026-12-06 16:41 UTC | [F-053](../assessment/appsec-assessment-juice-shop-standard.html#t-053) |

**Why not confirmed:** No proof: the test ran, but no syntax break raised a database error.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **5** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **6** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **7** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **8** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **9** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **10** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **11** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **12** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **13** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **14** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **15** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **16** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **17** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **18** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| … | 1 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-053-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Control · step 5** (balanced '${') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1$⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"841aa8f6bb9aeae86f2ec9cb7cc3f4c4","paymentDue":"2026-12-20T16:39:04.785Z"}
```

**Control · step 7** (balanced '{{') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1{"}⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"41248ae3d6dfc8c7eca4ca4f4500b0e8","paymentDue":"2026-12-20T16:39:05.186Z"}
```

**Control · step 9** (balanced '&lt;%') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1<⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"41248ae3d6dfc8c7eca4ca4f4500b0e8","paymentDue":"2026-12-20T16:39:05.586Z"}
```

**Control · step 11** (balanced '#{') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1#⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"41248ae3d6dfc8c7eca4ca4f4500b0e8","paymentDue":"2026-12-20T16:39:05.986Z"}
```

**Control · step 13** (balanced '${') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1$⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"406e266116e9478cfef245fbfb702f98","paymentDue":"2026-12-20T16:39:06.385Z"}
```

**Control · step 15** (balanced '{{') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1{"}⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"406e266116e9478cfef245fbfb702f98","paymentDue":"2026-12-20T16:39:06.786Z"}
```

**Control · step 17** (balanced '&lt;%') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1<⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"773b9efc606376b20e06c2cf5348a205","paymentDue":"2026-12-20T16:39:07.185Z"}
```

**Control · step 19** (balanced '#{') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1#⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"773b9efc606376b20e06c2cf5348a205","paymentDue":"2026-12-20T16:39:07.585Z"}
```

**Attack · step 4** (syntax break '${') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1${⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"841aa8f6bb9aeae86f2ec9cb7cc3f4c4","paymentDue":"2026-12-20T16:39:04.585Z"}
```

**Attack · step 6** (syntax break '{{') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1{{⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"841aa8f6bb9aeae86f2ec9cb7cc3f4c4","paymentDue":"2026-12-20T16:39:04.985Z"}
```

**Attack · step 8** (syntax break '&lt;%') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1<%⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"41248ae3d6dfc8c7eca4ca4f4500b0e8","paymentDue":"2026-12-20T16:39:05.385Z"}
```

**Attack · step 10** (syntax break '#{') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1#{⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"41248ae3d6dfc8c7eca4ca4f4500b0e8","paymentDue":"2026-12-20T16:39:05.786Z"}
```

**Attack · step 12** (syntax break '${') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1${⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"406e266116e9478cfef245fbfb702f98","paymentDue":"2026-12-20T16:39:06.185Z"}
```

**Attack · step 14** (syntax break '{{') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1{{⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"406e266116e9478cfef245fbfb702f98","paymentDue":"2026-12-20T16:39:06.586Z"}
```

**Attack · step 16** (syntax break '&lt;%') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1<%⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"406e266116e9478cfef245fbfb702f98","paymentDue":"2026-12-20T16:39:06.986Z"}
```

**Attack · step 18** (syntax break '#{') · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrf78b91d3e","orderLinesData":"⟦1+1#{⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrf78b91d3e","orderNo":"773b9efc606376b20e06c2cf5348a205","paymentDue":"2026-12-20T16:39:07.386Z"}
```

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-053-poc.har` · [test details](#details-t-053)

### Access control

<a id="t-034"></a>
#### 🟨 T-034 · Product update endpoint has authorization guard disabled — server.ts:538

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🔴 Critical, unchanged | CWE-306 · access control | needs-attention | 2026-12-06 16:44 UTC | [F-034](../assessment/appsec-assessment-juice-shop-standard.html#t-034) |

**Why not confirmed:** Agent's assessment: Source shows the guard for PUT /api/Products/:id is commented out in server.ts (step 8), while POST has isAuthorized and DELETE has denyAll.

Cross-run key `server.ts|CWE-306` · [test details](#details-t-034)

<a id="t-001"></a>
#### 🟨 T-001 · Systemic IDOR Missing Ownership Checks

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🔴 Critical, unchanged | CWE-639 · access control | needs-attention | 2026-12-06 16:49 UTC | [F-001](../assessment/appsec-assessment-juice-shop-standard.html#t-001) |

**Why not confirmed:** No proof: only account-1 sent requests; the comparison with another account is missing.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-001-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 6, which is not an exact quote from its recorded answer.

```text
Test agent's account: Source code shows the checkout handler trusts req.body.UserId for wallet credit/debit instead of the session identity, which would let one account alter another's wallet balance. The plan for proving this cross-identity was accepted and the target basket (id 1, owned by account-1) was confirmed to exist, but no cross-identity checkout write or wallet-balance comparison was actually sent within th…
```

**Normal request · step 6** · `GET /rest/basket/1` as account-1 → 200, 1994 bytes

```text
Test agent: account-1 reads its own basket (id 1), confirming ownership (UserId:1) to use as the target resource for the planned cr…
```

```http
GET /rest/basket/1 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

Cross-run key `routes/order.ts|CWE-639` · files: `evidence/T-001-poc.har` · [test details](#details-t-001)

<a id="t-005"></a>
#### 🟨 T-005 · Missing object ownership checks on basket, address and order routes · variant variant-003

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-639 · access control | stopped | 2026-12-06 16:51 UTC | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Limit reached: the run's time limit; raise it with --max-duration.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| 3 | `GET /rest/basket/1` | account-2 | 200, 1994 bytes |
| 4 | `GET /rest/basket/1` | anonymous | 401, 972 bytes |
| 5 | `GET /rest/basket/2` | account-2 | 200, 793 bytes |
| 6 | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| 8 | `GET /rest/basket` | account-1 | 500, 2425 bytes |

Cross-run key `routes/basket.ts|CWE-639` · files: `evidence/T-005-5dfffc4b5cb9a123-poc.har` · [test details](#details-t-005)

#### ▫ T-005 · Missing object ownership checks on basket, address and order routes · variant variant-006

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-639 · access control | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Limit reached before this finding: the run's time limit; raise it with --max-duration.

Cross-run key `routes/basket.ts|CWE-639`

#### ▫ T-005 · Missing object ownership checks on basket, address and order routes · variant variant-001

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-639 · access control | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Limit reached before this finding: the run's time limit; raise it with --max-duration.

Cross-run key `routes/basket.ts|CWE-639`

#### ▫ T-005 · Missing object ownership checks on basket, address and order routes · variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-639 · access control | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Limit reached before this finding: the run's time limit; raise it with --max-duration.

Cross-run key `routes/basket.ts|CWE-639`

#### ▫ T-005 · Missing object ownership checks on basket, address and order routes · variant variant-004

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-639 · access control | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Limit reached before this finding: the run's time limit; raise it with --max-duration.

Cross-run key `routes/basket.ts|CWE-639`

#### ▫ T-005 · Missing object ownership checks on basket, address and order routes · variant variant-005

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-639 · access control | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Limit reached before this finding: the run's time limit; raise it with --max-duration.

Cross-run key `routes/basket.ts|CWE-639`

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-008"></a>
<details>
<summary>T-008 · variant variant-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/products/search
  hypothesis: q is concatenated unescaped into a SQL LIKE clause; a single quote breaks query syntax while an escaped/balanced
    quote does not.
```

**Test agent's explanation** (not proof)

```text
The error-probe controls demonstrate that an unescaped single quote in the q parameter breaks the backend SQL query (engine_error=true, status 500) while a balanced/escaped double-quote variant of the same input does not, and this split was stable across two repeated runs. Double-quote and backtick characters, which are not the SQL string delimiter used in the query, caused no error in either break or balance form, confirming the single quote specifically terminates the LIKE string literal built by concatenation at routes/search.ts:23, consistent with the absent-at-sink mitigation noted in source.
```

**Other observations** (not verified)

```text
Single-quote break consistently produced a 500/engine_error across two repeats (steps 3 and 9), its balanced counterpart (apple'') consistently returned 200 (steps 4 and 10), demonstrating the classic SQL syntax-break/no-break split required for injection confirmation.
Double-quote and backtick probes never produced an engine error, consistent with SQLite using single quotes as the string delimiter in this query, so they serve as negative controls supporting that the single-quote effect is due to breaking out of the LIKE string literal, not generic parser noise.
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
<summary>T-008 · variant variant-002: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>

<a id="details-t-007"></a>
<details>
<summary>T-007 · variant variant-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/user/login
  hypothesis: The email field in POST /rest/user/login is concatenated into a raw SQL WHERE clause without escaping;
    a control-character probe should reveal a syntax break.
```

**Test agent's explanation** (not proof)

```text
The error_probe control-character test on the email field of POST /rest/user/login shows that a single quote reliably produces a backend SQL engine error (status 500, engine_error true) while its balanced/escaped counterpart (two quotes) and other unbalanced metacharacters (double-quote, backtick) return the normal 401. This asymmetry, reproduced twice, demonstrates that the unbalanced single quote breaks out of a SQL string literal in the login query at routes/login.ts:34, confirming the raw-interpolation SQL injection as described in the finding. The Verifier's generated controls (steps 3-14) show a stable split: ' alone -> 500 engine error (twice), '' -> 401 (twice), and the other characters (", `, their doubled forms) -> 401 consistently, isolating the single-quote as the syntax-breaking character matching the described sink.
```

**Other observations** (not verified)

```text
The control-character probe confirms a SQL syntax break specifically from an unescaped single quote in the email field, consistent with string concatenation into a SQL WHERE clause at routes/login.ts:34.
Full authentication-bypass artifact (JWT) was not independently obtained in this run; proof rests on the confirmed engine-level injection primitive via the error_probe control set.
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
<summary>T-007 · variant variant-002: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>

<details>
<summary>T-007 · variant variant-003: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>

<a id="details-t-038"></a>
<details>
<summary>T-038: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/reviews
  hypothesis: The id field in PATCH /rest/products/reviews is used directly as a MongoDB _id filter without sanitization,
    so an operator object like {"$ne":-1} matches all reviews instead of none, proving NoSQL operator injection.
```

**Test agent's explanation** (not proof)

```text
The id field of PATCH /rest/products/reviews is passed unsanitized into MongoDB as the _id filter (routes/updateProductReviews.ts:18), allowing operator injection. The control-character probe showed an unbalanced $regex operator value in the id field caused a backend engine error (status 500) consistently across two trials (steps 5 and 7), while the balanced counterpart with the same operator syntax executed successfully (status 200) across two trials (steps 6 and 8). This confirms the id value is interpreted as a raw MongoDB query operator rather than a literal id, proving NoSQL operator injection into the _id filter used with multi:true as described in the finding.
```

**Other observations** (not verified)

```text
Engine error only appears with the unbalanced regex delimiter, confirming direct interpretation of the id field as a MongoDB operator expression.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Needs-attention after 2 of 2 correction rounds and 3 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Repeated issues without improvement; correction loop stopped.

Open issues:
- The title and rationale claim operator injection into an _id filter with multi:true, but the evidence only shows that an unbalanced $regex gives 500 and a balanced one gives 200.
- All four response bodies are withheld.
- The quotes cover only steps 5 and 6.
- The comparison says the only difference is one character (the open paren).
```

</details>

<a id="details-t-036"></a>
<details>
<summary>T-036: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/products/:id/reviews
  hypothesis: The id path param is concatenated unsanitized into a MongoDB $where JS expression when the noSqlCommandChallenge
    flag is active (bypassing Number() coercion); injecting '|| true' should return all reviews (not just product
    1's) while '|| false' returns none, proving injection.
- step: 13
  path: /rest/products/:id/reviews
  hypothesis: The id path param is spliced into a MongoDB $where JS predicate; using js_predicate_template with
    the baseline id and an injected boolean predicate should confirm server-side JS evaluation when the challenge
    truncation path is active.
```

**Test agent's explanation** (not proof)

```text
Source confirms the $where injection sink exists only when the noSqlCommandChallenge flag is active (bypassing Number() coercion); otherwise id is coerced with Number(), neutralizing any injected JS. Two independent boolean-injection experiments (||true/||false and a js_predicate_template with distinct true/false predicates) both show that injected non-numeric id values produce an identical empty result set regardless of whether the predicate is true or false, while a plain numeric id returns real data. This is the signature of Number() coercion (NaN matches nothing) rather than string concatenation into a $where JS expression, where a true predicate would return matching reviews. The true and false controls do not split into two classes as required for confirmation; the vulnerable code path is not active in this runtime configuration.
```

**Other observations** (not verified)

```text
Baseline numeric id=1 returns 369 bytes of real review data (steps 5,8,14,19).
All non-numeric injected id variants (true and false predicates alike) return an identical empty data array of 30 bytes (steps 6,7,9,10,15-18,20-23), consistent with Number(id) coercion producing NaN rather than the vulnerable $where string-concatenation path being active.
No distinct true/false response classes were observed, so the behavioural-difference proof required for this finding does not hold under the current configuration.
Runtime prerequisite The vulnerable truncation code path (noSqlCommandChallenge flag active, bypassing Number() coercion) is active for this id param, which would let 'this.product == 1 || true' return all reviews instead of none: observed (recorded steps [6, 9]).
Experiment without proof: the true predicates produced an empty observation; choose a signal present when the condition holds
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). Injected '1 || true' into id path param returned empty result set, identical to '1 || false', rather than all reviews — inconsistent with string-concatenated $where JS execution where a true predicate should match broadly.
QA interpretation from review 1. Step 16 (observed). js_predicate_template true predicate (378973===378973) and false predicate (378973===387436) both returned identical empty results across two independent trials, matching the signature of Number() coercion (NaN) rather than JS evaluation of the injected predicate.
QA interpretation from review 1. Step 8 (observed). Baseline numeric id '1' consistently returns real review data (369-byte body with two reviews), confirming the route and query path work correctly for legitimate numeric input, contrasting with the empty-set behavior under injected non-numeric ids.
QA interpretation from review 1. Step 26 (open). check_prerequisite only echoed back the already-observed empty-result text without independently verifying whether the noSqlCommandChallenge flag is active in this runtime; the proposed verdict relies on behavioral inference (NaN-coercion signature) rather than a direct read of the active challenge-flag state.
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
- step: 5
  path: /rest/track-order/{id}
  hypothesis: The id parameter is concatenated unsanitized into a MongoDB $where JS predicate, allowing injection
    that alters which orders are returned when the XSS challenge (which disables stripping) is active.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the true and false controls answer differently, so this is no negative result (experiment of step 5). Agent's claim: The boolean experiment's true/false control pairs (steps 6-15) sent payloads containing quotes, parentheses, &&, and == operators into the id path parameter. The echoed orderId values in the responses (steps 7-10, e.g. "141450341450311" and "141450342019211") show every non-word character (', (, ), &, =, space) was stripped from the input before being reflected, which is the signature of the sanitizing branch (reflectedXssChallenge disabled), not the vulnerable truncation-only branch the finding requires. Consequently the injected predicate never reached the $where expression intact: the true and false control pairs produced different echoed strings only because the surviving digits differed, not because a boolean predicate was evaluated server-side by the backend. The experiment tool itself reported 'proof missing' because complementary true predicates did not yield matching observations (step 16), and check_prerequisite (step 20) found no evidence the truncation-only (vulnerable) branch was active. Under the currently running configuration, the code path described by the finding (truncate-only, allowing $where predicate manipulation) is not reachable, and no behavioural difference proving injection could be produced.
```

**Other observations** (not verified)

```text
Non-word characters (quotes, parentheses, &&, ==) are stripped from the id parameter before being reflected, consistent with the reflectedXssChallenge-disabled sanitizing branch, not the vulnerable truncation-only branch the finding requires.
The boolean injection experiment's generated true/false control pairs did not produce matching observations within each class, indicating the predicate was never evaluated as injected JavaScript by the backend.
Prerequisite read: GET /rest/track-order/1, a request this finding's test needed but the assessment does not name (VER-047).
Runtime prerequisite The reflectedXssChallenge is disabled, so trackOrder.ts strips non-word characters from id instead of only truncating to 60 chars, preventing the $where injection payload from reaching the backend intact: not-observed (recorded steps [7, 8]).
Experiment without proof: the complementary true predicates did not produce the same observation
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 7 (observed). Payload with quotes/parens/operators echoed back as orderId containing only the word-characters from the input, consistent with the sanitizing (non-word-strip) branch being active rather than the vulnerable truncation branch.
QA interpretation from review 1. Step 16 (open). Proof declared missing because complementary true predicates didn't yield equal results; attributed to missing order-id prerequisite, but the stripped-character pattern suggests the sanitizing branch may be the real cause, which was not tested or ruled out.
QA interpretation from review 2. Step 16 (observed). The experiment tool reported proof 'missing' for the boolean injection test because complementary true-predicate variants (steps 6-15) produced different, non-matching echoed orderId values, indicating the injected JS predicate was not evaluated by the backend as intended.
QA interpretation from review 2. Step 20 (open). check_prerequisite on the condition that reflectedXssChallenge is disabled (so stripping, not truncation, is active) returned 'not-observed' against the step 7/8 evidence, leaving the active-configuration question unresolved rather than confirmed either way.
QA interpretation from review 2. Step 21 (open). submit_verdict failed schema validation and no corrected resubmission is present in the transcript, so no valid, code-checked verdict was recorded for this variant.

The only submit_verdict call (step 21) failed schema validation (identities_used contained null) and was never resubmitted. The subsequent proof_feedback (step 22) explicitly rejected citing step 1 (read_source) in proof_steps, stating only answered experiment requests (steps 6-15) qualify, and reported 'insufficient' with remaining_steps:1. No corrected submit_verdict call appears in the transcript, so proposed.proof.checked remains false and no code-checked verdict was ever recorded for this variant.
Follow-up question: Was a corrected submit_verdict issued that cites only answered request steps (6-15, matching the proof_contract citation rule), and did it pass validation and proof_checked?

The rationale asserts the sanitizing (non-word-stripping) branch was active, based on stripped characters in echoed orderId values, and uses this to conclude the vulnerable branch was unreachable. But check_prerequisite (step 20), run against that exact condition, returned 'not-observed' - it did not confirm the sanitizing branch was active. The rationale nonetheless states check_prerequisite 'found no evidence that the truncation-only branch was active', which overstates the tool's actual non-confirmation result as if it confirmed the opposite.
Follow-up question: Given check_prerequisite returned 'not-observed' rather than confirming the sanitizing branch, can the verdict state the active-configuration question remains unresolved rather than asserting that branch was confirmed active?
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

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /rest/products/reviews
  hypothesis: Control-character probe to check for NoSQL engine error handling on the id field before testing operator
    injection.
- step: 12
  path: /rest/products/reviews
  hypothesis: The id field in POST /rest/products/reviews is passed unchanged into a MongoDB _id predicate; an operator
    object like {"$ne":-1} matches an existing review (no _id equals -1) and succeeds, while a non-matching literal
    id returns not found, producing a different outcome.
```

**Test agent's explanation** (not proof)

```text
The route routes/likeProductReviews.ts:35 reads req.body.id directly and uses it unchanged as the MongoDB _id predicate in findOne/update, which is consistent with the described NoSQL operator-injection hypothesis. However, the required proof method (behavioural-difference boolean controls) could not be executed within the run's write-marking constraint: the id field has no structural room to also carry the required vrf041c7712 marker without altering the _id predicate itself, and the handler ignores any sibling JSON keys, so a marker-carrying sibling field would not satisfy VER-014 for the write's actual effect. The control-character probe (steps 7-10) did not raise a distinguishable engine error either. The accepted boolean plan's controls (step 12) were refused at step 13 because the baseline control body {"id":"<real _id>"} does not contain the marker anywhere reachable by the route logic. No data-altering write could be sent that both proves the operator-injection claim and complies with the marker requirement, so the finding cannot be confirmed or ruled out with the available proof mechanism.
```

**Other observations** (not verified)

```text
Source at routes/likeProductReviews.ts:19-26 shows req.body.id passed unchanged into db.reviewsCollection.findOne({_id: id}), matching the finding's description.
Control-character probe ($regex break/balance) returned 400/404 without a distinguishable engine_error signal (steps 7-10).
The accepted boolean plan's baseline control was refused by VER-014 because the id field, which must carry the test predicate, has no room to also carry the run's required write marker, and the route does not read any other body field that could carry it.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 13, where control 'baseline #1' got no answer
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). A malformed $regex object produced HTTP 400, while a balanced $regex object (step 8) produced HTTP 404, showing the object reaches the MongoDB query engine rather than being rejected outright as an invalid id type.
QA interpretation from review 1. Step 13 (open). The first control send, using the real review _id inside an $in operator, was refused by the write-marker policy because the body cannot carry both the exact match value and the tracking marker, leaving the multi-document-match hypothesis untested.
QA interpretation from review 2. Step 1 (observed). Source confirms req.body.id is used unchanged as the _id predicate in both findOne and update calls, consistent with the operator-injection hypothesis at the code level.
QA interpretation from review 2. Step 6 (observed). Control-character probe was correctly run before the boolean plan per VER-054, but no engine-level error was distinguishable (steps 7-10 all returned ordinary 400/404 without a detectable backend error signature).
QA interpretation from review 2. Step 12 (observed). A valid boolean control plan (positive/negative $in operators against the real _id) was accepted, but could not be executed because the write-marker requirement (VER-014) has no field to occupy without altering the _id predicate under test.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-009"></a>
<details>
<summary>T-009: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 6
  path: /profile
  hypothesis: 'Stored username field reaches eval() server-side via a #{...} pattern; probing for control-character/engine-error
    behavior on this input before constructing the full proof.'
- step: 24
  path: /profile
  hypothesis: 'Stored username field reaches eval() server-side via a #{...} pattern; a #{expression} value should
    cause GET /profile to render the evaluated arithmetic result as the username, proving code evaluation.'
```

**Test agent's explanation** (not proof)

```text
All POST and GET /profile requests as account-1 (steps 7-22, 25, 27) returned HTTP 500 with body 'Blocked illegal activity by ...'. Per the evidenced source (routes/userProfile.ts:34-38 and routes/updateUserProfile.ts:17-21), this exact error string is emitted only when security.authenticatedUsers.get(req.cookies.token) returns falsy or the UserModel lookup fails — i.e. when the session/auth check fails, a code path entirely before the eval sink at line 65 is ever reached. No request in this run produced a response that got past that authentication gate, so the eval sink (routes/userProfile.ts:65) was never actually exercised. The control-character probe (steps 7-22) also showed no engine_error signal, and the expression_template experiment's baseline control itself failed with the same pre-auth 500 (step 25), meaning the generated controls never reached the branch under test either. This is a session/identity issue in the test harness, not evidence that confirms or refutes the eval injection: the finding remains unproven in either direction given the available budget (1 remaining decision, 1 remaining request action) prevents further diagnosis of the account-1 session validity.
```

**Other observations** (not verified)

```text
All /profile requests by account-1 returned the generic pre-auth 'Blocked illegal activity' 500, per source only emitted when the session-cookie lookup or user lookup fails, meaning the eval branch at userProfile.ts:65 was never reached in this run.
The control-character error probe (steps 7-22) showed engine_error:false throughout, consistent with requests failing before the eval sink rather than any syntax-breaking behavior at the sink.
Budget was exhausted (1 decision, 1 request action remaining) before an independent check of account-1 session validity (e.g., confirming cookie validity via a simple authenticated GET) could be performed, as requested by qa_feedback.
Prerequisite read: GET /profile, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 25, where control 'baseline #1' got HTTP 500: the template does not form a valid statement there
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 25 (observed). Baseline POST /profile with a plain username (no eval payload) returned HTTP 500 'Blocked illegal activity', matching the source-level guard for missing/invalid session or user lookup failure, not an eval-related failure.
QA interpretation from review 1. Step 27 (observed). GET /profile for account-1 also returned HTTP 500 with the same body, consistent across both routes and suggesting a session/account state issue rather than payload-dependent behavior.
QA interpretation from review 1. Step 23 (open). Control-character probe (steps 7-22) found no distinguishing engine-error signal, leaving open whether the eval sink is reachable at all under the current session state.
QA interpretation from review 1. Step 26 (open). Boolean expression_template experiment could not proceed past the failed baseline control, so no arithmetic-based confirmation or refutation of the eval sink was obtained.
QA interpretation from review 2. Step 27 (observed). Every POST/GET /profile call for account-1, including the unmodified baseline username, returned HTTP 500 'Blocked illegal activity', which per source (routes/userProfile.ts:34-38) fires only on a failed auth-cookie lookup or missing UserModel row — a point strictly before the eval branch at line 65. This establishes that no request in this run reached the eval sink, so the eval injection was neither confirmed nor refuted.
QA interpretation from review 2. Step 26 (open). The expression_template experiment's own baseline control failed with the same pre-auth 500, meaning the designed arithmetic-proof mechanism never got a chance to exercise the sink; whether account-1's session/cookie was itself invalid (a harness/identity issue) versus some other blocking condition remains unresolved and was already raised as a question in the prior feedback round.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-053"></a>
<details>
<summary>T-053: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /b2b/v2/orders
  hypothesis: orderLinesData is passed to notevil eval in vm context; a control-character probe should reveal a
    backend engine error distinguishing syntax-breaking input from balanced input if code evaluation occurs
```

**Test agent's explanation** (not proof)

```text
The source confirms body.orderLinesData is passed to notevil's eval inside a vm.runInContext call, but this sink is gated behind utils.isChallengeEnabled(challenges.rceChallenge/rceOccupyChallenge) feature flags (routes/b2bOrder.ts:18). The control-character error-probe plan (plan step 3) was executed with two full rounds of all four syntax-breaking/balanced pairs (steps 4-19) as account-1 against /b2b/v2/orders with the finding's marker in cid. Every single control -- both the syntax-breaking variants (${, {{, <%, #{) and their balanced counterparts -- returned an identical HTTP 200 with engine_error:false and near-identical low elapsed_ms (3-5ms). No distinguishable response class emerged between break and balance inputs, which is the signature expected either when the sink is not reached at all (the feature flags are disabled, so the route falls through to the else branch that just returns cid/orderNo/paymentDue without ever touching vm/notevil) or when notevil swallows the given metacharacters without raising a distinguishable backend error. A direct runtime check of this feature-flag prerequisite (check_prerequisite at step 21) could not be answered because response bodies are withheld in this harness, so I could not confirm via body content whether the else-branch (flags disabled) or the try-branch (flags enabled, sink live) was taken. A follow-up timing-based probe (infinite loop payload vs trivial baseline, comparing elapsed_ms/status for the vm timeout's 503 signature) was proposed to resolve this ambiguity using only status/timing (available even with withheld bodies), but the tool rejected it because a timing plan's 'fixed' json cannot be combined with self-chosen baseline/positive values -- the timing-kind plan schema requires the declared positive/baseline literals and does not support the finding's required 'cid' marker fixed-field alongside them. With the remaining budget (5 decisions) too small to safely redesign and execute a new multi-step plan, no further experiment was run. The evidence collected does not show a reachable code-evaluation sink: no response differentiated true/false/engine-error across two full control rounds, and the prerequisite for the vm/eval sink being active could not be verified. Per the rule that a missing prerequisite remains open and a lack of distinguishing behavior is not proof of a negative either, this is appropriately reported as inconclusive rather than confirmed or not-reproducible.
```

**Other observations** (not verified)

```text
routes/b2bOrder.ts gates the notevil/vm sink behind isChallengeEnabled(rceChallenge) / isChallengeEnabled(rceOccupyChallenge) feature flags, meaning the sink may not be reachable in this deployment configuration
All 16 error-probe controls (two full rounds of 4 syntax-breaking/balanced pairs) returned identical 200/engine_error:false/low-latency responses, giving no basis to distinguish sink-reached-with-error from sink-not-reached
A timing-based follow-up to resolve the feature-flag prerequisite via the vm timeout's distinct 503/elapsed_ms signature could not be planned because the timing-kind schema disallows combining self-chosen baseline/positive values with the finding's required marker in fixed
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 20 (observed). Boolean error-probe experiment across four syntax-breaking metacharacter families (${, {{, <%, #{) versus their balanced counterparts, repeated twice, showed identical status 200 / no engine_error for all variants, establishing no distinguishable response difference from these specific probes.
QA interpretation from review 1. Step 21 (open). check_prerequisite attempt to confirm the rceChallenge/rceOccupyChallenge flag state via response differentiation failed with a capability error because response bodies are withheld by the harness; whether the vm/eval sink is actually reachable at runtime remains unresolved by this attempt.
QA interpretation from review 2. Step 4 (observed). Syntax-breaking and balanced control-character probes across two full rounds (steps 4-19) all returned identical HTTP 200, engine_error:false, and near-identical low elapsed_ms (3-5ms), showing no distinguishable response class between breaking and non-breaking inputs.
QA interpretation from review 2. Step 21 (open). check_prerequisite attempting to confirm whether the vm/eval sink (gated by feature flags) is reached at runtime failed because response bodies are withheld; this prerequisite remains unresolved.
QA interpretation from review 2. Step 23 (open). A timing-kind plan with an infinite-loop positive value was rejected by schema rules; the tool suggested an alternative boolean/expression_template formulation that was not subsequently attempted, leaving the timeout-status signal (503 vs 200) unexplored.

The vm/eval sink is gated by rceChallenge/rceOccupyChallenge flags; runtime enablement is unverified. Error-probes only append single syntax chars, none forcing a loop, so they can't distinguish 'sink reached, swallowed' from 'sink unreached (flags off)' -- both give fast 200s. Step-23's refusal pointed to a compliant alternative: boolean-kind expression_template (not timing-kind) with an infinite-loop positive and fixed cid, observing status (503 vs 200) not body. That route was never tried despite remaining budget.
Follow-up question: Can you submit a boolean-kind expression_template plan with orderLinesData 'while(true){}' as positive vs '1+1' baseline, keeping cid fixed, observing status/elapsed_ms (503 vs 200) to resolve whether the vm-eval sink/flag is live?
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
Source shows the guard for PUT /api/Products/:id is commented out in server.ts (step 8), while POST has isAuthorized and DELETE has denyAll. Finale generates the PUT endpoint (steps 2-3). Runtime proof was not possible: the write-proof preparation route was refused (steps 5, 6), so runtime reachability is unproven. This is source-only evidence.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /api/Products, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (observed). server.ts shows finale.initialize and a generated resource loop that includes Product with endpoints /api/Products and /api/Products/:id. The guard lines near 400 were not read.
QA interpretation from review 1. Step 6 (observed). POST /api/Products was refused because it is outside the finding's allowed routes. No owner-created test resource could be made, so a write proof was not possible.
QA interpretation from review 1. Step 5 (open). The access-control plan was refused because PUT is a write. Whether a 'change' plan could be used with an operator-declared resource is unresolved, and the proof contract lists only signed_in.
QA interpretation from review 2. Step 8 (observed). server.ts line ~400 has the app.put('/api/Products/:id', security.isAuthorized()) line commented out. POST has isAuthorized and DELETE has denyAll.
QA interpretation from review 2. Step 3 (observed). The finale resource loop generates /api/Products/:id endpoints for the Product model, so PUT is generated.
QA interpretation from review 2. Step 5 (open). The runtime write proof was refused for a malformed plan (the write was not placed in change). Whether an unauthenticated PUT succeeds remains untested.

Source now shows the PUT guard is commented out (step 8). No runtime test of PUT /api/Products/:id was made. The plan_test attempt (step 5) was refused because the write belongs in the change field and must be sent by another account to a record the owner created. That refusal was not corrected. Step 6 was also refused, because POST /api/Products is not an allowed route. Reachability is therefore unproven.
Follow-up question: Can you resubmit plan_test with the PUT body in the change field, using the access-control kind and the signed_in proof against the declared resource? If the operator has declared no harmless product resource, state that the capability is unavailable and keep the result inconclusive.

Step 8 shows no app.put or app.use guard for Products in lines 360-400. The output was truncated, so later middleware is not excluded. A global guard, or a finale hook on the Product resource, could still apply to PUT.
Follow-up question: Can you run search_source for 'Products' and for 'security.isAuthorized' or 'denyAll' across server.ts, and read the rest of the finale loop for Product hooks? Does any of them guard PUT /api/Products/:id?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-001"></a>
<details>
<summary>T-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/basket/:id/checkout
  hypothesis: Checkout endpoint trusts req.body.UserId instead of session identity, letting an attacker alter another
    user's wallet balance by naming that user's UserId in the checkout request body instead of their own.
```

**Test agent's explanation** (not proof)

```text
The finding alleges that POST /rest/basket/:id/checkout trusts req.body.UserId to credit/debit wallet balances instead of the session identity (routes/order.ts:148). The access-control write-proof contract requires: (1) the owner creating a marker-bearing record via a write of this finding or its evidenced preparation route that names no record in its path, (2) the owner reading that marker back, (3) another account sending the finding's change to the identifier returned, carrying second_marker, and (4) the owner's re-read showing second_marker. No creation route for a basket is registered in server.ts or evidenced for this finding — basket 1 (confirmed owned by account-1 via GET /rest/basket/1 in step 6) is a pre-existing seeded resource, not one created by account-1 with the required marker text field. The checkout endpoint returns an order PDF/confirmation, not a resource field that can carry and redisplay an arbitrary text marker, so there is no route to store vrf97273d39 in a readable owner-visible field as the proof contract requires. Attempting the write without satisfying the marker-based ownership proof would not meet the Verifier's required evidence chain (marker shown to owner, absent without role, shown to other account via second_marker), and the controller's remaining decision budget (2) is insufficient to derive and evidence a new creation route, execute the four-step write proof, and perform the required read-backs. I could not produce the cited creation-write + owner-read + cross-account-change + owner-reread chain the access-control proof instructions require, so I report this as inconclusive rather than guessing at an unverified effect.
```

**Other observations** (not verified)

```text
routes/order.ts:148 shows req.body.UserId is used directly in WalletModel.increment/decrement queries without comparing to req.session's user id, matching the described IDOR pattern in source.
GET /rest/basket/1 (step 6) confirms basket 1 is owned by account-1 (UserId:1), which could serve as the 'existing' resource, but checkout's effect is on wallet balance, not a marker-bearing field on the basket/order record, so the own-resource/write proof's marker-storage requirement could not be satisfied within the remaining budget.
No creation route for baskets/orders is registered for this finding or found as an evidenced preparation route, so the owner-creates-marker-record step of the write proof has no evidenced basis.
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /rest/basket/:id/checkout, resolved from the source before the test. Reason: server.ts:641 registers it for a handler of routes/order.ts
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 6 (observed). GET /rest/basket/1 as account-1 confirms basket 1 exists and is owned by account-1 (UserId:1), establishing a usable pre-existing target resource for an 'existing'-type access proof without needing a new creation route.
QA interpretation from review 1. Step 5 (open). plan_test was accepted with marker/second_marker for a creation-based proof chain, but subsequent steps never executed the cross-account checkout write (account-2 sending UserId=1) or the wallet before/after read-back needed to confirm or refute the hypothesis.
QA interpretation from review 2. Step 6 (observed). GET /rest/basket/1 confirms basket 1 is owned by account-1 (UserId:1), establishing a usable existing owner resource per the proof contract without needing a new creation route.
QA interpretation from review 2. Step 9 (open). Test agent searched source for basket/checkout wiring but never issued the planned account-2 cross-identity checkout request or the owner wallet-balance read-back needed to observe the alleged effect, leaving the hypothesis untested despite available budget and a qualifying resource.

Basket 1 was confirmed owned by account-1 (step 6), satisfying the contract's 'existing' owner resource requirement without a creation route. The plan (step 5) set up marker/second_marker for a cross-identity test, but the agent never sent account-2's POST /rest/basket/1/checkout with UserId:1 nor read account-1's wallet balance before/after. It stopped after source searches and declared inconclusive, repeating a gap a prior QA round already flagged.
Follow-up question: Using basket 1 (confirmed owned by account-1) and the issued marker/second_marker, can you send account-2's POST /rest/basket/1/checkout with UserId:1 in the body, then compare account-1's GET /rest/wallet/balance before and after, instead of concluding inconclusive without attempting the decisive write?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-005"></a>
<details>
<summary>T-005 · variant variant-003: test plan, the test agent's explanation, evidence review</summary>

**Other observations** (not verified)

```text
Evidence rendering stopped at the execution deadline; screenshots may be missing.
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

stopped. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical QA stopped: invalid, unavailable or refused response.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: time.
```

</details>
