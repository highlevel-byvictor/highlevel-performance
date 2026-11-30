"""Akquise-Agent 30.11.2026 (Montag, Fahrschulen): 5 Fahrschulen in NRW/Niedersachsen mit Instagram-Link und veralteter Website.
Texte, Leistungen, Bilder und Videos stammen von den Originalseiten. Keine erfundenen Preise oder Stimmen.
Google-Sterne werden nicht gezeigt (nicht geprüft). Keine Kundenstimmen (keine eigenen Stimmen-Seiten gefunden)."""
from common import *
SITES = {}

def stimmen(id, ey, h2, items, src, cls=''):
    c = ''.join(f'<figure class="vz" data-r><blockquote>„{t}“</blockquote><figcaption><b>{n}</b>{x}</figcaption></figure>' for t, n, x in items)
    return f'<section class="sec vzs {cls}" id="{id}"><div class="w"><div data-r>{head(ey, h2)}</div><div class="vz-g">{c}</div><p class="note">{src}</p></div></section>'

def mini_team(id, ey, h2, lead, people, cls=''):
    p = ''.join(f'<figure class="mt" data-r><img src="img/{i}" alt="{E(n)}" loading="lazy" style="object-position:{pos}"><figcaption><b>{n}</b><span>{r}</span></figcaption></figure>' for i, n, r, pos in people)
    return f'<section class="sec mts {cls}" id="{id}"><div class="w"><div data-r>{head(ey, h2, lead)}</div><div class="mt-g">{p}</div></div></section>'

def standorte(id, ey, h2, lead, items, cls=''):
    r = ''.join(f'<article class="so" data-r><h3>{a}</h3><p>{b}</p><span>{c}</span><a href="{MAPL(m)}" target="_blank" rel="noopener">Route planen ↗</a></article>' for a, b, c, m in items)
    return f'<section class="sec sos {cls}" id="{id}"><div class="w"><div data-r>{head(ey, h2, lead)}</div><div class="so-g">{r}</div></div></section>'

BASE = '''
section.sec.gl{position:relative;z-index:auto;padding:clamp(80px,10vw,140px) 0;border-radius:0;background:none;backdrop-filter:none;box-shadow:none;font-size:inherit;line-height:inherit;color:inherit}section.sec.gl .grid figure{border-radius:4px}#bestanden .grid{grid-template-columns:repeat(5,1fr);grid-auto-rows:auto}#bestanden .grid figure{aspect-ratio:1}@media(max-width:700px){#bestanden .grid{grid-template-columns:1fr 1fr}}
.btn{border-radius:999px!important}.sec{scroll-margin-top:80px}@media(max-width:900px){.hx .g2{display:none}}
.vz-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px;margin-top:36px}
.vz{margin:0;background:var(--s);border-left:5px solid var(--p);padding:26px 26px 22px;box-shadow:0 14px 34px rgba(0,0,0,.06)}
.vz blockquote{margin:0;font-size:17px;line-height:1.6}.vz figcaption{margin-top:16px;font-size:14px;color:var(--mute)}.vz figcaption b{display:block;color:var(--ink);font-size:16px}
.vzs .note{margin-top:18px;font-size:13px;color:var(--mute)}
.mt-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:26px 20px;margin-top:36px}
.mt{margin:0;text-align:center}.mt img{width:150px;height:150px;border-radius:50%;object-fit:cover;display:block;margin:0 auto 14px;border:4px solid #fff;box-shadow:0 0 0 2px var(--p)}
.mt b{display:block;font:700 17px var(--fh)}.mt span{display:block;font-size:14px;color:var(--mute);margin-top:4px;line-height:1.4}
.so-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px;margin-top:34px}
.so{background:var(--s);padding:24px 24px 22px;border-top:5px solid var(--p)}.so h3{font:800 24px var(--fh);margin:0 0 8px}.so p{margin:0;color:var(--mute)}
.so span{display:block;margin-top:12px;font-weight:700;font-size:15px}.so a{display:inline-block;margin-top:12px;color:var(--p);font-weight:700;text-decoration:none}
'''

# ───────────── 1 · Fahrschule Senne, Barsinghausen ─────────────
def b_senne(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-flotte.jpg', pos='50% 60%', quick=['auto', 'moto', 'roller', 'anh'],
        ey='Fahrschule Senne · Barsinghausen · seit über 80 Jahren',
        h1='Entspannt <em>zum Führerschein.</em>',
        sub='Auto und Motorrad lernen in Barsinghausen: jeden Abend Theorie, jede Woche praktische Prüfung und ein Fahrsimulator für deine ersten Runden. Seit 1991 in Familienführung Behrens-Spendel.',
        g1=('Seit 1991', 'in Familienführung'), g2=('Simulator', 'Vogel „Fahren Lernen Max“')))
        + marquee(['B · BF17', 'BE', 'A · A2 · A1 · AM', 'Fahrsimulator', 'Jeden Abend Theorie', 'Jede Woche Prüfung', 'Führerschein-Auffrischung'], 'hm')
        + '<section class="sec"><div class="w">' + numbers([('5', 'Fahrlehrer'), ('6', 'Autos'), ('9', 'Motorräder'), ('1', 'Fahrsimulator')]) + '</div></section>'
        + klassen('klassen', 'Führerscheine', 'Auto oder Motorrad? <em>Beides geht.</em>', 'Tipp auf eine Klasse, dann prüft Selma mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Schalter oder Automatik in neuen Modellen von VW und Audi. Mit Begleitung schon ab 17.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Mit unserem eigenen Fahrschul-Anhänger.', 'ab 18', 'anh'),
            ('A · A2 · A1', 'Motorrad', 'BMW F 750 GS, Kawasaki Z 650, Yamaha MT-07 und KTM 125. Maschinen für alle Körpergrößen.', 'ab 16', 'moto'),
            ('AM', 'Roller', 'Mit Aprilia- und Piaggio-Roller.', 'ab 15', 'roller')], 'dk')
        + promo('simulator', 'p-sim.jpg', 'Neu gedacht', 'Erst im Simulator, <em>dann auf die Straße.</em>',
                'Gefahrlos für andere, in ruhiger Atmosphäre: Im Simulator mit Original-Teilen im Cockpit übst du Sitzposition, Schalten, Schleifpunkt und Anfahren, bevor es in den Verkehr geht.',
                ['Sieben Einheiten à 45 Minuten mit steigendem Schwierigkeitsgrad', 'Vom Anfahren bis zum Linksabbiegen mit Gegenverkehr', 'Ohne Kraftstoff und ohne Stress für die Nerven'], 'Simulator ausprobieren')
        + flotte('fahrzeuge', 'Unsere Fahrzeuge', 'Moderne Bikes, <em>moderne Autos.</em>', 'Für jede Klasse und jede Körpergröße das passende Fahrzeug.', [
            ('f-bmw.jpg', 'BMW F 750 GS', 'Klasse A', '50% 60%'), ('f-z650.jpg', 'Kawasaki Z 650', 'Klasse A / A2', '50% 60%'),
            ('f-mt07.jpg', 'Yamaha MT-07', 'Klasse A', '50% 50%'), ('f-ktm.jpg', 'KTM 125', 'Klasse A1', '50% 60%'),
            ('f-roller.jpg', 'Aprilia Roller', 'Klasse AM', '50% 60%'), ('f-anh.jpg', 'Fahrschul-Anhänger', 'Klasse BE', '50% 60%')])
        + mini_team('team', 'Unser Team', 'Wir bringen dich <em>ans Ziel.</em>', 'Inhaberin Irene Behrens-Spendel leitet die Fahrschule Senne seit 1991, gemeinsam mit einem Team aus geduldigen Fahrlehrern.', [
            ('t1.jpg', 'Irene Behrens-Spendel', 'Inhaberin · Anmeldung, Beratung, Büro', '50% 25%'),
            ('t2.jpg', 'Magdalena Illhardt', 'Fahrlehrerin A, B, BE · deutsch, polnisch, englisch', '50% 25%'),
            ('t3.jpg', 'Frank', 'Fahrlehrer B, BE, M und A', '50% 25%'), ('t4.jpg', 'Kevin', 'Fahrlehrer B, BE', '50% 25%')], 'alt')
        + gallery('bestanden', 'Geschafft!', 'Frisch <em>bestanden.</em>', [
            ('g1.jpg', '', '50% 40%'), ('g2.jpg', '', '50% 40%'), ('g3.jpg', '', '50% 40%'), ('g4.jpg', '', '50% 40%'), ('g5.jpg', '', '50% 40%')])
        + svc('mehr', 'Auch das gibt es', 'Wieder sicher <em>am Steuer.</em>', 'Lange nicht gefahren? Kein Problem.', [
            ('Führerschein-Auffrischung', 'Unsere einfühlsamen Fahrlehrer begleiten dich, bis du wieder angstfrei fährst.'),
            ('Theorie Mo – Do', '18:30 – 20:00 Uhr im großen Schulungsraum.'),
            ('Anmeldung &amp; Beratung', 'Montag bis Donnerstag 13:30 – 18:30 Uhr.'),
            ('Unterlagen', 'Ausweis, Lichtbild, Sehtest, Erste Hilfe. Den Antrag erstellen wir direkt bei der Anmeldung.')])
        + contact(s) + footer(s))

S = SITES['senne'] = site(
    slug='fahrschule-senne-barsinghausen', firma='Fahrschule Senne', web='fahrschule-senne.de', fonts='r14loh', du=True,
    title='Fahrschule Senne – Barsinghausen', desc='Fahrschule Senne in Barsinghausen: Auto- und Motorradführerschein, Fahrsimulator, jeden Abend Theorie. Seit 1991 in Familienführung.',
    tel='05105 5840255', tel_i='+4951055840255', mail='info@fahrschule-senne.de', adresse='Rehrbrinkstraße 8a, 30890 Barsinghausen', google=None,
    logo_txt='<i>S</i><span>Fahrschule Senne<small>Mobile Welt · Barsinghausen</small></span>',
    cta='Jetzt anmelden', nav=[('Klassen', 'klassen'), ('Simulator', 'simulator'), ('Fahrzeuge', 'fahrzeuge'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '13:30 – 18:30 Beratung'), ('Mo – Do', '18:30 – 20:00 Theorie'), ('Mobil', '0171 5041044')],
    form_lbl='Führerschein', form_opts=['Auto · B', 'Begleitetes Fahren · BF17', 'Anhänger · BE', 'Motorrad · A / A2 / A1', 'Roller · AM', 'Auffrischung'],
    form_h3='Jetzt anmelden', form_p='Schick uns deine Daten. Wir melden uns und besprechen deinen Start.', form_btn='Anmeldung abschicken',
    kt_ey='Kontakt', kt_h2='Rehrbrinkstraße 8a, <em>Barsinghausen.</em>', kt_p='Ruf an oder komm montags bis donnerstags ab 13:30 Uhr vorbei. Wir freuen uns auf dich.',
    vars='--bg:#f4f8f9;--ink:#10232e;--mute:#4f6470;--p:#0a6aa1;--p-ink:#fff;--a:#11a3b5;--a-ink:#fff;--dk:#0b2f45;--s:#fff;--s2:#e3eef2;--fh:"Exo 2",system-ui,sans-serif;--fb:"Source Sans 3",system-ui,sans-serif;--r:2px;--r2:4px;--br:2px;--mq-bg:#0b2f45;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.96);--hd-ink:#10232e;--logo-h:44px;--ft-bg:#0b2f45;--hx-r:4px;--hx-ar:4/3',
    css=BASE + '''
.lt-logo{display:inline-flex;align-items:center;gap:10px;font:800 17px/1.05 var(--fh)}.lt-logo i{background:linear-gradient(135deg,#0a6aa1,#11a3b5);color:#fff;font-style:italic;padding:8px 11px;border-radius:4px 14px 4px 4px}.lt-logo small{display:block;font:600 11px var(--fb);letter-spacing:.12em;text-transform:uppercase;color:#11a3b5}.ft .lt-logo{color:#fff}
.hx{background:linear-gradient(160deg,#e3eef2,#f4f8f9 60%)}.hx h1{font-weight:800}.hx h1 em{display:block;font-style:italic;color:#0a6aa1}.h2 em{font-style:italic;color:var(--p)}.dk .h2 em{color:#6fd6e6}
.hx .pic{border-bottom:6px solid #11a3b5}.kl .k b{color:#6fd6e6}.sv .row div{border-top:4px solid #11a3b5}''')
S['bot'] = BOT('Selma', 'deine Senne-Lotsin', 'der Fahrschule Senne', S, ['B', 'BF17', 'BE', 'A', 'A2', 'A1', 'AM'],
    {'schnell': 'Jeden Abend Theorie und jede Woche praktische Prüfung.', 'ruhe': 'Im Fahrsimulator übst du die ersten Schritte ganz ohne Stress.', 'flex': 'Schalter oder Automatik, Auto oder Motorrad: du hast die Wahl.', 'angst': 'Unsere Fahrlehrer sind geduldig. Die Durchfallquote ist sehr niedrig.'},
    qa=[('simulator', 'Unser Simulator hat Original-Teile im Cockpit. Sieben Einheiten à 45 Minuten, vom Anfahren bis zum Linksabbiegen.'), ('polnisch|englisch', 'Magdalena Illhardt bildet auch auf Polnisch und Englisch aus.'), ('auffrisch|lange nicht', 'Für Führerscheininhaber bieten wir Auffrischungsstunden an.')],
    tour=[('#klassen', 'Alle Klassen.'), ('#simulator', 'Unser Fahrsimulator.'), ('#team', 'Das Team.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'senne/img/'
S['img'] = {'h-flotte.jpg': (B + '002.jpg', 0), 'p-sim.jpg': (B + '004.jpg', 0),
    'f-bmw.jpg': (B + '006.jpg', 1100), 'f-z650.jpg': (B + '008.jpg', 1100), 'f-mt07.jpg': (B + '012.jpg', 1000), 'f-ktm.jpg': (B + '010.jpg', 1000), 'f-roller.jpg': (B + '005.jpg', 1100), 'f-anh.jpg': (B + '014.jpg', 1100),
    't1.jpg': (B + '032.jpg', 0), 't2.jpg': (B + '030.jpg', 0), 't3.jpg': (B + '029.jpg', 0), 't4.jpg': (B + '031.jpg', 0),
    'g1.jpg': (B + '037.jpg', 0), 'g2.jpg': (B + '046.jpg', 0), 'g3.jpg': (B + '039.jpg', 0), 'g4.jpg': (B + '048.jpg', 0), 'g5.jpg': (B + '042.jpg', 0)}
S['body'] = b_senne
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschulesenne/')]

# ───────────── 2 · Fahrschule Klinkert, Celle ─────────────
def b_klinkert(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-troc.jpg', pos='50% 60%', quick=['auto', 'anh'],
        ey='Fahrschule Klinkert · Celle · Familienbetrieb seit über 60 Jahren',
        h1='We are <em>family.</em>',
        sub='Seit über 60 Jahren ein Familienbetrieb, heute in der dritten Generation. Werde Teil dieser Familie und hol dir mit uns deine mobile Freiheit: Klasse B, Automatik B197 und Begleitetes Fahren mit 17.',
        g1=('3. Generation', 'Julia &amp; André Klinkert'), g2=('Mo &amp; Do', 'Theorie 18:30 – 20:00')))
        + marquee(['Klasse B', 'B197 Automatik', 'BF17', 'Erste-Hilfe-Ausbildung', 'Theorie Mo &amp; Do', 'Brabandtstraße 2a'], 'hm')
        + klassen('klassen', 'Unsere Ausbildung', 'Dein Weg <em>zur Klasse B.</em>', 'Tipp auf eine Klasse, dann prüft Klara mit dir in 30 Sekunden, ob sie passt.', [
            ('B', 'Schaltwagen', 'Im VW T-Roc mit Schaltgetriebe.', 'ab 17', 'auto'),
            ('B197', 'Automatik', 'Im VW T-Cross mit Automatik. Prüfung auf Automatik, später trotzdem Schaltwagen fahren.', 'ab 17', 'auto'),
            ('BF17', 'Begleitet ab 17', 'Mit Begleitung schon vor dem 18. Geburtstag fahren.', 'ab 17', 'auto')], 'dk')
        + story('familie', 'Familienbetrieb', 'Drei Generationen <em>Fahrschule Klinkert.</em>', [
            'Gegründet von Ingrid und Klaus Klinkert, von 1995 bis 2022 geführt von Thomas Klinkert. Seit 2022 sind Julia und André Klinkert die Inhaber.',
            'Seit Oktober 2022 lernst du in unseren neuen Räumen in der Brabandtstraße 2a: hell, mit moderner Moderationstechnik und viel Platz.'],
            'u-raum.jpg', cap='Unser Unterrichtsraum in der Brabandtstraße', tl=[('60+', 'Jahre Familienbetrieb'), ('2022', 'neue Räume in Celle'), ('14 × 90 Min.', 'Theorie für Klasse B')], rev=True)
        + flotte('fahrzeuge', 'Die Fahrzeuge', 'Automatik <em>oder Schaltung.</em>', 'Unser Fuhrpark ist stets auf dem aktuellen Stand der Technik.', [
            ('f-troc.jpg', 'VW T-Roc', 'Schaltgetriebe · Klasse B', '50% 60%'), ('f-tcross.jpg', 'VW T-Cross', 'Automatik · B197', '50% 50%'), ('f-flotte.jpg', 'Unsere Flotte', 'vor der Fahrschule', '50% 60%')])
        + mini_team('team', 'Das Team', 'Deine Fahrlehrerin, <em>deine Fahrlehrer.</em>', 'Persönlich, aus einer Familie.', [
            ('t1.jpg', 'Julia Klinkert', 'Fahrlehrerin · Inhaberin seit 2022', '50% 22%'), ('t2.jpg', 'André Klinkert', 'Fahrlehrer · Inhaber seit 2022', '50% 22%'),
            ('t3.jpg', 'Thomas Klinkert', 'Fahrlehrer · Inhaber 1995 – 2022', '50% 30%')], 'alt')
        + steps('So läuft es', 'Von der Anmeldung <em>zur Prüfung.</em>', [
            ('Anmelden', 'Online oder unter 05141 24573.'), ('Theorie', '14 Doppelstunden, montags und donnerstags 18:30 – 20:00 Uhr.'),
            ('Üben', 'Mit dem Fahren-Lernen-Max-Paket am PC oder Smartphone, danach Vorprüf-Test bei uns.'), ('Prüfung', 'Theorieprüfung beim TÜV in Altencelle, dann ab auf die Straße.')])
        + contact(s) + footer(s))

S = SITES['klinkert'] = site(
    slug='fahrschule-klinkert-celle', firma='Fahrschule Klinkert GmbH', web='fs-klinkert.de', fonts='r14bec', du=True,
    title='Fahrschule Klinkert – Celle', desc='Fahrschule Klinkert in Celle: Familienbetrieb seit über 60 Jahren. Klasse B, Automatik B197, Begleitetes Fahren ab 17.',
    tel='05141 24573', tel_i='+49514124573', mail='info@fs-klinkert.de', adresse='Brabandtstr. 2a, 29221 Celle', google=None,
    logo_txt='<i>K</i><span>Fahrschule Klinkert<small>Celle · seit über 60 Jahren</small></span>',
    cta='Jetzt anmelden', nav=[('Ausbildung', 'klassen'), ('Familie', 'familie'), ('Fahrzeuge', 'fahrzeuge'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Büro Mo &amp; Do', '16:00 – 18:30 Uhr'), ('Theorie Mo &amp; Do', '18:30 – 20:00 Uhr')],
    form_lbl='Führerschein', form_opts=['Klasse B (Schaltung)', 'B197 (Automatik)', 'Begleitetes Fahren ab 17', 'Erste-Hilfe-Kurs', 'Frage'],
    form_h3='Jetzt anmelden', form_p='Schick uns deine Daten. Wir melden uns bei dir.', form_btn='Anmeldung abschicken',
    kt_ey='Wir sind hier', kt_h2='Brabandtstraße 2a, <em>Celle.</em>', kt_p='Komm montags oder donnerstags ab 16 Uhr vorbei oder ruf uns an. Wir freuen uns auf dich!',
    vars='--bg:#f4f4f2;--ink:#151617;--mute:#5a5c60;--p:#24272b;--p-ink:#fff;--a:#2f8fd8;--a-ink:#fff;--dk:#16181b;--s:#fff;--s2:#e8e8e4;--fh:"Barlow Condensed",system-ui,sans-serif;--fb:"Heebo",system-ui,sans-serif;--r:0px;--r2:2px;--br:0px;--mq-bg:#16181b;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#151617;--logo-h:40px;--ft-bg:#16181b;--hx-r:0px;--hx-ar:4/3',
    css=BASE + '''
.lt-logo{display:inline-flex;align-items:center;gap:10px;font:700 20px/1 var(--fh);text-transform:uppercase}.lt-logo i{background:#24272b;color:#fff;font-style:normal;padding:7px 11px;border-radius:2px 12px 2px 2px}.lt-logo small{display:block;font:500 11px var(--fb);letter-spacing:.12em;color:#2f8fd8;text-transform:uppercase;margin-top:3px}.ft .lt-logo{color:#fff}.ft .lt-logo i{background:#2f8fd8}
.hx h1,.h2{font-weight:700;text-transform:uppercase}.hx h1 em{display:block;color:#2f8fd8;font-style:normal}.h2 em{color:#2f8fd8;font-style:normal}.dk .h2 em{color:#7cc0f2}
.hx .pic{clip-path:polygon(0 0,100% 0,100% 92%,92% 100%,0 100%)}.hx .gl{border-radius:0 14px 0 0;border-left:4px solid #2f8fd8}.kl .k b{color:#7cc0f2}.sv .row div{border-top:4px solid #2f8fd8}.mt img{box-shadow:0 0 0 2px #2f8fd8}''')
S['bot'] = BOT('Klara', 'deine Klinkert-Lotsin', 'der Fahrschule Klinkert', S, ['B', 'B197', 'BF17'],
    {'schnell': 'Theorie zweimal pro Woche, montags und donnerstags.', 'ruhe': 'Familienbetrieb seit über 60 Jahren, du bist bei uns kein Name auf einer Liste.', 'flex': 'Schaltung oder Automatik (B197): du hast die Wahl.', 'angst': 'Vor der Theorieprüfung testen wir dein Wissen mit einem Vorprüf-Test bei uns.'},
    qa=[('automatik|b197', 'B197: Du lernst auf dem VW T-Cross Automatik, darfst später aber auch Schaltwagen fahren.'), ('tüv|prüfung', 'Die Theorieprüfung findet beim TÜV in Altencelle statt, nach Absprache mit uns.'), ('erste hilfe', 'Die Erste-Hilfe-Ausbildung bieten wir dir direkt mit an.')],
    tour=[('#klassen', 'Unsere Ausbildung.'), ('#familie', 'Drei Generationen.'), ('#team', 'Das Team.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'klinkert/img/'
S['img'] = {'h-troc.jpg': (B + '030.webp', 1800), 'u-raum.jpg': (B + '001.jpg', 1400),
    'f-troc.jpg': (B + '031.webp', 1200), 'f-tcross.jpg': (B + '005.png', 1200, '#ffffff'), 'f-flotte.jpg': (B + '029.webp', 1400),
    't1.jpg': (B + '011.jpg', 700), 't2.jpg': (B + '007.jpg', 700), 't3.jpg': (B + '016.jpg', 700)}
S['body'] = b_klinkert
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschule_klinkert/')]

# ───────────── 3 · Fahrschule Wittemeier, Minden / Bad Oeynhausen ─────────────
def b_wittemeier(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-q3.jpg', pos='50% 50%', quick=['auto', 'moto', 'anh'],
        ey='Fahrschule Wittemeier · Minden &amp; Bad Oeynhausen',
        h1='Eingestiegen! <em>Jetzt in die Unabhängigkeit.</em>',
        sub='Seit mehr als 50 Jahren in Minden und Bad Oeynhausen: Auto, Motorrad und Motorrad-Sicherheitstraining. Die Experten für eine gute und sichere Ausbildung.',
        g1=('50+ Jahre', 'in Minden &amp; Bad Oeynhausen'), g2=('2 Standorte', 'Theorie an vier Abenden')))
        + marquee(['B · B197 · BF17', 'BE · B96', 'A · A2 · A1 · AM', 'Motorrad-Sicherheitstraining', 'Kurventraining', 'Minden', 'Bad Oeynhausen'], 'hm')
        + klassen('klassen', 'Unsere Leistungen', 'Für jeden <em>was dabei.</em>', 'Tipp auf eine Klasse, dann prüft Mia mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Auch begleitet ab 17.', 'ab 17', 'auto'),
            ('B197', 'Automatik', 'Entspannt die Prüfung auf Automatik machen und trotzdem Schaltwagen fahren dürfen.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Alle Züge mit Zugfahrzeug der Klasse B, Anhänger bis 3.500 kg.', 'ab 18', 'anh'),
            ('A · A2 · A1 · AM', 'Motorrad', 'Vom Roller bis zur offenen Maschine.', 'ab 15', 'moto')], 'dk')
        + promo('training', 'p-moto.jpg', 'Nach dem Führerschein', 'Motorrad-<em>Sicherheitstraining.</em>',
                'Jens Wittemeier ist Fahrlehrer und Sicherheitstrainer. Bei den Motorrad-Sicherheits- und Kurventrainings ist er selbst mit von der Partie.',
                ['Für frische und erfahrene Motorradfahrer', 'Kurventraining mit Sicherheitstrainer', 'Auch nach der Prüfung für dich da'], 'Training anfragen')
        + story('ueber', 'Über uns', 'Lerne <em>uns kennen.</em>', [
            '<b>Jens Wittemeier</b>, Fahrlehrer seit 1993, leitet die Fahrschule seit Mitte 2013. Er macht alles an Auto-, Anhänger- und Zweiradausbildung.',
            'Natürlich stehen wir euch auch nach der bestandenen Prüfung zur Seite, ob bei Fragen ums Auto, den Verkehr oder beim Kauf eines Fahrzeugs.'],
            'p-jens.jpg', cap='Jens Wittemeier, Fahrlehrer und Sicherheitstrainer', tl=[('seit 1993', 'Fahrlehrer'), ('seit 2013', 'Leiter der Fahrschule'), ('0171 1151378', 'direkt erreichbar')], rev=True, cls='alt')
        + standorte('standorte', 'Unsere Standorte', 'Zweimal <em>für dich da.</em>', 'Komm gerne vorbei!', [
            ('Minden', 'Grasshoffstr. 3<br>32425 Minden', 'Bürozeiten 19:30 – 21:00 Uhr', 'Grasshoffstr. 3, 32425 Minden'),
            ('Bad Oeynhausen', 'Dehmer Straße 48<br>32549 Bad Oeynhausen', 'Bürozeiten 19:00 – 20:30 Uhr', 'Dehmer Straße 48, 32549 Bad Oeynhausen')])
        + steps('Anmeldung', 'Was <em>brauche ich?</em>', [
            ('Ausweis &amp; Passbild', 'Personalausweis und ein aktuelles Passbild.'), ('Sehtest', 'Bescheinigung vom Optiker oder Augenarzt.'),
            ('Erste Hilfe', 'Kurs „Lebensrettende Sofortmaßnahmen“, 9 Unterrichtseinheiten.'), ('Online anmelden', 'Den Antrag für das Straßenverkehrsamt bekommst du von uns.')])
        + contact(s) + footer(s))

S = SITES['wittemeier'] = site(
    slug='fahrschule-wittemeier-minden', firma='Fahrschule Wittemeier', web='fahrschule-wittemeier.de', fonts='r14nap', du=True,
    title='Fahrschule Wittemeier – Minden und Bad Oeynhausen', desc='Fahrschule Wittemeier in Minden und Bad Oeynhausen: Auto, Motorrad, Anhänger und Motorrad-Sicherheitstraining. Seit über 50 Jahren.',
    tel='0571 91192311', tel_i='+4957191192311', mail='', adresse='Grasshoffstr. 3, 32425 Minden', google=None,
    logo='logo.png',
    cta='Jetzt anmelden', nav=[('Leistungen', 'klassen'), ('Training', 'training'), ('Über uns', 'ueber'), ('Standorte', 'standorte'), ('Kontakt', 'kontakt')],
    hours=[('Minden', 'Mo &amp; Do 19:30 – 21:00'), ('Bad Oeynhausen', 'Di &amp; Mi 19:00 – 20:30'), ('Mobil', '0171 1151378')],
    form_lbl='Führerschein', form_opts=['Auto · B / BF17', 'Automatik · B197', 'Anhänger · BE', 'Motorrad · A / A2 / A1 / AM', 'Motorrad-Sicherheitstraining'],
    form_orte=['Minden', 'Bad Oeynhausen'],
    form_h3='Jetzt anmelden', form_p='Schick uns deine Daten. Wir melden uns und besprechen deinen Start.', form_btn='Anmeldung abschicken',
    kt_ey='Kontakt', kt_h2='Wir freuen uns, <em>von dir zu hören!</em>', kt_p='Ruf an, schreib uns oder komm zu den Bürozeiten in Minden oder Bad Oeynhausen vorbei.',
    vars='--bg:#f7f5f4;--ink:#1a1717;--mute:#5c5555;--p:#d0262f;--p-ink:#fff;--a:#ffd200;--a-ink:#1a1717;--dk:#1a1717;--s:#fff;--s2:#efe9e7;--fh:"Red Hat Display",system-ui,sans-serif;--fb:"Open Sans",system-ui,sans-serif;--r:0px;--r2:2px;--br:0px;--mq-bg:#d0262f;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#1a1717;--logo-h:46px;--ft-bg:#1a1717;--hx-r:0px;--hx-ar:16/10',
    css=BASE + '''
.hx h1{font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-.01em}.hx h1 em{display:block;font-size:.55em;color:#d0262f;margin-top:8px}.h2{font-weight:900}.h2 em{color:#d0262f;font-style:italic}.dk .h2 em{color:#ffd200}
.hx .pic{background:#efe9e7}.hx .pic img{object-fit:contain!important}.hx .gl{border-radius:0;border-left:4px solid #ffd200}.kl .k b{color:#ffd200}.sv .row div{border-top:4px solid #d0262f}.so{background:#fff}
.ft .logo img,.ft img{background:#fff;padding:6px 10px}''')
S['bot'] = BOT('Mia', 'deine Wittemeier-Lotsin', 'der Fahrschule Wittemeier', S, ['B', 'BF17', 'B197', 'BE', 'A', 'A2', 'A1', 'AM'],
    {'schnell': 'Theorie in Minden und Bad Oeynhausen, an vier Abenden pro Woche.', 'ruhe': 'Seit über 50 Jahren bilden wir in Minden und Bad Oeynhausen aus.', 'flex': 'Schalter oder Automatik (B197): du hast die Wahl.', 'angst': 'Jens ist auch Sicherheitstrainer und bleibt nach der Prüfung für dich da.'},
    qa=[('training|kurve|sicherheit', 'Motorrad-Sicherheits- und Kurventrainings bieten wir nach der Ausbildung an.'), ('b96', 'B96 bieten wir nicht mehr an. Für schwerere Gespanne gibt es die Klasse BE.'), ('erste hilfe|sehtest', 'Du brauchst Ausweis, Passbild, Sehtest und den Kurs Lebensrettende Sofortmaßnahmen.')],
    tour=[('#klassen', 'Unsere Leistungen.'), ('#training', 'Sicherheitstraining.'), ('#standorte', 'Minden und Bad Oeynhausen.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'wittemeier/img/'
S['img'] = {'logo.png': (B + '003.jpg', 600, 'trim'), 'h-q3.jpg': (B + '000.png', 1600, '#efe9e7'), 'p-moto.jpg': (B + '015.webp', 1400), 'p-jens.jpg': (B + '018.webp', 1200)}
S['body'] = b_wittemeier
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschulewittemeier/')]

# ───────────── 4 · Fahrschule Bendorf, Paderborn ─────────────
def b_bendorf(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-tiguan.jpg', pos='50% 60%', quick=['auto', 'moto', 'roller', 'anh'],
        ey='Fahrschule Bendorf · Paderborn · seit 1962',
        h1='Wir machen <em>euch mobil!</em>',
        sub='Eine der ältesten Fahrschulen in Paderborn, die noch in Familienbesitz ist. Bis zu 4× Theorie pro Woche, Fahrstunden in 5 Sprachen und Schaltung oder Automatik zum gleichen Preis. Am Rippinger Weg 20, nahe der Uni.',
        g1=('Seit 1962', 'in zweiter Generation'), g2=('5 Sprachen', 'in der Fahrstunde')))
        + marquee(['B · B78 · B197', 'BE', 'A · A2 · A1 · B196 · AM', 'Deutsch · Englisch · Russisch · Ukrainisch · Polnisch', 'Bis zu 4× Theorie pro Woche', 'Intensivausbildung'], 'hm')
        + promo('sprachen', 'p-sprachen.jpg', 'Das bieten nur wenige', 'Fahrstunden <em>in 5 Sprachen.</em>',
                'Theorie lernen mit App oder Web in 13 Sprachen, die praktische Ausbildung in 5 Sprachen. Auch an Schüler mit Lese- und Schreibschwäche ist gedacht: Fragen am PC vorlesen lassen, später mündliche Prüfung beim TÜV.',
                ['Deutsch, Englisch, Russisch, Ukrainisch und Polnisch', 'Schaltung und Automatik zum gleichen Preis', 'Intensivausbildung: komplette Theorie in 2 Wochen (auf Anfrage)'], 'Jetzt beraten lassen')
        + klassen('klassen', 'Führerscheinklassen', 'Auto, Motorrad, <em>Roller.</em>', 'Tipp auf eine Klasse, dann prüft Paula mit dir in 30 Sekunden, ob sie passt.', [
            ('B · B197 · B78', 'Auto', 'Golf 8, ID.3, Audi A3, T-Roc und T-Cross. Jeder Fahrlehrer hat Schalt- und Automatikwagen.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Mit unserem Anhänger.', 'ab 18', 'anh'),
            ('A · A2 · A1 · B196', 'Motorrad', 'Honda Hornet 750, Honda CBF 600, Honda Rebel, KTM Duke.', 'ab 16', 'moto'),
            ('AM', 'Roller', 'Mit Honda PCX und Peugeot Kisbee.', 'ab 15', 'roller')], 'dk')
        + flotte('fahrzeuge', 'Unser Fuhrpark', 'Dein Führerschein. <em>Das passende Fahrzeug.</em>', 'Moderne Sicherheits- und Assistenzsysteme, auch vollelektrisch.', [
            ('f-golf8.jpg', 'VW Golf 8', 'Baujahr 2025 · 5 Fahrzeuge · Schaltung &amp; DSG', '50% 55%'), ('f-id3.jpg', 'VW ID.3', 'Vollelektrisch · Automatik', '50% 55%'),
            ('f-a3.jpg', 'Audi A3', 'Baujahr 2023 · DSG', '50% 55%'), ('f-troc.jpg', 'VW T-Roc', 'Baujahr 2025 · Schaltung', '50% 55%'),
            ('f-hornet.jpg', 'Honda Hornet 750', 'Klasse A · Baujahr 2025', '50% 55%'), ('f-duke.jpg', 'KTM Duke', 'Klasse A1', '50% 55%'), ('f-pcx.jpg', 'Honda PCX', 'Roller · AM', '50% 55%')], cut=True)
        + vgrid('videos', 'Unser YouTube-Kanal', 'Fahren lernen, <em>schon vorher.</em>', 'Gregor Bendorf erklärt die Grundlagen.', [
            ('Lenken – so wird es gemacht', 'yt', 'w5qTOPRvMVk', 'y1.jpg'), ('Richtig schalten beim Autofahren', 'yt', 'kPUDgsyRVr8', 'y2.jpg'),
            ('Parklenkassistent Audi A3', 'yt', '9WNy_Gd-Cr0', 'y3.jpg'), ('Richtige Beobachtung', 'yt', 'MxlHlqOT-ng', 'y4.jpg')], 'alt')
        + story('ueber', 'Über uns', 'Familienbetrieb <em>in zweiter Generation.</em>', [
            '1962 gründete Karl-Heinz Bendorf die Fahrschule. Sein Sohn <b>Gregor Bendorf</b> hat sie 1995 neu eröffnet und leitet sie heute, mit 4 Fahrlehrern und einer Fahrlehrerin.',
            'Ihr seid für uns nicht nur ein Name auf einer Karteikarte. Durch eine intensive, individuelle Ausbildung erreichen wir sehr gute Prüfungsergebnisse. Ratenzahlung ist nach Vereinbarung möglich.'],
            'p-team.jpg', cap='Das Team der Fahrschule Bendorf', tl=[('1962', 'gegründet'), ('1995', 'neu eröffnet von Gregor Bendorf'), ('80 qm', '2 Schulungsräume am Rippinger Weg')], rev=True)
        + mini_team('team', 'Fahrlehrer', 'Kommt einfach mal <em>persönlich vorbei.</em>', 'Mehr als 30 Jahre Berufserfahrung im Team.', [
            ('t1.jpg', 'Gregor Bendorf', 'Inhaber · Auto &amp; Zweirad · Deutsch, Englisch', '50% 30%'),
            ('t2.jpg', 'Olaf Schmöller', 'Fahrlehrer aller Klassen · Deutsch, Russisch', '50% 30%')])
        + svc('mehr', 'Außerdem', 'Wir sind <em>für euch da.</em>', 'Montag bis Donnerstag ab 18:30 Uhr am Rippinger Weg 20.', [
            ('Ralf Berendsen', 'Fahrlehrer Auto, Hypnose-Coach bei Prüfungsangst.'),
            ('Magdalena Mrowka', 'Fahrlehrerin B/BE, Deutsch und Polnisch.'),
            ('Alexander Erfle', 'B/BE, Deutsch, Englisch, Russisch, Ukrainisch.'),
            ('Aufbauseminare &amp; FES', 'Für Fahranfänger und Punkteabbau, nach Vereinbarung.'),
            ('Vereinsrabatt', 'Mitglieder unserer Partnervereine wie den Paderborn Dolphins bekommen 2 Fahrstunden Rabatt.')])
        + contact(s) + footer(s))

S = SITES['bendorf'] = site(
    slug='fahrschule-bendorf-paderborn', firma='Fahrschule Bendorf', web='fahrschule-bendorf.de', fonts='r15mob', du=True,
    title='Fahrschule Bendorf – Paderborn seit 1962', desc='Fahrschule Bendorf in Paderborn: Auto, Motorrad, Roller. Fahrstunden in 5 Sprachen, bis zu 4× Theorie pro Woche. Familienbetrieb seit 1962.',
    tel='0171 3154896', tel_i='+491713154896', mail='', adresse='Rippinger Weg 20, 33098 Paderborn', google=None,
    logo='logo.png',
    cta='Online anmelden', nav=[('5 Sprachen', 'sprachen'), ('Klassen', 'klassen'), ('Fuhrpark', 'fahrzeuge'), ('Videos', 'videos'), ('Über uns', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '18:30 – 19:00 Anmeldung'), ('Mo – Do', '19:00 – 20:30 Unterricht')],
    form_lbl='Führerschein', form_opts=['Auto · B', 'Automatik · B197 / B78', 'Anhänger · BE', 'Motorrad · A / A2 / A1 / B196', 'Roller · AM', 'Aufbauseminar / FES'],
    form_h3='Online anmelden', form_p='Schickt uns eure Daten vorab. Dann geht beim ersten Besuch alles deutlich schneller.', form_btn='Anmeldung abschicken',
    kt_ey='Kontakt', kt_h2='Rippinger Weg 20, <em>Paderborn.</em>', kt_p='Ganz in der Nähe der Uni, Bushaltestelle direkt vor der Tür, Parkplätze vor der Filiale. Infos aus erster Hand: 0171 315 48 96.',
    vars='--bg:#f6f5f3;--ink:#1c1c1e;--mute:#5d5d63;--p:#ec6a0c;--p-ink:#fff;--a:#ec6a0c;--a-ink:#fff;--dk:#1c1c1e;--s:#fff;--s2:#efebe6;--fh:"Saira",system-ui,sans-serif;--fb:"Saira",system-ui,sans-serif;--r:2px;--r2:4px;--br:2px;--mq-bg:#ec6a0c;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#1c1c1e;--logo-h:46px;--ft-bg:#1c1c1e;--hx-r:2px;--hx-ar:4/3',
    css=BASE + '''
.hx h1,.h2{font-weight:800;text-transform:uppercase;font-style:italic}.hx h1{margin-top:18px;line-height:1.08}.hx h1 em{display:block;color:#ec6a0c}.h2 em{color:#ec6a0c}.dk .h2 em{color:#ff9a4d}
.hx .pic{border-radius:2px 40px 2px 2px;overflow:hidden}.hx .gl{border-radius:2px 14px 2px 2px;border-left:4px solid #ec6a0c}.kl .k b{color:#ff9a4d}.sv .row div{border-top:4px solid #ec6a0c}
.fl .v.cut figure{background:#fff}.fl .v.cut img{object-fit:contain!important}.ft .logo img,.ft img{background:#fff;padding:6px 10px}''')
S['bot'] = BOT('Paula', 'eure Bendorf-Lotsin', 'der Fahrschule Bendorf', S, ['B', 'B197', 'B78', 'BE', 'A', 'A2', 'A1', 'B196', 'AM'],
    {'schnell': 'Bis zu 4× Theorie pro Woche, Intensivausbildung auf Anfrage.', 'ruhe': 'Familienbetrieb seit 1962. Bei Prüfungsangst hilft unser Hypnose-Coach.', 'flex': 'Schaltung und Automatik zum gleichen Preis.', 'angst': 'Fahrstunden auch auf Englisch, Russisch, Ukrainisch oder Polnisch.'},
    qa=[('sprache|englisch|russisch|polnisch|ukrain', 'Die praktische Ausbildung bieten wir in 5 Sprachen an, die Theorie-App in 13 Sprachen.'), ('rate|finanz', 'Ratenzahlung ist nach Vereinbarung über unseren Finanzierer möglich (ab 50 € im Monat).'), ('angst', 'Ralf Berendsen ist Hypnose-Coach für Prüfungsangst.')],
    tour=[('#sprachen', 'Fahrstunden in 5 Sprachen.'), ('#klassen', 'Alle Klassen.'), ('#videos', 'Unsere Lernvideos.'), ('#kontakt', 'Hier meldet ihr euch an.')], du=True)
B = 'bendorf/img/'
S['img'] = {'logo.png': ('/home/claude/r33raw/blogo.png', 420), 'h-tiguan.jpg': (B + '055.png', 1600), 'p-sprachen.jpg': (B + '054.jpg', 0), 'p-team.jpg': (B + '052.webp', 0),
    'f-golf8.jpg': (B + '064.png', 1000, '#ffffff'), 'f-id3.jpg': (B + '065.png', 1000, '#ffffff'), 'f-a3.jpg': (B + '056.png', 1000, '#ffffff'), 'f-troc.jpg': (B + '068.png', 1000, '#ffffff'),
    'f-hornet.jpg': (B + '058.png', 1000, '#ffffff'), 'f-duke.jpg': (B + '061.png', 1000, '#ffffff'), 'f-pcx.jpg': (B + '059.png', 1000, '#ffffff'),
    'y1.jpg': ('/home/claude/r33raw/bendorf/yt_w5qTOPRvMVk.jpg', 0), 'y2.jpg': ('/home/claude/r33raw/bendorf/yt_kPUDgsyRVr8.jpg', 0), 'y3.jpg': ('/home/claude/r33raw/bendorf/yt_9WNy_Gd-Cr0.jpg', 0), 'y4.jpg': ('/home/claude/r33raw/bendorf/yt_MxlHlqOT-ng.jpg', 0),
    't1.jpg': (B + '034.jpg', 700), 't2.jpg': (B + '009.jpg', 0)}
S['body'] = b_bendorf
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschulebendorf/')]

# ───────────── 5 · Fahrschule Buschmann, Bünde / Herford ─────────────
def b_buschmann(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-troc.jpg', pos='50% 55%', quick=['auto', 'moto', 'lkw', 'anh'],
        ey='Fahrschule Buschmann · Bünde · Herford · seit 1984',
        h1='Die Fahrschule <em>für dich!</em>',
        sub='Alle Führerscheine, alle Klassen und „alles andere“. Modernste Ausbildung mit digitalen Lernsystemen und Simulator, persönlich im Fahrschulwagen und im Büro. Seit dem 15. April 1984 ein Familienbetrieb.',
        g1=('Seit 1984', 'Familienbetrieb aus Bünde'), g2=('7 Unterrichtsorte', 'Bünde · Herford · Hiddenhausen · Kirchlengern')))
        + video('film', 'Klasse B', 'Dein <em>Autoführerschein.</em>', 'Ein kurzer Eindruck aus unserem Fahrschulwagen.', 'film.mp4', 'film.jpg')
        + marquee(['AM · A1 · A2 · A', 'B · B197 · BF17 · BE', 'C · CE · D · DE', 'Simulator', 'Intensivkurse', 'Bildungsgutschein (AZAV)', 'Gabelstapler', 'Gefahrgut ADR', 'ASF · FES'], 'hm')
        + klassen('klassen', 'Führerscheinklassen', 'Auto, Motorrad <em>&amp; Co.</em>', 'Tipp auf eine Klasse, dann prüft Lina mit dir in 30 Sekunden, ob sie passt.', [
            ('B · B197', 'Auto', 'Schaltwagen oder B197: Prüfung auf Automatik, fahren darfst du später beides. Du startest im Simulator.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Für Wohnwagen, Pferdeanhänger und Co.', 'ab 18', 'anh'),
            ('A · A2 · A1 · AM', 'Motorrad', 'Vom Roller bis zur offenen Maschine.', 'ab 15', 'moto'),
            ('C · CE · D · DE', 'Lkw &amp; Bus', 'Auch gefördert per Bildungsgutschein, zertifiziert nach AZAV.', 'ab 18', 'lkw')], 'dk')
        + promo('intensiv', 'p-sim.jpg', 'Schnell zum Führerschein', 'Intensivkurs <em>in den Ferien.</em>',
                'Die Ausbildung ist schnell erledigt, du hast schnelle Lernerfolge und wirst bei der Prüfungsterminvergabe bevorzugt. In allen Klassen möglich, wahlweise in Herford oder Bünde.',
                ['Ab dem ersten Tag Theorie und Simulatorstunden', 'Im Kreis Herford übernehmen wir alle Formalitäten', 'Online anmelden und 20 € sparen'], 'Platz anfragen')
        + promo('gewerblich', 'p-lkw.jpg', 'Profi-Bereich', 'Bis zu 100 % Förderung <em>per Bildungsgutschein.</em>',
                'Lkw, Bus, Gabelstapler und Gefahrgut: Wir beraten Sie, wie Sie sich über einen Bildungsgutschein fördern lassen.',
                ['TQ1 Güter befördern: C/CE, Grundqualifikation, ADR, Stapler, Praktikum (6 Monate)', 'TQ3 Personen befördern: D/DE inkl. Grundqualifikation (5 Monate)', 'C/CE in 6 Wochen Vollzeit'], 'Beratung anfragen', 'alt')
        + mini_team('team', 'Unser Team', 'Tradition, Familie <em>und Leidenschaft.</em>', 'Neben Gründer Michael Buschmann bringen sich seine Frau, die Kinder und Schwiegerkinder täglich ein.', [
            ('t1.jpg', 'Michael Buschmann', 'Firmengründer', '50% 30%'), ('t2.jpg', 'Malte Buschmann', 'Gesellschafter', '50% 30%'), ('t3.jpg', 'Lennart Buschmann', 'Gesellschafter', '50% 30%'),
            ('t4.jpg', 'Eckhard Wüllner', 'Fahrlehrer', '50% 30%'), ('t5.jpg', 'Gerhard Kattenstroth', 'Fahrlehrer', '50% 30%'), ('t6.jpg', 'Heinz Hornig', 'Fahrlehrer', '50% 30%'),
            ('t7.jpg', 'Ines Koch', 'Fahrlehrerin', '50% 30%'), ('t8.jpg', 'Jochen Fürste', 'Fahrlehrer', '50% 30%'), ('t9.jpg', 'Aziz Chaaban', 'Fahrlehrer', '50% 30%'), ('t10.jpg', 'Dennis Großehelleforth', 'Fahrlehrer', '50% 30%')])
        + standorte('standorte', 'Unsere Standorte', 'Deine Fahrschule in <em>Bünde, Herford &amp; Umgebung.</em>', 'Alle Termine für den Theorieunterricht stehen im Terminkalender.', [
            ('Büro Bünde-Spradow', 'Lübbecker Straße 143<br>32257 Bünde', 'Unterricht Mi 18:00 – 19:30', 'Lübbecker Straße 143, 32257 Bünde'),
            ('Büro Herford', 'Goltzstraße 22<br>32051 Herford', 'Unterricht Di – Do 18:00 – 19:30', 'Goltzstraße 22, 32051 Herford'),
            ('Bünde-Ennigloh', 'Hochstraße 103', 'Unterricht Mo 19:00 – 20:30', 'Hochstraße 103, 32257 Bünde'),
            ('Bünde-Mitte', 'Klinkstraße 40', 'Unterricht Di &amp; Do 19:00 – 20:30', 'Klinkstraße 40, 32257 Bünde'),
            ('Eilshausen', 'Bünder Straße 378, Hiddenhausen', 'Unterricht Mo &amp; Mi 18:00 – 19:30', 'Bünder Straße 378, 32120 Hiddenhausen'),
            ('Schweicheln', 'Herforder Straße 148, Hiddenhausen', 'Unterricht Di 18:00 – 19:30', 'Herforder Straße 148, 32120 Hiddenhausen'),
            ('Kirchlengern', 'Anton-Hettich-Straße 12-16', 'Unterricht Mo 19:00 – 20:30', 'Anton-Hettich-Straße 12, 32278 Kirchlengern')], 'alt')
        + contact(s) + footer(s))

S = SITES['buschmann'] = site(
    slug='fahrschule-buschmann-buende', firma='Fahrschule Michael Buschmann GbR', web='fahrschule-buschmann.de', fonts='r16geyer', du=True,
    title='Fahrschule Buschmann – Bünde und Herford', desc='Fahrschule Buschmann in Bünde, Herford und Umgebung: alle Klassen, Simulator, Intensivkurse, Bildungsgutschein. Familienbetrieb seit 1984.',
    tel='05223 62860', tel_i='+49522362860', mail='info@fahrschule-buschmann.de', adresse='Lübbecker Straße 143, 32257 Bünde', google=None,
    logo='logo.png',
    cta='Online anmelden', nav=[('Film', 'film'), ('Klassen', 'klassen'), ('Intensivkurs', 'intensiv'), ('Gewerblich', 'gewerblich'), ('Team', 'team'), ('Standorte', 'standorte')],
    hours=[('Mo – Fr', '9:00 – 12:00 Uhr'), ('Mo – Do', '15:00 – 18:00 Uhr'), ('Herford', '05221 3464930')],
    form_lbl='Anliegen', form_opts=['Auto · B / B197 / BF17', 'Anhänger · BE', 'Motorrad · A / A2 / A1 / AM', 'Lkw / Bus · C / CE / D', 'Intensivkurs', 'Bildungsgutschein', 'Stapler / ADR', 'ASF / FES'],
    form_orte=['Bünde', 'Herford', 'Hiddenhausen', 'Kirchlengern'],
    form_h3='Online anmelden', form_p='Schick uns deine Daten. Wir melden uns und finden den passenden Start.', form_btn='Anmeldung abschicken',
    kt_ey='Kontakt', kt_h2='Nur einen Anruf <em>entfernt.</em>', kt_p='Wir sind für euch da, per Telefon, WhatsApp oder direkt im Büro in Bünde oder Herford.',
    vars='--bg:#f6f5f5;--ink:#1d1a1b;--mute:#5f5759;--p:#d6202f;--p-ink:#fff;--a:#d6202f;--a-ink:#fff;--dk:#201b1d;--s:#fff;--s2:#f1e9ea;--fh:"Montserrat",system-ui,sans-serif;--fb:"Source Sans 3",system-ui,sans-serif;--r:2px;--r2:4px;--br:2px;--mq-bg:#d6202f;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#1d1a1b;--logo-h:40px;--ft-bg:#201b1d;--hx-r:2px;--hx-ar:5/4',
    css=BASE + '''
.hx h1,.h2{font-weight:800}.hx h1 em{display:block;color:#d6202f;font-style:normal}.h2 em{color:#d6202f;font-style:normal}.dk .h2 em{color:#ff7f89}
.hx .pic{border-radius:2px 2px 40px 2px;overflow:hidden}.hx .gl{border-left:4px solid #d6202f}.kl .k b{color:#ff7f89}.sv .row div{border-top:4px solid #d6202f}.so{background:#fff}.mt img{box-shadow:0 0 0 2px #d6202f;object-fit:cover}
.ft .logo img,.ft img{background:#fff;padding:6px 10px}''')
S['bot'] = BOT('Lina', 'deine Buschmann-Lotsin', 'der Fahrschule Buschmann', S, ['B', 'B197', 'BF17', 'BE', 'A', 'A2', 'A1', 'AM', 'C', 'CE', 'D', 'DE'],
    {'schnell': 'Intensivkurse in den Ferien, Theorie an sieben Orten.', 'ruhe': 'Du startest im Simulator, der ist geduldig und schweigt wie ein Grab.', 'flex': 'Fahrlehrerwechsel gewünscht? Machen wir unkompliziert möglich.', 'angst': 'Ausbildung mit Herz: vorurteilsfrei, mit offenem Ohr.'},
    qa=[('bildungsgutschein|förder|jobcenter|agentur', 'Lkw- und Busführerschein können per Bildungsgutschein bis zu 100 % gefördert werden. Wir sind nach AZAV zertifiziert.'), ('intensiv|ferien|schnell', 'Intensivkurse gibt es in den Ferien, wahlweise in Herford oder Bünde.'), ('stapler|adr|gefahrgut', 'Gabelstapler- und ADR-Kurse bieten wir regelmäßig an.')],
    tour=[('#film', 'Unser Film.'), ('#klassen', 'Alle Klassen.'), ('#intensiv', 'Intensivkurse.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'buschmann/img/'
S['img'] = {'logo.png': ('/home/claude/r33raw/buschmann/logo_t.png', 600), 'h-troc.jpg': (B + '027.jpg', 1600), 'film.mp4': ('/home/claude/r33raw/buschmann/film.mp4', 0), 'film.jpg': ('/home/claude/r33raw/buschmann/film.jpg', 0),
    'p-sim.jpg': (B + '005.jpg', 1400), 'p-lkw.jpg': (B + '000.jpg', 0),
    't1.jpg': (B + '060.png', 600), 't2.jpg': (B + '058.png', 600), 't3.jpg': (B + '056.png', 600), 't4.jpg': (B + '044.png', 600), 't5.jpg': (B + '046.png', 600),
    't6.jpg': (B + '048.png', 600), 't7.jpg': (B + '050.png', 600), 't8.jpg': (B + '052.png', 600), 't9.jpg': (B + '042.png', 600), 't10.jpg': (B + '062.png', 600)}
S['body'] = b_buschmann
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschule.buschmann/')]
