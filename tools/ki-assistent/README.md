# HLP KI-Assistent (Baustein im „HLP-Anfrage-System“)

Stand 29.11.2026. Zwei Stufen:

1. **Entwurf (läuft schon):** Projekt-Check in 4 Fragen (Projekt, Start, PLZ, Budget), Tour, feste Antworten aus den Firmendaten, füllt das Kontaktformular vor, sagt am Anfang, dass er eine KI ist. Code: `tools/vorschau/runden/r33-quelle/botholz.js` (in `kit.js` eingebaut). Kostet nichts.
2. **Kundenversion (nach Auftrag):** Freie Fragen beantwortet ein Sprachmodell nur mit den Firmendaten des Kunden. Vollständige Anfragen gehen per Pabbly als SMS an den Inhaber und als Zeile in die Pipeline. Code: `worker.js` + `firmen/<id>.json`. Im Widget wird nur `S['bot']['api']` und `S['bot']['kunde']` gesetzt.

## Regeln (fest im System-Prompt)

- Sagt, dass er eine KI ist (Pflicht seit 2. August 2026, KI-Verordnung Art. 50).
- Antwortet nur aus den Firmendaten. Nichts erfinden, keine verbindlichen Preise oder Termine.
- Sturmschaden: sofort Telefonnummer.
- Bewerber: Kurzbewerbung (#karriere).
- Datenschutz: Auftragsverarbeitungsvertrag mit dem KI-Anbieter und Hinweis in der Datenschutzerklärung des Kunden. Vor dem Livegang einmal prüfen lassen.

## E-Mail-Assistent (Paket Wachstum)

Eingehende Anfragen-Mails werden per Pabbly an dasselbe Modell gegeben, das einen Antwortentwurf in der Sprache des Betriebs schreibt. **Start mit Freigabe-Klick durch den Inhaber**, kein automatischer Versand. Erst wenn das ein paar Wochen sauber läuft, einzelne Standardantworten (Eingangsbestätigung, Öffnungszeiten) automatisch.

## Einrichten (einmalig, ca. 30 Minuten, Viktor loggt sich selbst ein)

1. Cloudflare-Konto (Free-Tarif), Worker `hlp-ki` anlegen, `worker.js` einfügen.
2. KV-Namespace `FIRMEN` anlegen und an den Worker binden. Je Kunde ein Eintrag: Schlüssel = `id`, Wert = Inhalt von `firmen/<id>.json`.
3. Secrets setzen: `ANTHROPIC_API_KEY` (eigener API-Schlüssel, kostet nach Verbrauch) und `PABBLY_HOOK` (neuer Pabbly-Workflow „HLP KI-Anfragen“: SMS an `inhaber_handy`, Zeile in Kunden-Sheet, Mail an Kunden).
4. In der Kundenseite: `S['bot']['api'] = 'https://hlp-ki.<konto>.workers.dev'`, `S['bot']['kunde'] = '<id>'`.

## Kosten pro Kunde und Monat (Annahmen, vor dem ersten Verkauf mit echten Zahlen prüfen)

| Posten | Annahme | Kosten |
|---|---|---|
| KI-Chat | 300 Gespräche, je ca. 50.000 Eingabe- und 2.000 Ausgabe-Token, Modell Claude Haiku 5.5 ($0,10 / $0,50 pro Mio. Token) | ca. 1,80 $ |
| E-Mail-Entwürfe | 100 Mails, je ca. 5.000 / 600 Token | ca. 0,10 $ |
| SMS an Inhaber | 20 Anfragen, ca. 30 SMS inkl. Erinnerung, Twilio DE ca. 0,112 $ pro SMS | ca. 3,40 $ |
| Pabbly | Anteil am eigenen Tarif (ca. 150 Tasks pro Kunde) | ca. 1 bis 2 € |
| Cloudflare Worker | Free-Tarif | 0 € |
| Domain und Postfach | Anteil All-Inkl-Paket | ca. 1,50 € |
| **Summe** | | **ca. 8 bis 10 € pro Kunde und Monat** |

Gegenüber „Start ab 149 €/Monat“ bleibt der Baustein klar profitabel. Kostenwarnung: API-Schlüssel und SMS laufen nach Verbrauch über Viktors Konten. Ein Ausgabelimit beim KI-Anbieter setzen (z. B. 20 $/Monat zum Start).

Quellen Preise: Anthropic Preisliste (platform.claude.com/docs/en/about-claude/pricing), Twilio SMS-Preise Deutschland (twilio.com/de-de/sms/pricing/de), Pabbly Connect Preisseite.
