"""Akquise DM 03.12.2026 (Do, Handwerk) · Teil A: Meschede Bedachungen (Erwitte), Rudolf Süß oHG (Cuxhaven), Alatas Elektrotechnik (Celle).
Texte, Leistungen, Bilder, Logos und Videos stammen von den Originalseiten. Keine erfundenen Preise, Zahlen oder Stimmen."""
from common import *
SITES = {}
R = '/home/claude/r36raw/'

# ───────────── 1 · Meschede Bedachungen GmbH, Erwitte ─────────────
def b_meschede(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 60%', 'h2.jpg': '50% 45%', 'h3.jpg': '50% 45%'}, big='',
        ubar=[('Seit 2012', 'Meisterbetrieb in Erwitte'), ('Dach + Fassade', 'aus einer Hand'), ('Notdienst', '0179 / 9757816')],
        ey='Meschede Bedachungen GmbH · Erwitte',
        h1='Wir lassen niemanden <em>im Regen stehen.</em>',
        sub='Als Spezialist für Bedachungen und Fassaden bringt unser erfahrenes Team Ihre Wünsche unter Dach und Fach. Geplant, optimiert und ausgeführt mit größter Sorgfalt und Präzision.'))
        + marquee(['Dachkonstruktionen', 'Bedachungen', 'Flachdach', 'Steildach', 'Bauklempnerei', 'Fassadenbekleidung', 'Zimmerei', 'Dachfenster', 'Reparaturen', 'Notdienst', 'Kranvermietung'], 'wm')
        + panels('leistungen', 'Leistungen', 'Bedachungen <em>und noch vieles mehr.</em>', 'Anhand Ihrer Wünsche planen, optimieren und setzen wir Ihr Dach in die Tat um.', [
            ('Dachkonstruktionen', 'l1.jpg', 'Das Dachtragwerk sorgt dafür, dass Ihr Dach auch bei Regen, Schnee und Wind standfest bleibt.', '50% 45%'),
            ('Bedachungen', 'l2.jpg', 'Ob Steildach oder Flachdach: Das Dach ist neben der Fassade das Aushängeschild Ihres Hauses.', '50% 40%'),
            ('Bauklempnerei', 'l3.jpg', 'Alle Arbeiten mit Metall für Dach und Fassade, aus Zink, Kupfer, Aluminium oder Edelstahl.', '50% 40%'),
            ('Fassadenbekleidung', 'l4.jpg', 'Holz, Metall, Schiefer oder andere Materialien: Ihr Haus in dem gewünschten Aussehen.', '50% 40%')])
        + promo('notdienst', 'nd.jpg', 'Notdienst', 'Sturmschaden? <em>Wir sind da.</em>',
                'Auch im Notfall lassen wir Sie nicht im Regen stehen. Rufen Sie direkt an, wir kümmern uns. Und wenn es hoch hinaus geht, bringen wir den eigenen Kran gleich mit.',
                ['Notdienst: 0179 / 9757816', 'Reparaturarbeiten am Dach', 'Kranvermietung auf Anfrage'], 'Jetzt anrufen', 'alt')
        + gallery('referenzen', 'Referenzen', 'Unter Dach <em>und Fach.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')])
        + story('ueber', 'Über uns', 'Alles begann mit <em>einem Werkzeugkoffer.</em>', [
            'Den bekam Stefan Meschede als kleiner Junge geschenkt. Der Spaß am Handwerk wurde immer größer, nach mehreren Praktika war klar: Sein Herz schlägt für das Dachdecker-Handwerk. Ausbildung, dann die Meisterprüfung.',
            '2012 erfüllte er sich seinen größten Traum und gründete Meschede Bedachungen. Heute arbeiten Meister, Gesellen und Azubis mit größter Leidenschaft und Sorgfalt an Ihren Wünschen. Echte Teamarbeit eben.'],
            'ab.jpg', 'Das Meschede-Team', cls='dk',
            tl=[('Stefan Meschede', 'Dachdeckermeister, Geschäftsführer'), ('2012', 'Gründung in Erwitte')])
        + promo('karriere', 'ka.jpg', 'Karriere', 'Cooler Job <em>mit tollen Aussichten.</em>',
                'Werde Teil des Meschede-Teams! Wir suchen Dachdeckergesellen (m/w/d). Melde dich einfach per Telefon oder Mail.',
                ['0179 / 9757816', 'meschede-dach@web.de'], 'Jetzt bewerben')
        + contact(s) + footer(s))

P1, D1 = '#e2231a', '#1e1e1e'
S = SITES['meschede'] = site(
    slug='meschede-bedachungen-erwitte', firma='Meschede Bedachungen GmbH', web='meschede-dach.de', fonts='r36me', branche='Dachdecker',
    title='Meschede Bedachungen – Dachdecker-Meisterbetrieb in Erwitte', desc='Meschede Bedachungen GmbH in Erwitte: Dachkonstruktionen, Bedachungen, Bauklempnerei, Fassadenbekleidung, Zimmerei, Notdienst und Kranvermietung.',
    tel='02943 / 8715254', tel_i='+4929438715254', mail='meschede-dach@web.de', adresse='Auf der Körbecke 5, 59597 Erwitte', google=None,
    cta='Angebot anfragen', nav=[('Leistungen', 'leistungen'), ('Notdienst', 'notdienst'), ('Referenzen', 'referenzen'), ('Über uns', 'ueber'), ('Karriere', 'karriere'), ('Kontakt', 'kontakt')],
    hours=[('Notdienst', '0179 / 9757816')],
    form_opts=['Neues Dach / Dachsanierung', 'Dachkonstruktion / Zimmerei', 'Bauklempnerei', 'Fassadenbekleidung', 'Dachfenster', 'Reparatur / Notdienst', 'Kranvermietung', 'Bewerbung', 'Sonstiges'],
    form_h3='Angebot anfragen', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Ihr Dach, <em>unser Handwerk.</em>', kt_p='Wir beraten Sie gerne persönlich. Rufen Sie an oder schreiben Sie uns.',
    social=[('Instagram', 'https://www.instagram.com/meschede_bedachungen_gmbh/')],
    vars=V.format(ink='#1e1e1e', mute='#4a4a4a', p=P1, pi='#fff', dk=D1, s2='#f3f3f3', fh='"Barlow Condensed",system-ui,sans-serif', fb='"Barlow",system-ui,sans-serif', lh=58, ft=D1),
    css=css_hw(P1, D1, '.h2,.hz h1{text-transform:uppercase;font-weight:800;letter-spacing:0}.promo .tag{background:#e2231a;color:#fff}.ft img{background:#fff;padding:6px 10px}'))
S['css2'] = hz(D1, P1, '#fff', 'rgba(255,255,255,.86)') + '.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz h1 em{color:#ff4a3d}'
S['bot'] = BOT('Ziegel', 'Ihr Dach-Lotse', 'Meschede Bedachungen', S, [
    ['Was machen Sie alles?', 'Dachkonstruktionen, Steil- und Flachdächer, Bauklempnerei, Fassadenbekleidung, Zimmerei, Dachfenster und Reparaturen.'],
    ['Gibt es einen Notdienst?', 'Ja. Im Notfall erreichen Sie uns unter 0179 / 9757816.'],
    ['Wie erreiche ich Sie?', 'Telefon 02943 / 8715254 oder per Mail an meschede-dach@web.de.']],
    ['#leistungen', '#notdienst', '#referenzen', '#kontakt'])
S['logo'] = 'logo.png'
S['img'] = {'logo.png': (R + 'meschede/img/i000.png', 520), 'h1.jpg': J('meschede', 7), 'h2.jpg': J('meschede', 13), 'h3.jpg': J('meschede', 40),
    'l1.jpg': J('meschede', 22, 1200), 'l2.jpg': J('meschede', 34, 1200), 'l3.jpg': J('meschede', 14, 1200), 'l4.jpg': J('meschede', 43, 1200),
    'nd.jpg': J('meschede', 18, 1400), 'g1.jpg': J('meschede', 30, 1400), 'g2.jpg': J('meschede', 32, 900), 'g3.jpg': J('meschede', 23, 900), 'g4.jpg': J('meschede', 25, 900),
    'g5.jpg': J('meschede', 17, 900), 'g6.jpg': J('meschede', 28, 1400), 'ab.jpg': J('meschede', 5, 1400), 'ka.jpg': J('meschede', 2, 1400)}
S['body'] = b_meschede

# ───────────── 2 · Rudolf Süß oHG Malerei & Gerüstbau, Cuxhaven ─────────────
def b_suess(s):
    return (hd(s, False) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '55% 50%', 'h2.jpg': '62% 50%', 'h3.jpg': '50% 60%'}, big='1967',
        ubar=[('Seit 1967', 'Meisterbetrieb in Cuxhaven'), ('Malerei', 'innen und außen'), ('Gerüstbau', 'vom Fahrgerüst bis zum Kirchturm')],
        ey='Malerei & Gerüstbau · Cuxhaven',
        h1='Süß <em>macht das!</em>',
        sub='Seit über fünfzig Jahren überzeugen wir in den Bereichen Malerei und Gerüstbau. Innovation, Qualität und Zuverlässigkeit zeichnen unser mittelständisches Handwerksunternehmen aus.'))
        + ytvideo('film', 'Unser Film', 'Einmal <em>von oben.</em>', 'Ein kurzer Blick auf unseren Betrieb an der Abschnede in Cuxhaven.', 'liYKAHaKw3U', 'film.jpg')
        + duo('bereiche', 'Zwei Gewerke, ein Betrieb', 'Malerei und Gerüstbau <em>aus einer Hand.</em>', 'Dazu Arbeitsbühnen zur Miete und Verkehrssicherungstechnik für Ihre Baustelle.', [
            ('Malerei', 'Innen, außen, kreativ', 'w1.jpg', 'Das gesamte Leistungsspektrum des Maler- und Lackiererhandwerks. Ob bunt, schneeweiß oder in Ihrer Lieblingsfarbe: Wir gestalten Ihr Objekt kreativ, präzise und nach Ihrem Geschmack.', ['Kreative Oberflächentechniken', 'Fassadenbeschichtung und -sanierung', 'Wärmedämmverbundsystem', 'Exklusive Bodenbeläge'], 'Malerarbeiten anfragen'),
            ('Gerüstbau', 'Keine Baustelle ist wie die andere', 'w2.jpg', 'Ob Einfamilienhaus, öffentliches Gebäude oder Industrieanlage: Wir bieten Ihnen innovative Gerüstbautechnik auf hohem Niveau.', ['Fassaden- und Industriegerüste', 'Fahrbare Gerüste und Raumgerüste', 'Kassettendächer und Einhausungen', 'Bauaufzüge, Bauzäune, Schuttrutschen'], 'Gerüst anfragen')])
        + promo('buehnen', 'ab.jpg', 'Arbeitsbühnen', 'Hoch hinaus, <em>auch ohne Gerüst.</em>',
                'Sie können bei uns verschiedene Arbeitsbühnen im Höhenbereich von 12 bis 23 m mieten, mit und ohne Bediener, mit und ohne Transport. Gern beraten wir Sie bei der richtigen Auswahl.',
                ['Arbeitshöhe 12 bis 23 m', 'Mit oder ohne Bedienpersonal', 'LKW mit Ladekran (nur mit Fahrer)'], 'Bühne anfragen', 'alt')
        + gallery('projekte', 'Projekte', 'Kirchtürme, Leuchttürme, <em>Fassaden.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')])
        + svc('wdvs', 'Malerei im Detail', 'Was wir <em>für Sie streichen.</em>', 'Für Privatkunden ebenso wie für Hotels, öffentliche Auftraggeber und Generalunternehmer.', [
            ('Kreative Oberflächentechniken', 'Großflächig oder als Akzent. Wir beraten Sie in unserem Musterstudio oder bei Ihnen zu Hause.'),
            ('Klassische und moderne Malerarbeiten', 'Mustertapeten, Vlies, Glasgewebe, Raufaser oder Ihre individuelle Fototapete.'),
            ('Hochwertige Lackierarbeiten', 'Holz, Metall und Kunststoff, mit Wasserlacken oder aromatenfreien Buntlacken.'),
            ('Fassadenbeschichtung und -sanierung', 'Risse und Algen beseitigen, Fassade neu gestalten, neue Fassadenprofile montieren.'),
            ('Wärmedämmverbundsystem', 'Vor über 20 Jahren waren wir der erste Betrieb in Cuxhaven, der WDVS angeboten hat.'),
            ('Widerstandsfähige Beschichtungen', 'Balkon, Keller, Garage oder Halle, inklusive Parkplatzmarkierungen.')])
        + story('ueber', 'Meisterbetrieb', 'Seit 1967 <em>in Cuxhaven.</em>', [
            'Am 15. September 1967 gründete Malermeister Rudolf Süß die Malerei Süß in der Wilhelminenstraße. Bald kam der Gerüstbau dazu, später Arbeitsbühnen und Verkehrssicherung.',
            'Heute führen Torsten Süß (Malerei) und Oliver Süß (Gerüstbau) den Betrieb, mit eigenem Kreativstudio, modernem Fuhrpark und einem Team, das jeden Tag draußen anpackt.'],
            'st.jpg', 'Firmensitz an der Abschnede 202', cls='dk',
            tl=[('Mehr als 50', 'Jahre Erfahrung'), ('Mehr als 5.000', 'erfolgreiche Projekte')])
        + promo('jobs', 'jb.jpg', 'Wir stellen ein', 'Maler und Gerüstbauer, <em>auch Quereinsteiger.</em>',
                'Da wir uns stetig weiterentwickeln, suchen wir regelmäßig Verstärkung: Fachkräfte, Quereinsteiger und Auszubildende (m/w/d). Für den Gerüstbau können Sie sich auch ganz einfach per WhatsApp bewerben.',
                ['WhatsApp-Bewerbung: 0172 433 72 18', 'Ausbildung zum Maler oder Gerüstbauer'], 'Jetzt bewerben')
        + contact(s) + footer(s))

P2, D2 = '#a8177f', '#1d1b1f'
S = SITES['suess'] = site(
    slug='suess-malerei-geruestbau-cuxhaven', firma='Rudolf Süß oHG', web='suess-macht-das.de', fonts='r36su', branche='Malerbetrieb',
    title='Rudolf Süß oHG – Malerei & Gerüstbau in Cuxhaven', desc='Meisterbetrieb Rudolf Süß oHG in Cuxhaven seit 1967: Malerei, Gerüstbau, Arbeitsbühnen und Verkehrssicherungstechnik. Süß macht das!',
    tel='04721 39679-0', tel_i='+494721396790', mail='info@meisterbetrieb-suess.de', adresse='Abschnede 202, 27472 Cuxhaven', google=None,
    cta='Anfrage stellen', nav=[('Film', 'film'), ('Malerei & Gerüstbau', 'bereiche'), ('Arbeitsbühnen', 'buehnen'), ('Projekte', 'projekte'), ('Jobs', 'jobs'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '8 – 12 und 13 – 16:30 Uhr'), ('Fr', '8 – 14:30 Uhr')],
    form_opts=['Malerarbeiten innen', 'Fassade / WDVS', 'Bodenbeläge', 'Gerüst', 'Arbeitsbühne mieten', 'Verkehrssicherung', 'Bewerbung', 'Sonstiges'],
    form_h3='Anfrage stellen', form_p='Sagen Sie uns, was ansteht. Wir schauen uns Ihr Objekt an.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Sagen Sie uns, was ansteht. <em>Süß macht das!</em>', kt_p='Rufen Sie an oder schreiben Sie uns gerne eine Mail.',
    social=[('Instagram', 'https://www.instagram.com/rudolfsuessohg/')],
    vars=V.format(ink='#1d1b1f', mute='#4a4650', p=P2, pi='#fff', dk=D2, s2='#f6f1f5', fh='"Saira",system-ui,sans-serif', fb='"Nunito Sans",system-ui,sans-serif', lh=54, ft=D2) + DKHD.format(c=D2),
    css=css_hw(P2, D2, '.hd .nav a{color:#fff}.promo .tag{background:#a8177f;color:#fff}'))
S['css2'] = hz(D2, P2, '#fff', 'rgba(255,255,255,.86)') + '.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz h1 em{color:#ff5cc4}.hz .ey{color:#ffb8e6}.hz .hz-big{color:rgba(255,255,255,.06)}'
S['bot'] = BOT('Pinsel', 'Ihr Süß-Lotse', 'Süß', S, [
    ['Was machen Sie alles?', 'Malerei, Gerüstbau, Arbeitsbühnen zur Miete und Verkehrssicherungstechnik.'],
    ['Kann ich eine Arbeitsbühne mieten?', 'Ja, von 12 bis 23 m Arbeitshöhe, mit oder ohne Bediener und Transport.'],
    ['Wie erreiche ich Sie?', 'Telefon 04721 39679-0 oder info@meisterbetrieb-suess.de.']],
    ['#film', '#bereiche', '#buehnen', '#kontakt'])
S['logo'] = 'logo.png'
SU = R + 'suess2/hi/'
S['img'] = {'logo.png': (R + 'suess2/logo.png', 420), 'h1.jpg': (SU + 'i026.jpg', 1920), 'h2.jpg': (SU + 'i029.jpg', 1920), 'h3.jpg': (SU + 'i058.jpg', 1920),
    'film.jpg': (R + 'yt_liYKAHaKw3U.jpg', 1280), 'w1.jpg': (SU + 'i048.jpg', 1400), 'w2.jpg': (SU + 'i045.jpg', 1400), 'ab.jpg': (R + 'suess2/img/i019.jpg', 500),
    'g1.jpg': (SU + 'i012.jpg', 500), 'g2.jpg': (SU + 'i015.jpg', 500), 'g3.jpg': (SU + 'i011.jpg', 500), 'g4.jpg': (SU + 'i016.jpg', 500), 'g5.jpg': (SU + 'i018.jpg', 500), 'g6.jpg': (SU + 'i053.jpg', 1400),
    'st.jpg': (SU + 'i049.jpg', 810), 'jb.jpg': (SU + 'i050.jpg', 1400)}
S['body'] = b_suess

# ───────────── 3 · AE Alatas Elektrotechnik, Celle ─────────────
def b_alatas(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 30%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 50%'}, big='AE', side='l',
        ubar=[('Meisterbetrieb', 'Energie- und Gebäudetechnik'), ('Celle', 'und Umgebung'), ('Privat + Gewerbe', 'Neubau und Altbau')],
        ey='AE Alatas Elektrotechnik · Meisterbetrieb in Celle',
        h1='Wir machen das Beste <em>aus Strom.</em>',
        sub='Ihr zuverlässiger Meisterbetrieb für moderne Elektrotechnik in Celle und Umgebung: von der klassischen Installation über Smart Home und Wallbox bis zur PV-Anlage mit Speicher.'))
        + ytvideo('film', 'Einblick', 'Ein Meisterbetrieb <em>unter Strom.</em>', 'Kurzer Einblick in unsere Arbeit.', '6R8wjgdGpBo', 'film.jpg')
        + tabs('leistungen', 'Leistungen', 'Elektrotechnik <em>für Ihr Zuhause und Ihren Betrieb.</em>', 'Beratung, Planung und Durchführung. Für Sanierung oder Neubau.', [
            ('Elektroinstallation', 'l1.jpg', 'Klassische Installation und Verteilungsbau in privaten Bereichen sowie in Gewerbeobjekten, im Neu- und im Altbau.', ['Verteilungsbau', 'Neubau und Sanierung']),
            ('PV-Anlagen und Speicher', 'l2.jpg', 'AC-seitiger Aufbau von Photovoltaik-Anlagen und Batteriesystemen bis hin zur Montage der Wechselrichter und im Zählerschrank.', ['Speicher', 'Wechselrichter']),
            ('E-Mobilität', 'l3.jpg', 'Wir machen Sie E-Mobil-ready: Ladekonzepte für jeden Bedarf, für Privat und Gewerbe. Wir beraten und installieren.', ['Wallbox', 'Ladekonzepte']),
            ('Intelligentes Wohnen', 'l4.jpg', 'Mit Busch-free@home® verwandeln Sie Ihr Eigenheim in ein intelligentes Zuhause: Jalousie, Licht, Heizung und Türkommunikation per Schalter, Laptop oder Smartphone.', ['Busch-free@home®']),
            ('Kamera- und Sicherheitstechnik', 'l5.jpg', 'Videoüberwachung für Firmengelände, Parkplätze, Büros und private Bereiche. Wir lieben Sicherheit und machen Sie sicher.', []),
            ('Netzwerktechnik', 'l6.jpg', 'Installation, Verlegung und Montage der Datenleitungen bis zur EDV-Dose, privat und am gewerblichen Arbeitsplatz.', []),
            ('Beleuchtung', 'l7.jpg', 'Das richtige Licht beeinflusst Lebensqualität und Leistungsfähigkeit. Mit intelligenter Lichtplanung gelingt Ihnen das.', [])])
        + svc('werte', 'Unser Versprechen', 'Das Beste aus Strom. <em>Für Sie.</em>', 'Mit unserem Namen stehen wir für Kompetenz und Qualität.', [
            ('Fachkompetenz', 'Bei jeder Art von elektrotechnischer Problemlösung.'),
            ('Kundenorientierung', 'Wir beraten individuell und finden die beste Lösung für Sie.'),
            ('Budgettreue', 'Passende Umsetzung zu finanziellen Vorgaben, ohne versteckte Kosten.'),
            ('Qualität und Sicherheit', 'Keine Kompromisse bei Material, Ausführung und Schutz.')])
        + story('ueber', 'Inhaber', 'Ein Meister, <em>ein Ansprechpartner.</em>', [
            'AE Alatas Elektrotechnik ist ein junges Unternehmen. Elektrotechnikermeister Feysal Alatas plant, berät und setzt Ihr Vorhaben selbst um, damit Sie die bestmögliche Technik in einem bezahlbaren Rahmen bekommen.',
            'Gerne beraten wir Sie auch per E-Mail und Telefon. Natürlich unverbindlich.'],
            'ab.jpg', 'Feysal Alatas, Elektrotechnikermeister', rev=True, cls='dk',
            tl=[('Feysal Alatas', 'Elektrotechnikermeister für Energie- und Gebäudetechnik'), ('Mobil', '0172 884 41 21')])
        + contact(s) + footer(s))

P3, D3 = '#1f6b3a', '#111a14'
S = SITES['alatas'] = site(
    slug='alatas-elektrotechnik-celle', firma='AE Alatas Elektrotechnik', web='alatas-elektrotechnik.com', fonts='r36al', branche='Elektriker',
    title='AE Alatas Elektrotechnik – Elektriker-Meisterbetrieb in Celle', desc='AE Alatas Elektrotechnik in Celle: Elektroinstallation, PV-Anlagen mit Speicher, Wallbox und E-Mobilität, Smart Home, Sicherheitstechnik, Netzwerktechnik.',
    tel='0172 884 41 21', tel_i='+491728844121', mail='info@alatas-elektrotechnik.de', adresse='Hafenblick 1, 29223 Celle', google=None,
    cta='Unverbindlich anfragen', nav=[('Einblick', 'film'), ('Leistungen', 'leistungen'), ('Versprechen', 'werte'), ('Inhaber', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nach Vereinbarung')],
    form_opts=['Elektroinstallation', 'PV-Anlage / Speicher', 'Wallbox / E-Mobilität', 'Smart Home', 'Kamera / Sicherheit', 'Netzwerk', 'Beleuchtung', 'Sonstiges'],
    form_h3='Unverbindlich anfragen', form_p='Sagen Sie kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Ihr Vorhaben, <em>unsere Energie.</em>', kt_p='Rufen Sie an oder schreiben Sie uns, gerne auch per E-Mail.',
    social=[('Instagram', 'https://www.instagram.com/alatas_elektrotechnik/')],
    vars=V.format(ink='#141a16', mute='#43504a', p=P3, pi='#fff', dk=D3, s2='#f2f5f2', fh='"Rajdhani",system-ui,sans-serif', fb='"Inter",system-ui,sans-serif', lh=76, ft=D3),
    css=css_hw(P3, D3, '.h2,.hz h1{text-transform:uppercase;font-weight:700;letter-spacing:.01em}.hz .ey,.ey{color:#b08a2e}.ft img{background:#fff;padding:6px}'))
S['css2'] = hz(D3, '#c9a13a', '#fff', 'rgba(255,255,255,.86)') + '.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz h1 em{color:#5fd38a}.hz .hz-big{color:rgba(255,255,255,.06)}'
S['bot'] = BOT('Volt', 'Ihr Elektro-Lotse', 'Alatas Elektrotechnik', S, [
    ['Bauen Sie PV-Anlagen?', 'Ja, den AC-seitigen Aufbau inklusive Speicher und Wechselrichter.'],
    ['Installieren Sie Wallboxen?', 'Ja. Wir beraten zu Ladekonzepten für Privat und Gewerbe und installieren.'],
    ['Wie erreiche ich Sie?', 'Mobil 0172 884 41 21 oder info@alatas-elektrotechnik.de.']],
    ['#leistungen', '#werte', '#ueber', '#kontakt'])
S['logo'] = 'logo.png'
AL = R + 'alatas/hi/'
S['img'] = {'logo.png': (R + 'alatas/logo2.png', 360, (0.0, 0.0, 1.0, 0.70)), 'h1.jpg': (AL + 'i029.jpg', 1600, (0.52, 0.0, 1.0, 0.73)), 'h2.jpg': (AL + 'i003.jpg', 1600), 'h3.jpg': (AL + 'i007.jpg', 1600),
    'film.jpg': (R + 'yt_6R8wjgdGpBo.jpg', 1280),
    'l1.jpg': (AL + 'i021.jpg', 1200), 'l2.jpg': (AL + 'i027.jpg', 1200), 'l3.jpg': (AL + 'i005.jpg', 1200), 'l4.jpg': (AL + 'i001.jpg', 1200),
    'l5.jpg': (AL + 'i025.jpg', 1200), 'l6.jpg': (AL + 'i026.jpg', 1200), 'l7.jpg': (AL + 'i016.jpg', 1200),
    'ab.jpg': (AL + 'i029.jpg', 1200, (0.45, 0.0, 1.0, 0.73))}
S['body'] = b_alatas
