"""Akquise DM 16.12.2026 · Kosmetik: mk Kosmetik Villa Wunderschön (Bottrop-Kirchhellen), Olga Rudolf-Pusch (Paderborn),
Hilke Sander (Westerstede), Daniela Voigt (Hennef), Maia Grossmann (Osnabrück). Texte, Bilder, Preise nur von den eigenen Seiten bzw. dem eigenen Instagram."""
from common import *
SITES = {}
TOP = '.hz-img{margin-top:84px}@media(max-width:820px){.hz-img{margin-top:66px!important}}'
MK = 'd/mk-villawunderschoen.de/img/'
PB = 'd/beautysalon-paderborn.de/img/'
HS = 'hi/h'
VO = 'd/voigt-kosmetik.de/img/'
MA = 'd/maia-kosmetik-makeup.de/img/'
GL4 = '.gl .grid{grid-template-columns:repeat(4,1fr)}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:%s}.gl .grid{grid-auto-rows:auto}@media(max-width:820px){.gl .grid{grid-template-columns:1fr 1fr}}'

def hzc(bg, ink, mute, acc, line='rgba(0,0,0,.12)', extra=''):
    return (f'.hz{{--hz-bg:{bg};--hz-ink:{ink};--hz-mute:{mute};--hz-stroke:{line};--hz-line:{line}}}.hz h1 em{{color:{acc}}}.hz .ey{{color:{acc}}}'
            f'.hz .btn-o{{color:{ink};border-color:{ink}}}' + extra)

# ───────────── 1. mk Kosmetik Villa Wunderschön, Bottrop-Kirchhellen ─────────────
def b_mk(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '47% 50%', 'h2.jpg': '50% 50%', 'h3.jpg': '55% 50%'}, big='mk',
        ubar=[('Seit 2010', 'Mona Kapteina Kosmetik'), ('Seit 2021', 'in der Villa Wunderschön'), ('Online', 'Termine direkt buchen')],
        ey='mk Kosmetik · Villa Wunderschön · Bottrop-Kirchhellen',
        h1='Sei schön. Sei schöner. <em>Sei Du.</em>',
        sub='Auszeit für Sie, ohne Zeitdruck: Entspannung, optimale Wirkstoffpflege und sichtbare, positive Ergebnisse in ganz besonderen Räumlichkeiten.'))
        + story('villa', 'Die Villa Wunderschön', 'Ein Haus nur für <em>Ihre Auszeit.</em>', [
            'Der Wunsch nach Vergrößerung und Verschönerung ist lange gewachsen. Seit 2021 bieten wir unseren Kunden in der Villa ein erweitertes Konzept mit noch mehr Exklusivität in entspannter Atmosphäre.',
            'Unsere Behandlungen haben wir dafür im Team neu kreiert: mit längerer Dauer, damit Sie eine wirkliche Pause vom Alltagsstress bekommen. Anti-Aging hat dabei nach wie vor viel Gewicht.'],
            'villa.jpg', 'Bottroper Straße 4, Kirchhellen', tl=[('2010', 'Mona Kapteina macht sich selbstständig'), ('2021', 'Einzug in die Villa Wunderschön'), ('Heute', 'Kosmetikerinnen, die mit Herz ihren Job ausüben')])
        + scroller('behandlungen', 'Unsere Schwerpunkte', 'Von Kopf bis Fuß <em>in besten Händen.</em>', 'Kompetente Beratung und Behandlung in puncto Schönheit und Pflege, für Sie und Ihn.', [
            ('Hydra4Face', 'b1.jpg', 'Apparative Gesichtsbehandlung, abgestimmt auf Ihr Hautbild.', '50% 40%'),
            ('Permanent-Make-up', 'b2.jpg', 'Mona Kapteina ist seit 2006 im Bereich Permanent-Make-up weitergebildet.', '50% 50%'),
            ('Microblading', 'b3.jpg', 'Feine Härchenzeichnung für Ihre Augenbrauen.', '50% 75%'),
            ('Gesichtsbehandlungen', 'b4.jpg', 'Klassisch entspannend, Anti-Age oder für empfindliche Haut.', '50% 50%'),
            ('Micro-Needling', 'b5.jpg', 'Wir sind zertifiziertes Reviderm-Fachinstitut für Micro-Needling.', '50% 50%'),
            ('Wimpern und Brauen', 'b6.jpg', 'Wimpernwelle, Wimpernlifting, Färben und Zupfen.', '50% 50%'),
            ('Hände, Füße, Nägel', 'b7.jpg', 'Handpflege, Fußpflege, Fußmodellage und Naturnagelverstärkung mit Gel.', '50% 50%')], 'alt')
        + gallery('raeume', 'Unsere Räumlichkeiten', 'Schön, dass <em>Sie da sind.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 60%'), ('g4.jpg', 'd', '50% 50%')])
        + promo('gutschein', 'gutschein.jpg', 'Gutscheine', 'Ein besonderer Gutschein <em>für einen besonderen Menschen.</em>',
                'Mit unserem Gutschein schenken Sie Freude und Entspannung in einem. Wir helfen Ihnen gern, das passende Verwöhnprogramm zu wählen.',
                ['Aus dem gesamten Behandlungsangebot wählbar', 'Persönliche Beratung am Telefon oder vor Ort', 'Direkt bei uns in der Villa'], 'Gutschein anfragen', 'dkp')
        + team('team', 'Unser Team', 'Wir lieben <em>unseren Job.</em>', 'Individuelle Schwerpunkte und regelmäßige Fortbildungen, damit jede Behandlung in den richtigen Händen liegt.', [
            ('t1.jpg', 'Mona Kapteina', 'Inhaberin, Kosmetikerin · Permanent-Make-up, Microblading, Micro-Needling'),
            ('t2.jpg', TN[0][0], TN[0][1]), ('t3.jpg', TN[1][0], TN[1][1]), ('t4.jpg', TN[2][0], TN[2][1]), ('t5.jpg', TN[3][0], TN[3][1])])
        + marquee(['IS CLINICAL', 'REVIDERM', 'JANE IREDALE', 'YFY SKINCARE'] * 2)
        + contact(s, 'alt') + footer(s))

TN = [('Petra Nückel', 'Nageldesignerin seit 2002'), ('Arnika Decke', 'Klassische Kosmetik, Hydra4Face, Skin Pen'), ('Erika Dammann', 'Anti-Age-Behandlung, Permanent-Make-up'), ('Susanne Hegemann', 'Akne-Behandlung, Wimpernlifting')]
S = SITES['mk'] = site(
    slug='villa-wunderschoen-bottrop', firma='mk Kosmetik Villa Wunderschön', web='mk-villawunderschoen.de', fonts='r46mk',
    title='mk Kosmetik Villa Wunderschön in Bottrop-Kirchhellen', desc='Kosmetik in der Villa Wunderschön in Bottrop-Kirchhellen: Gesichtsbehandlungen, Hydra4Face, Permanent-Make-up, Microblading und Nageldesign bei Mona Kapteina.',
    tel='02045 4060710', tel_i='+4920454060710', mail='Termine Montag bis Freitag', adresse='Bottroper Straße 4, 46244 Bottrop',
    cta='Termin buchen', nav=[('Die Villa', 'villa'), ('Behandlungen', 'behandlungen'), ('Räume', 'raeume'), ('Gutscheine', 'gutschein'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', 'nach Terminvereinbarung')],
    form_opts=['Gesichtsbehandlung', 'Hydra4Face', 'Permanent-Make-up / Microblading', 'Micro-Needling', 'Wimpern und Brauen', 'Hände, Füße, Nägel', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Sagen Sie uns kurz, was Sie sich wünschen. Wir melden uns mit einem passenden Termin.', form_btn='Termin anfragen',
    kt_ey='Standort Kirchhellen', kt_h2='Willkommen in der <em>Villa Wunderschön.</em>', kt_p='Termine Montag bis Freitag nach Vereinbarung. Wir freuen uns auf Sie!',
    social=[('Instagram', 'https://www.instagram.com/mk_kosmetik_villawunderschoen/')], logo='logo.png', logo_ft='logo_w.png',
    vars=V.format(ink='#33262b', mute='#5d4d53', p='#894f5d', pi='#fff', dk='#3f2129', s2='#f9f2f1', fh='"PT Sans",system-ui,sans-serif', fb='"PT Sans",system-ui,sans-serif', lh=74, ft='#3f2129'),
    css='''.h2{font-weight:400;letter-spacing:-.01em;line-height:1.08;font-size:clamp(34px,3.9vw,58px)}.h2 em{font-family:"PT Serif",serif;font-style:italic;font-weight:400}.alt{background:#f9f2f1}
.dkp{background:#3f2129;color:#fff}.dkp .lead{color:rgba(255,255,255,.88)}.dkp li{color:#fff}.dkp .h2 em{color:#e6bcc4}.promo .tag{background:#894f5d;color:#fff}
.st figure{max-width:540px;justify-self:center}.tm .grid{grid-template-columns:repeat(5,1fr);gap:20px}@media(max-width:1000px){.tm .grid{grid-template-columns:1fr 1fr}}''' + GL4 % '2/3' + RUND + FIX + TOP)
S['css2'] = hzc('#f9f2f1', '#33262b', '#54444a', '#894f5d', extra='.hz h1{font-weight:400;font-size:clamp(42px,4.8vw,78px);line-height:1.02}.hz h1 em{font-family:"PT Serif",serif;font-style:italic}@media(min-width:821px){.hz-img{margin:110px 48px 56px 0;border-radius:28px;overflow:hidden;min-height:0!important;height:auto!important}}')
S['bot'] = BOT('Villa', 'Ihre Lotsin durchs Haus', 'der Villa Wunderschön', S, [
    ['Wie bekomme ich einen Termin?', 'Online über das Buchungstool oder telefonisch unter 02045 4060710. Termine gibt es Montag bis Freitag nach Vereinbarung.'],
    ['Gibt es Gutscheine?', 'Ja, aus dem gesamten Behandlungsangebot. Das Team berät Sie gern.'],
    ['Wer macht Permanent-Make-up?', 'Inhaberin Mona Kapteina, weitergebildet seit 2006, und Erika Dammann.']],
    ['#villa', '#behandlungen', '#gutschein', '#kontakt'])
S['img'] = {'logo.png': (MK + '018', 0, 'alphacrop'), 'logo_w.png': ('hi/mk_w.png', 0),
    'h1.jpg': (MK + '049', 0), 'h2.jpg': (MK + '050', 0), 'h3.jpg': (MK + '053', 0), 'villa.jpg': (MK + '024', 0),
    'b1.jpg': (MK + '038', 0), 'b2.jpg': (MK + '004', 0), 'b3.jpg': (MK + '005', 0), 'b4.jpg': (MK + '006', 0), 'b5.jpg': (MK + '017', 0), 'b6.jpg': (MK + '010', 0), 'b7.jpg': (MK + '014', 0),
    'g1.jpg': (MK + '035', 0), 'g2.jpg': (MK + '034', 0), 'g3.jpg': (MK + '028', 0), 'g4.jpg': (MK + '045', 0), 'gutschein.jpg': (MK + '051', 0),
    't1.jpg': (MK + '019', 900), 't2.jpg': (MK + '020', 900), 't3.jpg': (MK + '021', 900), 't4.jpg': (MK + '022', 900), 't5.jpg': (MK + '023', 900)}
S['body'] = b_mk

# ───────────── 2. Cosmetic & Permanent Make-Up Olga Rudolf-Pusch, Paderborn ─────────────
def b_pb(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg'], pos={'h1.jpg': '60% 0%'}, big='&', side='l',
        ubar=[('Seit 1996', 'ausgebildet in Paderborn'), ('Galland', 'und BABOR Kosmetik'), ('Paderborn', 'Detmolder Straße 7a')],
        ey='Cosmetic & Permanent Make-Up · Olga Rudolf-Pusch · Paderborn',
        h1='Schönheit und <em>Wohlbefinden</em>',
        sub='Gesichtsbehandlungen, Permanent Make-up, Augenbrauen, Massagen und Fußpflege: Ich sorge für Ihre Schönheit und Ihr Wohlbefinden, persönlich und in ruhiger Atmosphäre.'))
        + promo('glow', 'glow.jpg', 'Aktuell im Studio', 'GlowSolution: <em>vier in einem</em>',
                'Das Multifunktionstalent vereint vier hydrobasierte Behandlungen, die aufeinander aufbauen. Von der sanften Reinigung bis zur revitalisierenden Massage.',
                ['Sanfte Reinigung', 'Intensives Peeling', 'Revitalisierende Massage', 'Nährstoffe für Ihre Haut'], 'Termin anfragen')
        + scroller('behandlungen', 'Behandlungen', 'Gepflegt <em>von Kopf bis Fuß</em>', 'Welche Behandlung zu Ihrer Haut passt, besprechen wir in Ruhe vorab.', [
            ('Permanent Make-up', 'b1.jpg', 'Natürlich geschminkt in den Tag starten. Auf Wunsch schminke ich es Ihnen vorab zur Probe.', '50% 50%'),
            ('Micro Needling', 'b2.jpg', 'BABOR Profi-Treatment mit Vorbereitung der Haut und individueller Abschlusspflege.', '50% 50%'),
            ('Maria Galland Paris', 'b3.jpg', 'Thalasso-Maske, Lift’Expert, Thérapie Cocon oder Lumin’Éclat für neue Frische.', '50% 12%'),
            ('Wimpernlifting', 'b4.jpg', 'Ihre eigenen Wimpern, geliftet und gefärbt. Hält bis zu acht Wochen.', '50% 30%'),
            ('Green Peel® Kräuterschälkur', 'b5.jpg', 'Schälkur auf Basis ausgewählter Kräuter, Enzyme, Mineralien und Vitamine.', '50% 30%'),
            ('Ultraschall', 'b6.jpg', 'Tiefenwirksame Micromassage für ein feineres, glatteres Hautbild.', '50% 60%'),
            ('Maniküre und Pediküre', 'b7.jpg', 'Ausgiebige Handpflege, Shellack und professionelle Fußpflege.', '50% 40%')], 'alt')
        + story('ueber', 'Ihre Kosmetikerin', 'Ich freue mich <em>auf Sie</em>', [
            'Meine Ausbildung zur Ganzheitskosmetikerin habe ich 1996 in Paderborn beendet. Mein Angebot reicht von Permanent Make-up und Gesichtsbehandlungen über Augenbrauenkorrektur und Massagen bis zur medizinischen Fußpflege.',
            'In meinem Studio an der Detmolder Straße sorge ich für Ihre Schönheit und Ihr Wohlbefinden. Termine vergebe ich nur nach Vereinbarung.'],
            'ueber.jpg', '', tl=[('1996', 'Ausbildung in Paderborn abgeschlossen'), ('Kosmetik', 'mit Maria Galland, BABOR und Alex Cosmetic'), ('Permanent Make-up', 'natürlich und zeitlich begrenzt')], rev=True)
        + gallery('studio', 'Mein Studio', 'Hell, gemütlich <em>und mitten in Paderborn</em>', [('g1.jpg', 'gross', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')])
        + svc('mehr', 'Spezielle Behandlungen', 'Für besondere <em>Hautwünsche</em>', 'Für diese Methoden nehme ich mir vorab Zeit für ein persönliches Beratungsgespräch.', [
            ('Hydroporation (Poring)', 'Hyaluron wird ohne Nadel mit dem PoreJet in die obersten Hautschichten eingebracht. Ideal bei trockener Haut und feinen Knitterfältchen.'),
            ('Fibroblast', 'Plasma-Behandlung von Purebeau, zum Beispiel für die Augenlider. Ob sie für Sie geeignet ist, klären wir im Gespräch.'),
            ('Mikrodermabrasion', 'Intensivpeeling mit Kristallen: Die Haut strahlt und fühlt sich samtweich an, das Hautbild wirkt ebenmäßig und frisch.')], 'dk')
        + marquee(['MARIA GALLAND PARIS', 'BABOR', 'IONTO COMED', 'WIMPERNWELLE', 'ALEX COSMETIC', 'DÉESSE', 'PUREBEAU'])
        + contact(s) + footer(s))

S = SITES['pb'] = site(
    slug='olga-rudolf-pusch-paderborn', firma='Cosmetic & Permanent Make-Up Olga Rudolf-Pusch', web='beautysalon-paderborn.de', fonts='r46pb',
    title='Kosmetik und Permanent Make-up Paderborn | Olga Rudolf-Pusch', desc='Kosmetikstudio Olga Rudolf-Pusch in Paderborn: Gesichtsbehandlungen mit Maria Galland und BABOR, GlowSolution, Permanent Make-up, Wimpernlifting und Fußpflege.',
    tel='05251 8787758', tel_i='+4952518787758', mail='Termine nur nach Vereinbarung', adresse='Detmolder Straße 7a, 33102 Paderborn',
    cta='Termin anfragen', nav=[('GlowSolution', 'glow'), ('Behandlungen', 'behandlungen'), ('Über mich', 'ueber'), ('Studio', 'studio'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nur nach Vereinbarung'), ('Telefon', '05251 8787758')],
    form_opts=['GlowSolution', 'Gesichtsbehandlung Maria Galland', 'BABOR / Micro Needling', 'Permanent Make-up', 'Wimpern und Brauen', 'Green Peel® Kräuterschälkur', 'Maniküre / Pediküre'],
    form_h3='Termin anfragen', form_p='Schreiben Sie mir kurz, was Sie sich wünschen. Ich rufe Sie zurück.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Ihr Termin <em>in Paderborn</em>', kt_p='Am schnellsten erreichen Sie mich telefonisch. Termine nur nach Vereinbarung.',
    social=[('Instagram', 'https://www.instagram.com/beautylifepb/')], logo='logo.png', logo_ft='logo_w.png',
    vars=V.format(ink='#1f3332', mute='#4b605f', p='#14807e', pi='#fff', dk='#12504f', s2='#eef7f6', fh='"Lato",system-ui,sans-serif', fb='"Lato",system-ui,sans-serif', lh=60, ft='#12504f'),
    css='''.h2{font-weight:300;letter-spacing:-.01em;line-height:1.12;font-size:clamp(34px,3.8vw,56px)}.h2 em{font-family:"Yellowtail",cursive;font-size:1.14em;letter-spacing:0}.dk .h2 em{color:#a6e0dc}.alt{background:#eef7f6}
.sv.dk .lead,.sv.dk p{color:rgba(255,255,255,.88)}.sv.dk{background:#12504f}.promo .tag{background:#14807e;color:#fff}.st figure img{aspect-ratio:33/20;object-fit:cover}
.gl .grid{grid-template-columns:1fr 1fr;grid-auto-rows:auto}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:11/4}.gl .grid figure.gross{grid-column:1/-1!important}@media(max-width:820px){.gl .grid{grid-template-columns:1fr}}''' + RUND + FIX + TOP)
S['css2'] = hzc('#eef7f6', '#1f3332', '#3d5251', '#14807e', extra='.hz h1{font-weight:300;font-size:clamp(42px,4.8vw,78px);line-height:1.04}.hz h1 em{font-family:"Yellowtail",cursive;font-style:normal;font-size:1.16em}.hz .hz-big{font-weight:300}')
S['bot'] = BOT('Olivia', 'Ihre Studio-Lotsin', 'Olga Rudolf-Pusch', S, [
    ['Wie bekomme ich einen Termin?', 'Termine gibt es nur nach Vereinbarung, am besten telefonisch unter 05251 8787758.'],
    ['Was ist GlowSolution?', 'Vier hydrobasierte Behandlungen, die aufeinander aufbauen: von der Reinigung über das Peeling bis zur Massage.'],
    ['Kann ich Permanent Make-up testen?', 'Ja, Frau Rudolf-Pusch schminkt es Ihnen auf Wunsch vorab zur Probe.']],
    ['#glow', '#behandlungen', '#ueber', '#kontakt'])
S['img'] = {'logo.png': (PB + '000', 900, 'trimalpha'), 'logo_w.png': ('hi/pb_w.png', 900),
    'h1.jpg': (PB + '005', 1700), 'ueber.jpg': (PB + '002', 0, (.28, 0, .88, 1)), 'glow.jpg': (PB + '035', 0),
    'b1.jpg': (PB + '056', 0), 'b2.jpg': (PB + '033', 0), 'b3.jpg': (PB + '063', 0), 'b4.jpg': (PB + '064', 0), 'b5.jpg': (PB + '066', 0, (0, 0, 1, .82)), 'b6.jpg': (PB + '062', 0), 'b7.jpg': (PB + '068', 0),
    'g1.jpg': (PB + '001', 0), 'g3.jpg': (PB + '003', 0), 'g4.jpg': (PB + '004', 0)}
S['body'] = b_pb

# ───────────── 3. Kosmetikstudio Hilke Sander, Westerstede ─────────────
def b_hs(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg'], pos={'h1.jpg': '50% 25%'}, big='1992', side='l',
        ubar=[('Seit 1992', 'ist Haut unsere Leidenschaft'), ('Reviderm & Janssen', 'Kosmetik mit medizinischer Ausrichtung'), ('Bis 20 Uhr', 'Behandlungen Mo, Mi und Do')],
        ey='Kosmetikstudio Hilke Sander · Westerstede',
        h1='Meine Art <em>der Schönheit.</em>',
        sub='„Das Beste an innerer Schönheit? Wenn sie von außen sichtbar wird.“ Unsere Behandlungen vereinen das Wohlgefühl mit der medizinischen Ausrichtung unserer Pflege.'))
        + promo('analyse', 'analyse.jpg', 'Der beste Anfang', 'Hautanalyse „Observ“: <em>eine Lichtreise in die Haut.</em>',
                'Bildgebende Verfahren machen sichtbar, was mit bloßem Auge nicht zu sehen ist. So wissen wir genau, was Ihre Haut braucht, und stimmen Behandlung und Heimpflege individuell auf Sie ab.',
                ['Dauer rund eine halbe Stunde', '39 € laut Preisliste', 'Grundlage für Ihre persönliche Pflege'], 'Hautanalyse anfragen')
        + panels('behandlungen', 'Behandlungen', 'Die Kunst <em>der Behandlung.</em>', 'Legen Sie Ihr Gesicht vertrauensvoll in unsere Hände. Wir ergründen die Ursache Ihrer Hautbeschaffenheit und finden gemeinsam ihr Gleichgewicht wieder.', [
            ('Gesichtsbehandlungen', 'p1.jpg', 'Von der Wohlfühlpause bis zur Luxus-Behandlung, für die Dame und den Herrn. Auch begleitend bei Akne, Couperose und Rosacea.', '50% 50%'),
            ('Apparative Kosmetik', 'p2.jpg', 'Reviderm: Mikrodermabrasion, Skin Needling, Ultraschall und Radiofrequenz „Vega“.', '50% 50%'),
            ('Make-up', 'p3.jpg', 'Vom Tages-Make-up über Braut-Make-up bis zum Gala-Abend, klassisch, natürlich oder extravagant.', '50% 30%')], 'alt')
        + preise('preise', 'Preisliste', 'Ein Auszug <em>aus unserem Angebot.</em>', 'Welche Behandlung zu Ihnen passt, besprechen wir gern persönlich.', [
            ('Gesicht', [('Wohlfühlpause für das Gesicht', '60 Minuten', '62 €'), ('Basis Plus für die Dame', '90 bis 120 Minuten, inkl. kleinem Make-up', '85 €'), ('Luxus-Behandlung für die Dame', 'ca. 90 bis 120 Minuten, mit Spezialmasken', '99 €'), ('Basis-Behandlung für den Herrn', 'Reinigung, Peeling, Massage, Maske', '64 €')]),
            ('Spezial', [('Das Janssen Konzept', 'z. B. Hydration, Vitamin C oder Detox', '112 €'), ('Ultraschall Express', '12 Minuten Ultraschall, Ampulle, Maske', '79 €'), ('Needling', 'empfohlen als Kur', '159 €'), ('Braut-Make-up', 'inkl. Probe-Make-up', '130 €')])],
            'Preise laut Preisliste auf hilke-sander.de.')
        + story('ueber', 'Über uns', 'Die Liebe zum Detail <em>bestimmt das Gesamte.</em>', [
            'Ihre Haut ist so lebendig wie Sie: jeden Tag anders, beeinflusst durch Umwelt, Ernährung und Stress. Hier liegt unsere Kompetenz.',
            'Seit 1992 verbinden wir klassische mit medizinischer Kosmetik. Unser Ziel ist die Gesunderhaltung Ihrer Haut, mit Technik, Dermokosmetik und viel Erfahrung.'],
            'ueber.jpg', 'Unser Studio in Westerstede', rev=True, cls='dk')
        + team('team', 'Ihr Team', 'Menschen, <em>die sich Zeit nehmen.</em>', 'Beratung, Behandlung und Verkauf aus einer Hand.', [
            ('t1.jpg', 'Hilke Sander', 'Staatl. anerkannte Kosmetikerin, dermakosmetisch ausgebildet, Friseurin und Visagistin'),
            ('t2.jpg', TH[0][0], TH[0][1]), ('t3.jpg', TH[1][0], TH[1][1]), ('t4.jpg', TH[2][0], TH[2][1])])
        + scroller('laden', 'Die Welt der schönen Dinge', 'Pflege, Düfte <em>und Lieblingsstücke.</em>', 'Auch per Telefon oder E-Mail bestellbar. Auf Wunsch liefern wir zu Ihnen nach Hause.', [
            ('Taschen von „Keine Schwester“', 'l1.jpg', 'Nordisch, pur und unaufgeregt: Ledertaschen aus Schleswig-Holstein in vielen Größen und Farben.', '50% 60%'),
            ('Clarins Make-up', 'l2.jpg', 'Dazu Malu Wilz und persönliche Beratung zu Ihrem Typ.', '50% 50%'),
            ('Reviderm und Janssen', 'l3.jpg', 'Wirkstoffpflege für zu Hause, abgestimmt auf Ihre Behandlung.', '50% 50%'),
            ('Besondere Düfte', 'l4.jpg', 'Parfüms, die es nicht überall gibt, etwa Trussardi, Ferragamo oder Lanvin.', '50% 50%')], 'alt')
        + contact(s) + footer(s))

TH = [('Sonja Köppen', 'Med. Fachangestellte, Kundenbetreuung, Beratung und Verkauf'), ('Diana Hobbie', 'Kauffrau für Bürokommunikation, Kundenbetreuung und Beratung'), ('Nathalie Stab', 'Kundenbetreuung, Beratung und Verkauf')]
S = SITES['hs'] = site(
    slug='hilke-sander-westerstede', firma='Kosmetikstudio Hilke Sander', web='hilke-sander.de', fonts='r46hilke',
    title='Kosmetikstudio Hilke Sander Westerstede – seit 1992', desc='Kosmetikstudio Hilke Sander in Westerstede: Hautanalyse, Gesichtsbehandlungen, Needling, Ultraschall und Make-up mit medizinischer Ausrichtung, seit 1992.',
    tel='04488 2755', tel_i='+4944882755', mail='info@hilke-sander.de', adresse='Sanders Padd 2, 26655 Westerstede',
    cta='Termin anfragen', nav=[('Hautanalyse', 'analyse'), ('Behandlungen', 'behandlungen'), ('Preise', 'preise'), ('Über uns', 'ueber'), ('Produkte', 'laden'), ('Kontakt', 'kontakt')],
    hours=[('Mo, Mi, Do', '9:00 – 18:00, Behandlungen bis 20:00'), ('Di, Fr', '9:00 – 18:00'), ('Sa', '9:00 – 13:00')],
    form_opts=['Hautanalyse „Observ“', 'Gesichtsbehandlung', 'Mikrodermabrasion / Needling', 'Ultraschall / Radiofrequenz', 'Make-up / Braut-Make-up', 'Produktbestellung', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Schreiben Sie uns kurz Ihren Wunsch. Wir rufen Sie so schnell wie möglich zurück.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Wir freuen uns <em>auf Sie!</em>', kt_p='Um einen Termin zu buchen, rufen Sie uns einfach an. Weitere Zeiten nach Vereinbarung.',
    social=[('Instagram', 'https://www.instagram.com/hilke.sander1/')], logo='logo.png', logo_ft='logo_w.png',
    vars=V.format(ink='#2f2d30', mute='#55515a', p='#c0392b', pi='#fff', dk='#2f2d30', s2='#f6f1ec', fh='"Alegreya Sans",system-ui,sans-serif', fb='"Alegreya Sans",system-ui,sans-serif', lh=40, ft='#2f2d30'),
    css='''body{font-size:18.5px;font-variant-numeric:lining-nums}.h2{font-weight:300;letter-spacing:-.01em;line-height:1.08;font-size:clamp(36px,4.1vw,62px)}.h2 em{font-weight:500}.dk .h2 em{color:#f0a49b}.alt{background:#f6f1ec}.st.dk{background:#2f2d30}.st.dk .lead{color:rgba(255,255,255,.88)}
.promo .tag{background:#c0392b;color:#fff}.st figure img{aspect-ratio:4/3;object-fit:cover}.tm .grid{grid-template-columns:repeat(4,1fr);gap:22px}@media(max-width:1000px){.tm .grid{grid-template-columns:1fr 1fr}}
.ap .pn:not(.on) h3{white-space:nowrap}''' + PCSS + RUND + FIX + TOP)
S['css2'] = hzc('#e9e7e6', '#2f2d30', '#48444c', '#b53226', extra='.hz h1{font-weight:300;font-size:clamp(46px,5.4vw,90px);line-height:1}.hz h1 em{font-style:normal;font-weight:500}')
S['bot'] = BOT('Hanne', 'Ihre Studio-Lotsin', 'Hilke Sander', S, [
    ['Öffnungszeiten', 'Mo, Mi, Do 9 bis 18 Uhr (Behandlungen bis 20 Uhr), Di und Fr 9 bis 18 Uhr, Sa 9 bis 13 Uhr.'],
    ['Was kostet die Hautanalyse?', 'Die Analyse mit „Observ“ kostet 39 € und dauert rund eine halbe Stunde.'],
    ['Kann ich Produkte bestellen?', 'Ja, telefonisch unter 04488 2755 oder per E-Mail. Auf Wunsch wird nach Hause geliefert.']],
    ['#analyse', '#behandlungen', '#preise', '#kontakt'])
S['img'] = {'logo.png': ('hi/hilke.png', 1000), 'logo_w.png': ('hi/hilke_w.png', 1000),
    'h1.jpg': (HS + '0', 0), 'analyse.jpg': (HS + '8', 1400), 'p1.jpg': (HS + '12', 1600), 'p2.jpg': (HS + '1', 1600), 'p3.jpg': (HS + '14', 1500), 'ueber.jpg': (HS + '13', 1400),
    't1.jpg': (HS + '3', 800), 't2.jpg': (HS + '4', 800), 't3.jpg': (HS + '5', 800), 't4.jpg': (HS + '6', 800),
    'l1.jpg': (HS + '11', 0), 'l2.jpg': (HS + '2', 1000), 'l3.jpg': (HS + '10', 1000), 'l4.jpg': (HS + '7', 1000)}
S['body'] = b_hs

# ───────────── 4. Daniela Voigt Kosmetik, Hennef ─────────────
def b_vo(s):
    return (hd(s, True) + hero_slides(s, dict(
        slides=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '72% 50%', 'h2.jpg': '60% 50%', 'h3.jpg': '60% 50%'},
        ey='Daniela Voigt Kosmetik · Hennef',
        h1='We take care <em>of your skin.</em>',
        sub='Spezialisiert auf Hautgesundheit, Microblading, medizinisches Microneedling und Sugaring. Natürlich, individuell und schonend, für Frauen und Männer.',
        ubar=[('Gold Partner', 'TEAM DR JOSEPH'), ('Naturkosmetik', 'mit biologisch reinen Wirkstoffen'), ('Online', 'Termin direkt buchen')]))
        + promo('winter', 'winter.jpg', 'Winter-Angebot', 'Vitamin C <em>Winter Glow.</em>',
                'Im Winter wirkt die Haut oft müde, fahl und trocken. Dieses Treatment mit der Wirkstoffpflege von TEAM DR JOSEPH schenkt ihr neue Frische und Leuchtkraft.',
                ['Sanftes Enzympeeling und Vitamin-C-Serum', 'Entspannende Anti-Aging-Massage', 'Intensive Feuchtigkeitsmaske', '50 Minuten Verwöhnzeit für 99 €'], 'Termin sichern')
        + scroller('behandlungen', 'Behandlungen', 'Bei uns finden Sie <em>die Balance.</em>', 'Jede Behandlung wird auf Ihren Hautzustand und Ihr Hautbedürfnis abgestimmt.', [
            ('Facial Care', 'b1.jpg', 'Ultraschall-Lifting, Tiefenreinigung oder Bio Lifting nach der Methode TEAM DR JOSEPH.', '50% 50%'),
            ('Microblading', 'b2.jpg', 'Natürlich wirkende 3D-Härchenzeichnung, von Hand und passend zu Ihrem Gesicht.', '50% 50%'),
            ('Medizinisches Microneedling', 'b3.jpg', 'Durchgeführt von unserer Heilpraktikerin, individuell auf Ihre Haut abgestimmt.', '50% 50%'),
            ('Wellness und Massage', 'b4.jpg', 'Ayurvedische Kopf- und Gesichtsmassage, Fuß-Spa-Ritual, Gua Sha oder Lymphdrainage.', '50% 50%'),
            ('Sugaring', 'b5.jpg', 'Sanfte Haarentfernung mit Epiladerm®-Zuckerpaste, für Sie und Ihn.', '50% 50%'),
            ('Ohr-Akupunktur', 'b6.jpg', 'Ganzheitlich begleitet durch unsere Heilpraktikerin, mit ausführlicher Erst-Anamnese.', '50% 50%')], 'alt')
        + story('ueber', 'Wir beraten mit Sorgfalt', 'Gepflegte Haut <em>ist schöne Haut.</em>', [
            'Sie möchten sensible Haut beruhigen, reinere Haut oder etwas für Ihr Well Aging tun? Wir nehmen uns Zeit und besprechen gemeinsam Ihre Ziele.',
            'Vor jeder Behandlung steht ein ausführliches Gespräch. Danach wissen Sie, was Ihre Haut braucht, und bekommen eine Pflegeroutine, die zu Ihnen passt.'],
            'ueber.jpg', 'Daniela Voigt, Inhaberin', tl=[('TEAM DR JOSEPH', 'seit beinahe zehn Jahren, heute Gold Partner'), ('Hautanalyse', 'mit Pflegeberatung, ca. 30 Minuten'), ('ROQ Cosmetics', 'unser Online-Partnershop')])
        + preise('preise', 'Preise', 'Klar und <em>nachvollziehbar.</em>', 'Ein Auszug aus unserem Angebot. Alles Weitere besprechen wir gern mit Ihnen.', [
            ('Gesicht', [('Supreme Ultraschall-Lifting-Kur', 'ca. 80 Minuten', '112 €'), ('Cellular Recreation Face Treatment', 'mit Serum, Massage und Intensivmaske', '101 €'), ('Advanced Bio Lifting', 'ca. 110 Minuten', '130 €'), ('Express Power Lifting für den Mann', 'kraftvoll und naturnah', '69 €')]),
            ('Brauen & Wellness', [('Microblading', 'ca. 2 Stunden, inkl. einer Nachbehandlung', '379 €'), ('Microblading Auffrischung', 'ca. 90 Minuten, Treuekunden-Preis', '219 €'), ('Ayurvedisches Fuß-Spa-Ritual', 'ca. 45 Minuten', '77 €'), ('Sugaring Unterschenkel', 'inkl. Knie, Classic', '32 €')])],
            'Preise laut voigt-kosmetik.de.', 'alt')
        + gallery('studio', 'Unser Studio', 'Pure, natürlich, <em>zum Durchatmen.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%')])
        + svc('gutschein', 'Verschenken', 'Gutscheine <em>für jede Behandlung.</em>', 'Telefonisch oder direkt über die Buchungsübersicht erhältlich.', [
            ('Für Ihre Liebsten', 'Von der Gesichtsmassage bis zum Fuß-Spa-Ritual: Jede Behandlung gibt es auch als Gutschein.'),
            ('Für ihn', 'Das Express Power Lifting ist speziell auf Männerhaut abgestimmt.'),
            ('Für später', 'Im neuen Jahr planen wir einen Gua-Sha-Workshop mit wenigen Plätzen. Fragen Sie gern nach.')], 'dk')
        + contact(s) + footer(s))

S = SITES['vo'] = site(
    slug='daniela-voigt-kosmetik-hennef', firma='Daniela Voigt Kosmetik', web='voigt-kosmetik.de', fonts='r46voigt',
    title='Daniela Voigt Kosmetik Hennef – Hautgesundheit und Microblading', desc='Daniela Voigt Kosmetik in Hennef: Gesichtsbehandlungen mit TEAM DR JOSEPH, Microblading, medizinisches Microneedling, Ayurveda-Massagen und Sugaring.',
    tel='02242 9461217', tel_i='+4922429461217', mail='info@voigt-kosmetik.de', adresse='Frankfurter Straße 68, 53773 Hennef',
    cta='Termin buchen', nav=[('Winter Glow', 'winter'), ('Behandlungen', 'behandlungen'), ('Über uns', 'ueber'), ('Preise', 'preise'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'online oder telefonisch'), ('Telefon', '02242 9461217')],
    form_opts=['Vitamin C Winter Glow', 'Gesichtsbehandlung', 'Microblading', 'Medizinisches Microneedling', 'Wellness / Massage', 'Sugaring', 'Ohr-Akupunktur', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Schreiben Sie uns kurz, was Ihre Haut gerade braucht. Wir melden uns mit einem passenden Termin.', form_btn='Termin anfragen',
    kt_ey='Kontakt', kt_h2='Ihr Termin <em>in Hennef.</em>', kt_p='Buchen Sie online, rufen Sie an oder schreiben Sie uns. Wir freuen uns auf Sie.',
    social=[('Instagram', 'https://www.instagram.com/daniela_voigt_kosmetik/')], logo='logo.png', logo_ft='logo_w.png',
    vars=V.format(ink='#1d1d1b', mute='#4f5358', p='#272727', pi='#fff', dk='#1d1d1b', s2='#f1f6fb', fh='"Figtree",system-ui,sans-serif', fb='"Figtree",system-ui,sans-serif', lh=44, ft='#1d1d1b'),
    css=''':root{--hero-ov:linear-gradient(90deg,rgba(20,20,20,.84) 0%,rgba(20,20,20,.62) 38%,rgba(20,20,20,.04) 66%)}.hs h1{font-weight:300;font-size:clamp(44px,6vw,96px);letter-spacing:-.035em}.hs h1 em{color:#fff;font-weight:600}.hs .ey{color:#fff!important}.hs .btn-a{background:#fff;color:#1d1d1b;box-shadow:none}.hs .dots button.on{background:#fff}.hs .sl{top:64px}
.h2{font-weight:300;letter-spacing:-.03em;line-height:1.06;font-size:clamp(34px,4vw,60px)}.h2 em{font-weight:600}.dk .h2 em{color:#fff}.alt{background:#f1f6fb}.sv.dk .lead,.sv.dk p{color:rgba(255,255,255,.86)}
.promo .tag{background:#1d1d1b;color:#fff}.st figure img{aspect-ratio:5/4;object-fit:cover}
.gl .grid{grid-template-columns:1fr 1fr;grid-auto-rows:auto}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:2/1}@media(max-width:820px){.gl .grid{grid-template-columns:1fr}.hs .sl{bottom:auto;height:46svh}.hs{display:block;background:#1d1d1b}.hs .ov{background:linear-gradient(0deg,#1d1d1b calc(100% - 46svh),rgba(29,29,27,0) calc(100% - 46svh + 90px))}.hs .w{padding:calc(46svh + 10px) 0 60px}}''' + PCSS + RUND + FIX + TOP)
S['bot'] = BOT('Josi', 'Ihre Haut-Lotsin', 'Daniela Voigt Kosmetik', S, [
    ['Wie buche ich einen Termin?', 'Direkt im Online-Terminkalender oder telefonisch unter 02242 9461217.'],
    ['Was kostet Microblading?', '379 €, inklusive einer Nachbehandlung nach etwa vier Wochen.'],
    ['Gibt es Gutscheine?', 'Ja, für jede Behandlung, telefonisch oder über die Buchungsübersicht.']],
    ['#winter', '#behandlungen', '#preise', '#kontakt'])
S['img'] = {'logo.png': ('hi/voigt.png', 900, 'alphacrop'), 'logo_w.png': ('hi/voigt_w.png', 900),
    'h1.jpg': (VO + '006', 0), 'h2.jpg': (VO + '009', 0), 'h3.jpg': (VO + '007', 0), 'winter.jpg': (VO + '017', 0),
    'b1.jpg': (VO + '011', 0), 'b2.jpg': (VO + '019', 0), 'b3.jpg': (VO + '023', 0), 'b4.jpg': (VO + '025', 0), 'b5.jpg': (VO + '026', 0), 'b6.jpg': (VO + '024', 0),
    'ueber.jpg': (VO + '012', 0), 'g1.jpg': (VO + '008', 0), 'g2.jpg': (VO + '010', 0)}
S['body'] = b_vo

# ───────────── 5. Kosmetik & Make-Up Maia Grossmann, Osnabrück ─────────────
def b_ma(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '62% 50%', 'h2.jpg': '55% 50%', 'h3.jpg': '45% 50%'}, big='&',
        ubar=[('SOTHYS Paris', 'exklusive Institutskosmetik'), ('MAC Pro Academy', 'Zusatzausbildung Make-up Artist'), ('Westerberg', 'Lieneschweg 8, Osnabrück')],
        ey='Kosmetik & Make-up Maia Grossmann · Osnabrück',
        h1='Gönnen Sie Ihrer Haut <em>das Besondere.</em>',
        sub='Französische Hightech-Pflanzenkosmetik von SOTHYS, moderne apparative Behandlungen und professionelles Make-up. Für jedes Hautbedürfnis ein individuell abgestimmtes Konzept.'))
        + promo('needling', 'needling.jpg', 'Premium-Wirkstoffbehandlung', 'Microneedling <em>für neue Ausstrahlung.</em>',
                'Microneedling aktiviert die natürliche Hautregeneration und regt die Kollagen- und Elastinbildung an. Hochwertige Wirkstoffe unterstützen die Hauterneuerung.',
                ['Mit Polynukleotiden, Hyaluronsäure oder Exosomen', 'Gleicht den Hautton aus und verfeinert die Poren', '75 Minuten für das Gesicht, 190 €', 'Auch als 3er-Paket für 510 €'], 'Beratung anfragen')
        + svc('behandlungen', 'Anwendungen', 'Schönheit <em>hat viele Seiten.</em>', 'Klassische und apparative Kosmetik, Permanent Make-up und Make-up für besondere Momente.', [
            ('Gesichtsbehandlungen', 'Hautbalance, Akne- und Teenager-Behandlung, Hydra Hyaluronic Acid 4 und das Anti-Age-Ritual SECRETS DE SOTHYS.'),
            ('Permanent Make-up', 'Schattierte Augenbrauen, natürlich pigmentiert. Vorab nehmen wir uns Zeit für ein ausführliches Beratungsgespräch.'),
            ('Wimpern und Brauen', 'Lifting mit oder ohne Färben für einen offenen, wachen Blick.'),
            ('Make-up', 'Abend-Make-up, Braut-Make-up mit Probeschminken und Workshops zum Selbstschminken.'),
            ('Mikrodermabrasion', 'Abgestorbene Hautschüppchen werden schonend entfernt, für ein feineres und glatteres Hautbild.'),
            ('Schulungen', 'Professioneller Make-up-Workshop, das Programm gibt es auf Instagram.')], 'alt')
        + gallery('studio', 'Mein Studio', 'Willkommen <em>am Westerberg.</em>', [('g1.jpg', 'a', '50% 50%'), ('g2.jpg', 'b', '50% 50%'), ('g3.jpg', 'c', '50% 50%'), ('g4.jpg', 'd', '50% 50%')])
        + preise('preise', 'Preise', 'Ein Auszug <em>aus meinem Angebot.</em>', 'Jede Behandlung stimme ich auf Ihre Haut ab.', [
            ('Gesicht', [('Hautbalance Gesichtsbehandlung', '60 Minuten, für alle Hauttypen', '89 €'), ('Mikrodermabrasion', '60 Minuten, Hautverfeinerung', '129 €'), ('Hydra Hyaluronic Acid 4', '90 Minuten, intensive Feuchtigkeit', '137 €'), ('SECRETS DE SOTHYS', '90 Minuten, Anti-Age Treatment', '156 €')]),
            ('Blick & Make-up', [('Wimpernlifting', '50 Minuten', '65 €'), ('Augenbrauenlifting', '45 Minuten', '59 €'), ('Braut-Make-up', 'inkl. Wimpern und Probeschminken', '230 €'), ('Schattierte Augenbrauen', 'Permanent Make-up, inkl. Nachbehandlung', '490 €')])],
            'Preise laut maia-kosmetik-makeup.de.', 'alt')
        + story('ueber', 'Über mich', 'Ich begrüße Sie <em>ganz herzlich.</em>', [
            'Ich bin ausgebildete Kosmetikerin, Make-up Artist und PMU Artist. Nach meiner zweijährigen Berufsausbildung und fünf Jahren Berufserfahrung habe ich mich 2017 mit meinem eigenen Kosmetikstudio selbstständig gemacht.',
            'Mit viel Freude und Leidenschaft übe ich meinen Beruf aus und bilde mich regelmäßig weiter, um Ihnen hochwertige und individuelle Behandlungen anbieten zu können.'],
            'ueber.jpg', 'Maia Grossmann', tl=[('2017', 'eigenes Studio in Osnabrück'), ('SOTHYS', 'Kosmetik aus Paris'), ('KRYOLAN', 'professionelles Make-up')])
        + promo('gutschein', 'gutschein.jpg', 'Gutscheine', 'Schenken Sie <em>Erholung vom Alltag.</em>',
                'Die perfekte Geschenkidee: Betrag wählen, Kontaktdaten eintragen, Gutschein ausdrucken und verschenken.',
                ['Online bestellbar', 'Auch im Studio erhältlich', 'Wertgutschein mit freiem Betrag'], 'Gutschein anfragen', 'dkp')
        + contact(s) + footer(s))

S = SITES['ma'] = site(
    slug='maia-grossmann-kosmetik-osnabrueck', firma='Kosmetik & Make-Up Maia Grossmann', web='maia-kosmetik-makeup.de', fonts='r46maia',
    title='Kosmetik & Make-up Maia Grossmann in Osnabrück', desc='Kosmetikstudio Maia Grossmann in Osnabrück: SOTHYS Gesichtsbehandlungen, Microneedling, Permanent Make-up, Wimpernlifting und Braut-Make-up am Westerberg.',
    tel='0541 68544799', tel_i='+4954168544799', mail='Mobil und WhatsApp 0173 2551519', adresse='Lieneschweg 8, 49076 Osnabrück',
    cta='Termin anfragen', nav=[('Microneedling', 'needling'), ('Anwendungen', 'behandlungen'), ('Studio', 'studio'), ('Preise', 'preise'), ('Über mich', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 19:00'), ('Sa', 'nach Vereinbarung')],
    form_opts=['Microneedling', 'Gesichtsbehandlung SOTHYS', 'Permanent Make-up', 'Wimpern / Brauen', 'Make-up / Braut-Make-up', 'Schulung', 'Gutschein'],
    form_h3='Termin anfragen', form_p='Schreiben Sie mir kurz, was Sie sich wünschen. Ich melde mich bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Ich freue mich <em>auf Ihren Besuch.</em>', kt_p='Behandlungen, Produktverkauf und Gutscheine nach telefonischer Absprache, gern auch per WhatsApp.',
    social=[('Instagram', 'https://www.instagram.com/maia.grossmann/')], logo='logo.png', logo_ft='logo_w.png',
    vars=V.format(ink='#1e1d1b', mute='#57504e', p='#846964', pi='#fff', dk='#1e1d1b', s2='#f7f2f0', fh='"EB Garamond",Georgia,serif', fb='"Raleway",system-ui,sans-serif', lh=66, ft='#1e1d1b'),
    css='''body{font-variant-numeric:lining-nums}.h2{font-weight:400;letter-spacing:-.015em;line-height:1.06;font-size:clamp(38px,4.4vw,66px)}.h2 em{font-style:italic}.alt{background:#f7f2f0}.dkp{background:#1e1d1b;color:#fff}.dkp .lead{color:rgba(255,255,255,.88)}.dkp li{color:#fff}.dkp .h2 em{color:#d8bfb9}
.promo .tag{background:#846964;color:#fff}.st figure img{aspect-ratio:1/1;object-fit:cover}''' + GL4 % '4/3' + '.gl .grid{grid-template-columns:1fr 1fr}' + PCSS + RUND + FIX + TOP)
S['css2'] = hzc('#f7f2f0', '#1e1d1b', '#4a4341', '#846964', extra='.hz h1{font-weight:400;font-size:clamp(44px,5vw,84px);line-height:1}.hz h1 em{font-style:italic}')
S['bot'] = BOT('Sophie', 'Ihre Studio-Lotsin', 'Maia Grossmann', S, [
    ['Wann hat das Studio geöffnet?', 'Montag bis Freitag 10 bis 19 Uhr, Samstag nach Vereinbarung. Bitte vorher einen Termin abstimmen.'],
    ['Was kostet Microneedling?', 'Für das Gesicht 190 € (75 Minuten), als 3er-Paket 510 €.'],
    ['Kann ich per WhatsApp anfragen?', 'Ja, unter 0173 2551519.']],
    ['#needling', '#behandlungen', '#preise', '#kontakt'])
S['img'] = {'logo.png': (MA + '008', 0, 'alphacrop'), 'logo_w.png': ('hi/maia_w.png', 0),
    'h1.jpg': (MA + '000', 1900), 'h2.jpg': (MA + '030', 0), 'h3.jpg': (MA + '027', 0), 'needling.jpg': (MA + '036', 0),
    'g1.jpg': (MA + '048', 0), 'g2.jpg': (MA + '040', 0), 'g3.jpg': (MA + '038', 0), 'g4.jpg': (MA + '050', 1200),
    'ueber.jpg': (MA + '085', 0), 'gutschein.jpg': (MA + '025', 0)}
S['body'] = b_ma
