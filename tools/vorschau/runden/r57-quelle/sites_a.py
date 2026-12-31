"""Akquise DM 31.12.2026 · Handwerk: Malte Lagershausen GmbH (Salzgitter), Neemann Ideen in Farbe (Oldenburg),
Wilhelm Jung & Söhne (Langenhagen). Texte, Zahlen und Bilder nur von den eigenen Websites."""
from common import *
import glob as _g
SITES = {}
def D(k, n, w=1600, *m):
    f = _g.glob(f'{R}d/{k}/img/{n:03d}.*'); assert f, (k, n); return (f[0], w) + m
IMG = 'https://www.instagram.com/'

# ───────────── 1 · Malte Lagershausen GmbH, Salzgitter ─────────────
def b_lag(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 40%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 35%'}, big='SZ',
        ubar=[('Seit 1997', 'Fachbetrieb in Salzgitter'), ('20 Mitarbeitende', 'davon 5 Auszubildende'), ('Notdienst', 'für Kunden mit Wartungsvertrag')],
        ey='Malte Lagershausen GmbH · Salzgitter',
        h1='Heizung, Bad und Klima. <em>Aus Salzgitter.</em>',
        sub='Wärmepumpe, Photovoltaik, Solarthermie, Bad und Lüftung: Wir planen, installieren und warten Ihre Haustechnik in Salzgitter, Wolfenbüttel, Peine und Braunschweig.'))
        + facts([('1997', 'gegründet, seit 2011 Malte Lagershausen GmbH'), ('20', 'Mitarbeitende, davon 5 Azubis'), ('365 Tage', 'Notdienst für Wartungskunden')])
        + tabs('leistungen', 'Leistungen', 'Alles, was Ihr Haus <em>warm und sicher macht.</em>', 'Moderne und energieeffiziente Lösungen, auch in Bestandsbauten.', [
            ('Heizung', 'l1.jpg', 'Wir planen und installieren Einzellösungen und Komplettsysteme für Heizung und Warmwasser, mit modernen Wärmepumpen oder klassisch mit Gas und Öl. Und wir warten Ihre Anlage regelmäßig.', ['Wärmepumpe', 'Wartung']),
            ('Bad und Sanitär', 'l2.jpg', 'Von der ersten Skizze bis zur finalen Umsetzung: Badsanierung, barrierefreie Lösungen, Trink- und Abwasserinstallation und das schnelle Beheben von Verstopfungen.', ['Badsanierung', 'Barrierefrei']),
            ('Erneuerbare Energien', 'l3.jpg', 'Solarthermie für Warmwasser und Heizung, Photovoltaik für eigenen Strom. Ihr Dach prüfen wir vorher per Drohne, damit Größe und Platzierung passen.', ['Photovoltaik', 'Drohnen-Check']),
            ('Lüftung und Klima', 'l4.jpg', 'Zentrale oder dezentrale Lüftung gegen Feuchtigkeit und Schimmel, dazu Klimaanlagen. Als zertifizierter Betrieb mit Kälteschein.', ['Lüftung', 'Klimaanlage']),
            ('Fußbodenheizung', 'l5.jpg', 'Die ideale Wahl für modernes Wohnen: gleichmäßige Wärme ohne Heizkörper, perfekt zusammen mit einer Wärmepumpe.', [])], 'alt')
        + story('drohne', 'Photovoltaik und Solar', 'Erst messen, <em>dann montieren.</em>', [
            'Bevor eine Solaranlage aufs Dach kommt, schauen wir uns Ihr Dach mit modernster Drohnentechnik an. So bekommen wir präzise Daten und Bilder und planen Größe und Platzierung genau.',
            'Das Ergebnis: eine Anlage, die zu Ihrem Dach passt, und eine Planung ohne Überraschungen.'],
            'pv.jpg', 'Photovoltaik-Montage, Region Salzgitter', cls='dk', tl=[('Solarthermie', 'Warmwasser und Heizungsunterstützung'), ('Photovoltaik', 'Eigener Strom vom Dach')])
        + gallery('projekte', 'Aus unseren Projekten', 'Sauber verlegt, <em>sauber verbaut.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')])
        + promo('notdienst', 'nd.jpg', 'Wartungsvertrag', 'Notdienst, <em>wenn es drauf ankommt.</em>',
                'Heizung defekt, Wasserrohrbruch, Rohrverstopfung? Für Kunden mit Wartungsvertrag schicken wir schnellstmöglich eine Fachkraft. Der Vertrag läuft mindestens 12 Monate und sichert Ihnen regelmäßige Wartung.',
                ['Geschäftskunden rund um die Uhr', 'Privatkunden 6 bis 22 Uhr', '365 Tage im Jahr'], 'Wartungsvertrag anfragen', 'alt')
        + story('team', 'Über uns', 'Echtes Handwerk, <em>fest in der Region.</em>', [
            'Gegründet 1997 als Reinke + Franzke Wartungsservice GmbH, seit 2011 unter der Leitung von Malte Lagershausen. Heute arbeiten 20 Leute bei uns, davon 5 Auszubildende.',
            'Regelmäßige Weiterbildung hält unser Team auf dem neuesten Stand. Und weil wir in Salzgitter zu Hause sind, sind wir Premiumsponsor der Salzgitter Icefighters und unterstützen die JSG Innerstetal.'],
            'team.jpg', 'Das Team der Malte Lagershausen GmbH', rev=True, tl=[('Ausbildung', 'Anlagenmechaniker SHK'), ('Jobs', 'Fachkräfte im Kundendienst gesucht')])
        + contact(s) + footer(s))
P, DK = '#2b3590', '#161a3d'
S = SITES['lag'] = site(slug='lagershausen-heizung-sanitaer-salzgitter', firma='Malte Lagershausen GmbH', web='mlagershausen-gmbh.de', fonts='r12kmeyer', branche='Heizung und Sanitär', orte=['Salzgitter', 'Wolfenbüttel', 'Peine', 'Braunschweig'],
    title='Malte Lagershausen GmbH Salzgitter | Heizung, Sanitär, Solar, Klima', desc='Malte Lagershausen GmbH in Salzgitter: Heizung, Wärmepumpe, Bad und Sanitär, Photovoltaik, Solarthermie, Lüftung und Klima. Notdienst für Wartungskunden.',
    tel='0 53 41 – 33 5 61', tel_i='+49534133561', mail='info@mlagershausen-gmbh.de', adresse='Auf dem Berge 3, 38228 Salzgitter', google=None, cta='Beratung anfragen',
    nav=[('Leistungen', 'leistungen'), ('Solar', 'drohne'), ('Projekte', 'projekte'), ('Notdienst', 'notdienst'), ('Über uns', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '8:00 – 12:00 und 14:00 – 16:30 Uhr'), ('Fr', '8:00 – 13:30 Uhr')],
    form_opts=['Heizung / Wärmepumpe', 'Bad und Sanitär', 'Photovoltaik / Solarthermie', 'Lüftung und Klima', 'Wartungsvertrag', 'Sonstiges'],
    form_h3='Anfrage senden', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Was dürfen wir <em>für Sie tun?</em>', kt_p='Rufen Sie an oder schreiben Sie uns. Wir sitzen in Salzgitter-Lesse.', social=[('Instagram', IMG + 'mlagershausengmbh/'), ('Facebook', 'https://www.facebook.com/Maltelagershausen1')],
    logo_txt='LAGERSHAUSEN <b style="color:#d0283a">GMBH</b>',
    vars=V.format(ink='#161a3d', mute='#4a4f66', p=P, pi='#fff', dk=DK, s2='#eff1f8', fh='"Barlow Condensed",system-ui,sans-serif', fb='"Barlow",system-ui,sans-serif', lh=40, ft=DK),
    css=css_hw('#2b3590', DK, '.h2,.hz h1{font-weight:700;letter-spacing:0;line-height:1.02;text-transform:uppercase}.dk .h2 em{color:#ff6b7a;text-decoration:none}.ey{color:#d0283a}.dk .ey{color:#ff8b97}.lt-logo{font-family:var(--fh);font-weight:800;font-size:25px;letter-spacing:.04em}.promo .tag{background:#d0283a;color:#fff}') + RUND + FIX)
S['css2'] = hz(DK, '#ff8b97', '#fff', 'rgba(255,255,255,.86)') + '.hz h1{font-size:clamp(40px,5vw,80px)}.hz h1 em{color:#ff8b97}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz .hz-big{color:rgba(255,255,255,.06)}'
S['bot'] = BOT('Therma', 'Ihre Haustechnik-Lotsin', 'Lagershausen', S, [
    ['Bauen Sie Wärmepumpen ein?', 'Ja. Wir planen und installieren Wärmepumpen und warten auch klassische Gas- und Ölheizungen.'],
    ['Gibt es einen Notdienst?', 'Ja, für Kunden mit Wartungsvertrag: Geschäftskunden rund um die Uhr, Privatkunden 6 bis 22 Uhr, 365 Tage im Jahr.'],
    ['Wie erreiche ich Sie?', 'Telefon 0 53 41 – 33 5 61 oder info@mlagershausen-gmbh.de.']], ['#leistungen', '#drohne', '#notdienst', '#kontakt'])
S['img'] = {'h1.jpg': D('lag', 19), 'h2.jpg': D('lag', 24), 'h3.jpg': D('lag', 12),
    'l1.jpg': D('lag', 4), 'l2.jpg': D('lag', 26), 'l3.jpg': D('lag', 28), 'l4.jpg': D('lag', 30), 'l5.jpg': D('lag', 11),
    'pv.jpg': D('lag', 6, 0), 'g1.jpg': D('lag', 20), 'g2.jpg': D('lag', 27), 'g3.jpg': D('lag', 22), 'g4.jpg': D('lag', 21), 'g5.jpg': D('lag', 29), 'g6.jpg': D('lag', 32),
    'nd.jpg': D('lag', 31), 'team.jpg': D('lag', 37)}
S['body'] = b_lag

# ───────────── 2 · Neemann Ideen in Farbe, Oldenburg ─────────────
def b_nee(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 50%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 80%'}, big='Farbe', side='l',
        ubar=[('300 m²', 'Ausstellung in Oldenburg'), ('Denkmalpflege', 'Kirchen, Mühlen, Bahnhof'), ('Decke, Boden, Wand', 'und Fassade')],
        ey='Neemann Ideen in Farbe · Malermeister · Oldenburg',
        h1='Schönes, Ergreifendes <em>und Überraschendes.</em>',
        sub='Decke, Boden, Wand und Fassade, darum dreht sich unsere Welt. Ob Werterhaltung oder Neugestaltung: Wir gehen weit über die klassischen Gestaltungsbereiche hinaus.'))
        + tabs('leistungen', 'Leistungen', 'Gestaltung, <em>die man anfassen kann.</em>', 'Von der richtigen Material- und Farbwahl bis zur Wärmedämmung beraten wir Sie mit vielen Jahren Erfahrung.', [
            ('Lackspanndecken', 'l1.jpg', 'Glanz an der Decke, in wenigen Stunden installiert, mit eingebauten Lampen und einer überraschenden Farbvielfalt. Mit unserem Partner CILING.', ['Lichtdecke', 'Zweifarbig']),
            ('Denkmalpflege', 'l2.jpg', 'Instandhaltung, Instandsetzung, Rekonstruktion: Wir tun, was handwerklich und künstlerisch nötig ist, um ein Baudenkmal zu erhalten.', ['Restaurierung']),
            ('Fugenloses Bad', 'l3.jpg', 'Alte Fliesen müssen nicht raus. Wir überspachteln sie fugenlos und wasserbeständig, von Betonoptik bis mediterran.', ['Ohne Abriss']),
            ('Wandgestaltung', 'l4.jpg', 'Klassischer Anstrich, Tapete, Spachteltechnik, Rostoptik, Wandbild oder echte Kalligraphie. Manchmal reicht ein gut gewählter Farbton, tuchmatt gestrichen.', ['Kalligraphie', 'Spachteltechnik']),
            ('Deckengestaltung', 'l5.jpg', 'Einfarbig oder mehrfarbig, Deckenmalerei mit Himmel, Stuck und Deckenspiegel: damit der Blick nach oben Freude macht.', ['Stuck', 'Deckenmalerei']),
            ('Bodengestaltung', 'l6.jpg', 'Farbiger Estrich, kreative Bodenspachtelung, Bodenmalerei oder Designplanken. Mit Preisen auf dem Boden der Tatsachen.', [])], 'alt')
        + story('denkmal', 'Kundenprojekte', 'Restaurierung <em>mit Respekt.</em>', [
            'Am Hauptbahnhof Oldenburg haben wir eine Wand der Eingangshalle rekonstruiert und die historischen Bahnschaffnerhäuschen an den Bahnsteigen aufbereitet.',
            'Am Palais in Rastede haben wir die Fenster innen und außen originalgetreu aufgearbeitet, damit sie noch viele Jahre dem Wetter standhalten.'],
            'dm.jpg', 'Kirche Langwarden', cls='dk', tl=[('Hergen Neemann', 'geprüfter Restaurator und Sachverständiger'), ('Referenzen', 'Büntinghaus Leer, Kirche Langwarden, Peldemühle')])
        + gallery('referenzen', 'Referenzen', 'Von der Kirche <em>bis zur Mühle.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')])
        + promo('ausstellung', 'au.jpg', 'Ausstellung', '300 m² <em>zum Anfassen.</em>',
                'Material und Techniken nicht nur als Muster oder auf Bildern, sondern live: Sehen Sie sich zu unseren Öffnungszeiten selbst um oder vereinbaren Sie einen Termin, dann beraten wir Sie ohne Wartezeit.',
                ['Mo – Do 7:00 – 17:00 Uhr', 'Fr 7:00 – 14:30 Uhr', 'oder nach Vereinbarung'], 'Termin vereinbaren', 'alt')
        + team('team', 'Unser Team', 'Meister, Gesellen, <em>Nachwuchs.</em>', 'Kompetente Beratung und Sauberkeit stehen bei uns im Zentrum. Das ganze Team freut sich, von Ihnen zu hören.', [
            ('t1.jpg', 'Hergen Neemann', 'Malermeister, geprüfter Restaurator, öffentlich bestellter und vereidigter Sachverständiger, TÜV-geprüfter Schimmelsachverständiger'),
            ('t2.jpg', 'Mathias Müller', 'Geschäftsführer, Malermeister')])
        + contact(s) + footer(s))
P, DK = '#a8201f', '#231f1e'
S = SITES['nee'] = site(slug='neemann-ideen-in-farbe-oldenburg', firma='Neemann Ideen in Farbe GmbH', web='neemann-ideen.de', fonts='lucchese', branche='Malerbetrieb', orte=['Oldenburg'],
    title='Neemann Ideen in Farbe Oldenburg | Maler, Denkmalpflege, Spanndecken', desc='Neemann Ideen in Farbe, Malermeister in Oldenburg: Lackspanndecken, Denkmalpflege, fugenloses Bad, Wand-, Decken- und Bodengestaltung. 300 m² Ausstellung.',
    tel='(04 41) 30 758', tel_i='+4944130758', mail='info@neemann-ideen.de', adresse='Haselriege 2, 26125 Oldenburg', google=None, cta='Beratung anfragen',
    nav=[('Leistungen', 'leistungen'), ('Denkmalpflege', 'denkmal'), ('Referenzen', 'referenzen'), ('Ausstellung', 'ausstellung'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '7:00 – 17:00 Uhr'), ('Fr', '7:00 – 14:30 Uhr')],
    form_opts=['Lackspanndecke', 'Denkmalpflege', 'Fugenloses Bad', 'Wandgestaltung', 'Deckengestaltung', 'Bodengestaltung', 'Termin in der Ausstellung', 'Sonstiges'],
    form_h3='Beratung anfragen', form_p='Sagen Sie uns kurz, was Sie vorhaben. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Was wollen Sie <em>verwandeln?</em>', kt_p='Kommen Sie in die Ausstellung, rufen Sie an oder schreiben Sie uns.', social=[('Instagram', IMG + 'neemannideeninfarbe/')],
    logo_txt='neemann <b style="font-weight:400;font-size:.62em;letter-spacing:.12em;color:#a8201f">IDEEN IN FARBE</b>',
    vars=V.format(ink='#231f1e', mute='#5a5350', p=P, pi='#fff', dk=DK, s2='#f6f1ec', fh='"Cormorant Garamond",Georgia,serif', fb='"Jost",system-ui,sans-serif', lh=40, ft=DK),
    css=css_hw('#a8201f', DK, '.h2,.hz h1{font-weight:600;letter-spacing:-.005em;line-height:1.02}.dk .h2 em{color:#e9a58f;text-decoration:none;font-style:italic}.h2 em,.hz h1 em{font-style:italic}.ey{color:#a8201f;letter-spacing:.14em}.dk .ey{color:#e9a58f}.lt-logo{font-family:var(--fh);font-weight:700;font-size:30px;letter-spacing:.01em}.promo .tag{background:#a8201f;color:#fff}.tm .grid{grid-template-columns:repeat(2,minmax(0,380px));gap:28px}@media(max-width:820px){.tm .grid{grid-template-columns:1fr 1fr;gap:14px}}') + RUND + FIX)
S['css2'] = hz('#f3ebe3', P) + '.hz h1{font-size:clamp(40px,4.8vw,78px)}.hz .hz-big{font-family:var(--fh);font-style:italic;color:rgba(168,32,31,.08)}'
S['bot'] = BOT('Kobalt', 'Ihr Farb-Lotse', 'Neemann Ideen in Farbe', S, [
    ['Muss ich für ein neues Bad die Fliesen rausreißen?', 'Nein. Beim fugenlosen Bad überspachteln wir die alten Fliesen, wasserbeständig und ohne Fugen.'],
    ['Wie lange dauert eine Spanndecke?', 'Lackspanndecken sind in wenigen Stunden installiert, auf Wunsch mit eingebauten Lampen.'],
    ['Kann ich mir Muster ansehen?', 'Ja, in unserer 300 m² großen Ausstellung in der Haselriege 2, Mo – Do 7 – 17 Uhr, Fr 7 – 14:30 Uhr.']], ['#leistungen', '#denkmal', '#ausstellung', '#kontakt'])
S['img'] = {'h1.jpg': D('nee', 81), 'h2.jpg': D('nee', 86), 'h3.jpg': D('nee', 84),
    'l1.jpg': D('nee', 54), 'l2.jpg': D('nee', 76), 'l3.jpg': D('nee', 94), 'l4.jpg': D('nee', 104), 'l5.jpg': D('nee', 58), 'l6.jpg': D('nee', 116),
    'dm.jpg': D('nee', 83), 'g1.jpg': D('nee', 62), 'g2.jpg': D('nee', 86), 'g3.jpg': D('nee', 5), 'g4.jpg': D('nee', 63), 'g5.jpg': D('nee', 119), 'g6.jpg': D('nee', 87),
    'au.jpg': D('nee', 132), 't1.jpg': D('nee', 12, 900), 't2.jpg': D('nee', 14, 900)}
S['body'] = b_nee

# ───────────── 3 · Wilhelm Jung & Söhne GmbH, Langenhagen ─────────────
def b_jun(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 40%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 40%'}, big='1965',
        ubar=[('Seit 1965', 'Familienbetrieb in 3. Generation'), ('Bad und Heizung', 'alles aus einer Hand'), ('Vaillant', 'Kompetenzpartner')],
        ey='Wilhelm Jung & Söhne GmbH · Langenhagen',
        h1='Wir denken immer nur an das eine: <em>Ihre Zufriedenheit.</em>',
        sub='Ihr Konzeptanbieter für innovative Sanitär- und Heizungslösungen aus Hannover. Von der Planung bis zur Übergabe, seit über 60 Jahren.'))
        + duo('bereiche', 'Unsere Bereiche', 'Ein Haus, <em>vier Stärken.</em>', 'Fachleute für Sanitär, Heizung, Fliesen und Naturstein arbeiten zusammen mit Elektro- und Malermeisterbetrieben unter unserer Bauregie.', [
            ('Badsanierung', 'JungBad', 'w1.jpg', 'Von der ersten Idee bis zur letzten verlegten Fliese: Traumbad, barrierefreies Bad oder ein Fresh-up im Detail.', ['3D-Badplanung', 'Barrierefrei'], 'Bad anfragen'),
            ('Heizung und Energie', 'JungEnergie', 'w2.jpg', 'Raus aus Öl und Gas? Wir begleiten die Modernisierung von Anfang bis Ende, egal ob Wärme, Strom oder Mobilität.', ['Wärmepumpe', 'Förderung'], 'Heizung anfragen'),
            ('Kundendienst', 'JungService', 'w3.jpg', 'Tropfende Armaturen, defekte Hebeanlagen, geborstene Rohre: Unser Kundendienst ist an Ihrer Seite.', ['Reparatur', 'Wartung'], 'Termin anfragen'),
            ('Weiterbildung', 'JungAkademie', 'w4.jpg', 'Schulungen, Workshops und Mentoring für unser ganzes Team. Für beste Ergebnisse bei Ihnen zu Hause.', ['Schulungen', 'Mentoring'], 'Mehr erfahren')], 'alt')
        + story('bad', 'JungBad', 'Genial einfach. <em>Einfach genial.</em>', [
            'Wir sind Ihre Ansprechpartner von den ersten Ideen bis zur letzten verlegten Fliese. Hohe Ansprüche an Material, Gestaltung und Technik inklusive.',
            'Beratung, Planung und Ausführung aus einer Hand, ob Komplettsanierung oder kleine Veränderung. Denn auch Details haben eine verblüffende Wirkung auf den Gesamteindruck.'],
            'bad.jpg', 'Badplanung bei Jung & Söhne', cls='dk', tl=[('3D-Badplanung', 'Ihr Bad sehen, bevor es entsteht'), ('Ausstellung', 'Klusriede 18, Langenhagen')])
        + gallery('baeder', 'Bäder', 'Vom Wellness-Spa <em>bis zum Gäste-WC.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')])
        + story('geschichte', 'Seit 1965', 'Vom Kühlschrank-Händler <em>zum Komplettanbieter.</em>', [
            '1965 gründete Wilhelm Jung mit seinen Söhnen Julius und Rolf die Firma und verkaufte Öltanks, Öfen, Herde und Kühlschränke. 1970 kam der erste Installateurmeister und mit ihm Sanitär und Heizungsbau.',
            '1998 übernahm Oliver Jung nach der Meisterschule in dritter Generation, damals mit 5 Mitarbeitern. Heute ist Jung & Söhne Komplettanbieter für Bad und Heizung und ein großer Ausbildungsbetrieb.'],
            'gs.jpg', 'Oliver Jung bei der Planung', rev=True, tl=[('1965', 'Gründung durch Wilhelm Jung'), ('1998', 'Oliver Jung übernimmt')])
        + promo('team', 'tm.jpg', 'Karriere', 'Ein Team, <em>das zusammenhält.</em>',
                'Monteure, Fliesenleger, Kundendienst, Büro und Azubis: Bei Jung & Söhne arbeiten Profis Hand in Hand. Wir bilden Anlagenmechaniker SHK und Fliesenleger aus.',
                ['JungAkademie für Weiterbildung', 'Familienbetrieb in 3. Generation', 'Standort Langenhagen'], 'Jetzt bewerben', 'alt')
        + contact(s) + footer(s))
P, DK = '#ee7d00', '#1b1b1b'
S = SITES['jun'] = site(slug='jung-soehne-bad-heizung-langenhagen', firma='Wilhelm Jung & Söhne GmbH', web='jung-langenhagen.de', fonts='r10daelken', branche='Sanitär und Heizung', orte=['Langenhagen', 'Hannover'],
    title='Jung & Söhne Langenhagen | Bad und Heizung aus einer Hand seit 1965', desc='Wilhelm Jung & Söhne GmbH in Langenhagen bei Hannover: Badsanierung (JungBad), Heizungsmodernisierung (JungEnergie), Kundendienst. Familienbetrieb seit 1965.',
    tel='0511 737564', tel_i='+49511737564', mail='info@jung-langenhagen.de', adresse='Klusriede 18, 30851 Langenhagen', google=None, cta='Beratung anfragen',
    nav=[('Bereiche', 'bereiche'), ('JungBad', 'bad'), ('Bäder', 'baeder'), ('Geschichte', 'geschichte'), ('Karriere', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '8:00 – 16:00 Uhr'), ('Fr', '8:00 – 14:00 Uhr'), ('Notdienst', '8 – 18 Uhr, 365 Tage (Bestandskunden)')],
    form_opts=['Neues Bad / Badsanierung', 'Heizung modernisieren', 'Kundendienst / Reparatur', 'Bewerbung', 'Sonstiges'],
    form_h3='Anfrage senden', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Bad oder Heizung? <em>Sprechen wir drüber.</em>', kt_p='Rufen Sie an oder schreiben Sie uns kurz, was Sie vorhaben.', social=[('Instagram', IMG + 'w.jungundsoehne/')],
    logo='logo.png',
    vars=V.format(ink='#1b1b1b', mute='#4f4f4f', p=P, pi='#1b1b1b', dk=DK, s2='#f6f2ec', fh='"Oswald",system-ui,sans-serif', fb='"Open Sans",system-ui,sans-serif', lh=44, ft=DK),
    css=css_hw('#c96600', DK, '.h2,.hz h1{font-weight:600;letter-spacing:0;line-height:1.04;text-transform:uppercase}.dk .h2 em{color:#ffa142;text-decoration:none}.ey{color:#c96600}.dk .ey{color:#ffa142}.promo .tag{background:#ee7d00;color:#1b1b1b}') + RUND + FIX)
S['css2'] = hz(DK, '#ffa142', '#fff', 'rgba(255,255,255,.86)') + '.hz h1{font-size:clamp(34px,4.2vw,66px)}.hz h1 em{color:#ffa142}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz .hz-big{color:rgba(238,125,0,.12)}'
S['bot'] = BOT('Röhrli', 'Ihr Bad- und Heizungs-Lotse', 'Jung & Söhne', S, [
    ['Machen Sie das ganze Bad?', 'Ja. Von der Idee bis zur letzten Fliese, mit eigenen Fliesenlegern und Partnern für Elektro und Maler.'],
    ['Helfen Sie beim Heizungstausch?', 'Ja, JungEnergie begleitet die Modernisierung von Anfang bis Ende, inklusive Förderanträgen.'],
    ['Wann sind Sie erreichbar?', 'Mo – Do 8 – 16 Uhr, Fr 8 – 14 Uhr unter 0511 737564.']], ['#bereiche', '#bad', '#baeder', '#kontakt'])
S['img'] = {'logo.png': (f'{R}d/jun/img/001.webp', 600),
    'h1.jpg': D('jun', 74), 'h2.jpg': D('jun', 73), 'h3.jpg': D('jun', 81),
    'w1.jpg': D('jun', 87), 'w2.jpg': D('jun', 76), 'w3.jpg': D('jun', 77), 'w4.jpg': D('jun', 78),
    'bad.jpg': D('jun', 84), 'g1.jpg': D('jun', 85), 'g2.jpg': D('jun', 88), 'g3.jpg': D('jun', 91), 'g4.jpg': D('jun', 89), 'g5.jpg': D('jun', 90), 'g6.jpg': D('jun', 92),
    'gs.jpg': D('jun', 71), 'tm.jpg': D('jun', 79)}
S['body'] = b_jun
