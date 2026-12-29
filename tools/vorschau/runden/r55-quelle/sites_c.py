"""Akquise DM 29.12.2026 · Küchenstudios: akzent Küchen (Nordhorn), KüchenTrend (Bielefeld), Schorn Einbauküchen (Troisdorf).
Texte, Bilder und Fakten nur von den Originalseiten (und dem eigenen Instagram). Keine Preise, keine Sterne ohne geprüfte Zahl."""
from common import *
from sites_a import V, RUND, FIX, hzcss
SITES = {}
R = '/home/claude/r55raw/'
RUNDE = 'Akquise DM 29.12.2026'


def rv(s, items, note, h2='Das sagen <em>unsere Kunden.</em>', src='Kundenstimme'):
    """Stimmen ohne Score, Herkunft ehrlich benannt."""
    c = ''.join(f'<div class="cd"><p>„{t}“</p><small>{n}</small></div>' for t, n in items) * 2
    return (f'<section class="sec rv" id="stimmen" style="overflow:hidden"><div class="w"><h2 class="h2">{h2}</h2></div>'
            f'<div class="trk">{c}</div><div class="w"><p class="note">{note}</p></div></section>')


# ───────────── 1. akzent Küchen, Nordhorn ─────────────
def b_az(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], side='r', big='3D',
        ey='akzent Küchen · Nordhorn · Walther-Bothe-Straße 10',
        h1='Küchen fürs Leben. <em>Geplant in Lebensgröße.</em>',
        sub='Wir planen Ihre Küche gemeinsam mit Ihnen und zeigen sie Ihnen an unseren Beraterplätzen in 3D, per Beamer in Lebensgröße. Von der Beratung bis zur Montage, und natürlich auch danach.',
        ubar=[('30+', 'Jahre akzent Team'), ('DE · NL', 'Kunden von beiden Seiten'), ('Eigene', 'Monteure')]))
        + story('team', 'Das sind wir', 'Ehrliche Fachleute, <em>die ihr Handwerk gelernt haben.</em>', [
            'Unser akzent Team besteht seit über 30 Jahren aus ehrlichen Fachleuten. Langjährige Erfahrung und Spaß an der Arbeit sind die Grundlage unseres Unternehmens.',
            'Fachberater, Backoffice, Monteure, Auslieferer, Lager und Hund Karl als Stressmanager: Alle zusammen sorgen wir dafür, dass Sie rundum zufrieden sind.'],
            'team.jpg', 'Das akzent Team vor dem Showroom in Nordhorn',
            tl=[('Beratung', 'nach Termin'), ('Montage', 'eigenes Team'), ('Service', 'auch nach dem Kauf')], cls='dk')
        + ablauf('ablauf', "So wird's gemacht", 'Ihre Wünsche zuerst, <em>dann die Planung.</em>', 'Damit Ihr Termin bei uns sich wirklich lohnt, können Sie uns Ihre Vorstellungen schon vorher mitteilen.', [
            ('Konfigurator ausfüllen', 'Stil, Küchenform, Frontmaterial, Optik, Farbe und Budget: Ein paar Klicks, und wir wissen, worauf es Ihnen ankommt.'),
            ('Termin vereinbaren', 'Unsere Fachberater nehmen sich Zeit für Sie, in unserer Ausstellung in Nordhorn.'),
            ('Planung in Lebensgröße', 'Wir präsentieren Ihnen das Ergebnis in 3D, per Beamer in Originalgröße. So sehen Sie Ihre Küche, bevor sie gebaut wird.'),
            ('Lieferung & Montage', 'Unsere Monteure bauen ordentlich und genau auf. Und wenn etwas nicht passt, kümmern wir uns.')], 'alt')
        + scroller('kuechen', 'Unsere Küchen', 'Für jeden Stil <em>die passende Küche.</em>', 'Modern, klassisch, Industrial, Landhaus oder grifflos. Ein Ausschnitt:', [
            ('Modern', 'k1.jpg', 'Klare Linien, warme Hölzer und Technik, die mitdenkt.', '50% 50%'),
            ('Klassisch', 'k2.jpg', 'Zeitlos, wohnlich und mit Liebe zum Detail.', '50% 50%'),
            ('Industrial', 'k3.jpg', 'Schwarz, Metall und Holz: kantig und gemütlich zugleich.', '50% 50%'),
            ('Landhaus', 'k4.jpg', 'Rahmenfronten, helle Töne, viel Platz am Tisch.', '50% 50%'),
            ('Grifflos', 'k5.jpg', 'Ruhige Flächen, leicht zu reinigen.', '50% 50%'),
            ('Mit Insel', 'k6.jpg', 'Kochen mitten im Raum, mit Blick auf die Gäste.', '50% 50%')])
        + team('menschen', 'Ihre Ansprechpartner', 'Gesichter, <em>keine Hotline.</em>', 'Ein Teil des Teams, das Ihre Küche plant.', [
            ('p1.jpg', 'Stefan Haverland', 'Geschäftsführung'), ('p2.jpg', 'Mick Haverland', 'Geschäftsführung · Verkauf'),
            ('p3.jpg', 'Jos Hermelink', 'Fachberater'), ('p4.jpg', 'Thorsten Reineke', 'Fachberater'),
            ('p5.jpg', 'Frank Hans', 'Fachberater'), ('p6.jpg', 'Hund Karl', 'Stressmanager')], 'alt')
        + rv(s, [('Ich liebe meine neue Küche. Die Planung mit Ralf war toll, Beratung 1A. Die Jungs, die sie aufgebaut haben, waren sehr ordentlich, genau und sehr nett.', 'Fatma B.'),
                 ('Angemackte Teile wurden bei der Montage unaufgefordert notiert und binnen 2–3 Wochen ausgetauscht. Immer wieder gerne!', 'Jesco K.'),
                 ('Die Planung lief sehr professionell und kompetent ab, und das Ergebnis ist noch schöner, als wir es uns vorgestellt hatten. Hier sind Perfektionisten am Werk.', 'Meike V., aus Delden'),
                 ('Ze dringen je niks op en geven jou alle tijd. Ik raad akzent zeker aan!', 'Marlie H., Nederland')],
              'Auszüge aus Rezensionen, die auf der akzent-Website stehen, gekürzt.')
        + svc('service', 'Auch für unsere Nachbarn', 'Welkom <em>in Nordhorn.</em>', 'Auch Kunden aus den Niederlanden planen ihre Küche bei uns. Unsere Website gibt es auf Deutsch, Niederländisch und Englisch.', [
            ('Termin nach Wunsch', 'Bitte vereinbaren Sie vorab einen Termin, dann haben unsere Fachberater ganz in Ruhe Zeit für Sie.'),
            ('Donnerstags bis 20 Uhr', 'Mo, Di, Mi, Fr 9 bis 18 Uhr, Do 9 bis 20 Uhr, Sa 9 bis 16 Uhr.'),
            ('Kundendienst', 'Bei Fragen zu Möbelteilen oder Geräten außerhalb der Garantie: support@akzent-kueche.de.')])
        + contact(s) + footer(s))

S = SITES['az'] = site(
    slug='akzent-kuechen-nordhorn', firma='akzent Küchen GmbH & Co. KG', web='akzent-kuechen.de', fonts='r51ol', runde=RUNDE,
    title='akzent Küchen Nordhorn – Küchen fürs Leben', desc='akzent Küchen in Nordhorn: Küchenplanung in 3D und Lebensgröße, eigene Montage, Beratung auf Deutsch, Niederländisch und Englisch. Walther-Bothe-Straße 10.',
    tel='05921 722112', tel_i='+495921722112', mail='info@akzent-kueche.de', adresse='Walther-Bothe-Straße 10, 48529 Nordhorn', google=None,
    cta='Termin vereinbaren', nav=[('Team', 'team'), ('Ablauf', 'ablauf'), ('Küchen', 'kuechen'), ('Menschen', 'menschen'), ('Stimmen', 'stimmen'), ('Kontakt', 'kontakt')],
    hours=[('Mo, Di, Mi, Fr', '9:00 – 18:00'), ('Do', '9:00 – 20:00'), ('Sa', '9:00 – 16:00')],
    form_opts=['Neue Küche', 'Küche mit Insel', 'Hauswirtschaftsraum', 'Praxis / Labor', 'Sonstiges'],
    form_h3='Beratungstermin anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin in unserer Ausstellung.', form_btn='Rückruf anfordern',
    kt_ey='Nordhorn', kt_h2='Wir sind <em>für Sie da.</em>', kt_p='akzent Küchen GmbH & Co. KG, Geschäftsführer Stefan und Mick Haverland.',
    social=[('Instagram', 'https://www.instagram.com/akzent_kuechen/')],
    vars=V.format(ink='#2b2724', mute='#5d5853', p='#4f4a46', pi='#fff', a='#ffec18', ai='#2b2724', dk='#3d3936', s2='#f4f2ef', fh='"Montserrat",system-ui,sans-serif', fb='"Montserrat",system-ui,sans-serif', lh=44, ft='#2b2724'))
S['css'] = ('.h2{font-weight:300;letter-spacing:-.02em;line-height:1.08}.h2 em{font-style:normal;font-weight:800}.ey{color:#8a7f00}.st.dk .ey{color:#ffec18}'
            '.st.dk .h2,.st.dk .h2 em{color:#fff}.st.dk .h2 em{box-shadow:inset 0 -.28em 0 rgba(255,236,24,.55)}.ft img{filter:none;background:#fff;padding:8px}'
            '.btn-a{color:#2b2724!important}' + RUND + hzcss('#4f4a46', em='#ffec18', ey='#ffec18') + FIX)
S['css2'] = '.hz h1 em{color:#ffec18!important}@media(max-width:820px){.tm .grid{grid-template-columns:repeat(2,1fr)!important}}.hz .btn-a{background:#ffec18!important;color:#2b2724!important}.st.dk .tl div::before{background:#ffec18}.tm figure div img{object-position:50% 20%}'
S['logo'] = 'logo.svg'
S['bot'] = BOT('Merle', 'Ihre Küchen-Lotsin', 'akzent Küchen', S, [
    ['Wann haben Sie geöffnet?', 'Montag, Dienstag, Mittwoch und Freitag 9 bis 18 Uhr, donnerstags 9 bis 20 Uhr, samstags 9 bis 16 Uhr. Bitte vereinbaren Sie vorab einen Termin.'],
    ['Wie läuft die Planung?', 'Sie teilen uns vorab Ihre Wünsche mit, dann planen wir gemeinsam und zeigen Ihnen die Küche in 3D, per Beamer in Lebensgröße.'],
    ['Kommen auch Kunden aus den Niederlanden?', 'Ja, viele Rezensionen kommen von Kunden aus den Niederlanden. Unsere Website gibt es auch auf Niederländisch und Englisch.']],
    ['#team', '#ablauf', '#kuechen', '#kontakt'])
P = R + 'az/img/'
S['img'] = {'logo.svg': (R + 'az/logo.svg', 0), 'h1.jpg': (P + 'i034.jpg', 1920), 'h2.jpg': (P + 'i194.jpg', 1920), 'h3.jpg': (P + 'i035.jpg', 1920),
    'team.jpg': (P + 'i081.jpg', 1600),
    'k1.jpg': (P + 'i097.jpg', 1200), 'k2.jpg': (P + 'i130.jpg', 1200), 'k3.jpg': (P + 'i163.jpg', 1200), 'k4.jpg': (P + 'i176.jpg', 1200),
    'k5.jpg': (P + 'i086.jpg', 1200), 'k6.jpg': (P + 'i095.jpg', 1200),
    'p1.jpg': (P + 'i039.jpg', 600), 'p2.jpg': (P + 'i040.jpg', 600), 'p3.jpg': (P + 'i041.jpg', 600), 'p4.jpg': (P + 'i042.jpg', 600),
    'p5.jpg': (P + 'i043.jpg', 600), 'p6.jpg': (P + 'i080.jpg', 700)}
S['body'] = b_az


# ───────────── 2. KüchenTrend, Bielefeld ─────────────
def b_kt(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], side='l', big='KT',
        ey='KüchenTrend · Bielefeld · Altenburger Straße 1',
        h1='Eigene Tischler. <em>Keine Subunternehmer.</em>',
        sub='Seit 25 Jahren in Bielefeld: Wir planen Ihre Küche in 3D, liefern sie und bauen sie mit unseren eigenen, ausgebildeten Tischlern auf, inklusive aller Anschlüsse.',
        ubar=[('400 m²', 'Ausstellung auf zwei Etagen'), ('3D', 'Planung'), ('Eigene', 'Tischler & Montage')]))
        + gallery('referenzen', 'Referenzen', 'Echte Küchen, <em>echte Kunden.</em>', [
            ('r1.jpg', 'w', '50% 50%'), ('r2.jpg', '', '50% 50%'), ('r3.jpg', '', '50% 50%'), ('r4.jpg', '', '50% 50%'),
            ('r5.jpg', 'w', '50% 50%'), ('r6.jpg', '', '50% 50%'), ('r7.jpg', '', '50% 50%'), ('r8.jpg', '', '50% 50%'), ('r9.jpg', '', '50% 50%'), ('r10.jpg', '', '50% 50%')], 'alt')
        + story('ausstellung', 'Küchenausstellung', 'Von der Landhausküche <em>bis zur Designerküche.</em>', [
            'Auf über 400 Quadratmetern und zwei Etagen zeigen wir verschiedenste Stilrichtungen, dazu Einbaugeräte, Arbeitsplatten aus Granit, Keramik, Glas, Edelstahl oder Holzwerkstoff und viel Zubehör.',
            'Unser Motto: „Geht nicht, gibt’s nicht.“ Für Problemräume entwickeln wir Speziallösungen, und Maßanfertigungen erledigen unsere Tischler gleich mit.'],
            'aus.jpg', 'Küchenausstellung KüchenTrend Bielefeld',
            tl=[('Mo – Fr', '10 – 19 Uhr'), ('Sa', '10 – 16 Uhr'), ('Beratung', 'auch bei Ihnen zu Hause')], cls='dk')
        + ablauf('service', 'Beratung & Service', 'Küche kaufen, <em>zurücklehnen, loslegen.</em>', 'Wir betreuen Sie vom ersten Besuch im Studio bis zur Renovierung Jahre später.', [
            ('Beratung', 'Im Studio in Bielefeld oder bei Ihnen zu Hause.'),
            ('Planung in 3D', 'Wir planen Ihre Küche von A bis Z und beraten Sie bei den passenden Einbaugeräten.'),
            ('Lieferung & Montage', 'Durch unsere eigenen Tischler, inklusive aller Anschlüsse. Service aus einer Hand.'),
            ('Finanzierung', 'Finanzkauf, Teil- oder Vollfinanzierung: Die Abwicklung mit unserer Partnerbank übernehmen wir.')])
        + scroller('kuechen', 'Ausstellungsküchen', 'So, wie Sie sie <em>bei uns sehen.</em>', 'Wir erneuern unsere Ausstellung regelmäßig. Dann gibt es Ausstellungsküchen zu besonders guten Preisen, fragen Sie einfach nach.', [
            ('Insel mit Theke', 'a1.jpg', 'Dunkle Arbeitsplatte, helle Fronten, Platz für Gäste.', '50% 50%'),
            ('Schwarz und Holz', 'a2.jpg', 'Grifflos, mit Lichtband über der Arbeitsfläche.', '50% 50%'),
            ('U-Form', 'a3.jpg', 'Viel Arbeitsfläche, alles in Griffweite.', '50% 50%'),
            ('Hochschrankwand', 'a4.jpg', 'Geräte auf Augenhöhe, Stauraum bis unter die Decke.', '50% 50%'),
            ('Landhaus', 'a5.jpg', 'Rahmenfronten und warme Töne.', '50% 50%'),
            ('Offen zum Wohnraum', 'a6.jpg', 'Regal statt Wand, Küche als Wohnzimmer.', '50% 50%')], 'alt')
        + eltern('kthome', 'kthome.jpg', 'KT home', 'Nicht nur Küche: <em>Wohnen erleben.</em>', 'Seit Juni 2024 zeigt KT home, eine Tochter von KüchenTrend, eine komplett eingerichtete Wohnwelt in Bielefeld.',
            ['Eingangsbereich, Flur und Gästebad', 'Wohnzimmer mit Kücheninsel', 'Schlafzimmer und Ankleide', 'Küche und Wohnen aus einem Guss geplant'], 'Besuch planen', rev=True)
        + marquee(['HÄCKER', 'NOBILIA', 'NOLTE', 'BORA', 'BOSCH', 'SIEMENS', 'MIELE', 'NEFF'])
        + contact(s) + footer(s))

S = SITES['kt'] = site(
    slug='kuechentrend-bielefeld', firma='KüchenTrend GmbH', web='kuechentrend.com', fonts='r51mb', runde=RUNDE,
    title='KüchenTrend Bielefeld – Küchenstudio mit eigenen Tischlern', desc='KüchenTrend in Bielefeld: 400 m² Küchenausstellung auf zwei Etagen, 3D-Planung, Lieferung und Montage durch eigene Tischler. Altenburger Str. 1, 33699 Bielefeld.',
    tel='0521 4792343', tel_i='+495214792343', mail='info@kuechentrend.com', adresse='Altenburger Str. 1, 33699 Bielefeld', google=None,
    cta='Beratung anfragen', nav=[('Referenzen', 'referenzen'), ('Ausstellung', 'ausstellung'), ('Service', 'service'), ('Küchen', 'kuechen'), ('KT home', 'kthome'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 19:00'), ('Sa', '10:00 – 16:00')],
    form_opts=['Neue Küche', 'Ausstellungsküche', 'Beratung bei mir zu Hause', 'Finanzierung', 'Sonstiges'],
    form_h3='Beratung anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und beantworten Ihre Fragen.', form_btn='Rückruf anfordern',
    kt_ey='Bielefeld', kt_h2='Kommen Sie <em>vorbei.</em>', kt_p='KüchenTrend Küchen, Bad und Elektrogeräte Vertriebs GmbH, Geschäftsführer Hans Peter Baatz.',
    social=[('Instagram', 'https://www.instagram.com/kuechentrendbielefeld/')],
    vars=V.format(ink='#1f1f1f', mute='#555', p='#d2343c', pi='#fff', a='#d2343c', ai='#fff', dk='#1f1f1f', s2='#f3f2f0', fh='"Jost",system-ui,sans-serif', fb='"Lato",system-ui,sans-serif', lh=34, ft='#1f1f1f'))
S['css'] = ('.h2{font-weight:500;letter-spacing:-.01em;line-height:1.06}.h2 em{font-style:normal;color:#d2343c}.st.dk .h2,.st.dk .h2 em{color:#fff}.ey{color:#d2343c}.st.dk .ey{color:#f2a4a8}'
            '.ft img{background:#fff;padding:8px}' + RUND + hzcss('#1f1f1f', em='#ff6b72', ey='#ff9aa0') + FIX)
S['css2'] = '.hz h1 em{color:#ff6b72!important}.st.dk .tl div::before{background:#d2343c}.gl .grid figure.w{grid-column:span 2}'
S['logo'] = 'logo.png'
S['bot'] = BOT('Jana', 'Ihre Küchen-Lotsin', 'KüchenTrend', S, [
    ['Wann haben Sie geöffnet?', 'Montag bis Freitag 10 bis 19 Uhr, samstags 10 bis 16 Uhr. Altenburger Straße 1 in Bielefeld.'],
    ['Wer baut die Küche auf?', 'Unsere eigenen ausgebildeten Tischler, keine Subunternehmer. Inklusive aller Anschlüsse.'],
    ['Gibt es Ausstellungsküchen?', 'Ja, regelmäßig. Wenn wir die Ausstellung erneuern, gibt es Küchen zu besonders guten Preisen. Fragen Sie einfach nach.']],
    ['#referenzen', '#ausstellung', '#service', '#kontakt'])
P = R + 'kt/img/'
S['img'] = {'logo.png': (P + 'i001.png', 706, 'alphacrop'), 'h1.jpg': (P + 'i009.jpg', 2048), 'h2.jpg': (P + 'i030.jpg', 2000), 'h3.jpg': (P + 'i031.jpg', 2000),
    'r1.jpg': (P + 'i090.jpeg', 800), 'r2.jpg': (P + 'i072.jpeg', 800), 'r3.jpg': (P + 'i076.jpeg', 800), 'r4.jpg': (P + 'i088.jpeg', 800),
    'r5.jpg': (P + 'i097.jpeg', 800), 'r6.jpg': (P + 'i084.jpeg', 800), 'r7.jpg': (P + 'i073.jpeg', 800), 'r8.jpg': (P + 'i105.jpeg', 800), 'r9.jpg': (P + 'i091.jpeg', 800), 'r10.jpg': (P + 'i082.jpeg', 800),
    'aus.jpg': (P + 'i062.jpeg', 800),
    'a1.jpg': (P + 'i060.jpeg', 800), 'a2.jpg': (P + 'i058.jpeg', 800), 'a3.jpg': (P + 'i057.jpeg', 800), 'a4.jpg': (P + 'i059.jpeg', 800),
    'a5.jpg': (P + 'i061.jpeg', 800), 'a6.jpg': (P + 'i067.jpeg', 800), 'kthome.jpg': (P + 'i055.jpeg', 800)}
S['body'] = b_kt


# ───────────── 3. Schorn Einbauküchen, Troisdorf ─────────────
def b_sc(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], side='r', big='800',
        ey='Schorn Einbauküchen · Troisdorf-Spich',
        h1='800 m² Küche. <em>Ihre Wohlfühlküche.</em>',
        sub='Auf 800 Quadratmetern Ausstellung zeigen wir Ihnen, wie Ihre neue Küche aussehen kann: Möbel und Technik, Farben, Formen und Facetten. Geplant von unseren Fachberatern, montiert von unserem eigenen Team.',
        ubar=[('800 m²', 'Ausstellung'), ('Kochschule', 'im Obergeschoss'), ('Eigene', 'Montage')]))
        + panels('projekte', 'Eigene Projekte', 'Küchen, die wir <em>gebaut haben.</em>', 'Keine Katalogbilder: echte Küchen unserer Kunden, geplant und montiert von Schorn.', [
            ('Materialmix', 'p1.jpg', 'Gemütlich, mit Holz und dunklen Fronten.', '50% 50%'),
            ('Extravagant', 'p2.jpg', 'Marmor, dunkles Grün und viel Licht.', '50% 50%'),
            ('Raumwunder', 'p3.jpg', 'Mattes Weiß, durchdacht bis in die Ecke.', '50% 50%'),
            ('Mit Treppenblick', 'p4.jpg', 'Individuell und maßgeschneidert.', '50% 50%'),
            ('Offen gedacht', 'p5.jpg', 'Insel in Schwarz, Raum zum Leben.', '50% 50%')])
        + story('ausstellung', 'Ausstellung Troisdorf', 'Immer anders. <em>Immer richtig.</em>', [
            'Unsere Ausstellung wird immer wieder neu gestaltet, kombiniert und dekoriert. Gerade erneuern wir sie komplett: Schorn wird Häcker Concept Store, mit neuen Böden, neuen Decken und neuen Möglichkeiten.',
            'Mit Fachwissen, guten Kontakten zu den Herstellern und der planerischen und handwerklichen Umsetzung Ihrer Ideen entsteht Ihre persönliche Küche.'],
            'aus.jpg', 'Ausstellung Schorn Einbauküchen',
            tl=[('Erdgeschoss', 'Küchenwelten'), ('Obergeschoss', 'mit Kochschule'), ('Online', '360°-Rundgang')], cls='dk')
        + eltern('facelift', 'facelift.jpg', 'Kleine Veränderungen, große Wirkung', 'Es muss nicht immer <em>eine neue Küche sein.</em>', 'Für einen frischen Eindruck kann ein Facelift schon reichen. Wir prüfen mit Ihnen, was bleibt und was sich lohnt.',
            ['Moderne Glasrückwand', 'Neuer Backofen', 'Arbeitsplatte aus edlem Naturstein'], 'Facelift besprechen', cls='alt', rev=True)
        + team('team', 'Unser Team', 'Familie Schorn <em>und Kollegen.</em>', 'Von der Geschäftsführung über Beratung und Planung bis zur Montage: Sie sprechen mit Menschen, die Ihre Küche kennen.', [
            ('t1.jpg', 'Peter Schorn', 'Geschäftsführung'), ('t2.jpg', 'Tobias Zinzius', 'Geschäftsführung'),
            ('t3.jpg', 'Sebastian Jeschke', 'Verkaufsleiter, Dipl. Designer (FH)'), ('t4.jpg', 'Anna Ahrends', 'Leitung Montage, Schreinermeisterin')])
        + svc('service', 'Für Sie', 'Planung, Objekt, <em>Montage.</em>', '', [
            ('Beratung & Planung', 'Unsere Fachberater planen Ihre Küche nach Ihren Wünschen, in der Ausstellung oder per 360°-Rundgang vorab.'),
            ('Objektabteilung', 'Für Objekte gibt es bei uns eine eigene Abteilung für Beratung und Planung.'),
            ('Eigene Montage', 'Unter Leitung einer Schreinermeisterin bauen unsere Monteure Ihre Küche auf.')])
        + contact(s) + footer(s))

S = SITES['sc'] = site(
    slug='schorn-einbaukuechen-troisdorf', firma='Schorn Einbauküchen-Vertriebsgesellschaft mbH', web='schorn-kuechen.de', fonts='r51plus', runde=RUNDE,
    title='Schorn Einbauküchen Troisdorf – 800 m² Küchenausstellung', desc='Schorn Einbauküchen in Troisdorf-Spich: 800 m² Ausstellung mit Kochschule, eigene Projekte, Facelift für bestehende Küchen, eigene Montage. Auf dem Vogelsang 1a.',
    tel='02241 941951-0', tel_i='+4922419419510', mail='info@schorn-kuechen.de', adresse='Auf dem Vogelsang 1a, 53842 Troisdorf', google=None,
    cta='Termin anfragen', nav=[('Projekte', 'projekte'), ('Ausstellung', 'ausstellung'), ('Facelift', 'facelift'), ('Team', 'team'), ('Service', 'service'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '9:00 – 18:00'), ('Sa', '9:00 – 16:00'), ('Lage', 'am Toom-Baumarkt in Spich')],
    form_opts=['Neue Küche', 'Facelift / Umbau', 'Objekt', 'Kochschule', 'Sonstiges'],
    form_h3='Beratungstermin anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin mit einem unserer Fachberater.', form_btn='Rückruf anfordern',
    kt_ey='Troisdorf', kt_h2='Besuchen Sie uns <em>in Spich.</em>', kt_p='Schorn Einbauküchen-Vertriebsgesellschaft mbH, Geschäftsführer Peter Schorn und Tobias Zinzius.',
    social=[('Instagram', 'https://www.instagram.com/schorn_einbaukuechen/')],
    vars=V.format(ink='#2e2e2e', mute='#5a5a5a', p='#3f5442', pi='#fff', a='#c8705f', ai='#fff', dk='#2f3b31', s2='#f5f2ea', fh='"Open Sans",system-ui,sans-serif', fb='"Open Sans",system-ui,sans-serif', lh=44, ft='#2f3b31'))
S['css'] = ('.h2{font-weight:300;letter-spacing:-.02em;line-height:1.08}.h2 em{font-style:normal;font-weight:700;color:#3f5442}.st.dk .h2,.st.dk .h2 em{color:#fff}.ey{color:#b0604f}.st.dk .ey{color:#f0d58c}'
            '.ft img{background:#fff;padding:8px}' + RUND + hzcss('#3f5442', em='#f0d58c', ey='#f0d58c') + FIX)
S['css2'] = '.hz h1 em{color:#f0d58c!important}@media(max-width:820px){.tm .grid{grid-template-columns:repeat(2,1fr)!important}}.tm .grid figure{max-width:260px}.hz .btn-a{background:#f0d58c!important;color:#2e2e2e!important}.st.dk .tl div::before{background:#f0d58c}.tm figure div img{object-position:50% 20%}'
S['logo'] = 'logo.png'
S['bot'] = BOT('Nele', 'Ihre Küchen-Lotsin', 'Schorn Einbauküchen', S, [
    ['Wann haben Sie geöffnet?', 'Montag bis Freitag 9 bis 18 Uhr, samstags 9 bis 16 Uhr. Sie finden uns am Toom-Baumarkt in Troisdorf-Spich.'],
    ['Muss es eine neue Küche sein?', 'Nicht unbedingt. Oft reicht ein Facelift: Glasrückwand, neuer Backofen oder eine Natursteinplatte.'],
    ['Wie groß ist die Ausstellung?', '800 Quadratmeter, im Obergeschoss mit Kochschule. Vorab können Sie sich im 360°-Rundgang umsehen.']],
    ['#projekte', '#ausstellung', '#facelift', '#kontakt'])
P = R + 'sc/img/'
S['img'] = {'logo.png': (R + 'sc/logo_comp.png', 600), 'h1.jpg': (P + 'i038.jpg', 2400), 'h2.jpg': (P + 'i468.jpg', 1170), 'h3.jpg': (P + 'i464.jpg', 1170),
    'p1.jpg': (P + 'i052.jpeg', 800), 'p2.jpg': (P + 'i105.jpeg', 800), 'p3.jpg': (P + 'i196.jpg', 800), 'p4.jpg': (P + 'i206.jpg', 800), 'p5.jpg': (P + 'i112.jpg', 800),
    'aus.jpg': (P + 'i467.jpg', 1170), 'facelift.jpg': (P + 'i162.jpg', 800),
    't1.jpg': (P + 'i440.jpg', 210), 't2.jpg': (P + 'i441.jpg', 210), 't3.jpg': (P + 'i448.jpg', 210), 't4.jpg': (P + 'i452.jpg', 210)}
S['body'] = b_sc
