"""Akquise-Agent 07.12.2026 (Montag, Fahrschulen): 5 Fahrschulen in Niedersachsen mit aktivem Instagram und veralteter Website.
Texte, Leistungen, Bilder und Videos stammen von den Originalseiten. Keine erfundenen Preise oder Stimmen.
Google-Sterne werden nicht gezeigt (nicht geprüft). Kundenstimmen nur, wenn sie auf der Originalseite stehen (KT)."""
from common import *
from sites_a import BASE, mini_team, standorte, stimmen
SITES = {}
RUNDE = 'Akquise DM 07.12.2026'
FS = ['Klasse B / BF17', 'Automatik · B197', 'Anhänger · BE / B96', 'Motorrad · A / A2 / A1', 'Frage zur Ausbildung']

# ───────────── 1 · Fahrschule Brüning, Braunschweig ─────────────
def b_bruening(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-tiguan.jpg', pos='50% 55%', quick=['auto', 'moto', 'anh', 'lkw'],
        ey='Fahrschule Brüning · Inhaber Martin Opp · Braunschweig',
        h1='Mit Spaß <em>zum Schein.</em>',
        sub='Der Führerschein ist DEIN Ziel und UNSERE Motivation. Inhabergeführt, mit zwei Filialen in Braunschweig, Automatik-Ausbildung und viel Geduld, wenn du Angst vorm Fahren hast.',
        g1=('2 Filialen', 'Rudolfstraße &amp; Lammer Busch'), g2=('B197', 'Prüfung auf Automatik')))
        + marquee(['B · BF17', 'B197 Automatik', 'BE', 'A · A2 · A1', 'C · CE', 'L · T', 'Abbau von Fahrangst', 'BKF-Weiterbildung', 'Staplerschein'], 'hm')
        + klassen('klassen', 'Wir bilden aus', 'Vom Roller <em>bis zum Lkw.</em>', 'Tipp auf eine Klasse, dann prüft Bruni mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Schaltwagen oder Automatik. Mit Begleitung schon ab 17.', 'ab 17', 'auto'),
            ('B197', 'Automatik', 'Prüfung auf Automatik und trotzdem Schaltwagen fahren dürfen.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Gespanne mit Anhänger bis 3,5 t.', 'ab 17', 'anh'),
            ('A · A2 · A1', 'Motorrad', 'Vom 125er bis zur offenen Maschine.', 'ab 16', 'moto'),
            ('C · CE', 'Lkw', 'Für Beruf und Karriere, mit unserem eigenen Lkw.', 'ab 21', 'lkw'),
            ('L · T', 'Traktor', 'Zugmaschinen für Land- und Forstwirtschaft.', 'ab 16', 'trak')], 'dk')
        + promo('automatik', 'p-b197.jpg', 'Unsere Stärke', 'Automatik lernen, <em>Angst ablegen.</em>',
                'Bei uns kannst du deinen Führerschein ganz in Automatik-Fahrzeugen machen. Das macht Lernen und Prüfung einfacher. Mit B197 darfst du nach 10 Schaltstunden und einer Überprüfungsfahrt trotzdem Schaltwagen fahren.',
                ['Prüfung auf Automatik, Schaltwagen fahren dürfen', 'Vertiefung des Fahrkönnens und Abbau von Fahrängsten', 'Vorher persönliches Beratungsgespräch in der Fahrschule'], 'Beratung vereinbaren')
        + mini_team('team', 'Das sind wir', 'Ein Team, <em>ein Ziel.</em>', 'Inhaber Martin Opp ist Fahrlehrer aller Klassen und hilft dir bei allen Anliegen. Gemeinsam haben wir ein Ziel: sicher und preiswert zum Führerschein!', [
            ('t1.jpg', 'Martin Opp', 'Inhaber · Fahrlehrer aller Klassen', '50% 30%'), ('t2.jpg', 'Heike Opp', 'Verwaltung &amp; Organisation', '50% 30%'),
            ('t3.jpg', 'Frank Burghardt', 'Fahrlehrer B, BE, A · begeisterter Motorradfahrer', '50% 25%'), ('t4.jpg', 'Martin Kumpe', 'Fahrlehrer B, BE, A · ruhig und professionell', '50% 25%'),
            ('t5.jpg', 'Rainer Eisenhut', 'Fahrlehrer B, BE · mit viel Humor', '50% 25%'), ('t6.jpg', 'Fikret „Figo“ Kaplanoglu', 'Fahrlehrer B, BE', '50% 25%'),
            ('t7.jpg', 'Bastian Kreisch', 'Fahrlehrer B, BE · mit Geduld', '50% 25%')], 'alt')
        + flotte('fahrzeuge', 'Für euch', 'Schaltung oder Automatik, <em>wir haben alles.</em>', 'Unsere Fahrzeuge erkennt man in Braunschweig schon von Weitem.', [
            ('f-lkw.jpg', 'Unser Lkw', 'Klassen C und CE', '50% 60%'), ('f-anh.jpg', 'Auto mit Anhänger', 'Klasse BE', '50% 60%'),
            ('f-a.jpg', 'Motorrad', 'Klasse A', '50% 60%'), ('f-a2.jpg', 'Motorrad', 'Klasse A2', '50% 60%'), ('f-a1.jpg', 'Leichtkraftrad', 'Klasse A1', '50% 60%'),
            ('f-id.jpg', 'Im Brüning-Look', 'Klasse B', '50% 55%')])
        + svc('mehr', 'Und weiter!', 'Auch für <em>Profis.</em>', 'Weiterbildung, die wir individuell für Unternehmen planen.', [
            ('BKF-Weiterbildung', 'Die Pflicht-Module für Berufskraftfahrer: 35 Stunden alle fünf Jahre, als Einzeltage oder am Stück.'),
            ('Staplerschein', 'Theorie und Praxis nach berufsgenossenschaftlichen Grundsätzen, mit Fahrausweis für Flurförderzeuge.'),
            ('Theorie-Lernen vor Ort', 'Während der Öffnungszeiten in der Rudolfstraße gemeinsam lernen, mit kostenlosem WLAN.'),
            ('Theorie-Stundenplan', 'Mo Klasse B 18:00 – 19:30 · Di C/CE 17:30 – 19:00 · Do Lammer Busch 18:00 – 19:30')])
        + standorte('standorte', 'Man findet uns gut', 'Zwei Filialen <em>in Braunschweig.</em>', '', [
            ('Rudolfstraße', 'Rudolfstr. 5-6, 38114 Braunschweig', 'Mo – Do 15:00 – 18:00 Uhr', 'Rudolfstr. 5-6, 38114 Braunschweig'),
            ('Lamme', 'Lammer Busch 5 b, 38116 Braunschweig', 'Mo + Mi 16:00 – 18:00 Uhr', 'Lammer Busch 5b, 38116 Braunschweig')], 'alt')
        + contact(s) + footer(s))

S = SITES['bruening'] = site(
    slug='fahrschule-bruening-braunschweig', firma='Fahrschule Brüning', web='fahrschule-brüning.de', fonts='r31no', du=True, runde=RUNDE,
    title='Fahrschule Brüning – Braunschweig', desc='Fahrschule Brüning in Braunschweig, Inhaber Martin Opp: Auto, Automatik B197, Motorrad, Lkw. Zwei Filialen, Rudolfstraße und Lammer Busch.',
    tel='0531 53222', tel_i='+4953153222', mail='fahrschule-bruening@t-online.de', adresse='Rudolfstr. 5-6, 38114 Braunschweig', google=None,
    logo_txt='<img src="img/logo.png" alt="" style="height:48px;width:auto"><span>Fahrschule Brüning<small>Inhaber Martin Opp</small></span>',
    cta='Jetzt anmelden', nav=[('Klassen', 'klassen'), ('Automatik', 'automatik'), ('Team', 'team'), ('Fahrzeuge', 'fahrzeuge'), ('Kontakt', 'kontakt')],
    hours=[('Rudolfstraße', 'Mo – Do 15:00 – 18:00'), ('Lammer Busch', 'Mo + Mi 16:00 – 18:00')],
    form_lbl='Führerschein', form_opts=FS + ['Lkw · C / CE', 'BKF-Weiterbildung', 'Staplerschein'], form_orte=['Rudolfstraße', 'Lammer Busch'],
    form_h3='Jetzt anmelden', form_p='Schick uns deine Daten. Wir melden uns und finden die beste Lösung für dich.', form_btn='Anmeldung abschicken',
    kt_ey='Kontakt', kt_h2='Rudolfstraße 5-6, <em>Braunschweig.</em>', kt_p='Ruf an, schreib uns oder komm zu den Öffnungszeiten in einer unserer Filialen vorbei.',
    vars='--bg:#fbf8f6;--ink:#191416;--mute:#5d5558;--p:#d3202f;--p-ink:#fff;--a:#d3202f;--a-ink:#fff;--dk:#1b1416;--s:#fff;--s2:#f3ebe7;--fh:"Oswald",system-ui,sans-serif;--fb:"Source Sans 3",system-ui,sans-serif;--r:0px;--r2:3px;--br:0px;--mq-bg:#1b1416;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#191416;--logo-h:52px;--ft-bg:#1b1416;--hx-r:0px;--hx-ar:16/11',
    css=BASE + '''
.hx{background:#fff;position:relative;overflow:hidden}.hx::after{content:"";position:absolute;left:0;right:0;bottom:0;height:7px;background:linear-gradient(90deg,#e6007e,#ff6a00,#ffd400,#3fb43c,#00a0e3,#6a2fb5)}
.hx h1,.h2{text-transform:uppercase;font-weight:600;letter-spacing:.01em}.hx h1 em{display:block;font-style:normal;background:linear-gradient(90deg,#e6007e,#ff6a00 45%,#d3202f);-webkit-background-clip:text;background-clip:text;color:transparent}
.h2 em{font-style:normal;color:#d3202f}.dk .h2 em{color:#ffb400}.hx .pic{clip-path:polygon(0 0,100% 0,100% 90%,90% 100%,0 100%)}.hx .gl{border-radius:0 16px 0 0;border-left:5px solid #d3202f}
.kl .k b{color:#ffb400}.sv .row div{border-top:5px solid;border-image:linear-gradient(90deg,#e6007e,#ffd400,#00a0e3) 1}.mt img{box-shadow:0 0 0 3px #d3202f}
.lt-logo{display:inline-flex;align-items:center;gap:10px;font:600 21px/1 var(--fh);text-transform:uppercase}.lt-logo small{display:block;font:600 11px var(--fb);letter-spacing:.14em;color:#d3202f;margin-top:4px}.ft .lt-logo{color:#fff}.ft .lt-logo img{background:#fff;padding:3px;border-radius:4px}''')
S['bot'] = BOT('Bruni', 'deine Brüning-Lotsin', 'der Fahrschule Brüning', S, ['B', 'BF17', 'B197', 'BE', 'A', 'A2', 'A1', 'C', 'CE'],
    {'schnell': 'Theorie montags und donnerstags, Lkw-Theorie dienstags.', 'ruhe': 'Inhabergeführt: Martin Opp ist Fahrlehrer aller Klassen.', 'flex': 'Schaltung oder Automatik: wir haben alles für euch.', 'angst': 'Abbau von Fahrangst ist eine unserer Stärken.'},
    qa=[('automatik|b197', 'Mit B197 machst du die Prüfung auf Automatik und darfst nach 10 Schaltstunden plus Überprüfungsfahrt auch Schaltwagen fahren.'), ('angst', 'Wir helfen gerne beim Abbau von Fahrängsten. Am besten zuerst ein Beratungsgespräch in der Fahrschule.'), ('stapler|bkf|modul', 'BKF-Module und Staplerschein planen wir individuell, gerne auch für Unternehmen.')],
    tour=[('#klassen', 'Alle Klassen.'), ('#automatik', 'Automatik und Fahrangst.'), ('#team', 'Unser Team.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'bruening/big/'
S['img'] = {'logo.png': (B + '001.jpg', 560, 'trim'), 'h-tiguan.jpg': (B + '016.jpg', 0), 'p-b197.jpg': (B + '019.jpg', 0),
    't1.jpg': (B + '007.jpeg', 0), 't2.jpg': (B + '008p.jpg', 0), 't3.jpg': (B + '009.jpg', 0), 't4.jpg': (B + '010.jpg', 0), 't5.jpg': (B + '011.jpg', 0), 't6.jpg': (B + '012.jpg', 0), 't7.jpg': (B + '013.jpg', 0),
    'f-lkw.jpg': (B + '015.jpg', 1400), 'f-anh.jpg': (B + '018.jpg', 1400), 'f-a.jpg': (B + '017.jpg', 1400), 'f-a2.jpg': (B + '020.jpg', 1400), 'f-a1.jpg': (B + '021.jpg', 1400), 'f-id.jpg': (B + '019.jpg', 1400)}
S['body'] = b_bruening
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschulebruening/')]

# ───────────── 2 · Fahrschule Am Alten Hafen, Jever ─────────────
def b_hafen(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-team.jpg', pos='50% 40%', quick=['auto', 'moto', 'anh'],
        ey='Fahrschule Am Alten Hafen · Inh. Martin Lange · Jever',
        h1='Fahren lernen <em>mit Stil.</em>',
        sub='Der Führerschein ist Vertrauenssache. Darum sollst du dich bei uns wohlfühlen: persönlich, kostengünstig und effektiv, mit Technik, die deine Übungsstunden im Auto reduziert.',
        g1=('Mo &amp; Do', 'Theorie 18:00 – 19:30'), g2=('WhatsApp', '0160 97751707')))
        + video('film', 'Zukunft, unbedingt!', 'Unser Film <em>in 30 Sekunden.</em>', 'Cupra, Motorrad und Neonlicht: so sieht Fahrschule Am Alten Hafen aus.', 'film.mp4', 'film.jpg', 'dk')
        + klassen('klassen', 'Unsere Leistungen', 'Auto, Anhänger, <em>Motorrad.</em>', 'Tipp auf eine Klasse, dann prüft Hafi mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Autoklasse bis 3,5 t, auch begleitet ab 17.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Die Anhängerklasse, auch mit BF17.', 'ab 17', 'anh'),
            ('B196', '125er mit Autoführerschein', 'Erweiterung der Klasse B für Zweiräder bis 125 ccm.', 'ab 25', 'moto'),
            ('A · A2 · A1', 'Motorrad', 'Mit Airbagweste und Helm-Funk. Auch A-Aufstiegsprüfung.', 'ab 16', 'moto')], '')
        + promo('motorrad', 'p-moto.jpg', 'Sicher auf zwei Rädern', 'Funk im Helm, <em>Airbag am Körper.</em>',
                'Wir bilden die Motorradklassen mit dem Sena SMH 10 aus. So bleibst du während der Fahrt mit deinem Fahrlehrer in Kontakt und kannst jederzeit Fragen stellen. Zusätzlich schützen wir dich mit einer Airbagweste.',
                ['Helm-Funk Sena SMH 10 in jeder Fahrstunde', 'Airbagweste für jeden Motorrad-Fahrschüler', 'A1, A2, A und A-Aufstiegsprüfung'], 'Motorrad anfragen')
        + story('ueber', 'Über uns', 'Wir sind in Friesland <em>zu Hause.</em>', [
            'Bei uns bist du nicht nur eine Nummer. Wir begleiten dich persönlich und sorgen dafür, dass du dich sicher und selbstbewusst hinter dem Steuer fühlst. Auch nach deiner Fahrausbildung haben wir ein offenes Ohr.',
            'Wir sind aktiv im Fahrlehrerverband, fördern den FSV Jever und sind gern Sponsor verschiedener Abiturjahrgänge. Das Geld, das hier verdient wird, bleibt auch hier.'],
            'u-team.jpg', cap='Martin Lange (Inhaber &amp; Ausbildungsfahrlehrer) und Lara Heese (Fahrlehrerin)', tl=[('Mo &amp; Do', 'Theorie 18:00 – 19:30'), ('B · BE · A', 'alle wichtigen Klassen'), ('Jever', 'Schlachte 18')], rev=True)
        + flotte('fahrzeuge', 'Galerie', 'Der neue <em>Cupra Formentor.</em>', 'Alle Autos und Motorräder werden streng gewartet.', [
            ('f-cupra.jpg', 'Cupra Formentor', 'Klasse B / BE', '50% 60%'), ('f-cupra2.jpg', 'Im Fahrschul-Look', 'Fahrschule Lange', '50% 55%'),
            ('f-bikes.jpg', 'Unsere Motorräder', 'Klassen A1, A2, A', '50% 60%'), ('f-cockpit.jpg', 'Cockpit', 'Fahren lernen mit Stil', '50% 50%'),
            ('f-raum.jpg', 'Unterrichtsraum', 'Theorie Mo &amp; Do', '50% 50%')])
        + ablauf('ablauf', 'Anmeldung', 'So geht es <em>nach der Anmeldung weiter.</em>', 'Ausbilden mit Herz und Hand.', [
            ('Anmelden', 'Online, per WhatsApp oder unter 0160 97751707.'), ('Vertrag', 'Wir bearbeiten deine Anmeldung und senden dir deinen Vertrag per Post.'),
            ('Checklisten', 'Du bekommst Infos zur Ausbildung und Checklisten von uns.'), ('Theorie', 'Immer montags und donnerstags von 18:00 bis 19:30 Uhr.')], 'alt')
        + contact(s) + footer(s))

S = SITES['hafen'] = site(
    slug='fahrschule-am-alten-hafen-jever', firma='Fahrschule Am Alten Hafen', web='fahrschule-am-alten-hafen.de', fonts='r36al', du=True, runde=RUNDE,
    title='Fahrschule Am Alten Hafen – Jever', desc='Fahrschule Am Alten Hafen in Jever, Inh. Martin Lange: fahren lernen mit Stil. Klassen B, BE, B196, A, A2, A1, Theorie Mo und Do.',
    tel='0160 97751707', tel_i='+4916097751707', mail='FahrschuleMartinLange@web.de', adresse='Schlachte 18, 26441 Jever', google=None,
    logo='logo.png',
    cta='Jetzt anmelden', nav=[('Film', 'film'), ('Klassen', 'klassen'), ('Motorrad', 'motorrad'), ('Über uns', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Theorie', 'Mo &amp; Do 18:00 – 19:30'), ('WhatsApp', '0160 97751707')],
    form_lbl='Führerschein', form_opts=['Klasse B / BF17', 'Anhänger · BE', 'B196', 'Motorrad · A / A2 / A1', 'A-Aufstieg', 'Preisliste anfragen'],
    form_h3='Jetzt anmelden', form_p='Schick uns deine Daten. Wir melden uns, gerne auch per WhatsApp.', form_btn='Anmeldung abschicken',
    kt_ey='Kontakt', kt_h2='Schlachte 18, <em>Jever.</em>', kt_p='Egal welche Fragen du hast: schreib uns ganz unkompliziert eine WhatsApp. Wir sind für dich da, auch nach deinem Führerschein.',
    vars='--bg:#f3f6fb;--ink:#0d1830;--mute:#4f5b72;--p:#1559c9;--p-ink:#fff;--a:#1559c9;--a-ink:#fff;--dk:#070d1f;--s:#fff;--s2:#e3ebf7;--fh:"Rajdhani",system-ui,sans-serif;--fb:"Inter",system-ui,sans-serif;--r:2px;--r2:6px;--br:2px;--mq-bg:#070d1f;--mq-ink:#fff;--hd-bg:rgba(7,13,31,.96);--hd-ink:#fff;--logo-h:50px;--ft-bg:#070d1f;--hx-r:4px;--hx-ar:4/5',
    css=BASE + '''
.hx{background:radial-gradient(120% 90% at 85% 20%,#1c3f8f 0%,#0a1534 55%,#070d1f 100%);color:#fff}.hx .ey,.hx .sub{color:#c9d6f2}.hx h1{color:#fff;font-weight:700;text-transform:uppercase;letter-spacing:.01em}
.hx h1 em{display:block;font-style:normal;color:#8fb6ff;text-shadow:0 0 18px rgba(80,140,255,.9),0 0 42px rgba(60,110,255,.6)}.hx .btn-o{color:#fff;border-color:rgba(255,255,255,.5)}.hx .quick span{color:#c9d6f2}
.hx .pic{max-width:440px;justify-self:end;box-shadow:0 0 0 1px rgba(143,182,255,.4),0 30px 80px rgba(20,60,200,.45)}.hx .gl{border-radius:0 14px 0 0;border-left:4px solid #5d8dff}
.h2{text-transform:uppercase;font-weight:700}.h2 em{font-style:normal;color:#1559c9}.dk .h2 em{color:#8fb6ff;text-shadow:0 0 16px rgba(80,140,255,.8)}
.ft .logo img,.ft img,.hd .logo img{background:#fff;padding:5px 9px;border-radius:3px}.hd{background:#070d1f!important}.hd .nav a,.hd .burger{color:#fff}@media(max-width:820px){.hx .pic{justify-self:stretch;max-width:none}}''')
S['bot'] = BOT('Hafi', 'deine Hafen-Lotsin', 'der Fahrschule Am Alten Hafen', S, ['B', 'BF17', 'BE', 'B196', 'A', 'A2', 'A1'],
    {'schnell': 'Technik, die deine Übungsstunden im Auto reduziert.', 'ruhe': 'Bei uns bist du nicht nur eine Nummer, wir begleiten dich persönlich.', 'flex': 'Schreib uns einfach per WhatsApp, wann es dir passt.', 'angst': 'Auf dem Motorrad hast du Funk im Helm und eine Airbagweste.'},
    qa=[('preis|kosten|kostet', 'Eine aktuelle Preisliste schicken wir dir gerne auf Anfrage, am schnellsten per WhatsApp an 0160 97751707.'), ('motorrad|funk|airbag', 'Motorrad lernst du bei uns mit Sena-SMH-10-Helmfunk und Airbagweste.'), ('theorie', 'Theorie ist immer montags und donnerstags von 18:00 bis 19:30 Uhr.')],
    tour=[('#film', 'Unser Film.'), ('#klassen', 'Die Klassen.'), ('#ueber', 'Über uns.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'hafen/img/'
S['img'] = {'logo.png': (B + '003.png', 600, 'alphacrop'), 'h-team.jpg': (B + '012.jpg', 1300), 'film.mp4': ('/home/claude/r38raw/hafen/film-s.mp4', 0), 'film.jpg': ('/home/claude/r38raw/hafen/poster20.jpg', 0),
    'p-moto.jpg': (B + '025.jpg', 1200), 'u-team.jpg': (B + '011.jpg', 1300),
    'f-cupra.jpg': (B + '018.jpg', 1500), 'f-cupra2.jpg': (B + '020.jpg', 1500), 'f-bikes.jpg': (B + '054.jpg', 1500), 'f-cockpit.jpg': (B + '022.jpg', 1500), 'f-raum.jpg': (B + '053.jpg', 1500)}
S['body'] = b_hafen
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschuleamaltenhafen/')]

# ───────────── 3 · Fahrschule Sascha Donat, Jever / Schortens / Friedeburg ─────────────
def b_donat(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-team.jpg', pos='50% 55%', quick=['auto', 'moto', 'roller', 'anh'],
        ey='Fahrschule Sascha Donat · Jever · Schortens · Friedeburg',
        h1='Mit Spaß <em>zum Führerschein.</em>',
        sub='Seit 1968 in Jever, früher „Ennos Fahrschule“. Ruhige und gut gelaunte Fahrlehrer, moderne Fahrzeuge, und wir erledigen sämtliche Behördengänge für dich. Neu: auch in Friedeburg.',
        g1=('Seit 1968', 'in Jever'), g2=('Neu', 'in Friedeburg')))
        + marquee(['Wir machen Friesland mobil', 'B · BE', 'A · A2 · A1 · AM', 'Mofa', 'Abholung von Zuhause', 'Autobahnfahrten', 'Führerscheinfinanzierung', 'Erste Hilfe in der Fahrschule'], 'hm')
        + '<section class="sec"><div class="w">' + numbers([('4', 'Fahrlehrer'), ('80+', 'Jahre Erfahrung zusammen'), ('12.000+', 'Führerscheine'), ('3', 'Standorte')]) + '</div></section>'
        + promo('friedeburg', 'p-laden.jpg', 'Neueröffnung', 'Friedeburg, <em>wir kommen!</em>',
                'Der Führerschein ruft, und wir sind jetzt auch direkt vor Ort: Unser neuer Standort ist an der Friedeburger Hauptstraße 99. Dazu Jever und Schortens, seit 2016.',
                ['Jever: Bahnhofstraße 24', 'Schortens: Jade Str. 3', 'Friedeburg: Friedeburger Hauptstraße 99'], 'Jetzt anmelden')
        + klassen('klassen', 'Führerscheinklassen', 'Auto, Motorrad, <em>Roller, Mofa.</em>', 'Tipp auf eine Klasse, dann prüft Frieda mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Mit Begleitung schon ab 17.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Mit unserem Fahrschul-Anhänger.', 'ab 17', 'anh'),
            ('A · A2 · A1', 'Motorrad', 'Vom 125er bis zur offenen Maschine.', 'ab 16', 'moto'),
            ('AM · Mofa', 'Roller &amp; Mofa', 'Mofa-Ausbildung ab 14,5 Jahren.', 'ab 15', 'roller')], 'dk')
        + svc('extras', 'Wir bieten', 'Mehr als <em>nur Fahrstunden.</em>', 'Unsere Bestehensquote in Theorie und Praxis ist nachweislich besser als der Durchschnitt im Landkreis Friesland.', [
            ('Abholung', 'Wir holen dich zum Fahren von Zuhause oder der Schule ab.'),
            ('Autobahnfahrten', 'Nach Kiel, Dortmund oder Hannover.'),
            ('Schnupperstunden', 'Jederzeit möglich, ganz unverbindlich.'),
            ('Führerscheinfinanzierung', 'Mit „Starthilfe“ kannst du deinen Führerschein finanzieren.'),
            ('Erste Hilfe', 'Den Kurs machst du direkt bei uns in der Fahrschule.'),
            ('Spritspar- &amp; Auffrischungsstunden', 'Für alle, die schon fahren und sicherer werden wollen.')])
        + flotte('fahrzeuge', 'Fahrzeuge', 'Moderne <em>Fahrzeuge.</em>', 'PKW, Motorräder, Roller und Anhänger.', [
            ('f-golf.jpg', 'VW Golf', 'Klasse B', '50% 60%'), ('f-moto1.jpg', 'Motorrad', 'Klasse A / A2', '50% 60%'), ('f-moto2.jpg', 'Motorrad', 'Klasse A / A2', '50% 60%'),
            ('f-roller.jpg', 'Roller', 'Klasse AM', '50% 55%'), ('f-anh.jpg', 'Anhänger', 'Klasse BE', '50% 60%')])
        + mini_team('team', 'Das Team', 'Moin, <em>wir sind für dich da.</em>', 'Sascha Donat ist seit 2007 leidenschaftlich gerne Fahrlehrer. Gelernter Kfz-Mechaniker, vom Fahrrad über Trecker und Motorrad bis zum Lkw.', [
            ('t1.jpg', 'Sascha Donat', 'Inhaber &amp; Fahrlehrer', '50% 30%'), ('t2.jpg', 'Corinna Gerdes', 'Anmeldung', '50% 30%')], 'alt')
        + standorte('standorte', 'Öffnungszeiten', 'Dreimal <em>in Friesland.</em>', '', [
            ('Jever', 'Bahnhofstraße 24, 26441 Jever', 'Di &amp; Do Anmeldung 18:00 – 19:00 · Unterricht 19:00 – 20:30', 'Bahnhofstraße 24, 26441 Jever'),
            ('Schortens', 'Jade Str. 3, 26419 Schortens', 'Montag und Mittwoch', 'Jade Straße 3, 26419 Schortens'),
            ('Friedeburg', 'Friedeburger Hauptstraße 99, 26446 Friedeburg', 'Neuer Standort', 'Friedeburger Hauptstraße 99, 26446 Friedeburg')])
        + contact(s) + footer(s))

S = SITES['donat'] = site(
    slug='fahrschule-sascha-donat-jever', firma='Fahrschule Sascha Donat', web='fahrschule-sascha-donat.de', fonts='r36me', du=True, runde=RUNDE,
    title='Fahrschule Sascha Donat – Jever, Schortens, Friedeburg', desc='Fahrschule Sascha Donat: seit 1968 in Jever, dazu Schortens und neu Friedeburg. Auto, Motorrad, Roller, Mofa, Anhänger.',
    tel='04461 9267354', tel_i='+4944619267354', mail='WhatsApp: 01523 4099198', adresse='Bahnhofstraße 24, 26441 Jever', google=None,
    logo='logo.png',
    cta='Jetzt anmelden', nav=[('Friedeburg', 'friedeburg'), ('Klassen', 'klassen'), ('Extras', 'extras'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Jever', 'Di &amp; Do ab 18:00'), ('Schortens', 'Mo &amp; Mi'), ('WhatsApp', '01523 4099198')],
    form_lbl='Führerschein', form_opts=['Klasse B / BF17', 'Anhänger · BE', 'Motorrad · A / A2 / A1', 'Roller · AM', 'Mofa', 'Schnupperstunde', 'Erste-Hilfe-Kurs'], form_orte=['Jever', 'Schortens', 'Friedeburg'],
    form_h3='Jetzt anmelden', form_p='Schick uns deine Daten schnell und einfach, und wir bereiten schon einmal alles für dich vor!', form_btn='Anmeldung abschicken',
    kt_ey='Kontakt', kt_h2='Wir machen <em>Friesland mobil.</em>', kt_p='Wenn du Fragen hast, melde dich einfach: per Telefon, WhatsApp oder direkt in Jever, Schortens oder Friedeburg.',
    vars='--bg:#fbf9f3;--ink:#16130c;--mute:#5c564a;--p:#e30613;--p-ink:#fff;--a:#ffcc00;--a-ink:#16130c;--dk:#121110;--s:#fff;--s2:#f5efdc;--fh:"Barlow Condensed",system-ui,sans-serif;--fb:"Barlow",system-ui,sans-serif;--r:0px;--r2:3px;--br:0px;--mq-bg:#ffcc00;--mq-ink:#16130c;--hd-bg:rgba(18,17,16,.96);--hd-ink:#fff;--logo-h:46px;--ft-bg:#121110;--hx-r:0px;--hx-ar:3/2',
    css=BASE + '''
.hx{background:linear-gradient(160deg,#fff7d6,#fbf9f3 55%)}.hx h1,.h2{text-transform:uppercase;font-weight:800;font-style:italic}.hx h1 em{display:block;color:#e30613;font-style:italic}
.h2 em{color:#e30613;font-style:italic}.dk .h2 em{color:#ffcc00}.hx .pic{border-bottom:8px solid #ffcc00;clip-path:polygon(0 0,100% 0,100% 92%,94% 100%,0 100%)}.hx .gl{border-radius:0 14px 0 0;border-left:5px solid #e30613}
.hd{background:#121110!important}.hd .nav a,.hd .burger{color:#fff}.kl .k b{color:#ffcc00}.sv .row div{border-top:5px solid #ffcc00}.so{border-top-color:#e30613}.nb b{color:#e30613}.mt img{box-shadow:0 0 0 3px #ffcc00}''')
S['bot'] = BOT('Frieda', 'deine Donat-Lotsin', 'der Fahrschule Sascha Donat', S, ['B', 'BF17', 'BE', 'A', 'A2', 'A1', 'AM', 'Mofa'],
    {'schnell': 'Theorie dienstags und donnerstags in Jever, montags und mittwochs in Schortens.', 'ruhe': 'Ruhige und gut gelaunte Fahrlehrer mit zusammen über 80 Jahren Erfahrung.', 'flex': 'Wir holen dich zum Fahren von Zuhause oder der Schule ab.', 'angst': 'Schnupperstunden sind jederzeit möglich.'},
    qa=[('finanz|raten|geld', 'Über „Starthilfe“ kannst du deinen Führerschein finanzieren. Wir beraten dich gerne.'), ('erste hilfe', 'Den Erste-Hilfe-Kurs kannst du direkt bei uns in der Fahrschule machen.'), ('friedeburg', 'Unser neuer Standort ist an der Friedeburger Hauptstraße 99.')],
    tour=[('#friedeburg', 'Neu in Friedeburg.'), ('#klassen', 'Die Klassen.'), ('#extras', 'Was wir dir bieten.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'donat/img/'
S['img'] = {'logo.png': (B + '003.png', 700, 'alphacrop'), 'h-team.jpg': (B + '005.jpg', 1600), 'p-laden.jpg': (B + '013.jpg', 1300),
    'f-golf.jpg': (B + '021.jpg', 1400), 'f-moto1.jpg': (B + '022.jpg', 1400), 'f-moto2.jpg': (B + '024.jpg', 1400), 'f-roller.jpg': (B + '025.png', 1400, '#ffffff'), 'f-anh.jpg': (B + '023.jpg', 1400),
    't1.jpg': (B + '019.jpg', 0), 't2.jpg': (B + '015.jpg', 0)}
S['body'] = b_donat
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschule_sascha_donat/')]

# ───────────── 4 · Fahrerschmiede Hildesheim ─────────────
def b_schmiede(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-audi.jpg', pos='50% 60%', quick=['auto', 'moto', 'anh', 'lkw', 'trak'],
        ey='Fahrerschmiede Hildesheim · Fahrschule aller Klassen',
        h1='Hier wird <em>geschmiedet.</em>',
        sub='Vom Roller bis zum Bus: alle Fahrerlaubnisklassen, auch als Intensivkurs. Keine Wartezeit auf Fahrstunden, eigener Übungsplatz und moderne Schulungsräume in der Schuhstraße.',
        g1=('Alle Klassen', 'auch als Intensivkurs'), g2=('Eigener', 'Übungsplatz')))
        + video('film', 'Unser Film', 'Die Fahrerschmiede <em>in 70 Sekunden.</em>', 'Schulungsräume, Übungsplatz, Lkw und Team: ein Rundgang durch die Fahrerschmiede.', 'film.mp4', 'film.jpg', 'dk')
        + klassen('klassen', 'Fahrerlaubnisklassen', 'Wähle <em>deine Klasse.</em>', 'Tipp auf eine Klasse, dann prüft Schmiedi mit dir in 30 Sekunden, ob sie passt.', [
            ('B · B197', 'Auto', 'Schaltung oder Automatik, begleitet ab 17.', 'ab 17', 'auto'),
            ('BE · B96', 'Anhänger', 'Den BE-Führerschein gibt es bei uns auch an nur einem Tag.', 'ab 17', 'anh'),
            ('AM · A1 · A2 · A', 'Motorrad', 'Vom Roller bis zur offenen Maschine.', 'ab 15', 'moto'),
            ('C1 · C · CE', 'Lkw', 'Mit eigenem Lkw-Übungsplatz an der Münchewiese.', 'ab 18', 'lkw'),
            ('D1 · D', 'Bus', 'Personenbeförderung, auch über Förderung.', 'ab 21', 'lkw'),
            ('L · T', 'Landwirtschaft', 'Für Zugmaschinen und Arbeitsmaschinen.', 'ab 16', 'trak')], '')
        + promo('foerderung', 'p-lkw.jpg', 'Zertifiziert nach AZAV', 'Lkw- und Bus-Führerschein <em>über 100 % Förderung.</em>',
                'Du bist in einer Umschulung oder hast vom Arbeitsamt einen Bildungsgutschein bekommen? Wir sind zertifizierter Maßnahmenträger nach AZAV und führen fortlaufend Ausbildungen im Rahmen der beruflichen Weiterbildung durch.',
                ['Bildungsgutschein bei uns einlösen', 'Trägerzulassung gemäß AZAV, DEKRA-geprüft', 'Schnell, kompetent und zuverlässig zum Führerschein'], 'Förderung anfragen', 'dk')
        + story('platz', 'Unser Übungsplatz', 'Rangieren? <em>Können wir. Mit Platz.</em>', [
            'Bei uns wird nicht irgendwo im Gewerbegebiet oder zwischen parkenden Autos geübt. An der Münchewiese 26 haben wir unseren eigenen Übungsplatz, dort findet auch die klassenspezifische Theorie für Lkw, L und T statt.',
            'Anmeldung und Theorie für alle anderen Klassen gibt es in der Schuhstraße 29, in hellen Räumen mit interaktivem Smartboard.'],
            'u-platz.jpg', cap='Auf dem Übungsplatz an der Münchewiese', tl=[('Mo – Fr', 'Theorie 18:00 – 19:30'), ('2', 'Standorte in Hildesheim'), ('1 Tag', 'zum BE-Führerschein')])
        + svc('bkf', 'Aus- &amp; Weiterbildung', 'BKF-Module <em>als Tageskurs.</em>', 'Pflicht für alle Berufskraftfahrer: 35 Stunden alle fünf Jahre. Anmeldeschluss ist zwei Tage vor dem Termin.', [
            ('Modul 2 · 05.12.26', 'Kontrollgeräte und Sozialvorschriften'), ('Modul 1 · 09.01.27', 'ECO-Fahren'),
            ('Modul 3 · 06.03.27', 'Sicherheit im Fokus'), ('Modul 4 · 03.04.27', 'Der Kunde im Mittelpunkt'),
            ('Modul 5 · 22.05.27', 'Ladungssicherung optimieren'), ('MPU-Vorbereitung', 'Professionelle Begleitung, damit du deine Fahrerlaubnis zurückbekommst.')], 'alt')
        + gallery('einblicke', 'Einblicke', 'Moderne Räume, <em>starke Fahrzeuge.</em>', [
            ('g1.jpg', '', '50% 40%'), ('g2.jpg', '', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 40%'), ('g5.jpg', '', '50% 50%')])
        + standorte('standorte', 'So findest du uns', 'Zweimal <em>in Hildesheim.</em>', '', [
            ('Schuhstraße 29', 'Anmeldung und Theorieunterricht', 'Mo – Do 10:00 – 18:00 · Fr 15:00 – 18:00', 'Schuhstraße 29, 31134 Hildesheim'),
            ('Münchewiese 26', 'Übungsplatz und Theorie Lkw / L / T', 'Theorie montags 18:00 – 19:30', 'Münchewiese 26, 31137 Hildesheim')])
        + contact(s) + footer(s))

S = SITES['schmiede'] = site(
    slug='fahrerschmiede-hildesheim', firma='Fahrerschmiede Hildesheim', web='fahrerschmiede-hildesheim.de', fonts='r14mam', du=True, runde=RUNDE,
    title='Fahrerschmiede Hildesheim – Fahrschule aller Klassen', desc='Fahrerschmiede Hildesheim: Fahrschule aller Klassen, Intensivkurse, eigener Übungsplatz, Lkw- und Bus-Führerschein über Förderung, BKF-Module, MPU.',
    tel='05121 1775566', tel_i='+4951211775566', mail='info@fahrerschmiede-hildesheim.de', adresse='Schuhstraße 29, 31134 Hildesheim', google=None,
    logo_txt='<img src="img/logo.png" alt="" style="height:44px;width:auto"><span>Fahrerschmiede<small>Hildesheim</small></span>',
    cta='Jetzt anmelden', nav=[('Film', 'film'), ('Klassen', 'klassen'), ('Förderung', 'foerderung'), ('BKF', 'bkf'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '10:00 – 18:00'), ('Fr', '15:00 – 18:00')],
    form_lbl='Anliegen', form_opts=['Klasse B / B197', 'Anhänger · BE / B96', 'Motorrad · AM / A1 / A2 / A', 'Lkw · C1 / C / CE', 'Bus · D1 / D', 'L / T', 'Förderung / Bildungsgutschein', 'BKF-Modul', 'MPU-Vorbereitung'],
    form_h3='Online anmelden', form_p='Schick uns deine Daten. Wir melden uns und planen deinen Start.', form_btn='Anmeldung abschicken',
    kt_ey='Kontakt', kt_h2='Wir freuen uns <em>auf dich.</em>', kt_p='Ruf an, schreib uns oder komm zu den Bürozeiten in der Schuhstraße vorbei.',
    vars='--bg:#f5f7f4;--ink:#141714;--mute:#555d55;--p:#3daa35;--p-ink:#fff;--a:#3daa35;--a-ink:#fff;--dk:#111411;--s:#fff;--s2:#e6eee4;--fh:"Anton",system-ui,sans-serif;--fb:"Karla",system-ui,sans-serif;--r:0px;--r2:3px;--br:0px;--mq-bg:#111411;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#141714;--logo-h:44px;--ft-bg:#111411;--hx-r:0px;--hx-ar:16/10',
    css=BASE + '''
.lt-logo{display:inline-flex;align-items:center;gap:10px;font:400 22px/1 var(--fh);text-transform:uppercase;letter-spacing:.03em}.lt-logo small{display:block;font:700 11px var(--fb);letter-spacing:.3em;color:#3daa35;margin-top:4px}.ft .lt-logo{color:#fff}
.hx{background:linear-gradient(135deg,#eef4ec,#f5f7f4 60%)}.hx h1,.h2{text-transform:uppercase;font-weight:400;letter-spacing:.01em}.hx h1 em,.h2 em{display:inline;font-style:normal;color:#3daa35}.hx h1 em{display:block}.dk .h2 em{color:#7fdc6f}
.hx .pic{clip-path:polygon(6% 0,100% 0,100% 100%,0 100%,0 8%)}.hx .gl{border-radius:0 14px 0 0;border-left:5px solid #3daa35}.kl .k b{color:#3daa35}.sv .row div{border-top:5px solid #3daa35}''')
S['bot'] = BOT('Schmiedi', 'deine Schmiede-Lotsin', 'der Fahrerschmiede', S, ['B', 'B197', 'BE', 'B96', 'A', 'A2', 'A1', 'AM', 'C', 'CE', 'D', 'L', 'T'],
    {'schnell': 'Alle Klassen auch als Intensivkurs, BE sogar an einem Tag.', 'ruhe': 'Eigener Übungsplatz: kein Üben zwischen parkenden Autos.', 'flex': 'Keine Wartezeit auf Fahrstunden.', 'angst': 'Theorie in hellen Räumen mit interaktivem Smartboard.'},
    qa=[('förder|bildungsgutschein|arbeitsamt|jobcenter', 'Wir sind AZAV-zertifiziert: Lkw- und Bus-Führerschein sind über einen Bildungsgutschein bis zu 100 % förderbar.'), ('bkf|modul', 'BKF-Module bieten wir als Tageskurs an, z. B. Modul 1 am 09.01.27.'), ('mpu', 'Wir begleiten dich professionell bei der MPU-Vorbereitung.')],
    tour=[('#film', 'Unser Film.'), ('#klassen', 'Alle Klassen.'), ('#foerderung', '100 % Förderung.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'schmiede/img/'; V = '/home/claude/r38raw/schmiede/'
S['img'] = {'logo.png': (B + '001.png', 200), 'h-audi.jpg': (B + '022.jpg', 1600), 'film.mp4': (V + 'film-s.mp4', 0), 'film.jpg': (V + 'poster12.jpg', 0),
    'p-lkw.jpg': (V + 'v50.jpg', 0), 'u-platz.jpg': (V + 'v30.jpg', 0),
    'g1.jpg': (V + 'v25.jpg', 0, (0, 0, 1, .86)), 'g2.jpg': (B + '012.jpg', 0), 'g3.jpg': (V + 'v45.jpg', 0), 'g4.jpg': (V + 'v64.jpg', 0, (0, 0, 1, .82)), 'g5.jpg': (V + 'fr10.jpg', 0)}
S['body'] = b_schmiede
S['social'] = [('Instagram', 'https://www.instagram.com/fahrerschmiede_hildesheim/')]

# ───────────── 5 · KT-Fahrschule, Wilhelmshaven ─────────────
def b_kt(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-cupra.jpg', pos='50% 55%', quick=['auto', 'moto', 'anh'],
        ey='KT-Fahrschule · Karsten Thiel · Wilhelmshaven',
        h1='Führerschein machen, <em>so einfach, so schnell, so gut.</em>',
        sub='Theorie in nur 7 Werktagen mit FUN LEARN, moderne Cupra, Tesla und Honda und ein Team, bei dem Schimpfen nicht dazugehört. Bismarckstraße 241.',
        g1=('7 Werktage', 'Theorie mit FUN LEARN'), g2=('Tesla', 'Ausbildung auf E-Auto')))
        + marquee(['FUN LEARN', 'B · BF17 · B197', 'BE · B96', 'B196', 'A · A2 · A1', 'ASF-Seminar', 'Auffrischungsstunden', 'Ausbildung auf Tesla'], 'hm')
        + promo('funlearn', 'p-studio.jpg', 'Nur bei uns', 'FUN LEARN: <em>Theorie in 7 Werktagen.</em>',
                'Der mit Abstand coolste Theorieunterricht: Schluss mit stumpfem Frontalunterricht. Eine Mischung aus Spiel, Spaß und Lernen mit speziell entwickelten Lernmaterialien. Nach 7 Tagen Blockunterricht bist du bestens für deine Prüfung vorbereitet.',
                ['Nächste Kurse: 18.01.2027 (7 freie Plätze) und 15.02.2027', 'Kurs am 14.12.2026 bereits ausgebucht', 'Kostenlose Theorie-Schnupperstunde möglich'], 'Platz sichern')
        + klassen('klassen', 'Ausbildungsklassen', 'Bei uns findet <em>jeder seine Klasse.</em>', 'Tipp auf eine Klasse, dann prüft Kati mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Im Cupra Formentor oder VW Passat.', 'ab 17', 'auto'),
            ('B197', 'Automatik', 'Im Formentor Automatik oder im Tesla Model Y.', 'ab 17', 'auto'),
            ('BE · B96', 'Anhänger', 'B96 ganz ohne Prüfung, durch eine 7-stündige Schulung.', 'ab 17', 'anh'),
            ('A · A2 · A1', 'Motorrad', 'Auf Honda CB650R, CB500F und CB125R.', 'ab 16', 'moto'),
            ('B196', '125er ohne Prüfung', 'Motorradfahren mit dem Autoführerschein, ab 25 Jahren.', 'ab 25', 'moto')], 'dk')
        + flotte('fahrzeuge', 'Unsere Fahrzeuge', 'Jede Fahrstunde <em>ein Erlebnis.</em>', 'Schwarz mit Lime: unsere Flotte erkennt man in ganz Wilhelmshaven.', [
            ('f-cupra.jpg', 'Cupra Formentor', 'Klassen B, BE · Schaltung &amp; Automatik', '50% 60%'), ('f-passat.jpg', 'VW Passat', 'Klassen B, BE', '50% 60%'),
            ('f-tesla.jpg', 'Tesla Model Y', 'Automatik · Elektro', '50% 55%'), ('f-honda.jpg', 'Honda CB-Reihe', 'CB650R · CB500F · CB125R', '50% 60%'),
            ('f-hafen.jpg', 'Am Wasser', 'Unterwegs in Wilhelmshaven', '50% 60%')])
        + mini_team('team', 'Unser Team', 'Keine Oberlehrer. <em>Menschen.</em>', 'Bei uns musst du keine Angst vor Fehlern haben. Wir lieben unseren Job und möchten dir Freude am Fahren vermitteln.', [
            ('t1.jpg', 'Karsten Thiel', 'Fahrschulinhaber', '50% 25%'), ('t2.jpg', 'Anna Thiel', 'Büro', '50% 25%'),
            ('t3.jpg', 'Gordon Palmer', 'Fahrlehrer B / BE', '50% 25%'), ('t4.jpg', 'Patrick Berthold', 'Fahrlehrer B / BE', '50% 25%'),
            ('t5.jpg', 'René Haak', 'Fahrlehrer B / BE / A', '50% 25%'), ('t6.jpg', 'Marvin Klewin', 'Fahrlehreranwärter B', '50% 25%')], 'alt')
        + stimmen('stimmen', 'Kundenstimmen', 'Hör auf <em>unsere Fahrschüler.</em>', [
            ('Ich kann die KT-Fahrschule zu 1000 % weiterempfehlen. Die Theoriestunden sind super lustig gestaltet, sodass man alles sehr schnell versteht. Patrick hat mir mit seiner Art sehr viel Angst genommen.', 'Sara Steinfatt', 'Fahrschülerin'),
            ('Eine wirklich sehr seriöse und freundliche Fahrschule! Gordon hat mir einen sehr effizienten Crashkurs gegeben, und Karsten ist extra am Wochenende hergekommen, weil eine Unterschrift fehlte.', 'Ella Seidel', 'aus Wilhelmshaven')],
            'Gekürzt von der Kundenstimmen-Seite der KT-Fahrschule.')
        + svc('specials', 'KT Specials', 'Auch nach <em>dem Führerschein.</em>', 'Wir beraten dich kostenlos und unverbindlich, komm einfach auf einen Kaffee vorbei.', [
            ('ASF-Seminar', 'Aufbauseminar für Fahranfänger, wenn die Behörde es in der Probezeit anordnet.'),
            ('Auffrischungsstunden', 'Ohne Vertragsbindung, auch mit eigenem Auto, Motorrad oder Anhänger.'),
            ('Fahrschulwechsel', 'Du willst wechseln? Wir helfen dir dabei.'),
            ('Beratungstermin', 'Nur nach Vereinbarung, damit wir uns Zeit für dich nehmen.')])
        + contact(s) + footer(s))

S = SITES['kt'] = site(
    slug='kt-fahrschule-wilhelmshaven', firma='KT-Fahrschule', web='kt-fahrschule.de', fonts='r14sch', du=True, runde=RUNDE,
    title='KT-Fahrschule – Wilhelmshaven', desc='KT-Fahrschule in Wilhelmshaven: Theorie in 7 Werktagen mit FUN LEARN, Ausbildung auf Cupra, Tesla und Honda, B96, B196, ASF.',
    tel='04421 7550382', tel_i='+4944217550382', mail='info@kt-fahrschule.de', adresse='Bismarckstraße 241, 26382 Wilhelmshaven', google=None,
    logo='logo.png',
    cta='Beratung vereinbaren', nav=[('FUN LEARN', 'funlearn'), ('Klassen', 'klassen'), ('Fahrzeuge', 'fahrzeuge'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Beratung', 'nur nach Vereinbarung'), ('Mobil', '0176 32132632')],
    form_lbl='Anliegen', form_opts=['Klasse B / BF17', 'Automatik · B197', 'Anhänger · BE / B96', 'Motorrad · A / A2 / A1', 'B196', 'FUN LEARN Theoriekurs', 'ASF-Seminar', 'Auffrischungsstunden', 'Fahrschulwechsel'],
    form_h3='Beratungstermin vereinbaren', form_p='Schick uns deine Daten. Wir melden uns und erstellen dir dein persönliches Infopaket.', form_btn='Termin anfragen',
    kt_ey='Kontakt', kt_h2='Bismarckstraße 241, <em>Wilhelmshaven.</em>', kt_p='Komm doch einfach zu einem unverbindlichen Gespräch vorbei. Unser freundliches Team ist gerne persönlich für dich da.',
    vars='--bg:#f6f7f2;--ink:#141512;--mute:#565a50;--p:#141512;--p-ink:#c4d600;--a:#c4d600;--a-ink:#141512;--dk:#141512;--s:#fff;--s2:#eef1e2;--fh:"Poppins",system-ui,sans-serif;--fb:"Poppins",system-ui,sans-serif;--r:0px;--r2:4px;--br:0px;--mq-bg:#c4d600;--mq-ink:#141512;--hd-bg:rgba(255,255,255,.97);--hd-ink:#141512;--logo-h:48px;--ft-bg:#141512;--hx-r:0px;--hx-ar:4/5',
    css=BASE + '''
.hx{background:linear-gradient(115deg,#c4d600 0%,#c4d600 46%,#f6f7f2 46.2%)}.hx h1{font-weight:800;line-height:1.05}.hx h1 em{display:block;font-style:normal;font-size:.62em;font-weight:700;margin-top:10px}
.hx .pic{max-width:430px;justify-self:end;box-shadow:16px 16px 0 #141512}.hx .btn-a{background:#141512!important;color:#c4d600!important}.hx .gl{border-radius:0 14px 0 0;border-left:5px solid #c4d600}
.h2{font-weight:800}.h2 em{font-style:normal;color:#8ea000}.dk .h2 em{color:#c4d600}.kl .k b{color:#c4d600}.sv .row div{border-top:5px solid #c4d600}.vz{border-left-color:#c4d600}.mt img{box-shadow:0 0 0 3px #c4d600}
.ft .logo img,.ft img{background:#fff;padding:6px 10px}@media(max-width:820px){.hx{background:linear-gradient(180deg,#c4d600 0,#c4d600 55%,#f6f7f2 55.2%)}.hx .pic{justify-self:stretch;max-width:none}}''')
S['bot'] = BOT('Kati', 'deine KT-Lotsin', 'der KT-Fahrschule', S, ['B', 'BF17', 'B197', 'BE', 'B96', 'B196', 'A', 'A2', 'A1'],
    {'schnell': 'Mit FUN LEARN hast du die Theorie in 7 Werktagen.', 'ruhe': 'Schimpfen gehört bei uns nicht dazu.', 'flex': 'Schaltung, Automatik oder Tesla: du hast die Wahl.', 'angst': 'Unsere Fahrlehrer nehmen dir die Angst, sagen unsere Fahrschüler.'},
    qa=[('fun learn|theorie|7', 'FUN LEARN: Theorie für Klasse B in 7 Werktagen Blockunterricht. Nächster freier Kurs ab 18.01.2027.'), ('tesla|elektro', 'Du kannst bei uns auf dem Tesla Model Y lernen (Automatik).'), ('preis|kosten', 'Die Kosten hängen von deiner Klasse und deinen Fahrstunden ab. Wir erstellen dir gerne ein persönliches Infopaket.')],
    tour=[('#funlearn', 'FUN LEARN.'), ('#klassen', 'Die Klassen.'), ('#fahrzeuge', 'Unsere Flotte.'), ('#kontakt', 'Hier vereinbarst du deinen Termin.')], du=True)
B = 'kt/img/'
S['img'] = {'logo.png': (B + '001.png', 500), 'h-cupra.jpg': (B + '024.png', 1200), 'p-studio.jpg': ('kt/big/022.jpeg', 1300),
    'f-cupra.jpg': ('kt/big/033.jpeg', 1200), 'f-passat.jpg': (B + '030.jpeg', 1400), 'f-tesla.jpg': (B + '042.jpeg', 1400), 'f-honda.jpg': (B + '046.jpeg', 1400), 'f-hafen.jpg': (B + '040.jpeg', 1600),
    't1.jpg': (B + '015.jpeg', 0), 't2.jpg': (B + '014.jpeg', 0), 't3.jpg': (B + '016.jpeg', 0), 't4.jpg': (B + '017.jpeg', 0), 't5.jpg': (B + '019.png', 1000), 't6.jpg': (B + '020.jpeg', 1000)}
S['body'] = b_kt
S['social'] = [('Instagram', 'https://www.instagram.com/ktfahrschule/')]
