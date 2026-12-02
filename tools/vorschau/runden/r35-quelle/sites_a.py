"""Akquise DM 02.12.2026 · Teil A: NK-Studio (Hannover-Kleefeld), Petra Mülder Kosmetik (Oldenburg), Kosmetikstudio Ferrie (Hannover)."""
from common import *
SITES = {}

# ───────────── 1. NK-Studio Hannover-Kleefeld ─────────────
def b_nk(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 50%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 40%'}, big='NK',
        ubar=[('Mo – Sa', '09:00 – 19:30 Uhr'), ('Online', 'Termin in 60 Sekunden'), ('Kleefeld', 'Stenhusenstraße 33A')],
        ey='NK-Studio · Nagel- & Kosmetikstudio in Hannover-Kleefeld',
        h1='Gepflegte Nägel. <em>Ruhige Behandlungen.</em>',
        sub='Maniküre, Pediküre, Kosmetik, Wimpern und Bioenergie-Massage bei Svetlana Mayer, zertifizierte Nageldesignerin und Kosmetikerin. Individuell, ohne Hektik und mit höchsten Hygienestandards.'))
        + scroller('naegel', 'Nagelstudio', 'Ihre Nägel. <em>Unser Handwerk.</em>', 'Vom Naturnagel bis zur Modellage: Wir beraten Sie ehrlich, welcher Look zu Ihnen und Ihrem Alltag passt.', [
            ('Naturnagel & Maniküre', 'n1.jpg', 'Pflege, Form und Glanz für Ihre eigenen Nägel, auf Wunsch mit Gel oder UV-Lack.', '50% 50%'),
            ('Babyboomer & French', 'n2.jpg', 'Die natürlichsten Soft-Looks: Nude, French und Babyboomer wirken elegant und gepflegt.', '50% 50%'),
            ('Nagelverlängerung', 'n3.jpg', 'Modellage für längere, stabile Nägel, individuell in Form und Länge.', '50% 50%'),
            ('Auffüllen / Refill', 'n4.jpg', 'Schonender und günstiger als ein Neuaufbau. Empfehlung: alle 3 bis 4 Wochen.', '50% 50%'),
            ('Gel oder Acryl entfernen', 'n5.jpg', 'Wir lösen alte Modellagen sauber und schonend für den Naturnagel.', '50% 50%')])
        + panels('kosmetik', 'Kosmetikstudio', 'Zeit für <em>Ihre Haut.</em>', 'Moderne Gesichtsbehandlungen, abgestimmt auf Ihren Hauttyp.', [
            ('Classic Facial', 'k1.jpg', 'Reinigen, pflegen, entspannen: die klassische Gesichtsbehandlung für jeden Hauttyp.', '50% 30%'),
            ('Aqua Facial', 'k2.jpg', 'Tiefe Porenreinigung mit Feuchtigkeit für ein frisches, klares Hautbild.', '50% 30%'),
            ('Deep-Cleansing & Peeling', 'k3.jpg', 'Gründliche Reinigung bei unreiner Haut und verstopften Poren.', '50% 30%'),
            ('Anti-Age & Lifting', 'k4.jpg', 'Pflege mit Wirkstoffen für eine straffere, ausgeruhte Ausstrahlung.', '50% 30%')], 'alt')
        + svc('richtig', 'Unser Versprechen', 'Sie sind bei uns richtig, <em>wenn …</em>', 'Nicht jedes Studio passt zu jeder Person. Unseres passt zu Ihnen, wenn Qualität für Sie wichtiger ist als Schnelligkeit.', [
            ('Ruhe statt Hektik', 'Sie legen Wert auf saubere, ruhige Behandlungen und möchten sich Zeit für sich nehmen.'),
            ('Ehrliche Beratung', 'Sie möchten eine Beratung, die ehrlich ist, und Ergebnisse, nicht nur ein gutes Gefühl.'),
            ('Feste Zeiten', 'Online buchen in 60 Sekunden, sofortige Bestätigung per E-Mail, bequem umbuchen.')], 'dk')
        + promo('gutschein', 'gutschein.jpg', 'Geschenkgutschein', 'Eine Auszeit <em>zum Verschenken.</em>',
                'Für Kosmetik, Maniküre, Pediküre oder Massage: Unsere Wertgutscheine sind übertragbar, in Teilbeträgen einlösbar und online bestellbar.',
                ['Verschiedene Wertstufen', 'Ideal zu Weihnachten oder zum Geburtstag', 'Im Studio abholbar'], 'Gutschein anfragen')
        + contact(s) + footer(s))

S = SITES['nk'] = site(
    slug='nk-studio-hannover-kleefeld', firma='NK-Studio Hannover-Kleefeld', web='nails-kosmetikstudio-hannover.de', fonts='r35nk', branche='Nagel- und Kosmetikstudio',
    title='NK-Studio Hannover-Kleefeld – Nagel- & Kosmetikstudio', desc='NK-Studio in Hannover-Kleefeld: Maniküre, Nagelmodellage, Pediküre, Kosmetik, Wimpern und Bioenergie-Massage bei Svetlana Mayer.',
    tel='0171 3666166', tel_i='+491713666166', mail='', adresse='Stenhusenstraße 33A, 30625 Hannover',
    cta='Termin anfragen', nav=[('Nägel', 'naegel'), ('Kosmetik', 'kosmetik'), ('Versprechen', 'richtig'), ('Gutschein', 'gutschein'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Sa', '09:00 – 19:30'), ('So', 'geschlossen')],
    form_opts=['Maniküre / Nägel', 'Pediküre', 'Kosmetik', 'Wimpern / Augenbrauen', 'Bioenergie-Massage', 'Gutschein', 'Sonstiges'],
    form_h3='Termin anfragen', form_p='Ihr Wunschtermin ist online nicht frei? Schreiben Sie uns kurz, wir finden einen passenden Termin.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Zentral in Kleefeld. <em>Wir freuen uns auf Sie.</em>', kt_p='Gut erreichbar auch aus Buchholz, Groß-Buchholz, Misburg, Bothfeld und der List.',
    social=[('Instagram', 'https://www.instagram.com/nails_kosmetikstudio/')],
    vars=V.format(ink='#2a1730', mute='#6b5a6e', p='#4A2350', pi='#fff', dk='#3a1b40', s2='#f8f5f7', fh='"Cinzel",Georgia,serif', fb='"Lato",system-ui,sans-serif', lh=58, ft='#2a1230') + ';--hd-bg:#f8f5f7',
    css='''.h2{font-weight:500;letter-spacing:.01em;line-height:1.12}.h2 em{font-style:normal;color:#b8865a}.dk .h2 em{color:#e3b98b}.alt{background:#f8f5f7}
.sv.dk{background:#3a1b40;color:#fff}.sv.dk .lead{color:rgba(255,255,255,.82)}.sv .row div{border-top:3px solid #c9a27a}
.promo .tag{background:#4A2350;color:#fff}.btn-a{background:#4A2350;color:#fff}.h2{hyphens:manual}''' + RUND)
S['css2'] = '.hz{--hz-bg:#3a1b40;--hz-ink:#fff;--hz-mute:rgba(255,255,255,.84);--hz-stroke:rgba(201,162,122,.4);--hz-line:rgba(255,255,255,.2)}.hz h1{font-weight:500;font-size:clamp(36px,4.2vw,66px)}.hz h1 em{color:#e3b98b;font-style:normal}.hz .ey{color:#e3b98b}.hz .btn-a{background:#c9a27a;color:#2a1230}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}'
S['bot'] = BOT('Nina', 'Ihre Studio-Lotsin', 'dem NK-Studio', S, [
    ['Öffnungszeiten', 'Mo–Sa 9:00–19:30 Uhr, sonntags geschlossen. Telefon: 0171 3666166.'],
    ['Wie oft sollte ich zum Auffüllen kommen?', 'Wir empfehlen alle 3 bis 4 Wochen, je nach Wachstum Ihrer Nägel.'],
    ['Gibt es Gutscheine?', 'Ja, Wertgutscheine für Kosmetik, Maniküre, Pediküre oder Massage, auch online bestellbar.']],
    ['#naegel', '#kosmetik', '#gutschein', '#kontakt'])
S['logo'] = 'logo.png'
S['img'] = {'logo.png': (R + 'nk/logo_trim.png', 0), 'h1.jpg': ('nk/img/i021.png', 1600), 'h2.jpg': ('nk/img/i016_big.png', 1600), 'h3.jpg': ('nk/img/i022_big.png', 1600),
    'n1.jpg': ('nk/img/i015_big.png', 900), 'n2.jpg': ('nk/img/i018_big.png', 900), 'n3.jpg': ('nk/img/i017_big.png', 900), 'n4.jpg': ('nk/img/i019_big.png', 900), 'n5.jpg': ('nk/img/i020_big.png', 900),
    'k1.jpg': ('nk/img/i023_big.png', 1200), 'k2.jpg': ('nk/img/i025_big.png', 1200), 'k3.jpg': ('nk/img/i024_big.png', 1200), 'k4.jpg': ('nk/img/i027_big.png', 1200),
    'gutschein.jpg': ('nk/img/i029_big.png', 1200)}
S['body'] = b_nk

# ───────────── 2. Petra Mülder Kosmetik, Oldenburg ─────────────
def b_pm(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg'], pos={'h1.jpg': '50% 30%'}, big='20+', side='l',
        ubar=[('20+ Jahre', 'selbstständig in der Kosmetik'), ('Seit 2016', 'Permanent Make-up'), ('Bürgerfelde', 'Dietrichsweg 88')],
        ey='Petra Mülder · Kosmetik & Permanent Make-up · Oldenburg',
        h1='Ihre Haut ist speziell. <em>Ich habe mich spezialisiert.</em>',
        sub='Gönnen Sie sich eine Auszeit in ruhiger, angenehmer Atmosphäre: Gesichtsbehandlungen mit dermazeutischer Wirkstoffkosmetik von CNC und natürliches Permanent Make-up.'))
        + story('ueber', 'Mein Studio und ich', 'Über 20 Jahre <em>Erfahrung in der Kosmetik.</em>', [
            'Seit über 20 Jahren bin ich im Bereich der Kosmetik selbstständig tätig, und es ist mir wichtig, an Fortbildungen teilzunehmen, um auf dem neuesten Stand zu sein.',
            'Ich arbeite mit den Produkten der Firma CNC (Creative-Natur-Cosmetic), dermazeutische Wirkstoffkosmetik aus Philippsburg. Seit 2016 biete ich Permanent Make-up an, mit Farbpigmenten, die auf ihre Verträglichkeit geprüft sind.'],
            'petra.jpg', 'Behandlungsraum im Studio in Oldenburg-Bürgerfelde',
            tl=[('20+ Jahre', 'selbstständig'), ('2016', 'Start Permanent Make-up'), ('CNC', 'Wirkstoffkosmetik')])
        + scroller('behandlungen', 'Behandlungen', 'Gesicht, Haut <em>und Permanent Make-up.</em>', 'Von der Beauty-Gesichtsbehandlung bis zur Härchenzeichnung: alles in einem ruhigen Studio.', [
            ('Permanent Make-up', 'b1.jpg', 'Augenbrauen, Lidstrich und Lippen: hautschonend betonte Konturen. Kein Nachschminken beim Sport, in der Sauna oder im Beruf.', '50% 40%'),
            ('Lippen mit Schattierung', 'b2.jpg', 'Natürlich betonte Lippen mit toxikologisch und mikrobiologisch geprüften Farbpigmenten.', '50% 50%'),
            ('Gesichtsbehandlungen', 'b3.jpg', 'Hautanalyse, Reinigung, Peeling, Massage und Maske. Dazu die aesthetic pharm-Behandlung mit hochkonzentrierten Monowirkstoffen.', '50% 35%'),
            ('Pflege für zu Hause', 'b4.jpg', 'aesthetic pharm plus von CNC-Kosmetik: Ihr Plus an Pflege für zu Hause, persönlich abgestimmt.', '50% 50%')])
        + preise('preise', 'Preisübersicht', 'Faire Preise, <em>klar aufgelistet.</em>', 'Ein Auszug aus meiner Preisliste.', [
            ('Gesicht', [('Beauty-Gesichtsbehandlung', 'Hautanalyse, Reinigung, Augenbrauenkorrektur, Peeling, Ausreinigung, Massage, Maske · ca. 75 Min.', '68 €'),
                         ('aesthetic pharm-Behandlung', 'Pflegeritual mit hochkonzentrierten Monowirkstoffen · ca. 90 Min.', '85 €'),
                         ('Diamant-Microdermabrasion', 'Tiefes Peeling bei Fältchen, großen Poren, Pigmentflecken · ca. 90 Min.', '78 €'),
                         ('Auszeit-Behandlung', 'Reinigung, Dekolleté-Hals-Gesichtsmassage, Ampulle · ca. 40 Min.', '43 €')]),
            ('Permanent Make-up', [('Augenbrauen', 'Härchenzeichnung, Schattierung', '350 €'), ('Lippen mit Schattierung', '', '350 €'),
                                   ('Lidstrich', 'zarte Betonung am Wimpernkranz', '180 €'), ('Lidstriche oben und unten', '', '320 €')])],
            'Preise laut Preisliste von Petra Mülder (Stand 01/2023), Permanent Make-up inklusive einer Nacharbeit. Bei einer Auffrischung innerhalb der ersten 24 Monate gibt es 50 % Rabatt.')
        + gallery('studio', 'Mein Studio', 'Ruhig, hell <em>und persönlich.</em>', [('st1.jpg', 'a', '50% 50%'), ('st2.jpg', 'b', '50% 50%'), ('st3.jpg', 'c', '50% 50%')], 'alt')
        + contact(s) + footer(s))

S = SITES['pm'] = site(
    slug='petra-muelder-kosmetik-oldenburg', firma='Petra Mülder Kosmetik', web='petra-muelder.de', fonts='r35pm',
    title='Petra Mülder – Kosmetik & Permanent Make-up in Oldenburg', desc='Petra Mülder Kosmetik in Oldenburg-Bürgerfelde: Gesichtsbehandlungen mit CNC-Wirkstoffkosmetik, Microdermabrasion und Permanent Make-up seit 2016.',
    tel='0441 9620283', tel_i='+494419620283', mail='kosmetik-petra-muelder@web.de', adresse='Dietrichsweg 88, 26127 Oldenburg',
    cta='Termin anfragen', nav=[('Über mich', 'ueber'), ('Behandlungen', 'behandlungen'), ('Preise', 'preise'), ('Studio', 'studio'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nur nach Absprache'), ('Mobil', '0172 4364826'), ('Bus', 'Linien 308 und 324')],
    form_opts=['Gesichtsbehandlung', 'aesthetic pharm-Behandlung', 'Microdermabrasion', 'Permanent Make-up', 'Warmwachs', 'Sonstiges'],
    form_h3='Termin anfragen', form_p='Termine gibt es nur nach Absprache. Schreiben Sie mir kurz, ich rufe Sie zurück.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt und Anfahrt', kt_h2='Auf Ihren Besuch <em>freue ich mich.</em>', kt_p='Sie finden mich in Oldenburg-Bürgerfelde, erreichbar mit den Buslinien 308 und 324.',
    social=[('Instagram', 'https://www.instagram.com/kosmetik.petra.muelder/')],
    vars=V.format(ink='#1d1b1a', mute='#5f5955', p='#9C6B5E', pi='#fff', dk='#1d1b1a', s2='#f6f1ee', fh='"DM Serif Display",Georgia,serif', fb='"DM Sans",system-ui,sans-serif', lh=44, ft='#1d1b1a'),
    css='''.h2{font-weight:400;line-height:1.08}.h2 em{color:#9C6B5E}.alt{background:#f6f1ee}.gl .grid{grid-template-columns:repeat(3,1fr)}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:4/5}
@media(max-width:820px){.gl .grid{grid-template-columns:1fr 1fr}}''' + PCSS + RUND)
S['css2'] = '.hz{--hz-bg:#1d1b1a;--hz-ink:#fff;--hz-mute:rgba(255,255,255,.84);--hz-stroke:rgba(156,107,94,.45);--hz-line:rgba(255,255,255,.2)}.hz h1{font-weight:400;font-size:clamp(38px,4.4vw,70px)}.hz h1 em{color:#d8a99a}.hz .ey{color:#d8a99a}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}'
S['bot'] = BOT('Lotta', 'Ihre Studio-Lotsin', 'Petra Mülder Kosmetik', S, [
    ['Wie bekomme ich einen Termin?', 'Termine gibt es nur nach Absprache: 0441 9620283 oder mobil 0172 4364826.'],
    ['Was kostet Permanent Make-up?', 'Augenbrauen oder Lippen mit Schattierung 350 €, Lidstrich ab 180 €, jeweils inklusive einer Nacharbeit (Preisliste Stand 01/2023).'],
    ['Mit welchen Produkten arbeiten Sie?', 'Mit CNC (Creative-Natur-Cosmetic), dermazeutische Wirkstoffkosmetik aus Philippsburg.']],
    ['#ueber', '#behandlungen', '#preise', '#kontakt'])
S['logo'] = 'logo.png'; S['logo_ft'] = 'logo_w.png'
S['img'] = {'logo.png': ('pm/img/i000.png', 0), 'logo_w.png': (R + 'pm/logo_white.png', 0), 'h1.jpg': ('pm/img/i001.jpg', 1200), 'petra.jpg': ('pm/img/i002.jpg', 1000),
    'b1.jpg': ('pm/img/i006.jpg', 0), 'b2.jpg': ('pm/img/i009.jpg', 0), 'b3.jpg': ('pm/img/i008.jpg', 0), 'b4.jpg': ('pm/img/i007.jpg', 0),
    'st1.jpg': ('pm/img/i002.jpg', 0), 'st2.jpg': ('pm/img/i003.jpg', 1000), 'st3.jpg': ('pm/img/i007.jpg', 0)}
S['body'] = b_pm

# ───────────── 3. Kosmetikstudio Ferrie, Hannover-Südstadt ─────────────
def b_fe(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '40% 50%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 50%'}, big='2000',
        ubar=[('Seit 2000', 'in Hannover'), ('Barrierefrei', 'Marienstraße 100'), ('Meisterhand', 'Fachkosmetikerin & Ausbilderin')],
        ey='Kosmetikstudio Ferrie · Hannover-Südstadt',
        h1='Kosmetik aus Meisterhand. <em>Seit 2000.</em>',
        sub='Individuelle Gesichtsbehandlungen, Aquafacial und RF-Microneedling, dazu Permanent Make-up, PhiBrows Microblading und medizinische Fußpflege. Ein Besuch bei uns fühlt sich an wie ein Kurzurlaub.'))
        + scroller('leistungen', 'Unsere Leistungen', 'Von klassisch <em>bis apparativ.</em>', 'Präzise auf Ihre Hautbedürfnisse abgestimmt, auf Basis neuester Erkenntnisse aus Kosmetik und Dermatologie.', [
            ('RF-Microneedling', 'l1.jpg', 'Bei Falten, Akne- und anderen Narben, großen Poren und Dehnungsstreifen. Kaum Belastung für die Haut, nahezu keine Ausfallzeit.', '50% 50%'),
            ('Microblading PhiBrows', 'l2.jpg', 'Natürlich perfekte Augenbrauen: feine Härchenzeichnung von Hand, kaum von echten Härchen zu unterscheiden.', '50% 40%'),
            ('Onetec Medical Beauty', 'l3.jpg', 'Couperose, Fibrome, kleine Äderchen, Altersflecken und Pigmentstörungen in Sekunden behandeln.', '50% 50%'),
            ('Permanent Make-up', 'l4.jpg', 'Mit Goldeneye: Augenbrauen, Lidstrich, Wimpernverdichtung und Lippen. Aufstehen, gut aussehen, fertig.', '50% 50%'),
            ('Gesichtsbehandlungen', 'l5.jpg', 'Anti-Aging express, Aloe Vera Face Lifting, Q10-Kaviar, Fruchtsäure und GREEN PEEL® Kräuterschälkur.', '50% 40%'),
            ('Wellness & Massage', 'l6.jpg', 'Wellness-Harmonie-Behandlung, Hot Stone Massage mit Basalt und Fußreflexzonenmassage.', '50% 40%')])
        + gallery('studio', 'Unser Studio', 'Barrierefrei, hell <em>und modern ausgestattet.</em>', [
            ('st1.jpg', 'a', '50% 50%'), ('st2.jpg', 'b', '50% 50%'), ('st3.jpg', 'c', '50% 50%'), ('st4.jpg', 'd', '50% 50%')], 'alt')
        + story('ueber', 'Über Ferrie', 'Seit über 24 Jahren <em>in der Marienstraße.</em>', [
            'Das Kosmetikstudio Ferrie verbindet Schönheit und Entspannung. Unser erfahrenes Team wird geführt von Fereshte Khoshneyat, staatlich geprüfte Fachkosmetikerin, medizinische Fußpflegerin, Pigmentistin und Ausbilderin.',
            'Unsere Mitarbeiterinnen sind staatlich geprüfte Kosmetikerinnen mit Zusatzausbildung zur Fingernagelspezialistin und medizinischen Fußpflegerin. Wir stehen für Präzision, Hygiene, individuelle Beratung und sichtbare Ergebnisse.'],
            'st5.jpg', 'Kosmetikstudio Ferrie, Marienstraße 100 in Hannover',
            tl=[('Barrierefrei', 'vollständig zugänglich'), ('Zertifiziert', 'Fachkunde nach NiSV'), ('Für Sie und Ihn', 'auch Männersache')], cls='dk')
        + svc('fusspflege', 'Mehr für Sie', 'Von Kopf <em>bis Fuß.</em>', 'Auch das gehört bei uns dazu.', [
            ('Med. Fußpflege', 'Ein entspannendes, wohltuendes Fußbad oder eine medizinische Fußpflege. Dazu Handparaffin und Nagelmodellage.'),
            ('Dauerhafte Haarentfernung', 'Sichere, hautschonende IPL mit Pulslicht (kein Laser) für nahezu alle Körperzonen.'),
            ('Kryolipolyse', 'Kontrollierte Kälte gegen hartnäckige Fettpolster, ganz ohne OP.')])
        + contact(s) + footer(s))

S = SITES['fe'] = site(
    slug='kosmetikstudio-ferrie-hannover', firma='Kosmetikstudio Ferrie', web='ferrie.de', fonts='r35fe',
    title='Kosmetikstudio Ferrie – Kosmetik aus Meisterhand in Hannover', desc='Kosmetikstudio Ferrie in Hannover-Südstadt seit 2000: RF-Microneedling, Aquafacial, PhiBrows Microblading, Permanent Make-up, med. Fußpflege. Barrierefrei.',
    tel='0511 5333472', tel_i='+495115333472', mail='ferrie@gmx.net', adresse='Marienstraße 100, 30171 Hannover',
    cta='Termin anfragen', nav=[('Leistungen', 'leistungen'), ('Studio', 'studio'), ('Über uns', 'ueber'), ('Fußpflege', 'fusspflege'), ('Kontakt', 'kontakt')],
    hours=[('Mo', 'geschlossen'), ('Di – Fr', '10:00 – 18:00'), ('Sa', 'nach Vereinbarung')],
    form_opts=['Gesichtsbehandlung', 'RF-Microneedling', 'Microblading / PhiBrows', 'Permanent Make-up', 'Med. Fußpflege', 'Haarentfernung', 'Sonstiges'],
    form_h3='Termin anfragen', form_p='Sagen Sie uns kurz, welche Behandlung Sie interessiert. Wir rufen Sie zurück.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Zentral in der Südstadt. <em>Barrierefrei für Sie da.</em>', kt_p='Bequem erreichbar mit dem Auto oder öffentlichen Verkehrsmitteln. Mobil: 0176 20082321.',
    social=[('Instagram', 'https://www.instagram.com/kosmetikstudio_ferrie/')],
    vars=V.format(ink='#1c2624', mute='#56625f', p='#2E5B55', pi='#fff', dk='#1f3f3b', s2='#f3f5f4', fh='"Prata",Georgia,serif', fb='"Manrope",system-ui,sans-serif', lh=64, ft='#18302d'),
    css='''.h2{font-weight:400;line-height:1.1}.h2 em{font-style:italic;color:#2E5B55}.dk .h2 em{color:#a9d3c9}.alt{background:#f3f5f4}
.st.dk{background:#1f3f3b;color:#fff}.st.dk .lead{color:rgba(255,255,255,.84)}.sv .row div{border-top:3px solid #2E5B55}.gl .grid{grid-template-columns:repeat(4,1fr)}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:3/4}
@media(max-width:820px){.gl .grid{grid-template-columns:1fr 1fr}}.st.dk .tl b{color:#a9d3c9}''' + RUND)
S['css2'] = '.hz{--hz-bg:#1f3f3b;--hz-ink:#fff;--hz-mute:rgba(255,255,255,.86);--hz-stroke:rgba(169,211,201,.35);--hz-line:rgba(255,255,255,.2)}.hz h1{font-weight:400;font-size:clamp(38px,4.4vw,70px)}.hz h1 em{color:#a9d3c9;font-style:italic}.hz .ey{color:#a9d3c9}.hz .btn-a{background:#fff;color:#1f3f3b}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}'
S['bot'] = BOT('Mara', 'Ihre Studio-Lotsin', 'Kosmetikstudio Ferrie', S, [
    ['Öffnungszeiten', 'Di–Fr 10–18 Uhr, samstags nach Vereinbarung, montags geschlossen. Telefon: 0511 5333472.'],
    ['Ist das Studio barrierefrei?', 'Ja, unsere Räume in der Marienstraße 100 sind vollständig barrierefrei zugänglich.'],
    ['Was ist Microblading?', 'Eine Härchenzeichnung der Augenbrauen von Hand, ohne Maschine. Das Ergebnis wirkt sehr natürlich.']],
    ['#leistungen', '#studio', '#ueber', '#kontakt'])
S['logo'] = 'logo.png'; S['logo_ft'] = 'logo_w.png'
S['img'] = {'logo.png': (R + 'fe/logo_dark.png', 300), 'logo_w.png': (R + 'fe/logo_white.png', 300),
    'h1.jpg': ('fe/img/i001.jpg', 1800), 'h2.jpg': ('fe/img/i004.jpg', 1800), 'h3.jpg': ('fe/img/i040.jpg', 1800),
    'l1.jpg': ('fe/img/i017.jpg', 1000), 'l2.jpg': ('fe/img/i027.jpg', 1000), 'l3.jpg': ('fe/img/i019.jpg', 1000), 'l4.jpg': ('fe/img/i035.jpg', 1000),
    'l5.jpg': ('fe/img/i050.jpg', 0), 'l6.jpg': ('fe/img/i053.jpg', 0),
    'st1.jpg': ('fe/img/i002.jpg', 1000), 'st2.jpg': ('fe/img/i003.jpg', 1000), 'st3.jpg': ('fe/img/i007.jpg', 1000), 'st4.jpg': ('fe/img/i049.jpg', 1000), 'st5.jpg': ('fe/img/i006.jpg', 1400)}
S['body'] = b_fe
