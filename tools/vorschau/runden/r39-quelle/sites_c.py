"""Akquise DM 08.12.2026 · Küchenstudios: V&S Küchen und Wohnen (Paderborn), Paderborner Küchenstudio, Ortmann & Winter (Bochum),
Küchen Erlebnis (Lemgo), Küchen- und WohnWerkstatt Löhne. Texte, Bilder und Fakten nur von den Originalseiten."""
from common import *
SITES = {}
V = '--bg:#fff;--ink:{ink};--mute:{mute};--p:{p};--p-ink:{pi};--a:{p};--a-ink:{pi};--dk:{dk};--s:#fff;--s2:{s2};--fh:{fh};--fb:{fb};--r:0px;--r2:0px;--br:2px;--mq-bg:{dk};--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:{ink};--logo-h:{lh}px;--ft-bg:{ft};--hp-bg:{s2}'
RUND = '.btn{border-radius:999px}.chip{border-radius:999px}.play span{border-radius:50%}.tag{border-radius:999px}.mcall a{border-radius:999px}.st figure,.st figure img{border-radius:0}.dk .ey{color:rgba(255,255,255,.78)}.tm.dk figcaption span{color:rgba(255,255,255,.82)}.hz .hz-big{opacity:.35}@media(max-width:820px){.hz-ub>div{min-width:0;hyphens:auto;overflow-wrap:break-word}}'
RUNDE = 'Akquise DM 08.12.2026'
VSO = '/home/claude/r39raw/vs/orig/'


def stimme(text, who, quelle, cls=''):
    """Eine echte Kundenstimme von der Originalseite (nicht Google)."""
    return (f'<section class="sec rv {cls}" id="stimmen"><div class="w" data-r><p class="ey">Kundenstimme</p>'
            f'<blockquote style="margin:18px 0 0;max-width:860px;font:600 clamp(20px,2.2vw,30px)/1.4 var(--fh)">„{text}“</blockquote>'
            f'<p class="lead" style="margin-top:16px"><b>{who}</b> · {quelle}</p></div></section>')


def hzcss(bg, ink='#fff', mute='rgba(255,255,255,.86)', em='#fff', ey='rgba(255,255,255,.8)', stroke='rgba(255,255,255,.25)'):
    return (f'.hz{{--hz-bg:{bg};--hz-ink:{ink};--hz-mute:{mute};--hz-stroke:{stroke};--hz-line:rgba(255,255,255,.22)}}'
            f'.hz h1{{font-weight:800;font-size:clamp(34px,4.2vw,64px)}}.hz h1 em{{color:{em};font-style:normal}}.hz .ey{{color:{ey}}}'
            f'.hz .btn-o{{color:{ink};border-color:{ink}}}')


# ───────────── 1. V&S Küchen und Wohnen, Paderborn ─────────────
def b_vs(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='V&amp;S',
        ubar=[('Planung', 'mit modernen Tools'), ('Verkauf', 'in der Ausstellung'), ('Montage', 'durch eigene Handwerker')],
        ey='V&amp;S Küchen und Wohnen · Küchenstudio in Paderborn',
        h1='Ihre Traumküche, <em>geplant und montiert in Paderborn.</em>',
        sub='Wir planen, verkaufen und montieren Ihre Küche. Präzise, termingerecht und mit einem Team, das Sie vom ersten Gespräch bis zur fertigen Küche begleitet.'))
        + scroller('projekte', 'Unsere letzten Projekte', 'Echte Küchen <em>bei echten Kunden.</em>', 'Ein Ausschnitt aus Küchen, die unser Team geplant und eingebaut hat. Jede einzelne nach Maß, vom Aufmaß bis zur letzten Leiste.', [
            ('U-Form mit Theke', 'p1.jpg', 'Grifflos, mit Glasvitrine und Thekenplatte.', '50% 55%'),
            ('Landhaus in Creme', 'p2.jpg', 'Kassettenfronten, Holzdekor-Rückwand.', '50% 50%'),
            ('Grau und Holz', 'p3.jpg', 'L-Form mit hochgebautem Backofen.', '50% 50%'),
            ('Weiß mit Eiche', 'p4.jpg', 'Viel Arbeitsfläche, viel Licht.', '50% 50%'),
            ('Dunkel und edel', 'p5.jpg', 'Matt-Anthrazit mit Holzarbeitsplatte.', '50% 50%'),
            ('Durchdachter Stauraum', 'p6.jpg', 'Auszüge und Innenorganisation nach Wunsch.', '50% 50%')])
        + ablauf('service', 'Unser Service', 'Alles aus einer Hand: <em>Planung, Verkauf, Installation.</em>', 'Bei jedem Schritt begleiten wir Sie mit Fachwissen und Engagement.', [
            ('Planung', 'Unser Team arbeitet eng mit Ihnen zusammen. Wir berücksichtigen Ihren Stil, Ihre Bedürfnisse und Ihr Budget und erstellen mit modernsten Planungstools maßgeschneiderte Entwürfe.'),
            ('Verkauf', 'In unseren Ausstellungsräumen erkunden Sie Stile, Designs und Materialien. Unsere Berater helfen Ihnen bei der Auswahl.'),
            ('Installation', 'Erfahrene Handwerker bauen Ihre Küche fachgerecht ein. Präzise, sorgfältig und so, dass alles perfekt passt und funktioniert.'),
            ('Schneller Aufbau', 'Wir sorgen dafür, dass Ihr Projekt termingerecht und mit größter Sorgfalt abgeschlossen wird.')], 'alt')
        + story('ausstellung', 'Besuchen Sie uns', 'Unsere Ausstellung <em>in Paderborn.</em>', [
            'Wir laden Sie herzlich ein, unsere Ausstellungsräume an der Von-Ketteler-Straße zu besuchen und sich inspirieren zu lassen.',
            'Neben Küchen führen wir Badmöbel, Wohnzimmer- und Flurmöbel sowie Bodenbeläge und Zimmertüren. So richten Sie Ihr Zuhause komplett aus einer Hand ein.'],
            'aus.jpg', 'Ausstellung von V&amp;S Küchen und Wohnen in Paderborn',
            tl=[('Mo – Fr', '9 – 18 Uhr'), ('Samstag', 'nach Absprache'), ('Termin', '05254 9327274')], cls='dk')
        + panels('wohnen', 'Mehr als Küche', 'Bad, Wohnen, Flur: <em>alles passend.</em>', 'Hochwertige Möbel für jeden Raum, aus derselben Hand wie Ihre Küche.', [
            ('Badmöbel', 'w1.jpg', 'Stilvoll und pflegeleicht.', '50% 50%'),
            ('Wohnzimmer', 'w2.jpg', 'Gemütlich und durchdacht.', '50% 50%'),
            ('Flur & Garderobe', 'w3.jpg', 'Praktisch vom ersten Schritt an.', '50% 50%')])
        + contact(s) + footer(s))

S = SITES['vs'] = site(
    slug='vs-kuechen-und-wohnen-paderborn', firma='V&S Küchen und Wohnen GmbH', web='vs-kuechen-und-wohnen.de', fonts='r14egg', runde=RUNDE,
    title='V&S Küchen und Wohnen – Küchenstudio in Paderborn', desc='V&S Küchen und Wohnen in Paderborn: Küchenplanung, Verkauf und Montage aus einer Hand. Dazu Bad-, Wohn- und Flurmöbel, Bodenbeläge und Zimmertüren.',
    tel='05254 9327274', tel_i='+4952549327274', mail='vskuechenundwohnen@mail.de', adresse='Von-Ketteler-Straße 10a, 33106 Paderborn', google=None,
    cta='Termin vereinbaren', nav=[('Projekte', 'projekte'), ('Service', 'service'), ('Ausstellung', 'ausstellung'), ('Wohnen', 'wohnen'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '9:00 – 18:00'), ('Sa', 'nach Absprache')],
    form_opts=['Neue Küche', 'Badmöbel', 'Wohnzimmer / Flur', 'Bodenbeläge', 'Zimmertüren', 'Sonstiges'],
    form_h3='Beratungstermin anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Lassen Sie uns <em>Ihre Küche planen.</em>', kt_p='Mobil erreichen Sie uns auch unter +49 176 32586869 und +49 176 84381461.',
    social=[('Instagram', 'https://www.instagram.com/vs_kuechen_und_wohnen_gmbh/'), ('Facebook', 'https://www.facebook.com/vskuechenundwohnen')],
    vars=V.format(ink='#1d1d1f', mute='#5b5c5e', p='#D61213', pi='#fff', dk='#2b2c2e', s2='#f4f4f5', fh='"Montserrat",system-ui,sans-serif', fb='"Montserrat",system-ui,sans-serif', lh=56, ft='#232325'),
    css='''.h2{font-weight:800;letter-spacing:-.02em;line-height:1.06}.h2 em{font-style:normal;color:#D61213}.st.dk .h2 em{color:#ff8a8a}.alt{background:var(--s2)}
.st.dk{background:#2b2c2e;color:#fff}.st.dk .lead{color:rgba(255,255,255,.86)}.st.dk .tl b{color:#fff}.rd .road div::before{background:#D61213}.ft img{background:#fff;padding:6px}''' + RUND)
S['css2'] = hzcss('#2b2c2e', em='#ff8a8a', ey='#ffb3b3', stroke='rgba(214,18,19,.45)')
S['bot'] = BOT('Vera', 'Ihre Küchen-Lotsin', 'V&S Küchen und Wohnen', S, [
    ['Wann haben Sie geöffnet?', 'Montag bis Freitag 9–18 Uhr, samstags nach Absprache.'],
    ['Montieren Sie auch?', 'Ja. Planung, Verkauf und Installation kommen bei uns aus einer Hand, mit eigenen Handwerkern.'],
    ['Was gibt es außer Küchen?', 'Badmöbel, Wohnzimmer- und Flurmöbel, Bodenbeläge und Zimmertüren.']],
    ['#projekte', '#service', '#ausstellung', '#kontakt'])
S['img'] = {'logo.png': ('/home/claude/r39raw/vs/logo.png', 500, 'alphacrop'), 'h1.jpg': (VSO + 'i010.jpg', 1800), 'h2.jpg': (VSO + 'i003.jpg', 1800), 'h3.jpg': (VSO + 'i066.png', 1800),
    'p1.jpg': (VSO + 'i010.jpg', 1300), 'p2.jpg': (VSO + 'i079.jpg', 1300), 'p3.jpg': (VSO + 'i020.jpg', 1300), 'p4.jpg': (VSO + 'i070.png', 1300), 'p5.jpg': (VSO + 'i072.jpg', 1300), 'p6.jpg': (VSO + 'i077.jpg', 1300),
    'aus.jpg': (VSO + 'i004.jpg', 1600), 'w1.jpg': (VSO + 'i045.jpg', 1400), 'w2.jpg': (VSO + 'i041.jpg', 1400), 'w3.jpg': (VSO + 'i044.jpg', 1400)}
S['logo'] = 'logo.png'
S['body'] = b_vs


# ───────────── 2. Paderborner Küchenstudio (Ercan Isik), Paderborn ─────────────
def b_pks(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='HERZ',
        ubar=[('10 Jahre', 'Garantie inkl. E-Geräte'), ('0 %', 'Finanzierung'), ('Montage', 'pünktlich zum Termin')],
        ey='Paderborner Küchenstudio · Herz drauf',
        h1='Ihr Partner für <em>individuelle Küchenlösungen.</em>',
        sub='Gemeinsam arbeiten wir daran, Ihre Traumküche zu realisieren. Unsere Expertise in der Küchenplanung kombiniert mit Ihrem Geschmack sorgt für das perfekte Ergebnis.'))
        + ablauf('service', 'Service-Leistungen', 'Rundum versorgt, <em>auch nach dem Einbau.</em>', 'Vor Ort messen wir Ihre Küche professionell aus. Pünktlich zum vereinbarten Termin liefern und montieren wir Ihre neue Traumküche.', [
            ('Aufmaß, Lieferung, Montage', 'Professionell ausgemessen, termingerecht geliefert und fachgerecht montiert.'),
            ('10 Jahre Garantie', 'Auf die gesamte Küche inklusive E-Geräte, als offizieller Partner von GarantieMax.'),
            ('0 % Finanzierung', 'Ihre neue Küche bequem finanziert.'),
            ('Neugeräteinweisung & Entsorgung', 'Wir erklären Ihnen Ihre neuen Geräte und kümmern uns um die Entsorgung der alten Küche.')], 'alt')
        + scroller('arbeiten', 'Ein Ausschnitt unserer Arbeiten', 'Paderborn, Bad Driburg, Borchen <em>und sogar der Lago Maggiore.</em>', 'Küchen, die wir geplant und eingebaut haben. Von der kleinen Mietwohnung bis zur großen Wohnküche.', [
            ('Unter der Dachschräge', 'a1.jpg', 'Kompakt geplant, jeder Zentimeter genutzt.', '50% 50%'),
            ('Mit Herz montiert', 'a2.jpg', 'Präzise Arbeit vor Ort.', '50% 40%'),
            ('Kompakt und modern', 'a3.jpg', 'Für Mietwohnungen, schlüsselfertig.', '50% 50%'),
            ('Wohnküche mit Essplatz', 'a4.jpg', 'Holz, Stein und viel Platz zum Zusammensitzen.', '50% 50%'),
            ('Lichtakzente', 'a5.jpg', 'Grifflos mit stimmungsvoller Beleuchtung.', '50% 50%')])
        + stimme('Wir waren auf der Suche nach einem regionalen Küchenbauer, der unsere Mietwohnungen mit Einbauküchen ausstattet. Die Lieferung und Montage der Küchen erfolgt stets zum genannten Termin. Herr Isik ist auch nach abgeschlossener Arbeit immer ein Ansprechpartner.', 'M. Otto', 'Kundenstimme von kuechenstudiopaderborn.de, gekürzt')
        + panels('wohnen', 'Mehr als Küche', 'Wohnen und Arbeiten <em>mit Liebe zum Detail.</em>', 'Maßgeschneiderte Lösungen für jeden Raum: Küche, Büro, Wohn- und Badezimmer.', [
            ('Individuelle Küchenplanung', 'k1.jpg', 'Schön und funktional, eng mit Ihnen geplant.', '50% 50%'),
            ('Moderne Büromöbel', 'k2.jpg', 'Komfort und Stil am Arbeitsplatz.', '50% 50%'),
            ('Elegante Wohnmöbel', 'k3.jpg', 'Jedem Raum eine persönliche Note.', '50% 50%')])
        + marquee(['NOBILIA', 'SIEMENS', 'BORA', 'VILLEROY &amp; BOCH', 'AEG', 'BOSCH', 'BLANCO', 'NABER', 'FRANKE', 'SYSTEM CERAM', 'FALMEC', 'COSENTINO', 'GESSI', 'CONSTRUCTA'])
        + contact(s) + footer(s))

S = SITES['pks'] = site(
    slug='paderborner-kuechenstudio', firma='Paderborner Küchenstudio', web='kuechenstudiopaderborn.de', fonts='auszeit', runde=RUNDE,
    title='Paderborner Küchenstudio – individuelle Küchen in Paderborn', desc='Paderborner Küchenstudio: individuelle Küchenplanung, 10 Jahre Garantie, 0 % Finanzierung, Aufmaß, Lieferung und Montage aus einer Hand.',
    tel='05254 6496455', tel_i='+4952546496455', mail='kuechenstudio@paderborn.com', adresse='Anne-Frank-Str. 4B, 33106 Paderborn', google=None,
    cta='Beratung buchen', nav=[('Service', 'service'), ('Arbeiten', 'arbeiten'), ('Wohnen', 'wohnen'), ('Kontakt', 'kontakt')],
    hours=[('Termin', 'nach Vereinbarung'), ('WhatsApp', '0176 97736144')],
    form_opts=['Neue Küche', 'Küchen für Mietwohnungen', 'Büromöbel', 'Wohnmöbel', 'Sonstiges'],
    form_h3='Kostenlose Beratung anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und laden Sie in unseren Showroom ein.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Lassen Sie uns <em>gemeinsam Ideen entwickeln.</em>', kt_p='Rufen Sie an oder schreiben Sie per WhatsApp an 0176 97736144. Inhaber: Ercan Isik.',
    social=[('Instagram', 'https://www.instagram.com/paderborner.kuechenstudio/')],
    vars=V.format(ink='#151515', mute='#5d5a58', p='#E3051B', pi='#fff', dk='#111', s2='#f6f3f1', fh='"Libre Caslon Text",Georgia,serif', fb='"DM Sans",system-ui,sans-serif', lh=58, ft='#111'),
    css='''.h2{font-weight:400;letter-spacing:-.01em;line-height:1.12}.h2 em{font-style:italic;color:#E3051B}.alt{background:var(--s2)}.rd .road div::before{background:#E3051B}
.rv blockquote{font-family:"Libre Caslon Text",Georgia,serif!important;font-weight:400!important}''' + RUND)
S['css2'] = hzcss('#111', em='#ff6b78', ey='#ff9aa4', stroke='rgba(227,5,27,.45)') + '.hz h1{font-weight:400}'
S['bot'] = BOT('Lina', 'Ihre Küchen-Lotsin', 'dem Paderborner Küchenstudio', S, [
    ['Gibt es Garantie?', 'Ja, 10 Jahre Garantie auf die gesamte Küche inklusive E-Geräte (GarantieMax).'],
    ['Kann ich finanzieren?', 'Ja, wir bieten 0 % Finanzierung an.'],
    ['Wie erreiche ich Sie?', 'Telefon 05254 6496455 oder WhatsApp 0176 97736144.']],
    ['#service', '#arbeiten', '#wohnen', '#kontakt'])
PK = '/home/claude/r39raw/pks/img/'
S['img'] = {'logo.png': (PK + 'i001.png', 400), 'h1.jpg': (PK + 'i033.jpg', 1800), 'h2.jpg': (PK + 'i039.jpg', 1800), 'h3.jpg': (PK + 'i046.jpg', 1800),
    'a1.jpg': (PK + 'i044.jpg', 1100), 'a2.jpg': (PK + 'i045.jpg', 1100), 'a3.jpg': (PK + 'i049.jpg', 1100), 'a4.jpg': (PK + 'i041.jpg', 1300), 'a5.jpg': (PK + 'i021.jpg', 1300),
    'k1.jpg': (PK + 'i040.jpg', 1300), 'k2.jpg': (PK + 'i047.jpg', 1300), 'k3.jpg': (PK + 'i048.jpg', 1300)}
S['logo'] = 'logo.png'
S['body'] = b_pks


# ───────────── 3. Küchenstudio Ortmann & Winter, Bochum ─────────────
def b_ow(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='40',
        ubar=[('40 Jahre', 'in zweiter Generation'), ('9 Küchen', 'in der Ausstellung'), ('Gratis', 'Aufmaß vor Ort')],
        ey='Küchenstudio Ortmann &amp; Winter · Bochum',
        h1='Ihre Begeisterung <em>ist unser Ziel.</em>',
        sub='Bei uns liegt die Leidenschaft für Küchen in der Familie. Ob hochmodern oder klassisch, ob großes oder kleines Budget: Lassen Sie uns gemeinsam Ihre Traumküche Realität werden.'))
        + scroller('ausstellung', 'Klein, aber fein', 'Neun Ausstellungsküchen <em>zum Anfassen.</em>', 'Am schönsten ist es, wenn man Küchen wirklich erleben kann. Schauen Sie sich in Ruhe um, wir beraten Sie zu Fronten, Arbeitsplatten und Geräten.', [
            ('Grifflos in Schwarz', 'a1.jpg', 'Mit Lichtleisten in der Nische.', '50% 50%'),
            ('Holz trifft Anthrazit', 'a2.jpg', 'L-Form mit Hochschränken.', '50% 50%'),
            ('Petrol und Eiche', 'a3.jpg', 'Mit Theke und Barhockern.', '50% 50%'),
            ('Hell mit Blau', 'a4.jpg', 'Kochinsel mit viel Arbeitsfläche.', '50% 50%'),
            ('Materialberatung', 'a5.jpg', 'Fronten und Muster direkt im Studio.', '50% 50%')])
        + story('familie', 'Familienunternehmen', 'Seit 40 Jahren <em>in Bochum verwurzelt.</em>', [
            'Anfang April 2023 haben wir unser 40-jähriges Bestehen gefeiert. Als modernes Traditionsunternehmen stehen wir in zweiter Generation für unzählige Projekte im gesamten Ruhrgebiet.',
            'Ganz wichtig ist uns der Kontakt über Anschaffung und Montage hinaus. Wir verstehen unter Service eine langjährige Begleitung, auch über die gesetzliche Gewährleistung hinaus.'],
            'team.jpg', 'Das Team von Ortmann &amp; Winter',
            tl=[('Seit 1983', 'in Bochum'), ('2. Generation', 'Familie Ortmann'), ('Partner', 'Der Küchenring')], cls='dk')
        + team('team', 'Ansprechpartner', 'Wir helfen Ihnen <em>gerne weiter.</em>', 'Ob umfassende Küchenplanung oder Beratung zu einzelnen Komponenten: Wir kümmern uns um Ihr Anliegen.', [
            ('t1.jpg', 'Ralf Ortmann', 'Geschäftsführer'), ('t2.jpg', 'Jens Ortmann', 'Ansprechpartner'), ('t3.jpg', 'Katja Fuchs', 'Ansprechpartnerin'), ('t4.jpg', 'Iris Nieswand', 'Ansprechpartnerin')])
        + ablauf('leistungen', 'Unsere Leistungen', 'Vom ersten Gespräch <em>bis zur Garantie.</em>', 'Eine perfekte Küche entsteht durch gute Kommunikation.', [
            ('Beratung', 'Im unverbindlichen Gespräch schildern Sie uns Ihre Pläne. Wir hören zu, fragen nach und geben erste Empfehlungen.'),
            ('Gratis-Aufmaß', 'Vor Ort erfassen wir alle wichtigen Faktoren und vermessen Ihre Räume millimetergenau.'),
            ('3D-Planung', 'Mit modernster Software sehen Sie Ihre künftige Küche blitzschnell in 3D.'),
            ('Garantie', 'Bei einer neu geplanten Einbauküche gilt ein Zeitraum von fünf Jahren.')], 'alt')
        + panels('stile', 'Ihr Stil', 'Landhaus, klassisch <em>oder modern.</em>', 'Für jeden Geschmack die passende Küche, alle made in Germany.', [
            ('Landhausküchen', 'k1.jpg', 'Gemütlich, mit latentem Urlaubs-Feeling.', '50% 50%'),
            ('Klassische Küchen', 'k2.jpg', 'Alltagstauglich in elegantem Design.', '50% 50%'),
            ('Moderne Küchen', 'k3.jpg', 'Klare Formen und neueste Technik.', '50% 50%')])
        + contact(s) + footer(s))

S = SITES['ow'] = site(
    slug='ortmann-winter-bochum', firma='Küchenstudio Ortmann & Winter GmbH', web='ortmann-winter.de', fonts='r14sch', runde=RUNDE,
    title='Ortmann & Winter – Ihr Küchenstudio in Bochum', desc='Küchenstudio Ortmann & Winter in Bochum-Wattenscheid: seit rund 40 Jahren Küchenplanung in zweiter Generation, neun Ausstellungsküchen, Gratis-Aufmaß und 3D-Planung.',
    tel='02327 84455', tel_i='+49232784455', mail='ortmann.kuechen@arcor.de', adresse='Westenfelder Str. 9, 44866 Bochum', google=None,
    cta='Termin anfragen', nav=[('Ausstellung', 'ausstellung'), ('Familie', 'familie'), ('Team', 'team'), ('Leistungen', 'leistungen'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '9:00 – 18:00'), ('Sa', '9:00 – 13:00')],
    form_opts=['Neue Küche', 'Elektrogerät', 'Gratis-Aufmaß', 'Service', 'Sonstiges'],
    form_h3='Beratungstermin anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir melden uns in Kürze bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Bochum-Wattenscheid', kt_h2='Ein Besuch bei uns <em>würde uns freuen.</em>', kt_p='Durchgängig geöffnet von Montag bis Freitag. Partner von Der Küchenring.',
    social=[('Instagram', 'https://www.instagram.com/ortmann.kuechen/'), ('Facebook', 'https://www.facebook.com/ortmannwinter')],
    vars=V.format(ink='#14212b', mute='#56636c', p='#1A9CD8', pi='#fff', dk='#0f2a3a', s2='#f1f6f9', fh='"Poppins",system-ui,sans-serif', fb='"Poppins",system-ui,sans-serif', lh=50, ft='#0f2a3a'),
    css='''.h2{font-weight:700;letter-spacing:-.02em;line-height:1.08}.h2 em{font-style:normal;color:#1A9CD8}.st.dk .h2 em{color:#8fd3f3}.alt{background:var(--s2)}
.st.dk{background:#0f2a3a;color:#fff}.st.dk .lead{color:rgba(255,255,255,.86)}.st.dk .tl b{color:#fff}.rd .road div::before{background:#1A9CD8}.ft img{background:#fff;padding:6px}
.tm .grid{grid-template-columns:repeat(4,1fr)}@media(max-width:820px){.tm .grid{grid-template-columns:1fr 1fr}}''' + RUND)
S['css2'] = hzcss('#0f2a3a', em='#8fd3f3', ey='#bfe6f8', stroke='rgba(26,156,216,.45)')
S['bot'] = BOT('Ola', 'Ihre Küchen-Lotsin', 'Ortmann & Winter', S, [
    ['Wann haben Sie geöffnet?', 'Mo–Fr durchgängig 9–18 Uhr, Sa 9–13 Uhr.'],
    ['Kommen Sie zum Aufmaß?', 'Ja, das Aufmaß vor Ort ist bei uns gratis.'],
    ['Verkaufen Sie auch Geräte?', 'Ja, auch einzelne Elektrogeräte, zum Beispiel von Miele, Siemens, Neff oder berbel.']],
    ['#ausstellung', '#familie', '#leistungen', '#kontakt'])
OW = '/home/claude/r39raw/ow/img/'
S['img'] = {'logo.png': (OW + 'i001.png', 700, 'trim'), 'h1.jpg': (OW + 'i033.jpg', 1800), 'h2.jpg': (OW + 'i028.jpg', 1800), 'h3.jpg': (OW + 'i032.jpg', 1800),
    'a1.jpg': (OW + 'i010.jpg', 1100), 'a2.jpg': (OW + 'i011.jpg', 1100), 'a3.jpg': (OW + 'i013.jpg', 1100), 'a4.jpg': (OW + 'i014.jpg', 1100), 'a5.jpg': (OW + 'i015.jpg', 1100),
    'team.jpg': (OW + 'i008.jpg', 1800), 't1.jpg': (OW + 'i016.jpg', 700), 't2.jpg': (OW + 'i017.jpg', 700), 't3.jpg': (OW + 'i018.jpg', 700), 't4.jpg': (OW + 'i019.jpg', 700),
    'k1.jpg': (OW + 'i027.jpg', 1400), 'k2.jpg': (OW + 'i026.jpg', 1400), 'k3.jpg': (OW + 'i034.jpg', 1400)}
S['logo'] = 'logo.png'
S['body'] = b_ow


# ───────────── 4. Küchen Erlebnis, Lemgo ─────────────
def b_ke(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='NOLTE',
        ubar=[('Seit 2015', 'in Lemgo für Lippe'), ('Kostenlose Planung', 'mit 3D-Ansicht'), ('Montage', 'inkl. Wasser- und Elektroanschluss')],
        ey='Küchen Erlebnis · Ihr Nolte-Fachhandel in Lemgo',
        h1='Hier wird gekocht, <em>geredet und gelacht.</em>',
        sub='Ihre Küche ist das emotionale Zentrum der Wohnung. Wir planen sie mit Ihnen, liefern sie und montieren sie. Für Lemgo, Lage, Bad Salzuflen, Detmold und die ganze Region.'))
        + ytvideo('film', 'Lernen Sie uns kennen', 'Metin Güllü <em>stellt Küchen Erlebnis vor.</em>', 'Wer plant Ihre Küche, und wie arbeiten wir? Hier erzählt es der Geschäftsführer selbst.', 'Cytwelp2b-Q', 'film.jpg', 'alt')
        + scroller('ausstellung', 'Unsere Ausstellung', 'Küchen erleben, <em>nicht nur ansehen.</em>', 'Werfen Sie einen Blick auf unsere Küchen, Elektrogeräte, Spülen, Zubehör und Armaturen. Direkt an der Lageschen Straße.', [
            ('Das Studio', 'a1.jpg', 'Ihr Nolte-Fachhandel in Lemgo.', '50% 50%'),
            ('Kochinsel mit Licht', 'a2.jpg', 'Beleuchtete Nischen und Glasvitrinen.', '50% 50%'),
            ('Durchdachte Auszüge', 'a3.jpg', 'Stauraum, der mitdenkt.', '50% 50%'),
            ('Ausstellungsküche', 'a4.jpg', 'Anthrazit, Holz und Licht.', '50% 50%'),
            ('Details zum Anfassen', 'a5.jpg', 'Fronten, Griffe und Extras.', '50% 50%')])
        + panels('stile', 'Küchen von Nolte und mehr', 'Mit Griffen, mit Aufsatzgriffen <em>oder grifflos.</em>', 'Wir beraten Sie zum optimalen Aufbau und zu Details wie Farben, Griffen und Extras.', [
            ('Küchen mit Aufsatzgriffen', 'k1.jpg', 'Klassisch und robust im Alltag.', '50% 50%'),
            ('Grifflose Küchen', 'k2.jpg', 'Klare Linien, ruhige Fronten.', '50% 50%'),
            ('Küchen mit Griffen', 'k3.jpg', 'Der Griff als Designelement.', '50% 50%')])
        + story('team', 'Unser Team', 'Alles aus einer Hand, <em>wörtlich genommen.</em>', [
            'Renate Wygas, Metin Güllü, Sunday Okuoimose, Bernd Strehle, Isabelle Kirschke und Alexander Schütz begleiten Sie vom ersten Entwurf bis zur Küchenmontage.',
            'Vor allem bei Neubauten können Sie sich auf unsere Kooperationen mit bewährten Elektrikern und auf unsere Installationspläne verlassen.'],
            'team.jpg', 'Das Team von Küchen Erlebnis in Lemgo',
            tl=[('Beratung & Planung', 'kostenlos, mit 3D'), ('Finanzierung', 'auf Wunsch'), ('Garantie', 'über den Verband verlängerbar')], cls='dk')
        + contact(s) + footer(s))

S = SITES['ke'] = site(
    slug='kuechen-erlebnis-lemgo', firma='Küchen-Erlebnis GmbH', web='kuechen-erlebnis-lemgo.de', fonts='r10abeling', runde=RUNDE,
    title='Küchen Erlebnis Lemgo – Ihr Nolte-Fachhandel in Lippe', desc='Küchen Erlebnis in Lemgo: Nolte-Küchen, kostenlose Planung mit 3D-Ansicht, Aufmaß und Montage inklusive Wasser- und Elektroanschluss. Für Lemgo, Lage, Bad Salzuflen und Detmold.',
    tel='05261 9218730', tel_i='+4952619218730', mail='kuechen-erlebnis-lemgo@t-online.de', adresse='Lagesche Straße 76, 32657 Lemgo', google=None,
    cta='Termin vereinbaren', nav=[('Film', 'film'), ('Ausstellung', 'ausstellung'), ('Küchen', 'stile'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 19:00'), ('Sa', '10:00 – 16:00')],
    form_opts=['Neue Küche', 'Küche für einen Neubau', 'Elektrogeräte & Zubehör', 'Finanzierung', 'Sonstiges'],
    form_h3='Beratungstermin anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Lemgo (Lippe)', kt_h2='Wir freuen uns <em>über Ihren Besuch.</em>', kt_p='Küchen Erlebnis, Ihr Nolte-Fachhandel an der Lageschen Straße 76.',
    social=[('Instagram', 'https://www.instagram.com/kuechenerlebnislemgo/')],
    vars=V.format(ink='#151515', mute='#555', p='#E9BD05', pi='#151515', dk='#151515', s2='#f7f5ee', fh='"Barlow Condensed",system-ui,sans-serif', fb='"Barlow",system-ui,sans-serif', lh=52, ft='#151515'),
    css='''.h2{font-weight:800;text-transform:uppercase;letter-spacing:.01em;line-height:1}.h2 em{font-style:normal;color:#01953E}.st.dk .h2 em{color:#E9BD05}.alt{background:var(--s2)}
.st.dk{background:#151515;color:#fff}.st.dk .lead{color:rgba(255,255,255,.86)}.st.dk .tl b{color:#E9BD05}.rd .road div::before{background:#E9BD05}''' + RUND)
S['css2'] = hzcss('#151515', em='#E9BD05', ey='#9fe0b9', stroke='rgba(233,189,5,.45)') + '.hz h1{text-transform:uppercase;font-size:clamp(38px,4.6vw,72px);line-height:.98}'
S['logo_ft'] = 'logo_ft.png'
S['bot'] = BOT('Erna', 'Ihre Küchen-Lotsin', 'Küchen Erlebnis', S, [
    ['Wann haben Sie geöffnet?', 'Mo–Fr 10–19 Uhr, Sa 10–16 Uhr.'],
    ['Ist die Planung kostenlos?', 'Ja, die Planung mit 3D-Ansicht ist kostenlos.'],
    ['Schließen Sie auch an?', 'Ja, die Montage inklusive Wasser- und Elektroanschlüssen übernehmen wir.']],
    ['#film', '#ausstellung', '#team', '#kontakt'])
KE = '/home/claude/r39raw/ke/img/'
S['img'] = {'logo.png': (KE + 'i001.png', 400), 'logo_ft.png': (KE + 'i002.png', 400), 'h1.jpg': (KE + 'i003.jpg', 1800), 'h2.jpg': (KE + 'i004.jpg', 1800), 'h3.jpg': (KE + 'i068.jpg', 1400),
    'film.jpg': ('/home/claude/r39raw/ke/yt.jpg', 1280),
    'a1.jpg': (KE + 'i015.jpg', 1000), 'a2.jpg': (KE + 'i023.jpg', 1000), 'a3.jpg': (KE + 'i025.jpg', 1000), 'a4.jpg': (KE + 'i022.jpg', 1000), 'a5.jpg': (KE + 'i031.jpg', 1000),
    'k1.jpg': (KE + 'i009.jpg', 900), 'k2.jpg': (KE + 'i010.jpg', 900), 'k3.jpg': (KE + 'i011.jpg', 900), 'team.jpg': (KE + 'i016.jpg', 900)}
S['logo'] = 'logo.png'
S['body'] = b_ke


# ───────────── 5. Küchen- und WohnWerkstatt Löhne ─────────────
def b_kww(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='KWW',
        ubar=[('Neue Ausstellung', 'an der Werster Straße'), ('Küche & Wohnen', 'aus einer Hand'), ('Sorglos-Paket', 'wir koordinieren die Handwerker')],
        ey='Küchen- und WohnWerkstatt Löhne',
        h1='Wir gestalten Ihre Küche <em>mit kreativen Ideen.</em>',
        sub='Von der ersten Idee über die professionelle Planung bis zur Montage. Nach unserer erfolgreichen Ausstellungseröffnung freuen wir uns auf Ihren Besuch.'))
        + ablauf('ablauf', 'Schritt für Schritt', 'In zehn Schritten <em>zur neuen Küche.</em>', 'Die wichtigsten Stationen auf dem Weg zu Ihrer Küche, wie wir sie mit Ihnen gehen.', [
            ('Ihre Wünsche & das erste Gespräch', 'Großfamilie, Single, Hobbykoch oder Designfan: Sie formulieren Ihre Wünsche, wir hören genau zu.'),
            ('Konzept & Details', 'Kücheninsel, Essbereich oder Theke. Danach Oberflächen, Farben, Arbeitsplatten und Geräte, abgestimmt nach genauem Aufmaß.'),
            ('Kalkulation & Produktion', 'Auf Basis des Küchenplans kalkulieren wir. Ihre Küche wird speziell für Sie gefertigt, das dauert rund 8 Wochen.'),
            ('Umbau-Service & Einbau', 'Auf Wunsch koordinieren wir Fliesenleger, Elektriker, Maler und Installateure. Dann montieren unsere Spezialisten Ihre Küche.')], 'alt')
        + panels('wohnen', 'Küche und Wohnen', 'Für jeden Raum <em>die passende Lösung.</em>', 'Ob Wohnzimmer, Schlafzimmer, Bad, Hauswirtschaftsraum, Ankleide oder Garderobe: Wir unterstützen Sie bei Ihrem Projekt.', [
            ('Küche', 'k1.jpg', 'Maßgeschneidert von der Idee bis zur Montage.', '50% 50%'),
            ('Hauswirtschaftsraum', 'k2.jpg', 'Ordnung, die mitwächst.', '50% 50%'),
            ('Ankleide & Garderobe', 'k3.jpg', 'Platz für alles, was Sie brauchen.', '50% 50%')])
        + story('beratung', 'Persönlich beraten', 'Wir hören zu <em>und bemerken auch Nichtgesagtes.</em>', [
            'Bei einem persönlichen Termin besprechen wir all Ihre Ideen und lassen sie in eine maßgeschneiderte Planung einfließen. Wir beraten Sie zu Materialien, Ausstattungen und Geräten namhafter Hersteller.',
            'Als kompetentes und hochmotiviertes Team begleiten wir Sie von Anfang an, bis zur zuverlässigen Lieferung und präzisen Montage.'],
            'beratung.jpg', 'Beratung in der Küchen- und WohnWerkstatt Löhne',
            tl=[('Di – Fr', '10–12:30 · 14:30–18 Uhr'), ('Samstag', '10–16 Uhr'), ('Montag', 'Ruhetag')], cls='dk')
        + scroller('ausstellung', 'Besuchen Sie unsere Ausstellung', 'Inspiration <em>für Küche und Wohnraum.</em>', 'Lassen Sie sich bei uns zu Küchen und Wohnräumen inspirieren.', [
            ('Holz und Licht', 'a1.jpg', 'Kochinsel mit beleuchteter Vitrine.', '50% 50%'),
            ('Salbeigrün', 'a2.jpg', 'Mit Insel und viel Stauraum.', '50% 50%'),
            ('Ganz in Schwarz', 'a3.jpg', 'Grifflos mit offenem Regal.', '50% 50%'),
            ('Landhaus modern', 'a4.jpg', 'Kassettenfronten und Holz.', '50% 50%')])
        + contact(s) + footer(s))

S = SITES['kww'] = site(
    slug='kww-loehne', firma='Küchen- und WohnWerkstatt Löhne GmbH', web='kww-loehne.de', fonts='r10daelken', runde=RUNDE,
    title='Küchen- und WohnWerkstatt Löhne – Küchen und Wohnräume', desc='Küchen- und WohnWerkstatt Löhne: Küchenplanung, Wohnraumgestaltung, Umbau-Sorglos-Paket und Montage. Neue Ausstellung an der Werster Straße 70.',
    tel='05732 6819930', tel_i='+4957326819930', mail='info@kuechen-wohnen-loehne.de', adresse='Werster Straße 70, 32584 Löhne', google=None,
    cta='Wunschtermin anfragen', nav=[('Ablauf', 'ablauf'), ('Wohnen', 'wohnen'), ('Beratung', 'beratung'), ('Ausstellung', 'ausstellung'), ('Kontakt', 'kontakt')],
    hours=[('Mo', 'Ruhetag'), ('Di – Fr', '10:00 – 12:30, 14:30 – 18:00'), ('Sa', '10:00 – 16:00')],
    form_opts=['Neue Küche', 'Küchenumbau mit Sorglos-Paket', 'Wohnraum / Ankleide / HWR', 'Sonstiges'],
    form_h3='Wunschtermin anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Löhne', kt_h2='Wir freuen uns <em>auf die Zusammenarbeit.</em>', kt_p='Geschäftsführer: Günay Öztürk. Ausstellung an der Werster Straße 70.',
    social=[('Instagram', 'https://www.instagram.com/kwwloehne/')],
    vars=V.format(ink='#1c1c1c', mute='#5f5f5f', p='#4b4b4b', pi='#fff', dk='#2a2a2a', s2='#f3f2f0', fh='"Oswald",system-ui,sans-serif', fb='"Open Sans",system-ui,sans-serif', lh=50, ft='#2a2a2a'),
    css='''.h2{font-weight:600;text-transform:uppercase;letter-spacing:.01em;line-height:1.05}.h2 em{font-style:normal;color:#9a8a76}.st.dk .h2 em{color:#d8c9b5}.alt{background:var(--s2)}
.btn-a{background:#1c1c1c;color:#fff}.st.dk{background:#2a2a2a;color:#fff}.st.dk .lead{color:rgba(255,255,255,.86)}.st.dk .tl b{color:#fff}.rd .road div::before{background:#9a8a76}.ft img{background:#fff;padding:6px}''' + RUND)
S['css2'] = hzcss('#2a2a2a', em='#d8c9b5', ey='#d8c9b5', stroke='rgba(216,201,181,.35)') + '.hz h1{text-transform:uppercase;font-weight:600}'
S['bot'] = BOT('Kira', 'Ihre Küchen-Lotsin', 'der Küchen- und WohnWerkstatt', S, [
    ['Wann haben Sie geöffnet?', 'Montag Ruhetag. Di–Fr 10–12:30 und 14:30–18 Uhr, Sa 10–16 Uhr.'],
    ['Wie lange dauert eine Küche?', 'Ihre Küche wird für Sie gefertigt, das dauert rund 8 Wochen.'],
    ['Kümmern Sie sich um Handwerker?', 'Ja, auf Wunsch koordinieren wir Fliesenleger, Elektriker, Maler, Trockenbauer und Installateure.']],
    ['#ablauf', '#wohnen', '#ausstellung', '#kontakt'])
KW = '/home/claude/r39raw/kww/img/'
S['img'] = {'logo.png': ('/home/claude/r39raw/kww/logo.png', 600), 'h1.jpg': (KW + 'i001.jpg', 1800), 'h2.jpg': (KW + 'i014.jpg', 1800), 'h3.jpg': (KW + 'i028.png', 1800),
    'k1.jpg': (KW + 'i030.jpg', 1400), 'k2.jpg': (KW + 'i041.jpg', 1000), 'k3.jpg': (KW + 'i042.jpg', 1000), 'beratung.jpg': (KW + 'i008.jpg', 1600),
    'a1.jpg': (KW + 'i028.png', 1200), 'a2.jpg': (KW + 'i034.jpg', 1000), 'a3.jpg': (KW + 'i020.jpg', 1000), 'a4.jpg': (KW + 'i026.jpg', 1000)}
S['logo'] = 'logo.png'
S['body'] = b_kww
