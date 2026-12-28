"""Akquise-Agent 21.12.2026 (Montag, Fahrschulen): 5 Fahrschulen in NRW/Niedersachsen mit aktivem Instagram und veralteter Website.
Texte, Leistungen, Bilder und Videos stammen von den Originalseiten. Keine erfundenen Preise, Zahlen oder Stimmen.
Google-Sterne werden nicht gezeigt (nicht geprüft). Namen unter Teamfotos nur, wo Reihenfolge und Personenzahl auf der Originalseite eindeutig sind."""
from common import *
from sites_a import BASE, mini_team, standorte
SITES = {}
RUNDE = 'Akquise DM 21.12.2026'

def I(key, stem): return f'{key}/img/{stem}'

# ───────────── 1 · Fahrschule Zarzetzki, Bottrop ─────────────
def b_zz(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-ateca.jpg', pos='50% 70%', quick=['auto', 'anh', 'moto', 'roller'],
        ey='Fahrschule Zarzetzki · Kirchhellener Straße 60 · Bottrop',
        h1='Wir bringen dich <em>in Fahrt!</em>',
        sub='Langjährige Fahrschule in Bottrop mit zwei Unterrichtsräumen, Smartboard, Fahrsimulator und einer App für alles. Ausbildung in allen Pkw- und Zweiradklassen, Schaltwagen und Automatik.',
        g1=('Seit 1987', 'Fahrschule in Bottrop'), g2=('Simulator', 'Landstraße &amp; Autobahn üben')))
        + marquee(['B · BF17', 'B Automatik', 'B197', 'B96', 'BE', 'A1 · A2 · A', 'AM', 'Simulator', 'DriversCam', 'ASF · FES', 'Auffrischungsstunden'], 'hm')
        + promo('profi', 'p-sim.jpg', 'Professionell-Paket', 'Wann wird der Führerschein <em>günstiger?</em>',
                'Wenn du Bock hast, motiviert bist und am Ball bleibst. Wenn du App, Simulator und Präsenzunterricht intensiv nutzt. Und wenn du so gut vorbereitet bist, dass du Theorie und Praxis auf Anhieb bestehst. Genau dafür gibt es unser Professionell-Paket.',
                ['Rund-um-Betreuung von der Anmeldung bis zur bestandenen Prüfung', 'Ein Fahrlehrer von Anfang bis Ende, den du selbst wählst', 'Simulator, App und DriversCam für dein Prüfgebiet inklusive'], 'Jetzt anmelden')
        + klassen('klassen', 'Fahrerlaubnisklassen', 'Auto, Anhänger <em>oder Zweirad.</em>', 'Tipp auf eine Klasse, dann prüft Zack mit dir in 30 Sekunden, ob sie passt.', [
            ('B · BF17', 'Auto', 'Schaltwagen oder Automatik? Bei uns natürlich beides. Mit 17 im Begleiteten Fahren.', 'ab 17', 'auto'),
            ('B197', 'Automatik + Schalten', 'Prüfung im Automatikwagen, danach darfst du Automatik und Schaltwagen fahren.', 'ab 17', 'auto'),
            ('B96', 'Mittlerer Anhänger', 'Zugfahrzeug B mit Anhänger über 750 kg, Kombination bis 4.250 kg.', 'ab 17', 'anh'),
            ('BE', 'Großer Anhänger', 'Mit dem T-Cross und unseren Anhängern.', 'ab 17', 'anh'),
            ('A1 · A2 · A', 'Motorrad', 'Zweiradausbildung, auch von Motorrad zu Motorrad.', 'Zweirad', 'moto'),
            ('AM', 'Roller', 'Mit dem Roller sicher in den Straßenverkehr.', 'Zweirad', 'roller')], 'dk')
        + eltern('simulator', 'u-sim.jpg', 'Dein Fahrsimulator', 'Erst üben, <em>dann losfahren.</em>',
                 'Anfahren, Schalten, Kuppeln: Allein der Gedanke macht dich nervös? Am Simulator übst du alles so lange, bis du es sicher kannst, ohne dass jemand hupt, wenn du den Motor abwürgst. Neu: schwierige Situationen auf der Landstraße, zum Beispiel Überholen, und in zwei Lektionen das Auf- und Abfahren auf der Autobahn.',
                 ['Termine selbst über die App Fahren Lernen Max buchen', 'Simulatorstunde in der Regel günstiger als eine Fahrstunde im Auto', 'Gefahrlos üben, ohne Druck, in sicherer Umgebung'], 'Simulator ausprobieren', 'alt', rev=True)
        + flotte('fahrzeuge', 'Deine Fahrzeuge', 'Für jede Klasse <em>das richtige Fahrzeug.</em>', 'Egal ob Motorrad, Roller, Pkw oder Anhänger, Schaltwagen oder Automatik.', [
            ('f-ateca.jpg', 'Seat Ateca', 'Unser neues Zugpferd im Stall', '50% 70%'), ('f-tcross.jpg', 'VW T-Cross', 'Automatik- und Anhänger-Ausbildung', '50% 65%'),
            ('f-golf.jpg', 'VW Golf 8', 'Schaltwagen oder Automatik', '50% 70%'), ('f-anh.jpg', 'Unsere Anhänger', 'Für BE und B96', '50% 60%'),
            ('f-roller.jpg', 'Roller', 'Klasse AM', '50% 60%'), ('f-moto1.jpg', 'Motorrad', 'Klassen A1, A2 und A', '50% 70%'),
            ('f-moto2.jpg', 'Motorrad', 'Zweiradausbildung', '50% 70%'), ('f-moto3.jpg', 'Motorrad', 'Zweiradausbildung', '50% 60%')], 'dk')
        + mini_team('team', 'Dein Team', 'Emphatisch, sympathisch <em>und kompetent.</em>', 'Deinen Fahrlehrer lernst du schon im Theorieunterricht kennen und entscheidest selbst, mit wem du fährst.', [
            ('t1.jpg', 'Reinhardt Wolkenstein', 'Inhaber · Fahrlehrer A und B · Seminarleiter FES und ASF', '50% 30%'),
            ('t2.jpg', 'Michael „MiWi“ Wilder', 'Fahrlehrer A und B · Seminarleiter ASF', '50% 30%'),
            ('t3.jpg', 'Pia Tochtrup', 'Fahrlehrerin B', '50% 30%'), ('t4.jpg', 'Anna Raab', 'Fahrlehrerin B', '50% 30%'),
            ('t5.jpg', 'Christoph Zachrau', 'Fahrlehrer B', '50% 30%'),
            ('t6.jpg', 'Marlies Wessendorf', 'Büro · Beratung und Service', '50% 30%'), ('t7.jpg', 'Daniela Brum', 'Büro · Beratung und Service', '50% 30%')])
        + story('geschichte', 'Deine Fahrschule', 'Von 1987 <em>bis heute.</em>', [
            'Gegründet von Wolfgang Zarzetzki im Dezember 1987, übernommen von Reinhardt Wolkenstein im November 1994. Seit 2016 sind wir an der Kirchhellener Straße 60: zwei Schulungsräume, ein separates Büro und viel Platz für neue Ideen.',
            'Wir sind auch Ausbildungsfahrschule für angehende Fahrlehrerinnen und Fahrlehrer. Du interessierst dich für den Beruf? Komm vorbei, wir geben dir einen Einblick.'],
            'u-raum.jpg', cap='Unterricht mit Smartboard in Bottrop', tl=[('1987', 'Gründung durch Wolfgang Zarzetzki'), ('1994', 'Übernahme durch Reinhardt Wolkenstein'), ('2016', 'Neuer Standort Kirchhellener Str. 60')], cls='alt')
        + svc('mehr', 'Mehr als der Führerschein', 'Wir begleiten dich <em>auch danach.</em>', 'Seminare, Trainings und Auffrischung, auch in deinem eigenen Fahrzeug.', [
            ('Aufbauseminar (ASF)', 'Für Fahranfänger, die in der Probezeit auffällig geworden sind.'),
            ('Fahreignungsseminar (FES)', 'Für „Punktesünder“: Fahrverhalten dauerhaft verbessern.'),
            ('Park- &amp; Anhängertraining', 'Rangieren und Einparken üben, bis es sitzt.'),
            ('Umweltschonend fahren', 'Fahr- und Verhaltenstipps, wir begleiten dich im eigenen Fahrzeug.'),
            ('Auffrischungsstunden', 'Lange nicht gefahren? Die Autobahn macht dir Angst? Wir bringen dich sicher zurück auf die Straße.'),
            ('Die Reform', 'Bis neue Regeln greifen, frühestens ab 01.07.2027, gilt das Bekannte. Warten lohnt sich nicht, wir informieren euch.')])
        + contact(s) + footer(s))

S = SITES['zz'] = site(
    slug='fahrschule-zarzetzki-bottrop', firma='Fahrschule Zarzetzki', web='fahrschule-zz.com', fonts='r11sprenkel', du=True, runde=RUNDE,
    title='Fahrschule Zarzetzki in Bottrop – Wir bringen dich in Fahrt', desc='Fahrschule Zarzetzki in Bottrop seit 1987: Klasse B, B197, BE, B96, Motorrad und Roller, Fahrsimulator, App und Seminare ASF und FES.',
    tel='02041 20279', tel_i='+49204120279', mail='', adresse='Kirchhellener Str. 60, 46236 Bottrop', google=None,
    orte=['Bottrop', 'Bottrop-Kirchhellen', 'Gladbeck'], branche='Fahrschule',
    logo_txt='Fahrschule <span style="color:var(--a)">Zarzetzki</span>',
    cta='Jetzt anmelden', nav=[('Paket', 'profi'), ('Klassen', 'klassen'), ('Simulator', 'simulator'), ('Fahrzeuge', 'fahrzeuge'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Büro Mo – Fr', '16:00 – 18:30'), ('Büro Di – Do', '11:00 – 14:00'), ('Theorie Mo – Do', '18:30 – 20:00')],
    form_lbl='Führerschein', form_opts=['Klasse B / BF17', 'B Automatik', 'B197', 'B96 / BE', 'Motorrad A1 / A2 / A', 'Roller AM', 'Simulator-Stunde', 'ASF / FES', 'Auffrischungsstunden'],
    form_h3='Online anmelden', form_p='Schick uns deine Daten. Wir melden uns und beraten dich zu deinem Führerschein.', form_btn='Anmeldung abschicken',
    kt_ey='Kontakt', kt_h2='Komm vorbei <em>oder ruf an.</em>', kt_p='Beratung, Anmeldung, Theorietraining und Fahrsimulator: Unser Büro an der Kirchhellener Straße ist für dich da.',
    vars='--bg:#f4f7fc;--ink:#0b1830;--mute:#4f5d75;--p:#1c4da1;--p-ink:#fff;--a:#2f7de1;--a-ink:#fff;--dk:#0a1a3a;--s:#fff;--s2:#e3ebf7;--fh:"Barlow Condensed",system-ui,sans-serif;--fb:"Barlow",system-ui,sans-serif;--r:0px;--r2:4px;--br:0px;--mq-bg:#1c4da1;--mq-ink:#fff;--hd-bg:rgba(10,26,58,.97);--hd-ink:#fff;--logo-h:44px;--ft-bg:#0a1a3a;--hx-r:0px;--hx-ar:4/5',
    css=BASE + '''
.lt-logo{font:800 26px/1 var(--fh);text-transform:uppercase;letter-spacing:.02em;color:#fff}
.hx{background:linear-gradient(135deg,#0a1a3a 0%,#1c4da1 100%);color:#fff}.hx h1,.hx .sub,.hx .ey{color:#fff}.hx .sub{opacity:.88}.hx h1{text-transform:uppercase;font-weight:800}.hx h1 em{font-style:italic;color:#7fb4ff}
.hx .pic{clip-path:polygon(8% 0,100% 0,100% 100%,0 100%)}.hx .gl{border-radius:0 16px 0 0;border-left:5px solid #2f7de1}.hx .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}
.h2{text-transform:uppercase;font-weight:800}.h2 em{font-style:italic;color:var(--a)}.dk .h2 em{color:#7fb4ff}
.mt img{border-radius:18px 0 18px 0}.sv .row div{border-top:5px solid var(--a)}''')
S['bot'] = BOT('Zack', 'dein ZZ-Lotse', 'der Fahrschule Zarzetzki', S, ['AM', 'A1', 'A2', 'A', 'B', 'B197', 'B96', 'BE'],
    {'schnell': 'Simulator und App bereiten dich so vor, dass der Einstieg leicht fällt.', 'ruhe': 'Am Simulator übst du in Ruhe, ohne Druck.', 'flex': 'Theorie Montag bis Donnerstag, 18:30 bis 20:00 Uhr.', 'angst': 'Ein Fahrlehrer von Anfang bis Ende schafft Vertrauen.'},
    qa=[('simulator|sim', 'Am Simulator übst du Fahrzeugbedienung, Abbiegen, Vorfahrt, Landstraße und Autobahn. Termine buchst du selbst über die App Fahren Lernen Max.'), ('theorie', 'Theorie für Klasse B: Montag bis Donnerstag 18:30 bis 20:00 Uhr. Zusatzunterricht Klasse A im Blockunterricht auf Anfrage.'), ('reform', 'Bis die Reform in Kraft tritt, frühestens ab 01.07.2027, gelten die bekannten Regeln. Warten lohnt sich nicht.')],
    tour=[('#profi', 'Unser Professionell-Paket.'), ('#klassen', 'Alle Klassen.'), ('#simulator', 'Der Fahrsimulator.'), ('#kontakt', 'Hier meldest du dich an.')], du=True)
Z = 'zz'
S['img'] = {'h-ateca.jpg': (I(Z, '96ab0f8f'), 1000), 'p-sim.jpg': (I(Z, 'ec5b20bd'), 0), 'u-sim.jpg': (I(Z, '6fabe5a1'), 0), 'u-raum.jpg': (I(Z, '3153c84d'), 1500),
    'f-ateca.jpg': (I(Z, '96ab0f8f'), 900), 'f-tcross.jpg': (I(Z, '8c48a03d'), 1100), 'f-golf.jpg': (I(Z, '39219f0f'), 1100), 'f-anh.jpg': (I(Z, 'dcb1b8ad'), 1100),
    'f-roller.jpg': (I(Z, '3b3245fc'), 1100), 'f-moto1.jpg': (I(Z, 'b385ddf1'), 1100), 'f-moto2.jpg': (I(Z, '26111817'), 1100), 'f-moto3.jpg': (I(Z, '431abc9a'), 1100),
    't1.jpg': (I(Z, '4c22ba4e'), 0, (0, 0, 1, .78)), 't2.jpg': (I(Z, '947c9bc3'), 0, (0, 0, 1, .78)), 't3.jpg': (I(Z, 'f7759aba'), 0, (0, 0, 1, .78)), 't4.jpg': (I(Z, '74415af1'), 0, (0, 0, 1, .78)),
    't5.jpg': (I(Z, 'a74da7b7'), 0, (0, 0, 1, .78)), 't6.jpg': (I(Z, '542690c7'), 0, (0, 0, 1, .78)), 't7.jpg': (I(Z, '12ccbb1c'), 0, (0, 0, 1, .78))}
S['body'] = b_zz
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschulezarzetzki/')]

# ───────────── 2 · Fahrschule Neumann, Lüneburg ─────────────
def b_neumann(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-laden.jpg', pos='50% 55%', quick=['auto', 'anh', 'moto'],
        ey='Fahrschule Neumann · Bei der St. Lambertikirche 8 · Lüneburg',
        h1='Steigere deine Fahrkompetenz <em>und bestehe!</em>',
        sub='Dein erfahrener Partner für professionelle Fahrausbildung im Herzen von Lüneburg. Wir begleiten dich individuell und kompetent zu deinem Führerschein, mit über 16 Jahren Berufserfahrung.',
        g1=('A bis BE', 'Auto, Anhänger, Motorrad'), g2=('ASF · FES', 'Seminare')))
        + marquee(['B', 'B197', 'B78', 'BE', 'A1', 'A2', 'A', 'AM', 'ASF', 'FES', 'Theorie in Lüneburg'], 'hm')
        + klassen('klassen', 'Unsere Ausbildungen', 'Welcher Führerschein <em>passt zu dir?</em>', 'Tipp auf eine Klasse, dann prüft Lambert mit dir in 30 Sekunden, ob sie passt.', [
            ('B · B197 · B78', 'Pkw', 'Kraftfahrzeuge bis 3.500 kg und acht Sitzplätzen, auch mit Anhänger bis 750 kg. Mit B197 Prüfung auf Automatik.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Zugfahrzeug der Klasse B mit Anhänger über 750 kg bis 3.500 kg.', 'ab 18', 'anh'),
            ('A1', 'Leichtkraftrad', 'Bis 125 cm³ und 11 kW.', 'ab 16', 'moto'),
            ('A2', 'Motorrad', 'Bis 35 kW.', 'ab 18', 'moto'),
            ('A', 'Motorrad', 'Krafträder ohne Leistungsbeschränkung.', 'ab 24', 'moto')], 'dk')
        + story('raeume', 'Fahrschule Neumann', 'Hell, modern <em>und mitten in Lüneburg.</em>', [
            'Wir sitzen Bei der St. Lambertikirche 8 im Herzen von Lüneburg. Unsere Räume sind hell und modern eingerichtet, hier findet auch der Theorieunterricht statt.',
            'Unser Team von erfahrenen Fahrlehrerinnen und Fahrlehrern arbeitet eng mit dir zusammen, um deine Bedürfnisse zu verstehen und maßgeschneiderte Unterrichtspläne anzubieten. Maßgeschneiderte Fahrstunden und Theorieunterricht bereiten dich optimal auf die Prüfungen vor.'],
            'u-raum.jpg', cap='Theorieraum der Fahrschule Neumann', tl=[('Praxis', 'Fahrstunden, die deine Fahrfähigkeiten stärken'), ('Theorie', 'Prüfungsfragen meistern, Wissen für die Straße')], rev=True)
        + mini_team('team', 'Das Team', 'Langjährige Erfahrung, <em>umfassendes Fachwissen.</em>', 'Unsere Expertinnen und Experten begleiten dich auf dem Weg zum Führerschein.', [
            ('t1.jpg', 'Rüdiger Neumann', 'Inhaber &amp; Fahrlehrer · AM, A1, A2, A, B, BE, L, Mofa', '50% 25%'),
            ('t2.jpg', 'Joachim Siebert', 'Fahrlehrer · AM, A1, A2, A, B, BE, L, Mofa', '50% 25%'),
            ('t3.jpg', 'Stephan Gevert', 'Fahrlehrer · AM, A, A1, A2, B, BE, L, Mofa', '50% 25%'),
            ('t6.jpg', 'Alexander Förster', 'Fahrlehrer · B, BE, L', '50% 25%'),
            ('t7.jpg', 'Jörg Stefan Roy', 'Fahrlehrer · AM, A1, A2, A, B, BE, L, Mofa', '50% 25%'),
            ('t9.jpg', 'Michael Hay', 'Fahrlehrer · B, BE, L', '50% 25%'),
            ('t4.jpg', 'Peggy Scheffen', 'Bürokraft', '50% 25%'), ('t5.jpg', 'Alexandra Schwarz', 'Buchhaltung', '50% 25%'),
            ('t8.jpg', 'Collien-Despina Neumann', 'Bürokraft und Social Media', '50% 25%')], 'alt')
        + flotte('fahrzeuge', 'Fahrzeuge', 'Unser <em>Fuhrpark.</em>', 'Damit fährst du bei uns zur Prüfung.', [
            ('f-ateca.jpg', 'SEAT Ateca', 'Klasse B', '50% 50%'), ('f-tiguan.jpg', 'VW Tiguan', 'Klasse B', '50% 50%'), ('f-anh.jpg', 'Koch-Anhänger 2,0 t', 'Klasse BE', '50% 50%')], 'dk')
        + svc('seminare', 'Unsere Seminare', 'Mobil bleiben, <em>sicher fahren.</em>', 'Wiedergewinnung von Lebensqualität durch Mobilität und mehr Sicherheit im Straßenverkehr für alle.', [
            ('ASF · Aufbauseminar', 'Für Fahranfängerinnen und Fahranfänger, die in der Probezeit auffällig geworden sind.'),
            ('FES · Fahreignungsseminar', 'Bei 1 bis 5 Punkten kannst du durch den Seminarbesuch einen Punkt abbauen, einmal innerhalb von 5 Jahren.')])
        + contact(s) + footer(s))

S = SITES['neumann'] = site(
    slug='fahrschule-neumann-lueneburg', firma='Fahrschule Neumann', web='fahrschule-neumann-lg.de', fonts='r13werk', du=True, runde=RUNDE,
    title='Fahrschule Neumann in Lüneburg – Dein Weg zum Führerschein', desc='Fahrschule Neumann im Herzen von Lüneburg: Klassen B, B197, B78, BE, A1, A2, A, Seminare ASF und FES. Erfahrenes Team, moderne Räume.',
    tel='04131 789 6464', tel_i='+4941317896464', mail='info@fahrschule-neumann-lg.de', adresse='Bei der St. Lambertikirche 8, 21335 Lüneburg', google=None,
    orte=['Lüneburg', 'Adendorf', 'Reppenstedt'], branche='Fahrschule',
    logo='logo.png',
    cta='Kontakt aufnehmen', nav=[('Klassen', 'klassen'), ('Team', 'team'), ('Fahrzeuge', 'fahrzeuge'), ('Seminare', 'seminare'), ('Kontakt', 'kontakt')],
    hours=[('Telefon', 'Wenn wir nicht rangehen, sind wir in der Fahrstunde'), ('Rückruf', 'Nachricht hinterlassen, wir rufen zurück')],
    form_lbl='Führerschein', form_opts=['Klasse B / B197 / B78', 'Anhänger BE', 'Motorrad A1 / A2 / A', 'AM / Mofa', 'ASF', 'FES'],
    form_h3='Kontakt aufnehmen', form_p='Schick uns deine Daten. Wir rufen dich schnellstmöglich zurück.', form_btn='Nachricht senden',
    kt_ey='Kontakt', kt_h2='Wir freuen uns <em>auf dich.</em>', kt_p='Ruf uns an oder schreib uns. Wenn du uns telefonisch nicht erreichst, geben wir bestimmt gerade eine Fahrstunde oder sind mitten im Theorieunterricht.',
    vars='--bg:#f6f6f4;--ink:#1d1f22;--mute:#5b6067;--p:#3c4248;--p-ink:#fff;--a:#f2c400;--a-ink:#1d1f22;--dk:#26292d;--s:#fff;--s2:#ececea;--fh:"Bebas Neue",system-ui,sans-serif;--fb:"Libre Franklin",system-ui,sans-serif;--r:0px;--r2:3px;--br:0px;--mq-bg:#f2c400;--mq-ink:#1d1f22;--hd-bg:rgba(255,255,255,.97);--hd-ink:#1d1f22;--logo-h:52px;--ft-bg:#26292d;--hx-r:0px;--hx-ar:4/3',
    css=BASE + '''
.hx{background:#fff;position:relative;overflow:hidden}.hx::after{content:"";position:absolute;right:0;bottom:0;width:46%;height:10px;background:repeating-linear-gradient(-45deg,#f2c400 0 18px,#3c4248 18px 36px)}
.hx h1,.h2{font-weight:400;letter-spacing:.01em;line-height:.95}.hx h1{font-size:clamp(44px,6.4vw,86px)}.hx h1 em,.h2 em{font-style:normal;background:linear-gradient(transparent 62%,#f2c400 62%)}.dk .h2 em{background:none;color:#f2c400}
.hx .pic{clip-path:polygon(0 0,100% 0,100% 100%,10% 100%)}.hx .gl{border-radius:0 0 14px 0;border-top:5px solid #f2c400}
.kl .k b{color:#f2c400!important}.fl .v figure{background:#000}.fl .v img{object-fit:contain!important}.mt img{border-radius:6px;box-shadow:0 0 0 2px #f2c400}.ft .logo img,.ft img{background:#fff;padding:4px 8px;border-radius:3px}''')
S['bot'] = BOT('Lambert', 'dein Neumann-Lotse', 'der Fahrschule Neumann', S, ['AM', 'A1', 'A2', 'A', 'B', 'B197', 'B78', 'BE'],
    {'schnell': 'Maßgeschneiderte Fahrstunden und Theorie bereiten dich gezielt auf die Prüfung vor.', 'ruhe': 'Wir arbeiten eng mit dir zusammen und gehen auf deine Bedürfnisse ein.', 'flex': 'Theorie direkt bei uns in der Innenstadt.', 'angst': 'Über 16 Jahre Berufserfahrung in der Fahrausbildung.'},
    qa=[('seminar|asf|fes|punkt', 'Wir bieten ASF für auffällige Fahranfänger und das Fahreignungsseminar an. Bei 1 bis 5 Punkten kannst du damit einen Punkt abbauen.'), ('wo|adresse', 'Du findest uns Bei der St. Lambertikirche 8 in 21335 Lüneburg.')],
    tour=[('#klassen', 'Alle Klassen.'), ('#team', 'Unser Team.'), ('#kontakt', 'Hier meldest du dich.')], du=True)
N = 'neumann'
S['img'] = {'logo.png': (I(N, 'f0625ee1'), 600, 'trimalpha'), 'h-laden.jpg': (I(N, '8c5b0213'), 1500), 'u-raum.jpg': (I(N, '2cf45147'), 0),
    'f-ateca.jpg': (I(N, 'b596f6e7'), 0), 'f-tiguan.jpg': (I(N, '4c9d340f'), 1100), 'f-anh.jpg': (I(N, '07d95985'), 0),
    't1.jpg': (I(N, '8430830e'), 700, (0, 0, 1, .6)), 't2.jpg': (I(N, 'e847fe16'), 700, (0, 0, 1, .8)), 't3.jpg': (I(N, 'b7cc1015'), 700, (0, 0, 1, .8)),
    't4.jpg': (I(N, 'eb19a9e5'), 700, (0, 0, 1, .8)), 't5.jpg': (I(N, '6f692489'), 0, (0, 0, 1, .8)), 't6.jpg': (I(N, 'e14ea173'), 700, (0, 0, 1, .75)),
    't7.jpg': (I(N, '78289e25'), 0, (0, 0, 1, .55)), 't8.jpg': (I(N, '9a0eb0bd'), 700, (0, 0, 1, .8)), 't9.jpg': (I(N, '1b270b84'), 700, (0, 0, 1, .8))}
S['body'] = b_neumann
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschule_neumann_lueneburg/')]

# ───────────── 3 · Fahrschule Georg Franke GmbH, Rotenburg (Wümme) ─────────────
def b_franke(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-id5.jpg', pos='50% 60%', quick=['auto', 'moto', 'lkw', 'trak'],
        ey='Fahrschule Franke · Rotenburg, Ottersberg, Horstedt, Sottrum',
        h1='Alle Klassen. <em>Vom Mofa bis zum Lkw.</em>',
        sub='Ausbildung aller Fahrerlaubnisklassen in Theorie und Praxis, Berufskraftfahrer-Weiterbildung, Seminare und Handicap-Ausbildung. Schaltfahrzeug oder Automatik, und jetzt auch voll elektrisch.',
        g1=('4 Standorte', 'rund um Rotenburg'), g2=('BKF', 'Wochenfortbildung')))
        + vgrid('film', 'Eindrücke aus der Zweiradausbildung', 'So sieht <em>Motorradtraining</em> bei uns aus.', 'Grundfahraufgaben auf unserem Übungsplatz, gefilmt von unseren Fahrlehrern.', [
            ('Slalom 4 × 7 Meter bei ca. 30 km/h', 'mp4', 'v1.mp4', 'v1.jpg'), ('Ausweichen ohne Bremsen aus ca. 50 km/h', 'mp4', 'v2.mp4', 'v2.jpg'),
            ('Ausweichen nach Bremsen aus ca. 50 km/h', 'mp4', 'v3.mp4', 'v3.jpg')], 'dk')
        + promo('bkf', 'p-bkf.jpg', 'BKF-Wochenfortbildung', '04. bis 08. Januar 2027 <em>in Rotenburg.</em>',
                'In der Woche vom 04. bis 08.01.2027 findet in unserer Zentrale in Rotenburg wieder eine Wochenfortbildung für Berufskraftfahrer statt. Einzelne Themen können natürlich auch gebucht werden.',
                ['Weiterbildung und Grundqualifikation', 'In unserer Zentrale, Hermann-Schlüter-Straße 2', 'Informationen und Anmeldung über unser Büro'], 'Platz anfragen')
        + klassen('klassen', 'Fahrerlaubnisklassen', 'Ihre Klasse, <em>unser Fahrzeug.</em>', 'Tippen Sie auf eine Klasse, dann prüft Georg mit Ihnen in 30 Sekunden, ob sie passt.', [
            ('B · BF17 · B197', 'Auto', 'Schaltwagen im VW Golf, Automatik im VW Bus, neu auch voll elektrisch.', 'ab 17', 'auto'),
            ('BE · B96', 'Anhänger', 'Ausbildung mit unserem VW Bus und Anhänger.', 'ab 17', 'anh'),
            ('AM · A1 · B196', 'Roller &amp; 125er', 'Lernen Sie, auf zwei Rädern sicher zu fahren. Mofa bilden wir natürlich auch aus.', 'ab 15', 'roller'),
            ('A2 · A', 'Motorrad', 'Breit aufgestellt, Maschinen zum Teil tiefergelegt für einen sicheren Stand.', 'ab 18', 'moto'),
            ('C1 · C · CE', 'Lkw', 'Fahrausbildung für Beruf und Freizeit.', 'ab 18', 'lkw'),
            ('L · T', 'Traktor', 'Oder einfach mal eine Runde „Trecker“ fahren.', 'ab 16', 'trak')], '')
        + flotte('fahrzeuge', 'Fuhrpark', 'Wenn es etwas <em>größer sein muss.</em>', 'Vom Golf bis zum Hängerzug.', [
            ('f-golf.jpg', 'VW Golf', 'Klasse B, Schaltwagen', '50% 60%'), ('f-bus.jpg', 'VW Bus', 'Automatik und BE', '50% 60%'), ('f-id5.jpg', 'VW ID.5', 'Voll elektrisch', '50% 60%'),
            ('f-troc.jpg', 'VW T-Roc', 'Klasse B', '50% 60%'), ('f-moto.jpg', 'Motorräder', 'Klassen A2 und A', '50% 60%'), ('f-roller.jpg', 'Roller &amp; 125er', 'AM, A1, B196', '50% 60%'),
            ('f-man.jpg', 'MAN mit Anhänger', 'Klassen C und CE', '50% 55%'), ('f-c1.jpg', 'Lkw', 'Klasse C1', '50% 55%'), ('f-trak.jpg', 'Traktor', 'Klassen L und T', '50% 60%')], 'dk')
        + eltern('handicap', 'p-bus.jpg', 'Handicap-Ausbildung', 'Mobil bleiben, <em>auch mit Handicap.</em>',
                 'Vorbereitung auf eine Begutachtungsfahrt mit unserem umgerüsteten VW Bus, zum Beispiel bei Querschnitts- oder halbseitiger Lähmung nach Schlaganfällen oder Unfällen.',
                 ['Begutachtungsfahrt', 'Fahrausbildung im umgerüsteten Fahrzeug', 'Persönliche Beratung über unser Büro'], 'Beratung anfragen', 'alt')
        + standorte('standorte', 'Unsere Standorte', 'Theorie <em>in Ihrer Nähe.</em>', 'Zentrale in Rotenburg, Unterricht in Ottersberg, Horstedt und Sottrum. Bitte melden Sie sich bis 16 Uhr am Unterrichtstag über unseren Theoriestundenplaner an.', [
            ('Zentrale Rotenburg', 'Hermann-Schlüter-Straße 2, 27356 Rotenburg', 'Mo – Do 8:00 – 17:00 · Fr 8:00 – 13:00', 'Hermann-Schlüter-Straße 2, 27356 Rotenburg'),
            ('Ottersberg', 'Große Straße 13, 28870 Ottersberg', 'Unterricht Mo 18:30 – 20:30', 'Große Straße 13, 28870 Ottersberg'),
            ('Horstedt', 'Hauptstraße 18, 27367 Horstedt', 'Unterricht Di 18:30 – 20:30', 'Hauptstraße 18, 27367 Horstedt'),
            ('Sottrum', 'Bahnhofstraße 29, 27367 Sottrum', 'Unterricht Do 18:30 – 20:30', 'Bahnhofstraße 29, 27367 Sottrum')], 'alt')
        + faq('Häufige Fragen', 'Gut vorbereitet <em>zur Anmeldung.</em>', [
            ('Wann kann ich mit der Ausbildung beginnen?', 'Der Antrag auf Fahrerlaubnis kann frühestens ein halbes Jahr vor Erreichen des Mindestalters gestellt werden. Vorher sollte die Ausbildung nicht unbedingt beginnen.'),
            ('Welche Unterlagen brauche ich für den Antrag?', 'Antrag auf Erteilung der Fahrerlaubnis, ein biometrisches Lichtbild, die Bescheinigung über „Erste Hilfe“ und eine Kopie des Personalausweises. Ab Klasse C1 zusätzlich Sehtest bzw. augenärztliches und ärztliches Gutachten.'),
            ('Was brauche ich zusätzlich für BF17?', 'Anlage 1 und 2 BF17 sowie Kopien der Personalausweise und Führerscheine der Begleitpersonen und der Personalausweise der gesetzlichen Vertreter.'),
            ('Wie melde ich mich an?', 'Vereinbaren Sie einen Termin mit unserem Büro und bringen Sie das ausgefüllte Anmeldeformular mit.')], '', 'faq')
        + contact(s) + footer(s))

S = SITES['franke'] = site(
    slug='fahrschule-franke-rotenburg', firma='Fahrschule Georg Franke GmbH', web='fs-franke.de', fonts='r10daelken', du=False, runde=RUNDE,
    title='Fahrschule Franke – Rotenburg, Ottersberg, Horstedt, Sottrum', desc='Fahrschule Georg Franke GmbH in Rotenburg (Wümme): alle Klassen von AM bis CE und T, BKF-Weiterbildung, ASF, FES und Handicap-Ausbildung.',
    tel='04261 62460', tel_i='+49426162460', mail='info@fs-franke.de', adresse='Hermann-Schlüter-Straße 2, 27356 Rotenburg (Wümme)', google=None,
    orte=['Rotenburg (Wümme)', 'Ottersberg', 'Horstedt', 'Sottrum'], branche='Fahrschule',
    logo='logo.png',
    cta='Termin vereinbaren', nav=[('Videos', 'film'), ('BKF', 'bkf'), ('Klassen', 'klassen'), ('Fuhrpark', 'fahrzeuge'), ('Standorte', 'standorte'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '8:00 – 17:00'), ('Freitag', '8:00 – 13:00'), ('Sa – So', 'geschlossen')],
    form_lbl='Anliegen', form_opts=['Klasse B / BF17 / B197', 'BE / B96', 'AM / A1 / B196 / Mofa', 'Motorrad A2 / A', 'Lkw C1 / C / CE', 'Traktor L / T', 'BKF-Weiterbildung', 'ASF / FES', 'Handicap-Ausbildung'], form_orte=['Rotenburg', 'Ottersberg', 'Horstedt', 'Sottrum'],
    form_h3='Termin anfragen', form_p='Senden Sie uns Ihre Daten. Unser Büro meldet sich für einen Anmeldetermin bei Ihnen.', form_btn='Anfrage senden',
    kt_ey='Kontakt', kt_h2='Unser Team <em>ist gerne für Sie da.</em>', kt_p='Haben Sie Fragen zu unserem Angebot? Rufen Sie an oder besuchen Sie uns in der Zentrale in Rotenburg.',
    vars='--bg:#f5f6f7;--ink:#1b2328;--mute:#56626a;--p:#4b5c66;--p-ink:#fff;--a:#e1121b;--a-ink:#fff;--dk:#2f3c44;--s:#fff;--s2:#e7eaec;--fh:"Oswald",system-ui,sans-serif;--fb:"Open Sans",system-ui,sans-serif;--r:0px;--r2:3px;--br:0px;--mq-bg:#e1121b;--mq-ink:#fff;--hd-bg:rgba(75,92,102,.98);--hd-ink:#fff;--logo-h:50px;--ft-bg:#2f3c44;--hx-r:0px;--hx-ar:4/3',
    css=BASE + '''
.hx{background:#4b5c66;color:#fff}.hx h1,.hx .sub,.hx .ey{color:#fff}.hx .sub{opacity:.9}.hx h1,.h2{text-transform:uppercase;font-weight:600}.hx h1 em,.h2 em{font-style:normal;color:#e1121b}.hx h1 em{color:#ff4b52}.dk .h2 em{color:#ff4b52}
.hx .pic{clip-path:polygon(0 0,100% 0,100% 90%,90% 100%,0 100%)}.hx .gl{border-radius:0 14px 0 0;border-left:5px solid #e1121b}.hx .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}
.vg .grid{grid-template-columns:repeat(3,1fr)}@media(max-width:820px){.vg .grid{grid-template-columns:1fr}}.vg .frame{aspect-ratio:16/9}
.so{border-top-color:#e1121b}.kl .k b{color:#e1121b}''')
S['bot'] = BOT('Georg', 'Ihr Franke-Lotse', 'der Fahrschule Franke', S, ['AM', 'A1', 'B196', 'A2', 'A', 'B', 'B197', 'BE', 'B96', 'C1', 'C', 'CE', 'L', 'T'],
    {'schnell': 'Theorie an mehreren Abenden in vier Orten rund um Rotenburg.', 'ruhe': 'Motorräder zum Teil tiefergelegt, damit Sie sicher stehen.', 'flex': 'Schaltwagen, Automatik oder voll elektrisch.', 'angst': 'Auch Handicap-Ausbildung mit umgerüstetem VW Bus.'},
    qa=[('bkf|berufskraft|modul', 'Die nächste BKF-Wochenfortbildung ist vom 04. bis 08.01.2027 in unserer Zentrale in Rotenburg. Einzelne Themen können auch gebucht werden.'), ('theorie|unterricht', 'Unterricht: Montag Ottersberg, Dienstag Horstedt, Mittwoch Zentrale Rotenburg, Donnerstag Sottrum, jeweils 18:30 bis 20:30 Uhr. Anmeldung bis 16 Uhr über den Theoriestundenplaner.'), ('handicap|behinder', 'Wir bereiten mit unserem umgerüsteten VW Bus auf Begutachtungsfahrten vor, zum Beispiel nach Schlaganfall oder Unfall.')],
    tour=[('#film', 'Motorrad-Videos.'), ('#bkf', 'BKF im Januar.'), ('#klassen', 'Alle Klassen.'), ('#kontakt', 'Termin anfragen.')], du=False)
F = 'franke'
S['img'] = {'logo.png': (I(F, 'd97be82e'), 0), 'h-id5.jpg': (I(F, '315411c8'), 1250), 'p-bkf.jpg': (I(F, 'c313845b'), 1300), 'p-bus.jpg': (I(F, '4a394bbf'), 1300),
    'v1.mp4': (I(F, '91bc6d12-s.mp4'), 0), 'v2.mp4': (I(F, '2890e3cb-s.mp4'), 0), 'v3.mp4': (I(F, 'ec638ab7-s.mp4'), 0), 'v1.jpg': (I(F, '91bc6d12-poster.jpg'), 0), 'v2.jpg': (I(F, '2890e3cb-poster.jpg'), 0), 'v3.jpg': (I(F, 'ec638ab7-poster.jpg'), 0),
    'f-golf.jpg': (I(F, '6aa6a77c'), 1100), 'f-bus.jpg': (I(F, 'f7fe1e04'), 1100), 'f-id5.jpg': (I(F, '315411c8'), 1100), 'f-troc.jpg': (I(F, '932101ba'), 1100),
    'f-moto.jpg': (I(F, 'cb33121f'), 1100), 'f-roller.jpg': (I(F, '20acd699'), 1100), 'f-man.jpg': (I(F, '720ac001'), 1100), 'f-c1.jpg': (I(F, '594fcde6'), 1100), 'f-trak.jpg': (I(F, 'ac3fe08c'), 1100)}
S['body'] = b_franke
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschulefranke/')]

# ───────────── 4 · Fahrschule Alkis, Bielefeld-Brackwede ─────────────
def b_alkis(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-laden.jpg', pos='50% 60%', quick=['auto', 'anh'],
        ey='Fahrschule Alkis · Hauptstraße 60 · Bielefeld-Brackwede',
        h1='Dein Führerschein <em>in 14 Tagen.</em>',
        sub='Mit der VIP-Intensivausbildung legst du am 11. Tag die Theorie- und am 14. Tag die praktische Prüfung ab. Für Auto und Anhänger, mit persönlicher Betreuung von der Antragstellung bis zur Perfektionsfahrt.',
        g1=('VIP-Intensiv', 'Prüfung am 14. Tag'), g2=('B · BE · B96', 'Auto &amp; Anhänger')))
        + promo('vip', 'p-vip.jpg', 'VIP-Intensivausbildung', 'Auf die <em>Überholspur.</em>',
                'Du möchtest deinen Führerschein schnell, um durchzustarten? Der VIP-Intensivkurs beinhaltet bis zu acht Theoriestunden in der Woche und mindestens 3 Fahrstunden am Tag. Am 11. Tag Theorieprüfung, am 14. Tag praktische Prüfung. Ideal auch in den Ferien.',
                ['Anmeldung mindestens 1 bis 2 Wochen vorher', 'Bis zu 8 Theoriestunden pro Woche', 'Mindestens 3 Fahrstunden am Tag'], 'VIP-Platz anfragen')
        + klassen('klassen', 'Führerscheinklassen', 'Such dir <em>deine Klasse aus.</em>', 'Tipp auf eine Klasse, dann prüft Neo mit dir in 30 Sekunden, ob sie passt.', [
            ('B', 'Auto', 'Auf der neuen Mercedes A-Klasse.', 'ab 17', 'auto'),
            ('B', 'Automatik', 'Auf dem Audi A4 mit Automatikgetriebe.', 'ab 17', 'auto'),
            ('B197', 'Automatik + Schalten', 'Prüfung auf Automatik, danach auch Schaltwagen.', 'ab 17', 'auto'),
            ('BE · B96', 'Anhänger', 'Für den Anhängerführerschein bist du bei uns richtig.', 'ab 17', 'anh')], 'dk')
        + flotte('fuhrpark', 'Fuhrpark', 'Fahren muss <em>Spaß machen.</em>', 'Moderne Technik und komfortable Ausstattung für deine Ausbildung.', [
            ('f-a.jpg', 'Mercedes A-Klasse', 'Klasse B, Schaltwagen', '50% 60%'), ('f-a-in.jpg', 'Cockpit A-Klasse', 'Modernste Technologie', '50% 50%'),
            ('f-a4.jpg', 'Audi A4', 'Automatik', '50% 60%'), ('f-a4-in.jpg', 'Cockpit Audi A4', 'Komfortable Ausstattung', '50% 50%')])
        + story('filiale', 'Unsere Filiale', 'Hier fühlt sich <em>jeder wohl.</em>', [
            'Unsere modernen Räumlichkeiten und digitale Ausstattung bieten dir eine entspannte und effektive Atmosphäre bei deiner Ausbildung. Deine Sicherheit, dein Lernerfolg und ein respektvoller Umgang stehen für uns an erster Stelle.',
            'Wir stellen dir alle Unterlagen bereit und kümmern uns um deine Anträge bei den Behörden. Einen Erste-Hilfe-Kurs bieten wir dir direkt vor Ort an.'],
            'u-raum.jpg', cap='Theorieraum in Brackwede', tl=[('Di', 'Theorie 18:30 – 20:00'), ('Mi', 'Theorie 10:30 – 12:00'), ('Do', 'Theorie 18:30 – 20:00')], rev=True, cls='alt')
        + mini_team('team', 'Team', 'Wir begleiten dich <em>persönlich.</em>', '„Unsere größte Stärke ist unser gesamtes Team, welches für die beste Wohlfühlung bei uns in der Fahrschule sorgt.“', [
            ('t1.jpg', 'Neset Alkis', 'Inhaber', '50% 20%'), ('t2.jpg', 'Murat Alkis', 'Fahrlehrer · „Verkehrssicherheit beginnt bei der Ausbildung.“', '50% 20%')])
        + svc('angebot', 'Deine Vorteile', 'Individuell <em>statt Schema F.</em>', 'Kompetente, individuelle und intensive Betreuung für deinen Auto- oder Anhängerführerschein.', [
            ('Auffrischungsfahrten', 'Deine letzte Autofahrt ist länger her? Mit Einzelfahrten bringen wir dir die Sicherheit im Straßenverkehr zurück.'),
            ('Prüfungsangst?', 'Mit Fachpersonal, besonderen Lernstrategien und modernen Lernprogrammen helfen wir dir.'),
            ('Probeprüfungen', 'In jeder Theoriestunde gibt es einen Prüfbogen, um dein Wissen zu vertiefen.'),
            ('Kein Papierkram', 'Wir stellen deinen Führerscheinantrag und schicken ihn an die Behörden.'),
            ('Freies Internet &amp; Online-Terminal', 'Moderne, digitale Ausstattung in der Filiale.'),
            ('Finanzierung', 'In der kostenlosen Beratung finden wir eine passende Finanzierungsmöglichkeit.')])
        + contact(s) + footer(s))

S = SITES['alkis'] = site(
    slug='fahrschule-alkis-bielefeld', firma='Fahrschule Alkis', web='fahrschule-alkis.de', fonts='r14mam', du=True, runde=RUNDE,
    title='Fahrschule Alkis in Bielefeld-Brackwede – VIP-Intensivausbildung', desc='Fahrschule Alkis in Bielefeld-Brackwede: Führerschein Klasse B, Automatik, B197, BE und B96, VIP-Intensivausbildung in 14 Tagen.',
    tel='0521 98900133', tel_i='+4952198900133', mail='info@fahrschule-alkis.de', adresse='Hauptstraße 60, 33647 Bielefeld', google=None,
    orte=['Bielefeld', 'Brackwede', 'Gütersloh'], branche='Fahrschule',
    logo='logo.png',
    cta='Beratung anfragen', nav=[('VIP', 'vip'), ('Klassen', 'klassen'), ('Fuhrpark', 'fuhrpark'), ('Filiale', 'filiale'), ('Team', 'team'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Do', '10:00 – 18:30'), ('Freitag', '10:00 – 17:30'), ('Samstag', '10:00 – 14:00')],
    form_lbl='Führerscheinklasse', form_opts=['B', 'B (Automatik)', 'B197', 'BE', 'B96', 'VIP-Intensivausbildung', 'Auffrischungsfahrten'],
    form_h3='Unverbindliche Beratung', form_p='Schick uns deine Anfrage. Wir melden uns schnellstmöglich und beraten dich kostenlos, auch zu den Kosten.', form_btn='Anfrage abschicken',
    kt_ey='Kontakt', kt_h2='Komm vorbei <em>in Brackwede.</em>', kt_p='Lass dich selbst von unserer modernen Filiale inspirieren. Wir freuen uns auf dich!',
    vars='--bg:#f4f4f4;--ink:#111;--mute:#5a5a5a;--p:#111;--p-ink:#fff;--a:#111;--a-ink:#fff;--dk:#0d0d0d;--s:#fff;--s2:#e8e8e8;--fh:"Anton",system-ui,sans-serif;--fb:"Karla",system-ui,sans-serif;--r:0px;--r2:2px;--br:0px;--mq-bg:#111;--mq-ink:#fff;--hd-bg:rgba(13,13,13,.97);--hd-ink:#fff;--logo-h:40px;--ft-bg:#0d0d0d;--hx-r:0px;--hx-ar:3/2',
    css=BASE + '''
.hx{background:#0d0d0d;color:#fff}.hx h1,.hx .sub,.hx .ey{color:#fff}.hx .sub{opacity:.85}.hx h1,.h2{text-transform:uppercase;font-weight:400;letter-spacing:.01em}.hx h1 em{font-style:normal;color:#0d0d0d;background:#fff;padding:0 .12em}.h2 em{font-style:normal;color:#8a8a8a}.dk .h2 em{color:#bdbdbd}
.hx .btn-a{background:#fff;color:#111}.hx .btn-o{color:#fff;border-color:rgba(255,255,255,.55)}.hx .pic{filter:grayscale(.15)}.hx .gl{border-radius:0;border-left:5px solid #fff;background:#111;color:#fff}
.dk .btn-a{background:#fff;color:#111}.kl .k b{color:#fff!important}.hd .nav a{color:#fff}.mt img{border-radius:0;box-shadow:0 0 0 2px #111}.mt-g{grid-template-columns:repeat(2,minmax(170px,240px));justify-content:start}''')
S['bot'] = BOT('Neo', 'dein Alkis-Lotse', 'der Fahrschule Alkis', S, ['B', 'B197', 'BE', 'B96'],
    {'schnell': 'Mit der VIP-Intensivausbildung Prüfung am 14. Tag.', 'ruhe': 'Persönliche Begleitung von der Antragstellung bis zur Perfektionsfahrt.', 'flex': 'Theorie dienstags, mittwochs vormittags und donnerstags.', 'angst': 'Bei Prüfungsangst helfen Fachpersonal und besondere Lernstrategien.'},
    qa=[('vip|intensiv|schnell', 'VIP-Intensiv: bis zu 8 Theoriestunden pro Woche, mindestens 3 Fahrstunden am Tag, Theorieprüfung am 11., Praxisprüfung am 14. Tag. Anmeldung 1 bis 2 Wochen vorher.'), ('theorie', 'Theorie: Dienstag und Donnerstag 18:30 bis 20:00 Uhr, Mittwoch 10:30 bis 12:00 Uhr.'), ('kosten|preis', 'Die Kosten hängen von Klasse und Fahrstunden ab. In der kostenlosen Beratung bekommst du ein individuelles Angebot.')],
    tour=[('#vip', 'VIP-Intensivausbildung.'), ('#klassen', 'Deine Klasse.'), ('#kontakt', 'Beratung anfragen.')], du=True)
A = 'alkis'
S['img'] = {'logo.png': (I(A, 'a439cfad'), 0), 'h-laden.jpg': (I(A, '45c50318'), 1500), 'p-vip.jpg': (I(A, '1ed88e10'), 1300), 'u-raum.jpg': (I(A, 'f7f712b4'), 1300),
    'f-a.jpg': (I(A, 'c7698648'), 1100), 'f-a-in.jpg': (I(A, 'cf2f4a9b'), 1100), 'f-a4.jpg': (I(A, '7e912aaa'), 1100), 'f-a4-in.jpg': (I(A, '7d75ce2f'), 1100),
    't1.jpg': (I(A, '628994b7'), 700, (0, 0, 1, .55)), 't2.jpg': (I(A, '1de7338b'), 700, (0, 0, 1, .55))}
S['body'] = b_alkis
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschule_alkis/')]

# ───────────── 5 · Fahrschule Krahforst, Sankt Augustin ─────────────
def b_krahforst(s):
    return (hd(s, False) + hero_x(s, dict(
        img='h-troc.jpg', pos='50% 60%', quick=['auto', 'moto', 'anh'],
        ey='Fahrschule Krahforst · Sankt Augustin-Menden &amp; Hangelar',
        h1='Wir machen <em>dich mobil!</em>',
        sub='Seit vielen Jahrzehnten in Sankt Augustin: moderne und erfolgsorientierte Ausbildung für Auto und Motorrad, an zwei Standorten. Das Prüfgebiet Siegburg ist nah und gut erreichbar, keine „Stau-sbildung“.',
        g1=('2 Standorte', 'Menden &amp; Hangelar'), g2=('A · B · BE', 'Auto &amp; Motorrad')))
        + marquee(['B', 'B197', 'BE', 'A', 'A2', 'A1', 'AM', 'Aufbauseminar ASF', 'BKF-Module', 'Auffrischungsstunden'], 'hm')
        + klassen('klassen', 'Führerscheine', 'Auto oder Motorrad, <em>wir bilden aus.</em>', 'Tipp auf eine Klasse, dann prüft Flagge mit dir in 30 Sekunden, ob sie passt.', [
            ('B · B197', 'Auto', 'Im VW T-Roc, Schaltwagen oder Automatik.', 'ab 17', 'auto'),
            ('BE', 'Anhänger', 'Mit unserem Fahrschul-Anhänger.', 'ab 18', 'anh'),
            ('A1 · A2 · A', 'Motorrad', 'Erstausbildung und Vorbereitung auf Aufstiegsprüfungen.', 'ab 16', 'moto'),
            ('AM', 'Roller', 'Sicher unterwegs auf dem Roller.', 'ab 15', 'roller')], 'dk')
        + svc('ablauf', 'Dein Weg', 'In sieben Schritten <em>zum Führerschein.</em>', 'Eine gute Beratung ist uns wichtig. Darum kommst du zur Anmeldung vorbei, wir nehmen uns Zeit für dich.', [
            ('<span>1</span>Anmeldung', 'Beratungsgespräch vor Ort oder am Telefon, dann bekommst du deine Unterlagen.'),
            ('<span>2</span>Fahrerlaubnis beantragen', 'Persönlich im Straßenverkehrsamt oder Bürgeramt.'),
            ('<span>3</span>Theorie-Unterricht', '7 Wochen, 2 Einheiten pro Woche, Einstieg in laufende Kurse nach Absprache.'),
            ('<span>4</span>Zulassung &amp; Vortest', 'TÜV-Gebühr über StartDrive zahlen, kostenloser Vortest in der Fahrschule.'),
            ('<span>5</span>Theorieprüfung', 'Ohne Termin beim TÜV in Siegburg, Bonn-Duisdorf oder Königswinter.'),
            ('<span>6</span>Praxis-Unterricht', 'Grundausbildung, Sonderfahrten und Prüfungsvorbereitung mit deinem Fahrlehrer.'),
            ('<span>7</span>Praktische Prüfung', 'Im nahen Prüfgebiet Siegburg.'),
            ])
        + flotte('fahrzeuge', 'Fuhrpark', 'Damit <em>lernst du fahren.</em>', 'Autos, Motorräder, Roller und Lkw für die BKF-Weiterbildung.', [
            ('f-troc.jpg', 'VW T-Roc', 'Klasse B', '50% 60%'), ('f-fabia.jpg', 'Skoda Fabia', 'Klasse B', '50% 60%'), ('f-ktm.jpg', 'Motorrad', 'Klassen A1 und A2', '50% 60%'),
            ('f-kawa.jpg', 'Motorrad', 'Klasse A', '50% 60%'), ('f-roller.jpg', 'Roller', 'Klasse AM', '50% 60%'), ('f-anh.jpg', 'Anhänger', 'Klasse BE', '50% 60%'), ('f-lkw.jpg', 'Lkw-Gespann', 'BKF-Weiterbildung', '50% 55%')], 'dk')
        + mini_team('team', 'Unser Team', 'Mit Engagement <em>und einem Augenzwinkern.</em>', 'Unser Büroteam berät dich kompetent, unsere Fahrlehrer bilden dich mit viel Engagement aus.', [
            ('t1.jpg', 'Joachim Düren', 'Fahrlehrer B, B197, A, A1, A2 · „Wann machen wir den nächsten Betriebsausflug?“', '50% 20%'),
            ('t2.jpg', 'Guido Schertler', 'Fahrlehrer B, B197, BE · „Biege niemals im 3. Gang ab…“', '50% 20%'),
            ('t3.jpg', 'Tim Bastian', 'Fahrlehrer B, BE · „Fehler sind erlaubt, Ausreden nicht…“', '50% 20%'),
            ('t4.jpg', 'Andra Schüßler', 'Fahrlehrerin A, B, Auffrischung, Büro · „Wenn Plan A nicht funktioniert, nimm Plan B…“', '50% 20%'),
            ('t6.jpg', 'Thomas Schüßler', 'Fahrlehrer aller Klassen, Büro', '50% 20%'),
            ('t5.jpg', 'Lydia Hennes', 'Büro · „Bei Fragen bin ich gerne für euch da“', '50% 20%'),
            ('t7.jpg', 'Nathalie Balkan', 'Büro · „Sei jeden Tag stärker als deine stärkste Ausrede“', '50% 20%')], 'alt')
        + svc('seminare', 'Seminare &amp; Weiterbildung', 'ASF für den Rhein-Sieg-Kreis, <em>BKF-Module samstags.</em>', 'Wir organisieren zentral die Aufbauseminare für Fahranfänger im Rhein-Sieg-Kreis und bieten die vorgeschriebenen BKF-Weiterbildungen an.', [
            ('Aufbauseminar für Fahranfänger', 'Anmeldung über unser Formular, wir reservieren dir einen Platz im nächsten Seminar.'),
            ('BKF-Weiterbildung', 'Mehrmals pro Jahr alle 5 Module an Samstagen. Teilnahmebescheinigungen laden wir ins BQR des Kraftfahrt-Bundesamts hoch.'),
            ('Fahrlehrer-Ausbildung', 'Die Ausbildung von Fahrlehreranwärterinnen und -anwärtern ist bei uns möglich.'),
            ('Auffrischungsstunden', 'Länger nicht gefahren? Andra bringt dich sicher zurück auf die Straße.')])
        + standorte('standorte', 'Zwei Büros', 'Menden <em>und Hangelar.</em>', 'Theorie in Menden montags und mittwochs, in Hangelar dienstags und donnerstags, jeweils 18:00 bis 19:30 Uhr.', [
            ('Büro Menden', 'Siegstraße 18, 53757 Sankt Augustin', 'Mo, Mi, Do 10:00 – 13:00 und 15:00 – 18:00', 'Siegstraße 18, 53757 Sankt Augustin'),
            ('Büro Hangelar', 'Heckenweg 40, 53229 Bonn (direkt an der B56)', 'Di &amp; Do 15:00 – 18:00 · Fr nach Vereinbarung', 'Heckenweg 40, 53229 Bonn')])
        + contact(s) + footer(s))

S = SITES['krahforst'] = site(
    slug='fahrschule-krahforst-sankt-augustin', firma='Fahrschule Krahforst', web='fahrschule-krahforst.de', fonts='r14cit', du=True, runde=RUNDE,
    title='Fahrschule Krahforst – Sankt Augustin-Menden und Hangelar', desc='Fahrschule Krahforst in Sankt Augustin: Auto und Motorrad (B, B197, BE, A, A2, A1, AM), Aufbauseminare im Rhein-Sieg-Kreis und BKF-Module.',
    tel='02241 311528', tel_i='+492241311528', mail='post@fahrschule-krahforst.de', adresse='Siegstraße 18, 53757 Sankt Augustin', google=None,
    orte=['Sankt Augustin', 'Menden', 'Hangelar', 'Siegburg', 'Bonn'], branche='Fahrschule',
    logo_txt='Fahrschule <span style="color:var(--a)">Krahforst</span>',
    cta='Beratung vereinbaren', nav=[('Klassen', 'klassen'), ('Ablauf', 'ablauf'), ('Fuhrpark', 'fahrzeuge'), ('Team', 'team'), ('Standorte', 'standorte'), ('Kontakt', 'kontakt')],
    hours=[('Menden Mo, Mi, Do', '10–13 &amp; 15–18 Uhr'), ('Hangelar Di &amp; Do', '15:00 – 18:00'), ('Hangelar Fr', 'nach Vereinbarung')],
    form_lbl='Führerschein', form_opts=['Klasse B / B197', 'BE', 'Motorrad A1 / A2 / A', 'Roller AM', 'Aufbauseminar ASF', 'BKF-Weiterbildung', 'Auffrischungsstunden'], form_orte=['Menden', 'Hangelar'],
    form_h3='Beratungstermin', form_p='Eine gute Beratung ist uns wichtig. Schick uns deine Daten, wir melden uns für einen Termin.', form_btn='Termin anfragen',
    kt_ey='Kontakt', kt_h2='Komm vorbei, <em>wir nehmen uns Zeit.</em>', kt_p='Damit wir genügend Zeit für dich haben, vereinbare bitte einen Termin, telefonisch oder per Mail.',
    vars='--bg:#f6f6f6;--ink:#111;--mute:#5a5a5a;--p:#111;--p-ink:#fff;--a:#d7141a;--a-ink:#fff;--dk:#111;--s:#fff;--s2:#ebebeb;--fh:"Bebas Neue",system-ui,sans-serif;--fb:"Work Sans",system-ui,sans-serif;--r:0px;--r2:3px;--br:0px;--mq-bg:#111;--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:#111;--logo-h:44px;--ft-bg:#111;--hx-r:0px;--hx-ar:3/2',
    css=BASE + '''
.lt-logo{font:400 30px/1 var(--fh);letter-spacing:.03em;color:#111}.ft .lt-logo{color:#fff}
.hx{background:#fff;position:relative;overflow:hidden}.hx::before{content:"";position:absolute;left:0;right:0;top:0;height:14px;background:repeating-conic-gradient(#111 0 25%,#fff 0 50%) 0 0/14px 14px;opacity:.9}
.hx h1,.h2{font-weight:400;letter-spacing:.02em;line-height:.95}.hx h1{font-size:clamp(48px,7vw,96px)}.hx h1 em,.h2 em{font-style:normal;color:#d7141a}.dk .h2 em{color:#ff4b50}
.hx .pic{clip-path:polygon(0 0,100% 0,100% 100%,8% 100%)}.hx .gl{border-radius:0 0 0 14px;border-top:5px solid #d7141a}
.mq{background-image:repeating-conic-gradient(#1c1c1c 0 25%,#111 0 50%);background-size:20px 20px}.mt img{border-radius:0 18px 0 18px}.kl .k b{color:#ff4b50!important}.sv .row div h3 span{color:#d7141a;margin-right:6px}''')
S['bot'] = BOT('Flagge', 'dein Krahforst-Lotse', 'der Fahrschule Krahforst', S, ['AM', 'A1', 'A2', 'A', 'B', 'B197', 'BE'],
    {'schnell': 'Prüfgebiet Siegburg ist nah und gut erreichbar.', 'ruhe': 'Persönliche Beratung statt Formular-Abfertigung.', 'flex': 'Theorie an vier Abenden, in Menden und Hangelar.', 'angst': 'Fehler sind erlaubt, Ausreden nicht. Wir bringen dich sicher ans Ziel.'},
    qa=[('theorie', 'Theorie: Menden Mo und Mi, Hangelar Di und Do, jeweils 18:00 bis 19:30 Uhr. 14 Einheiten in 7 Wochen, Einstieg nach Absprache.'), ('asf|aufbauseminar|probezeit', 'Wir organisieren zentral die Aufbauseminare für Fahranfänger im Rhein-Sieg-Kreis.'), ('bkf|lkw|modul', 'BKF-Weiterbildung: mehrmals pro Jahr alle 5 Module an Samstagen. Plane etwa ein Jahr im Voraus mit uns.')],
    tour=[('#klassen', 'Alle Klassen.'), ('#ablauf', 'Dein Weg in 7 Schritten.'), ('#kontakt', 'Beratung vereinbaren.')], du=True)
K = 'krahforst'
S['img'] = {'h-troc.jpg': (I(K, '53505cd4'), 1500), 'f-troc.jpg': (I(K, '62ea7936'), 0), 'f-fabia.jpg': (I(K, 'f2a67ffa'), 1100), 'f-ktm.jpg': (I(K, '721c43a4'), 1100),
    'f-kawa.jpg': (I(K, '8050bef2'), 1100), 'f-roller.jpg': (I(K, '63ea9deb'), 1100), 'f-anh.jpg': (I(K, 'c0ca9dea'), 1100), 'f-lkw.jpg': (I(K, 'cf36344b'), 1100),
    't1.jpg': (I(K, '081eff70'), 700, (0, 0, 1, .55)), 't2.jpg': (I(K, 'beb18f47'), 700, (0, 0, 1, .55)), 't3.jpg': (I(K, 'f44b647c'), 700, (0, 0, 1, .45)),
    't4.jpg': (I(K, 'f96fe15c'), 700, (0, 0, 1, .55)), 't5.jpg': (I(K, 'de037562'), 700, (0, 0, 1, .55)), 't6.jpg': (I(K, '55d53809'), 700, (0, 0, 1, .55)), 't7.jpg': (I(K, 'd39dd69d'), 700, (0, 0, 1, .55))}
S['body'] = b_krahforst
S['social'] = [('Instagram', 'https://www.instagram.com/fahrschule_krahforst/')]
