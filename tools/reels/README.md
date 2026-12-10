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
