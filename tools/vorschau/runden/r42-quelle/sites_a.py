"""Akquise DM 10.12.2026 (Do, Handwerk) · Teil A: Michael Stoffel Dachdeckermeister (Siegen), Kayser Bedachungen (Lüdenscheid), Rainer Joosten Heizung • Sanitär (Willich).
Texte, Leistungen, Bilder und Logos stammen von den Originalseiten. Keine erfundenen Preise, Zahlen oder Stimmen."""
from common import *
SITES = {}
R = '/home/claude/r42raw/'

# ───────────── 1 · Michael Stoffel Dachdeckermeister, Siegen ─────────────
def b_stoffel(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 55%', 'h2.jpg': '55% 50%', 'h3.jpg': '50% 40%'}, big='1985',
        ubar=[('Seit 1985', 'Meisterbetrieb in Siegen'), ('Dach + Wand', 'und Abdichtung'), ('Eigener Kran', 'Klaas K 29-34')],
        ey='Michael Stoffel · Dachdeckermeister · Siegen',
        h1='Der Dachdecker <em>in Ihrer Nähe.</em>',
        sub='Wir beraten Sie in allen Fragen, die Dach, Wand und Fassade betreffen. Und wir führen alle Arbeiten aus, die zum Berufsbild des Dachdeckerhandwerks gehören.'))
        + marquee(['Steildach', 'Flachdach', 'Schieferfassaden', 'Bauklempnerei', 'Dachrinnen', 'Kamineindeckungen', 'Wärmedämmung', 'Bauwerksabdichtungen', 'Gerüstbau', 'Reparaturservice'], 'wm')
        + panels('leistungen', 'Leistungen', 'Alles rund um <em>Dach und Wand.</em>', 'Innovative Technik und ein motiviertes, gut ausgebildetes Team für hochwertige Handwerksarbeit.', [
            ('Steildach', 'l1.jpg', 'Eindeckung mit Dachziegeln, Schiefer, Betondachsteinen, Blechen, Metall in Stehfalztechnik, Bitumen- und Holzschindeln oder Faserzement.', '50% 50%'),
            ('Flachdach', 'l2.jpg', 'Abdichtungen mit Folien, Schweißbahnen, Heißbitumen oder Flüssigkunststoff. Sorgfältig ausgesuchte Produkte und ausgebildetes Fachpersonal.', '50% 50%'),
            ('Schieferfassade', 'l3.jpg', 'Spanischer Schiefer, Moselschiefer, Farbschiefer und Ornamente. Gerade hier im Siegerland: optimaler Wetterschutz und eine optische Augenweide.', '50% 40%'),
            ('Kamin und Rinne', 'l4.jpg', 'Kamineindeckungen aus Schiefer, Metall oder Faserzement, Kaminhauben aus Kupfer. Dachrinnen und Fallrohre aus Zink, Kupfer, Edelstahl oder Alu.', '50% 40%')])
        + promo('schiefer', 'sf.jpg', 'Typisch Siegerland', 'Schiefer, <em>Schuppe für Schuppe.</em>',
                'Kamin eingedeckt mit Fischschuppen, darauf eine Kaminhaube aus massivem Kupfer mit Wetterhahn. Solche Details setzen wir mit alter Handwerkskunst um.',
                ['Schieferdächer und Schieferfassaden', 'Kamineindeckungen und Kupferhauben', 'Ornamente und Farbschiefer'], 'Beratung anfragen', 'alt')
        + gallery('baustellen', 'Baustellen', 'Fachleute <em>bei der Arbeit.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')])
        + promo('fuhrpark', 'kr.jpg', 'Fuhrpark', 'Mit eigenem Kran <em>aufs Dach.</em>',
                'Klaas Alu-Kran K 29-34 mit Vollausstattung, Iveco Daily Doka, Humbaur-Anhänger und Manitou-Gabelstapler. So kommt das Material sicher und schnell dorthin, wo es gebraucht wird.',
                ['Klaas Alu-Kran K 29-34', 'Iveco Daily Doka, 1,5 t Zuladung', 'Manitou Gabelstapler MI 25D'], 'Termin vereinbaren')
        + story('ueber', 'Über uns', 'Angefangen <em>in einer alten Backstube.</em>', [
            '1985, nach der Dachdeckermeisterschule in Mayen, gründete Michael Stoffel den Betrieb. Das erste Lager war eine kleine, alte Backstube in Siegen-Oberschelden. Der Betrieb wurde schnell bekannter, auch über die Grenzen des Siegerlandes hinaus.',
            'Heute arbeiten zwei Dachdeckermeister, ein Geselle und ein Helfer im Team, Dagmar Stoffel führt das Büro. Mit Christian Stoffel hat auch die nächste Generation die Meisterprüfung abgelegt.'],
            'ab.jpg', 'Das Stoffel-Team auf dem Dach', cls='dk',
            tl=[('Michael Stoffel', 'Dachdeckermeister, Inhaber'), ('Christian Stoffel', 'Dachdeckermeister')])
        + promo('karriere', 'ka.jpg', 'Wir suchen Dich', 'Dachdeckergeselle <em>bei uns im Team.</em>',
                'Möchtest Du als Dachdeckergeselle in unserem Betrieb arbeiten? Ruf an, um einen gemeinsamen Termin hier im Büro zu vereinbaren. Wir freuen uns auf Dich. Auch Ausbildungsplätze zum Dachdecker.',
                ['Tel. 0271 / 35 53 42', 'Mobil 0171 / 70 35 769'], 'Jetzt melden', 'alt')
        + contact(s) + footer(s))

P1, D1 = '#c8202a', '#23282e'
S = SITES['stoffel'] = site(
    slug='stoffel-dachdecker-siegen', firma='Michael Stoffel Dachdeckermeister', web='dagmar-stoffel.de', fonts='r13werk', branche='Dachdecker', gruendung=1985, orte=['Siegen'],
    title='Michael Stoffel – Dachdeckermeister in Siegen', desc='Dachdeckermeister Michael Stoffel in Siegen seit 1985: Steildach, Flachdach, Schieferfassaden, Kamineindeckungen, Dachrinnen, Reparaturen und eigener Kran.',
    tel='0271 / 35 53 42', tel_i='+49271355342', mail='info@michael-stoffel.de', adresse='Buschelder Weg 13, 57080 Siegen', google=None,
    cta='Angebot anfragen', nav=[('Leistungen', 'leistungen'), ('Schiefer', 'schiefer'), ('Baustellen', 'baustellen'), ('Über uns', 'ueber'), ('Karriere', 'karriere'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nach Vereinbarung'), ('Mobil', '0171 / 70 35 769')],
    form_opts=['Steildach', 'Flachdach', 'Schieferfassade', 'Kamin / Dachrinne', 'Wärmedämmung', 'Reparatur', 'Bewerbung', 'Sonstiges'],
    form_h3='Angebot anfragen', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Fragen Sie uns <em>in Sachen Dach und Wand.</em>', kt_p='Rufen Sie an oder schreiben Sie uns, wir beraten Sie gerne.',
    social=[('Instagram', 'https://www.instagram.com/_michaelstoffeldach_/')],
    vars=V.format(ink='#1d2126', mute='#4a5058', p=P1, pi='#fff', dk=D1, s2='#f2f3f4', fh='"Bebas Neue",system-ui,sans-serif', fb='"Libre Franklin",system-ui,sans-serif', lh=46, ft=D1),
    css=css_hw(P1, D1, '.h2,.hz h1{font-weight:400;letter-spacing:.01em;line-height:.98}.promo .tag{background:#c8202a;color:#fff}.ft img{background:#fff;padding:6px 10px}'))
S['css2'] = hz(D1, P1, '#fff', 'rgba(255,255,255,.86)') + '.hz h1{font-size:clamp(44px,5.4vw,86px)}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz h1 em{color:#ff4d55}.hz .ey{color:#ff9aa0}.hz .hz-big{color:rgba(255,255,255,.06)}'
S['bot'] = BOT('Schiefer', 'Ihr Dach-Lotse', 'Michael Stoffel', S, [
    ['Was machen Sie alles?', 'Steil- und Flachdächer, Schieferfassaden, Bauklempnerei, Dachrinnen, Kamineindeckungen, Wärmedämmung, Abdichtungen und Reparaturen.'],
    ['Haben Sie einen Kran?', 'Ja, einen Klaas Alu-Kran K 29-34 mit Vollausstattung.'],
    ['Wie erreiche ich Sie?', 'Telefon 0271 / 35 53 42, mobil 0171 / 70 35 769 oder info@michael-stoffel.de.']],
    ['#leistungen', '#schiefer', '#baustellen', '#kontakt'])
S['logo'] = 'logo.png'
S['img'] = {'logo.png': (R + 'stoffel/img/i006.jpg', 560, (0.0, 0.0, 1.0, 0.25)), 'h1.jpg': I('stoffel', 65, 1400), 'h2.jpg': I('stoffel', 27, 1400), 'h3.jpg': I('stoffel', 29, 1200),
    'l1.jpg': I('stoffel', 58, 1200), 'l2.jpg': I('stoffel', 2, 1200), 'l3.jpg': I('stoffel', 29, 1000), 'l4.jpg': I('stoffel', 33, 1000),
    'sf.jpg': I('stoffel', 34, 1400), 'kr.jpg': I('stoffel', 4, 484),
    'g1.jpg': I('stoffel', 20, 1400), 'g2.jpg': I('stoffel', 64, 900), 'g3.jpg': I('stoffel', 63, 900), 'g4.jpg': I('stoffel', 61, 900), 'g5.jpg': I('stoffel', 31, 900), 'g6.jpg': I('stoffel', 62, 1400),
    'ab.jpg': I('stoffel', 65, 1200), 'ka.jpg': I('stoffel', 60, 1400)}
S['body'] = b_stoffel

# ───────────── 2 · Kayser Bedachungen, Lüdenscheid ─────────────
def b_kayser(s):
    return (hd(s, False) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 50%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 50%'}, big='1864',
        ubar=[('Seit 1864', 'in fünfter Generation'), ('Meister', 'Innungsbetrieb in Lüdenscheid'), ('Kranservice', '33 m Hakenhöhe')],
        ey='Kayser Bedachungen · Lüdenscheid',
        h1='Seit 1864 <em>auf Lüdenscheids Dächern.</em>',
        sub='Ihr Experte für alle Dienstleistungen rund um Dachdeckerarbeiten. Ob Altbausanierung, Renovierung, Sanierung oder Neubau: Mit uns liegen Sie richtig. Wir machen das!'))
        + tabs('leistungen', 'Leistungen', 'Meister <em>können das!</em>', 'Dach-, Wand- und Abdichtungstechnik aus einer Hand. Solide verarbeitet, lang haltbar und optisch überzeugend.', [
            ('Energetische Dachsanierung', 'l1.jpg', 'Effiziente Aufdachdämmung, moderne Stehfalzverkleidung in Anthrazit und eine leistungsstarke PV-Anlage. Teil- und Komplettsanierungen, auch mit BAFA-Förderung.', ['Aufdachdämmung', 'PV-Anlage']),
            ('Fenster und Dachgauben', 'l2.jpg', 'Dachfenster-Einbau nach neuester Technik und Gauben, die Ihrem Dach mehr Licht und Raum geben.', ['Dachfenster', 'Gauben']),
            ('Metalleindeckung', 'l3.jpg', 'Stehfalzdeckung auf Dachflächen und an der Fassade, zum Beispiel Giebelverkleidung in vorbewittertem Zink.', ['Stehfalz', 'Zink']),
            ('Altbausanierung', 'l4.jpg', 'Gebäude unter Denkmalschutz: Substanz erhalten, Charme bewahren und allen Ansprüchen moderner Architektur gerecht werden. Wir sind Spezialisten, wir können das!', []),
            ('Dachbegrünung', 'l5.jpg', 'Lieber Garten statt langweiliger Abdichtung? Wir bieten Bitumen- und Wurzelschutzbahnen für Ihr grünes Dach.', []),
            ('Balkone und Terrassen', 'l6.jpg', 'Balkonsanierung mit Abdichtung aus Bitumen oder PVC, Bodenbeläge aus Holz- oder Betonplatten. Sie werden es lieben.', []),
            ('Dachstuhlaufstockung', 'l7.jpg', 'Mehr Wohnraum ohne neues Bauland. In der Regel stocken wir Ihr Dach auf, während Sie weiter wohnen bleiben.', [])])
        + promo('muster', 'ms.jpg', 'Musterstände', 'Ziegel anfassen, <em>bevor Sie entscheiden.</em>',
                'Sie möchten ein neues Dach, wissen aber noch nicht, wie Sie es eindecken lassen wollen? Kommen Sie zu uns. An unseren Musterständen zeigen wir zahlreiche Ziegel und Betondachsteine in jeder Form und Farbe.',
                ['Ziegel und Betondachsteine', 'Persönliche Beratung am Lehmberg 12'], 'Termin vereinbaren', 'alt')
        + gallery('referenzen', 'Referenzen', 'Für Sie <em>unterwegs.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 40%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')])
        + promo('kran', 'kr.jpg', 'Kranservice', 'Hakenhöhe 33 m. <em>Hakenlast 1.500 kg.</em>',
                'Ob Kran, Arbeitsbühne oder Personensicherung: Unser geschultes Personal transportiert Ihre Lasten sicher, selbstverständlich inklusive Hakenlastversicherung.',
                ['Maximale Hakenlast 1.500 kg', 'Hakenhöhe 33 m', 'Inklusive Hakenlastversicherung'], 'Kran anfragen')
        + story('ueber', 'Über uns', 'Fünf Generationen <em>Dachdecker.</em>', [
            '1864 gründete August Friedrich Kayser den Betrieb in Herscheid. Sein Sohn Gustav verlegte den Sitz 1884 nach Lüdenscheid, später kamen ein Großhandel für Bedachungsartikel und eine eigene Betonziegel-Herstellung dazu.',
            'Wolfgang Kayser zog mit dem Betrieb an den Lehmberg 12, seit 2001 leitet Thomas Kayser die Geschicke des Unternehmens. Vater und Sohn: ein Team mit starken Kunden.'],
            'ab.jpg', 'Vater und Sohn', cls='dk',
            tl=[('1864', 'Gründung in Herscheid'), ('Seit 2001', 'Thomas Kayser, Inhaber')])
        + promo('jobs', 'jb.jpg', 'Wir suchen Verstärkung', 'Bock auf Handwerk? <em>Komm ins Team.</em>',
                'Wir suchen Dachdecker/innen mit Berufserfahrung und Auszubildende. Wir bieten eine leistungsgerechte Bezahlung, ein angenehmes Arbeitsklima und vielfältige Entwicklungsmöglichkeiten.',
                ['Dachdecker/in (m/w/d)', 'Ausbildung zum Dachdecker/in', 'Tel. 02351 / 8440-1'], 'Jetzt bewerben', 'alt')
        + contact(s) + footer(s))

P2, D2 = '#d71f26', '#181818'
S = SITES['kayser'] = site(
    slug='kayser-bedachungen-luedenscheid', firma='Kayser Bedachungen', web='kayser-bedachungen.de', fonts='r11huemmling', branche='Dachdecker', gruendung=1864, orte=['Lüdenscheid'],
    title='Kayser Bedachungen – Dachdecker in Lüdenscheid seit 1864', desc='Kayser Bedachungen in Lüdenscheid seit 1864: Dachsanierung mit PV, Dachfenster und Gauben, Metalleindeckung, Altbausanierung, Dachbegrünung und Kranservice.',
    tel='02351 / 8440-1', tel_i='+49235184401', mail='info@kayser-bedachungen.de', adresse='Am Lehmberg 12, 58507 Lüdenscheid', google=None,
    cta='Beratung anfragen', nav=[('Leistungen', 'leistungen'), ('Musterstände', 'muster'), ('Referenzen', 'referenzen'), ('Kran', 'kran'), ('Über uns', 'ueber'), ('Jobs', 'jobs'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nach Vereinbarung')],
    form_opts=['Dachsanierung / PV', 'Dachfenster / Gauben', 'Metalleindeckung', 'Altbausanierung', 'Dachbegrünung', 'Balkon / Terrasse', 'Kranservice', 'Bewerbung', 'Sonstiges'],
    form_h3='Beratung anfragen', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Wir sind da, <em>wenn Sie uns brauchen.</em>', kt_p='Rufen Sie an oder hinterlassen Sie uns eine Nachricht.',
    social=[('Instagram', 'https://www.instagram.com/kayserbedachungen/')],
    vars=V.format(ink='#161616', mute='#4b4b4b', p=P2, pi='#fff', dk=D2, s2='#f4f2f1', fh='"Big Shoulders Display",system-ui,sans-serif', fb='"Figtree",system-ui,sans-serif', lh=52, ft=D2),
    css=css_hw(P2, D2, '.h2,.hz h1{text-transform:uppercase;font-weight:800;letter-spacing:.005em}.promo .tag{background:#d71f26;color:#fff}.ft img{background:#fff;padding:6px 10px}'))
S['css2'] = hz('#fff', P2) + '.hz h1{font-size:clamp(40px,4.6vw,74px)}'
S['bot'] = BOT('Ziegel', 'Ihr Dach-Lotse', 'Kayser Bedachungen', S, [
    ['Was machen Sie alles?', 'Dachsanierung mit PV, Dachfenster und Gauben, Metalleindeckung, Altbausanierung, Dachbegrünung, Balkone, Flachdach und Kranservice.'],
    ['Kann ich Ziegel vorher ansehen?', 'Ja, an unseren Musterständen am Lehmberg 12 in Lüdenscheid.'],
    ['Wie erreiche ich Sie?', 'Telefon 02351 / 8440-1 oder info@kayser-bedachungen.de.']],
    ['#leistungen', '#muster', '#referenzen', '#kontakt'])
S['logo'] = 'logo.png'
S['img'] = {'logo.png': (R + 'kayser/img/i000.png', 470), 'h1.jpg': I('kayser', 47, 1800), 'h2.jpg': I('kayser', 52, 1800), 'h3.jpg': I('kayser', 37, 1024),
    'l1.jpg': I('kayser', 57, 1400), 'l2.jpg': I('kayser', 66, 1024), 'l3.jpg': I('kayser', 82, 1024), 'l4.jpg': I('kayser', 35, 1024),
    'l5.jpg': I('kayser', 28, 1024), 'l6.jpg': I('kayser', 110, 1024), 'l7.jpg': I('kayser', 30, 768),
    'ms.jpg': I('kayser', 15, 1024), 'kr.jpg': I('kayser', 18, 1024),
    'g1.jpg': I('kayser', 102, 1800), 'g2.jpg': I('kayser', 90, 900), 'g3.jpg': I('kayser', 26, 900), 'g4.jpg': I('kayser', 78, 900), 'g5.jpg': I('kayser', 122, 900), 'g6.jpg': I('kayser', 43, 1024),
    'ab.jpg': I('kayser', 39, 1024), 'jb.jpg': I('kayser', 22, 1024)}
S['body'] = b_kayser

# ───────────── 3 · Rainer Joosten Heizung • Sanitär, Willich ─────────────
def jhero(s):
    crew = ''.join(f'<figure><img src="img/{i}" alt="{E(n)}"><figcaption>{n}</figcaption></figure>' for i, n in [('c1.jpg', 'Rainer Joosten'), ('c2.jpg', 'Bettina Joosten'), ('c3.jpg', 'David Joosten'), ('c4.jpg', 'Georg Tenwinkel')])
    return (f'<section class="jh" id="top"><div class="w"><div class="tx" data-r><p class="ey">Meisterbetrieb · Heizung • Sanitär · Willich</p>'
            f'<h1>Ihr neues Badezimmer. <em>Komplett aus einer Hand.</em></h1>'
            f'<p class="sub">Seit 1994 begleiten wir Sie von der Planung bis zur fachgerechten Ausführung Ihres Traumbadezimmers. Installateure, Heizungsbauer, Fliesenleger, Maler und Trockenbauer: alles im eigenen Team.</p>'
            f'<div class="ctas"><a class="btn btn-a" href="#kontakt">{s["cta"]} {AR}</a><a class="btn btn-o" href="tel:{s["tel_i"]}">{PH} {s["tel"]}</a></div>'
            f'</div><div class="crew" data-r="2">{crew}</div></div></section>'
            f'<div class="fleet"><div class="w"><div class="ub"><div><b>Seit 1994</b>Meisterbetrieb in Willich</div><div><b>Alle Gewerke</b>im eigenen Team</div><div><b>Viessmann</b>Vertriebspartner</div></div></div><img src="img/fl.jpg" alt="Die Servicefahrzeuge von Rainer Joosten"></div>')

def b_joosten(s):
    return (hd(s, False) + jhero(s)
        + gallery('baeder', 'Badgalerie', 'Bäder, <em>die wir gebaut haben.</em>', [
            ('g1.jpg', 'h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', 'h2r', '50% 50%'), ('g5.jpg', 'h2r', '50% 50%'), ('g6.jpg', 'h2r', '50% 50%'), ('g7.jpg', 'h2r', '50% 50%'), ('g8.jpg', 'h2r', '50% 50%')])
        + promo('bad', 'bd.jpg', 'Badsanierung', 'Vom Gäste-WC <em>bis zur Wohlfühloase.</em>',
                'Es gibt keinen „Standard“ bei Badezimmern. Jedes Bad wird individuell nach Ihren Wünschen geplant, mit 3D-Visualisierung, damit Sie sich Ihr neues Bad schon vorher gut vorstellen können. Auch barrierefrei und altengerecht.',
                ['3D-Badplanung', 'Ebenerdige Duschen, Dusch-WC', 'Fliesen, Trockenbau und Maler im eigenen Team'], 'Badplanung anfragen', 'alt')
        + svc('leistungen', 'Leistungen', 'Heizung, Sanitär <em>und mehr.</em>', 'Vom Pelletkessel bis zur Wärmepumpe, von der Rohrreinigung bis zur Kernbohrung.', [
            ('Heizung', 'Spezialist für Heizungen aller Art: Brennwerttherme, Pelletkessel, Luft-Wärme-Kopplung. Starker Partner seit der Gründung: Viessmann.'),
            ('Wärmepumpen', 'Die erste Wahl, wenn es um Heizkostenersparnis und umweltschonende Wärmeerzeugung geht.'),
            ('Solar', 'Solarkollektoren wandeln Sonnenlicht in Wärme für Ihr Gebäude um.'),
            ('Kundendienst', 'Geschulte Kundendienstmonteure, auch für Anlagen von Buderus, Brötje, Remeha, Weishaupt, Wolf, Vaillant und anderen.'),
            ('Kanal-TV und Rohrreinigung', 'Mobile Kameras für Leitungen von 40 bis 400 mm Durchmesser. Und wenn der Abfluss nicht mehr fließt, sind wir da.'),
            ('Wasserschaden und Kernbohrung', 'Ob feuchte Wände oder spritzendes Rohr: Wir helfen. Kernbohrungen von 30 bis 400 mm.')])
        + team('team', 'Das Team', 'Gesichter, <em>die Sie kennen werden.</em>', 'Seit 1994 sind unsere pink-grünen Servicefahrzeuge in Willich und weit darüber hinaus unterwegs.', [
            ('t1.jpg', 'Rainer Joosten', 'Inhaber, Meister'), ('t2.jpg', 'Bettina Joosten', 'Büro'), ('t3.jpg', 'David Joosten', 'Team'), ('t4.jpg', 'Georg Tenwinkel', 'Team'),
            ('t5.jpg', 'Julian Raschdorf', 'Team'), ('t6.jpg', 'Maurice Muschter', 'Team'), ('t7.jpg', 'Aras Mohammad', 'Team'), ('t8.jpg', 'Hanno Schnieder', 'Team')])
        + promo('karriere', 'ka.jpg', 'Karriere', 'Bewerben <em>in 60 Sekunden.</em>',
                'Wir suchen Anlagenmechaniker SHK, Gas- und Wasserinstallateure, Heizungsbauer, Kundendiensttechniker, Helfer und Auszubildende (m/w/d). Übertarifliche Bezahlung, Betriebshandy, Betriebs-iPad, flexible Arbeitszeiten und zusätzliche Urlaubstage.',
                ['Anlagenmechaniker SHK (m/w/d)', 'Kundendiensttechniker (m/w/d)', 'Ausbildung Anlagenmechaniker SHK'], 'Jetzt bewerben')
        + contact(s) + footer(s))

P3, D3, K3 = '#00806b', '#0d2b26', '#c8177a'
S = SITES['joosten'] = site(
    slug='joosten-heizung-sanitaer-willich', firma='Rainer Joosten Heizung • Sanitär', web='rainerjoosten.de', fonts='r14alb', branche='Sanitär', gruendung=1994, orte=['Willich'],
    title='Rainer Joosten – Heizung & Sanitär in Willich', desc='Meisterbetrieb Rainer Joosten in Willich seit 1994: Badsanierung komplett aus einer Hand, Heizung, Wärmepumpen, Solar, Kundendienst, Kanal-TV und Rohrreinigung.',
    tel='02156 / 95 21 13', tel_i='+492156952113', mail='info@rainerjoosten.de', adresse='Virmondstraße 117, 47877 Willich', google=None,
    cta='Badplanung anfragen', nav=[('Bäder', 'baeder'), ('Badsanierung', 'bad'), ('Leistungen', 'leistungen'), ('Team', 'team'), ('Karriere', 'karriere'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nach Vereinbarung')],
    form_opts=['Badsanierung', 'Heizung', 'Wärmepumpe', 'Solar', 'Kundendienst / Wartung', 'Rohrreinigung / Kanal-TV', 'Wasserschaden', 'Bewerbung', 'Sonstiges'],
    form_h3='Anfrage stellen', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Kontaktieren Sie uns. <em>Wir sind für Sie da.</em>', kt_p='Rufen Sie an oder schreiben Sie uns.',
    social=[('Instagram', 'https://www.instagram.com/joostenheizungsanitaer/')],
    vars=V.format(ink='#152320', mute='#46534f', p=P3, pi='#fff', dk=D3, s2='#eef5f3', fh='"Bitter",Georgia,serif', fb='"Source Sans 3",system-ui,sans-serif', lh=58, ft=D3),
    css=css_hw(P3, D3, f'''.h2 em{{color:{K3}!important}}.promo .tag{{background:{K3};color:#fff}}.ft img{{background:#fff;padding:6px 10px}}
.jh{{background:#fff;padding:120px 0 0;position:relative}}.jh .w{{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:end}}.jh .tx{{padding-bottom:48px}}
.jh .ey{{color:{K3};font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:13px}}.jh h1{{font-family:var(--fh);font-weight:800;font-size:clamp(36px,4vw,60px);line-height:1.05;margin:14px 0 18px;color:var(--ink)}}.jh h1 em{{font-style:normal;color:{P3}}}
.jh .sub{{font-size:18px;color:var(--mute);max-width:560px}}.jh .ctas{{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}}.jh .btn-o{{border:2px solid {P3};color:{P3}}}
.jh .crew{{display:grid;grid-template-columns:repeat(4,1fr);align-items:end;gap:4px}}.jh .crew figure{{margin:0;position:relative}}.jh .crew img{{width:100%;display:block}}.jh .crew figcaption{{position:absolute;left:4px;right:4px;bottom:8px;background:rgba(13,43,38,.88);color:#fff;font-size:12px;padding:5px 6px;text-align:center;border-radius:999px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.fleet{{background:{P3};border-top:6px solid {K3}}}.fleet .ub{{display:grid;grid-template-columns:repeat(3,1fr);color:#fff;padding:22px 0}}.fleet .ub div{{font-size:14px;opacity:.95}}.fleet .ub b{{display:block;font-family:var(--fh);font-size:22px}}.fleet img{{width:100%;max-width:1619px;display:block;margin:0 auto}}
.gl .grid{{grid-template-columns:repeat(4,1fr)!important}}
@media(max-width:820px){{.jh{{padding-top:92px}}.jh .w{{grid-template-columns:1fr;gap:10px}}.jh .tx{{padding-bottom:8px}}.jh h1{{font-size:32px}}.fleet .ub{{gap:8px;padding:14px 0}}.fleet .ub div{{font-size:11px}}.fleet .ub b{{font-size:15px}}.jh .crew figcaption{{font-size:9px;padding:3px 2px;bottom:4px}}.gl .grid{{grid-template-columns:1fr 1fr!important}}}}'''))
S['css2'] = ''
S['bot'] = BOT('Rohrfix', 'Ihr Bad-Lotse', 'Rainer Joosten', S, [
    ['Machen Sie das ganze Bad?', 'Ja. Installateure, Fliesenleger, Maler und Trockenbauer sind bei uns im Team. Badsanierung komplett aus einer Hand, mit 3D-Planung.'],
    ['Bauen Sie Wärmepumpen ein?', 'Ja. Dazu Heizungen aller Art, Solar und den Kundendienst für viele Hersteller.'],
    ['Wie erreiche ich Sie?', 'Telefon 02156 / 95 21 13 oder info@rainerjoosten.de.']],
    ['#baeder', '#bad', '#leistungen', '#kontakt'])
S['logo'] = 'logo.png'
JH = R + 'joosten/hi/'
S['img'] = {'logo.png': (R + 'joosten/logo.png', 260), 'fl.jpg': (JH + 'i003.jpg', 1619),
    'c1.jpg': (JH + 'i012.jpg', 420, (0.1, 0.0, 0.9, 0.78)), 'c2.jpg': (JH + 'i007.jpg', 420, (0.1, 0.0, 0.9, 0.78)), 'c3.jpg': (JH + 'i008.jpg', 420, (0.1, 0.0, 0.9, 0.78)), 'c4.jpg': (JH + 'i009.jpg', 420, (0.1, 0.0, 0.9, 0.78)),
    'g1.jpg': (JH + 'i065.jpeg', 450), 'g2.jpg': (JH + 'i042.jpg', 450), 'g3.jpg': (JH + 'i057.jpg', 450), 'g4.jpg': (JH + 'i041.jpg', 450),
    'g5.jpg': (JH + 'i069.jpg', 450), 'g6.jpg': (JH + 'i064.jpg', 450), 'g7.jpg': (JH + 'i084.jpg', 450), 'g8.jpg': (JH + 'i054.jpg', 450),
    'bd.jpg': (JH + 'i050.jpg', 792),
    't1.jpg': (JH + 'i012.jpg', 480), 't2.jpg': (JH + 'i007.jpg', 480), 't3.jpg': (JH + 'i008.jpg', 480), 't4.jpg': (JH + 'i009.jpg', 480),
    't5.jpg': (JH + 'i010.jpg', 480), 't6.jpg': (JH + 'i011.jpg', 480), 't7.jpg': (JH + 'i002.jpg', 480), 't8.jpg': (JH + 'i031.jpg', 480),
    'ka.jpg': (JH + 'i067.jpg', 800)}
S['body'] = b_joosten
