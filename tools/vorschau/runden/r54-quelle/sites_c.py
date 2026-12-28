"""Akquise-Agent 14.12.2026 (Montag, Fahrschulen): Fahrschulen in Niedersachsen/NRW mit Instagram-Link und veralteter Website.
Texte, Leistungen, Bilder und Videos stammen von den Originalseiten. Keine erfundenen Preise, Zahlen oder Stimmen.
Google-Sterne werden nicht gezeigt (nicht geprüft). Personen werden nur benannt, wenn die Zuordnung Bild/Name eindeutig ist."""
from common import *
from sites_a import BASE, mini_team, standorte, stimmen
SITES = {}
RUNDE = 'Akquise DM 14.12.2026'

# ───────────── 1 · Fahrschule Torsten Müller, Sickte / Wolfenbüttel ─────────────
def b_tm(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-mach.jpg', pos='62% 55%', quick=['auto', 'moto', 'anh', 'lkw'],
        ey='Fahrschule Torsten Müller · Sickte &amp; Wolfenbüttel',
        h1='Fahren können <em>lernen.</em>',
        sub='Dein Fahrkompetenzzentrum für alle Führerscheinklassen: vom Roller bis zum Actros, mit Ford Mustang Mach-E und B197. Theorie viermal die Woche, an zwei Standorten.',
        g1=('Seit 2005', 'Fahrschule in Sickte'), g2=('B197', 'Prüfung auf Automatik')))
        + marquee(['AM', 'A1 · B196', 'A2', 'A', 'B · B197', 'BE', 'C1 · C1E', 'C · CE', 'BKF-Weiterbildung', 'DVR-Fahrsicherheitstraining', 'Spritspar- &amp; Pannenkurse'], 'hm')
        + klassen('klassen', 'Ausbildung aller Klassen', 'Vom Roller <em>bis zum Sattelzug.</em>', 'Tipp auf eine Klasse, dann prüft Toni mit dir in 30 Sekunden, ob sie passt.', [
            ('B · B197', 'Auto', 'Schaltwagen oder Automatik, im Mustang Mach-E, Kuga oder Puma.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Mit Ford Kuga und Saris-Anhänger.', 'ab 17', 'anh'),
            ('A1 · B196', '125er', 'Auf der Zontes 125 G1.', 'ab 16', 'moto'),
            ('A2 · A', 'Motorrad', 'Brixton Crossfire 500 und Triumph Trident 660.', 'ab 18', 'moto'),
            ('AM', 'Roller', 'Auf dem Peugeot Speedfight.', 'ab 15', 'roller'),
            ('C1 · C · CE', 'Lkw', 'MAN L 2000 und Mercedes Actros.', 'ab 18', 'lkw')], 'dk')
        + promo('b197', 'p-kuga.jpg', 'B197', 'Prüfung auf Automatik, <em>Schaltwagen fahren.</em>',
                'Du machst deine Ausbildung im Automatik-Pkw und zusätzlich mindestens 10 Fahrstunden à 45 Minuten im Schaltwagen. Vor der Prüfung noch eine 15-minütige Testfahrt mit deinem Fahrlehrer, und du darfst ohne Beschränkung auch Schaltwagen fahren.',
                ['Prüfung im Automatik-Fahrschulfahrzeug', 'Mindestens 10 Schaltstunden à 45 Minuten', 'Fahrschul-App zum Lernen von Zuhause'], 'Beratungstermin vereinbaren')
        + story('ueber', 'Inhaber Torsten Müller', 'Erfahrung <em>seit 1985.</em>', [
            'Du und deine erfolgreiche Führerscheinausbildung stehen bei uns immer im Mittelpunkt. Führerschein in wenigen Wochen, zum Beispiel in den Ferien? Oder ganz locker, weil du keinen Zeitdruck hast? Bei uns hast du alle Möglichkeiten.',
            'Im Team mit Micha (Klassen A, B, C und D) und Martin (Klassen A und B) bringen wir dich sicher durch Theorie und Praxis.'],
            'u-sickte.jpg', cap='Fahrschule Sickte, Backhausweg 8', tl=[('1985', 'Fahrlehrer aller Klassen'), ('1992', 'selbständig als Fahrlehrer'), ('2002', 'DVR-Sicherheitstrainer'), ('2012', 'Zweigstelle Wolfenbüttel')], rev=True)
        + flotte('fahrzeuge', 'Fuhrpark', 'Damit fährst du <em>zur Prüfung.</em>', 'Alle Fahrten machst du mit aktuellen und modernen Fahrschulfahrzeugen.', [
            ('f-mach.jpg', 'Ford Mustang Mach-E', 'Klassen B und B197', '50% 55%'), ('f-kuga.jpg', 'Ford Kuga ST-Line', 'Klassen B und B197', '50% 55%'),
            ('f-puma.jpg', 'Ford Puma ST-Line', 'Klasse B', '50% 55%'), ('f-anh.jpg', 'Kuga mit Saris-Anhänger', 'Klasse BE', '50% 55%'),
            ('f-triumph.jpg', 'Triumph Trident 660', 'Klasse A', '50% 55%'), ('f-brixton.jpg', 'Brixton Crossfire 500', 'Klasse A2', '50% 55%'),
            ('f-zontes.jpg', 'Zontes 125 G1', 'Klassen A1 und B196', '50% 55%'), ('f-man.jpg', 'MAN L 2000', 'Klassen C1 und C1E', '50% 55%'),
            ('f-actros.jpg', 'Mercedes Actros', 'Klassen C und CE', '50% 55%')])
        + svc('bkf', 'Staatlich anerkannte Ausbildungsstelle', 'BKF-Weiterbildung <em>2027.</em>', 'Berufskraftfahrer Aus- und Weiterbildung nach BKrFQG, jeweils samstags um 8:00 Uhr.', [
            ('Modul 1 · Sa 06.02.2027', 'Eco-Training (Lkw): spezifische Verbrauchskurven eines Motors.'),
            ('Modul 2 · Sa 20.02.2027', 'Kontrollgeräte und Sozialvorschriften, Vorschriften für den Güterverkehr.'),
            ('Modul 3 · Sa 06.03.2027', 'Gefahrenwahrnehmung.'),
            ('Modul 4 · Sa 20.03.2027', 'Schadensprävention.'),
            ('Modul 5 · Sa 03.04.2027', 'Sicherheit für Ladung und Fahrgast.'),
            ('Fahrsicherheit', 'DVR-Fahrsicherheitstrainings sowie Spritspar-, Pannen- und Anhängerkurse.')], 'alt')
        + faces('team', 'Unser Team', 'Wir bringen dich <em>auf die Straße.</em>', 'Torsten Müller, Micha und Martin: Fahrlehrer mit Erfahrung in allen Klassen.', [
            ('t1.jpg', ''), ('t2.jpg', ''), ('t3.jpg', ''), ('t4.jpg', '')])
        + standorte('standorte', 'Zwei Fahrschulen', 'Sickte <em>und Wolfenbüttel.</em>', 'Theorie montags und mittwochs in Sickte, dienstags und donnerstags in Wolfenbüttel, jeweils 18:30 bis 20:00 Uhr.', [
            ('Sickte', 'Backhausweg 8, 38173 Sickte · 05305 901814', 'Mo &amp; Mi 16:30 – 20:00 Uhr', 'Backhausweg 8, 38173 Sickte'),
            ('Wolfenbüttel', 'Ahlumer Straße 86, 38302 Wolfenbüttel · 05331 8558484', 'Di &amp; Do 16:30 – 20:00 Uhr', 'Ahlumer Straße 86, 38302 Wolfenbüttel')], 'alt')
        + contact(s) + footer(s))

S = SITES['tm'] = site(
    slug='fahrschule-tm-sickte-wolfenbuettel', firma='Fahrschule Torsten Müller', web='fahrschule-tm.de', fonts='r31no', du=True, runde=RUNDE,
    title='Fahrschule Torsten Müller – Sickte und Wolfenbüttel', desc='Fahrschule Torsten Müller in Sickte und Wolfenbüttel: alle Klassen von AM bis CE, B197, BKF-Weiterbildung und DVR-Fahrsicherheitstraining.',
    tel='0151 12151752', tel_i='+4915112151752', mail='info@fahrschule-tm.de', adresse='Backhausweg 8, 38173 Sickte', google=None,
    orte=['Sickte', 'Wolfenbüttel', 'Braunschweig'],
    logo='logo.png',
    cta='Jetzt anmelden', nav=[('Klassen', 'klassen'), ('B197', 'b197'), ('Fuhrpark', 'fahrzeuge'), ('BKF', 'bkf'), ('Kontakt', 'kontakt')],
    hours=[('Sickte', 'Mo &amp; Mi 16:30 – 20:00'), ('Wolfenbüttel', 'Di &amp; Do 16:30 – 20:00')],
    form_lbl='Führerschein', form_opts=['Klasse B / B197', 'Anhänger · BE', 'A1 / B196', 'Motorrad · A2 / A', 'Roller · AM', 'Lkw · C1 / C / CE', 'BKF-Weiterbildung', 'Fahrsicherheitstraining'], form_orte=['Sickte', 'Wolfenbüttel'],
    form_h3='Beratungstermin', form_p='Schick uns deine Daten. Wir melden uns und beantworten alle Fragen rund um deinen Führerschein.', form_btn='Anfrage abschicken',
    kt_ey='Kontakt', kt_h2='Ruf an <em>oder komm vorbei.</em>', kt_p='Die Anmeldung ist der erste Schritt zu deinem Führerschein. Wir beraten dich gerne zu den Öffnungszeiten in Sickte oder Wolfenbüttel.',
    vars='--bg:#f5f7fb;--ink:#101828;--mute:#566074;--p:#1d3f9e;--p-ink:#fff;--a:#e3051b;--a-ink:#fff;--dk:#0d1530;--s:#fff;--s2:#e6ebf5;--fh:"Oswald",system-ui,sans-serif;--fb:"Source Sans 3",system-ui,sans-serif;--r:0px;--r2:3px;--br:0px;--mq-bg:#e3051b;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#101828;--logo-h:50px;--ft-bg:#0d1530;--hx-r:0px;--hx-ar:16/11',
    css=BASE + '''
.hx{background:#fff;position:relative;overflow:hidden}.hx::after{content:"";position:absolute;left:0;right:0;bottom:0;height:8px;background:linear-gradient(90deg,#1d3f9e 0 33%,#e3051b 33% 66%,#ffcc00 66%)}
.hx h1,.h2{text-transform:uppercase;font-weight:600}.hx h1 em,.h2 em{font-style:normal;color:#e3051b}.dk .h2 em{color:#ffcc00}
.hx .pic{clip-path:polygon(0 0,100% 0,100% 88%,92% 100%,0 100%)}.hx .gl{border-radius:0 14px 0 0;border-left:5px solid #e3051b}
.kl .k b{color:#ffcc00}.sv .row div{border-top:5px solid #1d3f9e}.fc .grid figure img{aspect-ratio:1;object-fit:cover;object-position:50% 25%}.fc figcaption:empty{display:none}
.ft .logo img,.ft img{background:#fff;padding:4px 8px;border-radius:3px}''')
S['bot'] = BOT('Toni', 'dein TM-Lotse', 'der Fahrschule Torsten Müller', S, ['AM', 'A1', 'B196', 'A2', 'A', 'B', 'B197', 'BE', 'C1', 'C1E', 'C', 'CE'],
    {'schnell': 'Führerschein in wenigen Wochen, zum Beispiel in den Ferien, ist möglich.', 'ruhe': 'Oder ganz locker, wenn du keinen Zeitdruck hast.', 'flex': 'Theorie an vier Abenden pro Woche, an zwei Standorten.', 'angst': 'Torsten Müller ist seit 2002 DVR-Fahrsicherheitstrainer.'},
    qa=[('automatik|b197', 'Mit B197 machst du die Prüfung auf Automatik und darfst nach mindestens 10 Schaltstunden plus 15-minütiger Testfahrt auch Schaltwagen fahren.'), ('theorie', 'Theorie: Mo und Mi in Sickte, Di und Do in Wolfenbüttel, jeweils 18:30 bis 20:00 Uhr. Für Klasse B sind es 14 Lektionen.'), ('bkf|modul|lkw', 'Wir sind staatlich anerkannte Ausbildungsstelle für Berufskraftfahrer. Die nächsten BKF-Module findest du im Abschnitt BKF-Weiterbildung.')],
    tour=[('#klassen', 'Alle Klassen.'), ('#b197', 'Automatik mit B197.'), ('#fahrzeuge', 'Unser Fuhrpark.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'tm/img/'
S['img'] = {'logo.png': (B + '200aea59.png', 600, 'alphacrop'), 'h-mach.jpg': (B + '2b7f6f40.jpg', 1900), 'p-kuga.jpg': (B + '532e6efa.jpg', 1500),
    'u-sickte.jpg': (B + '038522eb.jpg', 0),
    'f-mach.jpg': (B + '8bb46793.jpg', 1100), 'f-kuga.jpg': (B + '50867914.jpg', 1100), 'f-puma.jpg': (B + 'a7614f1e.jpg', 1100), 'f-anh.jpg': (B + '68eeaf8c.jpg', 1100),
    'f-triumph.jpg': (B + 'dd7bd9a2.jpg', 1100), 'f-brixton.jpg': (B + 'f66ac0a8.jpg', 1100), 'f-zontes.jpg': (B + '182e550a.jpg', 1100),
    'f-man.jpg': (B + '3ac81ff8.jpg', 1100), 'f-actros.jpg': (B + 'dca7dd3b.jpg', 1100),
    't1.jpg': (B + '71f8b138.jpg', 700), 't2.jpg': (B + '7b538db3.jpg', 700), 't3.jpg': (B + 'ea68487f.jpg', 700), 't4.jpg': (B + 'deb23e42.jpg', 700)}
S['body'] = b_tm
S['social'] = [('Instagram', 'https://www.instagram.com/tm_fahrschule_torsten_mueller/')]

# ───────────── 2 · Fahrschule Am Bahnhof Udo Wichmann, Göttingen ─────────────
def b_wichmann(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-iveco.jpg', pos='50% 55%', quick=['auto', 'moto', 'lkw', 'trak'],
        ey='Fahrschule Am Bahnhof · Udo Wichmann · Göttingen',
        h1='Dein Führerschein, <em>ab 8 Tagen.</em>',
        sub='Ganzjährig Intensivkurse, Theorie jeden Werktag und ein großes Fahrlehrerteam für alle Klassen: vom Mofa über Lkw und Bus bis zum Traktor. Und ein Weg zum Führerschein für Menschen mit Handicap.',
        g1=('Seit 1997', 'selbstständig in Göttingen'), g2=('Alle Klassen', 'A bis T')))
        + ytvideo('film', 'Fahrschul-Video', 'Einmal <em>reinschauen.</em>', 'Unser Video: Fahrzeuge, Team und Fahrschule am Bahnhof.', '8544SI7tJPM', 'film.jpg', 'dk')
        + klassen('klassen', 'Führerscheinklassen', 'Wir bilden <em>alle Klassen aus.</em>', 'Tipp auf eine Klasse, dann prüft Bahni mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'T-Roc, Golf 8 oder ID.4 elektrisch. Ausbildung ab 16 ½.', 'ab 17', 'auto'),
            ('B197', 'Automatik', 'Stressfreier zum Führerschein: weniger Druck, weniger Fahrstunden.', 'ab 17', 'auto'),
            ('A · A2 · A1', 'Motorrad', 'BMW GS 1250, Yamaha MT-07 und MT-125. Praxis von März bis Oktober.', 'ab 16', 'moto'),
            ('C · CE', 'Lkw', 'Auf dem Iveco Stralis, auch für Menschen mit Handicap.', 'ab 18', 'lkw'),
            ('D · DE', 'Bus', 'Personenbeförderung mit mehr als 8 Sitzplätzen.', 'ab 21', 'lkw'),
            ('T · L', 'Traktor', 'Mit dem Claas Arion 450.', 'ab 16', 'trak')], '')
        + promo('intensiv', 'p-intensiv.jpg', 'Intensivkurse', 'Schnell, professionell <em>und individuell.</em>',
                'Wir bieten ganzjährig Intensivkurse an, mit denen du deinen Führerschein in kürzester Zeit erwerben kannst. Bereits ab 8 Tagen kannst du, abhängig von deinen Voraussetzungen, dein Ziel erreichen.',
                ['Klasse B/BE: 11 Theorieunterrichte pro Woche', 'Fahrsimulator, auch in verschiedenen Sprachen', 'Zeitliche und sprachliche Flexibilität'], 'Intensivkurs anfragen')
        + eltern('handicap', 'p-handicap.jpg', 'Führerschein mit Handicap', 'Selbstständig fahren <em>ist Lebensqualität.</em>',
                 'Wir ermöglichen auch Menschen mit Behinderung den Weg zum Führerschein, mit Beratung, angepassten Fahrzeugen und über 28 Jahren Erfahrung. Dafür gab es 2019 den Sonderpreis „Integration &amp; Soziales“ beim Innovationspreis des Landkreises Göttingen.',
                 ['Lkw Iveco Stralis mit Hilfsmitteln, Klasse C/CE', 'VW Bulli Multivan, Klasse B', 'Persönliches Beratungsgespräch vorab'], 'Beratung vereinbaren', 'alt')
        + flotte('fahrzeuge', 'Fahrzeuge', 'Voll unter Strom <em>auf dem Weg zum Führerschein.</em>', 'Vom E-Auto bis zum Traktor.', [
            ('f-troc.jpg', 'VW T-Roc', 'Klasse B', '50% 60%'), ('f-id4.jpg', 'VW ID.4', 'Klasse B, elektrisch', '50% 60%'), ('f-golf.jpg', 'VW Golf 8', 'Klasse B', '50% 60%'),
            ('f-bulli.jpg', 'VW Bulli Multivan', 'Klasse B mit Handicap', '50% 60%'), ('f-gs.jpg', 'BMW GS 1250', 'Klasse A', '50% 60%'), ('f-mt07.jpg', 'Yamaha MT-07', 'Klassen A2 und A', '50% 60%'),
            ('f-iveco.jpg', 'Iveco Stralis', 'Klassen C und CE', '50% 60%'), ('f-claas.jpg', 'Claas Arion 450', 'Klasse T', '50% 60%')], 'dk')
        + svc('bkf', 'Berufskraftfahrer', 'BKF-Aus- und <em>Weiterbildung.</em>', 'Zertifizierter Träger nach AZAV. Anmeldung und Infos im Büro.', [
            ('Modulwoche 18. – 22.01.2027', 'Weiterbildung nach Berufskraftfahrer-Qualifikationsgesetz. Jetzt noch einen Platz sichern.'),
            ('Beschleunigte Grundqualifikation', 'Ab dem 25.01.2027, für die gewerbliche Nutzung von C/CE und D/DE. 4 Wochen plus 2 Wochen Lernen für die IHK-Prüfung.'),
            ('Sicherheitstrainings', 'Udo Wichmann ist ADAC-Fahrsicherheitstrainer für Motorrad, Pkw und Kleintransporter.'),
            ('Kurse für ältere Fahrer', 'Auffrischung in Praxis und Theorie, dazu Energiesparkurse.')])
        + story('ueber', 'Über uns', 'Erfahrung, Kompetenz <em>und Flexibilität.</em>', [
            'Seit 1995 ist Inhaber Udo Wichmann Fahrlehrer aller Klassen und seit 1997 mit seiner Fahrschule in Göttingen selbstständig. Als Ausbildungsbetrieb bilden wir auch Fahrlehrer und Kaufleute für Büromanagement aus.',
            'Theorie Grundstoff: Montag bis Freitag 11:30 – 13:00 und 15:30 – 17:00 Uhr, samstags 11:30 – 13:00 Uhr. In klimatisierten Räumen, mit modernen Medien und Fahrschul-App.'],
            'u-laden.jpg', cap='Fahrschule Am Bahnhof, Berliner Straße 10', tl=[('1995', 'Fahrlehrer aller Klassen'), ('1997', 'eigene Fahrschule'), ('Mo – Sa', 'Theorieunterricht')], rev=True, cls='alt')
        + contact(s) + footer(s))

S = SITES['wichmann'] = site(
    slug='fahrschule-am-bahnhof-goettingen', firma='Fahrschule Am Bahnhof Udo Wichmann', web='fahrschule-udo-wichmann.de', fonts='r36al', du=True, runde=RUNDE,
    title='Fahrschule Am Bahnhof Udo Wichmann – Göttingen', desc='Fahrschule Am Bahnhof in Göttingen: Intensivkurse ab 8 Tagen, alle Klassen von Mofa bis Lkw, Bus und Traktor, Führerschein mit Handicap, BKF.',
    tel='0551 7977570', tel_i='+495517977570', mail='info@udo-wichmann.de', adresse='Berliner Straße 10, 37073 Göttingen', google=None,
    orte=['Göttingen'],
    logo_txt='<span class="wlogo"><b>Udo Wichmann</b><small>Fahrschule Am Bahnhof</small></span>',
    cta='Jetzt anmelden', nav=[('Video', 'film'), ('Klassen', 'klassen'), ('Intensiv', 'intensiv'), ('Handicap', 'handicap'), ('Kontakt', 'kontakt')],
    hours=[('Büro', 'Mo – Fr 9:00 – 15:30'), ('Mobil', '0175 2074696')],
    form_lbl='Führerschein', form_opts=['Klasse B / BF17', 'B197 Automatik', 'Intensivkurs', 'Motorrad · A / A2 / A1 / AM', 'Lkw · C / CE', 'Bus · D / DE', 'Traktor · T / L', 'Führerschein mit Handicap', 'BKF-Weiterbildung'],
    form_h3='Unverbindliches Angebot', form_p='Schick uns deine Daten. Wir melden uns, gerne per Mail, telefonisch oder persönlich.', form_btn='Anfrage abschicken',
    kt_ey='Kontakt', kt_h2='Berliner Straße 10, <em>Göttingen.</em>', kt_p='Unser Büroteam steht dir bei allen Fragen rund um deine Ausbildung gerne zur Verfügung. Dein Ziel ist unser Antrieb!',
    vars='--bg:#fafaf7;--ink:#111;--mute:#55554f;--p:#111;--p-ink:#ffd200;--a:#ffd200;--a-ink:#111;--dk:#111;--s:#fff;--s2:#f1efe6;--fh:"Rajdhani",system-ui,sans-serif;--fb:"Inter",system-ui,sans-serif;--r:2px;--r2:6px;--br:2px;--mq-bg:#ffd200;--mq-ink:#111;--hd-bg:rgba(17,17,17,.97);--hd-ink:#fff;--logo-h:48px;--ft-bg:#111;--hx-r:4px;--hx-ar:4/3',
    css=BASE + '''
.hx{background:#111;color:#fff}.hx .ey,.hx .sub{color:#e9e6d8}.hx h1{color:#fff;font-weight:700;text-transform:uppercase}.hx h1 em{display:block;font-style:normal;color:#ffd200}
.hx .btn-o{color:#fff;border-color:rgba(255,255,255,.5)}.hx .quick span{color:#e9e6d8}.hx .gl{border-left:5px solid #ffd200;border-radius:0 12px 0 0}
.h2{text-transform:uppercase;font-weight:700}.h2 em{font-style:normal;background:linear-gradient(transparent 58%,#ffd200 58%);color:inherit}.dk .h2 em{background:none;color:#ffd200}
.hd{background:#111!important}.hd .nav a,.hd .burger{color:#fff}.wlogo{display:inline-flex;flex-direction:column;line-height:1}.wlogo b{font:italic 700 24px var(--fh);color:#ffd200;text-transform:uppercase}.wlogo small{font:600 11px var(--fb);letter-spacing:.14em;text-transform:uppercase;color:#fff;margin-top:3px}
.lt-logo{display:inline-flex}.ft .wlogo small{color:#fff}''')
S['bot'] = BOT('Bahni', 'deine Bahnhof-Lotsin', 'der Fahrschule Am Bahnhof', S, ['B', 'BF17', 'B197', 'BE', 'A', 'A2', 'A1', 'AM', 'C', 'CE', 'D', 'DE', 'T', 'L'],
    {'schnell': 'Intensivkurse ganzjährig, schon ab 8 Tagen möglich.', 'ruhe': 'Großes Fahrlehrerteam, Ausbildung flexibel auf dich abgestimmt.', 'flex': 'Theorie jeden Werktag, zweimal täglich.', 'angst': 'Mit dem Fahrsimulator steigst du top vorbereitet ins Auto.'},
    qa=[('handicap|behinder|rollstuhl', 'Wir bilden seit über 28 Jahren auch Menschen mit Handicap aus, mit angepassten Fahrzeugen. Am besten zuerst ein persönliches Beratungsgespräch.'), ('intensiv|schnell', 'Intensivkurse gibt es ganzjährig, abhängig von deinen Voraussetzungen schon ab 8 Tagen.'), ('bkf|modul', 'Nächste BKF-Modulwoche: 18. bis 22.01.2027. Beschleunigte Grundqualifikation ab 25.01.2027.')],
    tour=[('#film', 'Unser Video.'), ('#klassen', 'Alle Klassen.'), ('#handicap', 'Führerschein mit Handicap.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'wichmann/img/'
S['img'] = {'h-iveco.jpg': (B + '2d3f47d0.jpg', 1500), 'film.jpg': ('/home/claude/r44raw/yt_8544SI7tJPM.jpg', 0), 'p-intensiv.jpg': (B + 'e0a81011.jpg', 1300),
    'p-handicap.jpg': (B + '14e1eed4.jpg', 1300), 'u-laden.jpg': (B + '44ec7611.jpg', 1400),
    'f-troc.jpg': (B + '0d31fb6c.jpg', 1100), 'f-id4.jpg': (B + '6d903782.jpg', 1100), 'f-golf.jpg': (B + 'fffdf31d.jpeg', 1100), 'f-bulli.jpg': (B + '46a55970.jpeg', 1100),
    'f-gs.jpg': (B + '491c4acc.jpg', 0), 'f-mt07.jpg': (B + '0a97a468.jpg', 0), 'f-iveco.jpg': (B + '0eaa7787.jpg', 1100), 'f-claas.jpg': (B + '18db37c8.jpeg', 1100)}
S['body'] = b_wichmann
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschule_am_bahnhof/')]

# ───────────── 3 · einfach-abgefahren.de, Herford ─────────────
def b_abgefahren(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-troc.jpg', pos='50% 60%', quick=['auto', 'moto', 'anh'],
        ey='einfach-abgefahren.de · deine Fahrschule aus Herford',
        h1='Mit Spaß <em>zum Führerschein.</em>',
        sub='Ich bin Dennis, dein Fahrlehrer für B/BF17, BE und A. Mit einem VW T-Roc, einem Automatik-Fiesta und jeder Menge Spaß begleite ich dich auf deinem Weg zum Führerschein.',
        g1=('Seit 2010', 'Fahrlehrer'), g2=('Radewig', 'Radewiger Str. 29')))
        + marquee(['B · BF17', 'Schaltung oder Automatik', 'BE', 'B96', 'Schaltkompetenz', 'Mofa · AM', 'A1 · B196', 'A2 · A'], 'hm')
        + story('ueber', 'Über mich', 'Hi, <em>ich bin Dennis.</em>', [
            'Ich habe seit 2010 schon viele junge und natürlich auch ältere Fahrschülerinnen und Fahrschüler ausgebildet. Nach vielen Jahren als Angestellter habe ich beschlossen, meine eigene Fahrschule zu eröffnen, um auch dich mit viel Spaß zu einer sicheren Fahrerin oder einem sicheren Fahrer zu machen.',
            'Neben dem Job fahre ich seit 2004 Motorrad, und seit meinem 12. Lebensjahr ist Basketball eine Leidenschaft von mir. Seit dem 12.10.2020 findest du meine Fahrschule in der Radewiger Str. 29.'],
            'u-dennis.jpg', cap='Dennis Delic, Inhaber und Fahrlehrer', tl=[('2004', 'Motorrad'), ('2010', 'Fahrlehrer'), ('2020', 'eigene Fahrschule')], rev=True)
        + klassen('klassen', 'Die Ausbildung', 'Welche Führerscheine <em>kannst du bei mir machen?</em>', 'Tipp auf eine Klasse, dann prüft Radi mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Schaltung oder Automatik. Ab 18, mit Begleitperson ab 17.', 'ab 17', 'auto'),
            ('BE · B96', 'Anhänger', 'Pkw plus Anhänger bis 3,5 t, B96 bis 4.250 kg Kombination.', 'ab 17', 'anh'),
            ('Schaltung', 'Schaltkompetenz', 'Ohne Prüfung: mindestens 10 Fahrstunden im Schaltwagen und eine 15-minütige Testfahrt.', 'mit B', 'auto'),
            ('A1 · B196', '125er', 'Krafträder bis 125 cm³. B196 ab 25 und 5 Jahren Klasse B.', 'ab 16', 'moto'),
            ('A2 · A', 'Motorrad', 'A2 bis 35 kW, A2 Schlüsselzahl 80 ab 21 auf der A-Maschine.', 'ab 18', 'moto'),
            ('Mofa · AM', 'Roller', 'Bis 25 bzw. 45 km/h. Mindestalter 15.', 'ab 15', 'roller')], 'dk')
        + flotte('fahrzeuge', 'Damit fährst du', 'Mit neuester Technik <em>und Spaß zum Ziel.</em>', 'VW T-Roc mit Schaltgetriebe oder Ford Fiesta mit Automatik: du hast die Qual der Wahl.', [
            ('f-troc.jpg', 'VW T-Roc', 'Klasse B, Schaltgetriebe', '50% 60%'), ('f-fiesta.jpg', 'Ford Fiesta', 'Klasse B, Automatik', '50% 60%'),
            ('f-anh.jpg', 'Der Anhänger', 'Klasse BE', '50% 60%'), ('f-duke.jpg', 'KTM Duke', 'Klassen A1 und B196', '50% 60%'), ('f-a.jpg', 'Das A-Motorrad', 'Klasse A', '50% 60%')])
        + gallery('fahrschule', 'Die Fahrschule aus der Radewig', 'Hier ein <em>kleiner Einblick.</em>', [
            ('g1.jpg', '', '50% 50%'), ('g2.jpg', '', '50% 50%'), ('g3.jpg', '', '50% 50%'), ('g4.jpg', '', '50% 50%')], 'alt')
        + contact(s) + footer(s))

S = SITES['abgefahren'] = site(
    slug='einfach-abgefahren-herford', firma='einfach-abgefahren.de', web='einfach-abgefahren.de', fonts='newlife', du=True, runde=RUNDE,
    title='einfach-abgefahren.de – deine Fahrschule aus Herford', desc='einfach-abgefahren.de, die Fahrschule von Dennis Delic in Herford: B/BF17 mit Schaltung oder Automatik, BE, B96, A1, B196, A2 und A.',
    tel='0176 45839841', tel_i='+4917645839841', mail='info@einfach-abgefahren.de', adresse='Radewiger Str. 29, 32052 Herford', google=None,
    orte=['Herford'],
    logo='logo.png',
    cta='Kann’s losgehen?', nav=[('Über mich', 'ueber'), ('Klassen', 'klassen'), ('Fahrzeuge', 'fahrzeuge'), ('Fahrschule', 'fahrschule'), ('Kontakt', 'kontakt')],
    hours=[('Telefon', '0176 458 39 841'), ('E-Mail', 'info@einfach-abgefahren.de')],
    form_lbl='Führerschein', form_opts=['Klasse B / BF17 (Schaltung)', 'Klasse B / BF17 (Automatik)', 'BE / B96', 'Schaltkompetenz', 'A1 / B196', 'A2 / A', 'Mofa / AM', 'Ablauf und Preise erfragen'],
    form_h3='Schreib mir', form_p='Du möchtest mehr über die Fahrschule, den Ablauf und Preise erfahren? Gerne berate ich dich.', form_btn='Nachricht senden',
    kt_ey='Kontakt', kt_h2='Kann’s <em>losgehen?</em>', kt_p='Schreib mir gern eine Nachricht oder komm vorbei, Radewiger Str. 29 in Herford.',
    vars='--bg:#fbfaf4;--ink:#141414;--mute:#56544c;--p:#141414;--p-ink:#ffd400;--a:#ffd400;--a-ink:#141414;--dk:#141414;--s:#fff;--s2:#f4f0dc;--fh:"Archivo",system-ui,sans-serif;--fb:"Archivo",system-ui,sans-serif;--r:0px;--r2:4px;--br:0px;--mq-bg:#ffd400;--mq-ink:#141414;--hd-bg:rgba(20,20,20,.97);--hd-ink:#fff;--logo-h:44px;--ft-bg:#141414;--hx-r:0px;--hx-ar:5/4',
    css=BASE + '''
.hx{background:#141414;color:#fff;position:relative}.hx::after{content:"";position:absolute;left:0;right:0;bottom:0;height:14px;background:repeating-linear-gradient(135deg,#ffd400 0 18px,#141414 18px 36px)}
.hx .ey,.hx .sub{color:#eee}.hx h1{color:#fff;text-transform:uppercase;font-weight:900;font-style:italic}.hx h1 em{display:block;font-style:italic;color:#ffd400}.hx .btn-o{color:#fff;border-color:rgba(255,255,255,.5)}.hx .quick span{color:#ddd}
.hx .gl{border-left:6px solid #ffd400;border-radius:0 14px 0 0}.h2{text-transform:uppercase;font-weight:900;font-style:italic}.h2 em{font-style:italic;color:#c79f00}.dk .h2 em{color:#ffd400}
.hd{background:#141414!important}.hd .nav a,.hd .burger{color:#fff}.kl .k b{color:#ffd400}''')
S['bot'] = BOT('Radi', 'deine Radewig-Lotsin', 'einfach-abgefahren.de', S, ['B', 'BF17', 'BE', 'B96', 'A1', 'B196', 'A2', 'A', 'AM', 'Mofa'],
    {'schnell': 'Persönlich bei Dennis, ohne lange Wege in der Radewig.', 'ruhe': 'Seit 2010 Fahrlehrer, mit jeder Menge Spaß.', 'flex': 'Schaltung oder Automatik: du hast die Qual der Wahl.', 'angst': 'Dennis begleitet dich Schritt für Schritt zum Führerschein.'},
    qa=[('automatik|schalt', 'Du kannst im T-Roc mit Schaltung oder im Fiesta mit Automatik lernen. Mit Schaltkompetenz steigst du später ohne Prüfung auf Schaltung um.'), ('preis|kosten', 'Ablauf und Preise erklärt dir Dennis gerne persönlich. Schreib einfach eine Nachricht oder ruf an.'), ('motorrad|a2|b196', 'Motorrad lernst du auf der KTM (A1/B196) oder der A-Maschine. Dennis fährt selbst seit 2004 Motorrad.')],
    tour=[('#ueber', 'Das ist Dennis.'), ('#klassen', 'Alle Klassen.'), ('#fahrzeuge', 'Die Fahrzeuge.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'abgefahren/img/'
S['img'] = {'logo.png': (B + 'dd806b4a.png', 600, 'alphacrop'), 'h-troc.jpg': (B + 'f4ab7a73.jpg', 1500), 'u-dennis.jpg': (B + 'f0351ff3.jpg', 1400),
    'f-troc.jpg': (B + 'f4ab7a73.jpg', 1100), 'f-fiesta.jpg': (B + '3d41bb60.jpg', 1100), 'f-anh.jpg': (B + 'bb205528.jpg', 1100), 'f-duke.jpg': (B + '8d6902dd.jpg', 1100), 'f-a.jpg': (B + 'b11d7784.jpg', 1100),
    'g1.jpg': (B + '35797a35.jpg', 1400), 'g2.jpg': (B + '0f1fadab.jpg', 1100), 'g3.jpg': (B + 'd1d73875.jpg', 1100), 'g4.jpg': (B + 'b274d924.jpg', 1100), 'g5.jpg': (B + 'f44c4dfc.jpg', 1100)}
S['body'] = b_abgefahren
S['social'] = [('Instagram', 'https://www.instagram.com/einfach_abgefahren/')]

# ───────────── 4 · Fahrschule Drescher, Peine ─────────────
def b_drescher(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-tiguan.jpg', pos='50% 60%', quick=['auto', 'moto', 'roller', 'lkw'],
        ey='Fahrschule Drescher · Peine · Groß Bülten · Vöhrum · Edemissen',
        h1='Mit uns fährst du <em>immer gut.</em>',
        sub='10 Fahrlehrer, vier Filialen und Theorie an jedem Werktag: wer flexibel ist, kann bei uns bis zu 7 Unterrichte in der Woche besuchen. Mit Intensivkursen kommst du ganz schnell zum eigenen Führerschein.',
        g1=('10', 'Fahrlehrer'), g2=('4', 'Filialen')))
        + '<section class="sec"><div class="w">' + numbers([('10', 'Fahrlehrer im Team'), ('4', 'Filialen im Landkreis Peine'), ('bis 7', 'Unterrichte pro Woche'), ('Täglich', 'Theorie Montag bis Freitag')]) + '</div></section>'
        + klassen('klassen', 'Alle Fahrerlaubnisklassen', 'Unsere Fahrlehrer schulen dich <em>in allen Klassen.</em>', 'Tipp auf eine Klasse, dann prüft Dresi mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Im VW Tiguan, Golf VII oder Golf GTD. Alle Nichtraucher-Fahrzeuge.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Für Gespanne bis 3,5 t.', 'ab 17', 'anh'),
            ('A1 · A2 · A', 'Motorrad', 'KTM Duke 125, Honda CB 500, CB 650 F oder Rebel.', 'ab 16', 'moto'),
            ('AM', 'Roller', 'Vespa Retro 125 oder Peugeot Speedfight.', 'ab 15', 'roller'),
            ('C · CE', 'Lkw', 'Plus Berufskraftfahrerqualifikation nach BKrFQG.', 'ab 18', 'lkw')], 'dk')
        + promo('intensiv', 'p-laden.jpg', 'Intensivkurse', 'Ganz schnell <em>zum eigenen Führerschein.</em>',
                'Durch unser bunt gemischtes Team von 10 Fahrlehrern bieten wir jeden Tag Unterricht an. Der Lernerfolg ist garantiert, denn wir gehen individuell auf dich und deine Wünsche ein und passen das Fahrtraining deinen Bedürfnissen an.',
                ['Theorie Montag bis Freitag, in vier Filialen', 'Online-Unterricht und Lern-App „Fahren Lernen Max“', 'Unverbindliches Beratungsgespräch in jeder Filiale'], 'Beratung vereinbaren')
        + flotte('fahrzeuge', 'Der Fuhrpark', 'Tiguan, Golf, <em>Rebel …</em>', 'Unsere Fahrzeuge sind modern, bieten allen Komfort und lassen keine Wünsche offen.', [
            ('f-tiguan.jpg', 'VW Tiguan', 'Klasse B', '50% 60%'), ('f-golf.jpg', 'VW Golf VII', 'Klasse B', '50% 60%'), ('f-gtd.jpg', 'VW Golf GTD', 'Klasse B', '50% 60%'),
            ('f-duke.jpg', 'KTM Duke 125', 'Klasse A1', '50% 60%'), ('f-cb650.jpg', 'Honda CB 650 F', 'Klasse A', '50% 60%'), ('f-rebel.jpg', 'Honda Rebel', 'Motorrad', '50% 60%'),
            ('f-vespa.jpg', 'Vespa Retro 125', 'Roller', '50% 60%'), ('f-speed.jpg', 'Peugeot Speedfight', 'Klasse AM', '50% 60%')], cut=True)
        + svc('mehr', 'Und weiter', 'Auch nach <em>dem Führerschein.</em>', 'Wir begleiten dich auch, wenn es um Punkte, Probezeit oder den Beruf geht.', [
            ('Punkteabbau (FES)', 'Fahreignungsseminar zum Abbau von Punkten in Flensburg.'),
            ('Führerschein auf Probe (ASF)', 'Aufbauseminar für Fahranfänger, die nachgeschult werden müssen.'),
            ('Berufskraftfahrer (BKrFQG)', 'Qualifikation und Weiterbildung für Lkw-Fahrer.'),
            ('Prüfungen in Peine', 'Theorie- und Praxisprüfungen seit 08.12.2025 beim TÜV, Daimlerstraße 1.')], 'alt')
        + standorte('standorte', 'Vier Filialen', 'Einmal <em>um Peine herum.</em>', 'Komm einfach zu einem unverbindlichen Beratungsgespräch in einer unserer Filialen vorbei.', [
            ('Peine', 'Echternstraße 15, 31224 Peine · 05171 16983', 'Mo – Do 15:00 – 18:00 Uhr', 'Echternstraße 15, 31224 Peine'),
            ('Vöhrum', 'Herrenfeldstraße 34, 31228 Peine · 05171 9075282', 'Sprechzeiten laut Aushang', 'Herrenfeldstraße 34, 31228 Peine'),
            ('Edemissen', 'Peiner Straße 23, 31234 Edemissen · 05176 2099079', 'Sprechzeiten laut Aushang', 'Peiner Straße 23, 31234 Edemissen'),
            ('Groß Bülten', 'Sandstraße 1, 31241 Ilsede', 'Sprechzeiten laut Aushang', 'Sandstraße 1, 31241 Ilsede')])
        + contact(s) + footer(s))

S = SITES['drescher'] = site(
    slug='fahrschule-drescher-peine', firma='Fahrschule Drescher', web='fahrschule-drescher.de', fonts='r31no', du=True, runde=RUNDE,
    title='Fahrschule Drescher – Peine, Vöhrum, Edemissen, Groß Bülten', desc='Fahrschule Drescher im Landkreis Peine: 10 Fahrlehrer, vier Filialen, Theorie Montag bis Freitag, Intensivkurse, alle Klassen, FES, ASF und BKF.',
    tel='05171 16983', tel_i='+49517116983', mail='info@fahrschule-drescher.de', adresse='Echternstraße 15, 31224 Peine', google=None,
    orte=['Peine', 'Vöhrum', 'Edemissen', 'Ilsede'],
    logo='logo.png',
    cta='Jetzt anmelden', nav=[('Klassen', 'klassen'), ('Intensiv', 'intensiv'), ('Fuhrpark', 'fahrzeuge'), ('Filialen', 'standorte'), ('Kontakt', 'kontakt')],
    hours=[('Peine', 'Mo – Do 15:00 – 18:00'), ('Büro', 'persönlich, telefonisch, per Mail')],
    form_lbl='Führerschein', form_opts=['Klasse B / BF17', 'Intensivkurs', 'Anhänger · BE', 'Motorrad · A1 / A2 / A', 'Roller · AM', 'Lkw · C / CE', 'Punkteabbau (FES)', 'Aufbauseminar (ASF)', 'BKF-Weiterbildung'], form_orte=['Peine', 'Vöhrum', 'Edemissen', 'Groß Bülten'],
    form_h3='Jetzt anmelden', form_p='Schick uns deine Daten. Unser Büro-Team meldet sich und beantwortet deine Fragen.', form_btn='Anfrage abschicken',
    kt_ey='Kontakt', kt_h2='Echternstraße 15, <em>Peine.</em>', kt_p='Unser Büro-Team ist an fünf Tagen die Woche persönlich, telefonisch und per Mail für deine Fragen da. Inhaber: Thomas Viebranz.',
    vars='--bg:#fbf8f7;--ink:#1a1314;--mute:#5d5557;--p:#d6001c;--p-ink:#fff;--a:#d6001c;--a-ink:#fff;--dk:#1a1314;--s:#fff;--s2:#f4ebe9;--fh:"Oswald",system-ui,sans-serif;--fb:"Source Sans 3",system-ui,sans-serif;--r:0px;--r2:3px;--br:0px;--mq-bg:#d6001c;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#1a1314;--logo-h:46px;--ft-bg:#1a1314;--hx-r:0px;--hx-ar:16/10',
    css=BASE + '''
.hx{background:linear-gradient(180deg,#fff 0,#fff 70%,#f4ebe9 70%);position:relative}.hx h1,.h2{text-transform:uppercase;font-weight:600}.hx h1 em,.h2 em{font-style:normal;color:#d6001c}.dk .h2 em{color:#ff6b7b}
.hx .pic{border:6px solid #d6001c;box-shadow:14px 14px 0 #1a1314}.hx .gl{border-left:5px solid #d6001c;border-radius:0 14px 0 0}.kl .k b{color:#ff6b7b}
.ft .logo img,.ft img{background:#fff;padding:4px 8px;border-radius:3px}''')
S['bot'] = BOT('Dresi', 'deine Drescher-Lotsin', 'der Fahrschule Drescher', S, ['B', 'BF17', 'BE', 'A1', 'A2', 'A', 'AM', 'C', 'CE'],
    {'schnell': 'Mit Intensivkursen kommst du ganz schnell zum eigenen Führerschein.', 'ruhe': 'Wir gehen individuell auf dich ein und passen das Fahrtraining an.', 'flex': 'Bis zu 7 Unterrichte pro Woche in vier Filialen.', 'angst': 'Bunt gemischtes Team aus 10 Fahrlehrern, da passt jemand zu dir.'},
    qa=[('theorie|unterricht', 'Theorie gibt es Montag bis Freitag täglich, in vier Filialen. Wer flexibel ist, schafft bis zu 7 Unterrichte pro Woche.'), ('punkte|fes|asf|probe', 'Wir bieten Punkteabbau (FES) und Aufbauseminare für Fahranfänger (ASF) an.'), ('prüfung|tüv', 'Die Prüfungen finden seit 08.12.2025 beim TÜV in Peine statt, Daimlerstraße 1.')],
    tour=[('#klassen', 'Alle Klassen.'), ('#intensiv', 'Intensivkurse.'), ('#standorte', 'Unsere vier Filialen.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'drescher/img/'
S['img'] = {'logo.png': (B + '3e225b98.png', 0, 'alphacrop'), 'h-tiguan.jpg': (B + 'c3a18234.jpg', 0), 'p-laden.jpg': (B + '3a07657f.jpg', 0),
    'f-tiguan.jpg': (B + '65a4167f.jpg', 0), 'f-golf.jpg': (B + 'b883a5b1.jpg', 0), 'f-gtd.jpg': (B + '1085d46e.jpg', 0), 'f-duke.jpg': (B + 'b9125b98.jpg', 0),
    'f-cb650.jpg': (B + '2be19394.jpg', 0), 'f-rebel.jpg': (B + '7e5e19b2.jpg', 0), 'f-vespa.jpg': (B + 'b8a73fc6.jpg', 0), 'f-speed.jpg': (B + '4fd7a648.jpg', 0)}
S['body'] = b_drescher
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschule.drescher/')]

# ───────────── 5 · Fahrschule Leier, Höxter ─────────────
def b_leier(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-x1.jpg', pos='50% 60%', quick=['auto', 'moto', 'anh'],
        ey='Fahrschule Leier · Höxter · seit 1992',
        h1='Seit 1992 machen wir <em>junge Leute mobil.</em>',
        sub='Auto und Motorrad fahren lernen, mit Spaß und Freude und fairen Fahrlehrern. Damit du einen stabilen und sicheren Start ins Verkehrsleben bekommst, denn der Führerschein ist ein großes Stück Freiheit.',
        g1=('Mo &amp; Mi', 'Theorie 19:00 – 20:30'), g2=('B197', 'im BMW X1 Automatik')))
        + video('film', 'Unser Film', 'Einmal <em>übers Land.</em>', 'Fahrschule Leier von oben: Felder, Windräder und Landstraßen rund um Höxter.', 'film.mp4', 'film.jpg', 'dk')
        + klassen('klassen', 'Diese Klassen bilden wir aus', 'Auto, Anhänger, <em>Motorrad.</em>', 'Tipp auf eine Klasse, dann prüft Lea mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Im BMW 118d mit Schaltgetriebe. Begleitet schon ab 17.', 'ab 17', 'auto'),
            ('B197', 'Automatik', 'Im BMW X1 Automatik, mit B197 ohne Automatikbeschränkung.', 'ab 17', 'auto'),
            ('BE · B96', 'Anhänger', 'Gespanne mit Anhänger.', 'ab 18', 'anh'),
            ('A1 · B196', '125er', 'Auf der Honda CB 125 R.', 'ab 16', 'moto'),
            ('A2 · A', 'Motorrad', 'Neu seit März 2025: BMW F 800 GS in Triple Black. A mit Schlüsselzahl 80 schon ab 21.', 'ab 18', 'moto')], '')
        + promo('b197', 'p-x1.jpg', 'B197', 'Automatik prüfen, <em>Schaltwagen fahren.</em>',
                'Du kannst deine Autoführerscheinprüfung auf einem Fahrzeug mit Automatikgetriebe machen, ohne eine Automatikbeschränkung zu bekommen. Seit Juli 2024 im Einsatz: ein BMW X1 18d sDrive in Alpinweiß.',
                ['Prüfung im BMW X1 mit Automatik', 'Schaltstunden im BMW 118d', 'Unverbindliches persönliches Gespräch vorab'], 'Jetzt informieren')
        + story('ueber', 'Das Team', 'Zwei Generationen, <em>eine Fahrschule.</em>', [
            'Dieter Leier ist seit 1968 Fahrlehrer aller Klassen und eröffnete 1992 seine Fahrschule in Höxter. Im April 2019 übergab er die Fahrschule an die nächste Generation.',
            'Stefan Leier ist seit 1997 Fahrlehrer für die Klassen B und A und seit 2019 Inhaber. Mein Ziel ist es, dass alle unsere Fahrschüler einen stabilen und sicheren Start ins Verkehrsleben bekommen.'],
            'u-team.jpg', cap='Stefan und Dieter Leier', tl=[('1968', 'Dieter wird Fahrlehrer'), ('1992', 'Eröffnung in Höxter'), ('2019', 'Stefan übernimmt')], rev=True, cls='alt')
        + flotte('fahrzeuge', 'Unsere Fahrzeuge', 'BMW <em>auf ganzer Linie.</em>', 'Pkw, Motorräder und Anhänger für deine Ausbildung.', [
            ('f-x1.jpg', 'BMW X1 18d', 'Klasse B Automatik und B197', '50% 60%'), ('f-118.jpg', 'BMW 118d in Misanoblau', 'Klasse B, Schaltgetriebe', '50% 60%'),
            ('f-gs.jpg', 'BMW F 800 GS', 'Klasse A', '50% 60%'), ('f-cb.jpg', 'Honda CB 125 R', 'Klasse A1', '50% 60%'), ('f-anh.jpg', 'Fahrschul-Anhänger', 'Klasse BE', '50% 60%')], 'dk')
        + faq('Häufige Fragen', 'Du hast <em>eine Frage?</em>', [
            ('Wann darf ich mit der Ausbildung beginnen?', 'Sechs Monate vor Erreichen des für die Klasse benötigten Mindestalters.'),
            ('Kann ich mich anmelden, bevor ich alle Unterlagen habe?', 'Klar! Die Unterlagen sollten aber zeitnah abgegeben werden, damit die Bearbeitung bei der Führerscheinstelle parallel laufen kann.'),
            ('Was braucht meine Begleitperson für BF17?', 'Mindestens 30 Jahre alt, mindestens 5 Jahre Führerschein Klasse B und höchstens einen Punkt in Flensburg.'),
            ('Bietet ihr Aufbauseminare für Fahranfänger (ASF) an?', 'Ja, Stefan Leier hat seit 2012 die Seminarerlaubnis für ASF-Seminare.')], '', 'fragen')
        + contact(s) + footer(s))

S = SITES['leier'] = site(
    slug='fahrschule-leier-hoexter', firma='Fahrschule Leier', web='fahrschule-leier.de', fonts='r36al', du=True, runde=RUNDE,
    title='Fahrschule Leier – Höxter, seit 1992', desc='Fahrschule Leier in Höxter, Inhaber Stefan Leier: Klasse B, B Automatik, B197, BE, B96, A1, B196, A2 und A. Theorie Mo und Mi, seit 1992.',
    tel='0172 5250740', tel_i='+491725250740', mail='fahrschuleleier@gmail.com', adresse='Westerbachstraße 52, 37671 Höxter', google=None,
    orte=['Höxter'],
    logo='logo.png',
    cta='Jetzt anmelden', nav=[('Film', 'film'), ('Klassen', 'klassen'), ('Team', 'ueber'), ('Fahrzeuge', 'fahrzeuge'), ('Kontakt', 'kontakt')],
    hours=[('Info &amp; Anmeldung', 'Mo &amp; Mi 18:15 – 19:00'), ('Theorie', 'Mo &amp; Mi 19:00 – 20:30')],
    form_lbl='Führerschein', form_opts=['Klasse B / BF17', 'B Automatik / B197', 'BE / B96', 'A1 / B196', 'A2 / A', 'A mit Schlüsselzahl 80', 'ASF-Seminar'],
    form_h3='Jetzt anmelden', form_p='Schick uns deine Daten. Wir melden uns, oder komm zu einem unverbindlichen Gespräch vorbei.', form_btn='Anfrage abschicken',
    kt_ey='Kontakt', kt_h2='Westerbachstraße 52, <em>Höxter.</em>', kt_p='Du fühlst dich angesprochen? Ruf an, schreib uns oder komm montags oder mittwochs ab 18:15 Uhr vorbei. Wir freuen uns auf dich!',
    vars='--bg:#f4f8fb;--ink:#0f1c28;--mute:#4e5d6c;--p:#0a8fd0;--p-ink:#fff;--a:#0a8fd0;--a-ink:#fff;--dk:#0d1a26;--s:#fff;--s2:#e3eef6;--fh:"Rajdhani",system-ui,sans-serif;--fb:"Inter",system-ui,sans-serif;--r:2px;--r2:6px;--br:2px;--mq-bg:#0d1a26;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#0f1c28;--logo-h:54px;--ft-bg:#0d1a26;--hx-r:4px;--hx-ar:4/3',
    css=BASE + '''
.hx{background:linear-gradient(115deg,#fff 0 55%,#e3eef6 55%);position:relative}.hx h1,.h2{text-transform:uppercase;font-weight:700}.hx h1 em,.h2 em{font-style:normal;color:#0a8fd0}.dk .h2 em{color:#58c3f5}
.hx .pic{box-shadow:0 30px 70px rgba(10,80,140,.25)}.hx .gl{border-left:5px solid #0a8fd0;border-radius:0 14px 0 0}.kl .k b{color:#0a8fd0}.ft .logo img,.ft img{background:#fff;padding:4px 8px;border-radius:3px}''')
S['bot'] = BOT('Lea', 'deine Leier-Lotsin', 'der Fahrschule Leier', S, ['B', 'BF17', 'B197', 'BE', 'B96', 'A1', 'B196', 'A2', 'A'],
    {'schnell': 'Theorie zweimal pro Woche, montags und mittwochs.', 'ruhe': 'Freundliche und faire Fahrlehrer, seit 1992 in Höxter.', 'flex': 'Fahrstunden sind nach Absprache auch schon vor der Theorieprüfung möglich.', 'angst': 'Fachgerechte und individuelle Ausbildung, mit viel Spaß beim Fahren.'},
    qa=[('automatik|b197', 'Mit B197 machst du die Prüfung im BMW X1 Automatik und bekommst keine Automatikbeschränkung.'), ('schlüsselzahl|80|21', 'Mit Schlüsselzahl 80 kannst du schon mit 21 den großen Motorradführerschein machen.'), ('theorie', 'Theorie ist montags und mittwochs von 19:00 bis 20:30 Uhr, Info und Anmeldung ab 18:15 Uhr.')],
    tour=[('#film', 'Unser Film.'), ('#klassen', 'Die Klassen.'), ('#ueber', 'Zwei Generationen Leier.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
B = 'leier/img/'
S['img'] = {'logo.png': (B + '12c7f1ed.jpg', 600, 'trimalpha'), 'h-x1.jpg': (B + '03b6afda.jpg', 1500), 'film.mp4': ('/home/claude/r44raw/leier/film-s.mp4', 0), 'film.jpg': ('/home/claude/r44raw/leier/poster11.jpg', 0),
    'p-x1.jpg': (B + 'edb49395.jpg', 1300), 'u-team.jpg': (B + '525d914e.jpg', 1400),
    'f-x1.jpg': (B + '2d19e4ca.jpg', 0), 'f-118.jpg': (B + '4ec02602.jpg', 1100), 'f-gs.jpg': (B + 'cdd0ee35.jpg', 1100), 'f-cb.jpg': (B + 'b0cbdb34.jpg', 1100), 'f-anh.jpg': (B + '593038d2.jpg', 0)}
S['body'] = b_leier
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschuleleier/')]
