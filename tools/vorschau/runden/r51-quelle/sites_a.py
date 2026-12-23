"""Akquise DM 23.12.2026 · Kosmetik: Touch of Beauty (Erftstadt), Ollida Cosmetic (Bochum-Wattenscheid), Kosmetik 1plus (Köln-Porz),
Beauty and More (Meerbusch), BeautyStyle (Bochum). Texte, Bilder, Preise nur von den eigenen Seiten bzw. dem eigenen Instagram."""
from common import *
SITES = {}
TOP = '.hz-img{margin-top:84px}@media(max-width:820px){.hz-img{margin-top:66px!important}}'
TB = 'd/touchofbeauty-erftstadt.de/img/'
TI = 'ig/touch/'
OL = 'd/ollida.de/img/'
OI = 'ig/ol/'
PL = 'd/1plus-kosmetik-porz.de/img/'
PI = 'ig/plus/'
MB = 'd/kosmetikstudio-meerbusch.de/img/'
MI = 'ig/mb/'
BS = 'd/beautystyle-bochum.de/img/'
GL4 = '.gl .grid{grid-template-columns:repeat(4,1fr)}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:%s}.gl .grid{grid-auto-rows:auto}@media(max-width:820px){.gl .grid{grid-template-columns:1fr 1fr}}'

def hzc(bg, ink, mute, acc, line='rgba(0,0,0,.12)', extra=''):
    return (f'.hz{{--hz-bg:{bg};--hz-ink:{ink};--hz-mute:{mute};--hz-stroke:{line};--hz-line:{line}}}.hz h1 em{{color:{acc}}}.hz .ey{{color:{acc}}}'
            f'.hz .btn-o{{color:{ink};border-color:{ink}}}' + extra)

# ───────────── 1. Touch of Beauty, Erftstadt ─────────────
def b_tb(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '60% 40%', 'h2.jpg': '40% 50%', 'h3.jpg': '55% 40%'}, big='T',
        ubar=[('Diodenlaser', 'dauerhafte Haarentfernung'), ('Brow &amp; Lash', 'Lifting, hält 6–8 Wochen'), ('Erftstadt', 'Bonner Straße 9–11')],
        ey='Touch of Beauty · Kosmetikstudio in Erftstadt',
        h1='Zeit für Schönheit. <em>Zeit für sich.</em>',
        sub='Pflegende Kosmetik, dauerhafte Haarentfernung, Brow &amp; Lash Lifting und Nägel. Jede Kundin wird bei uns individuell beraten, mit moderner Technik und qualifiziertem Personal.'))
        + promo('weihnachten', 'aktion.jpg', 'Weihnachtsaktion bis 31.01.2027', 'Gönnen Sie Ihrer Haut <em>eine Auszeit.</em>',
                'Als kleine Weihnachtsfreude gibt es unsere kosmetischen Gesichtsbehandlungen mit Mesoestetic zum Aktionspreis. Auch als Gutschein für einen lieben Menschen.',
                ['Microneedling by Mesoestetic: 89 € statt 119 €', 'Firstdate by Mesoestetic: 60 € statt 69 €', 'Gültig vom 01.12.2026 bis 31.01.2027', 'Gutscheine direkt im Salon'], 'Termin anfragen')
        + scroller('leistungen', 'Unsere Leistungen', 'Von den Brauen <em>bis zu den Nägeln.</em>', 'Wir sind spezialisiert auf pflegende Kosmetik und dauerhafte Haarentfernung.', [
            ('Brow &amp; Lash Lifting', 'b1.jpg', 'Definierte Brauen und geschwungene Wimpern, ganz ohne Extensions. Hält bis zu 6–8 Wochen.', '50% 50%'),
            ('Dauerhafte Haarentfernung', 'b2.jpg', 'Schonend und schmerzarm mit dem Diodenlaser, für viele Haar- und Hauttypen.', '50% 50%'),
            ('Microneedling', 'b3.jpg', 'Für eine straffere, glattere und strahlende Haut. Poren werden verfeinert.', '50% 15%'),
            ('Microblading', 'b4.jpg', 'Feine Härchenzeichnung, die sich nahtlos in Ihre echten Brauen einfügt.', '50% 40%'),
            ('Maniküre', 'b5.jpg', 'Klassische Maniküre und Nageldesign, vom zeitlosen Bordeauxrot bis zum Glitzer.', '50% 50%'),
            ('Pediküre', 'b6.jpg', 'Kosmetische Fußpflege unter hygienischen Standards, ganz nach Ihren Wünschen.', '50% 50%')], 'alt')
        + gallery('arbeiten', 'Aus dem Salon', 'Kleine Details, <em>großer Unterschied.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')])
        + preise('preise', 'Preise Haarentfernung', 'Glatte Haut, <em>klar kalkuliert.</em>', 'Dauerhafte Haarentfernung mit dem Diodenlaser, pro Sitzung und Zone. Ab der dritten Zone 15 % Rabatt.', [
            ('Gesicht', [('Oberlippe', '', '40 €'), ('Kinn', '', '50 €'), ('Hals', '', '55 €'), ('Gesicht komplett', '', '109 €')]),
            ('Körper', [('Achseln', '', '65 €'), ('Brust', '', '90 €'), ('Intim komplett', '', '110 €'), ('Beine komplett', '', '200 €')])],
            'Preise laut touchofbeauty-erftstadt.de.')
        + story('ueber', 'Über uns', 'Tun wir nicht alle <em>viel zu wenig für uns?</em>', [
            'Der Satz „Das hätte ich früher tun sollen“ wird bei uns gestrichen. Ich bin Anissa und nehme Sie mit in meinen Salon der Erholung und Schönheit.',
            'Träumen Sie von glatter Haut, vollen Wimpern oder möchten Sie einfach den Alltagsstress hinter sich lassen? Dann sind Sie bei uns genau richtig.'],
            'ueber.jpg', 'Anissa Bouyarden, Inhaberin', tl=[('Beratung', 'individuell für jede Kundin'), ('Technik', 'moderner Diodenlaser'), ('Termine', 'auch per Instagram-Nachricht')])
        + contact(s, 'alt') + footer(s))

S = SITES['tb'] = site(
    slug='touch-of-beauty-erftstadt', firma='Touch of Beauty', web='touchofbeauty-erftstadt.de', fonts='r51tb',
    title='Touch of Beauty – Kosmetikstudio in Erftstadt', desc='Touch of Beauty in Erftstadt: dauerhafte Haarentfernung mit Diodenlaser, Brow & Lash Lifting, Microneedling, Microblading, Maniküre und Pediküre.',
    tel='02235 794 8322', tel_i='+4922357948322', mail='Mobil 0177 3358865', adresse='Bonner Straße 9-11, 50374 Erftstadt',
    cta='Termin anfragen', nav=[('Aktion', 'weihnachten'), ('Leistungen', 'leistungen'), ('Salon', 'arbeiten'), ('Preise', 'preise'), ('Über uns', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Mo', 'nach Vereinbarung'), ('Di – Fr', '10:00 – 19:00'), ('Sa', '09:00 – 16:00')],
    form_opts=['Weihnachtsaktion Mesoestetic', 'Brow & Lash Lifting', 'Dauerhafte Haarentfernung', 'Microneedling', 'Microblading', 'Maniküre / Pediküre', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Schreiben Sie uns kurz, was Sie sich wünschen. Wir melden uns mit einem passenden Termin.', form_btn='Termin anfragen',
    kt_ey='Kontakt', kt_h2='Wir freuen uns <em>auf Ihren Besuch.</em>', kt_p='Rufen Sie an, schreiben Sie uns oder vereinbaren Sie Ihren Termin per Instagram-Nachricht.',
    social=[('Instagram', 'https://www.instagram.com/touch.of.beauty.erftstadt/')], logo='logo.png', logo_ft='logo.png',
    vars=V.format(ink='#2b2a28', mute='#5c5852', p='#a27f45', pi='#fff', dk='#2b2a28', s2='#eef5f2', fh='"Playfair Display",Georgia,serif', fb='"Open Sans",system-ui,sans-serif', lh=78, ft='#2b2a28'),
    css='''.h2{font-weight:400;letter-spacing:-.01em;line-height:1.08;font-size:clamp(34px,4vw,60px)}.h2 em{font-style:italic;color:#a27f45}.dk .h2 em{color:#e3cfa6}.alt{background:#eef5f2}
.promo .tag{background:#a27f45;color:#fff}.st figure img{aspect-ratio:4/5;object-fit:cover}.ft .logo img,.ft img{background:#fff;padding:8px;border-radius:50%}''' + GL4 % '1/1' + PCSS + RUND + FIX + TOP)
S['css2'] = hzc('#eef5f2', '#2b2a28', '#4f4b45', '#a27f45', extra='.hz h1{font-weight:400;font-size:clamp(42px,4.8vw,80px);line-height:1.02}.hz h1 em{font-style:italic}')
S['bot'] = BOT('Anni', 'Ihre Salon-Lotsin', 'Touch of Beauty', S, [
    ['Wie bekomme ich einen Termin?', 'Telefonisch unter 02235 794 8322, mobil unter 0177 3358865 oder per Instagram-Nachricht.'],
    ['Was kostet die Haarentfernung?', 'Pro Sitzung und Zone, zum Beispiel Achseln 65 €, Beine komplett 200 €. Ab der dritten Zone gibt es 15 % Rabatt.'],
    ['Wie lange hält ein Brow &amp; Lash Lifting?', 'Bis zu 6–8 Wochen.']],
    ['#weihnachten', '#leistungen', '#preise', '#kontakt'])
S['img'] = {'logo.png': (TB + '000', 400, 'alphacrop'),
    'h1.jpg': (TB + '009', 1800), 'h2.jpg': (TB + '008', 1800), 'h3.jpg': (TB + '010', 1800), 'aktion.jpg': (TI + 'DgaBS-PjQNW.jpg', 0),
    'b1.jpg': (TI + 'DfreVBIjrtG.jpg', 0), 'b2.jpg': (TB + '008', 1400), 'b3.jpg': (TB + '002', 1000), 'b4.jpg': (TB + '013', 1400), 'b5.jpg': (TI + 'DfoqcFVOjpP.jpg', 0), 'b6.jpg': (TB + '011', 1400),
    'g1.jpg': (TI + 'DhAsHVGNCFL.jpg', 0), 'g2.jpg': (TI + 'DfreVBIjrtG.jpg', 0), 'g3.jpg': (TI + 'Dfopv-FOuWp.jpg', 0), 'g4.jpg': (TI + 'DfABCXHtUwx.jpg', 0),
    'ueber.jpg': (TB + '010', 1400)}
S['body'] = b_tb

# ───────────── 2. Ollida Cosmetic, Bochum-Wattenscheid ─────────────
def b_ol(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 50%', 'h2.jpg': '50% 35%', 'h3.jpg': '50% 50%'}, big='OC', side='l',
        ubar=[('Soprano Titanium', 'Diodenlaser, 3 Wellenlängen'), ('BABOR', 'Gesichtsbehandlungen'), ('15+ Jahre', 'Diplom-Kosmetikerin')],
        ey='Ollida Cosmetic · Kosmetikstudio Bochum-Wattenscheid',
        h1='Premium statt IPL: <em>glatte Haut, die bleibt.</em>',
        sub='Dauerhafte Haarentfernung mit dem Soprano Titanium, Gesichtsbehandlungen mit BABOR und Green Peel, Permanent Make-up. Ausführlich beraten von Diplom-Kosmetikerin Fatma Yildirim.'))
        + promo('laser', 'laser.jpg', 'Neueste Laser-Generation', 'Soprano Titanium: <em>echter Diodenlaser.</em>',
                'Ein medizinischer Diodenlaser, der drei Wellenlängen gleichzeitig kombiniert. Dank ICE-Kühlung angenehm und nahezu schmerzfrei, mit großem Aufsatz auch bei großen Flächen schnell.',
                ['Für viele Haut- und Haartypen, auch bei gebräunter Haut', '6 Sitzungen für ein möglichst optimales Ergebnis empfohlen', 'Pakete auch als Gutschein im Studio', 'Fragen per Anruf, WhatsApp oder DM'], 'Beratung anfragen')
        + svc('leistungen', 'Leistungen', 'Alles für Ihre Haut <em>unter einem Dach.</em>', 'Jede Behandlung wird individuell auf die Bedürfnisse Ihrer Haut abgestimmt.', [
            ('Gesichtsbehandlungen', 'Medizinische und Beauty-Behandlungen ausschließlich mit Produkten von BABOR.'),
            ('Green Peel', 'Die Kräuterschälkur von Dr. med. Christine Schrammek für einen ebenmäßigen Teint.'),
            ('Permanent Make-up', 'Lippenkontur, Lidstrich und Microblading der Augenbrauen. Permanent Make-up ist Vertrauenssache.'),
            ('Waxing', 'Warmwachs-Epilation: je nach Haarwuchs bis zu zwei Wochen spürbar glatte Haut.'),
            ('Wimpern und Brauen', 'Wimpernlifting, Wimpernverlängerung und Brauenform mit der Fadentechnik.'),
            ('Plasma Pen', 'Behandlungen bei Narbenhaut und Fältchen, nach ausführlicher Beratung.')], 'alt')
        + preise('preise', 'Preise Laser', 'Dauerhaft glatt, <em>transparent berechnet.</em>', 'Ein Auszug aus der Preisübersicht, pro Sitzung.', [
            ('Gesicht', [('Oberlippe', '', '25 €'), ('Kinn', '', '35 €'), ('Hals', '', '50 €'), ('Gesicht', '', '65 €')]),
            ('Körper', [('Achsel', '', '59 €'), ('Unterschenkel', '', '110 €'), ('Oberschenkel', '', '120 €'), ('Rücken', '', '140 €')])],
            'Preise laut ollida.de. Microblading der Augenbrauen: 320 €.')
        + story('ueber', 'Über mich', 'Zufrieden bin ich erst, <em>wenn Sie es sind.</em>', [
            'Mein Name ist Fatma Yildirim, Diplom-Kosmetikerin. Seit mehr als 15 Jahren bemühe ich mich, die Hautprobleme meiner Kundinnen und Kunden zu verstehen und mit modernster Technik Abhilfe zu schaffen.',
            'Eine ausführliche Beratung und eine präzise Behandlung sind für mich ausschlaggebend für ein dauerhaft zufriedenstellendes Ergebnis.'],
            'ueber.jpg', 'Ehrenurkunde von BABOR', tl=[('15+ Jahre', 'Erfahrung als Kosmetikerin'), ('BABOR', 'Partner-Institut mit Ehrenurkunde'), ('Wattenscheid', 'Westenfelder Straße 8')])
        + gallery('studio', 'Behandlungen', 'Ihre Haut <em>in besten Händen.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 15%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '60% 15%')])
        + contact(s) + footer(s))

S = SITES['ol'] = site(
    slug='ollida-cosmetic-bochum', firma='Ollida Cosmetic', web='ollida.de', fonts='r51ol',
    title='Ollida Cosmetic – Kosmetikstudio Bochum-Wattenscheid', desc='Ollida Cosmetic in Bochum-Wattenscheid: dauerhafte Haarentfernung mit Soprano Titanium, BABOR Gesichtsbehandlungen, Green Peel, Permanent Make-up und Waxing.',
    tel='0176 63462554', tel_i='+4917663462554', mail='Festnetz 02327 8328292 · auch per WhatsApp', adresse='Westenfelder Straße 8, 44866 Bochum',
    cta='Termin vereinbaren', nav=[('Laser', 'laser'), ('Leistungen', 'leistungen'), ('Preise', 'preise'), ('Über mich', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 18:00'), ('Sa', 'nach Vereinbarung')],
    form_opts=['Laser-Haarentfernung', 'Gesichtsbehandlung BABOR', 'Green Peel', 'Permanent Make-up', 'Waxing', 'Wimpern / Brauen', 'Gutschein'],
    form_h3='Wunschtermin anfragen', form_p='Schreiben Sie mir kurz, was Sie sich wünschen. Ich melde mich bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Ich freue mich <em>auf Sie.</em>', kt_p='Anruf, WhatsApp oder Instagram-Nachricht: Gerne berate ich Sie ausführlich und individuell.',
    social=[('Instagram', 'https://www.instagram.com/ollida_cosmetic/')], logo='logo.png', logo_ft='logo_w.png',
    vars=V.format(ink='#1f2420', mute='#535a54', p='#5d7a5f', pi='#fff', dk='#28332a', s2='#f0f3ee', fh='"Montserrat",system-ui,sans-serif', fb='"Montserrat",system-ui,sans-serif', lh=64, ft='#28332a'),
    css='''.h2{font-weight:300;letter-spacing:-.02em;line-height:1.08;font-size:clamp(32px,3.8vw,56px)}.h2 em{font-style:normal;font-weight:600;color:#5d7a5f}.alt{background:#f0f3ee}
.promo .tag{background:#5d7a5f;color:#fff}.st figure img{aspect-ratio:1/1;object-fit:cover}''' + GL4 % '1/1' + PCSS + RUND + FIX + TOP)
S['css2'] = hzc('#f0f3ee', '#1f2420', '#4a514b', '#5d7a5f', extra='.hz h1{font-weight:300;font-size:clamp(38px,4.4vw,72px);line-height:1.04;letter-spacing:-.02em}.hz h1 em{font-style:normal;font-weight:600}')
S['bot'] = BOT('Ola', 'Ihre Studio-Lotsin', 'Ollida Cosmetic', S, [
    ['Welcher Laser wird verwendet?', 'Der Soprano Titanium, ein medizinischer Diodenlaser mit drei Wellenlängen und ICE-Kühlung.'],
    ['Was kostet die Achsel?', '59 € pro Sitzung laut Preisübersicht. Empfohlen werden 6 Sitzungen.'],
    ['Wie erreiche ich Frau Yildirim?', 'Per Anruf oder WhatsApp unter 0176 63462554 oder im Studio unter 02327 8328292.']],
    ['#laser', '#leistungen', '#preise', '#kontakt'])
S['img'] = {'logo.png': (OL + '000', 600, 'alphacrop'), 'logo_w.png': (OL + '000', 600, 'alphawhite'),
    'h1.jpg': (OL + '003', 0), 'h2.jpg': (OL + '005', 1400), 'h3.jpg': (OL + '010', 0), 'laser.jpg': (OL + '007', 0),
    'ueber.jpg': (OI + 'DJbGzroMsFb.jpg', 0),
    'g1.jpg': (OL + '002', 1200), 'g2.jpg': (OL + '006', 1200), 'g3.jpg': (OL + '004', 1200), 'g4.jpg': (OL + '011', 1200)}
S['body'] = b_ol

# ───────────── 3. Kosmetik 1plus, Köln-Porz ─────────────
def b_pl(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 50%', 'h2.jpg': '30% 50%', 'h3.jpg': '50% 50%'}, big='1+',
        ubar=[('Aqua Facial', 'H2 Hydrogenium, neueste Generation'), ('BABOR', 'Microneedling und Microdermabrasion'), ('Porz-Eil', 'Frankfurter Straße 593')],
        ey='Kosmetik 1plus · Beauty Ästhetik Fachzentrum · Köln-Porz',
        h1='Schalten Sie ab. <em>Tanken Sie auf.</em>',
        sub='Ein erfahrenes Team, moderne Geräte und exklusive Pflege von BABOR, Maria Galland und Dr. Hauschka. Erholsame Momente, die über den Tag hinaus wirken.'))
        + scroller('leistungen', 'Unsere Leistungen', 'Von Gesicht <em>bis Fuß.</em>', 'Klassische Kosmetik und apparative Beauty-Behandlungen in Porz-Eil.', [
            ('Aqua Facial', 'b1.jpg', 'Reinigung, Enzympeeling, Aqua Facial und H2 Jet für frische, durchfeuchtete Haut.', '50% 50%'),
            ('Dr. BABOR Micro Needling', 'b2.jpg', 'Intensive Anti-Aging-Behandlung, die Wirkstoffe um ein Vielfaches besser einschleust.', '50% 50%'),
            ('BABOR Microdermabrasion', 'b3.jpg', 'Peeling mit Ionen- und Ceramic-Kristallen für sichtbar glattere Haut.', '50% 50%'),
            ('Gesichtsbehandlungen', 'b4.jpg', 'Von der Reinigung bis zur Modellagebehandlung mit Tonerdemaske.', '50% 40%'),
            ('Massagen und Wellness', 'b5.jpg', 'Begeben Sie sich in unsere Hände, wir schenken Ihnen unsere Energie.', '50% 50%'),
            ('Dauerhafte Haarentfernung', 'b6.jpg', 'Sicher und schonend, dazu klassisch mit Warmwachs.', '50% 50%'),
            ('Shellac', 'b7.jpg', 'Kratzfester, hochglänzender Nagellack, ohne Limit schön.', '50% 50%')], 'alt')
        + promo('makeup', 'makeup.jpg', 'Neu bei uns', 'Der BABOR <em>Make-up-Ständer.</em>',
                'Hochwertige Produkte für einen makellosen Look, vom natürlichen Tages-Make-up bis zum Abendlook. Lassen Sie sich im Studio beraten.',
                ['BABOR Make-up direkt im Studio testen', 'Pflegeprodukte zum Mitnehmen', 'Persönliche Beratung durch unsere Kosmetikerinnen'], 'Beratung anfragen')
        + svc('team', 'Unser Team', 'Das Team <em>der Kosmetik 1plus.</em>', 'Kompetenz und Erfahrung unserer Kosmetikerinnen, kombiniert mit exklusiven Pflegeprodukten.', [
            ('Sabrina Kühn', 'Leitende Kosmetikerin'), ('Saskia Senske', 'Kosmetikerin'), ('Anita Mager', 'Kosmetikerin'), ('Vanessa Soba', 'Kosmetikerin')], 'tmn')
        + svc('preise', 'Preise 2027', 'Neue Preisliste <em>ab 01.01.2027.</em>', 'Die neuen Preislisten liegen ab sofort im Studio aus und können gern mitgenommen werden.', [
            ('Im Studio', 'Holen Sie sich die aktuelle Preisliste direkt bei uns in Porz-Eil ab.'),
            ('Am Telefon', 'Wir nennen Ihnen gern den Preis Ihrer Wunschbehandlung: 02203 371173.'),
            ('Termine', 'Terminabsagen bitte 24 Stunden vor dem Termin.')], 'dk')
        + contact(s) + footer(s))

S = SITES['pl'] = site(
    slug='kosmetik-1plus-koeln-porz', firma='Kosmetik 1plus', web='1plus-kosmetik-porz.de', fonts='r51plus',
    title='Kosmetik 1plus – Beauty Ästhetik Fachzentrum in Köln-Porz', desc='Kosmetik 1plus in Köln-Porz: Aqua Facial, Dr. BABOR Micro Needling, Microdermabrasion, Gesichtsbehandlungen, Massagen, dauerhafte Haarentfernung und Shellac.',
    tel='02203 371173', tel_i='+492203371173', mail='kosmetik@leugermann.com', adresse='Frankfurter Straße 593, 51145 Köln',
    cta='Termin anfragen', nav=[('Leistungen', 'leistungen'), ('BABOR', 'makeup'), ('Team', 'team'), ('Preise', 'preise'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '09:00 – 18:00'), ('Sa', '09:00 – 13:00')],
    form_opts=['Aqua Facial', 'Dr. BABOR Micro Needling', 'Microdermabrasion', 'Gesichtsbehandlung', 'Massage / Wellness', 'Haarentfernung', 'Shellac', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Sagen Sie uns kurz, was Sie sich wünschen. Wir melden uns mit einem passenden Termin.', form_btn='Termin anfragen',
    kt_ey='Kontakt', kt_h2='Willkommen <em>in Porz-Eil.</em>', kt_p='Das Team der Kosmetik 1plus freut sich darauf, Sie zu verwöhnen.',
    social=[('Instagram', 'https://www.instagram.com/kosmetik1plus/')], logo='logo.png', logo_ft='logo_w.png',
    vars=V.format(ink='#262626', mute='#575757', p='#a5160d', pi='#fff', dk='#2a2a2a', s2='#f6f2f2', fh='"Open Sans",system-ui,sans-serif', fb='"Open Sans",system-ui,sans-serif', lh=58, ft='#2a2a2a'),
    css='''.h2{font-weight:300;letter-spacing:-.025em;line-height:1.06;font-size:clamp(34px,4vw,60px)}.h2 em{font-style:normal;font-weight:700;color:#a5160d}.dk .h2 em{color:#ff8a80}.alt{background:#f6f2f2}
.promo .tag{background:#a5160d;color:#fff}.sv.dk p{color:rgba(255,255,255,.86)}.tmn .row{grid-template-columns:repeat(4,1fr)!important}.tmn h3{font-size:22px}@media(max-width:900px){.tmn .row{grid-template-columns:1fr 1fr!important}}''' + RUND + FIX + TOP)
S['css2'] = hzc('#f6f2f2', '#262626', '#4a4a4a', '#a5160d', extra='.hz h1{font-weight:300;font-size:clamp(40px,4.6vw,76px);line-height:1.02;letter-spacing:-.025em}.hz h1 em{font-style:normal;font-weight:700}.hz .hz-big{color:#a5160d}')
S['bot'] = BOT('Lina', 'Ihre Beauty-Lotsin', 'Kosmetik 1plus', S, [
    ['Wann haben Sie geöffnet?', 'Montag bis Freitag 9 bis 18 Uhr, Samstag 9 bis 13 Uhr.'],
    ['Wo finde ich die neuen Preise?', 'Die neuen Preislisten ab 01.01.2027 liegen im Studio aus. Telefonisch unter 02203 371173 nennen wir Ihnen gern jeden Preis.'],
    ['Was ist Aqua Facial?', 'Eine Gesichtsbehandlung mit dem H2 Hydrogenium-Gerät: Reinigung, Enzympeeling, Aqua Facial, H2 Jet und Pflege.']],
    ['#leistungen', '#team', '#preise', '#kontakt'])
S['img'] = {'logo.png': (PL + '001', 700, 'alphacrop'), 'logo_w.png': (PL + '001', 700, 'alphawhite'),
    'h1.jpg': (PL + '009', 0), 'h2.jpg': (PL + '002', 0), 'h3.jpg': (PL + '003', 0),
    'b1.jpg': (PL + '011', 0), 'b2.jpg': (PI + 'DVv_JUsiqBT.jpg', 0), 'b3.jpg': (PL + '008', 0), 'b4.jpg': (PL + '013', 0), 'b5.jpg': (PL + '014', 0), 'b6.jpg': (PL + '019', 0), 'b7.jpg': (PL + '015', 0),
    'makeup.jpg': (PL + '005', 0)}
S['body'] = b_pl

# ───────────── 4. Beauty and More, Meerbusch ─────────────
def b_mb(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg'], pos={'h1.jpg': '50% 20%', 'h2.jpg': '50% 40%'}, big='&amp;',
        ubar=[('Kosmetik', 'Gesicht, Brauen, Wimpern'), ('Nägel', 'Maniküre, Pediküre, Design'), ('Büderich', 'Moerser Straße 100a')],
        ey='Beauty and More · Kosmetikstudio in Meerbusch-Büderich',
        h1='We take care <em>of your beauty.</em>',
        sub='Reine, gesunde Haut, leuchtende Augen und Fingernägel ohne jeden Makel. Purer Luxus für Ihren Körper und tiefe Entspannung, für Sie und für Ihn.'))
        + gallery('naegel', 'Nägel', 'Simple, fresh <em>and clean.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')])
        + scroller('leistungen', 'Unsere Leistungen', 'Von Kopf bis Fuß <em>auf Pflege eingestellt.</em>', 'Entscheiden Sie einfach aus dem Bauch heraus, wonach Ihnen heute ist.', [
            ('HIFU Lifting', 'b1.jpg', 'Straffung mit fokussiertem Ultraschall, ganz ohne Skalpell.', '50% 50%'),
            ('Microneedling', 'b2.jpg', 'Intensive Hautverjüngung für ein frisches, ebenmäßiges Hautbild.', '50% 50%'),
            ('Carita Beauty Treatments', 'b3.jpg', 'Für Sie und Ihn, mit exklusiver Pflege aus Paris.', '50% 15%'),
            ('Augenbrauen und Wimpern', 'b4.jpg', 'Brauen-Styling, Microblading und Wimpern.', '50% 20%'),
            ('Maniküre und Pediküre', 'b5.jpg', 'Handkosmetik, Fußkosmetik und Nagelstyling.', '50% 50%'),
            ('Kids Spa and More', 'b6.jpg', 'Kids Maniküre und Pediküre, kleine Feiern und Events.', '50% 50%')], 'alt')
        + story('ueber', 'Über uns', 'Unsere gemütliche <em>Beauty-Lounge.</em>', [
            'Was Sie bei uns erwartet, ist purer Luxus für Ihren Körper, aber auch für Ihren Geist und vor allem tiefe Entspannung für Ihre Seele.',
            'Unsere Entspannungs- und Pflegeprogramme sind nicht nur für „Sie“, sondern auch für „Ihn“ konzipiert. Ob ganz jung, jung geblieben oder in den besten Jahren.'],
            'ueber.jpg', 'Agata Wagner, Inhaberin', tl=[('Meerbusch', 'Moerser Straße 100a, Büderich'), ('Parken', 'ausreichend Parkplätze vor Ort'), ('Gutscheine', 'für jede Behandlung')])
        + promo('jobs', 'jobs.jpg', 'Wir suchen dich', 'Nagelstylistin <em>gesucht.</em>',
                'Du bist Nagelstylistin und suchst ein schönes Studio mit netten Kundinnen und einem tollen Team? Komm zu uns nach Meerbusch.',
                ['Faire Bezahlung', 'Flexible Arbeitszeiten', 'Vollzeit, Teilzeit oder Minijob möglich', 'Modernes Studio, tolles Team'], 'Jetzt melden', 'dkp')
        + marquee(['CARITA', 'ALEX COSMETIC', 'IONTO COMED', 'ALESSANDRO'] * 2)
        + contact(s) + footer(s))

S = SITES['mb'] = site(
    slug='beauty-and-more-meerbusch', firma='Beauty and More', web='kosmetikstudio-meerbusch.de', fonts='r51mb',
    title='Beauty and More – Kosmetik- und Nagelstudio in Meerbusch', desc='Beauty and More in Meerbusch-Büderich: HIFU Lifting, Microneedling, Carita Treatments, Microblading, Maniküre, Pediküre, Nageldesign und Kids Spa.',
    tel='02132 9375200', tel_i='+4921329375200', mail='info@kosmetikstudio-meerbusch.de', adresse='Moerser Straße 100a, 40667 Meerbusch',
    cta='Termin buchen', nav=[('Nägel', 'naegel'), ('Leistungen', 'leistungen'), ('Über uns', 'ueber'), ('Jobs', 'jobs'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 18:00'), ('Sa', 'nach Absprache')],
    form_opts=['Nageldesign / Maniküre', 'Pediküre', 'HIFU Lifting', 'Microneedling', 'Carita Treatment', 'Brauen / Wimpern', 'Kids Spa', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Schreiben Sie uns kurz, was Sie sich wünschen. Wir melden uns mit einem passenden Termin.', form_btn='Termin anfragen',
    kt_ey='Kontakt', kt_h2='Wir freuen uns, <em>Sie zu begrüßen.</em>', kt_p='Für eine Terminvereinbarung rufen Sie uns gern an: 02132 9375200.',
    social=[('Instagram', 'https://www.instagram.com/beautyandmoremeerbusch/')], logo='logo.png', logo_ft='logo_w.png',
    vars=V.format(ink='#1c1b1b', mute='#575252', p='#d6336c', pi='#fff', dk='#1c1b1b', s2='#fbf2f4', fh='"Jost",system-ui,sans-serif', fb='"Lato",system-ui,sans-serif', lh=56, ft='#1c1b1b'),
    css='''.h2{font-weight:300;letter-spacing:.005em;line-height:1.08;font-size:clamp(34px,4vw,60px)}.h2 em{font-style:normal;font-weight:500;color:#d6336c}.alt{background:#fbf2f4}
.dkp{background:#1c1b1b;color:#fff}.dkp .lead{color:rgba(255,255,255,.88)}.dkp li{color:#fff}.dkp .h2 em{color:#f4a6bf}.promo .tag{background:#d6336c;color:#fff}.st figure img{aspect-ratio:3/4;object-fit:cover;filter:grayscale(1)}''' + GL4 % '1/1' + RUND + FIX + TOP)
S['css2'] = hzc('#fbf2f4', '#1c1b1b', '#4f4a4a', '#d6336c', extra='.hz h1{font-weight:300;font-size:clamp(42px,4.8vw,80px);line-height:1.02;text-transform:uppercase;letter-spacing:.02em}.hz h1 em{font-style:normal;font-weight:500}')
S['bot'] = BOT('Mia', 'Ihre Beauty-Lotsin', 'Beauty and More', S, [
    ['Wie buche ich einen Termin?', 'Telefonisch unter 02132 9375200, Montag bis Freitag 10 bis 18 Uhr, Samstag nach Absprache.'],
    ['Gibt es Angebote für Kinder?', 'Ja, Kids Maniküre und Pediküre sowie Kids Spa and More.'],
    ['Sucht ihr Verstärkung?', 'Ja, eine Nagelstylistin in Vollzeit, Teilzeit oder als Minijob.']],
    ['#naegel', '#leistungen', '#ueber', '#kontakt'])
S['img'] = {'logo.png': (MB + '002', 500, 'trimalpha'), 'logo_w.png': (MB + '002', 500, 'trimwhite'),
    'h1.jpg': (MB + '003', 0), 'h2.jpg': (MB + '005', 0),
    'g1.jpg': (MI + 'DbkX--2N5oA.jpg', 0), 'g2.jpg': (MI + 'DZX-W22tU5y.jpg', 0), 'g3.jpg': (MI + 'DbkW7rDtSII.jpg', 0), 'g4.jpg': (MB + '019', 0),
    'b1.jpg': (MB + '005', 0), 'b2.jpg': (MB + '007', 0), 'b3.jpg': (MB + '006', 0), 'b4.jpg': (MB + '012', 0), 'b5.jpg': (MB + '009', 0), 'b6.jpg': (MB + '017', 0),
    'ueber.jpg': (MB + '003', 0), 'jobs.jpg': (MI + 'DaP_dHUtJiu.jpg', 0)}
S['body'] = b_mb

# ───────────── 5. BeautyStyle, Bochum ─────────────
def b_bs(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 40%', 'h2.jpg': '50% 30%', 'h3.jpg': '50% 30%'}, big='BS',
        ubar=[('Kosmetik', '0234 927866-38'), ('Friseur', '0234 927866-39'), ('Mo – Fr', '8:00 – 19:00 Uhr')],
        ey='BeautyStyle · Kosmetik &amp; Friseur · Bochum',
        h1='Lassen Sie sich entführen <em>in die Welt der Schönheit.</em>',
        sub='Kosmetik, Maniküre, Laser-Haarentfernung und Friseur unter einem Dach. Gepflegt mit Produkten von Holy Land und spürbarem Soforteffekt.'))
        + scroller('kosmetik', 'Kosmetik', 'Ihre Behandlungen <em>bei Julia Berin.</em>', 'Von der klassischen Gesichtspflege über Microneedling bis zur Laser-Haarentfernung.', [
            ('Gesichtsbehandlungen', 'b1.jpg', 'Basis-Gesichtsbehandlung, 60 Minuten, 66 €. Express in 30 Minuten für 40 €.', '50% 50%'),
            ('Microneedling / Mesotherapie', 'b2.jpg', 'Meso und Ultraschall kombiniert, mit Hyaluron-Wirkstoffkonzentrat. 80 Minuten, 95 €.', '50% 40%'),
            ('Laser-Haarentfernung', 'b3.jpg', 'Zum Beispiel Gesicht komplett 80 €, Beine komplett 170 €.', '50% 50%'),
            ('Maniküre und Pediküre', 'b4.jpg', 'Basis-Maniküre 25 €, Gelmodellage 70 €, Basis-Pediküre 40 €.', '50% 50%'),
            ('Wimpern- und Brauenlifting', 'b5.jpg', 'Mit Keratin: Wimpernlifting 60 €, Augenbrauenlifting 30 €.', '50% 50%'),
            ('Haarentfernung mit Wachs', 'b6.jpg', 'Lavender Hot Wachs, besonders für empfindliche Haut geeignet.', '50% 50%')], 'alt')
        + preise('preise', 'Preise', 'Ein Auszug <em>aus unserer Preisliste.</em>', 'Alle Behandlungen gibt es auch als Geschenkgutschein.', [
            ('Gesicht', [('Basis-Gesichtsbehandlung', '60 Minuten', '66 €'), ('Akne-Behandlung', 'Jugendliche, 60 Minuten', '45 €'), ('Express-Behandlung', '30 Minuten', '40 €'), ('Microneedling / Mesotherapie', '80 Minuten', '95 €')]),
            ('Hände, Füße, Blick', [('Intensiv-Maniküre', 'mit Peeling und Handmassage', '30 €'), ('Basis-Pediküre', 'inkl. Lackierung', '40 €'), ('Wimpernlifting', 'mit Keratin, 60 Minuten', '60 €'), ('Augenbrauenlifting', 'mit Keratin', '30 €')])],
            'Preise laut beautystyle-bochum.de.')
        + gallery('friseur', 'Friseur', 'Blond, Balayage <em>und mehr.</em>', [('g1.jpg', 'a', '50% 30%'), ('g2.jpg', 'b', '50% 30%'), ('g3.jpg', 'c', '50% 30%'), ('g4.jpg', 'd', '50% 30%')])
        + promo('gutschein', 'gutschein.jpg', 'Unser Tipp', 'Schönheit <em>zum Verschenken.</em>',
                'Ob Geburtstag, Ostern, Weihnachten oder einfach nur so: Alle Behandlungen können individuell zusammengestellt werden und sind als Geschenkgutschein erhältlich.',
                ['Für jede Kosmetikbehandlung', 'Individuell zusammengestellt', 'Direkt im Salon erhältlich'], 'Gutschein anfragen', 'dkp')
        + contact(s) + footer(s))

S = SITES['bs'] = site(
    slug='beautystyle-bochum', firma='BeautyStyle', web='beautystyle-bochum.de', fonts='r51bs',
    title='BeautyStyle Bochum – Kosmetik und Friseur', desc='BeautyStyle in Bochum: Gesichtsbehandlungen, Microneedling, Laser-Haarentfernung, Maniküre, Pediküre, Wimpernlifting und Friseur an der Kemnader Straße.',
    tel='0234 927866-38', tel_i='+4923492786638', mail='Friseur 0234 927866-39 · kontakt@beautystyle-bochum.de', adresse='Kemnader Straße 29, 44797 Bochum',
    cta='Termin buchen', nav=[('Kosmetik', 'kosmetik'), ('Preise', 'preise'), ('Friseur', 'friseur'), ('Gutschein', 'gutschein'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '08:00 – 19:00'), ('Sa', 'nach Vereinbarung')],
    form_opts=['Gesichtsbehandlung', 'Microneedling', 'Laser-Haarentfernung', 'Maniküre / Pediküre', 'Wimpern / Brauen', 'Haarentfernung mit Wachs', 'Friseur', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Sagen Sie uns kurz, was Sie sich wünschen. Wir melden uns mit einem passenden Termin.', form_btn='Termin anfragen',
    kt_ey='Kontakt', kt_h2='Wir freuen uns <em>auf Ihren Besuch.</em>', kt_p='Kosmetik und Friseur unter einem Dach, an der Kemnader Straße in Bochum.',
    social=[('Instagram', 'https://www.instagram.com/bs_bochum/')], logo='logo.png', logo_ft='logo.png',
    vars=V.format(ink='#2a2420', mute='#5e544c', p='#9a7550', pi='#fff', dk='#2a2420', s2='#f6f1ea', fh='"Cormorant Garamond",Georgia,serif', fb='"Open Sans",system-ui,sans-serif', lh=72, ft='#2a2420'),
    css='''.h2{font-weight:500;letter-spacing:-.01em;line-height:1.04;font-size:clamp(38px,4.4vw,68px)}.h2 em{font-style:italic;color:#9a7550}.alt{background:#f6f1ea}
.dkp{background:#2a2420;color:#fff}.dkp .lead{color:rgba(255,255,255,.88)}.dkp li{color:#fff}.dkp .h2 em{color:#e0c39f}.promo .tag{background:#9a7550;color:#fff}.ft img{background:#fff;padding:8px;border-radius:12px}''' + GL4 % '3/4' + PCSS + RUND + FIX + TOP)
S['css2'] = hzc('#f6f1ea', '#2a2420', '#4f463f', '#9a7550', extra='.hz h1{font-weight:500;font-size:clamp(42px,4.8vw,80px);line-height:1}.hz h1 em{font-style:italic}')
S['bot'] = BOT('Bella', 'Ihre Salon-Lotsin', 'BeautyStyle', S, [
    ['Wie erreiche ich die Kosmetik?', 'Unter 0234 927866-38, den Friseur unter 0234 927866-39.'],
    ['Was kostet eine Gesichtsbehandlung?', 'Die Basis-Gesichtsbehandlung (60 Minuten) kostet 66 €, die Express-Behandlung (30 Minuten) 40 €.'],
    ['Gibt es Gutscheine?', 'Ja, alle Behandlungen sind als Geschenkgutschein erhältlich.']],
    ['#kosmetik', '#preise', '#friseur', '#kontakt'])
S['img'] = {'logo.png': ('hi/bs_logo.png', 0, 'alphacrop'),
    'h1.jpg': (BS + '014', 0), 'h2.jpg': (BS + '043', 0), 'h3.jpg': (BS + '021', 0),
    'b1.jpg': (BS + '009', 0), 'b2.jpg': (BS + '005', 0), 'b3.jpg': (BS + '006', 0), 'b4.jpg': (BS + '011', 0), 'b5.jpg': (BS + '007', 0), 'b6.jpg': (BS + '013', 0),
    'g1.jpg': (BS + '025', 0), 'g2.jpg': (BS + '037', 0), 'g3.jpg': (BS + '041', 0), 'g4.jpg': (BS + '053', 0),
    'gutschein.jpg': (BS + '010', 0)}
S['body'] = b_bs
