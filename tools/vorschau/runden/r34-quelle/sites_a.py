"""Akquise DM 01.12.2026 · Teil A: Maxxi Küchen (Bockhorn), Küchen Frank (Münster), Küchenstudio Peckedrath (Hamm)."""
from common import *
SITES = {}
V = '--bg:#fff;--ink:{ink};--mute:{mute};--p:{p};--p-ink:{pi};--a:{p};--a-ink:{pi};--dk:{dk};--s:#fff;--s2:{s2};--fh:{fh};--fb:{fb};--r:0px;--r2:0px;--br:2px;--mq-bg:{dk};--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:{ink};--logo-h:{lh}px;--ft-bg:{ft};--hp-bg:{s2}'
DKHD = ';--hd-bg:{c};--hd-ink:#fff'
# kantig, aber runde Akzente: Buttons, Chips, Play-Knöpfe rund
RUND = '.btn{border-radius:999px}.chip{border-radius:999px}.play span{border-radius:50%}.tag{border-radius:999px}.mcall a{border-radius:999px}.gl .grid figure{border-radius:0}.st figure,.st figure img{border-radius:0}.dk .ey{color:rgba(255,255,255,.78)}.tm.dk figcaption span{color:rgba(255,255,255,.82)}.hz .hz-big{opacity:.35}'
RUNDE = 'Akquise DM 01.12.2026'

# ───────────── 1. Maxxi Küchen, Bockhorn (+ Wilhelmshaven, Westerstede, Cloppenburg) ─────────────
def b_maxxi(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='MAXXI',
        ubar=[('Sofort verfügbar', 'Ausstellungsküchen zum Mitnehmen'), ('3D-Planung', 'Ihre Küche sehen, bevor sie gebaut wird'), ('Alles aus einer Hand', 'Beratung, Planung, Montage')],
        ey='MAXXI Küchen · Bockhorn, Wilhelmshaven, Westerstede, Cloppenburg',
        h1='Die passende Küche, <em>ganz nach Ihrem Geschmack.</em>',
        sub='Von modernen Designs bis zu zeitlosen Klassikern: Unsere Küchenplaner entwickeln maßgeschneiderte Lösungen, die schön sind und im Alltag funktionieren. Zu fairen Preisen.'))
        + scroller('ausstellung', 'Für Schnäppchenjäger · sofort verfügbar', 'Ausstellungsküchen <em>mit deutlichem Preisvorteil.</em>', 'Komplett geplant, montiert und in bestem Zustand. Sie besichtigen die Küche vor dem Kauf, und sie ist schnell bei Ihnen. Die Ausstellung wechselt regelmäßig.', [
            ('Burger in U-Form', 'a1.jpg', 'Sophie Silk seidenmatt, Ausstellung Bockhorn.', '50% 50%'),
            ('U-Form mit Insel', 'a2.jpg', 'Jette Nebelgrau seidenmatt.', '50% 50%'),
            ('Nolte Quarzgrau', 'a3.jpg', 'Mit großem Essplatz.', '50% 50%'),
            ('L-Form Salbei', 'a4.jpg', 'Burger Jette, supermatt.', '50% 50%'),
            ('Nobilia Fjordblau', 'a5.jpg', 'Mit Neff-Geräten und berbel.', '50% 50%'),
            ('Designo Platingrau', 'a6.jpg', 'Designküche in Lack.', '50% 50%')])
        + ablauf('ablauf', 'So arbeiten wir', 'Der Weg <em>zur neuen Küche.</em>', 'Eine professionelle Planung ist die halbe Miete. Deshalb lohnt es sich, frühzeitig zu starten.', [
            ('Persönliche Beratung', 'Unser Berater nimmt sich Zeit für Ihre Wünsche und Ihre räumlichen Gegebenheiten. Im Studio oder bei Ihnen zu Hause.'),
            ('Küchenplanung', 'Raumaufteilung, Arbeitsabläufe, Geräte und Stauraum stimmen wir auf Ihren Alltag ab, auch ergonomisch.'),
            ('3D-Visualisierung', 'Fotorealistisch sehen Sie Materialien, Farben und Licht, noch bevor die Küche gebaut wird.'),
            ('Küchenmontage', 'Unsere Monteure bauen Schränke, Arbeitsplatten und Geräte sorgfältig ein, sicher und sofort einsatzbereit.')], 'alt')
        + panels('stile', 'Ihre Traumküche', 'Perfekt abgestimmt <em>auf Ihren Geschmack.</em>', 'Hochwertige Materialien, innovative Lösungen und viele Gestaltungsmöglichkeiten.', [
            ('Grifflos & modern', 'k1.jpg', 'Klare Fronten, viel Stauraum und ein großer Arbeitsbereich.', '50% 50%'),
            ('Holz & Warm', 'k2.jpg', 'Wohnlich, mit Essplatz und offenem Regal.', '50% 50%'),
            ('Mit Kochinsel', 'k3.jpg', 'Treffpunkt für Familie und Freunde.', '50% 50%')])
        + reviews(s, ['Wir fühlten uns bei Herrn Weber von Anfang an perfekt aufgehoben. Alle Wünsche wurden aufgenommen, sogar verbessert und bestens umgesetzt. Das Ergebnis ist noch schöner geworden, als wir es uns vorgestellt hatten.',
                      'Eigentlich wollten wir nur mal gucken. Herr Lehmann hat unsere Vorstellungen zu 100 % umgesetzt und blieb in unserem Budget. Auch die Küchenbauer haben schnell, sauber und sehr nett gearbeitet.'], 'alt')
        + story('maler', 'Neu: Die MAXXI MALER', 'Wir machen’s <em>maxximal schön.</em>', [
            'Zur neuen Küche gibt es jetzt auch die passenden Wände: Farbkonzepte abgestimmt auf Ihre Einrichtung, Wand- und Deckenanstriche, Tapezierarbeiten und Bodenverlegung.',
            'Alles aus einer Hand, damit Ihre Küche vom ersten Tag an im richtigen Rahmen steht.'], 'maler.jpg', 'Die MAXXI MALER, Farbe und Stil für Ihr Zuhause',
            tl=[('100 % Ökostrom', 'CO₂-neutral, TÜV-geprüft'), ('4 Standorte', 'in Norddeutschland'), ('Termin online', 'Standort wählen und buchen')], cls='dk')
        + contact(s) + footer(s))

S = SITES['maxxi'] = site(
    slug='maxxi-kuechen-bockhorn', firma='Maxxi Küchen Bockhorn GmbH', web='maxxikuechen.de', fonts='r14egg', runde=RUNDE,
    title='MAXXI Küchen – Ihre Traumküche in Bockhorn, Wilhelmshaven und Westerstede', desc='MAXXI Küchen: Küchenplanung mit 3D-Visualisierung, Ausstellungsküchen sofort verfügbar, Montage aus einer Hand. Bockhorn, Wilhelmshaven, Westerstede, Cloppenburg.',
    tel='04453 483830', tel_i='+494453483830', mail='info@maxxikuechen.de', adresse='Hilgenholter Str. 49, 26345 Bockhorn', google=(4.7, 74),
    cta='Termin buchen', nav=[('Ausstellungsküchen', 'ausstellung'), ('Ablauf', 'ablauf'), ('Küchen', 'stile'), ('Maxxi Maler', 'maler'), ('Kontakt', 'kontakt')],
    hours=[('Mo', 'geschlossen'), ('Di – Fr', '9:00 – 18:00'), ('Sa', '9:00 – 14:00')],
    form_opts=['Neue Küche', 'Ausstellungsküche', 'Malerarbeiten (MAXXI MALER)', 'Standort Wilhelmshaven', 'Standort Westerstede', 'Sonstiges'],
    form_h3='Beratungstermin anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Standort Bockhorn', kt_h2='Ihre Traumküche <em>wartet auf Sie.</em>', kt_p='Weitere Ausstellungen: Heuweg 5 in Wilhelmshaven (04421 300460) und Bahnhofstr. 16 in Westerstede (04488 5203560).',
    social=[('Instagram', 'https://www.instagram.com/maxxi_kuechen/')], rv_h2='Das sagen <em>unsere Kunden.</em>',
    vars=V.format(ink='#1b2440', mute='#5a6075', p='#BE0027', pi='#fff', dk='#1f3a8a', s2='#f3f5fa', fh='"Montserrat",system-ui,sans-serif', fb='"Montserrat",system-ui,sans-serif', lh=44, ft='#14235a'),
    css='''.h2{font-weight:800;letter-spacing:-.02em;line-height:1.06}.h2 em{font-style:normal;color:#BE0027}.st.dk .h2 em{color:#ff8a9c}.alt{background:var(--s2)}
.st.dk{background:#1f3a8a;color:#fff}.st.dk .lead{color:rgba(255,255,255,.86)}.st.dk .tl b{color:#fff}.rd .road div::before{background:#BE0027}.ft img{filter:brightness(0) invert(1)}''' + RUND)
S['css2'] = '.hz{--hz-bg:#1f3a8a;--hz-ink:#fff;--hz-mute:rgba(255,255,255,.86);--hz-stroke:rgba(190,0,39,.45);--hz-line:rgba(255,255,255,.22)}.hz h1{font-weight:800;font-size:clamp(34px,4.2vw,66px)}.hz h1 em{color:#ffb3c0;font-style:normal}.hz .ey{color:#c9d4ff}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}'
S['bot'] = BOT('Mila', 'Ihre Küchen-Lotsin', 'MAXXI Küchen', S, [
    ['Öffnungszeiten Bockhorn', 'Montag geschlossen. Di–Fr 9–18 Uhr, Sa 9–14 Uhr.'],
    ['Gibt es Ausstellungsküchen?', 'Ja, an allen Standorten. Sie sind komplett geplant, montiert und sofort verfügbar, mit deutlichem Preisvorteil.'],
    ['Beraten Sie auch zu Hause?', 'Ja, Beratung vor Ort im Studio oder bei Ihnen zu Hause. Telefon Bockhorn: 04453 483830.']],
    ['#ausstellung', '#ablauf', '#stile', '#kontakt'])
S['img'] = {'logo.png': ('maxxi/img/i001.png', 600, 'alphacrop'), 'h1.jpg': ('maxxi/img/i037.jpg', 0), 'h2.jpg': ('maxxi/img/i034.jpg', 0), 'h3.jpg': ('maxxi/img/i039.jpg', 0),
    'a1.jpg': ('maxxi/img/i051.jpg', 0), 'a2.jpg': ('maxxi/img/i048.jpg', 0), 'a3.jpg': ('maxxi/img/i046.jpg', 0), 'a4.jpg': ('maxxi/img/i044.jpg', 0), 'a5.jpg': ('maxxi/img/i047.jpg', 0), 'a6.jpg': ('maxxi/img/i058.jpg', 0),
    'k1.jpg': ('maxxi/img/i035.jpg', 1400), 'k2.jpg': ('maxxi/img/i040.jpg', 1400), 'k3.jpg': ('maxxi/img/i038.jpg', 1400), 'maler.jpg': ('maxxi/img/i063.jpg', 0)}
S['logo'] = 'logo.png'
S['body'] = b_maxxi

# ───────────── 2. Küchen Frank, Münster ─────────────
def b_frank(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='20+',
        ubar=[('Über 20 Jahre', 'handwerkliche Leidenschaft'), ('Selbst montiert', 'jede Küche millimetergenau'), ('Beratung vor Ort', 'auch auf Russisch')],
        ey='Küchen Frank · Küchenplanung und Montage in Münster',
        h1='Willkommen <em>Zuhause.</em>',
        sub='Viktor Frank plant Ihre Küche persönlich, bei Ihnen vor Ort am Laptop, und baut sie selbst auf. Vom Aufmaß bis zur Montage aus einer Hand.'))
        + story('ueber', 'Über mich', 'Jede Küche ist so individuell <em>wie der Mensch selbst.</em>', [
            'Seit mehr als 20 Jahren gehe ich meiner handwerklichen Leidenschaft nach. In all den Jahren durfte ich viele schöne Küchenprojekte mit meinen Kunden umsetzen. Die Größe des Raums spielt dabei keine Rolle.',
            'Steht die Planung, mache ich mich an die Umsetzung. Ich arbeite präzise und achte auf die Qualität der Materialien. Jede Küche wird selbst montiert und auf Ihre Bedürfnisse angepasst.'], 'viktor.jpg', 'Viktor Frank, Geschäftsführer der Küchen Frank GmbH',
            tl=[('Über 20 Jahre', 'Erfahrung'), ('Deutsch & Russisch', 'Beratung'), ('Nach Termin', 'flexibel für Sie da')])
        + gallery('galerie', 'Unsere Werke', 'Lassen Sie sich <em>inspirieren.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', '', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'),
            ('g6.jpg', 'w2', '50% 60%'), ('g7.jpg', '', '50% 50%'), ('g8.jpg', '', '50% 50%')], 'alt')
        + svc('leistungen', 'Leistungen', 'Von der Planung <em>bis zum letzten Handgriff.</em>', 'Alles, was Ihre neue Küche braucht, und das, was danach kommt.', [
            ('Computerplanung vor Ort', 'Wir planen Ihr neues Schmuckstück nach Maß bei Ihnen am Laptop. Jeder Wunsch fließt sofort ein.'),
            ('Präzise Montage', 'Millimetergenau bei Ihnen zu Hause, inklusive Anschluss aller Elektrogeräte.'),
            ('Fliesenspiegel & Installationspläne', 'Für Fliesenleger und Elektriker, damit alle Gewerke reibungslos zusammenarbeiten.'),
            ('Finanzierung', 'Auf Wunsch bieten wir Ihnen eine Finanzierungsmöglichkeit an.'),
            ('Küchenumzug', 'Wir ändern, erweitern, transportieren und montieren Ihre bei uns gekaufte Küche in der neuen Wohnung.'),
            ('Starke Marken', 'Nobilia, Nolte, Ballerina, Häcker, Leicht und Symatic.')], 'dk')
        + contact(s) + footer(s))

S = SITES['frank'] = site(
    slug='kuechen-frank-muenster', firma='Küchen Frank GmbH', web='küchen-frank.de', fonts='auszeit', runde=RUNDE,
    title='Küchen Frank – Küchenplanung und Montage in Münster', desc='Küchen Frank in Münster: über 20 Jahre Erfahrung, Planung vor Ort am Laptop, Montage durch den Inhaber, Marken wie Nobilia, Nolte, Häcker und Leicht.',
    tel='0173 7225198', tel_i='+491737225198', mail='kuechen.frank@gmx.de', adresse='Stiegkamp 41, 48161 Münster', google=(5.0, 63),
    cta='Termin anfragen', nav=[('Über mich', 'ueber'), ('Galerie', 'galerie'), ('Leistungen', 'leistungen'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nur nach Vereinbarung'), ('Festnetz', '02534 977627'), ('Mobil / WhatsApp', '0173 7225198')],
    form_opts=['Neue Küche', 'Küchenumzug', 'Erweiterung / Änderung', 'Sonstiges'],
    form_h3='Termin anfragen', form_p='Wir sind nicht ständig im Büro. Hinterlassen Sie Ihre Nummer, Viktor Frank ruft Sie zurück.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Ihr Termin <em>mit Viktor Frank.</em>', kt_p='Gern per Telefon, E-Mail oder WhatsApp. Nennen Sie uns gerne die Nummer eines Galerie-Bildes als Referenz.',
    social=[('Instagram', 'https://www.instagram.com/kuechen.frank/')], logo_txt='Küchen-Frank',
    vars=V.format(ink='#1c1c1c', mute='#5c5a57', p='#2a2a2a', pi='#fff', dk='#1c1c1c', s2='#f4f2ef', fh='"Libre Caslon Text",Georgia,serif', fb='"DM Sans",system-ui,sans-serif', lh=40, ft='#151515'),
    css='''.h2{font-weight:400;letter-spacing:-.01em;line-height:1.1}.h2 em{color:#9a7a52}.sv.dk .h2 em{color:#d8b98c}.alt{background:var(--s2)}
.sv.dk{background:#1c1c1c;color:#fff}.sv.dk .lead{color:rgba(255,255,255,.82)}.sv .row div{border-top:3px solid #9a7a52}.lt-logo{font-family:"Libre Caslon Text",Georgia,serif;font-weight:400;letter-spacing:.06em}
.st figure img{object-position:50% 20%}.btn-a{background:#9a7a52;color:#fff}''' + RUND)
S['css2'] = '.hz{--hz-bg:#1c1c1c;--hz-ink:#fff;--hz-mute:rgba(255,255,255,.84);--hz-stroke:rgba(216,185,140,.35);--hz-line:rgba(255,255,255,.2)}.hz h1{font-weight:400;font-size:clamp(40px,5vw,78px)}.hz h1 em{color:#d8b98c}.hz .ey{color:#d8b98c}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}'
S['bot'] = BOT('Lena', 'Ihre Küchen-Lotsin', 'Küchen Frank', S, [
    ['Wann kann ich vorbeikommen?', 'Termine gibt es nur nach Vereinbarung, da wir oft bei Kunden vor Ort sind. Mobil: 0173 7225198.'],
    ['Wer montiert die Küche?', 'Jede Küche wird von uns selbst montiert, millimetergenau und inklusive Anschluss der Elektrogeräte.'],
    ['Welche Marken?', 'Unter anderem Nobilia, Nolte, Ballerina, Häcker, Leicht und Symatic.']],
    ['#ueber', '#galerie', '#leistungen', '#kontakt'])
FF = 'frank/full/'
S['img'] = {'h1.jpg': ('frank/img/i002.jpg', 1800), 'h2.jpg': (FF + 'i010.jpg', 0), 'h3.jpg': (FF + 'i033.jpg', 0), 'viktor.jpg': ('frank/img/i013.png', 0),
    'g1.jpg': (FF + 'i006.jpg', 0), 'g2.jpg': ('frank/img/i040.jpeg', 0), 'g3.jpg': (FF + 'i021.jpg', 0), 'g4.jpg': (FF + 'i026.jpg', 0), 'g5.jpg': (FF + 'i029.jpg', 0),
    'g6.jpg': (FF + 'i031.jpg', 0), 'g7.jpg': (FF + 'i024.jpg', 0), 'g8.jpg': ('frank/img/i043.jpeg', 0)}
S['body'] = b_frank

# ───────────── 3. Küchenstudio Peckedrath, Hamm ─────────────
def b_peck(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='1900',
        ubar=[('Seit 1900', 'Familienbetrieb in dritter Generation'), ('8 Köpfe', 'Fachplaner und eigene Monteure'), ('Aufmaß vor Ort', 'mit Kostenschätzung')],
        ey='Küchenstudio Peckedrath · Caldenhofer Weg, Hamm',
        h1='Wir nehmen nicht nur an Ihrer Küche Maß, <em>sondern auch an Ihren Vorstellungen.</em>',
        sub='Ob Hobbykoch, Designfan oder Chef de Cuisine: Mit persönlicher Beratung und professioneller Küchenplanung machen wir Ihre Traumküche wahr. Von Hammern für Hammer.'))
        + team('familie', 'Seit über 100 Jahren in Hamm', 'Hans und Ludger Peckedrath, <em>dritte Generation.</em>', 'Gegründet im Jahr 1900. Heute führen die Brüder das Küchenstudio mit Traditionsbewusstsein, handwerklicher Begabung und unternehmerischer Ambition. Aus Überzeugung und von Geburt an in Hamm für Sie da.', [
            ('t1.jpg', 'Hans Peckedrath', 'Inhaber'), ('t2.jpg', 'Ludger Peckedrath', 'Inhaber, Geschäftsführer'), ('t3.jpg', 'Marcel Slojewski', 'Beratung, Planung und Verkauf'), ('t4.jpg', 'Peter Schwertfeger', 'Montage')], 'dk')
        + svc('service', 'Unsere Serviceleistungen', 'Rundum sorglos, <em>zu fairen Preisen.</em>', 'Zertifizierte Küchenfachplaner und ausgebildete Monteure begleiten Sie von der ersten Idee bis zur fertigen Küche.', [
            ('Individuelle Küchenplanung', 'Die Planung richtet sich nach Ihren Bedürfnissen, Vorstellungen und den Gegebenheiten vor Ort.'),
            ('Aufmaß & Kostenschätzung', 'Wir kommen zu Ihnen nach Hause, nehmen selbst Aufmaß und schätzen die Kosten ein.'),
            ('Fachgerechte Montage', 'Ausschließlich durch geschultes Fachpersonal aus unserem Team.'),
            ('Starke Partner', 'Als Partner der GARANT Gruppe bieten wir exklusive Kollektionen und große Marken wie Häcker und nobilia.')], 'alt')
        + scroller('kuechen', 'Unsere Themenwelten', 'Von der Einbauküche <em>bis zur Kücheninsel.</em>', 'Ein Blick in die Küchenwelten, die wir für Sie planen. Den Rest zeigen wir Ihnen in unserer Ausstellung.', [
            ('Kücheninsel', 'k1.jpg', 'Arbeitsfläche, Kochfeld und Treffpunkt in einem.', '50% 50%'),
            ('Landhausküche', 'k2.jpg', 'Gemütlich, mit Rahmenfronten und Holz.', '50% 50%'),
            ('Grifflos in Holz', 'k3.jpg', 'Warme Fronten, klare Linien.', '50% 50%'),
            ('Farbige Fronten', 'k4.jpg', 'Mutig kombiniert, wohnlich geplant.', '50% 50%'),
            ('Offenes Wohnen', 'k5.jpg', 'Küche, Essplatz und Wohnraum aus einem Guss.', '50% 50%'),
            ('Schwarz & Holz', 'k6.jpg', 'Edle Optik mit Hochschrank-Zeile.', '50% 50%')])
        + promo('sale', 'sale.jpg', 'Musterküchen-Abverkauf', 'Ausstellungsküchen <em>zu Sonderkonditionen.</em>',
                'Ein Teil unserer Ausstellung sucht ein neues Zuhause. Fragen Sie nach den aktuellen Abverkaufsküchen.',
                ['Markenküchen aus der Ausstellung', 'Besichtigen vor dem Kauf', 'Planung und Montage wie gewohnt'], 'Abverkauf anfragen')
        + contact(s) + footer(s))

S = SITES['peck'] = site(
    slug='kuechenstudio-peckedrath-hamm', firma='Küchenstudio Peckedrath GmbH', web='traumkueche.de', fonts='r14sch', runde=RUNDE,
    title='Küchenstudio Peckedrath – Ihr Küchenstudio in Hamm seit 1900', desc='Küchenstudio Peckedrath in Hamm: Familienbetrieb seit 1900, individuelle Küchenplanung, Aufmaß vor Ort, fachgerechte Montage, Musterküchen-Abverkauf.',
    tel='02381 24212', tel_i='+49238124212', mail='peckedrath@traumkueche.com', adresse='Caldenhofer Weg 69-71, 59063 Hamm', google=(4.7, 40),
    cta='Termin anfragen', nav=[('Familie', 'familie'), ('Service', 'service'), ('Küchen', 'kuechen'), ('Abverkauf', 'sale'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '9:00 – 12:30, 14:30 – 18:00'), ('Sa', '9:00 – 13:00'), ('Beratung', 'auch außerhalb nach Termin')],
    form_opts=['Neue Küche', 'Aufmaß vor Ort', 'Musterküchen-Abverkauf', 'Elektrogeräte', 'Sonstiges'],
    form_h3='Kennenlerngespräch vereinbaren', form_p='Hinterlassen Sie Ihre Nummer. Wir melden uns und finden einen Termin, gern auch außerhalb der Öffnungszeiten.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Besuchen Sie uns <em>am Caldenhofer Weg.</em>', kt_p='Lernen Sie unser Team kennen. Wir freuen uns darauf, Sie in Hamm zu begrüßen.',
    social=[('Instagram', 'https://www.instagram.com/kuechenstudiopeckedrath/')],
    vars=V.format(ink='#232323', mute='#5d5d5d', p='#00A0A7', pi='#fff', dk='#15779B', s2='#eef6f7', fh='"Poppins",system-ui,sans-serif', fb='"Poppins",system-ui,sans-serif', lh=46, ft='#1b2b30'),
    css='''.h2{font-weight:700;letter-spacing:-.02em;line-height:1.08}.h2 em{font-style:normal;color:#00A0A7}.tm.dk .h2 em{color:#7fe3e8}.alt{background:var(--s2)}
.tm.dk{background:#15779B;color:#fff}.tm.dk .lead{color:rgba(255,255,255,.88)}.tm .grid{grid-template-columns:repeat(4,minmax(0,280px));justify-content:center}@media(max-width:820px){.tm .grid{grid-template-columns:1fr 1fr}}.tm .grid figure div{aspect-ratio:1/1}.tm .grid figure div img{object-position:50% 25%}
.promo .tag{background:#00A0A7;color:#fff}''' + RUND)
S['css2'] = '.hz{--hz-bg:#15779B;--hz-ink:#fff;--hz-mute:rgba(255,255,255,.88);--hz-stroke:rgba(0,160,167,.45);--hz-line:rgba(255,255,255,.22)}.hz h1{font-weight:700;font-size:clamp(30px,3.4vw,54px)}.hz h1 em{color:#9ff0f3;font-style:normal}.hz .ey{color:#bdf3f5}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-big{font-weight:800}'
S['bot'] = BOT('Paula', 'Ihre Küchen-Lotsin', 'dem Küchenstudio Peckedrath', S, [
    ['Öffnungszeiten', 'Mo–Fr 9–12:30 und 14:30–18 Uhr, Sa 9–13 Uhr. Beratung außerhalb der Öffnungszeiten nach Termin.'],
    ['Kommen Sie zum Aufmaß?', 'Ja, wir kommen zu Ihnen nach Hause, nehmen Aufmaß und schätzen die Kosten ein.'],
    ['Gibt es Abverkaufsküchen?', 'Ja, fragen Sie nach unseren Musterküchen im Abverkauf: 02381 24212.']],
    ['#familie', '#service', '#kuechen', '#kontakt'])
S['img'] = {'logo.png': ('peckedrath/img/i001.png', 0), 'h1.jpg': ('peckedrath/img/i148.jpg', 0), 'h2.jpg': ('peckedrath/img/i147.jpg', 0), 'h3.jpg': ('peckedrath/img/i164.jpg', 0),
    't1.jpg': ('peckedrath/img/x007.jpg', 0), 't2.jpg': ('peckedrath/img/x008.jpg', 0), 't3.jpg': ('peckedrath/img/t_marcel.jpg', 0), 't4.jpg': ('peckedrath/img/t_peter.jpg', 0),
    'k1.jpg': ('peckedrath/img/i166.jpg', 1400), 'k2.jpg': ('peckedrath/img/i141.jpg', 1400), 'k3.jpg': ('peckedrath/img/i157.jpg', 1400), 'k4.jpg': ('peckedrath/img/i150.jpg', 1400),
    'k5.jpg': ('peckedrath/img/i168.jpg', 1400), 'k6.jpg': ('peckedrath/img/i151.jpg', 1400), 'sale.jpg': ('peckedrath/img/i167.jpg', 1400)}
S['logo'] = 'logo.png'
S['body'] = b_peck
