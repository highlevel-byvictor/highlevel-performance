"""Akquise-Agent 18.12.2026 (Freitag, Restaurants/Cafés): 5 Betriebe mit aktivem Instagram und schwacher Website.
Texte, Gerichte, Preise, Bilder und Logos stammen von den Originalseiten bzw. deren Speise- und Getränkekarten.
Keine erfundenen Gerichte, Preise oder Stimmen. Google-Sterne nicht gezeigt (nicht geprüft)."""
from kit_gastro import *
SITES = {}

EM = R + 'elmundo/i/'; MN = R + 'marinic/i/'; RV = R + 'randvoll/i/'; QV = R + 'quovadis/'; SH = R + 'steak/i/'

# ─────────────── 1 · El Mundo, Bremen ───────────────
def b_elmundo(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Multi Ethnic Kitchen', 'Küche aus aller Welt, frisch zubereitet'), True),
                                       ('m2.jpg', ('Schuppen 1', 'Unter Denkmalschutz in der Überseestadt'), False),
                                       ('m3.jpg', ('Restaurant', 'Bis zu 500 Gäste unter Kronleuchtern'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'}, steam={'m1.jpg': '58%'},
        ubar=[('Seit 1991', 'eine Institution in Bremen'), ('800 °C', 'Steaks vom Southbend-Grill'), ('Happy Hour', 'Cocktails bis 19 Uhr 7,– €')],
        ey='El Mundo · Bar & Restaurant · Überseestadt Bremen',
        h1='Kulinarisches <em>aus aller Welt.</em>',
        sub='Kreatives und Köstliches aus Italien, Spanien, Mexiko, Griechenland, den USA und Asien, zu moderaten Preisen. In der großen, offenen Küche wird alles frisch für Sie zubereitet.'))
        + marquee(['Multi Ethnic Kitchen', 'Pasta täglich frisch', 'Angus-Steaks vom 800 °C-Grill', 'Fisch von F. L. Bodes', 'Cocktails & Weine', 'Terrasse an der Wasserkante', 'Clubraum mit Panorama', 'Take Away'], 'wm')
        + angebot('angebote', 'Für Ihren Abend', 'Ein Tisch im El Mundo <em>ist ein kleines Fest.</em>', 'Ob Geburtstag, Hochzeitstag oder einfach Freitagabend: Reservieren Sie Ihren Tisch und lassen Sie sich verwöhnen.', [
            ('a1.jpg', 'Happy Hour', 'Cocktails für 7,00 €', 'Täglich bis 19:00 Uhr gibt es an unserer Bar alle Cocktails für 7,00 Euro und alle alkoholfreien Cocktails für 5,00 Euro.', '50% 50%'),
            ('a2.jpg', '2,50 € p. P.', 'Tischdeko zum Anlass', 'Servietten, Tischläufer, Blumendeko, Teelichtgläser und Streudeko aus Holz, passend zu Geburtstag, Taufe, Jubiläum oder Valentinstag.', '50% 50%'),
            ('a3.jpg', 'Gutscheine', 'Genuss verschenken', 'Restaurant-Gutscheine per E-Mail, SMS oder Post, dazu unser El Mundo Fernweh Wein und der scharfe SLAIT Gin im Onlineshop.', '50% 50%')])
        + cards('kueche', 'Unsere Küche', 'Wer will, <em>reist einmal um die Welt.</em>', 'In unserer umfangreichen Speisekarte findet wirklich jeder sein Lieblingsgericht, und die saisonal wechselnden Angebote bringen immer wieder Überraschungen. Wir verwenden möglichst viele regionale Produkte.', [
            ('c1.jpg', 'Vom Grill', 'Unsere Steaks sind vom Angus-Rind und werden auf dem originalen 800 °C heißen US-Southbend-Grill kross zubereitet.', '50% 50%'),
            ('c2.jpg', 'Pasta & Meer', 'Die Nudeln für unsere Pastagerichte machen wir täglich frisch, unser Fisch kommt von F. L. Bodes.', '40% 50%'),
            ('c3.jpg', 'Asien & Bowls', 'Thailand, Indien und Asien gehören bei uns genauso auf die Karte wie Mexiko und Griechenland.', '50% 50%'),
            ('c4.jpg', 'Die Bar', 'Nationale und internationale Weine, Spirituosen und raffinierte Cocktail-Kreationen, mit Blick in die offene Küche.', '50% 50%')])
        + moment('mo.jpg', 'Das Phänomen El Mundo: Geschäftsleute, Touristen, Bremer und Party People <em>an einem Tisch.</em>', 'El Mundo · Konsul-Smidt-Straße 10a · Bremen', '50% 50%')
        + story('ueber', 'Über uns', 'Seit 1991 <em>eine Bremer Institution.</em>', [
            '1991 in Walle eröffnet, seit 2011 im denkmalgeschützten Schuppen 1 in der Überseestadt: Auf 2.500 Quadratmetern finden bei uns bis zu 500 Gäste Platz, mit großem Gastraum, offener Küche, einladender Bar und riesigen Kronleuchtern.',
            'An Sonnentagen lädt unsere große Terrasse an der Wasserkante zum Genießen ein. 2017 haben wir den Carlsberg Preis in der Kategorie „Bestes Gastronomie Konzept“ gewonnen.'],
            'st.jpg', 'Die Terrasse am Schuppen 1', tl=[('Seit 2011', 'im Schuppen 1, Überseestadt'), ('2017', 'Carlsberg Preis „Bestes Gastronomie Konzept“')])
        + svc('feiern', 'Feiern & Events', 'Kein Anlass zu klein, <em>kaum einer zu groß.</em>', 'Restaurant, Clubraum oder Terrasse: Wir passen jeden Raum Ihrem Anlass an, für bis zu 500 Personen. Schreiben Sie uns an info@elmundo-bremen.de.', [
            ('Clubraum', 'Spektakuläres maritimes Panorama für private und geschäftliche Anlässe von 40 bis 60 Personen, mit Buffet ganz nach Ihren Wünschen.'),
            ('Firmenfeiern', 'Kundenveranstaltung, Präsentation, Tagung oder Weihnachtsfeier. Auch Werder Bremen und das Porsche Zentrum haben schon bei uns gefeiert.'),
            ('Private Feiern', 'Hochzeit, Geburtstag, Konfirmation oder Jubiläum, mit passender Tischdeko für Ihren Anlass.'),
            ('Take Away', 'Ihre Lieblingsgerichte online bestellen, bargeldlos bezahlen und in Relevo-Mehrwegschalen abholen, ohne Pfand.')])
        + gallery('eindruecke', 'Eindrücke', 'Große Halle, <em>warme Atmosphäre.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P1, D1 = '#b8202e', '#1c1416'
S = SITES['elmundo'] = site(
    slug='el-mundo-bremen', firma='El Mundo Bremen', web='elmundo-bremen.de', fonts='r36me', branche='Restaurant & Bar',
    logo='logo.png',
    title='El Mundo Bremen – Multi Ethnic Kitchen, Bar & Events in der Überseestadt', desc='El Mundo Bremen: Restaurant mit Küche aus aller Welt im Schuppen 1 der Überseestadt. Steaks vom 800 °C-Grill, Cocktail-Happy-Hour, Clubraum und Events für bis zu 500 Gäste.',
    tel='0421 38 40 10', tel_i='+49421384010', mail='info@elmundo-bremen.de', adresse='Konsul-Smidt-Straße 10a, 28217 Bremen', google=None,
    nav=[('Angebote', 'angebote'), ('Küche', 'kueche'), ('Über uns', 'ueber'), ('Feiern', 'feiern'), ('Reservieren', 'kontakt')],
    hours=[('Montag', 'Ruhetag'), ('Di – Do', '17:00 – 23:00 Uhr'), ('Freitag', '17:00 – 24:00 Uhr'), ('Samstag', '16:00 – 24:00 Uhr'), ('Sonntag', '12:00 – 22:00 Uhr')],
    form_opts=['2 Personen', '3–4 Personen', '5–10 Personen', 'Feier ab 20 Personen'],
    kt_ey='Reservieren', kt_h2='Wir freuen uns, <em>Sie zu bewirten.</em>', kt_p='Reservieren Sie telefonisch unter 0421 38 40 10, per E-Mail an info@elmundo-bremen.de oder mit dem Formular. Küche: Di–Do bis 22 Uhr, Fr & Sa bis 22:30 Uhr, So bis 21 Uhr.',
    vars=V.format(bg='#f7f2ea', ink='#1c1416', mute='#5c5050', p=P1, dk=D1, s2='#efe3cf', fh='"Barlow Condensed",Impact,sans-serif', fb='"Barlow",system-ui,sans-serif', lh=46),
    css=css_g(P1, D1, KCSS + '.hz h1,.h2{text-transform:uppercase;font-weight:700;letter-spacing:.01em}.h2 em,.hz h1 em{font-style:normal}.kk h3,.gc h3,.ao h3{text-transform:uppercase;font-weight:700}.gm p{text-transform:uppercase}.gm p em{color:#f0c060;font-style:normal}.ft img{background:#fff}'))
S['css2'] = hz('#efe3cf', '#1c1416')
S['bot'] = BOT('Lea', 'Ihr El Mundo Team', 'im El Mundo', [
    ('Wann haben Sie geöffnet?', 'Dienstag bis Donnerstag 17 bis 23 Uhr, Freitag 17 bis 24 Uhr, Samstag 16 bis 24 Uhr, Sonntag 12 bis 22 Uhr. Montag ist Ruhetag.'),
    ('Gibt es eine Happy Hour?', 'Ja, täglich bis 19 Uhr: alle Cocktails für 7,00 Euro, alkoholfreie Cocktails für 5,00 Euro.'),
    ('Kann ich bei Ihnen feiern?', 'Gern, im Clubraum für 40 bis 60 Personen oder bei Events für bis zu 500 Gäste. Schreiben Sie an info@elmundo-bremen.de.')],
    ['#angebote', '#kueche', '#feiern', '#kontakt'])
S['img'] = {'logo.png': (EM + 'd793f037.png', 600, 'alphacrop'),
    'm1.jpg': (EM + '7ed0becf.jpg', 1373), 'm2.jpg': (EM + '843f5662.jpg', 1373), 'm3.jpg': (R + 'x/em_h3.jpg', 1375),
    'a1.jpg': (EM + '615af6f3.jpg', 900, (0.25, 0, 0.85, 1)), 'a2.jpg': (EM + '0fdfe419.jpg', 900, (0.35, 0, 0.95, 1)), 'a3.jpg': (EM + '1df8198f.jpg', 900, (0.3, 0, 0.9, 1)),
    'c1.jpg': (EM + '768e8712.jpg', 900, (0.3, 0, 0.85, 1)), 'c2.jpg': (EM + 'a442e75f.jpg', 900, (0.0, 0, 0.55, 1)), 'c3.jpg': (EM + '7ed0becf.jpg', 900, (0.1, 0, 0.75, 1)), 'c4.jpg': (EM + 'b5e9dce1.jpg', 900, (0.0, 0, 0.6, 1)),
    'mo.jpg': (EM + '95bfc721.jpg', 1375), 'st.jpg': (EM + '434bf3ab.jpg', 850, (0.1, 0, 0.9, 1)),
    'g1.jpg': (EM + 'e0f3cb6a.jpg', 1375, (0.15, 0, 0.85, 1)), 'g2.jpg': (EM + '0d8912f9.jpg', 900, (0.0, 0, 0.5, 1)), 'g3.jpg': (EM + '054bdce0.jpg', 900, (0.0, 0, 0.6, 1)), 'g4.jpg': (EM + '1ea5343e.jpg', 900, (0.3, 0, 0.9, 1)), 'g5.jpg': (EM + '9744ddaa.jpg', 1375)}
S['body'] = b_elmundo
S['social'] = [('Instagram', 'https://www.instagram.com/elmundobremen/'), ('Facebook', 'https://www.facebook.com/ElMundoBremen/')]

# ─────────────── 2 · Café MariNic, Bochum ───────────────
def b_marinic(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Aus dem Kuchenturm', 'Torte und Cappuccino'), False),
                                       ('m2.jpg', ('Hausgebacken', 'Ein kleines Stück vom Glück'), False),
                                       ('m3.jpg', ('Kaffee', 'Latte Macchiato & Co.'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 40%'},
        ubar=[('Mo – Fr', '9:00 – 18:00 Uhr'), ('Samstag', '9:00 – 14:00 Uhr'), ('Mark-Passage', 'mit geschütztem Außenbereich')],
        ey='Café MariNic · Bochum-Weitmar-Mark',
        h1='Die süße Seite <em>des Lebens.</em>',
        sub='Das gemütliche Café in der Mark-Passage: Wunschfrühstück, belegte Brötchen, kleine Speisen und hausgebackene Kuchen. Alles frisch und mit viel Liebe zubereitet.'))
        + marquee(['Wunschfrühstück', 'Selbstgebackene Brötchen', 'Kuchen & Torten', 'Gemüsewaffeln', 'Gulaschsuppe', 'Latte Macchiato', 'Goldene Hafermilch', 'Frischer Ingwertee'], 'wm')
        + angebot('fruehstueck', 'Unser Klassiker', 'Wunschfrühstück, <em>wie Sie es mögen.</em>', 'Sie stellen sich Ihr Frühstück zusammen, wir bringen es liebevoll angerichtet mit unseren selbstgebackenen Brötchen an den Tisch. Nachbestellen ist jederzeit möglich.', [
            ('a1.jpg', '18,50 € p. P.', 'Buffet am Tisch', 'Auswählen, ankreuzen, genießen. Ein Glas Orangensaft zu jedem Wunschfrühstück geht aufs Haus.', '50% 35%'),
            ('a2.jpg', 'ab 4,20 €', 'Kuchen & Torten', 'Kuchen finden Sie in unserem Kuchenturm neben dem Tresen: ein kleines Stück vom Glück aus der fabelhaften Welt der Kuchen.', '50% 50%'),
            ('a3.jpg', 'ab 2,90 €', 'Kaffee & mehr', 'Alle Kaffees gibt es auch entkoffeiniert, mit Hafer- oder laktosefreier Milch, ohne Aufpreis.', '50% 60%')])
        + karte('karte', 'Unsere Karte', 'Frisch gemacht, <em>mit viel Liebe.</em>', 'Ein Auszug aus unserer Speise- und Getränkekarte. Bei Fragen zu Allergenen und Zusatzstoffen hilft Ihnen unser Service gern.', [
            ('Zum Frühstück & Mittag', [('½ belegtes Brötchen', 'immer frisch zubereitet, z. B. mit Frischkäse, Gouda oder rohem Schinken', '2,80'), ('Portion Rührei', 'mit Brötchen', '8,90'), ('Gemüsewaffeln', 'mit Schmand', '8,90'), ('Feta aus dem Ofen', 'mit Gemüse und Zwiebeln', '9,90')]),
            ('Suppen & Eintöpfe', [('Tomatensuppe', 'mit Reiseinlage', '7,90'), ('Linseneintopf', 'mit Fleischeinlage', '8,90'), ('Gulaschsuppe', 'aus eigener Herstellung', '9,90')]),
            ('Kaffee & Warmes', [('Cappuccino', '', '3,90'), ('Latte Macchiato', '', '4,90'), ('Goldene Hafermilch', 'mit Honig', '4,90'), ('Heiße Schokolade', 'auch weiß, mit Sahne + 1,00', '4,50')])],
            note='Alle Preise in Euro inkl. der gesetzlichen MwSt.')
        + story('ueber', 'Über uns', 'Ein Ort zum <em>Abschalten und Pause machen.</em>', [
            'Etwas versteckt in der Mark-Passage liegt unser gemütliches Café mit geschütztem Außenbereich. Hier findet wirklich jeder etwas nach seinem Geschmack: vom täglichen Wunschfrühstück über belegte Brötchen und kleine Speisen bis zu den hausgebackenen Kuchen.',
            'Unser hilfsbereites Team berät Sie gern bei der Auswahl, ob Frischkäse- oder Fruchtaufstrich, ob Kuchen oder Torte. Tische reservieren Sie am einfachsten telefonisch unter 0234 33 86 677.'],
            'st.jpg', 'Café MariNic', tl=[('Inhaberin', 'Nicole Grotthaus'), ('Mark-Passage', 'Markstraße 408, Bochum')])
        + gallery('eindruecke', 'Eindrücke', 'Kaffee, Kuchen <em>und gute Laune.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 40%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%')])
        + contact(s) + footer(s))

P2, D2 = '#c0171e', '#2a1a1a'
S = SITES['marinic'] = site(
    slug='cafe-marinic-bochum', firma='Café MariNic', web='cafe-marinic.de', fonts='chillout', branche='Café',
    logo='logo.png',
    title='Café MariNic – Frühstück, Kuchen & Kaffee in Bochum-Weitmar', desc='Café MariNic in der Mark-Passage Bochum: Wunschfrühstück am Tisch, hausgebackene Kuchen und Torten, Suppen und Kaffeespezialitäten. Mo–Fr 9–18, Sa 9–14 Uhr.',
    tel='0234 33 86 677', tel_i='+492343386677', mail='info@cafe-marinic.de', adresse='Markstraße 408, 44795 Bochum', google=None,
    nav=[('Frühstück', 'fruehstueck'), ('Karte', 'karte'), ('Über uns', 'ueber'), ('Reservieren', 'kontakt')],
    hours=[('Mo – Fr', '9:00 – 18:00 Uhr'), ('Samstag', '9:00 – 14:00 Uhr'), ('So & Feiertag', 'geschlossen')],
    kt_ey='Reservieren', kt_h2='Wir halten Ihnen <em>einen Platz frei.</em>', kt_p='Reservieren Sie telefonisch unter 0234 33 86 677, per E-Mail an info@cafe-marinic.de oder mit dem Formular.',
    vars=V.format(bg='#fbf6f1', ink='#2a1a1a', mute='#665653', p=P2, dk=D2, s2='#f6e4df', fh='"Fraunces",Georgia,serif', fb='"Nunito Sans",system-ui,sans-serif', lh=34),
    css=css_g(P2, D2, KCSS))
S['css2'] = hz('#f6e4df', '#2a1a1a')
S['bot'] = BOT('Nina', 'Ihr MariNic-Team', 'im Café MariNic', [
    ('Wann haben Sie geöffnet?', 'Montag bis Freitag 9 bis 18 Uhr, Samstag 9 bis 14 Uhr. Sonn- und Feiertage geschlossen.'),
    ('Was kostet das Wunschfrühstück?', '18,50 Euro pro Person. Sie kreuzen an, was Sie möchten, wir bringen es an den Tisch. Ein Glas Orangensaft geht aufs Haus.'),
    ('Wie reserviere ich?', 'Am einfachsten telefonisch unter 0234 33 86 677.')],
    ['#fruehstueck', '#karte', '#ueber', '#kontakt'])
S['img'] = {'logo.png': (MN + 'p02.jpg', 400),
    'm1.jpg': (MN + 'p03.jpg', 1024), 'm2.jpg': (MN + 'p05.jpg', 1024), 'm3.jpg': (MN + 'p04.jpg', 900),
    'a1.jpg': (MN + 'p01.jpg', 486), 'a2.jpg': (MN + 'p05.jpg', 900), 'a3.jpg': (MN + 'p04.jpg', 900),
    'st.jpg': (MN + 'p04.jpg', 900),
    'g1.jpg': (MN + 'p03.jpg', 1024), 'g2.jpg': (MN + 'p01.jpg', 486), 'g3.jpg': (MN + 'p05.jpg', 900), 'g4.jpg': (MN + 'p04.jpg', 900)}
S['body'] = b_marinic
S['social'] = [('Instagram', 'https://www.instagram.com/cafemarinic/')]

# ─────────────── 3 · Randvoll – Café & Unverpacktes, Kaarst ───────────────
def b_randvoll(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Unser Café', 'Kaffee aus der Siebträgermaschine'), False),
                                       ('m2.jpg', ('Unverpackt', 'Grammgenau abfüllen, ohne Plastik'), False),
                                       ('m3.jpg', ('Bäckerei Hinkel', 'Frisches Brot jeden Morgen'), False)],
        pos={'m1.jpg': '50% 45%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'},
        ubar=[('Seit 04.10.25', 'am Lindenplatz 1'), ('Refill', 'erste Station in Kaarst'), ('Brot', 'bis 14 Uhr für morgen bestellen')],
        ey='Randvoll · Café & Unverpacktes · Kaarst',
        h1='Café und Unverpackt, <em>unter einem Dach.</em>',
        sub='Ein gemütliches Café mit Kaffeespezialitäten, Kuchen und Frühstück, und ein Laden, in dem ihr plastikfrei, regional und vieles in Bio-Qualität einkauft. Einzigartig im Rhein-Kreis Neuss.'))
        + marquee(['Kaffee & Kuchen', 'Frühstück & Müsli', 'Brot von Bäckerei Hinkel', 'Unverpackt einkaufen', 'Getreidemühle', 'Drogerie ohne Mikroplastik', 'Refill-Station', 'Vegan & laktosefrei'], 'wm')
        + angebot('aktuell', 'Gerade bei uns', 'Kommt rein und <em>findet ein wenig Ruhe.</em>', 'Mehr Raum, mehr Licht und mehr Platz zum Kaffeetrinken: Seit dem Umzug ist unser Café-Bereich deutlich größer geworden.', [
            ('a1.jpg', 'Café', 'Kaffee & Kuchen', 'Täglich verschiedene Kuchen, dazu Kaffee, Cappuccino oder heiße Schokolade. Alle Kaffeespezialitäten auch vegan oder laktosefrei.', '50% 50%'),
            ('a2.jpg', 'Brot', 'Brot für morgen bestellen', 'Jeden Morgen frische Brote und Brötchen der Bäckerei Hinkel aus Düsseldorf. Eure Bestellung nehmen wir bis 14 Uhr für den Folgetag an.', '50% 50%'),
            ('a3.jpg', 'Winterpause', 'Ab 24.12. um 12 Uhr', 'Wir machen Winterpause und sind ab dem 07.01.2027 wieder für euch da. Schöne Weihnachten!', '50% 60%')])
        + steps('So funktioniert’s', 'Unverpackt einkaufen <em>in drei Schritten.</em>', [
            ('Behälter abwiegen', 'Ihr ermittelt das Leergewicht eures Gefäßes an unserer Kundenwaage und notiert es.'),
            ('Produkt abfüllen', 'Gefäß unter den Auslass, aufdrehen und grammgenau so viel nehmen, wie ihr braucht.'),
            ('Inhalt bezahlen', 'Wir wiegen an der Kasse, ziehen den Behälter ab, und ihr zahlt nur den Inhalt.')])
        + cards('sortiment', 'Unser Sortiment', 'Für den täglichen Bedarf, <em>ohne Verpackung.</em>', 'Wir arbeiten mit lokalen Bauernhöfen und Betrieben zusammen. Ohne Behälter da? Mehrwegbehälter gibt es bei uns zu einem kleinen Preis.', [
            ('c1.jpg', 'Nahrungsmittel', 'Reis, Pasta, Hülsenfrüchte, Müslis, Nüsse, Gewürze und Süßigkeiten aus gläsernen Bulk-Bins mit UV-Filter.', '50% 50%'),
            ('c2.jpg', 'Frisches', 'Eier, Butter, Milch, Käse und Quark. Freilandhaltung und Tierwohl liegen uns am Herzen.', '50% 55%'),
            ('c3.jpg', 'Unsere Mühle', 'Getreide und Körner mahlt ihr bei uns direkt zu Mehl und Schrot, in verschiedenen Mahlgraden.', '50% 40%'),
            ('c4.jpg', 'Drogerie', 'Waschmittelkonzentrate, Bambuszahnbürsten, Seifen und Deos, ohne Weichmacher, Mikroplastik oder Palmöl.', '50% 50%')])
        + story('ueber', 'Über uns', 'Zwei Herzensprojekte, <em>ein Team.</em>', [
            'Seit Juni 2021 führt Christiane (Chrissi) Theissen das Randvoll. Sie hat vieles vom Altbewährten erhalten und neue Akzente gesetzt: mehr Produkte aus der Region, vegane Innovationen und ein Café-Bereich, der Schritt für Schritt gewachsen ist.',
            'Hinter der Theke helfen Luan, unser Praktikant, der samstags eine unglaubliche Stütze ist, und Nadine, die gute Fee, die immer zur Stelle ist.'],
            'st.jpg', 'Randvoll am Lindenplatz', tl=[('Seit 2021', 'geführt von Christiane Theissen'), ('Seit 04.10.25', 'im neuen Laden mit Bikepunkt')])
        + gallery('eindruecke', 'Eindrücke', 'Mehr Raum, <em>mehr Licht.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P3, D3 = '#3f6e63', '#1f2a27'
S = SITES['randvoll'] = site(
    slug='randvoll-kaarst', firma='Randvoll – Café & Unverpacktes', web='randvoll-unverpackt.de', fonts='r28bs', branche='Café & Unverpackt-Laden', du=True,
    logo='logo.png',
    title='Randvoll Kaarst – Café & Unverpackt-Laden am Lindenplatz', desc='Randvoll in Kaarst: Café mit Kaffeespezialitäten, Kuchen und Frühstück plus Unverpackt-Laden mit regionalen Produkten, Brot von Bäckerei Hinkel und Refill-Station.',
    tel='02131 294 5225', tel_i='+4921312945225', mail='info@randvoll-unverpackt.de', adresse='Lindenplatz 1, 41564 Kaarst', google=None,
    nav=[('Aktuell', 'aktuell'), ('Sortiment', 'sortiment'), ('Über uns', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('Mo, Di, Do, Fr', '9–14 & 15–18 Uhr'), ('Mittwoch', '9:00 – 14:00 Uhr'), ('Samstag', '9:00 – 14:00 Uhr'), ('Sonntag', 'geschlossen')],
    cta='Brot bestellen', form_lbl='Anliegen', form_opts=['Brot für morgen bestellen', 'Größere Menge anfragen', 'Tisch im Café', 'Sonstige Frage'], form_h3='Schreib uns', form_btn='Anfrage senden',
    form_p='Brotbestellungen bis 14 Uhr für den Folgetag. Größere Mengen, etwa 25 kg Reis für die Familienfeier, besorgen wir dir gern.',
    kt_ey='Kontakt', kt_h2='Wir freuen uns <em>auf euren Besuch.</em>', kt_p='Ruft an unter 02131 294 5225, schreibt an info@randvoll-unverpackt.de oder nutzt das Formular.',
    vars=V.format(bg='#f6f4ef', ink='#1f2a27', mute='#58625f', p=P3, dk=D3, s2='#e3ebe6', fh='"Cormorant Garamond",Georgia,serif', fb='"Montserrat",system-ui,sans-serif', lh=50),
    css=css_g(P3, D3, KCSS + '.hz h1,.h2{font-weight:600}.ft img{background:#fff}'))
S['css2'] = hz('#e3ebe6', '#1f2a27')
S['bot'] = BOT('Chrissi', 'Dein Randvoll-Team', 'im Randvoll', [
    ('Wann habt ihr geöffnet?', 'Mo, Di, Do und Fr 9 bis 14 und 15 bis 18 Uhr, Mittwoch und Samstag 9 bis 14 Uhr. Sonntag geschlossen. Winterpause vom 24.12. (ab 12 Uhr) bis 07.01.2027.'),
    ('Muss ich Behälter mitbringen?', 'Am besten ja. Wenn du spontan vorbeikommst, kannst du Mehrwegbehälter bei uns zu einem kleinen Preis kaufen.'),
    ('Kann ich Brot vorbestellen?', 'Ja, bis 14 Uhr für den Folgetag. Das Brot kommt von der Bäckerei Hinkel aus Düsseldorf.')],
    ['#aktuell', '#sortiment', '#ueber', '#kontakt'])
S['img'] = {'logo.png': (RV + '0fe4e76b.png', 420, 'trim'),
    'm1.jpg': (RV + '8a406df7.jpg', 1400), 'm2.jpg': (RV + '39309ab3.jpg', 1600), 'm3.jpg': (RV + '275d1a25.jpg', 1600),
    'a1.jpg': (RV + 'de53205a.jpg', 1052), 'a2.jpg': (RV + '275d1a25.jpg', 900), 'a3.jpg': (RV + '8ea670ef.jpg', 900),
    'c1.jpg': (RV + '27db8b09.jpg', 900), 'c2.jpg': (RV + '6d1c1384.jpg', 900), 'c3.jpg': (RV + '6f14c800.jpg', 900), 'c4.jpg': (RV + 'acd5894d.jpg', 900),
    'st.jpg': (RV + 'f7d5ff36.jpg', 1000),
    'g1.jpg': (RV + '8ea670ef.jpg', 1400), 'g2.jpg': (RV + '7913d316.jpg', 900), 'g3.jpg': (RV + 'de53205a.jpg', 900), 'g4.jpg': (RV + '5c64c581.jpg', 900), 'g5.jpg': (RV + '39309ab3.jpg', 1400)}
S['body'] = b_randvoll
S['social'] = [('Instagram', 'https://www.instagram.com/randvoll.unverpackt/'), ('Facebook', 'https://facebook.com/randvoll.unverpackt/')]

# ─────────────── 4 · Quo Vadis, Wesel ───────────────
def b_quovadis(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', None, False),
                                       ('m2.jpg', ('Live im Quo Vadis', 'Mathias Schüller, Libellen-Tour'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '60% 40%', 'm3.jpg': '50% 40%'},
        ubar=[('Seit 1985', 'Kult- und Veranstaltungskneipe'), ('Billard · Dart', 'Kicker und mehr'), ('Konzerte', 'Eintritt meist frei')],
        ey='Musik- und Kulturkneipe · Wesel am Rhein',
        h1='Denkwürdige Abende, <em>aufregende Nächte.</em>',
        sub='Seit 1985 bewahren wir unseren Kultcharakter: eine urige, gemütliche Kneipe fernab jeder Systemgastronomie, mit Konzerten, kleinen Events und einem sehr reichhaltigen Getränkeangebot.'))
        + marquee(['Feuerzangenbowle', 'Absinth mit Zeremonie', 'Long Island Ice Tea Night', 'La Trappe Quadrupel', 'Früh Kölsch', 'Konzerte · Eintritt frei', 'Billard · Dart · Kicker', 'Fassbier am Wechselhahn'], 'wm')
        + angebot('events', 'Kommende Events', 'Zwischen den Jahren <em>ist bei uns was los.</em>', 'Unsere nächsten Abende im Quo Vadis. Kommt vorbei und lasst euch überraschen.', [
            ('a1.jpg', '23.12. · 20 Uhr', 'The Nightmare before Christmas', 'Wir servieren Feuerzangenbowle und lassen das Quo Vadis in einem ganz besonderen Licht erstrahlen.', '50% 50%'),
            ('a2.jpg', '24.12. · ab 22 Uhr', 'Alle Jahre wieder …', 'Am Heiligabend haben wir ab 22 Uhr geöffnet. Wir freuen uns auf alte und neue Freunde.', '50% 50%'),
            ('a3.jpg', '25.12. · 20 Uhr', 'Absinthabend', 'Die Rückkehr der grünen Fee: Absinth inklusive Zeremonie für 3,00 €. Am 26.12. folgt die Long Island Ice Tea Night für 7,00 €.', '50% 50%')])
        + karte('karte', 'Getränkekarte', 'Ein sehr reichhaltiges <em>Getränkeangebot.</em>', 'Ein Auszug aus unserer Karte. Beachtet auch unser aktuelles Fassbier am Wechselhahn.', [
            ('Biere', [('Früh Kölsch', '0,4 l', '4,50 €'), ('Erdinger Weizen', '0,5 l', '5,20 €'), ('La Trappe Quadrupel 10 %', '0,33 l', '6,00 €'), ('Guinness', '0,33 l', '4,20 €')]),
            ('Cocktails', [('Mai Tai', 'Bacardi, Bacardi Black, Jamaica Rum, Zitronensaft, Mandelsirup', '8,00 €'), ('Pina Colada', 'Bacardi, Ananassaft, Kokossirup, Sahne', '7,50 €'), ('Cosmopolitan', 'Wodka, Cointreau, Zitronensaft, Cranberrysirup', '6,00 €')]),
            ('Es wird heiß · Snacks', [('Glühwein', '', '3,80 €'), ('Wikinger Met / Kirsch Met', '', '3,50 €'), ('Baguette', 'Thunfisch, Salami oder Kochschinken', '5,00 €'), ('Nachos', 'mit Hot Salsa oder Cheese Salsa, large', '7,50 €')])],
            note='Vegetarische Variationen der Sandwiches und Baguettes sind möglich.', cls='dk')
        + story('ueber', 'Über uns', 'Kult seit 1985, <em>mitten in Wesel.</em>', [
            'Bei uns findet ihr eine urige Umgebung mit einem tollen Miteinander. Ob Billard, Dart, Kicker oder andere Spiele, oder ob ihr in guter Gesellschaft einfach nur ein Bier schlabbern wollt: Der Phantasie sind keine Grenzen gesetzt.',
            'Regelmäßig finden kleine Events und Konzerte bei uns statt, von Liedermacher bis Indierock. Unsere Gäste lieben besonders unser reichhaltiges Getränkeangebot.'],
            'st.jpg', 'Abends im Quo Vadis', tl=[('Inhaberin', 'Melanie Gesthüsen'), ('Friedenstraße 6', '46485 Wesel')])
        + contact(s) + footer(s))

P4, D4 = '#9c7a3c', '#111012'
S = SITES['quovadis'] = site(
    slug='quo-vadis-wesel', firma='Quo Vadis Wesel', web='quo-vadis-wesel.de', fonts='r35el', branche='Musik- und Kulturkneipe', du=True,
    logo='logo.png',
    title='Quo Vadis Wesel – Musik- und Kulturkneipe seit 1985', desc='Quo Vadis in Wesel: Kult- und Veranstaltungskneipe seit 1985 mit Konzerten, Billard, Dart, Kicker, Cocktails und einem sehr reichhaltigen Getränkeangebot.',
    tel='0281 530976', tel_i='+49281530976', mail='', adresse='Friedenstraße 6, 46485 Wesel', google=None,
    nav=[('Events', 'events'), ('Getränke', 'karte'), ('Über uns', 'ueber'), ('Kontakt', 'kontakt')],
    hours=[('23.12.', '20:00 Uhr · Feuerzangenbowle'), ('24.12.', 'ab 22:00 Uhr'), ('25.12.', '20:00 Uhr · Absinthabend'), ('26.12.', '20:00 Uhr · Long Island Ice Tea')],
    cta='Tisch anfragen', form_lbl='Anliegen', form_opts=['Tisch für den Abend', 'Feier im Quo Vadis', 'Band / Konzert anfragen', 'Sonstige Frage'], form_h3='Schreib uns', form_btn='Anfrage senden',
    form_p='Ihr wollt mit eurer Runde kommen, bei uns feiern oder mit eurer Band auftreten? Schreib uns kurz, wir melden uns.',
    kt_ey='Kontakt', kt_h2='Kommt vorbei, <em>wir freuen uns auf euch.</em>', kt_p='Ruft uns an unter 0281 530976 oder schreibt uns über das Formular.',
    vars=V.format(bg='#f4f1ec', ink='#151314', mute='#5d5650', p=P4, dk=D4, s2='#e9e2d6', fh='"Bodoni Moda",Georgia,serif', fb='"Mulish",system-ui,sans-serif', lh=54),
    css=css_g(P4, D4, KCSS + '.hd .logo img{background:#111012;padding:4px 10px}.ft img{background:transparent!important;padding:0!important}.kkx.dk{background:var(--dk);color:#fff}.kkx.dk .h2,.kkx.dk .ey{color:#fff}.kkx.dk .lead,.kkx.dk .note{color:rgba(255,255,255,.75)}.kkx.dk .kk li span{color:#fff}.kkx.dk .kk li small{color:rgba(255,255,255,.65)}.hz .sl>div:first-child img{object-fit:contain;background:#0e0d0e}'))
S['css2'] = hz('#e9e2d6', '#151314')
S['bot'] = BOT('Mel', 'Dein Quo Vadis Team', 'im Quo Vadis', [
    ('Was ist zwischen den Jahren los?', '23.12. Feuerzangenbowle, Heiligabend ab 22 Uhr geöffnet, 25.12. Absinthabend, 26.12. Long Island Ice Tea Night, jeweils ab 20 Uhr.'),
    ('Kann man bei euch spielen?', 'Ja: Billard, Dart, Kicker und andere Spiele.'),
    ('Kostet das Konzert Eintritt?', 'Unsere Konzerte waren zuletzt bei freiem Eintritt. Die Details stehen jeweils beim Event.')],
    ['#events', '#karte', '#ueber', '#kontakt'])
S['img'] = {'logo.png': (QV + 'i/p01.png', 300, 'alphacrop'),
    'm1.jpg': (QV + 'x/hero_logo.jpg', 1600), 'm2.jpg': (QV + 'i/p08.jpg', 1600), 
    'a1.jpg': (QV + 'i/p14.jpg', 450), 'a2.jpg': (QV + 'x/hero_logo.jpg', 900), 'a3.jpg': (QV + 'i/p18.jpg', 873, (0, 0.42, 1, 0.92)),
    'st.jpg': (QV + 'i/p14.jpg', 450)}
S['body'] = b_quovadis
S['social'] = [('Instagram', 'https://www.instagram.com/quo_vadis_wesel/'), ('Facebook', 'https://de-de.facebook.com/quovadis.de')]

# ─────────────── 5 · Das kleine Steakhaus, Köln ───────────────
def b_steak(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Black Angus', 'Vom Holzkohlegrill'), False),
                                       ('m2.jpg', ('Vorspeisen & mehr', 'Zum Teilen für den ganzen Tisch'), False),
                                       ('m3.jpg', ('Das Restaurant', 'Mitten auf der Hohe Straße'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'},
        ubar=[('Täglich', '11:30 – 23:00 Uhr'), ('Mittagskarte', 'Mo – Sa ab 11,30 €'), ('Sonntags', 'Kinder bis 10 essen gratis')],
        ey='Das kleine Steakhaus · Köln · Hohe Straße 73–75',
        h1='Es hat sich <em>gelohnt.</em>',
        sub='Diesen Gedanken soll jeder Gast beim Gehen mitnehmen. Argentinisches Black-Angus-Rind vom Holzkohlegrill, frische Burger und saisonale Gerichte, mit sensationeller Preis-Leistung.'))
        + marquee(['Black Angus Filetsteak', 'Tomahawk Steak ca. 1000 g', 'Surf & Turf', 'Mixed Grill', '„Hennes-Burger“', 'Trüffel Linguine', 'Lammkoteletts', 'Mittagskarte ab 11,30 €'], 'wm')
        + angebot('angebote', 'Unsere Angebote', 'Gute Gründe, <em>heute vorbeizukommen.</em>', 'Ob Mittagspause in der Innenstadt, Familiensonntag oder Geschenk für Steakfans.', [
            ('a1.jpg', 'Mo – Sa', 'Mittagskarte ab 11,30 €', 'Von 11:30 bis 16:30 Uhr, serviert mit Brot. Die Klassiker wie Rumpsteak 180 g gibt es vorab mit gemischtem Salat spezial.', '50% 50%'),
            ('a2.jpg', 'Sonntags', 'Familientag', 'Kinder bis 10 Jahre essen gratis ein Menü aus unserer Juniorkarte, mit Eisschnitte und Überraschung. Gilt für 2 Kinder einer Familie.', '50% 50%'),
            ('a3.jpg', '15 – 150 €', 'Gutscheine', 'Wertgutscheine als PDF per E-Mail, direkt zum Ausdrucken und Verschenken.', '50% 50%')])
        + karte('karte', 'Speisekarte', 'Black Angus <em>aus Argentinien.</em>', 'Ein Auszug aus unserer Karte. Unser Fleisch stammt von Black-Angus-Rindern aus natürlicher Weidehaltung und wird auf dem Holzkohlegrill zubereitet.', [
            ('Steaks', [('Black Angus Filetsteak', '180 g / 250 g / 400 g', 'ab 33,50 €'), ('Black Angus Entrecôte', '250 g / 300 g / 400 g', 'ab 28,70 €'), ('Black Angus Rumpsteak', '200 g / 300 g / 400 g', 'ab 27,50 €'), ('Tomahawk Steak', 'ca. 1000 g, Tagesgemüse, Bratkartoffeln, Trüffelbutter', '93,90 €')]),
            ('Lieblinge unserer Stammgäste', [('Mixed Grill', 'Rindersteak, Hacksteak, Putensteak, Ofenkartoffel, Gemüse, Salat', '29,80 €'), ('Surf & Turf', 'Black Angus Filetsteak mit King Prawns, Kartoffelgratin, Thai-Spargel', '42,30 €'), ('Filetsteak-Teller Béarnaise', '220 g Rindermedaillons, Rosmarinkartoffeln, Tagesgemüse', '38,80 €')]),
            ('Burger & mehr', [('„Hennes-Burger“', '180 g mit Ziegenkäse, Feigenchutney & Curly Fries', '18,20 €'), ('Smash Cheeseburger', '180 g Homemade & Curly Fries', '16,90 €'), ('Trüffel Linguine', 'mit frischem Trüffel und Streifen vom Rinderfilet', '23,90 €')])],
            note='Vegane Gerichte wie Thai Curry oder Buddha Bowl finden Sie ebenfalls auf unserer Karte.')
        + story('ueber', 'Über uns', 'Qualität <em>zu fairen Preisen.</em>', [
            'Des Inhabers Philosophie ist, dass der Gast beim Verlassen des Lokals denkt: „Es hat sich gelohnt!“ Weil bei uns so viele Gäste essen, können wir günstiger einkaufen, und diesen Preisvorteil geben wir konsequent an Sie weiter.',
            'Wir verarbeiten nur Erzeugnisse bester Herkunft. Ob Fleisch, Geflügel oder Fisch, ob Gemüse oder Dessert: Wir wählen unsere Lieferanten sorgfältig aus und achten auf kontrollierte Aufzucht und Produktion.'],
            'st.jpg', 'Im kleinen Steakhaus', tl=[('Inhaber', 'Edi Viskovic'), ('11 Steaks', '65 Gerichte, 360 Tage geöffnet')])
        + cards('eventhaus', 'Eventhaus 73', 'Ein besonderer Anlass <em>verdient eine besondere Location.</em>', 'Hochzeit, Geburtstag, Firmenjubiläum oder Weihnachtsfeier: Im Eventhaus 73 feiern Sie mit bis zu 100 Gästen. Wir laden Sie gern zu einem persönlichen Besichtigungstermin ein.', [
            ('c1.jpg', 'Lange Tafel', 'Ob lange Tafel oder runde Bankett-Tische: Räume und Möbel richten wir nach Ihrem Anlass.', '50% 50%'),
            ('c2.jpg', 'Menüs & Buffets', 'Vom Amuse-Gueule bis zum Digestif, vom Champagner-Empfang bis zum Themen-Buffet.', '50% 50%'),
            ('c3.jpg', 'Dekoration', 'Weiße Tischdecken und Stoffservietten oder Ihre Wunschfarben, mit Kerzen, Menükarten und saisonalen Blumen.', '50% 50%')])
        + gallery('eindruecke', 'Eindrücke', 'Vom Grill <em>auf den Tisch.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P5, D5 = '#a3162b', '#141112'
S = SITES['steak'] = site(
    slug='das-kleine-steakhaus-koeln', firma='Das kleine Steakhaus', web='daskleinesteakhaus.de', fonts='r31no', branche='Steakhaus',
    logo='logo.png',
    title='Das kleine Steakhaus Köln – Black Angus vom Holzkohlegrill, Hohe Straße', desc='Das kleine Steakhaus in Köln: argentinisches Black-Angus-Rind vom Holzkohlegrill, Burger, Mittagskarte ab 11,30 €, Familientag am Sonntag und Eventhaus 73 für bis zu 100 Gäste.',
    tel='0221 25 81 787', tel_i='+492212581787', mail='info@daskleinesteakhaus.com', adresse='Hohe Straße 73–75, 50667 Köln', google=None,
    nav=[('Angebote', 'angebote'), ('Speisekarte', 'karte'), ('Über uns', 'ueber'), ('Eventhaus 73', 'eventhaus'), ('Reservieren', 'kontakt')],
    hours=[('Mo – So', '11:30 – 23:00 Uhr'), ('Mittagskarte', 'Mo – Sa 11:30 – 16:30 Uhr'), ('24. & 25.12.', 'geschlossen')],
    form_opts=['2 Personen', '3–4 Personen', '5–10 Personen', 'Feier im Eventhaus 73'],
    kt_ey='Reservieren', kt_h2='Wir freuen uns <em>auf Ihren Besuch.</em>', kt_p='Reservieren Sie telefonisch unter 0221 25 81 787 oder mit dem Formular. Ihre Reservierung gilt nach unserer Bestätigung.',
    vars=V.format(bg='#f5f1ec', ink='#141112', mute='#5a5150', p=P5, dk=D5, s2='#ece3dc', fh='"Oswald",Impact,sans-serif', fb='"Source Sans 3",system-ui,sans-serif', lh=46),
    css=css_g(P5, D5, KCSS + '.st figure{max-width:430px;justify-self:center}.hd .logo img{background:#141112;padding:6px 10px}.ft img{background:transparent!important;padding:0!important}.hz h1,.h2{text-transform:uppercase;letter-spacing:.01em;font-weight:600}.h2 em,.hz h1 em{font-style:normal}.kk h3,.gc h3,.ao h3{text-transform:uppercase}.gm p{text-transform:uppercase}'))
S['css2'] = hz('#ece3dc', '#141112')
S['bot'] = BOT('Tasso', 'Ihr Steakhaus-Team', 'im kleinen Steakhaus', [
    ('Wann haben Sie geöffnet?', 'Täglich von 11:30 bis 23:00 Uhr. Am 24. und 25. Dezember ist geschlossen.'),
    ('Gibt es einen Mittagstisch?', 'Ja, Montag bis Samstag von 11:30 bis 16:30 Uhr, Gerichte ab 11,30 Euro mit Brot.'),
    ('Kann ich bei Ihnen feiern?', 'Gern, im Eventhaus 73 für bis zu 100 Gäste. Rufen Sie an unter 0221 25 81 787.')],
    ['#angebote', '#karte', '#eventhaus', '#kontakt'])
S['img'] = {'logo.png': (SH + '0789af64.png', 213),
    'm1.jpg': (R + 'x/steak_h1.jpg', 984), 'm2.jpg': (R + 'x/steak_h2.jpg', 984), 'm3.jpg': (R + 'x/steak_h3.jpg', 836),
    'a1.jpg': (SH + '40e60ed8.jpg', 489), 'a2.jpg': (SH + '82054f82.jpg', 489), 'a3.jpg': (SH + '7e0861b1.jpg', 600),
    'st.jpg': (SH + '6e2c8f61.jpg', 415),
    'c1.jpg': (SH + '1dce6ab2.jpg', 415), 'c2.jpg': (SH + '4722097a.jpg', 415), 'c3.jpg': (SH + 'cf8bbf81.jpg', 415),
    'g1.jpg': (SH + 'f4c1792e.jpg', 489), 'g2.jpg': (SH + 'ce3daf51.jpg', 489), 'g3.jpg': (SH + 'f434a815.jpg', 489), 'g4.jpg': (SH + '89d31931.jpg', 489), 'g5.jpg': (SH + 'bae01f4b.jpg', 600)}
S['body'] = b_steak
S['social'] = [('Instagram', 'https://www.instagram.com/daskleinesteakhaus/')]
