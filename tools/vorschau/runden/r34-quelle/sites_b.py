"""Akquise DM 01.12.2026 · Teil B: JOPPE Exklusive Küchen (Braunschweig), die küche Reinecke (Wolfenbüttel)."""
from common import *
from sites_a import V, DKHD, RUND, RUNDE
SITES = {}

# ───────────── 4. JOPPE Exklusive Küchen, Braunschweig ─────────────
def b_joppe(s):
    return (hd(s, False) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='35',
        ubar=[('Über 35 Jahre', 'Leidenschaft zur Küche'), ('Über 40 Räume', 'Ausstellung am Heinrich-Büssing-Ring'), ('Alles aus einer Hand', 'wir koordinieren Ihre Handwerker')],
        ey='JOPPE Exklusive Küchen · Ihr Küchenstudio in Braunschweig',
        h1='Mit uns wird Ihre Küche <em>etwas ganz Besonderes.</em>',
        sub='Markenküchen von LEICHT, STRASSER, Betonküchen und BURNOUT-Outdoorküchen. Individuell geplant, termingenau geliefert und montiert.'))
        + story('studio', 'Unser Küchenstudio', 'Über 40 Räume <em>unverwechselbare Vielfalt.</em>', [
            'Top-Küchen mit neuesten Materialien und innovativer Technik in einer einmaligen Raumarchitektur. Wir bringen Ideen, Formen, Farben und Materialien in Einklang und nehmen uns Zeit, Licht, Wände und Böden zu einem stimmigen Gesamtkunstwerk zu verbinden.',
            'Markenqualität, Funktionalität und Design stehen bei uns an erster Stelle. Seit über 35 Jahren.'], 'studio.jpg', 'JOPPE Exklusive Küchen, Heinrich-Büssing-Ring 34',
            tl=[('Seit 35+ Jahren', 'in Braunschweig'), ('0 % Finanzierung', 'auf Anfrage'), ('Mo – Sa', 'geöffnet')], cls='dk')
        + promo('traumkueche', 'projekt.jpg', 'Projekt Traumküche', 'Alles aus einer Hand. <em>Wir koordinieren Ihre Handwerker.</em>',
                'Auf Wunsch stimmen wir alle Gewerke für Sie ab, von Malerarbeiten über den Fliesenleger bis zur Elektrik. Sie freuen sich einfach auf Ihre Küche.',
                ['Planung, Lieferung und Montage', 'Koordination aller Handwerker', 'Persönliches Küchenservicepaket'], 'Servicepaket besprechen')
        + scroller('referenzen', 'Kundenküchen aus der Region', 'Geplant von JOPPE. <em>Gelebt bei unseren Kunden.</em>', 'Ein Auszug aus unseren Projekten. Jede Küche individuell geplant und von unserem Team montiert.', [
            ('Insel mit Holzwange', 'r1.jpg', 'Weiß, Eiche und ein flächenbündiges Kochfeld.', '50% 50%'),
            ('Wohnküche mit Tafel', 'r2.jpg', 'Großzügig geplant für die ganze Familie.', '50% 50%'),
            ('Lange Küchenzeile', 'r3.jpg', 'Dunkle Arbeitsplatte, viel Platz zum Kochen.', '50% 50%'),
            ('Offen zum Garten', 'r4.jpg', 'Tageslicht, Theke und Hochschrankwand.', '50% 50%'),
            ('Grifflos in Weiß', 'r5.jpg', 'Ruhige Linien mit Holzakzenten.', '50% 50%'),
            ('Weiß mit Granit', 'r6.jpg', 'Klassisch elegant, mit Essbereich.', '50% 50%')])
        + panels('marken', 'Exklusive Planungsküchen', 'Drinnen wie draußen <em>das Beste.</em>', 'Ein Auszug aus unseren Marken und Welten.', [
            ('LEICHT & STRASSER', 'm1.jpg', 'Markenküchen und edle Steinarbeitsplatten für Ihren Wohnraum.', '50% 50%'),
            ('BURNOUT Kitchen', 'm2.jpg', 'Echte Außenküchen in Schweizer Qualität, für Balkon, Terrasse oder Garten.', '50% 50%'),
            ('Online-Live-Beratung', 'm3.jpg', 'Ihre Küche 3D-fotorealistisch in Echtzeit planen, per Video-Chat oder Telefon.', '50% 40%')], 'alt')
        + contact(s) + footer(s))

S = SITES['joppe'] = site(
    slug='joppe-exklusive-kuechen-braunschweig', firma='JOPPE Exklusive Küchen GmbH', web='joppe.de', fonts='r10daelken', runde=RUNDE,
    title='JOPPE Exklusive Küchen – Ihr Küchenstudio in Braunschweig', desc='JOPPE Exklusive Küchen in Braunschweig: über 35 Jahre, über 40 Ausstellungsräume, LEICHT, STRASSER, BURNOUT Kitchen, Projekt Traumküche aus einer Hand.',
    tel='0531 27314-0', tel_i='+49531273140', mail='info@joppe.de', adresse='Heinrich-Büssing-Ring 34, 38102 Braunschweig', google=(5.0, 64),
    cta='Planungstermin vereinbaren', nav=[('Studio', 'studio'), ('Projekt Traumküche', 'traumkueche'), ('Referenzen', 'referenzen'), ('Marken', 'marken'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 19:00'), ('Sa', '10:00 – 16:00')],
    form_opts=['Neue Küche', 'Projekt Traumküche (Handwerker)', 'BURNOUT Outdoorküche', 'Online-Live-Beratung', 'Sale / Abverkauf', 'Sonstiges'],
    form_h3='Planungstermin vereinbaren', form_p='Kostenlos und unverbindlich. Unsere Küchenexperten melden sich umgehend bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Wir verwirklichen <em>Ihren Küchentraum.</em>', kt_p='Besuchen Sie uns am Heinrich-Büssing-Ring 34 in Braunschweig. Ihr Ansprechpartner: Geschäftsführer Andreas Joppe und Team.',
    social=[('Instagram', 'https://www.instagram.com/joppe_exklusivekuechen/')],
    vars=V.format(ink='#1d1d1d', mute='#5a5a5a', p='#C4161C', pi='#fff', dk='#1d1d1d', s2='#f4f2ee', fh='"Oswald",Impact,sans-serif', fb='"Open Sans",system-ui,sans-serif', lh=58, ft='#141414') + DKHD.format(c='#141414'),
    css='''.h2{font-weight:500;letter-spacing:.005em;line-height:1.08;text-transform:uppercase}.h2 em{font-style:normal;color:#C4161C}.st.dk .h2 em,.dk .h2 em{color:#d9b56a}.alt{background:var(--s2)}.hd .nav a{color:#fff}
.st.dk{background:#1d1d1d;color:#fff}.st.dk .lead{color:rgba(255,255,255,.84)}.st.dk .tl b{color:#d9b56a}.promo .tag{background:#C4161C;color:#fff}''' + RUND)
S['css2'] = '.hz{--hz-bg:#141414;--hz-ink:#fff;--hz-mute:rgba(255,255,255,.84);--hz-stroke:rgba(217,181,106,.35);--hz-line:rgba(255,255,255,.2)}.hz h1{font-weight:500;text-transform:uppercase;font-size:clamp(34px,4.2vw,66px);line-height:1.05}.hz h1 em{color:#d9b56a;font-style:normal}.hz .ey{color:#d9b56a}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-big{color:#d9b56a}'
S['bot'] = BOT('Jule', 'Ihre Küchen-Lotsin', 'JOPPE Exklusive Küchen', S, [
    ['Öffnungszeiten', 'Mo–Fr 10–19 Uhr, Sa 10–16 Uhr.'],
    ['Koordinieren Sie auch Handwerker?', 'Ja, mit „Projekt Traumküche“ stimmen wir auf Wunsch Maler, Fliesenleger und Elektrik für Sie ab.'],
    ['Kann ich online planen?', 'Ja, per Video-Chat oder Telefon, 3D-fotorealistisch in Echtzeit. Telefon: 0531 27314-0.']],
    ['#studio', '#traumkueche', '#referenzen', '#kontakt'])
J = 'joppe/img/'
S['img'] = {'logo.png': (J + 'i002.webp', 0), 'h1.jpg': (J + 'i341.jpg', 0), 'h2.jpg': (J + 'i357.jpg', 0), 'h3.jpg': (J + 'i358.jpg', 0),
    'studio.jpg': (J + 'i041.webp', 0), 'projekt.jpg': (J + 'i405.jpg', 1600),
    'r1.jpg': (J + 'i190.webp', 0), 'r2.jpg': (J + 'i286.jpg', 0), 'r3.jpg': (J + 'i359.jpg', 1400), 'r4.jpg': (J + 'i223.webp', 0), 'r5.jpg': (J + 'i199.webp', 0), 'r6.jpg': (J + 'i285.jpg', 0),
    'm1.jpg': (J + 'i355.jpg', 1400), 'm2.jpg': (J + 'i183.webp', 0), 'm3.jpg': (J + 'i073.webp', 1400)}
S['logo'] = 'logo.png'
S['body'] = b_joppe

# ───────────── 5. die küche Reinecke, Wolfenbüttel ─────────────
def b_reinecke(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='1978',
        ubar=[('Seit 1978', 'Erfahrung in Wolfenbüttel'), ('Eigene Fachleute', 'für Aufmaß und Montage'), ('Küchen-Lifting', 'modernisieren statt neu kaufen')],
        ey='die küche Reinecke · Ihr Küchenstudio in Wolfenbüttel bei Braunschweig',
        h1='… hier kauft <em>man Küchen!</em>',
        sub='Mit Herz, Leidenschaft und Kompetenz begleiten wir Sie bei jedem Schritt zu Ihrer Traumküche. Zufriedene Kunden von Wolfsburg bis Goslar, von Hannover bis Helmstedt.'))
        + spot('film', 'Rundgang durch die Ausstellung', 'Willkommen <em>in der Lindener Straße.</em>', 'Ein Blick in unser Studio: Fronten, Materialien und Geräte zum Anfassen. Kommen Sie vorbei und probieren Sie alles aus.', 'film.mp4', 'film.jpg', 'tr')
        + story('familie', 'Familienunternehmen mit Tradition', 'Seit 1986 <em>in Familienhand.</em>', [
            '1978 als die Küche Brehm KG gegründet, 1986 von Familie Reinecke übernommen. 2013 zogen wir in neue Geschäftsräume und wurden zur GmbH, Geschäftsführerin ist seitdem Nina Reinecke.',
            'Hinter jeder Küche steckt für uns eine neue Herausforderung: eine einzigartige Planung, abgestimmt auf Ihre Wünsche. Wir schaffen nicht nur Küchenmöbel, sondern ein Raumkonzept zum Wohlfühlen.'], 'familie.jpg', 'Familie Reinecke im Studio',
            tl=[('1978', 'Gründung'), ('1986', 'Familie Reinecke'), ('2013', 'neues Studio, GmbH')], cls='dk')
        + svc('service', 'Unser Komplett-Service', 'Von A bis Z, <em>auch nach dem Kauf.</em>', 'Schöne Küchen zu verkaufen, ist uns zu wenig. Wir machen mehr aus Ihrer Küche.', [
            ('Beratung & 3D-Planung', 'Ausführliche Beratung im Studio und eine Planung, die Sie vorab in 3D sehen.'),
            ('Aufmaß & Installationspläne', 'Wir messen bei Ihnen vor Ort und erstellen die Pläne für Ihre Handwerker.'),
            ('Montage durch eigene Fachleute', 'Pünktliche Lieferung und gewissenhafte Montage inklusive Geräteinstallation.'),
            ('Küchenumzug & Erweiterung', 'Bei Änderungen, Erweiterungen, Defekten oder einem Umzug sind wir weiter für Sie da.')], 'alt')
        + promo('lifting', 'lifting.jpg', 'Küchen-Lifting', 'Neue Küche? <em>Oft reicht ein Lifting.</em>',
                'Mit minimalem Aufwand und maximaler Wirkung machen wir Ihre bestehende Küche modern, funktional und schön.',
                ['Arbeitsplatte tauschen', 'Elektrogeräte einzeln kaufen und einbauen lassen', 'Nischenrückwand erneuern'], 'Modernisierung anfragen')
        + scroller('referenzen', 'Unsere Referenzen', 'Küchen, die <em>in der Region</em> zu Hause sind.', 'Ein Auszug aus Kundenküchen, die wir geplant und montiert haben.', [
            ('Wohnküche mit Insel', 'r1.jpg', 'Grifflose Fronten, warmes indirektes Licht.', '50% 50%'),
            ('Hell & klassisch', 'r2.jpg', 'Rahmenfronten, Holzarbeitsplatte, Kochinsel.', '50% 50%'),
            ('Theke mit Barhockern', 'r3.jpg', 'Viel Arbeitsfläche, offen zum Essbereich.', '50% 50%'),
            ('Holz & Weiß', 'r4.jpg', 'Wohnlich geplant für den Alltag.', '50% 50%'),
            ('Dunkel & edel', 'r5.jpg', 'Kontraste mit Holztheke.', '50% 50%'),
            ('Blau mit Licht', 'r6.jpg', 'Mut zur Farbe.', '50% 50%')])
        + reviews(s, ['Kompetenz gepaart mit Freundlichkeit: Neue Küche gekauft, und alles hat so geklappt wie besprochen.',
                      'Der erste Entwurf hat uns noch nicht ganz überzeugt, aber unsere Änderungswünsche wurden unkompliziert umgesetzt. Wir sind sehr zufrieden mit unserer neuen Küche!',
])
        + contact(s) + footer(s))

S = SITES['reinecke'] = site(
    slug='die-kueche-reinecke-wolfenbuettel', firma='Die Küche Reinecke GmbH', web='küchenstudio-wolfenbüttel.de', fonts='r10abeling', runde=RUNDE,
    title='die küche Reinecke – Ihr Küchenstudio in Wolfenbüttel', desc='die küche Reinecke in Wolfenbüttel bei Braunschweig: Küchenstudio seit 1978, Komplett-Service mit eigener Montage, Küchen-Lifting und Musterküchen.',
    tel='05331 77750', tel_i='+49533177750', mail='', adresse='Lindener Str. 7, 38300 Wolfenbüttel', google=(4.9, 41),
    cta='Termin vereinbaren', nav=[('Ausstellung', 'film'), ('Familie', 'familie'), ('Service', 'service'), ('Küchen-Lifting', 'lifting'), ('Referenzen', 'referenzen'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 18:00'), ('Sa', 'nach Terminvereinbarung'), ('Außerhalb', 'Termine nach telefonischer Vereinbarung')],
    form_opts=['Neue Küche', 'Küchen-Lifting', 'Elektrogerät', 'Küchenumzug', 'Kundenservice', 'Sonstiges'],
    form_h3='Beratungsgespräch vereinbaren', form_p='Rufen Sie uns an oder hinterlassen Sie Ihre Nummer. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Einfach Termin vereinbaren, <em>wir sind für Sie da.</em>', kt_p='Sie finden uns in der Lindener Straße 7 in Wolfenbüttel, wenige Minuten von Braunschweig.',
    social=[('Instagram', 'https://www.instagram.com/diekuechereinecke/')], rv_h2='Das sagen <em>unsere Kunden.</em>',
    vars=V.format(ink='#212324', mute='#5c5e60', p='#E3051B', pi='#fff', dk='#363636', s2='#efefef', fh='"Barlow Condensed","Barlow",system-ui,sans-serif', fb='"Barlow",system-ui,sans-serif', lh=64, ft='#212324'),
    css='''.h2{font-weight:700;letter-spacing:-.005em;line-height:1.02;font-size:clamp(34px,4vw,58px)}.h2 em{font-style:normal;color:#E3051B}.st.dk .h2 em{color:#ff6b78}.alt{background:var(--s2)}
.st.dk{background:#363636;color:#fff}.st.dk .lead{color:rgba(255,255,255,.86)}.st.dk .tl b{color:#fff}.promo .tag{background:#E3051B;color:#fff}.st figure img{object-position:50% 35%}''' + RUND)
S['css2'] = '.hz{--hz-bg:#363636;--hz-ink:#fff;--hz-mute:rgba(255,255,255,.86);--hz-stroke:rgba(227,5,27,.4);--hz-line:rgba(255,255,255,.2)}.hz h1{font-weight:700;font-size:clamp(42px,5.2vw,84px);line-height:1}.hz h1 em{color:#ff4d5c;font-style:normal}.hz .ey{color:#d0d0d0}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.sp16{--sp-bg:#efefef;--sp-ink:#212324;--sp-ey:#E3051B}.sp16 .h2 em{color:#E3051B;font-style:normal}'
S['bot'] = BOT('Nele', 'Ihre Küchen-Lotsin', 'die küche Reinecke', S, [
    ['Öffnungszeiten', 'Mo–Fr 10–18 Uhr. Samstag und außerhalb der Öffnungszeiten nach Terminvereinbarung.'],
    ['Muss es eine neue Küche sein?', 'Nicht unbedingt: Beim Küchen-Lifting tauschen wir z. B. Arbeitsplatte, Geräte oder Nischenrückwand.'],
    ['Wer montiert?', 'Unsere eigenen Fachleute, inklusive Geräteinstallation. Telefon: 05331 77750.']],
    ['#film', '#familie', '#lifting', '#kontakt'])
R = 'reinecke/img/'
S['img'] = {'logo.png': (R + 'i001.png', 0), 'h1.jpg': (R + 'i084.jpg', 0), 'h2.jpg': (R + 'i056.png', 0), 'h3.jpg': (R + 'i002.jpg', 0),
    'film.mp4': ('reinecke/film_s.mp4', 0), 'film.jpg': ('reinecke/poster.jpg', 0), 'familie.jpg': (R + 'i055.jpg', 0),
    'lifting.jpg': (R + 'i037.jpg', 0),
    'r1.jpg': (R + 'i099.jpg', 0), 'r2.jpg': (R + 'i112.jpg', 0), 'r3.jpg': (R + 'i098.jpg', 0), 'r4.jpg': (R + 'i108.jpg', 0), 'r5.jpg': (R + 'i144.jpg', 0), 'r6.jpg': (R + 'i147.jpg', 0)}
S['logo'] = 'logo.png'
S['body'] = b_reinecke
