"""Akquise-Agent 25.12.2026 (Freitag, Restaurants/Cafés): 5 Betriebe mit aktivem Instagram und schwacher Website.
Texte, Gerichte, Preise, Bilder und Logos stammen von den Originalseiten (Speisekarten, Aushänge, Impressum).
Keine erfundenen Gerichte, Preise oder Stimmen. Google-Sterne nicht gezeigt (nicht geprüft)."""
from kit_gastro import *
SITES = {}
BT = R + 'bauturm/f/'; VR = R + 'vreiheit/f/'; CR = R + 'crystal/f/'; KR = R + 'kristall/f/'; ZG = R + 'zeitgeist/f/'; X = '/home/claude/r53raw/x/'

# ─────────────── 1 · Café Bauturm, Köln ───────────────
def b_bauturm(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Frühstücken im Bauturm', 'Ein Klassiker, egal wann Du den Tag beginnst'), False),
                                       ('m2.jpg', ('Café, Bar & Restaurant', 'Unter den Kronleuchtern an der Aachener Straße'), False),
                                       ('m3.jpg', ('Seit über 35 Jahren', 'Eine Institution im Belgischen Viertel'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'},
        ubar=[('Täglich ab 9 Uhr', 'Frühstück, Lunch, Bar'), ('12,90 €', 'Business-Lunch inkl. Schorle'), ('moxxa.caffè', 'selbst geröstet in Köln')],
        ey='Café im Bauturm · Aachener Straße · Köln',
        h1='Café, Bar, Restaurant <em>& Institution.</em>',
        sub='Vieles Bio, vieles regional, manches exklusiv. Alles mit Köpfchen & Herz. Frühstück wie ein König, mittags der leckere Business-Lunch und abends Kultur, Wein und Bar bis spät.'))
        + marquee(['Frühstück den ganzen Tag', 'Business-Lunch in 15 Minuten', 'Pasta seit 2014 selbst gemacht', 'moxxa.caffè aus eigener Rösterei', 'Gemüse aus der Alexianer Klostergärtnerei', 'Kunst, Konzerte, Lesungen'], 'wm')
        + angebot('angebote', 'Bei uns im Bauturm', 'Drei gute Gründe, <em>heute vorbeizukommen.</em>', 'Ob morgens, mittags oder spät am Abend: Bei uns gibt es immer etwas, das sich lohnt.', [
            ('a1.jpg', 'Täglich', 'Frühstücken wie ein König', 'Frühstücksklassiker, vegane Variationen, Eier-Spezialitäten (natürlich Bio) oder das traditionelle Ankreuz-Frühstück für Individualisten.', '50% 50%'),
            ('a2.jpg', '12,90 €', 'Der Business-Lunch', 'Jede Woche frisch und neu und in 15 Minuten am Tisch: Lunch mit 0,2 l Saftschorle oder Wasser von 12 bis 15 Uhr, immer auch ein veganes Gericht.', '50% 50%'),
            ('a3.jpg', 'Gutscheine', 'Ein feines Geschenk', 'Sie möchten Ihren Lieben ein feines Geschenk machen? Gutscheine gibt es online oder direkt bei uns im Café Bauturm.', '50% 50%')])
        + cards('kueche', 'Unsere Küche', 'In weiter Ferne <em>so nah.</em>', 'Wir gestalten unsere Speisekarte mit Produkten aus der näheren Umgebung, von Lieferanten, die wir bestens kennen. Alle 14 Tage gibt es eine neue Speisekarte.', [
            ('c1.jpg', 'Hausgemachte Pasta', 'Weil man Nudeln nicht ernten kann, machen wir sie seit 2014 selbst: Tagliatelle, Fusilli, Cannelloni und viele mehr.', '50% 50%'),
            ('c2.jpg', 'Brot & Kuchen', 'In unserer Vorbereitungsküche entstehen Kuchen, Torten, Quiches, Brot und Kekse in Handarbeit.', '50% 50%'),
            ('c3.jpg', 'moxxa.caffè', 'Fair gehandelt, aus biologischem Anbau und in unserer eigenen Rösterei auf der Aachener Straße geröstet.', '50% 50%'),
            ('c4.jpg', 'Die Bar', 'Hauswein vom Weingut Claussen-Wintzheimer, Crémant aus dem Elsass, Obstbrände von Metté und hausgemachte Limonaden.', '50% 50%')])
        + moment('mo.jpg', 'Es ging immer um die Freude des Augenblicks, <em>um den Moment des Innehaltens.</em>', 'Café im Bauturm · Aachener Straße 24–26 · Köln', '50% 50%')
        + story('ueber', 'Über uns', 'Entstanden aus Zufall, <em>geblieben aus Liebe.</em>', [
            'Das Café Bauturm entstand aus Zufall, einem Durcheinander von vielen Freunden und einer langen Reihe nächtlicher Gelächter. Aus einem hippen Frühstückscafé mit Ankreuzfrühstück und einer Bar für Künstler und Nachtschwärmer wurde eine Institution an der Aachener Straße.',
            'Über 300 Kunstausstellungen, Happenings und Events, ungezählte Konzerte, Lesungen und Diskussionen haben hier stattgefunden. Beständig, doch immer auf der Suche nach Neuem.'],
            'st.jpg', 'Die Bar im Bauturm', tl=[('Seit 2014', 'Pasta aus eigener Herstellung'), ('Seit 2016', 'eigenes Olivenöl aus der Mani')])
        + svc('kultur', 'Kultur im Bauturm', 'Der Mensch lebt <em>nicht vom Brot allein.</em>', 'Konzerte, Ausstellungen, Lesungen: Im Bauturm ist immer etwas los. Aktuell zu sehen ist die Ausstellung „LOVE, LANGUAGE. Worte machen. Bilder im Kopf.“', [
            ('Ausstellungen', 'Regelmäßig wechselnde Ausstellungen an unseren Wänden, zum Teil von heute namhaften Künstlern.'),
            ('Konzerte & Lesungen', 'Live-Musik, Lesungen und Diskussionen, mitten im Café.'),
            ('Spät geöffnet', 'Montag bis Donnerstag bis 1 Uhr, Freitag und Samstag bis 2 Uhr.'),
            ('Reservierung', 'Reservieren Sie Ihren Tisch telefonisch unter 0221 528984.')])
        + gallery('eindruecke', 'Eindrücke', 'Kronleuchter, Bücherwand, <em>Boulevard.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P1, D1 = '#a3542a', '#1a1512'
S = SITES['bauturm'] = site(
    slug='cafe-bauturm-koeln', firma='Café Bauturm', web='cafe-bauturm.de', fonts='kraemer', branche='Café, Bar & Restaurant',
    logo='logo.png', og_img='img/m1.jpg',
    title='Café Bauturm Köln – Frühstück, Lunch & Bar an der Aachener Straße', desc='Café Bauturm in Köln: Frühstück den ganzen Tag, Business-Lunch für 12,90 €, hausgemachte Pasta, moxxa.caffè aus eigener Rösterei und Kultur bis spät in die Nacht.',
    tel='0221 528984', tel_i='+49221528984', mail='', adresse='Aachener Straße 24–26, 50674 Köln', google=None,
    nav=[('Angebote', 'angebote'), ('Küche', 'kueche'), ('Über uns', 'ueber'), ('Kultur', 'kultur'), ('Reservieren', 'kontakt')],
    hours=[('Mo – Do', '9:00 – 1:00 Uhr'), ('Fr & Sa', '9:00 – 2:00 Uhr'), ('Sonntag', '9:00 – 24:00 Uhr')],
    kt_ey='Reservieren', kt_h2='Wir freuen uns <em>auf Sie.</em>', kt_p='Reservieren Sie telefonisch unter 0221 528984 oder mit dem Formular. Speisen gibt es So–Do 12–22 Uhr, Fr & Sa 12–23 Uhr.',
    vars=V.format(bg='#f6f1ea', ink='#1a1512', mute='#5b524a', p=P1, dk=D1, s2='#ece3d6', fh='"Bodoni Moda",Georgia,serif', fb='"Jost",system-ui,sans-serif', lh=54),
    css=css_g(P1, D1, KCSS + '.ft img{background:transparent;padding:0;filter:invert(1)}'))
S['css2'] = hz('#ece3d6', '#1a1512')
S['bot'] = BOT('Mia', 'Ihr Bauturm-Team', 'im Café Bauturm', [
    ('Wann haben Sie geöffnet?', 'Montag bis Donnerstag 9 bis 1 Uhr, Freitag und Samstag 9 bis 2 Uhr, Sonntag 9 bis 24 Uhr.'),
    ('Was kostet der Business-Lunch?', '12,90 Euro inklusive 0,2 l Saftschorle oder Wasser, von 12 bis 15 Uhr. Einen kleinen Salat gibt es für 5,90 Euro dazu.'),
    ('Kann ich reservieren?', 'Gern, telefonisch unter 0221 528984.')],
    ['#angebote', '#kueche', '#kultur', '#kontakt'])
S['img'] = {'logo.png': (X + 'bt_logo_blk.png', 520, 'alphacrop'),
    'm1.jpg': (BT + '5835b2a5.jpg', 1400), 'm2.jpg': (BT + '4fe9d3ab.jpg', 1400), 'm3.jpg': (BT + '2106a451.jpg', 1400),
    'a1.jpg': (R + 'bauturm/i/5bc6244f.jpg', 900), 'a2.jpg': (BT + '0d4bbe81.jpg', 900), 'a3.jpg': (BT + 'c5ef5b95.jpg', 900),
    'c1.jpg': (BT + 'ac834c0c.jpg', 900), 'c2.jpg': (BT + '8757b95c.jpg', 900), 'c3.jpg': (BT + '9a8e0fba.jpg', 900), 'c4.jpg': (BT + '4c4e1d85.jpg', 900),
    'mo.jpg': (BT + 'c4f0356e.jpg', 1400), 'st.jpg': (BT + '186be782.jpg', 900),
    'g1.jpg': (BT + '1f24f9f3.jpg', 1200), 'g2.jpg': (BT + '54e52663.jpg', 900), 'g3.jpg': (BT + 'b6a21ebd.jpg', 768), 'g4.jpg': (BT + '893a29a5.jpg', 900), 'g5.jpg': (BT + '2063c0e4.jpg', 1181)}
S['body'] = b_bauturm
S['social'] = [('Instagram', 'https://www.instagram.com/cafe_bauturm/')]

# ─────────────── 2 · Café Vreiheit, Köln-Mülheim ───────────────
def b_vreiheit(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Vrühstück für 2', 'Für Vreiheitsliebende · 19,80 €'), False),
                                       ('m2.jpg', ('Hausgemacht', 'Kuchen aus der Vreiheit'), False),
                                       ('m3.jpg', ('Mittagstisch', 'Frisch und saisonal'), True)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 55%', 'm3.jpg': '50% 50%'}, steam={'m3.jpg': '45%'},
        ubar=[('Bio-Qualität', 'beim Vrühstück'), ('Montag', 'bis 22 Uhr geöffnet'), ('Events', 'Live-Musik & Quiz')],
        ey='Vreiheit · Café Bar Restaurant · Köln-Mülheim',
        h1='V wie Vielfalt. <em>V wie Vreiheit.</em>',
        sub='Dein Lieblingsplatz in Köln-Mülheim für Vrühstück, Mittag und Abendstimmung. Komm, wie du bist. Iss, was dir guttut.'))
        + marquee(['Vrühstück in Bio-Qualität', 'Hausgemachte Marmelade', 'Mittagstisch & Wochenkarte', 'Hausgemachte Kuchen', 'Live-Musik & Quiz-Abende', 'Catering'], 'wm')
        + karte('vruehstueck', 'Vrühstück', 'Weil ein guter Tag mit <em>gutem Essen beginnt.</em>', 'Montag bis Freitag ab 9 Uhr, Samstag und Sonntag ab 10 Uhr. Brötchen, Eier, Butter, Käse, Joghurt, Quark und Müsli, alles in Bio-Qualität. Für Veggies und Veganer:innen haben wir natürlich auch was Feines.', [
            ('Klein & fein', [('Vein & Klein', 'Ein Brötchen, hausgemachte Marmelade, Butter und ein hoffentlich perfekt weichgekochtes Ei', '6,50 €'),
                              ('Französisches Frühstück', 'Zwei frisch gebackene Croissants, Butter und zwei hausgemachte Marmeladen', '8,80 €'),
                              ('Overnight Oats', 'Haferflocken in Hafermilch mit Fruchttopping und Pistaziencrunch', '8,90 €'),
                              ('Veganes Röstbrot', 'Hummus, Spinat-Salat, getrocknete Tomaten und Cashewkerne', '9,50 €')]),
            ('Herzhaft & für zwei', [('Smashed Avocado Bread', 'Geröstetes Brot, Avocado, Limette, rote Zwiebeln, Tomaten und Spiegelei', '11,90 €'),
                                     ('Strammer Max', 'Hausgebackenes Brot, Butter, Schinken und 3 Spiegeleier', '11,90 €'),
                                     ('English Breakfast', 'Baked Beans, Spiegelei, Bacon, Würstchen, Toast, gegrilltes Gemüse', '14,90 €'),
                                     ('Frühstück für 2 Vreiheitsliebende', 'Brötchen, hausgebackenes Brot, Croissants, Käse, Schinken, Salami und Rührei', '19,80 €')])],
            note='Auszug aus der aktuellen Karte auf cafe-vreiheit.de.')
        + cards('mehr', 'Mehr als Frühstück', 'Vom Mittag <em>bis zur Abendstimmung.</em>', 'In der Vreiheit kannst du den ganzen Tag ankommen: zum Mittagstisch, auf ein Stück Kuchen oder auf ein Glas Wein am Abend.', [
            ('c1.jpg', 'Mittagstisch', 'Frisch gekocht und saisonal, dazu unsere Wochenkarte mit wechselnden Gerichten.', '50% 50%'),
            ('c2.jpg', 'Kuchen', 'Hausgemachte Kuchen und Torten, dazu Kaffee von moxxa.', '50% 50%'),
            ('c3.jpg', 'Abendstimmung', 'Montags bis 22 Uhr geöffnet, die Küche zaubert bis 21 Uhr. Dazu ein guter Wein.', '50% 50%'),
            ('c4.jpg', 'Catering', 'Die Vreiheit kommt auch zu euch: Catering für eure Feier oder euer Team.', '50% 50%')])
        + moment('mo.jpg', 'Vreiheit ist kein Ort. Vreiheit ist ein Gefühl. <em>Es entsteht dort, wo du du sein darfst.</em>', 'Vreiheit · Wallstraße 91 · Köln-Mülheim', '50% 50%')
        + story('ueber', 'Über uns', 'Ein Raum für <em>ehrliches Miteinander.</em>', [
            'In der Vreiheit beginnt alles mit einem V, nicht aus Zufall, sondern aus Haltung. Das V steht für das Bunte, das Leise, das Unperfekte. Für Unterschiede, die sich begegnen.',
            'Und genau das möchten wir dir servieren: auf dem Teller, im Gespräch, im Moment. An Heiligabend öffnen wir die Vreiheit als Wohnzimmer für alle, die den Abend nicht allein verbringen möchten.'],
            'st.jpg', 'Kuchen aus der Vreiheit', tl=[('Bio', 'beim Vrühstück'), ('Montag', 'bis 22 Uhr geöffnet')])
        + svc('events', 'Events', 'Bei uns ist <em>immer was los.</em>', 'Live-Musik, Quiz-Abende, Kölscher Mitsingabend und Ausstellungen: Die Termine findest du hier und auf Instagram.', [
            ('Live-Musik', 'Regelmäßig donnerstags und samstags, von Singer-Songwriter bis Brasil.'),
            ('Quiz-Abend', 'Rätseln mit Freunden, bitte vorher reservieren.'),
            ('Kölscher Mitsingabend', 'Zusammen singen in der Vreiheit.'),
            ('Ausstellungen', 'Kunst, Fotografie und Tattoo-Art an unseren Wänden und Vitrinentischen.')])
        + gallery('eindruecke', 'Eindrücke', 'Komm vorbei, <em>lass dich überraschen.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P2, D2 = '#8a6a3c', '#1d1a17'
S = SITES['vreiheit'] = site(
    slug='cafe-vreiheit-koeln', firma='Café Vreiheit', web='cafe-vreiheit.de', fonts='lucchese', branche='Café, Bar & Restaurant', du=True,
    logo='logo.png', og_img='img/m1.jpg', cta='Platz reservieren',
    title='Vreiheit Köln-Mülheim – Café, Bar & Restaurant mit Bio-Vrühstück', desc='Vreiheit in Köln-Mülheim: Vrühstück in Bio-Qualität, Mittagstisch, hausgemachte Kuchen, Live-Musik und Quiz-Abende. Wallstraße 91, reserviere unter 0221 9917793.',
    tel='0221 9917793', tel_i='+492219917793', mail='info@cafe-vreiheit.de', adresse='Wallstraße 91, 51063 Köln-Mülheim', google=None,
    nav=[('Vrühstück', 'vruehstueck'), ('Mehr', 'mehr'), ('Über uns', 'ueber'), ('Events', 'events'), ('Reservieren', 'kontakt')],
    hours=[('Montag', '9:00 – 22:00 Uhr'), ('Di – Fr', '9:00 – 18:00 Uhr'), ('Sa, So & Feiertage', '10:00 – 17:00 Uhr')],
    form_h3='Platz reservieren', form_p='Schreib uns Wunschtag, Uhrzeit und Anzahl der Personen. Wir melden uns und bestätigen deine Reservierung.',
    kt_ey='Reservieren', kt_h2='Wir vreuen uns <em>auf euch.</em>', kt_p='Reservierungen und Vorbestellungen gern unter 0221 9917793 oder 0172 5433803. Herbst- und Winteröffnungszeiten, Küche Di–Fr bis 16:30 Uhr.',
    vars=V.format(bg='#f7f3ee', ink='#1d1a17', mute='#5d554c', p=P2, dk=D2, s2='#efe6da', fh='"Cormorant Garamond",Georgia,serif', fb='"Jost",system-ui,sans-serif', lh=50),
    css=css_g(P2, D2, KCSS + '.hz h1,.h2{font-weight:600}'))
S['css2'] = hz('#efe6da', '#1d1a17')
S['bot'] = BOTDU('Vicky', 'Dein Vreiheit-Team', 'der Vreiheit', [
    ('Wann habt ihr geöffnet?', 'Montag 9 bis 22 Uhr, Dienstag bis Freitag 9 bis 18 Uhr, am Wochenende und an Feiertagen 10 bis 17 Uhr.'),
    ('Gibt es veganes Frühstück?', 'Ja, zum Beispiel das vegane Röstbrot mit Hummus für 9,50 Euro oder Overnight Oats.'),
    ('Wie reserviere ich?', 'Ruf uns an unter 0221 9917793 oder 0172 5433803.')],
    ['#vruehstueck', '#mehr', '#events', '#kontakt'])
S['img'] = {'logo.png': (R + 'vreiheit/i/f4451a91.png', 520, 'alphacrop'),
    'm1.jpg': (VR + 'cdf0221a.jpg', 1250), 'm2.jpg': (VR + '93111bee.jpg', 1250), 'm3.jpg': (VR + '45204dbb.jpg', 1250),
    'c1.jpg': (VR + '04c68b66.jpg', 900), 'c2.jpg': (VR + '50aa681f.jpg', 900), 'c3.jpg': (VR + '507af283.jpg', 900), 'c4.jpg': (VR + 'e1153d70.jpg', 600),
    'mo.jpg': (VR + 'a25430ab.jpg', 1250), 'st.jpg': (VR + '922c31b7.jpg', 600),
    'g1.jpg': (VR + 'ee70b9e4.jpg', 1250), 'g2.jpg': (VR + 'fd2e55a5.jpg', 465), 'g3.jpg': (VR + 'a9bf2e02.jpg', 900), 'g4.jpg': (VR + '6ec833ec.jpg', 900), 'g5.jpg': (VR + '45204dbb.jpg', 1250)}
S['body'] = b_vreiheit
S['social'] = [('Instagram', 'https://www.instagram.com/cafe_vreiheit/')]

# ─────────────── 3 · Cafe Crystal, Mönchengladbach-Rheydt ───────────────
def b_crystal(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Frühstücksbuffet', 'Deutsche und türkische Küche'), False),
                                       ('m2.jpg', ('Offene Küche', 'Frisch vor Ihren Augen zubereitet'), True),
                                       ('m3.jpg', ('Abendbuffet', 'Fr, Sa & So · 17–22 Uhr'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'}, steam={'m2.jpg': '50%'},
        ubar=[('15,90 €', 'Frühstücksbuffet Mo–Fr'), ('25,00 €', 'Abendbuffet Fr–So'), ('Inklusive', 'Kaffee & türkischer Tee')],
        ey='Cafe Crystal · Offenes Buffet · Mönchengladbach-Rheydt',
        h1='Liebe geht <em>durch den Magen.</em>',
        sub='Genießen Sie unser reichhaltiges Buffet mit warmen und kalten Köstlichkeiten aus der deutschen und türkischen Küche. Ein Frühstück mit der Familie, brunchen mit den Freundinnen oder ein türkisches Abendbuffet am Wochenende.'))
        + video('film', 'Einblick', 'Ein Morgen <em>im Cafe Crystal.</em>', 'So sieht es bei uns aus, wenn das Frühstücks- und Brunchbuffet aufgebaut ist.', 'film.mp4', 'film.jpg')
        + karte('preise', 'Unsere Buffets', 'So viel Sie möchten, <em>zum festen Preis.</em>', 'In unserem Buffet-Angebot sind Kaffee, türkischer Tee und verschiedene Getränke enthalten. Damit alle Gäste bei uns essen können, reservieren wir Tische für zwei Stunden.', [
            ('Frühstücks- & Brunchbuffet', [('Montag bis Freitag', '08:00 – 15:00 Uhr · pro Person', '15,90 €'), ('Samstag, Sonntag & Feiertage', '09:00 – 15:00 Uhr · pro Person', '17,90 €'),
                                            ('Kinder 7–11 Jahre', 'am Wochenende und an Feiertagen', '15,90 €'), ('Kinder 4–6 Jahre', '', '7,90 €')]),
            ('Türkisches Abendbuffet', [('Freitag, Samstag & Sonntag', '17:00 – 22:00 Uhr · pro Person', '25,00 €'), ('Sarma, Dolma & Mezze', 'dazu warme Speisen', ''), ('Vegetarisch', 'jede Menge vegetarische Angebote', '')])])
        + cards('buffet', 'Unser Buffet', 'Für jeden Geschmack <em>etwas dabei.</em>', 'Die Frische unserer Speisen ist uns sehr wichtig. Deshalb ist unsere Küche offen: Schauen Sie gern zu, wie Ihr frisches Rührei zubereitet wird.', [
            ('c1.jpg', 'Kalte Köstlichkeiten', 'Salate, Käse, Oliven, Gemüse und Aufstriche, täglich frisch angerichtet.', '50% 50%'),
            ('c2.jpg', 'Warme Speisen', 'Aus der offenen Küche, frisch und heiß direkt ans Buffet.', '50% 50%'),
            ('c3.jpg', 'Süßes', 'Gebäck und Süßes für den perfekten Abschluss.', '50% 50%'),
            ('c4.jpg', 'Türkischer Tee', 'Traditionell im tulpenförmigen Glas: Seinen Gästen Tee zu reichen, ist fester Bestandteil der türkischen Gastfreundschaft.', '50% 50%')])
        + moment('mo.jpg', 'Jeden Gast als Stammgast gewinnen <em>und mit Namen begrüßen.</em>', 'Cafe Crystal · Bahnhofstraße 26–28 · Rheydt', '50% 50%')
        + story('ueber', 'Über uns', 'Ein kleines, aber <em>feines Familienunternehmen.</em>', [
            'Wir lieben, was wir tun, und wir tun es mit Leidenschaft. Jeden Kunden als Stammkunden zu gewinnen und ihn am besten mit Namen begrüßen zu können, das ist unser Ziel.',
            'Ein Frühstück mit der Familie, brunchen mit den Freundinnen, ein Geschäftsessen in lockerer Atmosphäre oder ein türkisches Abendbuffet am Wochenende: Bei uns finden Sie immer das Besondere.'],
            'st.jpg', 'Cafe Crystal in Rheydt', tl=[('Mo – Fr', 'ab 8 Uhr Frühstücksbuffet'), ('Fr – So', 'Abendbuffet ab 17 Uhr')])
        + gallery('eindruecke', 'Eindrücke', 'Kronleuchter, Buffet, <em>Gastfreundschaft.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P3, D3 = '#b3142c', '#1b1416'
S = SITES['crystal'] = site(
    slug='cafe-crystal-moenchengladbach', firma='Cafe Crystal', web='cafe-crystal.de', fonts='r12albers', branche='Café mit Frühstücks- und Abendbuffet',
    logo='logo.png', og_img='img/m1.jpg',
    title='Cafe Crystal Mönchengladbach – Frühstücks- & Abendbuffet in Rheydt', desc='Cafe Crystal in Rheydt: Frühstücks- und Brunchbuffet mit deutscher und türkischer Küche ab 15,90 €, türkisches Abendbuffet Fr–So für 25 €. Reservierung unter 02166 1449998.',
    tel='02166 1449998', tel_i='+4921661449998', mail='info@cafe-crystal.de', adresse='Bahnhofstraße 26–28, 41236 Mönchengladbach', google=None,
    nav=[('Film', 'film'), ('Preise', 'preise'), ('Buffet', 'buffet'), ('Über uns', 'ueber'), ('Reservieren', 'kontakt')],
    hours=[('Mo – Fr', '8:00 – 15:00 Uhr'), ('Sa, So & Feiertage', '9:00 – 15:00 Uhr'), ('Abendbuffet Fr – So', '17:00 – 22:00 Uhr')],
    form_opts=['2 Personen', '3–4 Personen', '5–8 Personen', 'Größere Gruppe'],
    kt_ey='Reservieren', kt_h2='Wir freuen uns <em>auf Sie!</em>', kt_p='Reservierungen nehmen wir telefonisch unter 02166 1449998 entgegen. Tische reservieren wir für zwei Stunden, damit alle Gäste bei uns essen können.',
    vars=V.format(bg='#faf6f4', ink='#1b1416', mute='#5e5254', p=P3, dk=D3, s2='#f2e6e4', fh='"DM Serif Display",Georgia,serif', fb='"Nunito Sans",system-ui,sans-serif', lh=40),
    css=css_g(P3, D3, KCSS))
S['css2'] = hz('#f2e6e4', '#1b1416')
S['bot'] = BOT('Elif', 'Ihr Crystal-Team', 'im Cafe Crystal', [
    ('Was kostet das Frühstücksbuffet?', 'Montag bis Freitag 15,90 Euro pro Person, am Wochenende und an Feiertagen 17,90 Euro. Kaffee und türkischer Tee sind inklusive.'),
    ('Wann gibt es das Abendbuffet?', 'Freitag, Samstag und Sonntag von 17 bis 22 Uhr für 25 Euro pro Person, mit Sarma, Dolma, Mezze und warmen Speisen.'),
    ('Wie reserviere ich?', 'Reservierungen nehmen wir telefonisch unter 02166 1449998 entgegen.')],
    ['#film', '#preise', '#buffet', '#kontakt'])
S['img'] = {'logo.png': (X + 'cr_logo_dk.png', 700, 'alphacrop'),
    'm1.jpg': (CR + 'a5d0811e.jpg', 1500), 'm2.jpg': (CR + 'adee164a.jpg', 1500), 'm3.jpg': (CR + '8ffe2520.jpg', 1440),
    'film.mp4': (X + 'cr_video.mp4', None), 'film.jpg': (X + 'cr_poster.jpg', 1280),
    'c1.jpg': (CR + '55c60dee.jpg', 900), 'c2.jpg': (CR + '01f5baf9.jpg', 768), 'c3.jpg': (CR + 'b072f9d3.jpg', 900), 'c4.jpg': (CR + '89f5d407.jpg', 900),
    'mo.jpg': (CR + '5b913e36.jpg', 1500), 'st.jpg': (CR + '9d143aa2.jpg', 900),
    'g1.jpg': (CR + '22b6bc5e.jpg', 1400), 'g2.jpg': (CR + '47cb9e2c.jpg', 900), 'g3.jpg': (CR + '5e3ad81b.jpg', 900), 'g4.jpg': (CR + '2bf162ac.jpg', 900), 'g5.jpg': (CR + '4c9dde3b.jpg', 1440)}
S['body'] = b_crystal
S['social'] = [('Instagram', 'https://www.instagram.com/cafecrystalmg/')]

# ─────────────── 4 · Kristall Café & Lounge, Recklinghausen ───────────────
def b_kristall(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Ihre Feier im Kristall', 'Geburtstag, Taufe, Hochzeit'), False),
                                       ('m2.jpg', ('Hauseigene Konditorei', 'Ihre ganz persönliche Torte'), False),
                                       ('m3.jpg', ('Kristall Café', 'Das gemütliche Café in Recklinghausen'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 40%', 'm3.jpg': '50% 50%'},
        ubar=[('Seit 2007', 'Café & Feierlocation'), ('Ab 19 Uhr', 'Räume für Ihre Feier'), ('Handgemacht', 'alle Kuchen & Torten')],
        ey='Kristall Café & Lounge · Recklinghausen',
        h1='Zusammen feiern. <em>Für immer erinnern.</em>',
        sub='Ob Geburtstag, Taufe, Kommunion, Konfirmation, Firmenfeier oder die Königsdisziplin, Ihre Hochzeit: Bei uns wird es zu Ihrer ganz persönlichen Feier, mit Menü oder Buffet und der Torte aus unserer Konditorei.'))
        + marquee(['Hochzeitstorten', 'Motivtorten', 'Cupcakes & Cake Pops', 'Feiern ab 19 Uhr', 'Frühstück à la carte', 'Kuchen aus eigener Konditorei'], 'wm')
        + angebot('feiern', 'Feiern & Events', 'Ein Stück Glück. <em>Nur für euch.</em>', 'Mit ein paar ersten Angaben lernen wir eure Feieridee kennen. Danach rufen wir euch an und vereinbaren ein persönliches Gespräch bei uns im Café.', [
            ('a1.jpg', 'Hochzeit', 'Ihr schönster Tag', 'Menü oder Buffet, Dekoration und Tischordnung nach Ihren Wünschen. Sie können sich bei uns sogar trauen lassen und anschließend die Party steigen lassen.', '50% 50%'),
            ('a2.jpg', 'Familienfeste', 'Taufe, Kommunion, Geburtstag', 'Individuell auf Sie zugeschnitten: das Essen in Menü- oder Buffet-Form und Ihre ganz persönliche Torte zum Anlass.', '50% 50%'),
            ('a3.jpg', 'Ab 19 Uhr', 'Nacht- & Eventfeiern', 'Ein runder Geburtstag, ein fröhlicher Teamabend oder einfach ein Fest mit euren Lieblingsmenschen. Ab 19 Uhr gehören unsere Räume euch.', '50% 50%')])
        + cards('torten', 'Unsere Konditorei', 'Der Phantasie sind <em>keine Grenzen gesetzt.</em>', 'Unsere hauseigene Konditorei fertigt alle Kuchen und Torten von Hand. Für Ihre Hochzeitstorte treffen wir uns immer persönlich bei uns im Café. Wir liefern sie auch gern zu Ihrer Location.', [
            ('c1.jpg', 'Hochzeitstorten', 'Drip Cake, Naked Cake, Vintage, Herzform oder elegant: Wir zaubern Ihre Torte nach Ihren Wünschen.', '50% 40%'),
            ('c2.jpg', 'Motivtorten', 'Für Baby, Taufe, Einschulung, Geburtstag und Kindergeburtstag.', '50% 50%'),
            ('c3.jpg', 'Cupcakes & Cake Pops', 'Kleine Köstlichkeiten für Ihr Buffet oder den Sweet Table.', '50% 50%'),
            ('c4.jpg', 'Gastgeschenke', 'Handgefertigte Pralinen oder Kekse, mit Prägung und in Ihrem Wunschdekor.', '50% 50%')])
        + karte('fruehstueck', 'Frühstück', 'Ihr leibliches Wohl <em>liegt uns am Herzen.</em>', 'Verschiedene Frühstücke à la carte, Buffets auf Wunsch. Eine Auswahl aus unserer Karte:', [
            ('Klein & süß', [('Kleines Linzer Süßes', '1 Tasse Kaffee oder 1 Glas Tee, 1 Brötchen, Konfitüre und Honig oder Nutella und Rübenkraut', ''),
                             ('Süße Salzburger Verführung', '1 Tasse Cafe con Leche, 1 Croissant, Honig, Konfitüre, Nutella oder Rübenkraut', ''),
                             ('Kleines Gesundes', '1 Glas Tee, 1 dunkles Brötchen, Honig oder Konfitüre, dazu 1 kleiner Obstsalat', '')]),
            ('Für Genießer', [('English Breakfast', '1 Tasse Kaffee oder Tee, gebratener Speck, 3 Spiegeleier, 2 Toast', ''),
                              ('Schlemmer Frühstück für Genießer', 'Brötchen, Croissant, Ei, Käse, Wurst, Schinken, Leberwurst und Saft', ''),
                              ('Prosecco Frühstück für zwei', 'mit je 1 Glas Prosecco, Saft, Brötchen, Croissant, Käse, Wurst und Rührei', '')])],
            note='Preise auf Anfrage im Café, Auszug aus der Karte auf kristall-cafe.de.')
        + moment('mo.jpg', 'Anstoßen, lachen und den Abend <em>mit euren Lieblingsmenschen genießen.</em>', 'Kristall Café & Lounge · Kärntener Straße 30 · Recklinghausen', '50% 50%')
        + story('ueber', 'Über uns', 'Individualität <em>und Exklusivität.</em>', [
            'Das Kristall Café ist im Jahr 2007 erbaut worden. Seitdem bieten wir Individualität und Exklusivität für Ihre Feiern, vom Kindergeburtstag bis zur Hochzeit.',
            'Bei uns haben Sie freie Wahl, auch bei der Gestaltung der Tischordnung. Rufen Sie uns einfach an, um einen Termin zu vereinbaren. Wir beraten Sie gern und freuen uns auf Ihr Kommen.'],
            'st.jpg', 'Unsere Terrasse', tl=[('2007', 'erbaut'), ('Mi – So', '9:30 bis 18 Uhr geöffnet')])
        + gallery('eindruecke', 'Galerie', 'Torten, Tafeln, <em>Herzensmomente.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 40%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P4, D4 = '#b8406f', '#2a1f25'
S = SITES['kristall'] = site(
    slug='kristall-cafe-recklinghausen', firma='Kristall Café & Lounge', web='kristall-cafe.de', fonts='lilli', branche='Café, Konditorei & Feierlocation',
    logo='logo.png', og_img='img/m1.jpg', cta='Feier anfragen', form_h3='Feier oder Torte anfragen', form_btn='Anfrage senden', form_lbl='Anlass',
    form_opts=['Geburtstag', 'Hochzeit / Hochzeitstorte', 'Taufe, Kommunion, Konfirmation', 'Firmenfeier / Teamabend', 'Wunschtorte', 'Tisch im Café'],
    form_p='Nennen Sie uns Anlass, Wunschdatum und ungefähre Gästezahl. Wir rufen Sie an und vereinbaren ein persönliches Gespräch bei uns im Café.',
    title='Kristall Café & Lounge Recklinghausen – Feiern, Hochzeiten & Torten', desc='Kristall Café & Lounge in Recklinghausen: Feierlocation für Hochzeit, Taufe und Geburtstag, Hochzeits- und Motivtorten aus eigener Konditorei, Frühstück à la carte.',
    tel='02361 3038808', tel_i='+4923613038808', mail='info@kristall-cafe.de', adresse='Kärntener Straße 30, 45659 Recklinghausen', google=None,
    nav=[('Feiern', 'feiern'), ('Torten', 'torten'), ('Frühstück', 'fruehstueck'), ('Über uns', 'ueber'), ('Anfragen', 'kontakt')],
    hours=[('Mo & Di', 'geschlossen (für Feiern geöffnet)'), ('Mi – So', '9:30 – 18:00 Uhr'), ('Feiertags', '10:00 – 18:00 Uhr'), ('Ab 19 Uhr', 'Räume für Ihre Feier')],
    kt_ey='Kontakt', kt_h2='Wir freuen uns <em>auf Ihre Idee.</em>', kt_p='Rufen Sie uns an unter 02361 3038808, schreiben Sie per WhatsApp an 0159 01571422 oder nutzen Sie das Formular.',
    vars=V.format(bg='#fbf6f7', ink='#2a1f25', mute='#64565d', p=P4, dk=D4, s2='#f4e6ea', fh='"Playfair Display",Georgia,serif', fb='"Montserrat",system-ui,sans-serif', lh=56),
    css=css_g(P4, D4, KCSS))
S['css2'] = hz('#f4e6ea', '#2a1f25')
S['bot'] = BOT('Lena', 'Ihr Kristall-Team', 'im Kristall Café', [
    ('Kann ich bei Ihnen feiern?', 'Gern! Ab 19 Uhr und für geschlossene Gesellschaften auch montags und dienstags. Wir lernen Ihre Idee in einem persönlichen Gespräch kennen.'),
    ('Machen Sie Hochzeitstorten?', 'Ja, unsere Konditorei fertigt Ihre Torte nach Ihren Wünschen und liefert sie auch zu Ihrer Location.'),
    ('Wann haben Sie geöffnet?', 'Mittwoch bis Sonntag 9:30 bis 18 Uhr, feiertags 10 bis 18 Uhr.')],
    ['#feiern', '#torten', '#fruehstueck', '#kontakt'])
S['img'] = {'logo.png': (X + 'kr_logo.png', 520, 'trimalpha'),
    'm1.jpg': (KR + '90d4c431.jpg', 1500), 'm2.jpg': (KR + '2e717dc3.jpg', 1400), 'm3.jpg': (X + 'kr_head.jpg', 1500),
    'a1.jpg': (KR + '67f71536.jpg', 900), 'a2.jpg': (KR + '63cb94d5.jpg', 900), 'a3.jpg': (KR + '78e9594c.jpg', 900),
    'c1.jpg': (KR + '399a888c.jpg', 900), 'c2.jpg': (KR + '1a51ad00.jpg', 900), 'c3.jpg': (KR + '3f82245c.jpg', 900), 'c4.jpg': (KR + '8b8e7f86.jpg', 900),
    'mo.jpg': (KR + '67f71536.jpg', 1500), 'st.jpg': (KR + '4169eacf.jpg', 800),
    'g1.jpg': (KR + '24d64fbe.jpg', 1200), 'g2.jpg': (KR + '3b58a9f1.jpg', 732), 'g3.jpg': (KR + '1fbff3b7.jpg', 900), 'g4.jpg': (KR + '3a28abc0.jpg', 900), 'g5.jpg': (KR + '886da710.jpg', 1400)}
S['body'] = b_kristall
S['social'] = [('Instagram', 'https://www.instagram.com/kristallcafelounge/')]

# ─────────────── 5 · Café Zeitgeist, Lüneburg ───────────────
def b_zeitgeist(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Ihr Wohlfühl-Café', 'In der Heiligengeiststraße'), False),
                                       ('m2.jpg', ('La Marzocco & Mr. Hoban´s', 'Besonderer Kaffee in Lüneburg'), False),
                                       ('m3.jpg', ('Frühstück den ganzen Tag', 'Süß, herzhaft und vegan'), False)],
        pos={'m1.jpg': '50% 60%', 'm2.jpg': '50% 45%', 'm3.jpg': '50% 50%'},
        ubar=[('Inhabergeführt', 'alles frisch & mit Liebe'), ('48 Sitzplätze', 'auch für Ihre Feier'), ('Gutscheine', 'online bestellen')],
        ey='Café Zeitgeist · Heiligengeiststraße 36 · Lüneburg',
        h1='Wohlfühlen, genießen <em>und entspannen.</em>',
        sub='Wir vom Café Zeitgeist, einem kleinen inhabergeführten Café, laden Sie herzlich ein, innezuhalten und in entspannter Atmosphäre zu genießen. Wir bereiten alles frisch und mit Liebe für Sie zu.'))
        + marquee(['Frühstück den ganzen Tag', 'Hausgemachte Kuchen & Torten', 'Quarkgeister', 'Frische Nusscreme', 'Barista-Kurse', 'Catering & Graze-Boxen'], 'wm')
        + angebot('angebote', 'Für Sie & Ihre Lieben', 'Ein Stück (Café) Zeitgeist <em>für jeden Anlass.</em>', 'Im Café, zum Mitnehmen oder für Ihre Veranstaltung: Das bieten wir Ihnen an.', [
            ('a1.jpg', 'Gutscheine', 'Wohlfühlzeit verschenken', 'Ein Gutschein aus dem Café Zeitgeist, online bestellt, als PDF per E-Mail oder per Post zugeschickt.', '50% 60%'),
            ('a2.jpg', 'Seminare', 'Barista-Einsteiger-Kurs', 'Ihr Milchschaum sieht eher nach Wölkchen als nach Herz aus? An unserer Siebträgermaschine zeigen wir Ihnen, wie es geht.', '50% 12%'),
            ('a3.jpg', 'Catering', 'Fingerfood & Graze-Boxen', 'Frühstücksboxen, Foodboxen und Graze-Boxen für Büro, Home Office oder Ihre Feier, im Onlineshop vorbestellen.', '50% 50%')])
        + cards('angebot', 'Unser Angebot', 'Frisch, regional <em>und mit Liebe gemacht.</em>', 'Aus Überzeugung verzichten wir auf Zusätze und verwenden ausschließlich frische, regionale und vorzugsweise saisonale Zutaten.', [
            ('c1.jpg', 'Frühstück', 'Mit Brötchen der Landbäckerei Oetzmann, hausgemachter Marmelade, Wurst der Landschlachterei Isermann und italienischem Käse.', '50% 50%'),
            ('c2.jpg', 'Kuchen & Torten', 'Täglich frisch aus der eigenen Backstube, teilweise nach überlieferten Rezepten.', '50% 50%'),
            ('c3.jpg', 'Kaffee', 'Von Mr. Hoban´s Coffee Roastery aus Wedel, mit Frischmilch vom Hof Weitenfeld, zubereitet auf einer La Marzocco.', '50% 50%'),
            ('c4.jpg', 'Snacks & Salat', 'Zeitgeist-Panini und unser Powersalat: vitaminreich, fruchtig, herzhaft und vital.', '50% 50%')])
        + moment('mo.jpg', 'Tea is drunk to forget <em>the din of the world.</em>', 'T’ien Yi-heng · im Café Zeitgeist', '50% 50%')
        + story('ueber', 'Über uns', 'Das Wohlfühl-Café <em>in der Heiligengeiststraße.</em>', [
            'Ob leckeres Frühstück, Kaffee und Kuchen, Snacks oder unsere frischen Quarkgeister: Wir möchten Sie verwöhnen und zum Genießen einladen.',
            'Unsere Nusscreme mahlen wir selbst, 100 % Nuss rein, 100 % Nusscreme raus. Und unsere Limonaden entstehen aus regionalen und saisonalen Früchten. Fragen Sie gern nach den aktuellen Sorten.'],
            'st.jpg', 'Café Zeitgeist, Heiligengeiststraße', tl=[('100 m²', 'Location für Feiern'), ('Reppenstedt', 'zweites kleines Café zu mieten')])
        + svc('feiern', 'Location', 'Ihre Veranstaltung <em>im Café Zeitgeist.</em>', 'Firmenfeier, Hochzeit oder Videodreh: Unsere Location bietet viele Möglichkeiten. Schicken Sie uns Ihre Anfrage an info@cafe-zeitgeist.de.', [
            ('100 m²', 'Gemütliche Fläche mitten in der Lüneburger Altstadt.'),
            ('48 Sitzplätze', 'Oder bis zu 60 Stehplätze für Empfang und Feier.'),
            ('Reppenstedt', 'Unser kleines Café An der Eulenburg 27 mit Außenbereich kann gemietet werden.'),
            ('Catering', 'Fingerfood, Graze-Boxen und Frühstücksboxen für Ihren Anlass.')])
        + gallery('eindruecke', 'Eindrücke', 'Ein Blick <em>in unser Café.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P5, D5 = '#5e7c87', '#3a2216'
S = SITES['zeitgeist'] = site(
    slug='cafe-zeitgeist-lueneburg', firma='Café Zeitgeist', web='cafe-zeitgeist.de', fonts='chillout', branche='Café',
    logo='logo.svg', og_img='img/m1.jpg',
    title='Café Zeitgeist Lüneburg – Frühstück, Kuchen & Kaffee in der Altstadt', desc='Café Zeitgeist in Lüneburg: Frühstück den ganzen Tag, hausgemachte Kuchen, Kaffee von Mr. Hoban´s, Quarkgeister, Barista-Kurse, Catering und Location für Ihre Feier.',
    tel='04131 402456', tel_i='+494131402456', mail='info@cafe-zeitgeist.de', adresse='Heiligengeiststraße 36, 21335 Lüneburg', google=None,
    nav=[('Angebote', 'angebote'), ('Angebot', 'angebot'), ('Über uns', 'ueber'), ('Location', 'feiern'), ('Reservieren', 'kontakt')],
    hours=[('Di – Sa', '9:00 – 17:00 Uhr'), ('Sonntag', '10:00 – 17:00 Uhr'), ('Montag', 'Ruhetag')],
    kt_ey='Reservieren', kt_h2='Gerne reservieren wir <em>Ihnen einen Tisch.</em>', kt_p='Rufen Sie uns an unter 04131 402456, schreiben Sie an info@cafe-zeitgeist.de oder nutzen Sie das Formular.',
    vars=V.format(bg='#f8f6f2', ink='#2b2522', mute='#5f5852', p=P5, dk=D5, s2='#eaf0f1', fh='"Fraunces",Georgia,serif', fb='"Nunito Sans",system-ui,sans-serif', lh=56),
    css=css_g(P5, D5, KCSS))
S['css2'] = hz('#eaf0f1', '#2b2522')
S['bot'] = BOT('Clara', 'Ihr Zeitgeist-Team', 'im Café Zeitgeist', [
    ('Wann haben Sie geöffnet?', 'Dienstag bis Samstag 9 bis 17 Uhr, Sonntag 10 bis 17 Uhr.'),
    ('Gibt es veganes Frühstück?', 'Ja, unser Frühstück gibt es süß, herzhaft und auch vegan, den ganzen Tag.'),
    ('Kann ich bei Ihnen feiern?', 'Gern, auf 100 m² mit 48 Sitzplätzen. Schreiben Sie uns an info@cafe-zeitgeist.de.')],
    ['#angebote', '#angebot', '#feiern', '#kontakt'])
S['img'] = {'logo.svg': (X + 'zg_logo.svg', None),
    'm1.jpg': (ZG + 'c9f20446.jpg', 1400), 'm2.jpg': (ZG + '7e61ed57.jpg', 714), 'm3.jpg': (ZG + 'cfeb6ba9.jpg', 1500),
    'a1.jpg': (ZG + '44738904.jpg', 900), 'a2.jpg': (ZG + 'bf8b70bf.jpg', 714), 'a3.jpg': (ZG + '1bb02e93.jpg', 900),
    'c1.jpg': (ZG + 'f3ca2593.jpg', 900), 'c2.jpg': (ZG + '4265aa9d.jpg', 900), 'c3.jpg': (ZG + 'e27a6fb7.jpg', 900), 'c4.jpg': (ZG + 'bc7a3ae0.jpg', 900),
    'mo.jpg': (ZG + '20260eaf.jpg', 1500), 'st.jpg': (ZG + '880faa0a.jpg', 500),
    'g1.jpg': (ZG + '3683057f.jpg', 1427), 'g2.jpg': (ZG + 'a9022ea0.jpg', 480), 'g3.jpg': (ZG + '54b7b0a4.jpg', 500), 'g4.jpg': (ZG + '1a362f00.jpg', 500), 'g5.jpg': (ZG + '8b06b0bf.jpg', 1200)}
S['body'] = b_zeitgeist
S['social'] = [('Instagram', 'https://www.instagram.com/cafezeitgeist/'), ('Facebook', 'https://www.facebook.com/cafezeitgeist/')]
