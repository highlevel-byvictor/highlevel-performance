"""Akquise-Agent 11.12.2026 (Freitag, Restaurants/Cafés): 5 Betriebe mit schwacher Website.
Texte, Gerichte, Preise, Bilder und Logos stammen von den Originalseiten bzw. deren Aushängen und Speisekarten. Keine erfundenen
Gerichte, Preise oder Stimmen. Google-Sterne nicht gezeigt (nicht geprüft). Instagram nicht geprüft (Chrome offline)."""
from common import *
SITES = {}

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

HV = R + 'havanna/o/'; KF = R + 'kaeffchen/'; GH = R + 'grill/i/'; SW = R + 'spitzweg/i/'; KL = R + 'kleimann/i/'
def hv(n):
    import glob; return glob.glob(HV + n + '_*')[0]

# ─────────────── 1 · Restaurant Havanna, Norden-Norddeich ───────────────
def b_havanna(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Von der Weide', 'Steaks mit Röstkartoffeln & Kräuterbutter'), True),
                                       ('m2.jpg', ('Restaurant & Café', 'Dörper Weg 23 in Norddeich'), False),
                                       ('m3.jpg', ('Zum Nachtisch', 'Mit Liebe angerichtet'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 55%', 'm3.jpg': '50% 50%'}, steam={'m1.jpg': '50%'},
        ubar=[('Steaks', 'Filet, Entrecôte, Rumpsteak'), ('Fisch', 'von Siebrands Fischerei'), ('Di & Mi', 'Ruhetag')],
        ey='Restaurant & Café Havanna · Norddeich',
        h1='Aus Leidenschaft <em>zum Genuss.</em>',
        sub='Steaks, Burger und Fisch aus der Nordsee: regional und international gekocht, mit Liebe serviert. Im Ocean Wave in Norddeich, seit 2015.'))
        + marquee(['Filet – das Beste vom Rind', 'Entrecôte 300 g', 'Trüffel-Royal Burger', 'Norddeicher Pannfisch', 'Kutter-Scholle', 'Gambas al Ajillo', 'Küsten-Schnitzel mit Krabben', 'Ostfriesen-Kir'], 'wm')
        + angebot('silvester', 'Silvester 2026', 'Ins neue Jahr <em>mit fünf Gängen.</em>', 'An Silvester bieten wir ausschließlich unser 5-Gänge-Menü an. Bitte für jede Person ein Menü auswählen, für Kinder gibt es zwei Kindermenüs.', [
            ('a1.jpg', 'Menü 89 €', 'Silvester 5-Gänge-Menü', 'Apple-Peach-Spritz, Erbsen-Cappuccino, Thymian-Risotto-Pralinen, Kikok-Huhn oder Agnolotti und Limetten-Tarte. Vegetarisches Menü 76 €.', '50% 30%'),
            ('a2.jpg', 'Für Gruppen', 'Ihre Weihnachtsfeier', 'Erst bowlen im Nordisch23 und dann zum Festessen einfach nur nach oben gehen? Bei uns kein Problem.', '50% 50%'),
            ('a3.jpg', 'Gutscheine', 'Genuss verschenken', 'Ein Abend im Havanna als Geschenk: Gutscheine bekommen Sie bei uns im Restaurant und online.', '50% 50%')])
        + karte('karte', 'Havanna’s Speisekarte', 'Von der Weide <em>und aus dem Meer.</em>', 'Ein Auszug aus unserer Karte. Unsere Steaks servieren wir mit Röstkartoffeln, kleinem Salat und Kräuterbutter. Fragen Sie unseren Service nach Allergenen und Inhaltsstoffen.', [
            ('Von der Weide', [('Filet – das Beste vom Rind', 'zartes Filetsteak (220 g), sorgfältig zubereitet', '34,–'), ('Entrecôte', '300 g Rib-Eye mit Fettauge, saftig und aromatisch', '35,–'), ('Rumpsteak', '280 g aus dem Roastbeef geschnitten', '32,–')]),
            ('Aus dem Meer · Siebrands Fischerei Greetsiel', [('Norddeicher Pannfisch', 'Rotbarschfilet, Bratkartoffeln mit Speck & Zwiebeln, Dijon-Senf-Sauce', '22,–'), ('Kutter-Scholle', 'Nordseeschollenfilet, Drillinge, Nussbutter & kleiner Salat', '24,–'), ('Zander mit Safransauce', 'Zitronen-Butter-Reis, Brokkoli, Cherry-Tomaten', '28,–')]),
            ('Burger & Klassiker', [('Trüffel-Royal Burger', 'Rindfleisch-Patty, Spiegelei, Cheddar, Trüffel-Mayo, Trüffelöl', '19,–'), ('Küsten-Schnitzel mit Krabben', 'Bratkartoffeln mit Speck & Zwiebeln, Spiegelei', '29,–'), ('Grünkohl', 'mit Mettwurst, Pinkel und Kasseler, Salzkartoffeln', '24,50')])],
            note='Alle Preise in Euro. Burger dazu Pommes +4,–. Steaks auf Wunsch mit Surf & Turf-Upgrade (Garnelen in Olivenöl und Knoblauch) +8,–.')
        + moment('mo.jpg', 'Hier seid ihr zu Gast beim Team Havanna, <em>in eurem öffentlichen Wohnzimmer.</em>', 'Restaurant & Café Havanna · Dörper Weg 23 · Norddeich', '50% 55%')
        + story('crew', 'Crew', 'Mit Herzblut <em>dabei.</em>', [
            'Unsere kleine, aber feine Crew ist gespickt mit Kolleginnen und Kollegen, die das Bewirten und Bekochen unserer Gäste lieben und jeden Tag mit Herzblut dabei sind.',
            'Wir haben die Welt bereist und viele unserer Lieblingszutaten mitgebracht. Gewürze und Kräuter spielen dabei eine große Rolle: Nur so entstehen die Geschmackswelten, die wir kennen und lieben gelernt haben.'],
            'st.jpg', 'Die Crew vom Havanna', tl=[('Seit 2015', 'Restaurant & Café im Ocean Wave'), ('Familie', 'Minnas Gaststuuv & Nordisch23')])
        + svc('feiern', 'Feiern im Havanna', 'Für jeden Anlass <em>der richtige Rahmen.</em>', 'Ob Geschäftsessen oder Weihnachtsfeier, Verlobung oder Hochzeit, Jubiläum oder Familienfest: Rufen Sie an oder schreiben Sie an info@havanna-norddeich.de.', [
            ('Hochzeit', 'Ob standesamtlich mittags oder die kirchliche Hochzeit: Bei uns sind Sie immer herzlich willkommen.'),
            ('Geburtstag', 'Wir organisieren alles, damit Sie sich um nichts kümmern müssen und Ihre Feier einfach genießen.'),
            ('Geschäftsessen', 'Wir planen Ihr individuelles Essen für Geschäftspartner und machen Ihnen ein persönliches Angebot.'),
            ('Weihnachtsfeier', 'Erst eine Runde Bowling im Nordisch23, dann nach oben zum Festessen.')])
        + gallery('eindruecke', 'Eindrücke', 'Genießt eure Zeit <em>bei uns.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 60%')])
        + contact(s) + footer(s))

P1, D1 = '#c08a2c', '#241912'
S = SITES['havanna'] = site(
    slug='havanna-norddeich', firma='Restaurant & Café Havanna', web='havanna-norddeich.de', fonts='r31no', branche='Restaurant & Café',
    logo='logo.png',
    title='Restaurant & Café Havanna – Steaks, Burger & Fisch in Norddeich', desc='Restaurant & Café Havanna in Norden-Norddeich: Steaks, Burger und Fisch von Siebrands Fischerei Greetsiel. Silvester 5-Gänge-Menü, Feiern und Gutscheine.',
    tel='04931 983 54 24', tel_i='+4949319835424', mail='info@havanna-norddeich.de', adresse='Dörper Weg 23, 26506 Norden-Norddeich', google=None,
    nav=[('Silvester', 'silvester'), ('Karte', 'karte'), ('Crew', 'crew'), ('Feiern', 'feiern'), ('Reservieren', 'kontakt')],
    hours=[('Montag', '16:30 – 21:00 Uhr'), ('Di & Mi', 'Ruhetag'), ('Donnerstag', '16:30 – 21:00 Uhr'), ('Fr & Sa', '12:00 – 22:00 Uhr'), ('Sonntag', '12:00 – 21:00 Uhr')],
    kt_ey='Reservieren', kt_h2='Wir freuen uns, <em>Ihre Gastgeber zu sein.</em>', kt_p='Reservieren Sie telefonisch unter 04931 983 54 24, per E-Mail an info@havanna-norddeich.de oder mit dem Formular.',
    vars=V.format(bg='#f7f3ec', ink='#241912', mute='#5e5348', p=P1, dk=D1, s2='#ece3d4', fh='"Oswald",Impact,sans-serif', fb='"Source Sans 3",system-ui,sans-serif', lh=58),
    css=css_g(P1, D1, KCSS + '.hz h1{text-transform:uppercase;letter-spacing:.01em;font-weight:600}.h2,.kk h3,.ao h3,.gc h3{text-transform:uppercase;letter-spacing:.02em}.h2 em,.hz h1 em{font-style:normal}.gm p{text-transform:uppercase;font-weight:500}.gm p em{font-style:normal;color:#e8c27a}'))
S['css2'] = hz('#ece3d4', '#241912')
S['bot'] = BOT('Lena', 'Ihre Gastgeberin', 'im Havanna', [
    ('Wann haben Sie geöffnet?', 'Montag und Donnerstag 16:30 bis 21 Uhr, Freitag und Samstag 12 bis 22 Uhr, Sonntag 12 bis 21 Uhr. Dienstag und Mittwoch ist Ruhetag.'),
    ('Was gibt es an Silvester?', 'An Silvester bieten wir ausschließlich unser 5-Gänge-Menü an: 89 Euro, vegetarisch 76 Euro. Für Kinder gibt es zwei Kindermenüs.'),
    ('Kann ich bei Ihnen feiern?', 'Ja, von der Hochzeit bis zur Weihnachtsfeier. Rufen Sie an unter 04931 983 54 24 oder schreiben Sie an info@havanna-norddeich.de.')],
    ['#silvester', '#karte', '#feiern', '#kontakt'])
S['img'] = {'logo.png': (hv('01'), 300),
    'm1.jpg': (hv('10'), 1600), 'm2.jpg': (hv('23'), 1600), 'm3.jpg': (hv('02'), 1600),
    'a1.jpg': (hv('18'), 900), 'a2.jpg': (hv('12'), 900), 'a3.jpg': (hv('11'), 900),
    'mo.jpg': (hv('12'), 1920), 'st.jpg': (hv('13'), 1000),
    'g1.jpg': (hv('10'), 1200), 'g2.jpg': (hv('26'), 900), 'g3.jpg': (hv('11'), 900), 'g4.jpg': (hv('02'), 900), 'g5.jpg': (hv('23'), 1400)}
S['body'] = b_havanna
S['social'] = [('Instagram', 'https://www.instagram.com/restaurant_havanna/')]

# ─────────────── 2 · das käffchen am steinkreis, Viersen ───────────────
def b_kaeffchen(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Kaffee & Kuchen', 'Frisch gerösteter Kaffee'), False),
                                       ('m2.jpg', ('Aus der Kuchentheke', 'Torten mit Mmmh-Faktor'), False),
                                       ('m3.jpg', ('Am Steinkreis', 'Modern und gemütlich eingerichtet'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'},
        ubar=[('Di – So', '9:00 – 17:30 Uhr'), ('Samstags', 'Frühstücksbuffet 9 – 12 Uhr'), ('Barrierefrei', 'ohne Schwellen und Stufen')],
        ey='das käffchen am steinkreis · Viersen',
        h1='Gemütlichkeit <em>für alle.</em>',
        sub='Willkommen im ersten barrierefreien Café in Viersen: Frühstück für den kleinen und großen Appetit, Kuchen, Torten und herzhafte Snacks. Ohne Schwellen und Stufen, drinnen wie draußen in unserer Brunnen-Lounge.'))
        + marquee(['Winterfrühstück', 'Belgische Waffeln', 'Frühstücksbuffet am Samstag', 'Kuchen & Torten', 'Flammkuchen', 'Baguettes & Sandwiches', 'Bioland-Wein', 'Torten auf Bestellung'], 'wm')
        + angebot('winter', 'Neu im Winter', 'Die kalte Jahreszeit <em>lädt zum Genießen ein.</em>', 'Zwei Angebote, die unwiderstehlich sind: Besuchen Sie uns zum Frühstück, für eine Auszeit am Nachmittag oder zum Kaffeeklatsch mit Familie und Freunden.', [
            ('a1.jpg', '10,50 €', 'Winterfrühstück', 'Körnerbrötchen, Honigkuchen und Schwarzbrot, dazu Käse, roher Schinken, winterliches Apfelkraut, Marmelade und Butter. Dazu eine kleine Quarkspeise mit knusprigem Zimt-Granola.', '50% 15%'),
            ('a2.jpg', 'Sa & So', 'Belgische Waffeln', 'Samstag und Sonntag ist Waffeltag: frisch gebackene Belgische Waffeln mit heißen Kirschen und Sahne für 7,50 €.', '50% 50%'),
            ('a3.jpg', 'Jeden Samstag', 'Frühstücksbuffet', 'Jeden Samstag von 9 bis 12 Uhr: das käffchen-Frühstücksbuffet. Am besten vorher einen Tisch reservieren.', '50% 50%')])
        + cards('essen', 'Essen & Trinken', 'Immer neue Köstlichkeiten <em>mit Mmmh-Faktor.</em>', 'Täglich frisch zubereitet. Was in die Gläser und Tassen kommt, liefern größtenteils integrative Partnerbetriebe.', [
            ('c1.jpg', 'Kuchen & Torten', 'Kuchen, Torten, Eis & Co. für kleine und große Leckerschlecker. Keine Zeit zum Backen? Torten und Blechkuchen gibt es auch auf Bestellung.', '50% 50%'),
            ('c2.jpg', 'Kaffee & Getränke', 'Frisch gerösteter Kaffee, duftende heiße Schokolade, frische Säfte, ein kühles Bierchen oder erlesener Wein.', '50% 50%'),
            ('c3.jpg', 'Herzhafte Snacks', 'Sandwiches, Baguettes, Flammkuchen und Salate, täglich frisch für zwischendurch und mittendrin.', '50% 50%'),
            ('c4.jpg', 'Bioland-Wein', 'Unseren Wein der Lebenshilfe Bad Dürkheim können Sie auch flaschenweise kaufen oder bei einer Weinprobe kennenlernen.', '50% 62%')])
        + story('ueber', 'Wir über uns', 'Ein Café, <em>das etwas Besonderes ist.</em>', [
            'Das käffchen ist ein Inklusionsbetrieb: Menschen mit und ohne Behinderung arbeiten bei uns auf Augenhöhe gemeinsam in einem Team. Das Unternehmen ist als gemeinnützig anerkannt.',
            'Wir sind das erste Tochterunternehmen der LHV dienst und leistung GmbH, alleiniger Gesellschafter ist der Verein Lebenshilfe Kreis Viersen. Als Inklusionsbetrieb sind wir Mitglied in der Bundesarbeitsgemeinschaft Inklusionsfirmen.'],
            'st.jpg', 'Das käffchen-Team', tl=[('Seit 2012', 'am Steinkreis in Viersen'), ('Inklusiv', 'Menschen mit und ohne Behinderung im Team')])
        + moment('mo.jpg', 'Volles Haus und beste Stimmung: <em>Konzerte, Weinproben und Feste am Steinkreis.</em>', 'das käffchen am steinkreis · Am Steinkreis 1 · Viersen', '50% 45%')
        + svc('feiern', 'Ihre Veranstaltung', 'Offen für <em>Ihre besonderen Anlässe.</em>', 'Unser elegant ausgestatteter Veranstaltungsraum bietet Platz für bis zu 25 Personen. Beamer, große Leinwand und Soundanlage sind fest eingebaut, freies WLAN gibt es dazu.', [
            ('Brunch', 'Ein besonderer Brunch am Vormittag für Familie, Freunde oder Kollegen.'),
            ('Kaffeetafel', 'Eine gemütliche Kaffeetafel am Nachmittag, mit Kuchen und Torten aus unserer Theke.'),
            ('Büffet am Abend', 'Ein raffiniertes Büffet für Familienfeiern und Firmenevents. Montags ab 20 Personen auch geschlossen.'),
            ('Nach Trauerfeiern', 'Wir gestalten Ihnen gerne einen trostreichen Rahmen.')])
        + gallery('galerie', 'Galerie', 'Bilder aus <em>dem käffchen.</em>', [
            ('g1.jpg', 'w2 h2r', '45% 55%'), ('g2.jpg', 'h2r', '50% 40%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%'), ('g6.jpg', '', '50% 50%'), ('g7.jpg', '', '50% 50%')])
        + contact(s) + footer(s))

P2, D2 = '#1d7fb8', '#2b2420'
S = SITES['kaeffchen'] = site(
    slug='kaeffchen-viersen', firma='das käffchen am steinkreis', web='kaeffchen-viersen.de', fonts='chillout', branche='Café',
    logo='logo.png', cta='Tisch anfragen',
    title='das käffchen am steinkreis – barrierefreies Café in Viersen', desc='das käffchen am steinkreis: das erste barrierefreie Café in Viersen. Frühstück, Winterfrühstück, Belgische Waffeln, Kuchen und Torten, Veranstaltungsraum bis 25 Personen.',
    tel='02162 10 26 89-7', tel_i='+4921621026897', mail='', adresse='Am Steinkreis 1, 41748 Viersen', google=None,
    nav=[('Winter', 'winter'), ('Essen & Trinken', 'essen'), ('Über uns', 'ueber'), ('Feiern', 'feiern'), ('Kontakt', 'kontakt')],
    hours=[('Di – So', '9:00 – 17:30 Uhr'), ('Samstag', 'Frühstücksbuffet 9 – 12 Uhr'), ('Montag', 'Ruhetag')],
    form_lbl='Anlass', form_opts=['Tisch reservieren', 'Frühstücksbuffet', 'Torte bestellen', 'Veranstaltung'],
    form_h3='Tisch oder Torte anfragen', form_btn='Anfrage senden',
    kt_ey='Kontakt', kt_h2='Wir freuen uns <em>auf Ihren Besuch.</em>', kt_p='Rufen Sie an unter 02162 10 26 89-7 oder schreiben Sie uns mit dem Formular. Montags öffnen wir für geschlossene Veranstaltungen ab 20 Personen.',
    vars=V.format(bg='#f8f5f0', ink='#2b2420', mute='#62574f', p=P2, dk=D2, s2='#e9f1f6', fh='"Fraunces",Georgia,serif', fb='"Nunito Sans",system-ui,sans-serif', lh=58),
    css=css_g(P2, D2, KCSS + '.hd .logo img{mix-blend-mode:multiply}.ft img{background:#fff!important}.hz h1{font-weight:600}'))
S['css2'] = hz('#e9f1f6', '#2b2420')
S['bot'] = BOT('Mia', 'Ihr käffchen-Team', 'im käffchen', [
    ('Wann haben Sie geöffnet?', 'Dienstag bis Sonntag von 9 bis 17:30 Uhr. Montag ist Ruhetag, außer für geschlossene Veranstaltungen ab 20 Personen.'),
    ('Was ist das Winterfrühstück?', 'Körnerbrötchen, Honigkuchen und Schwarzbrot mit Käse, rohem Schinken, Apfelkraut, Marmelade und Butter, dazu eine kleine Quarkspeise mit Zimt-Granola. Für 10,50 Euro pro Person.'),
    ('Ist das Café barrierefrei?', 'Ja, komplett: keine Schwellen und Stufen, innen wie außen, und Türen, die sich automatisch öffnen.')],
    ['#winter', '#essen', '#ueber', '#kontakt'])
G = KF + 'g/'
S['img'] = {'logo.png': (KF + 'logo.gif', 166),
    'm1.jpg': (G + '16.JPG', 1600), 'm2.jpg': (G + '17.jpg', 1600), 'm3.jpg': (G + '13.JPG', 1600),
    'a1.jpg': (G + '54.png', 900, (0.08, 0.10, 0.43, 0.62)), 'a2.jpg': (G + '54.png', 900, (0.567, 0.31, 0.928, 0.668)), 'a3.jpg': (G + '11.JPG', 900),
    'c1.jpg': (G + '15.JPG', 900), 'c2.jpg': (G + '18.JPG', 900), 'c3.jpg': (G + '14.JPG', 900), 'c4.jpg': (G + '27.JPG', 900),
    'st.jpg': (KF + 'i/04.jpg', 1100), 'mo.jpg': (G + '19.jpg', 1600),
    'g1.jpg': (G + '13.JPG', 1200), 'g2.jpg': (G + '12.JPG', 806), 'g3.jpg': (G + '23.jpg', 900), 'g4.jpg': (G + '21.jpg', 900), 'g5.jpg': (G + '51.JPG', 1400), 'g6.jpg': (G + '28.JPG', 900), 'g7.jpg': (G + '24.jpg', 900)}
S['body'] = b_kaeffchen
S['social'] = [('Instagram', 'https://www.instagram.com/kaeffchenviersen/')]

# ─────────────── 3 · Grillhouse Freudenberg, Schermbeck/Dorsten ───────────────
def b_grill(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Our Classic', 'Das legendäre Rodizio vom Spieß'), True),
                                       ('m2.jpg', ('Das Restaurant', 'Rund 80 Sitzplätze am Freudenberg'), False),
                                       ('m3.jpg', ('Feiern', 'Platz für Ihre Gesellschaft'), False)],
        pos={'m1.jpg': '50% 60%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'}, steam={'m1.jpg': '50%'},
        ubar=[('Lavastein', 'Grill statt Vorgaren'), ('Wochen', 'abgehangenes Rindfleisch'), ('10 – 200', 'Personen bei Events')],
        ey='Grillhouse Freudenberg · Fresh Premium Beef · Dorsten – Schermbeck',
        h1='Ein perfektes Steak <em>braucht Zeit.</em>',
        sub='Bestes Rindfleisch aus Amerika, Argentinien und Australien, mehrere Wochen abgehangen und auf dem Lavasteingrill in Ihrer Wunsch-Garstufe zubereitet. Bei uns gibt es kein vorgegartes Fleisch.'))
        + marquee(['Das legendäre Rodizio', 'T-Bone Steak (USA)', 'Chef’s Filet Mignon', 'Cowboy Teller', 'Surf & Turf', 'N.Y. Wolfgang’s Steak', 'Salatbuffet inklusive', 'Lammkarree'], 'wm')
        + karte('karte', 'Unsere Speisekarte', 'Steaks & mehr, <em>mit Salatbuffet.</em>', 'Ein Auszug aus unserer Karte. Zu allen Steaks bedienen Sie sich am Salatbuffet, so oft Sie mögen.', [
            ('Our Classic', [('Das legendäre Rodizio', 'auf dem Spieß: 2 Chorizo-Würste, Filetsteak, Rumpsteak, Entrecôte und Putensteak, dazu Golden Fries', '37,00 €'), ('T-Bone Steak (USA)', 'mit Baked Potato', '49,00 €')]),
            ('Vom Rind', [('Chef’s Filet Mignon', '2 × 100 g Filet vom Rind der Extraklasse (Argentinien), Baked Potato, Sour Cream', '39,00 €'), ('Cowboy Teller', '3 × 100 g Rumpsteak, Entrecôte und Filet vom Rind, Baked Potato, Sour Cream', '37,00 €'), ('Surf & Turf', '150 g Rinderfilet, 2 King Prawns und Lachsfilet, Baked Potato', '42,00 €')]),
            ('Black Angus & mehr', [('Westernspieß', '250 g Black-Angus-Steaks gegrillt, Pfeffersauce, U.S. Potato Wedges', '31,00 €'), ('Steak Argentina', '200 g Rumpsteak, Röstkartoffeln, Sweet-Pepper-Onionsauce', '32,00 €'), ('Lammkarree', 'John Stone Beef, cremiger Spinat, Röstkartoffeln', '30,00 €')])],
            note='Reservierungen bitte ausschließlich telefonisch unter 02362 9664165.')
        + ytvideo('film', 'Grillhouse im Film', 'Feuer, Fleisch <em>und Handwerk.</em>', 'Ein Blick an den Grill: So entsteht bei uns ein Steak.', 'mPrU0f7ZKFk', 'yt.jpg', 'dk')
        + story('ueber', 'Über uns', 'Passion. Geschick. <em>Produkte.</em>', [
            'Nach diesen drei Credos leben wir seit 20 Jahren. Nach Stationen in Essen und zuletzt 12 Jahren in Marl sind wir seit Februar 2017 am Freudenberg angekommen.',
            'Unsere Rinder wachsen langsam und werden mit Gras gefüttert, ohne Hormone, Futterzusätze oder Antibiotika. Nach der Anlieferung durch unseren Metzger hängt das Fleisch mehrere Wochen ab. Ob Roastbeef, Tenderloin oder Ribeye: Wir servieren Ihnen die besten Zuschnitte.'],
            'st.jpg', 'Unsere Bar', tl=[('Seit 2017', 'am Freudenberg in Schermbeck'), ('Inhaber', 'Igor Petric')])
        + cards('events', 'Catering · Event · Feier', 'Euer Event. <em>Unser Grillhouse.</em>', 'Feiern im Grillhouse Freudenberg oder Catering beim Gast zu Hause. Ab 10 Personen planen wir euer Event individuell, ab 20 Personen liefern wir frei Haus.', [
            ('c1.jpg', 'Feiern im Restaurant', 'Hochzeit, Geburtstag, Taufe, Kommunion, Konfirmation oder Firmenjubiläum: Wir schaffen den passenden Rahmen.', '50% 50%'),
            ('c2.jpg', 'Catering', 'Steakhouse-Gefühl für Schermbeck, Dorsten, Raesfeld, Borken und die Region. Für Gruppen von 10 bis 200 Personen.', '50% 50%'),
            ('c3.jpg', 'Weihnachtsfeier', 'Vorspeisen, Steakspezialitäten, Fisch, Geflügel und vegetarische Optionen, passend zu Anlass, Gästen und Budget.', '50% 50%')])
        + gallery('eindruecke', 'Impressionen', 'Warme Atmosphäre, <em>bestes Fleisch.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%')])
        + contact(s) + footer(s))

P3, D3 = '#c4532b', '#151110'
S = SITES['grill'] = site(
    slug='grillhouse-freudenberg', firma='Grillhouse Freudenberg', web='grillhouse-freudenberg.de', fonts='r36me', branche='Steakhaus / Grillhouse',
    logo='logo.png',
    title='Grillhouse Freudenberg – Steakhaus zwischen Dorsten und Schermbeck', desc='Grillhouse Freudenberg: Steaks aus Amerika, Argentinien und Australien vom Lavasteingrill, das legendäre Rodizio, Salatbuffet, Feiern und Catering für 10 bis 200 Personen.',
    tel='02362 9664165', tel_i='+4923629664165', mail='info@grillhouse-freudenberg.de', adresse='Freudenbergstraße 385, 46514 Schermbeck', google=None,
    nav=[('Karte', 'karte'), ('Film', 'film'), ('Über uns', 'ueber'), ('Events', 'events'), ('Reservieren', 'kontakt')],
    hours=[('Mo, Mi, Do', '17:00 – 21:00 Uhr'), ('Fr & Sa', '17:00 – 21:30 Uhr'), ('Sonntag', '12:00 – 21:00 Uhr'), ('Dienstag', 'Ruhetag'), ('', 'Zeiten der Küche')],
    form_lbl='Anliegen', form_opts=['Event im Grillhouse', 'Catering beim Gast', 'Weihnachtsfeier', 'Sonstige Frage'], form_h3='Event anfragen', form_btn='Anfrage senden',
    form_p='Tischreservierungen nehmen wir nur telefonisch an. Für Feiern und Catering schreiben Sie uns hier Anlass, Datum und Personenzahl.',
    kt_ey='Reservieren', kt_h2='Rufen Sie uns an, <em>wir halten Ihren Tisch frei.</em>', kt_p='Wir bieten rund 80 Sitzplätze. Reservierungen bitte ausschließlich telefonisch unter 02362 9664165. Anfragen zu Feiern und Catering gerne auch per E-Mail.',
    vars=V.format(bg='#f5f1ec', ink='#151110', mute='#5a514b', p=P3, dk=D3, s2='#ebe2d8', fh='"Barlow Condensed",Impact,sans-serif', fb='"Barlow",system-ui,sans-serif', lh=40),
    css=css_g(P3, D3, KCSS + '.hd .logo img{background:#151110;padding:8px 12px}.ft img{background:transparent!important;padding:0!important}.hz h1,.h2{text-transform:uppercase;font-weight:700;letter-spacing:.01em}.h2 em,.hz h1 em{font-style:normal}.kk h3,.gc h3{text-transform:uppercase;font-weight:700}.gm p{text-transform:uppercase}'))
S['css2'] = hz('#ebe2d8', '#151110')
S['bot'] = BOT('Mila', 'Ihr Grillhouse-Team', 'im Grillhouse', [
    ('Wann ist die Küche geöffnet?', 'Montag, Mittwoch und Donnerstag 17 bis 21 Uhr, Freitag und Samstag 17 bis 21:30 Uhr, Sonntag 12 bis 21 Uhr. Dienstag ist Ruhetag.'),
    ('Wie reserviere ich?', 'Reservierungen bitte ausschließlich telefonisch unter 02362 9664165.'),
    ('Machen Sie Catering?', 'Ja, für 10 bis 200 Personen, bei uns im Grillhouse oder bei Ihnen. Ab 20 Personen liefern wir frei Haus.')],
    ['#karte', '#ueber', '#events', '#kontakt'])
S['img'] = {'logo.png': (GH + '00.png', 700),
    'm1.jpg': (GH + '41.jpg', 1280), 'm2.jpg': (GH + '55.jpg', 1024), 'm3.jpg': (GH + '37.jpg', 1600),
    'yt.jpg': (GH + '01.jpg', 1280), 'st.jpg': (GH + '43.jpg', 1024),
    'c1.jpg': (GH + '26.jpg', 900), 'c2.jpg': (GH + '47.jpg', 900), 'c3.jpg': (GH + '35.jpg', 774),
    'g1.jpg': (GH + '41.jpg', 1280), 'g2.jpg': (GH + '53.jpg', 512), 'g3.jpg': (GH + '57.jpg', 900), 'g4.jpg': (GH + '47.jpg', 900), 'g5.jpg': (GH + '37.jpg', 1400)}
S['body'] = b_grill
S['social'] = [('Instagram', 'https://www.instagram.com/grillhousefreudenberg/')]

# ─────────────── 4 · Restaurant Spitzweg, Neuss ───────────────
def b_spitzweg(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Heimisch, mediterran, modern', 'Aus Spitzweg’s Küche'), False),
                                       ('m2.jpg', ('Rubinrote Wände', 'Unser Gastraum am Glockhammer'), False),
                                       ('m3.jpg', ('Sommerterrasse', 'Die grüne Oase mitten in Neuss'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 50%', 'm3.jpg': '50% 50%'},
        ubar=[('Seit 2001', 'in Neuss'), ('MICHELIN', 'Guide 2019 – 2025'), ('So', 'Ruhetag')],
        ey='Restaurant Spitzweg · Neuss · vis-à-vis dem Quirinus-Münster',
        h1='Tradition und <em>Lust auf Neues.</em>',
        sub='Heimische, mediterrane und moderne Küche seit 25 Jahren unter gleicher persönlicher Führung. Ausgewählte, regionale und saisonale Produkte, frische Kräuter und fast vergessene Gemüse, ehrlich und schnörkellos.'))
        + marquee(['Ganz auf Gans', 'Neue Winterkarte', 'Überraschungsmenü in 5 oder 7 Gängen', 'Hüttenzauber im Januar', 'Valentinstag', '5-Gang Degustation mit Top-Winzern', 'Gesellschaftsraum CARLCHEN', 'Der POET'], 'wm')
        + angebot('aktuell', 'Aktuell im Spitzweg', 'Das Spitzweg geht wieder <em>ganz auf Gans.</em>', 'Unsere Gänsekarte und die brandneue Winterkarte sind da. Weihnachten und Silvester sind leider ausgebucht, für 2027 können Sie schon jetzt planen.', [
            ('a1.jpg', 'Jetzt', 'Gänsekarte & Winterkarte', 'Klassische Gerichte und spannend interpretierte Kreationen. Alle Dressings und Saucen stellt unser Team frisch als Mise en Place selbst her.', '50% 50%'),
            ('a2.jpg', '14.02.2027', 'Valentinstag', 'Am Sonntag, 14. Februar 2027 haben wir für Sie geöffnet. Freuen Sie sich auf mehrere Valentins-Menüs.', '50% 50%'),
            ('a3.jpg', '06.03.2027', '5-Gang Degustations-Menü', 'Drei österreichische Top-Winzer live im Spitzweg: Stift Klosterneuburg, Winzerhof Sax und Weingut Jordan. Vorverkauf läuft.', '50% 50%')])
        + story('kueche', 'Unsere Küche', 'Ehrlich, frisch <em>und schnörkellos.</em>', [
            'Passend zur Saison und nach Marktlage nutzen wir gern die Einflüsse der mediterranen und der alpenländischen Küche, versprühen einen Hauch von Asien und Orient oder lassen einen Klassiker aus Großmutters Küche neu interpretiert aufleben.',
            'Unsere kleine, feine Karte wechselt etwa alle sechs Wochen, auch Vegetarier kommen voll auf ihre Kosten. Probierfreudige laden wir zu unseren Überraschungsmenüs in fünf oder sieben Gängen ein.'],
            'st.jpg', 'Aus Spitzweg’s Küche', tl=[('5 Gänge', 'Überraschungsmenü 64 € p. P.'), ('7 Gänge', 'Überraschungsmenü 76 € p. P.')])
        + gallery('teller', 'Tafelfreuden', 'Kreationen <em>aus unserer Küche.</em>', [
            ('t1.jpg', 'w2 h2r', '50% 50%'), ('t2.jpg', 'h2r', '50% 50%'), ('t3.jpg', '', '50% 50%'), ('t4.jpg', '', '50% 50%'), ('t5.jpg', 'w2', '50% 50%')])
        + moment('mo.jpg', 'Rubinrote Wände, gemütliche Lounge-Bänke, Bilder vom Maler Carl Spitzweg und das Holz hundert Jahre alter bayrischer Berghütten: <em>Ihr Wohlfühlraum zum Genießen.</em>', 'Restaurant Spitzweg · Glockhammer 43a · Neuss', '50% 50%')
        + cards('feiern', 'Feiern im Spitzweg', 'Ihre Feier, <em>wir sind für Sie da.</em>', 'Mittags oder abends, an jedem Tag der Woche: privat, mit der Firma, im separaten Bereich oder exklusiv. Ab 20 Personen öffnen wir auch nach Vereinbarung.', [
            ('c1.jpg', 'CARLCHEN', 'Unser Gesellschaftsraum für bis zu 35 Personen, für Familienfeste und Firmenessen.', '50% 50%'),
            ('c2.jpg', 'Der POET', 'Unser Gastraum für Gruppen bis 12 Personen. Fragen Sie einfach an.', '50% 50%'),
            ('c3.jpg', 'Sommerterrasse', 'Die grüne Oase mitten in Neuss, seit 2021 fast komplett überdacht und mit durchsichtigen Seitenwänden.', '50% 50%')])
        + story('team', 'Das Spitzweg-Team', 'Es ist Zeit <em>für’s Spitzweg.</em>', [
            'Marika Weinhold-Blum und ihr Küchen- und Serviceteam heißen Sie herzlich willkommen. Marika Weinhold-Blum ist Trägerin des Deutschen Gastronomiepreises der Herforder Brauerei und wurde zur Gastronomin des Jahres 2006 gekürt.',
            'Seit 2018 schreibt sie monatlich die Kolumne KOCHZEIT in der Rheinischen Post, mit Rezepten zum Nachkochen. Vielen Dank für Ihre langjährige Treue!'],
            'tm.jpg', 'Das Spitzweg-Team', rev=True, tl=[('25 Jahre', 'Spitzweg, unter gleicher Führung'), ('Gutscheine', 'auf Pergament, ab 40 €')])
        + contact(s) + footer(s))

P4, D4 = '#a3182c', '#1c1214'
S = SITES['spitzweg'] = site(
    slug='restaurant-spitzweg-neuss', firma='Restaurant Spitzweg', web='restaurant-spitzweg.de', fonts='r35el', branche='Restaurant',
    logo='logo.png',
    title='Restaurant Spitzweg Neuss – heimisch, mediterran, modern seit 2001', desc='Restaurant Spitzweg in Neuss: heimische, mediterrane und moderne Küche seit 2001. Gänsekarte, Überraschungsmenüs, Sommerterrasse, Gesellschaftsräume CARLCHEN und POET.',
    tel='02131 6639 660', tel_i='+4921316639660', mail='info@restaurant-spitzweg.de', adresse='Glockhammer 43a, 41460 Neuss', google=None,
    nav=[('Aktuell', 'aktuell'), ('Küche', 'kueche'), ('Feiern', 'feiern'), ('Team', 'team'), ('Reservieren', 'kontakt')],
    hours=[('Mo – Sa', '18:00 – 24:00 Uhr'), ('Küche', 'bis 22:00 Uhr'), ('Sonntag', 'Ruhetag'), ('Ab 20 Pers.', 'jeden Tag nach Vereinbarung')],
    kt_ey='Reservieren', kt_h2='Wir freuen uns <em>auf Sie.</em>', kt_p='Reservieren Sie telefonisch unter 02131 6639 660, per E-Mail an info@restaurant-spitzweg.de oder mit dem Formular.',
    vars=V.format(bg='#faf6f3', ink='#1c1214', mute='#625458', p=P4, dk=D4, s2='#f2e4e3', fh='"Bodoni Moda",Georgia,serif', fb='"Mulish",system-ui,sans-serif', lh=56),
    css=css_g(P4, D4, KCSS + '.hz h1{font-weight:500}.ft img{background:transparent!important;padding:0!important}'))
S['css2'] = hz('#f2e4e3', '#1c1214')
S['bot'] = BOT('Marie', 'Ihre Gastgeberin', 'im Spitzweg', [
    ('Wann haben Sie geöffnet?', 'Montag bis Samstag von 18 bis 24 Uhr, die Küche bis 22 Uhr. Sonntag ist Ruhetag. Ab 20 Personen öffnen wir nach Vereinbarung an jedem Tag.'),
    ('Gibt es noch Plätze an Weihnachten?', 'Weihnachten und Silvester sind leider ausgebucht. Am Valentinstag, Sonntag 14. Februar 2027, haben wir geöffnet.'),
    ('Kann ich einen Gutschein kaufen?', 'Ja, ab 40 Euro oder als kulinarische Leistung, zum Beispiel das 5-Gang-Überraschungsmenü für 64 Euro pro Person. Der Gutschein kommt auf Pergament per Post.')],
    ['#aktuell', '#kueche', '#feiern', '#kontakt'])
S['img'] = {'logo.png': (SW + '00.png', 255),
    'm1.jpg': (SW + '28.jpg', 1600), 'm2.jpg': (SW + '35.jpg', 1600), 'm3.jpg': (SW + '43.jpg', 1600),
    'a1.jpg': (SW + '27.jpg', 900), 'a2.jpg': (SW + '30.jpg', 900), 'a3.jpg': (SW + '36.jpg', 900),
    'st.jpg': (SW + '29.jpg', 1200), 't1.jpg': (SW + '24.jpg', 1200), 't2.jpg': (SW + '32.jpg', 900), 't3.jpg': (SW + '26.jpg', 900), 't4.jpg': (SW + '25.jpg', 900), 't5.jpg': (SW + '31.jpg', 1400),
    'mo.jpg': (SW + '39.jpg', 1920), 'c1.jpg': (SW + '37.jpg', 900), 'c2.jpg': (SW + '33.jpg', 900), 'c3.jpg': (SW + '46.jpg', 900),
    'tm.jpg': (SW + '51.jpg', 1000)}
S['body'] = b_spitzweg
S['social'] = [('Instagram', 'https://www.instagram.com/restaurant_spitzweg/')]

# ─────────────── 5 · Konditorei Café Kleimann, Bonn ───────────────
def b_kleimann(s):
    return (hd(s) + hero_g(s, dict(imgs=[('m1.jpg', ('Aus unserer Backstube', 'Torten nach traditionellen Rezepturen'), False),
                                       ('m2.jpg', ('Rheingasse 16 – 18', 'Gegenüber der Oper'), False),
                                       ('m3.jpg', ('Das Caféhaus', 'Im englischen Stil'), False)],
        pos={'m1.jpg': '50% 50%', 'm2.jpg': '50% 60%', 'm3.jpg': '50% 50%'},
        ubar=[('Seit 1895', 'in der Rheingasse'), ('Feinschmecker', 'Beste Cafés 2025'), ('4. Generation', 'Rolf & Sabine Jachmich')],
        ey='Konditorei · Café · Confiserie Kleimann · Bonn',
        h1='Kaffeekultur <em>gegenüber der Oper.</em>',
        sub='Wer Bonn kennt, kennt unser Caféhaus: selbstgebackene Torten, Kuchen und feines Gebäck, viele Teesorten, unsere legendäre schaumige Trinkschokolade und Pralinen aus der hauseigenen Confiserie.'))
        + marquee(['Beethoven-Goldstück', 'Bonner Kussmund', 'Beethovenhaus-Adventskalender', 'Hausgemachte Quiche', 'Schaumige Trinkschokolade', 'Bonner Reisekoffer', 'Ludwig Praline', 'Rathaus Pralinen'], 'wm')
        + angebot('advent', 'Adventszeit bei Kleimann', 'Pralinen und Trüffel <em>für Familienmomente.</em>', 'Im Dezember hat unser Konditorei-Verkauf Mittwoch bis Samstag von 10 bis 17:30 Uhr und sonntags von 11 bis 17:30 Uhr geöffnet. Heiligabend bis 12:30 Uhr.', [
            ('a1.jpg', '46 €', 'Adventskalender „Beethovenhaus“', 'Hinter jeder Tür eine neue Praline aus der hauseigenen Confiserie, mit Liste zu jeder Köstlichkeit. Limitierte Auflage.', '50% 50%'),
            ('a2.jpg', 'Präsent', 'Bonner Reisekoffer', 'Bonn von seiner Schokoladenseite: ein beliebtes Gastgeschenk für Bönnsche und Weggezogene.', '50% 50%'),
            ('a3.jpg', 'Gutschein', 'Geschenkgutscheine', 'Ihnen fehlt noch ein Geschenk? Unsere Geschenkgutscheine gibt es direkt bei uns in der Konditorei.', '50% 50%')])
        + cards('confiserie', 'Chocolatier', 'Ihr feiner Chocolatier <em>aus Bonn.</em>', 'Handgegossene Schokoladentafeln, raffinierte Trüffel, Pralinen, feine Petit Fours und edles Marzipan. Kunstwerke, die genauso gut aussehen, wie sie schmecken.', [
            ('c1.jpg', 'Beethoven-Goldstück', 'Unsere Bonn-Kreation zum Beethoven-Rundweg, nur wenige Schritte vom Alten Zoll.', '50% 50%'),
            ('c2.jpg', 'Bonn-Pralinen', 'Bonner Münster, Ludwig, Rathaus oder der berühmte Bonner Kussmund: Bonn ist immer eine süße Verführung wert.', '50% 50%'),
            ('c3.jpg', 'Feines Gebäck', 'Florentiner, Nussecken und Gebäck aus der Backstube, ohne Fertigprodukte.', '50% 50%'),
            ('c4.jpg', 'Saisonales', 'Handmodellierte Figuren und Präsente machen Ostern, Weihnachten und Karneval zu einem besonderen Fest.', '50% 50%')])
        + story('historie', 'Historie', 'Generation für Generation: <em>Qualität aus Bonn.</em>', [
            '1895 gründeten Bäckermeister Heinrich Kleimann und seine Frau Anna in der Rheingasse ihre erste eigene Bäckerei. Nach den Kriegsjahren wurde das Stammhaus 1956 wieder aufgebaut, 1957 übernahmen Tochter Liselotte und Konditormeister Helmut Jachmich.',
            'Aus der Bäckerei wurde die Konditorei Kleimann, in der Bonner Republik ein beliebter Treffpunkt für Politiker und Opernsänger. Seit 2003 führen Rolf und Sabine Jachmich in vierter Generation die Backstube.'],
            'st.jpg', 'Aus der Geschichte der Konditorei', tl=[('1895', 'Gründung in der Rheingasse'), ('1957', 'Konditorei Kleimann'), ('2003', 'Rolf & Sabine Jachmich')])
        + moment('mo.jpg', 'Unser kleines Konditoreiparadies zählt laut Feinschmecker 2025 <em>zu den besten Cafés in Deutschland.</em>', 'Konditorei Café Kleimann · Rheingasse 16 – 18 · Bonn', '50% 50%')
        + gallery('eindruecke', 'Aus der Backstube', 'Ehrliches Handwerk, <em>viel Fleiß.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 40%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 50%'), ('g6.jpg', '', '50% 12%'), ('g7.jpg', '', '50% 50%')])
        + contact(s) + footer(s))

P5, D5 = '#7a1f2b', '#26171a'
S = SITES['kleimann'] = site(
    slug='cafe-kleimann-bonn', firma='Konditorei Café Kleimann', web='cafehaus-kleimann.de', fonts='r28bs', branche='Konditorei & Café',
    logo='logo.png', cta='Anfrage senden',
    title='Konditorei Café Kleimann Bonn – seit 1895 gegenüber der Oper', desc='Konditorei Café Kleimann in Bonn: Torten, Kuchen, Pralinen und Beethoven-Spezialitäten seit 1895. Feinschmecker 2025: beste Cafés in Deutschland. Adventskalender Beethovenhaus.',
    tel='0228 633460', tel_i='+49228633460', mail='info@cafehaus-kleimann.de', adresse='Rheingasse 16 – 18, 53113 Bonn', google=None,
    nav=[('Advent', 'advent'), ('Confiserie', 'confiserie'), ('Historie', 'historie'), ('Kontakt', 'kontakt')],
    hours=[('Konditorei', ''), ('Mi – Sa', '10:00 – 17:30 Uhr'), ('Sonntag', '11:00 – 17:30 Uhr'), ('Café', ''), ('Sa & So', '11:00 – 17:30 Uhr'), ('Mo & Di', 'geschlossen')],
    form_lbl='Anliegen', form_opts=['Torte bestellen', 'Pralinen & Präsente', 'Adventskalender', 'Sonstige Frage'], form_h3='Bestellung anfragen', form_btn='Anfrage senden',
    form_p='Schreiben Sie uns, was Sie sich wünschen. Wir rufen Sie zurück und besprechen alles Weitere.',
    kt_ey='Kontakt', kt_h2='Wir freuen uns <em>auf Ihren Besuch.</em>', kt_p='Betriebsferien vom 25. Dezember 2026 bis einschließlich 8. Januar 2027. Ab Samstag, 9. Januar sind wir wieder für Sie da.',
    vars=V.format(bg='#fbf7f2', ink='#26171a', mute='#66585a', p=P5, dk=D5, s2='#f1e6dc', fh='"Cormorant Garamond",Georgia,serif', fb='"Montserrat",system-ui,sans-serif', lh=60),
    css=css_g(P5, D5, KCSS + '.hz h1{font-weight:600}.h2{font-weight:600}.kk h3,.gc h3,.ao h3{font-weight:700}.ft img{background:transparent!important;padding:0!important}'))
S['css2'] = hz('#f1e6dc', '#26171a')
S['bot'] = BOT('Anna', 'Ihre Gastgeberin', 'bei Kleimann', [
    ('Wann haben Sie geöffnet?', 'Der Konditorei-Verkauf ist Mittwoch bis Samstag von 10 bis 17:30 Uhr und sonntags von 11 bis 17:30 Uhr geöffnet, das Café samstags und sonntags von 11 bis 17:30 Uhr.'),
    ('Haben Sie über Weihnachten geöffnet?', 'Heiligabend bis 12:30 Uhr. Vom 25. Dezember bis 8. Januar machen wir Betriebsferien, ab 9. Januar 2027 sind wir wieder da.'),
    ('Was kostet der Adventskalender?', 'Unser Adventskalender „Beethovenhaus“ kostet 46 Euro. Hinter jeder Tür steckt eine Praline aus unserer Confiserie.')],
    ['#advent', '#confiserie', '#historie', '#kontakt'])
S['img'] = {'logo.png': (KL + '31.png', 300),
    'm1.jpg': (KL + '32.jpg', 1600), 'm2.jpg': (KL + '04.jpg', 1600), 'm3.jpg': (KL + '05.jpg', 1600),
    'a1.jpg': (KL + '17.jpg', 900), 'a2.jpg': (KL + '19.jpg', 900), 'a3.jpg': (KL + '114.jpg', 900),
    'c1.jpg': (KL + '33.jpg', 900), 'c2.jpg': (KL + '38.jpg', 900), 'c3.jpg': (KL + '28.jpg', 900), 'c4.jpg': (KL + '98.jpg', 900),
    'st.jpg': (KL + '63.jpg', 1200), 'mo.jpg': (KL + '27.jpg', 1920),
    'g1.jpg': (KL + '00.jpg', 1200), 'g2.jpg': (KL + '64.jpg', 900), 'g3.jpg': (KL + '29.jpg', 900), 'g4.jpg': (KL + '30.jpg', 900), 'g5.jpg': (KL + '97.jpeg', 1400), 'g6.jpg': (KL + '67.jpg', 900), 'g7.jpg': (KL + '110.jpg', 900)}
S['body'] = b_kleimann
S['social'] = [('Instagram', 'https://www.instagram.com/cafehaus_kleimann_bonn/')]
