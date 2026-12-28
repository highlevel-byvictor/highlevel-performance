"""Akquise-Agent 28.12.2026 (Montag, Fahrschulen): 5 Fahrschulen in NRW/Niedersachsen mit aktivem Instagram und schwacher Website.
Texte, Leistungen, Bilder stammen von den Originalseiten. Keine erfundenen Preise, Zahlen oder Stimmen.
Google-Sterne werden nicht gezeigt (nicht geprüft). Namen unter Teamfotos nur, wo die Reihenfolge auf der Originalseite eindeutig ist."""
from common import *
from sites_a import BASE, mini_team, standorte
SITES = {}
RUNDE = 'Akquise DM 28.12.2026'

def I(key, stem): return f'{key}/img/hd_{stem}'

# ───────────── 1 · Fahrschule Only 4 You, Krefeld ─────────────
def b_o4y(s):
    return (hd(s, True) + hero_x(s, dict(
        img='h-auto.jpg', pos='50% 50%', quick=['auto', 'anh'],
        ey='Fahrschule Only 4 You · Uerdinger Straße 279 · Krefeld',
        h1='Sicher. Bewusst. <em>Clever.</em>',
        sub='Deine Fahrlehrerin Sandra begleitet dich persönlich zum Führerschein Klasse B und BE: mit eigenem Fahrsimulator, modernem Theorieunterricht und einem Plan, der zu dir passt.',
        g1=('10+ Jahre', 'Erfahrung als Fahrlehrerin'), g2=('Simulator', 'im Grundbetrag enthalten')))
        + marquee(['Klasse B', 'BF17', 'B197', 'B78 Automatik', 'Klasse BE', 'Fahrsimulator', 'Theorie Mo – Do', 'Persönliche Beratung'], 'hm')
        + eltern('simulator', 'u-sim.jpg', 'Dein Vorteil', 'Erst am Simulator, <em>dann auf die Straße.</em>',
                 'Nutze meinen Fahrsimulator, um anfängliche Angst oder Unsicherheit abzubauen. Du übst Fahrzeugbedienung und schwierige Situationen, die wir in Krefeld vielleicht gar nicht vorfinden, und auch bestimmte Witterungsverhältnisse, in einem sicheren Umfeld.',
                 ['Simulatorausbildung im Grundbetrag enthalten, in der Regel sechs Stunden', 'Weitere 6 Stunden optional hinzubuchbar', 'Eine Simulatorstunde dauert 45 Minuten'], 'Simulator kennenlernen', 'alt')
        + promo('beratung', 'p-sandra.jpg', 'Only 4 You', 'Jeder Fahrschüler <em>ist einzigartig.</em>',
                'Deshalb gibt es bei mir persönliche Beratungsgespräche. Ich verstehe deine Bedürfnisse und erstelle einen Ausbildungsplan, der auf deine Stärken und Herausforderungen zugeschnitten ist.',
                ['Individuelle Betreuung, die sich in deinen Alltag integrieren lässt', 'Theorie und Praxis aufeinander abgestimmt', 'Freundliche Atmosphäre, Fragen sind jederzeit willkommen'], 'Beratung anfragen')
        + klassen('klassen', 'Fahrerlaubnis', 'Auto <em>oder Anhänger.</em>', 'Tipp auf eine Klasse, dann prüft Sandy mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Ausbildung und Prüfung auf dem Schaltwagen. Danach darfst du Schalter und Automatik fahren. Mit 17 im begleiteten Fahren.', 'ab 17', 'auto'),
            ('B197', 'Automatik + Schalten', 'Prüfung im Automatikfahrzeug, mindestens 10 Fahrstunden mit Schaltgetriebe. Danach darfst du beides fahren.', 'ab 17', 'auto'),
            ('B78', 'Nur Automatik', 'Ausbildung und Prüfung auf einem Automatikfahrzeug.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Mit Vorbesitz Klasse B: Anhänger über 750 kg bis 3.500 kg. Nur Fahrausbildung, keine Theorie.', 'ab 17', 'anh')], 'dk')
        + svc('theorie', 'Theorieunterricht', 'Lernen <em>mit Spaß.</em>', 'Montag bis Donnerstag, 18:00 bis 19:30 Uhr. Mit vielen Methoden und Medien, damit die Inhalte hängen bleiben.', [
            ('Flipchart &amp; Whiteboard', 'Themen lebendig und interaktiv präsentiert, du gestaltest den Unterricht aktiv mit.'),
            ('Modelle als Lernhilfe', 'Wichtige Konzepte werden sichtbar, so findest du dich in Verkehrssituationen leichter zurecht.'),
            ('Moderne Medien', 'Videos, Bilder, Apps und Online-Ressourcen für eine dynamische Lernumgebung.'),
            ('Prüfungsvorbereitung', 'Theorie und Praxis gut vorbereitet, damit du beide Prüfungen sicher schaffst.')])
        + gallery('fahrschule', 'Deine Fahrschule', 'Herzlich <em>willkommen.</em>', [('g-raum.jpg', 'w2', '50% 50%'), ('g-sim2.jpg', '', '50% 60%'), ('g-tafel.jpg', '', '50% 30%'), ('g-auto2.jpg', '', '50% 50%'), ('g-tuer.jpg', '', '50% 30%'), ('g-schild.jpg', 'w2', '50% 40%')], 'alt')
        + story('sandra', 'Über mich', 'Hey, ich bin deine <em>Fahrlehrerin Sandra.</em>', [
            'Die Fahrschule Only 4 You habe ich 2024 in Krefeld gegründet. Als Fahrlehrerin habe ich bereits mehr als 10 Jahre Berufserfahrung.',
            'Ich stehe mit Engagement, Freundlichkeit, Flexibilität und Motivation hinter meiner Firma. Jeder meiner Kunden soll mit äußerster Zufriedenheit seine Ausbildung zur Klasse B oder BE absolvieren.'],
            'u-sandra.jpg', cap='Sandra Brahlich-Christ, Inhaberin', tl=[('10+', 'Jahre Erfahrung als Fahrlehrerin'), ('2024', 'Gründung der Fahrschule Only 4 You'), ('B · BE', 'Ausbildung mit Simulator')])
        + contact(s) + footer(s))

S = SITES['o4y'] = site(
    slug='fahrschule-only4you-krefeld', firma='Fahrschule Only 4 You', web='fahrschuleonly4you.de', fonts='r9ffs', du=True, runde=RUNDE,
    title='Fahrschule Only 4 You Krefeld – Klasse B und BE mit Simulator', desc='Fahrschule Only 4 You in Krefeld: Führerschein Klasse B, BF17, B197 und BE bei Fahrlehrerin Sandra Brahlich-Christ, mit Fahrsimulator.',
    tel='02151 9750626', tel_i='+4921519750626', mail='info@fahrschuleonly4you.de', adresse='Uerdinger Str. 279, 47800 Krefeld', google=None,
    orte=['Krefeld', 'Krefeld-Bockum', 'Krefeld-Uerdingen'], branche='Fahrschule',
    logo='logo.png',
    cta='Jetzt anmelden', nav=[('Simulator', 'simulator'), ('Klassen', 'klassen'), ('Theorie', 'theorie'), ('Über mich', 'sandra'), ('Kontakt', 'kontakt')],
    hours=[('Büro Mo – Fr', '12:00 – 18:00'), ('Telefon &amp; Mail', '08:00 – 18:00'), ('Theorie Mo – Do', '18:00 – 19:30')],
    form_lbl='Führerschein', form_opts=['Klasse B', 'BF17', 'B197', 'B78 Automatik', 'Klasse BE', 'Simulator-Stunden', 'Beratungsgespräch'],
    form_h3='Online anmelden', form_p='Schick mir deine Daten. Ich melde mich und berate dich persönlich.', form_btn='Anmeldung abschicken',
    kt_ey='Kontakt', kt_h2='Komm vorbei <em>oder ruf an.</em>', kt_p='Du erreichst mich auch mobil unter 0151 42093125.',
    vars='--bg:#fbf7f7;--ink:#1d1d1f;--mute:#5f5a5c;--p:#d6202a;--p-ink:#fff;--a:#d6202a;--a-ink:#fff;--dk:#232022;--s:#fff;--s2:#f3e6e6;--fh:"Lexend",system-ui,sans-serif;--fb:"Nunito Sans",system-ui,sans-serif;--r:0px;--r2:14px;--br:0px;--mq-bg:#232022;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#1d1d1f;--logo-h:40px;--ft-bg:#232022;--hx-r:0px;--hx-ar:4/3',
    css=BASE + '''
.hx{background:linear-gradient(180deg,#fff 0%,#fbf7f7 100%)}.hx h1{font-weight:700;letter-spacing:-.02em}.hx h1 em,.h2 em{font-style:normal;color:#d6202a}.dk .h2 em{color:#ff6b70}
.hx .pic{border-radius:0 28px 0 28px;overflow:hidden}.hx .pic::after{content:"";position:absolute;left:0;right:0;bottom:0;height:10px;background:linear-gradient(90deg,#d6202a 0 70%,#232022 70%)}
.hx .gl{border-radius:0 14px 0 14px;border-left:5px solid #d6202a}.ft .logo img,.ft img{filter:brightness(0) invert(1)}''')
S['bot'] = BOT('Sandy', 'deine Only-4-You-Lotsin', 'der Fahrschule Only 4 You', S, ['B', 'B197', 'BE'],
    {'schnell': 'Simulator und gut abgestimmte Theorie bereiten dich so vor, dass du gut vorbereitet in die Prüfungen gehst.', 'ruhe': 'Am Simulator übst du in Ruhe, ohne Verkehr und ohne Druck.', 'flex': 'Theorie Montag bis Donnerstag, 18:00 bis 19:30 Uhr. Fahrstunden passend zu deinem Alltag.', 'angst': 'Der Simulator hilft genau dabei, anfängliche Angst und Unsicherheit abzubauen.'},
    qa=[('simulator|sim', 'Die Simulatorausbildung ist im Grundbetrag enthalten, in der Regel sechs Stunden à 45 Minuten. Weitere 6 Stunden kannst du optional dazubuchen.'), ('theorie', 'Theorie: Montag bis Donnerstag, 18:00 bis 19:30 Uhr.'), ('motorrad|roller', 'Sandra bildet in den Klassen B und BE aus. Motorrad gibt es hier nicht.')],
    tour=[('#simulator', 'Der Fahrsimulator.'), ('#klassen', 'Alle Klassen.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
K = 'only4you'
S['img'] = {'logo.png': (I(K, '146a50f9'), 640, 'trimalpha'), 'h-auto.jpg': (I(K, '515a3d57'), 1400), 'u-sim.jpg': (I(K, '573ce083'), 1300), 'p-sandra.jpg': (I(K, '9f63f290'), 1300),
    'u-sandra.jpg': (I(K, 'f763e507'), 1100), 'g-raum.jpg': (I(K, 'dd0d7c93'), 1200), 'g-auto2.jpg': (I(K, 'a2548918'), 1200), 'g-sim2.jpg': (I(K, 'fd75384c'), 1000),
    'g-schild.jpg': (I(K, '1b87953e'), 1200), 'g-tafel.jpg': (I(K, 'bd41385d'), 1000), 'g-tuer.jpg': (I(K, '167200bc'), 1200)}
S['body'] = b_o4y
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschule_only_4_you/')]

# ───────────── 2 · Fahrschule Fahrteam, Tönisvorst (St. Tönis) ─────────────
def b_ft(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-golf.jpg', pos='50% 60%', quick=['auto', 'anh'],
        ey='Fahrschule Fahrteam · Corneliusstraße 85 · St. Tönis',
        h1='Dein Weg. <em>Dein Team.</em>',
        sub='Individuelle und stressfreie Ausbildung in St. Tönis: Klasse B, BF17, B197, BE und B96. Fahrstunden nach deinem Zeitplan, morgens, mittags und abends.',
        g1=('Golf VII + VIII', 'Schalter und Automatik'), g2=('Di + Do', 'Theorie 18:30 – 20:00')))
        + marquee(['Fair', 'Flexibel', 'Freundlich', 'Fokussiert', 'Klasse B', 'BF17', 'B197', 'BE', 'B96'], 'hm')
        + facts([('Fair', 'Transparente Preise, keine versteckten Kosten.'), ('Flexibel', 'Fahrstunden nach deinem Zeitplan, morgens, mittags und abends.'), ('Freundlich', 'Geduldiger Fahrlehrer, entspannte Lernatmosphäre.'), ('Fokussiert', 'Individuelle Ausbildung, sicher zur Prüfung.')])
        + klassen('klassen', 'Führerschein-Klassen', 'Auto <em>und Anhänger.</em>', 'Tipp auf eine Klasse, dann prüft Flaggi mit dir in 30 Sekunden, ob sie passt.', [
            ('B', 'Auto', 'Autos bis 3.500 kg, bis zu 8 Sitzplätze zusätzlich zum Fahrer. Beinhaltet AM und L.', 'ab 18', 'auto'),
            ('BF17', 'Begleitetes Fahren', 'Antrag schon mit 16,5 Jahren möglich. Mit eingetragenen Begleitern ab 17 in den Straßenverkehr.', 'ab 17', 'auto'),
            ('B197', 'Automatik + Schalten', 'Prüfung auf Automatik, trotzdem Schaltwagen fahren. Die 10 Schaltstunden sind Teil der normalen Fahrstunden.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Anhänger bis 3.500 kg. Auch in Kombination mit Klasse B möglich. Keine Theorie notwendig.', 'ab 18', 'anh'),
            ('B96', 'Erweiterung', 'Auto + Anhänger bis 4.250 kg. Keine Prüfung notwendig, nur Fahrerschulung.', 'ab 18', 'anh')], 'dk')
        + ablauf('ablauf', 'Ablauf zum Führerschein', 'Schritt für Schritt <em>ans Ziel.</em>', 'Unser Büro hilft dir, die Unterlagen ordnungsgemäß zu sammeln.', [
            ('Anmeldung &amp; Antrag', 'Personalausweis oder Reisepass mitbringen, dazu Passfoto, Sehtest und Erste-Hilfe-Kurs. Danach startest du direkt mit der Theorie.'),
            ('Theorie', '12 x Grundstoff und 2 x klassenspezifisch. Prüfung beim TÜV Rheinland in Kempen oder Krefeld.'),
            ('Praxis', '5 x Überland, 4 x Autobahn, 3 x Nacht plus individuelle Übungsfahrten.'),
            ('Praktische Prüfung', 'Die Anmeldung läuft über uns, wir übernehmen die komplette Organisation.')])
        + eltern('fahrzeuge', 'f-golf8.jpg', 'Unsere Fahrzeuge', 'Schalter <em>oder Automatik.</em>',
                 'Du lernst auf dem VW Golf VII mit Schaltgetriebe oder dem VW Golf VIII mit Automatik. Mit B197 kombinierst du beides.',
                 ['VW Golf VII · Schalter', 'VW Golf VIII · Automatik', 'Theorie in unserer Lounge mit großem Bildschirm'], 'Probestunde anfragen', 'alt', rev=True)
        + mini_team('team', 'Dein Team', 'Das Fahrteam <em>in St. Tönis.</em>', 'Wir helfen dir bei jedem Anliegen rund um den Führerschein.', [
            ('t1.jpg', 'Fatih', 'Inhaber · Fahrlehrer Klasse B/BE', '50% 25%'), ('t2.jpg', 'Lara', 'Bürokraft', '50% 25%'), ('t3.jpg', 'Matilda', 'Ihre freundliche Ansprechpartnerin vor Ort', '50% 25%')])
        + story('raum', 'Theorie', 'Dienstags und donnerstags, <em>18:30 bis 20:00 Uhr.</em>', [
            'Du hast ein Thema verpasst? Kein Problem. Es finden auch außerplanmäßige Unterrichte statt, ihr werdet rechtzeitig informiert.',
            'Den aktuellen Theorie-Plan findest du hier auf der Seite und auf Instagram.'],
            'u-lounge.jpg', cap='Theorieraum der Fahrschule Fahrteam', cls='')
        + contact(s) + footer(s))

S = SITES['ft'] = site(
    slug='fahrschule-fahrteam-toenisvorst', firma='Fahrschule Fahrteam', web='fahrschule-fahrteam.de', fonts='r36me', du=True, runde=RUNDE,
    title='Fahrschule Fahrteam St. Tönis – Dein Weg. Dein Team.', desc='Fahrschule Fahrteam in Tönisvorst (St. Tönis): Klasse B, BF17, B197, BE und B96. Faire Preise, flexible Fahrstunden, Golf VII und VIII.',
    tel='02151 4534728', tel_i='+4921514534728', mail='info@fahrschule-fahrteam.de', adresse='Corneliusstr. 85, 47918 Tönisvorst', google=None,
    orte=['Tönisvorst', 'St. Tönis', 'Vorst', 'Krefeld', 'Kempen'], branche='Fahrschule',
    logo='logo.png',
    cta='Jetzt starten', nav=[('Klassen', 'klassen'), ('Ablauf', 'ablauf'), ('Fahrzeuge', 'fahrzeuge'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Büro Mo – Fr', '16:00 – 18:30'), ('Theorie Di &amp; Do', '18:30 – 20:00'), ('WhatsApp', '01575 1227548')],
    form_lbl='Führerschein', form_opts=['Klasse B', 'BF17', 'B197', 'Klasse BE', 'B96', 'Frage zur Ausbildung'],
    form_h3='Jetzt starten', form_p='Schick uns deine Daten. Wir melden uns und besprechen deinen Weg zum Führerschein.', form_btn='Anfrage senden',
    kt_ey='Kontakt', kt_h2='Dein Team <em>wartet auf dich.</em>', kt_p='Komm im Büro vorbei, ruf an oder schreib uns per WhatsApp an 01575 1227548.',
    vars='--bg:#f4f8f3;--ink:#0f1a12;--mute:#4e5b51;--p:#127a2e;--p-ink:#fff;--a:#7ac142;--a-ink:#0f1a12;--dk:#0d1f12;--s:#fff;--s2:#e2eedf;--fh:"Barlow Condensed",system-ui,sans-serif;--fb:"Barlow",system-ui,sans-serif;--r:0px;--r2:4px;--br:0px;--mq-bg:#127a2e;--mq-ink:#fff;--hd-bg:rgba(13,31,18,.97);--hd-ink:#fff;--logo-h:50px;--ft-bg:#0d1f12;--hx-r:0px;--hx-ar:4/5',
    css=BASE + '''
.hx{background:linear-gradient(135deg,#0d1f12 0%,#127a2e 100%);color:#fff}.hx h1,.hx .sub,.hx .ey{color:#fff}.hx .sub{opacity:.9}.hx h1{text-transform:uppercase;font-weight:800;font-style:italic}.hx h1 em{color:#a6e06b}
.hx .pic{clip-path:polygon(10% 0,100% 0,100% 100%,0 100%)}.hx .gl{border-radius:0 16px 0 0;border-left:5px solid #7ac142;color:var(--ink)}.hx .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}
.h2{text-transform:uppercase;font-weight:800}.h2 em{font-style:italic;color:var(--p)}.dk .h2 em{color:#a6e06b}
.mq{background-image:repeating-conic-gradient(#0f5c22 0 25%,#127a2e 0 50%);background-size:22px 22px}.mt img{border-radius:18px 0 18px 0}''')
S['bot'] = BOT('Flaggi', 'dein Fahrteam-Lotse', 'der Fahrschule Fahrteam', S, ['B', 'B197', 'BE', 'B96'],
    {'schnell': 'Nach der Anmeldung kannst du direkt mit der Theorie beginnen.', 'ruhe': 'Geduldiger Fahrlehrer, entspannte Lernatmosphäre.', 'flex': 'Fahrstunden nach deinem Zeitplan, morgens, mittags und abends.', 'angst': 'Wir bilden mit viel Geduld und Verständnis aus und nehmen uns für jeden die nötige Zeit.'},
    qa=[('theorie', 'Theorie: dienstags und donnerstags 18:30 bis 20:00 Uhr. Verpasste Themen werden in außerplanmäßigen Unterrichten nachgeholt.'), ('bf17|17', 'BF17: Antrag schon mit 16,5 Jahren möglich. Begleiter müssen mindestens 30 sein und seit 5 Jahren Klasse B haben.'), ('prüfung|tüv', 'Theorieprüfung beim TÜV Rheinland in Kempen (Mo 13:30–15:30) oder Krefeld (Mo 8–11, Mi 13:30–15:30). Die Praxisprüfung organisieren wir.')],
    tour=[('#klassen', 'Alle Klassen.'), ('#ablauf', 'Dein Weg zum Führerschein.'), ('#kontakt', 'Hier startest du.')], du=True)
K = 'fahrteam'
S['img'] = {'logo.png': (I(K, '9774fa70'), 600), 'h-golf.jpg': (I(K, 'f79fb6ba'), 1100), 'f-golf8.jpg': (I(K, '879072cc'), 1100), 'u-lounge.jpg': (I(K, '4af74fe0'), 1300),
    't1.jpg': (I(K, '6d875453'), 600), 't2.jpg': (I(K, 'd31c2a30'), 600), 't3.jpg': (I(K, '82f6383f'), 600)}
S['body'] = b_ft
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschule_fahrteam/')]

# ───────────── 3 · Eric's Fahrschule, Aachen ─────────────
def b_eric(s):
    return (hd(s, True) + hero_x(s, dict(
        img='h-bike.jpg', pos='50% 55%', quick=['auto', 'moto', 'roller', 'anh'],
        ey="Eric's Fahrschule · Seilgraben 31 · Aachen",
        h1='Früh anfangen, <em>später durchstarten.</em>',
        sub='Auto, Motorrad und Roller im Herzen von Aachen: Klassen B, BE, AM, A1, A2 und A, dazu B196 und B197. Motorradausbildung Bike to Bike, bei jedem Wetter.',
        g1=('4 x pro Woche', 'Theorieunterricht'), g2=('Bike to Bike', 'Fahrlehrer fährt mit')))
        + marquee(['Klasse B', 'BE', 'B197', 'B78', 'AM', 'A1', 'A2', 'A', 'B196', 'Aufbauseminare', '5 Minuten vom Bushof'], 'hm')
        + promo('motorrad', 'p-bike.jpg', 'Motorrad', 'Die Saison ist vorbei? <em>Nicht bei uns.</em>',
                'Warum nicht jetzt schon mit der Theorie starten, alles gemütlich abhaken und dann pünktlich zum Saisonbeginn direkt ins Fahrstunden-Abenteuer springen? So sitzt du nächstes Jahr nicht am Straßenrand, sondern fährst selber los.',
                ['Alle Zweiradklassen: AM, A1, A2 und A', 'KTM Duke 125, KTM Duke 390 und BMW F900R', 'Begleitung Bike to Bike auf der BMW M1000R'], 'Jetzt voranmelden')
        + klassen('klassen', 'Führerscheinklassen', 'Auf zwei <em>oder vier Rädern.</em>', 'Tipp auf eine Klasse, dann prüft Eddi mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BE', 'Auto &amp; Anhänger', 'Auf dem VW Golf VIII mit Schaltung oder elektrisch auf dem VW ID.4 GTX und ID.7 GTX.', 'ab 17', 'auto'),
            ('B197 · B78', 'Automatik', 'Prüfung im Automatik-Elektroauto, mit B197 darfst du trotzdem Schaltwagen fahren.', 'ab 17', 'auto'),
            ('A1 · B196', 'Leichtkraftrad', 'Auf der KTM Duke 125. B196 als Zusatz zum Autoführerschein.', '125 cm³', 'moto'),
            ('A2', 'Mittelklasse', 'Auf der KTM Duke 390 mit 45 PS.', 'ab 18', 'moto'),
            ('A', 'Offen', 'Auf der BMW F900R mit 105 PS.', 'offen', 'moto'),
            ('AM', 'Roller', 'Mit dem Roller in den Straßenverkehr.', 'ab 15', 'roller')], 'dk')
        + flotte('fahrzeuge', 'Ausbildungsfahrzeuge', 'Modern, <em>elektrisch, sportlich.</em>', 'Der Fahrlehrer begleitet dich in der Motorradausbildung Bike to Bike, ob Sonne, Regen oder Wind.', [
            ('f-id7.jpg', 'VW ID.7 GTX', 'Klassen B, BE · B197/B78', '50% 60%'), ('f-id4.jpg', 'VW ID.4 GTX', 'Klasse B · B197/B78', '50% 60%'),
            ('f-golf.jpg', 'VW Golf VIII', 'Schaltwagen · B, BE, B197', '50% 60%'), ('f-bmw.jpg', 'BMW F900R', 'Klasse A', '50% 60%'),
            ('f-ktm.jpg', 'KTM Duke 390', 'Klasse A2', '50% 60%'), ('f-roller.jpg', 'Roller', 'Klasse AM', '50% 60%'), ('f-anh.jpg', 'Anhänger', 'Klasse BE', '50% 60%')])
        + mini_team('team', 'Über uns', 'Mit vollem Herzen <em>Fahrlehrer.</em>', 'Seit 2013 ist Eric Fahrlehrer. Er liebt es, Menschen auf ihrem Weg zu begleiten und sie sicher und entspannt mit einem Lächeln ans Ziel zu bringen.', [
            ('t1.jpg', 'Eric', 'Fahrlehrer · Inhaber', '50% 30%'), ('t2.jpg', 'Vanessa', 'Innendienst · über zehn Jahre Erfahrung im Kundenservice', '50% 30%')], 'alt')
        + svc('seminare', 'Aufbauseminare', 'In der Probezeit <em>auffällig geworden?</em>', 'In unserer Fahrschule finden regelmäßig Aufbauseminare für Fahranfänger statt.', [
            ('Wann musst du hin?', 'Wenn das Kraftfahrt-Bundesamt in der Probezeit ein A-Delikt oder das zweite B-Delikt registriert hat.'),
            ('Ablauf', 'Vier Sitzungen à 135 Minuten und eine Beobachtungsfahrt von rund 30 Minuten.'),
            ('Nächster Termin', 'Neue Termine erfährst du direkt bei uns, per Mail oder Telefon.')])
        + story('raeume', 'Deine Fahrschule', 'Mitten in Aachen, <em>gut erreichbar.</em>', [
            'Direkt vor der Fahrschule hält der Bus, vom Bushof Aachen sind es keine 5 Minuten zu Fuß.',
            'Theorie gibt es viermal pro Woche: Montag, Mittwoch und Donnerstag 18:30 bis 20:00 Uhr, Freitag 10:00 bis 11:30 Uhr.'],
            'u-raum.jpg', cap="Empfang und Schulungsraum von Eric's Fahrschule")
        + contact(s) + footer(s))

S = SITES['eric'] = site(
    slug='erics-fahrschule-aachen', firma="Eric's Fahrschule", web='ericsfahrschule.de', fonts='r31no', du=True, runde=RUNDE,
    title="Eric's Fahrschule Aachen – Auto, Motorrad und Roller", desc="Eric's Fahrschule am Seilgraben in Aachen: Klassen B, BE, B197, AM, A1, A2, A und B196, Elektro-Fahrschulwagen und Aufbauseminare.",
    tel='0241 94303500', tel_i='+4924194303500', mail='info@ericsfahrschule.de', adresse='Seilgraben 31, 52062 Aachen', google=None,
    orte=['Aachen', 'Aachen-Mitte', 'Würselen'], branche='Fahrschule',
    logo='logo.png',
    cta='Jetzt voranmelden', nav=[('Motorrad', 'motorrad'), ('Klassen', 'klassen'), ('Fahrzeuge', 'fahrzeuge'), ('Team', 'team'), ('Seminare', 'seminare'), ('Kontakt', 'kontakt')],
    hours=[('Theorie Mo, Mi, Do', '18:30 – 20:00'), ('Theorie Fr', '10:00 – 11:30'), ('Anmeldung', 'telefonisch und vor Ort')],
    form_lbl='Führerschein', form_opts=['Klasse B / BE', 'B197 / B78', 'Motorrad A1 / A2 / A', 'B196', 'Roller AM', 'Aufbauseminar', 'Frage zur Ausbildung'],
    form_h3='Jetzt voranmelden', form_p='Spar dir Zeit bei der Anmeldung: Schick uns deine Daten, wir melden uns.', form_btn='Voranmeldung senden',
    kt_ey='Kontakt', kt_h2='Bereit für <em>deine Ausbildung?</em>', kt_p='Ruf an, schreib uns oder komm am Seilgraben vorbei.',
    vars='--bg:#f6f6f6;--ink:#121212;--mute:#575757;--p:#e30613;--p-ink:#fff;--a:#e30613;--a-ink:#fff;--dk:#121212;--s:#fff;--s2:#ececec;--fh:"Oswald",system-ui,sans-serif;--fb:"Source Sans 3",system-ui,sans-serif;--r:0px;--r2:3px;--br:0px;--mq-bg:#e30613;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#121212;--logo-h:58px;--ft-bg:#121212;--hx-r:0px;--hx-ar:4/5',
    css=BASE + '''
.hx{background:#121212;color:#fff}.hx h1,.hx .sub,.hx .ey{color:#fff}.hx .sub{opacity:.88}.hx h1{text-transform:uppercase;font-weight:600;line-height:1}.hx h1 em{font-style:normal;color:#ff2a35}
.hx .pic{border-radius:0 0 0 36px;overflow:hidden;border-bottom:6px solid #e30613}.hx .gl{border-radius:0 12px 0 12px;border-left:5px solid #e30613;color:var(--ink)}.hx .btn-o{color:#fff;border-color:rgba(255,255,255,.55)}
.h2{text-transform:uppercase;font-weight:600}.h2 em{font-style:normal;color:var(--p)}.dk .h2 em{color:#ff4a52}.mt img{border-radius:0 22px 0 22px}.ft .logo img,.ft img{background:#fff;border-radius:50%;padding:4px}''')
S['bot'] = BOT('Eddi', "dein Eric's-Lotse", "von Eric's Fahrschule", S, ['AM', 'A1', 'A2', 'A', 'B', 'B197', 'BE'],
    {'schnell': 'Theorie viermal pro Woche, so kommst du zügig durch.', 'ruhe': 'Eric bringt dich sicher und entspannt mit einem Lächeln ans Ziel.', 'flex': 'Theorie auch freitags vormittags, 10:00 bis 11:30 Uhr.', 'angst': 'Beim Motorrad fährt der Fahrlehrer Bike to Bike direkt neben dir.'},
    qa=[('theorie', 'Theorie: Montag, Mittwoch und Donnerstag 18:30 bis 20:00 Uhr, Freitag 10:00 bis 11:30 Uhr.'), ('elektro|id', 'Für Automatik fährst du elektrisch: VW ID.4 GTX oder ID.7 GTX. Geschaltet wird auf dem Golf VIII.'), ('asf|aufbauseminar|probezeit', 'Wir bieten regelmäßig Aufbauseminare an: vier Sitzungen à 135 Minuten und eine Beobachtungsfahrt.')],
    tour=[('#motorrad', 'Jetzt mit der Motorrad-Theorie starten.'), ('#fahrzeuge', 'Unsere Fahrzeuge.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
K = 'eric'
S['img'] = {'logo.png': (I(K, '6ffe19ad'), 300, 'trimalpha'), 'h-bike.jpg': (I(K, '7f7b6dcc'), 1100), 'p-bike.jpg': (I(K, '34596945'), 1400),
    'f-id7.jpg': (I(K, '8bd4178f'), 1000), 'f-id4.jpg': (I(K, 'abcfaa28'), 1200), 'f-golf.jpg': (I(K, 'f059a13e'), 1200), 'f-bmw.jpg': (I(K, 'e54af87c'), 1200),
    'f-ktm.jpg': (I(K, '86775064'), 1200), 'f-roller.jpg': (I(K, '3287864d'), 1000), 'f-anh.jpg': (I(K, '8927fa5c'), 1200),
    't1.jpg': (I(K, '12c9097a'), 600), 't2.jpg': (I(K, '16e8acf4'), 600), 'u-raum.jpg': (I(K, '966671d9'), 1400)}
S['body'] = b_eric
S['social'] = [('Instagram', 'https://www.instagram.com/ericsfahrschule/')]

# ───────────── 4 · MGR Fahrschulzentrum, Delmenhorst ─────────────
def b_mgr(s):
    return (hd(s, True) + hero_x(s, dict(
        img='h-fahrt.jpg', pos='50% 45%', quick=['auto', 'moto', 'roller', 'anh'],
        ey='MGR Fahrschulzentrum · Oldenburger Straße 131 · Delmenhorst',
        h1='Dein Weg. Dein Ziel. <em>Wir begleiten dich.</em>',
        sub='Autoführerschein, Motorrad oder Anhänger: Wir begleiten dich persönlich und Schritt für Schritt auf deinem Weg zum Führerschein.',
        g1=('Blitz-Start', 'Garantie'), g2=('15+ Jahre', 'Fahrlehrer-Erfahrung')))
        + marquee(['B', 'BF17', 'B197', 'BE', 'B96', 'AM', 'A1', 'A2', 'A', 'B196', 'Erste Hilfe', 'Gutscheine'], 'hm')
        + svc('warum', 'Warum MGR?', 'Mehr als nur eine Fahrschule <em>in Delmenhorst.</em>', 'Persönliche Betreuung, moderne Fahrzeuge und eine strukturierte Ausbildung.', [
            ('Persönliche Betreuung', 'Bei uns bist du nicht irgendein Fahrschüler. Wir gehen auf deinen persönlichen Lernfortschritt ein.'),
            ('Blitz-Start-Garantie', 'Du möchtest schnell beginnen? Wir ermöglichen dir einen möglichst schnellen und strukturierten Einstieg.'),
            ('Flexible Fahrstunden', 'Wir planen deine Fahrstunden so, dass sie zu deinem Alltag passen.'),
            ('Sicher ans Ziel', 'Du lernst nicht nur die Prüfung. Du lernst, sicher, selbstständig und verantwortungsvoll zu fahren.')])
        + klassen('klassen', 'Welchen Führerschein?', 'Auto, Motorrad <em>oder Anhänger.</em>', 'Tipp auf eine Klasse, dann prüft Klee mit dir in 30 Sekunden, ob sie passt.', [
            ('B', 'Auto', 'Der klassische Autoführerschein für alle, die selbstständig unterwegs sein möchten.', 'ab 18', 'auto'),
            ('BF17', 'Begleitetes Fahren', 'Schon mit 17 mobil, in Begleitung einer eingetragenen Person.', 'ab 17', 'auto'),
            ('B197', 'Automatik + Schalten', 'Ausbildung auf Automatik, später trotzdem Schaltwagen fahren.', 'ab 17', 'auto'),
            ('BE · B96', 'Anhänger', 'Für größere Anhänger und bestimmte Gespann-Kombinationen.', 'ab 18', 'anh'),
            ('A1 · A2 · A', 'Motorrad', 'Vom Einstieg ab 16 Jahren bis zum offenen Motorradführerschein.', 'ab 16', 'moto'),
            ('AM · B196', 'Roller &amp; 125er', 'Für Mopeds und, mit Klasse B, Leichtkrafträder.', 'ab 15', 'roller')], 'dk')
        + ablauf('ablauf', 'So läuft es ab', 'Dein Führerschein <em>bei MGR.</em>', 'In vier Schritten zum Ziel.', [
            ('Beratung &amp; Anmeldung', 'Komm vorbei, ruf an oder schreib uns über WhatsApp.'),
            ('Theorie', 'Du absolvierst deinen Theorieunterricht und bereitest dich gezielt auf die Prüfung vor.'),
            ('Praxis', 'Gemeinsam mit deinem Fahrlehrer lernst du Schritt für Schritt das sichere Fahren.'),
            ('Prüfung', 'Wenn du bereit bist, geht es in die Prüfung. Wir begleiten dich bis zum Ziel. Geschafft!')])
        + mini_team('team', 'Wer steckt hinter MGR?', 'Mit Leib und Seele <em>Fahrlehrer.</em>', 'Ruhig, geduldig und mit einem guten Gefühl zum Führerschein.', [
            ('t1.jpg', 'Jens', 'Fahrlehrer seit über 15 Jahren', '50% 30%'), ('t2.jpg', 'Micha', 'Fahrlehrer seit über 13 Jahren', '50% 30%'), ('t3.jpg', 'Liesa', 'Team MGR', '50% 30%')], 'alt')
        + flotte('fahrzeuge', 'Fahrzeuge', 'Damit <em>lernst du fahren.</em>', 'Zwei VW Golf 8 und Motorräder für alle Klassen.', [
            ('f-golf1.jpg', 'VW Golf 8 2.0 TDI', '150 PS · DSG Automatik', '50% 55%'), ('f-golf2.jpg', 'VW Golf 8 2.0 TDI', '116 PS · Handschalter', '50% 60%'),
            ('f-moto.jpg', 'Motorrad', 'Klassen A1, A2 und A', '50% 55%'), ('f-raum.jpg', 'Unser Büro', 'Oldenburger Straße 131', '50% 50%')])
        + promo('gutschein', 'p-auto.jpg', 'Geschenkidee', 'Ein Stück <em>Freiheit verschenken.</em>',
                'Mit einem Gutschein von uns schenkst du nicht einfach nur etwas, du schenkst ein Stück Freiheit, Unabhängigkeit und Selbstständigkeit.',
                ['Gutscheine direkt im Fahrschulzentrum', 'Für alle Führerscheinklassen', 'Fragen? Einfach per WhatsApp melden'], 'Gutschein anfragen', 'alt')
        + contact(s) + footer(s))

S = SITES['mgr'] = site(
    slug='mgr-fahrschulzentrum-delmenhorst', firma='MGR Fahrschulzentrum', web='mgr-fahrschulzentrum.de', fonts='r31jo', du=True, runde=RUNDE,
    title='MGR Fahrschulzentrum Delmenhorst – Dein Weg. Dein Ziel.', desc='MGR Fahrschulzentrum in Delmenhorst: Führerschein B, BF17, B197, BE, B96, Motorrad AM bis A und B196. Persönliche Betreuung und Blitz-Start-Garantie.',
    tel='0178 9406283', tel_i='+491789406283', mail='info@mgr-fahrschulzentrum.de', adresse='Oldenburger Str. 131, 27753 Delmenhorst', google=None,
    orte=['Delmenhorst', 'Ganderkesee', 'Stuhr'], branche='Fahrschule',
    logo='logo.png',
    cta='Jetzt anmelden', nav=[('Warum MGR', 'warum'), ('Klassen', 'klassen'), ('Ablauf', 'ablauf'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Anmeldung', 'vor Ort, Telefon oder WhatsApp'), ('Adresse', 'Oldenburger Str. 131')],
    form_lbl='Führerschein', form_opts=['Klasse B', 'BF17', 'B197', 'BE / B96', 'Motorrad A1 / A2 / A', 'AM / B196', 'Erste-Hilfe-Kurs', 'Gutschein'],
    form_h3='Jetzt anmelden', form_p='Hinterlass uns deine Nummer, wir melden uns zurück.', form_btn='Anmeldung senden',
    kt_ey='Kontakt', kt_h2='Komm vorbei, <em>wir freuen uns auf dich.</em>', kt_p='Du möchtest persönlich vorbeikommen? Wir sind an der Oldenburger Straße 131 für dich da.',
    vars='--bg:#f3f8f7;--ink:#101615;--mute:#52605e;--p:#3f9e8f;--p-ink:#fff;--a:#3f9e8f;--a-ink:#fff;--dk:#121a19;--s:#fff;--s2:#e0efec;--fh:"Archivo",system-ui,sans-serif;--fb:"Inter",system-ui,sans-serif;--r:0px;--r2:12px;--br:0px;--mq-bg:#121a19;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#101615;--logo-h:46px;--ft-bg:#121a19;--hx-r:0px;--hx-ar:1/1',
    css=BASE + '''
.hx{background:linear-gradient(180deg,#fff,#f3f8f7)}.hx h1{font-weight:800;text-transform:uppercase;letter-spacing:-.01em}.hx h1 em,.h2 em{font-style:normal;color:#3f9e8f}.dk .h2 em{color:#7fd3c5}
.h2{text-transform:uppercase;font-weight:800}.hx .pic{border-radius:28px 0 28px 0;overflow:hidden}.hx .gl{border-radius:0 12px 0 12px;border-left:5px solid #3f9e8f}
.ft .logo img,.ft img{filter:brightness(0) invert(1)}''')
S['bot'] = BOT('Klee', 'dein MGR-Lotse', 'vom MGR Fahrschulzentrum', S, ['AM', 'A1', 'A2', 'A', 'B', 'B197', 'BE'],
    {'schnell': 'Mit der Blitz-Start-Garantie kommst du möglichst schnell in die Ausbildung.', 'ruhe': 'Ruhige, geduldige Fahrlehrer mit über 13 und 15 Jahren Erfahrung.', 'flex': 'Wir planen deine Fahrstunden passend zu deinem Alltag.', 'angst': 'Jeder lernt anders. Wir gehen auf deinen persönlichen Lernfortschritt ein.'},
    qa=[('gutschein|geschenk', 'Gutscheine gibt es direkt bei uns im Fahrschulzentrum. Schreib uns einfach per WhatsApp.'), ('erste hilfe', 'Erste-Hilfe-Kurse für alle Führerscheine kannst du ebenfalls über uns organisieren.'), ('whatsapp', 'WhatsApp und Telefon: 0178 9406283.')],
    tour=[('#warum', 'Warum MGR.'), ('#klassen', 'Alle Klassen.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
K = 'mgr'
S['img'] = {'logo.png': (I(K, '5e60d96b'), 500), 'h-fahrt.jpg': (I(K, '8cc4f9e0'), 1080), 'f-golf1.jpg': (I(K, 'fa3f2d31'), 1100), 'f-golf2.jpg': (I(K, '896c7bdb'), 1000),
    'f-moto.jpg': (I(K, 'af1455cc'), 1000), 'f-raum.jpg': (I(K, '2b2ee140'), 1200), 'p-auto.jpg': (I(K, '55c1c869'), 1100),
    't1.jpg': (I(K, '3e5f24ac'), 600, (.18, .32, .82, .96)), 't2.jpg': (I(K, 'de6078e4'), 600, (.18, .32, .82, .96)), 't3.jpg': (I(K, '161369a8'), 600, (.18, .32, .82, .96))}
S['body'] = b_mgr
S['social'] = [('Instagram', 'https://www.instagram.com/mgrfahrschulzentrum/')]

# ───────────── 5 · Stephan's Fahrschule, Helmstedt + Schöningen ─────────────
def b_st(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-bmw.jpg', pos='50% 60%', quick=['auto', 'moto', 'anh', 'lkw'],
        ey="Stephan's Fahrschule · Helmstedt &amp; Schöningen",
        h1='Mit Ruhe und Spaß <em>zum Erfolg.</em>',
        sub='Wir machen Helmstedt mobil: sicher, selbstbewusst und mit Spaß am Fahren. Auto, Anhänger, Motorrad und Lkw, dazu BKF-Weiterbildung und MPU-Coaching.',
        g1=('2 Standorte', 'Helmstedt &amp; Schöningen'), g2=('BKF', 'anerkannte Ausbildungsstätte')))
        + marquee(['Klasse B', 'B78 · B197', 'BE', 'A · A1 · A2', 'C · CE', 'BKF', 'MPU-Coaching', 'Umschreibung'], 'hm')
        + klassen('klassen', 'Unser Angebot', 'Vom Auto <em>bis zum Lkw.</em>', 'Tipp auf eine Klasse, dann prüft Stepsi mit dir in 30 Sekunden, ob sie passt.', [
            ('B · B78 · B197', 'Auto', 'Starte durch, mit deiner Freiheit auf vier Rädern. Anmeldung ab 17,5 Jahren.', 'ab 18', 'auto'),
            ('BF17', 'Begleitetes Fahren', 'Anmeldung ab 16,5 Jahren, mit eingetragenen Begleitpersonen.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Weil du mehr bewegen willst. Vorbesitz Klasse B notwendig.', 'ab 18', 'anh'),
            ('A · A1 · A2', 'Motorrad', 'Freiheit auf zwei Rädern. Anmeldung jeweils 6 Monate vor Mindestalter.', 'ab 16', 'moto'),
            ('C · CE', 'Lkw', 'Große Fahrzeuge. Große Chancen. Deine Karriere beginnt hier.', 'Beruf', 'lkw')], 'dk')
        + flotte('fahrzeuge', 'Unsere Fahrzeuge', 'Im <em>Stephan’s-Look.</em>', 'Vom BMW über den Anhänger bis zum Lastzug, alle im eigenen Design.', [
            ('f-bmw.jpg', 'BMW', 'Klassen B, B78, B197', '50% 55%'), ('f-anh.jpg', 'BMW mit Anhänger', 'Klasse BE', '50% 55%'),
            ('f-moto.jpg', 'Motorrad', 'Klassen A, A1, A2', '50% 55%'), ('f-lkw.jpg', 'Lkw mit Anhänger', 'Klassen C und CE', '50% 55%')])
        + promo('bkf', 'p-lkw.jpg', 'Berufskraftfahrer', 'Anerkannte <em>Ausbildungsstätte.</em>',
                'Nach §9 BKrFQG dürfen wir in Helmstedt Berufskraftfahrer aus- und weiterbilden. Termine für die BKF-Schulungen kannst du per Mail oder Telefon erfragen.',
                ['Klassen C und CE mit eigenem Lastzug', 'BKF-Aus- und Weiterbildung', 'Stephan Thiemann: Ausbilder BKF, BGQ-GV'], 'Termin erfragen', 'alt')
        + eltern('mpu', 'u-mpu.jpg', 'MPU-Coaching', 'Sicher zurück <em>zum Führerschein.</em>',
                 'Unsicherheit, Angst vor dem Unbekannten und die Sorge, erneut zu scheitern, sind ganz normal. Genau hier setzen wir mit unserer MPU-Vorbereitung an.',
                 ['MPU-Coaching direkt in der Fahrschule', 'Vanessa Giersig, Fahrlehrerin und MPU-Coachin', 'Meldet euch einfach bei uns'], 'Coaching anfragen', rev=True)
        + svc('team', 'Über uns', 'Unser <em>Team.</em>', 'Fahrlehrerinnen, Fahrlehrer und Büro in Helmstedt und Schöningen.', [
            ('Stephan Thiemann', 'Gründer und Inhaber · Fahrlehrer B, BE, A, C/CE, T und L · Ausbildungsfahrlehrer · Ausbilder BKF, BGQ-GV · Seminarleiter ASF'),
            ('Vanessa Giersig', 'Fahrlehrerin B &amp; BE · MPU-Coachin'), ('David Witte', 'Fahrlehrer B, BE &amp; A'),
            ('Maren Schuster', 'Fahrlehrerin B und BE'), ('Peer Thiemann', 'Fahrlehrer B &amp; BE'),
            ('Büro', 'Sandra Golus-Linke in Helmstedt, Astrid Ader-Köhler und Daniela Thiemann in Schöningen')], 'alt')
        + standorte('standorte', 'Zwei Standorte', 'Helmstedt <em>und Schöningen.</em>', 'Ab dem 11.01.2027 findet der Theorieunterricht wieder statt.', [
            ('Helmstedt', 'Vorsfelder Straße 25, 38350 Helmstedt', 'Mo 16–20 · Di 9–12 &amp; 14–20 · Mi 9–16 · Do 9–20 · Fr 9–12', 'Vorsfelder Straße 25, 38350 Helmstedt'),
            ('Schöningen', 'Bismarckstraße 7A, 38364 Schöningen', 'Mo 16–18:30 · Mi 16–18:30 · Fr 12–15', 'Bismarckstraße 7A, 38364 Schöningen')])
        + contact(s) + footer(s))

S = SITES['st'] = site(
    slug='stephans-fahrschule-helmstedt', firma="Stephan's Fahrschule", web='stephansfahrschule.com', fonts='r9ladyfit', du=True, runde=RUNDE,
    title="Stephan's Fahrschule Helmstedt – Mit Ruhe und Spaß zum Erfolg", desc="Stephan's Fahrschule in Helmstedt und Schöningen: Klassen B, BE, A, C und CE, BKF-Weiterbildung und MPU-Coaching.",
    tel='05351 5988097', tel_i='+4953515988097', mail='info@stephansfahrschule.info', adresse='Vorsfelder Str. 25, 38350 Helmstedt', google=None,
    orte=['Helmstedt', 'Schöningen', 'Königslutter'], branche='Fahrschule',
    logo='logo.png',
    cta='Online anmelden', nav=[('Klassen', 'klassen'), ('Fahrzeuge', 'fahrzeuge'), ('BKF', 'bkf'), ('MPU', 'mpu'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Helmstedt Mo', '16:00 – 20:00'), ('Helmstedt Di', '9–12 &amp; 14–20'), ('Helmstedt Mi', '09:00 – 16:00'), ('Helmstedt Do', '09:00 – 20:00'), ('Helmstedt Fr', '09:00 – 12:00')],
    form_lbl='Führerschein', form_opts=['Klasse B / B78 / B197', 'BF17', 'Klasse BE', 'Motorrad A / A1 / A2', 'Lkw C / CE', 'BKF-Weiterbildung', 'MPU-Coaching', 'Umschreibung'], form_orte=['Helmstedt', 'Schöningen'],
    form_h3='Online anmelden', form_p='Schick uns deine Daten, wir melden uns bei dir.', form_btn='Anmeldung senden',
    kt_ey='Kontakt', kt_h2='Melde dich <em>jetzt bei uns an.</em>', kt_p='Per Telefon, WhatsApp oder direkt in Helmstedt und Schöningen.',
    vars='--bg:#f2f2f2;--ink:#0e0e0e;--mute:#555;--p:#2b63d9;--p-ink:#fff;--a:#2b63d9;--a-ink:#fff;--dk:#0b0b0b;--s:#fff;--s2:#e6e6e6;--fh:"Anton",system-ui,sans-serif;--fb:"Roboto Condensed",system-ui,sans-serif;--r:0px;--r2:3px;--br:0px;--mq-bg:#0b0b0b;--mq-ink:#fff;--hd-bg:rgba(11,11,11,.97);--hd-ink:#fff;--logo-h:46px;--ft-bg:#0b0b0b;--hx-r:0px;--hx-ar:16/10',
    css=BASE + '''
.hx{background:#0b0b0b;color:#fff}.hx h1,.hx .sub,.hx .ey{color:#fff}.hx .sub{opacity:.85}.hx h1{text-transform:uppercase;font-weight:400;letter-spacing:.01em;line-height:1}.hx h1 em{font-style:normal;color:#5b8cff}
.hx .pic{border-radius:0 32px 0 32px;overflow:hidden}.hx .gl{border-radius:0 12px 0 12px;border-left:5px solid #2b63d9;color:var(--ink)}.hx .btn-o{color:#fff;border-color:rgba(255,255,255,.5)}
.h2{text-transform:uppercase;font-weight:400;letter-spacing:.01em}.h2 em{font-style:normal;color:var(--p)}.dk .h2 em{color:#5b8cff}
.fl .v figure{background:#0b0b0b}.fl .v img{object-fit:contain!important}''')
S['bot'] = BOT('Stepsi', "dein Stephan's-Lotse", "von Stephan's Fahrschule", S, ['A1', 'A2', 'A', 'B', 'B197', 'BE'],
    {'schnell': 'Zwei Standorte mit langen Bürozeiten, so geht es schnell los.', 'ruhe': 'Mit Ruhe und Spaß zum Erfolg ist bei uns nicht nur ein Motto.', 'flex': 'Büro in Helmstedt fast jeden Tag, auch abends bis 20 Uhr.', 'angst': 'Motivation statt Druck: Wir begleiten dich mit Geduld und Humor.'},
    qa=[('lkw|c|ce|bkf', 'Klassen C und CE bilden wir mit eigenem Lastzug aus. Als anerkannte Ausbildungsstätte bieten wir auch BKF-Schulungen an, Termine per Mail oder Telefon.'), ('mpu', 'Wir bieten MPU-Coaching direkt in der Fahrschule an. Meldet euch einfach.'), ('theorie', 'Der Theorieunterricht startet wieder ab dem 11.01.2027.')],
    tour=[('#klassen', 'Unser Angebot.'), ('#bkf', 'BKF und Lkw.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
K = 'stephan'
S['img'] = {'logo.png': (I(K, 'dd8f9db8'), 500), 'h-bmw.jpg': (I(K, 'e176daa8'), 1600), 'f-bmw.jpg': (I(K, 'bf804d8a'), 1100), 'f-anh.jpg': (I(K, '44c3c1e6'), 1100),
    'f-moto.jpg': (I(K, '1955644f'), 1100), 'f-lkw.jpg': (I(K, '41413659'), 1100), 'p-lkw.jpg': (I(K, '798e6daa'), 1200), 'u-mpu.jpg': (I(K, '067cc49a'), 1400)}
S['body'] = b_st
S['social'] = [('Instagram', 'https://www.instagram.com/stephans.fahrschule/')]
