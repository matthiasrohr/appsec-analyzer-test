# appsec-analyzer-Testsuite

Startet vollständige Assessments mit dem lokalen Checkout von appsec-analyzer (`/home/mrohr/appsec-analyzer`) gegen vordefinierte, absichtlich verwundbare Anwendungen wie OWASP Juice Shop. Jeder vollständige Lauf wird unter `results/` abgelegt und sofort committet.

## Voraussetzungen

- `python3.12` für `run-suite.py` (nur Standardbibliothek)
- der Analyzer-Checkout mit `.venv` (PyYAML, jsonschema, Jinja2); beide Pfade stehen in `suite.toml`
- `claude` CLI mit Login für das Profil `claude`
- Zugriff auf GitHub; der Analyzer klont die Zielrepos selbst
- für den HTML-Report Pandoc, für gerenderte Mermaid-Diagramme Mermaid CLI und Chrome
- für `--container` statt der drei vorigen Punkte Docker und ein Token, siehe [Im Container](#im-container)

## Aufruf

```sh
./run-suite.py --list                            # vordefinierte Ziele anzeigen
./run-suite.py                                   # Default: juice-shop, standard, Analyzer dev
./run-suite.py --analyzer main                   # dasselbe mit dem Analyzer-Branch main
./run-suite.py juice-shop dvwa --depth quick     # Ziele und Tiefe wählen
./run-suite.py '*goat' --depth all               # Muster; all = quick, standard, thorough
./run-suite.py --dry-run '*'                     # nur Preflight, keine Modellaufrufe
./run-suite.py --resume juice-shop --depth thorough
./run-suite.py --container juice-shop             # Analyzer im eigenen Container-Image
```

`--depth` lässt sich wiederholen. Ohne Angabe gelten die Ziele und Tiefen aus `[defaults]` in `suite.toml`, derzeit `juice-shop` mit `standard`. Die Scans laufen nacheinander. Schlägt einer fehl, geht es mit dem nächsten weiter, und das Skript endet mit Exit-Code 1.

## Ziele

Die vordefinierten Ziele stehen in `suite.toml` unter `[targets.*]`: Juice Shop, DVWA, WebGoat, VulnerableApp, NodeGoat, crAPI, VAmPI, DVGA, PyGoat, RailsGoat, GoVWA, OopsSec Store, AspGoat, Damn Vulnerable LLM Agent, OWASP FinBot CTF, Damn Vulnerable MCP Server, TerraGoat, OWASP WrongSecrets und AndroGoat. Die Suite übergibt dem Analyzer nur die Repo-URL. Er klont den neuesten Commit des Default-Branches selbst und prüft dabei auch die Plattform-Einstellungen des Repos, ohne Token nur anhand öffentlicher Daten. Den gescannten Commit liest die Suite danach aus dem Report (`meta.git`).

Budgets in USD stehen unter `[budget]` je Tiefe; ein Ziel kann einzelne Tiefen überschreiben, etwa Juice Shop mit `thorough = 50`. Mit einem Claude-Abo zählt der Analyzer die Nutzung zu API-Preisen. Laut Analyzer-README kostet Juice Shop mit API-Abrechnung etwa USD 8 (quick, 20 min), 15 (standard, 40 min) und 40 (thorough, 1,5 h).

Jeder Aufruf bekommt `--non-interactive`, `--console-log color`, `--slug <ziel>-<tiefe>` und aus `[analyzer] args` `--show-costs`, `--sarif` und `--pentest-tasks`. `FORCE_COLOR=1` sorgt dafür, dass `console.log` die Farben auch dann enthält, wenn die Ausgabe nicht auf ein Terminal geht. Anzeigen mit `less -R`.

## Konsolenausgabe

Der Kopf nennt Analyzer-Branch und -Version, Ziele, Tiefen, Anzahl der Scans und das Gesamtbudget. Jeder Scan bekommt einen eigenen Abschnitt mit nummerierten Schritten; `▸` heißt läuft, `✓` erledigt, `✗` fehlgeschlagen:

```
━━ [1/1] juice-shop · standard ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Target     juice-shop  https://github.com/juice-shop/juice-shop.git
  Budget     USD 20
  Slug       juice-shop-standard

  ▸ 1/4  Assessment     running, working files in .work/runs/dev/juice-shop/standard/…
  … Ausgabe des Analyzers …
  ✓ 1/4  Assessment     exit 0 after 41m 12s
  ✓ 2/4  Check results  complete · 9 deliverables · bbcf26970885 (master)
  ✓ 3/4  Publish        results/juice-shop/ · 12 files *-juice-shop-standard.*
  ✓ 4/4  Commit         4b571fb

  ✓ committed 4b571fb · 118 findings (Critical 4 · High 51 · Medium 63) · USD 18.40 · 41m 12s
```

Am Ende fasst eine Tabelle alle Scans mit Ergebnis, Befunden, Kosten und Dauer zusammen. Farben gibt es nur auf einem Terminal oder mit `FORCE_COLOR`; `NO_COLOR` schaltet sie ab.

## Ablauf je Scan

1. `.work/analyzer/<branch>` ist ein Klon des lokalen Checkouts. Vor jedem Suite-Lauf holt das Skript den Stand des lokalen Branches `dev` (Default) bzw. `main`. Uncommittete Änderungen im Checkout gehen nicht ein, und von GitHub wird nichts nachgeladen; dafür im Checkout selbst `git pull` ausführen. Weil der Klon getrennt ist, kann man im Checkout weiterarbeiten, während die Suite läuft.
2. `assess --repo <url>` schreibt in ein neues Verzeichnis `.work/runs/<branch>/<ziel>/<tiefe>/<zeitstempel>`. Ein neuer Lauf übernimmt so keine Modellantworten aus früheren Läufen. `.work` ist ein eigenes Git-Repo, damit die `.gitignore`-Einträge, die der Analyzer für jedes Output-Verzeichnis anlegt, dort landen und nicht in diesem Repo.
3. Meldet `appsec-analyzer results` das Assessment als vollständig, ersetzt das Skript in `results/<ziel>/` die Dateien dieses Slugs und committet nur sie. Die Commit-Nachricht enthält Befunde, Urteil und Kosten aus der Abschlusszusammenfassung sowie die Commits von Analyzer und Ziel.

Abgebrochene oder pausierte Läufe (Exit-Code 3 bei Provider-Problemen) werden nicht committet. Ihr Arbeitsverzeichnis bleibt in `.work`, und `--resume` setzt im letzten Verzeichnis fort. Der Analyzer klont dabei neu; hat sich der Default-Branch inzwischen geändert, beginnt er von vorn und wiederholt alle Modellschritte.

## Ablage

Je Ziel gibt es ein Verzeichnis; die Tiefen liegen darin nebeneinander, unterschieden durch den Slug `<ziel>-<tiefe>`:

```
results/juice-shop/
  appsec-assessment-juice-shop-standard.md / .yaml / .html   Report und Daten
  appsec-assessment-juice-shop-standard.figure*.svg         Diagramme
  appsec-assessment-juice-shop-standard.sarif.json
  pentest-tasks-juice-shop-standard.yaml
  console-juice-shop-standard.log                           Konsolenausgabe in Farbe
  run-issues-juice-shop-standard.json                       optionale Prüfungen ohne Ergebnis
  run-juice-shop-standard.json                              Analyzer- und Ziel-Commit, Befehl, Zeiten, Zusammenfassung
```

Die Report-Dateien sind die Kopien, die der Analyzer mit `--slug` selbst anlegt; die Verweise auf Diagramme in der Markdown-Datei zeigen auf die Dateien mit Slug. Ob ein Lauf mit `dev` oder `main` entstand, steht in `run-*.json` und im Betreff des Commits. Beide Varianten schreiben in dieselben Dateien, der jeweils letzte Lauf liegt also im Arbeitsverzeichnis, frühere stehen in der Git-Historie. Die übrigen privaten Arbeitsdateien (`.assessment-work` mit Diagnosen und `failed-jobs.json`) bleiben in `.work/` und sind per `.gitignore` ausgeschlossen.

Ein Juice-Shop-Lauf legt etwa 3 bis 4 MB ab. Vergleiche:

```sh
git log --oneline -- 'results/juice-shop/*-juice-shop-standard.*'
git diff HEAD~1 HEAD -- results/juice-shop/appsec-assessment-juice-shop-standard.md
git diff --no-index results/juice-shop/appsec-assessment-juice-shop-quick.md results/juice-shop/appsec-assessment-juice-shop-standard.md
```

## Im Container

`--container` führt den Analyzer in seinem eigenen Image aus, gebaut aus dessen `Dockerfile` (siehe `docs/container.md` im Analyzer). Die Suite baut es vor den Scans aus dem Klon in `.work/analyzer/<branch>` und taggt es als `appsec-analyzer-suite:<commit>`; Docker übernimmt unveränderte Schichten aus dem Cache. Ergebnisse prüfen, ablegen und committen läuft weiter auf dem Host. Der Container sieht nur die Laufverzeichnisse des jeweiligen Scans, unter demselben Pfad, und läuft ohne Capabilities und mit `no-new-privileges`.

Ein `claude login` gilt im Container nicht. Die Suite reicht `ANTHROPIC_API_KEY` oder `CLAUDE_CODE_OAUTH_TOKEN` (aus `claude setup-token`) durch, wenn eine der Variablen gesetzt ist. Den Wert nicht in die Kommandozeile schreiben, sondern etwa mit `read -rs CLAUDE_CODE_OAUTH_TOKEN && export CLAUDE_CODE_OAUTH_TOKEN` setzen.

```sh
./run-suite.py --container juice-shop --depth quick
```

Unterschied zum lokalen Lauf: Das Image enthält weder Mermaid CLI noch Chrome, Mermaid-Blöcke bleiben im HTML-Report deshalb als Code stehen. `run-*.json` nennt unter `analyzer.image` das verwendete Image.

## GitHub Actions

Der Workflow `.github/workflows/scan-suite.yml` startet die Suite auf einem GitHub-Runner mit `--container` und pusht die Ergebnis-Commits auf den Branch, auf dem er lief. Start unter Actions → Scan suite oder mit:

```sh
gh workflow run scan-suite.yml -f targets="juice-shop dvwa" -f depth=quick
gh run watch
```

Eingaben sind `targets` (leer: `[defaults]`), `depth`, `analyzer` (`dev` oder `main`) und `dry_run`. Den Analyzer holt der Workflow von `appsec-foundry/appsec-analyzer` auf GitHub; Commits, die nur im lokalen Checkout liegen, fehlen also.

Einrichtung: unter Settings → Secrets and variables → Actions ein Repository-Secret `ANTHROPIC_API_KEY` oder `CLAUDE_CODE_OAUTH_TOKEN` anlegen. Für `ANTHROPIC_API_KEY` am besten einen eigenen Key mit Ausgabenlimit in der Anthropic Console verwenden, weil im Container fremder, absichtlich verwundbarer Code verarbeitet wird.

Grenzen: Ein Job läuft höchstens 6 Stunden, ein Scan, der dann noch läuft, geht verloren. `.work` überlebt den Job nicht, `--resume` gibt es nur lokal. Es läuft immer nur ein Workflow zur Zeit. Die Logs eines öffentlichen Repos sind öffentlich.
