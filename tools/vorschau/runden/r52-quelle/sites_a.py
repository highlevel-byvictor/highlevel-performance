"""Akquise DM 24.12.2026 · Handwerk: Vogeler Elektrotechnik (Emden), Heinz Ewald Bedachungen (Hannover), Paul Barzak GmbH (Gütersloh),
Germann Bedachungen (Nienburg), Markus Bücker Dachdeckermeister (Soest). Texte, Zahlen und Bilder nur von den eigenen Seiten bzw. dem eigenen Instagram."""
from common import *
import glob as _g
SITES = {}
def D(k, n, w=1600, *m):
    f = _g.glob(f'{R}d/{k}/img/{n:03d}.*'); assert f, (k, n); return (f[0], w) + m
def G(k, code, w=0, *m): return (f'{R}d/{k}/ig/{code}.jpg', w) + m
def W(name, w=1600, *m): return (f'{R}d/ger/wy/{name}', w) + m
WP = '.ft img{background:#fff;padding:8px 12px}'
IMG = 'https://www.instagram.com/'

# ───────────── 1 · Vogeler Elektrotechnik, Emden ─────────────
def b_vog(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 40%', 'h3.jpg': '50% 50%'}, big='⚡',
        ubar=[('Meisterbetrieb', 'in Emden'), ('KNX Partner', 'für Smart Home'), ('Ostfriesland', 'Privat und Gewerbe')],
        ey='Vogeler Elektrotechnik · Emden',
        h1='Strom vom eigenen Dach. <em>Aus Ostfriesland.</em>',
        sub='Elektroinstallation, Photovoltaik, Smart Home, Beleuchtung, Sicherheitstechnik und moderne Ladetechnik: Wir sorgen dafür, dass bei Ihnen alles läuft. Alles aus einer Hand.'))
        + story('pv', 'Photovoltaik', 'Tagsüber geerntet, <em>abends genutzt.</em>', [
            'Bei diesem Projekt haben wir die schwarzen PV-Module links und rechts vom Backsteingiebel montiert. Der Giebel bleibt der Hingucker, das Dach liefert den Strom.',
            'Mit einem Batteriespeicher nutzen Sie Ihren Sonnenstrom auch dann, wenn die Sonne weg ist. Und mit Notstromversorgung bleibt beim Stromausfall nicht gleich alles dunkel.'],
            'pv1.jpg', 'PV-Anlage am Backsteingiebel, Ostfriesland', tl=[('Speicher', 'Modular, mehrphasig, erweiterbar'), ('Notstrom', 'Damit es beim Ausfall hell bleibt')], cls='alt')
        + svc('leistungen', 'Leistungen', 'Alles, was <em>Strom braucht.</em>', 'Für Privatkunden und Gewerbe in Emden und ganz Ostfriesland.', [
            ('Elektroinstallation', 'Vom Neubau bis zur Sanierung. Leitungen vorbereiten, bevor der Estrich kommt, inklusive.'),
            ('Photovoltaik', 'Planung und Montage Ihrer PV-Anlage, auf Wunsch mit Speicher und Notstrom.'),
            ('E-Mobilität', 'Ladetechnik für Ihr Elektroauto, sauber in die Hausinstallation eingebunden.'),
            ('Smart Home', 'Als KNX Partner vernetzen wir Licht, Heizung und Sicherheit.'),
            ('Netzanalyse', 'Neu bei uns: Messen, verstehen, optimieren. Gegen hohe Stromkosten und unerklärliche Störungen.'),
            ('Boots- und Schiffselektrik', 'Auch auf dem Wasser sind wir für Sie da.')], 'dk')
        + gallery('projekte', 'Aus dem Alltag', 'Echte Baustellen, <em>echtes Team.</em>', [
            ('g1.jpg', '', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', '', '50% 25%')])
        + story('team', 'Familienbetrieb', 'Ein Team, <em>das Spaß hat.</em>', [
            'Wir bringen Energie ins Spiel: effizient, modern und mit vollem Einsatz. Für jede Herausforderung haben wir die passende Lösung.',
            'Neue Maschinen, Weihnachtsfeier, Geburtstage: Bei uns arbeitet ein Team, das zusammenhält. Das merken Sie auch auf Ihrer Baustelle.'],
            'team.jpg', 'Das Team von Vogeler Elektrotechnik', rev=True, tl=[('Emden', 'Gelsenkirchener Straße 11a'), ('Kontakt', 'Telefon oder Kontaktformular')])
        + contact(s) + footer(s))
P, DK = '#1597d1', '#1d2329'
S = SITES['vog'] = site(slug='vogeler-elektrotechnik-emden', firma='Vogeler Elektrotechnik', web='vogeler-elektrotechnik.de und dem Instagram-Account', fonts='r12kmeyer', branche='Elektrotechnik', orte=['Emden', 'Ostfriesland'],
    title='Vogeler Elektrotechnik Emden | Elektro, Photovoltaik, Smart Home', desc='Vogeler Elektrotechnik, Meisterbetrieb in Emden: Elektroinstallation, Photovoltaik mit Speicher, E-Mobilität, KNX Smart Home und Netzanalyse in Ostfriesland.',
    tel='04921 / 669 81 32', tel_i='+4949216698132', mail='info@vogeler-elektrotechnik.de', adresse='Gelsenkirchener Straße 11a, 26723 Emden', google=None, cta='Anfrage senden',
    nav=[('Photovoltaik', 'pv'), ('Leistungen', 'leistungen'), ('Projekte', 'projekte'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Telefon', '04921 / 669 81 32'), ('E-Mail', 'info@vogeler-elektrotechnik.de')],
    form_opts=['Photovoltaik / Speicher', 'Elektroinstallation', 'E-Mobilität', 'Smart Home', 'Netzanalyse', 'Sonstiges'],
    form_h3='Kontaktanfrage', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Wo dürfen wir <em>Strom hinbringen?</em>', kt_p='Rufen Sie an oder schreiben Sie uns kurz, was Sie vorhaben.', social=[('Instagram', IMG + 'vogeler_elektrotechnik_emden/')], logo='logo.png',
    vars=V.format(ink='#1d2329', mute='#4a535c', p=P, pi='#fff', dk=DK, s2='#eef5f9', fh='"Barlow Condensed",system-ui,sans-serif', fb='"Barlow",system-ui,sans-serif', lh=46, ft=DK),
    css=css_hw('#0d77a8', DK, '.h2,.hz h1{font-weight:700;letter-spacing:0;line-height:1.02;text-transform:uppercase}.dk .h2 em{color:#5cc3f0;text-decoration:none}.ey{color:#0d6f9c}.dk .ey{color:#5cc3f0}' + WP) + RUND + FIX)
S['css2'] = hz(DK, '#5cc3f0', '#fff', 'rgba(255,255,255,.86)') + '.hz h1{font-size:clamp(42px,5.4vw,86px)}.hz h1 em{color:#5cc3f0}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz .hz-big{color:rgba(92,195,240,.14)}'
S['bot'] = BOT('Volta', 'Ihr Strom-Lotse', 'Vogeler Elektrotechnik', S, [
    ['Bauen Sie auch Speicher ein?', 'Ja. Photovoltaik mit Batteriespeicher und auf Wunsch mit Notstromversorgung.'],
    ['Machen Sie Smart Home?', 'Ja, wir sind KNX Partner.'],
    ['Wie erreiche ich Sie?', 'Telefon 04921 / 669 81 32 oder per E-Mail an info@vogeler-elektrotechnik.de.']], ['#pv', '#leistungen', '#projekte', '#kontakt'])
S['img'] = {'logo.png': (f'{R}d/vog/img/003.jpg', 600, 'trim'),
    'h1.jpg': G('vog', 'C_Nl9azNfuS'), 'h2.jpg': G('vog', 'DgpiwB8RNMC', 0, (0, 0, .5, .5)), 'h3.jpg': G('vog', 'DeNDaxWu-4g'),
    'pv1.jpg': G('vog', 'DgpiwB8RNMC'),
    'g1.jpg': G('vog', 'DgpiwB8RNMC', 0, (.5, 0, 1, .5)), 'g2.jpg': G('vog', 'Dg0NALNt_QC', 0, (0, 0, .5, 1)), 'g3.jpg': G('vog', 'Dg0NALNt_QC', 0, (.5, 0, 1, 1)),
    'g4.jpg': G('vog', 'DeNDaxWu-4g'), 'g5.jpg': G('vog', 'DgpiwB8RNMC', 0, (0, .5, .5, 1)), 'g6.jpg': G('vog', 'DfSrRTZuUVK'),
    'team.jpg': G('vog', 'C_Nl9azNfuS')}
S['body'] = b_vog

# ───────────── 2 · Heinz Ewald Bedachungen, Hannover ─────────────
def b_ewa(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 60%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 40%'}, big='1929', side='l',
        ubar=[('Seit 1929', 'Dachdecker-Meisterbetrieb'), ('1.400 m²', 'eigene Dachgärten in Linden'), ('21', 'Mitarbeitende')],
        ey='Heinz Ewald GmbH · Dachdecker · Hannover',
        h1='Dachdecker. Meisterbetrieb. <em>Öko. Logisch.</em>',
        sub='Gründach, Photovoltaik und energetische Sanierung: Wir sind die Handwerker für ein gutes Klima in Hannover und Umgebung.'))
        + facts([('Seit 1988', 'Dachbegrünungen'), ('Seit 1996', 'Photovoltaikanlagen'), ('2024', 'nominiert für den „Blauen Kompass“ des Bundesumweltministeriums')])
        + tabs('leistungen', 'Wir können', 'Ein Dach kann <em>mehr als dicht sein.</em>', 'Mehrfach genutzte Dächer schützen vor Starkregen und Hitze und steigern den Wert des Gebäudes.', [
            ('Dachbegrünung', 'l1.jpg', 'Grasdach, Sedum, Kräuter und Gemüse: Grüne Dächer filtern die Luft, kühlen im Sommer, halten Regenwasser zurück und schützen die Abdichtung.', ['Extensiv', 'Dachgarten']),
            ('Photovoltaik', 'l2.jpg', 'Beratung, Planung und Montage: Aufdach, integriert, aufgeständert oder als Solarfassade. Mit Speicher machen Sie sich unabhängiger von steigenden Strompreisen.', ['Aufdach', 'Speicher']),
            ('Solargründach', 'l3.jpg', 'Begrünung und Solar zusammen: Das Grün schützt die Module vor Überhitzung, die Module liefern Strom.', []),
            ('Energetisch sanieren', 'l4.jpg', 'Diffusionsoffen und hinterlüftet dämmen. So schließen wir bauphysikalische Probleme von vornherein aus.', ['Dach', 'Fassade']),
            ('Nistanlagen', 'l5.jpg', 'Bei Sanierungen gehen Nistplätze verloren. Wir schaffen Ausgleich, zum Beispiel für Mauersegler und Dohlen.', ['Artenschutz'])], 'alt')
        + story('dachgarten', 'Offener Dachgarten', 'Grüne Oasen <em>über der Stadt.</em>', [
            'Auf unseren Dachgärten in der Straße Im Lämpchen wachsen Gemüse und mediterrane Kräuter, dazu Lounge-Plätze, Teiche, Totholz und Sandlinsen. Bunte Blüten locken Insekten an.',
            'Unser rund 50 Jahre altes Holzlager haben wir 2023 zum Retentionsdach umgebaut: Es fängt Starkregen auf und produziert Strom. Besuchen Sie uns auch 2027 wieder, der Termin kommt im Januar.'],
            'dg.jpg', 'Aus unseren Projekten', cls='dk', tl=[('1.400 m²', 'Dachgarten zum Anschauen'), ('Vorträge', '„SolarGründach“ und „Vegetable Roof“')])
        + gallery('projekte', 'Projekte', 'Von der Gaube <em>bis zum Solarcarport.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')])
        + promo('lastenrad', 'lr.jpg', 'Verkehrswende', 'Ihr Dachdecker <em>kommt per Lastenrad.</em>',
                'Buchen Sie für Ihre Dacharbeiten unsere Dachdecker per Lastenrad. Bestellen Sie die Verkehrswende.',
                ['Für kleinere Dacharbeiten', 'Leise und ohne Abgase', 'In Hannover'], 'Anfrage senden', 'alt')
        + team('team', 'Wir sind', 'Familienbetrieb <em>in 3. Generation.</em>', 'Gegründet 1929 von Erich Ewald. Jörg Ewald hat die Firma 1988 von seinem Vater Heinz Ewald übernommen.', [
            ('t1.jpg', 'Jörg Ewald', 'Dachdeckermeister, Fachplaner für Dachbegrünung, Photovoltaik und Klimafolgenanpassung'),
            ('t2.jpg', 'Silke Ewald', 'Dipl.-Ing. (FH), Bauingenieurin, Fachplanerin für Umwelt- und Gesundheitsschutz im Bauwesen')])
        + contact(s) + footer(s))
P, DK = '#3e8e2e', '#18231a'
S = SITES['ewa'] = site(slug='ewald-bedachungen-hannover', firma='Heinz EWALD GmbH', web='ewaldbedachungen.de', fonts='r14alb', branche='Dachdeckerei', gruendung=1929, orte=['Hannover'],
    title='Ewald Bedachungen Hannover | Gründach, Photovoltaik, Dach', desc='Heinz Ewald GmbH, Dachdecker-Meisterbetrieb in Hannover seit 1929: Dachbegrünung, Photovoltaik, Solargründach, energetische Sanierung und Nistanlagen.',
    tel='0511 / 42 16 52', tel_i='+49511421652', mail='mail@ewaldbedachungen.de', adresse='Im Lämpchen 19, 30459 Hannover', google=None, cta='Beratung anfragen',
    nav=[('Leistungen', 'leistungen'), ('Dachgarten', 'dachgarten'), ('Projekte', 'projekte'), ('Lastenrad', 'lastenrad'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '8:00 – 16:00 Uhr')], form_opts=['Dachbegrünung', 'Photovoltaik', 'Solargründach', 'Energetische Sanierung', 'Nistanlagen', 'Dacharbeiten per Lastenrad', 'Sonstiges'],
    form_h3='Beratung anfragen', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Was soll <em>Ihr Dach können?</em>', kt_p='Rufen Sie an oder schreiben Sie uns kurz, was Sie vorhaben.', social=[('Instagram', IMG + 'gruendach24/')], logo_txt='HEINZ <b style="color:#7bc96a">EWALD</b>',
    vars=V.format(ink='#18231a', mute='#4a5549', p=P, pi='#fff', dk=DK, s2='#f1f5ee', fh='"Bitter",Georgia,serif', fb='"Source Sans 3",system-ui,sans-serif', lh=40, ft=DK),
    css=css_hw('#2f7a22', DK, '.h2,.hz h1{font-weight:700;line-height:1.06}.dk .h2 em{color:#9fdc8e;text-decoration:none}.dk .ey{color:#9fdc8e}.promo .tag{background:#3e8e2e;color:#fff}.lt-logo{font-family:var(--fh);font-weight:800;font-size:26px;letter-spacing:.04em}.tm .grid{grid-template-columns:repeat(2,minmax(0,380px));gap:28px}@media(max-width:820px){.tm .grid{grid-template-columns:1fr 1fr;gap:14px}}') + RUND + FIX)
S['css2'] = hz('#eef4ea', P) + '.hz h1{font-size:clamp(38px,4.6vw,72px)}'
S['bot'] = BOT('Sedum', 'Ihr Gründach-Lotse', 'Ewald Bedachungen', S, [
    ['Wird Dachbegrünung gefördert?', 'Viele Städte fördern sie. Wir unterstützen Sie zum Beispiel bei Dachbegrünungen in Hannover und Hamburg.'],
    ['Geht Gründach mit Photovoltaik?', 'Ja, als Solargründach. Das Grün schützt die Module vor Überhitzung.'],
    ['Wann sind Sie erreichbar?', 'Montag bis Freitag 8 bis 16 Uhr unter 0511 / 42 16 52.']], ['#leistungen', '#dachgarten', '#projekte', '#kontakt'])
S['img'] = {'h1.jpg': D('ewa', 192), 'h2.jpg': D('ewa', 180, 1600), 'h3.jpg': D('ewa', 197, 1600),
    'l1.jpg': D('ewa', 179), 'l2.jpg': D('ewa', 105), 'l3.jpg': D('ewa', 186), 'l4.jpg': D('ewa', 268), 'l5.jpg': D('ewa', 18),
    'dg.jpg': D('ewa', 181, 0), 'g1.jpg': D('ewa', 111), 'g2.jpg': D('ewa', 187), 'g3.jpg': D('ewa', 263), 'g4.jpg': D('ewa', 104), 'g5.jpg': D('ewa', 294), 'g6.jpg': D('ewa', 178),
    'lr.jpg': D('ewa', 16), 't1.jpg': D('ewa', 107, 900, (.2, 0, .75, 1)), 't2.jpg': D('ewa', 13, 600)}
S['body'] = b_ewa

# ───────────── 3 · Paul Barzak GmbH, Gütersloh ─────────────
def b_bar(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 55%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 40%'}, big='1966',
        ubar=[('Seit 1966', 'Meisterbetrieb in Gütersloh'), ('2. Generation', 'Bertram Barzak seit 1999'), ('In- und Ausland', 'für Privat und Gewerbe')],
        ey='Paul Barzak GmbH · Sanitär und Heizung · Gütersloh',
        h1='Kompetenz und Innovation <em>aus einer Hand.</em>',
        sub='Heizung, Bad, Klima und die gebäudetechnische Versorgung ganzer Unternehmen: Wir planen, montieren und halten instand.'))
        + spot('film', 'Imagefilm', 'Lernen Sie uns <em>kennen.</em>', 'Werkstatt, Baustelle, Team: In zwei Minuten sehen Sie, wer bei Barzak für Sie arbeitet.', 'film.mp4', 'film.jpg')
        + tabs('leistungen', 'Gebäudetechnik', 'Individuelle Lösungen, <em>maßgeschneidert.</em>', 'Wir entwickeln wirtschaftliche und umweltgerechte Lösungen auf hohem Niveau.', [
            ('Wärmetechnik', 'l1.jpg', 'Brennwerttechnik, Holzheizungen, Wärmepumpen, Blockheizkraftwerke und Brennstoffzellen. Dazu der normierte Heizungs-Check durch zertifizierte Mitarbeiter.', ['Wärmepumpe', 'Heizungs-Check']),
            ('Bad und Sanitär', 'l2.jpg', 'Vom Waschtisch bis zum kompletten Bad. Lassen Sie sich in unserem Showroom inspirieren.', ['Showroom']),
            ('Kälte und Klima', 'l3.jpg', 'Kälte- und Klimatechnik für Wohnung, Büro und Gewerbe.', []),
            ('Rohrleitungstechnik', 'l4.jpg', 'Planung und Montage auch großer Rohrleitungen, dazu Kanalspülung.', ['Kanalspülung']),
            ('Solartechnik', 'l5.jpg', 'Sonnenwärme für Warmwasser und Heizung, kombinierbar mit Ihrer Heizungsanlage.', [])], 'alt')
        + promo('mobil', 'mo.jpg', 'Mobile Heizungen', 'Wärme, <em>wenn die Heizung ausfällt.</em>',
                'Unsere mobilen Heizzentralen im Container überbrücken Ausfall, Umbau oder Sanierung. Energieeffizient, sicher und schnell vor Ort.',
                ['Flexible Einsatzbereitschaft', 'Kostenloses Beratungsgespräch', 'Für Privat und Gewerbe'], 'Beratung anfragen')
        + gallery('referenzen', 'Referenzen', 'Gebaut, montiert, <em>in Betrieb.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')], 'alt')
        + svc('service', 'Service', 'Damit alles läuft, <em>wie es soll.</em>', 'Schnelligkeit und Zuverlässigkeit haben bei uns höchste Priorität.', [
            ('Reparaturen', 'Wir erledigen notwendige Reparaturen rund um Heizung, Sanitär und Haustechnik.'),
            ('Jährliche Wartung', 'Für Ihre Öl- oder Gasheizung, nach Terminabsprache.'),
            ('Wartungsvertrag', 'Günstiger als anfallende Reparaturen und wichtig für Versicherungsleistungen im Schadensfall.'),
            ('Heizungsrechner', 'In nur 5 Minuten zu Ihrem persönlichen Angebot. Unkompliziert und kostenlos.'),
            ('Förderprogramme', 'Wir sagen Ihnen, welche Förderung für Ihre neue Heizung infrage kommt.'),
            ('Gewerbe', 'Planung, Montage und Instandhaltung der gesamten Gebäudetechnik.')], 'dk')
        + promo('karriere', 'ka.jpg', 'Stellenangebote', 'Kommen Sie <em>in unser Team.</em>',
                'Wir suchen Anlagenmechaniker (m/w/d), einen Technischen Systemplaner (m/w/d) und bilden Anlagenmechaniker für Sanitär, Heizung und Klima aus.',
                ['Cooles Team, faire Bezahlung', 'Echte Wertschätzung', 'Standort Gütersloh'], 'Jetzt bewerben', 'alt')
        + contact(s) + footer(s))
P, DK = '#1f4fa3', '#14213a'
S = SITES['bar'] = site(slug='barzak-sanitaer-heizung-guetersloh', firma='Paul Barzak GmbH', web='barzak.de', fonts='r12bsb', branche='Sanitär / Heizung', gruendung=1966, orte=['Gütersloh'],
    title='Barzak Gütersloh | Sanitär, Heizung, Gebäudetechnik', desc='Paul Barzak GmbH in Gütersloh seit 1966: Wärmetechnik, Wärmepumpen, Bad und Sanitär, Klima, Rohrleitungstechnik, mobile Heizungen und Wartungsservice.',
    tel='05241 / 68 80 80', tel_i='+495241688080', mail='post@barzak.de', adresse='Dieselstraße 78, 33334 Gütersloh', google=None, cta='Anfrage senden',
    nav=[('Film', 'film'), ('Leistungen', 'leistungen'), ('Mobile Heizung', 'mobil'), ('Referenzen', 'referenzen'), ('Service', 'service'), ('Karriere', 'karriere'), ('Kontakt', 'kontakt')],
    hours=[('Telefon', '05241 / 68 80 80'), ('E-Mail', 'post@barzak.de')], form_opts=['Heizung / Wärmepumpe', 'Bad / Sanitär', 'Klima', 'Mobile Heizung', 'Wartung / Reparatur', 'Gewerbe', 'Bewerbung', 'Sonstiges'],
    form_h3='Anfrage senden', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Sprechen Sie <em>mit uns.</em>', kt_p='Rufen Sie an oder schreiben Sie uns kurz, was Sie vorhaben.', social=[('Instagram', IMG + 'barzakgebaeudetechnik/')], logo='logo.png',
    vars=V.format(ink='#14213a', mute='#4a5568', p=P, pi='#fff', dk=DK, s2='#eff3f9', fh='"Sora",system-ui,sans-serif', fb='"Inter",system-ui,sans-serif', lh=44, ft=DK),
    css=css_hw(P, DK, '.h2,.hz h1{font-weight:700;letter-spacing:-.02em;line-height:1.05}.h2 em,.hz h1 em{color:#3aa655}.dk .h2 em{color:#7fd494;text-decoration:none}.dk .ey{color:#7fd494}.promo .tag{background:#3aa655;color:#fff}' + WP) + RUND + FIX)
S['css2'] = hz('#eef3fa', P) + '.hz h1{font-size:clamp(36px,4.4vw,68px)}'
S['bot'] = BOT('Therme', 'Ihr Heizungs-Lotse', 'Barzak', S, [
    ['Haben Sie mobile Heizungen?', 'Ja, mobile Heizzentralen im Container, zum Beispiel bei Ausfall oder Umbau.'],
    ['Lohnt ein Wartungsvertrag?', 'Er ist günstiger als anfallende Reparaturen und sichert Versicherungsleistungen im Schadensfall.'],
    ['Wie erreiche ich Sie?', 'Telefon 05241 / 68 80 80 oder post@barzak.de.']], ['#film', '#leistungen', '#mobil', '#kontakt'])
S['img'] = {'logo.png': D('bar', 2, 0, 'alphacrop'), 'h1.jpg': D('bar', 8), 'h2.jpg': D('bar', 31, 1400), 'h3.jpg': D('bar', 21, 1600), 'film.mp4': (f'{R}d/bar/film.mp4', 0), 'film.jpg': (f'{R}d/bar/frame60.jpg', 1600),
    'l1.jpg': D('bar', 26, 0), 'l2.jpg': D('bar', 38, 0), 'l3.jpg': D('bar', 25, 0), 'l4.jpg': D('bar', 44, 0), 'l5.jpg': D('bar', 28, 0),
    'mo.jpg': D('bar', 30, 1400), 'g1.jpg': D('bar', 12), 'g2.jpg': D('bar', 32, 1200), 'g3.jpg': D('bar', 36, 0), 'g4.jpg': D('bar', 39, 0), 'g5.jpg': D('bar', 41, 0), 'g6.jpg': D('bar', 13),
    'ka.jpg': D('bar', 45)}
S['body'] = b_bar

# ───────────── 4 · Germann Bedachungen, Nienburg (Du-Form wie auf der eigenen Seite) ─────────────
def b_ger(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 60%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 40%'}, big='NI',
        ubar=[('Meisterbetrieb', 'Dachdecker in Nienburg'), ('VELUX', 'Experten seit 2022'), ('Sturmschaden', 'schnell gesichert')],
        ey='Germann Bedachungen und Holzbau · Nienburg',
        h1='Dein Dach in <em>Meisterhand.</em>',
        sub='Steildach, Flachdach, Gründach, Fassade und Bauklempnerei: Von der kleinsten Reparatur bis zur Komplettsanierung ist unser Meisterbetrieb an deiner Seite.'))
        + scroller('leistungen', 'Leistungen', 'Alles rund <em>ums Dach.</em>', 'Basierend auf intensiver Beratung, ausführlicher Planung, sorgsamer Materialauswahl und fachgerechter Montage.', [
            ('Steildächer', 'l1.jpg', 'Tondachziegel, Schiefer, Betondachsteine, Stehfalz, Bitumenschindeln und Wellplatten.', '50% 50%'),
            ('Flach- und Gründächer', 'l2.jpg', 'Bitumen, EPDM und Flüssigkunststoff. Dazu extensive und intensive Dachbegrünung.', '50% 50%'),
            ('Bauklempnerei', 'l3.jpg', 'Dachentwässerung, Dächer und Fassaden aus Zink, Kupfer, Blei und Aluminium.', '50% 50%'),
            ('Dachfenster', 'l4.jpg', 'VELUX-Fenster, Hitze- und Sichtschutz, Lichtkuppeln und Lichtbänder.', '50% 50%'),
            ('Terrassen und Balkone', 'l5.jpg', 'Überdachungen, Abdichtungen und Beläge aus Holz, WPC, Beton oder Ton.', '50% 50%'),
            ('Dämmung', 'l6.jpg', 'Zwischensparren, Aufsparren und Gefälledämmung nach GEG und KfW.', '50% 50%')], 'alt')
        + story('sturm', 'Service', 'Sturmschaden? <em>Wir schaffen neue Sicherheiten.</em>', [
            'Nach dem Sturm zählt jede Stunde. Wir sichern dein Dach, regulieren den Schaden und reparieren fachgerecht.',
            'Dazu Wartung, Reparaturen und die Reinigung von Dachrinnen und Fallrohren. Damit im Herbst nicht schon in der Dachrinne geangelt werden kann.'],
            'st.jpg', 'Germann Bedachungen auf der Baustelle', tl=[('Wartung', 'Dachrinnen, Fallrohre, Dachflächen'), ('Reparatur', 'von klein bis Komplettsanierung')])
        + promo('projekt', 'pj.jpg', 'Projekt', 'Stadtvilla <em>mit Dachschmuck.</em>',
                'Komplett neu eingedeckt mit Meyer-Holsen Zwilling Terra braun, Rinnen und Mauerabdeckungen aus Zinkblech, mehrere VELUX Dachfenster inklusive VELUX CABRIO. Obendrauf: eine Wetterfahne mit Jahreszahl und eine Turmspitze.',
                ['Nicht brennbare Dachbahn Skytech Pro XL', 'VELUX CABRIO als Dachbalkon', 'Wetterfahne und Turmspitze'], 'Projekt anfragen', 'dk')
        + gallery('galerie', 'Galerie', 'Dächer aus <em>Nienburg und Umgebung.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%'),
            ('g7.jpg', 'h2r', '50% 50%'), ('g8.jpg', 'h2r', '50% 50%')])
        + team('team', 'Ansprechpartner', 'Lerne uns <em>kennen.</em>', 'Gerne entwickeln wir für dich individuelle Konzepte, um deine Wünsche zu verwirklichen.', [
            ('t1.jpg', 'Patrick Sieling', 'Dachdeckermeister, Geschäftsführer'), ('t2.jpg', 'Bosse Müller', 'Projektleiter')])
        + promo('karriere', 'ka.jpg', 'Jobs', 'Willst du mit uns <em>hoch hinaus?</em>',
                'Wir suchen Verstärkung für unser Team in Nienburg und bilden Dachdecker aus. Gute Arbeit, gute Leute, gute Laune.',
                ['Ausbildung zum Dachdecker', 'Starkes Team auf der Baustelle', 'Regional in Nienburg'], 'Jetzt bewerben', 'alt')
        + contact(s) + footer(s))
P, DK = '#c4561a', '#2a2e33'
S = SITES['ger'] = site(slug='germann-bedachungen-nienburg', firma='Germann Bedachungen und Holzbau GmbH', web='germann-bedachungen.de', fonts='r14bec', branche='Dachdeckerei', orte=['Nienburg'], du=True,
    title='Germann Bedachungen Nienburg | Dachdecker Meisterbetrieb', desc='Germann Bedachungen und Holzbau GmbH, Dachdecker-Meisterbetrieb in Nienburg: Steildach, Flachdach, Gründach, Bauklempnerei, VELUX, Dämmung und Sturmschadenservice.',
    tel='05021 / 6 26 05', tel_i='+49502162605', mail='info@germann-bedachungen.de', adresse='Nienburger Damm 6, 31582 Nienburg', google=None, cta='Anfrage senden',
    nav=[('Leistungen', 'leistungen'), ('Sturmschaden', 'sturm'), ('Projekt', 'projekt'), ('Galerie', 'galerie'), ('Team', 'team'), ('Jobs', 'karriere'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '8:00 – 13:00 Uhr'), ('Mo – Do', '13:30 – 17:00 Uhr')], form_opts=['Steildach', 'Flachdach / Gründach', 'Sturmschaden', 'VELUX / Dachfenster', 'Bauklempnerei', 'Terrasse / Balkon', 'Bewerbung', 'Sonstiges'],
    form_h3='Anfrage senden', form_p='Sag uns kurz, worum es geht. Wir melden uns bei dir.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Was dürfen wir <em>für dich decken?</em>', kt_p='Ruf an oder schreib uns kurz, was du vorhast.', social=[('Instagram', IMG + 'germann_bedachungen_nienburg/')], logo='logo.png',
    vars=V.format(ink='#22262b', mute='#4d535a', p=P, pi='#fff', dk=DK, s2='#f6f2ee', fh='"Barlow Condensed",system-ui,sans-serif', fb='"Heebo",system-ui,sans-serif', lh=60, ft=DK) + DKHD.format(c=DK),
    css=css_hw('#b04c14', DK, '.h2,.hz h1{font-weight:700;letter-spacing:.005em;line-height:1.02;text-transform:uppercase}.dk .h2 em{color:#f0894f;text-decoration:none}.dk .ey{color:#f0894f}.promo .tag{background:#c4561a;color:#fff}.tm .grid{grid-template-columns:repeat(2,minmax(0,380px));gap:28px}@media(max-width:820px){.tm .grid{grid-template-columns:1fr 1fr;gap:14px}}.hd nav a{color:#fff}') + RUND + FIX)
S['css2'] = hz(DK, '#f0894f', '#fff', 'rgba(255,255,255,.86)') + '.hz h1{font-size:clamp(46px,5.8vw,92px)}.hz h1 em{color:#f0894f}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz .hz-big{color:rgba(240,137,79,.12)}'
S['bot'] = BOTDU('Ziegel', 'Dein Dach-Lotse', 'Germann Bedachungen', S, [
    ['Hilfe bei Sturmschaden?', 'Ja, wir sichern dein Dach und kümmern uns um die Schadenregulierung.'],
    ['Baut ihr VELUX-Fenster ein?', 'Ja, wir sind VELUX Experten seit 2022, inklusive Hitze- und Sichtschutz.'],
    ['Wann seid ihr erreichbar?', 'Mo bis Fr 8 bis 13 Uhr und Mo bis Do 13:30 bis 17 Uhr unter 05021 / 6 26 05.']], ['#leistungen', '#sturm', '#galerie', '#kontakt'])
S['img'] = {'logo.png': (f'{R}d/ger/img/001.png', 400, 'alphacrop'),
    'h1.jpg': W('1-1-im-BildL-4431.jpg'), 'h2.jpg': W('1-3-im-BildR-8798.jpg'), 'h3.jpg': W('9-3-im-Brickbilder-2890.jpg'),
    'l1.jpg': W('9-2-gl-BildergalerieR-8981.png'), 'l2.jpg': W('1-2-im-BildL-9805.jpg'), 'l3.jpg': W('1-3-im-BildL-2216.jpg'), 'l4.jpg': W('1-4-im-BildL-7207.jpg'), 'l5.jpg': W('1-5-im-BildL-2310.jpg'), 'l6.jpg': W('1-6-im-BildL-8555.jpg'),
    'st.jpg': W('1-5-im-BildR-4045.jpg'), 'pj.jpg': W('9-1-gl-BildergalerieR-1294.png'),
    'g1.jpg': W('9-1-im-BildL-6743.jpg'), 'g2.jpg': W('9-2-gl-BildergalerieR-3360.png'), 'g3.jpg': W('9-8-im-Brickbilder-8209.jpg'), 'g4.jpg': W('9-1-gl-BildergalerieR-7615.jpg'),
    'g5.jpg': W('1-2-im-BildR-6460.jpg'), 'g6.jpg': W('3-1-im-Bild_gross1-5238.jpg'), 'g7.jpg': W('9-4-im-Brickbilder-5193.jpg'), 'g8.jpg': W('1-4-im-BildR-6913.jpg'),
    't1.jpg': W('17-1-im-Teambild1-3546.jpg', 900), 't2.jpg': W('20-9-im-Bild_gross1-6377.jpg', 900, (.4, 0, 1, 1)), 'ka.jpg': W('1-1-im-BildR-9281.jpg')}
S['body'] = b_ger

# ───────────── 5 · Markus Bücker Dachdeckermeister, Soest ─────────────
def b_bue(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 50%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 50%'}, big='33+', side='l',
        ubar=[('33+ Jahre', 'Meisterbetrieb im Kreis Soest'), ('Eigener Kran', 'KLAAS-Kran und Schrägaufzug'), ('7 – 17 Uhr', 'werktags erreichbar')],
        ey='Markus Bücker · Dachdeckermeister · Soest',
        h1='Dach, Wand und <em>Abdichtung.</em>',
        sub='Neubau, Umbau oder Altbausanierung, für Unternehmen, Industrie oder Privatkunden: Jedes Projekt bekommt eine individuelle Lösung. Kostenbewusst und termingerecht.'))
        + tabs('leistungen', 'Leistungen', 'Meisterqualität <em>im Dachdecker-Handwerk.</em>', 'Steildach, Flachdach, Außenwand, Bauklempnerei: Wir kennen uns mit allem bestens aus.', [
            ('Steildächer', 'l1.jpg', 'Tondachziegel und Betondachsteine, Schiefer-, Metall- und Wellplatteneindeckung.', ['Ziegel', 'Schiefer']),
            ('Flachdach', 'l2.jpg', 'Bitumen- und Folieneindeckung, dazu Flachdachbegrünung.', ['Bitumen', 'Folie']),
            ('Wärmedämmung', 'l3.jpg', 'Flachdach-, Steildach- und Fassadendämmung. Zum Beispiel mit hochwertiger Aufsparrendämmung bei der energetischen Dachsanierung.', ['Energetisch']),
            ('Fassade', 'l4.jpg', 'Verkleidungen aus Faserzement, Schiefer, Metall oder Holz.', []),
            ('Dachfenster und Solar', 'l5.jpg', 'Wohnraumfenster und Lichtkuppeln, dazu Photovoltaik- und Solaranlagen.', ['PV', 'Lichtkuppel']),
            ('Bauklempnerei und Gerüst', 'l6.jpg', 'Dachrinnen und Blecharbeiten, Fassaden- und Deckengerüste aus eigener Hand.', [])], 'alt')
        + story('kran', 'Kranservice', 'Schwierige Zuwegung? <em>Kein Problem.</em>', [
            'Wenn es eng wird, setzen wir unseren Schrägaufzug kurzerhand mit dem großen KLAAS-Kran über das Haus. So kann die nächste Dachsanierung starten.',
            'Für die Stadt Soest haben wir neue VELUX RWA-Dachfenster eingebaut, Rauch- und Wärmeabzugsanlagen für den vorbeugenden Brandschutz.'],
            'kr.jpg', 'Unser Kran im Einsatz', cls='dk', tl=[('Kran', 'KLAAS-Kran mit Schrägaufzug'), ('Brandschutz', 'VELUX RWA-Dachfenster')])
        + gallery('referenzen', 'Referenzen', 'Wir möchten Sie <em>überzeugen.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%'),
            ('g7.jpg', 'h2r', '50% 50%'), ('g8.jpg', 'h2r', '50% 50%')])
        + story('sturm', 'Sturmschäden', 'Wir lassen Sie <em>nicht im Regen stehen.</em>', [
            'Nach Stürmen sind unsere Jungs schnell im Einsatz: beschädigte Firste, lose Ortgänge und verrutschte Ziegel beseitigen wir zuverlässig.',
            'Bei Interesse nennen wir Ihnen gern Referenz-Adressen in Ihrer Nähe. So überzeugen Sie sich direkt vor Ort von der Qualität.'],
            'sd.jpg', 'Einsatz nach dem Sturm', rev=True, cls='alt', tl=[('Soest', 'und der ganze Kreis'), ('Referenzen', 'gern auch vor Ort')])
        + promo('karriere', 'ka.jpg', 'Wir stellen ein', 'Dachdecker oder Spengler? <em>Melden Sie sich.</em>',
                'Wir suchen Dachdecker und Spengler (m/w/d) für unser Team in Soest.',
                ['Moderne Geräte und Maschinen', 'Eigener Kran', 'Team mit Zusammenhalt'], 'Jetzt bewerben')
        + contact(s) + footer(s))
P, DK = '#d3202a', '#1f1f22'
S = SITES['bue'] = site(slug='markus-buecker-dachdecker-soest', firma='Dachdeckermeister Markus Bücker', web='markus-buecker.de', fonts='r13werk', branche='Dachdeckerei', orte=['Soest'],
    title='Dachdecker Markus Bücker Soest | Dach, Wand, Abdichtung', desc='Dachdeckermeister Markus Bücker in Soest: Steildach, Flachdach, Wärmedämmung, Fassade, Dachfenster, Solar, Bauklempnerei, Gerüstbau und Kranservice.',
    tel='02921 / 7 66 77', tel_i='+49292176677', mail='info@markus-buecker.de', adresse='Elfser Weg 21, 59494 Soest', google=None, cta='Beratung anfragen',
    nav=[('Leistungen', 'leistungen'), ('Kranservice', 'kran'), ('Referenzen', 'referenzen'), ('Sturmschäden', 'sturm'), ('Karriere', 'karriere'), ('Kontakt', 'kontakt')],
    hours=[('Werktags', '7:00 – 17:00 Uhr')], form_opts=['Steildach', 'Flachdach', 'Wärmedämmung', 'Fassade', 'Dachfenster / Solar', 'Sturmschaden', 'Kranservice', 'Bewerbung', 'Sonstiges'],
    form_h3='Beratung anfragen', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Fragen oder <em>Beratung?</em>', kt_p='Wir freuen uns auf Ihren Anruf.', social=[('Instagram', IMG + 'dachdeckermeister_mbuecker/')],
    logo_txt='MARKUS BÜCKER <small style="display:block;font-size:.5em;letter-spacing:.12em;font-family:var(--fb);font-weight:600">DACHDECKERMEISTER</small>',
    vars=V.format(ink='#1f1f22', mute='#4d4d52', p=P, pi='#fff', dk=DK, s2='#f6f3f2', fh='"Bebas Neue",system-ui,sans-serif', fb='"Libre Franklin",system-ui,sans-serif', lh=44, ft=DK),
    css=css_hw('#b81a23', DK, '.h2,.hz h1{font-weight:400;letter-spacing:.01em;line-height:.98}.dk .h2 em{color:#ff6b72;text-decoration:none}.dk .ey{color:#ff8a90}.promo .tag{background:#d3202a;color:#fff}.lt-logo{font-family:var(--fh);font-size:30px;line-height:1;color:#d3202a}') + RUND + FIX)
S['css2'] = hz('#f6f3f2', P) + '.hz h1{font-size:clamp(50px,6.4vw,104px)}'
S['bot'] = BOT('Firstl', 'Ihr Dach-Lotse', 'Markus Bücker', S, [
    ['Helfen Sie bei Sturmschäden?', 'Ja, wir beseitigen Firste, Ortgänge und verrutschte Ziegel schnell und zuverlässig.'],
    ['Haben Sie einen Kran?', 'Ja, einen KLAAS-Kran mit Schrägaufzug, auch für schwierige Zuwegungen.'],
    ['Wann erreiche ich Sie?', 'Werktags zwischen 7 und 17 Uhr unter 02921 / 7 66 77.']], ['#leistungen', '#kran', '#referenzen', '#kontakt'])
S['img'] = {'h1.jpg': D('bue', 7), 'h2.jpg': D('bue', 17), 'h3.jpg': D('bue', 51),
    'l1.jpg': D('bue', 21, 0), 'l2.jpg': D('bue', 22, 0), 'l3.jpg': G('bue', 'DhApo6vIzhQ'), 'l4.jpg': D('bue', 19, 0), 'l5.jpg': D('bue', 13), 'l6.jpg': D('bue', 12, 0),
    'kr.jpg': G('bue', 'Dfmg5OJiB06'), 'sd.jpg': G('bue', 'DfDP6fiCDm-'),
    'g1.jpg': D('bue', 6), 'g2.jpg': D('bue', 11, 0), 'g3.jpg': D('bue', 26), 'g4.jpg': D('bue', 20, 0), 'g5.jpg': G('bue', 'DfFgeCkiBEH'), 'g6.jpg': D('bue', 46, 2000),
    'g7.jpg': D('bue', 50), 'g8.jpg': D('bue', 27), 'ka.jpg': G('bue', 'DfAWuLhiAc6')}
S['body'] = b_bue
