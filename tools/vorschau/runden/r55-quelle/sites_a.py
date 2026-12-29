"""Akquise DM 15.12.2026 · Küchenstudios: Sindern (Arnsberg), Humpe (Rheda-Wiedenbrück), Küchen am Meer (Norden),
Küchenatelier im Schloss (Herzebrock-Clarholz), KüchenOase Hallen (Duisburg). Texte, Bilder und Fakten nur von den Originalseiten."""
from common import *
SITES = {}
R = '/home/claude/r45raw/'
V = '--bg:#fff;--ink:{ink};--mute:{mute};--p:{p};--p-ink:{pi};--a:{a};--a-ink:{ai};--dk:{dk};--s:#fff;--s2:{s2};--fh:{fh};--fb:{fb};--r:0px;--r2:0px;--br:2px;--mq-bg:{dk};--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:{ink};--logo-h:{lh}px;--ft-bg:{ft};--hp-bg:{s2}'
RUND = '.btn{border-radius:999px}.chip{border-radius:999px}.play span{border-radius:50%}.tag{border-radius:999px}.mcall a{border-radius:999px}.sp16 .snd{border-radius:999px}.st figure,.st figure img{border-radius:0}.dk .ey{color:rgba(255,255,255,.78)}.tm.dk figcaption span{color:rgba(255,255,255,.82)}.hz .hz-big{opacity:.35}.st.dk{background:var(--dk);color:#fff}.st.dk .lead{color:rgba(255,255,255,.88)}.st.dk .tl b{color:#fff}.alt{background:var(--s2)}@media(max-width:820px){.hz-ub>div{min-width:0;hyphens:auto;overflow-wrap:break-word}}'
RUNDE = 'Akquise DM 15.12.2026'
FIX = ('.hd,.hd.lt{background:var(--hd-bg,#fff)!important;color:var(--hd-ink,var(--ink))!important;box-shadow:0 1px 0 rgba(0,0,0,.08);padding:10px 0!important}'
       '.hd .burger{color:var(--hd-ink,var(--ink))}.sv .row{grid-template-columns:repeat(3,1fr)}'
       '.rd .road::before{height:2px;top:24px;background:color-mix(in srgb,var(--p) 45%,transparent)}.rd .road::after{display:none}'
       '.h2,.hz h1,.hs h1,.hp h1,.hx h1{hyphens:manual!important;overflow-wrap:break-word}.nb,.tl b,.rd .road>div::before{font-variant-numeric:lining-nums}'
       '@media(max-width:1000px){.sv .row{grid-template-columns:1fr}}'
       '@media(max-width:900px){.rd .road::before{width:2px;height:auto;left:20px;top:0}}'
       '@media(max-width:820px){.sc .top{display:block}.sc .top .arr{margin-top:20px}}')


def hzcss(bg, ink='#fff', mute='rgba(255,255,255,.88)', em='#fff', ey='rgba(255,255,255,.8)', stroke='rgba(255,255,255,.25)'):
    return (f'.hz{{--hz-bg:{bg};--hz-ink:{ink};--hz-mute:{mute};--hz-stroke:{stroke};--hz-line:rgba(255,255,255,.22)}}'
            f'.hz h1{{font-weight:800;font-size:clamp(34px,4.2vw,64px)}}.hz h1 em{{color:{em};font-style:normal}}.hz .ey{{color:{ey}}}'
            f'.hz .btn-o{{color:{ink};border-color:{ink}}}')


# ───────────── 1. Sindern Küchen Architektur, Arnsberg ─────────────
def b_sind(s):
    return (hd(s, True) + hero_slides(s, dict(
        slides=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 50%', 'h2.jpg': '60% 50%', 'h3.jpg': '50% 50%'},
        ey='Sindern Küchen Architektur · Arnsberg-Niedereimer',
        h1='Küchen&shy;architektur <em>nach Maß.</em>',
        sub='Geplant mit der Kreativität eines Architekten, gefertigt mit der Hingabe eines Schreiners, realisiert mit der Expertise eines Küchenspezialisten.',
        ubar=[('60 Jahre', 'persönlich und einzigartig'), ('Eigene Schreinerei', 'Handwerk, made im Sauerland'), ('AW Architektur & Wohnen', 'Die besten Küchenstudios 2024')]))
        + spot('film', 'Familie Heix aus Dortmund', 'Man muss <em>zwei Mal hingucken.</em>', 'Vorher und nachher in einem kurzen Film: Diese Küche hat eine atemberaubende Verwandlung durchlebt. Besonders beeindruckt die kreative Gestaltung der Tür neben dem Backofen.', 'film.mp4', 'film.jpg')
        + scroller('referenzen', 'Referenzen', 'Jede Küche <em>ein Unikat.</em>', 'Keine Katalogware, sondern Lösungen für genau diesen Raum und genau diese Menschen. Ein Ausschnitt aus unseren Projekten.', [
            ('Freigelegte Ziegel mit toller Architektur', 'r1.jpg', 'Puristische Insel zwischen Klinkerwänden, Gaggenau-Geräte vor beleuchteter Wand.', '50% 50%'),
            ('Lavaschwarz und Kirschbaum', 'r2.jpg', 'Massive Rahmenfronten, geölte Kirschbaum-Platten aus unserer Manufaktur.', '50% 50%'),
            ('Alte Balken, neue Technik', 'r3.jpg', 'Insel mit 324 × 100 cm, Arbeitsplatte in Schiefer-Optik.', '50% 50%'),
            ('Polierter Naturstein mit Bambus', 'r4.jpg', 'Eine Küche auf nur 8,4 Quadratmetern, hell und lichtdurchflutet.', '50% 50%'),
            ('Rahmenfront in Salbeigrün', 'r5.jpg', 'Für Salvatore und Julia aus Arnsberg-Neheim.', '50% 50%'),
            ('Küche in einer Jugendstil-Villa', 'r6.jpg', 'Glänzendes Glas und belgischer Granit auf Fischgrät-Parkett.', '50% 50%'),
            ('Eckbank in massiver Eiche', 'r7.jpg', 'Kochen und Sitzen in einem Guss.', '50% 50%')])
        + eltern('werkstatt', 'werk.jpg', 'Werkstatt und Schreinerei', 'Echtes Handwerk. <em>Made im Sauerland.</em>', 'Architektonischer Anspruch geht bei uns Hand in Hand mit den handwerklichen Wurzeln der eigenen Werkstätten. Was es nicht zu kaufen gibt, bauen wir selbst.',
            ['Arbeitsplatten, Theken und Regale aus eigener Manufaktur', 'Esstische und Bänke passend zur Küche', 'Auf Wunsch auch aus kundeneigenem Material', 'Herstellerunabhängige Planung'], 'Planung anfragen', cls='alt', rev=True)
        + story('haus', 'Das Haus Sindern', 'Aus der alten Dorfschule <em>wurde eine Adresse für Küchen.</em>', [
            'Franz-Heinrich Sindern verlagerte das Unternehmen 1971 nach Arnsberg-Niedereimer, in die ehemalige Dorfschule des Ortes von 1877. Als „Sindern Küchentenne“ wurde das Haus überregional bekannt.',
            'Heute führen Ulrich Sindern und Matthias Danziger den Betrieb. Seit 2023 heißt er, was er ist: Sindern Küchen Architektur.'],
            'team.jpg', 'Das Team vor dem Haus in Niedereimer',
            tl=[('1877', 'Dorfschule erbaut'), ('1971', 'Umzug nach Niedereimer'), ('2023', 'Sindern Küchen Architektur')], cls='dk')
        + team('ansprechpartner', 'Ihre Ansprechpartner', 'Persönlich <em>für Sie da.</em>', 'Geplant, gefertigt und begleitet aus einem Haus.', [
            ('t1.jpg', 'Ulrich Sindern', 'Geschäftsführer'), ('t2.jpg', 'Matthias Danziger', 'Geschäftsführer')])
        + panels('events', 'Kochschule und Events', 'Lernen von Profis, <em>mitten im Sauerland.</em>', 'In „Wosbergs Kochschule by Sindern Küchen“ am Steinweg in Arnsberg und bei uns im Haus kochen Sie mit Köchen aus der Region.', [
            ('Kochkurse zum Mitmachen', 'e1.jpg', 'Kochabende in kleiner Runde, Getränke inklusive.', '50% 40%'),
            ('Wosbergs Kochschule', 'e2.jpg', 'Steinweg 4 in Arnsberg, mit zwei Sindern-Küchen.', '50% 50%'),
            ('Schausonntag', 'e3.jpg', 'Jeden ersten Sonntag im Monat von 14 bis 17 Uhr, ohne Beratung und Verkauf.', '50% 50%')])
        + marquee(['MIELE', 'GAGGENAU', 'BORA', 'POGGENPOHL', 'SIEMATIC', 'BULTHAUP', 'NEXT125', 'QUOOKER', 'SIEMENS', 'FRANKE', 'DEKTON', 'SILESTONE'])
        + contact(s) + footer(s))

S = SITES['sind'] = site(
    slug='sindern-kuechen-arnsberg', firma='Sindern Küchen GmbH', web='sindern.de', fonts='r45sans', runde=RUNDE,
    title='Sindern Küchen Architektur – Küchen nach Maß in Arnsberg', desc='Sindern Küchen Architektur in Arnsberg: Küchen nach Maß mit eigener Schreinerei, seit 60 Jahren im Sauerland. Planung, Fertigung und Montage.',
    tel='02931 6141', tel_i='+4929316141', mail='info@sindern.de', adresse='Stephanusweg 35, 59823 Arnsberg', google=None,
    cta='Termin anfragen', nav=[('Film', 'film'), ('Referenzen', 'referenzen'), ('Werkstatt', 'werkstatt'), ('Das Haus', 'haus'), ('Events', 'events'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '9:00 – 12:30, 14:30 – 18:00'), ('Sa', 'nach Vereinbarung'), ('1. So im Monat', '14:00 – 17:00 (Schausonntag)')],
    form_opts=['Neue Küche nach Maß', 'Küche umbauen', 'Möbel aus der Schreinerei', 'Kochkurs / Event', 'Sonstiges'],
    form_h3='Planungstermin anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Arnsberg-Niedereimer', kt_h2='Lassen Sie uns <em>über Ihren Raum reden.</em>', kt_p='Besuchen Sie uns in der ehemaligen Dorfschule oder rufen Sie einfach an.',
    social=[('Instagram', 'https://www.instagram.com/sindern.kuechen/')],
    vars=V.format(ink='#111', mute='#55585b', p='#111', pi='#fff', a='#fff', ai='#111', dk='#161616', s2='#f3f2f0', fh='"Source Sans 3",system-ui,sans-serif', fb='"Source Sans 3",system-ui,sans-serif', lh=34, ft='#000'),
    css='''.h2{font-weight:300;letter-spacing:-.02em;line-height:1.06}.h2 em{font-style:normal;font-weight:700}.hs h1{font-weight:300;font-size:clamp(44px,7vw,112px)}.hs h1 em{font-weight:700;color:#fff}.hs .ey{color:#fff!important;opacity:.85}
.hd .btn-a,.el .btn-a,.kt .btn-a,.bx .btn-a{background:#111;color:#fff}.hs .btn-a{background:#fff;color:#111}.tm .grid{grid-template-columns:repeat(2,minmax(0,360px))}.st.dk .h2,.st.dk .h2 em{color:#fff}.el li::before{filter:none}
@media(max-width:820px){.tm .grid{grid-template-columns:1fr 1fr}}''' + RUND)
S['css2'] = '.sp16{--sp-bg:#161616;--sp-ey:rgba(255,255,255,.75)}.sp16 .h2 em{color:#fff}.st.dk .tl div::before{background:#fff}'
S['logo_ft'] = 'logo_ft.png'; S['logo'] = 'logo.png'
S['bot'] = BOT('Juna', 'Ihre Küchen-Lotsin', 'Sindern Küchen', S, [
    ['Wann haben Sie geöffnet?', 'Mo–Fr 9–12:30 und 14:30–18 Uhr, samstags nach Vereinbarung. Jeden ersten Sonntag im Monat ist Schausonntag von 14 bis 17 Uhr.'],
    ['Bauen Sie auch Möbel selbst?', 'Ja, in unserer eigenen Schreinerei: Arbeitsplatten, Theken, Regale, Esstische und Bänke.'],
    ['Gibt es Kochkurse?', 'Ja, bei uns im Haus und in „Wosbergs Kochschule by Sindern Küchen“ in Arnsberg. Aktuelle Termine nennen wir Ihnen gern am Telefon.']],
    ['#film', '#referenzen', '#werkstatt', '#kontakt'])
P = R + 'sind/img/'
S['img'] = {'logo.png': (P + 'i000.png', 700), 'logo_ft.png': (P + 'i008.png', 700), 'h1.jpg': (P + 'i027.jpg', 2200), 'h2.jpg': (P + 'i038.jpg', 2200), 'h3.jpg': (P + 'i036.jpg', 2200),
    'film.mp4': (R + 'sind/film.mp4', 0), 'film.jpg': (R + 'sind/fr12.jpg', 848),
    'r1.jpg': (P + 'i089.jpg', 1300), 'r2.jpg': (P + 'i075.jpg', 1300), 'r3.jpg': (P + 'i082.jpg', 1300), 'r4.jpg': (P + 'i023.jpg', 1300), 'r5.jpg': (P + 'i032.jpg', 1300), 'r6.jpg': (P + 'i029.jpg', 1300), 'r7.jpg': (P + 'i038.jpg', 1300),
    'werk.jpg': (P + 'i009.jpg', 1400), 'team.jpg': (P + 'i016.jpg', 1348), 't1.jpg': (P + 'i006.jpg', 900, (0.03, 0.0, 0.53, 0.83)), 't2.jpg': (P + 'i006.jpg', 900, (0.56, 0.0, 1.0, 0.83)),
    'e1.jpg': (P + 'i011.jpg', 1400), 'e2.jpg': (P + 'i060.jpg', 1400), 'e3.jpg': (P + 'i019.jpg', 1400)}
S['body'] = b_sind


# ───────────── 2. Humpe Küchen, Rheda-Wiedenbrück ─────────────
def b_humpe(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='1.800', pos={'h1.jpg': '62% 50%'},
        ubar=[('1.800 m²', 'eigene Fertigung'), ('Bis zu 200', 'Küchen im Jahr'), ('Ohne Aufpreis', 'auf Maß gebaut')],
        ey='Humpe Küchen · Küchenmöbelhersteller in Rheda-Wiedenbrück',
        h1='Echte Tischlerküchen <em>für höchste Ansprüche.</em>',
        sub='Beraten, geplant, gefertigt und montiert: Bei uns kommt Ihre Küche aus einer Hand. Maßgeschneidert in der eigenen Fertigung am Grenzweg.'))
        + spot('fertigung', 'Hauseigene Fertigung', 'Hier entsteht <em>Ihre Küche.</em>', 'Auf 1.800 Quadratmetern, mit dem Fachwissen unserer Mitarbeiter und modernen, computergestützten Maschinen. Schauen Sie uns kurz über die Schulter.', 'film2.mp4', 'p2.jpg')
        + ablauf('ablauf', 'Von der Beratung bis zur Montage', 'Alles aus <em>bewährter Hand.</em>', 'Schritt für Schritt zu einer Küche, die wirklich in Ihren Raum passt.', [
            ('Beratung', 'Ausführlich und persönlich in unserer Ausstellung. Wir ermitteln gemeinsam Ihren Bedarf.'),
            ('Planung in 3D', 'In der „Probefahrtküche“ mit rollbaren Schränken erleben Sie Abstände und Arbeitswege schon vor dem Bau.'),
            ('Fertigung', 'Wir bauen Ihre Küche auf Maß, ohne Aufpreis. Alle Pläne für Ihre Handwerker bekommen Sie dazu.'),
            ('Montage', 'Unsere hauseigenen Monteure bauen Ihre neue Küche bei Ihnen auf. Auch danach bleiben wir Ihr Ansprechpartner.')], 'alt')
        + scroller('kuechen', 'Unsere Küchen', 'Individuell gefertigt, <em>nicht von der Stange.</em>', 'Warum sollte ein Schrank immer 50, 60 oder 90 breit sein? Bei uns richtet sich die Küche nach dem Raum.', [
            ('Insel mit Sitzplatz', 'k1.jpg', 'Viel Arbeitsfläche, bequem für zwei.', '60% 50%'),
            ('Holz und Licht', 'k2.jpg', 'Beleuchtete Kante an massiver Optik.', '50% 50%'),
            ('Kochen und Essen', 'k3.jpg', 'Esstisch direkt an der Küche.', '50% 50%'),
            ('Warme Töne', 'k4.jpg', 'Theke mit Lichtleiste.', '50% 50%'),
            ('Weiß mit Naturstein', 'k5.jpg', 'Großzügige Insel in der Ausstellung.', '50% 50%'),
            ('Ordnung im Auszug', 'k6.jpg', 'Innenleben nach Ihren Gewohnheiten.', '50% 50%')])
        + video('ausstellung', 'Küchenausstellung', 'Einmal durch <em>unsere Ausstellung.</em>', 'Geräte, Fronten, Arbeitsplatten: Vieles können Sie bei uns direkt ausprobieren. Für einen Besuch brauchen Sie keinen Termin.', 'film1.mp4', 'p1.jpg', 'alt')
        + story('geschichte', 'Familienbetrieb mit Tradition', 'Angefangen hat es <em>mit Tischler Anton Humpe.</em>', [
            'Er legte im 19. Jahrhundert den Grundstein für das Unternehmen. Bis heute setzen wir auf das enge Zusammenspiel von Beratung, Planung und Fertigung.',
            'Transparenz ist für uns ein Muss: Sie können jeden Arbeitsschritt nachvollziehen und kennen Ihre Kosten. So erleben Sie keine bösen Überraschungen.'],
            'alt.jpg', 'Aus dem Firmenarchiv: Arbeit in der Tischlerei',
            tl=[('Material', 'Holzwerkstoffe aus der Region'), ('Beschläge', 'Premium-Qualität'), ('Service', 'Reparatur Ihrer Humpe-Küche')], cls='dk')
        + team('team', 'Unser Team', 'Hand <em>in Hand.</em>', 'Persönlich für Sie da, von der ersten Frage bis nach dem Einbau.', [
            ('t1.jpg', 'Andreas Humpe', 'Küchenplaner'), ('t2.jpg', 'Ludger Humpe', 'Küchenplaner'), ('t3.jpg', 'Rainer Jonkmann', 'Küchenplaner'), ('t4.jpg', 'Robert Nentwig', 'Empfang')])
        + svc('mehr', 'Mehr als Küche', 'Auch für <em>Bad und Hauswirtschaft.</em>', 'Unser Fachwissen aus dem Küchenbau steckt auch in anderen Möbeln nach Maß.', [
            ('Badmöbel', 'Waschtische mit Stauraum oder Spiegelschränke, individuell geplant und im eigenen Haus gefertigt.'),
            ('Hauswirtschaftsraum', 'Kurze Wege, viel Ordnung, auf Wunsch vollkommen barrierefrei.'),
            ('Reparatur & Kundendienst', 'Ein Problem mit Ihrer Humpe-Küche? Wir kommen zu Ihnen und reparieren zu fairen Preisen.')])
        + marquee(['MIELE', 'SIEMENS', 'BORA', 'BERBEL', 'LIEBHERR', 'GAGGENAU', 'ORANIER', 'FALMEC', 'BLANCO', 'VILLEROY &amp; BOCH', 'FRANKE', 'QUOOKER', 'NEFF', 'BLUM'])
        + contact(s) + footer(s))

S = SITES['humpe'] = site(
    slug='humpe-kuechen-rheda-wiedenbrueck', firma='Humpe Küchendesign GmbH', web='humpe-kuechen.de', fonts='r45humpe', runde=RUNDE,
    title='Humpe Küchen – Tischlerküchen aus Rheda-Wiedenbrück', desc='Humpe Küchen in Rheda-Wiedenbrück: echte Tischlerküchen aus eigener Fertigung auf 1.800 m². Beratung, 3D-Planung, Maßfertigung und Montage.',
    tel='05242 93665', tel_i='+49524293665', mail='info@humpe-kuechen.de', adresse='Grenzweg 64, 33378 Rheda-Wiedenbrück', google=None,
    cta='Jetzt beraten lassen', nav=[('Fertigung', 'fertigung'), ('Ablauf', 'ablauf'), ('Küchen', 'kuechen'), ('Ausstellung', 'ausstellung'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '8:00 – 12:00, 13:00 – 18:00'), ('Sa', '9:00 – 12:00')],
    form_opts=['Neue Küche', 'Badmöbel', 'Hauswirtschaftsraum', 'Reparatur / Kundendienst', 'Sonstiges'],
    form_h3='Beratungstermin vereinbaren', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Rheda-Wiedenbrück', kt_h2='Kommen Sie gern <em>vorbei.</em>', kt_p='Für eine Beratung vereinbaren Sie am besten telefonisch einen Termin. Die Ausstellung können Sie jederzeit zu den Öffnungszeiten ansehen.',
    social=[('Instagram', 'https://www.instagram.com/humpe_kuechen/')],
    vars=V.format(ink='#14181d', mute='#525a63', p='#155099', pi='#fff', a='#155099', ai='#fff', dk='#0e2f5c', s2='#f2f5f9', fh='"Montserrat",system-ui,sans-serif', fb='"Noto Serif",Georgia,serif', lh=62, ft='#0b2447'),
    css='''.h2{font-weight:700;letter-spacing:-.015em;line-height:1.1}.h2 em{font-style:normal;font-weight:400;color:#155099}.st.dk .h2 em,.sp16 .h2 em{color:#a9cbf3}.btn,.nav a,.ey{font-family:"Montserrat",system-ui,sans-serif}
.tm .grid{grid-template-columns:repeat(4,1fr)}@media(max-width:820px){.tm .grid{grid-template-columns:1fr 1fr}}''' + RUND)
S['css2'] = hzcss('#155099', em='#fff', ey='#cfe1f7', stroke='rgba(255,255,255,.3)') + '.hz h1{font-weight:700}.hz h1 em{font-weight:400}.hz .btn-a{background:#fff;color:#155099}.sp16{--sp-bg:#0b2447;--sp-ey:#a9cbf3}'
S['logo'] = 'logo.svg'; S['logo_ft'] = 'logo_ft.svg'
S['bot'] = BOT('Henri', 'Ihr Küchen-Lotse', 'Humpe Küchen', S, [
    ['Wann haben Sie geöffnet?', 'Mo–Fr 8–12 und 13–18 Uhr, Sa 9–12 Uhr. Für die Ausstellung brauchen Sie keinen Termin.'],
    ['Kostet Maßanfertigung mehr?', 'Nein, wir bauen Ihre Küche ohne Aufpreis auf Maß.'],
    ['Reparieren Sie auch?', 'Ja, wir reparieren Ihre Humpe-Küche direkt bei Ihnen.']],
    ['#fertigung', '#kuechen', '#ausstellung', '#kontakt'])
P = R + 'humpe/img/'
S['img'] = {'logo.svg': (P + 'i001.svg', 0), 'logo_ft.svg': (P + 'i025.svg', 0), 'h1.jpg': (P + 'i003.jpg', 2000), 'h2.jpg': (P + 'i162.jpg', 1600), 'h3.jpg': (P + 'i137.jpg', 1900),
    'film2.mp4': (R + 'humpe/film2.mp4', 0), 'film1.mp4': (R + 'humpe/film1.mp4', 0), 'p1.jpg': (R + 'humpe/p1.jpg', 1600), 'p2.jpg': (R + 'humpe/p2.jpg', 1600),
    'k1.jpg': (P + 'i003.jpg', 1400), 'k2.jpg': (P + 'i130.jpg', 1300), 'k3.jpg': (P + 'i135.jpg', 1300), 'k4.jpg': (P + 'i139.jpg', 1200), 'k5.jpg': (P + 'i141.jpg', 1200), 'k6.jpg': (P + 'i164.jpg', 1300),
    'alt.jpg': (P + 'i030.jpg', 960), 't1.jpg': (P + 'i052.jpg', 800), 't2.jpg': (P + 'i054.jpg', 800), 't3.jpg': (P + 'i056.jpg', 800), 't4.jpg': (P + 'i058.jpg', 800)}
S['body'] = b_humpe


# ───────────── 3. Küchen am Meer, Norden ─────────────
def b_meer(s):
    return (hd(s, True) + hero_comp(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos0='40% 50%',
        ey='Küchen am Meer · Norden, Ostfriesland',
        h1='Ihre Traumküche <em>aus Meisterhand.</em>',
        sub='Küchenstudio mit eigener Tischlerei, mitten in Norden. Von der Planung bis zur Montage alles aus einer Hand, auf dem Festland und auf den Inseln.'))
        + promo('inseln', 'insel.jpg', 'Auch auf den Inseln', 'Küchenqualität vom Festland, <em>reif für die Insel.</em>', 'Wir planen Ihre Küche individuell, liefern sie sicher auf die Insel und montieren sie fachgerecht bei Ihnen vor Ort. Ob Designküche, Landhausstil oder clevere Lösung für kleine Räume.',
            ['Borkum, Juist und Norderney', 'Baltrum, Langeoog und Spiekeroog', 'Wangerooge'], 'Inseltermin anfragen', 'alt')
        + ablauf('service', 'Rundum-Sorglos-Paket', 'Wir begleiten Sie <em>bis zur fertigen Küche.</em>', 'Ein Ansprechpartner, kurze Wege, saubere Arbeit.', [
            ('Persönliche Beratung', 'In unserer Ausstellung auf zwei lichtdurchfluteten Ebenen, auf Wunsch auch bei Ihnen zu Hause.'),
            ('Planung in 3D', 'Präzise nach Ihren Raumvorgaben. Sie erleben Ihre Küche schon in der Entwurfsphase virtuell.'),
            ('Elektro & Licht', 'Inhaber Manuel Bley ist Elektrotechnikmeister und plant Elektro- und Lichtkonzepte gleich mit.'),
            ('Montage', 'Fachgerecht, termintreu und mit Liebe zum Detail.')])
        + story('studio', 'Besuchen Sie uns', 'Ein Studio, <em>eine Tischlerei, ein Team.</em>', [
            'Als Küchenstudio mit eigener Tischlerei verbinden wir Design, Funktion und maßgeschneiderte Lösungen. Kommen Sie gern spontan vorbei oder vereinbaren Sie einen Termin.',
            'Neben Küchen planen wir auch Möbel für Wohn- und Hauswirtschaftsräume sowie Badmöbel.'],
            'team.jpg', 'Das Team von Küchen am Meer',
            tl=[('Inhaber', 'Manuel Bley'), ('Studio', 'Gewerbestraße 26'), ('Termin', '04931 9196778')], cls='dk')
        + panels('galerie', 'Inspiration', 'Zeitlos, modern <em>oder Landhaus.</em>', 'Für jeden Geschmack die passende Lösung, von der Küche bis zum Bad.', [
            ('Holz trifft Weiß', 'g1.jpg', 'Ruhige Fronten, warme Insel.', '60% 50%'),
            ('Schwarz mit Regal', 'g2.jpg', 'Beleuchtet und offen.', '50% 50%'),
            ('Landhausküche', 'g3.jpg', 'Hell und wohnlich.', '50% 50%'),
            ('Hauswirtschaftsraum', 'g4.jpg', 'Alles hat seinen Platz.', '40% 50%'),
            ('Badmöbel', 'g5.jpg', 'Passend aus derselben Hand.', '50% 50%')], 'alt')
        + reviews(s, ['Von Beratung, Aufmaß und Planung bis zur Lieferung und Montage war alles bestens. Die beiden Monteure waren ein eingespieltes Team, Frau Bley hat unsere Wünsche perfekt umgesetzt.',
                      'Super Ambiente, super Beratung, total freundliche Leute.',
                      'Die Küche war schneller fertig als gedacht. Alles passt, unsere Wünsche wurden mehr als erfüllt.'])
        + svc('neu', 'Neu bei uns', 'Gut zu <em>wissen.</em>', '', [
            ('Schüller Küchen', 'Neu im Sortiment, neben Brigitte und Nobilia: Küchen von Schüller, made in Germany.'),
            ('Quooker live', 'Kochendes, sprudelndes und gekühltes Wasser aus einem Hahn. Wir führen ihn in der Ausstellung vor.'),
            ('Geräte nach Wahl', 'Miele, Siemens, Neff, Constructa und viele weitere Marken.')])
        + contact(s) + footer(s))

S = SITES['meer'] = site(
    slug='kuechen-am-meer-norden', firma='Küchen am Meer GmbH', web='kuechen-am-meer.de', fonts='r45lato', runde=RUNDE,
    title='Küchen am Meer – Küchenstudio mit Tischlerei in Norden', desc='Küchen am Meer in Norden: Küchenstudio mit eigener Tischlerei. Beratung, 3D-Planung und Montage in Ostfriesland und auf allen Ostfriesischen Inseln.',
    tel='04931 9196778', tel_i='+4949319196778', mail='info@kuechen-am-meer.de', adresse='Gewerbestraße 26, 26506 Norden', google=('5,0', 10),
    cta='Beratung anfragen', nav=[('Inseln', 'inseln'), ('Service', 'service'), ('Studio', 'studio'), ('Galerie', 'galerie'), ('Stimmen', 'stimmen'), ('Kontakt', 'kontakt')],
    hours=[('Termin', 'spontan oder nach Absprache'), ('Telefon', '04931 9196778')], rv_h2='Das sagen unsere <em>Kunden.</em>',
    form_opts=['Neue Küche', 'Küche auf der Insel', 'Badmöbel', 'Wohn- / Hauswirtschaftsraum', 'Sonstiges'],
    form_h3='Beratung anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin, auch bei Ihnen zu Hause.', form_btn='Rückruf anfordern',
    kt_ey='Norden', kt_h2='Wir freuen uns <em>auf Ihre Küche.</em>', kt_p='Küchen am Meer, ehemals Küchenstudio Pflüger. Inhaber Manuel Bley.',
    social=[('Instagram', 'https://www.instagram.com/kuechen.am.meer.gmbh/')],
    vars=V.format(ink='#2b2f33', mute='#55595d', p='#1f83bd', pi='#fff', a='#1f83bd', ai='#fff', dk='#173a52', s2='#f5f1ea', fh='"Lato",system-ui,sans-serif', fb='"Lato",system-ui,sans-serif', lh=72, ft='#173a52'),
    css='''.h2{font-weight:900;letter-spacing:-.02em;line-height:1.08}.h2 em{font-style:normal;color:#a9772c}.hp h1{font-weight:900}.hp h1 em{color:#a9772c}.st.dk .h2 em{color:#e7c48c}.ey{color:#1f7bb0}.st.dk .ey{color:#bfe0f3}.ft img{background:#fff;padding:8px}
.comp .c1{inset:0 12% 10% 0}.rd .road div::before{background:#1f83bd}''' + RUND)
S['logo'] = 'logo.png'
S['bot'] = BOT('Wiebke', 'Ihre Küchen-Lotsin', 'Küchen am Meer', S, [
    ['Liefern Sie auf die Inseln?', 'Ja, auf alle Ostfriesischen Inseln: Borkum, Juist, Norderney, Baltrum, Langeoog, Spiekeroog und Wangerooge. Inklusive Montage vor Ort.'],
    ['Kommen Sie auch nach Hause?', 'Ja, auf Wunsch beraten wir Sie gern bei Ihnen zu Hause.'],
    ['Wie erreiche ich Sie?', 'Telefon 04931 9196778 oder einfach vorbeikommen: Gewerbestraße 26 in Norden.']],
    ['#inseln', '#service', '#studio', '#kontakt'])
P = R + 'meer/img/'
S['img'] = {'logo.png': (P + 'i000.png', 564), 'h1.jpg': (P + 'i022.jpg', 1900), 'h2.jpg': (P + 'i001.jpg', 1000), 'h3.jpg': (P + 'i016.jpg', 1000),
    'insel.jpg': (P + 'i015.jpg', 1000), 'team.jpg': (P + 'i021.jpg', 600), 'g1.jpg': (P + 'i015.jpg', 1000), 'g2.jpg': (P + 'i017.jpg', 1000), 'g3.jpg': (P + 'i018.jpg', 1000), 'g4.jpg': (P + 'i014.jpg', 1000), 'g5.jpg': (P + 'i020.jpg', 1000)}
S['body'] = b_meer


# ───────────── 4. Küchenatelier im Schloss, Olga Kliewer, Herzebrock-Clarholz ─────────────
def b_klie(s):
    return (hd(s, True) + hero_x(s, dict(bg='schloss.jpg', img='olga.jpg', alt='Olga Kliewer, Küchenatelier im Schloss', pos='50% 30%',
        ey='Küchenatelier im Schloss Möhler · Olga Kliewer',
        h1='Deutschlands erstes Küchenatelier <em>im Schloss.</em>',
        sub='Persönliche Küchenplanung in historischem Ambiente. Und mit der VR-Brille gehen Sie durch Ihre neue Küche, bevor auch nur ein Schrank steht.'))
        + ytvideo('film', 'Willkommen', 'Das Küchenstudio <em>der Zukunft.</em>', 'Ein kurzer Rundgang durch Schloss Möhler und das Atelier.', 'eNaw-nJD-qk', 'film.jpg', 'alt')
        + eltern('vr', 'vr.jpg', 'Küchenplanung in Virtual Reality', 'Erst durchgehen, <em>dann entscheiden.</em>', 'Pläne und Bilder reichen oft nicht, um sich das Ergebnis vorzustellen. Deshalb planen wir mit VR-Brille: im Atelier oder direkt auf Ihrer Baustelle.',
            ['Laufwege abgehen und Höhen realistisch erleben', 'Ausgefallene Farben in Ruhe ausprobieren', 'Virtueller Rundgang auch vor Ort möglich'], 'VR-Planung anfragen', rev=True)
        + scroller('planungen', 'Unsere Planungen', 'Vom Klassiker <em>bis Schwarz-Gold.</em>', 'Ein Ausschnitt aus unseren Planungen. Jede davon für einen anderen Raum und einen anderen Menschen.', [
            ('Furnier und Stein', 'p1.jpg', 'Ein Klassiker für alle Zeiten.', '50% 50%'),
            ('Schwarze Küche mit Weinbar', 'p2.jpg', 'Stein, Licht und viel Tiefe.', '50% 50%'),
            ('Küche in Greige', 'p3.jpg', 'Offen, hell, mit großem Esstisch.', '50% 50%'),
            ('Schwarz-goldene Küche', 'p4.jpg', 'Für alle, die es besonders mögen.', '50% 50%'),
            ('Lebendige Akzente', 'p5.jpg', 'Mit eigener Weinbar.', '50% 50%'),
            ('Zartgrüne Küche', 'p6.jpg', 'Ruhig und wohnlich.', '50% 50%'),
            ('Küche mit farbigem Akzent', 'p7.jpg', 'Graphit trifft warmes Rot.', '50% 50%')], 'alt')
        + ablauf('ablauf', 'So läuft es ab', 'In vier Schritten <em>zu Ihrer Küche.</em>', 'Der erste Schritt kostet nichts und geht bequem online.', [
            ('Kostenloses Kennenlernen', 'Wir besprechen Details und Ablauf der Planung. Online, maximal 30 Minuten.'),
            ('Bedarfsermittlung', 'Ihre Anforderungen, gezielte Fragen und erste Lösungen. Online, Dauer nach Wunsch.'),
            ('Küchenplanung', 'Ihre Traumküche nach Ihren Wünschen und Ihrem Budget, in 90 Tagen ab Bedarfsermittlung.'),
            ('Virtueller Rundgang', 'Wir finalisieren die Details, und Sie gehen durch Ihre zukünftige Küche.')])
        + story('schloss', 'Schloss Möhler', 'Markenküchen <em>in historischer Kulisse.</em>', [
            'Mit Schloss Möhler hat Olga Kliewer einen der schönsten historischen Orte in Westfalen für ihr Atelier gewählt. Auf rund 200 Quadratmetern zeigt sie ein kleines, feines Sortiment ausgewählter Küchen.',
            'Ihr Grundsatz: weniger ist mehr. Ihr Wissen bringt sie auch als Expertin und Sprecherin beim Küchengipfel „INSIDE“ ein.'],
            'tuer.jpg', 'Eingang zum Küchenatelier in Schloss Möhler',
            tl=[('200 m²', 'Ausstellung im Schloss'), ('Online', 'kostenloses Erstgespräch'), ('VR', 'Rundgang vor dem Kauf')], cls='dk')
        + svc('service', 'Exklusiver Service', 'Was Sie <em>hier erwartet.</em>', '', [
            ('Entspannte Beratung', 'Ohne Trubel, mit Zeit für Ihre Fragen. Termine nach Vereinbarung.'),
            ('Kochevents im Schloss', 'In der modernen Showküche wird auch gekocht. Termine auf Anfrage.'),
            ('Ausstellungsstücke', 'Einzelne Küchen, Geräte und Möbel aus der Ausstellung sind zum Sonderpreis zu haben.')])
        + marquee(['BALLERINA KÜCHEN', 'SACHSENKÜCHEN', 'HÄCKER', 'BERBEL', 'BORA', 'BOSCH', 'MIELE', 'V-ZUG', 'BLANCO', 'QUOOKER', 'STRASSER', 'VILLEROY &amp; BOCH'])
        + contact(s) + footer(s))

S = SITES['klie'] = site(
    slug='kuechenatelier-im-schloss', firma='Küchenatelier im Schloss', web='kuechenatelier-im-schloss.de', fonts='r45schloss', runde=RUNDE,
    title='Küchenatelier im Schloss – Küchenplanung mit VR-Brille', desc='Küchenatelier im Schloss Möhler in Herzebrock-Clarholz: Olga Kliewer plant Ihre Küche persönlich, mit VR-Rundgang vor dem Kauf. Erstgespräch kostenlos.',
    tel='0157 78905746', tel_i='+4915778905746', mail='olga.kliewer@kuechenatelier-im-schloss.de', adresse='Schlossallee 7, 33442 Herzebrock-Clarholz', google=None,
    cta='Kennenlernen buchen', nav=[('Film', 'film'), ('VR-Planung', 'vr'), ('Planungen', 'planungen'), ('Ablauf', 'ablauf'), ('Das Schloss', 'schloss'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '9:00 – 19:00 (telefonisch)'), ('Sa', '9:00 – 16:00 (telefonisch)'), ('Termine', 'nach Vereinbarung')],
    form_opts=['Kostenloses Online-Kennenlernen', 'Küchenplanung mit VR-Brille', 'Ausstellungsstück', 'Kochevent', 'Sonstiges'],
    form_h3='Kostenloses Kennenlernen', form_p='Nennen Sie uns Ihre Nummer. Wir melden uns und finden einen Termin, online oder im Schloss.', form_btn='Termin anfragen',
    kt_ey='Schloss Möhler', kt_h2='Treten Sie <em>ein.</em>', kt_p='Olga Kliewer freut sich auf Ihren Besuch in Herzebrock-Clarholz.',
    social=[('Instagram', 'https://www.instagram.com/kuechenatelier.im.schloss/')],
    vars=V.format(ink='#24231f', mute='#57534a', p='#8a763a', pi='#fff', a='#8a763a', ai='#fff', dk='#2c2a24', s2='#f5f2eb', fh='"Cormorant Garamond",Georgia,serif', fb='"Montserrat",system-ui,sans-serif', lh=66, ft='#24221d'),
    css='''.h2{font-weight:600;letter-spacing:-.01em;line-height:1.05;font-size:clamp(36px,4.6vw,68px)}.h2 em{font-style:italic;color:#8a763a}.hx h1{font-weight:600;font-size:clamp(42px,5vw,78px)}.hx h1 em{font-style:italic;color:#8a763a}.st.dk .h2 em{color:#e0cd95}.ft img{background:#fff;padding:8px}
.rd .road div::before{background:#8a763a}.el figure img{aspect-ratio:4/3}''' + RUND)
S['css2'] = EMO('248,245,238', pos='70% 45%', pic_w=360, mpos='50% 40%', mh=36) + '.hx .pic{align-self:end}.hx h1{letter-spacing:-.015em}'
S['logo'] = 'logo.png'
S['bot'] = BOT('Viola', 'Ihre Küchen-Lotsin', 'dem Küchenatelier im Schloss', S, [
    ['Was kostet das Erstgespräch?', 'Nichts. Das Online-Kennenlernen dauert maximal 30 Minuten und ist kostenlos.'],
    ['Wie funktioniert die VR-Planung?', 'Sie setzen eine VR-Brille auf und gehen durch Ihre geplante Küche, im Atelier oder auf Ihrer Baustelle.'],
    ['Wo finde ich Sie?', 'In Schloss Möhler, Schlossallee 7 in Herzebrock-Clarholz. Termine nach Vereinbarung.']],
    ['#film', '#vr', '#planungen', '#kontakt'])
P = R + 'klie/img/'
S['img'] = {'logo.png': (P + 'i000.webp', 700), 'schloss.jpg': (P + 'i021.jpg', 2000), 'olga.jpg': (P + 'i002.jpg', 1100, (0.22, 0.04, 0.82, 1.0)), 'film.jpg': (R + 'klie/yt_eNaw-nJD-qk.jpg', 1280, (0, 0.01, 1, 0.99)),
    'vr.jpg': (P + 'i039.jpg', 1500), 'p1.jpg': (P + 'i046.jpg', 820), 'p2.jpg': (P + 'i047.jpg', 820), 'p3.jpg': (P + 'i043.webp', 820), 'p4.jpg': (P + 'i056.jpg', 820), 'p5.jpg': (P + 'i044.jpg', 820), 'p6.jpg': (P + 'i057.jpg', 820), 'p7.jpg': (P + 'i055.jpg', 820),
    'tuer.jpg': (P + 'i022.jpg', 1500)}
S['body'] = b_klie


# ───────────── 5. KüchenOase Hallen, Duisburg ─────────────
def b_oase(s):
    return (hd(s, True) + hero_split(s, dict(side='l',
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], big='OASE', pos={'h1.jpg': '60% 50%', 'h3.jpg': '45% 50%'},
        ubar=[('460 m²', 'mit rund 15 Küchen'), ('Eigenes Montageteam', 'keine Subunternehmer'), ('Seit 2012', 'familiengeführt in Duisburg')],
        ey='KüchenOase Hallen · Küchenstudio in Duisburg-Neumühl',
        h1='Küchenträume <em>werden bei uns wahr.</em>',
        sub='Persönliche Beratung, millimetergenaue 3D-Planung und Montage durch das eigene Team. Ehrlich und ohne Verkaufsdruck.'))
        + scroller('ausstellung', 'Unsere Ausstellung', 'Rund 15 Küchen <em>zum Anfassen.</em>', 'Auf 460 Quadratmetern vergleichen Sie Modelle, Materialien und Geräte. Für jeden Geschmack und jede Preisklasse.', [
            ('Insel mit Blumen und Licht', 'a1.jpg', 'Viel Platz zum Kochen und Reden.', '50% 50%'),
            ('Marmoroptik und Schwarz', 'a2.jpg', 'Große Insel mit Spüle.', '50% 50%'),
            ('Theke in Holz', 'a3.jpg', 'Für Frühstück und Feierabend.', '50% 50%'),
            ('Landhaus in Hellgrau', 'a4.jpg', 'Mit passendem Vitrinenschrank.', '50% 50%'),
            ('Helles Holz', 'a5.jpg', 'Klar, freundlich, pflegeleicht.', '50% 50%'),
            ('Weinkühlschrank', 'a6.jpg', 'Auch Details zeigen wir in echt.', '50% 50%')])
        + eltern('barrierefrei', 'barr.jpg', 'Barrierefreie Küchen', 'Eine Küche, <em>die sich Ihnen anpasst.</em>', 'Arbeitsplatte und Oberschränke lassen sich nach oben oder unten fahren. So nutzen Sie und Ihr Partner oder Ihre Partnerin dieselbe Küche, ganz unkompliziert.',
            ['Unterfahrbare, absenkbare Arbeitsplatte', 'Schränke, die zu Ihnen herunterkommen', 'Beratung auch zu möglichen Zuschüssen'], 'Beratung anfragen', cls='alt', rev=True)
        + ablauf('leistungen', 'Unsere Leistungen', 'Alles aus einer Hand, <em>von Anfang an.</em>', 'Auch über den Kauf hinaus sind Sie bei uns gern gesehen.', [
            ('Beratung & Aufmaß', 'Wir nehmen uns Zeit, prüfen die Details vor Ort und messen bei Ihnen zu Hause.'),
            ('3D-Planung', 'Millimetergenau am Computer, abgestimmt auf Raum, Stil und Budget.'),
            ('Montage & Anschluss', 'Im Preis enthalten. Elektro- und Sanitär-Grundanschlüsse erledigen erfahrene Handwerker.'),
            ('Finanzierung', 'Flexible Raten und Laufzeiten, bis hin zur 0-%-Finanzierung.')])
        + story('familie', 'Familie Hallen', 'Keine Massenabfertigung, <em>sondern Menschen.</em>', [
            'Wolfgang Hallen hat jahrzehntelang Erfahrung im Küchenverkauf gesammelt, bevor er sich 2012 in Duisburg selbstständig gemacht hat.',
            'Heute kommen Kunden aus dem gesamten Ruhrgebiet zu uns: aus Duisburg, Oberhausen, Essen, Mülheim, Bottrop und Moers.'],
            'chef.jpg', 'Wolfgang Hallen in der Ausstellung',
            tl=[('Mo – Fr', '10 – 19 Uhr'), ('Samstag', '10 – 17 Uhr'), ('Telefon', '0203 48296786')], cls='dk')
        + promo('modernisierung', 'mod.jpg', 'Alternative zum Neukauf', 'Alte Küche? <em>Vielleicht reicht ein Facelift.</em>', 'Bevor Sie alles neu kaufen: Wir tauschen auch einzelne Teile aus oder renovieren Ihre bestehende Küche.',
            ['Neue Fronten oder Arbeitsplatte', 'Austausch von Elektrogeräten', 'Ausstellungsküchen zu reduzierten Preisen'], 'Modernisierung anfragen', 'alt')
        + faq('Häufige Fragen', 'Kurz <em>beantwortet.</em>', [
            ('Übernehmen Sie Aufmaß und Montage?', 'Ja. Aufmaß bei Ihnen zu Hause, Lieferung und Montage durch unser eigenes Montageteam. Das Verpackungsmaterial entsorgen wir.'),
            ('Wie läuft die Beratung ab?', 'Wir nehmen uns Zeit für Wünsche, Raum und Budget, entwickeln gemeinsam ein Konzept und zeigen Ihnen die Planung in 3D.'),
            ('Welche Marken gibt es bei Ihnen?', 'Zum Beispiel Häcker, Express Küchen, Baumann Group, Neff, Siemens, Blanco, Franke, Bora, Falmec und Quooker.'),
            ('Planen Sie auch barrierefrei?', 'Ja. Wir stimmen die Küche auf Ihre Situation ab und beraten Sie auch zu möglichen Zuschüssen.')], id='fragen')
        + contact(s) + footer(s))

S = SITES['oase'] = site(
    slug='kuechenoase-hallen-duisburg', firma='KüchenOase Hallen e.K.', web='kuechenoase-hallen.de', fonts='r45lato', runde=RUNDE,
    title='KüchenOase Hallen – Ihr Küchenstudio in Duisburg', desc='KüchenOase Hallen in Duisburg: rund 15 Ausstellungsküchen auf 460 m², 3D-Planung, eigenes Montageteam und barrierefreie Küchen für das Ruhrgebiet.',
    tel='0203 48296786', tel_i='+4920348296786', mail='info@kuechenoase-hallen.de', adresse='Theodor-Heuss-Straße 3, 47167 Duisburg', google=None,
    cta='Beratung vereinbaren', nav=[('Ausstellung', 'ausstellung'), ('Barrierefrei', 'barrierefrei'), ('Leistungen', 'leistungen'), ('Familie', 'familie'), ('Fragen', 'fragen'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 19:00'), ('Sa', '10:00 – 17:00')],
    form_opts=['Neue Küche planen', 'Barrierefreie Küche', 'Küchenmodernisierung', 'Ausstellungsküche / Angebot', 'Sonstiges'],
    form_h3='Beratung vereinbaren', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Duisburg-Neumühl', kt_h2='Wir freuen uns <em>auf Ihren Besuch.</em>', kt_p='Sie finden uns in der Theodor-Heuss-Straße 3 – 5.',
    social=[('Instagram', 'https://www.instagram.com/kuechenoase.hallen/')],
    vars=V.format(ink='#1e2a22', mute='#4d5951', p='#23803a', pi='#fff', a='#23803a', ai='#fff', dk='#12351d', s2='#f1f6f2', fh='"Lato",system-ui,sans-serif', fb='"Open Sans",system-ui,sans-serif', lh=28, ft='#0f2c18'),
    css='''.h2{font-weight:900;letter-spacing:-.02em;line-height:1.08}.h2 em{font-style:normal;color:#23803a}.st.dk .h2 em{color:#9fdcae}.ft img{background:#fff;padding:10px}.rd .road div::before{background:#23803a}''' + RUND)
S['css2'] = hzcss('#12351d', em='#9fdcae', ey='#bfe8c9', stroke='rgba(159,220,174,.35)') + '.hz h1{font-weight:900}'
S['logo'] = 'logo.png'
S['bot'] = BOT('Olli', 'Ihr Küchen-Lotse', 'der KüchenOase', S, [
    ['Wann haben Sie geöffnet?', 'Mo–Fr 10–19 Uhr, Sa 10–17 Uhr.'],
    ['Ist die Montage dabei?', 'Ja, die Montage Ihrer neuen Küche ist im Preis enthalten und erfolgt durch unser eigenes Team.'],
    ['Planen Sie barrierefrei?', 'Ja, zum Beispiel mit absenkbarer Arbeitsplatte. Wir beraten auch zu möglichen Zuschüssen.']],
    ['#ausstellung', '#barrierefrei', '#leistungen', '#kontakt'])
P = R + 'oase/wp/'
S['img'] = {'logo.png': (R + 'oase/img/i000.png', 270), 'h1.jpg': (P + '1578.jpeg', 1900), 'h2.jpg': (P + '1099.jpg', 1900), 'h3.jpg': (P + '1039.jpg', 1900),
    'a1.jpg': (P + '1010.jpg', 1200), 'a2.jpg': (P + '1011.jpg', 1200), 'a3.jpg': (P + '1043.jpg', 1200), 'a4.jpg': (P + '1041.jpg', 1200), 'a5.jpg': (P + '1042.jpg', 1200), 'a6.jpg': (P + '1058.jpg', 1200),
    'barr.jpg': (P + '1126.jpg', 1024), 'chef.jpg': (P + '244.jpg', 896), 'mod.jpg': (P + '1059.jpg', 1200)}
S['body'] = b_oase

for _s in SITES.values():
    _s['css2'] = (_s.get('css2') or '') + FIX
