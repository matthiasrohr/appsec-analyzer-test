# appsec-analyzer-Testsuite

Startet vollständige Assessments mit dem lokalen Checkout von appsec-analyzer (`/home/mrohr/appsec-analyzer`) gegen vordefinierte, absichtlich verwundbare Anwendungen wie OWASP Juice Shop. Jeder vollständige Lauf wird unter `results/` abgelegt und sofort committet.

## Voraussetzungen

- `python3.12` für `run-suite.py` (nur Standardbibliothek)
- der Analyzer-Checkout mit `.venv` (PyYAML, jsonschema, Jinja2); beide Pfade stehen in `suite.toml`
- `claude` CLI mit Login für das Profil `claude`
- Zugriff auf GitHub zum Holen der Zielrepos
- für den HTML-Report Pandoc, für gerenderte Mermaid-Diagramme Mermaid CLI und Chrome

## Aufruf

```sh
./run-suite.py --list                            # vordefinierte Ziele anzeigen
./run-suite.py                                   # Default: juice-shop, standard, Analyzer dev
./run-suite.py --analyzer main                   # dasselbe mit dem Analyzer-Branch main
./run-suite.py juice-shop dvwa --depth quick     # Ziele und Tiefe wählen
./run-suite.py '*goat' --depth all               # Muster; all = quick, standard, thorough
./run-suite.py --dry-run '*'                     # holen und Preflight, keine Modellaufrufe
./run-suite.py --resume juice-shop --depth thorough
```

`--depth` lässt sich wiederholen. Ohne Angabe gelten die Ziele und Tiefen aus `[defaults]` in `suite.toml`, derzeit `juice-shop` mit `standard`. Die Scans laufen nacheinander. Schlägt einer fehl, geht es mit dem nächsten weiter, und das Skript endet mit Exit-Code 1.

## Ziele

Die vordefinierten Ziele stehen in `suite.toml` unter `[targets.*]`: Juice Shop, DVWA, WebGoat, VulnerableApp, NodeGoat, crAPI, VAmPI, DVGA, PyGoat, RailsGoat, GoVWA, Damn Vulnerable LLM Agent und TerraGoat. Gescannt wird jeweils der neueste Commit des Default-Branches, oder der eines Branches, der mit `branch = "..."` gesetzt ist. Alle Tiefen eines Ziels nutzen innerhalb eines Suite-Laufs denselben Commit.

Budgets in USD stehen unter `[budget]` je Tiefe; ein Ziel kann einzelne Tiefen überschreiben, etwa Juice Shop mit `thorough = 50`. Mit einem Claude-Abo zählt der Analyzer die Nutzung zu API-Preisen. Laut Analyzer-README kostet Juice Shop mit API-Abrechnung etwa USD 8 (quick, 20 min), 15 (standard, 40 min) und 40 (thorough, 1,5 h).

Jeder Aufruf bekommt `--non-interactive`, `--console-log color` und aus `[analyzer] args` `--show-costs`, `--sarif` und `--pentest-tasks`. `FORCE_COLOR=1` sorgt dafür, dass `console.log` die Farben auch dann enthält, wenn die Ausgabe nicht auf ein Terminal geht. Anzeigen mit `less -R`.

## Ablauf je Scan

1. `.work/analyzer/<branch>` ist ein Klon des lokalen Checkouts. Vor jedem Suite-Lauf holt das Skript den Stand des lokalen Branches `dev` (Default) bzw. `main`. Uncommittete Änderungen im Checkout gehen nicht ein, und von GitHub wird nichts nachgeladen; dafür im Checkout selbst `git pull` ausführen. Weil der Klon getrennt ist, kann man im Checkout weiterarbeiten, während die Suite läuft.
2. `.work/sources/<ziel>` wird auf den neuesten Commit gesetzt und mit `git clean` bereinigt.
3. `assess` schreibt in ein neues Verzeichnis `.work/runs/<branch>/<ziel>/<tiefe>/<zeitstempel>`. Ein neuer Lauf übernimmt so keine Modellantworten aus früheren Läufen.
4. Meldet `appsec-analyzer results` das Assessment als vollständig, ersetzt das Skript `results/<branch>/<ziel>/<tiefe>/` und committet nur dieses Verzeichnis. Die Commit-Nachricht enthält Befunde, Urteil und Kosten aus der Abschlusszusammenfassung sowie die Commits von Analyzer und Ziel.

Abgebrochene oder pausierte Läufe (Exit-Code 3 bei Provider-Problemen) werden nicht committet. Ihr Arbeitsverzeichnis bleibt in `.work`. `--resume` setzt im letzten Verzeichnis fort und holt das Ziel dabei nicht neu, damit der Lauf auf demselben Commit bleibt.

## Ablage

```
results/<branch>/<ziel>/<tiefe>/
  appsec-assessment.md / .yaml / .html      Report und Daten
  appsec-assessment.figure*.svg            Diagramme
  appsec-assessment.sarif.json, pentest-tasks.yaml
  console.log                              Konsolenausgabe in Farbe
  .run-issues.json                         optionale Prüfungen ohne Ergebnis
  run.json                                 Analyzer- und Ziel-Commit, Befehl, Zeiten, Zusammenfassung
```

Was genau im Verzeichnis landet, bestimmt die Liste der Deliverables aus `appsec-analyzer results`. Die übrigen privaten Arbeitsdateien (`.assessment-work` mit Diagnosen und `failed-jobs.json`) bleiben in `.work/` und sind per `.gitignore` ausgeschlossen.

Ein Juice-Shop-Lauf legt etwa 3 bis 4 MB ab. Vergleiche:

```sh
git log --oneline -- results/dev/juice-shop/standard
git diff HEAD~1 HEAD -- results/dev/juice-shop/standard/appsec-assessment.md
git diff --no-index results/main/juice-shop/standard/appsec-assessment.md results/dev/juice-shop/standard/appsec-assessment.md
```
