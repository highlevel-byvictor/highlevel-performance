"""Akquise-Agent 01.01.2027 (Freitag, Restaurants/Cafés): 5 Betriebe mit aktivem Instagram und schwacher Website.
Texte, Gerichte, Preise, Bilder und Logos stammen von den Originalseiten (Speisekarten-PDFs, Aushänge, Impressum).
Keine erfundenen Gerichte, Preise oder Stimmen. Google-Sterne nicht gezeigt (nicht geprüft)."""
from kit_gastro import *
SITES = {}
M = R + 'meiers/f/'; J = R + 'mojito/f/'; L = R + 'leuchtfeuer/f/'; P = R + 'paris/m/'; C = R + 'cab/f/'; X = '/home/claude/r58raw/x/'

# ─────────────── 1 · Meiers Lebenslust, Hannover ───────────────
def b_meiers(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Meiers Chickeria', 'Kikok-Hähnchen vom Grill'), True),
                                       ('m2.jpg', ('Unsere Lounge', 'mit eigener Bar, für eure Feier'), False),
                                       ('m3.jpg', ('Mitten in Hannover', 'Osterstraße 64'), False)],
        pos={'m1.jpg': '60% 50%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'}, steam={'m1.jpg': '30%'},
        ubar=[('Hausbrauerei', 'frisch gebraut in der City'), ('Mi & Fr', 'Chickeria ab 18 Uhr'), ('Alles', 'auch zum Mitnehmen')],
        ey='Meiers Lebenslust · Restauration & Hausbrauerei · Hannover',
        h1='Frisch gebraut. <em>Ehrlich gekocht.</em>',
        sub='Hausbrauerei mitten in Hannover: Unser Sudhaus steht direkt in der Gaststätte, dazu Hannöversche Klassiker, Meiers Enten und die Kikok-Hähnchen aus der Chickeria.'))
        + marquee(['Emils Helles', 'Willis Dunkles', 'Meiers Winterbier', 'Kikok-Hähnchen vom Grill', 'Rumpsteak „Batamog“', 'Winterzeit ist Grünkohlzeit'], 'wm')
        + karte('karte', 'Speisekarte', 'Klare Ansage – <em>Made bei Meiers!</em>', 'Ein Auszug aus unserer aktuellen Karte. Alle Speisen gibt es auch zum Mitnehmen, dazu ein Meiers Bier in der 1-l- oder 2-l-Kanne.', [
            ('Meiers Klassiker', [('Hannovers heißeste Currywurst', 'Hausgemachte Currysauce / Meiers dicke Fritten / Coleslaw', '12,80 €'),
                                 ('Meiers Hannover-Schnitzel', 'Echt vom Strohschwein, Salatbeilage / Meiers dicke Fritten', '18,80 €'),
                                 ('Rosis Rinderroulade', 'Kartoffelstampf / Apfelrotkohl, Original-Rezept von Chef Ralphs Mama', '21,90 €'),
                                 ('Rumpsteak „Batamog“ (ca. 220 g)', 'Palmherzen / Sambalsauce / Salatbouquet / Zwiebelbratkartoffeln', '33,80 €')]),
            ('Aus Küche & Sudhaus', [('Klemens‘ Brauergulasch vom Strohschwein', 'Wurzelgemüse / Kartoffelstampf', '18,80 €'),
                                     ('½ Bauernente kross aus dem Ofen', 'Über Nacht bei 78 °C gegart, Entenjus / Apfelrotkohl / Kartoffelklöße', '31,90 €'),
                                     ('Meiers Grünkohl', 'Dazu Bratkartoffeln oder Salzkartoffeln', '11,40 €'),
                                     ('Schwarzwurzel-Schnitzel (vegan)', 'Zwiebelbratkartoffeln / Grillgemüse / Chili-Paprika-Dip', '18,50 €')])],
            note='Auszug aus der Speisekarte und der Grünkohlkarte auf meiers-lebenslust.de.')
        + story('brauerei', 'Unsere Hausbrauerei', 'Hier wird noch <em>handwerklich gebraut.</em>', [
            'Unser Sudhaus steht mitten in der Gaststätte: zwei kupferne Braukessel mit je 1000 Litern, in denen jede Woche unsere Meiers Biere entstehen. Durch eine Glasplatte im Boden sehen Sie in unseren Gär- und Lagerkeller.',
            'Braumeister Klemens braut seit 2012 für das Meiers, ausschließlich mit Hallertauer Hopfen. Jeden Freitagmittag können Sie ihm über die Schulter schauen.'],
            'st.jpg', 'Meiers Biere, frisch gezapft', tl=[('Emils Helles', '4,8 % · 0,5 l 5,90 €'), ('Willis Dunkles', '5,2 % · 0,5 l 5,90 €')])
        + cards('chickeria', 'Meiers Chickeria', 'Chicken <em>& Beer.</em>', 'Jeden Mittwoch und Freitag ab 18 Uhr drehen sich bis zu 18 Kikok-Hähnchen in unserer Grillstation, solange der Vorrat reicht. Am besten vorbestellen.', [
            ('c1.jpg', 'Kikok-Hähnchen vom Grill', 'Aus dem Paderborner Land, mit Getreide und Mais gefüttert, frei von Antibiotika und Gentechnik.', '50% 50%'),
            ('c2.jpg', 'Dazu wie gehabt', 'Römersalat mit hausgemachtem Caesardressing, Limonenaioli und Spicy-Thai-Dip, dazu Steakhousefritten oder Bratkartoffeln.', '50% 50%'),
            ('c3.jpg', 'Meiers KöniGin Luise', 'Unser hauseigener Hopfen-Gin, mit Chinook-Hopfen, von der Rossgoschen-Manufaktur eigens für uns hergestellt.', '50% 50%'),
            ('c4.jpg', 'Regionale Partner', 'Fleisch und Wurst von der Fleischerei Knigge aus Ronnenberg, Brioche Buns von der Bäckerei Heiser.', '50% 50%')])
        + moment('mo.jpg', 'Kommt man ins Meiers, <em>läuft einem sofort das Wasser im Mund zusammen.</em>', 'Meiers Lebenslust · Osterstraße 64 · Hannover', '50% 55%')
        + cards('raeume', 'Räume für Ihre Feier', 'Sudhaus, Lounge, <em>Restaurant.</em>', 'Ob Geburtstag, Weihnachtsfeier oder Tagung: Unsere Räume lassen sich einzeln buchen. Ab 15 Personen schreiben Sie uns einfach eine Mail.', [
            ('r1.jpg', 'Restaurant', 'Der größte Bereich im hinteren Teil, abtrennbar durch die große Tür. Bis zu 100 Personen finden hier gemütlich Platz.', '50% 50%'),
            ('r2.jpg', 'Lounge', 'Im ersten Stock, mit eigener Bar und ca. 50 Plätzen. Besonderes Highlight: der Blick von oben auf die Braukessel.', '50% 50%'),
            ('r3.jpg', 'Sudhaus', 'Das Kernstück mit den kupfernen Braukesseln und der Chickeria, rustikal-gemütlich mit ca. 50 Plätzen.', '50% 50%'),
            ('r4.jpg', 'Tagungen & Buffets', 'Im Welfensaal und in unseren anderen Räumen richten wir Tagungen, Seminare und Buffets für euch aus.', '50% 50%')])
        + gallery('eindruecke', 'Eindrücke', 'Hier trifft sich <em>Hannover.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P1, D1 = '#4f7256', '#26362b'
S = SITES['meiers'] = site(
    slug='meiers-lebenslust-hannover', firma='Meiers Lebenslust', web='meiers-lebenslust.de', fonts='r58mei', branche='Restaurant & Hausbrauerei', du=True,
    logo='logo.png', logo_ft='logo_w.png', og_img='img/m1.jpg', cta='Tisch reservieren',
    title='Meiers Lebenslust Hannover – Restaurant & Hausbrauerei', desc='Meiers Lebenslust in Hannover: Hausbrauerei mit Sudhaus in der Gaststätte, Hannöversche Küche, Meiers Enten und Kikok-Hähnchen aus der Chickeria. Osterstraße 64.',
    tel='0511 898 22 50', tel_i='+495118982250', mail='', adresse='Osterstraße 64, 30159 Hannover', google=None,
    nav=[('Speisekarte', 'karte'), ('Brauerei', 'brauerei'), ('Chickeria', 'chickeria'), ('Räume', 'raeume'), ('Reservieren', 'kontakt')],
    hours=[('Mo – Sa', '12:00 – 0:00 Uhr'), ('Küche Mo – Sa', '12:00 – 22:00 Uhr'), ('Sonntag', 'Ruhetag')],
    form_h3='Tisch anfragen', form_p='Schreib uns Wunschtag, Uhrzeit und Anzahl der Personen. Wir melden uns und bestätigen deine Reservierung.',
    kt_ey='Reservieren', kt_h2='Wir freuen uns <em>auf euch!</em>', kt_p='Reserviert gern telefonisch unter 0511 898 22 50. Ab 10 Personen bitte direkt bei uns im Haus anrufen, ab 15 Personen schickt uns einfach eine Mail.',
    vars=V.format(bg='#f4f4ef', ink='#1c2620', mute='#4d5a52', p=P1, dk=D1, s2='#e6ebe3', fh='"Bitter",Georgia,serif', fb='"Maven Pro",system-ui,sans-serif', lh=52),
    css=css_g(P1, D1, KCSS + '.ft img{background:transparent;padding:0;height:58px}'))
S['css2'] = hz('#e6ebe3', '#1c2620')
S['bot'] = BOTDU('Emil', 'Dein Meiers-Team', 'im Meiers', [
    ('Wann habt ihr geöffnet?', 'Montag bis Samstag 12 bis 0 Uhr, die Küche bis 22 Uhr. Sonntag ist Ruhetag.'),
    ('Wann gibt es die Chickeria?', 'Jeden Mittwoch und Freitag ab 18 Uhr, solange der Vorrat reicht. Am besten vorbestellen.'),
    ('Gibt es alles auch zum Mitnehmen?', 'Ja, alle Speisen gibt es auch zum Mitnehmen, dazu Meiers Bier in der 1-l- oder 2-l-Kanne.')],
    ['#karte', '#brauerei', '#chickeria', '#kontakt'])
S['img'] = {'logo.png': (X + 'ml_logo_green.png', 520), 'logo_w.png': (X + 'ml_logo_white.png', 520),
    'm1.jpg': (M + '5fd259c4.jpg', 1144), 'm2.jpg': (M + '90432822.jpg', 1500), 'm3.jpg': (M + '25239098.jpeg', 1500),
    'st.jpg': (M + '157c2abd.jpeg', 1000), 'c1.jpg': (M + '6fc528c8.jpg', 800), 'c2.jpg': (M + '657301e2.jpg', 900), 'c3.jpg': (M + '3c16d3a6.jpg', 900, (0.02, 0.0, 0.52, 0.42)), 'c4.jpg': (M + 'c0a68ca4.jpg', 600),
    'mo.jpg': (M + '9270b2f3.jpg', 1600),
    'r1.jpg': (M + '263c311b.jpg', 900), 'r2.jpg': (M + '7f745cd7.jpg', 900), 'r3.jpg': (M + '42bfcd2b.jpg', 900), 'r4.jpg': (M + '404e2851.jpg', 900),
    'g1.jpg': (M + 'e0472e85.jpeg', 1300), 'g2.jpg': (M + '78c276ec.jpg', 900), 'g3.jpg': (M + 'badd9b2d.jpg', 900), 'g4.jpg': (M + 'c6bf3cf1.jpg', 900), 'g5.jpg': (M + '8dfe26c0.jpg', 1300)}
S['body'] = b_meiers
S['social'] = [('Instagram', 'https://www.instagram.com/meiers_lebenslust_hannover/')]

# ─────────────── 2 · Mojito Emden ───────────────
def b_mojito(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Über 60 Cocktails', 'Von exotisch fruchtig bis sahnig'), False),
                                       ('m2.jpg', ('Mexikanisch-amerikanisch', 'Nachos, Fajitas, Burger & Co.'), False),
                                       ('m3.jpg', ('Mitten in Emden', 'Lilienstraße 18, am Marktplatz'), False)],
        pos={'m1.jpg': '50% 40%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'},
        ubar=[('Fast 20 Jahre', 'in der Lilienstraße 18'), ('Täglich', 'ab 17 Uhr geöffnet'), ('Events', 'Partys, DJs, Tastings')],
        ey='Mojito Emden · Restaurant & Cocktailbar',
        h1='Fun, Food, <em>Drinks and more.</em>',
        sub='Wenige Schritte vom Marktplatz: Cocktails von exotisch fruchtig bis sahnig, dazu Fajitas, Enchiladas, Tacos, Burger, Steaks und Spare Ribs. Hier trifft der Caipi auf Salsa und der Long Island Ice Tea auf den Burger.'))
        + spot('film', 'Mojito Emden. I love it', 'So fühlt sich <em>ein Abend bei uns an.</em>', 'Die Theke in der Mitte ist das Herz des Mojitos: Hier werden die besten Drinks gerührt, geschüttelt oder geshaked. Der beste Platz ist eigentlich an der Theke.', 'film.mp4', 'film.jpg')
        + cards('food', 'Drinks & Food', 'Caipi trifft <em>auf Salsa.</em>', 'Unsere Speisen drehen sich rund ums Thema Amerika und Mexiko. Unser Barteam zaubert über 60 verschiedene Cocktail-Kreationen, darunter einige Mojito-Eigenkreationen.', [
            ('c1.jpg', 'Cocktails', 'Über 60 Kreationen, von exotisch fruchtig bis sahnig oder einfach erfrischend.', '50% 35%'),
            ('c2.jpg', 'Nachos & Fingerfood', 'Zum Teilen mit Freunden, perfekt zum ersten Drink.', '50% 50%'),
            ('c3.jpg', 'Burger & Steaks', 'Herzhafte Steaks, Burger, Spare Ribs und raffinierte Salate.', '50% 50%'),
            ('c4.jpg', 'Gutscheine', 'Die Geschenkidee: online bestellt oder direkt bei uns im Mojito.', '50% 50%')])
        + story('location', 'Location', 'Ein Ort <em>zum Glücklichsein.</em>', [
            'Uns gibt es seit fast 20 Jahren, aber wir sind nicht veraltet. Das Mojito ist Restaurant, Café und Cocktailbar zugleich: ein Ort voller Leben, Lifestyle und Gemütlichkeit.',
            'Oben im „Bahnhof“ warten gemütliche Bänke, zu viert perfekt. Rechts der helle Loungebereich mit großen Fenstern. Alex, dein Gastgeber, freut sich mit seinem Team auf deinen Besuch.'],
            'st.jpg', 'Mojito Emden, Lilienstraße 18', tl=[('Thekenbereich', 'das Herz des Mojitos'), ('Loungebereich', 'hell, mit großen Fenstern')])
        + svc('events', 'Events im Mojito', 'Das ganze Jahr <em>was los.</em>', 'Mojito Students Night, Glamour Night, Partys mit DJ und unsere Special Days. Alle Termine findest du auf Instagram.', [
            ('Partys mit DJ', 'Charts, House, Latin und Afrobeats, oft mit Specials auf Cocktails und Drinks.'),
            ('Cocktail Tasting', 'Probier dich durch unsere Karte, zum Beispiel am 1. Weihnachtstag ab 18 Uhr.'),
            ('Exklusiv buchen', 'Das Mojito für deine eigene Feier oder die Weihnachtsfeier: schreib uns an info@mojito-emden.de.'),
            ('To go & at home', 'Bestell telefonisch Montag bis Sonntag von 17 bis 23 Uhr und hol pünktlich bei uns ab.')])
        + vgrid('momente', '#mojitoemden', 'Die schönsten <em>Momente.</em>', 'Werde Teil der Mojito-Emden-Familie und zeig uns deine schönsten Momente mit dem Hashtag #mojitoemden.', [
            ('Die OZ war zu Gast', 'mp4', 'oz.mp4', 'oz.jpg')])
        + gallery('eindruecke', 'Eindrücke', 'Pink, gemütlich, <em>voller Leben.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P2, D2 = '#ffe000', '#141213'
S = SITES['mojito'] = site(
    slug='mojito-emden', firma='Mojito Emden', web='mojito-emden.de', fonts='r14mam', branche='Restaurant & Cocktailbar', du=True,
    logo='logo.png', og_img='img/m1.jpg', cta='Tisch reservieren',
    title='Mojito Emden – Restaurant & Cocktailbar am Marktplatz', desc='Mojito Emden in der Lilienstraße 18: über 60 Cocktails, mexikanisch-amerikanische Küche mit Fajitas, Burgern und Spare Ribs, Partys und Events. Reservierung ab 17 Uhr.',
    tel='04921 997007', tel_i='+494921997007', mail='info@mojito-emden.de', adresse='Lilienstraße 18, 26721 Emden', google=None,
    nav=[('Film', 'film'), ('Food', 'food'), ('Location', 'location'), ('Events', 'events'), ('Reservieren', 'kontakt')],
    hours=[('So – Do', '17:00 – 0:00 Uhr'), ('Fr – Sa', '17:00 – 2:00 Uhr'), ('Küche', 'So–Do bis 22, Fr–Sa bis 23 Uhr')],
    form_h3='Tisch anfragen', form_p='Schreib uns Wunschtag, Uhrzeit und Anzahl der Personen. Reservierungen für den aktuellen Tag sind leider nicht möglich.',
    kt_ey='Take a seat', kt_h2='Sichere dir <em>deinen Tisch.</em>', kt_p='Telefonische Reservierung Montag bis Sonntag ab 17 Uhr unter 04921 997007. Innen kannst du reservieren oder spontan vorbeikommen, draußen nehmen wir keine Reservierungen an. Freitag und Samstag Einlass ab 21 Jahren (unter 21 nur in Begleitung eines Erwachsenen).',
    vars=V.format(bg='#faf8f2', ink='#141213', mute='#4f4a4c', p='#c8171e', dk=D2, s2='#f3efe4', fh='"Anton",Impact,sans-serif', fb='"Karla",system-ui,sans-serif', lh=54),
    css=css_g('#c8171e', D2, KCSS + '''.hz h1,.h2{text-transform:uppercase;letter-spacing:.01em;font-weight:400}.hz h1 em,.h2 em{font-style:normal;color:#c8171e}.dk .h2 em{color:#ffe000}
.btn-a{background:#ffe000!important;color:#141213!important;border-color:#ffe000!important}.hz .cap{border-left-color:#ffe000}
.sp16 .w{grid-template-columns:1.2fr .8fr}.sp16 .fr{aspect-ratio:9/16;max-height:78vh;margin:0 auto;width:auto}.sp16 .ey{color:#ffe000}.sp16 .h2 em{color:#ffe000}
.vg .grid{grid-template-columns:minmax(260px,360px);justify-content:center}.vg .frame{aspect-ratio:9/16}.ft img{background:transparent;padding:0;height:64px}
@media(max-width:820px){.sp16 .w{grid-template-columns:1fr}.sp16 .fr{max-height:70vh}}'''))
S['css2'] = hz('#f3efe4', '#141213')
S['bot'] = BOTDU('Lia', 'Dein Mojito-Team', 'im Mojito', [
    ('Wann habt ihr geöffnet?', 'Sonntag bis Donnerstag 17 bis 0 Uhr, Freitag und Samstag 17 bis 2 Uhr. Die Küche hat So–Do bis 22 Uhr und Fr–Sa bis 23 Uhr geöffnet.'),
    ('Wie reserviere ich?', 'Telefonisch täglich ab 17 Uhr unter 04921 997007. Per E-Mail ist keine Reservierung möglich.'),
    ('Kann ich Essen abholen?', 'Ja, bestell telefonisch Montag bis Sonntag zwischen 17 und 23 Uhr und hol pünktlich bei uns ab.')],
    ['#film', '#food', '#events', '#kontakt'])
S['img'] = {'logo.png': (J + '2419ae75.png', 600, 'alphacrop'),
    'm1.jpg': (J + '7f9bb121.jpg', 1500), 'm2.jpg': (J + '87985cb3.jpg', 1500), 'm3.jpg': (J + 'd2aaa10e.jpg', 1024),
    'film.mp4': (X + 'mj_bar.mp4', None), 'film.jpg': (X + 'mj_bar.jpg', 720), 'oz.mp4': (X + 'mj_oz.mp4', None), 'oz.jpg': (X + 'mj_oz.jpg', 540),
    'c1.jpg': (J + 'ffb865fa.jpg', 900), 'c2.jpg': (J + '87985cb3.jpg', 900), 'c3.jpg': (J + 'cf8b2104.jpg', 900), 'c4.jpg': (J + '9ddc3f0e.jpg', 900, (0, 0, 1, 0.8)),
    'st.jpg': (J + 'afa03375.jpg', 1024),
    'g1.jpg': (J + '9cb7449f.jpg', 750), 'g2.jpg': (J + '09b9ae0f.jpg', 900), 'g3.jpg': (J + '2c1ad6f2.jpg', 750), 'g4.jpg': (J + '37dc9a5b.jpg', 750), 'g5.jpg': (J + 'c6a87a1e.jpg', 750)}
S['body'] = b_mojito
S['social'] = [('Instagram', 'https://www.instagram.com/mojitoemden/')]

# ─────────────── 3 · Leuchtfeuer Duhnen, Cuxhaven ───────────────
def b_leuchtfeuer(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Dein Tag am Meer', 'Direkt an der Duhner Strandstraße'), False),
                                       ('m2.jpg', ('Burger, die sprachlos machen', 'Aus unserer Kombüse'), True),
                                       ('m3.jpg', ('Fleisch & Fisch', 'zum Niederknien'), True)],
        pos={'m1.jpg': '50% 60%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'}, steam={'m2.jpg': '48%', 'm3.jpg': '40%'},
        ubar=[('Seit 2006', '20 Jahre Leuchtfeuer'), ('Regional', 'und nachhaltig gekocht'), ('Vegan & vegetarisch', 'immer mehr als ein Gericht')],
        ey='Leuchtfeuer Duhnen · Cuxhaven',
        h1='Leuchtfeuer <em>macht glücklich.</em>',
        sub='Vom kleinen bis zum großen Hunger, einem leckeren Getränk am Abend oder Kaffee und Kuchen auf dem Strandspaziergang: Lass dich von unserem nordisch-herzlichen Team verwöhnen.'))
        + marquee(['Kleinigkeiten zum Verlieben', 'Fleisch & Fisch zum Niederknien', 'Burger, die sprachlos machen', 'Bier ist Heimat', 'Her WEIN spaziert', 'Skrei ab 09.02.'], 'wm')
        + cards('kueche', 'Anlegen & Entern', 'Regional, nachhaltig, <em>nordisch gut.</em>', 'Alles, was nicht direkt aus der Region kommt, wird doppelt unter die Lupe genommen. Daraus kochen wir kulinarische Spezialitäten und regionale Klassiker, vom Mittag bis zum Abendessen.', [
            ('c1.jpg', 'Fleisch ist mein Gemüse', 'Steaks und Klassiker aus unserer Kombüse.', '50% 50%'),
            ('c2.jpg', 'Kleinigkeiten zum Verlieben', 'Zum Teilen, zum Probieren, zum Wiederkommen.', '50% 50%'),
            ('c3.jpg', 'Burger, die sprachlos machen', 'Saftig, groß und mit Fritten.', '50% 50%'),
            ('c4.jpg', 'Bier ist Heimat', 'Fassbier, Bier des Monats und unsere Flaschenauswahl.', '50% 50%')])
        + angebot('events', 'Veranstaltungen 2027', 'Was im Leuchtfeuer <em>demnächst passiert.</em>', 'Karten und Tickets gibt es direkt im Leuchtfeuer oder telefonisch unter 04721 39 34 42.', [
            ('a1.jpg', '09.–28.02.', '„Skrei wenn du kannst“', 'Frischer Skrei im Leuchtfeuer, drei Wochen lang.', '50% 50%'),
            ('a2.jpg', '12.03.27', 'Wine · Piano · Dine', 'Special Event von 19 bis 22:30 Uhr mit Josef Barnickel und Reichsrat von Buhl.', '50% 50%'),
            ('a3.jpg', 'ab 01.05.', 'Austern & Livemusik', 'Ab Mai gibt es Austern, dazu regelmäßig Josef Barnickel live ab 19 Uhr.', '50% 50%')])
        + moment('mo.jpg', 'Wir möchten, dass du entspannt genießen kannst <em>und dir dein Tag am Meer mit uns lange im Gedächtnis bleibt.</em>', 'Leuchtfeuer Duhnen · Duhner Strandstraße 35', '50% 60%')
        + story('ueber', 'Über uns', 'Das Leuchtfeuer <em>ist Familie.</em>', [
            'Seit dem 1. April 2006 verbinden viele Menschen das Leuchtfeuer mit Marco. Und der sagt: „Ich kann nur so gut sein, wie es mein Team möglich macht. Und genau darauf bin ich unglaublich stolz.“',
            'Gerade die Zeit von Covid-19 hat gezeigt, wie fest der Zusammenhalt ist: Niemand ist von Bord gegangen. Geblieben sind pure Emotionen, tiefe Verbundenheit und eine absolute Liebe zur Gastgeberrolle.'],
            'st.jpg', '20 Jahre Leuchtfeuer', tl=[('Seit 2006', 'in Duhnen'), ('Bestes Team', 'viele seit über 10 Jahren')])
        + team('team', 'Bestes Team', 'Echt nordisch, <em>herzlich und familiär.</em>', 'Genau so bedienen wir auch unsere Gäste. Nicht nur wir, sondern auch jeder Gast macht das Leuchtfeuer besonders.', [
            ('t1.jpg', '', ''), ('t2.jpg', '', ''), ('t3.jpg', '', ''), ('t4.jpg', '', ''), ('t5.jpg', '', ''), ('t6.jpg', '', ''), ('t7.jpg', '', ''), ('t8.jpg', '', '')])
        + gallery('eindruecke', 'Eindrücke', 'Holz, Glas <em>und Meerblick.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P3, D3 = '#b08a3e', '#141414'
S = SITES['leuchtfeuer'] = site(
    slug='leuchtfeuer-duhnen-cuxhaven', firma='Leuchtfeuer Duhnen', web='leuchtfeuer-cuxhaven.de', fonts='r13werk', branche='Restaurant', du=True,
    logo='logo.png', logo_ft='logo_w.png', og_img='img/m1.jpg', cta='Tisch reservieren',
    title='Leuchtfeuer Duhnen – Restaurant am Strand in Cuxhaven', desc='Leuchtfeuer Duhnen in Cuxhaven: regionale und nachhaltige Küche, Burger, Fleisch und Fisch, Livemusik und Events direkt an der Duhner Strandstraße. Seit 2006.',
    tel='04721 39 34 42', tel_i='+494721393442', mail='', adresse='Duhner Strandstraße 35, 27476 Cuxhaven', google=None,
    nav=[('Küche', 'kueche'), ('Events', 'events'), ('Über uns', 'ueber'), ('Team', 'team'), ('Reservieren', 'kontakt')],
    hours=[('Mittags', '12:00 – 14:00 Uhr'), ('Abends', 'ab 17:00 Uhr'), ('Warme Küche', 'bis 21:00 Uhr')],
    form_h3='Tisch anfragen', form_p='Schreib uns Wunschtag, Uhrzeit, Personenzahl und am besten deine Telefonnummer. Wir halten den Tisch bis zu 10 Minuten nach deiner Reservierungszeit frei.',
    kt_ey='Reservieren', kt_h2='Wir freuen uns <em>auf dich!</em>', kt_p='Am liebsten telefonisch unter 04721 39 34 42. Reservierungen per E-Mail werden leider nicht berücksichtigt.',
    vars=V.format(bg='#f5f3ef', ink='#141414', mute='#4f4c47', p=P3, dk=D3, s2='#e9e4da', fh='"Bebas Neue",Impact,sans-serif', fb='"Libre Franklin",system-ui,sans-serif', lh=64),
    css=css_g(P3, D3, KCSS + '.hz h1,.h2{font-weight:400;letter-spacing:.02em}.hz h1{font-size:clamp(44px,5.4vw,84px)!important}.h2{font-size:clamp(38px,4.2vw,62px)}.hz h1 em,.h2 em{font-style:normal}.tm figcaption{display:none}.tm figure div{aspect-ratio:4/5}.ft img{background:transparent;padding:0;height:80px}'))
S['css2'] = hz('#e9e4da', '#141414')
S['bot'] = BOTDU('Fehmi', 'Dein Leuchtfeuer-Team', 'im Leuchtfeuer', [
    ('Wann kann ich reservieren?', 'Mittags von 12 bis 14 Uhr und abends ab 17 Uhr bis 20:30 Uhr. Die warme Küche nimmt bis 21 Uhr Bestellungen an.'),
    ('Gibt es vegane Gerichte?', 'Ja, wir bieten immer mehr als nur ein veganes oder vegetarisches Gericht an. Sie sind in der Karte extra ausgezeichnet.'),
    ('Welche Events kommen?', 'Skrei vom 9. bis 28. Februar, Wine · Piano · Dine am 12. März und regelmäßig Livemusik mit Josef Barnickel.')],
    ['#kueche', '#events', '#team', '#kontakt'])
S['img'] = {'logo.png': (X + 'lf_logo.png', 360), 'logo_w.png': (X + 'lf_logo_w.png', 360),
    'm1.jpg': (L + 'cdf4ddef.jpg', 750), 'm2.jpg': (L + '45321b37.jpg', 1000), 'm3.jpg': (L + 'e4e05180.jpg', 1000),
    'c1.jpg': (L + '3391729a.jpg', 900), 'c2.jpg': (L + 'b25e633a.jpg', 900), 'c3.jpg': (L + '4bff2e10.jpg', 900), 'c4.jpg': (L + '5feb8f51.jpg', 900),
    'a1.jpg': (L + 'f4eb9eec.jpg', 900), 'a2.jpg': (L + '344d8cfa.jpg', 1000), 'a3.jpg': (L + '87320707.jpg', 900),
    'mo.jpg': (L + 'dfd972ba.png', 1600), 'st.jpg': (L + '9e3398d0.png', 900),
    't1.jpg': (L + '0bfcc835.jpg', 600), 't2.jpg': (L + '13f0feaf.jpg', 600), 't3.jpg': (L + '1413b44d.jpg', 600), 't4.jpg': (L + '5b885808.jpg', 600),
    't5.jpg': (L + '152b840e.jpg', 600), 't6.jpg': (L + '6be1f632.jpg', 600), 't7.jpg': (L + 'ed19c329.jpg', 600), 't8.jpg': (L + '65186d88.jpg', 600),
    'g1.jpg': (L + 'd0372c0d.png', 750), 'g2.jpg': (L + 'd5fdc5c2.png', 750), 'g3.jpg': (L + '79d77d9a.jpg', 1000), 'g4.jpg': (L + '3dce6bd6.jpg', 750), 'g5.jpg': (L + 'f883e1c0.png', 1000)}
S['body'] = b_leuchtfeuer
S['social'] = [('Instagram', 'https://www.instagram.com/restaurant_leuchtfeuercuxhaven/')]

# ─────────────── 4 · Kultur Café Paris, Krefeld ───────────────
def b_paris(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Kuchen & Feines', 'Himbeer-Nuss-Joghurt-Klassiker'), False),
                                       ('m2.jpg', ('Flammkuchen „Alsace“', 'Speck, Zwiebel, Lauch'), True),
                                       ('m3.jpg', ('Direkt am Stadttheater', 'Zwischen Mediothek und Theater'), False)],
        pos={'m1.jpg': '50% 60%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'}, steam={'m2.jpg': '50%'},
        ubar=[('Café & Bistro', 'Frühstück, Mittag, Kuchen'), ('Bis 23 Uhr', 'nach Theater & Konzert'), ('To go', 'alles auch zum Mitnehmen')],
        ey='Kultur Café Paris · Theaterplatz 2 · Krefeld',
        h1='Bonjour <em>& Willkommen.</em>',
        sub='Das Kultur Café Paris im Herzen von Krefeld: hausgemachte Konditor-Spezialitäten, eine wechselnde Tageskarte mit mediterranen Speisen und französisches Ambiente, direkt zwischen Mediothek und Theater.'))
        + marquee(['Cappuccino & Croissant', 'Hausgemachte Nussecken', 'Russischer Zupfkuchen', 'Flammkuchen „Alsace“', 'Wechselnde Mittagskarte', 'Häppchen zum Theaterabend'], 'wm')
        + karte('karte', 'Nur das Beste für Sie', 'Frisch <em>& lecker.</em>', 'Unsere Spezialitäten bereiten wir täglich mit voller Leidenschaft zu. Dazu jede Woche eine neue Mittagskarte, die wir auf Instagram und Facebook zeigen.', [
            ('Kaffee & Süßes', [('Cappuccino', 'Große Auswahl an Kaffee- und Teespezialitäten, gern mit original französischem Croissant', '3,50 €'),
                                ('Torten', 'Unser „Himbeer-Nuss-Joghurt-Klassiker“ auf lockerem Nussboden', 'ab 4,50 €'),
                                ('Süße Teilchen', 'Täglich hausgemachte Nussecken mit Aprikosen-Konfitüre und Zartbitter', 'ab 2,50 €'),
                                ('Kuchen', 'Der russische Zupfkuchen, täglich frisch zubereitet', 'ab 3,50 €')]),
            ('Herzhaft', [('Ofenkartoffel', 'Mit französischer Kräuter-Crème-fraîche und knackiger Salatbeilage', 'ab 7,00 €'),
                          ('Flammkuchen „Alsace“', 'Mit Speck, Zwiebel, Lauch und einem Hauch französischer Quark-Creme', '12,00 €'),
                          ('Wechselnde Tageskarte', 'Mediterrane Speisen aus sorgfältig ausgewählten Zutaten', ''),
                          ('Häppchen & Cocktails', 'Zu Theater- und Konzertabenden, zum Beispiel zum Neujahrskonzert', '')])],
            note='Preise von kultur-cafe-paris.de.')
        + cards('spezial', 'Unsere Spezialitäten', 'Mit Leidenschaft <em>& Liebe.</em>', 'Sorgfältig ausgewählte Zutaten und schonende Zubereitung sind bei uns selbstverständlich. Genauso wie die umfangreiche Weinkarte.', [
            ('c1.jpg', 'Frühstück & Mittag', 'Belegte Canapés, Wraps und die wechselnde Mittagskarte.', '50% 50%'),
            ('c2.jpg', 'Kaffee & Tee', 'Von Cappuccino bis Rooibos Creme Orange.', '50% 50%'),
            ('c3.jpg', 'Kuchen & Feines', 'Torten, Nussecken und Zupfkuchen aus eigener Herstellung.', '50% 50%'),
            ('c4.jpg', 'Catering', 'Unsere Häppchen kommen auch zu Ihnen. Sprechen Sie uns einfach an.', '50% 50%')])
        + moment('mo.jpg', 'Lassen Sie sich von unserem <em>französischen Ambiente verzaubern.</em>', 'Kultur Café Paris · Theaterplatz 2 · Krefeld', '50% 50%')
        + story('ueber', 'Kultur & Genuss', 'Vor dem Theater, <em>nach dem Konzert.</em>', [
            'Sie finden das Kultur Café Paris zwischen der Mediothek und dem Theater. Nach Theater- und Konzertveranstaltungen kann man bei uns bis ca. 23 Uhr noch etwas trinken und essen.',
            'Musikveranstaltungen wie „Hier und Jazzt“ kündigen wir über unsere Social-Media-Kanäle an. Und für Hochzeiten, Jubiläen, Familienfeiern oder Geburtstage bieten wir Ihnen unsere Location an.'],
            'st.jpg', 'Das Kultur Café Paris', tl=[('Di – Fr', '10 – 18 Uhr'), ('Theaterabende', 'durchgehend bis 23 Uhr')])
        + svc('feiern', 'Ihre Feier bei uns', 'Alles, was Sie brauchen, <em>und vieles mehr.</em>', 'Natürlich bieten wir unsere Location für Ihren besonderen Tag an. Kontaktieren Sie uns einfach.', [
            ('Hochzeiten', 'Ein stilvoller Rahmen mitten in Krefeld.'),
            ('Jubiläen & Familienfeiern', 'Mit Kuchen, Häppchen und Getränken aus unserem Haus.'),
            ('Geburtstage', 'Vom Kaffeetrinken bis zum Abend.'),
            ('Catering-Service', 'Wir bringen unsere Spezialitäten zu Ihnen.')])
        + gallery('eindruecke', 'Eindrücke', 'Hell, warm <em>und französisch.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P4, D4 = '#b88a2c', '#1b1713'
S = SITES['paris'] = site(
    slug='kultur-cafe-paris-krefeld', firma='Kultur Café Paris', web='kultur-cafe-paris.de', fonts='lilli', branche='Café & Bistro',
    logo='logo.png', logo_ft='logo.png', og_img='img/m1.jpg', cta='Tisch reservieren',
    title='Kultur Café Paris Krefeld – Café & Bistro am Stadttheater', desc='Kultur Café Paris am Theaterplatz Krefeld: hausgemachte Torten und Nussecken, Flammkuchen, wechselnde Mittagskarte und Häppchen zu Theater- und Konzertabenden.',
    tel='0157 70339184', tel_i='+4915770339184', mail='', adresse='Theaterplatz 2, 47798 Krefeld', google=None,
    nav=[('Karte', 'karte'), ('Spezialitäten', 'spezial'), ('Über uns', 'ueber'), ('Feiern', 'feiern'), ('Reservieren', 'kontakt')],
    hours=[('Di – Fr', '10:00 – 18:00 Uhr'), ('Sa – So', '10:00 – 16:00 Uhr'), ('Montag', 'Ruhetag')],
    kt_ey='Seien Sie unser Gast', kt_h2='Wir freuen uns <em>auf Sie.</em>', kt_p='Reservieren Sie telefonisch unter 0157 70339184 oder mit dem Formular. An Theater- und Konzertabenden sind wir durchgehend bis 23 Uhr für Sie da.',
    vars=V.format(bg='#faf7f1', ink='#1b1713', mute='#5a5247', p=P4, dk=D4, s2='#f1e9da', fh='"Playfair Display",Georgia,serif', fb='"Montserrat",system-ui,sans-serif', lh=50),
    css=css_g(P4, D4, KCSS + '.ft img{background:#fff;padding:10px 14px;height:70px}'))
S['css2'] = hz('#f1e9da', '#1b1713')
S['bot'] = BOT('Camille', 'Ihr Café-Paris-Team', 'im Kultur Café Paris', [
    ('Wann haben Sie geöffnet?', 'Dienstag bis Freitag 10 bis 18 Uhr, Samstag und Sonntag 10 bis 16 Uhr. Montag ist Ruhetag. An Theater- und Konzertabenden durchgehend bis 23 Uhr.'),
    ('Was kostet ein Flammkuchen?', 'Der Flammkuchen „Alsace“ mit Speck, Zwiebel und Lauch kostet 12 Euro.'),
    ('Kann ich bei Ihnen feiern?', 'Gern: Hochzeiten, Jubiläen, Familienfeiern und Geburtstage. Rufen Sie uns an unter 0157 70339184.')],
    ['#karte', '#spezial', '#feiern', '#kontakt'])
S['img'] = {'logo.png': (P + 'kultur.png', 520, 'alphacrop'),
    'm1.jpg': (P + 'kuchen-cafe-krefeld-stadt-theater-4.jpg', 1365), 'm2.jpg': (P + 'flammkuchen-cafe-paris-krefeld-1.jpg', 1365), 'm3.jpg': (P + 'cafe-paris-6.jpg', 1365),
    'c1.jpg': (P + 'canape-2.jpg', 900), 'c2.jpg': (P + 'kaffee-cafe-krefeld-stadt-theater-2.jpg', 900), 'c3.jpg': (P + 'nussecke-cafe-paris-1.jpg', 900), 'c4.jpg': (P + 'canape-1.jpg', 900),
    'mo.jpg': (P + 'cafe-paris-3.jpg', 1365), 'st.jpg': (P + 'cafe-paris-7.jpg', 1000),
    'g1.jpg': (P + 'cafe-paris-1.jpg', 1365), 'g2.jpg': (P + 'zupfkuchen-krefeld-stadt-5.jpg', 1000), 'g3.jpg': (P + 'wraps-krefeld-stadt-1.jpg', 900), 'g4.jpg': (P + 'canape-cafe-paris.jpg', 900), 'g5.jpg': (P + 'cafe-paris-5.jpg', 1365)}
S['body'] = b_paris
S['social'] = [('Instagram', 'https://www.instagram.com/kulturcafeparis/')]

# ─────────────── 5 · Coffee & Beans, Hildesheim ───────────────
def b_cab(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Seit 2004 in Hildesheim', 'Kaffee aus Hamburg'), False),
                                       ('m2.jpg', ('Bagels New York Style', 'frisch belegt nach Wunsch'), False),
                                       ('m3.jpg', ('Smoothies & Shakes', 'für zwischendurch'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 55%', 'm3.jpg': '50% 55%'},
        ubar=[('Seit 2004', 'inhabergeführt'), ('15 Minuten', 'online bestellt, abgeholt'), ('Ab 7 Uhr', 'Mo–Fr geöffnet')],
        ey='Coffee & Beans · The Coffee, Bagel & Sweets Bar · Hildesheim',
        h1='Moin. Schön, <em>dass du hier bist.</em>',
        sub='Seit 2004 steht Coffee & Beans für besten Kaffeegenuss in Hildesheim. Dazu frisch belegte Bagels, leckere Kuchen, Smoothies und Tee, im Laden oder zum Mitnehmen.'))
        + marquee(['Flat White', 'Chai Mocha', 'Zimt Olé', 'Bagels New York Style', 'Smoothies & Milkshakes', 'Pumpkin Spice Latte'], 'wm')
        + cards('karte', 'Coffee. Bagel & Sweets.', 'Kaffee in allen Facetten <em>steht an erster Stelle.</em>', 'Von Espresso bis Chai Mocha, dazu unsere Bagels: Wähle deine Sorte und danach deinen Belag.', [
            ('c1.jpg', 'Kaffee & Espresso', 'Espresso, Cortado, Flat White mit Biomilch, Cappuccino, Caffè Latte und Mocha.', '50% 50%'),
            ('c2.jpg', 'Bagels', 'Lauge-Körner, Vitalkorn, Kürbiskern, Sesam, Jalapeño und mehr, frisch belegt.', '50% 50%'),
            ('c3.jpg', 'Kalte Getränke', 'Smoothies, Milkshakes und unsere Saisongetränke.', '50% 50%'),
            ('c4.jpg', 'Chai, Tee & Schokolade', 'Choc Shock, Chai Mocha und heiße Schokolade für die kalten Tage.', '50% 50%')])
        + angebot('saison', 'Saisongetränke', 'Nur für <em>kurze Zeit.</em>', 'Zu jeder Jahreszeit gibt es bei uns etwas Besonderes im Glas. Kommt vorbei und macht es euch gemütlich.', [
            ('a1.jpg', 'Winter', 'Zimt Olé', 'Mit Spekulatius, Zimt und Kardamom: versüßt euch die Kaffeepause.', '50% 50%'),
            ('a2.jpg', 'Herbst', 'Pumpkin Spice Latte', 'Cremig, würzig und genau richtig für die ersten kühleren Tage.', '50% 50%'),
            ('a3.jpg', 'Sommer', 'Eiskalt & fruchtig', 'Die perfekte Abkühlung für heiße Sommertage.', '50% 50%')])
        + moment('mo.jpg', 'Mit Liebe und Humor führen wir unseren Betrieb <em>und empfangen jeden Gast mit offenem Herzen.</em>', 'Coffee & Beans · Scheelenstraße 14 · Hildesheim', '50% 50%')
        + story('ueber', 'Über uns', 'Echter Kaffee <em>aus Hamburg.</em>', [
            'Gegründet von einem jungen Unternehmer, der es sich zur Aufgabe gemacht hat, den Menschen in der Region den unvergleichlichen Geschmack von echtem Kaffee aus Hamburg näherzubringen. Und das ist gelungen.',
            'Hinter Coffee & Beans stehen viele engagierte Mitarbeiterinnen und Mitarbeiter, die Tag für Tag für eine angenehme und entspannte Atmosphäre sorgen. Und wir suchen Verstärkung: Barista in Teilzeit, auch Quereinstieg.'],
            'st.jpg', 'Coffee & Beans in der Scheelenstraße', tl=[('Seit 2004', 'in Hildesheim'), ('Online', 'bestellen & in 15 Min. abholen')])
        + gallery('eindruecke', 'Eindrücke', 'Gemütlich, hell, <em>mitten in der Stadt.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P5, D5 = '#6b3d1f', '#2a1707'
S = SITES['cab'] = site(
    slug='coffee-and-beans-hildesheim', firma='Coffee & Beans', web='coffeeandbeans.de', fonts='r10daelken', branche='Kaffeebar / Café', du=True,
    logo='logo.png', logo_ft='logo_w.png', og_img='img/m1.jpg', cta='Tisch reservieren',
    title='Coffee & Beans Hildesheim – Kaffee, Bagels & Sweets', desc='Coffee & Beans in Hildesheim seit 2004: Kaffeespezialitäten, frisch belegte Bagels New York Style, Smoothies und Saisongetränke. Scheelenstraße 14, auch zum Mitnehmen.',
    tel='05121 9990510', tel_i='+4951219990510', mail='info@coffeeandbeans.de', adresse='Scheelenstraße 14, 31134 Hildesheim', google=None,
    nav=[('Karte', 'karte'), ('Saison', 'saison'), ('Über uns', 'ueber'), ('Eindrücke', 'eindruecke'), ('Reservieren', 'kontakt')],
    hours=[('Mo – Fr', '7:00 – 18:00 Uhr'), ('Samstag', '8:00 – 18:00 Uhr'), ('Sonn- & Feiertag', '12:00 – 18:00 Uhr')],
    form_h3='Tisch anfragen', form_p='Schreib uns Wunschtag, Uhrzeit und Anzahl der Personen. Wir melden uns und bestätigen deine Reservierung.',
    kt_ey='Besuch uns', kt_h2='Wir freuen uns <em>auf dich.</em>', kt_p='Komm vorbei, reserviere einen Tisch oder bestell online und hol deinen Lieblings-Bagel in 15 Minuten ab.',
    vars=V.format(bg='#f8f4ee', ink='#231308', mute='#5b4a3e', p=P5, dk=D5, s2='#efe5d8', fh='"Oswald",Impact,sans-serif', fb='"Open Sans",system-ui,sans-serif', lh=58),
    css=css_g(P5, D5, KCSS + '.hz h1,.h2{font-weight:500;letter-spacing:.005em}.hz h1 em,.h2 em{font-style:normal}.ft img{background:transparent;padding:0;height:46px}'))
S['css2'] = hz('#efe5d8', '#231308')
S['bot'] = BOTDU('Bea', 'Dein Coffee-&-Beans-Team', 'bei Coffee & Beans', [
    ('Wann habt ihr geöffnet?', 'Montag bis Freitag 7 bis 18 Uhr, Samstag 8 bis 18 Uhr, Sonn- und Feiertage 12 bis 18 Uhr.'),
    ('Kann ich online bestellen?', 'Ja, bestell deinen Bagel, Kaffee oder Smoothie online und hol ihn in bis zu 15 Minuten in der Scheelenstraße 14 ab.'),
    ('Sucht ihr Mitarbeiter?', 'Ja, einen Barista (m/w/d) in Teilzeit, auch Quereinsteiger sind willkommen.')],
    ['#karte', '#saison', '#ueber', '#kontakt'])
S['img'] = {'logo.png': (X + 'cb_logo.png', 240), 'logo_w.png': (C + '64839e72.png', 520, 'alphacrop'),
    'm1.jpg': (C + 'f8115913.jpeg', 1500), 'm2.jpg': (C + 'e0b4b69a.jpg', 1300, (0, 0.12, 1, 0.82)), 'm3.jpg': (C + 'ca38f7d5.jpg', 1400),
    'c1.jpg': (C + '29bca4ac.jpg', 900), 'c2.jpg': (C + '5fe76527.jpg', 900), 'c3.jpg': (C + '45fb9282.jpg', 900), 'c4.jpg': (C + 'fbd27a6a.jpg', 900),
    'a1.jpg': (C + '00c44f50.jpg', 900), 'a2.jpg': (C + '232684d7.jpg', 900), 'a3.jpg': (C + '43372e77.jpg', 900),
    'mo.jpg': (C + '6baf254e.jpg', 1500), 'st.jpg': (C + '921ae49d.jpg', 1000),
    'g1.jpg': (C + '6bc2c3c1.jpg', 1300), 'g2.jpg': (C + '205ec81c.jpg', 1000), 'g3.jpg': (C + '45fb9282.jpg', 900), 'g4.jpg': (C + '9f5c7443.jpg', 900), 'g5.jpg': (C + 'ca38f7d5.jpg', 1400)}
S['body'] = b_cab
S['social'] = [('Instagram', 'https://www.instagram.com/coffeeandbeans/')]
