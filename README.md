# appsec-analyzer-Testsuite

Startet vollständige Assessments mit dem lokalen Checkout von appsec-analyzer (`/home/mrohr/appsec-analyzer`) gegen vordefinierte, absichtlich verwundbare Anwendungen wie OWASP Juice Shop. Jeder Lauf bleibt zunächst in seinem Verzeichnis unter `.work/runs/`. Erst `--publish` legt ihn unter `results/` ab und committet ihn, oder `--commit` gleich beim Lauf, siehe [Veröffentlichen](#veröffentlichen).

## Voraussetzungen

- `python3.12` für `run-suite.py` (nur Standardbibliothek)
- der Analyzer-Checkout mit `.venv` (PyYAML, jsonschema, Jinja2); beide Pfade stehen in `suite.toml`
- `claude` CLI mit Login für das Profil `claude`
- Zugriff auf GitHub; der Analyzer klont die Zielrepos selbst
- optional Mermaid CLI und Chrome für die Diagramme im HTML-Report; ohne sie zeichnet der Analyzer sie selbst als SVG
- für `--container` statt der drei vorigen Punkte Docker und ein Token, siehe [Im Container](#im-container)
- für `--verify` zusätzlich den Verifier-Checkout, siehe [Verifikation gegen die laufende App](#verifikation-gegen-die-laufende-app)
- für `--local-verifier` Google Chrome, `unshare` und unprivilegierte User-Namespaces, siehe [Lokaler Verifier mit Proof-Browser](#lokaler-verifier-mit-proof-browser)

## Schnellstart

Alle Aufrufe im Verzeichnis dieses Repos (`cd /home/mrohr/appsec-analyzer-test`). Ein Make-Ziel hat die Form `make <ziel>-<was>`, dazu optional vier Variablen:

| Variable   | Bedeutung                                              | Default    |
|------------|--------------------------------------------------------|------------|
| `ANALYZER` | Branch des Analyzers aus `/home/mrohr/appsec-analyzer` | `dev`      |
| `DEPTH`    | Tiefe: `quick`, `standard` oder `thorough`             | `standard` |
| `PROFILE`  | Modellprofil des Analyzers, etwa `codex` für GPT       | `claude`   |
| `ARGS`     | weitere Optionen für `run-suite.py`, etwa `--commit`   | leer       |

Die häufigsten Aufrufe:

```sh
# Juice Shop mit dev scannen, Tiefe quick; Ergebnis bleibt in .work/runs/
make juice-shop-assess DEPTH=quick

# dasselbe, Ergebnis gleich nach results/ legen und committen
make juice-shop-assess DEPTH=quick ARGS=--commit

# Juice Shop mit einem Feature-Branch des Analyzers scannen, quick, nach results/
make juice-shop-assess ANALYZER=feat/analyzer-module-boundaries DEPTH=quick ARGS=--commit

# den Feature-Branch-Lauf mit dem neuesten dev-Lauf derselben Tiefe vergleichen
./compare-runs.py juice-shop feat/analyzer-module-boundaries --depth quick

# Juice Shop mit GPT über die OpenAI API scannen, nach results/ (braucht OPENAI_API_KEY)
make juice-shop-assess DEPTH=quick PROFILE=codex ARGS=--commit

# welche Feature-Branches es gibt und welcher einen Test braucht
make branches

# Assessment und danach Verifikation gegen die laufende App
make juice-shop-full-test DEPTH=quick ARGS=--commit

# einen fertigen Lauf aus .work/runs/ nachträglich nach results/ legen
make juice-shop-publish DEPTH=quick

# alle fertigen Läufe aus .work/runs/, die noch nicht in results/ liegen, einchecken
make publish-all
git push
```

`-assess` startet nur den Analyzer, im Docker-Container. `-full-test` startet zusätzlich die App und den Verifier, das geht nur bei Zielen mit ✓ in `make list`. Ein Feature-Branch muss im Analyzer-Checkout als lokaler Branch existieren, siehe [Feature-Branches testen](#feature-branches-testen). Abbrechen mit Strg-C; mit `ARGS=--resume` geht ein abgebrochener Lauf weiter.

## Aufruf

Alle Optionen von `run-suite.py`, das die Make-Ziele aufrufen:

```sh
./run-suite.py --list                            # vordefinierte Ziele anzeigen
./run-suite.py                                   # Default: juice-shop, standard, Analyzer dev
./run-suite.py --analyzer main                   # dasselbe mit dem Analyzer-Branch main
./run-suite.py --container --profile codex        # GPT über die OpenAI API statt Claude
./run-suite.py --profile codex-cli juice-shop     # GPT über die Codex CLI, nur ohne --container
./run-suite.py juice-shop dvwa --depth quick     # Ziele und Tiefe wählen
./run-suite.py '*goat' --depth all               # Muster; all = quick, standard, thorough
./run-suite.py --dry-run '*'                     # nur Preflight, keine Modellaufrufe
./run-suite.py --resume juice-shop --depth thorough
./run-suite.py --container juice-shop             # Analyzer im eigenen Container-Image
./run-suite.py --container --verify juice-shop   # danach Verifier gegen die App in Docker
./run-suite.py --container --with-base-url juice-shop   # nur Assessment, mit --base-url der App in Docker
./run-suite.py --container --sca juice-shop       # Assessment mit Prüfung der Abhängigkeiten
./run-suite.py --verify-only juice-shop          # nur Verifier, gegen das neueste Assessment von dev in results/
./run-suite.py --verify-only --local-verifier juice-shop   # Verifier aus einem venv, mit Proof-Browser
./run-suite.py --publish juice-shop              # letzten vollständigen Lauf nach results/ und committen
./run-suite.py --commit --container juice-shop   # nach jedem Scan sofort veröffentlichen und committen
./run-suite.py --container --compact --pause-after controls --depth quick '*'   # Kompatibilitätslauf, wie make compat-all
./run-suite.py --branches                        # Feature-Branches des Analyzers und welcher als Nächstes dran ist
```

`--depth` lässt sich wiederholen. Ohne Angabe gelten die Ziele und Tiefen aus `[defaults]` in `suite.toml`, derzeit `juice-shop` mit `standard`. Die Scans laufen nacheinander. Schlägt einer fehl, geht es mit dem nächsten weiter, und das Skript endet mit Exit-Code 1.

`--sca` lässt den Analyzer zusätzlich die Versionen in den Lockfiles der App mit der OSV-Datenbank vergleichen: bekannte Schwachstellen, gemeldete Malware und eine Stückliste (SBOM). Das ruft kein Modell auf und bringt höchstens zwei Findings, die in der Gesamtzahl mitzählen; Malware macht das Gesamturteil kritisch. Im Container lädt jeder Scan OSV-Scanner und die Datenbank neu, bei npm etwa 300 MB. Ohne Lockfile gibt es nichts zu vergleichen, das Ergebnis lautet dann `not checked`. Die Option braucht einen Analyzer-Branch, der sie kennt, sonst bricht die Suite vor dem ersten Scan ab. Der Verifier prüft diese Findings nicht.

## Ziele

Die vordefinierten Ziele stehen in `suite.toml` unter `[targets.*]`: Juice Shop, DVWA, WebGoat, VulnerableApp, NodeGoat, crAPI, VAmPI, DVGA, DVWS-Node, PyGoat, RailsGoat, GoVWA, OopsSec Store, AspGoat, VulnerableSymfony, Damn Vulnerable LLM Agent, OWASP FinBot CTF, Damn Vulnerable MCP Server, TerraGoat, OWASP WrongSecrets, AndroGoat, Insecure Spring App, Insecure Large Spring App, Insecure Python App, Insecure AI App, OWASP DVSA, Appsecco Vulnerable MCP Servers Lab, Damn Vulnerable RESTaurant, Kubernetes Goat und Damn Vulnerable WordPress. Dazu kommen Referenzanwendungen, die nicht absichtlich verwundbar sind: Spring PetClinic, JHipster Sample App, eShop, Lobsters, Miniflux, linkding, Umami, Saleor, Ory Kratos, GitHub MCP Server, Online Boutique, Wagtail, Strapi, Ghost, WordPress und BookStack. Sie zeigen, was der Analyzer bei einer ordentlich gebauten App desselben Stacks meldet. Die Suite übergibt dem Analyzer nur die Repo-URL. Er klont den neuesten Commit des Default-Branches selbst und prüft dabei auch die Plattform-Einstellungen des Repos, ohne Token nur anhand öffentlicher Daten. Den gescannten Commit liest die Suite danach aus dem Report (`meta.git`).

Bei DVWS-Node liest der Analyzer mit `CHALLENGES.md` und der README auch die Lösungen mit, und Kommentare im Code nennen viele Lücken. Seine Trefferquote fällt dort deshalb zu gut aus; aussagekräftig ist vor allem, was der Verifier bestätigt.

Budgets in USD stehen unter `[budget]` je Tiefe; ein Ziel kann einzelne Tiefen überschreiben, etwa Juice Shop mit `thorough = 50`. Mit einem Claude-Abo zählt der Analyzer die Nutzung zu API-Preisen. Laut Analyzer-README kostet Juice Shop mit API-Abrechnung etwa USD 8 (quick, 20 min), 15 (standard, 40 min) und 40 (thorough, 1,5 h).

Wie lange ein Scan laufen darf, steht unter `[minutes]` je Tiefe (60, 180 und 360 Minuten); ein Ziel kann einzelne Tiefen mit `minutes = { standard = 300 }` überschreiben. Läuft ein Scan danach noch, bekommt der Analyzer einen Interrupt wie bei Strg-C und behält seine fertigen Schritte; endet er nicht binnen 90 Sekunden, beendet die Suite ihn hart, einen Container über `docker kill` mit seinem Namen. Der Scan zählt dann als `timed out` und hält den restlichen Lauf nicht auf. Endet der Analyzer durch ein Signal, nennt die Suite es beim Exit-Code, etwa `exit 139 · SIGSEGV, no stop message`: Das ist ein Absturz oder ein Abbruch von außen, keine Fehlermeldung des Analyzers.

Jeder Aufruf bekommt `--non-interactive`, `--console-log color`, `--slug <ziel>-<tiefe>` und aus `[analyzer] args` `--show-costs`, `--sarif` und `--html`. Standardformate sind damit der HTML-Report (`--html`) und der SVG-Export: Nach einem vollständigen Assessment schreibt `appsec-analyzer export --formats svg` die Datenfluss- und Abuse-Case-Diagramme mit dem Slug im Namen nach `<lauf>/exports/`; veröffentlicht landen sie im Unterordner `diagrams/` des Ergebnisses. Ein PDF schreibt die Suite nicht. Scheitert der Export, zeigt der Schritt *Exports* das mit ✗ an; das Assessment bleibt vollständig und wird veröffentlicht. `FORCE_COLOR=1` sorgt dafür, dass `console.log` die Farben auch dann enthält, wenn die Ausgabe nicht auf ein Terminal geht; ein gesetztes `NO_COLOR` gibt die Suite nicht weiter, weil es im Analyzer Vorrang hätte. Anzeigen mit `less -R`.

## Konsolenausgabe

Der Kopf erscheint sofort, bevor etwas gebaut oder gestartet wird: die Ziele mit ihrer Beschreibung aus `suite.toml`, die Tiefen, was Analyzer und Verifier tun, die Anzahl der Scans mit dem Budget und gegebenenfalls der Modus. Ziele ohne App markiert er bei `--verify` mit „no app, not verified“. Danach kommt die Vorbereitung in eigenen Schritten: Zugangsdaten (nur die Quelle, nie der Wert), Analyzer und Verifier mit Branch, Version und Image. Solange ein Image gebaut wird, steht das in der laufenden Zeile.

Jeder Scan nennt zuerst Ziel, Code, App, Budget und Ablage und listet dann alle Schritte mit dem, was sie tun. Bei `--verify` laufen Assessment und Verifikation unter einer Nummerierung. `▸` heißt läuft, `✓` erledigt, `✗` fehlgeschlagen; nach einem Fehler nennt eine Zeile die Schritte, die nicht mehr laufen:

```
━━ Preparation ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ✓ 1/3  Credentials  CLAUDE_CODE_OAUTH_TOKEN from ~/.config/appsec-suite/oauth-token
  ✓ 2/3  Analyzer     dev · 743fa223 (2026-12-06) · appsec-analyzer-suite:743fa2235663 · 4s
  ✓ 3/3  Verifier     main · 0.1.0a1 (dcf8c464, 2026-12-06) · appsec-verifier-suite:dcf8c46477fb · 2s

━━ [1/1] juice-shop · standard ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Target       juice-shop  OWASP Juice Shop: TypeScript, Express, Angular
  Code         https://github.com/juice-shop/juice-shop.git, latest commit of the default branch
  App          apps/juice-shop/compose.yaml in Docker, no published port · logins: 2 user accounts
               and an admin
  Budget       assessment USD 20 · verification USD 30 · verification time 120 minutes
  Results      .work/runs/juice-shop/standard/<time>/

   1  App            start apps/juice-shop/compose.yaml and wait until
                     /rest/admin/application-version answers; the analyzer's HTTPS check reads the
                     headers it sets
   2  Assessment     appsec-analyzer reads the code and writes the report with its findings
   3  Check results  the run is complete and wrote *-juice-shop-standard.*
   4  Exports        appsec-analyzer export writes the SVG diagrams
   5  Source         check out the scanned commit, read-only for the verifier
   6  Setup          place a marker file for path-traversal proofs
   7  Verification   appsec-verifier sends requests to the app to confirm or refute each finding,
                     with marked write requests where only a write shows it

  ✓ 1/7  App            bkimminich/juice-shop:v20.5.0 · answered 200 · the analyzer reaches it at http://app:3000 · 25s
  ▸ 2/7  Assessment     running, working files in .work/runs/juice-shop/standard/…/assessment
  … Ausgabe des Analyzers …
  ✓ 2/7  Assessment     exit 0 after 33m 12s
  ✓ 3/7  Check results  complete · 9 deliverables · bbcf26970885 (master)
  ✓ 4/7  Exports        52 files

  ✓ complete · 114 findings (Critical 4 · High 52 · Medium 58) · USD 17.39 · 33m 12s

  ✓ 5/7  Source         .work/sources/juice-shop/bbcf26970885… @ bbcf26970885
  ✓ 6/7  Setup          marker /juice-shop/verifier-marker.txt
  ▸ 7/7  Verification   running in its container, working files in .work/runs/juice-shop/standard/…/verification
  … Ausgabe des Verifiers …
```

Mit `--commit` kommt als letzter Schritt `Publish` dazu, siehe [Veröffentlichen](#veröffentlichen).

Am Ende steht eine Zusammenfassung, für die man nicht zurückblättern muss. Eine Tabelle fasst alle Scans mit Ergebnis, Befunden, Kosten und Dauer zusammen, darunter `Total cost` mit der Summe aller Läufe, nach einem vollen Test aufgeteilt in Assessment und Verifikation. Ein fehlgeschlagener Lauf meldet die Kosten aus der Stop-Meldung des Analyzers oder, wenn die fehlt, aus seinen fertigen Phasen. Findet die Suite keine von beiden, weist die Zeile darauf hin, dass sie fehlen. Danach folgt je Scan ein Block mit Urteil, Befunden und Maßnahmen aus der Abschlusszusammenfassung des Analyzers, den verifizierten Befunden mit Schweregrad und Titel, Dauer und Kosten jeder Analyzer-Phase und der Verifikation und den Pfaden zu Report, Konsolenausgabe, Verifikationsbericht und annotiertem Report. Zuletzt steht der Befehl, mit dem man die Läufe veröffentlicht:

```
  juice-shop · standard
  Verdict      🔴 critical security concerns
  Findings     114 findings (Critical 4 · High 52 · Medium 58)
  Mitigations  141 · 6 fix first (P1) · 49 P2 · 86 P3
  Verified     6 verified · 11 undecided · 45 not tested · 53 unsupported or incomplete
               T-008  Critical         SQL injection in product search query — routes/search.ts:23
               T-041  High → Critical  Unauthenticated memories listing joins full user records — r…
               …
  Phases       Reconnaissance     1m 07s  USD   0.16
               …
               Threat analysis   16m 01s  USD  11.62
               …
               Verification      29m 55s  USD  13.59
  Report       .work/runs/juice-shop/standard/20261206-150000/assessment/appsec-assessment-juice-shop-standard.html
  Console      .work/runs/juice-shop/standard/20261206-150000/assessment/console.log
  Verification .work/runs/juice-shop/standard/20261206-150000/verification/verification.md
  Annotated    .work/runs/juice-shop/standard/20261206-150000/verification/appsec-assessment-juice-shop-standard.annotated.html

  Publish      ./run-suite.py --publish juice-shop --depth standard
               copies these runs to results/ and commits them
```

Die Phasen liest die Suite aus den `done`-Zeilen in `console.log` des Analyzers, die verifizierten Befunde aus den Tabellen in `verification.md`. Beides steht auch in den Manifesten des Laufs (`phases`, `verified`). Farben gibt es nur auf einem Terminal oder mit `FORCE_COLOR`; `NO_COLOR` schaltet sie ab.

## Feature-Branches testen

`--analyzer` nimmt jeden Branch des lokalen Analyzer-Checkouts, nicht nur `dev` und `main`. Welche es gibt und welche einen Test brauchen, zeigt:

```sh
make branches                       # ./run-suite.py --branches
```

Die Liste liest die Branches bei jedem Aufruf aus dem Checkout, lokal und von `origin` (Stand des letzten `git fetch` dort), ohne `dev`, `main` und Branches, die keinen Commit über `dev` hinaus haben. Je Branch stehen Alter und Betreff des letzten Commits, die Commits vor `dev`, ob er lokal, auf GitHub oder an beiden Orten liegt (mit ungepushten Commits) und sein neuester veröffentlichter Lauf in `results/`, mit dem Hinweis, wenn er seitdem neue Commits hat. Oben stehen Branches ohne Test oder mit neuen Commits. Darunter folgen die Befehle für den obersten: lokal, auf GitHub und der Vergleich. Liegt der Branch nur auf `origin`, nennt die Liste zuerst den `git branch --track`, den ein lokaler Lauf braucht; sie selbst ändert am Checkout nichts.

Ein Test in drei Schritten:

```sh
make compat COMPAT=juice-shop ANALYZER=feature/x                    # kommt er durch? etwa USD 1 bis 2
make juice-shop-assess ANALYZER=feature/x DEPTH=quick ARGS=--commit  # Assessment, nach results/
./compare-runs.py juice-shop feature/x --depth quick                 # gegen den neuesten Lauf von dev
```

Für den Vergleich braucht es einen veröffentlichten Lauf von `dev` mit derselben Tiefe; fehlt er, nennt `compare-runs.py` den Befehl dafür. Es stellt Ziel-Commit, Befunde, Risiken, Maßnahmen, Kosten, Dauer und das Ergebnis der Verifikation der beiden Läufe nebeneinander und listet die Befunde, die nur in einem der beiden vorkommen. Gleich ist ein Befund, wenn Regel, Datei und Zeile in der SARIF-Datei übereinstimmen. Das trägt nur, wenn beide Läufe denselben Commit des Ziels gescannt haben; sonst weist die Ausgabe darauf hin. Der Analyzer klont immer den neuesten Commit, Läufe kurz hintereinander treffen deshalb meist denselben. `--base main` vergleicht gegen `main` statt `dev`.

## Andere Modelle (GPT)

Standardmäßig arbeitet der Analyzer mit dem Profil aus `suite.toml`, also `claude`. `--profile` bzw. `PROFILE=` wählt ein anderes Profil des Analyzers. Für GPT-Modelle gibt es zwei, beide im Analyzer als experimentell markiert:

| Profil      | Zugang                                                  | im Container |
|-------------|---------------------------------------------------------|--------------|
| `codex`     | OpenAI API, `OPENAI_API_KEY`                            | ja           |
| `codex-cli` | Codex CLI ab 0.163.0 mit ChatGPT-Login (`codex login`)  | nein         |

```sh
make juice-shop-assess DEPTH=quick PROFILE=codex                    # erst ohne Commit ausprobieren
make juice-shop-assess DEPTH=quick PROFILE=codex ARGS=--commit      # nach results/
./compare-runs.py juice-shop dev --profile codex --depth quick      # gegen den neuesten dev-Lauf mit Claude
./run-suite.py --profile codex-cli --depth quick juice-shop         # Codex CLI, lokal statt im Container
./run-suite.py --dry-run --profile codex juice-shop                 # nur Preflight, keine Modellaufrufe
```

Im Container bekommt der Analyzer nur die Zugangsdaten seines Profils, bei `codex` also `OPENAI_API_KEY` und keinen Claude-Token. Fehlt der Key, bricht die Suite mit Exit-Code 2 ab, bevor etwas startet. Das Image des Analyzers enthält weder Codex CLI noch Copilot CLI. `codex-cli` und `copilot-cli` lehnt die Suite deshalb zusammen mit `--container` ab, und die Make-Ziele `-assess` und `-full-test` gehen mit ihnen nicht. Der Verifier behält sein eigenes Profil aus `[verifier]` in `suite.toml` und läuft weiter mit Claude.

Ein Lauf mit einem anderen Profil als `claude` bekommt in `results/` das Suffix `_<profil>`, etwa `20261213-100000_dev_83f6210a_codex`, und sein Commit nennt das Profil (`juice-shop quick (dev 83f6210a, codex): …`). `--resume` und `--verify-only` nehmen nur Läufe desselben Profils, ohne `--profile` also nur die von Claude. `compare-runs.py` vergleicht mit `--profile` und `--base-profile` auch zwei Profile desselben Branches. Das Budget gilt bei `codex` in USD wie bei Claude. Für `codex-cli` zählt der Analyzer Modellaufrufe statt USD. `run-suite.py` kennt `--max-calls` nicht; ein solches Limit gehört in `args` unter `[analyzer]` in `suite.toml`.

## Kompatibilitätslauf

Ein Kompatibilitätslauf prüft schnell und günstig, ob der Analyzer bei den gewählten Zielen sauber bis zum Ende der Phase `controls` kommt. Die teure Bedrohungsanalyse danach läuft nicht. Er ist kein Standardmodus: Er läuft nur über die beiden Targets oder die Flags unten.

```sh
make compat COMPAT="juice-shop dvwa"                # gewählte Ziele, quick, Analyzer dev
make compat COMPAT="'*goat'" PAUSE_AFTER=architecture COMPAT_DEPTH=standard ANALYZER=main
make compat-all                                     # alle Ziele aus COMPAT_ALL im Makefile
```

`make compat` ohne `COMPAT` bricht ab. `COMPAT_ALL` im Makefile nennt jedes Ziel aus `suite.toml` beim Namen; kommt dort ein Ziel dazu, schlägt ein Test fehl, bis es auch in der Liste steht. Beide Targets rufen `run-suite.py` mit `--container --compact --pause-after controls --depth quick --budget 40` auf; `COMPAT_BUDGET` ändert das Budget je App, `--budget USD` ersetzt bei jedem Aufruf das Budget aus `suite.toml`. `--pause-after PHASE` gibt die Suite an den Analyzer weiter, der vor der Phase nach PHASE anhält und dann mit Exit-Code 4 endet. PHASE ist eine von `reconnaissance`, `architecture`, `trust-boundaries`, `controls`, `threat-analysis`, `consolidation` und `abuse-cases`. Als bestanden zählt nur Exit-Code 4. Ein erschöpftes Budget, ein Rate-Limit oder eine verlorene Verbindung (Exit-Code 3) zählen als Fehler. Die erreichte Phase liest die Suite aus der Stop-Meldung in `console.log`. Ein so pausierter Lauf bekommt kein Manifest, lässt sich nicht veröffentlichen und kann mit `--resume` zu Ende laufen. `--pause-after` und `--compact` gibt es nur für Assessments, also nicht zusammen mit `--verify`, `--verify-only`, `--dry-run` oder `--publish`.

Mit `--compact` steht oben ein knapper Kopf: was geprüft wird, Tiefe und Budget, wo die Läufe liegen, dann Zugangsdaten und Analyzer, während des Image-Builds mit Spinner. Ein Image, das die Suite für denselben Analyzer-Commit schon gebaut hat, nimmt sie wieder (das gilt auch ohne `--compact`). Darunter steht von Anfang an der Block `Apps` mit allen Apps, eine Zeile je App. Wartende haben `·` und ihre Beschreibung aus `suite.toml`, fertige ✓ oder ✗. Die laufende zeigt einen Spinner, die aktuelle Phase mit der Restzeit-Schätzung des Analyzers, die bisherigen Kosten und die Dauer; vor der ersten Phase steht dort `pre-run checks`. Darunter steht eine Summenzeile. Phase und Kosten liest die Suite einmal pro Sekunde aus der Progress-Datei des Analyzers (`progress.jsonl` im Laufverzeichnis). Die Ausgabe des Analyzers geht nach `analyzer-output.log` daneben, nicht aufs Terminal. Unter einem gescheiterten Scan stehen die letzten acht Zeilen davon, also die Stop-Meldung mit dem Grund, vollständig und bei Bedarf umbrochen, dazu die Pfade und der Befehl zum Fortsetzen:

```
━━ appsec-analyzer compatibility run ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Test         4 apps up to the end of the phase controls; passed when the analyzer stops there
  Depth        quick · budget USD 40 per app
  Runs         .work/runs/<app>/<depth>/<time>/
  Credentials  CLAUDE_CODE_OAUTH_TOKEN from ~/.config/appsec-suite/oauth-token
  Analyzer     dev · 846b2601 (2026-12-06) · appsec-analyzer-suite:846b260104e2 · 33s

━━ Apps ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          App         Result                                     Cost    Time
  ✓ [1/4] juice-shop  after phase 4/8 Controls               USD 1.37  4m 12s
  ✗ [2/4] dvwa        failed in 2/8 Architecture (exit 1)    USD 0.60  2m 40s
      ✗ Assessment failed
        Reason   ValueError: … in orchestration_controller.py:1234
      Files        .work/runs/dvwa/quick/20261206-210000/assessment
      Continue     ./run-suite.py --container --analyzer dev --compact --pause-after controls --resume dvwa --depth quick
      Output       .work/runs/dvwa/quick/20261206-210000/analyzer-output.log

  ⠼ [3/4] webgoat     2/7 Architecture · ~21m left           USD 0.60  1m 10s
  · [4/4] nodegoat    OWASP NodeGoat: Node.js, Express, MongoDB

  1 passed · 1 failed · 2 to go · USD 2.57 · 8m 02s
```

Am Ende bleibt die Summenzeile mit den Zählern, den Gesamtkosten und der Gesamtdauer stehen. Der Exit-Code ist 0, wenn alle Scans ihr Ziel erreicht haben, sonst 1. Ctrl-C erreicht auch den Analyzer, der seine fertigen Schritte behält und anhält. Die laufende Zeile endet dann mit `⏸ interrupted`, darunter stehen der Befehl zum Fortsetzen und die Summe der bisherigen Scans. Weitere Ziele starten nicht, der Exit-Code ist 130. Ohne Terminal, etwa in CI oder hinter `| tee`, gibt es keinen Spinner. Stattdessen kommt beim Start jeder App und bei jeder neuen Phase eine eigene Zeile mit `▸`, Kosten und Dauer, am Ende der App ihre Ergebniszeile.

## Security Score

`score-suite.py` lässt `security-score` aus [appsec-tools](https://github.com/appsec-foundry/appsec-tools) gegen dieselben Ziele aus `suite.toml` laufen. Das Tool arbeitet deterministisch, ohne Modellaufrufe; ein Lauf über alle Ziele dauert wenige Minuten und kostet nichts.

```sh
make score-all                       # alle Ziele
make juice-shop-score                # ein Ziel
make score-all TOOLS=dev             # ein anderer Branch von appsec-tools
make score-publish                   # den letzten Lauf nach results/score und committen
make score-pin                        # alle Ziele auf ihren neuesten Commit; PIN="dvwa" für eines
```

Anders als die Assessments scannt die Suite jedes Ziel bei dem Commit, den `score.toml` festlegt. Eine geänderte Zahl kommt dann vom Tool und nicht vom Zielrepo. `make score-pin` zieht die Commits nach. Das Tool kommt aus `appsec-foundry/appsec-tools` auf GitHub (`[tool] checkout` in `score.toml`), Branch `main` oder der aus `TOOLS`. Lokal und im Workflow läuft damit dieselbe Version, die auch Nutzer installieren. Welche es war, steht oben in der Ausgabe und in jedem Ergebnis. Commits, die noch nicht gepusht sind, testet `make score-all ARGS="--tools-checkout /home/mrohr/appsec-tools"`; ungespeicherte Änderungen laufen nie.

Ein Ziel besteht, wenn security-score eine Gesamtzahl ausgibt, so wie sie auch die CLI zeigt. Verdict `incomplete` (etwa wegen nicht geparster Dateien) und einzelne Bereiche ohne Zahl (Not assessed) lassen es nicht scheitern; `–` in der Tabelle zeigt sie weiter an. Jedes Ziel zeigt im Lauf den Score wie die CLI (`12/100 (Very bad)`) und dahinter in derselben Zeile den Bereich und das Finding, das ihn bestimmt (gekürzt nur, wenn das Terminal zu schmal ist), dazu `indicative`, wenn die Zahl nur vorläufig ist, und wie viele Dateien wegen der Grenzen des Tools ungelesen blieben. Nur die Scores sind nach Rating gefärbt: grün Good/Very good, gelb OK/Needs improvement, rot Bad/Very bad. Die Spalte Change zeigt nur Abweichungen vom veröffentlichten Stand in `results/score` (etwa `48→52`, `Data 50→55`, `+JS-SQL`); ohne veröffentlichten Stand fehlt sie, und die Zusammenfassung nennt, wie viele Ziele sich geändert haben. Verfehlte Erwartungen stehen in der Zusammenfassung; `make` endet dann ohne eigene Fehlermeldung, nur `./score-suite.py` selbst (und damit der Workflow) endet mit Status 1. Not applicable gilt nur für Bereiche, die `score.toml` beim Ziel unter `not_applicable` nennt, derzeit KI bei Apps ohne KI-SDK, Modellaufruf oder MCP-Server. Dazu kann `score.toml` je Ziel Spannen für die Gesamtzahl und einzelne Bereiche sowie Regel-IDs festlegen, die unter den Findings sein müssen. Über alle Ziele muss der Median der absichtlich verwundbaren Apps unter dem der Referenz-Apps liegen.

Die Ausgabe zeigt eine Tabelle mit Gesamtzahl und Bereichen je Ziel und, sobald `results/score` einen Stand hat, die Änderungen dagegen: Zahlen vorher→nachher, neue (`+REGEL`) und weggefallene Regeln (`-REGEL`). Darunter steht für jedes Ziel ohne echten Score eine Zeile mit dem Grund. Der Exit-Code ist 0, wenn alle Ziele bestehen, sonst 1. Die volle JSON-Ausgabe des Tools liegt unter `.work/score/runs/<zeit>/`. `results/score/<ziel>.json` übernimmt davon nur Zahlen, Bewertungen und Fundstellen, ohne lokale Pfade.

## Ablauf je Scan

1. `.work/analyzer/<branch>` ist ein Klon des lokalen Checkouts. Vor jedem Suite-Lauf holt das Skript den Stand des lokalen Branches `dev` (Default) bzw. `main`. Uncommittete Änderungen im Checkout gehen nicht ein, und von GitHub wird nichts nachgeladen; dafür im Checkout selbst `git pull` ausführen. Weil der Klon getrennt ist, kann man im Checkout weiterarbeiten, während die Suite läuft.
2. `assess --repo <url>` schreibt nach `assessment/` in einem neuen Laufverzeichnis `.work/runs/<ziel>/<tiefe>/<zeitstempel>/`, siehe [Ablage](#ablage). Ein neuer Lauf übernimmt so keine Modellantworten aus früheren Läufen. `.work` ist ein eigenes Git-Repo, damit die `.gitignore`-Einträge, die der Analyzer für jedes Output-Verzeichnis anlegt, dort landen und nicht in diesem Repo.
3. Meldet `appsec-analyzer results` das Assessment als vollständig, schreibt die Suite `run-<ziel>-<tiefe>.json` in `assessment/`: Analyzer- und Ziel-Commit, Befehl, Zeiten, Abschlusszusammenfassung, Phasen und die Liste der Report-Dateien. Dieses Manifest markiert das Assessment als vollständig; nach `results/` kommt noch nichts.

Abgebrochene oder pausierte Läufe (Exit-Code 3 bei Provider-Problemen) bekommen kein Manifest und lassen sich nicht veröffentlichen. Ihr Arbeitsverzeichnis bleibt in `.work`, und `--resume` setzt den letzten Lauf fort, den derselbe Analyzer-Branch begonnen hat. Der Analyzer klont dabei neu; hat sich der Default-Branch inzwischen geändert, beginnt er von vorn und wiederholt alle Modellschritte.

## Veröffentlichen

Ein Lauf landet nicht von selbst in `results/` und in der Git-Historie. So kann man ihn erst ansehen, und kaputte oder halbe Läufe bleiben aus dem Archiv.

```sh
./run-suite.py --publish juice-shop                  # neuester vollständiger Lauf von juice-shop, standard
./run-suite.py --publish juice-shop dvwa --depth quick
make juice-shop-publish
make publish-all                                     # jeder noch nicht veröffentlichte fertige Lauf
```

`--publish` startet nichts. Es nimmt je Ziel und Tiefe den neuesten Lauf unter `.work/runs/<ziel>/<tiefe>/`, der ein vollständiges Assessment oder eine vollständige Verifikation hat, egal mit welchem Analyzer-Branch er lief. Es kopiert ihn in ein eigenes Verzeichnis unter `results/<ziel>/<tiefe>/`, siehe [Ablage](#ablage), und committet nur dieses, Assessment und Verifikation eines Laufs zusammen in einem Commit. Ein `--verify-only`-Lauf kommt in das Verzeichnis des Assessments, das er geprüft hat. Bereits gestagte andere Änderungen bleiben außen vor. Der Betreff nennt Ziel, Tiefe, Analyzer-Branch und -Commit, die Befunde und die Zahl der verifizierten Befunde; der Text enthält die Abschlusszusammenfassungen und die Commits von Analyzer, Verifier und Ziel. Danach steht der Commit in `published` im Laufverzeichnis, und ein zweites `--publish` überspringt den Lauf. Haben sich die Dateien gegenüber `results/` nicht geändert, entsteht kein Commit.

`make publish-all` (`./run-suite.py --publish --all-runs --depth all '*'`) nimmt nicht nur den neuesten Lauf je Ziel und Tiefe, sondern jeden fertigen Lauf in `.work/runs/`, der noch nicht veröffentlicht ist, den ältesten zuerst und je Lauf ein Commit. Ziele ohne solchen Lauf erwähnt die Ausgabe nicht. Gepusht wird in beiden Fällen nicht; das macht `git push`.

`--commit` macht dasselbe direkt nach jedem Scan, als letzten Schritt `Publish`, aber nur wenn alle Läufe des Scans vollständig sind. Scheitert die Verifikation, bleibt das vollständige Assessment im Laufverzeichnis, und `--publish` kann es später allein veröffentlichen. Der GitHub-Workflow nutzt `--commit`, weil `.work` den Job nicht überlebt.

Was nur in `.work/` liegt, ist nicht gesichert: `.work` ist per `.gitignore` ausgeschlossen.

## Ablage

Jeder veröffentlichte Lauf bekommt ein eigenes Verzeichnis `results/<ziel>/<tiefe>/<zeit>_<branch>_<commit>/`. Die Zeit ist die des Laufverzeichnisses in `.work/runs`, Branch und Commit sind die des Analyzers; `feature/x` wird zu `feature+x`. Läufe mit einem anderen Modellprofil als `claude` bekommen `_<profil>` angehängt, siehe [Andere Modelle (GPT)](#andere-modelle-gpt). Frühere Läufe bleiben neben dem neuesten liegen, auch die anderer Branches, und nichts überschreibt sich. Ein zweites Veröffentlichen desselben Laufs schreibt in dasselbe Verzeichnis.

```
results/juice-shop/standard/20261206-125000_dev_743fa223/
  appsec-assessment-juice-shop-standard.md / .yaml / .html   Report und Daten
  appsec-assessment-juice-shop-standard.figure*.svg         Diagramme
  appsec-assessment-juice-shop-standard.sarif.json
  sbom-juice-shop-standard.cdx.json                         Stückliste der Pakete (CycloneDX), nur mit --sca
  console-juice-shop-standard.log                           Konsolenausgabe in Farbe
  run-issues-juice-shop-standard.json                       optionale Prüfungen ohne Ergebnis
  run-juice-shop-standard.json                              Analyzer- und Ziel-Commit, Befehl, Zeiten, Zusammenfassung
  diagrams/
    appsec-assessment-juice-shop-standard.data-flow-*.svg   Datenfluss je Befund, aus export --formats svg
    appsec-assessment-juice-shop-standard.abuse-case-*.svg  Abuse Cases, aus export --formats svg
```

Die Report-Dateien sind die Kopien, die der Analyzer mit `--slug` selbst anlegt; die Verweise auf Diagramme in der Markdown-Datei zeigen auf die Dateien mit Slug. Läufe anderer Analyzer-Branches als `dev` und `main` legen nur Daten ab: keine `.html`-, `.md`-, `.svg`- und `.pdf`-Dateien, auch nicht die annotierten Reports. Bei Juice Shop standard sind das etwa 1,2 MB für ein Assessment und 2,7 MB mit Verifikation statt 8,6 MB. Die übrigen privaten Arbeitsdateien (`.assessment-work` mit Diagnosen und `failed-jobs.json`) bleiben in `.work/` und sind per `.gitignore` ausgeschlossen.

Dort bekommt jeder Lauf ein eigenes Verzeichnis, in dem Assessment und Verifikation nebeneinander liegen:

```
.work/runs/juice-shop/standard/20261206-125000/
  analyzer-branch    Branch des Analyzers, nach dem --resume den Lauf auswählt
  assessment/        Ausgabe des Analyzers; run-<slug>.json, sobald sie vollständig ist
  verification/      Ausgabe des Verifiers mit scope.yaml, evidence/ und agent-log.jsonl;
                     run-verification-<slug>.json, sobald sie vollständig ist
  published          Commit, mit dem --publish oder --commit den Lauf veröffentlicht hat
```

`--verify-only` legt einen eigenen Lauf an, der nur `verification/` enthält, ebenso eine Verifikation nach `--resume`, wenn der Lauf schon eine hat. Die Klone von Analyzer und Verifier (`.work/analyzer/<branch>`, `.work/verifier/<branch>`) und der Quellcode für den Verifier (`.work/sources/<ziel>/<commit>`) gehören zu keinem Lauf und liegen direkt unter `.work/`.

Auswerten und vergleichen:

```sh
ls results/juice-shop/quick/                                   # alle veröffentlichten Läufe, nach Zeit
ls -d results/juice-shop/quick/*_feature+x_*                    # nur die eines Branches
./list-results.py --yaml                                       # alle Report-Daten als Pfadliste
git diff --no-index results/juice-shop/quick/<lauf-a>/appsec-assessment-juice-shop-quick.yaml \
                    results/juice-shop/quick/<lauf-b>/appsec-assessment-juice-shop-quick.yaml
```

Bis Dezember 2026 lagen die Dateien ohne Laufverzeichnis direkt in `results/<ziel>/`, je Slug nur der letzte Lauf; ältere Stände stehen in der Git-Historie.

### Alte Läufe löschen

Die Website hat bewusst keinen Lösch-Link, weil sie öffentlich ist. Gelöscht wird unter Actions → `4 Clean up old runs`; starten kann das nur, wer Schreibrecht im Repo hat. Ohne den Haken bei `delete` ändert der Lauf nichts: Seine Übersichtsseite zeigt alle Läufe mit Größe und markiert, was wegkäme. Mit `clean_up` bleiben je App und Tiefe die letzten drei erfolgreichen Läufe, dazu der letzte vollständige, falls er älter ist, und alle nicht erfolgreichen seit dem letzten erfolgreichen; die übrigen gehen. Erfolgreich heißt: Der Lauf hat einen HTML-Report, ob verifiziert oder nicht. Vollständig heißt: Zum Report gehört auch eine Verifikation aller Findings. Den letzten vollständigen Report einer App in standard und in thorough löscht das Skript nie, auch nicht, wenn man den Lauf in `runs` nennt; gibt es keinen vollständigen, gilt das für den letzten erfolgreichen. Standard-Läufe verdrängen also keine Thorough-Läufe. Hat eine App in einer Tiefe keinen erfolgreichen Lauf, bleiben dort alle. In `runs` lassen sich stattdessen einzelne Läufe nennen, mit der Zeit aus dem Verzeichnisnamen, mehrere mit Leerzeichen getrennt. Läufe unter `[results] keep` in `suite.toml` löscht das Skript nie; dort steht der Referenzlauf, gegen den Änderungen am Verifier gemessen werden. Jeden Montag räumt der Workflow von selbst nach der Regel von `clean_up` auf, löscht dabei aber nur Läufe, die älter als 7 Tage sind, damit neuere zum Vergleichen bleiben. Abstellen lässt sich das, indem man `schedule` in `delete-runs.yml` entfernt. Nicht löschen, während eine Verifikation dieses Laufs noch läuft. Lokal geht dasselbe ohne Push:

```sh
./delete-runs.py                             # alle Läufe zeigen
./delete-runs.py 20261220-080606             # zeigen, was wegkäme
./delete-runs.py --clean-up --delete         # aufräumen und committen
```

Gelöschte Läufe fehlen danach auf der Website und in ihrer Kostensumme. In der Git-Historie bleiben sie erhalten, das Repo wird dadurch also nicht kleiner.

## Reports im Browser

Die Reports und Diagramme aus `results/` stehen als Website unter <https://matthiasrohr.github.io/appsec-analyzer-test/>. Je Anwendung ist der neueste Lauf mit Report zu sehen, die anderen lassen sich aufklappen. Jeder Lauf hat zwei Ebenen: oben `Dynamic Verification` mit dem Report samt Verifikation durch den Verifier und weiteren Verifikationen, darunter `Static Assessment` mit dem Report nur des Analyzers, dem Architekturdiagramm (Figure 1a) und allen Diagrammen. Lief das Assessment mit `--sca`, folgt als eigener Bereich `Dependencies (SCA)` mit dem Ergebnis, Links auf die Findings im Report und der SBOM zum Öffnen oder Herunterladen. Bei jedem Lauf stehen die Modellkosten von Assessment und Verifikationen, im Kopf der Seite ihre Summe über alle Läufe in `results/`; es sind Beträge zu API-Preisen, und abgebrochene oder nicht veröffentlichte Läufe fehlen darin. Die Seite ist öffentlich wie das Repo. In den Reports sind dort alle Findings aufgeklappt, auch wo die Datei in `results/` sie einklappt. Die Seite enthält nur die `.html`- und `.svg`-Dateien und die SBOMs; Markdown, YAML, SARIF und Logs verlinkt jeder Lauf auf GitHub. Läufe anderer Analyzer-Branches als `dev` und `main` haben keinen Report, siehe [Ablage](#ablage), und stehen nur mit ihren Zahlen da.

`.github/workflows/pages.yml` baut die Seite aus `main`, nach jedem Lauf von `1 Scan and verify` und `4 Clean up old runs` auf `main`, nach einem Push, der `results/` ändert, und von Hand mit `gh workflow run pages.yml`. Einmal nötig ist dafür Settings → Pages → Source: GitHub Actions. GitHub Pages nimmt höchstens 1 GB je Seite; die Größe steht im Log des Builds, und darüber bricht er ab. Dann [alte Läufe löschen](#alte-läufe-löschen).

Die Zeit eines Laufs ist sein Start in deutscher Zeit; der Verzeichnisname enthält dieselbe Zeit in UTC.

`make site` baut dieselbe Seite lokal nach `.work/site/`; `index.html` lässt sich direkt im Browser öffnen.

## Beispiele

[appsec-analyzer-examples](https://github.com/appsec-foundry/appsec-analyzer-examples) zeigt ausgewählte Apps öffentlich als Beispiele. Neue Läufe kommen nicht von selbst dorthin: `update-examples.py` im Examples-Repo übernimmt je App den neuesten Lauf in standard und den neuesten in thorough, falls es sie gibt, und ein Pull Request dort zeigt das Ergebnis vor der Veröffentlichung. Infrage kommen nur Läufe der Analyzer-Branches `dev` und `main` mit HTML-Report und einer Verifikation aller Findings. Welche Apps dabei sind, steht dort in `examples.toml`. Im Checkout des Examples-Repos, neben dem dieses Repo liegt:

```sh
git switch -c update-examples
./update-examples.py --results ../appsec-analyzer-test/results              # alle Apps
./update-examples.py --results ../appsec-analyzer-test/results juice-shop   # nur eine
```

## Im Container

`--container` führt den Analyzer in seinem eigenen Image aus, gebaut aus dessen `Dockerfile` (siehe `docs/container.md` im Analyzer). Die Suite baut es vor den Scans aus dem Klon in `.work/analyzer/<branch>` und taggt es als `appsec-analyzer-suite:<commit>`; Docker übernimmt unveränderte Schichten aus dem Cache. Ergebnisse prüfen, ablegen und committen läuft weiter auf dem Host. Der Container sieht nur das Verzeichnis seines Laufs, unter demselben Pfad, und läuft ohne Capabilities und mit `no-new-privileges`.

Ein `claude login` gilt im Container nicht. Die Suite reicht `ANTHROPIC_API_KEY` oder `CLAUDE_CODE_OAUTH_TOKEN` durch, wenn eine der Variablen gesetzt ist, mit `--profile codex` stattdessen nur `OPENAI_API_KEY`. Den Wert nicht in die Kommandozeile schreiben, sondern etwa mit `read -rs CLAUDE_CODE_OAUTH_TOKEN && export CLAUDE_CODE_OAUTH_TOKEN` setzen.

Ist keine der beiden gesetzt, liest die Suite `CLAUDE_CODE_OAUTH_TOKEN` aus `~/.config/appsec-suite/oauth-token`. Dann laufen `--container`, `--verify` und die Make-Ziele aus jeder Shell, auch aus Claude Code heraus. Den Token erzeugt `claude setup-token`; er läuft über die Claude-Subscription, nicht über die API. Einmal ablegen, ohne dass er in Kommandozeile oder Shell-History landet (Token einfügen, Enter):

```sh
mkdir -p -m 700 ~/.config/appsec-suite
(umask 077 && read -rs t && printf '%s\n' "$t" > ~/.config/appsec-suite/oauth-token)
```

Die Datei muss dir gehören und darf nur für dich lesbar sein, sonst bricht die Suite mit Exit-Code 2 ab, bevor etwas startet.

```sh
./run-suite.py --container juice-shop --depth quick
```

Das Image enthält weder Mermaid CLI noch Chrome; die Diagramme im HTML-Report zeichnet der Analyzer selbst als SVG. Nur in Läufen mit einem Analyzer-Stand vor diesem Renderer (Analyzer-Commit bf8f96f), etwa dev 743fa223, stehen sie dort noch als Code. `run-*.json` nennt unter `analyzer.image` das verwendete Image.

## Verifikation gegen die laufende App

Mit `--verify` startet die Suite nach jedem vollständigen Assessment die Ziel-App in Docker und lässt appsec-verifier die Befunde gegen sie prüfen. Der Verifier bekommt das Assessment aus dem Laufverzeichnis, schreibgeschützt. `--verify-only` überspringt den Analyzer und nimmt das neueste veröffentlichte Assessment des Branches aus `--analyzer` (Default `dev`) unter `results/<ziel>/<tiefe>/`; `make juice-shop-verify ANALYZER=feature/x` prüft also den neuesten Lauf von `feature/x`. Zusammen mit `--dry-run` läuft nur `appsec-verifier preflight`: App, Setup und Logins werden geprüft, aber kein Befund getestet. Verifizieren lassen sich die Ziele mit einer Tabelle `[targets.<ziel>.app]` in `suite.toml`, derzeit juice-shop, dvwa, vampi, dvws-node, aspgoat und vulnerable-symfony; `--list` markiert sie mit ✓ unter App.

Kurzformen im `Makefile`:

```sh
make list                       # Ziele, ✓ unter App: verifizierbar
make juice-shop-full            # wie full-test, danach Review mit Claude; nur lokal
make juice-shop-review          # nur Review des letzten vollständigen Laufs
make juice-shop-full-test       # Assessment im Container, dann Verifikation
make dvwa-full-test DEPTH=quick
make juice-shop-assess          # nur Assessment im Container, ohne App
make juice-shop-assess-base-url # nur Assessment im Container, gegen die App mit --base-url; kein Verifier
make juice-shop-verify          # nur Verifier, gegen das neueste Assessment von dev in results/
make juice-shop-check           # App, Setup und Logins; testet keinen Befund
make juice-shop-full-test-browser   # wie full-test, Verifier mit Proof-Browser; ebenso -verify-browser, -check-browser
make juice-shop-publish         # letzten vollständigen Lauf nach results/ und committen
make vampi-full-test            # weitere Apps mit ✓
make aspgoat-full-test
make vulnerable-symfony-full-test
make dvws-node-full-test
make webgoat-assess             # Ziel ohne App: nur Assessment
```

Weitere Beispiele je Anwendung stehen im Kopf des `Makefile`.

`DEPTH` (Default `standard`), `ANALYZER` (`dev`) und `VERIFIER` (`dev`) wählen Tiefe und Branches.

`--verify-minutes MINUTEN` setzt das Zeitlimit jeder Verifikation, etwa `make juice-shop-full-test ARGS="--verify-minutes 100"`. Ohne die Option gilt `minutes` unter `[verifier]` in `suite.toml`, je nach Tiefe des Assessments: 60 Minuten bei quick, 120 bei standard, 180 bei thorough. Das sind Obergrenzen; sind alle Findings getestet, endet der Lauf früher. Die Suite gibt den Wert als `--max-duration` weiter. Über 30 Minuten hebt sie auch das Limit der Modellaufrufe (`--max-calls`, Default 500) im selben Verhältnis an, sonst würde es den Lauf vorher beenden. Das Kostenlimit bleibt unverändert und kann den Lauf weiterhin früher beenden. Das Manifest der Verifikation nennt das Limit in `time_limit_minutes`. Im Workflow `scan-suite.yml` wählt die Eingabe `verify_minutes` den Wert, in ganzen Minuten von 1 bis 300; leer gelten die Werte aus `suite.toml`, bei Tiefe `all` 30 Minuten je Verifikation, damit alle Tiefen in die sechs Stunden eines Jobs passen. Sie wirkt nur bei den Zielen `-full-test` und `-verify`.

`--verify-findings IDS` prüft nur die genannten Findings, etwa `make juice-shop-verify ARGS="--verify-findings T-026,T-068"`, und `--verify-category LISTE` nur eine oder mehrere Klassen, etwa `xss,sqli`. Die Suite gibt sie als `--only` und `--category` an den Verifier weiter; sind beide gesetzt, gelten die Findings. So lässt sich eine Änderung am Verifier gegen ein veröffentlichtes Assessment messen, ohne alle Findings zu bezahlen. Das Ergebnis einer solchen Auswahl, ebenso das einer Verifikation mit einem anderen Verifier-Branch als `dev` und `main` (`VERIFIER=…`), ersetzt die vollständige Verifikation des Assessments nicht: `--publish` und `--commit` legen es in dessen Ergebnisverzeichnis unter `verify-<Zeit des Laufs>/` ab, und das Manifest nennt die Auswahl in `selection`. Den Gesamtstand zeigt `appsec-assessment-<ziel>-<tiefe>.combined.html` neben dem Assessment, siehe [Zusammengeführter Bericht](#zusammengeführter-bericht). Im Workflow `scan-suite.yml` sind es die Eingaben `verify_findings` und `verify_category`; sie wirken nur bei den Zielen `-full-test` und `-verify`.

Ohne `--local-verifier` läuft der Verifier in seinem eigenen Image. Die Suite baut es wie beim Analyzer aus dem committeten Stand des Branches im lokalen Checkout (`[verifier] checkout`): Klon in `.work/verifier/<branch>`, Tag `appsec-verifier-suite:<commit>`. Uncommittete Änderungen im Checkout gehen nicht ein. Der erste Build dauert einige Minuten und braucht Docker Hub, Debian, PyPI und die npm-Registry. Jeder Verifier-Lauf braucht `CLAUDE_CODE_OAUTH_TOKEN` oder `ANTHROPIC_API_KEY`, wie unter [Im Container](#im-container) beschrieben, auch `-check`: Der Preflight prüft zuerst Modellprofil und Zugang und kontaktiert App und Logins erst danach. Bei einem JSON-Login, den das Assessment nennt (Juice Shop), fragt er das Modell außerdem einmal nach den Feldnamen. Fehlen beide Variablen und die Token-Datei, bricht die Suite mit Exit-Code 2 ab, bevor etwas startet.

Bei `--container --verify` startet die App schon vor dem Assessment und läuft bis nach der Verifikation; Marker und Setup kommen erst vor der Verifikation. Die HTTPS-Prüfung des Analyzers lehnt Loopback-Adressen ab, deshalb tritt der Analyzer-Container dem Compose-Netzwerk der App bei und bekommt `--base-url http://<service>:<port> --expected-exposure internal`, bei Juice Shop also `http://app:3000`. Der Analyzer schickt einen anonymen GET und zeigt das Ergebnis im Report unter „HTTPS Check of the Deployment“. Es beschreibt den Testcontainer: Der spricht nur HTTP, der Check meldet also immer eine unverschlüsselte Verbindung, und aussagekräftig sind nur die Header, die die App selbst setzt. Kein Modell sieht das Ergebnis, es ändert keinen Befund. Ohne `--verify`, also auch bei `make <ziel>-assess`, startet keine App, und der Abschnitt fehlt im Report.

`--with-base-url` (`make <ziel>-assess-base-url`) testet nur diesen Teil: Die App startet wie bei `--container --verify` vor dem Assessment, der Analyzer bekommt dieselbe `--base-url`, danach wird die App entfernt. Es läuft kein Verifier, es fallen also keine Verifier-Kosten an und kein Verifier-Image wird gebaut. Ob die App antwortet, prüft `apps/probe.py` dann mit dem Python des Analyzer-Images. Die Option braucht `--container`, denn nur der Analyzer-Container erreicht die App über ihr Compose-Netz, und schließt `--verify`, `--verify-only`, `--compact` und `--pause-after` aus. Bei Zielen ohne `[targets.<ziel>.app]` läuft das Assessment ohne `--base-url`; Kopf und Zielliste weisen darauf hin.

Ablauf je Ziel:

1. Den gescannten Commit liest die Suite aus `meta.git` des Assessments und holt den Quellcode dieses Commits nach `.work/sources/<ziel>/<commit>`. Der Verifier bekommt ihn schreibgeschützt mit `--source`.
2. Läuft die App nicht schon seit dem Assessment, startet `docker compose up --wait` `apps/<ziel>/compose.yaml` unter dem Projektnamen `appsec-suite-<ziel>`. `apps/probe.py` wartet im Netzwerk der App, bis der Pfad `ready` antwortet, und schickt die Anfragen aus `setup`, bei DVWA etwa das Anlegen der Datenbank.
3. Ist `marker` gesetzt, legt die Suite per `docker cp` eine Datei mit Zufallstoken an diesen Pfad im App-Container. Damit kann der Verifier Path-Traversal nachweisen. Nennt `web_storage`, unter welchem Schlüssel die App ihr Login-Token im Browser ablegt, steht das in der Scope-Datei. Der Beweis-Browser erreicht damit auch Seiten hinter der Login-Prüfung der App.
4. Den Scope schreibt die Suite für jeden Lauf neu nach `verification/scope.yaml` im Laufverzeichnis, nur für den Besitzer lesbar: `base_url` der App, ein Zeitfenster von 12 Stunden, `environment: local` und gegebenenfalls die Marker-Datei.
5. Der Verifier-Container läuft mit `--network container:<app>` im Netzwerk-Namespace der App, ohne Capabilities und mit `no-new-privileges`. Er erreicht die App über `127.0.0.1:<port>`, und die App erreicht seinen Callback-Listener für SSRF-Beweise, der nur auf Loopback lauscht.
6. Nach der Verifikation entfernt `docker compose down --volumes` die App, ebenso nach einem Fehler, nach Ctrl-C oder wenn das Assessment scheitert.

Endet der Verifier mit Exit-Code 0 (alle ausgewählten Befunde getestet) oder 3 (ein Limit hat den Lauf beendet), schreibt die Suite `run-verification-<ziel>-<tiefe>.json` mit Verifier-Commit, App-Image, Konten, Befehl, Zeiten und den verifizierten Befunden nach `verification/`; `--publish` oder `--commit` veröffentlicht sie dann. Bei 3 weist die Ausgabe darauf hin, dass nicht alle Befunde getestet wurden. Bei jedem anderen Exit-Code gibt es kein Manifest, und die Verifikation lässt sich nicht veröffentlichen.

Davor exportiert die Suite die Urteile mit `appsec-verifier export` (im Container ohne Netzwerk) nach `analyzer-verification.json` und macht daraus `review-evidence.json`, den Review-Kontext, den auch der Workflow-Runner in `examples/workflow-runner` des Analyzers vor einem Claude-Review anlegt: je Befund Finding-ID, Urteil und ob der getestete Build zum Assessment passt, gebunden an die SHA-256 des Assessments; von der getesteten URL nur der Origin. Passt der Export nicht zum Assessment (andere Prüfsumme, unbekannte Finding-ID, unbekanntes Urteil, mehr als 4 MiB), entsteht kein Review-Kontext und die Ausgabe nennt den Grund unter `Review`; die Verifikation zählt trotzdem.

Danach speichert die Suite die Ausgabe von `appsec-verifier analyze-run --reasons` (im Container ohne Netzwerk, das Laufverzeichnis nur lesbar) als `run-analysis.txt`: Abdeckung, Zeiten und je Befund die Schritte, die der Verifier abgelehnt hat, mit Aktion, Art, Anzahl und den häufigsten aufgezeichneten Gründen. Die Gründe sind Text aus dem Agent-Log und können Anfragen an das Ziel nennen. Kennt der Verifier-Branch `--reasons` noch nicht, entsteht die Analyse ohne Gründe. Scheitert der Befehl, nennt die Ausgabe den Grund unter `Analysis`; die Verifikation zählt trotzdem.

Begründungen des Prüfagenten: `suite.toml` übergibt `verify` die Option `--log-reasoning`. Der Agent schreibt dann zu jedem Schritt, was er aus den bisherigen Ergebnissen schließt und warum er den Schritt tut. Der Text steht in `agent-log.jsonl`; die Konsole zeigt zusätzlich die abgelehnten Schritte mit Begründung und vollem Ablehnungsgrund. Das kostet pro Schritt etwas Modellausgabe und ändert kein Urteil.

Schreibanfragen: Mit `[verifier] intrusive = true`, so in `suite.toml` voreingestellt, bekommt `verify` die Option `--allow-intrusive`. Dann darf der Verifier für Befunde, die sich nur mit einer Schreibanfrage zeigen lassen, etwa Stored XSS, markierte POST-, PUT- und PATCH-Anfragen schicken, nie DELETE. Was er dabei anlegt, verschwindet mit dem App-Container nach dem Lauf. Eine App schaltet das mit `intrusive = false` in `[targets.<ziel>.app]` ab; fehlt der Eintrag oder steht dort etwas anderes als `true`, bleibt es aus. `-check` führt diese Befunde trotzdem unter „Not testable“, weil `appsec-verifier preflight` die Option nicht kennt.

Regeln für `apps/`: Eine Compose-Datei veröffentlicht keine Ports und nutzt weder `network_mode: host` noch `privileged`, sonst verweigert die Suite den Start. So ist die absichtlich verwundbare App von keinem anderen Rechner erreichbar. Images sind per Digest gepinnt; den Digest einer neuen Version liefert `docker buildx imagetools inspect IMAGE:TAG`. Die App kommt aus dem veröffentlichten Image und ist nicht aus dem gescannten Commit gebaut. Trägt das Image das Label `org.opencontainers.image.revision` und weicht es vom gescannten Commit ab, zeigt die Suite eine Notiz.

Die Passwörter in `suite.toml` sind öffentliche Seed-Daten der Ziele und gelten nur im Wegwerf-Container. Sie gehen ausschließlich als Umgebungsvariablen `SUITE_ACCOUNT_<n>_PASSWORD` und `SUITE_ADMIN_PASSWORD` in den Container, nie in die Kommandozeile, nach `run-verification-*.json` oder in die Commit-Nachricht.

Veröffentlicht liegt die Verifikation neben dem Assessment in dessen Verzeichnis unter `results/<ziel>/<tiefe>/`:

```
verification-juice-shop-standard.md / .yaml                  Report und Daten des Verifiers
appsec-assessment-juice-shop-standard.annotated.md / .yaml   Assessment mit dem Ergebnis je Befund
console-verification-juice-shop-standard.log                 Konsolenausgabe in Farbe
run-verification-juice-shop-standard.json                    Verifier-Commit, App-Image, Konten, Befehl, Zeiten
verification-juice-shop-standard.analyzer.json               Urteile aus appsec-verifier export
verification-juice-shop-standard.review-evidence.json        Review-Kontext wie im Workflow-Runner
verification-juice-shop-standard.analysis.txt                Auswertung des Laufs mit den abgelehnten Schritten
```

`evidence/` mit den aufgezeichneten Anfragen, `agent-log.jsonl` und `failed-findings.json` bleiben in `verification/` des Laufs unter `.work/runs/`. Ein neues Assessment bekommt ein neues Verzeichnis; die Verifikation eines früheren bleibt bei diesem.

Grenzen: Im Verifier-Image fehlt der Proof-Browser. Chrome braucht einen eigenen Netzwerk-Namespace, den ein Container mit Standardrechten nicht anlegen kann. Im Container-Modus gibt es deshalb weder Screenshots noch HTTP-Bilder im Report, und XSS-Befunde lassen sich nicht bestätigen. Das gilt auch für den GitHub-Workflow.

### Review mit Claude

`make <ziel>-review` (`./run-suite.py --review`) öffnet `appsec-analyzer review --with claude` auf dem neuesten Lauf in `.work/runs/<ziel>/<tiefe>/`, dessen Assessment vollständig ist. Der Analyzer kommt aus dem Klon des Branches, der das Assessment gemacht hat. Die App startet dafür nicht, Konten braucht das Review nicht. Wurde der Lauf verifiziert, nennt die Ausgabe den Pfad zu `verification/review-evidence.json`. Den gibt man Claude für die Urteile des Verifiers. `make <ziel>-full` macht erst `-full-test` und dann das Review. Beides ist interaktiv, läuft mit dem Claude-Login dieses Rechners und ist nicht für die GitHub-Workflows gedacht. Es nimmt nur Läufe aus `.work/runs`, keine veröffentlichten aus `results/`.

Findet der Analyzer in den Reports Werte, die er für Geheimnisse hält, verweigert er das Review („could not be cleared of secrets“). So war es bei Juice Shop, auch über den Workflow-Runner des Analyzers.

### Lokaler Verifier mit Proof-Browser

`--local-verifier` (zusammen mit `--verify` oder `--verify-only`) startet den Verifier statt im Image aus einem venv auf diesem Rechner. Dann nimmt sein Proof-Browser, das installierte Google Chrome, Screenshots und HTTP-Bilder auf und bestätigt XSS-Befunde. Der Container-Modus bleibt der Standard.

- Der Verifier kommt aus demselben Klon in `.work/verifier/<branch>`. Die Suite legt dafür `.work/verifier-venv/<commit>` an, wie es die Verifier-README für einen Checkout beschreibt: alle Pakete gepinnt und hash-geprüft aus `requirements.lock`, dann der Klon ohne Abhängigkeiten. Das venv wird je Commit einmal gebaut und wiederverwendet.
- Die App veröffentlicht ihren Port nur auf `127.0.0.1`, auf einem freien Port. Die Suite ergänzt dafür eine eigene Compose-Datei in `.work/apps/`; die Regeln für `apps/` prüft sie weiter an der Compose-Datei ohne diesen Zusatz. `apps/probe.py` läuft mit dem Python der Suite gegen diesen Port.
- Es braucht keinen Token: Der Verifier nutzt den `claude`-Login dieses Rechners, wie der lokale Analyzer.
- SSRF- und Out-of-Band-Befunde bleiben unbestätigt. Der Callback-Listener des Verifiers lauscht nur auf Loopback, und den Loopback des Hosts erreicht die App aus ihrem Container nicht. Das würde nur Host-Networking ändern, das die verwundbare App auf allen Schnittstellen des Hosts erreichbar machte; die Suite verweigert es.
- Kopf, Konsole und Commit-Nachricht nennen den Modus; `run-verification-*.json` hat dafür `verifier.mode` (`local` oder `container`).

### Zusammengeführter Bericht

Hat ein Assessment schon eine veröffentlichte Verifikation, schreibt die Suite nach jeder weiteren zusätzlich einen Bericht über alle: `combined.html` im Laufverzeichnis, nach dem Veröffentlichen `appsec-assessment-<ziel>-<tiefe>.combined.html` neben dem Assessment. Jeder Befund zeigt darin das Ergebnis genau eines Laufs: das neueste eindeutige (verifiziert, ohne Exploit gezeigt, nicht reproduzierbar oder durch eine Kontrolle blockiert, mit geprüftem Nachweis), ohne ein solches den neuesten Test. Ein späteres „undecided“ ersetzt also kein eindeutiges Ergebnis. Eine Tabelle oben nennt die Läufe, und jeder Befund nennt seinen und verweist auf dessen Bericht; nur dort stehen auch die Screenshots.

Nicht berücksichtigt werden Läufe mit einem anderen Verifier-Branch als `dev` und `main`, gegen ein anderes App-Image oder gegen einen anderen Stand des Assessments; der Bericht nennt sie. Die Einzelberichte bleiben unverändert, und es fallen keine Modellaufrufe an. Assessments anderer Analyzer-Branches als `dev` und `main` bekommen keinen, weil ihr HTML-Report nicht in `results/` liegt. Scheitert der Bericht, nennt die Ausgabe den Grund unter `Combined`, und die Verifikation zählt trotzdem.

Für schon veröffentlichte Läufe erzeugt ihn `combine-verifications.py` mit dem Python eines installierten Verifiers:

```sh
.work/verifier-venv/<commit>/bin/python combine-verifications.py results/juice-shop/standard/<lauf>/ juice-shop-standard --output combined.html
```

## GitHub Actions

Unter Actions stehen acht Workflows, zuerst die zum Starten, zuletzt die automatischen. Die Nummer im Namen legt die Reihenfolge fest, weil GitHub nach Namen sortiert:

| Workflow | Wofür | Start | Modellkosten | Ergebnis |
| --- | --- | --- | --- | --- |
| `1 Scan and verify` | eine App scannen, verifizieren oder beides | von Hand | ja | Commit in `results/`, danach auf der [Website](https://matthiasrohr.github.io/appsec-analyzer-test/) |
| `2 Compatibility check` | kommt der Analyzer bei jeder App bis zu einer bestimmten Phase? | von Hand | ja | nur Übersichtsseite und Artifact |
| `3 Security score` | `security-score` gegen die Apps, ohne Analyzer | von Hand | nein | Übersichtsseite und Artifact, mit `publish` auch `results/score` |
| `4 Clean up old runs` | zeigt die Läufe in `results/` und [löscht alte](#alte-läufe-löschen) | von Hand, montags automatisch | nein | Commit, danach die Website ohne diese Läufe |
| `5 Publish website` | baut die [Website](#reports-im-browser) aus `results/` | automatisch | nein | Website |
| `6 PushWard monitor` | zeigt laufende Workflows 1 bis 3 über [PushWard](https://pushward.app) als Live-Aktivität auf dem Handy, bei `1 Scan and verify` mit Phase und Prozent | automatisch | nein | nur die Anzeige auf dem Handy |
| `7 Tests` | die Tests der Skripte dieses Repos, lokal mit `python3.12 -m unittest discover -s tests` | bei jedem Pull Request und Push auf `main`, der nicht nur `results/` ändert | nein | nur der Status des Laufs |
| `8 Search for causes` | Claude sucht im Code von Analyzer und Verifier nach Ursachen für [Auffälligkeiten eines Laufs](#fehler-check-und-ursachensuche) und schlägt allgemeine Korrekturen vor | nach `1 Scan and verify`, wenn es etwas Neues gibt, oder von Hand | ja, höchstens 3 USD | Übersichtsseite, Log und Artifact; ändert nichts |

Zum Starten links den Workflow wählen, dann `Run workflow`. Bei `1 Scan and verify` wählt man App und Aktion. `juice-shop`, `dvwa`, `vampi`, `dvws-node`, `aspgoat` und `vulnerable-symfony` stehen oben, weil die Suite sie starten und verifizieren kann; die übrigen Apps folgen alphabetisch. Bei ihnen führt `full-test` nur das Assessment aus, wie `assess`, und der Lauf zeigt dazu eine Warnung; `assess-base-url`, `verify` und `check` lehnt der Workflow ab, bevor Kosten entstehen.

| Aktion | Was läuft |
| --- | --- |
| `full-test` | Assessment, danach Verifikation gegen die laufende App |
| `assess` | nur das Assessment; die einzige Aktion für alle Apps |
| `assess-base-url` | nur das Assessment, der Analyzer bekommt die Adresse der laufenden App |
| `verify` | nur die Verifikation eines Assessments aus `results/` |
| `check` | App, Setup und Logins; prüft kein Finding |

`full-test`, `verify` und `check` laufen mit Proof-Browser, den der Verifier für den Nachweis von XSS braucht. Wer ohne Browser im Container testen will, nimmt den Haken bei `browser` heraus. Das Assessment prüft auch die Abhängigkeiten der App (`--sca`, siehe [Aufruf](#aufruf)), solange der Haken bei `sca` gesetzt ist, wie es voreingestellt ist; bei `verify` und `check` wirkt er nicht. Für einen Analyzer-Branch, der `--sca` nicht kennt, muss er heraus. Ergebnis, Findings und Kosten eines Laufs stehen auf seiner Übersichtsseite.

Der Workflow `.github/workflows/scan-suite.yml` führt ein Make-Ziel auf einem GitHub-Runner aus, mit `--commit`, und pusht die Ergebnis-Commits auf den Branch, auf dem er lief. Start unter Actions → `1 Scan and verify` oder mit:

```sh
gh workflow run scan-suite.yml -f app=juice-shop -f action=full-test
gh workflow run scan-suite.yml -f app=dvwa -f action=assess -f depth=quick
gh workflow run scan-suite.yml -f app=juice-shop -f action=assess -f depth=quick -f analyzer=feature/x
gh run watch
```

Eingaben sind `app`, `action` und `browser`, aus denen der Workflow das Make-Ziel bildet, etwa `juice-shop-full-test-browser`, dazu `depth`, `sca`, `analyzer`, `verifier`, `resume_run`, `dry_run` und `causes` (siehe [Fehler-Check und Ursachensuche](#fehler-check-und-ursachensuche)). `analyzer` ist ein Freitextfeld für den Branch (Default `dev`, ebenso `main` oder ein Feature-Branch); der erste Schritt prüft den Namen wie im [Kompatibilitätslauf](#kompatibilitätslauf)-Workflow. Der Branch muss auf GitHub liegen. Seine Ergebnisse landen in einem eigenen Verzeichnis, siehe [Ablage](#ablage). Der Workflow ruft `make <app>-<action> DEPTH=… ANALYZER=… ARGS=…` auf und gibt über `ARGS` `--commit`, `--checkout` und `--verifier-checkout` mit. Den Analyzer holt er von `appsec-foundry/appsec-analyzer`, den Verifier von `appsec-foundry/appsec-verifier`, vom Branch in `verifier` (Default `dev`, geprüft wie `analyzer`); Commits, die nur in lokalen Checkouts liegen, fehlen also. Mit einem Feature-Branch des Verifiers lässt sich eine Änderung vor ihrem Merge messen, etwa `-f app=juice-shop -f action=verify -f verify_findings=T-068 -f verifier=claude/x`; ihr Ergebnis legt die Suite wie das einer Auswahl unter `verify-<Zeit des Laufs>/` neben die vollständige Verifikation. Mit `browser=false` verifizieren `full-test`, `verify` und `check` im Container, ohne Proof-Browser. Mit `browser`, dem Default, nehmen sie `--local-verifier`: Der Workflow erlaubt dafür auf dem Runner unprivilegierte User-Namespaces (`kernel.apparmor_restrict_unprivileged_userns=0`, der Runner wird nach dem Job verworfen), prüft `unshare` und Chrome und installiert die Claude CLI in der Version und mit dem Hash, die das Dockerfile des Verifiers festlegt; der Verifier nutzt dann `CLAUDE_CODE_OAUTH_TOKEN` statt eines Logins. Kommt ein neues Ziel in `suite.toml` dazu, muss es auch in die Liste `options` von `app`, alphabetisch und eines mit App vor den anderen; ein Test prüft das.

Bricht ein Assessment ab, setzt `resume_run` es fort, auch nach einer Korrektur am Analyzer:

```sh
gh workflow run scan-suite.yml -f app=juice-shop -f action=full-test -f resume_run=53131758875
```

Der Wert ist die Nummer des abgebrochenen Laufs aus seiner Adresse (`/actions/runs/<nummer>`). Der Workflow lädt dessen Artefakt `runs-<app>-…` nach `.work/runs` und ruft die Suite mit `--resume` auf. App, Tiefe, `sca` und Analyzer-Branch müssen dieselben sein. Fertige Schritte kosten nichts erneut, ihre bisherigen Kosten zählen aber zum Limit. Hat sich der Quellcode der App oder eine Einstellung geändert, beginnt der Analyzer einen neuen Lauf und übernimmt nur die Schritte, die noch passen. Findet der Workflow keinen passenden Lauf, endet er vor dem ersten Modellaufruf. Artefakte löscht GitHub nach 90 Tagen.

Den [Kompatibilitätslauf](#kompatibilitätslauf) startet ein eigener Workflow, `.github/workflows/compat-run.yml`:

```sh
gh workflow run compat-run.yml                        # alle Apps, make compat-all
gh workflow run compat-run.yml -f app=juice-shop      # eine App, make compat COMPAT=juice-shop
gh workflow run compat-run.yml -f app=dvwa -f pause_after=architecture -f depth=standard -f analyzer=main
gh workflow run compat-run.yml -f app=dvwa -f analyzer=feature/x   # ein Feature-Branch des Analyzers
```

Eingaben sind `app` (`all` oder ein Ziel aus `suite.toml`), `pause_after` (Default `controls`), `depth` (Default `quick`) und `analyzer`, ein Freitextfeld für den Branch (Default `dev`, ebenso `main` oder ein Feature-Branch wie `feature/x`). Der erste Schritt lehnt Namen mit anderen Zeichen als Buchstaben, Ziffern, `.`, `_`, `/` und `-` ab, ebenso einen führenden `-` und `..`, weil der Name über `make` in eine Shell-Zeile geht; `run-suite.py --analyzer` prüft genauso. Ein Branch mit `/` bekommt lokal den Clone `.work/analyzer/feature+x`. Den Analyzer holt er wie der andere Workflow von `appsec-foundry/appsec-analyzer`. Er committet und pusht nichts und hat deshalb nur Leserechte. Die Zeilen aus dem Block `Apps` stehen auf der Übersichtsseite des Laufs, die Laufverzeichnisse mit `console.log`, `analyzer-output.log` und `progress.jsonl` liegen als Artifact bereit. Der Job schlägt fehl, wenn eine App die Phase nicht erreicht. Im Log zeigen Zeilen mit `▸` den Start jeder App und jede neue Phase; die Übersichtsseite lässt sie weg und zeigt nur die Ergebnisse. Auch dieser Workflow braucht jedes neue Ziel in seiner Liste `options`; ein Test prüft das, ebenso die Phasen.

Den [Security Score](#security-score) startet `.github/workflows/score-run.yml`:

```sh
gh workflow run score-run.yml                         # alle Apps, wie make score-all
gh workflow run score-run.yml -f app=juice-shop       # eine App, make juice-shop-score
gh workflow run score-run.yml -f tools=dev -f publish=true
```

Eingaben sind `app`, `tools` (Branch von `appsec-foundry/appsec-tools`, Default `main`) und `publish`. Der Job, der scannt, hat nur Leserechte und braucht keine Secrets. Tabelle und Gründe stehen auf der Übersichtsseite, die Laufverzeichnisse als Artifact `score-runs-<run-id>`. Mit `publish` übernimmt ein zweiter Job mit Schreibrecht die Ergebnisse aus diesem Artifact nach `results/score` und pusht den Commit, auch wenn Ziele durchgefallen sind. Neue Ziele müssen auch hier in die Liste `options`; ein Test prüft das.

### Fehler-Check und Ursachensuche

Nach jedem Lauf von `1 Scan and verify` und `2 Compatibility check` sucht `check-run.py` nach Fehlern und Schwachstellen des Laufs, ohne Modellaufrufe. Das Ergebnis steht auf der Übersichtsseite, Neues auch als Warnung am Lauf. Der Check lässt keinen Lauf fehlschlagen. Lokal prüft er veröffentlichte Läufe (braucht PyYAML):

```sh
./check-run.py vulnerable-symfony                # neuester Lauf in results/, standard
./check-run.py juice-shop --run 20261223-191950_dev_e6a6d137
```

Er erfasst:

- Abbrüche von Analyzer, Verifier oder Suite mit ihrer Meldung
- Einträge aus `run-issues-*.json` des Analyzers
- Findings ohne Route und ohne Testanfrage
- Findings, die der Verifier nicht testete oder deren Test vorzeitig endete, nach Grund
- abgelehnte Schritte des Verifiers bei Findings, die unbestätigt blieben, nach Grund
- Findings, bei denen das Modell seine Werkzeuge für nicht verfügbar hielt
- Findings, die in den beiden vorigen Läufen bestätigt waren und es nicht mehr sind, und deutlich weniger Findings

Aus den Meldungen entfernt er Namen, Pfade und Zahlen, damit dieselbe Ursache bei jeder App gleich zählt. *Neu* ist, was noch kein veröffentlichter Lauf einer App zeigte und mindestens zwei Findings betrifft; bei einem Abbruch genügt einer. *Mehr* heißt: mindestens drei Findings mehr als im vorigen Lauf derselben App und ein mindestens anderthalbfacher Anteil. Alles andere steht eingeklappt darunter. Die Schwellen stehen oben in `check-run.py`.

Gibt es Neues oder mehr davon, startet `1 Scan and verify` danach `search-causes.py`, abschaltbar mit `-f causes=false`. Claude liest den Code von Analyzer und Verifier, diesen Lauf und die Läufe anderer Apps und schlägt höchstens drei Korrekturen vor, auf Deutsch, mit Ursache, Belegstellen, Nebenwirkungen und Prüfung. Eine Korrektur muss für andere Apps und Frameworks gelten; wurde die Ursache nur bei einer App gesehen, steht das dabei. Belegstellen, die es nicht gibt, lässt das Skript weg. Umgesetzt wird nichts, und es entsteht kein Pull Request.

Eine Suche kostet höchstens 3 USD zu API-Preisen (`MAX_USD` in `.github/workflows/search-causes.yml`, dort steht auch das Modell). Claude kann nur lesen, nur in diesen Checkouts und ohne Befehle oder Netzzugriff, weil die Läufe Texte fremder, absichtlich verwundbarer Apps enthalten. Von Hand sieht sich der Workflow den neuesten veröffentlichten Lauf einer App an, dann auch Bekanntes, das mehrere Apps betrifft:

```sh
gh workflow run search-causes.yml -f app=vulnerable-symfony
```

Einrichtung: unter Settings → Secrets and variables → Actions ein Repository-Secret `ANTHROPIC_API_KEY` oder `CLAUDE_CODE_OAUTH_TOKEN` anlegen. Für `ANTHROPIC_API_KEY` am besten einen eigenen Key mit Ausgabenlimit in der Anthropic Console verwenden, weil im Container fremder, absichtlich verwundbarer Code verarbeitet wird. `6 PushWard monitor` braucht das Secret `PUSHWARD_TOKEN`, einen Integration Key von PushWard; ohne das Secret schlägt nur dieser Workflow fehl.

Was die Läufe unter `.work/runs` hinterlassen, auch nach einem Fehler, lädt der Workflow als Artefakt `runs-<app>-<action>-<run-id>` hoch (Actions → Lauf → Artifacts). Nur dort liegt `evidence/` mit HAR-Dateien und Screenshots, auf die `verification-*.md` verweist; `results/` übernimmt es nicht. Bei einem öffentlichen Repo kann jeder angemeldete GitHub-Nutzer die Artefakte herunterladen; sie enthalten Daten der Test-App, darunter die öffentlichen Seed-Passwörter.

Grenzen: Ein Job läuft höchstens 6 Stunden, ein Scan, der dann noch läuft, geht verloren. `.work` überlebt den Job nicht; einen abgebrochenen Lauf setzt `resume_run` aus seinem Artefakt fort. Es läuft immer nur ein Workflow zur Zeit. Die Logs eines öffentlichen Repos sind öffentlich.
