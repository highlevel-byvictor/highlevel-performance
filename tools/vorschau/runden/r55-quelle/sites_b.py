"""Akquise DM 22.12.2026 · Küchenstudios: DIE KÜCHE Gütersloh, Küchen Center Lübbecke, Küchendesign Wasserfuhr (Wipperfürth).
Texte, Bilder, Videos und Fakten nur von den Originalseiten. Keine Preise, keine Sterne ohne geprüfte Zahl."""
from common import *
from sites_a import V, RUND, FIX, hzcss
SITES = {}
R = '/home/claude/r50raw/'
RUNDE = 'Akquise DM 22.12.2026'


# ───────────── 1. DIE KÜCHE Gütersloh, Erol Demirtas ─────────────
def b_gt(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], side='r', big='3D',
        ey='DIE KÜCHE Gütersloh · Unter den Ulmen 75',
        h1='Ihre Küche, <em>erst am Bildschirm, dann bei Ihnen.</em>',
        sub='Neueste Küchentrends und Markenqualität zu einem fairen Preis. Wir planen Ihre Küche gemeinsam mit Ihnen in 3D, damit Sie sofort ein lebendiges Bild vor sich haben.',
        ubar=[('62', 'Bewertungen von Kunden'), ('Alles', 'aus einer Hand, bis zur Endreinigung'), ('Kreis GT', 'und Bielefeld')]))
        + spot('ausstellung', 'Unsere Ausstellung', 'Einmal durchs Studio, <em>bevor Sie kommen.</em>', 'Erleben Sie fantastische Küchen bei uns in der Ausstellung: nicht nur klassisch, sondern in großer Vielfalt. Anschauen, anfassen, ausprobieren.', 'film.mp4', 'film.jpg')
        + scroller('kuechen', 'Unsere Küchen', 'Für jeden Stil <em>die passende Küche.</em>', 'Modern, Landhaus, grifflos oder offen zum Wohnraum. Ein Ausschnitt aus unserer Galerie.', [
            ('Moderne Küchen', 'k1.jpg', 'Technische Finessen, durchdachte Raumkonzepte und smarte E-Geräte.', '50% 50%'),
            ('Landhausküchen', 'k2.jpg', 'Natürliche Werkstoffe mit eleganten Kurven: Küchen zum Wohlfühlen.', '50% 50%'),
            ('Grifflose Küchen', 'k3.jpg', 'Fronten wie aus einem Guss, aufgeräumt und leicht zu reinigen.', '50% 50%'),
            ('Offene Küchen', 'k4.jpg', 'Die Küche als Teil des Wohnraums, zum Kochen und Abschalten.', '50% 50%'),
            ('Mit Farbe', 'k5.jpg', 'Akzente in Salbeigrün, ruhig kombiniert mit Holz.', '50% 50%'),
            ('Dunkel und edel', 'k6.jpg', 'Matte Fronten mit Licht in Szene gesetzt.', '50% 50%')])
        + story('prinzipien', 'Unsere Beratung', 'Fünf Prinzipien, <em>keine Luftschlösser.</em>', [
            'Zuhören, nachfragen, mitdenken, ehrlich sein und die Realität im Blick behalten: Nach diesen fünf Prinzipien haben wir schon vielen hundert Menschen zu ihrer Wunschküche verholfen.',
            'Das heißt auch: Wir raten von Ideen ab, die schöner klingen, als sie im Alltag sind, und nennen Ihnen die konkreten Kosten, die auf Sie zukommen.'],
            'k7.jpg', 'Küchenplanung bei DIE KÜCHE Gütersloh',
            tl=[('1', 'Zuhören'), ('2', 'Nachfragen'), ('3', 'Mitdenken'), ('4', 'Ehrlichkeit'), ('5', 'Realitätssinn')], cls='dk')
        + ablauf('leistungen', 'Alles aus einer Hand', 'Von der Beratung <em>bis zur Endreinigung.</em>', 'Sie können Ihre neue Küche komplett in unsere erfahrenen Hände geben.', [
            ('Beratung & Planung', 'Persönlich im Studio, detailliert nach Ihren Vorgaben und in 3D am Bildschirm.'),
            ('Aufmaß', 'Unsere Facharbeiter erheben alle Daten für eine reibungslose Planung.'),
            ('Lieferung & Montage', 'Ihre Küche kommt, wann es Ihnen passt, inklusive Wasser- und Elektroinstallation.'),
            ('Einweisung & Endreinigung', 'Wir erklären Ihnen alles und übergeben die Küche sauber. Die Verpackung entsorgen wir.')], 'alt')
        + reviews_ns(s, ['Wir haben uns mehrere Angebote eingeholt, hatten aber bei Erol das beste Gefühl, wegen seiner Erfahrung in der Küchengestaltung. Alles wurde offen und ehrlich kommuniziert.',
                         'Für mein angegebenes Budget eine tolle, funktionale und hochwertige Küche geplant bekommen. Durch die Ausstellung vor Ort bekam ich einen guten Eindruck.',
                         'Eigentlich wollten wir nur eine neue Arbeitsplatte für unsere 13 Jahre alte Küche. Hier wurde uns wirklich zugehört.',
                         'Planung, Ideen von Herrn Demirtas und die Montage: alles lief reibungslos.'])
        + svc('service', 'Auch nach dem Kauf', 'Wir bleiben <em>für Sie da.</em>', '', [
            ('Individualanfertigung', 'Arbeitsplatten, Schränke und Regale exakt in den Maßen, die in Ihren Raum passen.'),
            ('Garantie & Kundendienst', 'Garantien auf Möbel und E-Geräte, und ein Kundendienst, der für Sie erreichbar ist.'),
            ('Finanzierung', 'Auf Wunsch finanzieren Sie Ihre Traumküche zu guten Konditionen. Sprechen Sie uns an.')])
        + contact(s) + footer(s))

S = SITES['gt'] = site(
    slug='die-kueche-guetersloh', firma='DIE KÜCHE Gütersloh', web='die-kueche-guetersloh.de', fonts='r45sans', runde=RUNDE,
    title='DIE KÜCHE Gütersloh – Küchenstudio im Kreis Gütersloh und Bielefeld', desc='DIE KÜCHE Gütersloh: Küchenstudio mit Ausstellung, 3D-Planung, Aufmaß, Lieferung und Montage aus einer Hand. Unter den Ulmen 75, 33330 Gütersloh.',
    tel='05241 3054040', tel_i='+4952413054040', mail='info@die-kueche-guetersloh.de', adresse='Unter den Ulmen 75, 33330 Gütersloh', google=None,
    cta='Beratungstermin', nav=[('Ausstellung', 'ausstellung'), ('Küchen', 'kuechen'), ('Beratung', 'prinzipien'), ('Leistungen', 'leistungen'), ('Stimmen', 'stimmen'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 18:30'), ('Sa', '10:00 – 16:00')],
    form_opts=['Neue Küche', 'Neue Arbeitsplatte / Umbau', 'Möbel nach Maß', 'Finanzierung', 'Sonstiges'],
    form_h3='Beratungstermin anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin im Studio.', form_btn='Rückruf anfordern',
    kt_ey='Gütersloh', kt_h2='Besuchen Sie uns, <em>es lohnt sich.</em>', kt_p='DIE KÜCHE Gütersloh, Inhaber Erol Demirtas. Ihr Küchenstudio für den Kreis Gütersloh und Bielefeld.',
    social=[('Instagram', 'https://www.instagram.com/die_kueche_guetersloh/')],
    vars=V.format(ink='#1d1d1b', mute='#55585b', p='#1d1d1b', pi='#fff', a='#b3202a', ai='#fff', dk='#1d1d1b', s2='#f1f2ef', fh='"Source Sans 3",system-ui,sans-serif', fb='"Source Sans 3",system-ui,sans-serif', lh=44, ft='#1d1d1b'))
S['css'] = ('.h2{font-weight:300;letter-spacing:-.02em;line-height:1.06}.h2 em{font-style:normal;font-weight:700}.ey{color:#5f7562}.st.dk .ey{color:#c9d6ca}'
            '.st.dk .h2,.st.dk .h2 em{color:#fff}.ft img{filter:invert(1) brightness(2)}' + RUND + hzcss('#1d1d1b') + FIX)
S['css2'] = '.hz h1 em{color:#fff}.sp16{--sp-bg:#1d1d1b;--sp-ey:rgba(255,255,255,.75)}.sp16 .h2 em{color:#fff}.st.dk .tl div::before{background:#fff}'
S['logo'] = 'logo.png'
S['bot'] = BOT('Greta', 'Ihre Küchen-Lotsin', 'DIE KÜCHE Gütersloh', S, [
    ['Wann haben Sie geöffnet?', 'Montag bis Freitag 10 bis 18:30 Uhr, samstags 10 bis 16 Uhr. Unter den Ulmen 75 in Gütersloh.'],
    ['Planen Sie in 3D?', 'Ja. Wir entwickeln Ihre Küche gemeinsam mit Ihnen am Bildschirm, dreidimensional, damit Sie sie sofort vor sich sehen.'],
    ['Machen Sie auch Montage?', 'Ja, alles aus einer Hand: Aufmaß, Lieferung, Montage, Wasser- und Elektroinstallation, Einweisung und Endreinigung.']],
    ['#ausstellung', '#kuechen', '#leistungen', '#kontakt'])
P = R + 'gt/img/'
S['img'] = {'logo.png': (P + 'i000.webp', 700, 'alphacrop'), 'h1.jpg': (P + 'i046.webp', 1900), 'h2.jpg': (P + 'i034.webp', 1200), 'h3.jpg': (P + 'i051.webp', 1900),
    'film.mp4': (R + 'gt/film.mp4', 0), 'film.jpg': (R + 'gt/fr.jpg', 1280),
    'k1.jpg': (P + 'i015.webp', 1300), 'k2.jpg': (P + 'i038.webp', 1100), 'k3.jpg': (P + 'i048.webp', 1300), 'k4.jpg': (P + 'i005.webp', 1300), 'k5.jpg': (P + 'i031.webp', 1100), 'k6.jpg': (P + 'i023.webp', 1300),
    'k7.jpg': (P + 'i039.webp', 1100)}
S['body'] = b_gt


# ───────────── 2. Küchen Center Lübbecke, Familie Tiede ─────────────
def b_lb(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], side='l', big='1996',
        ey='Küchen Center Lübbecke · Osnabrücker Str. 87',
        h1='Einfach gut beraten. <em>Ihre neue Küche wartet.</em>',
        sub='Familienunternehmen seit 1996: Wir planen Ihre Küche ganz nach Ihren Wünschen und setzen sie mit unserem eigenen Monteur-Team zuverlässig um.',
        ubar=[('Seit 1996', 'Familienunternehmen'), ('300 m²', 'Ausstellung'), ('Eigenes', 'Montageteam')]))
        + ablauf('ablauf', 'So läuft es bei uns', 'Vom ersten Gespräch <em>bis zum Füße hochlegen.</em>', 'Ausführlich beraten, transparent planen, sauber montieren.', [
            ('Kennlerngespräch', 'Im eigenen Studio oder bequem bei Ihnen zu Hause, inklusive Raumvermessung.'),
            ('Transparentes Angebot', 'Wir setzen Ihre Wünsche präzise um, mit klarer Kommunikation und mit Blick auf Ihr Budget.'),
            ('Eigene Montage', 'Unsere eigenen Monteure übernehmen Montage und Installation der Elektrogeräte.'),
            ('Zurücklehnen', 'Wir kümmern uns um die reibungslose Umsetzung. Auch nach dem Kauf sind wir für Sie da.')])
        + scroller('ausstellung', 'Ausstellung', 'Inspiration <em>zum Anfassen.</em>', 'Auf über 300 Quadratmetern stehen aktuelle Trendküchen zum Live-Erleben. Ein Ausschnitt:', [
            ('Holz und Weiß', 'k1.jpg', 'Warme Hochschränke, helle Insel.', '50% 50%'),
            ('Dunkel mit Bar', 'k2.jpg', 'Schwarze Fronten, Theke zum Sitzen.', '50% 50%'),
            ('Salbei im Landhausstil', 'k3.jpg', 'Ruhig, wohnlich, mit Rahmenfronten.', '50% 50%'),
            ('Insel in Grün', 'k4.jpg', 'Offene Regale, viel Platz zum Kochen.', '50% 50%'),
            ('Beere mit Holz', 'k5.jpg', 'Mut zur Farbe, klassisch kombiniert.', '50% 50%'),
            ('Mehr als Küche', 'k6.jpg', 'Auch Bad, Hauswirtschaftsraum und Wohnmöbel.', '50% 50%')], 'alt')
        + story('familie', 'Familie Tiede', 'Ein Familien&shy;unternehmen, <em>zwei Standorte.</em>', [
            'Seit 1996 erfüllen wir Küchenträume, professionell und fachlich immer auf dem neuesten Stand. In Lübbecke als Küchen Center, in Bad Oeynhausen als BK-Küchen.',
            'Viele unserer Kunden kaufen nicht nur eine Küche bei uns, sondern über die Jahre mehrere, oft gleich für die ganze Familie.'],
            'team.jpg', 'Team Berater, Küchen Center Lübbecke',
            tl=[('Lübbecke', 'Osnabrücker Str. 87'), ('Bad Oeynhausen', 'BK-Küchen, Eidinghausener Str. 93'), ('Parken', 'kostenlos vor der Tür')], cls='dk')
        + eltern('montage', 'monteure.jpg', 'Team Monteure', 'Unsere Leute <em>bauen Ihre Küche auf.</em>', 'Sichere Lieferung, sorgfältige Möbelmontage und Installation der E-Geräte, alles aus einer Hand. Präzision und Sauberkeit inklusive.',
            ['Eigene, qualifizierte Monteure', 'Installation der Elektrogeräte', 'Auch Umbau und Umzug einer bestehenden Küche', 'Finanzierungskauf möglich'], 'Montage besprechen', cls='alt', rev=True)
        + reviews_ns(s, ['Eigene Ideen wurden von Frau Tiede aufgegriffen und unermüdlich umgesetzt. Auch beim Aufbau war eine hohe Fachkompetenz erkennbar.',
                         'Wir haben uns nicht unter Druck gesetzt gefühlt, und uns wurde nichts aufgedrückt. Klasse und nur zu empfehlen.',
                         'Wir haben hier zwei Küchen gekauft. Kompetente, geduldige Beratung, und auch der Service nach dem Kauf ist schnell und zuverlässig.',
                         'Obwohl wir offen gesagt haben, dass wir mehrere Angebote einholen, sind wir auf Verständnis und Freundlichkeit gestoßen.'])
        + marquee(['NOLTE', 'HÄCKER', 'SCHOCK', 'SYSTEMCERAM', 'BERBEL', 'BLANCO', 'QUOOKER', 'BAUKNECHT', 'SIEMENS', 'NEFF', 'MIELE'])
        + contact(s) + footer(s))

S = SITES['lb'] = site(
    slug='kuechen-center-luebbecke', firma='Küchen Center Lübbecke GmbH', web='kuechen-center.eu', fonts='r45lato', runde=RUNDE,
    title='Küchen Center Lübbecke – Küchenstudio seit 1996', desc='Küchen Center Lübbecke: Familienunternehmen seit 1996, 300 m² Ausstellung, Planung und Montage mit eigenem Team. Osnabrücker Str. 87, 32312 Lübbecke.',
    tel='05741 296111', tel_i='+495741296111', mail='info@kuechen-center.eu', adresse='Osnabrücker Str. 87, 32312 Lübbecke', google=None,
    cta='Termin anfragen', nav=[('Ablauf', 'ablauf'), ('Ausstellung', 'ausstellung'), ('Familie', 'familie'), ('Montage', 'montage'), ('Stimmen', 'stimmen'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 13:00, 14:00 – 18:00'), ('Parken', 'kostenlos direkt vor der Tür')],
    form_opts=['Neue Küche', 'Beratung bei mir zu Hause', 'Küche umbauen / umziehen', 'Bad / Wohnmöbel', 'Sonstiges'],
    form_h3='Kennlerngespräch anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir melden uns kurzfristig für ein erstes Gespräch.', form_btn='Rückruf anfordern',
    kt_ey='Lübbecke', kt_h2='Lassen Sie uns <em>sprechen.</em>', kt_p='Küchen Center Lübbecke GmbH, vertreten durch Viktor Tiede. Zweiter Standort: BK-Küchen in Bad Oeynhausen.',
    social=[('Instagram', 'https://www.instagram.com/kuechen_center_lk/')],
    vars=V.format(ink='#1c1c1c', mute='#55585b', p='#8e1b1b', pi='#fff', a='#8e1b1b', ai='#fff', dk='#1c1c1c', s2='#f4f1ee', fh='"Lato",system-ui,sans-serif', fb='"Lato",system-ui,sans-serif', lh=46, ft='#1c1c1c'))
S['css'] = ('.h2{font-weight:900;letter-spacing:-.02em;line-height:1.08}.h2 em{font-style:normal;color:#8e1b1b}.st.dk .h2 em{color:#f0b5b5}.ey{color:#8e1b1b}.st.dk .ey{color:#f0c9c9}'
            '.ft img{background:#fff;padding:8px}' + RUND + hzcss('#8e1b1b') + FIX)
S['css2'] = '.hz h1 em{color:#fff;opacity:.92}.hz .btn-a{background:#fff!important;color:var(--p)!important}.st.dk .tl div::before{background:#fff}'
S['logo'] = 'logo.png'
S['bot'] = BOT('Lena', 'Ihre Küchen-Lotsin', 'dem Küchen Center Lübbecke', S, [
    ['Wann haben Sie geöffnet?', 'Montag bis Freitag 10 bis 13 Uhr und 14 bis 18 Uhr. Kostenlose Parkplätze direkt vor der Tür.'],
    ['Kommen Sie auch zu mir nach Hause?', 'Ja, auf Wunsch beraten wir Sie bei Ihnen zu Hause, inklusive Raumvermessung.'],
    ['Wer montiert die Küche?', 'Unser eigenes Montageteam, inklusive Installation der Elektrogeräte.']],
    ['#ablauf', '#ausstellung', '#montage', '#kontakt'])
P = R + 'lb/img/'
S['img'] = {'logo.png': (P + 'i006.png', 600, 'alphacrop'), 'h1.jpg': (P + 'i054.jpg', 2000), 'h2.jpg': (P + 'i051.jpg', 1600), 'h3.jpg': (P + 'i064.jpg', 2000),
    'k1.jpg': (P + 'i009.jpg', 800), 'k2.jpg': (P + 'i011.jpg', 800), 'k3.jpg': (P + 'i012.jpg', 800), 'k4.jpg': (P + 'i014.jpg', 800), 'k5.jpg': (P + 'i016.jpg', 800), 'k6.jpg': (P + 'i038.jpg', 500),
    'team.jpg': (P + 'i057.jpg', 1000), 'monteure.jpg': (P + 'i058.jpg', 1000)}
S['body'] = b_lb


# ───────────── 3. Küchendesign Wasserfuhr, Wipperfürth ─────────────
def b_wf(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], side='r', big='Neu',
        ey='Küchendesign Wasserfuhr · Wipperfürth, Bergisches Land',
        h1='Neuer. Moderner. <em>Spezialisierter.</em>',
        sub='Aus dem Möbelhaus Wasserfuhr ist ein reines Küchenstudio geworden. Tobias und Katrin Wasserfuhr und ihr Team planen Ihre Küche mit voller Kraft und Kompetenz.',
        ubar=[('Nur noch', 'Küchen'), ('Fair-Preis', 'Garantie'), ('Große', 'Parkplätze am Haus')]))
        + story('wir', 'Kennen wir uns nicht?', 'Dann sollten wir <em>das schnell nachholen.</em>', [
            '„Wir“, das sind Tobias und Katrin Wasserfuhr. Wir und unser Team sind die neuen Gesichter Ihres Küchenstudios im Bergischen Land.',
            'Nach dem Räumungsverkauf der Wohn- und Schlafmöbel konzentrieren wir uns ganz auf das, was wir am besten können: Küchen. Besuchen Sie uns, gern auch mit der ganzen Familie.'],
            'inhaber.jpg', 'Tobias und Katrin Wasserfuhr',
            tl=[('Klingsiepen 7+9', 'Wipperfürth'), ('Mo – Fr', '10 – 18 Uhr'), ('Sa', '10 – 14 Uhr')], cls='dk')
        + panels('kuechen', 'Zu den Küchen', 'Für jede Größe <em>und jeden Raum.</em>', 'Sie werden staunen, welche Küchenformen in Ihren Raum passen.', [
            ('U-Küchen', 'k1.jpg', 'Die stylischen Raumwunder.', '50% 50%'),
            ('L-Küchen', 'k2.jpg', 'Offener Kochspaß.', '50% 50%'),
            ('Inselküchen', 'k3.jpg', 'Für den Urlaub zu Hause.', '50% 50%'),
            ('Küchenzeilen', 'k4.jpg', 'Die praktische Lösung.', '50% 50%'),
            ('Hauswirtschaftsraum', 'k5.jpg', 'Clever geplant und eingerichtet.', '50% 50%')], 'alt')
        + eltern('technik', 'technik.jpg', 'Hightech-Küchen', 'Kochen war <em>nie so smart.</em>', 'Induktionskochfelder mit Präzisionssteuerung, intelligente Backöfen und Geräte, die mitdenken. Mehr Zeit für das, was zählt.',
            ['Elektrogeräte zum Ausprobieren', 'Arbeitsplatten in vielen Materialien', 'Planung von der Idee bis zur Montage', 'Nah an Hückeswagen, Gummersbach, Remscheid und Bergisch Gladbach'], 'Beratung anfragen', rev=True)
        + svc('service', 'Service', 'Mehr Service <em>geht einfach nicht.</em>', 'Bei uns hört der Service nicht nach dem Küchenkauf auf.', [
            ('Montage-Service', 'Unsere Monteure bauen Ihre Küche bei Ihnen vor Ort auf und hinterlassen alles sauber.'),
            ('Fair-Preis-Garantie', 'Finden Sie innerhalb von 14 Tagen nach dem Kauf das gleiche Modell woanders günstiger, erstatten wir die Differenz.'),
            ('Familienfreundlich', 'Spielecke, Wickelraum und breite Gänge: Bringen Sie die ganze Familie mit.')])
        + reviews_ns(s, ['Wir wurden auch ohne Termin sehr freundlich empfangen. Den Kindern wurde die Spielecke gezeigt, dann ging es um unsere neue Küche.',
                         'Die Planerin hat uns sofort verstanden und unsere moderne Landhausküche um sinnvolle Ideen ergänzt. Das Montageteam war an einem Tag durch.',
                         'Habe bei Wasserfuhr schon drei Küchen gekauft und war immer zu 100 % zufrieden. Von der Planung bis zum Aufbau perfekt durchdacht.',
                         'Eine seriöse Preispolitik ohne Scheinrabatte und eine ehrliche Fachberatung.'])
        + marquee(['SCHÜLLER', 'NOBILIA', 'NEXT125', 'BOSCH', 'BERBEL', 'SYSTEMCERAM', 'SIEMENS', 'MIELE', 'BORA', 'AEG', 'BLANCO', 'FRANKE', 'NEFF'])
        + contact(s) + footer(s))

S = SITES['wf'] = site(
    slug='kuechendesign-wasserfuhr-wipperfuerth', firma='Küchendesign Wasserfuhr GmbH', web='wasserfuhr-gmbh.de', fonts='r45lato', runde=RUNDE,
    title='Küchendesign Wasserfuhr – Küchenstudio in Wipperfürth', desc='Küchendesign Wasserfuhr in Wipperfürth: das Küchenstudio im Bergischen Land. Planung, Elektrogeräte, Montage-Service und Fair-Preis-Garantie.',
    tel='02267 7058', tel_i='+4922677058', mail='', adresse='Klingsiepen 7+9, 51688 Wipperfürth', google=None,
    cta='Termin anfragen', nav=[('Wir', 'wir'), ('Küchen', 'kuechen'), ('Technik', 'technik'), ('Service', 'service'), ('Stimmen', 'stimmen'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '10:00 – 18:00'), ('Sa', '10:00 – 14:00'), ('Termin', 'auch außerhalb nach Vereinbarung')],
    form_opts=['Neue Küche', 'Elektrogeräte', 'Arbeitsplatte', 'Hauswirtschaftsraum', 'Sonstiges'],
    form_h3='Beratungstermin anfragen', form_p='Nennen Sie uns Ihre Nummer. Wir rufen Sie zurück und finden einen Termin.', form_btn='Rückruf anfordern',
    kt_ey='Wipperfürth', kt_h2='Lernen Sie uns kennen, <em>es wird Zeit.</em>', kt_p='Große, kostenlose Parkplätze direkt vor dem Küchenstudio.',
    social=[('Instagram', 'https://www.instagram.com/kuechendesignwasserfuhr/')],
    vars=V.format(ink='#222', mute='#55585b', p='#741e2a', pi='#fff', a='#741e2a', ai='#fff', dk='#2a2a2a', s2='#f3f1ef', fh='"Lato",system-ui,sans-serif', fb='"Lato",system-ui,sans-serif', lh=58, ft='#2a2a2a'))
S['css'] = ('.h2{font-weight:300;letter-spacing:-.02em;line-height:1.08}.h2 em{font-style:normal;font-weight:900;color:#741e2a}.st.dk .h2,.st.dk .h2 em{color:#fff}.ey{color:#741e2a}.st.dk .ey{color:#e8c3c8}'
            '.ft img{background:#fff;padding:8px}' + RUND + hzcss('#741e2a') + FIX)
S['css2'] = '.hz h1 em{color:#fff;opacity:.92}.hz .btn-a{background:#fff!important;color:var(--p)!important}.st.dk .tl div::before{background:#fff}'
S['logo'] = 'logo.svg'
S['bot'] = BOT('Kati', 'Ihre Küchen-Lotsin', 'Küchendesign Wasserfuhr', S, [
    ['Wann haben Sie geöffnet?', 'Montag bis Freitag 10 bis 18 Uhr, samstags 10 bis 14 Uhr. Termine außerhalb der Öffnungszeiten nach Vereinbarung.'],
    ['Gibt es noch Möbel?', 'Nein, wir sind jetzt ein reines Küchenstudio und ganz auf Küchen spezialisiert.'],
    ['Was ist die Fair-Preis-Garantie?', 'Finden Sie innerhalb von 14 Tagen nach dem Kauf das gleiche Modell woanders günstiger, erstatten wir Ihnen die Differenz.']],
    ['#wir', '#kuechen', '#service', '#kontakt'])
P = R + 'wf/img/'
S['img'] = {'logo.svg': (P + 'i000.svg', 0), 'h1.jpg': (P + 'i001.jpg', 1920), 'h2.jpg': (P + 'i109.jpg', 840), 'h3.jpg': (P + 'i124.jpg', 840),
    'inhaber.jpg': (P + 'i002.jpg', 615), 'k1.jpg': (P + 'i080.jpg', 615), 'k2.jpg': (P + 'i112.jpg', 840), 'k3.jpg': (P + 'i108.jpg', 840), 'k4.jpg': (P + 'i129.jpg', 840),
    'k5.jpg': (P + 'i101.jpg', 615), 'technik.jpg': (P + 'i004.jpg', 615)}
S['body'] = b_wf
