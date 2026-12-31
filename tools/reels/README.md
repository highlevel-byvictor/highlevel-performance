# HLP Reel-Engine (organischer Content @highlevel.byvictor)

- `reel.py skript.json --out OUT --keys keys.env` → `<id>_9x16.mp4`, `<id>_1x1.mp4`, `<id>_info.json` (Stock-Nachweise).
- Schlüssel liegen NICHT im Repo: auf Viktors Mac in `~/Movies/HLP-Reels/_system/keys.env` (PIXABAY_KEY, ELEVENLABS_KEY).
- Stimme KonradKlar (mz5P37ARbAUej0kN0R11), Tempo 1,15, Untertitel Poppins Bold mit gelben Schlüsselwörtern, Hook-Box oben, CTA-Karte am Ende, Musikbett + Whoosh aus ElevenLabs-Soundeffekten (einmal erzeugt, dann Cache), -14 LUFS.
- Skripte: `skripte/*.json` (Woche 1 ab 23.11.2026). Quelle = Gewinner-Video aus der Datenbank (Projekt-Doc „claude/hlp-social-playbook.md“).
- Test ohne Stimme: `HLP_FAKE_TTS=1 python3 reel.py ...`
- Videos für Metricool: Branch `tiktok-uploads`, Ordner `hlp/` → `https://raw.githubusercontent.com/highlevel-byvictor/highlevel-performance/tiktok-uploads/hlp/<datei>.mp4`

## Stand 03.12.2026 (Neuausrichtung Websites, die verkaufen)
- Untertitel einzeilig, groß, Schlüsselwörter Blau #1877F2 (statt Gelb). HLP-Logo (assets/hlp_logo_dunkel.png, unverändert) klein im ersten Frame und auf der Abschlusskarte.
- Tempo: `--speed 1.0 --tempo 1.18` (ca. 1,18x).
- Segment mit `"clip": "../clips/<datei>.mp4", "start": <s>` nutzt eine eigene Bildschirmaufnahme statt Pixabay (clips/hlp-website-business-scroll.mp4 = Scroll durch /website-business/).
- Query `id:<pixabay-id>|fallback` pinnt einen geprüften Pixabay-Clip.

## Stand 10.12.2026 (Woche 2, 12.–18.12.)
- Skripte `2026-12-12_*` bis `2026-12-18_*`, je ein Gewinner-Muster aus `claude/hlp-gewinner-datenbank.csv` (Feld `quelle`).
- Metricool `createScheduledPostForReview` geht im aktuellen Plan nicht (kein Team-Management, 403). Fallback: `createScheduledPost` mit `draft: true`, Viktor gibt im Planer frei.

## Stand 17.12.2026 (Woche 3, Sa 19.12. bis Fr 25.12.)
- Mehrere Bilder pro Satz: Segment mit `"shots": [{"query": "id:123", "fx": 0.6, "start": 2}, {"clip": "../clips/x.mp4", "start": 0}]`. `fx` = Bildmitte des Motivs (0 links, 1 rechts), `start` = Einstieg in Sekunden.
- Eigene Beispiel-Websites (fiktiv, im Bild als „Beispiel-Website“ gekennzeichnet) unter `demo/`: `node demo/aufnahme.js SHOTS`, dann `python3 demo/szenen.py SHOTS clips` → `clips/beispiel_*.mp4`. Fotos: Pixabay.
- Aussprache kostenlos prüfen: Sprachspur lokal mit faster-whisper (small) transkribieren.
- Wochentage: Die Pläne Woche 1 und 2 haben die Wochentage um einen Tag verschoben (12.12.2026 ist ein Samstag). Datum gilt.

## Stand 24.12.2026 (Woche 4, Sa 26.12.2026 bis Fr 01.01.2027)
- Neue Beispiel-Seiten: `demo/zimmerei_a.html` (vorher), `demo/zimmerei_b.html` (nachher), `demo/kueche_1..3.html` (drei Button-Varianten). Aufnahme: `node demo/aufnahme2.js SHOTS`, dann `python3 demo/szenen.py SHOTS clips szene1,szene2` (drittes Argument = nur diese Szenen).
- Pixabay liefert beim Download per Python teils 429. Ausweg: Clip vorher mit curl nach `~/.hlp/cache/px_<id>.mp4` laden, Renderer nimmt dann den Cache. Renders nacheinander, nicht parallel.
- Ab 18.12.2026 fest eingeplant (draft false, autoPublish true), nicht mehr als Entwurf.

## Stand 31.12.2026 (Woche 5, Sa 02.01. bis Fr 08.01.2027)
- Neue Beispiel-Seiten: `demo/zimmerei_form_a.html` (altes Kontaktformular), `demo/zimmerei_form_b.html` (drei Fragen + „Projekt anfragen“). Aufnahme: `node demo/aufnahme3.js SHOTS`, dann `python3 demo/szenen.py SHOTS clips zimmerei_form_vorher,zimmerei_form_nachher`.
- `reel.py`: Pixabay-API bei 429 bis zu sechsmal mit Wartezeit neu versuchen. Clips vorher per curl in `~/.hlp/cache/px_<id>.mp4` laden hilft weiter.
- Upload auf `tiktok-uploads` ohne Checkout: blobloser Shallow-Fetch, Commit mit temporärem Index (`git read-tree FETCH_HEAD`, `update-index --cacheinfo`, `commit-tree`).
