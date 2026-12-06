# appsec-analyzer-Testsuite

Startet vollständige Assessments mit dem lokalen Checkout von [appsec-analyzer](/home/mrohr/appsec-analyzer) gegen feste Commits von OWASP Juice Shop und DVWA. Jeder vollständige Lauf wird unter `results/` abgelegt und sofort committet.

## Voraussetzungen

- `python3.12` für `run-suite.py` (nur Standardbibliothek)
- der Analyzer-Checkout mit `.venv` (PyYAML, jsonschema, Jinja2); beide Pfade stehen in `suite.toml`
- `claude` CLI mit Login für das Profil `claude`
- Zugriff auf GitHub beim ersten Klonen der Zielrepos
- für den HTML-Report Pandoc, für gerenderte Mermaid-Diagramme Mermaid CLI und Chrome

## Aufruf

```sh
./run-suite.py --list                          # Scans anzeigen
./run-suite.py --dry-run                       # Klone vorbereiten und Preflight, keine Modellaufrufe
./run-suite.py                                 # alle Scans mit dem Analyzer-Branch dev
./run-suite.py --analyzer main                 # dasselbe mit main
./run-suite.py 'juice-shop-*' dvwa-standard    # Auswahl über IDs oder Muster
./run-suite.py --resume juice-shop-thorough    # unterbrochenen Lauf fortsetzen
```

Standard ist der Branch `dev`. Die Scans laufen nacheinander. Schlägt einer fehl, geht es mit dem nächsten weiter, und das Skript endet mit Exit-Code 1.

## Scans

Die Matrix steht in `suite.toml`: Juice Shop und DVWA, jeweils `quick`, `standard` und `thorough`. Ein Scan ohne `depth` läuft mit `standard`. Jeder Scan hat ein eigenes Budget in USD; mit einem Claude-Abo zählt der Analyzer die Nutzung zu API-Preisen.

Jeder Aufruf bekommt `--non-interactive`, `--console-log color` und `--show-costs`, dazu `--sarif` und `--pentest-tasks` aus `[analyzer] args`. `FORCE_COLOR=1` sorgt dafür, dass `console.log` die Farben auch dann enthält, wenn die Ausgabe nicht auf ein Terminal geht. Anzeigen mit `less -R`.

Laut Analyzer-README kostet Juice Shop mit API-Abrechnung etwa USD 8 (quick, 20 min), 15 (standard, 40 min) und 40 (thorough, 1,5 h). Die ganze Suite dauert also mehrere Stunden.

## Ablauf je Scan

1. `.work/analyzer/<branch>` ist ein Klon des lokalen Checkouts. Vor jedem Suite-Lauf holt das Skript den Stand des lokalen Branches `dev` bzw. `main`. Uncommittete Änderungen im Checkout gehen nicht ein, und von GitHub wird nichts nachgeladen; dafür im Checkout selbst `git pull` ausführen. Weil der Klon getrennt ist, kann man im Checkout weiterarbeiten, während die Suite läuft.
2. `.work/sources/<ziel>` wird auf den Commit aus `suite.toml` gesetzt und mit `git clean` bereinigt.
3. `assess` schreibt in ein neues Verzeichnis `.work/runs/<branch>/<scan>/<zeitstempel>`. Ein neuer Lauf übernimmt so keine Modellantworten aus früheren Läufen.
4. Meldet `appsec-analyzer results` das Assessment als vollständig, ersetzt das Skript `results/<branch>/<scan>/` und committet nur dieses Verzeichnis. Die Commit-Nachricht enthält Befunde, Urteil und Kosten aus der Abschlusszusammenfassung sowie die Commits von Analyzer und Ziel.

Abgebrochene oder pausierte Läufe (Exit-Code 3 bei Provider-Problemen) werden nicht committet. Ihr Arbeitsverzeichnis bleibt in `.work`, und `--resume` setzt im letzten Verzeichnis des Scans fort.

## Ablage

```
results/<branch>/<scan>/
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
git log --oneline -- results/dev/juice-shop-standard
git diff HEAD~1 HEAD -- results/dev/juice-shop-standard/appsec-assessment.md
git diff --no-index results/main/dvwa-quick/appsec-assessment.md results/dev/dvwa-quick/appsec-assessment.md
```
