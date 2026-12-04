"""Akquise-Agent 04.12.2026 (Freitag, Restaurants/Cafés): 5 Betriebe mit aktivem Instagram und schwacher Website.
Texte, Gerichte, Preise, Bilder und Logos stammen von den Originalseiten bzw. deren Aushängen. Keine erfundenen Gerichtsnamen,
Preise oder Stimmen. Google-Sterne werden nicht gezeigt (nicht geprüft)."""
from common import *
SITES = {}
A = R + 'altepost/'; ML = R + 'melounge/b/'; VE = R + 'vesuvio/'; NI = R + 'nino/'; PA = R + 'pades/'

def karte(id, ey, h2, lead, cols, cls='', note=''):
    """Speisekarten-Auszug: cols = [(titel, [(gericht, beschreibung, preis), ...]), ...]"""
    c = ''
    for t, items in cols:
        li = ''.join(f'<li><div><b>{n}</b>{"<small>"+d+"</small>" if d else ""}</div>{"<span>"+p+"</span>" if p else ""}</li>' for n, d, p in items)
        c += f'<div class="kk" data-r><h3>{t}</h3><ul>{li}</ul></div>'
    nt = f'<p class="note" style="margin-top:22px">{note}</p>' if note else ''
    return f'<section class="sec kkx {cls}" id="{id}"><div class="w"><div data-r>{head(ey, h2, lead)}</div><div class="kks">{c}</div>{nt}</div></section>'

def angebot(id, ey, h2, lead, items, cls=''):
    """Saison-Angebote mit Bild: (img, tag, titel, text, pos)"""
    c = ''.join(f'<article class="ao" data-r><figure><img src="img/{i}" alt="{E(t)}" loading="lazy" style="object-position:{p}"><span>{g}</span></figure><div><h3>{t}</h3><p>{x}</p><a class="lnk" href="#kontakt">Jetzt anfragen {AR}</a></div></article>' for i, g, t, x, p in items)
    return f'<section class="sec aos {cls}" id="{id}"><div class="w"><div data-r>{head(ey, h2, lead)}</div><div class="aog">{c}</div></div></section>'

KCSS = '''.kks{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:26px;margin-top:34px}
.kk{background:var(--s);border:1px solid rgba(0,0,0,.08);padding:28px 28px 20px;border-radius:0 0 22px 0}.dk .kk{background:rgba(255,255,255,.05);border-color:rgba(255,255,255,.12)}
.kk h3{font:600 24px/1.15 var(--fh);margin:0 0 14px;color:var(--p)}.kk ul{list-style:none;margin:0;padding:0}
.kk li{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-top:1px dashed rgba(0,0,0,.14)}.dk .kk li{border-color:rgba(255,255,255,.16)}
.kk li b{display:block;font-weight:600}.kk li small{display:block;color:var(--mute);font-size:14px;line-height:1.45;margin-top:2px}.kk li span{white-space:nowrap;font-weight:600;color:var(--ink)}
.aog{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px;margin-top:34px}
.ao{background:#fff;border:1px solid rgba(0,0,0,.08);overflow:hidden;display:flex;flex-direction:column;border-radius:0 0 22px 0}
.ao figure{margin:0;position:relative;aspect-ratio:4/3;overflow:hidden}.ao img{width:100%;height:100%;object-fit:cover}
.ao figure span{position:absolute;left:14px;top:14px;background:var(--p);color:#fff;font:700 11px/1 var(--fb);letter-spacing:.12em;text-transform:uppercase;padding:8px 12px;border-radius:999px}
.ao div{padding:22px 24px 26px;display:flex;flex-direction:column;gap:10px;flex:1}.ao h3{font:600 22px/1.2 var(--fh);margin:0}.ao p{margin:0;color:var(--mute);line-height:1.6;flex:1}
.ao .lnk{display:inline-flex;align-items:center;gap:8px;font-weight:700;color:var(--p);text-decoration:none}.ao .lnk svg{width:18px;height:18px}
@media(max-width:820px){.kk{padding:22px 20px 14px}}'''

# ─────────────── 1 · Alte Post by Paris, Bramsche ───────────────
def b_altepost(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Am Markt 1 · Bramsche', 'Die Alte Post mit Terrasse'), False),
                                       ('m2.jpg', ('Aus unserer Küche', 'Frisch angerichtet'), True),
                                       ('m3.jpg', ('Aus unserer Küche', 'Herzhaft und hausgemacht'), True)],
        pos={'m1.jpg': '50% 60%'}, steam={'m2.jpg': '50%', 'm3.jpg': '48%'},
        ubar=[('Hausgemacht', 'Schnitzel & Burger'), ('Pinsa', 'aus dem Ofen'), ('Mo', 'Ruhetag')],
        ey='Alte Post by Paris · Food · Drinks · Friends',
        h1='Gutes Essen. <em>Gute Gesellschaft.</em>',
        sub='Wirtshausküche mitten in Bramsche: hausgemachte Schnitzel, Burger mit 180 g Rindfleischpatty, Pinsa und Wirtshaus-Gerichte. Direkt am Markt, drinnen gemütlich und draußen auf der Terrasse.'))
        + marquee(['Schnitzel „Alte Post“', 'Bauern-Gröstl-Pfanne', 'Holzfällersteak', 'Spezial-Burger', 'Pinsa „Rucola e Funghi“', 'Alte Post-Caesars Salad', 'Crème brûlée', 'Tiramisu hausgemacht'], 'wm')
        + angebot('saison', 'Jetzt reservieren', 'Die schönste Zeit <em>des Jahres.</em>', 'Grünkohl-Runde mit Freunden, Weihnachten oder Silvester: Wir freuen uns auf Sie. Reservierung unter 05461 9080363 oder info@altepostbramsche.de.', [
            ('a1.jpg', 'Ab 6 Personen', 'Grünkohl-Essen', 'Ab sofort organisieren wir gemütliche Grünkohl-Runden, klassisch mit Kassler, Pinkel und Kohlwurst. Nur auf Vorbestellung, ab 6 Personen.', '50% 50%'),
            ('a2.jpg', '25. Dezember', '1. Weihnachtstag', 'Wir haben geöffnet: Genießen Sie den ersten Weihnachtstag à la carte bei uns in der Alten Post.', '50% 50%'),
            ('a3.jpg', '31. Dezember', 'Silvester', 'À la carte bis 21:00 Uhr, ab 21:00 Uhr feiern wir gemeinsam ins neue Jahr. Feiern Sie mit uns!', '50% 40%')])
        + karte('karte', 'Unsere Karte', 'Wirtshaus, <em>ehrlich gut.</em>', 'Ein Auszug aus unserer Speisekarte. Die vollständige Karte mit allen Allergenen bekommen Sie bei uns im Haus.', [
            ('Hausgemachte Schnitzel', [('Schnitzel „Wiener Art“', '', ''), ('Schnitzel „Jäger Art“', '', ''), ('Schnitzel „Alte Post“', 'Pesto Rosso, Bacon, Käse überbacken', '')]),
            ('Burger', [('Cheeseburger', 'Rindfleischpatty hausgemacht (180 g), Cheddar, Burgersauce', ''), ('Crunch-Chickenburger', 'knuspriges Hähnchenfilet, Coleslaw, Curry-Mango-Sauce', ''), ('Spezial-Burger', 'mit Bacon, Ei und Zwiebelringen', '')]),
            ('Pinsa & Wirtshaus', [('Pinsa „Margherita“', 'Tomatensugo, cremiger Mozzarella, Basilikum', ''), ('Bauern-Gröstl-Pfanne', 'Kasslerscheibe, Nürnberger Würstchen, geröstete Kartoffeln, Spiegelei', ''), ('Holzfällersteak', 'Hausfritten, grüne Bohnen mit Speck', '')])])
        + gallery('kueche', 'Aus unserer Küche', 'Mit Liebe <em>angerichtet.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%'), ('g6.jpg', '', '50% 50%'), ('g7.jpg', '', '50% 50%')])
        + moment('mo.jpg', 'Mittags die kleine Karte, abends gemütlich mit Freunden: <em>Die Alte Post ist Ihr Treffpunkt am Markt.</em>', 'Alte Post by Paris · Am Markt 1 · Bramsche', '50% 55%')
        + story('ueber', 'Über uns', 'Food. Drinks. <em>Friends.</em>', [
            'Die Alte Post steht mitten in Bramsche am Markt. Bei uns treffen sich Familien, Freunde und Kollegen auf ein gutes Essen und ein kühles Getränk, mittags zur kleinen Karte oder abends in gemütlicher Runde.',
            'Unsere Küche kocht Wirtshausklassiker, Burger und Pinsa frisch und hausgemacht. Für Feiern, Grünkohl-Runden und Feiertage reservieren Sie am besten vorab bei uns.'],
            'st.jpg', 'Unsere Bar in der Alten Post', tl=[('Kleine Karte', 'Di–Sa von 12 bis 17:30 Uhr'), ('Lage', 'Am Markt 1, mitten in Bramsche')])
        + contact(s) + footer(s))

P1, D1 = '#b8913f', '#1b1813'
S = SITES['altepost'] = site(
    slug='alte-post-bramsche', firma='Alte Post by Paris', web='altepostbramsche.de', fonts='lucchese', branche='Restaurant / Wirtshaus',
    logo='logo.png', logo_ft='logo_ft.png',
    title='Alte Post by Paris – Restaurant am Markt in Bramsche', desc='Alte Post by Paris in Bramsche: hausgemachte Schnitzel, Burger, Pinsa und Wirtshaus-Gerichte am Markt. Grünkohl-Essen ab 6 Personen, Weihnachten und Silvester à la carte.',
    tel='05461 9080363', tel_i='+4954619080363', mail='info@altepostbramsche.de', adresse='Am Markt 1, 49565 Bramsche', google=None,
    nav=[('Saison', 'saison'), ('Karte', 'karte'), ('Küche', 'kueche'), ('Über uns', 'ueber'), ('Reservieren', 'kontakt')],
    hours=[('Di – Do', '12:00 – 23:00 Uhr'), ('Freitag', '11:00 – 24:00 Uhr'), ('Samstag', '12:00 – 24:00 Uhr'), ('Sonntag', '17:00 – 21:00 Uhr'), ('Montag', 'geschlossen')],
    kt_ey='Reservieren', kt_h2='Wir freuen uns <em>auf Sie.</em>', kt_p='Reservieren Sie telefonisch unter 05461 9080363, per E-Mail an info@altepostbramsche.de oder mit dem Formular.',
    vars=V.format(bg='#faf7f1', ink='#1b1813', mute='#5c554a', p=P1, dk=D1, s2='#f1ebdf', fh='"Cormorant Garamond",Georgia,serif', fb='"Jost",system-ui,sans-serif', lh=54),
    css=css_g(P1, D1, KCSS + '.hd .logo img{background:#1b1813;padding:6px 10px}.ft img{background:transparent!important;padding:0!important}.hz h1{font-weight:600}.kk h3,.gc h3,.ao h3{font-weight:700}'))
S['css2'] = hz('#f1ebdf', '#1b1813')
S['bot'] = BOT('Sophia', 'Ihre Gastgeberin', 'der Alten Post', [
    ('Wann haben Sie geöffnet?', 'Dienstag bis Donnerstag 12 bis 23 Uhr, Freitag 11 bis 24 Uhr, Samstag 12 bis 24 Uhr, Sonntag 17 bis 21 Uhr. Montag ist geschlossen.'),
    ('Gibt es Grünkohl?', 'Ja, wir organisieren Grünkohl-Runden ab 6 Personen, klassisch mit Kassler, Pinkel und Kohlwurst. Nur auf Vorbestellung unter 05461 9080363.'),
    ('Haben Sie an den Feiertagen geöffnet?', 'Am 1. Weihnachtstag haben wir à la carte geöffnet. An Silvester gibt es à la carte bis 21 Uhr, danach feiern wir gemeinsam ins neue Jahr.')],
    ['#saison', '#karte', '#kueche', '#kontakt'])
S['img'] = {'logo.png': (A + 'i/11.png', 600, 'alphacrop'), 'logo_ft.png': (A + 'i/11.png', 400, 'alphacrop'),
    'm1.jpg': (A + 'i/02.jpg', 1600), 'm2.jpg': (A + 'b/g04.jpg', 1600), 'm3.jpg': (A + 'b/g18.jpg', 1600),
    'a1.jpg': (A + 'b/g14.jpg', 900), 'a2.jpg': (A + 'b/09.jpg', 900), 'a3.jpg': (A + 'i/03.jpg', 900),
    'g1.jpg': (A + 'b/g02.jpg', 1200), 'g2.jpg': (A + 'b/g12.jpg', 900), 'g3.jpg': (A + 'b/g06.jpg', 900), 'g4.jpg': (A + 'b/g08.jpg', 900),
    'g5.jpg': (A + 'b/g10.jpg', 1200), 'g6.jpg': (A + 'b/g20.jpg', 900), 'g7.jpg': (A + 'b/08.jpg', 900),
    'mo.jpg': (A + 'i/02.jpg', 1800), 'st.jpg': (A + 'i/03.jpg', 1200)}
S['body'] = b_altepost
S['social'] = [('Instagram', 'https://www.instagram.com/altepostbramsche/')]

# ─────────────── 2 · Me Lounge, Hameln (Du-Form wie im Original) ───────────────
def b_melounge(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Restaurant', 'Lieblingsgerichte aus unserer Küche'), True),
                                       ('m2.jpg', ('Café', 'Kaffee & Kuchen, täglich 14 – 18 Uhr'), False),
                                       ('m3.jpg', ('Bar', 'Ein Glas Wein mit Blick auf die Weser'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 60%', 'm3.jpg': '50% 45%'}, steam={'m1.jpg': '45%'},
        ubar=[('Täglich', 'ab 9 Uhr geöffnet'), ('Sa, So & Feiertag', 'Frühstücksbuffet'), ('Weserblick', 'Terrasse am Wasser')],
        ey='Me Lounge Hameln · Café · Bar · Restaurant',
        h1='Dein Tag <em>an der Weser.</em>',
        sub='Frühstück, Kaffee und Kuchen, Bowls, Pizza, Tapas und Cocktails mit direktem Blick auf die Weser. Kleine Gäste und vierbeinige Freunde sind bei uns herzlich willkommen.'))
        + marquee(['Neue Winterkarte', 'Frühstücksbuffet', 'Kaffee & Kuchen', 'Bowls & Salate', 'Pizza', 'Spanische Tapas', 'Cocktails', 'Happy Hour ab 22 Uhr'], 'wm')
        + cards('lounge', 'Café · Bar · Restaurant', 'Eine Lounge, <em>drei Welten.</em>', 'Von morgens bis spät: Bei uns findest du für jeden Moment das Passende.', [
            ('c1.jpg', 'Frühstück', 'Am Wochenende und an Feiertagen gibt es unser Frühstücksbuffet, unter der Woche Frühstück à la carte, von der Frühstücksbowl bis zum French Toast.', '50% 50%'),
            ('c2.jpg', 'Café', 'Täglich von 14 bis 18 Uhr unser Kaffee- und Kuchenangebot: ein Stück Kuchen aus unserer großen Auswahl und ein Heißgetränk.', '50% 50%'),
            ('c3.jpg', 'Restaurant', 'Spanische Tapas oder lieber italienische Pizza? Bei uns findest du für jeden Geschmack das Passende, auch für die kleinen Gäste.', '50% 50%'),
            ('c4.jpg', 'Bar', 'Klassiker und neue Kreationen aus unserer eigenen Cocktailküche. Jeden Abend ab 22 Uhr Happy Hour.', '50% 50%')])
        + moment('mo.jpg', 'Ein Sonntagsausflug, ein Treffen mit Freunden oder einfach mal allein: <em>Genieß unseren schönen Blick auf die Weser.</em>', 'Me Lounge · Am Stockhof 2 · Hameln', '50% 55%')
        + svc('feiern', 'Events & Feiern', 'Dein Fest <em>bei uns.</em>', 'Wir richten auch gern dein Event aus. Schreib uns an info@melounge-hameln.de oder ruf an unter 05151 40792-80.', [
            ('Hochzeit & Taufe', 'Feiere die großen Momente mit Familie und Freunden in der Me Lounge.'),
            ('Junggesellenabschied', 'Cocktails, gutes Essen und Platz für die ganze Gruppe.'),
            ('Babyparty', 'Ein entspannter Nachmittag mit Kaffee, Kuchen und deinen Liebsten.'),
            ('Festtage', 'Festtagsbuffet, Christmas Party und Specials: Alle aktuellen Angebote auf Instagram.')])
        + gallery('eindruecke', 'Eindrücke', 'Komm vorbei, <em>wir freuen uns.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%'), ('g6.jpg', '', '50% 30%'), ('g7.jpg', '', '50% 50%')])
        + story('willkommen', 'Für alle', 'Klein, groß <em>und vierbeinig.</em>', [
            'Bei einem Familienbesuch kannst du dir einen Tisch neben der Kinderspielecke reservieren oder einen unserer Kinderstühle an den Tisch stellen. Unser kompletter Innenbereich ist barrierefrei.',
            'Ist die Portion einmal zu groß, packen wir dir dein Essen gerne für zu Hause ein. Und wenn du lieber daheim genießt: Wir liefern über Lieferando.'],
            'st.jpg', 'Unsere Kinderspielecke', tl=[('Parken', 'Rattenfänger-Tiefgarage oder Parkplatz Ruthenstraße'), ('Reservierung', 'mind. 24 Stunden vorher, Terrasse ohne Reservierung')])
        + contact(s) + footer(s))

P2, D2 = '#c4622d', '#2a211c'
S = SITES['melounge'] = site(
    slug='me-lounge-hameln', firma='Me Lounge Hameln', web='melounge-restaurant.de', fonts='melenberg', branche='Café, Bar & Restaurant', du=True,
    logo_txt='Me Lounge<small>Café · Bar · Restaurant</small>',
    title='Me Lounge Hameln – Café, Bar & Restaurant an der Weser', desc='Me Lounge Hameln: Frühstücksbuffet, Kaffee & Kuchen, Bowls, Pizza, Tapas und Cocktails mit Blick auf die Weser. Kinder und Hunde willkommen.',
    tel='05151 40792-80', tel_i='+4951514079280', mail='info@melounge-hameln.de', adresse='Am Stockhof 2, 31785 Hameln', google=None,
    nav=[('Lounge', 'lounge'), ('Feiern', 'feiern'), ('Eindrücke', 'eindruecke'), ('Reservieren', 'kontakt')],
    hours=[('So – Do', '9:00 – 23:00 Uhr'), ('Fr – Sa', '9:00 Uhr – open end'), ('Frühstücksbuffet', 'Sa, So & Feiertage')],
    form_p='Sag uns Wunschtag, Uhrzeit und wie viele ihr seid. Wir bestätigen dir deine Reservierung, meist am Tagesende.',
    kt_ey='Reservieren', kt_h2='Wir halten dir <em>einen Platz frei.</em>', kt_p='Online-Reservierungen bitte mindestens 24 Stunden im Voraus. Plätze auf der Terrasse reservieren wir nicht.',
    vars=V.format(bg='#fbf6f0', ink='#2a211c', mute='#64574d', p=P2, dk=D2, s2='#f4e8dc', fh='"Instrument Serif",Georgia,serif', fb='"Manrope",system-ui,sans-serif', lh=46),
    css=css_g(P2, D2, '.hz h1{font-weight:400;letter-spacing:-.01em}.gc h3,.gm p{font-weight:400}'))
S['css2'] = hz('#f4e8dc', '#2a211c')
S['bot'] = dict(name='Mia', tag='Dein Me-Lounge-Team', hello='Hey! Ich bin <b>Mia</b>. Soll ich dir kurz zeigen, was dich in der Me Lounge erwartet?',
    hi='Hi, ich bin Mia von der Me Lounge. Wobei kann ich helfen?', qa=[
    ['Wann habt ihr geöffnet?', 'Sonntag bis Donnerstag von 9 bis 23 Uhr, Freitag und Samstag ab 9 Uhr bis open end.'],
    ['Wann gibt es Frühstücksbuffet?', 'Samstags, sonntags und an gesetzlichen Feiertagen in Niedersachsen, in zwei Zeiten: 9 bis 11:30 Uhr oder 12 bis 14:30 Uhr. Reservier dir gern vorher einen Platz.'],
    ['Darf mein Hund mit?', 'Klar! Kleine Gäste und vierbeinige Freunde sind bei uns willkommen. Für Familien gibt es eine Kinderspielecke.']],
    tour=[['#lounge'], ['#feiern'], ['#eindruecke'], ['#kontakt']])
S['img'] = {'m1.jpg': (ML + '13.jpg', 1600), 'm2.jpg': (ML + '11.jpg', 1400), 'm3.jpg': (ML + '46.jpg', 1400),
    'c1.jpg': (ML + '34.jpg', 900), 'c2.jpg': (ML + '16.jpg', 900), 'c3.jpg': (ML + '28.jpg', 900), 'c4.jpg': (ML + '24.jpg', 900),
    'mo.jpg': (ML + '08.jpg', 1920), 'g1.jpg': (ML + '33.jpg', 1200), 'g2.jpg': (ML + '14.jpg', 900), 'g3.jpg': (ML + '43.jpg', 900), 'g4.jpg': (ML + '44.jpg', 900),
    'g5.jpg': (ML + '50.jpg', 1400), 'g6.jpg': (ML + '47.jpg', 900), 'g7.jpg': (ML + '32.jpg', 900), 'st.jpg': (ML + '41.jpg', 1000)}
S['body'] = b_melounge
S['social'] = [('Instagram', 'https://www.instagram.com/me_lounge/'), ('Facebook', 'https://de-de.facebook.com/meloungehameln')]

# ─────────────── 3 · Ristorante Vesuvio, Lemgo ───────────────
def b_vesuvio(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Aus dem Steinofen', 'Pizza wie in Neapel'), True),
                                       ('m2.jpg', ('Unser Ristorante', 'Im über 600 Jahre alten Haus in der Papenstraße'), False),
                                       ('m3.jpg', ('Vino', 'Ausgewählte Getränke zum Essen'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 50%'}, steam={'m1.jpg': '50%'},
        ubar=[('Seit 1975', 'in Lemgo'), ('3. Generation', 'la famiglia'), ('Mo', 'Ruhetag')],
        ey='Ristorante Vesuvio · Italiano seit 1975 · Lemgo',
        h1='La famiglia <em>e tutto è perfetto.</em>',
        sub='Familie ist das, was das Ristorante Vesuvio ausmacht. Ein Erfolgsrezept, das bereits in dritter Generation und seit 1975 mit Herz und Leidenschaft gelebt wird.'))
        + marquee(['Steinofenpizza', 'Pasta', 'Ofenspezialitäten', 'Fisch', 'Fleisch', 'Vegetarisch', 'Trüffel-Empfehlungen', 'Il caffè'], 'wm')
        + karte('empfehlungen', 'Unsere Empfehlungen', 'Frisch gehobelter <em>schwarzer Trüffel.</em>', 'Aktuell auf unserer Karte. Unsere Speisen sind auch zur Abholung außer Haus verfügbar, kein Lieferdienst.', [
            ('Zum Beginn', [('Duetto di Antipasti', '½ Vitello tonnato, ½ Carpaccio vom Rind mit Rucola, Pinienkernen, Parmesan & frisch gehobeltem schwarzen Trüffel', '21,00 €'),
                            ('Pizza Bianca', 'mit italienischer Napoli-Salami, Cherrytomaten, Rucola, Burrata & schwarzem Trüffel', '22,50 €')]),
            ('Primi & Secondi', [('Safran-Trüffel-Risotto', 'mit Rinderfiletspitzen & Frühlingszwiebeln', '22,00 €'), ('Ravioli mit Trüffelfüllung', 'mit Cherrytomaten, Champignons, Rucola, Parmesan & schwarzem Trüffel', '25,00 €'),
                                 ('Rinderfilet in cremiger Trüffelsoße', 'mit Pommes & Trüffelmayonnaise', '39,50 €')]),
            ('Dolce', [('Orangen-Zimt-Panna-Cotta', '', '10,00 €'), ('Apfel-Zimt-Panna-Cotta', 'fruchtiger Apfel, feiner Zimt und cremige Panna Cotta', '')])],
            note='Tischreservierungen nur telefonisch unter 05261 3650.')
        + angebot('geschenke', 'Geschenkideen', 'Ein Stück Italien <em>zum Verschenken.</em>', 'Gerade jetzt in der Vorweihnachtszeit: Gutscheine, Präsentboxen und unser eigener Kaffee.', [
            ('a1.jpg', 'Gutschein', 'Vesuvio Gutschein', 'Verschenken Sie eine unvergessliche Zeit und ein ausgezeichnetes Essen in unserem Ristorante. Digital von 10 bis 200 Euro.', '50% 50%'),
            ('a2.jpg', 'Präsentbox', 'Präsentkorb nach Wunsch', 'Stellen Sie Ihre Box aus unseren italienischen Spezialitäten zusammen: Wein, Öl, Balsamico, Kaffee und mehr. Jetzt auch bei EDEKA Voth in Lemgo-Brake.', '50% 50%'),
            ('a3.jpg', 'Vesuvio Caffè', 'Unser Kaffee für Zuhause', '80 % Arabica und 20 % Robusta: vollmundiges Aroma, angenehme Intensität und eine samtige Crema. Ein Espresso wie in Italien.', '50% 50%')])
        + moment('mo.jpg', 'Lehnen Sie sich zurück und verkürzen Sie die Wartezeit auf Ihre frisch zubereiteten Speisen <em>mit einem Aperitif.</em>', 'Ristorante Vesuvio · Papenstraße 32 · Lemgo', '50% 60%')
        + story('tradition', 'Tradition', 'Von Neapel <em>nach Lemgo.</em>', [
            'Das Restaurant wurde 1975 in der Breiten Straße von Emilia und Tommaso Munno gegründet. Sie stammen aus Neapel, der Heimat der „vera Pizza Napoletana“. Genau wie der Vesuv stehen die original Steinofenpizza und „il caffè“ für Neapel.',
            '1988 zog das Vesuvio in sein heutiges, über 600 Jahre altes und denkmalgeschütztes Haus in der Papenstraße. Heute führen Tiziana und Giuseppe Cannetti die Tradition in dritter Generation weiter.'],
            'st.jpg', 'Unser Gastraum in der Papenstraße', tl=[('1975', 'Gründung in der Breiten Straße'), ('1988', 'Umzug in die Papenstraße'), ('Heute', 'Tiziana & Giuseppe Cannetti')])
        + gallery('eindruecke', 'Eindrücke', 'Stilvolles Ambiente, <em>hervorragende Küche.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 30%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P3, D3 = '#8e3b2f', '#2e2522'
S = SITES['vesuvio'] = site(
    slug='vesuvio-lemgo', firma='Ristorante Vesuvio', web='vesuvio-lemgo.de', fonts='elia', branche='Italienisches Restaurant',
    logo='logo.png',
    title='Ristorante Vesuvio Lemgo – Italiano seit 1975', desc='Ristorante Vesuvio in Lemgo: italienische Küche in dritter Generation seit 1975. Steinofenpizza, Pasta, Trüffel-Empfehlungen, Gutscheine und Präsentboxen.',
    tel='05261 3650', tel_i='+4952613650', mail='', adresse='Papenstraße 32, 32657 Lemgo', google=None,
    nav=[('Empfehlungen', 'empfehlungen'), ('Geschenke', 'geschenke'), ('Tradition', 'tradition'), ('Reservieren', 'kontakt')],
    hours=[('Di – Sa', '12:00 – 14:30 Uhr'), ('', '17:30 – 22:30 Uhr'), ('Sonntag', '17:30 – 21:30 Uhr'), ('Montag', 'Ruhetag')],
    form_p='Schreiben Sie uns Wunschtag, Uhrzeit und Personenzahl. Wir rufen Sie zurück und bestätigen Ihren Tisch.',
    kt_ey='Reservieren', kt_h2='Wir freuen uns <em>über Ihren Besuch.</em>', kt_p='Tischreservierungen nehmen wir telefonisch an. Bitte haben Sie Verständnis, wenn wir in den Stoßzeiten zuerst für unsere Gäste im Restaurant da sind. Küche Di–Sa bis 21:30 Uhr, So bis 21:00 Uhr.',
    vars=V.format(bg='#faf6f3', ink='#2e2522', mute='#6a5d57', p=P3, dk=D3, s2='#efe2db', fh='"Gilda Display",Georgia,serif', fb='"Mulish",system-ui,sans-serif', lh=50),
    css=css_g(P3, D3, KCSS + '.ao{background:#fff}'))
S['css2'] = hz('#efe2db', '#2e2522')
S['bot'] = BOT('Giulia', 'Ihre Gastgeberin', 'im Vesuvio', [
    ('Wann haben Sie geöffnet?', 'Dienstag bis Samstag 12 bis 14:30 und 17:30 bis 22:30 Uhr, Küche bis 21:30 Uhr. Sonntag 17:30 bis 21:30 Uhr, Küche bis 21 Uhr. Montag ist Ruhetag.'),
    ('Wie reserviere ich?', 'Tischreservierungen nehmen wir telefonisch an: 05261 3650.'),
    ('Kann ich Essen abholen?', 'Ja, unsere Speisen gibt es auch zur Abholung außer Haus. Einen Lieferdienst haben wir nicht.')],
    ['#empfehlungen', '#geschenke', '#tradition', '#kontakt'])
S['img'] = {'logo.png': (VE + 'i/01.png', 500, 'trimalpha'),
    'm1.jpg': (VE + 'i/13.jpg', 1440), 'm2.jpg': (VE + 'i/08.jpg', 903), 'm3.jpg': (VE + 'i/14.jpg', 960),
    'a1.jpg': (VE + 'i/12.png', 900, '#efe2db'), 'a2.jpg': (VE + 'i/05.jpg', 1000), 'a3.jpg': (VE + 'i/04.png', 600, '#efe2db'),
    'mo.jpg': (VE + 'i/34.jpg', 1920), 'st.jpg': (VE + 'i/08.jpg', 903),
    'g1.jpg': (VE + 'i/09.jpg', 900), 'g2.jpg': (VE + 'i/14.jpg', 900), 'g3.jpg': (VE + 'i/02.png', 700, '#ffffff'), 'g4.jpg': (VE + 'i/23.jpg', 700), 'g5.jpg': (VE + 'i/22.jpg', 1024)}
S['body'] = b_vesuvio
S['social'] = [('Instagram', 'https://www.instagram.com/vesuvioristorante/')]

# ─────────────── 4 · Café NINO, Nordhorn ───────────────
def b_nino(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Mittags-Buffet', 'Jeden Tag frisch kreiert'), True),
                                       ('m2.jpg', ('Café NINO', 'Im Industriedenkmal NINO-Hochbau'), False),
                                       ('m3.jpg', ('Kaffee + Kuchen', 'Selbstgebackene Torten'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 55%'}, steam={'m1.jpg': '50%'},
        ubar=[('Di – So', 'ab 9 Uhr'), ('Bis 120', 'Gäste für Feiern'), ('Bis 370', 'Personen bei Tagungen')],
        ey='Café NINO · Café · Bar · Restaurant · Nordhorn',
        h1='Frische Speisen <em>zu jeder Tageszeit.</em>',
        sub='Frühstück mit selbstgebackenem Brot, ein wechselndes Mittags-Buffet, Kaffee und Kuchen am Nachmittag und abends Themen-Buffets: im Café NINO im Industriedenkmal.'))
        + angebot('advent', 'Advent & Weihnachten', 'Genießt die Adventszeit <em>im Café NINO.</em>', 'Diese Abende und Vormittage sind sehr beliebt. Bitte reservieren Sie rechtzeitig unter 05921 7263512 oder info@cafe-nino.de.', [
            ('a1.jpg', '16.12.2026', 'Advents-Buffet', 'Für alle Fans der weihnachtlichen Küche: ab 18:30 Uhr, als Gruppe oder zu zweit. 38,90 € pro Person.', '50% 50%'),
            ('a2.jpg', 'Adventssonntage', 'Frühstücken im Advent', 'An allen vier Adventssonntagen unser großes Frühstücks-Buffet. 24,50 € pro Person inklusive aller Heißgetränke.', '50% 50%'),
            ('a3.jpg', '25. & 26.12.', 'Weihnachtsfrühstück', 'Am 1. und 2. Weihnachtstag bieten wir wieder unser großes Frühstücks-Buffet an. 26,50 € pro Person inklusive aller Heißgetränke.', '50% 50%')])
        + cards('angebot', 'Den ganzen Tag', 'Vom Frühstück <em>bis zum Abend.</em>', 'Bestellungen und Reservierungen nehmen wir gern unter 05921 7263512 entgegen.', [
            ('c1.jpg', 'Frühstück', 'Kleines Frühstück oder belegte Brötchen, gern auch zum Mitnehmen. Selbstgebackenes Brot, Marmeladen aus eigener Herstellung. Sonntags Frühstücks-Buffet.', '50% 50%'),
            ('c2.jpg', 'Mittags-Buffet', 'Di bis Fr von 12 bis 14 Uhr: wechselnde, vegetarische und saisonale Gerichte, dazu ein großes Salatbuffet und unsere Bistrokarte.', '50% 50%'),
            ('c3.jpg', 'Kaffee + Kuchen', 'Selbstgebackene Torten und Küchlein, dazu eine gute Tasse Kaffee. Im Sommer ergänzt durch unsere Eistheke.', '50% 50%'),
            ('c4.jpg', 'Event-Restaurant', 'Donnerstag bis Samstag bieten wir abends verschiedene Themen-Buffets an. Um Reservierung wird gebeten.', '50% 50%')])
        + moment('mo.jpg', 'Genießen und Feiern im Industriedenkmal: <em>Bei uns ist immer was los!</em>', 'Café NINO · NINO-Allee 11 · Nordhorn', '50% 50%')
        + story('feiern', 'Feiern & Tagen', 'Ihr Fest <em>im NINO-Hochbau.</em>', [
            'Für Firmen- und Familienfeiern finden gut 120 Gäste bequem Platz. Mit dem benachbarten Manz-Saal sind auch größere Ereignisse im NINO-Hochbau möglich.',
            'Der 1924 von P. J. Manz entworfene Spinnereihochbau bietet vier Tagungsräume auf zwei Ebenen, rund 550 qm und Platz für bis zu 370 Personen. Verpflegung von Fingerfood bis Mittagessen kommt vom Grafschafter Landservice.'],
            'st.jpg', 'Festlich eingedeckt im NINO-Hochbau', tl=[('Feiern', 'Geburtstag, Hochzeit, Trauerfeier, Firmenfeier'), ('Tagungen', 'Fachtagung, Seminar, Empfang, Kongress')])
        + gallery('galerie', 'Galerie', 'Am Abend, mittags <em>oder zum Frühstück.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%'), ('g6.jpg', '', '50% 40%'), ('g7.jpg', '', '50% 50%')])
        + svc('rebowl', 'Nachhaltig', 'Mittagessen <em>zum Mitnehmen.</em>', 'Unsere Mittagsgerichte gibt es auch to go, auf Wunsch im REBOWL-Mehrwegbehälter. Pfand 5 Euro, beim nächsten Mal einfach wieder mitbringen.', [
            ('Auslaufsicher', 'Sicher transportieren, ins Büro oder nach Hause.'), ('Mikrowellentauglich', 'Einfach aufwärmen und genießen.'), ('Spülmaschinenfest', 'Ohne Verfärbungen, immer wieder nutzbar.'), ('Nachhaltig', 'Weniger Einwegmüll in Nordhorn.')], 'alt')
        + contact(s) + footer(s))

P4, D4 = '#e2730f', '#3a2216'
S = SITES['nino'] = site(
    slug='cafe-nino-nordhorn', firma='Café NINO', web='cafe-nino.de', fonts='auszeit', branche='Café & Restaurant',
    logo='logo.png',
    title='Café NINO Nordhorn – Frühstück, Mittags-Buffet, Kaffee & Kuchen', desc='Café NINO im NINO-Hochbau Nordhorn: Frühstück, Mittags-Buffet, selbstgebackene Kuchen, Themen-Buffets, Feiern bis 120 Gäste und Tagungen.',
    tel='05921 7263512', tel_i='+4959217263512', mail='info@cafe-nino.de', adresse='NINO-Allee 11, 48529 Nordhorn', google=None,
    nav=[('Advent', 'advent'), ('Angebot', 'angebot'), ('Feiern', 'feiern'), ('Galerie', 'galerie'), ('Reservieren', 'kontakt')],
    hours=[('Di – Fr', '9:00 – 17:00 Uhr'), ('Sonntag', '9:30 – 17:00 Uhr'), ('Abend-Events', 'Do – Sa nach Programm'), ('Montag', 'Ruhetag')],
    form_lbl='Personen', form_opts=['1–2 Personen', '3–4 Personen', '5–6 Personen', 'Größere Gruppe / Feier', 'Tagung'],
    kt_ey='Reservieren', kt_h2='Wir freuen uns <em>auf Ihre Anfrage.</em>', kt_p='Ob Tischreservierung, Familienfeier, Fachtagung, Seminar oder Kongress: Rufen Sie uns an oder nutzen Sie das Formular.',
    vars=V.format(bg='#fbf7f2', ink='#2d1d13', mute='#66574b', p=P4, dk=D4, s2='#f5eadf', fh='"Libre Caslon Text",Georgia,serif', fb='"DM Sans",system-ui,sans-serif', lh=52),
    css=css_g(P4, D4, KCSS + '.ft img{background:#fff}'))
S['css2'] = hz('#f5eadf', '#2d1d13')
S['bot'] = BOT('Nina', 'Ihre Gastgeberin', 'im Café NINO', [
    ('Wann haben Sie geöffnet?', 'Dienstag bis Freitag 9 bis 17 Uhr, Sonntag ab 9:30 Uhr. Montag ist Ruhetag. Abends bieten wir Donnerstag bis Samstag Themen-Buffets an.'),
    ('Wann gibt es das Advents-Buffet?', 'Am 16.12.2026 ab 18:30 Uhr, 38,90 € pro Person. An allen vier Adventssonntagen gibt es unser Frühstücks-Buffet für 24,50 € inklusive Heißgetränke.'),
    ('Kann ich bei Ihnen feiern?', 'Gern! Im Café finden gut 120 Gäste Platz, mit dem Manz-Saal auch mehr. Für Tagungen stehen im NINO-Hochbau vier Räume für bis zu 370 Personen bereit.')],
    ['#advent', '#angebot', '#feiern', '#kontakt'])
S['img'] = {'logo.png': (NI + 'i/01.png', 420, 'alphacrop'),
    'm1.jpg': (NI + 'i/26.jpg', 1600), 'm2.jpg': (NI + 'i/06.jpg', 1600), 'm3.jpg': (NI + 'i/52.jpg', 1600),
    'a1.jpg': (NI + 'i/39.jpg', 900), 'a2.jpg': (NI + 'i/29.jpg', 900), 'a3.jpg': (NI + 'i/43.jpg', 900),
    'c1.jpg': (NI + 'i/24.jpg', 900), 'c2.jpg': (NI + 'i/21.jpg', 900), 'c3.jpg': (NI + 'i/52.jpg', 900), 'c4.jpg': (NI + 'i/22.jpg', 900),
    'mo.jpg': (NI + 'i/40.jpg', 1800), 'st.jpg': (NI + 'i/50.jpg', 1200),
    'g1.jpg': (NI + 'i/20.jpg', 1200), 'g2.jpg': (NI + 'i/37.jpg', 900), 'g3.jpg': (NI + 'i/39.jpg', 900), 'g4.jpg': (NI + 'i/29.jpg', 900),
    'g5.jpg': (NI + 'i/47.jpg', 1200), 'g6.jpg': (NI + 'i/38.jpg', 900), 'g7.jpg': (NI + 'i/79.jpg', 900)}
S['body'] = b_nino
S['social'] = [('Instagram', 'https://www.instagram.com/cafe.nino.nordhorn/')]

# ─────────────── 5 · Pades Restaurant, Verden ───────────────
def b_pades(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Meine Küche', 'Reines Handwerk, ohne Convenience'), False),
                                       ('m2.jpg', ('Restaurant', 'Die „Gute Stube“ am Domplatz'), False),
                                       ('m3.jpg', ('Garten', '13 alte Bäume an der Stadtmauer'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'},
        ubar=[('Seit 1992', 'in Verden'), ('Bib Gourmand', 'vom Guide Michelin'), ('Alle 4 Wochen', 'eine neue Karte')],
        ey='Pades Restaurant · Verden (Aller)',
        h1='Das Lernen <em>hört nie auf.</em>',
        sub='Saisonale, regionale Küche, handwerklich gekocht und jeden Monat neu gedacht. Im historischen Haus am Domplatz und im verwunschenen Garten an Verdens Stadtmauer.'))
        + video('film', 'Fisch-Küche', 'Kochen mit <em>Wolfgang Pade.</em>', 'Ein Ausschnitt aus unserem Fisch-Tutorial: Dorade mit Knusperschuppen.', 'film.mp4', 'film.jpg')
        + angebot('weihnachten', 'Weihnachten', 'Entspannte Feiertage <em>mit Pades.</em>', 'Bestellungen für die Feiertage bis zum 15.12.2026 an kontakt@pades.de.', [
            ('a1.jpg', 'Bis 15.12.', 'Weihnachten to go', 'Gut vorbereitete Abholgerichte, die sich zu Hause unaufwändig auf den Tisch bringen lassen. Dazu eine kleine Weinempfehlung.', '50% 35%'),
            ('a2.jpg', 'Zum Abholen', 'Saucen & Gewürze', 'Fertig reduzierte dunkle Saucen von Ente, Reh oder Kalb, vakuumiert in Portionen oder literweise. Dazu unsere Gewürzmischungen.', '50% 50%'),
            ('a3.jpg', 'Gutschein', 'Menüs & Kochkurse', 'Gutscheine für Menüs oder Kochkurse: das Geschenk für alle, die gutes Essen lieben. Bestellung telefonisch oder per E-Mail.', '50% 50%')])
        + story('kueche', 'Meine Küche', 'Saisonal, regional, <em>immer verändert.</em>', [
            'Unsere Gäste sind es gewöhnt, alle vier Wochen eine neue Speisekarte vorzufinden. Saisonale Klassiker kommen wieder, aber immer verändert. Fixpunkte sind die strikt saisonalen Angebote unserer Erzeuger aus der Region.',
            'Convenience Food kommt für uns niemals in Frage. Von 1993 bis 2010 trug das Haus einen Michelin-Stern, heute vergibt der Michelin regelmäßig den Bib Gourmand. Unsere Küche bleibt reines Handwerk.'],
            'st.jpg', 'Wolfgang Pade', tl=[('1992', 'Eröffnung von Pades Restaurant'), ('1993 – 2010', 'ein Michelin-Stern'), ('Team', 'rund 20 Leute, viele seit Jahrzehnten')])
        + cards('raeume', 'Unser Haus', 'Vier Räume, <em>ein Gefühl.</em>', 'Bei gutem Wetter servieren wir im Garten. Die Tische sind abends, zumindest an den Wochenenden, meist ausverkauft.', [
            ('r1.jpg', 'Restaurant', 'Die frühere „Gute Stube“: Intarsien-Eichenparkett von 1900, Decken-Stuck, hohe Doppelfenster und Art-Deco-Möbel.', '50% 50%'),
            ('r2.jpg', 'Bistro', 'Holzdecke von 1895 in fast vier Metern Höhe, Jugendstilfliesen am Tresen und Platz für 26 Gäste.', '50% 50%'),
            ('r3.jpg', 'Garten', '13 alte Bäume, hohe Ziegelmauern und hinten Verdens Original-Stadtmauer von 1200. Von der Straße aus nicht zu sehen.', '50% 50%')], 'alt')
        + svc('feiern', 'Catering & Feiern', 'Ihr Fest, <em>handwerklich gekocht.</em>', 'Drinnen oder im Garten finden maximal 95 Personen Platz. Gerne nehmen wir Ihre Terminwünsche für Besprechungen entgegen.', [
            ('Feiern im Haus', 'Hochzeiten, Geburtstage und Tagungen, mit schlichter Holztischoptik oder festlich weiß eingedeckt.'),
            ('BBQ & Front-Cooking', 'Lockere BBQs, mobile Stationen oder „Flying Fingerfood“ mit korrespondierenden Weinen.'),
            ('Rent-a-cook', 'Unser Küchenchef kocht bei Ihnen zu Hause, vom BBQ bis zum Menü, ab zwei Personen.'),
            ('Catering', 'Für 2 bis 2000 Personen, in Firmen, Event-Locations oder auf der grünen Wiese.')])
        + gallery('eindruecke', 'Eindrücke', 'Pades <em>am Domplatz.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P5, D5 = '#b3262c', '#1f1b18'
S = SITES['pades'] = site(
    slug='pades-restaurant-verden', firma='Pades Restaurant', web='pades.de', fonts='kraemer', branche='Restaurant & Catering',
    logo='logo.png',
    title='Pades Restaurant Verden – saisonale Küche am Domplatz', desc='Pades Restaurant in Verden (Aller): saisonale, regionale Küche von Wolfgang Pade, Bib Gourmand, Garten an der Stadtmauer, Catering, Kochkurse und Weihnachten to go.',
    tel='04231 3060', tel_i='+4942313060', mail='info@pades.de', adresse='Grüne Straße 15, 27283 Verden (Aller)', google=None,
    nav=[('Film', 'film'), ('Weihnachten', 'weihnachten'), ('Küche', 'kueche'), ('Räume', 'raeume'), ('Reservieren', 'kontakt')],
    hours=[('Mi – Sa', 'ab 17:45 Uhr'), ('Sonntag', 'ab 12:00 & ab 17:45 Uhr'), ('Mo & Di', 'Ruhetage')],
    form_lbl='Anlass', form_opts=['Tisch für 2', 'Tisch für 3–4', 'Größere Runde', 'Feier / Catering', 'Kochkurs / Gutschein'],
    kt_ey='Reservieren', kt_h2='Wir freuen uns <em>auf Sie.</em>', kt_p='Bitte haben Sie Verständnis, dass wir uns vorbehalten, ob wir drinnen oder draußen servieren. Über dem Restaurant wartet außerdem unsere Ferienwohnung mit Blick auf den Verdener Dom.',
    vars=V.format(bg='#f8f6f2', ink='#1f1b18', mute='#5f5852', p=P5, dk=D5, s2='#ede8df', fh='"Bodoni Moda",Georgia,serif', fb='"Jost",system-ui,sans-serif', lh=64),
    css=css_g(P5, D5, KCSS + '.hz h1{font-weight:500}.ft img{background:transparent!important;padding:0!important}'))
S['css2'] = hz('#ede8df', '#1f1b18')
S['bot'] = BOT('Nancy', 'Ihre Gastgeberin', 'bei Pades', [
    ('Wann haben Sie geöffnet?', 'Mittwoch bis Samstag ab 17:45 Uhr, sonntags mittags ab 12 Uhr und abends ab 17:45 Uhr. Montag und Dienstag sind Ruhetage.'),
    ('Gibt es Weihnachten to go?', 'Ja, unsere Abholgerichte für die Feiertage können Sie bis zum 15.12.2026 unter kontakt@pades.de bestellen, dazu Saucen, Gewürze und Gutscheine.'),
    ('Kann ich bei Ihnen feiern?', 'Gern, drinnen oder im Garten für maximal 95 Personen. Außerdem bieten wir Catering, BBQs und Rent-a-cook an.')],
    ['#film', '#weihnachten', '#kueche', '#kontakt'])
S['img'] = {'logo.png': (PA + 'logo.png', 300, 'alphacrop'), 'film.mp4': (PA + 'clip.mp4', 0), 'film.jpg': (PA + 'clip_poster.jpg', 1280),
    'm1.jpg': (PA + 'b/23.jpg', 1600), 'm2.jpg': (PA + 'b/12.jpg', 1800), 'm3.jpg': (PA + 'b/18.jpg', 1000),
    'a1.jpg': (PA + 'b/04.png', 900), 'a2.jpg': (PA + 'b/43.jpg', 900), 'a3.jpg': (PA + 'b/24.jpg', 900),
    'st.jpg': (PA + 'b/59.jpg', 1200), 'r1.jpg': (PA + 'b/13.jpg', 900), 'r2.jpg': (PA + 'b/26.jpg', 900), 'r3.jpg': (PA + 'b/20.jpg', 900),
    'g1.jpg': (PA + 'b/34.jpg', 1000), 'g2.jpg': (PA + 'b/27.jpg', 900), 'g3.jpg': (PA + 'b/36.jpg', 900), 'g4.jpg': (PA + 'b/11.jpg', 900), 'g5.jpg': (PA + 'b/21.jpg', 1000)}
S['body'] = b_pades
S['social'] = [('Instagram', 'https://www.instagram.com/fischkopppade/')]
