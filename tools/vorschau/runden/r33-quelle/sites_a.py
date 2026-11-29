"""Runde 33 · Holz- & Dachbau Welle 1 · Musterentwürfe der Branchen-Vorlage.
Texte, Fakten, Bilder und Logo stammen von der Originalseite des Betriebs. Keine erfundenen Zahlen, Preise oder Stimmen.
Google-Sterne werden nicht gezeigt, solange sie nicht geprüft sind."""
from common import *
SITES = {}

# ─────────────── Niermann GmbH, Werlte (holz-niermann.de) ───────────────
def b_niermann(s):
    return (hd(s, False) + hero_comp(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos0='50% 60%', alt='Holzhaus der Niermann GmbH',
        ey='Zimmerei · Holzrahmenbau · Dach · Werlte', h1='Ihr Haus aus Holz. <em>Aus Werlte.</em>',
        sub='Holzrahmenbau, Dachstühle, Anbauten und Carports vom Zimmerer- und Dachdeckermeister. Vom Ausbauhaus bis zum schlüsselfertigen Energiesparhaus.',
        badge=('Seit 1906', 'Familie Niermann in Werlte')))
        + marquee(['Holzrahmenbau', 'Dachstühle', 'Umbau · Anbau · Ausbau', 'Modular Building', 'Dachdeckerarbeiten', 'Trockenbau', 'Carports & Terrassen'], 'wm')
        + cards('leistungen', 'Unsere Leistungen', 'Alles aus einer Hand, <em>vom Dachstuhl bis zum Haus.</em>', 'Damit Sie alle Leistungen aus einer Hand bekommen: Zimmerei, Dachdecker-, Klempner- und Trockenbauarbeiten.', [
            ('l1.jpg', 'Holzrahmenbau', 'Vom Ausbauhaus für Heimwerker bis zum schlüsselfertigen Haus inklusive Fliesen und Innentüren. Alle Häuser sind Energiesparhäuser und erfüllen die Ansprüche der KfW.', '50% 55%'),
            ('l2.jpg', 'Dachstühle', 'Ihr Dach schützt vor Regen, Schnee, Wind, Hitze und Kälte und prägt die Optik Ihres Hauses. Wir setzen es exakt nach Ihren Wünschen um.', '50% 40%'),
            ('l3.jpg', 'Umbau, Anbau, Ausbau', 'Dachgeschoss ausbauen oder anbauen: Wir begleiten Sie von der Planung bis zur Fertigstellung. Kurze Bauzeit durch hohe Vorfertigung.', '50% 50%'),
            ('l4.jpg', 'Modular Building', 'Modulare Gebäude in Holzrahmenbauweise: schnell, wirtschaftlich, zum Fixpreis und mit fester Terminzusage. Als Wohnhaus, Büro oder Sozialraum.', '50% 50%'),
            ('l5.jpg', 'Carports & Terrassen', 'Individuell gefertigt, fertig abgebunden und nummeriert mit allem Zubehör. Auf Wunsch montieren wir komplett inklusive Fundament und Anstrich.', '50% 55%'),
            ('l6.jpg', 'Dachdeckerarbeiten', 'Eindeckung, Klempnerarbeiten, Dachfenster und Solarkollektoren als Indach- oder Aufdachlösung. Markenmaterial verschiedener Hersteller.', '50% 45%')])
        + checkband('Sie planen ein Dach, einen Anbau oder ein Holzhaus?', 'Unser digitaler Assistent stellt Ihnen vier kurze Fragen und bereitet Ihre Anfrage vor. Das Team meldet sich dann persönlich.')
        + ablauf()
        + gallery('referenzen', 'Referenzen', 'Gebaut in <em>Werlte und Umgebung.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', 'w2', '50% 60%'), ('g6.jpg', '', '50% 50%'), ('g7.jpg', '', '50% 50%')])
        + story('ueber', 'Über uns', 'Seit 1906 <em>mit Holz verbunden.</em>', [
            'Die Geschichte der Firma Niermann beginnt 1906 mit einer Drechslerei in Werlte. Später kam ein Sägewerk dazu, das bis heute als Familienbetrieb geführt wird.',
            'Anfang 2011 gründete der Zimmerer- und Dachdeckermeister Andreas Niermann die Niermann GmbH mit dem Schwerpunkt Holzrahmenbau. Kompetent. Fachmännisch. Ehrlich.'],
            'st.jpg', 'Holzrahmenbau der Niermann GmbH', tl=[('RAL-Gütezeichen', 'Holzhausbau, Herstellung und Montage'), ('Bürozeiten', 'Mo bis Fr 8 bis 13 und 14 bis 17 Uhr')])
        + karriere(s, 'kr.jpg', 'Zimmerer mit <em>Leib und Seele?</em>', 'Berufliche Veränderung gesucht oder auf der Suche nach einem Ausbildungsplatz? Wenn Sie es handwerklich drauf haben, freuen wir uns auf Sie.',
            ['Holzrahmenbau, Dachstühle und moderne Modulbauweise', 'Familienbetrieb mit langer Tradition in Werlte', 'Ausbildung zum Zimmerer möglich'], ('Zimmerer (m/w/d)', 'Ausbildung zum Zimmerer', 'Dachdecker (m/w/d)', 'Etwas anderes'))
        + contact(s) + footer(s))

P1, D1 = '#00953f', '#13261a'
S = SITES['niermann'] = site(
    slug='niermann-werlte', firma='Niermann GmbH', kurz='Niermann', web='holz-niermann.de', fonts='r10abeling',
    title='Niermann GmbH – Zimmerei, Holzrahmenbau & Dach in Werlte', desc='Niermann GmbH in Werlte: Holzrahmenbau, Dachstühle, Umbau und Anbau, Modular Building, Carports und Dachdeckerarbeiten. Familie Niermann seit 1906.',
    tel='05951 22 96', tel_i='+4959512296', mail='info@holz-niermann.de', adresse='Sögeler Str. 10, 49757 Werlte', google=None,
    nav=[('Leistungen', 'leistungen'), ('Ablauf', 'ablauf'), ('Referenzen', 'referenzen'), ('Über uns', 'ueber'), ('Karriere', 'karriere')],
    hours=[('Mo – Fr', '08:00 – 13:00 Uhr'), ('', '14:00 – 17:00 Uhr'), ('Termine', 'nach Vereinbarung')],
    logo='logo.png',
    vars=V.format(bg='#ffffff', ink='#18211b', mute='#4f5b53', p=P1, dk=D1, s2='#eef5f0', fh='"Barlow Condensed","Barlow",system-ui,sans-serif', fb='"Barlow",system-ui,sans-serif', lh=58, glow='#7dffb0'),
    css=css_h(P1, D1))
S['bot'] = BOT(S, 'Bernd', plz=['497', '496', '497', '263', '266', '268'],
    qa=[('öffnung|büro|erreich', 'Unser Büro ist Montag bis Freitag von 8 bis 13 und von 14 bis 17 Uhr besetzt. Weitere Termine nach Vereinbarung.'),
        ('schlüsselfertig|ausbauhaus|haus bauen|holzhaus', 'Vom Ausbauhaus für Heimwerker bis zum schlüsselfertigen Haus inklusive Fliesen und Innentüren ist alles möglich. Alle Häuser sind Energiesparhäuser.'),
        ('carport|terrasse', 'Carports und Terrassen fertigen wir individuell. Sie bekommen einen fertig abgebundenen Bausatz mit Zubehör oder die komplette Montage.'),
        ('modul', 'Modular Building: Gebäude in Holzrahmenbauweise zum Fixpreis und mit fester Terminzusage, zum Beispiel als Wohnhaus, Büro oder Sozialraum.'),
        ('wo|adresse|anfahrt', 'Sie finden uns in der Sögeler Str. 10 in 49757 Werlte.')],
    rec={'dach': ['Termin vor Ort', 'Wir schauen uns Ihr Dach an und setzen es exakt nach Ihren Wünschen um.'], 'san': ['Beratung zur Sanierung', 'Eine Sanierung spart jedes Jahr Heizkosten und steigert den Wert Ihrer Immobilie.'],
         'carport': ['Carport nach Maß', 'Als fertig abgebundener Bausatz oder komplett montiert.'], 'anbau': ['Planungsgespräch', 'Wir begleiten Sie von der Planung bis zur Fertigstellung.']},
    karriere='Wir suchen Zimmerer mit Leib und Seele und vergeben Ausbildungsplätze.')
N = R + 'niermann/i/'
S['img'] = {'logo.png': (R + 'niermann/logo-00.png', 600),
    'h1.jpg': (N + '41.jpg', 1600), 'h2.jpg': (N + '09.jpg', 1600), 'h3.jpg': (N + '68.jpg', 1600),
    'l1.jpg': (N + '26.jpg', 900), 'l2.jpg': (N + '33.jpg', 900), 'l3.jpg': (N + '40.jpg', 900), 'l4.jpg': (N + '72.jpg', 900), 'l5.jpg': (N + '07.jpg', 900), 'l6.jpg': (N + '10.jpg', 900),
    'g1.jpg': (N + '42.jpg', 1200), 'g2.jpg': (N + '31.jpg', 900), 'g3.jpg': (N + '21.jpg', 900), 'g4.jpg': (N + '46.jpg', 900), 'g5.jpg': (N + '19.jpg', 1200), 'g6.jpg': (N + '78.jpg', 900), 'g7.jpg': (N + '38.jpg', 900),
    'st.jpg': (N + '43.jpg', 1200), 'kr.jpg': (N + '73.jpg', 1000)}
S['body'] = b_niermann
