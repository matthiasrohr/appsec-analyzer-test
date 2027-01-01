# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.yaml · [the Analyzer's report](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html)
- **Run:** 2027-01-01 08:31 CET · AppSec Verifier 0.1.2.dev0 (081fe57f, 2027-01-01) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2027-01-01 08:30 CET
- **Run plan:** made by the model before the first test, see [the plan](#run-plan)
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 30/30 scheduled findings started (100%) · 38/38 runs including variants
- **Undecided** 1 other (by attempt)
- **Confirmed in code, no runtime result** 13 other · 12 insufficient evidence · 6 no progress · 2 limit reached (by attempt)
- **Weakness only in code, no runtime result** 2 other (by attempt)
- **Test agent** 343 model calls · 3321.25s · $5.7632 at API prices
- **Technical QA** 39 model calls · 473.62s · $1.3517 at API prices
- **Presentation** 8 model calls · 83.37s · $0.1250 at API prices
- **Evidence QA** 1 model call · 7.22s · $0.0368 at API prices

## Summary

🟥 **1 verified** · 🟦 25 confirmed in code · ⚪ 2 weakness only · 🟨 1 undecided · ▫ 1 not tested · 33 unsupported or incomplete · 63 of 63 findings selected · no rating changed

**Confirmed by assessment severity** 1 critical

**Findings requiring review (7)**

- [T-026](#t-026) · Technical QA needs attention
- [T-002](#t-002) · Technical QA needs attention
- [T-027](#t-027) · Technical QA needs attention
- [T-025](#t-025) · Technical QA needs attention
- [T-003](#t-003) · Technical QA needs attention
- [T-005](#t-005) · Technical QA needs attention
- [T-041](#t-041) · Technical QA needs attention

**Coverage gaps** 33 unsupported or incomplete · 1 other or unknown

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Weakness only | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Access control | 16 | 15 | 0 | 14 | 1 | 0 | 0 | 0 | 1 |
| Code injection | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| SQL injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Path traversal | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| Command injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| NoSQL injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Cross-Site Scripting (XSS) | 3 | 3 | 0 | 1 | 1 | 0 | 1 | 0 | 0 |
| Server-Side Request Forgery (SSRF) | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| LDAP injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| XPath injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Other | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for. Weakness only covers findings the static analysis showed as a weakness without a self-standing exploit, where the runtime test gave no result.

### Access control · 0 of 15 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code · Technical QA needs attention | [T-026](#t-026) · GraphQL object lookups skip authentication and ownership — src/server.js:61 | 🔴 Critical | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further. |
| 🟦 Confirmed in code | [T-022](#t-022) · Unauthenticated endpoint exposes process environment — notes.js:61 | 🟠 High | Runtime test: no result. Agent's assessment: Source at src/controllers/notes.js:54 (get_info) and src/routes/notes.js confirms /v1/info is mounted unauthenticated and returns process.env including JWT_SECRET. |
| 🟦 Confirmed in code | [T-031](#t-031) · GraphQL queries lack authorization — schema.js:78 | 🟠 High | Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing. |
| 🟦 Confirmed in code | [T-028](#t-028) · Passphrase retrieval by username without authentication — passphrase.js:17 | 🟠 High | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| 🟦 Confirmed in code (4 locations) · Technical QA needs attention | [T-002](#t-002) · Missing ownership checks on tickets, notes and user lookups | 🟠 High | Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |
| 🟦 Confirmed in code (2 variants) | [T-032](#t-032) · Admin log and user list routes lack role check — users.js:56 | 🟠 High | Runtime test: no result. No proof: the test ran, but without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request wit |
| 🟦 Confirmed in code | [T-030](#t-030) · Password reset by user ID without proof — users.js:492 | 🟠 High | Runtime test: no result. Agent's assessment: The finding describes POST /v2/account-recovery/reset (resetAccountPassword, users.js:492) as the vulnerable handler with no ownership proof on password reset by userId. |
| 🟦 Confirmed in code (2 locations) · Technical QA needs attention | [T-027](#t-027) · Missing authentication on XML-RPC and SOAP endpoints | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource. |
| 🟦 Confirmed in code | [T-051](#t-051) · Unauthenticated SOAP user lookup with error leakage — user-service.js:34 | 🟠 High | Runtime test: no result. Agent's assessment: The finding's evidenced route is a POST-only SOAP endpoint (/dvwsuserservice) that performs a username lookup and returns role information without authentication. |
| 🟦 Confirmed in code | [T-033](#t-033) · Directory search needs no authentication — users.js:83 | 🟠 High | Runtime test: no result. No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt. |
| 🟦 Confirmed in code | [T-020](#t-020) · Unauthenticated TRACE diagnostics endpoint exposes accounts — src/server.js:65 | 🟠 High | Runtime test: no result. Agent's assessment: The finding requires sending an HTTP TRACE request to /internal/diagnostics. |
| 🟦 Confirmed in code | [T-062](#t-062) · GraphQL note lookup by ID without authentication or ownership — schema.js:86 | 🟡 Medium | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further. |
| 🟦 Confirmed in code | [T-054](#t-054) · Profile details disclose admin private fields to any user — users.js:456 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource. |
| 🟦 Confirmed in code | [T-061](#t-061) · Note routes run permission guard after handler — notes.js:41 | 🟡 Medium | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |
| ⚪ Weakness only | [T-049](#t-049) · GraphQL login returns password hash — schema.js:144 | 🟡 Medium | Runtime test: no result. Agent's assessment: The finding concerns the userLogin GraphQL mutation (schema.js:144) allegedly returning the bcrypt password hash in its response. |

### Code injection · 1 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-007](#t-007) · Code injection — notes.js:25 | 🔴 Critical | A syntax break in the declared input raised a backend engine error that its balanced counterpart did not. |
| 🟦 Confirmed in code · Technical QA needs attention | [T-025](#t-025) · Code execution — integrations.js:11 | 🟠 High | Runtime test: no result. No proof: the test ran, but the controls stopped at step 24, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler. |

### SQL injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code (2 locations) | [T-006](#t-006) · SQL injection in passphrase save and retrieval | 🔴 Critical | Runtime test: no result. No proof: the test ran, but the answer of step 18 is not valid JSON; for an HTML or text answer, use revise_observation with text instead of pointer. |

### Path traversal · 0 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code (3 locations) · Technical QA needs attention | [T-003](#t-003) · Path traversal in JWT kid key loading and file download | 🔴 Critical | Runtime test: no result. Agent's assessment: The finding at src/middleware/auth.js:28 requires sending a forged JWT with a malicious 'kid' header value via the Authorization header to a validateToken-protected route (e.g |
| 🟦 Confirmed in code | [T-047](#t-047) · Path traversal in monthly report read — integrations.js:139 | 🟡 Medium | Runtime test: no result. No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt. |

### Command injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code · Technical QA needs attention | [T-005](#t-005) · OS command injection in sysinfo endpoint — notes.js:69 | 🔴 Critical | Runtime test: no result. No proof: the test ran, but the controls stopped at step 4, where control 'true #1' got no answer. |

### NoSQL injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-016](#t-016) · NoSQL $where injection in note search — notes.js:164 | 🟠 High | Runtime test: no result. No proof: the test ran, but the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation; apart from the sent valu |

### Cross-Site Scripting (XSS) · 0 of 3 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-018](#t-018) · Stored XSS — +page.svelte:94 | 🟠 High | Runtime test: no result. Agent's assessment: Stored the payload via POST /api/v2/notes (step 8), confirming the note is stored with unsanitized HTML body as the source trace predicts. |
| ⚪ Weakness only | [T-044](#t-044) · HTML injection of SOAP response values — +page.svelte:104 | 🟡 Medium | Runtime test: no result. Agent's assessment: The SOAP injection requires posting a raw text/xml body to /dvwsuserservice as shown in test/vulnerabilities.test.js:444, where the payload tag itself replaces &lt;username&gt |
| 🟨 Undecided | [T-019](#t-019) · DOM XSS — +page.svelte:124 | 🟠 High | Agent's assessment: Source confirms successMessage is built from data.user and rendered via {@html} at +page.svelte:124, and the registration endpoint /api/v2/users echoes the raw unescaped username back in the user fiel |

### Server-Side Request Forgery (SSRF) · 0 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-021](#t-021) · Unauthenticated XML-RPC SSRF — server.js:29 | 🟠 High | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |
| 🟦 Confirmed in code | [T-024](#t-024) · Server-side request to attacker-chosen JWK URL — auth.js:13 | 🟠 High | Runtime test: no result. Agent's assessment: The SSRF requires sending a crafted Authorization: Bearer &lt;JWT&gt; header whose JWT header section contains an attacker-chosen jku URL (per auth.js lines 6-13). |

### LDAP injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-040](#t-040) · LDAP filter injection in directory search — users.js:656 | 🟡 Medium | Runtime test: no result. Agent's assessment: The finding's evidenced handler (users.js:656, ldapSearch) interpolates the 'user' parameter unescaped into an LDAP filter, which is a credible code-level vulnerability. |

### XPath injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code · Technical QA needs attention | [T-041](#t-041) · XPath injection in release lookup — notes.js:81 | 🟡 Medium | Runtime test: no result. Agent stuck: it used the finding's three test plans without a proof. A new run may get further. |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · ⚪ weakness only in the static analysis of AppSec Analyzer, without a result of the runtime test; its exploitability stays open · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-001"></a>T-001 · Mass assignment of privileged account fields | 🔴 Critical | no test method for CWE-915 |
| <a id="t-004"></a>T-004 · Legacy login issues tokens without a password — users.js:245 | 🔴 Critical | no test method for CWE-287 |
| <a id="t-008"></a>T-008 · XML external entity file read in custom XML parser — vulnerable-xml.js:64 | 🔴 Critical | no test method for CWE-611 |
| <a id="t-010"></a>T-010 · Insecure JWT Verification | 🟠 High | no test method for CWE-347 |
| <a id="t-011"></a>T-011 · JWT verification trusts attacker-supplied jku/kid headers and lacks | 🟠 High | no test method for CWE-347 |
| <a id="t-013"></a>T-013 · JWT verification key chosen from untrusted token headers — auth.js:50 | 🟠 High | no test method for CWE-347 |
| <a id="t-015"></a>T-015 · Unsafe node-serialize deserialization in passphrase export — passphrase.js:96 | 🟠 High | no test method for CWE-502 |
| <a id="t-017"></a>T-017 · Prototype pollution — files.js:51 | 🟠 High | no test method for CWE-1321 |
| <a id="t-023"></a>T-023 · JWT session token stored in browser localStorage — auth.ts:23 | 🟠 High | no test method for CWE-922 |
| <a id="t-029"></a>T-029 · Account password reset without ownership proof — users.js:492 | 🟠 High | no test method for CWE-640 |
| <a id="t-037"></a>T-037 · JWT verification accepts the none algorithm — src/server.js:101 | 🟠 High | no test method for CWE-347 |
| <a id="t-065"></a>T-065 · Dependencies with known vulnerabilities | 🟠 High | no test method for CWE-1395 |
| <a id="t-034"></a>T-034 · MongoDB deployed and accessed without authentication — docker-compose.yml:29 | 🟡 Medium | This finding concerns MongoDB being deployed without authentication per docker-compose.yml:29, a deployment-configuration issue, not an HTTP-reachable endpoint. The proof method (cross-identity-contrast over HTTP) does n |
| <a id="t-035"></a>T-035 · JWT expiry is ignored during token verification — src/server.js:101 | 🟡 Medium | no test method for CWE-345 |
| <a id="t-036"></a>T-036 · JWT verification ignores expiry and allows none algorithm — src/server.js:41 | 🟡 Medium | no test method for CWE-347 |
| <a id="t-038"></a>T-038 · WebSocket upgrade lacks Origin validation — websocket-notifications.js:45 | 🟡 Medium | no test method for CWE-1385 |
| <a id="t-039"></a>T-039 · JWT verification ignores token expiration — files.js:45 | 🟡 Medium | no test method for CWE-345 |
| <a id="t-042"></a>T-042 · Negative order quantity credits wallet — resource-store.js:141 | 🟡 Medium | no test method for CWE-840 |
| <a id="t-043"></a>T-043 · Credentialed CORS reflects any origin — src/server.js:46 | 🟡 Medium | no test method for CWE-942 |
| <a id="t-045"></a>T-045 · Dependency Install Scripts Run at Build Time — Dockerfile:18 | 🟡 Medium | no test method for CWE-506 |
| <a id="t-046"></a>T-046 · Docker base image uses floating tag without digest — Dockerfile:1 | 🟡 Medium | no test method for CWE-1104 |
| <a id="t-048"></a>T-048 · Hardcoded MySQL root password in compose file — docker-compose.yml:14 | 🟡 Medium | no test method for CWE-798 |
| <a id="t-050"></a>T-050 · Login reveals which accounts exist — users.js:219 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-052"></a>T-052 · Profile response cache keyed by URL serves other users — users.js:436 | 🟡 Medium | no test method for CWE-524 |
| <a id="t-053"></a>T-053 · Authenticated monthly report marked publicly cacheable — integrations.js:13 | 🟡 Medium | no test method for CWE-524 |
| <a id="t-055"></a>T-055 · Session token posted with wildcard target origin — ReceiverIframe.svelte:57 | 🟡 Medium | no test method for CWE-201 |
| <a id="t-056"></a>T-056 · JWT session token stored in localStorage — client.ts:16 | 🟡 Medium | no test method for CWE-922 |
| <a id="t-057"></a>T-057 · Token verification errors returned to client — auth.js:55 | 🟡 Medium | no test method for CWE-209 |
| <a id="t-058"></a>T-058 · Password hook skips hashing on credential updates — user.js:60 | 🟡 Medium | no test method for CWE-256 |
| <a id="t-059"></a>T-059 · GraphQL batching defeats request rate limit — src/server.js:95 | 🟡 Medium | no test method for CWE-799 |
| <a id="t-060"></a>T-060 · Rate limiter keyed on spoofable header with unbounded map — rate-limiter.js:9 | 🟡 Medium | no test method for CWE-348 |
| <a id="t-063"></a>T-063 · JWT verification ignores expiration and audience | 🟡 Medium | no test method for CWE-613 |
| <a id="t-064"></a>T-064 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-066"></a>T-066 · Credentials stored in the source code | 🟡 Medium | no test method for CWE-798 |

## Tested findings

### Access control

<a id="t-026"></a>
#### 🟦 T-026 · GraphQL object lookups skip authentication and ownership — src/server.js:61

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-639 · access control | needs-attention | 2027-01-01 08:41 CET | [F-026](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-026) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused.

Cross-run key `src/server.js|CWE-639` · [test details](#details-t-026)

<a id="t-022"></a>
#### 🟦 T-022 · Unauthenticated endpoint exposes process environment — notes.js:61

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-200 · access control | clear | 2027-01-01 08:33 CET | [F-022](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-022) |

Runtime test: no result. Agent's assessment: Source at src/controllers/notes.js:54 (get_info) and src/routes/notes.js confirms /v1/info is mounted unauthenticated and returns process.env including JWT_SECRET.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Source at src/controllers/notes.js:54 (get_info) and src/routes/notes.js confirms /v1/info is mounted unauthenticated and returns process.env including JWT_SECRET.

Cross-run key `src/controllers/notes.js|CWE-200` · [test details](#details-t-022)

<a id="t-031"></a>
#### 🟦 T-031 · GraphQL queries lack authorization — schema.js:78

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 08:46 CET | [F-031](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-031) |

Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /api/v2/users/profile` | account-2 | 200, 79 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-2 sent requests; the comparison with another account is missing.

Cross-run key `src/graphql/schema.js|CWE-862` · files: `evidence/T-031-poc.har`, `evidence/T-031-graphql-queries-lack-authorization-http-1.png` · [test details](#details-t-031)

<a id="t-028"></a>
#### 🟦 T-028 · Passphrase retrieval by username without authentication — passphrase.js:17

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2027-01-01 08:48 CET | [F-028](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-028) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /v2/passphrase, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /v2/passphrase` | account-1 | 404, 153 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/v2/passphrase/:username` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /v2/passphrase/:username

the agent said: "Unauthenticated users can retrieve any user's passphrase via GET /v2/passphrase/:username without auth token."
```

</details>

Cross-run key `src/routes/passphrase.js|CWE-639` · files: `evidence/T-028-poc.har`, `evidence/T-028-passphrase-retrieval-by-username-without-authentication-http-1.png` · [test details](#details-t-028)

<a id="t-002"></a>
#### 🟦 T-002 · Missing ownership checks on tickets, notes and user lookups

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

**Limits:** 4 of 4 locations tested. Undecided at `src/controllers/support-tickets.js:27`, `src/controllers/notes.js:123`, `src/controllers/users.js:446`, `src/controllers/notes.js:143`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-002)

##### 🟦 Location src/controllers/support-tickets.js:27

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2027-01-01 08:49 CET | [F-002](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-002) |

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Saved runtime verdict:** `inconclusive`
- **Deviation:** the owner created its own test resource with POST /v2/support/tickets, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /v2/support/tickets` | account-1 | 404, 158 bytes |
| 6 | `POST /v2/support/tickets` | account-1 | 404, 158 bytes |
| 10 | `POST /api/v2/support/tickets` | account-1 | 201, 204 bytes |
| 11 | `GET /api/v2/support/tickets/d08f6840-05b7-11f2-8851-05397cfd0995` | account-1 | 200, 204 bytes |
| 12 | `GET /api/v2/support/tickets/d08f6840-05b7-11f2-8851-05397cfd0995` | anonymous | 401, 62 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/v2/support/tickets/:id` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /v2/support/tickets/:id

the agent said: "Any signed-in user can read another user's support ticket by UUID because the handler lacks an ownership filter."
```

</details>

Cross-run key `src/controllers/support-tickets.js|CWE-639` · files: `evidence/T-002-f297f73a06dc2892-poc.har`, `evidence/T-002-f297f73a06dc2892-missing-ownership-checks-on-tickets-notes-and-user-lookup…`

##### 🟦 Location src/controllers/notes.js:123

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2027-01-01 09:29 CET | [F-002](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-002) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: every read must request the planned path with the planned method: step 4 does not send GET /v2/notes/:noteId.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `POST /api/v2/notes` | account-1 | 200, 156 bytes |
| 3 | `GET /v2/notes/3` | account-1 | 200, 1300 bytes |
| **4** | `GET /api/v2/notes/3` | account-1 | 200, 156 bytes |
| **5** | `GET /api/v2/notes/3` | anonymous | 401, 62 bytes |
| **6** | `GET /api/v2/notes/3` | account-2 | 200, 156 bytes |
| 8 | `GET /v2/notes/3` | account-1 | 200, 1300 bytes |
| 9 | `GET /v2/notes/3` | anonymous | 200, 1300 bytes |
| 11 | `GET /v2/notes/3` | account-2 | 200, 1300 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-002-a60e3098a9a10f35-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, which is not an exact quote from its recorded answer; the excerpt of step 4, which is not an exact quote from its recorded answer; the excerpt of step 6, which is not an exact quote from its recorded answer; mark 1, which is not in the answer shown of step 6.

```text
Test agent's account: account-1 created a note with a unique marker; account-2, a different user, was able to read that note's full content (including the marker) via the same note-lookup endpoint account-1 used, while an unauthenticated request to the same endpoint was rejected. This shows the notes endpoint has no ownership check, letting any authenticated user read another user's note by guessing/substituting its i…
```

**Normal request · step 2** · `POST /api/v2/notes` as account-1 → 200, 156 bytes

```text
Test agent: account-1 creates a note containing the test marker
```

```http
POST /api/v2/notes HTTP/1.1

{"name":"vrfbbaf4a3b824506e6","type":"public","body":"vrfbbaf4a3b824506e6"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Normal request · step 4** · `GET /api/v2/notes/3` as account-1 → 200, 156 bytes

```text
Test agent: account-1 (owner) reads back its own note by id
```

```http
GET /api/v2/notes/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Control · step 5** · `GET /api/v2/notes/3` as anonymous → 401, 62 bytes

```text
Test agent: Same read with no credentials is rejected
```

```http
GET /api/v2/notes/3 HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: application/json; charset=utf-8

{"error":"Authentication error. Token required.","status":401}
```

**Attack · step 6** · `GET /api/v2/notes/3` as account-2 → 200, 156 bytes

```text
Test agent: account-2 (different user) reads account-1's note by id and obtains the same marker
```

```http
GET /api/v2/notes/3 HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/v2/notes/:noteId` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 8 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: every read must request the planned path with the planned method: step 4 does not send GET /v2/notes/:noteId.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /v2/notes/:noteId

the agent said: "A note created by account-1 can be read by account-2 via GET /v2/notes/:noteId due to missing ownership check."
verdict not accepted: every read must request the planned path with the planned method: step 4 does not send GET /v2/notes/:noteId
verdict not accepted: every read must request the planned path with the planned method: step 4 does not send GET /v2/notes/:noteId
```

</details>

Cross-run key `src/controllers/support-tickets.js|CWE-639` · files: `evidence/T-002-a60e3098a9a10f35-poc.har`, `evidence/T-002-a60e3098a9a10f35-missing-ownership-checks-on-tickets-notes-and-user-lookup…`, `evidence/T-002-a60e3098a9a10f35-missing-ownership-checks-on-tickets-notes-and-user-lookup…`

##### 🟦 Location src/controllers/users.js:446

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2027-01-01 09:32 CET | [F-002](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-002) |

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `GET /v2/users` | account-1 | 200, 1300 bytes |
| 7 | `GET /api/v2/users` | account-1 | 200, 2227 bytes |
| 8 | `GET /api/v2/users` | account-2 | 200, 2227 bytes |
| 10 | `GET /api/v2/users/profile` | account-2 | 200, 79 bytes |
| 11 | `GET /api/v2/users/profile` | account-1 | 200, 79 bytes |
| 12 | `GET /v2/users/6b37561a22b1cdf7b6b7b141/profile-details` | account-1 | 200, 1300 bytes |
| 13 | `GET /api/v2/users/6b37561a22b1cdf7b6b7b144/profile-details` | account-1 | 200, 44 bytes |
| 14 | `GET /api/v2/users/6b37561a22b1cdf7b6b7b141/profile-details` | account-1 | 200, 46 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/v2/users/:id/profile-details` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 8 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /v2/users/:id/profile-details

the agent said: "Any authenticated user can read another normal user's profile-details (username/bio) by substituting their user id, since the controller has no ownership check and only special-cases admin targets."
```

</details>

Cross-run key `src/controllers/support-tickets.js|CWE-639` · files: `evidence/T-002-ba144606c918170e-poc.har`, `evidence/T-002-ba144606c918170e-missing-ownership-checks-on-tickets-notes-and-user-lookup…`

##### 🟦 Location src/controllers/notes.js:143

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | not-reviewed | 2027-01-01 09:33 CET | [F-002](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-002) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /api/v2/notes` | account-1 | 200, 156 bytes |
| 3 | `GET /v2/notes/4` | account-1 | 200, 1300 bytes |
| 4 | `GET /api/v2/notes/4` | account-1 | 200, 156 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/v2/notes/:noteId` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 4.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /v2/notes/:noteId

the agent said: "A normal account can overwrite another account's note by id via PUT /v2/notes/:noteId, missing ownership check."
```

</details>

Cross-run key `src/controllers/support-tickets.js|CWE-639` · files: `evidence/T-002-d944849842001b7b-poc.har`

<a id="t-032"></a>
#### 🟦 T-032 · Admin log and user list routes lack role check — users.js:56

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

Runtime test: no result. No proof: the test ran, but without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource.

**Limits:** 2 of 2 variants tested. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-032)

##### 🟦 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 08:49 CET | [F-032](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-032) |

Runtime test: no result. No proof: the test ran, but without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `GET /v2/admin/logs` | admin-1 | 200, 1300 bytes |
| 3 | `GET /v2/admin/logs` | account-1 | 200, 1300 bytes |
| 4 | `GET /v2/admin/logs` | account-2 | 200, 1300 bytes |
| 5 | `GET /v2/admin/logs` | anonymous | 200, 1300 bytes |
| 6 | `GET /v2/admin/vrf14f1c2d7e8c68916` | anonymous | 200, 1300 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/v2/admin/logs` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource.
- **Runtime test** — no result. No proof: the test ran, but without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privile….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /v2/admin/logs
Responses  crafted 200, 1300 B

the agent said: "A non-admin authenticated user can call GET /v2/admin/logs and receive the same admin log data as an admin account, due to missing role check in users.js:56."

experiment check: without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

</details>

Cross-run key `src/routes/users.js|CWE-862` · files: `evidence/T-032-599b43f9ac57e240-poc.har`, `evidence/T-032-599b43f9ac57e240-admin-log-and-user-list-routes-lack-role-check-http-1.png`

##### 🟦 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 09:35 CET | [F-032](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-032) |

Runtime test: no result. No proof: the test ran, but without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /v2/users` | admin-1 | 200, 1300 bytes |
| **3** | `GET /v2/users` | account-1 | 200, 1300 bytes |
| **4** | `GET /v2/users` | account-2 | 200, 1300 bytes |
| **5** | `GET /v2/users` | anonymous | 200, 1300 bytes |
| **6** | `GET /v2/vrf289af82a5b58915f` | anonymous | 200, 1300 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-032-527139e7cb313677-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 2** · `GET /v2/users` as admin-1 → 200, 1300 bytes

```http
GET /v2/users HTTP/1.1
authorization: ⟦[identity admin-1]⟧

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[body not kept: compared in code only (VER-057), 1300 bytes]
```

**Step 3** · `GET /v2/users` as account-1 → 200, 1300 bytes

```http
GET /v2/users HTTP/1.1
authorization: ⟦[identity account-1]⟧

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[body not kept: compared in code only (VER-057), 1300 bytes]
```

**Step 4** · `GET /v2/users` as account-2 → 200, 1300 bytes

```http
GET /v2/users HTTP/1.1
authorization: ⟦[identity account-2]⟧

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[body not kept: compared in code only (VER-057), 1300 bytes]
```

**Step 5** · `GET /v2/users` as anonymous → 200, 1300 bytes

```http
GET /v2/users HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

Visible text:
```

**Step 6** · `GET /v2/vrf289af82a5b58915f` as anonymous → 200, 1300 bytes

```http
GET /v2/vrf289af82a5b58915f HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[body not kept: compared in code only (VER-057), 1300 bytes]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/v2/users` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 5 HTTP responses.
- **Result** — without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource.
- **Runtime test** — no result. No proof: the test ran, but without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privile….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /v2/users
Responses  crafted 200, 1300 B

the agent said: "A non-admin authenticated user (account-1) can call GET /v2/users and receive the full user list meant for admins, identical to what an admin would see."

experiment check: without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

</details>

Cross-run key `src/routes/users.js|CWE-862` · files: `evidence/T-032-527139e7cb313677-poc.har`, `evidence/T-032-527139e7cb313677-admin-log-and-user-list-routes-lack-role-check-http-1.png`

<a id="t-030"></a>
#### 🟦 T-030 · Password reset by user ID without proof — users.js:492

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 08:52 CET | [F-030](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-030) |

Runtime test: no result. Agent's assessment: The finding describes POST /v2/account-recovery/reset (resetAccountPassword, users.js:492) as the vulnerable handler with no ownership proof on password reset by userId.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding describes POST /v2/account-recovery/reset (resetAccountPassword, users.js:492) as the vulnerable handler with no ownership proof on password reset by userId.

Cross-run key `src/controllers/users.js|CWE-862` · [test details](#details-t-030)

<a id="t-027"></a>
#### 🟦 T-027 · Missing authentication on XML-RPC and SOAP endpoints

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

**Review** Technical QA needs attention

Runtime test: no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

**Limits:** 2 of 2 locations tested. Undecided at `src/services/xml-rpc/server.js:38`, `src/services/soap/user-service.js:34`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-027)

##### 🟦 Location src/services/xml-rpc/server.js:38 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 09:05 CET | [F-027](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-027) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /xmlrpc` | anonymous | 400, 383 bytes |
| **5** | `POST /xmlrpc` | account-1 | 400, 383 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-027-4fe5e4ba586ca701-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 3** · `POST /xmlrpc` as anonymous → 400, 383 bytes

```http
POST /xmlrpc HTTP/1.1
content-type: application/json

{"raw_xml":"<?xml version=\"1.0\"?><methodCall><methodName>dvws.CheckUptime</methodName><params><param><value><string>https://example.invalid/vrfb441311c</string></value></param></params></methodCall>"}

HTTP/1.1 400 Bad Request
content-type: text/xml; charset=utf-8

<?xml version="1.0"?><methodResponse><fault><value><struct><member><name>faultCode</name><value><int>-32700</int></value></member><member><name>faultString</name><value><string>Parse error: The "chunk" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received an instance of Object</string></value></member></struct></value></fault></methodResponse>
```

**Step 5** · `POST /xmlrpc` as account-1 → 400, 383 bytes

```http
POST /xmlrpc HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"raw_xml":"<?xml version=\"1.0\"?><methodCall><methodName>dvws.CheckUptime</methodName><params><param><value><string>https://example.invalid/vrfb441311c</string></value></param></params></methodCall>"}

HTTP/1.1 400 Bad Request
content-type: text/xml; charset=utf-8

<?xml version="1.0"?><methodResponse><fault><value><struct><member><name>faultCode</name><value><int>-32700</int></value></member><member><name>faultString</name><value><string>Parse error: The "chunk" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received an instance of Object</string></value></member></struct></value></fault></methodResponse>
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 2.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: proof step 1 is not an answered http_request; the answered requests are steps 3, 5
verdict not accepted: declare an access-control plan using an operator-supplied test resource
```

</details>

Cross-run key `src/services/xml-rpc/server.js|CWE-862` · files: `evidence/T-027-4fe5e4ba586ca701-poc.har`, `evidence/T-027-4fe5e4ba586ca701-missing-authentication-on-xml-rpc-and-soap-endpoints-http…`

##### 🟦 Location src/services/soap/user-service.js:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2027-01-01 09:37 CET | [F-027](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-027) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: proof step 1 is not an answered http_request; the answered requests are steps 3, 5, 8.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /dvwsuserservice` | anonymous | 500, 39 bytes |
| 5 | `POST /dvwsuserservice` | anonymous | 500, 39 bytes |
| **8** | `POST /dvwsuserservice` | account-1 | 500, 39 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-027-9d4b3ca35235ecbf-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: The SOAP endpoint POST /dvwsuserservice has no authentication check in its handler. An anonymous request and an authenticated account-1 request, sent with identical SOAP-like bodies, produced byte-for-byte identical responses (same error, same hash), proving the handler applies no credential check before processing — any caller, authenticated or not, reaches the same code path.
```

**Attack · step 3** · `POST /dvwsuserservice` as anonymous → 500, 39 bytes

```text
Test agent: Unauthenticated POST to /dvwsuserservice with marker in body
⟦TypeError: xml.search is not a function⟧: identical error with no credentials
```

```http
POST /dvwsuserservice HTTP/1.1

body=<username>vrf6c77e705</username>

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

⟦TypeError: xml.search is not a function⟧
```

**Control · step 8** · `POST /dvwsuserservice` as account-1 → 500, 39 bytes

```text
Test agent: Same POST sent as authenticated account-1, identical response
⟦TypeError: xml.search is not a function⟧: identical error with valid account-1 session
```

```http
POST /dvwsuserservice HTTP/1.1

body=<root><username>vrf6c77e705</username></root>

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

⟦TypeError: xml.search is not a function⟧
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 2.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: proof step 1 is not an answered http_request; the answered requests are steps 3, 5, 8.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare an access-control plan using an operator-supplied test resource
verdict not accepted: declare an access-control plan using an operator-supplied test resource
```

</details>

Cross-run key `src/services/xml-rpc/server.js|CWE-862` · files: `evidence/T-027-9d4b3ca35235ecbf-poc.har`, `evidence/T-027-9d4b3ca35235ecbf-missing-authentication-on-xml-rpc-and-soap-endpoints-http…`

<a id="t-051"></a>
#### 🟦 T-051 · Unauthenticated SOAP user lookup with error leakage — user-service.js:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-306 · access control | clear | 2027-01-01 09:06 CET | [F-051](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-051) |

Runtime test: no result. Agent's assessment: The finding's evidenced route is a POST-only SOAP endpoint (/dvwsuserservice) that performs a username lookup and returns role information without authentication.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding's evidenced route is a POST-only SOAP endpoint (/dvwsuserservice) that performs a username lookup and returns role information without authentication.

Cross-run key `src/services/soap/user-service.js|CWE-306` · [test details](#details-t-051)

<a id="t-033"></a>
#### 🟦 T-033 · Directory search needs no authentication — users.js:83

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 09:09 CET | [F-033](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-033) |

Runtime test: no result. No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **7** | `POST /v2/users/ldap-search` | anonymous | 404, 160 bytes |
| **10** | `GET /v2/users/ldap-search` | anonymous | 200, 1300 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-033-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 7** · `POST /v2/users/ldap-search` as anonymous → 404, 160 bytes

```http
POST /v2/users/ldap-search HTTP/1.1
content-type: application/json

{"query":"vrffa89ed7c"}

HTTP/1.1 404 Not Found
content-type: text/html; charset=utf-8

<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<pre>Cannot POST /v2/users/ldap-search</pre>
</body>
</html>
```

**Step 10** · `GET /v2/users/ldap-search` as anonymous → 200, 1300 bytes

```http
GET /v2/users/ldap-search HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

Visible text:
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 2.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

</details>

Cross-run key `src/routes/users.js|CWE-862` · files: `evidence/T-033-poc.har`, `evidence/T-033-directory-search-needs-no-authentication-http-1.png` · [test details](#details-t-033)

<a id="t-020"></a>
#### 🟦 T-020 · Unauthenticated TRACE diagnostics endpoint exposes accounts — src/server.js:65

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-306 · access control | clear | 2027-01-01 09:10 CET | [F-020](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-020) |

Runtime test: no result. Agent's assessment: The finding requires sending an HTTP TRACE request to /internal/diagnostics.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires sending an HTTP TRACE request to /internal/diagnostics.

Cross-run key `src/server.js|CWE-306` · [test details](#details-t-020)

<a id="t-062"></a>
#### 🟦 T-062 · GraphQL note lookup by ID without authentication or ownership — schema.js:86

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | not-reviewed | 2027-01-01 08:44 CET | [F-062](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-062) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused.

Cross-run key `src/graphql/schema.js|CWE-639` · [test details](#details-t-062)

<a id="t-054"></a>
#### 🟦 T-054 · Profile details disclose admin private fields to any user — users.js:456

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2027-01-01 08:51 CET | [F-054](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-054) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /v2/users` | account-1 | 200, 1300 bytes |
| **4** | `GET /api/v2/users` | account-1 | 200, 1901 bytes |
| **5** | `GET /api/v2/users/6b37561807e301714e9de83f/profile-details` | account-1 | 200, 110 bytes |
| **6** | `GET /api/v2/users/6b37561807e301714e9de83f/profile-details` | anonymous | 401, 62 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-054-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 4, which is not an exact quote from its recorded answer.

```text
Test agent's account: Any authenticated non-admin user can retrieve an admin account's private email and home address by calling the profile-details endpoint with the admin's user id, because the handler checks the target's admin flag instead of the caller's.
```

**Normal request · step 4** · `GET /api/v2/users` as account-1 → 200, 1901 bytes

```text
Test agent: account-1 lists users and learns admin's id
```

```http
GET /api/v2/users HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8
```

**Attack · step 5** · `GET /api/v2/users/6b37561807e301714e9de83f/profile-details` as account-1 → 200, 110 bytes

```text
Test agent: account-1 requests admin's profile-details and receives private fields
⟦"email":"admin@dvws.local","homeAddress":"1 Example Lane, Exampleton"⟧: Admin's private fields exposed to non-admin caller
```

```http
GET /api/v2/users/6b37561807e301714e9de83f/profile-details HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"username":"admin","bio":"No bio yet.",⟦"email":"admin@dvws.local","homeAddress":"1 Example Lane, Exampleton"⟧}
```

**Control · step 6** · `GET /api/v2/users/6b37561807e301714e9de83f/profile-details` as anonymous → 401, 62 bytes

```text
Test agent: Same request without any credentials is rejected
```

```http
GET /api/v2/users/6b37561807e301714e9de83f/profile-details HTTP/1.1

HTTP/1.1 401 Unauthorized
content-type: application/json; charset=utf-8

{"error":"Authentication error. Token required.","status":401}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare an access-control plan using an operator-supplied test resource
verdict not accepted: declare an access-control plan using an operator-supplied test resource
```

</details>

Cross-run key `src/controllers/users.js|CWE-639` · files: `evidence/T-054-poc.har`, `evidence/T-054-profile-details-disclose-admin-private-fields-to-any-user-http-1.png` · [test details](#details-t-054)

<a id="t-061"></a>
#### 🟦 T-061 · Note routes run permission guard after handler — notes.js:41

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-285 · access control | not-reviewed | 2027-01-01 09:16 CET | [F-061](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-061) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`
- **Deviation:** the owner created its own test resource with POST /v2/notes, a route the assessment names for this resource outside this finding (VER-043).

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 2 | `POST /v2/notes` | account-1 | 404, 148 bytes |
| 3 | `POST /api/v2/notes` | account-1 | 200, 156 bytes |
| 4 | `GET /v2/notes/2` | account-1 | 200, 1300 bytes |
| 5 | `GET /api/v2/notes/2` | account-1 | 200, 156 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/v2/notes/:noteId` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses. Request entries without a recorded response: 3.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /v2/notes/:noteId

the agent said: "guard.check runs after handler on note routes, so PUT /v2/notes/:noteId succeeds for a non-owner despite missing permission"
```

</details>

Cross-run key `src/routes/notes.js|CWE-285` · files: `evidence/T-061-poc.har` · [test details](#details-t-061)

<a id="t-049"></a>
#### ⚪ T-049 · GraphQL login returns password hash — schema.js:144

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | clear | 2027-01-01 09:19 CET | [F-049](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-049) |

Runtime test: no result. Agent's assessment: The finding concerns the userLogin GraphQL mutation (schema.js:144) allegedly returning the bcrypt password hash in its response.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The finding concerns the userLogin GraphQL mutation (schema.js:144) allegedly returning the bcrypt password hash in its response.

Cross-run key `src/graphql/schema.js|CWE-200` · [test details](#details-t-049)

### Code injection

<a id="t-007"></a>
#### 🟥 T-007 · Code injection — notes.js:25

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-94 · injection | not-reviewed | 2027-01-01 08:34 CET | [F-007](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-007) |

**What the test showed:** Code injection through name, because only a syntax break in name makes the backend fail with an engine error.

- ✓ **Why this proves it:** Only the syntax break raised a backend engine error, its balanced counterpart did not, so the backend parses the input as code.
- ✓ **All steps:** balanced '${', steps 3, 11: no engine error; balanced '{{', steps 5, 13: no engine error; balanced '&lt;%', steps 7, 15: no engine error; balanced '#{', steps 9, 17: no engine error; syntax break '${', steps 2, 10: engine error; syntax break '{{', steps 4, 12: no engine error.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /api/v2/greeter?name=test%24%7B` | anonymous | 400, 72 bytes |
| **3** | `GET /api/v2/greeter?name=test%24` | anonymous | 200, 11 bytes |
| **4** | `GET /api/v2/greeter?name=test%7B%7B` | anonymous | 200, 12 bytes |
| **5** | `GET /api/v2/greeter?name=test%7B` | anonymous | 200, 11 bytes |
| **6** | `GET /api/v2/greeter?name=test%3C%25` | anonymous | 200, 12 bytes |
| **7** | `GET /api/v2/greeter?name=test%3C` | anonymous | 200, 11 bytes |
| **8** | `GET /api/v2/greeter?name=test%23%7B` | anonymous | 200, 12 bytes |
| **9** | `GET /api/v2/greeter?name=test%23` | anonymous | 200, 11 bytes |
| **10** | `GET /api/v2/greeter?name=test%24%7B` | anonymous | 400, 72 bytes |
| **11** | `GET /api/v2/greeter?name=test%24` | anonymous | 200, 11 bytes |
| **12** | `GET /api/v2/greeter?name=test%7B%7B` | anonymous | 200, 12 bytes |
| **13** | `GET /api/v2/greeter?name=test%7B` | anonymous | 200, 11 bytes |
| **14** | `GET /api/v2/greeter?name=test%3C%25` | anonymous | 200, 12 bytes |
| **15** | `GET /api/v2/greeter?name=test%3C` | anonymous | 200, 11 bytes |
| **16** | `GET /api/v2/greeter?name=test%23%7B` | anonymous | 200, 12 bytes |
| … | 1 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-007-09db7587560defb2-code-injection-http-1.png](evidence/T-007-09db7587560defb2-code-injection-http-1.png)

![Evidence image evidence/T-007-09db7587560defb2-code-injection-http-2.png](evidence/T-007-09db7587560defb2-code-injection-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-007-09db7587560defb2-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 2, whose answer is withheld or not kept; the excerpt of step 3, whose answer is withheld or not kept; the excerpt of step 10, whose answer is withheld or not kept; the excerpt of step 11, whose answer is withheld or not kept; the excerpt of step 4, whose answer is withheld or not kept; the excerpt of step 8, whose answer is withheld or not kept. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 5, 6, 7, 9, 12, 13, 14, 15, 16, 17.

```text
Test agent's account: An unauthenticated GET to /api/v2/greeter with name=test${ triggers a backend engine error (HTTP 400), while the syntactically balanced counterpart name=test$ and all other tested metacharacter sequences return normal 200 responses. This selective failure on the exact ${ template-expression opener, reproduced twice, demonstrates that the value is compiled as JavaScript template/Function source at…
```

**Attack · step 2** · `GET /api/v2/greeter?name=test%24%7B` as anonymous → 400, 72 bytes

```text
Test agent: Unauthenticated request with unbalanced ${ sequence in name
Verifier's observation: engine error
```

```http
GET /api/v2/greeter?name=test${ HTTP/1.1

HTTP/1.1 400 Bad Request

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 3** · `GET /api/v2/greeter?name=test%24` as anonymous → 200, 11 bytes

```text
Test agent: Balanced counterpart test$ (no unmatched ${) returns normally
Verifier's observation: no engine error
```

```http
GET /api/v2/greeter?name=test$ HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Attack · step 10** · `GET /api/v2/greeter?name=test%24%7B` as anonymous → 400, 72 bytes

```text
Test agent: Repeat of ${ break control, second run
Verifier's observation: engine error
```

```http
GET /api/v2/greeter?name=test${ HTTP/1.1

HTTP/1.1 400 Bad Request

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 11** · `GET /api/v2/greeter?name=test%24` as anonymous → 200, 11 bytes

```text
Test agent: Repeat of balanced counterpart, second run
Verifier's observation: no engine error
```

```http
GET /api/v2/greeter?name=test$ HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 4** · `GET /api/v2/greeter?name=test%7B%7B` as anonymous → 200, 12 bytes

```text
Test agent: Unrelated {{ metacharacter break does not error
Verifier's observation: no engine error
```

```http
GET /api/v2/greeter?name=test{{ HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 8** · `GET /api/v2/greeter?name=test%23%7B` as anonymous → 200, 12 bytes

```text
Test agent: Unrelated #{ metacharacter break does not error
Verifier's observation: no engine error
```

```http
GET /api/v2/greeter?name=test#{ HTTP/1.1

HTTP/1.1 200 OK

[answer withheld from models; kept for the operator in the HAR file]
```

**Control · step 5** (balanced '{{') · `GET /api/v2/greeter?name=test%7B` as anonymous → 200, 11 bytes

```text
input, decoded: test{
engine error: no
```

```http
GET /api/v2/greeter?name=⟦test%7B⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; charset=utf-8

Hello test{
```

**Control · step 7** (balanced '&lt;%') · `GET /api/v2/greeter?name=test%3C` as anonymous → 200, 11 bytes

```text
input, decoded: test<
engine error: no
```

```http
GET /api/v2/greeter?name=⟦test%3C⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; charset=utf-8

Hello test<
```

**Control · step 9** (balanced '#{') · `GET /api/v2/greeter?name=test%23` as anonymous → 200, 11 bytes

```text
input, decoded: test#
engine error: no
```

```http
GET /api/v2/greeter?name=⟦test%23⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; charset=utf-8

Hello test#
```

**Control · step 13** (balanced '{{') · `GET /api/v2/greeter?name=test%7B` as anonymous → 200, 11 bytes

```text
input, decoded: test{
engine error: no
```

```http
GET /api/v2/greeter?name=⟦test%7B⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; charset=utf-8

Hello test{
```

**Control · step 15** (balanced '&lt;%') · `GET /api/v2/greeter?name=test%3C` as anonymous → 200, 11 bytes

```text
input, decoded: test<
engine error: no
```

```http
GET /api/v2/greeter?name=⟦test%3C⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; charset=utf-8

Hello test<
```

**Control · step 17** (balanced '#{') · `GET /api/v2/greeter?name=test%23` as anonymous → 200, 11 bytes

```text
input, decoded: test#
engine error: no
```

```http
GET /api/v2/greeter?name=⟦test%23⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; charset=utf-8

Hello test#
```

**Attack · step 6** (syntax break '&lt;%') · `GET /api/v2/greeter?name=test%3C%25` as anonymous → 200, 12 bytes

```text
input, decoded: test<%
engine error: no
```

```http
GET /api/v2/greeter?name=⟦test%3C%25⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; charset=utf-8

Hello test<%
```

**Attack · step 12** (syntax break '{{') · `GET /api/v2/greeter?name=test%7B%7B` as anonymous → 200, 12 bytes

```text
input, decoded: test{{
engine error: no
```

```http
GET /api/v2/greeter?name=⟦test%7B%7B⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; charset=utf-8

Hello test{{
```

**Attack · step 14** (syntax break '&lt;%') · `GET /api/v2/greeter?name=test%3C%25` as anonymous → 200, 12 bytes

```text
input, decoded: test<%
engine error: no
```

```http
GET /api/v2/greeter?name=⟦test%3C%25⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; charset=utf-8

Hello test<%
```

**Attack · step 16** (syntax break '#{') · `GET /api/v2/greeter?name=test%23%7B` as anonymous → 200, 12 bytes

```text
input, decoded: test#{
engine error: no
```

```http
GET /api/v2/greeter?name=⟦test%23%7B⟧ HTTP/1.1

HTTP/1.1 200 OK
content-type: text/plain; charset=utf-8

Hello test#{
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/api/v2/greeter` as code.
- **Test** — Recorded 16 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — A syntax break in the declared input raised a backend engine error that its balanced counterpart did not.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/v2/greeter
Responses  crafted 400 · 200

the agent said: "The Verifier's control-character probe on this input, run before the declared experiment (VER-054)"
```

</details>

Cross-run key `src/routes/notes.js|code-eval` · files: `evidence/T-007-09db7587560defb2-exchanges.json`, `evidence/T-007-09db7587560defb2-poc.har`, `evidence/T-007-09db7587560defb2-code-injection-http-1.png`, `evidence/T-007-09db7587560defb2-code-injection-http-2.png` · [test details](#details-t-007)

<a id="t-025"></a>
#### 🟦 T-025 · Code execution — integrations.js:11

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-94 · injection | needs-attention | 2027-01-01 08:59 CET | [F-025](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-025) |

Runtime test: no result. No proof: the test ran, but the controls stopped at step 24, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 7 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 8 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 9 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 10 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 11 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 12 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 13 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 14 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 15 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 16 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 17 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 18 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 19 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| 20 | `POST /v2/integrations/supplier-orders/import` | account-1 | 404, 178 bytes |
| … | 2 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-025-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 24** (baseline input) · `POST /v2/integrations/supplier-orders/import` as account-1 → 404, 178 bytes

```http
POST /v2/integrations/supplier-orders/import HTTP/1.1
authorization: [identity account-1]
content-type: application/x-www-form-urlencoded

file=supplier%3A+vrf4d540fad%0Aorders%3A%0A++-+sku%3A+vrf4d540fad%0A++++itemName%3A+vrf4d540fad%0A++++quantity%3A+1%0A++++unitPrice%3A+1%0A

HTTP/1.1 404 Not Found
content-type: text/html; charset=utf-8

<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<pre>Cannot POST /v2/integrations/supplier-orders/import</pre>
</body>
</html>
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/v2/integrations/supplier-orders/import` as code.
- **Test** — Recorded 17 HTTP responses, including responses to syntax-breaking and balanced inputs.
- **Result** — the controls stopped at step 24, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler.
- **Runtime test** — no result. No proof: the test ran, but the controls stopped at step 24, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /v2/integrations/supplier-orders/import
Responses  baseline 404, 178 B; crafted 404

the agent said: "The !js/function YAML tag in the supplier import is compiled with new Function and invoked with require/process, allowing arbitrary server-side arithmetic expressions to be evaluated, proving code execution."

experiment check: the controls stopped at step 24, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler
```

</details>

Cross-run key `src/controllers/integrations.js|code-eval` · files: `evidence/T-025-poc.har`, `evidence/T-025-code-execution-http-1.png` · [test details](#details-t-025)

### SQL injection

<a id="t-006"></a>
#### 🟦 T-006 · SQL injection in passphrase save and retrieval

**Confirmed in code** (AppSec Analyzer, static analysis) · 🔴 Critical, unchanged

Runtime test: no result. No proof: the test ran, but the answer of step 18 is not valid JSON; for an HTML or text answer, use revise_observation with text instead of pointer.

**Limits:** 2 of 2 locations tested. Undecided at `src/controllers/passphrase.js:59`, `src/controllers/passphrase.js:44`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-006)

##### 🟦 Location src/controllers/passphrase.js:59

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-89 · injection | clear | 2027-01-01 08:35 CET | [F-006](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-006) |

Runtime test: no result. No proof: the test ran, but the answer of step 18 is not valid JSON; for an HTML or text answer, use revise_observation with text instead of pointer.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /v2/passphrase/vrfcd68f4a8%27` | anonymous | 200, 1300 bytes |
| 4 | `GET /v2/passphrase/vrfcd68f4a8%27%27` | anonymous | 200, 1300 bytes |
| 5 | `GET /v2/passphrase/vrfcd68f4a8%22` | anonymous | 200, 1300 bytes |
| 6 | `GET /v2/passphrase/vrfcd68f4a8%22%22` | anonymous | 200, 1300 bytes |
| 7 | `GET /v2/passphrase/vrfcd68f4a8%60` | anonymous | 200, 1300 bytes |
| 8 | `GET /v2/passphrase/vrfcd68f4a8%60%60` | anonymous | 200, 1300 bytes |
| 9 | `GET /v2/passphrase/vrfcd68f4a8%27` | anonymous | 200, 1300 bytes |
| 10 | `GET /v2/passphrase/vrfcd68f4a8%27%27` | anonymous | 200, 1300 bytes |
| 11 | `GET /v2/passphrase/vrfcd68f4a8%22` | anonymous | 200, 1300 bytes |
| 12 | `GET /v2/passphrase/vrfcd68f4a8%22%22` | anonymous | 200, 1300 bytes |
| 13 | `GET /v2/passphrase/vrfcd68f4a8%60` | anonymous | 200, 1300 bytes |
| 14 | `GET /v2/passphrase/vrfcd68f4a8%60%60` | anonymous | 200, 1300 bytes |
| 18 | `GET /v2/passphrase/vrfcd68f4a8` | anonymous | 200, 1300 bytes |
| 19 | `GET /v2/passphrase/vrfcd68f4a8%27%20OR%20%28732433%3D732433%29%20--%20` | anonymous | 200, 1300 bytes |
| 20 | `GET /v2/passphrase/vrfcd68f4a8%27%20OR%20%28732433%3D738831%29%20--%20` | anonymous | 200, 1300 bytes |
| … | 7 more in the HAR file | | |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/v2/passphrase/:username` as code.
- **Test** — Recorded 22 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — the answer of step 18 is not valid JSON; for an HTML or text answer, use revise_observation with text instead of pointer.
- **Runtime test** — no result. No proof: the test ran, but the answer of step 18 is not valid JSON; for an HTML or text answer, use revise_observation with text instead of pointer.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /v2/passphrase/:username
Responses  baseline 200, 1300 B; crafted 200 · 200, 1300 B

the agent said: "The username path segment is concatenated unsanitized into a SQL SELECT, so a closing-quote boolean true/false predicate should change whether rows are returned."

experiment check: the answer of step 18 is not valid JSON; for an HTML or text answer, use revise_observation with text instead of pointer
```

</details>

Cross-run key `src/controllers/passphrase.js|CWE-89` · files: `evidence/T-006-344be8d92f8097e3-poc.har`

##### 🟦 Location src/controllers/passphrase.js:44

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-89 · injection | clear | 2027-01-01 09:24 CET | [F-006](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-006) |

Runtime test: no result. Agent's assessment: Source review confirms req.params.username is concatenated unsanitized into a SQL SELECT statement at src/controllers/passphrase.js:44, and the route GET /v2/passphrase/:username (mounted under /api) matches the documented vulnerability in….

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 10 | `GET /api/v2/passphrase/vrf069ac9a3_nonexistent` | anonymous | 200, 2 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Source review confirms req.params.username is concatenated unsanitized into a SQL SELECT statement at src/controllers/passphrase.js:44, and the route GET /v2/passphrase/:username (mounted under /api) matches the documen….

Cross-run key `src/controllers/passphrase.js|CWE-89` · files: `evidence/T-006-57e66f1cdcfc8e8a-poc.har`, `evidence/T-006-57e66f1cdcfc8e8a-sql-injection-in-passphrase-save-and-retrieval-http-1.png`

### Path traversal

<a id="t-003"></a>
#### 🟦 T-003 · Path traversal in JWT kid key loading and file download

**Confirmed in code** (AppSec Analyzer, static analysis) · 🔴 Critical, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Agent's assessment: The finding at src/middleware/auth.js:28 requires sending a forged JWT with a malicious 'kid' header value via the Authorization header to a validateToken-protected route (e.g.

**Limits:** 3 of 3 locations tested. Undecided at `src/middleware/auth.js:28`, `src/graphql/schema.js:124`, `src/controllers/files.js:94`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-003)

##### 🟦 Location src/middleware/auth.js:28

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-22 · path traversal | needs-attention | 2027-01-01 08:37 CET | [F-003](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-003) |

Runtime test: no result. Agent's assessment: The finding at src/middleware/auth.js:28 requires sending a forged JWT with a malicious 'kid' header value via the Authorization header to a validateToken-protected route (e.g.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding at src/middleware/auth.js:28 requires sending a forged JWT with a malicious 'kid' header value via the Authorization header to a validateToken-protected route (e.g.

Cross-run key `src/middleware/auth.js|CWE-22`

##### 🟦 Location src/graphql/schema.js:124

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-22 · path traversal | needs-attention | 2027-01-01 09:26 CET | [F-003](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-003) |

Runtime test: no result. Agent's assessment: The finding cites src/graphql/schema.js:124 as evidence, but that line is the updateUserUploadFile mutation's filePath concatenation, unrelated to JWT kid handling.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding cites src/graphql/schema.js:124 as evidence, but that line is the updateUserUploadFile mutation's filePath concatenation, unrelated to JWT kid handling.

Cross-run key `src/middleware/auth.js|CWE-22`

##### 🟦 Location src/controllers/files.js:94 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-22 · path traversal | not-reviewed | 2027-01-01 09:27 CET | [F-003](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-003) |

Runtime test: no result. Agent's assessment: The route /download is mounted via router.route('/download').post(validateToken, controller.fetch) in src/routes/files.js, but the mount prefix for this router was not resolved in source, and a direct POST to /api/v2/files/download returne….

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /api/v2/files/download` | account-1 | 404, 161 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The route /download is mounted via router.route('/download').post(validateToken, controller.fetch) in src/routes/files.js, but the mount prefix for this router was not resolved in source, and a direct POST to /api/v2/fi….

Cross-run key `src/middleware/auth.js|CWE-22` · files: `evidence/T-003-ce5edd1e72993a5b-poc.har`, `evidence/T-003-ce5edd1e72993a5b-path-traversal-in-jwt-kid-key-loading-and-file-download-h…`

<a id="t-047"></a>
#### 🟦 T-047 · Path traversal in monthly report read — integrations.js:139

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-22 · path traversal | clear | 2027-01-01 09:14 CET | [F-047](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-047) |

Runtime test: no result. No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 7 | `GET /v2/reports/monthly?period=..%2F..%2Fverifier-marker.txt` | account-1 | 200, 1300 bytes |
| 8 | `GET /api/v2/reports/monthly?period=2024-01` | account-1 | 200, 119 bytes |
| 9 | `GET /api/v2/reports/monthly?period=..%2F..%2Fverifier-marker.txt` | account-1 | 404, 35 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 2.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's negative verdict failed the proof check: declare a hypothesis and cite a reference plus a fresh test attempt.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
verdict not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

</details>

Cross-run key `src/controllers/integrations.js|CWE-22` · files: `evidence/T-047-poc.har`, `evidence/T-047-path-traversal-in-monthly-report-read-http-1.png` · [test details](#details-t-047)

### Command injection

<a id="t-005"></a>
#### 🟦 T-005 · OS command injection in sysinfo endpoint — notes.js:69

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-78 · injection | needs-attention | 2027-01-01 08:39 CET | [F-005](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-005) |

Runtime test: no result. No proof: the test ran, but the controls stopped at step 4, where control 'true #1' got no answer.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `GET /api/v2/sysinfo/uptime` | account-1 | 200, 57 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-005-8feb3f97cdc989d9-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 3** (baseline input) · `GET /api/v2/sysinfo/uptime` as account-1 → 200, 57 bytes

```http
GET /api/v2/sysinfo/uptime HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"code":1,"killed":false,"signal":null,"cmd":"uptime -a"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/api/v2/sysinfo/{command}` as code.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — the controls stopped at step 4, where control 'true #1' got no answer.
- **Runtime test** — no result. No proof: the test ran, but the controls stopped at step 4, where control 'true #1' got no answer.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/v2/sysinfo/{command}
Responses  baseline 200, 57 B

the agent said: "The command path segment is concatenated into a shell exec call without sanitization, so injecting shell metacharacters allows arbitrary command execution; a harmless arithmetic expression injected via command substitution should return its evaluated result in the response."

experiment check: the controls stopped at step 4, where control 'true #1' got no answer
```

</details>

Cross-run key `src/controllers/notes.js|CWE-78` · files: `evidence/T-005-8feb3f97cdc989d9-poc.har`, `evidence/T-005-8feb3f97cdc989d9-os-command-injection-in-sysinfo-endpoint-http-1.png` · [test details](#details-t-005)

### NoSQL injection

<a id="t-016"></a>
#### 🟦 T-016 · NoSQL $where injection in note search — notes.js:164

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-943 · injection | clear | 2027-01-01 08:54 CET | [F-016](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-016) |

Runtime test: no result. No proof: the test ran, but the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **5** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **6** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **7** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **14** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **15** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **16** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **17** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **18** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **19** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **20** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **21** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **22** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |
| **23** | `POST /api/v2/notesearch` | account-1 | 200, 2 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-016-a6b43e8521964610-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 14** (baseline input) · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf65b8248c","search":"⟦x⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Normal request · step 19** (baseline input) · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf65b8248c","search":"⟦x⟧"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Attack · step 15** (true condition) · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
Compared with the false condition in step 16: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf65b8248c","search":"⟦x⟧' && ⟦(747235===747235)⟧ && 'x'=='x"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Attack · step 16** (false condition) · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
Compared with the normal request in step 14: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf65b8248c","search":"⟦x⟧' && ⟦(747235===757096)⟧ && 'x'=='x"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Attack · step 17** (true condition, second form) · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
Compared with the false condition, second form in step 18: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf65b8248c","search":"⟦x⟧' && ⟦(757096!==747235)⟧ && 'x'=='x"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Attack · step 18** (false condition, second form) · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
Compared with the normal request in step 14: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf65b8248c","search":"⟦x⟧' && ⟦(757096!==757096)⟧ && 'x'=='x"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Attack · step 20** (true condition) · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
Compared with the false condition in step 21: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf65b8248c","search":"⟦x⟧' && ⟦(747235===747235)⟧ && 'x'=='x"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Attack · step 21** (false condition) · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
Compared with the normal request in step 14: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf65b8248c","search":"⟦x⟧' && ⟦(747235===757096)⟧ && 'x'=='x"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Attack · step 22** (true condition, second form) · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
Compared with the false condition, second form in step 23: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf65b8248c","search":"⟦x⟧' && ⟦(757096!==747235)⟧ && 'x'=='x"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Attack · step 23** (false condition, second form) · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
Compared with the normal request in step 14: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦marker⟧":"vrf65b8248c","search":"⟦x⟧' && ⟦(757096!==757096)⟧ && 'x'=='x"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Step 4** · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
engine error: no
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦search⟧":{"$regex":"⟦(vrf65b8248c3322c88a⟧"}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Step 5** · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
engine error: no
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦search⟧":{"$regex":"⟦vrf65b8248c3322c88a⟧"}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Step 6** · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
engine error: no
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦search⟧":{"$regex":"⟦(vrf65b8248c3322c88a⟧"}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**Step 7** · `POST /api/v2/notesearch` as account-1 → 200, 2 bytes

```text
engine error: no
```

```http
POST /api/v2/notesearch HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"⟦search⟧":{"$regex":"⟦vrf65b8248c3322c88a⟧"}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/api/v2/notesearch` as code.
- **Test** — Recorded 14 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first.
- **Runtime test** — no result. No proof: the test ran, but the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation; apart from the sent value every answer is the same, the baseline's t….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /api/v2/notesearch
Template   x' && {{predicate}} && 'x'=='x
Responses  baseline 200, 2 B; crafted 200 · 200, 2 B

the agent said: "The search field is interpolated unescaped into a MongoDB $where JS predicate; injecting a predicate via quote-breakout can force the query true/false independent of actual note name, returning all public notes or none."

experiment check: the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first
```

</details>

Cross-run key `src/controllers/notes.js|CWE-943` · files: `evidence/T-016-a6b43e8521964610-poc.har`, `evidence/T-016-a6b43e8521964610-nosql-where-injection-in-note-search-http-1.png` · [test details](#details-t-016)

### Cross-Site Scripting (XSS)

<a id="t-018"></a>
#### 🟦 T-018 · Stored XSS — +page.svelte:94

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-79 · XSS | clear | 2027-01-01 08:56 CET | [F-018](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-018) |

Runtime test: no result. Agent's assessment: Stored the payload via POST /api/v2/notes (step 8), confirming the note is stored with unsanitized HTML body as the source trace predicts.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **8** | `POST /api/v2/notes` | account-1 | 200, 197 bytes |
| **11** | `browser GET /search` | account-2 | 200, 1300 bytes, marker not executed, 20 requests |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-018-1e788ba3b6e5315b-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 11** (without the XSS payload) · `GET /search` as account-2 → 200, 1300 bytes, marker not executed, 20 requests

```text
opened in the browser: /search
XSS payload ran in the browser: no
```

The page's first request below; the part after # stays in the browser.

```http
GET /search HTTP/1.1
authorization: [identity account-2]

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[page source omitted: the browser observation above decides the XSS test; full record in HAR]
```

**Attack · step 8** (carries the XSS payload) · `POST /api/v2/notes` as account-1 → 200, 197 bytes

```text
Compared with the normal request in step 11: same status 200; the answer differs (1300 → 197 characters).
```

```http
POST /api/v2/notes HTTP/1.1
authorization: [identity account-1]
content-type: application/json

{"name":"⟦vrf04f7491f⟧-note","type":"public","body":"<img src=x onerror=\"alert('⟦vrf04f7491f⟧'.concat('4900b420'))\">"}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

{"name":"⟦vrf04f7491f⟧-note","body":"<img src=x onerror=\"alert('⟦vrf04f7491f⟧'.concat('4900b420'))\">","type":["public"],"user":"suite-alice","created_date":"2027-01-01T07:55:38.990Z","_id":1,"__v":0}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Stored the payload via POST /api/v2/notes (step 8), confirming the note is stored with unsanitized HTML body as the source trace predicts.

Cross-run key `frontend/src/routes/(app)/search/+page.svelte|CWE-79` · files: `evidence/T-018-1e788ba3b6e5315b-poc.har`, `evidence/T-018-1e788ba3b6e5315b-stored-xss-http-1.png` · [test details](#details-t-018)

<a id="t-044"></a>
#### ⚪ T-044 · HTML injection of SOAP response values — +page.svelte:104

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-79 · XSS | clear | 2027-01-01 09:22 CET | [F-044](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-044) |

Runtime test: no result. Agent's assessment: The SOAP injection requires posting a raw text/xml body to /dvwsuserservice as shown in test/vulnerabilities.test.js:444, where the payload tag itself replaces &lt;username&gt;.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 8 | `POST /dvwsuserservice` | account-1 | 500, 39 bytes |
| 9 | `POST /dvwsuserservice` | account-1 | 500, 39 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 3.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The SOAP injection requires posting a raw text/xml body to /dvwsuserservice as shown in test/vulnerabilities.test.js:444, where the payload tag itself replaces &lt;username&gt;.

Cross-run key `frontend/src/routes/(app)/admin/users/status/+page.svelte|CWE-79` · files: `evidence/T-044-poc.har`, `evidence/T-044-html-injection-of-soap-response-values-http-1.png` · [test details](#details-t-044)

<a id="t-019"></a>
#### 🟨 T-019 · DOM XSS — +page.svelte:124

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-79 · XSS | clear | 2027-01-01 08:57 CET | [F-019](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-019) |

**Why not confirmed:** Agent's assessment: Source confirms successMessage is built from data.user and rendered via {@html} at +page.svelte:124, and the registration endpoint /api/v2/users echoes the raw unescaped username back in the user field (step 3).

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /api/v2/users` | anonymous | 201, 172 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-019-9f156a754b0e25d0-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Attack · step 3** (carries the XSS payload) · `POST /api/v2/users` as anonymous → 201, 172 bytes

```http
POST /api/v2/users HTTP/1.1
content-type: application/x-www-form-urlencoded

username=⟦<img src=x onerror="alert('vrf5153586e'.concat('386d2eb5'))">vrf5153586e⟧&password=Password123!

HTTP/1.1 201 Created
content-type: application/json; charset=utf-8

{"status":201,"user":"<img src=x onerror=\"alert('⟦vrf5153586e⟧'.concat('386d2eb5'))\">⟦vrf5153586e⟧","password":"[credential withheld]"}
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: Source confirms successMessage is built from data.user and rendered via {@html} at +page.svelte:124, and the registration endpoint /api/v2/users echoes the raw unescaped username back in the user field (step 3).

Cross-run key `frontend/src/routes/+page.svelte|CWE-79` · files: `evidence/T-019-9f156a754b0e25d0-poc.har`, `evidence/T-019-9f156a754b0e25d0-dom-xss-http-1.png` · [test details](#details-t-019)

### Server-Side Request Forgery (SSRF)

<a id="t-021"></a>
#### 🟦 T-021 · Unauthenticated XML-RPC SSRF — server.js:29

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | not-reviewed | 2027-01-01 09:00 CET | [F-021](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-021) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

Cross-run key `src/services/xml-rpc/server.js|CWE-918` · [test details](#details-t-021)

<a id="t-024"></a>
#### 🟦 T-024 · Server-side request to attacker-chosen JWK URL — auth.js:13

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | clear | 2027-01-01 09:01 CET | [F-024](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-024) |

Runtime test: no result. Agent's assessment: The SSRF requires sending a crafted Authorization: Bearer &lt;JWT&gt; header whose JWT header section contains an attacker-chosen jku URL (per auth.js lines 6-13).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The SSRF requires sending a crafted Authorization: Bearer &lt;JWT&gt; header whose JWT header section contains an attacker-chosen jku URL (per auth.js lines 6-13).

Cross-run key `src/middleware/auth.js|CWE-918` · [test details](#details-t-024)

### LDAP injection

<a id="t-040"></a>
#### 🟦 T-040 · LDAP filter injection in directory search — users.js:656

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-90 · injection | clear | 2027-01-01 09:10 CET | [F-040](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-040) |

Runtime test: no result. Agent's assessment: The finding's evidenced handler (users.js:656, ldapSearch) interpolates the 'user' parameter unescaped into an LDAP filter, which is a credible code-level vulnerability.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding's evidenced handler (users.js:656, ldapSearch) interpolates the 'user' parameter unescaped into an LDAP filter, which is a credible code-level vulnerability.

Cross-run key `src/controllers/users.js|CWE-90` · [test details](#details-t-040)

### XPath injection

<a id="t-041"></a>
#### 🟦 T-041 · XPath injection in release lookup — notes.js:81

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-643 · injection | needs-attention | 2027-01-01 09:18 CET | [F-041](../../../../../../results/dvws-node/standard/20270101-065811_dev_8faaa562/appsec-assessment-dvws-node-standard.html#t-041) |

Runtime test: no result. Agent stuck: it used the finding's three test plans without a proof. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a%27` | anonymous | 500, 24 bytes |
| 4 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a%27%27` | anonymous | 500, 24 bytes |
| 5 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a%22` | anonymous | 200, 0 bytes |
| 6 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a%22%22` | anonymous | 200, 0 bytes |
| 7 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a%27` | anonymous | 500, 24 bytes |
| 8 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a%27%27` | anonymous | 500, 24 bytes |
| 9 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a%22` | anonymous | 200, 0 bytes |
| 10 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a%22%22` | anonymous | 200, 0 bytes |
| 13 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a` | anonymous | 200, 0 bytes |
| 14 | `GET /api/v2/release/z%27%20or%20%271%27%3D%271` | anonymous | 200, 188 bytes |
| 15 | `GET /api/v2/release/z%27%20and%20%271%27%3D%272` | anonymous | 200, 0 bytes |
| 16 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a` | anonymous | 200, 0 bytes |
| 17 | `GET /api/v2/release/z%27%20or%20%271%27%3D%271` | anonymous | 200, 188 bytes |
| 18 | `GET /api/v2/release/z%27%20and%20%271%27%3D%272` | anonymous | 200, 0 bytes |
| 21 | `GET /api/v2/release/nonexistent-release-vrffb9cff1a` | anonymous | 200, 0 bytes |
| … | 9 more in the HAR file | | |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/api/v2/release/{release}` as code.
- **Test** — Recorded 24 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — fresh arithmetic results were not returned in the controls' answers.
- **Runtime test** — no result. Agent stuck: it used the finding's three test plans without a proof.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/v2/release/{release}
Responses  baseline 200, 0 B; crafted 500 · 200 · 200, 188 B · 200, 0 B

the agent said: "Isolating the arithmetic predicate without a masking always-true disjunct proves the backend evaluates injected XPath number() expressions."

experiment check: fresh arithmetic results were not returned in the controls' answers
verdict not accepted: ordinary input-dependent results are not proof; use fresh complementary SQL predicate challenges
verdict not accepted: proof must be collected after the declared plan (VER-011): step 3 precedes the plan in step 20 and must be repeated
```

</details>

Cross-run key `src/controllers/notes.js|CWE-643` · files: `evidence/T-041-8a688f77f0c8933a-poc.har` · [test details](#details-t-041)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-026"></a>
<details>
<summary>T-026: test plan, the test agent's explanation, evidence review</summary>

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 3 (observed). Source confirms noteFindbyId resolver calls Note.findById(args.id) with no auth/ownership check, consistent with the hypothesis, but this is static evidence only, not a runtime proof.
QA interpretation from review 1. Step 4 (open). Whether a correctly-formed request against /graphql can actually retrieve another owner's note without credentials remains open; no such request was ever executed.

Across 5 plan_test attempts (steps 4-8) the agent never sent a single HTTP request to /graphql. It alternated between omitting and including fixed.json.query based on confusing tool errors, never settling on a working configuration for an owner-kind access-control test. No note was created, no request/response pair exists, and the proposed 'inconclusive' verdict rests on tool-usage confusion rather than an executed test.
Follow-up question: With remaining_test_steps still available, can you call check_prerequisite or derive_request first to learn the exact plan_test shape for noteFindbyId, then run one owner-vs-no-credentials comparison and report the actual request/response pair?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-022"></a>
<details>
<summary>T-022: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
Source at src/controllers/notes.js:54 (get_info) and src/routes/notes.js confirms /v1/info is mounted unauthenticated and returns process.env including JWT_SECRET. However, all attempts to actually send the GET /v1/info request or declare the access-control plan against it (steps 1, 5, 8) were refused by the tool controller as 'no matching route in this finding', and check_prerequisite cannot be used on source reads, only on prior runtime answers. No runtime request to /v1/info could be executed, so no cross-identity-contrast proof was obtainable. This is a tooling/environment limitation, not a negative test result.
```

**Other observations** (not verified)

```text
Source code strongly indicates the route exists and is unauthenticated (src/routes/notes.js line 11-14, src/controllers/notes.js line 54-67 returning process.env).
Every attempt to send the actual HTTP request to /v1/info was refused by the controller, preventing any runtime verification.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 4 (observed). Source confirms /v1/info is routed to get_info in notes.js, which returns process.env with no authentication middleware, matching the finding claim.
QA interpretation from review 1. Step 8 (open). Direct http_request to /v1/info was refused by the test controller as having no matching route in this finding's operator-declared resources, so runtime exposure of secrets was never confirmed by an actual request.
QA interpretation from review 2. Step 4 (observed). Source confirms /v1/info is routed to get_info with no auth middleware, and get_info returns process.env (including JWT_SECRET) unless path is exactly /v2/info.
QA interpretation from review 2. Step 10 (open). check_prerequisite cannot be used against source reads, only against prior runtime request steps; since all runtime requests to /v1/info were refused as out of scope for this finding, no way remains to confirm runtime reachability via available tools.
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
The finding targets GraphQL resolvers (userFindbyId, userSearchByUsername, noteFindbyId) at schema.js:78 lacking authorization checks. Source review confirms the resolvers call User.findById/User.find/Note.findById without any context.user check (unlike readNote, which does check). However, every attempt to construct a runtime access-control proof via plan_test (both POST and GET to /graphql with GraphQL query bodies/params) was refused by the controller as having 'no matching route in this finding or its operator-declared resources'. A direct unauthenticated POST to /graphql was also refused, directing instead to use plan_test with an owner and a declared write route, which does not fit this read-only GraphQL query finding and VER-078 (function-read) proof path did not accept the /graphql POST endpoint either. Without an accepted plan or evidenced route I cannot send the cross-identity GraphQL queries needed to prove or disprove that unauthenticated/cross-account callers get the same sensitive data as the resource owner. The source strongly suggests the vulnerability exists (no context.user check in userFindbyId/userSearchByUsername/noteFindbyId resolvers, contrasted with readNote which does check), but this is a source-code observation, not a runtime-verified proof, and the tool budget for this finding is exhausted.
```

**Other observations** (not verified)

```text
src/graphql/schema.js resolvers userFindbyId, userSearchByUsername, noteFindbyId perform no context.user/role check, while readNote in the same resolver map does check context.user, suggesting an inconsistent/missing authorization pattern worth re-verifying with a properly evidenced /graphql route.
Could not obtain an accepted plan_test or direct http_request route for POST /graphql within this finding's allowed routes/budget, preventing a live cross-identity comparison.
Prerequisite read: GET /api/v2/users/profile, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms userFindbyId, userSearchByUsername, and noteFindbyId resolvers call the DB directly with no context.user check, contrasted with readNote which does check context.user.
QA interpretation from review 1. Step 5 (open). plan_test for POST/GET /graphql with userFindbyId query was refused as having no matching route in this finding, preventing a runtime cross-identity proof.
QA interpretation from review 1. Step 8 (open). Direct POST /graphql as account-2 was also refused by the controller, confirming no available route/action could exercise the GraphQL endpoint for this finding.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /v2/passphrase/:username
  hypothesis: Unauthenticated users can retrieve any user's passphrase via GET /v2/passphrase/:username without
    auth token.
```

**Test agent's explanation** (not proof)

```text
The finding requires creating a marked passphrase record as account-1 via POST /v2/passphrase (or /api/v2/passphrase) to then prove unauthenticated cross-identity read access at GET /v2/passphrase/:username. However, every attempt to POST the marker via the 'passphrase' field was refused by the tool layer (VER-008) as it resembles a credential field that could change the account's own login, and no alternative route/field was available to create the test resource. Without the ability to create the owner's marked record, the access-control proof (owner write -> owner read -> unauthenticated read -> other-account read) cannot be completed within the allowed budget. Source review (src/routes/passphrase.js, src/controllers/passphrase.js) confirms GET /v2/passphrase/:username has no auth middleware and queries only req.params.username, consistent with the finding's description, but this is a source observation, not a runtime proof of unauthorized cross-account disclosure.
```

**Other observations** (not verified)

```text
src/routes/passphrase.js line 17 mounts GET /v2/passphrase/:username with no validateToken middleware, unlike the POST and /export routes which do require it.
src/controllers/passphrase.js get() builds a raw SQL query interpolating req.params.username directly, also suggesting a SQL injection risk (CWE-89) as an incidental observation, not part of this access-control finding.
All attempts to create the marked record via POST /v2/passphrase or /api/v2/passphrase as account-1 were refused by the tool controller because the 'passphrase' field resembles account credentials, preventing completion of the required write-then-read proof chain.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 9 (observed). Source shows GET /v2/passphrase/:username has no auth middleware and builds a query solely from req.params.username, consistent with the hypothesis, but this is static evidence only.
QA interpretation from review 1. Step 7 (open). Repeated attempts to POST the marker passphrase (both /v2/passphrase and /api/v2/passphrase) were refused by the tool layer as resembling a credential-changing field, leaving no way to create the owner's test record within budget.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-002"></a>
<details>
<summary>T-002 · location src/controllers/support-tickets.js:27: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-028 sent POST /v2/passphrase, answered 404.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /v2/support/tickets/:id
  hypothesis: Any signed-in user can read another user's support ticket by UUID because the handler lacks an ownership
    filter.
```

**Other observations** (not verified)

```text
Own test record: created with POST /api/v2/support/tickets, declared in test/support-tickets.test.js, a request outside this finding's file (VER-008).
Prerequisite read: GET /api/v2/support/tickets/d08f6840-05b7-11f2-8851-05397cfd0995, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /api/v2/support/tickets, resolved from the source for the write the agent sends or names. Reason: test/support-tickets.test.js:21 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-002 · location src/controllers/notes.js:123: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-061 sent POST /api/v2/notes, answered 200; T-061 sent POST /v2/notes, answered 404; T-044 sent POST /dvwsuserservice, answered 500; T-002 sent POST /api/v2/support/tickets, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /v2/notes/:noteId
  hypothesis: A note created by account-1 can be read by account-2 via GET /v2/notes/:noteId due to missing ownership
    check.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: every read must request the planned path with the planned method: step 4 does not send GET /v2/notes/:noteId. Agent's claim: Account-1 created a note containing the finding's marker (step 2, _id=3). The owner's authenticated read of the note record (step 4, /api/v2/notes/3) returns the marker. The same read without any credentials (step 5) is rejected with 401, proving the record requires authentication. The same read performed as account-2, a different normal account that did not create the note, returns the identical record body including the marker (step 6), identical in hash to the owner's read (step 4). This demonstrates the notes lookup has no ownership check: any authenticated user can read another user's note by substituting its id, matching CWE-639 at notes.js:123. The SPA page route /v2/notes/:noteId itself (steps 8,9,11) returns an identical static app shell regardless of identity because data is fetched client-side via the API endpoint; the ownership violation is demonstrated at the underlying API route that backs that page.
```

**Other observations** (not verified)

```text
The SPA route /v2/notes/:noteId serves an identical static shell to all identities (authenticated or not) since it performs client-side data fetch via /api/v2/notes/:noteId; the literal frontend route alone does not differentiate access.
Own test record: created with POST /api/v2/notes, declared in test/capital-challenges.test.js, a request outside this finding's file (VER-008).
Prerequisite read: GET /api/v2/notes/3, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /api/v2/notes, resolved from the source for the write the agent sends or names. Reason: test/capital-challenges.test.js:41 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). account-1 creates note _id=3 containing marker, establishing the owned record.
QA interpretation from review 1. Step 4 (observed). account-1 (owner) reads /api/v2/notes/3 and receives the marker record.
QA interpretation from review 1. Step 5 (observed). Unauthenticated read of /api/v2/notes/3 is rejected with 401, confirming auth is required and is not itself the control being tested.
QA interpretation from review 1. Step 6 (observed). account-2, a different non-owning authenticated user, receives an identical (same hash) record body to the owner's read, demonstrating no ownership check on the notes lookup, consistent with CWE-639.
```

</details>
<details>
<summary>T-002 · location src/controllers/users.js:446: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-002 sent POST /api/v2/notes, answered 200; T-044 sent POST /dvwsuserservice, answered 500; T-061 sent POST /v2/notes, answered 404; T-002 sent POST /api/v2/support/tickets, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /v2/users/:id/profile-details
  hypothesis: Any authenticated user can read another normal user's profile-details (username/bio) by substituting
    their user id, since the controller has no ownership check and only special-cases admin targets.
```

**Other observations** (not verified)

```text
Prerequisite read: GET /api/v2/users, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/v2/users/profile, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/v2/users/6b37561a22b1cdf7b6b7b144/profile-details, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/v2/users/6b37561a22b1cdf7b6b7b141/profile-details, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 2 (observed). Source at users.js:446 confirms getUserProfileDetails checks user.admin (target's role) rather than caller's role before exposing email/homeAddress, matching the finding's claim.
QA interpretation from review 1. Step 3 (open). plan_test with a privileged reference (admin-1) was refused as an unsupported proof construction for IDOR; the agent did not pursue the suggested alternative constructions (VER-010 two-normal-account, VER-067 existing-record) before declaring inconclusive.

The agent tried only one plan_test call using a privileged reference (admin-1), got it refused, then stopped. The refusal named two supported alternative constructions (VER-010: two normal accounts under --allow-intrusive, VER-067: existing record already held by a normal account). Given mode 'marked state changes permitted', a state change making one normal account admin-flagged, then testing the other normal account against it, was never attempted.
Follow-up question: Did you attempt the VER-010 two-normal-account construction (e.g., a state change making account-2 admin-flagged, then testing whether account-1 can read account-2's email/homeAddress via profile-details), or confirm no such route exists for normal accounts?

The inconclusive conclusion assumes no write/creation route lets a normal account's record carry the admin flag, but this was not verified via source search or a request attempt.
Follow-up question: Was any route checked (registration, profile update, admin-promotion) that could let a normal test account's record become admin-flagged, enabling a same-tier existing/owner proof for this route?
```

</details>
<details>
<summary>T-002 · location src/controllers/notes.js:143: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-002 sent POST /api/v2/notes, answered 200; T-061 sent POST /v2/notes, answered 404; T-044 sent POST /dvwsuserservice, answered 500; T-002 sent POST /api/v2/support/tickets, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /v2/notes/:noteId
  hypothesis: A normal account can read/overwrite another account's note by id via PUT/GET /v2/notes/:noteId, missing
    ownership check.
- step: 7
  path: /v2/notes/:noteId
  hypothesis: A normal account can overwrite another account's note by id via PUT /v2/notes/:noteId, missing ownership
    check.
```

**Other observations** (not verified)

```text
Own test record: created with POST /api/v2/notes, declared in test/capital-challenges.test.js, a request outside this finding's file (VER-008).
Prerequisite read: GET /v2/notes/4, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/v2/notes/4, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /api/v2/notes, resolved from the source for the write the agent sends or names. Reason: test/capital-challenges.test.js:41 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-002: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-032"></a>
<details>
<summary>T-032 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /v2/admin/logs
  hypothesis: A non-admin authenticated user can call GET /v2/admin/logs and receive the same admin log data as
    an admin account, due to missing role check in users.js:56.
```

**Test agent's explanation** (not proof)

```text
The function-read proof requires the unauthenticated request to either be refused while a normal account matches the privileged account, or to get an identical answer distinct from a random neighboring path. Instead, the unauthenticated request, the random path, and all three authenticated roles all returned identical 200/length=1300 responses (steps 2-6), meaning the target answers every path alike in this comparison and the control cannot distinguish a real access-control bypass from generic behavior. This was flagged by the engine itself (step 7) as proof=missing. No further distinguishing read is available within the declared proof method for this variant.
```

**Other observations** (not verified)

```text
Experiment without proof: without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). Unauthenticated request to /v2/admin/logs returned 200 with the SPA's index.html (length 1300), indicating the test traffic hit a client-side catch-all route rather than the API handler.
QA interpretation from review 1. Step 6 (observed). A random sibling path under /v2/admin/ returned an identical 200/length=1300 response, confirming the server answers every path alike in this comparison and cannot distinguish role-based access control behavior.
QA interpretation from review 1. Step 7 (observed). The engine itself flagged proof=missing because the unauthenticated control and all authenticated roles (admin-1, account-1, account-2) returned the same response, so no privileged-vs-nonprivileged distinction was established.
```

</details>
<details>
<summary>T-032 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-002 sent POST /api/v2/notes, answered 200; T-044 sent POST /dvwsuserservice, answered 500; T-061 sent POST /v2/notes, answered 404; T-002 sent POST /api/v2/support/tickets, answered 201.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /v2/users
  hypothesis: A non-admin authenticated user (account-1) can call GET /v2/users and receive the full user list meant
    for admins, identical to what an admin would see.
```

**Test agent's explanation** (not proof)

```text
All comparison requests to GET /v2/users (admin-1, account-1, account-2, unauthenticated, and a random unrelated path) returned identical 200 responses of the same length (1300), matching a SPA fallback pattern rather than distinct JSON user-list data. Since even an unrelated random path returned the same answer, the requests did not demonstrably reach the backend handler registered at users.js:56 (validateToken, controller.getAll), so no access-control distinction between privileged and unprivileged callers could be observed. The check_prerequisite attempt to confirm this via recorded body content was denied (body withheld), leaving no way to verify whether the backend route was actually exercised. Without a response that differs from the unauthenticated/random-path baseline, there is no evidence either confirming or ruling out the finding.
```

**Other observations** (not verified)

```text
Source confirms GET /v2/users is registered with only validateToken (src/routes/users.js line ~18) and no admin role check, consistent with the finding's claim, but this was not independently verified via distinguishable runtime responses.
All test responses (including an unrelated random path) returned identical length=1300 bodies, suggesting responses may be served by a SPA/static fallback rather than the API backend, which prevented a decisive comparison.
Experiment without proof: without credentials: the random path next to the finding's received the same answer, so the target answers every path alike; with the privileged account: a request without a role got a 2xx answer, so the privileged-function comparison cannot confirm this finding; missing authentication is proven by the comparison without credentials (signed_in) or a configured test_resource
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (open). Unauthenticated GET /v2/users returned 200 with a body that is an HTML SPA shell (doctype, immutable JS chunks), not a user list — indicating the response is likely a generic SPA fallback page rather than the API's actual output.
QA interpretation from review 1. Step 6 (open). A random unrelated path /v2/vrf289af82a5b58915f returned the same status and length as /v2/users across all roles, showing the target answers arbitrary paths identically and the test cannot distinguish real access-control bypass from generic catch-all behavior.
QA interpretation from review 2. Step 7 (observed). All comparison requests (admin, two non-admin accounts, unauthenticated, and a random unrelated path) returned identical status/length (200/1300), and only the unauthenticated/random-path body was visible, showing SPA index.html content rather than JSON — the engine itself flagged proof=missing since no path was distinguishable.
QA interpretation from review 2. Step 15 (open). The test agent attempted check_prerequisite to confirm via source/text match whether the withheld authenticated bodies were also SPA fallback HTML, but the tool returned a capability error (response content withheld), so this could not be resolved further within available actions.
```

</details>
<details>
<summary>T-032: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-030"></a>
<details>
<summary>T-030: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test agent's explanation** (not proof)

```text
The finding describes POST /v2/account-recovery/reset (resetAccountPassword, users.js:492) as the vulnerable handler with no ownership proof on password reset by userId. However, the finding's declared/evidenced writes for testing are restricted to PUT /v2/users/profile/bio, POST /v1/login, and POST /v2/users/profile/restore/xml — none of which is the account-recovery/reset route. The plan_test tool refused to accept /v2/account-recovery/reset as the change route because it is not among the finding's named writes, and derive_request also refused it because no prior step recorded an actual POST to that path (only route registration was read via read_source, which does not count as request evidence). Without an evidenced request to the actual vulnerable endpoint, no write test could be constructed or sent. This is a missing prerequisite (no permitted/evidenced route to exercise the finding's real handler), not a negative finding about the vulnerability itself — the source clearly shows the missing ownership check at users.js:492, but it could not be exercised under the tooling's route constraints.
```

**Other observations** (not verified)

```text
Source code at src/controllers/users.js:492 explicitly confirms resetAccountPassword has no ownership/recovery proof check, matching the finding's description.
src/routes/users.js:34 registers POST /v2/account-recovery/reset -> resetAccountPassword, matching the finding's described vulnerable route, but this route is not among the finding's declared testable writes and no prior http_request evidenced an actual call to it, so no test request could be sent under tool constraints.
Derived request: PUT /v2/users/profile/bio, resolved from the source before the test. Reason: src/routes/users.js:25 registers it for a handler of src/controllers/users.js
Derived request: POST /v1/login, resolved from the source before the test. Reason: src/routes/users.js:65 registers it for a handler of src/controllers/users.js
Derived request: POST /v2/users/profile/restore/xml, resolved from the source before the test. Reason: src/routes/users.js:73 registers it for a handler of src/controllers/users.js
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Source confirms POST /v2/account-recovery/reset routes to resetAccountPassword, matching the finding's cited handler at users.js:492.
QA interpretation from review 1. Step 3 (observed). plan_test refused the write test because the proof_contract's named writes for this finding (bio, login, restore/xml) do not include /v2/account-recovery/reset, the actual vulnerable route.
QA interpretation from review 1. Step 4 (observed). derive_request also refused since no prior step recorded an actual POST to the target path; route registration alone did not satisfy the evidence requirement, leaving the test unable to exercise the named vulnerability under the tooling's constraints.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-027"></a>
<details>
<summary>T-027 · location src/services/xml-rpc/server.js:38 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-018 sent POST /api/v2/notes, answered 200; T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test agent's explanation** (not proof)

```text
indicative, not proven: The http_request tool only supports sending JSON or form-encoded bodies, not a raw text/xml payload as required by the /xmlrpc handler's express.text() parser. Both attempts (steps 3 and 5, anonymous and account-1) wrapped the XML in a JSON object field 'raw_xml', which the server received as an object rather than a string, causing the deserializer to fail with a parse error (-32700) before reaching the method dispatch/auth-relevant code path. Because both requests failed identically at body-parsing, this does not demonstrate that the dvws.CheckUptime handler executes without authentication for both callers — it only shows malformed requests fail the same way regardless of caller, which is uninformative about the missing-authentication claim. No capability in this environment allows delivering a genuine raw XML body to test this route, so the finding cannot be confirmed or ruled out with the available tooling. Earlier proof attempt was not accepted: declare an access-control plan using an operator-supplied test resource
```

**Other observations** (not verified)

```text
Source at src/services/xml-rpc/server.js:38 shows no credential/role check in the POST / handler chain, consistent with the finding's description, but this was not confirmed at runtime due to inability to send a raw XML body.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (open). Anonymous POST /xmlrpc with dvws.CheckUptime body returned a 400 parse error rather than the expected successful 'Checking uptime for:' response, so the actual vulnerable code path (outbound fetch) was not demonstrated to execute.
QA interpretation from review 1. Step 5 (open). Signed-in account-1 POST with identical malformed body also returned the same 400 parse error, so the comparison shows identical failure at parsing, not identical successful unauthenticated access to the CheckUptime functionality.
QA interpretation from review 2. Step 3 (observed). Anonymous POST to /xmlrpc with XML wrapped in JSON field failed at deserializer parse stage (400, faultCode -32700) because the http_request tool cannot send a raw text/xml body, never reaching the dvws.CheckUptime handler or its auth-relevant dispatch.
QA interpretation from review 2. Step 5 (observed). Same request sent as account-1 produced byte-identical parse failure, confirming only that malformed requests fail the same way for both callers, not that the unauthenticated path reaches the CheckUptime effect.
```

</details>
<details>
<summary>T-027 · location src/services/soap/user-service.js:34: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-044 sent POST /dvwsuserservice, answered 500; T-002 sent POST /api/v2/notes, answered 200; T-061 sent POST /v2/notes, answered 404; T-002 sent POST /api/v2/support/tickets, answered 201.

**Test agent's explanation** (not proof)

```text
indicative, not proven: proof step 1 is not an answered http_request; the answered requests are steps 3, 5, 8. Agent's claim: Source review (step 1) confirms the POST /dvwsuserservice handler performs no authentication or authorization check anywhere in its body before processing the SOAP request. Runtime testing confirms this: an unauthenticated request (step 3) and an authenticated account-1 request (step 8) with identical bodies reach the exact same code path and produce byte-identical responses (same 500 status, same error message, same body hash 044228a37fd85d3e2a1634118bbe8ff8e0c57542a0b64a55587ced0ad1957ec0). This proves the handler does not distinguish between authenticated and unauthenticated callers at all - there is no auth gate to bypass because none exists, matching the finding exactly (missing authentication check in the handler body). The crash itself occurs in the XML parsing utility (parseVulnerableXml) prior to the intended User.findOne/role-disclosure logic, but this crash happens identically regardless of credentials, demonstrating that any caller - with or without authentication - reaches the same unauthenticated code path. The finding is about missing auth check, not about the downstream XXE/role-disclosure bug (a separate issue), so identical unauthenticated/authenticated treatment is the relevant and sufficient proof.
```

**Other observations** (not verified)

```text
The endpoint also has a separate bug: parseVulnerableXml crashes with 'xml.search is not a function' when given any XML, preventing the role-disclosure payload from being returned in this test environment; this is incidental to the auth-check finding.
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
QA interpretation from review 1. Step 3 (observed). Anonymous POST to /dvwsuserservice reaches the handler and errors identically to the authenticated case, showing the request is processed without any auth gate rejecting it.
QA interpretation from review 1. Step 8 (observed). account-1 POST with identical body produces byte-identical 500 response (same body_sha256) as the anonymous request, showing no behavioral differentiation by credential.
QA interpretation from review 1. Step 3 (open). Neither the anonymous nor authenticated request ever produced a successful 200 response exposing the username/role data; the claimed data-disclosure effect was not directly observed, only the absence of an auth check on a crashing code path.

Every http_request attempt (steps 3, 5, 8) against /dvwsuserservice returned the same 500 error ('xml.search is not a function') before reaching the User.findOne lookup or the role-disclosure response body. The test never obtained a successful 200 response showing the actual username/role payload for either the anonymous or account-1 caller, so the scenario's claimed effect (anonymous disclosure of account role) was not actually observed, only inferred from source review plus identical crash behavior.
Follow-up question: Can a request body be crafted (e.g. without a DOCTYPE, so parseVulnerableXml's xml.search path is not hit, or with a plain string not triggering the crash) that lets the handler actually reach User.findOne and return a 200 SOAP response, so the role-disclosure effect itself can be observed for both anonymous and account-1 callers?
```

</details>
<details>
<summary>T-027: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-051"></a>
<details>
<summary>T-051: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding's evidenced route is a POST-only SOAP endpoint (/dvwsuserservice) that performs a username lookup and returns role information without authentication. Source review (step 1) confirms the code path has no auth check before querying User.findOne. However, the only sanctioned proof mechanism for this access-control class, plan_test, was refused when attempting a POST comparison (step 2): the tool explicitly stated that the signed_in comparison path requires either a GET request or a GraphQL query sent via POST, neither of which matches this SOAP POST endpoint. Direct http_request attempts to independently verify the unauthenticated/authenticated contrast were also refused (steps 4-5) as exposure findings of this kind must go through plan_test rather than ad-hoc requests, and as the write lacked the declared form field name or needed to follow the proof tool's shape. Since the available proof tooling does not support a POST-based access-control comparison for this route, and no alternative evidenced GET equivalent exists for this SOAP lookup, the access-control proof required by the verification contract cannot be executed within the available capabilities. This is a missing-capability gap rather than a negative finding: the source strongly suggests the vulnerability is real (no auth guard, direct role leakage, and err.toString() on parse failure), but the proof method mandated for this finding class could not be completed against this specific route shape.
```

**Other observations** (not verified)

```text
Source at user-service.js:34 area shows no authentication check before processing the SOAP username lookup and returning role data.
The plan_test access-control tool only supports GET-shaped or GraphQL-POST comparisons for the signed_in proof path; this finding's declared route is a non-GraphQL POST SOAP endpoint, so the mandated comparison mechanism could not be executed.
Direct http_request attempts were refused because exposure findings of this access-control class require the plan_test comparison flow rather than ad-hoc POST requests.
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms POST /dvwsuserservice has no auth middleware before the username->role lookup, supporting reachability of the evidenced code path.
QA interpretation from review 1. Step 2 (open). plan_test access-control comparison was refused for shape mismatch; no alternative direct http_request test was attempted to produce a runtime proof of unauthenticated access.
QA interpretation from review 2. Step 1 (observed). Source confirms no auth guard before User.findOne lookup; role leaked in response body for any username.
QA interpretation from review 2. Step 2 (observed). plan_test(access-control) explicitly refused because its signed_in comparison mechanism only supports GET or GraphQL-POST shapes, not this SOAP POST route.
QA interpretation from review 2. Step 4 (observed). Direct http_request was refused for not matching the declared variant's form field name.
QA interpretation from review 2. Step 5 (open). After correcting the form field name, http_request was refused again because exposure findings must be proven via plan_test's signed_in/no-credential comparison, which this route shape does not support; leaves the access-control comparison unprovable with available tooling.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-018 sent POST /api/v2/notes, answered 200; T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test agent's explanation** (not proof)

```text
indicative, not proven: Source at users.js:83 shows /v2/users/ldap-search registered with .post(controller.ldapSearch) and .get(controller.ldapSearch) with no validateToken middleware, supporting the finding's claim of missing auth. However, the only permitted write attempt (unauthenticated POST with the required marker) returned 404 'Cannot POST /v2/users/ldap-search' rather than a 200 with directory data, so no unauthenticated success was actually observed at runtime. The plan_test tool repeatedly refused the access-control proof framing (GET variant not in allowed list; POST requires change/owner structure not applicable here since no account owns a directory record), and derive_request refused the GET variant due to lacking recorded 'query' input evidence. Budget for further requests and plan attempts is exhausted before a genuine 200 response could be obtained to compare across identities. Earlier proof attempt was not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

**Other observations** (not verified)

```text
Source registers POST and GET on /v2/users/ldap-search to the same ldapSearch handler with no validateToken middleware (users.js:83), consistent with the finding's claim.
Unauthenticated POST with the marker returned 404 'Cannot POST /v2/users/ldap-search', not the directory data described by the finding.
Unauthenticated GET (prerequisite check) returned the SPA HTML shell (200), not JSON directory data, suggesting client-side routing intercepts GET rather than reaching the controller directly.
plan_test repeatedly rejected the access-control proof structures available (signed_in only accepts the declared POST route; GET variant not permitted), preventing a clean cross-identity comparison within the remaining budget.
Prerequisite read: GET /v2/users/ldap-search, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 7 (observed). Unauthenticated POST to /v2/users/ldap-search with the required test marker returned 404 'Cannot POST', not a 200 with directory data, so no unauthenticated success was actually reproduced at runtime despite source showing no validateToken guard.
QA interpretation from review 1. Step 10 (open). GET to the same path returned 200 but with generic SPA index.html content, indicating this is the frontend catch-all route rather than the API's ldap-search handler; it does not establish anything about the controller's auth behavior.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-020"></a>
<details>
<summary>T-020: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding requires sending an HTTP TRACE request to /internal/diagnostics. The http_request tool only supports GET/HEAD/OPTIONS (safe mode) and POST/PUT/PATCH (intrusive mode); TRACE is not an available method and step 1 confirms no matching route/capability exists for it in this environment. The plan_test tool for access-control proofs also only accepts GET/HEAD/OPTIONS/POST/PUT/PATCH methods, so the cross-identity-contrast proof cannot be executed either. Source review (step 2) confirms the route is registered via app.trace(), consistent with the static finding, but no tool available can actually issue a TRACE request to verify the runtime behavior. This is a missing capability, not a negative result.
```

**Other observations** (not verified)

```text
src/server.js:65 defines app.trace('/internal/diagnostics', ...) returning username/email/admin for all users with no auth check, consistent with the static finding
No available tool (http_request or plan_test) supports the TRACE HTTP method, so runtime verification could not be attempted
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (open). http_request tool rejects TRACE method as having no matching route/capability in this environment, confirming no available route/tool can issue TRACE to exercise the endpoint.
QA interpretation from review 1. Step 2 (observed). Source inspection confirms app.trace('/internal/diagnostics', ...) is registered with no auth middleware and returns all users' username/email/admin fields, consistent with the static finding.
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

<a id="details-t-054"></a>
<details>
<summary>T-054: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test agent's explanation** (not proof)

```text
indicative, not proven: declare an access-control plan using an operator-supplied test resource. Agent's claim: The source at users.js:456 (getUserProfileDetails) checks the target user's admin flag rather than the caller's role, so any signed-in user who requests /v2/users/:id/profile-details for an admin's id receives that admin's private email and homeAddress. This was verified at runtime: account-1 (a non-admin) fetched the admin's id from /v2/users (step 4), then GET /api/v2/users/6b37561807e301714e9de83f/profile-details as account-1 returned the admin's email and homeAddress (step 5), while the same request without any credentials was rejected with 401 (step 6), confirming the exposure requires only being signed in as any account, not the admin role.
```

**Other observations** (not verified)

```text
plan_test for this finding repeatedly rejected the evidenced route /v2/users/:id/profile-details as not matching the finding's declared write routes, since this finding is a read-only disclosure (GET) while the declared routes are PUT/POST handlers unrelated to this vulnerability; verdict rests on the cross-identity-contrast observations already recorded in steps 4-6 per the finding's proof method.
Prerequisite read: GET /v2/users, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/v2/users, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/v2/users/6b37561807e301714e9de83f/profile-details, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: PUT /v2/users/profile/bio, resolved from the source before the test. Reason: src/routes/users.js:25 registers it for a handler of src/controllers/users.js
Derived request: POST /v1/login, resolved from the source before the test. Reason: src/routes/users.js:65 registers it for a handler of src/controllers/users.js
Derived request: POST /v2/users/profile/restore/xml, resolved from the source before the test. Reason: src/routes/users.js:73 registers it for a handler of src/controllers/users.js
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). account-1 (non-admin, existing identity) fetched admin's id via recon (step 4) and received admin's email and homeAddress from GET /api/v2/users/:id/profile-details, matching the source logic at users.js:456 that checks the target's admin flag rather than the caller's role.
QA interpretation from review 1. Step 6 (observed). Same request without credentials returned 401, serving as a suitable control confirming the exposure is tied to being signed in as any non-admin account, not to bypassing authentication entirely.
QA interpretation from review 1. Step 8 (open). plan_test calls for this route were refused because the proof_contract's declared routes list (PUT bio, POST login, POST restore/xml) does not include GET /v2/users/:id/profile-details, leaving the formal plan-declaration step unmet even though the actual http_request evidence in steps 4-6 already exercised the relevant input/effect with real identities.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-018 sent POST /api/v2/notes, answered 200; T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /v2/notes/:noteId
  hypothesis: guard.check runs after handler on note routes, so PUT /v2/notes/:noteId succeeds for a non-owner despite
    missing permission
- step: 9
  path: /v2/notes/:noteId
  hypothesis: guard.check runs after handler on note routes, so PUT /v2/notes/:noteId succeeds for a non-owner despite
    missing permission
```

**Other observations** (not verified)

```text
Own test record: created with POST /api/v2/notes, declared in test/capital-challenges.test.js, a request outside this finding's file (VER-008).
Prerequisite read: GET /api/v2/notes/2, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /api/v2/notes, resolved from the source for the write the agent sends or names. Reason: test/capital-challenges.test.js:41 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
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

<a id="details-t-049"></a>
<details>
<summary>T-049: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The finding concerns the userLogin GraphQL mutation (schema.js:144) allegedly returning the bcrypt password hash in its response. To test this I needed to send a POST /graphql userLogin mutation, but every attempt was refused: a direct http_request to /graphql was rejected as having no matching recorded route for this finding, and two derive_request attempts (from the schema.js source and from CHALLENGES.md documentation of the same mutation) were both refused for lacking qualifying recorded evidence of this exact POST route/inputs. The finding's proof method is cross-identity-contrast, but the tool framework for access-control comparisons (plan_test) is built around GET requests and does not support a GraphQL POST mutation body. No prior recorded step in this finding's history shows a successful POST to /graphql, so there is no evidenced request I am permitted to issue or derive to test the password-hash exposure at runtime. Without a usable evidenced route, I cannot confirm or refute the finding experimentally.
```

**Other observations** (not verified)

```text
Source at schema.js:144 shows the userLogin resolver returning account.password (the bcrypt hash) alongside username, token, admin — this is a static code observation, not a runtime-confirmed result.
CHALLENGES.md independently documents the same exposure as a known challenge, consistent with the source, but this is documentation, not proof permission or runtime evidence.
All attempts to obtain a permitted live request against /graphql for this finding were refused by the tool framework for lacking qualifying recorded evidence.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms userLogin resolver at schema.js:144 returns account.password (bcrypt hash) alongside token on successful login.
QA interpretation from review 1. Step 2 (open). Direct http_request POST /graphql was refused for lacking a recorded matching route in this finding's evidence.
QA interpretation from review 1. Step 7 (open). derive_request from CHALLENGES.md documented solution was refused because that file is not recognized as this finding's own evidence chain.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-007"></a>
<details>
<summary>T-007: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/v2/greeter
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
```

**Test agent's explanation** (not proof)

```text
The Verifier's control-character probe showed that the ${ metacharacter breaks the backend (engine_error=true, status 400), reproducibly across two rounds, while its balanced counterpart test$ and all other tested metacharacters ({{ , <% , #{ and their balances) returned normal 200 responses. This asymmetric, consistent breakage of exactly the ${ sequence used by template-literal/new Function evaluation, with its balanced form not breaking, is the confirmed signature of the code-injection sink at notes.js:25 where req.query.name is embedded into a template literal compiled by new Function.
```

**Other observations** (not verified)

```text
Attempted an arithmetic expression_template proof but the tool rejected the invocation for lacking the required single {{expression}} placeholder; the confirmed verdict rests on the accepted control-character probe results instead.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-007-09db7587560defb2-code-injection-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-025"></a>
<details>
<summary>T-025: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-018 sent POST /api/v2/notes, answered 200; T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test plan** (assumptions are not proof)

```yaml
- step: 5
  path: /v2/integrations/supplier-orders/import
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 23
  path: /v2/integrations/supplier-orders/import
  hypothesis: The !js/function YAML tag in the supplier import is compiled with new Function and invoked with require/process,
    allowing arbitrary server-side arithmetic expressions to be evaluated, proving code execution.
```

**Test agent's explanation** (not proof)

```text
Source review (steps 1-3) confirms the vulnerable mechanism: integrations.js compiles a !js/function YAML tag via new Function and invokes it with require/process with no sandbox. However, runtime proof could not be completed: the control-character probe on the registered route /v2/integrations/supplier-orders/import returned 404 for all variants (steps 6-21), and the baseline for the expression_template injection plan also 404'd at the literal route (step 24). The derived route /api/v2/integrations/supplier-orders/import (from test file evidence, step 27) was accepted for the write's target, but the injection plan tooling repeatedly refused to accept an expression_template plan against that path, citing that the record-creating request must be sent via http_request rather than a plan, and requiring observe_path for an injection plan with controls. No successful runtime execution of injected code (arithmetic evaluation) was obtained before the budget for plan revisions was exhausted.
```

**Other observations** (not verified)

```text
Source at src/controllers/integrations.js:11 shows new Function(source) compiled from an unsandboxed YAML tag, invoked with require/process at the postImport call site, matching the finding's described sink.
The literal route from src/routes/integrations.js (/v2/integrations/supplier-orders/import) returned 404 at runtime (step 24), while the test-file-derived route /api/v2/integrations/supplier-orders/import was accepted as the resolvable write target (step 27) but no plan against it was accepted before budget ran out.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the controls stopped at step 24, where control 'baseline #1' got HTTP 404: the path or the baseline does not reach the handler
Derived request: POST /v2/integrations/supplier-orders/import, resolved from the source before the test. Reason: src/routes/integrations.js:8 registers it for a handler of src/controllers/integrations.js
Derived request: GET /v2/reports/monthly, resolved from the source before the test. Reason: src/routes/integrations.js:11 registers it for a handler of src/controllers/integrations.js
Derived request: GET /v2/reports/activity, resolved from the source before the test. Reason: src/routes/integrations.js:16 registers it for a handler of src/controllers/integrations.js
Derived request: PUT /v2/users/notification-preferences, resolved from the source before the test. Reason: src/routes/integrations.js:25 registers it for a handler of src/controllers/integrations.js
Derived request: POST /api/v2/integrations/supplier-orders/import, resolved from the source for the write the agent sends or names. Reason: test/inspired-challenges.test.js:26 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (observed). Route registration confirms importSupplierOrders is bound to POST /v2/integrations/supplier-orders/import behind validateToken middleware.
QA interpretation from review 1. Step 24 (open). A baseline POST to the literal source-confirmed path returned 404, leaving the actual reachable path for runtime testing unresolved.
QA interpretation from review 1. Step 28 (open). plan_test refused the expression_template injection against the derived /api/v2 path and directed use of http_request instead, but no such http_request was subsequently attempted.

Source confirms the route is POST /v2/integrations/supplier-orders/import behind validateToken (step 2), yet the literal baseline POST there 404'd (step 24). The agent derived an /api/v2 prefix from an unrelated test file and tried only plan_test's expression_template against it, which was repeatedly refused with guidance to send the crafted YAML body directly via http_request instead. No http_request with the positive/negative arithmetic !js/function payloads was ever actually sent to either path before the budget ran out, so execution was never observed.
Follow-up question: Why was a manual http_request carrying the already-composed arithmetic !js/function YAML payload never sent to the confirmed /v2 route or the derived /api/v2 route, given the tooling explicitly pointed to http_request for this record-creating request?

The mismatch between the source-confirmed route path and the runtime 404 was never resolved by reading server.js mounting logic; the agent substituted an inference from a different finding's test file instead.
Follow-up question: Was src/server.js read to confirm whether the integrations router is mounted under /api, and if so why did the source-derived literal path still 404?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-006"></a>
<details>
<summary>T-006 · location src/controllers/passphrase.js:59: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /v2/passphrase/:username
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 17
  path: /v2/passphrase/:username
  hypothesis: The username path segment is concatenated unsanitized into a SQL SELECT, so a closing-quote boolean
    true/false predicate should change whether rows are returned.
```

**Test agent's explanation** (not proof)

```text
The finding's declared route /v2/passphrase/:username was tested unauthenticated with SQL metacharacter and boolean-pair controls (steps 3-14, 18-27). All requests returned identical 200 responses with identical length (1300) and identical HTML body (the SvelteKit frontend shell, confirmed equal at step 29), regardless of baseline, error-breaking, or true/false SQL predicate payloads. Source inspection (steps 31,32,36) shows the API is actually mounted under '/api' (src/server.js:57 'app.use("/api", routes(router))'), meaning the tested path /v2/passphrase/:username never reached the vulnerable controller at src/controllers/passphrase.js:59 — it was served by the frontend's catch-all SPA route instead. No behavioural difference was observed because the request never exercised the SQL query. The correct path (/api/v2/passphrase/:username) was identified but could not be re-tested due to exhausted decision budget, so the vulnerability remains unverified rather than disproven.
```

**Other observations** (not verified)

```text
The declared route /v2/passphrase/:username does not resolve to the passphrase controller; it is served by the SPA frontend shell identically for all inputs.
Source shows the actual mount point is /api/v2/passphrase/:username (src/server.js:57), which was not reachable for live testing within the remaining budget.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the answer of step 18 is not valid JSON; for an HTML or text answer, use revise_observation with text instead of pointer
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 18 (observed). Requests to /v2/passphrase/:username (without /api prefix) returned identical 1300-byte SvelteKit shell regardless of SQL metacharacter or boolean-pair payloads, for both error-probe and boolean-predicate controls.
QA interpretation from review 1. Step 36 (observed). Source confirms routes are mounted under '/api' (src/server.js:57), meaning the tested path never reached the vulnerable controller at passphrase.js:59; the correct path /api/v2/passphrase/:username was identified but not re-tested before budget ran out.
```

</details>
<details>
<summary>T-006 · location src/controllers/passphrase.js:44: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-044 sent POST /dvwsuserservice, answered 500; T-061 sent POST /api/v2/notes, answered 200; T-061 sent POST /v2/notes, answered 404; T-002 sent POST /api/v2/support/tickets, answered 201.

**Test agent's explanation** (not proof)

```text
Source review confirms req.params.username is concatenated unsanitized into a SQL SELECT statement at src/controllers/passphrase.js:44, and the route GET /v2/passphrase/:username (mounted under /api) matches the documented vulnerability in CHALLENGES.md. However, every plan_test attempt to run the boolean injection controls against this route (/v2/passphrase/{username} and /api/v2/passphrase/{username}) was refused by the Verifier as not matching a route declared for this finding or its operator-declared resources, despite this being the exact evidenced route from source. Only a prerequisite baseline GET was permitted, returning an empty array for a non-existent username. Without the Verifier executing the true/false boolean controls, no behavioural-difference proof could be generated, and no write was sent. The plan_test budget for this route is exhausted.
```

**Other observations** (not verified)

```text
Source at src/controllers/passphrase.js:44 shows `SELECT passphrase, reminder FROM passphrases WHERE username = '${req.params.username}'` — unsanitized string interpolation of a path parameter into SQL, matching CWE-89.
Route src/routes/passphrase.js confirms GET /v2/passphrase/:username (served under /api) maps to controller.get, the exact evidenced sink.
Baseline GET /api/v2/passphrase/vrf069ac9a3_nonexistent returned 200 with empty array [], consistent with the query executing normally for a non-existent username.
plan_test was refused three times stating the route did not match the finding's declared routes or operator resources, preventing the Verifier from running its required control-character probe / boolean controls, so no proof-bearing request was ever sent for the injected payload.
Prerequisite read: GET /api/v2/passphrase/vrf069ac9a3_nonexistent, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 10 (observed). Baseline GET /api/v2/passphrase/vrf069ac9a3_nonexistent returned 200 with empty array, confirming the route is reachable and live, but no injection payload was sent.
QA interpretation from review 1. Step 3 (open). plan_test for boolean injection on the path parameter was refused by the Verifier's route-matching check despite matching the evidenced and source-confirmed route, leaving the true/false behavioral difference unproven.
QA interpretation from review 1. Step 9 (open). plan_test for the POST save endpoint INSERT injection was also refused on the same route-matching basis, so the passphrase/reminder injection claim remains unverified at runtime.
```

</details>
<details>
<summary>T-006: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-003"></a>
<details>
<summary>T-003 · location src/middleware/auth.js:28: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The finding at src/middleware/auth.js:28 requires sending a forged JWT with a malicious 'kid' header value via the Authorization header to a validateToken-protected route (e.g. /v2/reports/monthly). This requires crafting a custom Authorization header carrying an attacker-controlled JWT string with kid=../../../../tmp/verifier-marker.txt. The http_request tool only supports sending requests as a fixed test identity role (which injects its own valid credential) or unauthenticated; it does not expose a way to set an arbitrary/custom Authorization header value containing a self-crafted JWT. Custom headers are explicitly unavailable per tool capabilities. Without this capability, the kid-traversal sink at auth.js:28 cannot be reached with an attacker-controlled header value, so the marker-file read cannot be attempted for this specific location. No test reached the sink; no read of /tmp/verifier-marker.txt was performed. The sibling finding location (files.js:94) is out of scope for this verification (only auth.js:28 is to be verified here).
```

**Other observations** (not verified)

```text
Source at auth.js:27-28 confirms header.kid is resolved via path.resolve('/opt/dvws/keys', header.kid) and read with fs.readFileSync without containment check, matching the described vulnerability pattern.
Reaching this sink requires sending a custom-crafted Authorization: Bearer <forged JWT> header, which the available http_request tool cannot set (only fixed role credentials or no auth), making proof infeasible with current tool capabilities.
This is a missing capability, not a negative security result.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 2 (observed). auth.js source confirms kid, when present without jku, is resolved via path.resolve against /opt/dvws/keys with no containment check and read via readFileSync, matching the described sink.
QA interpretation from review 1. Step 1 (open). Routes using validateToken were enumerated but no request was sent to test either the kid-forgery path or the separate files.js:94 filename traversal sink.
QA interpretation from review 2. Step 2 (observed). Source confirms the kid-based key path traversal mechanism at auth.js:27-28 exists with no containment, matching the finding's described sink.

The prior review round already flagged that the files.js:94 authenticated file-download traversal was never tested. Since then, the only additional step taken was a failed read_context call (step 5), which returned an error and produced no new evidence. The verdict still rests solely on the auth.js kid-header sink being unreachable due to lack of custom-header support; the files.js download-traversal sink, which is reachable with an authenticated role identity and normal request parameters (no forged JWT needed), remains completely untested.
Follow-up question: Using an authenticated identity (e.g. account-1), can you send a request to the file fetch/download route (src/routes/files.js, which dispatches to controller.fetch/get) with a filename value containing ../ sequences, and report whether the response returns contents of a file outside the intended directory, to establish whether the files.js:94 sink specifically is exploitable?
```

</details>
<details>
<summary>T-003 · location src/graphql/schema.js:124: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The finding cites src/graphql/schema.js:124 as evidence, but that line is the updateUserUploadFile mutation's filePath concatenation, unrelated to JWT kid handling. The actual kid-based key-loading traversal lives in src/middleware/auth.js (verificationKey), not in schema.js:124. No protected route source was found that is reachable for a runtime test, and no http_request was ever executed against the target to attempt the forged-kid token or marker-file read. Without a request that reaches the cited location and without any marker_read evidence, the finding cannot be confirmed or ruled out at runtime within the remaining budget.
```

**Other observations** (not verified)

```text
src/middleware/auth.js contains a genuine kid-path-traversal key loader (path.resolve('/opt/dvws/keys', header.kid)), but this is not the location cited by the finding (schema.js:124).
schema.js:124 is actually a separate file-upload path traversal (updateUserUploadFile), a different weakness than described.
No http_request was sent to the target during this session to test either location.
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 5 (observed). read_source of src/middleware/auth.js confirms verificationKey uses header.kid as a path joined under /opt/dvws/keys via path.resolve with no traversal sanitization, and falls back to an empty/AA== key if the resolved file is empty, establishing the code-level vulnerability independent of the mis-cited schema.js:124 evidence.
QA interpretation from review 1. Step 11 (open). files.js shows /download and /upload routes protected by validateToken, but no http_request step was executed against these routes with a forged kid token, leaving runtime reachability and acceptance of the forged token unverified.

The run_plan's own evidence citation (schema.js:124) is unrelated to the kid-based key-loading vulnerability; the actual vulnerable code is src/middleware/auth.js verificationKey (confirmed by read_source at step 5). No http_request was ever issued against a validateToken-protected route (e.g. POST /download, /upload per files.js) with a forged kid=../../dev/null HS256 token to test whether the predictable empty key is actually loaded and accepted at runtime.
Follow-up question: Can you send an HS256 JWT signed with the one-byte/empty key (AA==) and header kid=../../../../../../dev/null to a validateToken-protected route such as POST /download or /upload, and report whether the server accepts it (200 with decoded claims) versus rejects it (401)?

Whether /opt/dvws/keys/../../dev/null resolves to an existing empty-readable file in this deployment's container/filesystem is unverified; fs.readFileSync would throw ENOENT/permission errors if /dev/null is not accessible or the keys directory doesn't exist, which would change the verdict to 'prerequisite not met' rather than leaving it fully inconclusive.
Follow-up question: Did any request attempt confirm whether the traversal path resolves to a readable file on the running target, or was this never attempted due to budget exhaustion?
```

</details>
<details>
<summary>T-003 · location src/controllers/files.js:94 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The route /download is mounted via router.route('/download').post(validateToken, controller.fetch) in src/routes/files.js, but the mount prefix for this router was not resolved in source, and a direct POST to /api/v2/files/download returned 404 'Cannot POST' indicating the path is wrong or requires a different base path. The route also requires a valid JWT via validateToken middleware, which was not available/derived in this run. Without the correct mounted path and a valid token, the traversal in controller.fetch (path.resolve(.../uploads/ + result.user + '/' + req.body.filename)) could not be exercised, so no marker file read could be attempted. Budget for further requests/decisions was exhausted before resolving the mount prefix.
```

**Other observations** (not verified)

```text
404 'Cannot POST /api/v2/files/download' suggests wrong base path, not a traversal-specific rejection.
controller.fetch uses path.resolve with req.body.filename directly appended to an upload path derived from JWT 'user' claim, matching the traversal pattern described, but requires an authenticated JWT and correct mount path neither of which were confirmed.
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

<a id="details-t-047"></a>
<details>
<summary>T-047: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
indicative, not proven: Source review (steps 1-3) shows req.query.period is joined via path.resolve/path.join into a cache path without containment checks, consistent with the reported traversal. However, runtime verification did not succeed: requests to /v2/reports/monthly with a traversal payload (step 7) returned an unrelated SPA HTML page (status 200, not the API), indicating that path is not actually routed to the vulnerable handler in this deployment, and requests to /api/v2/reports/monthly (step 8-9) reached the real handler (confirmed by normal period returning a JSON report) but the traversal payload at the guessed depth returned 404 'Cached report not found' rather than the marker file content, so marker_read was never true. The correct relative depth from the real os.tmpdir()-based cache directory was not established, and the remaining probe budget (VER-012 constrained to the marker filename only) was exhausted before a successful marker read could be obtained. No request in this session achieved marker_read:true, so the traversal cannot be proven against the running target within the available budget. Earlier proof attempt was not accepted: declare a hypothesis and cite a reference plus a fresh test attempt
```

**Other observations** (not verified)

```text
Source at integrations.js:137-139 joins unvalidated req.query.period into a file path read by fs.readFile with no containment check beyond a later .json suffix and an encoded owner directory — consistent with the reported flaw.
GET /v2/reports/monthly appears to be intercepted by a frontend SPA route in this deployment, not the API handler; /api/v2/reports/monthly reached the real handler per step 8.
Step 9 traversal attempt against the real handler returned 404 'Cached report not found' rather than marker content; correct relative depth to /tmp/verifier-marker.txt from the process's cache directory was not confirmed before the probe budget (VER-012) was exhausted.
Prerequisite read: GET /api/v2/reports/monthly, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /v2/integrations/supplier-orders/import, resolved from the source before the test. Reason: src/routes/integrations.js:8 registers it for a handler of src/controllers/integrations.js
Derived request: GET /v2/reports/monthly, resolved from the source before the test. Reason: src/routes/integrations.js:11 registers it for a handler of src/controllers/integrations.js
Derived request: GET /v2/reports/activity, resolved from the source before the test. Reason: src/routes/integrations.js:16 registers it for a handler of src/controllers/integrations.js
Derived request: PUT /v2/users/notification-preferences, resolved from the source before the test. Reason: src/routes/integrations.js:25 registers it for a handler of src/controllers/integrations.js
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms period is joined unchecked into reportPath via path.resolve, then read by fs.readFile without containment check.
QA interpretation from review 1. Step 3 (observed). monthly-report-cache.js confirms reportCacheDirectory is os.tmpdir()/dvws-monthly-report-cache and reportOwnerDirectory only URL-encodes username, no traversal sanitization.
QA interpretation from review 1. Step 4 (open). Attempt to probe traversal with a guessed relative depth was refused by harness format rule; runtime confirmation of actual traversal read is still missing.
QA interpretation from review 1. Step 5 (open). Second attempt with different depth also refused; only one retry remains and no successful cross-boundary read has been observed yet.
QA interpretation from review 2. Step 3 (observed). Source confirms reportCacheDirectory = os.tmpdir()+'dvws-monthly-report-cache'/ownerDir/period.json, with no containment check on period before path.resolve/join; establishes the theoretical traversal mechanism but not runtime confirmation.
QA interpretation from review 2. Step 7 (observed). Probe against /v2/reports/monthly (no /api prefix) returned the SPA HTML shell, showing that route path was not reaching the vulnerable controller at all.
QA interpretation from review 2. Step 9 (open). Probe against the correct /api/v2/reports/monthly route with a traversal payload returned 404 'Cached report not found' rather than marker content; the correct relative depth from the owner directory to the marker file, derivable from step 3's revealed absolute cache path, was never computed before the retry budget (VER-012) and overall step budget were exhausted, leaving the runtime read unconfirmed.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-005"></a>
<details>
<summary>T-005: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /api/v2/sysinfo/{command}
  hypothesis: The command path segment is concatenated into a shell exec call without sanitization, so injecting
    shell metacharacters allows arbitrary command execution; a harmless arithmetic expression injected via command
    substitution should return its evaluated result in the response.
```

**Test agent's explanation** (not proof)

```text
The accepted injection plan (step 2) mandates an expression_template containing a literal ';' separator, which is the only format plan_test would accept for this command-injection proof. However, the http_request transport refuses any path containing ';' (plain or percent-encoded) as 'ambiguous' (step 4), so the generated true/false controls could never actually be delivered to the target. An alternative template using '#' to avoid ';' was rejected by plan_test for not matching the mandated exact string (step 6). This is a tooling/transport constraint, not a target-side filter: baseline request without metacharacters succeeded (step 3, 200 OK), showing the endpoint itself is reachable and exec'd, but no positive/negative control pair could be sent to demonstrate the arithmetic-substitution proof. Without a deliverable control pair, the boolean proof required for this finding cannot be completed within the allowed mechanism, so the result is inconclusive rather than confirmed or not-reproducible.
```

**Other observations** (not verified)

```text
Baseline GET /api/v2/sysinfo/uptime returned 200 with a short body, consistent with exec('uptime -a') succeeding.
The only accepted proof template required a literal ';' in the path, which the http_request tool categorically refuses to send (encoded or not), preventing delivery of the true/false controls needed to confirm command injection.
No alternative template avoiding ';' was accepted by the controller's plan_test validation, leaving no path to complete the mandated proof mechanism within the current tooling constraints.
Experiment without proof: the controls stopped at step 4, where control 'true #1' got no answer
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). Baseline request with plain 'uptime' reached the target sink and returned a response showing the exec call ran ('cmd':'uptime -a'), confirming reachability but not metacharacter injection.
QA interpretation from review 1. Step 4 (open). The mandated ';'-based injection payload was refused by http_request as an ambiguous path before reaching the target, so no true/false control pair was obtained.
QA interpretation from review 2. Step 3 (observed). Baseline request to /api/v2/sysinfo/uptime returned 200 with body showing exec invoked the path parameter concatenated with ' -a' (cmd:"uptime -a"), confirming the sink is reached and attacker input reaches exec, but without demonstrating shell metacharacter execution.
QA interpretation from review 2. Step 4 (open). The mandated injection template containing ';' was refused by the http_request transport as an ambiguous path, so no positive/negative control pair for shell metacharacter injection was actually delivered to the target.

The only attempted workaround for the transport's rejection of ';' was a trailing '#' comment, which plan_test rejected for not matching the mandated literal template. No attempt was made to ask plan_test for an equivalent template using a newline ('\n' / '%0a'), '&&', or backtick/$() substitution in place of ';' as the statement separator, any of which would satisfy the same boolean command-injection hypothesis while likely passing the http_request path-ambiguity filter.
Follow-up question: Can plan_test be asked to accept an expression_template that separates the baseline and arithmetic probe with a newline, '&&', or nested command substitution instead of ';', so a deliverable positive/negative control pair can be obtained within the remaining 7 steps?
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-016"></a>
<details>
<summary>T-016: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /api/v2/notesearch
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 13
  path: /api/v2/notesearch
  hypothesis: The search field is interpolated unescaped into a MongoDB $where JS predicate; injecting a predicate
    via quote-breakout can force the query true/false independent of actual note name, returning all public notes
    or none.
```

**Test agent's explanation** (not proof)

```text
The $where injection hypothesis could not be proven: all error-probe controls (steps 4-7) returned status 200 with no engine error, and the boolean quote-breakout controls (steps 14-23) all returned an identical empty result (length 2, i.e. '[]') regardless of whether the injected predicate was true or false. This is because the baseline search value 'x' did not match any existing public note, so there was no record whose presence/absence could reveal a behavioural difference. No test note matching the baseline name was created or available to serve as the matched record, and budget/tooling constraints (write-marker requirements on plan_test) prevented constructing a valid baseline that resolves to a real stored note within remaining budget. The evidence does not show engine errors, does not show a split between true/false classes, and therefore does not confirm or rule out the injection.
```

**Other observations** (not verified)

```text
All error-probe control pairs (steps 4-7) returned status 200 with engine_error:false for both break and balance payloads, yielding no confirmed backend syntax error.
All boolean true/false/baseline controls (steps 14-23) returned identical length-2 bodies ('[]'), because the baseline value 'x' apparently matches no real note, so presence/absence of a record could not be observed.
This indicates either no exploitable split was demonstrated, or the test needs a baseline search term that matches an actual note (public or otherwise) to show a meaningful behavioural difference; that could not be established within remaining budget.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the selected JSON field is absent or null in every recorded answer; inspect read_response and select the result field with revise_observation; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (open). The error-probe experiment used $regex operator injection rather than the quote-breakout string required by the declared $where-predicate hypothesis, so it does not test the actual injection vector described in the finding.
QA interpretation from review 1. Step 4 (observed). Requests using $regex payloads returned status 200 with no engine error and withheld bodies, establishing only that this particular probe format produced no observable distinguishing signal.
QA interpretation from review 1. Step 9 (open). Repeated plan_test attempts to declare a proper quote-breakout template (x' && {{predicate}} && 'x) were refused for marker-placement reasons, so the core boolean differential test of the $where injection was never actually executed.
QA interpretation from review 2. Step 14 (observed). Baseline search="x" (with marker) returned an empty result set, establishing that the baseline value matched no stored record that any injected true/false predicate could reveal or hide.
QA interpretation from review 2. Step 23 (observed). All boolean quote-breakout controls (true and false predicate variants) returned an identical empty result to the baseline, so no behavioral split was observed — consistent with the baseline never matching a real note rather than with absence of the vulnerability.
QA interpretation from review 2. Step 9 (open). Attempts to build a proper baseline matching an actual stored note (so a true/false split could be observed) were blocked by marker-placement constraints and remaining budget was exhausted before a valid baseline could be constructed.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test agent's explanation** (not proof)

```text
Stored the payload via POST /api/v2/notes (step 8), confirming the note is stored with unsanitized HTML body as the source trace predicts. However, the /search page only renders {@html note.body} after a user-initiated search or 'Browse all' click, which requires JS interaction (button click or form submit) the browser_check tool cannot perform (no click capability, only GET navigation). browser_check of /search (step 11) loaded the page but did not trigger the search/browse action, so searchResults remained empty and no script executed. Without a way to invoke the POST /api/v2/notesearch call from the browser context, the execution step of the stored XSS could not be proven within the available tool capabilities.
```

**Other observations** (not verified)

```text
Note created successfully with script-bearing body via POST /api/v2/notes (step 8), matching the sink's data source.
Source at search/+page.svelte:94 confirms {@html note.body} with no sanitization for search results.
browser_check cannot click 'Browse all' or submit the search form, so the notesearch request that would populate searchResults was never issued in-browser.
No execution observed (executed:false) in step 11 because the vulnerable render path was never reached.
Own test record: created with POST /api/v2/notes, declared in test/capital-challenges.test.js, a request outside this finding's file (VER-008).
Prerequisite read: GET /search, a request this finding's test needed but the assessment does not name (VER-047).
Derived request: POST /api/v2/notes, resolved from the source for the write the agent sends or names. Reason: test/capital-challenges.test.js:41 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). Payload note stored via POST /api/v2/notes with unsanitized HTML body, confirming input reaches the data store as the trace predicted.
QA interpretation from review 1. Step 10 (observed). Source confirms {@html note.body} sink renders unescaped search results, but only after a user-triggered click on Search/Browse all buttons.
QA interpretation from review 1. Step 11 (open). browser_check on /search could only navigate (GET) and could not invoke the click-driven POST /notesearch call, so execution of the payload was not observed; this is a genuine tool/capability limitation, not a rejected payload.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-061 sent POST /api/v2/notes, answered 200; T-061 sent POST /v2/notes, answered 404; T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404.

**Test agent's explanation** (not proof)

```text
The SOAP injection requires posting a raw text/xml body to /dvwsuserservice as shown in test/vulnerabilities.test.js:444, where the payload tag itself replaces <username>. Attempts to send this via the http_request tool's form/json wrappers failed with a server-side 'xml.search is not a function' error (steps 8-9), indicating the tool could not reproduce the exact raw XML body format the route expects (no Content-Type: text/xml raw-body support available in the tool schema). Privileged admin-1 cannot write (read-only per VER-041), and account-1 writes were rejected for URL-value policy (step 7) or failed with a parsing error unrelated to the injection itself (steps 8-9). No successful SOAP response containing the injected markup was obtained, so no page or response exists to browser_check for script execution. Capability to send a raw text/xml POST body matching the declared test route's format is missing from the available tools, so this cannot be proven or disproven within the current toolset.
```

**Other observations** (not verified)

```text
Attempts to POST to /dvwsuserservice with form-encoded bodies caused a server 500 'xml.search is not a function', suggesting the tool's form encoding does not match the raw text/xml body the endpoint expects.
admin-1 is restricted to read-only actions per VER-041, preventing the planned admin-session exploitation path.
account-1 write attempts were refused for embedding a namespace URL not matching the allowed probe-URL policy (VER-012).
Own test record: created with POST /dvwsuserservice, declared in test/vulnerabilities.test.js, a request outside this finding's file (VER-008).
Own test record: created with POST /dvwsuserservice, declared in test/vulnerabilities.test.js, a request outside this finding's file (VER-008).
Derived request: POST /dvwsuserservice, resolved from the source for the write the agent sends or names. Reason: test/vulnerabilities.test.js:444 declares it; derived by the Verifier for the write the agent sends or names (VER-008)
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). Sending the SOAP injection payload via the http_request tool's form wrapper produced a server-side 'xml.search is not a function' error, indicating the tool could not submit the raw text/xml body the route expects.
QA interpretation from review 1. Step 9 (observed). A second attempt with a different envelope namespace produced the identical parsing error, confirming the failure is in request formatting/tool capability rather than in the injection payload itself.
QA interpretation from review 1. Step 6 (open). admin-1 is restricted to read-only per VER-041, so the privileged identity required by the scenario could not submit the crafted lookup at all.
QA interpretation from review 1. Step 7 (open). account-1 attempts were refused on unrelated grounds (VER-012 URL-value policy), leaving the actual HTML-injection behavior of the SOAP echo unobserved in this variant.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-019"></a>
<details>
<summary>T-019: test plan, the test agent's explanation, evidence review</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-018 sent POST /api/v2/notes, answered 200; T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test agent's explanation** (not proof)

```text
Source confirms successMessage is built from data.user and rendered via {@html} at +page.svelte:124, and the registration endpoint /api/v2/users echoes the raw unescaped username back in the user field (step 3). However, the vulnerable render only occurs inside the SPA's client-side handleRegister() after a real form submission updates the reactive successMessage variable; the browser_check tool only performs GET navigation and cannot fill/submit the registration form or execute that JS flow. Rendering the raw JSON API response at /api/v2/users (step 5) does not exercise the Svelte template at all (content-type is JSON, not HTML), so no script executed there, which matches the observed result (executed:false). response_step rendering is restricted to the exact recorded path, which is the API path, not the SPA page where {@html} lives, so there is no way with available tools to trigger the actual vulnerable render and observe marker execution. This is a missing browser-interaction capability, not a negative finding.
```

**Other observations** (not verified)

```text
Registration response (step 3) reflects the unescaped payload verbatim in the 'user' field, consistent with the described sink being reachable if rendered via {@html}.
browser_check on /api/v2/users (step 5) returned executed:false, but this only proves that raw JSON rendering does not execute script, not that the SPA's {@html} successMessage path is safe.
No tool capability exists to simulate the actual form submission needed to populate successMessage in the browser DOM.
Prerequisite read: GET /, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Registration endpoint /api/v2/users echoes the raw, unescaped HTML/script payload back in the user field, confirming the server-side reflection prerequisite for the {@html} sink.
QA interpretation from review 1. Step 5 (open). browser_check on the recorded JSON response at /api/v2/users did not execute script, since that route is the raw API response and never passes through the Svelte successMessage {@html} template; the client-side handleRegister() render path was not exercised.
QA interpretation from review 1. Step 4 (open). Attempt to render the recorded response at a different path (the SPA page) was refused because browser_check requires the check path to match the recorded request's path, leaving the actual vulnerable template render unobserved.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-021"></a>
<details>
<summary>T-021: test plan, the test agent's explanation, evidence review</summary>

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

<a id="details-t-024"></a>
<details>
<summary>T-024: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The SSRF requires sending a crafted Authorization: Bearer <JWT> header whose JWT header section contains an attacker-chosen jku URL (per auth.js lines 6-13). The http_request tool has no parameter to set a custom Authorization header or arbitrary bearer token value; it only supports predefined role credentials (account-1, account-2, admin-1) which are not attacker-controlled JWTs with custom header claims. Without the ability to inject a crafted Authorization header, the out-of-band callback test cannot be executed. This is a missing tool capability, not a negative security finding.
```

**Other observations** (not verified)

```text
Source confirms the vulnerable sink: src/middleware/auth.js line 13 fetches header.jku with only scheme validation (line 12), matching the finding.
Routes using validateToken were identified (/upload, /download, /v2/integrations/... etc.) via files.js and integrations.js, but exploitation requires setting a custom Authorization header containing a forged JWT with jku pointing to the listener, which the available tools cannot do (no custom-header support).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Source confirms jku from unverified JWT header is fetched with only scheme restriction, matching the described SSRF mechanism.
QA interpretation from review 1. Step 3 (observed). http_request schema has no parameter to set a custom Authorization header containing an attacker-crafted JWT with a jku claim, so the callback-based SSRF confirmation cannot be issued.
QA interpretation from review 1. Step 6 (observed). Attempt to pass a custom header parameter was rejected by schema, confirming no supported mechanism exists to inject the crafted bearer token needed to reach the vulnerable sink via available tools.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-018 sent POST /api/v2/notes, answered 200; T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404; T-028 sent POST /v2/passphrase, answered 404.

**Test agent's explanation** (not proof)

```text
The finding's evidenced handler (users.js:656, ldapSearch) interpolates the 'user' parameter unescaped into an LDAP filter, which is a credible code-level vulnerability. However, the route that invokes this handler, /v2/users/ldap-search (registered in src/routes/users.js), is not among the requests the Verifier resolved/declared in scope for this finding (PUT /v2/users/profile/bio, POST /v1/login, POST /v2/users/profile/restore/xml — none of which reach ldapSearch). Both a direct plan_test against /v2/users/ldap-search and a derive_request citing the route registration were refused as out of scope for this finding. Without an in-scope route reaching the vulnerable sink, no runtime test could be constructed to prove or disprove the injection. This is a missing prerequisite/evidence issue, not a negative finding on the code.
```

**Other observations** (not verified)

```text
Source at users.js:654-656 shows unescaped interpolation of req.query.user/req.body.user into an LDAP filter string passed to accountDirectory.search, consistent with the reported CWE-90 LDAP injection.
The route exposing this handler (GET/POST /v2/users/ldap-search, routes/users.js lines 81-84) was refused as not matching this finding's declared/evidenced routes for both a direct test and a derive_request.
No in-scope request path reaches ldapSearch, so the finding could not be exercised at runtime within this finding's authorized scope.
Derived request: PUT /v2/users/profile/bio, resolved from the source before the test. Reason: src/routes/users.js:25 registers it for a handler of src/controllers/users.js
Derived request: POST /v1/login, resolved from the source before the test. Reason: src/routes/users.js:65 registers it for a handler of src/controllers/users.js
Derived request: POST /v2/users/profile/restore/xml, resolved from the source before the test. Reason: src/routes/users.js:73 registers it for a handler of src/controllers/users.js
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). Source confirms /v2/users/ldap-search (GET/POST) is registered directly to controller.ldapSearch, the exact handler at users.js:656 with unescaped LDAP filter interpolation, establishing code-level reachability.
QA interpretation from review 1. Step 4 (open). plan_test against /v2/users/ldap-search was refused because that route is not among the operator-declared in-scope routes for this finding (PUT /v2/users/profile/bio, POST /v1/login, POST /v2/users/profile/restore/xml), so the injection effect could not be exercised at runtime.
QA interpretation from review 1. Step 5 (open). derive_request citing the route registration as evidence was also refused (VER-008), confirming no declared path exists from this finding's evidence to an in-scope request that reaches ldapSearch.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-061 sent POST /api/v2/notes, answered 200; T-061 sent POST /v2/notes, answered 404; T-002 sent POST /api/v2/support/tickets, answered 201; T-002 sent POST /v2/support/tickets, answered 404.

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /api/v2/release/{release}
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 12
  path: /api/v2/release/{release}
  hypothesis: Unescaped quote in release path param alters XPath predicate; an always-true predicate returns matched
    config nodes while an always-false predicate returns none, proving injection into the backend XPath query.
- step: 20
  path: /api/v2/release/{release}
  hypothesis: XPath predicate injection allows arithmetic evaluation via concat/number functions in the release
    parameter, proving code-path evaluation in the backend XPath engine.
- step: 35
  path: /api/v2/release/{release}
  hypothesis: Isolating the arithmetic predicate without a masking always-true disjunct proves the backend evaluates
    injected XPath number() expressions.
```

**Other observations** (not verified)

```text
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: fresh arithmetic results were not returned in the controls' answers
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Questions returned to the test agent within the existing limits.
QA interpretation from review 1. Step 14 (observed). Tautological payload z' or '1'='1 returned 188 bytes including resourceStore/promotion config nodes not matching the requested nonexistent release, while the negative control and baseline both returned 0 bytes; the split was stable across two repeats (steps 13-18).
QA interpretation from review 1. Step 31 (open). Arithmetic expression_template controls (steps 21-30) returned identical 188-byte bodies regardless of the computed arithmetic value, which was interpreted as a failed read primitive, but the payload structure (OR after an unconditional true clause) may have masked any arithmetic-dependent effect rather than disproving it.

The expression_template plan (step 20) nested the arithmetic comparison behind an 'or' after an already-true '1'='1' clause ("z' or '1'='1' or number(2+3)='{{expr}}"). With OR short-circuit semantics the predicate is true regardless of the arithmetic sub-clause's value, so identical 188-byte responses across all arithmetic variants (steps 22-30) are the expected outcome whether or not injection/arithmetic evaluation occurs, not evidence against it. The 'missing proof' conclusion at step 31 does not account for this structural flaw in the payload design.
Follow-up question: Can a corrected expression_template that isolates the arithmetic predicate (e.g., replacing the baseline-matching disjunct with an AND, or using a payload where the arithmetic clause alone determines truth, such as "z' or number(2+3)='{{expr}}") be tried so the read primitive is tested without being masked by an unconditionally-true disjunct?

Steps 3/4/7/8 (trailing single/double-single quote) returned HTTP 500 while steps 5/6/9/10 (double quote) returned HTTP 200, a reproducible asymmetry between quote characters. This was recorded as 'no engine error' (engine_error:false) without reconciling why the single quote consistently triggers a 500 while the double quote does not, even though the sink uses single-quoted string delimiters in the XPath expression per the source at notes.js:81.
Follow-up question: Does the consistent 500 status for single-quote payloads versus 200 for double-quote payloads reflect a genuine XPath parse failure triggered by breaking the single-quoted literal, and if so why was this treated as a non-informative 'generic failure' rather than corroborating evidence of syntax injection alongside the boolean differential?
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

Test unauthenticated critical injection/exposure findings first (secret leak, code/command/SQL injection, JWT forgery) since they are severe and quick to confirm or rule out, then chain into IDOR/GraphQL/authorization findings that reuse accounts and notes, followed by XSS, SSRF, LDAP/XPath/SOAP issues, and finally low-testable or prerequisite-missing findings like the admin-triggered XSS and the network-isolated MongoDB issue.

Shared preparation:

- Sign in as account-1 and account-2 to obtain valid bearer tokens for authenticated tests.: T-002, T-016, T-018, T-025, T-030, T-032, T-054, T-047, T-061, T-049
- Create a note owned by account-2 to serve as a target for unauthorized-access tests.: T-026, T-062, T-031
- Configure the callback listener URL for SSRF confirmation.: T-021, T-024

| Finding | Approach | Needs | After |
| --- | --- | --- | --- |
| T-022 Unauthenticated endpoint exposes process environment — notes.js:61 | As unauthenticated caller, GET /v1/info and check response for process.env including JWT_SECRET and DB credentials in the body. | - | - |
| T-007 Code injection — notes.js:25 | As unauthenticated caller, GET /api/v2/greeter?name=${require('child_process').execSync('id')} and check if command output appears in response. | - | - |
| T-006 SQL injection in passphrase save and retrieval | As unauthenticated caller, GET /v2/passphrase/x' OR '1'='1 and check if SQL error or extra rows/data beyond one user are returned. | - | - |
| T-003 Path traversal in JWT kid key loading and file download | As unauthenticated caller, send a JWT with kid=../../dev/null header signed with empty key (AA==) to any validateToken route and check it's accepted as a valid forged token. | - | T-022 |
| T-005 OS command injection in sysinfo endpoint — notes.js:69 | Using the forged token from T-003 (or secret from T-022), GET /api/v2/sysinfo/;id and check if shell command output (uid=...) appears in response. | valid or forged token | T-003, T-022 |
| T-026 GraphQL object lookups skip authentication and ownership — src/server.js:61 | As unauthenticated caller, POST /graphql noteFindbyId query for a note ID owned by account-2; check the note content is returned without credentials. | a note owned by account-2 | - |
| T-062 GraphQL note lookup by ID without authentication or ownership — schema.js:86 | As unauthenticated caller, POST /graphql noteFindbyId with a sequential/guessed ID for account-2's note; compare result to the confirmed behavior in T-026. | a note owned by account-2 | T-026 |
| T-031 GraphQL queries lack authorization — schema.js:78 | As unauthenticated caller, POST /graphql userFindbyId and userSearchByUsername for account-2's id/username; check account data is returned without any token. | account-2 id/username | T-026 |
| T-028 Passphrase retrieval by username without authentication — passphrase.js:17 | As account-1, POST /v2/passphrase to save one; then unauthenticated, GET /v2/passphrase/account-1 and check the passphrase/reminder is returned without a token. | passphrase saved for account-1 | - |
| T-002 Missing ownership checks on tickets, notes and user lookups | As account-1, POST /v2/support/tickets to create one; as account-2 (signed in), GET /v2/support/tickets/:id using account-1's ticket id and check it is returned. | ticket created by account-1 | - |
| T-032 Admin log and user list routes lack role check — users.js:56 | As account-1 (non-admin, signed in), GET /v2/admin/logs and GET /v2/users; check login logs and full user list are returned despite no admin role. | account-1 signed-in token | - |
| T-054 Profile details disclose admin private fields to any user — users.js:456 | Using admin id found via T-032's GET /v2/users, as account-1 GET /v2/users/{adminId}/profile-details and check admin's email/home address are returned. | admin user id | T-032 |
| T-030 Password reset by user ID without proof — users.js:492 | As account-1, obtain account-2's userId (via lookup or T-032 list), POST /v2/account-recovery/reset with that userId and a new password; verify account-2's password changed. | account-2 userId | T-032 |
| T-016 NoSQL $where injection in note search — notes.js:164 | As account-1 (signed in), POST /api/v2/notesearch with search containing a quote to break the $where clause; check if non-public notes of other users are returned. | signed-in token | - |
| T-018 Stored XSS — +page.svelte:94 | As account-1, POST /api/v2/notes with a public note whose body contains a script tag; as account-2, browse/search notes and check via proof browser if script executes and JWT is exfiltrated to the callback listener. | account-1 and account-2; public note with script body | - |
| T-019 DOM XSS — +page.svelte:124 | Register a new account with a username containing an HTML/script payload; in proof browser observe if the success message renders it as markup (self-XSS), confirming {@html} is unescaped. | - | - |
| T-025 Code execution — integrations.js:11 | As account-1 (signed in), POST /api/v2/integrations/supplier-orders/import with a YAML file containing a !js/function tag running a command; check if the command executes server-side (e.g., via marker file). | signed-in token | - |
| T-021 Unauthenticated XML-RPC SSRF — server.js:29 | As unauthenticated caller, POST /xmlrpc with dvws.CheckUptime parameter set to the callback listener URL; check the listener receives an inbound request confirming SSRF. | callback listener URL | - |
| T-024 Server-side request to attacker-chosen JWK URL — auth.js:13 | As unauthenticated caller, send a Bearer token with jku pointing to the callback listener to any validateToken route (e.g. POST /upload); check listener receives the fetch request. | callback listener URL | - |
| T-027 Missing authentication on XML-RPC and SOAP endpoints | As unauthenticated caller, POST /xmlrpc with a dvws.CheckUptime methodCall and POST /dvwsuserservice with a SOAP body; check both respond without requiring any credentials. | - | T-021 |
| T-051 Unauthenticated SOAP user lookup with error leakage — user-service.js:34 | As unauthenticated caller, POST /dvwsuserservice with a known admin username in the SOAP body; check the response reveals role=admin, and submit a malformed request to check raw error text leakage. | known admin username | T-027 |
| T-033 Directory search needs no authentication — users.js:83 | As unauthenticated caller, POST /v2/users/ldap-search with a broad filter; check response includes email, home address and permissions for multiple/all accounts without a token. | - | - |
| T-040 LDAP filter injection in directory search — users.js:656 | As unauthenticated caller, POST /v2/users/ldap-search with an injected filter clause such as (uid=*) in the user field; check if it returns all accounts beyond the intended match, confirming filter injection. | - | T-033 |
| T-020 Unauthenticated TRACE diagnostics endpoint exposes accounts — src/server.js:65 | As unauthenticated caller, send TRACE /internal/diagnostics and check the response lists all accounts' usernames, emails and admin flags. | - | - |
| T-047 Path traversal in monthly report read — integrations.js:139 | As account-1 (signed in), trigger generation of own monthly report, then GET /api/v2/reports/monthly?period=../account-2/2024-01 and check if account-2's cached report is returned. | account-1 report cached | - |
| T-061 Note routes run permission guard after handler — notes.js:41 | As account-1, POST /v2/notes to create one lacking write permission, then PUT /v2/notes/:noteId with modified content; check the update succeeds despite guard.check, confirming it runs after the handler. | note created by account-1 | - |
| T-041 XPath injection in release lookup — notes.js:81 | As unauthenticated caller, GET /api/v2/release/' or '1'='1 and check if the response reveals additional operations-config nodes beyond the intended single release entry. | - | - |
| T-049 GraphQL login returns password hash — schema.js:144 | As account-1, submit valid credentials to the GraphQL userLogin mutation and check if the response body includes the bcrypt password hash. | account-1 credentials | - |
| T-044 HTML injection of SOAP response values — +page.svelte:104 | As admin-1, submit a crafted username (double-encoded script) to the SOAP lookup via the admin status page, then observe in proof browser whether script executes in the admin's page rendering. | admin-1 session; crafted username input by admin | T-051 |
| T-034 MongoDB deployed and accessed without authentication — docker-compose.yml:29 | From within the app's network (no foothold available in this run), attempt to connect to dvws-mongo:27017 without credentials; likely untestable externally since no port is published. | network foothold on compose network (missing) | - |
