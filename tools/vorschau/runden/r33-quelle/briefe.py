"""Runde 33 · Holz- & Dachbau Welle 1: Briefe (brief33.html.j2) und Nachfass-Postkarten (postkarte33.html.j2).
Drei Hooks im Test (A/B/C), je Betrieb fest zugeordnet und in tools/akquise/holzdach-welle1.csv mitgeführt.
Aufruf: python3 briefe.py [key ...]   (NOQA=1 überspringt die QA)
Antwortwege: QR zum Entwurf, QR zum Rückruf-Formular, QR zu WhatsApp (Nachricht vorbereitet). Keine kalten Mails."""
import sys, os, hashlib, datetime, json, urllib.parse
from pathlib import Path
from markupsafe import Markup
import segno, jinja2
from playwright.sync_api import sync_playwright
H = Path(__file__).parent; ROOT = Path('/home/claude/highlevel-performance'); TPL = ROOT / 'tools/vorschau'
sys.path.insert(0, str(TPL)); sys.path.insert(0, str(H))
import qa
from sites import SITES
OUT = Path('/home/claude/vorschau-ausgabe'); OUT.mkdir(exist_ok=True); ALT = OUT / 'alt33'
BASE = 'https://www.highlevel-performance.de/vorschau/'
WA = '4915561068899'          # HLP-Nummer nach außen (laut Übergabe). Vor dem Druck prüfen, ob sie WhatsApp hat.
REFERENZ = False              # erst auf True, wenn Herr Meier die Freigabe gegeben hat

HOOK = {
 'A': ('Sie stehen auf dem Dach, das Handy klingelt, Sie gehen nicht ran.', 'Ihre Website sollte in dem Moment für Sie arbeiten.'),
 'B': ('Ihre Projekte sind besser als Ihre Website.', 'Mein kostenloser Entwurf für {kurz} zeigt, was ich meine.'),
 'C': ('Mehr Aufträge oder mehr Leute?', 'Ihre Website sollte beides können. Mein Entwurf für {kurz}.'),
}
# key: (Anschrift, Anrede, was man heute am Handy sieht, Kurzname, Hook)
BRIEF = {
 'niermann': (['Niermann GmbH', 'Herrn Andreas Niermann', 'Sögeler Str. 10', '49757 Werlte'], 'Sehr geehrter Herr Niermann,',
              'nach dem Logo kommt sofort ein Grundriss, der Text daneben ist in eine schmale Spalte gequetscht. Ihre Häuser, Ihre Geschichte seit 1906 und einen Knopf für Anfragen sieht man nicht',
              'die Niermann GmbH', 'A'),
}

def slug(s): return s['slug'] + '-' + hashlib.sha1(s['firma'].encode()).hexdigest()[:4]

def absaetze(s, b):
    an, anrede, problem, kurz, hk = b
    h1, h2 = HOOK[hk]
    a = [f"das linke Handy unten zeigt {s['web']}, so wie ein Bauherr die Seite heute öffnet: {problem}. Das rechte Handy zeigt, was ich daraus gebaut habe. <b>Kostenlos und ohne dass Sie etwas bestellt haben.</b>",
         "Der Unterschied: Ihre wichtigste Leistung steht ganz oben. Ein digitaler Assistent beantwortet rund um die Uhr die ersten Fragen und bereitet Anfragen mit Projekt, Zeitraum und Postleitzahl vor. Bewerber melden sich in 60 Sekunden, ohne Anschreiben.",
         f"<b>Wichtig: Sie bekommen keine zweite Website.</b> Wir bringen Ihre bestehende Seite auf den neuesten Stand. Sie bleibt unter {s['web']} erreichbar, mit Ihren Inhalten und Bildern."]
    ref = ' Für die V. Meier Zimmerei haben wir gerade die komplette Website mit Recruiting-Video umgesetzt.' if REFERENZ else ''
    a.append(f"Ich bin Viktor Fehl aus Bersenbrück.{ref} Gefällt Ihnen der Entwurf? Dann scannen Sie unten rechts und sagen Sie mir, wann wir Sie erreichen. Wenn nicht, löschen wir ihn wieder.")
    return a

def run(keys):
    env = jinja2.Environment(loader=jinja2.FileSystemLoader(str(TPL)))
    briefe, karten, fehler = [], [], {}
    with sync_playwright() as p:
        br = p.chromium.launch()
        for k in keys:
            s = SITES[k]; sl = slug(s); d = ROOT / 'vorschau' / sl
            fe = [] if os.environ.get('NOQA') else qa.check_page(br, d)
            if fe: fehler[k] = fe; print('QA-FEHLER', k, *fe, sep='\n  ')
            sd, sm = OUT / f'{sl}-desk.jpg', OUT / f'{sl}-mob.jpg'
            hide = "document.querySelectorAll('.hlp-note,.bot,.lot,.mcall,.pop,.tbar').forEach(e=>e.style.display='none');document.querySelectorAll('[data-r]').forEach(e=>e.classList.add('in'))"
            pg = br.new_page(viewport={'width': 1280, 'height': 860}, device_scale_factor=1.5); pg.goto((d / 'index.html').as_uri()); pg.wait_for_timeout(1600); pg.evaluate(hide); pg.screenshot(path=str(sd), type='jpeg', quality=85); pg.close()
            pg = br.new_page(viewport={'width': 390, 'height': 800}, device_scale_factor=2, is_mobile=True); pg.goto((d / 'index.html').as_uri()); pg.wait_for_timeout(1600); pg.evaluate(hide); pg.screenshot(path=str(sm), type='jpeg', quality=85); pg.close()
            alt = ALT / f'{k}.jpg'
            if not alt.exists():
                pg = br.new_page(viewport={'width': 390, 'height': 800}, device_scale_factor=2, is_mobile=True); pg.goto('https://' + s['web'], timeout=30000); pg.wait_for_timeout(3000); ALT.mkdir(exist_ok=True); pg.screenshot(path=str(alt), type='jpeg', quality=80); pg.close()
            url = BASE + sl + '/'
            qr, qrf, qrw = OUT / f'{sl}-qr.svg', OUT / f'{sl}-qr-form.svg', OUT / f'{sl}-qr-wa.svg'
            segno.make(url, error='m').save(str(qr), scale=10, border=0, dark='#0A1A3A')
            segno.make(url + '#hlp-anfrage', error='m').save(str(qrf), scale=10, border=0, dark='#0A1A3A')
            wa_txt = f"Hallo Herr Fehl, ich habe Ihren Brief mit dem Website-Entwurf für {s['firma']} bekommen."
            segno.make(f'https://wa.me/{WA}?text=' + urllib.parse.quote(wa_txt), error='m').save(str(qrw), scale=10, border=0, dark='#0E6B3A')
            b = BRIEF[k]; an, anrede, problem, kurz, hk = b
            briefe.append(dict(anschrift=an, anrede=anrede, betreff_1=HOOK[hk][0], betreff_2=HOOK[hk][1].format(kurz=kurz) if hk != 'A' else f'So sieht {kurz} heute auf dem Handy aus und so könnte es aussehen.',
                               web=s['web'], shot_alt=str(alt), absaetze=[Markup(a) for a in absaetze(s, b)], shot_desktop=str(sd), shot_mobile=str(sm), qr=str(qr), qr_form=str(qrf), qr_wa=str(qrw)))
            karten.append(dict(anschrift=an, anrede=anrede, kurz=kurz.replace('die ', '').replace('das ', ''), shot_mobile=str(sm), qr=str(qr), qr_form=str(qrf), qr_wa=str(qrw),
                               text=f"vor zehn Tagen kam mein Brief mit dem Entwurf Ihrer neuen Website. Er ist noch online, kostenlos und unverbindlich. Wenn er Ihnen gefällt, reicht ein Scan unten. Wenn nicht, löschen wir ihn und Sie hören nichts mehr von uns."))
            print('OK', k, url, 'Hook', hk)
        dt = datetime.date.today().strftime('%d.%m.%Y')
        for tpl, data, name, fmt in (('brief33.html.j2', dict(briefe=briefe), 'HLP-Briefe-Holzdach-Welle1.pdf', dict(format='A4')),
                                     ('postkarte33.html.j2', dict(karten=karten), 'HLP-Postkarten-Holzdach-Welle1.pdf', dict(width='148mm', height='105mm'))):
            h = env.get_template(tpl).render(root=str(ROOT), datum=dt, **data); f = OUT / (name[:-4] + '.html'); f.write_text(h)
            pg = br.new_page(); pg.goto(f.as_uri()); pg.wait_for_timeout(1500); pg.pdf(path=str(OUT / name), print_background=True, prefer_css_page_size=True, **fmt); pg.close()
            print('PDF', OUT / name)
        br.close()
    print('FEHLER', json.dumps(fehler, ensure_ascii=False))

if __name__ == '__main__':
    run(sys.argv[1:] or [k for k in SITES if k in BRIEF])
