"""Akquise DM 09.12.2026 · Teil A: Nail & Beauty Institut (Osnabrück), Kosmetikstudio Christin Piasecky (Hammah/Stade), Kosmetikstudio Rena (Wuppertal)."""
from common import *
SITES = {}
NB = 'd/nbi-os.de/'
CP = 'd/kosmetikstudio-christin-piasecky.de/img/'
RE = 'd/kosmetikstudio-rena.de/img/'

# ───────────── 1. Nail & Beauty Institut, Osnabrück ─────────────
def b_nbi(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '55% 55%', 'h2.jpg': '40% 60%', 'h3.jpg': '50% 60%'}, big='NBI',
        ubar=[('BABOR', 'Excellence Institut mit 5 Sternen'), ('Parken', 'kostenfrei am Studio'), ('Online', 'Termin über Planity')],
        ey='Nail & Beauty Institut · Kosmetik, Nails & Medical Beauty in Osnabrück',
        h1='Schön sein, <em>schön bleiben.</em>',
        sub='Ihr Institut für professionelles Naildesign, Beauty-Anwendungen und Medical Beauty am Blumenhaller Weg. Lassen Sie sich entführen auf eine Entdeckungsreise durch die Welt der Schönheit und des Wohlgefühls.'))
        + promo('microneedling', 'sqt.jpg', 'Neu im Institut', 'Bio-Microneedling: <em>ohne Nadeln, ohne Säure.</em>',
                'Eine Behandlung aus 100 % natürlichem Ursprung: Durch reine Handmassage werden ca. 3 Millionen natürliche Bio-Microneedles eingearbeitet. Das regt Zellwachstum, Elastin- und Kollagenproduktion an, für alle Hauttypen, auch bei Akne und sensibler Haut.',
                ['Faltenreduktion, Straffung und feinere Poren', 'Hilfe bei Pigmentstörungen, Akne und Narben', 'Je nach Set ab 109 € bis 179 € pro Behandlung'], 'Beratung anfragen')
        + scroller('behandlungen', 'Unsere Kernkompetenzen', 'Gesicht, Körper, <em>Hände und Füße.</em>', 'Wir beraten Sie ausführlich und individuell, um die passenden Behandlungen für Ihre Bedürfnisse zu finden.', [
            ('Gesichtsbehandlungen mit BABOR', 'b1.jpg', 'Klassische Kosmetik, Anti-Aging, Microdermabrasion, Fruchtsäure und Kaltlaserlifting mit der Produktwelt von BABOR.', '50% 55%'),
            ('Körperbehandlungen', 'b2.jpg', 'Endermologie, Cellulite-Behandlung, Straffung der Haut und Umfangreduktion, Made in Paris.', '30% 55%'),
            ('Microblading & Permanent Make-up', 'b3.jpg', 'Härchenzeichnung für natürliche Augenbrauen, Lidstrich und Wimpernkranzverdichtung. Offizieller PhiBrows-Partner.', '50% 60%'),
            ('Nageldesign & Shellac', 'b4.jpg', 'Maniküre, Pediküre, Shellac, Gel-Nägel und Nail Art für perfekte Nägel über Wochen.', '50% 60%'),
            ('Fußpflege & Waxing', 'b5.jpg', 'Klassische und Wellness-Fußpflege sowie Haarentfernung mit Warmwachs an Beinen, Armen und Rücken.', '20% 60%'),
            ('Wimpern & Brauen', 'b6.jpg', 'Wimpernwelle, Wimpernlifting, Brow-Lifting, Färben: Setzen Sie Ihre Augen in Szene.', '50% 50%')])
        + preise('preise', 'Unsere Preise', 'BABOR Treatments, <em>klar aufgelistet.</em>', 'Abgestimmt auf Ihre Hautbedürfnisse verwöhnen wir Sie mit den passenden BABOR-Serien.', [
            ('Basic Treatments', [('Beauty Flirt', 'Verwöhnzeit 45 Min.', '45 €'), ('Basic', 'Verwöhnzeit 60 Min.', '65 €'), ('Exclusive', 'Verwöhnzeit 90 Min.', '90 €')]),
            ('Premium & Luxus', [('Premium Flirt', 'Verwöhnzeit ca. 70 Min., inkl. Spezialmaske oder Beauty Extra', '99 €'), ('Premium Glow', 'Verwöhnzeit ca. 90 Min.', '115 €'),
                                 ('Premium Perfect', 'Verwöhnzeit ca. 110 Min.', '130 €'), ('BABOR Sea Creation', 'Luxus Treatment, ca. 120 Min.', '180 €')])],
            'Preise laut Preisliste auf nbi-os.de, vorbehaltlich kurzfristiger Anpassungen.', 'alt')
        + promo('special', 'special.jpg', 'Verwöhnpaket', 'Beauty & Wellness <em>Special Day.</em>',
                'Eine exklusive Auszeit für Körper und Sinne, ca. 3 Stunden: Kräuterstempel-Massage oder LPG-Ganzkörpermassage, BABOR Luxus-Gesichtsbehandlung und kosmetische Fußpflege.',
                ['Paketpreis 199 € (Einzelwert 275 €)', 'Auch als Gutschein, ideal zu Weihnachten', 'Termine und Gutscheine telefonisch'], 'Special Day anfragen', 'dkp')
        + team('team', 'Das Team', 'Mit Leidenschaft <em>und Expertise.</em>', 'Erfahrene und freundliche Mitarbeiterinnen, die sich um Ihre Schönheit kümmern.', [
            ('karin.jpg', 'Karin Buddecke', 'Inhaberin, staatlich geprüfte Kosmetikerin, Fußpflegerin, Medical-Beauty-Spezialistin, PhiBrows Artistin'),
            ('irina.jpg', 'Irina Klein', 'Staatlich geprüfte Kosmetikerin, Fußpflegerin, Medical Beauty, Aromaberaterin')])
        + gallery('studio', 'Unser Institut', 'Hell, ruhig <em>und zum Wohlfühlen.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')], 'alt')
        + contact(s) + footer(s))

S = SITES['nbi'] = site(
    slug='nail-beauty-institut-osnabrueck', firma='Nail & Beauty Institut', web='nbi-os.de', fonts='r41nbi', branche='Kosmetik- und Nagelstudio',
    title='Nail & Beauty Institut Osnabrück – Kosmetik, Nails & Medical Beauty', desc='Nail & Beauty Institut in Osnabrück: BABOR Gesichtsbehandlungen, Bio-Microneedling, Microblading, Nageldesign, Fußpflege und Körperbehandlungen.',
    tel='0541 44021691', tel_i='+4954144021691', mail='', adresse='Blumenhaller Weg 47, 49080 Osnabrück',
    cta='Termin anfragen', nav=[('Neu', 'microneedling'), ('Behandlungen', 'behandlungen'), ('Preise', 'preise'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'online über Planity'), ('Telefon', '0541 44021691'), ('Kosmetik', 'Mobil 0176 22000325')],
    form_opts=['Bio-Microneedling', 'BABOR Gesichtsbehandlung', 'Beauty & Wellness Special Day', 'Microblading / PhiBrows', 'Nageldesign / Shellac', 'Fußpflege', 'Körperbehandlung', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Sagen Sie uns kurz, was Sie sich wünschen. Wir melden uns mit einem passenden Termin.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Besuchen Sie uns <em>im NBI Osnabrück.</em>', kt_p='Kostenfreie Parkplätze sind vorhanden. Wir freuen uns auf Sie!',
    social=[('Instagram', 'https://www.instagram.com/nailbeautyinstitut/')],
    vars=V.format(ink='#25313a', mute='#4f5d66', p='#00a9c6', pi='#fff', dk='#1f2b33', s2='#f0f8fa', fh='"Arsenal",Georgia,serif', fb='"Open Sans",system-ui,sans-serif', lh=72, ft='#1f2b33'),
    css='''.h2{font-weight:700;letter-spacing:.01em;line-height:1.08;font-size:clamp(36px,4vw,58px)}.h2 em{font-style:italic;font-weight:400;color:#0093ad}.dkp .h2 em{color:#7fdcec}.alt{background:#f0f8fa}
.dkp{background:#1f2b33;color:#fff}.dkp .lead{color:rgba(255,255,255,.86)}.dkp li{color:#fff}.promo .tag{background:#00a9c6;color:#fff}.btn-a{background:#00a9c6;color:#fff}
.tm .grid{grid-template-columns:repeat(2,minmax(0,340px));justify-content:start;gap:40px}.tm figure img{aspect-ratio:3/4;object-fit:cover;object-position:50% 20%}
.gl .grid{grid-template-columns:repeat(4,1fr)}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:3/2}@media(max-width:820px){.gl .grid{grid-template-columns:1fr 1fr}.tm .grid{grid-template-columns:1fr 1fr;gap:16px}}''' + PCSS + RUND)
S['css2'] = '.hz{--hz-bg:#f0f8fa;--hz-ink:#25313a;--hz-mute:#3d4a52;--hz-stroke:rgba(0,169,198,.28);--hz-line:rgba(37,49,58,.14)}.hz h1{font-weight:700;font-size:clamp(44px,5vw,82px);line-height:1.02}.hz h1 em{color:#0093ad;font-weight:400}.hz .ey{color:#0093ad}.hz .btn-o{color:#25313a;border-color:rgba(37,49,58,.4)}@media(min-width:821px){.hz-img{margin:64px 56px 64px 0;border-radius:28px;overflow:hidden;min-height:0!important;height:auto!important}}'
S['bot'] = BOT('Nora', 'Ihre Institut-Lotsin', 'dem Nail & Beauty Institut', S, [
    ['Was ist Bio-Microneedling?', 'Eine natürliche Behandlung ohne Nadeln und Säure. Je nach Set ab 109 € bis 179 € pro Behandlung.'],
    ['Wie buche ich einen Termin?', 'Online über Planity oder telefonisch unter 0541 44021691.'],
    ['Gibt es Gutscheine?', 'Ja, z. B. für den Beauty & Wellness Special Day (199 €). Gutscheine gibt es telefonisch.']],
    ['#microneedling', '#behandlungen', '#preise', '#kontakt'])
S['logo'] = 'logo.png'
S['img'] = {'logo.png': (NB + 'img/i000.png', 0, 'alphacrop'),
    'h1.jpg': (NB + 'gal/g14.jpg', 1600), 'h2.jpg': (NB + 'gal/g1.jpg', 1600), 'h3.jpg': (NB + 'gal/g7.jpg', 1600),
    'sqt.jpg': (NB + 'img/i026.png', 1080, (0, 0, 1, .56)),
    'b1.jpg': (NB + 'gal/g3.jpg', 1000), 'b2.jpg': (NB + 'gal/g12.jpg', 1000), 'b3.jpg': (NB + 'gal/g5.jpg', 1000), 'b4.jpg': (NB + 'gal/g13.jpg', 1000),
    'b5.jpg': (NB + 'gal/g6.jpg', 1000), 'b6.jpg': (NB + 'gal/g11.jpg', 1000), 'special.jpg': (NB + 'gal/g9.jpg', 1200),
    'karin.jpg': (NB + 'img/i023.jpg', 0), 'irina.jpg': (NB + 'img/i024.jpg', 0),
    'g1.jpg': (NB + 'gal/g4.jpg', 900), 'g2.jpg': (NB + 'gal/g8.jpg', 900), 'g3.jpg': (NB + 'gal/g10.jpg', 900), 'g4.jpg': (NB + 'gal/g2.jpg', 900)}
S['body'] = b_nbi

# ───────────── 2. Kosmetikstudio Christin Piasecky, Hammah ─────────────
def b_cp(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg'], pos={'h1.jpg': '45% 40%', 'h2.jpg': '50% 45%'}, big='C|P', side='l',
        ubar=[('Seit 2003', 'selbstständig'), ('Kräuterkosmetik', 'Hildegard Braukmann'), ('Hammah', 'Landkreis Stade')],
        ey='Kosmetikstudio Christin Piasecky · Kräuterkosmetik für den Landkreis Stade',
        h1='Ankommen. Fühlen. <em>Loslassen.</em>',
        sub='Gönn Dir eine Zeit der Ruhe und Harmonie. In anspruchsvollem Wohlfühl-Ambiente wirst Du mit Fachkompetenz und den hochwertigen Kräuterprodukten von Hildegard Braukmann behandelt und verwöhnt.'))
        + story('ueber', 'Mein Studio', 'Hautpflege ist für mich <em>eine Herzensangelegenheit.</em>', [
            'Seit 2003 bin ich als staatlich geprüfte Kosmetikerin und Fußpflegerin selbstständig. Meine Ausbildung habe ich in Stade an der Jobelmann Berufsfachschule Kosmetik gemacht und mit 18 Jahren mein eigenes Studio eröffnet.',
            'Bei mir im Studio bist nur Du wichtig. Ich biete mit der Kraft der Natur eine sanfte Kosmetik an, auch für empfindliche Haut und bei Neigung zu Allergien oder Neurodermitis.'],
            'ueber.jpg', '', tl=[('2003', 'eigenes Studio eröffnet'), ('Seit 1962', 'Hildegard Braukmann'), ('Jede Haut', 'jedes Alter, jede Lebensphase')])
        + panels('behandlungen', 'Behandlungsangebot', 'Für jeden Hauttyp <em>das richtige Pflegeprogramm.</em>', 'Zusammen erstellen wir Dein Behandlungs- und Heimpflegekonzept mit moderner Kräuterkosmetik.', [
            ('Institute: Premium Anti-Aging', 'p1.jpg', 'Anti-Aging, Detox und Hilfe bei Spätakne mit naturbezogenen Rezepturen in Pharma-Qualität.', '50% 50%'),
            ('Solution: für empfindliche Haut', 'p2.jpg', 'Für Haut, die Lösungen braucht, z. B. bei Neurodermitis, Rosacea und Couperose.', '50% 50%'),
            ('Jeunesse: für junge Haut', 'p3.jpg', 'Enjoy your skin: Pflege, die junge Haut klärt und ins Gleichgewicht bringt.', '50% 50%'),
            ('BraukMANN: für Männer', 'p4.jpg', 'Männlich-funktionale Kräuterkosmetik für anspruchsvolle Männer.', '50% 50%')], 'alt')
        + svc('ziel', 'Unser gemeinsames Ziel', 'Mit Kopf und Herz <em>individuell verwöhnt.</em>', 'Für ein neues, erholtes Hautgefühl und ein geborgenes Körpergefühl.', [
            ('Hautbarriere stärken', 'Wir stärken Deine Haut von außen, mit Wirkstoffen aus kontrolliert biologischem Anbau und ohne Paraffinöle.'),
            ('Natürlich bleiben', 'Ich unterstütze Dich in Deinem natürlichen Charakter, für jeden Hauttyp und jedes Alter.'),
            ('Pflege für zu Hause', 'Pflegeserien wie Professionel Plus, Sun and Care oder Mama & Ich, persönlich abgestimmt.')], 'dk')
        + gallery('studio', 'Einblicke', 'Ruhe, Kräuter <em>und viel positive Energie.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')])
        + promo('gutschein', 'gutschein.jpg', 'Geschenkgutschein', 'Eine Auszeit <em>zum Verschenken.</em>',
                'Gutscheine kannst Du für alle angebotenen Behandlungen einlösen. Sie gelten ab Ausstellungsdatum drei Jahre.',
                ['Für alle Behandlungen', 'Drei Jahre gültig', 'Einfach per WhatsApp anfragen'], 'Gutschein anfragen', 'alt')
        + contact(s) + footer(s))

S = SITES['cp'] = site(
    slug='kosmetikstudio-piasecky-hammah', firma='Kosmetikstudio Christin Piasecky', web='kosmetikstudio-christin-piasecky.de', fonts='r41cp', du=True, branche='Kosmetikstudio (Kräuterkosmetik)',
    title='Kosmetikstudio Christin Piasecky – Kräuterkosmetik im Landkreis Stade', desc='Kosmetikstudio Christin Piasecky in Hammah/Mittelsdorf: sanfte Kräuterkosmetik mit Hildegard Braukmann, Kosmetik und Fußpflege seit 2003.',
    tel='0151 40168463', tel_i='+4915140168463', mail='WhatsApp: Text- oder Sprachnachricht', adresse='Alte Dorfstraße 22, 21714 Hammah/Mittelsdorf',
    cta='Termin anfragen', nav=[('Über mich', 'ueber'), ('Behandlungen', 'behandlungen'), ('Einblicke', 'studio'), ('Gutschein', 'gutschein'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nach Vereinbarung'), ('Am schnellsten', 'per WhatsApp')],
    form_opts=['Gesichtsbehandlung', 'Empfindliche Haut / Solution', 'Anti-Aging / Institute', 'Männerkosmetik', 'Fußpflege', 'Gutschein', 'Sonstiges'],
    form_h3='Termin anfragen', form_p='Schreib mir kurz, was Du Dir wünschst. Ich melde mich bei Dir.', form_btn='Rückruf anfordern',
    kt_ey='Ich freue mich auf Deinen Besuch', kt_h2='Dein Wohlfühlmoment <em>in Hammah.</em>', kt_p='Am schnellsten erreichst Du mich per WhatsApp unter 0151 40168463. Terminabsagen bitte bis spätestens 24 Stunden vorher.',
    social=[('Instagram', 'https://www.instagram.com/deine_kosmetikschwester/')],
    vars=V.format(ink='#263024', mute='#4c5949', p='#5f7358', pi='#fff', dk='#2f3b2c', s2='#f3f5f0', fh='"Playfair Display",Georgia,serif', fb='"Lato",system-ui,sans-serif', lh=78, ft='#2f3b2c'),
    css='''.h2{font-weight:500;line-height:1.08;font-size:clamp(36px,4vw,58px)}.h2 em{font-style:italic;color:#6f8566}.dk .h2 em{color:#c9d6bf}.alt{background:#f3f5f0}
.sv.dk{background:#2f3b2c;color:#fff}.sv.dk .lead{color:rgba(255,255,255,.84)}.sv .row div{border-top:2px solid #a9b99f}.promo .tag{background:#5f7358;color:#fff}.btn-a{background:#5f7358;color:#fff}
.gl .grid{grid-template-columns:repeat(4,1fr)}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:4/5}@media(max-width:820px){.gl .grid{grid-template-columns:1fr 1fr}}''' + RUND)
S['css2'] = '.hz{--hz-bg:#f3f5f0;--hz-ink:#263024;--hz-mute:#3e4a3b;--hz-stroke:rgba(95,115,88,.28);--hz-line:rgba(38,48,36,.14)}.hz h1{font-weight:500;font-size:clamp(44px,5vw,84px);line-height:1.02}.hz h1 em{color:#5f7358;font-style:italic}.hz .ey{color:#5f7358}.hz .btn-o{color:#263024;border-color:rgba(38,48,36,.4)}'
S['bot'] = BOTDU('Hanna', 'deine Studio-Lotsin', 'Christins Kosmetikstudio', S, [
    ['Wie bekomme ich einen Termin?', 'Am schnellsten per WhatsApp (Text oder Sprachnachricht) unter 0151 40168463.'],
    ['Mit welchen Produkten wird gearbeitet?', 'Mit Kräuterkosmetik von Hildegard Braukmann, weitestgehend vegan, ohne Paraffinöle und Farbstoffe.'],
    ['Gibt es Gutscheine?', 'Ja, für alle Behandlungen. Gutscheine gelten drei Jahre ab Ausstellung.']],
    ['#ueber', '#behandlungen', '#gutschein', '#kontakt'])
S['logo'] = 'logo.png'
S['img'] = {'logo.png': (CP + 'i000.jpg', 0, 'trimalpha'),
    'h1.jpg': (CP + 'i036.jpg', 0), 'h2.jpg': (CP + 'i053.jpg', 0), 'h3.jpg': (CP + 'i050.jpg', 0),
    'ueber.jpg': (CP + 'i011.jpg', 0),
    'p1.jpg': (CP + 'i014.jpg', 0), 'p2.jpg': (CP + 'i027.jpg', 0), 'p3.jpg': (CP + 'i047.jpg', 0), 'p4.jpg': (CP + 'i056.jpg', 0),
    'g1.jpg': (CP + 'i062.jpg', 900), 'g2.jpg': (CP + 'i030.jpg', 900), 'g3.jpg': (CP + 'i065.jpg', 900), 'g4.jpg': (CP + 'i033.jpg', 900),
    'gutschein.jpg': (CP + 'i068.jpg', 0)}
S['body'] = b_cp

# ───────────── 3. Kosmetikstudio Rena, Wuppertal ─────────────
def b_rena(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg'], pos={'h1.jpg': '50% 40%'}, big='30+',
        ubar=[('30+ Jahre', 'eigenes Studio in Wuppertal'), ('GREEN PEEL®', 'spezialisiert'), ('Elberfeld', 'Briller Str. 1b')],
        ey='Kosmetikstudio Rena · Anke Michalski · Wuppertal',
        h1='Entspannen. Pflegen. <em>Verwöhnen lassen.</em>',
        sub='Als staatlich anerkannte Kosmetikerin und Fußpflegerin bin ich seit über 30 Jahren in meinem eigenen Studio in Wuppertal tätig. In einer ruhigen, persönlichen Atmosphäre steht eines im Mittelpunkt: Ihr Wohlbefinden.'))
        + promo('greenpeel', 'gp.jpg', 'Meine Spezialität', 'GREEN PEEL® <em>in Wuppertal.</em>',
                'Die natürliche Kräuterschälkur von Dr. med. Christine Schrammek unterstützt die Regeneration der Haut auf sanfte und wirkungsvolle Weise, für ein frisches, ebenmäßiges und strahlendes Hautbild.',
                ['Fresh Up: sanfte Auffrischung ohne Schälung', 'Energy: intensivere Kräuterbehandlung für müde Haut', 'Classic: intensive Kräuterschälkur', 'Energy Body: für Bauch, Oberarme oder Oberschenkel'], 'Beratung anfragen')
        + scroller('behandlungen', 'Gesichtsbehandlungen', 'Für jeden Hauttyp <em>die passende Pflege.</em>', 'Wenn Sie unsicher sind, welche Pflege für Sie geeignet ist, berate ich Sie gern persönlich.', [
            ('Pflege, Reinigung, Feuchtigkeit', 'b1.jpg', 'Kosmetische Basisbehandlung, Jugendbehandlung mit Tiefenreinigung sowie Algo Vital und Hydra Cool für feuchtigkeitsarme Haut.', '50% 40%'),
            ('Empfindliche und gerötete Haut', 'b3.jpg', 'Rosea Soft, Sensi Biocell und Couperose-Behandlung: beruhigend und sanft.', '50% 50%'),
            ('Reife Haut, müder Teint', 'b4.jpg', 'Ageless Future, Lift Intense Deluxe, Detox und Warm Energy mit Modellage, je 90 Minuten.', '50% 35%')], 'alt')
        + promo('hairboost', 'hb.jpg', 'GREEN PEEL® Hair Boost', 'Kräftigeres Haar, <em>gesündere Kopfhaut.</em>',
                'Bei dünner werdendem oder kraftlosem Haar, Geheimratsecken und diffusem Haarausfall: Die Behandlung verbessert die Kopfhautdurchblutung und stimuliert die Haarfollikel.',
                ['Für Frauen und Männer', 'Intensivere Sauerstoff- und Nährstoffversorgung', 'Persönliche Beratung vorab'], 'Hair Boost anfragen', 'dkp')
        + story('ueber', 'Über mich', 'Kleine Auszeiten <em>für Körper und Seele.</em>', [
            'Jeder Mensch ist einzigartig, deshalb nehme ich mir Zeit für eine individuelle Beratung und eine auf Ihre Bedürfnisse abgestimmte Behandlung.',
            'Als verheiratete Mutter einer Tochter und absoluter Familienmensch weiß ich, wie wichtig kleine Auszeiten sind. Genau diese Auszeiten möchte ich Ihnen schenken.'],
            'ueber.jpg', '', tl=[('30+ Jahre', 'Erfahrung'), ('Kosmetik', '& Fußpflege'), ('Onlineshop', 'Schrammek & CNC')])
        + promo('gutschein', 'gs.jpg', 'Gutscheine', 'Freude schenken <em>und Wohlbefinden genießen.</em>',
                'Ob zum Geburtstag, zu Weihnachten oder einfach so: als Wertgutschein oder für eine bestimmte Behandlung, individuell für Sie ausgestellt.',
                ['Christmas Sale im Onlineshop: 10 % mit Code XMAS26', 'Gültig vom 26. November bis 31. Dezember 2026'], 'Gutschein anfragen', 'alt')
        + contact(s) + footer(s))

S = SITES['rena'] = site(
    slug='kosmetikstudio-rena-wuppertal', firma='Kosmetikstudio Rena', web='kosmetikstudio-rena.de', fonts='r41rena', branche='Kosmetikstudio',
    title='Kosmetikstudio Rena Wuppertal – Kosmetik & GREEN PEEL®', desc='Kosmetikstudio Rena in Wuppertal-Elberfeld: GREEN PEEL®, Hair Boost, individuelle Gesichtsbehandlungen und Fußpflege bei Anke Michalski.',
    tel='0202 305301', tel_i='+49202305301', mail='info@kosmetikstudio-rena.de', adresse='Briller Str. 1b, 42103 Wuppertal',
    logo_txt='Kosmetikstudio <b>Rena</b>',
    cta='Termin anfragen', nav=[('GREEN PEEL®', 'greenpeel'), ('Behandlungen', 'behandlungen'), ('Hair Boost', 'hairboost'), ('Über mich', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Mo, Di, Do', '08:30 – 14:00'), ('Mi, Fr', '08:30 – 19:00')],
    form_opts=['GREEN PEEL®', 'Hair Boost', 'Gesichtsbehandlung', 'Fußpflege', 'Gutschein', 'Sonstiges'],
    form_h3='Termin anfragen', form_p='Schreiben Sie mir kurz, was Sie sich von Ihrer Behandlung wünschen. Ich melde mich schnellstmöglich.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Ich freue mich <em>auf Ihren Besuch.</em>', kt_p='Sie möchten einen Termin vereinbaren oder wünschen eine unverbindliche Beratung? Rufen Sie gern an oder schreiben Sie mir.',
    social=[('Instagram', 'https://www.instagram.com/kosmetikstudio_rena/')],
    vars=V.format(ink='#1f3a30', mute='#44584f', p='#28654f', pi='#fff', dk='#1d4a3a', s2='#f1f8f4', fh='"Roboto Slab",Georgia,serif', fb='"Roboto",system-ui,sans-serif', lh=40, ft='#1d4a3a'),
    css='''.lt-logo{font-family:"Roboto Slab",serif;font-size:22px;color:#28654f;font-weight:300;white-space:nowrap}.lt-logo b{font-weight:600}.ft .lt-logo{color:#fff}
.h2{font-weight:400;line-height:1.1;font-size:clamp(34px,3.8vw,54px)}.h2 em{font-style:normal;color:#3c8a6c}.dkp .h2 em{color:#9fd9bf}.alt{background:#f1f8f4}
.dkp{background:#1d4a3a;color:#fff}.dkp .lead{color:rgba(255,255,255,.86)}.dkp li{color:#fff}.promo .tag{background:#28654f;color:#fff}.btn-a{background:#28654f;color:#fff}
.st figure img{aspect-ratio:3/4;object-fit:cover;object-position:50% 30%}''' + RUND)
S['css2'] = '.hz{--hz-bg:#f1f8f4;--hz-ink:#1f3a30;--hz-mute:#36483f;--hz-stroke:rgba(40,101,79,.25);--hz-line:rgba(31,58,48,.14)}.hz h1{font-weight:300;font-size:clamp(40px,4.6vw,74px);line-height:1.05}.hz h1 em{color:#28654f;font-style:normal;font-weight:500}.hz .ey{color:#28654f}.hz .btn-o{color:#1f3a30;border-color:rgba(31,58,48,.4)}'
S['bot'] = BOT('Lena', 'Ihre Studio-Lotsin', 'dem Kosmetikstudio Rena', S, [
    ['Öffnungszeiten', 'Mo, Di, Do 8:30–14:00 Uhr, Mi und Fr 8:30–19:00 Uhr. Telefon 0202 305301.'],
    ['Welche GREEN PEEL® passt zu mir?', 'Fresh Up, Energy, Classic oder Energy Body: Das bespreche ich persönlich mit Ihnen.'],
    ['Gibt es Gutscheine?', 'Ja, als Wertgutschein oder für eine bestimmte Behandlung.']],
    ['#greenpeel', '#behandlungen', '#hairboost', '#kontakt'])
S['img'] = {'h1.jpg': (RE + 'i001.jpg', 1600), 
    'gp.jpg': (RE + 'i004.jpg', 1080), 'hb.jpg': (RE + 'i022.jpg', 0),
    'b1.jpg': (RE + 'i003.jpg', 1000), 'b3.jpg': (RE + 'i002.jpg', 1000), 'b4.jpg': (RE + 'i007.jpg', 1000),
    'ueber.jpg': (RE + 'i006.jpg', 1200), 'gs.jpg': (RE + 'i010.jpg', 1100)}
S['body'] = b_rena
