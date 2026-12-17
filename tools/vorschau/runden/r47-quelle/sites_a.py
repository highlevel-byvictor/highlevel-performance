"""Akquise DM 17.12.2026 · Handwerk: Malermeister Baer (Wachtberg), Jansen Bedachungen (Kleve), Kraus Elektro-Service (Bergisch Gladbach),
Stegemann Malermeister (Hagen), Oliver Kleps (Essen). Texte, Zahlen und Bilder nur von den eigenen Seiten bzw. dem eigenen Instagram."""
from common import *
import glob as _g
SITES = {}
def D(k, n, w=1600, *m):
    f = _g.glob(f'{R}d/{k}/img/{n:03d}.*'); assert f, (k, n); return (f[0], w) + m
def HB(n, w=1600, *m): return (f'{R}hi/baer/{n}.jpg', w) + m
WP = '.ft img{background:#fff;padding:8px 12px}'
IMG = 'https://www.instagram.com/'

# ───────────── 1 · Malermeister Baer, Wachtberg ─────────────
def b_baer(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 45%', 'h2.jpg': '50% 40%', 'h3.jpg': '50% 40%'}, big='1990',
        ubar=[('Seit 1990', 'Ihr Meisterbetrieb'), ('Mo – Sa', 'Beratung von 8 bis 20 Uhr'), ('Wachtberg', 'Bonn und Rhein-Sieg-Kreis')],
        ey='Malermeister Wolfgang Baer · Wachtberg-Werthhoven',
        h1='Garant für <em>Schönheit und Schutz.</em>',
        sub='Altbaufassaden, Innenräume, Lackierarbeiten: Wir übernehmen die gesamte Abwicklung Ihrer Modernisierung. Individuell, flexibel und zuverlässig.'))
        + story('fassade', 'Unsere Stärke', 'Farbe, die zu <em>Ihrem Haus</em> passt.', [
            'Architektur und Farbgestaltung bilden eine Einheit. Daher legen wir größten Wert auf eine Farbgestaltung, die zu Ihrem Haus, Ihrer Fassade oder Ihren Räumen passt.',
            'Mit Kalk, Silikat oder Siliconharz-Fassadenfarben erreichen wir innen Behaglichkeit und außen eine dauerhaft geschützte Fassade.'],
            'f1.jpg', 'Stuck und Laibungen, sauber abgesetzt', tl=[('Außen', 'Fassade, Putz, Vollwärmeschutz, Betonsanierung'), ('Innen', 'Tapeten, Spachteltechnik, Böden, Lack')], cls='alt')
        + gallery('galerie', 'Galerie', 'Häuser, die wir <em>gestaltet haben.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 40%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 45%'),
            ('g7.jpg', 'h2r', '50% 40%'), ('g8.jpg', 'h2r', '50% 50%'), ('g9.jpg', 'w2 h2r', '50% 50%')])
        + svc('leistungen', 'Leistungen', 'Vom Stuck bis <em>zum Parkett.</em>', 'Alles aus einer Hand, für private Räume, Geschäftsräume und Fassaden.', [
            ('Tapeten', 'First Class Tapeten in modernem oder klassischem Design.'),
            ('Stuck und Profile', 'Stuckleisten, Säulen, Kassetten, Rosetten, Wandleuchten und Pilaster für innen und außen.'),
            ('Kalkmarmor-Spachtel', 'Eine jahrhundertealte Technik für Wände mit dem Flair klassischer Epochen.'),
            ('Böden', 'Teppichböden, Fertigparkett, Laminat, CV-Beläge, elastische Reliefböden und Kork.'),
            ('Lackierarbeiten', 'Alte Holztreppen abschleifen und versiegeln, hochwertige Lackierungen, Lasuren und Wischtechnik.'),
            ('Schutz und Sanierung', 'Vollwärmeschutz, Betonsanierung, Verputzarbeiten, Holz- und Korrosionsschutz.')], 'dk')
        + promo('moebel', 'mo.jpg', 'Kreativ', 'Altes Stück, <em>neuer Glanz.</em>',
                'Kommoden, Truhen, Treppen: Auch Holz bekommt bei uns ein zweites Leben, mit hochwertigen Lackierarbeiten, Lasuren und Wischtechnik.',
                ['Hochwertige Lackierarbeiten', 'Lasuren und Wischtechnik', 'Holztreppen abschleifen und versiegeln'], 'Beratung anfragen')
        + story('betrieb', 'Ihr Malermeister', 'Wolfgang Baer <em>und sein Betrieb.</em>', [
            'Wir bieten Ihnen die gesamte Abwicklung sämtlicher Modernisierungsarbeiten in Ihren privaten Räumen, Geschäftsräumen oder an Ihrer Fassade.',
            'Beraten lassen können Sie sich von Montag bis Samstag zwischen 8 und 20 Uhr, also auch nach Feierabend.'],
            'van.jpg', '', rev=True, cls='alt', tl=[('1990', 'Meisterbetrieb seit über 35 Jahren'), ('Region', 'Wachtberg, Bonn, Meckenheim, Königswinter, Bad Honnef, Bad Neuenahr-Ahrweiler')])
        + contact(s) + footer(s))
P, DK = '#9e0b2b', '#2a3440'
S = SITES['baer'] = site(slug='malermeister-baer-wachtberg', firma='Malermeister Baer', web='malermeister-baer.de', fonts='artland', branche='Malerbetrieb', gruendung=1990, orte=['Wachtberg', 'Bonn', 'Meckenheim', 'Königswinter', 'Bad Honnef'],
    title='Malermeister Baer in Wachtberg | Fassaden und Innenräume', desc='Malermeister Wolfgang Baer in Wachtberg bei Bonn seit 1990: Altbaufassaden, Stuck, Tapeten, Spachteltechnik, Böden und Lackierarbeiten. Beratung Mo bis Sa.',
    tel='0228 / 32 44 66', tel_i='+49228324466', mail='info@malermeister-baer.de', adresse='Auf dem Driesch 1a, 53343 Wachtberg', google=None, cta='Beratung anfragen',
    nav=[('Fassade', 'fassade'), ('Galerie', 'galerie'), ('Leistungen', 'leistungen'), ('Möbel', 'moebel'), ('Betrieb', 'betrieb'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Sa', '8:00 – 20:00 Uhr (Beratung)'), ('Mobil', '0172 / 2 50 33 51')],
    form_opts=['Fassade', 'Innenräume', 'Tapeten / Stuck', 'Spachteltechnik', 'Boden', 'Lackierarbeiten / Möbel', 'Wärmeschutz', 'Sonstiges'],
    form_h3='Beratung anfragen', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Wie können wir <em>Ihnen behilflich sein?</em>', kt_p='Rufen Sie an oder schreiben Sie uns kurz, was Sie vorhaben.', social=[('Instagram', IMG + 'malermeister.baer/')], logo='logo.png',
    vars=V.format(ink='#222a33', mute='#4b5561', p=P, pi='#fff', dk=DK, s2='#f4f1ec', fh='"DM Serif Display",Georgia,serif', fb='"Libre Franklin",system-ui,sans-serif', lh=58, ft=DK),
    css=css_hw(P, DK, '.h2,.hz h1{font-weight:400;letter-spacing:-.005em;line-height:1.06}.promo .tag{background:#9e0b2b;color:#fff}' + WP) + RUND + FIX)
S['css2'] = hz('#f4f1ec', P) + '.hz h1{font-size:clamp(40px,4.9vw,76px)}'
S['bot'] = BOT('Pinsel', 'Ihr Farb-Lotse', 'Malermeister Baer', S, [
    ['Wann kann ich mich beraten lassen?', 'Montag bis Samstag von 8 bis 20 Uhr. Telefon 0228 / 32 44 66 oder mobil 0172 / 2 50 33 51.'],
    ['Machen Sie auch Altbaufassaden?', 'Ja, viele Beispiele aus der Region sehen Sie in der Galerie.'],
    ['Wo arbeiten Sie?', 'In Wachtberg, Bonn, im Rhein-Sieg-Kreis, in Bad Neuenahr-Ahrweiler, Bad Honnef, Königswinter und Köln.']], ['#fassade', '#galerie', '#leistungen', '#kontakt'])
S['img'] = {'logo.png': D('baer', 4, 0), 'h1.jpg': HB(8), 'h2.jpg': HB(7, 1500, (0, 0, 1, .86)), 'h3.jpg': HB(9), 'f1.jpg': HB('breit-11'),
    'g1.jpg': HB('breit-21'), 'g2.jpg': HB(10), 'g3.jpg': HB(20), 'g4.jpg': HB('breit-25'), 'g5.jpg': HB('breit-27'), 'g6.jpg': HB('breit-31'), 'g7.jpg': HB(17), 'g8.jpg': HB(13), 'g9.jpg': HB('breit-30'),
    'mo.jpg': HB(15), 'van.jpg': HB('breit-02')}
S['body'] = b_baer

# ───────────── 2 · Jansen Bedachungen, Kleve ─────────────
def b_jansen(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '62% 50%', 'h2.jpg': '55% 50%', 'h3.jpg': '70% 50%'}, big='60+', side='l',
        ubar=[('Über 60 Jahre', 'inhabergeführt, 3. Generation'), ('Ca. 70', 'gut ausgebildete Mitarbeiter'), ('Kleve', 'sowie Erfurt und Nijmegen')],
        ey='Jansen Bedachungen · Kleve am Niederrhein',
        h1='Mit Leidenschaft für <em>Dach und Fassade.</em>',
        sub='Vom Satteldach bis zur Logistikhalle: Wir planen, decken und dichten ab. Und sind Ihr Ansprechpartner vor, während und nach der Bauphase.'))
        + facts([('700.000+ m²', 'Umfang unserer Abdichtungsarbeiten'), ('5.000+ m²', 'Blech pro Monat in der eigenen Klempnerei'), ('36.000 m²', 'Dachfläche allein bei Medline in Kleve')])
        + tabs('leistungen', 'Leistungen', 'Alles unter <em>einem Dach.</em>', 'Ihre Problemstellung ist nicht dabei? Fordern Sie uns heraus.', [
            ('Flachdach und Abdichtung', 'l1.jpg', 'Flachdächer, Terrassen, Gründächer und Tiefgaragen. Seit mehr als 35 Jahren, in einem Umfang von 700.000 bis 1.000.000 m².', ['Flachdach', 'Terrasse', 'Tiefgarage']),
            ('Steildach', 'l2.jpg', 'Dachziegel, Schiefer, Betondachsteine oder Bitumenschindeln. Wir beraten Sie, welches Material zu Ihrem Haus passt.', ['Ziegel', 'Schiefer']),
            ('Fassade', 'l3.jpg', 'Metall, Faserzement, Schindeln oder Ziegel: Schutz fürs Mauerwerk und eine eigene Note fürs Gebäude. Von der Planung bis zur Ausführung.', ['Metall', 'Faserzement']),
            ('Bauklempnerei', 'l4.jpg', 'In der eigenen Werkstatt verarbeiten wir Kupfer, Aluminium, Edelstahl, Blei und Titanzink zu Rinnen, Gauben, Gesimsen und Fassadenteilen.', ['Kupfer', 'Titanzink']),
            ('Dachbegrünung', 'l5.jpg', 'Reizvoll und funktionell: Ein begrüntes Flachdach gleicht Temperaturen aus und sieht auch von oben gut aus.', []),
            ('Dachausbau', 'l6.jpg', 'Gauben und Dachfenster machen aus dem Dachboden Wohnraum. Die Fenster beziehen wir als offizielles Partnerunternehmen über Velux.', ['Gaube', 'Dachfenster'])], 'alt')
        + scroller('referenzen', 'Referenzen', 'Vom Rathaus <em>bis zum Logistikzentrum.</em>', 'Zu unseren Kunden gehören Bauträger, Architekten, kirchliche Einrichtungen, Wohnungsbaugesellschaften und Privatleute.', [
            ('Rathaus Kleve', 'r1.jpg', 'Gesamte Dacheindeckung auf rund 1.600 m², Gaubenbekleidung und Traufgesims.', '50% 50%'),
            ('Medline, Kleve', 'r2.jpg', '36.000 m² Dachfläche und 11.000 m² Fassade.', '50% 50%'),
            ('Hochschule Rhein-Waal', 'r3.jpg', 'Rund 35.000 m² Dachabdichtung und eine Matrix-Fassade.', '60% 50%'),
            ('Lemken, Alpen', 'r4.jpg', 'Neues Entwicklungszentrum, neue Produktionshalle und Sanierungen.', '50% 50%'),
            ('Fachmarktzentrum Lahr', 'r5.jpg', 'Rund 12.000 m² Dachfläche, davon 4.200 m² begrünt.', '50% 60%'),
            ('Reintjes Printmedien', 'r6.jpg', 'Betriebsgebäude in Niedrigenergiebauweise mit Monitorfenstern in Einzelanfertigung.', '50% 50%')])
        + story('familie', 'Familie Jansen', 'Angefangen <em>in einer Garage.</em>', [
            'Gerhard Jansen gründete den Betrieb vor über 60 Jahren, klein und bescheiden. Sein Sohn Walter baute ihn aus, heute führt Enkel Eric Jansen das Unternehmen in dritter Generation.',
            'Jeder Mitarbeiter wird ermutigt, Ideen einzubringen. Werden sie angenommen, geht es schnell in die Realisierung. Und die 4. Generation steht schon in den Startlöchern.'],
            'fam.jpg', 'Eric Jansen mit Sohn und Walter Jansen', cls='dk', tl=[('Kleve', 'Spyckstraße 214–218'), ('Erfurt und Nijmegen', 'eigene Standorte')])
        + promo('karriere', 'ka.jpg', 'Herzlich willkommen im Team', 'Dein Platz <em>auf unserem Dach.</em>',
                'Wir suchen Dachdecker, Abdichter und erfahrene Dachdeckerhelfer und bilden zum Dachdecker aus. Mit unbefristetem Vertrag und 13. Monatsgehalt.',
                ['Unbefristete Arbeitsverträge', '13. Monatsgehalt', 'Beschäftigung auch über den Winter'], 'Jetzt bewerben', 'alt')
        + contact(s) + footer(s))
P, DK = '#04027b', '#050440'
S = SITES['jansen'] = site(slug='jansen-bedachungen-kleve', firma='Jansen Bedachungen GmbH', web='jansen-bedachungen.de', fonts='r41be', branche='Dachdecker', orte=['Kleve', 'Erfurt', 'Nijmegen'],
    title='Jansen Bedachungen Kleve | Dachdecker für Dach und Fassade', desc='Jansen Bedachungen in Kleve, Erfurt und Nijmegen: Flachdach, Steildach, Fassade, Bauklempnerei und Dachbegrünung. Meisterbetrieb in dritter Generation.',
    tel='02821 / 7327-0', tel_i='+49282173270', mail='info@jansen-bedachungen.de', adresse='Spyckstraße 214, 47533 Kleve', google=None, cta='Angebot anfordern',
    nav=[('Leistungen', 'leistungen'), ('Referenzen', 'referenzen'), ('Familie', 'familie'), ('Karriere', 'karriere'), ('Kontakt', 'kontakt')],
    hours=[('Termine', 'nach Vereinbarung')], form_opts=['Flachdach / Abdichtung', 'Steildach', 'Fassade', 'Bauklempnerei', 'Dachbegrünung', 'Dachausbau / Dachfenster', 'Reparatur', 'Bewerbung', 'Sonstiges'],
    form_h3='Unverbindliches Angebot', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Fordern Sie uns <em>heraus.</em>', kt_p='Ob Einfamilienhaus oder Industriehalle: Rufen Sie an oder schreiben Sie uns.', social=[('Instagram', IMG + 'jansen_bedachungen/')], logo='logo.png',
    vars=V.format(ink='#14143a', mute='#484a66', p=P, pi='#fff', dk=DK, s2='#f1f2f8', fh='"Merriweather Sans",system-ui,sans-serif', fb='"Merriweather Sans",system-ui,sans-serif', lh=72, ft=DK),
    css=css_hw(P, DK, '.h2 em{color:#d94f00}.h2,.hz h1{font-weight:800;line-height:1.1}.h2{font-size:clamp(30px,3.4vw,50px)}.promo .tag{background:#f86000;color:#1a0b00}.st.dk .h2 em{color:#ff8a3c;text-decoration:none}.st figure{max-width:560px}.ft16 .nb{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.ft16 .nb b{color:#04027b;font-size:clamp(28px,3.1vw,46px);white-space:nowrap}@media(max-width:820px){.ft16 .nb{grid-template-columns:1fr}}' + WP) + RUND + FIX)
S['css2'] = hz(DK, '#ff8a3c', '#fff', 'rgba(255,255,255,.88)') + '.hz h1{font-size:clamp(34px,3.9vw,60px)}.hz h1 em{color:#ff8a3c}.hz .btn-a{background:#f86000;color:#1a0b00}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz .hz-big{color:rgba(255,255,255,.07)}.bot-b{border:2px solid rgba(255,255,255,.7)!important}'
S['bot'] = BOT('First', 'Ihr Dach-Lotse', 'Jansen Bedachungen', S, [
    ['Arbeiten Sie auch für Privatleute?', 'Ja. Zu den Kunden gehören Bauträger, Architekten und Wohnungsbaugesellschaften genauso wie Privatleute.'],
    ['Was kostet ein Angebot?', 'Sie können ein individuelles und unverbindliches Angebot anfordern, telefonisch unter 02821 / 7327-0 oder über das Formular.'],
    ['Wo sind Ihre Standorte?', 'In Kleve am Niederrhein, in Erfurt und in Nijmegen.']], ['#leistungen', '#referenzen', '#familie', '#kontakt'])
S['img'] = {'logo.png': (R + 'hi/jansen_logo.png', 0), 'h1.jpg': D('jansen', 58), 'h2.jpg': D('jansen', 90, 1620), 'h3.jpg': D('jansen', 75, 1440),
    'l1.jpg': D('jansen', 81), 'l2.jpg': D('jansen', 76, 1440), 'l3.jpg': D('jansen', 35), 'l4.jpg': D('jansen', 73), 'l5.jpg': D('jansen', 86), 'l6.jpg': D('jansen', 36),
    'r1.jpg': D('jansen', 47, 1440), 'r2.jpg': D('jansen', 88, 1440), 'r3.jpg': D('jansen', 57), 'r4.jpg': D('jansen', 33), 'r5.jpg': D('jansen', 100, 1440), 'r6.jpg': D('jansen', 60),
    'fam.jpg': D('jansen', 109, 0), 'ka.jpg': D('jansen', 126)}
S['body'] = b_jansen

# ───────────── 3 · Kraus Elektro-Service, Bergisch Gladbach ─────────────
def b_kraus(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '60% 50%', 'h2.jpg': '50% 50%', 'h3.jpg': '40% 50%'}, big='KNX',
        ubar=[('25 Jahre', 'Familienbetrieb'), ('KNX', 'zertifizierte Mitarbeiter'), ('Meister', 'Jörg Kraus, Elektromeister')],
        ey='Kraus Elektro-Service · Bergisch Gladbach',
        h1='Nur der <em>Elektriker.</em>',
        sub='Licht, Strom und Smart Home für Neubau und Altbausanierung. Ob Privatkunde oder Unternehmen: pünktlich, zuverlässig und herstellerunabhängig.'))
        + panels('licht', 'Realisierte Projekte', 'Licht, das <em>Räume verändert.</em>', 'Bilder sagen mehr als tausend Worte: ein Blick in fertige Projekte.', [
            ('Küche', 'p1.jpg', 'Wandleuchten, Einbauspots und Pendel, sauber auf Möbel und Arbeitsplatz abgestimmt.', '50% 50%'),
            ('Bad', 'p2.jpg', 'Lichtkontur am Dachfenster, dazu ruhiges Licht an Wanne und Sauna.', '55% 50%'),
            ('Büro', 'p3.jpg', 'Arbeitsplatzbeleuchtung und moderne Beleuchtungssysteme für Besprechung und Alltag.', '88% 50%'),
            ('Treppenhaus', 'p4.jpg', 'Wenn die Leuchte zum Blickfang wird.', '50% 50%')])
        + svc('leistungen', 'Wir bieten an', 'Technik fürs <em>ganze Gebäude.</em>', 'Für Privat- und Gewerbekunden und Hausverwaltungen in Bergisch Gladbach, Köln, Leverkusen und Umgebung.', [
            ('Elektroinstallation', 'In Neu- und Altbauten, inklusive Ladestationen fürs Auto.'),
            ('Smart Home mit KNX', 'Gebäudesystemtechnik, KNX-Programmierung und herstellerunabhängige Lösungen.'),
            ('E-Check', 'Geprüfte Elektroanlage für Unternehmen, Mieter und Eigentümer.'),
            ('Netzwerk und Telefon', 'CAT-Verkabelung mit Messprotokoll, Telefonanlagen, Video- und Sprechanlagen.'),
            ('Sicherheitstechnik', 'Videoüberwachung und Alarmanlagen für Wohnhäuser und Gewerbe.'),
            ('Kundendienst', 'Reparatur und Fehlersuche vor Ort, Rauchmelder, Satelliten- und Kabelempfang.')], 'dk')
        + promo('laden', 'wb.jpg', 'E-Mobilität', 'Laden, <em>wo Sie parken.</em>',
                'Wir installieren Auto-Ladestationen in Neu- und Altbauten, für Privatkunden, Gewerbe und Hausverwaltungen. Geplant und angeschlossen vom Elektromeisterbetrieb.',
                ['Installation durch den Meisterbetrieb', 'Für Privat und Gewerbe', 'Beratung zur Hausinstallation'], 'Beratung anfragen', 'alt')
        + gallery('impressionen', 'Impressionen', 'Saubere Arbeit, <em>auch hinter der Wand.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 60%'), ('g6.jpg', 'w2', '50% 55%')])
        + team('team', 'Wir über uns', 'Familienbetrieb <em>mit Gesicht.</em>', 'Herstellerunabhängiger Elektromeisterbetrieb für technische Gebäudeausrüstung. Wir freuen uns, Sie unterstützen zu können.', [
            ('t1.jpg', 'Jörg Kraus', 'Inhaber, Elektromeister'), ('t2.jpg', 'Birgitt Kraus', 'Kraus Elektro-Service')], 'alt')
        + promo('ausbildung', 'jb.jpg', 'Wir suchen', 'Wir haben dir <em>watt zu bieten.</em>',
                'Ausbildung zum Elektroniker (m/w/d) für Energie- und Gebäudetechnik oder Einstieg als Geselle: abwechslungsreiche Projekte, moderner Fuhrpark und ein aufgeschlossenes, junges Team.',
                ['30 Urlaubstage', 'Betriebliche Altersvorsorge', 'Gestellte Arbeitskleidung und hochwertiges Werkzeug'], 'Jetzt bewerben')
        + contact(s, 'alt') + footer(s))
P, DK = '#fab813', '#0d0d0d'
S = SITES['kraus'] = site(slug='kraus-elektro-service-bergisch-gladbach', firma='Kraus Elektro-Service', web='kraus-elektro-service.com', fonts='r14sim', branche='Elektriker', orte=['Bergisch Gladbach', 'Köln', 'Leverkusen'],
    title='Kraus Elektro-Service | Elektriker in Bergisch Gladbach', desc='Elektromeister Jörg Kraus in Bergisch Gladbach: Beleuchtung, Elektroinstallation, Smart Home mit KNX, Ladestationen, E-Check und Kundendienst.',
    tel='02204 / 91 13 87', tel_i='+492204911387', mail='joerg.kraus@kraus-elektro-service.de', adresse='Forststraße 19, 51429 Bergisch Gladbach', google=None, cta='Beratung anfragen',
    nav=[('Projekte', 'licht'), ('Leistungen', 'leistungen'), ('Laden', 'laden'), ('Impressionen', 'impressionen'), ('Über uns', 'team'), ('Ausbildung', 'ausbildung'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '7:15 – 16:15 Uhr'), ('Fr', '7:15 – 14:00 Uhr')], form_opts=['Beleuchtung', 'Elektroinstallation', 'Smart Home / KNX', 'Ladestation', 'E-Check', 'Netzwerk / Telefon', 'Sicherheitstechnik', 'Kundendienst / Reparatur', 'Bewerbung'],
    form_h3='Beratung anfragen', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt', kt_h2='Wo fehlt Ihnen <em>der Strom?</em>', kt_p='Rufen Sie an oder schreiben Sie uns kurz, was Sie vorhaben.', social=[('Instagram', IMG + 'kraus_elektro_service/')], logo='logo.png',
    vars=V.format(ink='#141414', mute='#4a4a4a', p=P, pi='#141414', dk=DK, s2='#f5f4f0', fh='"Kanit",system-ui,sans-serif', fb='"Open Sans",system-ui,sans-serif', lh=56, ft=DK) + DKHD.format(c='#000'),
    css=css_hw(P, DK, '.h2,.hz h1{font-weight:600;line-height:1.04}.h2 em{color:inherit;background:linear-gradient(transparent 68%,#fab813 68%,#fab813 94%,transparent 94%)}.dk .h2 em{color:#fab813;background:none;text-decoration:none}.promo .tag{background:#141414;color:#fab813}.ey{color:#6b5200}.dk .ey{color:#fab813}.tm .grid{grid-template-columns:repeat(2,minmax(0,420px));gap:28px}.tm figcaption span{color:#4a4a4a}@media(max-width:820px){.tm .grid{grid-template-columns:1fr 1fr;gap:14px}}') + RUND + FIX)
S['css2'] = hz(DK, P, '#fff', 'rgba(255,255,255,.86)') + '.hz h1{font-size:clamp(50px,6.2vw,98px);line-height:1.06;margin-top:22px}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz .hz-big{color:rgba(250,184,19,.16)}.hd nav a{color:#fff}'
S['bot'] = BOT('Volt', 'Ihr Strom-Lotse', 'Kraus Elektro-Service', S, [
    ['Bauen Sie Ladestationen ein?', 'Ja, Auto-Ladestationen gehören zur Elektroinstallation, in Neu- und Altbauten.'],
    ['Können Sie Smart Home?', 'Ja. Die Mitarbeiter sind KNX-zertifiziert und besuchen regelmäßig Schulungen.'],
    ['Wann sind Sie erreichbar?', 'Montag bis Donnerstag 7:15 bis 16:15 Uhr, Freitag 7:15 bis 14:00 Uhr unter 02204 / 91 13 87.']], ['#licht', '#leistungen', '#laden', '#kontakt'])
S['img'] = {'logo.png': D('kraus', 0, 0), 'h1.jpg': D('kraus', 156), 'h2.jpg': D('kraus', 168), 'h3.jpg': D('kraus', 178),
    'p1.jpg': D('kraus', 120), 'p2.jpg': D('kraus', 158), 'p3.jpg': D('kraus', 138), 'p4.jpg': D('kraus', 136), 'wb.jpg': D('kraus', 154),
    'g1.jpg': D('kraus', 144), 'g2.jpg': D('kraus', 148), 'g3.jpg': D('kraus', 160), 'g4.jpg': D('kraus', 130), 'g5.jpg': D('kraus', 116), 'g6.jpg': D('kraus', 142),
    't1.jpg': D('kraus', 104, 0, (.34, 0, .9, 1)), 't2.jpg': D('kraus', 106, 0, (.36, 0, .92, 1)), 'jb.jpg': D('kraus', 146)}
S['body'] = b_kraus

# ───────────── 4 · Stegemann Malermeister, Hagen ─────────────
def b_steg(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '45% 50%', 'h2.jpg': '45% 50%', 'h3.jpg': '50% 50%'}, big='1965', side='l',
        ubar=[('Seit 1965', 'Traditionsbetrieb in Hagen'), ('2 Meister', 'als Geschäftsführer'), ('50 km', 'Anfahrt und Angebot kostenlos')],
        ey='Stegemann Malermeister · Hagen',
        h1='Sie sind <em>Augenmensch?</em>',
        sub='Dann sind Sie bei uns richtig: charmante Raumgestaltung, frische Fassaden und wirkungsvolle Wärmedämmung. Mit dem ganzen Service, den Sie sich wünschen.'))
        + ytvideo('film', 'Imagefilm', 'So arbeiten <em>wir in Hagen.</em>', 'Spachteltechnik, Fassaden und Beratung: Unser Film zeigt, wer bei Ihnen vor der Tür steht.', 'H9y1L3XjG14', 'film.jpg')
        + scroller('leistungen', 'Leistungen', 'Alle Oberflächen, <em>innen und außen.</em>', 'Beratung bei Ihnen vor Ort oder in unserem Ausstellungsraum, zu Ihrem Wunschtermin.', [
            ('Treppenhausrenovierung', 'l1.jpg', 'Wände, Stufen, Podeste, Geländer und Designböden. Mit Farbkonzept für Ein- und Mehrfamilienhäuser.', '50% 50%'),
            ('Fassadensanierung', 'l2.jpg', 'Reinigung, Putz und Farbgestaltung. Geschützte Bausubstanz hält Ihr Haus langfristig gesund.', '50% 50%'),
            ('Wohnraumgestaltung', 'l3.jpg', 'Anstriche, Tapeten, Spachtel- und Wischtechnik, Kalkspachtel und Metall-Look.', '50% 50%'),
            ('Wärmedämmung', 'l4.jpg', 'Wärmedämm-Verbundsysteme, geplant und montiert. Michael Harde ist Gebäude-Energieberater (HWK).', '50% 50%'),
            ('Schimmelsanierung', 'l5.jpg', 'Wir entfernen den Befall fachgerecht und beugen mit passenden Platten und Farben vor.', '50% 50%')], 'alt')
        + gallery('fassaden', 'Referenzen', 'Häuser, denen wir <em>Farbe gegeben haben.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 40%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 50%'), ('g5.jpg', '', '50% 50%'), ('g6.jpg', 'w2', '50% 50%')])
        + svc('service', 'Service', 'Renovieren, <em>ohne dass es stört.</em>', 'Zuvorkommend, freundlich, an Ihren Wünschen orientiert.', [
            ('Beratung nach Feierabend', 'Wann es Ihnen passt, auch außerhalb der üblichen Geschäftszeiten.'),
            ('Gewerbe ohne Ausfall', 'Büros, Arztpraxen und Friseursalons gestalten wir auch abends, am Wochenende und in Urlaubszeiten.'),
            ('Ein- und Ausräumen inklusive', 'Unser Komplett-Sorglos-Paket für Best Ager und Senioren.'),
            ('Urlaubs-Service', 'Sie entspannen, während daheim modernisiert wird.'),
            ('Ein Ansprechpartner', 'Wir kooperieren mit Installateuren, Elektrikern, Schreinern, Dachdeckern und Fliesenlegern.'),
            ('Kostenloses Angebot', 'Anfahrt und Angebotserstellung in Hagen und im Umkreis von 50 km.')], 'dk')
        + stimmen('stimmen', 'Kundenmeinungen', 'Das sagen <em>unsere Kunden.</em>', [
            ('Saubere und gute Arbeit! Gute Beratung und Service.', 'Frau Andrea B.'),
            ('Pünktlich, konzentriertes, sauberes Arbeiten. Alle Zusagen wurden eingehalten. Fairer Preis.', 'Herr Klaus B.'),
            ('Vom Anfang bis zum Ende perfekt. Sehr gute Beratung, freundlich und kompetente Mitarbeiter.', 'Frau Ellen B.')], 'Auszüge aus den Kundenmeinungen auf stegemann-malermeister.de.', 'alt')
        + team('team', 'Über uns', 'Zwei Meister, <em>ein Wort.</em>', '1965 von Bruno Stegemann gegründet, seit 2000 von Michael Harde und Stefan Unger geführt. Heute sind wir ein zehnköpfiges Team mit Auszubildenden.', [
            ('t1.jpg', 'Michael Harde', 'Malermeister, Gebäude-Energieberater (HWK), Geschäftsführer'), ('t2.jpg', 'Stefan Unger', 'Malermeister, Geschäftsführer')])
        + promo('karriere', 'ka.jpg', 'Stellenangebote', 'Farbe ist <em>dein Ding?</em>',
                'Wir suchen zwei Maler und Lackierer (m/w/d) und haben zum 01.08.2027 einen Ausbildungsplatz frei.',
                ['Unbefristetes Arbeitsverhältnis', 'Fortbildungen über die Innung', 'Baustellen in der Region, mit Firmenfahrzeug'], 'Jetzt bewerben', 'alt')
        + contact(s) + footer(s))
P, DK = '#0b7a34', '#111113'
S = SITES['steg'] = site(slug='stegemann-malermeister-hagen', firma='Stegemann GmbH', web='stegemann-malermeister.de', fonts='r47steg', branche='Malerbetrieb', gruendung=1965, orte=['Hagen'],
    title='Stegemann Malermeister Hagen | Fassade, Raum, Dämmung', desc='Malermeister Stegemann in Hagen seit 1965: Treppenhausrenovierung, Fassadensanierung, Wohnraumgestaltung, Wärmedämmung und Schimmelsanierung.',
    tel='02331 / 900667', tel_i='+492331900667', mail='kontakt@stegemann-malermeister.de', adresse='Wasserloses Tal 23d, 58093 Hagen', google=None, cta='Angebot anfordern',
    nav=[('Film', 'film'), ('Leistungen', 'leistungen'), ('Referenzen', 'fassaden'), ('Service', 'service'), ('Team', 'team'), ('Karriere', 'karriere'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '7:00 – 16:00 Uhr'), ('Fr', '7:00 – 13:00 Uhr')], form_opts=['Treppenhaus', 'Fassade', 'Wohnraum', 'Wärmedämmung', 'Schimmelsanierung', 'Gewerbe', 'Bewerbung', 'Sonstiges'],
    form_h3='Angebot anfordern', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Ihr Kontakt zu uns', kt_h2='Fragen Sie uns. <em>Wir beraten Sie gern.</em>', kt_p='Persönliche Beratung ist bei uns immer inklusive.', social=[('Instagram', IMG + 'malerbetrieb_stegemann_gmbh/')], logo='logo.png',
    vars=V.format(ink='#111113', mute='#4c4d50', p=P, pi='#fff', dk='#0d3a1d', s2='#f2f5f1', fh='"Viga",system-ui,sans-serif', fb='"Archivo",system-ui,sans-serif', lh=64, ft='#0d3a1d'),
    css=css_hw(P, '#0d3a1d', '.h2,.hz h1{font-weight:400;line-height:1.06}.dk .h2 em{color:#8fe0a8;text-decoration:none}.promo .tag{background:#0b7a34;color:#fff}.tm .grid{grid-template-columns:repeat(2,minmax(0,380px));gap:28px}@media(max-width:820px){.tm .grid{grid-template-columns:1fr 1fr;gap:14px}}' + WP) + RUND + FIX + QCSS)
S['css2'] = hz('#e9f3ea', P) + '.hz h1{font-size:clamp(42px,5.2vw,82px);line-height:1}'
S['bot'] = BOT('Rolle', 'Ihr Farb-Lotse', 'Stegemann Malermeister', S, [
    ['Was kostet ein Angebot?', 'Nichts. Anfahrt und Angebotserstellung sind in Hagen und im Umkreis von 50 km kostenlos.'],
    ['Arbeiten Sie auch am Wochenende?', 'Für Gewerbetreibende ja: Büros, Praxen und Salons gestalten wir auch abends, am Wochenende und in Urlaubszeiten.'],
    ['Wann erreiche ich das Büro?', 'Montag bis Donnerstag 7 bis 16 Uhr, Freitag 7 bis 13 Uhr unter 02331 / 900667.']], ['#film', '#leistungen', '#service', '#kontakt'])
ST = R + 'hi/steg/'
S['img'] = {'logo.png': (R + 'hi/steg_logo.png', 0, 'trim'), 'h1.jpg': D('steg', 387), 'h2.jpg': D('steg', 378), 'h3.jpg': D('steg', 352), 'film.jpg': (R + 'hi/H9y1L3XjG14-maxresdefault.jpg', 0),
    'l1.jpg': D('steg', 368), 'l2.jpg': D('steg', 342), 'l3.jpg': D('steg', 383), 'l4.jpg': D('steg', 326), 'l5.jpg': (ST + '357.jpg', 0),
    'g1.jpg': D('steg', 352), 'g2.jpg': D('steg', 337), 'g3.jpg': D('steg', 331), 'g4.jpg': (ST + '316.jpg', 0), 'g5.jpg': (ST + '301.jpg', 0), 'g6.jpg': D('steg', 347),
    't1.jpg': D('steg', 208, 900), 't2.jpg': D('steg', 213, 900), 'ka.jpg': D('steg', 372, 1200)}
S['body'] = b_steg

# ───────────── 5 · Meisterbetrieb Oliver Kleps, Essen ─────────────
def b_kleps(s):
    return (hd(s) + hero_split(s, dict(imgs=['h1.jpg', 'h2.jpg'], pos={'h1.jpg': '50% 60%', 'h2.jpg': '50% 50%'}, big='2011',
        ubar=[('Seit 2011', 'Meisterbetrieb in Essen'), ('Wenige Tage', 'bis zur Fußbodenheizung'), ('Inhaber', 'berät Sie vor Ort')],
        ey='Meisterbetrieb Oliver Kleps · Sanitär und Heizung · Essen',
        h1='Fußbodenheizung <em>nachrüsten.</em>',
        sub='Wir machen es in jeder Wohnung möglich: Die Heizrohre fräsen wir in Ihren vorhandenen Estrich. Ohne zusätzliche Aufbauhöhe, innerhalb weniger Tage.'))
        + promo('fussboden', 'fb.jpg', 'Unsere Spezialität', 'Gefräst statt <em>rausgerissen.</em>',
                'Der alte Estrich bleibt drin. Das Fräsverfahren funktioniert bei fast jeder Sanierung und auf so gut wie jedem Untergrund. Danach haben Sie die Wahl: Fliesen, Holz, Teppich, Laminat oder nahtlose Böden.',
                ['Keine zusätzliche Aufbauhöhe', 'Verlegt innerhalb weniger Tage', 'Passt gut zur Wärmepumpe'], 'Unverbindliches Angebot')
        + tabs('leistungen', 'Leistungen', 'Qualität statt <em>Massenabfertigung.</em>', 'Für private Hausbesitzer, Firmenkunden und Immobilienverwaltungen in Essen und im Ruhrgebiet.', [
            ('Wärmepumpen', 'l1.jpg', 'Im Winter warm, im Sommer kühl, unabhängig von Gas und Öl. Wir beraten Sie zusammen mit einem Energieberater auch zu Fördermöglichkeiten.', ['Beratung', 'Förderung']),
            ('Heizungstechnik', 'l2.jpg', 'Gas- und Öl-Brennwerttechnik, auch kombiniert mit Solar. Dazu jährliche Wartung, langfristiger Service und Störungsbehebung.', ['Brennwert', 'Wartung']),
            ('Klimatechnik', 'l3.jpg', 'Angenehme Kühle an heißen Tagen, im Büro oder zu Hause. Seit 2020 in unserem Angebot.', ['Büro', 'Zuhause']),
            ('Solarthermie', 'l4.jpg', 'Die Kraft der Sonne erwärmt Ihr Wasser und unterstützt die Heizung. Gut kombinierbar mit Brennwerttechnik oder Wärmepumpe.', []),
            ('Sanitär und Bad', 'l5.jpg', 'Wir kümmern uns um Ihr Traumbad, nach Bedarf auch barrierefrei. Auf Wunsch Hand in Hand mit Elektrikern, Fliesenlegern und Malern.', ['Badsanierung', 'Barrierefrei'])], 'alt')
        + ablauf('ablauf', 'So läuft es', 'Der Chef kommt <em>selbst vorbei.</em>', 'Individuelle Beratung gehört bei uns zum Standard.', [
            ('Beratung vor Ort', 'Als Inhaber berät Oliver Kleps bei jedem neuen Projekt persönlich bei Ihnen.'),
            ('Gemeinsam in die Ausstellung', 'Dort sehen Sie die Produkte bei echtem Licht und können sie anfassen.'),
            ('Umsetzung mit dem Team', 'Wir machen mit jedem Budget etwas, das Sie am Ende lieben werden.')])
        + gallery('projekte', 'Projekte', 'Echte Arbeiten, <em>echte Baustellen.</em>', [
            ('g1.jpg', 'w2 h2r', '50% 50%'), ('g2.jpg', 'h2r', '50% 50%'), ('g3.jpg', 'h2r', '50% 50%'), ('g4.jpg', '', '50% 55%'), ('g5.jpg', '', '50% 60%'), ('g6.jpg', '', '50% 60%'), ('g7.jpg', '', '50% 50%')], 'alt')
        + story('ueber', 'Über uns', 'Gestartet als <em>One-Man-Show.</em>', [
            '2011 hat Oliver Kleps den Betrieb in Essen-Heisingen gegründet, allein. Seitdem ist viel passiert: Aus dem kleinen Betrieb ist ein Unternehmen mit neun Mitarbeitern geworden, heute in Überruhr-Holthausen.',
            'Er bringt mehr als 20 Jahre Berufserfahrung in der Sanitär- und Heizungstechnik mit, gesammelt in verschiedenen Betrieben in ganz Deutschland.'],
            'ab.jpg', 'Heizungsanlage aus unseren Projekten', cls='dk', tl=[('2011', 'Gründung in Essen-Heisingen'), ('Heute', 'Projekte in Essen, Düsseldorf, Dortmund, Oberhausen und Mülheim')])
        + promo('karriere', 'ka.jpg', 'Karriere', 'Bewerben? <em>Ein Anruf reicht.</em>',
                'Wir suchen Anlagenmechaniker (m/w/d) für Sanitär-, Heizungs- und Klimatechnik. Ohne aufwändiges Anschreiben, bei uns zählen Persönlichkeit und Leidenschaft.',
                ['Festvertrag und Leistungsprämien', '30 Urlaubstage', 'Betriebliche Altersvorsorge'], 'Jetzt bewerben', 'alt')
        + contact(s) + footer(s))
P, DK = '#b1cd09', '#212934'
S = SITES['kleps'] = site(slug='oliver-kleps-sanitaer-heizung-essen', firma='Meisterbetrieb Oliver Kleps', web='sanitaer-heizung-kleps.de', fonts='r10daelken', branche='Sanitär / Heizung', gruendung=2011, orte=['Essen', 'Düsseldorf', 'Dortmund', 'Oberhausen', 'Mülheim an der Ruhr'],
    title='Oliver Kleps Essen | Fußbodenheizung, Heizung, Sanitär', desc='Meisterbetrieb Oliver Kleps in Essen: Fußbodenheizung nachrüsten im Fräsverfahren, Wärmepumpen, Heizungstechnik, Klimatechnik, Solarthermie und Bäder.',
    tel='0201 / 800 54 024', tel_i='+4920180054024', mail='info@sanitaer-heizung-kleps.de', adresse='Langenberger Straße 436, 45277 Essen', google=None, cta='Angebot anfragen',
    nav=[('Fußbodenheizung', 'fussboden'), ('Leistungen', 'leistungen'), ('Ablauf', 'ablauf'), ('Projekte', 'projekte'), ('Über uns', 'ueber'), ('Karriere', 'karriere'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '8:00 – 16:00 Uhr'), ('Fr', '8:00 – 14:00 Uhr')], form_opts=['Fußbodenheizung nachrüsten', 'Wärmepumpe', 'Heizung / Wartung', 'Klimaanlage', 'Solarthermie', 'Bad / Sanitär', 'Bewerbung', 'Sonstiges'],
    form_h3='Unverbindliches Angebot', form_p='Sagen Sie uns kurz, worum es geht. Wir melden uns bei Ihnen.', form_btn='Rückruf anfordern',
    kt_ey='Kontakt und Anfahrt', kt_h2='Sprechen Sie uns <em>frühzeitig an.</em>', kt_p='Termine nach Vereinbarung. Das Team steht Ihnen gerne mit Rat und Tat zur Seite.', social=[('Instagram', IMG + 'oliver_kleps_shk/')], logo='logo.png',
    vars=V.format(ink='#212934', mute='#4b5460', p=P, pi='#1b2200', dk=DK, s2='#f3f5ee', fh='"Oswald",system-ui,sans-serif', fb='"Open Sans",system-ui,sans-serif', lh=70, ft=DK),
    css=css_hw('#617200', DK, '.h2,.hz h1{font-weight:600;letter-spacing:0;line-height:1.08}.ey{color:#5b6b00}.sv .row div{border-top-color:#b1cd09}.dk .h2 em{color:#cfe83a;text-decoration:none}.dk .ey{color:#cfe83a}.promo .tag{background:#b1cd09;color:#1b2200}.st figure{max-width:560px}@media(min-width:901px){.rd .road{grid-template-columns:repeat(3,1fr)!important}}' + WP) + RUND + FIX)
S['css2'] = hz(DK, '#cfe83a', '#fff', 'rgba(255,255,255,.88)') + '.hz h1{font-size:clamp(40px,5vw,78px);line-height:1.04}.hz h1 em{color:#cfe83a}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}.hz .hz-ub b{color:#fff}.hz .hz-big{color:rgba(255,255,255,.07)}'
S['bot'] = BOT('Kalle', 'Ihr Heizungs-Lotse', 'Oliver Kleps', S, [
    ['Wie lange dauert die Fußbodenheizung?', 'Verlegt wird sie innerhalb weniger Tage, weil die Rohre in den vorhandenen Estrich gefräst werden.'],
    ['Welcher Boden geht danach?', 'Fliesen, Teppich, Holz, Laminat, PVC, Linoleum, Kork oder nahtlose Böden.'],
    ['Wann sind Sie erreichbar?', 'Montag bis Donnerstag 8 bis 16 Uhr, Freitag 8 bis 14 Uhr unter 0201 / 800 54 024.']], ['#fussboden', '#leistungen', '#projekte', '#kontakt'])
S['img'] = {'logo.png': D('kleps', 1, 0), 'h1.jpg': D('kleps', 112), 'h2.jpg': D('kleps', 113), 'fb.jpg': D('kleps', 120, 0),
    'l1.jpg': D('kleps', 115, 0), 'l2.jpg': D('kleps', 117, 0), 'l3.jpg': D('kleps', 114), 'l4.jpg': D('kleps', 122, 0), 'l5.jpg': D('kleps', 126, 0),
    'g1.jpg': D('kleps', 114), 'g2.jpg': D('kleps', 118, 0), 'g3.jpg': D('kleps', 127, 0), 'g4.jpg': D('kleps', 123, 0), 'g5.jpg': D('kleps', 125, 0), 'g6.jpg': D('kleps', 124, 0), 'g7.jpg': D('kleps', 119, 0),
    'ab.jpg': D('kleps', 116, 0), 'ka.jpg': D('kleps', 121, 0)}
S['body'] = b_kleps
