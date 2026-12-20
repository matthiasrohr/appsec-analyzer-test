# Umsetzungsplan für den AppSec Analyzer

**Zweck** Der Verifier soll vom Analyzer bessere Eingaben bekommen. Er prüft Findings zur Laufzeit und braucht dafür den `verification_context` im YAML: Route, Eingabe, Voraussetzungen und erwartete Beobachtung. Im Referenzlauf fehlt dieser Kontext bei 79 von 144 Findings, darunter beim Leitfall T-030.

**Ziel für das nächste Release** Jedes testbare Finding kommt mit belastbarem Verifikationskontext beim Verifier an. Wo keiner vorliegt, erkennt der Verifier das eindeutig und hält es nicht für „keine Variante“. Leser des Berichts sehen, was die statische Analyse belegt. Die fachliche Bewertung des Findings bleibt unverändert.

## Stand am 20.12.2026

K, B, A und C sind im Analyzer auf dem Branch `feature/verification-context-source` umgesetzt (Worktree `../appsec-analyzer-verification-context`, Ausgangscommit `fee4f0d2`). Die Commits sind `22225c1c` (K, B, A) und `52f9c8f9` (C). Der Branch ist weder gepusht noch nach `dev` gemergt.

Offen ist vor allem der Nachweis für K: Ob das Modell jetzt Kontext liefert, zeigt erst ein neuer Live-Lauf. Die Änderung am Bericht und am Zusammenführen ist offline belegt.

| Messung am Referenzlauf | Mit Varianten | Ohne Variante | Ohne Details |
|---|---:|---:|---:|
| Ausgangstabelle (gespeichertes YAML) | 53 | 12 | 79 |
| Neue Einstufung aus B und C, gleiches YAML | 53 | 14 | 77 |
| Ziel nach K | steigt | | sinkt |

Die zwei Findings, die von „ohne Details“ zu „ohne Variante“ wechseln, tragen neben dem Platzhalter eigene offene Fragen. Die Zählung im Bericht bezieht sich auf die sichtbaren Karten und kann daher von 144 abweichen.

## Einstieg für die nächste Session

Im Repository `appsec-analyzer` arbeiten, auf dem Branch `feature/verification-context-source`. Der Plan liegt im benachbarten Test-Repository.

> Prüfe die Wirkung von Arbeitspaket K aus `../appsec-analyzer-test/docs/umsetzungsplan-analyzer-evidenz-und-verifikationskontext.md`. Werte den nächsten Live-Lauf mit dem Branch offline aus: rohe Modellantworten aus dem CI-Artefakt, dann die Zählung aus dem Abschnitt „Stand“. Vergleiche mit dem Referenzlauf und dokumentiere Ergebnis und offene Punkte.

Der Live-Lauf kostet Modellbudget und braucht deshalb eine eigene Freigabe. Vor dem Merge nach `dev` steht noch `make check-analyzer BASE=fee4f0d2` aus.

## Referenz und Ausgangswerte

[GitHub Actions 50519315844](https://github.com/matthiasrohr/appsec-analyzer-test/actions/runs/50519315844) vom 19.12.2026, Juice Shop, Tiefe `standard`. [Ergebnisverzeichnis im Test-Repository](https://github.com/matthiasrohr/appsec-analyzer-test/tree/5dfcc3a63603284e49e543b8c1713d6d0e3d62d3/results/juice-shop/standard/20261219-185623_dev_fee4f0d2).

Lokale Referenz aus dem Analyzer-Verzeichnis ist `../appsec-analyzer-test/results/juice-shop/standard/20261219-185623_dev_fee4f0d2/appsec-assessment-juice-shop-standard.yaml`. Die Werte wurden im ursprünglichen YAML unter `threats` gezählt. Die annotierte Kopie enthält bereits Ergebnisse des Verifiers.

**Arbeitsdateien des Laufs** Der CI-Lauf hat `.work/runs` als Artefakt `runs-juice-shop-full-test-browser-50519315844` aufbewahrt. Darin liegen unter `assessment/.assessment-work/` die angenommenen Job-Dateien (`jobs/`) und die rohen Modellantworten (`host-events/attempt-*/NNNN-<rolle>.jsonl`). Abruf mit `gh api repos/matthiasrohr/appsec-analyzer-test/actions/runs/<id>/artifacts` und anschließend `.../actions/artifacts/<artifact_id>/zip`. Artefakte verfallen nach einiger Zeit.

**Platzhalter** `note_missing_verification_context()` in `scripts/contexts/multi_repo_analysis.py` ergänzt fehlenden Kontext mit `variants: []` und dem festen Hinweis „The analysis supplied no runtime context; request mapping and runtime-test applicability remain unresolved.“ Formal ist das eine leere Liste, inhaltlich fehlt der Kontext. Die Tabelle trennt beide Fälle.

| Auswahl | Findings | Varianten | Echte leere Liste | Platzhalter | Feld fehlt |
|---|---:|---:|---:|---:|---:|
| Alle | 144 | 53 | 12 | 64 | 15 |
| `cwe == CWE-79` | 15 | 1 | 6 | 8 | 0 |
| `evidence_tier == confirmed-exploitable` | 70 | 37 | 2 | 28 | 3 |

Nach Herkunft: Die 12 echten leeren Listen stammen alle aus STRIDE. Von den 64 Platzhaltern kommen 59 aus STRIDE und 5 aus der Konfigurationsprüfung. Die 15 Findings ohne Feld kommen aus dem Quellcode-Scan (9) und der Konfigurationsprüfung (6). Für 79 von 144 Findings liegt also kein Kontext vor.

Die Teilmengen überschneiden sich. Die Spalten messen vorhandene Daten. Aus ihnen folgt weder die Testbarkeit eines Findings noch die Ursache einer ausgebliebenen Verifikation.

**Leitfall T-030 / F-030** Der [statische Bericht](https://github.com/matthiasrohr/appsec-analyzer-test/blob/5dfcc3a63603284e49e543b8c1713d6d0e3d62d3/results/juice-shop/standard/20261219-185623_dev_fee4f0d2/appsec-assessment-juice-shop-standard.md#f-030) zeigt „Exploitation: confirmed by the evidence“. Der Export nennt `confirmed-exploitable` und einen Platzhalter-Kontext, also keinen Laufzeitkontext. Der [Verifier](https://github.com/matthiasrohr/appsec-analyzer-test/blob/5dfcc3a63603284e49e543b8c1713d6d0e3d62d3/results/juice-shop/standard/20261219-185623_dev_fee4f0d2/verification-juice-shop-standard.md#t-030) konnte die Browserprüfung nicht durchführen. Alle drei Beobachtungen müssen gleichzeitig darstellbar sein. Mit dem Branch zeigt der Bericht für T-030 „confirmed by static analysis“ und zählt das Finding als „ohne Details“.

## K · Fehlenden Kontext an der Quelle schließen

- [x] Ursache offline geklärt, an den rohen Modellantworten aus dem CI-Artefakt. Das Modell hat `verification_context` einfach weggelassen: in 68 von 113 STRIDE-Findings und in 38 von 97 Findings der Testfall-Untersuchung. Meist fehlte das Feld für alle Findings einer Antwort, auch bei Request-Befunden wie IDOR oder XSS (eine Antwort 18 von 18, die XSS-Untersuchung 8 von 8). `stride_salvage()` hat in diesem Lauf nie gegriffen, und beim Zusammenführen ging kein Kontext verloren. Die drei Anleitungen für das Modell widersprachen sich: Ein Satz verlangte bei fehlendem Pfad `variants: []` mit Begründung, der nächste erlaubte das Weglassen.
- [x] Aufrufer zugeordnet. Von den 64 Platzhaltern stammen 34 aus `stride_normalizer()` (Survey), 24 aus `investigation_normalizer()` (Testfall-Untersuchung) und 6 aus Zusammenführungen mehrerer Methoden. `open_review_normalizer()` kam im Lauf nicht vor. Zweimal hat das Modell einen eigenen Text im Stil des Platzhalters geschrieben („No runtime context was supplied …“).
- [x] Scanner-Findings geprüft. Die 6 aus der Konfigurationsprüfung sind keine Request-Befunde, dort ist das fehlende Feld richtig. Von den 9 aus dem Quellcode-Scan kennt nur AUTHZ-301 Methode und Pfad strukturiert (`authz_confirm`, z. B. T-074 `POST /rest/basket/:id/checkout`). Eine Ableitung ohne Modellaufruf wäre dort möglich, beträfe aber nur 2–3 Findings, die ohnehin Ausgangspunkte der Testfall-Untersuchung sind. Nicht umgesetzt.
- [x] Behebung: Die Anleitungen `data/stride-analysis-policy.md`, `data/test-case-investigation-policy.md` und `data/open-review-policy.md` verlangen das Feld jetzt bei jedem Finding, ohne Request-Pfad als `variants: []` mit Begründung. Das Feld bleibt im Schema optional, damit fehlende Angaben keine Korrekturrunden auslösen. Regressionstest `test_every_finding_carries_a_context_or_its_reason` schlägt auf `fee4f0d2` fehl.
- [ ] Erfolg messen. Zusätzliche Modellaufrufe gibt es nicht. Geschätzte Mehrkosten durch zusätzliche Ausgabe-Tokens: etwa USD 0,30–0,60 pro Standard-Lauf auf Juice Shop, abgeleitet aus Token-Zahlen und Kosten der Antworten im Referenzlauf, nicht gemessen. Die Wirkung zeigt erst der nächste Live-Lauf.

## A · Herkunft der Evidenz kenntlich machen

- [x] Synthetischer Fall nach dem Muster von T-030 in `tests/test_compose_threat_model.py`; er schlug auf dem Ausgangscommit fehl.
- [x] Karte und Übersicht leiten den Status aus derselben Entscheidung `_exploitation()` ab. Dabei kam ein Fehler heraus: Bei einem widersprochenen Finding meldete die Karte „not confirmed“, die Übersicht „Exploitation confirmed“. `_reliability_card()` geprüft und unverändert gelassen; „confirmed by a model review“ beschreibt die Prüfung im Code zutreffend.
- [x] Karte: „Exploitation: confirmed by static analysis“, Übersicht: „Exploitation confirmed by static analysis“. Widerspruch, unsichere Praxis und offene Prüfung bleiben unterscheidbar.
- [x] Die Erklärung zur Findings-Übersicht sagt einmal, dass die Analyse keine Laufzeittests ausführt.
- [x] Severity, Reliability, CVSS, Priorität, Gesamturteil und YAML bleiben unverändert.
- [x] Golden-Dateien: Das E2E-Golden ändert sich nur um das eigene Delta. Das Juice-Shop-Golden enthält keine Übersicht und bleibt unverändert.

## B · Verifikationskontext einheitlich auswerten

- [x] Schema und Validierung geprüft. Ein strukturell ungültiger Kontext scheitert weiter an den bestehenden Eintrittspunkten; der Bericht liest nur das bereits validierte Modell.
- [x] Gemeinsame Konstanten in `scripts/shared/assessment_sources.py`: `MISSING_CONTEXT_NOTE` und `SALVAGED_CONTEXT_NOTE` (Hinweis aus `stride_salvage()`). Das Datenformat bleibt gleich, ältere Assessments mit denselben Texten werden erkannt.
- [x] Rein lesende Auswertung `runtime_details()` und `open_questions()` in derselben Datei. Ein fehlender Kontext und ein reiner Platzhalter gelten als „ohne Details“, ein Kontext mit eigenen offenen Fragen und ohne Variante als „ohne Variante“.
- [x] `combined_verification_context()` korrigiert. Der Platzhalter stand neben echten Varianten, im Referenzlauf bei 9 Findings, darunter T-001. Jetzt verdrängt ein reiner Platzhalter nichts mehr und bleibt nur stehen, wenn kein Teil echten Kontext hat. Die Begrenzung auf zwölf Varianten bleibt.
- [x] Der erste verlustbehaftete Schritt ist das Weglassen durch das Modell (siehe K), nicht ein Schritt auf dem Weg zum Export.

## C · Übersicht ins Findings-Register aufnehmen

Anforderung am 20.12.2026 abgestimmt. REQ-049 in `requirements.md` endet jetzt mit „and the findings register shows for how many findings these details were recorded.“ Der Abnahmevertrag hat einen zusätzlichen Absatz, das Proposal liegt unter `specs/changes/runtime-test-details-overview/proposal.md`.

- [x] Die Übersicht zählt die bereits erzeugten `cards`, jede Karte einmal.
- [x] Zeile in der Übersicht, etwa „Runtime-test details: 144 findings · 53 with variants · 14 without a variant · 77 without details“, mit dem Hinweis, dass die Zahlen keine Testergebnisse sind. Ein leeres Register zeigt keine Zeile.
- [x] Detailkarte: „Runtime-test details: 2 request variants recorded · open questions: …“ bzw. „no request variant recorded“. Offene Fragen erscheinen als Text, ohne Platzhalter; Markdown und HTML aus Modelltext werden nicht wirksam.
- [x] Markdown und HTML geprüft, PDF entsteht aus dem HTML. YAML, SARIF und Pentest-Tasks bleiben unverändert. `export` verwendet weiter gespeichertes Markdown, ältere Berichte zeigen die Zahlen erst nach neuem Rendern.

## Prüfungen

Ausgeführt im Worktree, alle grün: `tests/test_verification_context.py`, `test_compose_threat_model.py`, `test_merge_threats.py`, `test_case_analysis.py`, `test_multi_repo_analysis.py`, `test_multi_repo_builder.py`, `test_e2e_pipeline.py`, `test_threat_fixture.py`, `test_public_export_cli.py`, `test_export_html.py`, `test_pentest_tasks.py`, `test_prompt_token_bounds.py`, `test_active_stride_policy.py` und `test_finding_state.py`. Dazu `make check-specs BASE=fee4f0d2` sowie Ruff-Lint und -Format.

Nicht ausgeführt: `make check-analyzer BASE=fee4f0d2`, die Controller-Fixture-Tests und jeder Live-Lauf. `scripts/run_tests.py --list` verweigerte die Auswahl, weil das Gruppen-Inventar überprüft werden muss. Die Tests wurden deshalb nach Modulnamen ausgewählt.

## Abnahme und Offline-Prüfung

| Fall | Nachweis für die Abnahme | Stand |
|---|---|---|
| Statisch bestätigt, Platzhalter-Kontext (wie T-030) | Karte und Übersicht nennen den statischen Ursprung und weiter „confirmed“. Keine Aussage über eine erfolgte Ausführung. Gezählt als „ohne Details“. | erfüllt |
| Feld fehlt, Platzhalter, echte leere Liste, mehrere Varianten | Vier synthetische Findings ergeben 1 mit Varianten / 1 ohne Variante / 2 ohne Details. Echte offene Fragen bleiben sichtbar, der Platzhalter nicht. | erfüllt |
| Platzhalter mit echtem Kontext zusammengeführt | Varianten und echte offene Fragen bleiben erhalten; das Ergebnis zählt nicht als „ohne Details“. | erfüllt |
| Widerlegt, ausgeblendet oder zusammengeführt | Summe der Kategorien entspricht der Zahl der sichtbaren Karten. | erfüllt durch Konstruktion: gezählt werden die Karten der Übersicht |
| Falscher Typ, fehlendes Pflichtfeld, doppelte Varianten-ID | Schema und bestehende Eindeutigkeitsprüfung an ihren Eintrittspunkten. | unverändert, bestehende Tests |
| Modelltext mit Markdown oder HTML | Der Bericht gibt ihn als Text wieder. | erfüllt, auch im HTML |
| Dasselbe Modell zweimal neu gerendert | Identische Zähler, keine Änderung der Eingabedatei. | erfüllt |
| Historisches Assessment erneut exportiert | Vorhandenes Markdown bleibt erhalten. | unverändert |

## Getrennte Folgearbeiten

- **Wirkung von K messen.** Nächster Live-Lauf mit dem Branch, dann Zählung und rohe Antworten wie oben auswerten. Falls das Modell das Feld weiter weglässt, als Nächstes prüfen, ob ein Pflichtfeld im Schema hilft; das kann Korrekturrunden und damit Kosten auslösen und braucht eine Abstimmung.
- **Scanner-Kontext für AUTHZ-301.** Methode und Pfad liegen im Scanner vor. Eine Ableitung ohne Modellaufruf wäre möglich, lohnt sich aber erst, wenn Findings dieser Regel auch nach K ohne Kontext bleiben.
- **Vom Modell nachgeahmter Platzhalter.** Texte wie „No runtime context was supplied …“ werden nicht als Platzhalter erkannt. Mit der neuen Anleitung sollten sie verschwinden; im nächsten Lauf prüfen.
- **Verifier-Seite (anderes Repository).** Prüfen, ob der Verifier den Platzhalter als „kein Kontext“ behandelt oder als leere Variantenliste. Dazu gehört auch, ob er bei fehlendem Kontext eine eigene Herleitung versucht und das im Ergebnis kenntlich macht. Änderungen dort gehören nicht in diesen Plan.
- **Aussage und Beleg abgleichen.** T-158 beschreibt im Titel eine fehlende Eigentümerprüfung. Der Verifier belegt einen anderen Mechanismus. Für jede behauptete Auswirkung separat ausweisen, welche Beobachtung sie stützt und welche Frage offenbleibt.
- **Dubletten untersuchen.** T-005 und T-035 haben dieselbe CWE, denselben Titel und dieselbe Fundstelle. Vor einer Zusammenführung Varianten und Belegquellen vergleichen. T-119 und T-158 zeigen, warum dieselbe Codezeile allein kein ausreichendes Kriterium ist.
- **Spätere Auswertung.** Die Qualität der Übergabe getrennt von Verifier-Laufzeit, Testabdeckung und Bestätigungsquote messen. Aus einer höheren Zahl dokumentierter Varianten allein folgt keine bessere Erkennungsleistung.
