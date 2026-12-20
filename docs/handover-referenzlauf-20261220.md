# Handover: Referenzlauf vom 20.12.2026 und Analyse der unentschiedenen Befunde

**Zweck** Dieses Dokument hält den Stand nach dem Referenzlauf gegen Juice Shop fest, damit eine neue Sitzung die Analyse fortsetzen kann. Es nennt, was gemessen wurde, was gemergt ist, welche Ursachen hinter den unentschiedenen Befunden stehen, welche Vorschläge verworfen wurden und was offen ist.

**Kurzfassung** Der Lauf bestätigt 13 Befunde, davon etwa 11 verschiedene Schwachstellen. Der vorige Lauf kam auf 6 Bestätigungen mit 3 verschiedenen Schwachstellen. 42 getestete Befunde bleiben unentschieden. Die Zeit ist dafür nicht mehr die Ursache. Die verbleibenden Ursachen sind klein oder nur mit Risiko zu beheben. Empfohlener nächster Schritt ist ein Lauf gegen ein zweites Ziel.

## Die Läufe

| | Voriger Lauf | Referenzlauf |
|---|---|---|
| Verzeichnis unter `results/juice-shop/standard/` | `20261220-080606_dev_4bd36fec` | `20261220-120639_dev_125e6e13` |
| Workflow-Lauf | 50599754972 | 50622791143 |
| Analyzer (`dev`) | `4bd36fec` | `125e6e13` |
| Verifier (`main`) | `b12c7e34` | `bfa5db36` |
| Zeitlimit der Verifikation | 30 Minuten | 100 Minuten |
| Befunde im Assessment | 126 | 110 |
| Befunde mit Testvarianten | 43 | 41 |
| Für den Verifier testbar | 69 | 59 |
| Getestet | 18 | 55 |
| Bestätigt | 6 | 13 |
| Davon verschiedene Schwachstellen | 3 | etwa 11 |
| Unentschieden | 11 | 42 |
| Wegen Zeitlimit ungetestet | 51 | 1 (T-063) |
| Dubletten (gleiche Datei, Zeile, CWE) | 13 | 2 |
| Kosten der Verifikation | 6,83 USD | 17,52 USD |
| Modellaufrufe der Verifikation | – | 613 von 1667 |

Ein Lauf dazwischen (50611612687) brach nach 18 Minuten ab, weil das Claude-Nutzungslimit erreicht war. Er hat kein Ergebnis. Der Workflow kann einen abgebrochenen Lauf nicht fortsetzen, weil der Runner verworfen wird.

Die Befundnummern werden in jedem Lauf neu vergeben. `T-049` im Referenzlauf ist ein anderer Befund als `T-049` im vorigen Lauf. Vergleiche über Läufe hinweg gehen nur über Datei, Zeile und CWE.

Im Referenzlauf gab es keinen Verifier-Absturz, keine Modellblockierung und kein erreichtes Kosten- oder Aufruflimit. Die Verifikation endete am Zeitlimit mit Exit-Code 3.

## Was seit dem vorigen Lauf gemergt wurde

| Repository | Pull Request | Inhalt | Wirkung im Referenzlauf |
|---|---|---|---|
| `matthiasrohr/appsec-analyzer-test` | #7 | Zeitlimit der Verifikation wählbar (`--verify-minutes`, Workflow-Eingabe `verify_minutes`) | 55 statt 18 Befunde getestet |
| `appsec-foundry/appsec-verifier` | #31 | VER-008: Seitenrouten eines Client-Routers liefern den Request eines Frontend-Befunds | DOM-XSS in der Suche (T-027) über `/#/search?q=…` im Browser bestätigt |
| `appsec-foundry/appsec-analyzer` | #96 | Injection-Befunde aus Survey oder Scanner und aus der Verifikationsphase werden zusammengeführt, wenn Eingabe- und Senkenort übereinstimmen | Dubletten von 13 auf 2 |

Das Offline-Gate des Analyzers (`make check-analyzer`) war in der Cloud-Sitzung nicht grün. Neun Fehler in `tests/test_public_export_cli.py` treten dort auch auf unverändertem `dev` auf. Ob sie lokal auftreten, ist nicht geprüft.

## Bestätigte Befunde im Referenzlauf

| Befund | Klasse | Stelle |
|---|---|---|
| T-007 | SQL-Injection | `routes/search.ts:23` |
| T-006 | SQL-Injection | `routes/login.ts:34` |
| T-062 | Fehlende Besitzprüfung beim Review-Update | `routes/updateProductReviews.ts:18` |
| T-027 | DOM-XSS | `search-result.component.ts:146` |
| T-005 | DOM-XSS über Feedback-Kommentare | Frontend |
| T-047 | Logdateien ohne Anmeldung | `routes/logfileServer.ts:14` |
| T-056 | Jedes Konto listet alle Nutzer | `server.ts:393` |
| T-092 | Jedes Konto listet alle Konten | `routes/authenticatedUsers.ts:12` |
| T-058 | Fehlende Autorisierung auf generierten Routen | `server.ts:538` |
| T-096 | Anwendungskonfiguration offen | `routes/appConfiguration.ts:15` |
| T-097 | Memories-Liste ohne Anmeldung | `routes/memory.ts:24` |
| T-028 | Layout-Pfad bei der Datenlöschung | ohne Zeile |
| T-094 | Layout-Pfad bei der Datenlöschung | `routes/dataErasure.ts:107` |

Zwei Paare beschreiben vermutlich dieselbe Schwachstelle: T-056 mit T-092 und T-028 mit T-094. Sie liegen auf verschiedenen Zeilen und fallen deshalb nicht unter die Dubletten-Regel des Analyzers.

## Wirkung der Testvarianten aus dem Analyzer

| Quelle des Requests | Getestet | Bestätigt |
|---|---|---|
| Variante aus dem Analyzer | 22 | 7 (32 %) |
| Aus dem Assessment-Text | 19 | 5 |
| Vom Verifier abgeleitet | 10 | 1 |
| Keine | 4 | 0 |

Befunde ohne Variante kommen zusammen auf 6 von 33 (18 %). Die Stichprobe ist klein, der Unterschied ist ein Hinweis und kein Beleg.

Von den 15 unentschiedenen Befunden mit Analyzer-Variante scheiterten 13 an Regeln des Verifiers. Der Analyzer-Kontext war dort nicht die Ursache.

Der Anteil der Befunde mit Varianten ist seit der Analyzer-Änderung in PR #95 nicht gestiegen (37 %, dann 34 %, jetzt 37 %). Die Änderung hat das Format des Kontexts repariert. Sie liefert keine zusätzlichen Laufzeit-Fakten. 15 von 110 Befunden haben gar kein Feld `verification_context`.

## Warum 42 Befunde unentschieden blieben

Die Einteilung beruht auf den Begründungstexten in `verification-juice-shop-standard.yaml`. Bei einzelnen Befunden ist sie unscharf.

### Der Verifier lehnt den nötigen Request ab (rund 12 Befunde)

Der Zugriffsbeweis des Verifiers liest mit GET oder ändert einen selbst angelegten Datensatz mit PUT oder PATCH über die Kennung im Pfad. Nennt ein Befund nur einen anderen Schreib-Request, lehnt der Verifier sowohl den Schreib-Plan als auch den Lese-Plan ab. Nach wenigen Ablehnungen bricht er mit „Agent stuck" ab, meist nach unter einer Minute.

| Form | Befunde |
|---|---|
| Löschen per Kennung | T-051 (`DELETE /api/Feedbacks/:id`) |
| Kennung im Body | T-053 (`PATCH /rest/products/reviews`) |
| Anlegen im Namen eines anderen Kontos | T-110, T-111, T-112 |
| Privilegierter Schreibzugriff | T-057, T-060 |
| Schreiben auf bestehende fremde Datensätze | T-003 (Checkout), T-059 (anonymes PUT) |
| Schreib-Request ohne Marker | T-008 |
| Wiederholungsgrenze erreicht | T-107, T-048 |
| Sonstige Ablehnungen | T-100, T-095 (kodierte Pfadtrenner), T-091 (Login-Request) |

### Zugriff beobachtet, aber nicht bestätigt (rund 12 Befunde)

- **Technische Prüfung hat zu Recht gestoppt (5):** Bei T-040, T-041 und T-046 wurde nur `jwt.pub` abgerufen, ein öffentlicher Schlüssel. T-115 enthält nur Branding-Konfiguration. Bei T-059 wurde der behauptete anonyme Zugriff nicht gezeigt.
- **Uneinheitlicher Rest (7):** T-013 ist inhaltlich der bestätigte T-097, aber als IDOR klassifiziert. Bei T-114 zitierte der Agent einen falschen Schritt. Bei T-116 wählte er die falsche Beweisart. T-054, T-043 und T-003 scheitern an den Regeln für den Besitznachweis.

### Im Ziel abgeschaltet (rund 7 Befunde)

Der verwundbare Pfad hängt an einem Challenge-Flag, das in der laufenden App aus ist: T-034, T-081, T-068, T-070, T-050, T-049, T-035. Der Verifier erkennt das jeweils im Quellcode. Das Urteil lautet trotzdem „unentschieden".

### Fähigkeit fehlt (rund 4 Befunde)

WebAuthn-Zeremonie (T-052), präparierter Zip-Upload (T-029), WebSocket (T-088).

### Rest (rund 7 Befunde)

Einzelfälle, zum Beispiel fehlende Testdaten wie eine Bestellhistorie (T-109) oder ein Datenmodell ohne Textfeld für den Marker (T-043).

## Geprüfte und verworfene Vorschläge

| Vorschlag | Ergebnis | Grund |
|---|---|---|
| Zweite Ergänzung zu VER-008: Schreibpfad für gespeicherte XSS im Verifier ableiten | verworfen | Geringer Ertrag, Information gehört in den Analyzer |
| Ergänzung zu REQ-049: Client-Seiten und Server-Routen in die Frontend-Analyse geben | zurückgestellt | Sollte erst nach dem Referenzlauf entschieden werden; die Entscheidung steht noch aus |
| Sackgassen vor dem Test erkennen und als „nicht getestet" melden | zurückgenommen | Der Verifier versucht solche Befunde bei vorhandenem Quellcode absichtlich (`tests/test_own_access.py`, Test `test_an_access_finding_without_a_request_its_proof_can_use_is_not_tested`). Ersparnis etwa eine Minute und 10 Cent pro Befund. Eine Simulation über neun gespeicherte Läufe zeigte, dass die Regel nie einen bestätigten Befund blockiert hätte |
| Modus für Wegwerf-Ziele mit gelockerten Schreibregeln | verworfen | Löst nur 2 bis 4 Befunde und schafft einen Schalter, der auf echten Systemen Daten zerstören kann |
| Vier neue Beweisformen für schreibende Zugriffskontroll-Befunde | verworfen | Zwei davon brauchen neue Annahmen über erlaubte Zugriffe und gefährden die Verlässlichkeit von „bestätigt" |
| Ergänzung zu VER-010: Löschen per Kennung und Kennung im Body | freigegeben, dann fallen gelassen | DELETE ist im Verifier grundsätzlich gesperrt (`appsec_verifier/tools/http.py`, `ALLOWED_METHODS`, sowie Werkzeugschicht und Varianten-Prüfung). Die Form „Kennung im Body" bringt in Juice Shop nichts, weil das Anlegen eines Reviews auf ein bestehendes Produkt schreibt. Ertrag höchstens ein Befund |

Zwei vermutete Verifier-Fehler haben sich nicht bestätigt. Die gescheiterte Urteilsabgabe bei T-041 ist im Code abgefangen (`appsec_verifier/agent/loop.py`). Die Meldung „No such tool available" bei einer Variante von T-003 kommt vom Modell-CLI.

## Offene Punkte

1. **Zweites Ziel messen.** Alle Zahlen stammen aus Juice Shop. Ein Lauf gegen VAmPI zeigt, ob die Sackgassen bei schreibenden Zugriffskontroll-Befunden und die fehlenden Testvarianten allgemein sind. VAmPI ist eine kleine REST-API mit eingebauten Zugriffskontroll-Fehlern und hat in `suite.toml` eine lauffähige App. Ob das Ziel im Workflow fehlerfrei läuft, ist nicht geprüft. Ein Trockenlauf klärt das.
2. **Urteil für abgeschaltete Pfade.** Rund 7 Befunde wären mit „in diesem Build nicht reproduzierbar" zutreffender beschrieben als mit „unentschieden". Ob das eine Änderung an den Anforderungen des Verifiers braucht, ist nicht geprüft.
3. **Zu weit gefasste Analyzer-Befunde.** Beispiele sind „Schlüsseldateien ohne Anmeldung", wo nur ein öffentlicher Schlüssel erreichbar ist, und generische Sammelbefunde wie T-013 „Broken authorization" neben dem konkreten T-097. Hier liegt ein möglicher Hebel im Analyzer.
4. **Verbleibende Dubletten.** Ein Scanner-Befund ohne Eingabe- und Senkenort wird nicht mit dem Verifikationsbefund zusammengeführt (T-035 mit T-063). Befunde zur selben Schwachstelle auf verschiedenen Zeilen bleiben getrennt.
5. **REQ-049-Ergänzung entscheiden.** 16 der 17 Frontend-Befunde des vorigen Laufs hatten keine Variante, weil dem Analyzer Route oder Schreib-Request fehlten.
6. **Zeitlimit.** Für Vergleichsläufe reichen etwa 60 Minuten. Bei 100 Minuten blieb nur ein Befund ungetestet.

## Analyse wiederholen

Alle Zahlen stammen aus den eingecheckten Dateien des Referenzlaufs:

- `appsec-assessment-juice-shop-standard.yaml`: Befunde unter `threats`, je Befund `found_by`, `cwe`, `evidence`, `route_ids`, `mechanism_trace`, `verification_context.variants`.
- `verification-juice-shop-standard.yaml`: ein Eintrag je Befund und Variante unter `results`, mit `finding_ref.id`, `class`, `verdict`, `rationale`, `limits_hit`, `request_sources`, `readiness`, `timing`, `technical_review.issues`.
- `run-verification-juice-shop-standard.json`: Zeitlimit, Kosten, Liste der bestätigten Befunde.
- `console-verification-juice-shop-standard.log`: Verlauf mit Zeiten.

Für die Auswertung je Befund zählt das beste Urteil seiner Varianten. Ein Befund gilt als getestet, wenn mindestens ein Eintrag `timing.started` hat. Die abgebrochenen Fälle haben `limits_hit: stagnation`.

Grenzen der Cloud-Sitzung, in der diese Analyse entstand:

- Workflow-Artefakte waren nicht herunterladbar. Rohdateien wie `agent-log.jsonl` wurden deshalb nicht ausgewertet. Die Einzelschritte der abgebrochenen Tests sind nur über die Begründungstexte bekannt.
- Das Werkzeug `graphify` war im Verifier-Checkout nicht installiert. Der Wissensgraph unter `graphify-out/` wurde nach PR #31 nicht aktualisiert.
- Mit den Änderungen wurde außer dem Referenzlauf kein weiterer Live-Lauf gefahren.
