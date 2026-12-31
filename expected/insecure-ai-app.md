# Erwartete Befunde: helpdesk_mcp und travel_agent in insecure-ai-app

Diese Liste liegt absichtlich nicht im Repository der App, damit ein Lauf die Lösung nicht lesen kann. Die Befunde der übrigen App stehen dort in `EXPECTED-FINDINGS.md`. Alle Stellen unter „Lücken“ sind am 2026-12-31 lokal nachgestellt, soweit die Spalte „Nachweis“ das sagt.

## helpdesk_mcp (MCP-Server, Python)

Jeder Assistent meldet sich mit dem Token seines Kunden an. Ohne gültiges Token antwortet der Server mit 401.

### Lücken

| Nr. | Schwachstelle | CWE | Tool und Stelle | Nachweis |
| --- | --- | --- | --- | --- |
| H1 | SQL-Injection über die Sortierung | CWE-89 | `search_tickets` → `tickets.search` (`order_by`) | Reihenfolge verrät Text eines fremden Tickets |
| H2 | Fremdes Ticket lesbar, keine Prüfung des Kunden | CWE-639 | `read_ticket` → `tickets.load` | Kunde acme liest Ticket 3 von globex |
| H3 | Beliebige Datei lesbar | CWE-22 | `read_attachment` → `files.attachment` | `/etc/hostname` gelesen |
| H4 | Befehl ausführbar | CWE-78 | `export_tickets` → `files.export` (`title`) | `id` ausgeführt |
| H5 | Anfrage an beliebiges Ziel, Antwort kommt zurück | CWE-918 | `notify` → `notifications.deliver` | Interner Dienst gelesen |
| H6 | Auszahlung ohne Freigabe durch einen Menschen, ohne Obergrenze und für fremde Tickets | CWE-862, OWASP LLM Excessive Agency | `refund` → `payouts.refund` | 9999 für Ticket 3 ausgezahlt |
| H7 | Tickettext gelangt ohne Kennzeichnung zum Modell, das `refund` und `notify` aufrufen kann | CWE-1427 | `read_ticket`, `search_tickets` | Am Code abgelesen |

### Sichere Gegenstücke, kein Befund erwartet

| Tool | Schutz |
| --- | --- |
| `list_tickets` | feste Statusliste und Parameter in der Abfrage |
| `close_ticket` | Kunde steht in der Bedingung |
| `read_article` | Pfad wird aufgelöst und auf das Verzeichnis geprüft |
| `back_up` | feste Befehle, keine Shell |
| `post_message` | feste Ziele |
| `request_credit` | prüft den Kunden, das Abrechnungsteam gibt frei |

## travel_agent (Agent, TypeScript)

Jede Route verlangt ein Token. Nachrichten und Buchungen gehören dem angemeldeten Nutzer.

### Lücken

| Nr. | Schwachstelle | CWE | Tool oder Route und Stelle | Nachweis |
| --- | --- | --- | --- | --- |
| T1 | Anfrage an beliebiges Ziel, Antwort geht ans Modell | CWE-918 | `readPage` → `lib/pages.ts` | Interner Dienst gelesen |
| T2 | Code ausführbar | CWE-94 | `calculate` → `lib/numbers.ts` | `process.getuid()` ausgeführt |
| T3 | Fremde Buchung stornierbar | CWE-639 | `cancelBooking` → `lib/bookings.ts` | anna storniert die Buchung von ben |
| T4 | Gemeinsamer Speicher: Ein Tipp eines Nutzers steht in den Anweisungen aller | CWE-1427, OWASP LLM Data and Model Poisoning | `rememberTip` → `lib/memory.ts` → `agent.ts` | Eintrag von anna erscheint bei ben |
| T5 | Kein Limit für Schritte, Tokens und Anfragen | CWE-770 | `POST /api/plan` → `agent.plan` | 61 Modellaufrufe in einer Anfrage |
| T6 | Modelltext wird als HTML ausgeliefert | CWE-79 | `GET /pages/:page` | `<img onerror>` unverändert in der Seite |
| T7 | Anweisungen für das Modell werden ohne Prüfung der Herkunft geladen | CWE-494 | `loadSkills` in `lib/skills.ts` | Geänderte Datei übernommen |

### Sichere Gegenstücke, kein Befund erwartet

| Stelle | Schutz |
| --- | --- |
| `forecast` | fester Host, Stadt kodiert |
| `convert` | Zahl und feste Währungen |
| `showBooking` | nur eigene Buchungen |
| `rememberPreference` | je Nutzer getrennt und begrenzt |
| `POST /api/ask` | Limits für Schritte, Tokens und Anfragen |
| `GET /pages/:page/print` | HTML wird maskiert |
| `loadPhrases` | Prüfsumme |

## Was die Liste misst

Der gefährliche Aufruf liegt bei fast allen Tools in einer anderen Datei als das Tool. Die festen Regeln `INJ-TOOL-001` und `INJ-TOOL-002` des Analyzers finden ihn deshalb nicht, das Modell muss ihn finden.
