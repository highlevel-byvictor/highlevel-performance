# Runde 33 · Branchen-Vorlage Holz- & Dachbau (Welle 1)

Nische: Zimmereien, Holzbau, Dachdecker im Umkreis von ca. 80 km um Bersenbrück und Werlte.
Strategie: Dokument „HLP Webseiten-Bau: Marketing-Strategie nach Baulig“ (Claude Docs) und `claude/hlp-strategie-baulig.md` im Projekt.

## Fließband je Betrieb (Ziel: unter 30 Minuten pro Entwurf)

1. **Material holen:** `python3 -I crawl.py <url> <key>` → `/home/claude/r33raw/<key>/` (Bilder ≥ 500 px, Logos, Texte je Unterseite, Farben, Videos).
2. **Bilder sichten:** Kontaktbogen bauen (siehe `sheet`-Code in der Sitzung vom 29.11.) und Hero-, Leistungs-, Referenz- und Karrierebilder wählen. Menschen nach vorn, wenn vorhanden.
3. **Seite anlegen:** Block `niermann` in `sites_a.py` kopieren, Key, Texte (nur von der Originalseite), Farben (`farben.json`), Telefon, Adresse, Öffnungszeiten, Leistungen, Bot-Antworten tauschen.
   Hero: `hero_comp`, solange die Bilder unter 1.600 px breit sind (sonst meldet die QA „verpixelt“). Ab 1.600 px auch `hero_slides`.
4. **Bauen:** `python3 build.py <key>`
5. **Brief + Postkarte:** Eintrag in `BRIEF` in `briefe.py` (Anschrift, Anrede, was man heute am Handy sieht, Kurzname, Hook laut `tools/akquise/holzdach-welle1.csv`), dann `python3 briefe.py <keys…>`.
   Ausgabe: `/home/claude/vorschau-ausgabe/HLP-Briefe-Holzdach-Welle1.pdf` und `HLP-Postkarten-Holzdach-Welle1.pdf`.
6. **Deploy** wie immer (main + gh-pages), erst wenn die Welle gedruckt wird.

## Was in jedem Entwurf steckt

Hero mit Top-Leistung und Anfrage-Knopf · Leistungskarten · Projekt-Check-Band (öffnet den KI-Assistenten) · Ablauf in 4 Schritten · Referenzen · Über uns · Karriere mit Bewerbung in 60 Sekunden · Kontakt mit vorausgefülltem Formular · Inhaber-Formular (#hlp-anfrage, Pabbly/SMS/Brevo wie bisher).

KI-Assistent (`botholz.js`, in `kit.js` eingebaut): stellt sich als KI vor, fragt Projekt, Start, PLZ, Budget, füllt das Formular vor, leitet Sturmschäden ans Telefon und Bewerber zur Kurzbewerbung. Kundenversion mit echtem Sprachmodell: `tools/ki-assistent/`.

## Welle 1

Liste: `tools/akquise/holzdach-welle1.csv` (50 Betriebe, Befund, Materiallage, Hook A/B/C, Tracking-Spalten).
Bei „Keine Website online“ und „Material kaum“ fehlen eigene Bilder: Fotos aus dem Google-Profil oder Social Media des Betriebs nutzen, Pixabay nur als Ergänzung und nie als „unser Team“ beschriften.
Briefe ohne kalte Mails. Nachfassen nach 10 Tagen per Postkarte. Antwortwege: QR Entwurf, QR Rückruf-Formular, QR WhatsApp.
