"""Baut /handwerk/ (Leuchtturm-System) aus der Vorlage /website-business/."""
import re, shutil, pathlib

root = pathlib.Path(__file__).resolve().parents[1]
src = (root / "website-business/index.html").read_text(encoding="utf-8")
lines = src.split("\n")

def rep(s, old, new, count=1):
    assert old in s, old[:80]
    return s.replace(old, new, count)

head = "\n".join(lines[:150])  # bis inkl. Zeile 150
TITLE = "Gute Leute und Aufträge für Zimmerei, Holzbau und Dach | High Level Performance"
DESC = ("Das Leuchtturm-System für Zimmereien, Holzbau- und Dachdeckerbetriebe im Nordwesten: "
        "Website mit Bewerbung in 60 Sekunden plus Anzeigen. Kostenloser Entwurf in 24 Stunden.")
head = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", head, 1)
head = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + DESC, head, 1)
head = rep(head, "https://www.highlevel-performance.de/website-business/", "https://www.highlevel-performance.de/handwerk/")
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r"\g<1>" + TITLE, head, 1)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', r"\g<1>" + DESC, head, 1)
extra_css = ("<style>.plans.p2{grid-template-columns:repeat(2,1fr);max-width:900px;margin-inline:auto}"
             "@media (max-width:760px){.plans.p2{grid-template-columns:1fr}}"
             ".gk{max-width:760px;margin:26px auto 0;padding:18px 22px;border:1px dashed rgba(56,200,255,.6);border-radius:14px;font-size:16px;line-height:1.6}"
             ".lt{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}"
             ".lt img{border-radius:20px;width:100%;aspect-ratio:4/3;object-fit:cover}"
             "@media (max-width:820px){.lt{grid-template-columns:1fr}}</style>")
head = head.replace("</head>", extra_css + "</head>", 1)

form_start = next(i for i, l in enumerate(lines) if 'id="fragebogen"' in l)
form_end = next(i for i, l in enumerate(lines) if l.startswith("</form></div></div></section>"))
form = "\n".join(lines[form_start:form_end + 1])
tail = "\n".join(lines[form_end + 1:])

# Fragebogen auf Holz/Dach zuschneiden (Feldnamen bleiben gleich, Pabbly-Zuordnung unverändert)
form = rep(form, '<legend>Wozu soll die Website dienen? *</legend>', '<legend>Was fehlt Ihrem Betrieb gerade am meisten? *</legend>')
form = rep(form, 'value="Mehr Anfragen und Kunden" required><span>Mehr Anfragen und Kunden</span>', 'value="Gute Mitarbeiter" required><span>Gute Mitarbeiter</span>')
form = rep(form, 'value="Unternehmen präsentieren" required><span>Unternehmen präsentieren</span>', 'value="Passende Aufträge" required><span>Passende Aufträge</span>')
form = rep(form, 'value="Produkte online verkaufen" required><span>Produkte online verkaufen</span>', 'value="Beides" required><span>Beides</span>')
form = rep(form, 'value="Gründung" required><span>Gründung</span></label><label class="chip"><input type="radio" name="q_groesse" value="Selbstständig (allein)" required><span>Selbstständig (allein)</span></label><label class="chip"><input type="radio" name="q_groesse" value="2 bis 9 Mitarbeiter" required><span>2 bis 9 Mitarbeiter</span>',
           'value="1 bis 4 Mitarbeiter" required><span>1 bis 4 Mitarbeiter</span></label><label class="chip"><input type="radio" name="q_groesse" value="5 bis 9 Mitarbeiter" required><span>5 bis 9 Mitarbeiter</span>')
form = rep(form, '<legend>Wann soll die Website live gehen? *</legend>', '<legend>Wann wollen Sie starten? *</legend>')
form = rep(form, '<legend>Welches Budget planen Sie für die Website ein (einmalig)? *</legend>', '<legend>Welches Budget planen Sie für Website und Anzeigen ein? *</legend>')
form = re.sub(r'<label class="chip"><input type="radio" name="q_budget" value="Unter 600 €".*?(?=</div></fieldset>)',
              '<label class="chip"><input type="radio" name="q_budget" value="Unter 1.500 €" required><span>Unter 1.500 €</span></label>'
              '<label class="chip"><input type="radio" name="q_budget" value="1.500 bis 4.999 €" required><span>1.500 bis 4.999 €</span></label>'
              '<label class="chip"><input type="radio" name="q_budget" value="5.000 € und mehr" required><span>5.000 € und mehr</span></label>'
              '<label class="chip"><input type="radio" name="q_budget" value="Weiß ich noch nicht" required><span>Weiß ich noch nicht</span></label>', form, 1, flags=re.S)
form = rep(form, 'placeholder="z. B. Dachdecker, Kosmetikstudio"', 'placeholder="z. B. Zimmerei, Dachdecker"') if 'Kosmetikstudio' in form else form
form = re.sub(r'<select name="paket">.*?</select>',
              '<select name="paket"><option>Leuchtturm-System (empfohlen)</option><option>Website-Neubau</option><option>Weiß ich noch nicht</option></select>', form, 1, flags=re.S)
form = rep(form, 'wie meine Website mehr Anfragen bringt.', 'wie mein Betrieb über die Website gute Leute und Aufträge gewinnt.')
form = rep(form, 'Füllen Sie den Fragebogen aus, wir melden uns mit Ihrem Entwurf. Kostenlos und unverbindlich.',
           'Fünf Minuten Fragebogen, dann bauen wir Ihre neue Startseite. Kostenlos und unverbindlich. Danach zeigen wir sie Ihnen in 15 Minuten.')

body = """<header><div class="wrap"><a class="logo" href="../"><span class="l1">HIGH LEVEL</span><span class="l2">PERFORMANCE</span><span class="sig">by Victor</span></a><a class="btn btn-acc" href="#fragebogen">Entwurf anfordern</a></div></header>
<main>
<div class="hero"><div class="wrap"><div class="txt">
<span class="kick">FÜR ZIMMEREI, HOLZBAU UND DACHDECKER IM NORDWESTEN</span><h1>Volle Auftragsbücher,<br><em>aber keine Leute?</em></h1><p class="lead">Wir holen Ihrem Betrieb gute Leute und passende Aufträge. Mit einer Website, über die man sich in 60 Sekunden bewirbt, und mit Anzeigen, die die richtigen Leute dorthin bringen. Ihr Entwurf ist in 24 Stunden fertig, kostenlos.</p>
<div class="ctas"><a class="btn btn-acc" href="#fragebogen">Kostenlosen Entwurf anfordern</a><a class="btn btn-line" href="#system">So funktioniert es</a></div>
<div class="note"><span>Entwurf in 24 Stunden</span><span>Erst sehen, dann zahlen</span><span>Ergebnis oder Geld zurück</span></div></div>
<div class="vik"><span class="glow"></span><img class="me" src="../assets/victor-hemd-v1.webp" width="900" height="1374" alt="Viktor Fehl, Gründer von High Level Performance"><div class="chip c1"><i>+1</i><div>Neue Bewerbung<small>in 60 Sekunden übers Handy</small></div></div><div class="chip c2"><i>●</i><div>Neue Anfrage<small>direkt auf Ihr Handy</small></div></div><div class="chip c3"><i>▶</i><div>Anzeige läuft<small>Facebook und Instagram</small></div></div><div class="ph"><img src="../assets/ref_business_m.jpg" alt="Beispiel-Website auf dem Handy"></div></div>
</div></div>
<section class="alt"><div class="wrap"><span class="kick">KENNEN SIE DAS?</span><h2 style="margin-top:14px">Der Chef steht selbst auf dem Dach. <em>Und das Telefon klingelt trotzdem.</em></h2><p class="sub">Arbeit wäre genug da. Aber gute Zimmerer und Dachdecker bewerben sich nicht von allein, schon gar nicht mit Anschreiben und Lebenslauf. Jeder Auftrag, den Sie schieben oder absagen, geht an den Betrieb nebenan.</p><div class="steps">
<div class="step"><span class="n">LEUTE</span><h3>Die Stelle ist seit Monaten offen.</h3><p>Die Guten haben schon einen Job. Sie wechseln nur, wenn es einfach geht: Handy raus, ein paar Fragen, fertig. Genau so bauen wir Ihre Karriereseite.</p></div>
<div class="step"><span class="n">AUFTRÄGE</span><h3>Neue Kunden kommen nur über Empfehlung.</h3><p>Mal zu viel, mal Flaute. Wer Sie googelt, findet eine alte Seite ohne Projekte und ruft den Nächsten an.</p></div>
<div class="step"><span class="n">ZEIT</span><h3>Abends sitzen Sie noch im Büro.</h3><p>Bewerbungen, Anfragen, Rückrufe. Wir sorgen dafür, dass alles sortiert auf Ihrem Handy landet und nichts verloren geht.</p></div>
</div><div class="ctas" style="margin-top:34px"><a class="btn btn-acc" href="#fragebogen">Kostenlosen Entwurf anfordern</a></div></div></section>
<section class="blue"><div class="wrap"><span class="kick" style="color:#38C8FF">DAS ERGEBNIS</span><h2 style="margin-top:14px">30 Anfragen. <em>4 neue Mitarbeiter.</em></h2><p>So lief es bei einer Zimmerei aus dem Emsland: neue Website mit Karriereseite, dazu Anzeigen bei Facebook und Instagram. Daraus kamen 30 Anfragen und 4 neue Mitarbeiter.</p><p class="gk" style="margin-left:0"><b>Marketing ohne Risiko.</b><br><b>Erst sehen, dann zahlen:</b> Ihr Entwurf ist kostenlos. Gefällt Ihnen die fertige Website nicht, zahlen Sie nichts.<br><b>Ergebnis oder Geld zurück:</b> Kommt in den ersten 30 Tagen nach dem Start keine passende Bewerbung oder Anfrage, bekommen Sie Ihre erste Monatsgebühr zurück, und wir arbeiten trotzdem weiter. Bedingung: Ihre Anzeigen laufen mit dem vereinbarten Budget, und Sie rufen innerhalb von 48 Stunden zurück. Setup und Werbebudget sind davon ausgenommen.</p></div></section>
<section><div class="wrap vid"><div><span class="kick">SICHTBARKEIT UND WEBSITES, DIE SELBST VERKAUFEN</span><h2 style="margin-top:14px">Ihr Betrieb gehört auf den Berg, <em>nicht unter den Tisch.</em></h2><p class="sub">Eine Lampe stellt man nicht unter den Tisch, sondern so, dass alle ihr Licht sehen. Ihr Betrieb hat Können, gute Arbeit und gute Leute. Wir machen das sichtbar, wie ein Leuchtturm: für Kunden und für Fachkräfte. Marketing mit HLP, leicht gemacht.</p><div class="sig"><img src="../assets/team-viktor-b.jpg" alt="Viktor Fehl"><div><b>Viktor Fehl</b><span>Gründer, High Level Performance</span></div></div></div>
<div class="frame"><video controls playsinline preload="metadata" poster="../assets/lp-willkommen-poster.jpg"><source src="../assets/lp-willkommen.mp4" type="video/mp4"></video></div></div></section>
<section class="alt" id="system"><div class="wrap"><h2>Was im Leuchtturm-System <em>für Sie arbeitet.</em></h2><p class="sub">Website, Anzeigen und Betreuung aus einer Hand. Sie bleiben auf der Baustelle.</p><div class="swipe">Wischen für mehr</div><div class="whys">
<div class="why"><img src="../assets/biz-phone-v3.jpg" style="object-position:50% 30%" alt="" loading="lazy"><div class="in"><h3>Bewerbung in 60 Sekunden</h3><p>Karriereseite mit Schnellbewerbung: ein paar Fragen übers Handy, ohne Anschreiben und ohne Lebenslauf. Sie bekommen Name und Nummer.</p></div></div>
<div class="why"><img src="../assets/biz-video-v3.jpg" style="object-position:50% 40%" alt="" loading="lazy"><div class="in"><h3>Bilder und Film in Top-Qualität</h3><p>Ein halber Drehtag bei Ihnen: Fotos vom Team und von Ihren Projekten, dazu ein Recruiting-Film. Gedreht und geschnitten von uns, mit über 15 Jahren Erfahrung in Werbespots, Imagefilm und Marketing.</p></div></div>
<div class="why"><img src="../assets/biz-ads-mix-v1.jpg" style="object-position:50% 40%" alt="" loading="lazy"><div class="in"><h3>Anzeigen, die die Richtigen erreichen</h3><p>Wir schalten Anzeigen bei Facebook und Instagram in Ihrer Region. Auf Bewerber oder auf Aufträge, je nachdem, was gerade fehlt.</p></div></div>
<div class="why"><img src="../assets/biz-sys-anfrage-v1.jpg" style="object-position:50% 30%" alt="" loading="lazy"><div class="in"><h3>Alles direkt aufs Handy</h3><p>Jede Bewerbung und jede Kundenanfrage kommt sofort per SMS und E-Mail. Sie sehen auf einen Blick, wen Sie zurückrufen müssen.</p></div></div>
<div class="why"><img src="../assets/ki-roboter-auto-v1.jpg" style="object-position:80% 55%" alt="" loading="lazy"><div class="in"><h3>KI-Assistent auf der Website</h3><p>Beantwortet Fragen zu Leistungen und offenen Stellen, auch abends und am Wochenende, und führt Besucher zur Anfrage oder Bewerbung.</p></div></div>
<div class="why"><img src="../assets/team-julian-b.jpg" style="object-position:50% 28%" alt="" loading="lazy"><div class="in"><h3>Alles gehört Ihnen</h3><p>Website, Fotos und Videos gehören Ihrem Betrieb. Hosting, Pflege und ein kurzer Monatsbericht sind dabei, mit festen Ansprechpartnern bei uns in Bersenbrück.</p></div></div>
</div></div></section>
<section><div class="wrap"><h2>So einfach geht's.</h2><p class="sub">Drei Schritte. Ihr Aufwand: 5 Minuten.</p><div class="pics">
<div class="pic"><span class="n">01</span><img src="../assets/biz-ablauf-anfrage-v1.jpg" style="object-position:40% 30%" alt="Fragebogen am Tablet ausfüllen" loading="lazy"><div class="in"><h3>Fragebogen ausfüllen</h3><p>5 Minuten: Betrieb, Leistungen, Region und was gerade fehlt.</p></div></div>
<div class="pic"><span class="n">02</span><img src="../assets/ref_business_d.jpg" style="object-position:50% 0" alt="Vorschau einer neuen Startseite" loading="lazy"><div class="in"><h3>Entwurf in 24 Stunden</h3><p>Sie bekommen einen Vorschau-Link zu Ihrer neuen Startseite.</p></div></div>
<div class="pic"><span class="n">03</span><img src="../assets/biz-sys-auftrag-v2.jpg" alt="Handschlag nach dem Gespräch" loading="lazy"><div class="in"><h3>Gespräch in 15 Minuten</h3><p>Wir zeigen Ihnen den Entwurf und klären, was Ihr Betrieb braucht. Dann entscheiden Sie.</p></div></div>
</div></div></section>
<section class="blue" id="pakete"><div class="wrap"><span class="kick" style="color:#38C8FF">ZWEI WEGE</span><h2 style="margin-top:14px">Was passt <em>zu Ihrem Betrieb?</em></h2><p>Welcher Weg passt und was er kostet, klären wir nach Ihrem Entwurf im kostenlosen Gespräch. Ehrlich, auch wenn es nicht passt.</p><div class="swipe">Wischen für beide Wege</div><div class="plans p2">
<div class="plan"><h3>Website-Neubau</h3><p class="mon">Die neue Website für Ihren Betrieb.</p><ul><li>Website neu oder Umbau der alten</li><li>Ihre Projekte und Leistungen gut sichtbar</li><li>Anfrageformular, Anfragen aufs Handy</li><li>Google-Unternehmensprofil</li><li>Hosting und Pflege</li></ul><a class="btn btn-line" href="#fragebogen">Entwurf anfordern</a></div>
<div class="plan top"><span class="badge">Empfohlen</span><h3>Leuchtturm-System</h3><p class="mon">Gute Leute und passende Aufträge, Monat für Monat.</p><ul><li>Alles aus Website-Neubau</li><li>Karriereseite mit Bewerbung in 60 Sekunden</li><li>Halber Drehtag mit Fotos und Recruiting-Film</li><li>Live 14 Tage nach dem Dreh</li><li>Erst sehen, dann zahlen</li><li>Ergebnis oder Geld zurück (30 Tage)</li><li>Anzeigen bei Facebook und Instagram</li><li>Zwei neue Anzeigen-Motive im Monat</li><li>KI-Assistent und Monatsbericht</li></ul><a class="btn btn-acc" href="#fragebogen">Entwurf anfordern</a></div>
</div><p class="gk"><b>Gründungskunden:</b> Die ersten drei Betriebe bekommen das Leuchtturm-System zu Sonderkonditionen. Im Gegenzug dürfen wir ihre Ergebnisse als Fallstudie zeigen. Das Werbebudget zahlen Sie immer direkt an Meta.</p></div></section>
<section class="fq"><div class="wrap"><span class="kick" style="color:#38C8FF">FAQ</span><h2 style="margin-top:14px">Ihre Fragen.</h2><div class="faq">
<details><summary>Was kostet der Entwurf?</summary><p>Nichts. Sie sehen Ihre neue Startseite, bevor Sie irgendetwas entscheiden.</p></details>
<details><summary>Was kostet das Leuchtturm-System?</summary><p>Es gibt einen Einmalbetrag für Aufbau und Dreh und einen Monatsbetrag für Anzeigen, Betreuung und Pflege. Den Preis nennen wir im Gespräch, er hängt von Größe und Region ab. Das Werbebudget zahlen Sie direkt an Meta.</p></details>
<details><summary>Was, wenn es nicht klappt?</summary><p>Dann tragen wir das Risiko. Erst sehen, dann zahlen: Gefällt Ihnen die fertige Website nicht, zahlen Sie nichts. Ergebnis oder Geld zurück: Kommt in den ersten 30 Tagen nach dem Start keine passende Bewerbung oder Anfrage, bekommen Sie Ihre erste Monatsgebühr zurück, und wir arbeiten trotzdem weiter. Bedingung: Ihre Anzeigen laufen mit dem vereinbarten Budget, und Sie rufen innerhalb von 48 Stunden zurück. Setup und Werbebudget sind davon ausgenommen.</p></details>
<details><summary>Wie schnell geht das?</summary><p>Ihr Entwurf kommt in 24 Stunden. Nach dem Drehtag sind Website, Karriereseite und Anzeigen spätestens in 14 Tagen live.</p></details>
<details><summary>Was brauchen Sie von mir?</summary><p>Ihre Leistungen, Ihre Region und Ihr Logo. Fotos und Video machen wir beim Dreh selbst.</p></details>
<details><summary>Wie lange binde ich mich?</summary><p>Der Website-Neubau ist ein Einmalprojekt plus Pflege. Das Leuchtturm-System läuft mindestens 6 Monate, weil Anzeigen Zeit brauchen, bis sie die Richtigen finden.</p></details>
<details><summary>Wem gehören Website, Fotos und Videos?</summary><p>Ihnen. Nach vollständiger Zahlung nutzen Sie alles unbegrenzt, auch wenn wir nicht mehr zusammenarbeiten.</p></details>
</div></div></section>
"""

footer = ('</main>\n<footer><div class="wrap"><span>© 2026 High Level Performance · Koppelstraße 28, 49593 Bersenbrück</span>'
          '<span><a href="../">Startseite</a><a href="../website-fuer-handwerker/">Website für Handwerker</a>'
          '<a href="../impressum/">Impressum</a><a href="../datenschutz/">Datenschutz</a></span></div></footer>')
tail_lines = tail.split("\n")
# alten </main> und Footer der Vorlage verwerfen, Skripte behalten
tail = "\n".join(l for l in tail_lines if not l.startswith("</main>") and not l.startswith("<footer>"))

out = head + "\n" + body + form + "\n" + footer + "\n" + tail
out = re.sub(r"\n<script>\(function\(\)\{var end=new Date\('2026-10-31.*?</script>", "\n", out, flags=re.S) if False else out
dst = root / "handwerk"
dst.mkdir(exist_ok=True)
(dst / "index.html").write_text(out, encoding="utf-8")
if not (dst / "danke").exists():
    shutil.copytree(root / "website-business/danke", dst / "danke")
print("ok", len(out))
