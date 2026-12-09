"""Akquise DM 09.12.2026 · Teil B: Tatjana Luer Kosmetik (Gelsenkirchen), Beauty Elixier (Solingen-Wald)."""
from common import *
SITES = {}
LU = 'd/kosmetik-luer.de/img/'
BE = 'd/beauty-elixier-solingen.de/img/'

# ───────────── 4. Tatjana Luer Kosmetik, Gelsenkirchen ─────────────
def b_luer(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg'], pos={'h1.jpg': '50% 30%', 'h2.jpg': '50% 60%'}, big='Haut', side='r',
        ubar=[('Hautanalyse', 'individuelle Strategie'), ('Dermatologisch', 'geprüfte Fachkosmetikerin'), ('Ganzheitlich', 'Haut, Hormone, Lebensstil')],
        ey='Tatjana Luer Kosmetik · Hautexpertin in Gelsenkirchen',
        h1='Gesunde, strahlende Haut ist <em>kein Zufall.</em>',
        sub='Sondern das Ergebnis einer klaren Strategie. Ich bin Tatjana Luer, geprüfte Fachkosmetikerin für dermatologische Kosmetik, Hautexpertin und zertifizierte Yogalehrerin. Für Frauen, die mehr wollen als klassische Kosmetik.'))
        + promo('analyse', 'analyse.jpg', 'Dein erster Termin', 'Verstehen. Analysieren. <em>Verändern.</em>',
                'Der erste Termin ist der wichtigste Schritt: Eine ausführliche Hautbildanalyse bildet die Grundlage für alles Weitere. Darauf baue ich Deine Behandlungs- und Pflegestrategie auf.',
                ['Dein aktueller Hautzustand', 'Hormonelle Einflüsse, z. B. Wechseljahre, Pille, Schwangerschaft', 'Bisherige Pflege, Lebensstil, Stress und Ernährung'], 'Hautanalyse anfragen')
        + scroller('behandlungen', 'Behandlungen', 'Gezielte Konzepte <em>für Deine Haut.</em>', 'Mein Ziel ist es, das perfekte Ergebnis für Dich zu finden.', [
            ('Hydration Treatment', 'b1.jpg', 'Der Durstlöscher für Deine Haut: intensive Feuchtigkeit, sofort mehr Frische und Ausstrahlung.', '50% 45%'),
            ('Clear Skin Treatment', 'b2.jpg', 'Professionelle Ausreinigung bei Unreinheiten und Akne, für eine reine und ausgeglichene Haut.', '50% 50%'),
            ('Calming & Repair', 'b3.jpg', 'Für empfindliche Haut mit Rötungen: stärkt die Hautbarriere und bringt sie in Balance.', '50% 40%'),
            ('Anti-Aging Treatments', 'b4.jpg', 'Inspiriert vom Longevity-Trend: glättend, vitalisierend, mit Ultraschall-Wirkstoffboost.', '50% 35%'),
            ('Micro-Needling', 'b5.jpg', 'Feinere Poren, weniger Falten, frischer Teint. Auch bei Narben und Pigmentflecken.', '60% 50%'),
            ('Männersache', 'b6.jpg', 'Gesunde, vitale Haut steht auch Männern gut: geballte Power für gestresste Haut.', '50% 35%')])
        + preise('greenpeel', 'GREEN PEEL®', 'Die Kräuterschälkur <em>mit Sofort-Effekt.</em>', 'Drei dermatologisch entwickelte Wege zu einer schönen Haut, individuell auf Deine Haut abgestimmt.', [
            ('GREEN PEEL®', [('Classic', 'die intensive Kräuterschälkur', '219 €'), ('Energy', 'für müde, fahle Haut', '129 €'), ('Fresh-Up', 'sanfte Auffrischung', '89 €')]),
            ('Kombination', [('GREEN PEEL® & Microneedling', 'Fresh-Up, Microneedling mit Wirkstoffserum, Maske, Abschlusspflege', '175 €')])],
            'Preise laut kosmetik-luer.de.', 'alt')
        + story('ueber', 'Über mich', 'Ganzheitlich gedacht, <em>von Haut bis Lebensstil.</em>', [
            'Spezialisiert auf anspruchsvolle Hautbedürfnisse und nachhaltige Hautverbesserung: individuelle Hautanalyse, gezielte Behandlungskonzepte, sichtbare und langfristige Ergebnisse.',
            'Ich arbeite mit hochwirksamer, medizinischer Wirkstoffkosmetik und setze genau dort an, wo Deine Haut gerade Unterstützung braucht.'],
            'ueber.jpg', '', tl=[('Fachkosmetikerin', 'dermatologische Kosmetik'), ('Yogalehrerin', 'zertifiziert'), ('VON LUPIN', 'Partnerin & Shop')], rev=True)
        + gallery('studio', 'Mein Studio', 'Ruhig, hell <em>und ganz für Dich.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')], 'alt')
        + contact(s) + footer(s))

S = SITES['luer'] = site(
    slug='tatjana-luer-kosmetik-gelsenkirchen', firma='Tatjana Luer Kosmetik', web='kosmetik-luer.de', fonts='r41luer', du=True,
    title='Tatjana Luer Kosmetik – Hautexpertin in Gelsenkirchen', desc='Tatjana Luer Kosmetik in Gelsenkirchen: Hautanalyse, Hydration, Clear Skin, Anti-Aging, Micro-Needling und GREEN PEEL®.',
    tel='0172 2804446', tel_i='+491722804446', mail='tatjana@kosmetik-luer.de', adresse='Oemkenstraße 19, 45892 Gelsenkirchen',
    cta='Beratung anfragen', nav=[('Hautanalyse', 'analyse'), ('Behandlungen', 'behandlungen'), ('GREEN PEEL®', 'greenpeel'), ('Über mich', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nach Vereinbarung'), ('Telefon', '0172 2804446')],
    form_opts=['Hautanalyse / erster Termin', 'Hydration Treatment', 'Clear Skin Treatment', 'Calming & Repair', 'Anti-Aging', 'Micro-Needling', 'GREEN PEEL®', 'Wimpern & Brauen'],
    form_h3='Beratung anfragen', form_p='Erzähl mir kurz, was Deine Haut gerade braucht. Ich melde mich bei Dir.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Ich freue mich <em>auf Dich.</em>', kt_p='Mein Studio liegt in der Oemkenstraße 19 in Gelsenkirchen.',
    social=[('Instagram', 'https://www.instagram.com/tatjana.luer_kosmetik/')],
    vars=V.format(ink='#20383a', mute='#465d5f', p='#4fa3a8', pi='#fff', dk='#1d3d40', s2='#eef7f7', fh='"Nunito",system-ui,sans-serif', fb='"Nunito",system-ui,sans-serif', lh=56, ft='#1d3d40'),
    css='''.h2{font-weight:300;line-height:1.1;font-size:clamp(34px,3.8vw,56px)}.h2 em{font-family:"Parisienne",cursive;font-style:normal;font-weight:400;color:#3f979c;font-size:1.18em}.alt{background:#eef7f7}
.promo .tag{background:#4fa3a8;color:#fff}.btn-a{background:#4fa3a8;color:#fff}.st figure img{aspect-ratio:3/4;object-fit:cover;object-position:50% 25%}
.lt-logo{font-family:"Parisienne",cursive;font-size:34px;color:#3f979c}
.gl .grid{grid-template-columns:repeat(4,1fr)}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:3/4}@media(max-width:820px){.gl .grid{grid-template-columns:1fr 1fr}}''' + PCSS + RUND,
    logo_txt='Tatjana Luer <small style="font-family:Nunito,sans-serif;font-size:12px;letter-spacing:.28em;color:#20383a">KOSMETIK</small>')
S['css2'] = '.hz{--hz-bg:#eef7f7;--hz-ink:#20383a;--hz-mute:#344a4c;--hz-stroke:rgba(79,163,168,.3);--hz-line:rgba(32,56,58,.14)}.hz h1{font-weight:300;font-size:clamp(40px,4.6vw,74px);line-height:1.06}.hz h1 em{font-family:"Parisienne",cursive;font-style:normal;color:#3f979c;font-size:1.2em}.hz .ey{color:#3f979c}.hz .btn-o{color:#20383a;border-color:rgba(32,56,58,.4)}'
S['bot'] = BOTDU('Ella', 'deine Haut-Lotsin', 'Tatjana Luer Kosmetik', S, [
    ['Womit fange ich an?', 'Mit der ausführlichen Hautanalyse. Darauf baut Tatjana Deine Behandlungsstrategie auf.'],
    ['Was kostet GREEN PEEL®?', 'Classic 219 €, Energy 129 €, Fresh-Up 89 €.'],
    ['Wie erreiche ich Tatjana?', 'Telefon 0172 2804446 oder E-Mail tatjana@kosmetik-luer.de.']],
    ['#analyse', '#behandlungen', '#greenpeel', '#kontakt'])
S['img'] = {'h1.jpg': (LU + 'i004.jpeg', 0), 'h2.jpg': (LU + 'i009.jpg', 1600), 'analyse.jpg': (LU + 'i013.jpg', 0),
    'b1.jpg': (LU + 'i028.jpg', 0), 'b2.jpg': (LU + 'i015.jpg', 0), 'b3.jpg': (LU + 'i016.jpg', 0), 'b4.jpg': (LU + 'i017.jpg', 0), 'b5.jpg': (LU + 'i027.jpg', 0), 'b6.jpg': (LU + 'i019.jpg', 0),
    'ueber.jpg': (LU + 'i010.jpg', 1200),
    'g1.jpg': (LU + 'i009.jpg', 900), 'g2.jpg': (LU + 'i011.jpg', 900), 'g3.jpg': (LU + 'i012.jpg', 900), 'g4.jpg': (LU + 'i026.jpg', 900)}
S['body'] = b_luer

# ───────────── 5. Beauty Elixier, Solingen-Wald ─────────────
def b_be(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 50%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 50%'}, big='Wald', side='l',
        ubar=[('Mo – Sa', '9:00 – 21:00 Uhr'), ('WhatsApp', '0173 830 55 24'), ('Solingen-Wald', 'Stresemannstraße 16')],
        ey='Beauty Elixier · Kosmetik, Wellness & Massage in Solingen-Wald',
        h1='Abschalten. Entspannen. <em>Schön fühlen.</em>',
        sub='Kosmetische Behandlungen und Wellness für Körper und Seele, für Damen und Herren. In gemütlichen Räumlichkeiten können Sie so richtig abschalten.'))
        + scroller('angebot', 'Mein Beauty-Angebot', 'Von Kopf <em>bis Fuß.</em>', 'Mit Bio- und veganer Naturkosmetik, frei von tierischen Bestandteilen und Tierversuchen.', [
            ('Naturkosmetik fürs Gesicht', 'b1.jpg', 'Gesichtsreinigung mit Dermabrasion und Aquabrasion, individuelle Hautbehandlungen inkl. Ultraschall.', '50% 40%'),
            ('Wimpernlifting & Brauen', 'b2.jpg', 'Mehr Schwung und Definition für mehrere Wochen, ganz ohne Mascara.', '50% 40%'),
            ('Massagen', 'b3.jpg', 'Wellness, Hot Stone, Ayurveda, Kräuterstempel und mehr: Verspannungen lösen, Wohlbefinden steigern.', '50% 40%'),
            ('IPL & Haarentfernung', 'b4.jpg', 'IPL-Laser, Waxing oder Sugaring mit Zuckerpaste, für Frauen und Männer.', '25% 40%'),
            ('Körper & Anti-Cellulite', 'b5.jpg', 'Kavitation, Radiofrequenz, Lipolaser und Maderotherapie für Straffung und Kontur.', '50% 50%'),
            ('Zahnbleaching', 'b6.jpg', 'Für ein helleres, strahlenderes Lächeln.', '50% 40%'),
            ('Maniküre & Pediküre', 'b7.jpg', 'Gepflegte Hände und Füße, Fußpflege auf Wunsch auch mobil bei Ihnen zu Hause.', '50% 50%')])
        + promo('aesthetik', 'aest.jpg', 'Neu am Wochenende', 'Ästhetische Behandlungen <em>mit Botox und Hyaluron.</em>',
                'Durch Dr. med. Robert Weindl, Facharzt für Chirurgie, bei Beauty Elixier in Solingen-Wald.',
                ['Termine nur nach Vereinbarung', 'Persönliche Beratung vorab'], 'Termin anfragen', 'dkp')
        + preise('preise', 'Preise', 'Faire Preise, <em>klar aufgelistet.</em>', 'Ein Auszug aus meiner Preisliste. Fragen beantworte ich gern auch per WhatsApp.', [
            ('Naturkosmetik', [('Gesichtsreinigung', 'mit Dermabrasion, Aquabrasion, Maske, Brauen definieren', '60 €'), ('Individuelle Hautbehandlung', 'nach Hauttyp, inkl. Ultraschall', '95 €'),
                               ('Gesicht Lifting', 'inkl. Gesichtsreinigung, Lichtmaske und RF', '110 €'), ('Goldmaske 24 Karat', '', '145 €')]),
            ('Massage & Körper', [('Wellness Massage', '30 / 60 / 90 Min.', '35 / 50 / 75 €'), ('Hot Stone Massage', '30 / 60 / 90 Min.', '35 / 50 / 75 €'),
                                  ('Ganzkörper Salzpeeling', '1 Std. inkl. Ganzkörpermassage', '80 €'), ('Pediküre / Fußpflege', 'inkl. Fußbad, Maske, Peeling', '35 €')])],
            'Alle Preise inkl. 19 % MwSt., laut beauty-elixier-solingen.de.', 'alt')
        + story('ueber', 'Ihre Gastgeberin', 'Ich bin Marilisa <em>und freue mich auf Sie.</em>', [
            'In meinem Studio Beauty Elixier in Solingen-Wald biete ich kosmetische Behandlungen und Wellness für Körper und Seele an, für Damen und Herren.',
            'Sollte ich gerade in einer Behandlung sein und nicht ans Telefon gehen können, rufe ich Sie gern zurück.'],
            'ueber.jpg', 'Marilisa Angeloro, Inhaberin', tl=[('Mo – Sa', '9:00 bis 21:00 Uhr'), ('WhatsApp', 'auch für Fragen'), ('Gutscheine', 'per Post')])
        + gallery('studio', 'Mein Studio', 'Gemütlich, bunt <em>und voller Blumen.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')])
        + promo('gutschein', 'gutschein.jpg', 'Gutschein', 'Freude schenken, <em>Auszeit verschenken.</em>',
                'Gutscheine bestellen Sie bequem online und erhalten sie per Post. Sie sind zwei Jahre gültig.',
                ['Versand in der Regel 2 Werktage nach Zahlungseingang', 'Bezahlung per PayPal oder Überweisung'], 'Gutschein anfragen', 'alt')
        + contact(s) + footer(s))

S = SITES['be'] = site(
    slug='beauty-elixier-solingen', firma='Beauty Elixier', web='beauty-elixier-solingen.de', fonts='r41be',
    title='Beauty Elixier – Kosmetik, Wellness und Massage in Solingen-Wald', desc='Beauty Elixier in Solingen-Wald: Naturkosmetik, Massagen, Wimpernlifting, IPL, Körperbehandlungen und Fußpflege bei Marilisa Angeloro.',
    tel='0173 830 55 24', tel_i='+491738305524', mail='beautyelixier.sg@gmail.com', adresse='Stresemannstraße 16, 42719 Solingen',
    cta='Termin vereinbaren', nav=[('Angebot', 'angebot'), ('Ästhetik', 'aesthetik'), ('Preise', 'preise'), ('Über mich', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Sa', '9:00 – 21:00'), ('So', 'geschlossen')],
    form_opts=['Gesichtsbehandlung', 'Massage', 'Wimpernlifting / Brauen', 'IPL / Haarentfernung', 'Körperbehandlung', 'Ästhetik (Wochenende)', 'Fußpflege / Maniküre', 'Gutschein'],
    form_h3='Termin vereinbaren', form_p='Schreiben Sie mir kurz Ihren Wunsch. Ich melde mich schnellstmöglich bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Willkommen <em>in Solingen-Wald.</em>', kt_p='Bitte vereinbaren Sie rechtzeitig einen Termin, telefonisch oder per WhatsApp.',
    social=[('Instagram', 'https://www.instagram.com/marilisa_beautyelixier/')],
    vars=V.format(ink='#2b1d24', mute='#5a4851', p='#9c2a4c', pi='#fff', dk='#3a2130', s2='#fbf2f6', fh='"Merriweather",Georgia,serif', fb='"Merriweather Sans",system-ui,sans-serif', lh=64, ft='#2b2a1f'),
    css='''.h2{font-weight:300;line-height:1.12;font-size:clamp(32px,3.6vw,52px)}.h2 em{font-style:italic;color:#4a6a3a}.dkp .h2 em{color:#f0c4d9}.alt{background:#fbf2f6}
.dkp{background:#3a2130;color:#fff}.dkp .lead{color:rgba(255,255,255,.86)}.dkp li{color:#fff}.promo .tag{background:#9c2a4c;color:#fff}.btn-a{background:#9c2a4c;color:#fff}
.gl .grid{grid-template-columns:repeat(4,1fr)}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:3/2}@media(max-width:820px){.gl .grid{grid-template-columns:1fr 1fr}}''' + PCSS + RUND)
S['css2'] = '.hz{--hz-bg:#fbf2f6;--hz-ink:#2b1d24;--hz-mute:#4a3a42;--hz-stroke:rgba(156,42,76,.22);--hz-line:rgba(43,29,36,.14)}.hz h1{font-weight:300;font-size:clamp(38px,4.4vw,70px);line-height:1.08}.hz h1 em{color:#9c2a4c;font-style:italic}.hz .ey{color:#4a6a3a}.hz .btn-o{color:#2b1d24;border-color:rgba(43,29,36,.4)}'
S['bot'] = BOT('Lisa', 'Ihre Studio-Lotsin', 'Beauty Elixier', S, [
    ['Öffnungszeiten', 'Montag bis Samstag 9:00 bis 21:00 Uhr. Termine unter 0173 830 55 24, auch per WhatsApp.'],
    ['Was kostet eine Massage?', 'Wellness, Hot Stone, Ayurveda und mehr: 35 € (30 Min.), 50 € (60 Min.), 75 € (90 Min.).'],
    ['Gibt es Gutscheine?', 'Ja, online bestellbar, Versand per Post, zwei Jahre gültig.']],
    ['#angebot', '#aesthetik', '#preise', '#kontakt'])
S['logo'] = 'logo.png'
S['img'] = {'logo.png': (BE + 'i000.png', 0, 'alphacrop'),
    'h1.jpg': (BE + 'i017.jpg', 1800), 'h2.jpg': (BE + 'i039.jpg', 1800), 'h3.jpg': (BE + 'i019.jpg', 1800),
    'b1.jpg': (BE + 'i013.jpg', 0), 'b2.jpg': (BE + 'i004.jpg', 0), 'b3.jpg': (BE + 'i005.jpg', 0), 'b4.jpg': (BE + 'i006.jpg', 0),
    'b5.jpg': (BE + 'i008.jpg', 0), 'b6.jpg': (BE + 'i009.jpg', 0), 'b7.jpg': (BE + 'i012.jpg', 0),
    'aest.jpg': (BE + 'i032.jpg', 1400), 'ueber.jpg': (BE + 'i002.jpg', 0, (0.17, 0, 0.83, 1)),
    'g1.jpg': (BE + 'i018.jpg', 900), 'g2.jpg': (BE + 'i020.jpg', 900), 'g3.jpg': (BE + 'i003.jpg', 0), 'g4.jpg': (BE + 'i038.jpg', 900),
    'gutschein.jpg': (BE + 'i016.jpg', 1400)}
S['body'] = b_be
