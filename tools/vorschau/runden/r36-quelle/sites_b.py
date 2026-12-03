"""Akquise DM 03.12.2026 (Do, Handwerk) · Teil B: C-TEC Elektrotechnik (Coesfeld), Helmut Vesterling GmbH (Hannover).
Texte, Leistungen, Bilder, Logos und Videos stammen von den Originalseiten. Keine erfundenen Preise, Zahlen oder Stimmen."""
from common import *
SITES = {}
R = '/home/claude/r36raw/'

# ───────────── 4 · C-TEC Elektrotechnik GmbH, Coesfeld ─────────────
def b_ctec(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg'], pos={'h1.jpg': '55% 40%'}, big='1998',
        ubar=[('Seit 1998', 'in Coesfeld'), ('Schaltanlagen', 'Sonderbau und Serie'), ('SPS', 'Siemens, Allen Bradley, Wago')],
        ey='C-TEC Elektrotechnik GmbH · Coesfeld',
        h1='Präzise Schaltanlagen <em>nach Maß.</em>',
        sub='Von der Energieverteilung bis zur Komplettlösung in der Automatisierung von Maschinen und Anlagen bieten wir alles aus einer Hand. Von der Idee bis zur Inbetriebnahme.'))
        + marquee(['Bedarfsanalyse', 'Engineering', 'Schaltanlagen Sonderbau', 'Schaltanlagen Serienfertigung', 'Montage und Inbetriebnahme', 'Anwenderschulungen', 'After Sale Service'], 'wm')
        + panels('leistungen', 'Leistungen', 'Alles <em>aus einer Hand.</em>', 'Wir planen und lösen Ihre Aufgaben genau nach Ihren Wünschen und Anforderungen.', [
            ('Schaltanlagenbau', 'l1.jpg', 'Serien- und Einzelfertigung nach DIN EN 60204 und EMV-Richtlinie, wie für die CE-Kennzeichnung erforderlich.', '50% 45%'),
            ('Automatisierung', 'l2.jpg', 'Projektierung, Programmierung von SPS-Systemen, Visualisierung, Dokumentation und Onlineservice.', '50% 50%'),
            ('Inbetriebnahme', 'l3.jpg', 'Unterstützung, Installation und Inbetriebnahme vor Ort, inklusive Mitarbeiterschulungen.', '50% 40%'),
            ('Termingerechte Lieferung', 'l4.jpg', 'Aus unserer Manufaktur in Coesfeld direkt zu Ihnen, kostengünstig und pünktlich.', '50% 55%')])
        + facts([('1998', 'gegründet von Jürgen Bykol und Georg Hörnemann'), ('2001', 'Umzug in die eigens gebaute Manufaktur an der Raiffeisenstraße'), ('SPS', 'Siemens, Allen Bradley und Wago')], 'nx')
        + gallery('einblick', 'Einblick', 'Teamarbeit ist die Grundlage <em>unseres Erfolges.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 40%'), ('g2.jpg', 'h2r', '50% 40%'), ('g3.jpg', 'h2r', '50% 40%'), ('g4.jpg', '', '50% 40%'), ('g5.jpg', '', '50% 40%'), ('g6.jpg', 'w2', '50% 40%')])
        + team('team', 'Ansprechpartner', 'Ein Gesicht <em>für jede Aufgabe.</em>', 'Jeder Mitarbeiter ist einem Aufgabenbereich zugeteilt. So haben Sie immer einen kompetenten Ansprechpartner.', [
            ('t1.jpg', 'Georg Hörnemann', 'Geschäftsführer'), ('t2.jpg', 'Habip Bozdere', 'COO, Projektleitung'), ('t3.jpg', 'Dennis Essmann', 'Techniker'), ('t5.jpg', 'Karsten Stein', 'Industriemeister, Werkstattleitung'), ('t6.jpg', 'Karin Bykol', 'Verwaltung, Buchhaltung'), ('t7.jpg', 'Andrea Kupisch', 'Verwaltung, Einkauf'), ('t8.jpg', 'Isabell Henne', 'Team C-TEC')])
        + promo('ausbildung', 'az.jpg', 'Jobs und Ausbildung', 'Deine Zukunft <em>beginnt bei C-TEC.</em>',
                'Ob du schon viele Jahre als Monteur, Elektriker oder Elektroniker für Betriebstechnik arbeitest oder gerade deinen Gesellenbrief in der Tasche hast: Wir möchten dich kennenlernen. Wir bilden auch zum Elektroniker für Betriebstechnik (m/w/d) aus.',
                ['Teamgeist und spannende Projekte', 'Ausbildung Elektroniker für Betriebstechnik', 'Jede Menge Praxis'], 'Jetzt bewerben', 'alt')
        + contact(s) + footer(s))

P4, D4 = '#1c8fd0', '#152532'
S = SITES['ctec'] = site(
    slug='c-tec-elektrotechnik-coesfeld', firma='C-TEC Elektrotechnik GmbH', web='c-tec-gmbh.de', fonts='r36ct', branche='Elektrotechnik',
    title='C-TEC Elektrotechnik – Schaltanlagenbau und Automatisierung in Coesfeld', desc='C-TEC Elektrotechnik GmbH in Coesfeld seit 1998: Schaltanlagenbau in Serie und Sonderbau, SPS-Programmierung, Automatisierung, Montage und Inbetriebnahme.',
    tel='02541 97156-0', tel_i='+492541971560', mail='info@c-tec-gmbh.de', adresse='Raiffeisenstraße 31, 48653 Coesfeld', google=None,
    cta='Projekt anfragen', nav=[('Leistungen', 'leistungen'), ('Einblick', 'einblick'), ('Team', 'team'), ('Ausbildung', 'ausbildung'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '8:00 – 16:00 Uhr'), ('Fr', '8:00 – 13:15 Uhr')],
    form_opts=['Schaltanlage Sonderbau', 'Schaltanlagen Serienfertigung', 'SPS-Programmierung / Visualisierung', 'Montage / Inbetriebnahme', 'Service', 'Bewerbung / Ausbildung', 'Sonstiges'],
    form_h3='Projekt anfragen', form_p='Beschreiben Sie kurz Ihr Vorhaben. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Von der Idee <em>bis zur Inbetriebnahme.</em>', kt_p='Rufen Sie an oder schreiben Sie uns.',
    social=[('Instagram', 'https://www.instagram.com/c_tec_elektrotechnik_gmbh/')],
    vars=V.format(ink='#152532', mute='#46535e', p=P4, pi='#fff', dk=D4, s2='#f1f5f8', fh='"Titillium Web",system-ui,sans-serif', fb='"Titillium Web",system-ui,sans-serif', lh=54, ft=D4),
    css=css_hw(P4, D4, '.promo .tag{background:#1c8fd0;color:#fff}.ft img{background:#fff;padding:6px 10px}.tm .grid img{object-position:50% 8%!important}'))
S['css2'] = hz('#fff', P4)
S['bot'] = BOT('Relais', 'Ihr Technik-Lotse', 'C-TEC', S, [
    ['Was fertigen Sie?', 'Schaltanlagen im Sonderbau und in Serie, nach DIN EN 60204 und EMV-Richtlinie.'],
    ['Programmieren Sie auch?', 'Ja, SPS-Systeme von Siemens, Allen Bradley, Wago und mehr, inklusive Visualisierung.'],
    ['Wie erreiche ich Sie?', 'Telefon 02541 97156-0 oder info@c-tec-gmbh.de.']],
    ['#leistungen', '#einblick', '#team', '#kontakt'])
S['logo'] = 'logo.svg'
S['img'] = {'logo.svg': (R + 'ctec/logo.svg', 0), 'h1.jpg': I('ctec', 12, 1400),
    'l1.jpg': I('ctec', 28, 1200), 'l2.jpg': I('ctec', 1, 1200), 'l3.jpg': I('ctec', 13, 1200), 'l4.jpg': I('ctec', 33, 1200),
    'g1.jpg': I('ctec', 16, 1400), 'g2.jpg': I('ctec', 29, 1200), 'g3.jpg': I('ctec', 14, 900), 'g4.jpg': I('ctec', 16, 900), 'g5.jpg': I('ctec', 29, 900), 'g6.jpg': I('ctec', 9, 1400),
    't1.jpg': I('ctec', 18, 640), 't2.jpg': I('ctec', 19, 640), 't3.jpg': I('ctec', 20, 640), 't4.jpg': I('ctec', 21, 640), 't5.jpg': I('ctec', 22, 640), 't6.jpg': I('ctec', 23, 640), 't7.jpg': I('ctec', 24, 640), 't8.jpg': I('ctec', 25, 640),
    'az.jpg': I('ctec', 33, 1200)}
S['body'] = b_ctec

# ───────────── 5 · Helmut Vesterling GmbH, Hannover ─────────────
def b_vesterling(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg'], pos={'h1.jpg': '58% 40%'}, big='1920',
        ubar=[('Seit 1920', 'Haustechnik in Hannover'), ('5. Generation', 'Meisterbetrieb'), ('Notdienst', 'auch am Wochenende')],
        ey='Helmut Vesterling GmbH · Hannover-Kirchrode',
        h1='Ihr Problemlöser <em>für Bad, Heizung und Elektro.</em>',
        sub='Seit 1920 wachsen wir in der 5. Generation mit unseren Kunden. Unsere Kunden schätzen uns für Zuverlässigkeit, sorgfältige Ausführung und ein großes Leistungsspektrum aus einer Hand.'))
        + spot('film', 'Unser Film', 'Von der Skizze <em>zum Traumbad.</em>', 'Ein kurzer Einblick, wie wir arbeiten.', 'film.mp4', 'film.jpg')
        + tabs('leistungen', 'Leistungen', 'Sanitär, Heizung, Elektro <em>und Kundendienst.</em>', 'Was können wir für Sie tun?', [
            ('Bäder', 'l1.jpg', 'Badsanierung aus einer Hand, gemeinsam mit unserem Partnerbetrieb Fliesen Rehberg. Besondere Stärke: barrierefreie und altersgerechte Bäder, als zertifizierter generationenfreundlicher Betrieb.', ['Ebenerdige Duschen', 'Dusch-WC-Anlagen', 'Kleine Armaturen- und Porzellan-Ausstellung']),
            ('Heizung', 'l2.jpg', 'Neuinstallation, Austausch und Optimierung von Heizungsanlagen, mit der höchstmöglichen Energieeffizienz im Vordergrund.', ['Wärmepumpen', 'Brennwerttechnik', 'Solarthermie', 'Hydraulischer Abgleich']),
            ('Trinkwassertechnik', 'l3.jpg', 'Trinkwasser ist Lebensmittel Nummer eins. Durch kontinuierliche Weiterbildung sind wir stets auf dem neuesten Stand der Technik.', ['Strangsanierung', 'Legionellenvorbeugung', 'Enthärtungsanlagen']),
            ('Elektro', 'l4.jpg', 'Elektroinstallation, Sprech-, Telefon- und Netzwerkanlagen sowie der E-Check für Ihre Sicherheit.', ['E-Check und Wartung', 'Netzwerkanlagen']),
            ('Kundendienst', 'l5.jpg', 'Sie können sich auf uns verlassen. Unser Kundendienst ist für Sie da, in der Heizperiode auch mit Notdienst.', ['Wartung', 'Notdienst'])])
        + promo('foerderung', 'fd.jpg', 'Förderung', 'Wie viel Förderung <em>ist für Ihre Heizung drin?</em>',
                'Mit dem Förderrechner des Zentralverbands Sanitär Heizung Klima sehen Sie in wenigen Schritten, mit welchem Zuschuss Sie beim Heizungstausch rechnen können. Welche Heizung zu Ihrem Haus passt, besprechen wir gern persönlich.',
                ['Zuschuss oder Steuerbonus im Vergleich', 'Unverbindlich und kostenlos', 'Erst beraten, dann beauftragen'], 'Beratung anfragen', 'alt')
        + svc('spezial', 'Auch das können wir', 'Für Praxis, Labor <em>und Messe.</em>', 'Besondere Aufgaben, mit eingespieltem Team termingerecht umgesetzt.', [
            ('Arztpraxen und Dental-Labore', 'Anschluss von Behandlungsstühlen und zahntechnischen Geräten, in Kooperation mit Pluradent.'),
            ('Messebau', 'Für die Deutsche Messe AG schließen wir Messestände an Wasser und Abwasser an.'),
            ('Entwässerungstechnik', 'Hebeanlagen, Fettabscheider, Rückstauverschlüsse und schallgedämmte Rohrsysteme.')])
        + story('ueber', 'Wir sind Vesterling', 'Seit über 100 Jahren <em>in Hannover.</em>', [
            'Als mittelständischer Handwerksbetrieb sind wir seit 1920 in der 5. Generation mit unseren Kunden gewachsen. Seit vielen Jahrzehnten steht der Name Helmut Vesterling für erstklassige haustechnische Problemlösungen in Hannover und der Region.',
            'Mit ausgesuchtem und bestens geschultem Fachpersonal arbeiten wir jeden Tag daran, Ihre Ansprüche zu übertreffen.'],
            'ab.jpg', 'Das Team der Helmut Vesterling GmbH', cls='dk',
            tl=[('Helmut Vesterling', 'Geschäftsführer, Gas- und Wasserinstallateurmeister'), ('Michael Schenk', 'Abteilungsleiter Heizung, Installateur- und Heizungsbaumeister')])
        + contact(s) + footer(s))

P5, D5 = '#d7141c', '#0f2a5c'
S = SITES['vesterling'] = site(
    slug='vesterling-haustechnik-hannover', firma='Helmut Vesterling GmbH', web='vesterling-haustechnik.de', fonts='r36ve', branche='Sanitär und Heizung',
    title='Helmut Vesterling GmbH – Haustechnik in Hannover seit 1920', desc='Helmut Vesterling GmbH in Hannover-Kirchrode: Bäder, Heizung, Trinkwassertechnik, Elektro und Kundendienst. Meisterbetrieb in 5. Generation seit 1920.',
    tel='0511 523011', tel_i='+49511523011', mail='info@vesterling-haustechnik.de', adresse='Döhrbruch 66, 30559 Hannover', google=None,
    cta='Beratung anfragen', nav=[('Film', 'film'), ('Leistungen', 'leistungen'), ('Förderung', 'foerderung'), ('Über uns', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Notdienst 01.10. – 31.03.', 'Mo – Do 16:30 – 21, Fr 13 – 21 Uhr'), ('Wochenende / Feiertag', '9 – 21 Uhr')],
    form_opts=['Bad / Badsanierung', 'Heizung / Wärmepumpe', 'Förderung Heizungstausch', 'Trinkwasser', 'Elektro / E-Check', 'Kundendienst / Wartung', 'Sonstiges'],
    form_h3='Beratung anfragen', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Wir helfen <em>Ihnen gern.</em>', kt_p='Rufen Sie an oder schreiben Sie uns.',
    social=[('Instagram', 'https://www.instagram.com/helmut.vesterling.gmbh/')],
    vars=V.format(ink='#0f1d36', mute='#44506a', p=P5, pi='#fff', dk=D5, s2='#f1f4f9', fh='"Roboto Condensed",system-ui,sans-serif', fb='"Roboto",system-ui,sans-serif', lh=54, ft=D5),
    css=css_hw(P5, D5, '.h2,.hz h1{text-transform:uppercase;font-weight:800;letter-spacing:0}.promo .tag{background:#d7141c;color:#fff}.ft img{background:#fff;padding:6px 10px}'))
S['css2'] = hz(D5, P5, '#fff', 'rgba(255,255,255,.86)') + '.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz h1 em{color:#ff5a60}.hz .hz-big{color:rgba(255,255,255,.06)}'
S['bot'] = BOT('Tropfen', 'Ihr Haustechnik-Lotse', 'Vesterling', S, [
    ['Machen Sie Badsanierungen?', 'Ja, aus einer Hand mit unserem Partnerbetrieb Fliesen Rehberg, auch barrierefrei.'],
    ['Gibt es Förderung für meine Heizung?', 'Oft ja. Wir beraten Sie zu Zuschuss oder Steuerbonus beim Heizungstausch.'],
    ['Wie erreiche ich Sie?', 'Telefon 0511 523011 oder info@vesterling-haustechnik.de.']],
    ['#film', '#leistungen', '#foerderung', '#kontakt'])
S['logo'] = 'logo.png'
VE = R + 'vesterling/'
S['img'] = {'logo.png': (VE + 'img/i000.png', 520), 'h1.jpg': (VE + 'v/poster.jpg', 1800), 'h3.jpg': (VE + 'v/f2.jpg', 1800),
    'film.mp4': (VE + 'v/film16.mp4', 0), 'film.jpg': (VE + 'v/poster.jpg', 1600),
    'l1.jpg': I('vesterling', 21, 1522), 'l2.jpg': I('vesterling', 2, 1522), 'l3.jpg': I('vesterling', 19, 1522), 'l4.jpg': I('vesterling', 1, 1522), 'l5.jpg': I('vesterling', 3, 1522),
    'fd.jpg': I('vesterling', 26, 1522), 'ab.jpg': (VE + 'img/i011.png', 950)}
S['body'] = b_vesterling
