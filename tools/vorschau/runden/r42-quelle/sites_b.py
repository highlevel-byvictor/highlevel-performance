"""Akquise DM 10.12.2026 (Do, Handwerk) · Teil B: Malermeister Wolfgang Skottki GmbH (Börßum-Bornum), Bobe & Spellmeier (Bad Salzuflen).
Texte, Leistungen, Bilder und Logos stammen von den Originalseiten. Keine erfundenen Preise, Zahlen oder Stimmen."""
from common import *
SITES = {}
R = '/home/claude/r42raw/'

# ───────────── 4 · Malermeister Wolfgang Skottki GmbH, Börßum ─────────────
def b_skottki(s):
    bp = '<div class="bp"><img src="img/bp.jpg" alt="Bundespreis für Handwerk in der Denkmalpflege"><span>Bundespreis für Handwerk in der Denkmalpflege 2020, für die Malerarbeiten am Patrizierhaus in Goslar.</span></div>'
    return (hd(s, False) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 50%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 50%'}, big='1964',
        ubar=[('Seit 1964', 'Meisterbetrieb'), ('Restaurator', 'im Malerhandwerk'), ('Bundespreis', 'Denkmalpflege 2020')],
        ey='Malermeister Wolfgang Skottki GmbH · bei Wolfenbüttel',
        h1='Wir machen Ihre Welt <em>ein wenig bunter.</em>',
        sub='Freundliche, hochqualifizierte Beratung und präzise Ausführung: Malerarbeiten, dekorative Wandgestaltung, Böden, Wärmedämmung und Altbausanierung. Von Braunschweig bis in den Harz.'))
        + marquee(['Malerarbeiten', 'Tapezierarbeiten', 'Lackieren & Lasieren', 'Dekorative Wandgestaltung', 'Bodenarbeiten', 'Wärmedämmung', 'Fassadenarbeiten', 'Schimmel- & Wasserschaden', 'Altbau & Denkmalpflege'], 'wm')
        + story('denkmal', 'Altbau & Denkmalpflege', 'Ausgezeichnet <em>für alte Fassaden.</em>', [
            'Die Restaurierung von Altbauten verlangt überlieferte Handwerkstechniken und Materialien wie Kalk- und Lehmputze, Silikat- und Leinölfarben. Universalrezepte sind hier fehl am Platze.',
            'Mark Skottki ist geprüfter Restaurator im Malerhandwerk. Für unsere Arbeit am Patrizierhaus in Goslar haben wir 2020 den Bundespreis für Handwerk in der Denkmalpflege erhalten.'],
            'dm.jpg', 'Referenzobjekt', extra=bp)
        + gallery('referenzen', 'Referenzen', 'Werfen Sie einen Blick <em>auf unsere Projekte.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')], 'alt')
        + svc('leistungen', 'Leistungen', 'Innen, außen <em>und am Boden.</em>', 'Höchste Präzision und Gewissenhaftigkeit bei allen Maler-, Lackier- und Tapezierarbeiten.', [
            ('Maler- und Anstricharbeiten', 'Beratung zu Farbwirkung und Eigenschaften der Farbe, Tapezierarbeiten, Lackieren und Lasieren, Innenputz, Renovierungen und Kellersanierung.'),
            ('Dekorative Wandgestaltung', 'Effektbeschichtungen, Zierprofile, Fototapeten, Wisch-, Spachtel- und Schmucktechniken. Es gibt keine Grenzen.'),
            ('Bodenarbeiten', 'Designbeläge, Teppich, Parkett, Linoleum, Kork, PVC, Kautschuk und Laminat. Dazu Bodenbeschichtungen für Garage, Keller und Balkon.'),
            ('Wärmedämmung', 'Fassadendämmung, ökologische Innendämmung, Dachboden- und Kellerdeckendämmung. Inklusive Förderungsberatung.'),
            ('Fassadenarbeiten', 'Fassaden mit Sorgfalt erneuern, schützen und gestalten, im Neubau wie im Bestand.'),
            ('Schimmel- und Wasserschaden', 'Fachgerechte Beseitigung mit Sachkundenachweis für Schimmelbeseitigung.')])
        + team('team', 'Unser Team', '16 Malergesellen, <em>ein eingespieltes Team.</em>', 'Einige von uns sind seit über 30 Jahren dabei. Stolze 60 Auszubildende haben wir in über 50 Jahren zum Maler und Lackierer ausgebildet.', [
            ('t1.jpg', 'Mark Skottki', 'Geschäftsführer, seit 1989'), ('t2.jpg', 'Anita Richter', 'Büro, seit 2020'), ('t3.jpg', 'Gerhard Walter', 'Malergeselle, seit 1979'), ('t4.jpg', 'Ronald Wohlfahrt', 'Malergeselle, seit 1992'),
            ('t5.jpg', 'Marco Bänecke', 'Malergeselle, seit 1993'), ('t6.jpg', 'Andreas Himstedt', 'Malergeselle, seit 1997'), ('t7.jpg', 'Jens Bittner', 'Malergeselle, seit 2010'), ('t8.jpg', 'Martin Sohr', 'Malergeselle, seit 2010'),
            ('t9.jpg', 'Steve Kramer', 'Malergeselle, seit 2012'), ('t10.jpg', 'Keven Kretschmann', 'Malergeselle, seit 2015'), ('t11.jpg', 'Maurice Vöster', 'Malergeselle, seit 2015'), ('t12.jpg', 'Tobias Otte', 'Malergeselle, seit 2019')], 'dk')
        + story('geschichte', 'Seit 1964', 'Mit einer Aktentasche <em>in den Westen.</em>', [
            'Seniorchef Wolfgang Skottki machte 1961 seinen Meister in Magdeburg. Drei Tage vor dem Mauerbau verließ er seine Heimat im Ostharz. Am 1. April 1964 gründete er gemeinsam mit seiner Frau Vera die Firma.',
            'Mark Skottki lernte 1989 den Malerberuf, legte 1997 die Meisterprüfung ab und übernahm den Betrieb 2003. 2005 folgte der Restaurator im Malerhandwerk.'],
            'gs.jpg', 'Referenzobjekt', rev=True)
        + promo('jobs', 'jb.jpg', 'Jobs', 'Maler und Lackierer <em>mit Zukunft.</em>',
                'Sie möchten in unserem Team mitarbeiten? Wir bilden aus und suchen Verstärkung. Melden Sie sich einfach bei uns.',
                ['Ausbildung zum Maler und Lackierer', 'Tel. 05337 / 837'], 'Jetzt melden', 'alt')
        + contact(s) + footer(s))

P4, D4, K4 = '#0a8f45', '#16241c', '#d42027'
S = SITES['skottki'] = site(
    slug='skottki-malermeister-boerssum', firma='Malermeister Wolfgang Skottki GmbH', web='skottki-malermeister.de', fonts='r13welp', branche='Malerbetrieb', gruendung=1964, orte=['Börßum', 'Wolfenbüttel', 'Braunschweig'],
    title='Malermeister Skottki – Maler bei Wolfenbüttel seit 1964', desc='Malermeister Wolfgang Skottki GmbH in Börßum-Bornum: Malerarbeiten, dekorative Wandgestaltung, Böden, Wärmedämmung, Altbau und Denkmalpflege. Bundespreis 2020.',
    tel='05337 / 837', tel_i='+495337837', mail='info@skottki-malermeister.de', adresse='Bornumer Hauptstraße 7, 38312 Börßum', google=None,
    cta='Angebot anfordern', nav=[('Denkmalpflege', 'denkmal'), ('Referenzen', 'referenzen'), ('Leistungen', 'leistungen'), ('Team', 'team'), ('Jobs', 'jobs'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nach Vereinbarung')],
    form_opts=['Malerarbeiten innen', 'Dekorative Wandgestaltung', 'Bodenarbeiten', 'Wärmedämmung', 'Fassade', 'Schimmel / Wasserschaden', 'Altbau / Denkmal', 'Bewerbung', 'Sonstiges'],
    form_h3='Angebot anfordern', form_p='Beschreiben Sie uns kurz Ihr Projekt. Wir melden uns unverbindlich bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Wir freuen uns <em>auf Ihr Projekt.</em>', kt_p='Rufen Sie an oder schreiben Sie uns. Wir erstellen Ihnen gerne ein unverbindliches Angebot.',
    social=[('Instagram', 'https://www.instagram.com/skottki_malermeister/')],
    vars=V.format(ink='#18201b', mute='#4a544d', p=P4, pi='#fff', dk=D4, s2='#f1f6f2', fh='"Oswald",system-ui,sans-serif', fb='"Lato",system-ui,sans-serif', lh=56, ft=D4),
    css=css_hw(P4, D4, f'''.h2,.hz h1{{text-transform:uppercase;font-weight:600;letter-spacing:.01em}}.hz h1 em,.h2 em{{color:{K4}!important}}.promo .tag{{background:{K4};color:#fff}}.ft img{{background:#fff;padding:6px 10px}}
.bp{{display:flex;gap:16px;align-items:center;margin-top:22px;padding:14px;background:var(--s2);border-left:4px solid {K4}}}.bp img{{width:120px;height:auto;flex:none}}.bp span{{font-size:14px;color:var(--mute)}}
.tm.dk{{background:{D4};color:#fff}}.tm.dk .lead,.tm.dk figcaption span{{color:rgba(255,255,255,.8)}}.tm .grid{{grid-template-columns:repeat(6,1fr)!important}}.tm figure div{{aspect-ratio:2/3!important}}.tm figure img{{object-position:50% 50%!important}}
@media(max-width:820px){{.tm .grid{{grid-template-columns:repeat(2,1fr)!important}}}}'''))
S['css2'] = hz('#fff', P4)
S['bot'] = BOT('Pinsel', 'Ihr Maler-Lotse', 'Skottki', S, [
    ['Was machen Sie alles?', 'Malerarbeiten, Tapezieren, Lackieren, dekorative Wandgestaltung, Böden, Wärmedämmung, Fassaden, Schimmelbeseitigung sowie Altbau und Denkmalpflege.'],
    ['Arbeiten Sie an denkmalgeschützten Häusern?', 'Ja. Mark Skottki ist Restaurator im Malerhandwerk, 2020 gab es den Bundespreis für Handwerk in der Denkmalpflege.'],
    ['Wie erreiche ich Sie?', 'Telefon 05337 / 837 oder info@skottki-malermeister.de.']],
    ['#denkmal', '#referenzen', '#leistungen', '#kontakt'])
S['logo'] = 'logo.png'
SK = R + 'skottki/hi/'
S['img'] = {'logo.png': (SK + 'i024.png', 300), 'bp.jpg': (SK + 'i010.jpg', 250),
    'h1.jpg': (SK + 'i057.jpg', 1600), 'h2.jpg': (SK + 'i052.jpg', 1600), 'h3.jpg': (SK + 'i056.jpg', 1600),
    'dm.jpg': (SK + 'i053.jpg', 1400), 'gs.jpg': (SK + 'i051.jpg', 1400), 'jb.jpg': (SK + 'i055.jpg', 1400),
    'g1.jpg': (SK + 'i050.jpg', 1600), 'g2.jpg': (SK + 'i054.jpg', 1000), 'g3.jpg': (SK + 'i056.jpg', 1000), 'g4.jpg': (SK + 'i052.jpg', 900), 'g5.jpg': (SK + 'i055.jpg', 900), 'g6.jpg': (SK + 'i057.jpg', 1600),
    't1.jpg': (SK + 'i046.jpg', 500), 't2.jpg': (SK + 'i037.jpg', 500), 't3.jpg': (SK + 'i040.jpg', 500), 't4.jpg': (SK + 'i044.jpg', 500),
    't5.jpg': (SK + 'i043.jpg', 500), 't6.jpg': (SK + 'i039.jpg', 500), 't7.jpg': (SK + 'i045.jpg', 500), 't8.jpg': (SK + 'i038.jpg', 500),
    't9.jpg': (SK + 'i041.jpg', 500), 't10.jpg': (SK + 'i048.jpg', 500), 't11.jpg': (SK + 'i042.jpg', 500), 't12.jpg': (SK + 'i047.jpg', 500)}
S['body'] = b_skottki

# ───────────── 5 · Bobe & Spellmeier, Bad Salzuflen ─────────────
def b_bobe(s):
    return (hd(s, False) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '30% 50%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 50%'}, big='BS', side='l',
        ubar=[('Meister', 'Sanitär + Heizung'), ('Berater', 'Gebäudeenergie HWK'), ('Tradition', 'Wurzeln von 1931')],
        ey='Bobe & Spellmeier · Sanitär- und Heizungstechnik · Bad Salzuflen',
        h1='Wärme und Wasser. <em>Geplant vom Meister.</em>',
        sub='Vom einfachen Gäste-WC über die Badsanierung bis zur persönlichen Wellnessoase. Und Heizlösungen, die individuell auf Ihre Bedürfnisse zugeschnitten sind: von der Wärmepumpe bis zum Biogas-BHKW.'))
        + duo('leistungen', 'Unsere Leistungen', 'Sanitär und Heizung <em>aus einer Hand.</em>', 'Beratung, Planung und Ausführung für Privatkunden, Landwirtschaft und Gewerbe.', [
            ('Sanitärtechnik', 'Alles rund ums Bad', 'w1.jpg', 'Wir realisieren jeden Kundenwunsch, vom einfachen Gäste-WC über die Badezimmersanierung bis hin zu Ihrer persönlichen Wellnessoase.', ['Neuinstallation und Altbausanierung', 'Bad- und Teilsanierung', 'Senioren- und behindertengerechte Bäder', 'Wasseraufbereitung, Rohrleitungsschäden'], 'Bad anfragen'),
            ('Heizungstechnik', 'Komplettsysteme für Heizung und Warmwasser', 'w2.jpg', 'Wir planen und installieren Lösungen, die individuell auf Ihre Bedürfnisse und Wünsche zugeschnitten sind.', ['Öl- und Gas-Brennwerttechnik', 'Wärmepumpen, Solarthermie', 'Pellets, Hackschnitzel, Scheitholz', 'Wartung und Stördienst'], 'Heizung anfragen')])
        + gallery('baeder', 'Referenzen Bad', 'Bäder <em>aus unserer Hand.</em>', [
            ('g1.jpg', 'h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', 'h2r', '50% 50%'), ('g5.jpg', 'w2', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')], 'alt')
        + promo('biogas', 'bg.jpg', 'Landwirtschaft und Gewerbe', 'Biogas, Nahwärme <em>und große Tanks.</em>',
                'Wärmenutzung und Verbrauch von biogasbetriebenen BHKWs, Kraft-Wärme-Kopplung, Nah- und Fernwärmenetze und Trocknungsanlagen für Getreide und Holz. Auch wenn der Pufferspeicher per Schwertransport und Kran kommt.',
                ['Wärmenutzung aus Biogas-BHKWs', 'Nah- und Fernwärmenetze', 'Trocknungsanlagen (Getreide, Holz)'], 'Projekt anfragen')
        + gallery('anlagen', 'Referenzen Heizung und Anlagen', 'Vom Heizraum <em>bis zum Pufferspeicher.</em>', [
            ('a1.jpg', 'w2 h2r', '50% 50%'), ('a2.jpg', 'h2r', '50% 50%'), ('a3.jpg', 'h2r', '50% 50%'), ('a4.jpg', '', '50% 50%'), ('a5.jpg', '', '50% 50%'), ('a6.jpg', 'w2', '50% 50%')])
        + story('ueber', 'Firmengeschichte', 'Von 1931 <em>bis zum neuen Firmensitz.</em>', [
            '1931 gründete Erwin Spellmeier die Firma. 1979 kam Installateur- und Heizungsbauermeister Gerhard Bobe als Geschäftsführer für Sanitär und Heizung dazu, 2004 sein Sohn Axel Bobe als Meister.',
            'Seit 2013 ist Bobe & Spellmeier eigenständig für Sanitärtechnik und Heizungsbau. Ende 2019 zog das Team in den neuen Firmensitz an der Alten Landstraße 32. Geschäftsführer ist Axel Bobe, Meister und Gebäudeenergieberater HWK.'],
            'ab.jpg', 'Der Firmensitz in Bad Salzuflen', cls='dk',
            tl=[('Axel Bobe', 'Installateur- und Heizungsbauermeister, Gebäudeenergieberater HWK'), ('Seit 2020', 'Alte Landstraße 32')])
        + promo('jobs', 'jb.jpg', 'Jobs und Ausbildung', 'Anlagenmechaniker <em>mit Zukunft.</em>',
                'Wir bilden aus zum Anlagenmechaniker für Sanitär-, Heizungs- und Klimatechnik. Sie haben Interesse an einem Arbeitsverhältnis bei uns? Dann nehmen Sie Kontakt mit uns auf.',
                ['Ausbildung Anlagenmechaniker SHK', 'Tel. 05222 / 961640'], 'Jetzt bewerben', 'alt')
        + contact(s) + footer(s))

P5, D5 = '#c21f26', '#222222'
S = SITES['bobe'] = site(
    slug='bobe-spellmeier-bad-salzuflen', firma='Bobe & Spellmeier GmbH & Co. KG', web='bobe-spellmeier.de', fonts='droste', branche='Sanitär', orte=['Bad Salzuflen'],
    title='Bobe & Spellmeier – Sanitär und Heizung in Bad Salzuflen', desc='Bobe & Spellmeier in Bad Salzuflen: Badsanierung, Heizungstechnik, Wärmepumpen, Solarthermie und Wärmenutzung aus Biogas. Meisterbetrieb und Energieberater HWK.',
    tel='05222 / 961640', tel_i='+495222961640', mail='info@bobe-spellmeier.de', adresse='Alte Landstraße 32, 32108 Bad Salzuflen', google=None,
    cta='Anfrage stellen', nav=[('Leistungen', 'leistungen'), ('Bäder', 'baeder'), ('Biogas', 'biogas'), ('Anlagen', 'anlagen'), ('Über uns', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '7:30 – 16:30 Uhr'), ('Fr', '7:30 – 13:00 Uhr')],
    form_opts=['Badsanierung', 'Neuinstallation', 'Heizung / Brennwert', 'Wärmepumpe', 'Solarthermie', 'Holz / Pellets', 'Biogas / Nahwärme', 'Wartung / Stördienst', 'Bewerbung', 'Sonstiges'],
    form_h3='Anfrage stellen', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns so schnell wie möglich.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Sie haben Fragen? <em>Sprechen Sie uns an.</em>', kt_p='Rufen Sie an oder schreiben Sie uns, wir melden uns bei Ihnen.',
    social=[('Instagram', 'https://www.instagram.com/bobe_spellmeier_gmbh_co._kg/')],
    logo_txt='<b style="color:#c21f26;font-family:Lora,Georgia,serif;font-size:26px;letter-spacing:-.01em">Bobe&amp;Spellmeier</b><small style="display:block;font-size:11px;letter-spacing:.06em;color:#555;text-transform:uppercase">Sanitär- und Heizungstechnik</small>',
    vars=V.format(ink='#1c1c1c', mute='#4d4d4d', p=P5, pi='#fff', dk=D5, s2='#f5f3f2', fh='"Lora",Georgia,serif', fb='"Source Sans 3",system-ui,sans-serif', lh=50, ft=D5),
    css=css_hw(P5, D5, '.h2,.hz h1{font-weight:700;letter-spacing:-.01em}.promo .tag{background:#c21f26;color:#fff}.lt-logo{line-height:1.05;display:block}.ft .lt-logo b{color:#fff!important}.ft .lt-logo small{color:#bbb!important}'))
S['css2'] = hz('#fff', P5) + '.hz h1{font-size:clamp(36px,4vw,62px)}'
S['bot'] = BOT('Therme', 'Ihr Haustechnik-Lotse', 'Bobe & Spellmeier', S, [
    ['Machen Sie Badsanierungen?', 'Ja. Vom Gäste-WC über die Teilsanierung bis zur Wellnessoase, auch senioren- und behindertengerecht.'],
    ['Welche Heizungen bauen Sie ein?', 'Brennwerttechnik, Wärmepumpen, Holz- und Pelletheizungen, Solarthermie, dazu Nahwärme und Wärmenutzung aus Biogas.'],
    ['Wann sind Sie erreichbar?', 'Montag bis Donnerstag 7:30 bis 16:30 Uhr, Freitag 7:30 bis 13:00 Uhr unter 05222 / 961640.']],
    ['#leistungen', '#baeder', '#biogas', '#kontakt'])
BO = R + 'bobe/img/'
S['img'] = {'h1.jpg': (BO + 'i008.jpg', 2000), 'h2.jpg': (BO + 'i009.jpg', 2000), 'h3.jpg': (BO + 'i020.jpg', 1170),
    'w1.jpg': (BO + 'i024.jpg', 740), 'w2.jpg': (BO + 'i019.jpg', 940),
    'g1.jpg': (BO + 'i027.jpg', 440), 'g2.jpg': (BO + 'i025.jpg', 440), 'g3.jpg': (BO + 'i029.jpg', 440), 'g4.jpg': (BO + 'i034.jpg', 440), 'g5.jpg': (BO + 'i037.jpg', 740), 'g6.jpg': (BO + 'i024.jpg', 740),
    'bg.jpg': (BO + 'i021.jpg', 740),
    'a1.jpg': (BO + 'i016.jpg', 1138), 'a2.jpg': (BO + 'i023.jpg', 440), 'a3.jpg': (BO + 'i032.jpg', 440), 'a4.jpg': (BO + 'i031.jpg', 740), 'a5.jpg': (BO + 'i041.jpg', 1170), 'a6.jpg': (BO + 'i040.jpg', 940),
    'ab.jpg': (BO + 'i039.jpg', 940), 'jb.jpg': (BO + 'i038.jpg', 940)}
S['body'] = b_bobe
