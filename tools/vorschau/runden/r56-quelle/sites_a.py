"""Akquise DM 30.12.2026 · Kosmetik: KimmyNails & Lashes (Oldenburg), La Sila Cosmetic (Essen-Rüttenscheid), Haut-Moment (Herne),
SKIN (Wolfsburg), Secret Skin (Paderborn). Texte, Bilder, Preise nur von den eigenen Seiten bzw. dem eigenen Instagram."""
from common import *
SITES = {}
TOP = '.hz-img{margin-top:84px}@media(max-width:820px){.hz-img{margin-top:66px!important}}'
GL4 = '.gl .grid{grid-template-columns:repeat(4,1fr)}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:%s}.gl .grid{grid-auto-rows:auto}@media(max-width:820px){.gl .grid{grid-template-columns:1fr 1fr}}'

def hzc(bg, ink, mute, acc, line='rgba(0,0,0,.12)', extra=''):
    return (f'.hz{{--hz-bg:{bg};--hz-ink:{ink};--hz-mute:{mute};--hz-stroke:{line};--hz-line:{line}}}.hz h1 em{{color:{acc}}}.hz .ey{{color:{acc}}}'
            f'.hz .btn-o{{color:{ink};border-color:{ink}}}' + extra)

# ───────────── 1. KimmyNails & Lashes, Oldenburg ─────────────
def b_kn(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 45%', 'h2.jpg': '50% 60%', 'h3.jpg': '50% 50%'}, big='KN',
        ubar=[('Seit 2006', 'Nageldesign aus Leidenschaft'), ('Bis 12D', 'Wimpernverlängerung'), ('Parken', 'direkt vor der Tür')],
        ey='KimmyNails &amp; Lashes · Beautystudio in Oldenburg',
        h1='Nägel und Wimpern, <em>die Eindruck machen.</em>',
        sub='Gel und Acryl, Stiletto und French, Lashlifting und Wimpernverlängerung bis 12D. Lassen Sie den Alltag hinter sich und genießen Sie die Zeit im Studio.'))
        + scroller('leistungen', 'Leistungen', 'Von den Nägeln <em>bis zu den Wimpern.</em>', 'Finden Sie die passende Anwendung in unseren Leistungen.', [
            ('Nagelmodellage', 'b1.jpg', 'Gel oder Acryl, Neumodellage inklusive French oder Fullcover. Design, Malerei und Charms auf Wunsch.', '50% 50%'),
            ('Wimpernverlängerung', 'b2.jpg', 'Ob Volumen oder natürliche Einzelwimpern: der perfekte Augenaufschlag, bis 12D.', '30% 50%'),
            ('Lashlifting', 'b3.jpg', 'Schwung für die eigenen Wimpern, inklusive Färben.', '50% 50%'),
            ('Waxing &amp; Brauen', 'b4.jpg', 'Augenbrauen inklusive Färben und Gesichtspartie, mit Warmwachs für seidig glatte Haut.', '50% 50%')], 'alt')
        + preise('preise', 'Preise', 'Klar und <em>auf einen Blick.</em>', 'Ein Auszug aus unserer Preisliste.', [
            ('Nägel', [('Neumodellage Gel / Acryl', 'inkl. French / Fullcover', '65 €'), ('Auffüllen', 'ca. 4. Woche', '53 €'), ('Maniküre mit Shellack', '', '39 €'), ('Überlänge, Stiletto, Edge', 'Aufpreis', '+20 €')]),
            ('Wimpern &amp; Waxing', [('Lashlifting', 'inkl. Färben', '45 €'), ('Wimpernverlängerung Neuanlage', 'bis 7D', '115 €'), ('Wimpernverlängerung Neuanlage', 'bis 12D', '122 €'), ('Augenbrauen', 'inkl. Färben', '15 €')])],
            'Preise laut kimmynails.de.')
        + gallery('studio', 'Unser Studio', 'Wohlfühlmomente <em>in privater Atmosphäre.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')])
        + story('ueber', 'Über mich', 'Wir haben unsere Leidenschaft <em>zum Beruf gemacht.</em>', [
            'Ich bin Kimmy, Inhaberin von KimmyNails &amp; Lashes. Nageldesignerin aus Leidenschaft seit 2006, spezialisiert auf Nagelmodellage in Gel oder Acryl.',
            'Seit 2014 bin ich außerdem Wimpernstylistin: Einzelwimpernverlängerung, Volumen 3D bis Ultra HD Volume, Wimpernlifting, Henna Brows und Gesichts-Waxing.'],
            'ueber.jpg', 'Kim Hermans, Inhaberin', tl=[('Hygiene', 'hoher Qualitäts- und Hygienestandard'), ('Produkte', 'gemäß aktueller Kosmetik-Verordnung'), ('Termine', 'online oder per Telefon')])
        + promo('schulungen', 'schulung.jpg', 'Für Nageldesignerinnen', 'Schulungen <em>bei KimmyNails.</em>',
                'Basic Class und Umsteigerkurs Gel / Acryl: ausführliche Theorie mit Unterlagen, Praxis an der Modellage und ein Diplom nach bestandenem Test. Die Trainer stehen auch nach der Ausbildung mit Rat zur Seite.',
                ['Basic Class: 250 € pro Tag zzgl. MwSt.', 'Umsteigerkurs Gel / Acryl: 250 € pro Tag zzgl. MwSt.', 'Wimpernverlängerung: Kurs auf Anfrage', 'Kleiner Imbiss und Getränke inklusive'], 'Schulung anfragen', 'alt')
        + contact(s) + footer(s))

S = SITES['kn'] = site(
    slug='kimmynails-lashes-oldenburg', firma='KimmyNails & Lashes', web='kimmynails.de', fonts='r28lg',
    title='KimmyNails & Lashes – Nagelstudio und Wimpern in Oldenburg', desc='KimmyNails & Lashes in Oldenburg: Nagelmodellage in Gel und Acryl, Wimpernverlängerung bis 12D, Lashlifting, Waxing und Schulungen. Alter Eichenhof 18-22.',
    tel='0152 564 577 01', tel_i='+4915256457701', mail='kimmynails@gmx.de', adresse='Alter Eichenhof 18, 26125 Oldenburg',
    cta='Termin anfragen', nav=[('Leistungen', 'leistungen'), ('Preise', 'preise'), ('Studio', 'studio'), ('Über mich', 'ueber'), ('Schulungen', 'schulungen'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'online über Plandok'), ('Telefon', '0152 564 577 01'), ('Parken', 'großer Aldi-Parkplatz')],
    form_opts=['Nagelmodellage', 'Auffüllen', 'Wimpernverlängerung', 'Lashlifting', 'Waxing / Brauen', 'Schulung', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Nennen Sie uns Ihre Nummer und Ihren Wunsch. Wir melden uns mit einem passenden Termin.', form_btn='Rückruf anfordern',
    kt_ey='Oldenburg', kt_h2='Wir freuen uns <em>auf Sie.</em>', kt_p='Parkplätze direkt vor der Tür: Bitte auf den großen Aldi-Parkplatz fahren.',
    social=[('Instagram', 'https://www.instagram.com/kimmynailsoldenburg/'), ('Facebook', 'https://facebook.com/kimmynails.oldenburg')], logo_txt='KimmyNails <span style="font-weight:400;opacity:.7">&amp; Lashes</span>',
    vars=V.format(ink='#2a2433', mute='#5b5466', p='#7a5fa6', pi='#fff', dk='#2a2433', s2='#f2eef8', fh='"Marcellus",Georgia,serif', fb='"Raleway",system-ui,sans-serif', lh=44, ft='#2a2433'),
    css='''.h2{font-weight:400;letter-spacing:-.01em;line-height:1.08;font-size:clamp(34px,4vw,58px)}.h2 em{font-style:normal;color:#7a5fa6}.dk .h2 em{color:#d7c6f0}.alt{background:#f2eef8}
.lt-logo{font-family:"Marcellus",Georgia,serif;font-weight:400;font-size:24px}.promo .tag{background:#7a5fa6;color:#fff}.st figure img{aspect-ratio:1/1;object-fit:cover;object-position:50% 25%}.st figure{max-width:520px}''' + GL4 % '3/4' + PCSS + RUND + FIX + TOP)
S['css2'] = hzc('#f2eef8', '#2a2433', '#514a5c', '#7a5fa6', extra='.hz h1{font-weight:400;font-size:clamp(40px,4.6vw,76px);line-height:1.03}')
S['bot'] = BOT('Kira', 'Ihre Studio-Lotsin', 'KimmyNails &amp; Lashes', S, [
    ['Wie bekomme ich einen Termin?', 'Online über Plandok oder telefonisch unter 0152 564 577 01.'],
    ['Was kostet eine Neumodellage?', 'Gel oder Acryl inklusive French oder Fullcover 65 €, Auffüllen nach ca. 4 Wochen 53 €.'],
    ['Wo kann ich parken?', 'Direkt vor der Tür, bitte auf den großen Aldi-Parkplatz fahren.']],
    ['#leistungen', '#preise', '#studio', '#kontakt'])
S['img'] = {'h1.jpg': ('kn/img/i005', 0), 'h2.jpg': ('kn/img/i000', 0), 'h3.jpg': ('kn/img/i002', 0),
    'b1.jpg': ('kn/img/i005', 0), 'b2.jpg': ('kn/img/i006', 0, (0.3, 0, 0.75, 1)), 'b3.jpg': ('kn/img/i006', 0, (0.05, 0, 0.5, 1)), 'b4.jpg': ('kn/img/i001', 0),
    'g1.jpg': ('kn/img/i000', 0), 'g2.jpg': ('kn/img/i001', 0), 'g3.jpg': ('kn/img/i002', 0), 'g4.jpg': ('kn/img/i005', 0),
    'ueber.jpg': ('kn/img/i009', 0), 'schulung.jpg': ('kn/img/i005', 0)}
S['body'] = b_kn

# ───────────── 2. La Sila Cosmetic, Essen-Rüttenscheid ─────────────
def b_ls(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 60%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 60%'}, big='LS', side='l',
        ubar=[('CND', 'Plexigel &amp; Shellac'), ('Med.', 'Fußpflege'), ('Rüttenscheid', 'Cäcilienstraße 8')],
        ey='La Sila Cosmetic · Beauty-Salon in Essen-Rüttenscheid',
        h1='Entspannung <em>statt Ablenkung.</em>',
        sub='Nägel, medizinische Fußpflege, Gesicht, Wimpern, Brows und Waxing. Bei beruhigender Musik, in exklusiver Umgebung: Persönlichkeit statt Trend.'))
        + gallery('naegel', 'Nageldesign', 'Weihnachten <em>bis in die Fingerspitzen.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')])
        + svc('leistungen', 'Leistungen', 'Vielseitig, <em>mit Herz und Präzision.</em>', 'Entfliehen Sie dem Alltag und genießen Sie einige Momente voller Ruhe.', [
            ('Maniküre', 'Klassisch, als Wellness-Maniküre oder mit CND Shellac und Plexigel, auf Wunsch mit Chrome oder Spezialdesign.'),
            ('Pediküre &amp; med. Fußpflege', 'Vom Fußbad über Hornhaut bis zum Lack: kosmetisch oder als medizinische Fußpflege.'),
            ('Gesichtspflege', 'Basispflege, Intensivpflege für unreine oder empfindliche Haut, Pure Collagen und Bio Lifting deluxe.'),
            ('Microneedling', 'Die CNC Micro Needling-Behandlung für Gesicht und Dekolleté.'),
            ('Wimpern &amp; Brows', 'Wimpern 1:1, 3D und Blooming, Lash- und Browlifting, Hennabrows, Färben und Zupfen.'),
            ('Waxing &amp; Sugaring', 'Haarentfernung mit Wachs oder Zuckerpaste, besonders sanft bei empfindlicher Haut.')], 'alt')
        + story('salon', 'Unser Salon', 'Ein Ort, <em>an dem Sie zur Ruhe kommen.</em>', [
            'Wir bieten Ihnen eine außergewöhnliche und gepflegte Einrichtung, maximale Professionalität, Herzlichkeit, Kompetenz, langjährige Erfahrung und Flexibilität.',
            'Echte Entspannung heißt: ein Ort fern von Lärm und Ablenkung, Handy aus. Genau so eine Auszeit möchten wir Ihnen schenken.'],
            'salon.jpg', 'La Sila Cosmetic, Essen-Rüttenscheid', tl=[('Mo, Di, Do, Fr', '10:30 – 19:00'), ('Do &amp; Fr', 'auf Anfrage bis 22 Uhr'), ('Sa', '10:00 – 15:00')], cls='dk')
        + promo('makeup', 'makeup.jpg', 'Für Ihren großen Tag', 'Make-up <em>für jeden Anlass.</em>',
                'Hochzeit, Gala, Abiball oder ein anderer besonderer Anlass: In unserem Salon zaubern wir ein perfekt abgestimmtes Make-up für Ihren glanzvollen Auftritt.',
                ['Individuelle, typgerechte Beratung', 'Visagistenarbeit mit Hautbehandlung', 'Augenbrauen und Wimpern färben auf Wunsch', 'Termine und Gutscheine über Salonkee'], 'Termin anfragen')
        + contact(s, 'alt') + footer(s))

S = SITES['ls'] = site(
    slug='la-sila-cosmetic-essen', firma='La Sila Cosmetic', web='la-sila-cosmetic.de', fonts='r51bs',
    title='La Sila Cosmetic – Beauty-Salon in Essen-Rüttenscheid', desc='La Sila Cosmetic in Essen-Rüttenscheid: Maniküre mit CND Plexigel und Shellac, medizinische Fußpflege, Gesichtspflege, Microneedling, Wimpern, Brows und Waxing.',
    tel='0201 799 393 81', tel_i='+4920179939381', mail='info@la-sila-cosmetic.de', adresse='Cäcilienstraße 8, 45130 Essen',
    cta='Termin anfragen', nav=[('Nageldesign', 'naegel'), ('Leistungen', 'leistungen'), ('Salon', 'salon'), ('Make-up', 'makeup'), ('Kontakt', 'kontakt')],
    hours=[('Mo, Di, Do, Fr', '10:30 – 19:00'), ('Mi', 'geschlossen'), ('Do &amp; Fr', 'auf Anfrage bis 22:00'), ('Sa', '10:00 – 15:00')],
    form_opts=['Maniküre / Plexigel', 'Pediküre / med. Fußpflege', 'Gesichtspflege', 'Microneedling', 'Wimpern / Brows', 'Waxing / Sugaring', 'Make-up'],
    form_h3='Termin anfragen', form_p='Nennen Sie uns Ihre Nummer und Ihren Wunsch. Wir rufen Sie zurück.', form_btn='Rückruf anfordern',
    kt_ey='Essen-Rüttenscheid', kt_h2='Gönnen Sie sich <em>eine Auszeit.</em>', kt_p='Termine auch über den Salonkee-Link auf Instagram. Inhaberin Sila Icer.',
    social=[('Instagram', 'https://www.instagram.com/lasilacosmetic/')], logo='logo.png', logo_ft='logo_w.png',
    vars=V.format(ink='#2b1c22', mute='#5f4c53', p='#8c1d40', pi='#fff', dk='#5c1029', s2='#f7f1ec', fh='"Cormorant Garamond",Georgia,serif', fb='"Open Sans",system-ui,sans-serif', lh=58, ft='#3d0b1c'),
    css='''.h2{font-weight:500;letter-spacing:-.01em;line-height:1.02;font-size:clamp(38px,4.4vw,64px)}.h2 em{font-style:italic;color:#8c1d40}.st.dk .h2 em,.dk .h2 em{color:#e7c66b}.alt{background:#f7f1ec}
.promo .tag{background:#c9a24a;color:#2b1c22}.st figure img{aspect-ratio:4/3;object-fit:cover}.st.dk .tl div::before{background:#e7c66b}''' + GL4 % '1/1' + PCSS + RUND + FIX + TOP)
S['css2'] = hzc('#f7f1ec', '#2b1c22', '#55444a', '#8c1d40', extra='.hz h1{font-weight:500;font-size:clamp(46px,5.2vw,86px);line-height:.98}.hz h1 em{font-style:italic}')
S['bot'] = BOT('Lia', 'Ihre Salon-Lotsin', 'La Sila Cosmetic', S, [
    ['Wann haben Sie geöffnet?', 'Montag, Dienstag, Donnerstag und Freitag 10:30 bis 19 Uhr, Donnerstag und Freitag auf Anfrage bis 22 Uhr, samstags 10 bis 15 Uhr. Mittwoch geschlossen.'],
    ['Womit arbeiten Sie bei den Nägeln?', 'Mit CND Plexigel für den Aufbau und CND Shellac für die Farbe.'],
    ['Bieten Sie medizinische Fußpflege an?', 'Ja, auch mit Lack, Shellac oder Plexigel.']],
    ['#naegel', '#leistungen', '#salon', '#kontakt'])
CR = (0, 0.36, 1, 1)
S['img'] = {'logo.png': ('ls/img/i010', 400, 'alphacrop'), 'logo_w.png': ('ls/img/i001', 579, 'alphacrop'),
    'h1.jpg': ('ls/img/i025', 1920), 'h2.jpg': ('ls/img/i035', 0, (0, 0, 1, 0.66)), 'h3.jpg': ('ls/img/i024', 1920),
    'g1.jpg': ('ls/ig/p_DhNOys7sn90', 0, CR), 'g2.jpg': ('ls/ig/p_DgxK2DzCxZJ', 0, CR), 'g3.jpg': ('ls/ig/p_DhNPOdZMTvN', 0, CR), 'g4.jpg': ('ls/ig/p_Dgdcol0h7uJ', 0, CR),
    'salon.jpg': ('ls/img/i035', 0, (0, 0, 1, 0.66)), 'makeup.jpg': ('ls/img/i031', 0)}
S['body'] = b_ls

# ───────────── 3. Haut-Moment, Herne ─────────────
def b_hm(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 35%', 'h2.jpg': '50% 60%', 'h3.jpg': '50% 50%'}, big='HM',
        ubar=[('Belico', 'med. BioTech Cosmetic'), ('90 Min.', 'Luxus-Behandlung'), ('Herne', 'Bochumer Straße 174')],
        ey='Kosmetikstudio Haut-Moment · Larisa Unger · Herne',
        h1='Schenken Sie Ihrer Haut <em>einen Moment.</em>',
        sub='Gesichtsbehandlungen mit hochwirksamer Naturkosmetik von Belico, Permanent Make-up und Massagen. Ruhe, Entspannung und Wohlfühlmomente für Körper, Geist und Seele.'))
        + story('ueber', 'Über mich', 'Eine Insel der Ruhe, <em>mitten im Alltag.</em>', [
            'Nach meiner Ausbildung zur staatlich anerkannten Beauty- und Wellness-Fachfrau habe ich langjährige Erfahrung gesammelt, vom Kosmetikstudio bis zum Spa. Dazu kommen Fortbildungen in Ayurveda, Hot Stone und Lomi-Lomi-Nui.',
            'Ich möchte mit meinem Studio für Sie eine Insel der Ruhe sein, aus der Sie gestärkt in Ihren Alltag zurückkehren. Ihre Larisa Unger'],
            'ueber.jpg', 'Larisa Unger, Inhaberin', tl=[('Ausbildung', 'staatl. anerkannte Beauty- und Wellness-Fachfrau'), ('Produkte', 'Belico Derma Concept'), ('Absagen', 'bitte telefonisch oder per SMS/WhatsApp')])
        + preise('behandlungen', 'Gesichtsbehandlungen', 'Ihre Haut <em>im Mittelpunkt.</em>', 'Alle Leistungen sind frei kombinierbar. Augenbrauen und Wimpern färben ist bei den großen Behandlungen inklusive.', [
            ('Gesicht', [('Basis-Gesichtsbehandlung', 'ca. 60 Minuten', '60 €'), ('Luxus-Behandlung', 'ca. 90 Minuten', '80 €'), ('Hydro-Balance', 'ca. 100 Minuten, Kollagen-Vliesmaske', '95 €'), ('Luxury Skin Repair', 'ca. 105 Minuten, Anti Age System', '100 €')]),
            ('Pakete &amp; Extras', [('Hautsache rein', 'für Schüler und Studenten, ca. 45 Min.', '40 €'), ('Basis-Paket', 'Gesicht, Massage, Maniküre, 110 Min.', '105 €'), ('Luxus-Paket', 'Gesicht, Massage, Maniküre, 140 Min.', '125 €'), ('Anti-Stress-Massage', 'ca. 40 Minuten', '38 €')])],
            'Preise laut haut-moment.de, gültig ab 1. Februar 2025.', 'alt')
        + scroller('mehr', 'Mehr als Kosmetik', 'Permanent Make-up, <em>Wellness, Hochzeit.</em>', 'Wenn nicht das Richtige dabei ist, schnüren wir gemeinsam Ihr persönliches Wohlfühlpaket.', [
            ('Permanent Make-up', 'p1.jpg', 'Powder-Augenbrauen, Wimpernkranzverdichtung und Aquarell-Lippen.', '62% 45%'),
            ('Wellness', 'p2.jpg', 'Anti-Stress-Massage, Hot Stone, Honig-Massage und ayurvedische Ölmassage.', '50% 50%'),
            ('Hochzeits-Paket', 'p3.jpg', 'Drei Termine: Luxusbehandlung mit Vorschminken, Kontrolltermin und Braut-Make-up am großen Tag.', '50% 50%'),
            ('Belico Derma Concept', 'p4.jpg', 'Qualitätspräparate, die sich an Naturprodukten orientieren, ohne Silikon und Erdöl.', '50% 50%')])
        + gallery('studio', 'Das Studio', 'Wohlfühlmomente <em>in angenehmem Ambiente.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')], 'alt')
        + contact(s) + footer(s))

S = SITES['hm'] = site(
    slug='haut-moment-herne', firma='Kosmetikstudio Haut-Moment', web='haut-moment.de', fonts='r46maia',
    title='Kosmetikstudio Haut-Moment – Larisa Unger in Herne', desc='Kosmetikstudio Haut-Moment in Herne: Gesichtsbehandlungen mit Belico, Permanent Make-up, Wellness-Massagen und Hochzeits-Paket. Bochumer Straße 174.',
    tel='02323 399 70 40', tel_i='+4923233997040', mail='info@haut-moment.de', adresse='Bochumer Straße 174, 44625 Herne',
    cta='Termin anfragen', nav=[('Über mich', 'ueber'), ('Behandlungen', 'behandlungen'), ('Mehr', 'mehr'), ('Studio', 'studio'), ('Kontakt', 'kontakt')],
    hours=[('Telefon', '02323 399 70 40'), ('Mobil / WhatsApp', '0178 520 94 05'), ('Termine', 'nach Vereinbarung')],
    form_opts=['Gesichtsbehandlung', 'Kennenlern-Behandlung', 'Permanent Make-up', 'Massage / Wellness', 'Hochzeits-Paket', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Nennen Sie mir Ihre Nummer. Ich rufe Sie zurück und wir finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Herne', kt_h2='Ich freue mich <em>auf Sie.</em>', kt_p='Termin-Änderungen oder -Absagen bitte nur telefonisch oder per SMS/WhatsApp.',
    social=[('Instagram', 'https://www.instagram.com/kosmetikstudio_haut_moment/')], logo='logo.png', logo_ft='logo_w.png',
    vars=V.format(ink='#2c2f24', mute='#5a5d50', p='#5f6d3a', pi='#fff', dk='#3b4325', s2='#f6f3ea', fh='"EB Garamond",Georgia,serif', fb='"Raleway",system-ui,sans-serif', lh=52, ft='#3b4325'),
    css='''.h2{font-weight:400;letter-spacing:-.01em;line-height:1.05;font-size:clamp(36px,4.2vw,62px)}.h2 em{font-style:italic;color:#5f6d3a}.dk .h2 em{color:#e8e0bd}.alt{background:#f6f3ea}
.promo .tag{background:#5f6d3a;color:#fff}.st figure img{aspect-ratio:4/5;object-fit:cover}''' + GL4 % '4/5' + PCSS + RUND + FIX + TOP)
S['css2'] = hzc('#f6f3ea', '#2c2f24', '#53564a', '#5f6d3a', extra='.hz h1{font-weight:400;font-size:clamp(42px,4.8vw,80px);line-height:1.02}.hz h1 em{font-style:italic}')
S['bot'] = BOT('Lara', 'Ihre Studio-Lotsin', 'Haut-Moment', S, [
    ['Mit welchen Produkten arbeiten Sie?', 'Mit den Qualitätspräparaten von Belico, med. BioTech Cosmetic, ohne Silikon und Erdöl.'],
    ['Was kostet eine Gesichtsbehandlung?', 'Die Basis-Gesichtsbehandlung (ca. 60 Minuten) kostet 60 €, die Luxus-Behandlung (ca. 90 Minuten) 80 €.'],
    ['Wie sage ich einen Termin ab?', 'Bitte nur telefonisch oder per SMS/WhatsApp unter 0178 520 94 05.']],
    ['#ueber', '#behandlungen', '#mehr', '#kontakt'])
S['img'] = {'logo.png': ('/home/claude/r56raw/hm/logo_dark.png', 560), 'logo_w.png': ('/home/claude/r56raw/hm/logo_cream.png', 560),
    'h1.jpg': ('hm/img/i039', 2048), 'h2.jpg': ('hm/img/i043', 2048), 'h3.jpg': ('hm/img/i038', 2048),
    'ueber.jpg': ('hm/img/i039', 1400, (0.2, 0, 0.75, 1)),
    'p1.jpg': ('hm/img/i036', 0), 'p2.jpg': ('hm/img/i042', 1200), 'p3.jpg': ('hm/img/i053', 0), 'p4.jpg': ('hm/img/i038', 1200),
    'g1.jpg': ('hm/img/i040', 1000), 'g2.jpg': ('hm/img/i041', 1000), 'g3.jpg': ('hm/img/i043', 1200, (0.2, 0, 0.8, 1)), 'g4.jpg': ('hm/img/i042', 1000)}
S['body'] = b_hm

# ───────────── 4. SKIN, Wolfsburg ─────────────
def b_sk(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 30%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 50%'}, big='SKIN', side='l',
        ubar=[('Seit 2008', 'Kosmetikstudio SKIN'), ('HWK', 'Geprüfte Kosmetikerin'), ('NiSV', 'zertifiziert für Ultraschall')],
        ey='Kosmetikstudio SKIN · Grit Klötzer · Wolfsburg',
        h1='Einfach schöne Haut. <em>For men and women.</em>',
        sub='Bei mir steht Ihre Hautgesundheit im Mittelpunkt: hochwertige Behandlungen, innovative Technologien und individuell abgestimmte Pflege, in ruhiger, privater Atmosphäre und mit ausreichend Zeit.'))
        + promo('urlaub', 'urlaub.jpg', 'Weihnachtsurlaub', 'Ab dem 11. Januar <em>wieder für Sie da.</em>',
                'SKIN macht Weihnachtsurlaub vom 24.12.26 bis zum 10.01.27. Danke für Ihr Vertrauen und die vielen schönen Begegnungen in diesem Jahr.',
                ['Einfache Online-Terminvergabe', 'Terminerinnerung per E-Mail oder WhatsApp', 'Stammkunden ab der 10. Behandlung: 10 % Rabatt'], 'Termin anfragen', 'alt')
        + scroller('behandlungen', 'Behandlungen', 'Für Sie <em>und für Ihn.</em>', 'Ich passe alle Behandlungen an Ihren Hauttyp und an die Jahreszeit an.', [
            ('Face Women', 'b1.jpg', 'Pure Skin, Sensitive Skin, Clear Control, Pro Age: mit Dr. Belter, Oceanwell und Meerwasser-Kosmetik.', '50% 50%'),
            ('Face Men', 'b2.jpg', 'Basic, Intensive und Nature Men: Gesichtsbehandlungen, die auf Männerhaut abgestimmt sind.', '50% 50%'),
            ('Microneedling', 'b3.jpg', 'Als Einzelbehandlung mit Kunststoff- oder Stahlnadeln, oder als Kur.', '50% 50%'),
            ('Ultraschall &amp; Microabrasion', 'b4.jpg', 'Mit Geräten von IontoComed, durchgeführt nach NiSV-Zertifizierung.', '50% 50%'),
            ('Pediküre', 'b5.jpg', 'Basic und De Luxe Pedicure, mit den Schaumcremes von Allpresan.', '50% 50%')])
        + preise('preise', 'Preise', 'Ein Auszug <em>aus der Preisliste.</em>', 'Alle Behandlungen individuell für Ihren Hauttyp.', [
            ('Women', [('Pure Skin', 'ca. 70 min, Naturkosmetik Dr. Belter', '78 €'), ('Sensitive Skin', 'ca. 80 min, bei Couperose', '90 €'), ('Clear Control', 'ca. 75–80 min, unreine Haut', '89 €'), ('Pro Age Women', 'ca. 85 min, Oceanwell', '92 €')]),
            ('Men &amp; Spezial', [('Basic Men', 'ca. 70 min', '73 €'), ('Nature Men', 'ca. 80 min', '78 €'), ('Microneedling', 'Einzelbehandlung, Kunststoffnadeln', '115 €'), ('Basic Pedicure', 'ca. 30 min', '33 €')])],
            'Preise laut skin-kosmetik.de.', 'alt')
        + story('ueber', 'Über mich', 'Auch für Ihr Hautproblem <em>finde ich eine Lösung.</em>', [
            'Mein Name ist Grit Klötzer. Ich bin Kosmetikerin, Fußpflegerin und Nageldesignerin und betreibe seit 2008 das Kosmetikstudio SKIN. Geprüfte Fachkosmetikerin, Visagistin und Fußpflegerin, dazu Geprüfte Kosmetikerin (HWK).',
            'Besonders ansprechen möchte ich Sie, wenn Sie unter Allergien und Unverträglichkeiten leiden. Flexible Öffnungszeiten, späte Abendtermine, Online-Terminvergabe und EC-Kartenzahlung machen Ihren Termin unkompliziert.'],
            'ueber.jpg', 'Grit Klötzer, Inhaberin', tl=[('Seit 2008', 'Kosmetikstudio SKIN'), ('NiSV', 'zertifiziert seit Dezember 2022'), ('Mo – Fr', '10 bis 20 Uhr')], cls='dk')
        + gallery('studio', 'Das Studio', 'Hell, ruhig <em>und privat.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')])
        + marquee(['OCEANWELL', 'DR. BELTER', 'IONTOCOMED', 'LCN', 'ALLPRESAN', 'MEERWASSER KOSMETIK', 'BAEHR BEAUTY CONCEPT'])
        + contact(s, 'alt') + footer(s))

S = SITES['sk'] = site(
    slug='skin-kosmetik-wolfsburg', firma='Kosmetikstudio SKIN', web='skin-kosmetik.de', fonts='r51mb',
    title='Kosmetikstudio SKIN Wolfsburg – Einfach schöne Haut', desc='Kosmetikstudio SKIN in Wolfsburg: Gesichtsbehandlungen für Frauen und Männer, Microneedling, Ultraschall, Microabrasion und Pediküre. Grit Klötzer, Hubertusstraße 85.',
    tel='05361 601 54 03', tel_i='+4953616015403', mail='mail@skin-kosmetik.de', adresse='Hubertusstraße 85, 38448 Wolfsburg',
    cta='Termin anfragen', nav=[('Behandlungen', 'behandlungen'), ('Preise', 'preise'), ('Über mich', 'ueber'), ('Studio', 'studio'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 20:00'), ('Urlaub', '24.12.26 – 10.01.27'), ('Termine', 'auch online')],
    form_opts=['Gesichtsbehandlung Women', 'Gesichtsbehandlung Men', 'Microneedling', 'Ultraschall / Microabrasion', 'Pediküre', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Nennen Sie mir Ihre Nummer. Ich rufe Sie zurück und wir finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Wolfsburg', kt_h2='Lehnen Sie sich zurück, <em>ich kümmere mich.</em>', kt_p='Absagen bitte 24 Stunden vorher per Telefon, E-Mail, WhatsApp oder Instagram.',
    social=[('Instagram', 'https://www.instagram.com/kosmetikstudio_skin/')], logo_txt='SKIN <span style="font-weight:300;font-size:.6em;letter-spacing:.08em;opacity:.75">MEN AND WOMEN</span>',
    vars=V.format(ink='#1f2a38', mute='#546070', p='#3f6fa3', pi='#fff', dk='#1f3550', s2='#eef3f8', fh='"Jost",system-ui,sans-serif', fb='"Lato",system-ui,sans-serif', lh=44, ft='#1f3550'),
    css='''.h2{font-weight:300;letter-spacing:-.02em;line-height:1.06;font-size:clamp(34px,4vw,58px)}.h2 em{font-style:normal;font-weight:500;color:#3f6fa3}.st.dk .h2 em,.dk .h2 em{color:#a9c8ea}.alt{background:#eef3f8}
.lt-logo{font-family:"Jost",system-ui,sans-serif;font-weight:400;letter-spacing:.06em;color:#5b8ec4}.ft .lt-logo{color:#fff}.promo .tag{background:#3f6fa3;color:#fff}.st figure img{aspect-ratio:4/5;object-fit:cover;object-position:50% 20%}.st.dk .tl div::before{background:#a9c8ea}''' + GL4 % '4/3' + PCSS + RUND + FIX + TOP)
S['css2'] = hzc('#eef3f8', '#1f2a38', '#4b5768', '#3f6fa3', extra='.hz h1{font-weight:300;font-size:clamp(40px,4.6vw,76px);line-height:1.03;letter-spacing:-.02em}.hz h1 em{font-style:normal;font-weight:500}')
S['bot'] = BOT('Svea', 'Ihre Studio-Lotsin', 'SKIN', S, [
    ['Wann haben Sie geöffnet?', 'Montag bis Freitag 10 bis 20 Uhr. Weihnachtsurlaub vom 24.12.26 bis zum 10.01.27.'],
    ['Behandeln Sie auch Männer?', 'Ja, SKIN ist for men and women: Basic, Intensive und Nature Men.'],
    ['Gibt es einen Stammkundenrabatt?', 'Ja, ab der 10. Behandlung erhalten Sie 10 % Rabatt auf alle Behandlungen und Produkte.']],
    ['#behandlungen', '#preise', '#ueber', '#kontakt'])
S['img'] = {'h1.jpg': ('sk2/img/i025', 1600), 'h2.jpg': ('sk2/img/i026', 2048), 'h3.jpg': ('sk2/img/i033', 2048),
    'urlaub.jpg': ('sk2/img/i039', 1400), 'b1.jpg': ('sk2/img/i030', 1200), 'b2.jpg': ('sk2/img/i034', 1200), 'b3.jpg': ('sk2/img/i032', 1200),
    'b4.jpg': ('sk2/img/i031', 1200), 'b5.jpg': ('sk2/img/i037', 1200),
    'ueber.jpg': ('sk2/img/i025', 1200), 'g1.jpg': ('sk2/img/i027', 1200), 'g2.jpg': ('sk2/img/i035', 1200), 'g3.jpg': ('sk2/img/i036', 1200), 'g4.jpg': ('sk2/img/i024', 1200)}
S['body'] = b_sk

# ───────────── 5. Secret Skin, Paderborn ─────────────
def b_ss(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h3.jpg'], pos={'h1.jpg': '45% 50%', 'h3.jpg': '50% 50%'}, big='SS',
        ubar=[('Diodenlaser', 'dauerhafte Haarentfernung'), ('Sugaring', '&amp; Warmwaxing'), ('Seit 2018', 'Inhaberin Charline Genova')],
        ey='Secret Skin · Haarentfernung in Paderborn',
        h1='Endlich haarfrei. <em>In den richtigen Händen.</em>',
        sub='Dauerhafte Haarentfernung mit dem Diodenlaser, Sugaring, Warmwaxing, Brazilian Waxing und Lash Lifting. Diskret, in zwei professionell ausgestatteten Behandlungsräumen.'))
        + svc('leistungen', 'Leistungen', 'Glatte Haut, <em>auf Ihre Art.</em>', 'Jede Haut ist anders. Wir beraten Sie, welche Methode zu Ihnen passt.', [
            ('Dauerhafte Haarentfernung', 'Im ersten Gespräch erklären wir alles, danach auf Wunsch eine kostenfreie Testbehandlung. In der Regel 6 bis 12 Sitzungen.'),
            ('Sugaring', 'Zuckerpaste aus Zucker, Wasser und Zitronensaft: natürlich, sanft und so gründlich, dass selbst kürzeste Härchen entfernt werden.'),
            ('Warmwaxing', 'Mit hochwertigen, hautverträglichen Wachsen, für Damen und Herren, vom Nacken bis zu den Füßen.'),
            ('Brazilian Waxing', 'Professionell und diskret, für eine fachgerechte Enthaarung.'),
            ('Lash Lifting &amp; Brauen', 'Lash Lifting, Wimpern und Augenbrauen färben, Zupfen oder Sugaring der Brauen.'),
            ('Optimal vorbereitet', 'Unser Leitfaden zeigt, was Sie vor und nach der jeweiligen Enthaarung beachten sollten.')], 'alt')
        + promo('angebote', 'angebot.jpg', 'Jede Woche', 'Damentag <em>und Herrentag.</em>',
                'Mittwochs erhalten unsere Kundinnen, freitags unsere Kunden 15 % Rabatt.',
                ['Mittwoch ist Damentag: 15 % Rabatt', 'Freitag ist Herrentag: 15 % Rabatt', 'Termine auch per WhatsApp: 0170 5285537'], 'Termin vereinbaren')
        + preise('preise', 'Preise Diodenlaser', 'Dauerhaft glatt, <em>klar berechnet.</em>', 'Ein Auszug aus der Preisliste, pro Sitzung.', [
            ('Damen', [('Oberlippe', '', '35 €'), ('Achseln', '', '59 €'), ('Bikini', '', '55 €'), ('Beine komplett', '', '220 €')]),
            ('Herren', [('Nacken', '', '60 €'), ('Achseln', '', '65 €'), ('Rücken komplett', '', '185 €'), ('Brust inkl. Bauch', '', '185 €')])],
            'Preise laut secretskin-paderborn.de. Sugaring, Waxing und Lash Lifting ebenfalls in der Preisliste.', 'alt')
        + gallery('studio', 'Unser Studio', 'Stilvoll, gemütlich <em>und diskret.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')])
        + story('ueber', 'Über mich', 'Menschen ein besseres <em>Körpergefühl geben.</em>', [
            'Mein Name ist Charline Genova. Als gelernte Friseurin habe ich mich schon früh darum gekümmert, Menschen ein gepflegtes Äußeres zu verleihen.',
            '2017 habe ich bei Secret Skin angefangen, im August 2018 durfte ich das Studio übernehmen. Seitdem habe ich mich weitergebildet und biete zusätzlich zur Enthaarung auch Lash Lifting an.'],
            'ueber.jpg', 'Charline Genova, Inhaberin', tl=[('Montag', 'Ruhetag'), ('Termine', 'nur nach Vereinbarung'), ('Absagen', 'bis 24 Stunden vorher')], cls='dk')
        + contact(s) + footer(s))

S = SITES['ss'] = site(
    slug='secret-skin-paderborn', firma='Secret Skin Paderborn', web='secretskin-paderborn.de', fonts='r45lato',
    title='Secret Skin – Haarentfernung in Paderborn', desc='Secret Skin in Paderborn: dauerhafte Haarentfernung mit Diodenlaser, Sugaring, Warmwaxing, Brazilian Waxing und Lash Lifting. Inhaberin Charline Genova, Riemekestraße 29.',
    tel='05251 8700555', tel_i='+4952518700555', mail='info@secretskin-paderborn.de', adresse='Riemekestraße 29, 33102 Paderborn',
    cta='Termin vereinbaren', nav=[('Leistungen', 'leistungen'), ('Angebote', 'angebote'), ('Preise', 'preise'), ('Studio', 'studio'), ('Über mich', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Montag', 'Ruhetag'), ('Termine', 'nur nach Vereinbarung'), ('WhatsApp', '0170 5285537')],
    form_opts=['Dauerhafte Haarentfernung (Diodenlaser)', 'Sugaring', 'Warmwaxing', 'Brazilian Waxing', 'Lash Lifting', 'Kostenlose Testbehandlung'],
    form_h3='Termin vereinbaren', form_p='Nennen Sie mir Ihre Nummer. Ich rufe Sie zurück und wir finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Paderborn', kt_h2='Ich freue mich <em>auf Ihren Besuch.</em>', kt_p='Termine nur nach Vereinbarung, gern auch per WhatsApp. Nicht 24 Stunden vorher abgesagte Termine werden zu 50 % berechnet.',
    social=[('Instagram', 'https://www.instagram.com/secret_skin_enthaarungsstudio_/')], logo='logo.png',
    vars=V.format(ink='#221d33', mute='#57516a', p='#5a46a0', pi='#fff', dk='#2b2148', s2='#f3f1f8', fh='"Lato",system-ui,sans-serif', fb='"Open Sans",system-ui,sans-serif', lh=50, ft='#2b2148'),
    css='''.h2{font-weight:300;letter-spacing:-.02em;line-height:1.06;font-size:clamp(34px,4vw,58px)}.h2 em{font-style:normal;font-weight:900;color:#5a46a0}.st.dk .h2 em,.dk .h2 em{color:#cbbcf5}.alt{background:#f3f1f8}
.ft img{background:#fff;padding:8px}.promo .tag{background:#5a46a0;color:#fff}.st figure img{aspect-ratio:3/2;object-fit:cover}.st.dk .tl div::before{background:#cbbcf5}''' + GL4 % '3/2' + PCSS + RUND + FIX + TOP)
S['css2'] = hzc('#f3f1f8', '#221d33', '#4d4760', '#5a46a0', extra='.hz h1{font-weight:300;font-size:clamp(40px,4.6vw,76px);line-height:1.03;letter-spacing:-.02em}.hz h1 em{font-style:normal;font-weight:900}')
S['bot'] = BOT('Sina', 'Ihre Studio-Lotsin', 'Secret Skin', S, [
    ['Gibt es eine Testbehandlung?', 'Ja. Nach dem Beratungsgespräch führen wir auf Wunsch eine kostenfreie Testbehandlung durch.'],
    ['Wie viele Sitzungen brauche ich?', 'Das ist individuell, in der Regel zwischen 6 und 12 Behandlungen.'],
    ['Gibt es Rabatte?', 'Mittwoch ist Damentag, Freitag ist Herrentag: jeweils 15 % Rabatt.']],
    ['#leistungen', '#angebote', '#preise', '#kontakt'])
S['img'] = {'logo.png': ('ss/img/i002', 616, 'alphacrop'),
    'h1.jpg': ('ss/img/i052', 0), 'h2.jpg': ('ss/img/i079', 0), 'h3.jpg': ('ss/img/i057', 0),
    'angebot.jpg': ('ss/ig/p_DhF2NiDkVJh', 0), 'g1.jpg': ('ss/img/i075', 0), 'g2.jpg': ('ss/img/i073', 0), 'g3.jpg': ('ss/img/i077', 0), 'g4.jpg': ('ss/img/i074', 0),
    'ueber.jpg': ('ss/img/i071', 0)}
S['body'] = b_ss
