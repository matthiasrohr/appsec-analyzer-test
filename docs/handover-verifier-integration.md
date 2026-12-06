# Übergabe: Verifier in die Suite einbinden

Stand 2026-12-06, nach der zweiten Session. Ziel: Ein Aufruf wie `make juice-shop-full-test` startet die Ziel-App in Docker, lässt Analyzer und appsec-verifier nacheinander dagegen laufen und committet Assessment und Verifikation. Diese Datei fasst Entscheidungen und Arbeitsstand zusammen. Nach Abschluss löschen; was bleibt, steht schon im README-Abschnitt „Verifikation gegen die laufende App“.

## Entscheidungen

- **Make ist nur der Einstieg.** Die Logik steckt in `run-suite.py` (Optionen `--verify`, `--verify-only`, `--verifier BRANCH`), das `Makefile` ruft es auf: `%-assess`, `%-verify`, `%-full-test`, `%-check`, `list`, Variablen `DEPTH`, `ANALYZER`, `VERIFIER`. `%-assess` startet keine App; den Abschnitt „HTTPS Check of the Deployment“ gibt es deshalb nur mit `%-full-test` (bewusst so, er ändert keinen Befund).
- **Die App kommt aus einem gepinnten Image, nicht aus dem gescannten Commit.** Die Suite vergleicht das Label `org.opencontainers.image.revision` des App-Images mit `meta.git` des Assessments und zeigt bei Abweichung eine Notiz. Juice Shop v20.5.0 trägt das Label (ab1f993, gescannt war bbcf2697, ein Commit davor, nur ein Screenshot geändert). Aus dem Quellcode bauen erst, wo das Image hinterherhinkt (PyGoat: das Image auf Docker Hub ist laut README noch v2).
- **Keine veröffentlichten Ports.** `apps/<ziel>/compose.yaml` darf keine `ports`, kein `network_mode: host` und kein `privileged` haben; `App.check()` verweigert sonst den Start. Der Verifier-Container läuft mit `--network container:<app>` im Netzwerk-Namespace der App und erreicht sie über `127.0.0.1:<port>`. So ist die absichtlich verwundbare App von keinem anderen Host erreichbar, und die App erreicht den Callback-Listener des Verifiers (nur Loopback) für SSRF-Beweise.
- **Eine App für beide Läufe.** Die Hauptschleife legt je Ziel und Tiefe ein `App`-Objekt an und gibt es Analyzer und Verifier. Wer es zuerst braucht, startet die App (`App.start` tut nichts, wenn sie schon läuft); entfernt wird sie im `finally` nach beiden Läufen, auch nach Fehler, Ctrl-C oder gescheitertem Assessment. Marker und Setup kommen erst vor der Verifikation.
- **Der Analyzer prüft die App über `--base-url`.** Bei `--container --verify` tritt der Analyzer-Container dem Compose-Netzwerk der App bei und bekommt `--base-url http://<service>:<port> --expected-exposure internal`. Über 127.0.0.1 geht das nicht, weil der Analyzer Loopback-Adressen ablehnt; private Adressen sind erlaubt. `--check-https` übergibt die Suite nicht: Der Nutzer entfernt die Option im Analyzer, dort prüft künftig jede `--base-url`. Das Ergebnis beschreibt den Testcontainer (nur HTTP, also immer „unverschlüsselt“), kein Modell sieht es, es ändert keinen Befund. `run-*.json` nennt unter `app` Compose-Datei und Image.
- **Bereitschaft und Setup über `apps/probe.py`**, ausgeführt mit dem Python des Verifier-Images im Namespace der App (kein zusätzliches Image). Schritte: `wait URL SEKUNDEN`, `setup BASE_URL STEPS_JSON` (GET/POST, Formular, CSRF-Feld aus verstecktem Input, erwarteter Text, Cookies über alle Schritte).
- **Den Scope schreibt die Suite je Lauf selbst** nach `.work/verify/.../scope.yaml` (JSON, Modus 0600): `base_url`, Zeitfenster 12 h, `environment: local`, optional `marker_file` mit Zufallstoken, das per `docker cp` in den App-Container kommt. Kein `expected_build`: Der Verifier liest es nicht (VER-003 ist laut seiner Spezifikation nicht implementiert), und gegen ein Image, das nicht aus dem gescannten Commit gebaut ist, würde der Vergleich ohnehin anschlagen.
- **Passwörter** stehen in `suite.toml` (öffentliche Seed-Daten der Ziele, gelten nur für den Wegwerf-Container) und gehen nur als Umgebungsvariablen `SUITE_ACCOUNT_<n>_PASSWORD` / `SUITE_ADMIN_PASSWORD` in den Container, nie in Kommandozeile, `run-verification-*.json` oder Commit-Message. Quellen der Werte: Juice Shop `data/static/users.yml` (die Domain hängt Juice Shop an), DVWA `dvwa/includes/DBMS/MySQL.php` und `config/config.inc.php.dist`, VAmPI `models/user_model.py` (`init_db_users`) und `api_views/main.py` (`populate_db`).
- **Jeder Verifier-Lauf braucht den Token, auch `-check`.** Der Preflight prüft zuerst das Modellprofil und kontaktiert App und Logins erst danach. Bei einem JSON-Login, den das Assessment nennt (Juice Shop: `POST /rest/user/login`), fragt er das Modell einmal nach den Feldnamen. Ohne Token bricht die Suite deshalb sofort mit Exit 2 ab.
- **Das Verifier-Image baut die Suite aus dem committeten Stand des Branches** im lokalen Checkout (`.work/verifier/<branch>`, Tag `appsec-verifier-suite:<commit>`), wie beim Analyzer. Uncommittete Änderungen im Verifier-Checkout gehen nicht ein.
- **Zwei Commits:** erst das Assessment wie bisher, dann die Verifikation. Veröffentlicht werden `verification-<slug>.md/.yaml`, `console-verification-<slug>.log`, `run-verification-<slug>.json` und die annotierten Kopien `appsec-assessment-<slug>.annotated.md/.yaml`. `evidence/`, `agent-log.jsonl` und `failed-findings.json` bleiben in `.work`. Ein neues Assessment löscht beim Veröffentlichen auch die alte Verifikation desselben Slugs (Glob `*-<slug>.*`), weil sie nicht mehr dazu passt.
- **Exit-Codes des Verifiers:** 0 alle getestet, 3 Limit erreicht (Report wird trotzdem veröffentlicht, mit Notiz), 2 nicht gestartet, 130 Ctrl-C. Der Hinweis zum Fortsetzen eines abgebrochenen Assessments enthält `--verify --verifier …`, damit der fortgesetzte Lauf dieselbe `--base-url` bekommt und danach verifiziert.

## Arbeitsstand (nicht committet)

- Aus der ersten Session: `run-suite.py` (Klassen `App`, `Verifier`, Funktionen `docker`, `checkout_source`, `account_options`, `write_scope`, `verifier_summary`, `publish_verification`, `prepare_clone` statt `prepare_analyzer`, `main()` für Analyzer und/oder Verifier), `apps/probe.py`, `apps/{juice-shop,dvwa,vampi}/compose.yaml`, `Makefile`.
- Aus der zweiten Session: `[verifier]` und `[targets.<ziel>.app]` für juice-shop, dvwa und vampi in `suite.toml`; README-Abschnitt „Verifikation gegen die laufende App“ mit Make-Zielen, Ablauf, Regeln für `apps/`, Ablage und Grenzen. In `run-suite.py`: `expected_build` entfernt; `verifier_summary` setzt umbrochene Zeilen wieder zusammen (der Verifier umbricht im Container bei 80 Spalten, sodass `$4.11 of $30.00` auf zwei Zeilen landen kann); Token-Pflicht auch für `-check`; `--base-url` mit Compose-Netzwerk; eine App für beide Läufe; Ausgabe „tests no finding“ statt „no model calls“.
- Aus der Session davor: sechs neue Ziele in `suite.toml` und README (oopssec-store, aspgoat, finbot, dvmcp, wrongsecrets, androgoat) und die DVLA-URL `ReversecLabs/damn-vulnerable-llm-agent`. Dry-Run aller sieben grün. Getrennt von der Verifier-Arbeit committen; `suite.toml` und README enthalten inzwischen beides, also mit `git add -p`.
- `list-results.py` ist während der zweiten Session unversioniert aufgetaucht und gehört nicht zu dieser Arbeit.

## Geprüft (mit Docker, ohne Token)

- `./run-suite.py --list` zeigt ✓ bei juice-shop, dvwa und vampi.
- `make juice-shop-check` bis zur Modellprüfung: Verifier-Image (main e3566dc) gebaut, Quellcode bbcf2697 geholt, App gestartet und bereit, Marker gesetzt, Scope geschrieben. `docker port` leer, danach kein Container `appsec-suite-*` übrig, Versionsnotiz erscheint. Preflight: 18 von 54 dynamischen Befunden testbar, darunter kein SSRF-Befund; 8 bräuchten `--allow-intrusive`, 4 XSS-Befunde den Proof-Browser.
- `appsec-analyzer check-https --base-url http://app:3000 --expected-exposure internal` aus dem Analyzer-Image (dev 096f2295) im Compose-Netzwerk: Exit 0, Juice Shop antwortet mit HTTP 200; `nosniff` und `X-Frame-Options SAMEORIGIN` gesetzt, CORS `*`, Referrer-Policy und CSP fehlen. `assess --help` kennt `--base-url` und `--expected-exposure`.
- Eine App für beide Läufe: App gestartet wie vor dem Assessment, dann Verifier-Dry-Run auf derselben Instanz („running since the assessment“), Marker und Scope dort, danach aufgeräumt.
- `verifier_summary` mit umbrochener Run-Zeile und `write_scope` (Modus 0600, kein `expected_build`) per Skript.
- dvwa und vampi (dritte Session, per Skript über `App` mit dem Verifier-Image e3566dc): `check()` ohne Einwand, App bereit, Setup erfolgreich (`Database has been created.` bzw. `Database populated.`), DVWA-Marker gesetzt, `docker port` leer, danach kein Container übrig. Keines der beiden Images trägt ein Revision-Label, die Versionsnotiz entfällt dort also.
- Mit Token aus `~/.config/appsec-suite/oauth-token` (dritte Session): `make juice-shop-check` grün, das Modell nennt die Login-Felder (email/password), alle drei Logins ok, 18 von 54 Befunden testbar, danach kein Container übrig. `./run-suite.py --container --dry-run --depth quick juice-shop dvwa vampi` mit Analyzer dev 743fa223 grün (Repo-Zugriff, Login-Konfiguration; keine Modellaufrufe). `check-https --base-url http://app:3000/… --expected-exposure internal` aus Image 743fa223 im Compose-Netz: Exit 0; `assess --help` kennt `--check-https` nicht mehr. Ein `make juice-shop-verify` wurde nach etwa einer Minute aus Budgetgründen abgebrochen, ohne Commit.
- Alle Seed-Logins aus `suite.toml` direkt gegen die Container: Juice Shop jim, bender, admin (`POST /rest/user/login`, JSON `email`); DVWA gordonb, pablo, admin (Formular mit `user_token`, Weiterleitung auf `index.php`); VAmPI name1, name2, admin (`POST /users/v1/login`, JSON `username`). Neun von neun ok.

Nicht geprüft, weil das Budget fehlte: ein echtes `verify`, ein `assess` mit `--base-url` von Anfang bis Ende, Analyzer und Verifier gegen dvwa und vampi.

## Nächste Schritte, jeweils mit Prüfung

1. Token einmal ablegen: `claude setup-token` (läuft über die Subscription), dann wie im README-Abschnitt „Im Container“ nach `~/.config/appsec-suite/oauth-token` (Modus 0600). Die Suite liest die Datei, wenn keine Variable gesetzt ist, also auch aus Claude Codes Shell; ein `!`-Export ist nicht mehr nötig.
2. `make juice-shop-check` → Preflight grün: Ziel erreichbar, beide Logins und Admin ok.
3. `make juice-shop-verify` gegen das committete Assessment `results/juice-shop/appsec-assessment-juice-shop-standard.yaml` (Commit 103c222) → `verification-juice-shop-standard.md` in `results/juice-shop/`, Commit, Exit 0.
4. Analyzer-Änderung (`--check-https` entfällt, `--base-url` prüft) auf `dev` committen, dann `make juice-shop-full-test DEPTH=quick` → Report mit Abschnitt „HTTPS Check of the Deployment“ für `http://app:3000`, zwei Commits.
5. dvwa und vampi: `make dvwa-full-test DEPTH=quick` und `make vampi-full-test DEPTH=quick` (für beide gibt es noch kein Assessment, also kein `-check` vorher).
6. GitHub-Workflow `.github/workflows/scan-suite.yml` um eine Eingabe `verify` erweitern.

Entschieden: `[verifier] intrusive = true` in `suite.toml`, die Suite gibt `verify` dann `--allow-intrusive` (bei Juice Shop 8 Befunde mehr testbar); eine App schaltet es mit `intrusive = false` ab. `appsec-verifier preflight` kennt die Option nicht, `-check` führt diese Befunde deshalb weiter unter „Not testable“.

## Ungeprüft, darauf achten

- SSRF im geteilten Namespace: Laut Verifier-Code (`_auto_callback` in `appsec_verifier/cli.py`) startet der Listener bei einem Loopback-Ziel von selbst, sobald ein SSRF-Befund ausgewählt ist. Das aktuelle Juice-Shop-Assessment hat keinen testbaren SSRF-Befund, ein Lauf hat es also noch nicht gezeigt.
- VAmPI meldet sich per JSON an `/users/v1/login` an. Der Verifier nimmt den Login-Endpunkt aus dem Assessment und fragt das Modell nach den Feldnamen (`appsec_verifier/auth/accounts.py`). Nennt das VAmPI-Assessment den Endpunkt nicht, `login = "/users/v1/login"` in `[targets.vampi.app]` setzen; die Suite übergibt das als `--login-url`.
- DVWA: Ob der Verifier den CSRF-Token `user_token` im Login-Formular mitschickt (laut `appsec_verifier/auth/html_login.py` ja, versteckte Felder werden übernommen).
- DVWA: Der HTTPS-Check des Analyzers sieht die App vor dem Setup, bekommt also eine Weiterleitung statt der Login-Seite. Die Header setzt Apache bzw. PHP, sie sind trotzdem aussagekräftig.

## Umgebung

- In der Claude-Code-Sandbox sind der Docker-Socket und Git-Zugriffe auf github.com gesperrt (der Proxy lässt die API durch, Git nicht). Docker-, Clone- und Suite-Läufe außerhalb der Sandbox ausführen.
- Docker läuft als Systemdienst, nicht rootless; `container_user()` liefert also `<uid>:0`.
- `claude login` gilt im Container nicht; die Suite reicht nur `CLAUDE_CODE_OAUTH_TOKEN` oder `ANTHROPIC_API_KEY` durch, ohne beide den Token aus `~/.config/appsec-suite/oauth-token` (`load_token_file`, Tests in `tests/test_run_suite.py`). Die Login-Datei in den Container zu mounten ist bewusst verworfen: Refresh-Token im Container, und eine Erneuerung dort kann den Login auf dem Host ungültig machen.
- Im Verifier-Image fehlt der Proof-Browser (Chrome braucht einen eigenen Netzwerk-Namespace, den ein Container mit Standardrechten nicht anlegen kann). XSS-Befunde lassen sich in diesem Modus nicht bestätigen.
- Verifier-Ausgabe, die die Suite liest: die Zeilen `Verdicts` und `Run` im Abschlussblock von `console.log` (Format `  Key        : Wert`, lange Werte umbrochen unter die Wertspalte); annotierte Kopien heißen `<assessment-name>.annotated.yaml/.md`.

## Gepinnte Images (Index-Digests, 2026-12-06)

- `bkimminich/juice-shop:v20.5.0@sha256:c9fee339f833aafdcd7da115c9b99409f2766de5e2882f0267838efafbfedd09`
- `ghcr.io/digininja/dvwa:latest@sha256:61167ec23fbf861f7d96a7beb4be3612d043d48dbc6b239d4f90d7e8cdff8115`
- `docker.io/library/mariadb:10@sha256:aed943ea1f5904cc600bc1459fb25fe09b1a4cf76b6c1ef9a65af57a8b9f1738`
- `erev0s/vampi:latest@sha256:0a5a224b6e14ae7da6a6ea265178ff71286ff903aec74adee98f660bb0e4ca12`

## Später

- Gegenproben gegen Fehlbestätigungen des Verifiers: VAmPI mit `vulnerable=0`, DVWA auf `impossible`.
- Weitere Apps nach Aufwand: Seed-Konten vorhanden bei nodegoat, govwa, aspgoat (nur ein Konto); Registrierung nötig bei webgoat; aufwendig sind crapi, finbot (OpenAI-Key, Login per Magic Link) und dvla (OpenAI-Key); nicht anwendbar sind terragoat, androgoat und vermutlich dvmcp.
