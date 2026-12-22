#!/usr/bin/env python3
"""Baut /handwerk-neu/ (Design im Stil hears.com) aus den Inhalten von /handwerk/.
Formular und Skripte werden 1:1 aus handwerk/index.html übernommen."""
import re, shutil, pathlib

R = pathlib.Path(__file__).resolve().parent.parent
src = (R / "handwerk/index.html").read_text()

form = re.search(r'<div class="formbox">.*?</form></div>', src, re.S).group(0)
scripts = src[src.index("</footer>") + len("</footer>"):]
scripts = scripts.replace("</body></html>", "")
metricool = re.search(r'<script>function loadScript.*?</script>', src, re.S).group(0)

CSS = r"""
@font-face{font-family:IT;src:url(../assets/fonts/inter-tight-latin-300-normal.woff2) format("woff2");font-weight:300;font-display:swap}
@font-face{font-family:IT;src:url(../assets/fonts/inter-tight-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:IT;src:url(../assets/fonts/inter-tight-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:IT;src:url(../assets/fonts/inter-tight-latin-600-normal.woff2) format("woff2");font-weight:600;font-display:swap}
:root{--ink:#111;--mut:#6b6b6b;--soft:#f3f3f3;--line:#e6e6e6;--acc:#1877F2;--acc2:#38C8FF;--grad:linear-gradient(90deg,#1877F2,#38C8FF)}
*{box-sizing:border-box;margin:0;min-width:0}html{scroll-behavior:smooth}
body{background:#fff;color:var(--ink);font:400 16px/1.55 IT,"Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
img,video{max-width:100%;display:block}a{color:inherit}
.w{width:min(1320px,100% - 48px);margin-inline:auto}
h1,h2,h3{font-weight:400;letter-spacing:-.035em;line-height:1.05}
h2{font-size:clamp(32px,4.2vw,56px)}
.g{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{color:var(--mut);font-size:17px;max-width:56ch;margin-top:14px}
.pill{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 28px;border-radius:999px;font:500 14px IT,sans-serif;letter-spacing:.04em;text-transform:uppercase;text-decoration:none;border:0;cursor:pointer;transition:transform .2s,background .2s}
.pill:hover{transform:translateY(-1px)}
.p-w{background:#fff;color:#111}.p-b{background:#111;color:#fff}.p-o{background:#fff;color:var(--acc);box-shadow:0 0 0 1px var(--line),0 8px 24px -12px rgba(0,0,0,.25)}
.top{background:var(--grad);color:#fff;text-align:center;font:600 13px IT;letter-spacing:.06em;text-transform:uppercase;padding:9px 12px}
header{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.92);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
header .w{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:66px}
nav a{font-size:13px;text-transform:uppercase;letter-spacing:.04em;text-decoration:none;margin-right:26px}
nav a:hover{color:var(--acc)}
.logo{display:inline-flex;flex-direction:column;line-height:1;text-decoration:none;color:#0B1630;justify-self:center}
.logo b{font:900 19px Poppins,"Helvetica Neue",Arial,sans-serif;letter-spacing:.01em}
.logo span{font:500 9px Poppins,Arial,sans-serif;letter-spacing:.42em;opacity:.8}
header .pill{justify-self:end;min-height:40px;padding:0 20px;font-size:12px}
@media (max-width:820px){nav{display:none}header .w{grid-template-columns:auto 1fr}.logo{justify-self:start}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""

HTML = f"""<!doctype html><html lang="de"><head><script>if(location.protocol==="http:"&&/highlevel-performance\\.de$/.test(location.hostname))location.replace("https://"+location.host+location.pathname+location.search+location.hash)</script><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Gute Leute und Aufträge für Zimmereien | High Level Performance</title>
<meta name="description" content="Das Leuchtturm-System für Zimmereien und Holzbau im Nordwesten: Website mit Bewerbung in 60 Sekunden plus Anzeigen. Kostenloser Entwurf in 24 Stunden.">
<meta name="robots" content="noindex,nofollow">
<link rel="preload" href="../assets/fonts/inter-tight-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>@import url("../assets/fonts.css");{CSS}</style>{metricool}</head><body>
<div class="top">Kostenloser Entwurf in 24 Stunden · Erst sehen, dann zahlen</div>
<header><div class="w"><nav><a href="#system">Leistungen</a><a href="#ergebnis">Ergebnis</a><a href="#pakete">Pakete</a><a href="#faq">Fragen</a></nav><a class="logo" href="../"><b>HIGH LEVEL</b><span>PERFORMANCE</span></a><a class="pill p-b" href="#fragebogen">Entwurf anfordern</a></div></header>
<main>

<style>
.hero{{position:relative;height:min(88vh,820px);min-height:560px;color:#fff;overflow:hidden;background:#222}}
.hero video,.hero>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.hero::after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.62),rgba(0,0,0,.15) 60%),linear-gradient(0deg,rgba(0,0,0,.45),transparent 45%)}}
.hero .w{{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:56px}}
.hero h1{{font-size:clamp(40px,5.6vw,80px);font-weight:300;max-width:13ch}}
.hero p{{font-size:clamp(16px,1.4vw,19px);max-width:46ch;margin-top:18px;opacity:.9}}
.hero .pill{{margin-top:28px;align-self:flex-start}}
.proof{{margin-top:22px;font-size:14px;opacity:.9;display:flex;gap:10px;align-items:center;flex-wrap:wrap}}
.proof i{{font-style:normal;width:8px;height:8px;border-radius:50%;background:var(--acc2);box-shadow:0 0 0 4px rgba(56,200,255,.25)}}
</style>
<section class="hero"><video autoplay muted loop playsinline preload="metadata" poster="../assets/vm-hero.jpg"><source src="../assets/vm-hero.mp4" type="video/mp4"></video>
<div class="w"><h1>Mehr Aufträge. Und die Leute dafür.</h1><p>Für Zimmereien im Nordwesten: eine Website, über die man sich in 60 Sekunden bewirbt, und Anzeigen, die die richtigen Leute dorthin bringen.</p>
<a class="pill p-w" href="#fragebogen">Kostenlosen Entwurf anfordern</a>
<div class="proof"><i></i>V. Meier Zimmerei: 30 Anfragen und 4 neue Mitarbeiter</div></div></section>

<style>
.sec{{padding:110px 0}}.sec.s{{padding:80px 0}}
.head{{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:34px}}
.head a{{font-size:15px;text-decoration:none}}
.cards{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}}
.card img{{border-radius:14px;aspect-ratio:16/11;width:100%;object-fit:cover}}
.card .lb{{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-top:14px;font-size:16px}}
.card p{{color:var(--mut);font-size:15px;margin-top:6px;max-width:40ch}}
@media (max-width:820px){{.cards{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;padding-bottom:8px}}.card{{flex:0 0 82%;scroll-snap-align:start}}}}
</style>
<section class="sec"><div class="w"><div class="head"><h2>Was fehlt Ihrem Betrieb gerade?</h2><a href="#fragebogen">Entwurf anfordern &rarr;</a></div>
<div class="cards">
<a class="card" href="#fragebogen" style="text-decoration:none"><img src="../assets/vm-team.jpg" alt="Zimmerer von V. Meier mit Bauplan" loading="lazy"><div class="lb"><span>Gute Leute</span><span>&rarr;</span></div><p>Die Stelle ist seit Monaten offen. Die Guten wechseln nur, wenn es einfach geht: Handy raus, ein paar Fragen, fertig.</p></a>
<a class="card" href="#fragebogen" style="text-decoration:none"><img src="../assets/vm-p05.jpg" alt="Dachstuhl von V. Meier im Bau" loading="lazy"><div class="lb"><span>Passende Aufträge</span><span>&rarr;</span></div><p>Neue Kunden kommen nur über Empfehlung. Wer Sie googelt, findet eine alte Seite ohne Projekte und ruft den Nächsten an.</p></a>
<a class="card" href="#fragebogen" style="text-decoration:none"><img src="../assets/vm-buero.jpg" alt="Büro bei V. Meier" loading="lazy"><div class="lb"><span>Zeit für den Betrieb</span><span>&rarr;</span></div><p>Abends sitzen Sie noch im Büro. Wir sorgen dafür, dass alles sortiert auf Ihrem Handy landet.</p></a>
</div></div></section>

<style>
.split{{display:grid;grid-template-columns:1.1fr .9fr;gap:60px;align-items:start}}
.split .l{{position:sticky;top:110px}}
.split .l img{{border-radius:14px;margin-top:34px;aspect-ratio:4/3;object-fit:cover;width:100%}}
.feat{{border-left:4px solid var(--line);padding:4px 0 4px 22px;margin-bottom:30px;transition:border-color .3s}}
.feat:hover,.feat.on{{border-color:var(--acc)}}
.feat h3{{font-size:clamp(24px,2.3vw,32px)}}
.feat p{{color:var(--mut);margin-top:8px;max-width:44ch}}
@media (max-width:900px){{.split{{grid-template-columns:1fr;gap:30px}}.split .l{{position:static}}}}
</style>
<section class="sec" id="system" style="padding-top:20px"><div class="w split"><div class="l"><h2>HLP macht Ihren Betrieb <span class="g">sichtbar</span></h2><p class="sub">Website, Anzeigen und Betreuung aus einer Hand. Sie bleiben auf der Baustelle.</p><img src="../assets/vm-abbund.jpg" alt="Abbundanlage bei V. Meier" loading="lazy"></div>
<div class="r">
<div class="feat"><h3>Bewerbung in 60 Sekunden</h3><p>Karriereseite mit Schnellbewerbung: ein paar Fragen übers Handy, ohne Anschreiben und ohne Lebenslauf. Sie bekommen Name und Nummer.</p></div>
<div class="feat"><h3>Bilder und Film in Top-Qualität</h3><p>Ein halber Drehtag bei Ihnen: Fotos vom Team und von Ihren Projekten, dazu ein Recruiting-Film. Gedreht und geschnitten von uns, mit über 15 Jahren Erfahrung.</p></div>
<div class="feat"><h3>Anzeigen, die die Richtigen erreichen</h3><p>Facebook und Instagram in Ihrer Region. Auf Bewerber oder auf Aufträge, je nachdem, was gerade fehlt.</p></div>
<div class="feat"><h3>Alles direkt aufs Handy</h3><p>Jede Bewerbung und jede Anfrage kommt sofort per SMS und E-Mail. Sie sehen auf einen Blick, wen Sie zurückrufen.</p></div>
<div class="feat"><h3>KI-Assistent auf der Website</h3><p>Beantwortet Fragen zu Leistungen und offenen Stellen, auch abends und am Wochenende.</p></div>
<div class="feat"><h3>Alles gehört Ihnen</h3><p>Website, Fotos und Videos gehören Ihrem Betrieb. Hosting, Pflege und Monatsbericht sind dabei, mit festen Ansprechpartnern in Bersenbrück.</p></div>
</div></div></section>

<style>
.panel{{background:#1877F2;background:linear-gradient(135deg,#0f5fd0,#1877F2 55%,#38C8FF);border-radius:22px;color:#fff;display:grid;grid-template-columns:1fr 1fr;gap:30px;padding:36px;min-height:520px;overflow:hidden}}
.tabs{{display:inline-flex;background:rgba(0,0,0,.18);border-radius:999px;padding:5px}}
.tabs button{{border:0;background:transparent;color:#fff;font:500 15px IT;padding:10px 20px;border-radius:999px;cursor:pointer;min-height:44px}}
.tabs button[aria-selected=true]{{background:#fff;color:#111}}
.box{{background:rgba(0,0,0,.16);border-radius:16px;padding:18px 20px;margin-top:16px;max-width:420px}}
.box b{{font-weight:600}}
.items{{list-style:none;padding:0;margin-top:14px;display:grid;gap:9px}}
.items li{{display:inline-flex;align-items:center;gap:12px;background:rgba(0,0,0,.16);border-radius:999px;padding:8px 18px 8px 8px;width:max-content;max-width:100%;font-size:15px}}
.items li::before{{content:"+";display:grid;place-items:center;width:26px;height:26px;flex:none;border:1px solid rgba(255,255,255,.7);border-radius:50%;font-size:16px}}
.panel .pic{{border-radius:16px;overflow:hidden;align-self:stretch}}
.panel .pic img{{width:100%;height:100%;object-fit:cover}}
.panel small{{display:block;margin-top:18px;opacity:.85;font-size:14px;max-width:46ch}}
@media (max-width:900px){{.panel{{grid-template-columns:1fr;padding:22px}}.panel .pic{{height:280px}}.items li{{width:auto}}}}
</style>
<section class="sec s" id="pakete"><div class="w"><div class="panel"><div>
<div class="tabs" role="tablist"><button role="tab" aria-selected="true" data-t="lt">Leuchtturm-System</button><button role="tab" aria-selected="false" data-t="wn">Website-Neubau</button></div>
<div data-p="lt"><div class="box"><b>Empfohlen.</b> Gute Leute und passende Aufträge, Monat für Monat.</div><ul class="items"><li>Alles aus Website-Neubau</li><li>Karriereseite mit Bewerbung in 60 Sekunden</li><li>Halber Drehtag mit Fotos und Recruiting-Film</li><li>Live 14 Tage nach dem Dreh</li><li>Anzeigen bei Facebook und Instagram</li><li>Zwei neue Anzeigen-Motive im Monat</li><li>KI-Assistent und Monatsbericht</li></ul></div>
<div data-p="wn" hidden><div class="box"><b>Die neue Website</b> für Ihren Betrieb.</div><ul class="items"><li>Website neu oder Umbau der alten</li><li>Ihre Projekte und Leistungen gut sichtbar</li><li>Anfrageformular, Anfragen aufs Handy</li><li>Google-Unternehmensprofil</li><li>Hosting und Pflege</li></ul></div>
<small>Welcher Weg passt und was er kostet, klären wir nach Ihrem Entwurf im kostenlosen Gespräch. Gründungskunden: Die ersten drei Betriebe bekommen das Leuchtturm-System zu Sonderkonditionen und wir dürfen ihre Ergebnisse zeigen.</small>
<a class="pill p-w" href="#fragebogen" style="margin-top:22px">Entwurf anfordern</a></div>
<div class="pic"><img src="../assets/vm-p08.jpg" alt="Dachstuhl von V. Meier" loading="lazy"></div></div></div></section>

<style>
.res{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:40px}}
.res div{{background:var(--soft);border-radius:16px;padding:28px}}
.res b{{display:block;font-weight:300;font-size:clamp(56px,7vw,96px);letter-spacing:-.05em;line-height:1}}
.res span{{color:var(--mut);display:block;margin-top:10px}}
.res .lg{{display:grid;place-items:center;background:#fff;border:1px solid var(--line)}}
.res .lg img{{max-width:220px}}
@media (max-width:820px){{.res{{grid-template-columns:1fr}}}}
</style>
<section class="sec" id="ergebnis"><div class="w" style="text-align:center"><h2>Das Ergebnis bei V. Meier</h2><p class="sub" style="margin-inline:auto">Neue Website mit Karriereseite, dazu Anzeigen bei Facebook und Instagram.</p>
<div class="res" style="text-align:left"><div><b class="g">30</b><span>Anfragen über Website und Anzeigen</span></div><div><b class="g">4</b><span>neue Mitarbeiter</span></div><div class="lg"><img src="../assets/ref-vmeier.webp" alt="V. Meier Zimmerei und Holzbau"></div></div></div></section>

<style>
.dark{{background:#111 url(../assets/vm-halle.jpg) right center/cover;border-radius:22px;color:#fff;padding:54px 40px;position:relative;overflow:hidden}}
.dark::before{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#111 35%,rgba(17,17,17,.4))}}
.dark>*{{position:relative}}
.dark h2{{font-size:clamp(28px,3vw,40px)}}
.dark p{{opacity:.85;max-width:52ch;margin-top:14px}}
.dark .pill{{margin-top:24px}}
.dark small{{display:block;margin-top:16px;opacity:.7;font-size:13px}}
</style>
<section class="sec s" style="padding-top:0"><div class="w"><div class="dark"><h2>30-Tage-<span class="g">Ergebnis</span>-Garantie</h2><p>Wir arbeiten 30 Tage für Ihren Betrieb. Kommt in dieser Zeit keine passende Bewerbung oder Anfrage, arbeiten wir weitere 30 Tage kostenlos.</p><a class="pill p-w" href="#fragebogen">Entwurf anfordern</a><small>Bedingung: Ihre Anzeigen laufen mit dem vereinbarten Budget, und Sie rufen innerhalb von 48 Stunden zurück. Erst sehen, dann zahlen: Gefällt Ihnen die fertige Website nicht, zahlen Sie nichts.</small></div></div></section>

<style>
.mq{{overflow:hidden;white-space:nowrap;padding:40px 0 10px}}
.mq div{{display:inline-block;animation:mq 30s linear infinite;font-size:clamp(44px,6vw,88px);font-weight:300;letter-spacing:-.04em;color:#cfd4dc}}
.mq span{{margin-right:80px}}
@keyframes mq{{to{{transform:translateX(-50%)}}}}
.vid{{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:center}}
.vid video{{border-radius:18px;width:100%;background:#000}}
.sig{{display:flex;gap:14px;align-items:center;margin-top:26px}}
.sig img{{width:52px;height:52px;border-radius:50%;object-fit:cover}}
.sig span{{display:block;color:var(--mut);font-size:14px}}
@media (max-width:900px){{.vid{{grid-template-columns:1fr;gap:28px}}}}
</style>
<div class="mq" aria-hidden="true"><div><span>Sichtbarkeit und Websites, die selbst verkaufen.</span><span>Marketing mit HLP, leicht gemacht.</span><span>Sichtbarkeit und Websites, die selbst verkaufen.</span><span>Marketing mit HLP, leicht gemacht.</span></div></div>
<section class="sec" style="padding-top:60px"><div class="w vid"><div><h2>Ihr Betrieb gehört auf den Berg, nicht unter den Tisch.</h2><p class="sub">Eine Lampe stellt man nicht unter den Tisch, sondern so, dass alle ihr Licht sehen. Ihr Betrieb hat Können, gute Arbeit und gute Leute. Wir machen das sichtbar, wie ein Leuchtturm: für Kunden und für Fachkräfte.</p>
<div class="sig"><img src="../assets/team-viktor-b.jpg" alt="Viktor Fehl"><div><b style="font-weight:500">Viktor Fehl</b><span>Gründer, High Level Performance</span></div></div></div>
<video controls playsinline preload="metadata" poster="../assets/lp-willkommen-poster.jpg"><source src="../assets/lp-willkommen.mp4" type="video/mp4"></video></div></section>

<style>
.strip{{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 max(24px,(100vw - 1320px)/2) 10px}}
.strip figure{{flex:0 0 clamp(220px,22vw,300px);scroll-snap-align:start;position:relative}}
.strip img{{border-radius:14px;aspect-ratio:3/4;width:100%;object-fit:cover}}
.strip figcaption{{position:absolute;left:14px;bottom:12px;color:#fff;font-size:14px;text-shadow:0 1px 8px rgba(0,0,0,.6)}}
</style>
<section class="sec s" style="padding-top:20px"><div class="w" style="text-align:center;margin-bottom:34px"><h2>Echte Bilder. Echte Betriebe.</h2><p class="sub" style="margin-inline:auto">Kein Stock, keine KI. So sieht Material aus unserem Drehtag aus.</p></div>
<div class="strip">
<figure><img src="../assets/vm-kran.jpg" alt="Holzrahmenbau am Kran" loading="lazy"><figcaption>Holzrahmenbau</figcaption></figure>
<figure><img src="../assets/vm-chef.jpg" alt="Chef prüft Holz" loading="lazy" style="object-position:40% 50%"><figcaption>Abbund</figcaption></figure>
<figure><img src="../assets/vm-p01.jpg" alt="Dachstuhl" loading="lazy"><figcaption>Dachstuhl</figcaption></figure>
<figure><img src="../assets/vm-planung.jpg" alt="Planung im Büro" loading="lazy" style="object-position:30% 50%"><figcaption>Planung</figcaption></figure>
<figure><img src="../assets/vm-p03.jpg" alt="Dachstuhl von oben" loading="lazy"><figcaption>Neubau</figcaption></figure>
<figure><img src="../assets/vm-balken.jpg" alt="Balken in der Halle" loading="lazy"><figcaption>Halle</figcaption></figure>
<figure><img src="../assets/vm-p12.jpg" alt="Fertiges Dach" loading="lazy"><figcaption>Fertig</figcaption></figure>
</div><div style="text-align:center;margin-top:30px"><a class="pill p-o" href="#fragebogen">Entwurf anfordern</a></div></section>

<style>
.steps{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:36px}}
.steps div{{border-top:1px solid #111;padding-top:18px}}
.steps em{{font-style:normal;color:var(--mut);font-size:14px}}
.steps h3{{font-size:26px;margin-top:8px}}
.steps p{{color:var(--mut);margin-top:8px}}
@media (max-width:820px){{.steps{{grid-template-columns:1fr}}}}
.faq{{margin-top:30px;max-width:860px}}
.faq details{{border-bottom:1px solid var(--line)}}
.faq summary{{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;padding:22px 0;font-size:19px;min-height:44px}}
.faq summary::after{{content:"+";font-size:22px;line-height:1}}
.faq details[open] summary::after{{content:"–"}}
.faq summary::-webkit-details-marker{{display:none}}
.faq p{{color:var(--mut);padding-bottom:22px;max-width:70ch}}
</style>
<section class="sec" style="background:var(--soft)"><div class="w"><h2>So einfach geht's.</h2><p class="sub">Drei Schritte. Ihr Aufwand: 5 Minuten.</p>
<div class="steps"><div><em>Schritt 1</em><h3>Fragebogen ausfüllen</h3><p>5 Minuten: Betrieb, Leistungen, Region und was gerade fehlt.</p></div><div><em>Schritt 2</em><h3>Entwurf in 24 Stunden</h3><p>Sie bekommen einen Vorschau-Link zu Ihrer neuen Startseite.</p></div><div><em>Schritt 3</em><h3>Gespräch in 15 Minuten</h3><p>Wir zeigen Ihnen den Entwurf und klären, was Ihr Betrieb braucht. Dann entscheiden Sie.</p></div></div></div></section>

<section class="sec" id="faq"><div class="w"><h2>Ihre Fragen.</h2><div class="faq">
<details><summary>Was kostet der Entwurf?</summary><p>Nichts. Sie sehen Ihre neue Startseite, bevor Sie irgendetwas entscheiden.</p></details>
<details><summary>Was kostet das Leuchtturm-System?</summary><p>Es gibt einen Einmalbetrag für Aufbau und Dreh und einen Monatsbetrag für Anzeigen, Betreuung und Pflege. Den Preis nennen wir im Gespräch, er hängt von Größe und Region ab. Das Werbebudget zahlen Sie direkt an Meta.</p></details>
<details><summary>Was, wenn es nicht klappt?</summary><p>Dann arbeiten wir kostenlos weiter. Kommt in den ersten 30 Tagen keine passende Bewerbung oder Anfrage, arbeiten wir weitere 30 Tage kostenlos. Bedingung: Ihre Anzeigen laufen mit dem vereinbarten Budget, und Sie rufen innerhalb von 48 Stunden zurück. Beim Start gilt: Erst sehen, dann zahlen.</p></details>
<details><summary>Wie schnell geht das?</summary><p>Ihr Entwurf kommt in 24 Stunden. Nach dem Drehtag sind Website, Karriereseite und Anzeigen spätestens in 14 Tagen live.</p></details>
<details><summary>Was brauchen Sie von mir?</summary><p>Ihre Leistungen, Ihre Region und Ihr Logo. Fotos und Video machen wir beim Dreh selbst.</p></details>
<details><summary>Wie lange binde ich mich?</summary><p>Der Website-Neubau ist ein Einmalprojekt plus Pflege. Das Leuchtturm-System läuft mindestens 6 Monate, weil Anzeigen Zeit brauchen, bis sie die Richtigen finden.</p></details>
<details><summary>Wem gehören Website, Fotos und Videos?</summary><p>Ihnen. Nach vollständiger Zahlung nutzen Sie alles unbegrenzt, auch wenn wir nicht mehr zusammenarbeiten.</p></details>
</div></div></section>

<style>
#fragebogen{{background:var(--soft)}}
.formbox{{background:#fff;border-radius:22px;padding:34px;margin-top:30px;max-width:900px}}
.formbox form{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.formbox .full,.formbox .chk,.formbox button,.formbox .msg,.formbox .quali{{grid-column:1/-1}}
.formbox label{{display:grid;gap:6px;font-size:14px;color:var(--mut)}}
.formbox input[type=text],.formbox input[type=email],.formbox input[type=tel],.formbox textarea,.formbox select{{font:16px IT,sans-serif;padding:14px 16px;border:1px solid var(--line);border-radius:12px;background:#fff;color:#111;width:100%}}
.formbox input:focus,.formbox textarea:focus,.formbox select:focus{{outline:2px solid var(--acc);outline-offset:1px}}
.hp{{position:absolute;left:-9999px}}
.qhead{{font-size:18px;color:#111;margin-bottom:6px}}
.qf{{border:0;padding:0;margin:14px 0 0}}.qf legend{{font-size:15px;color:#111;margin-bottom:10px}}
.qf.err legend{{color:#d33}}
.chips{{display:flex;flex-wrap:wrap;gap:8px}}
.chip input{{position:absolute;opacity:0}}
.chip span{{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--line);color:#111;font-size:15px;cursor:pointer}}
.chip input:checked+span{{background:#111;color:#fff;border-color:#111}}
.chip input:focus-visible+span{{outline:2px solid var(--acc)}}
.qurl{{margin-top:12px}}
.opt summary{{cursor:pointer;color:#111;padding:8px 0}}
.optgrid{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:10px}}
.chk{{display:flex!important;grid-template-columns:none;gap:10px;align-items:flex-start;color:var(--mut)}}
.chk input{{margin-top:4px;width:18px;height:18px;flex:none}}
.formbox button{{justify-self:start}}
.msg{{color:#111}}
[hidden]{{display:none!important}}
.formbox .btn{{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 32px;border-radius:999px;border:0;background:#111;color:#fff;font:500 14px IT,sans-serif;letter-spacing:.04em;text-transform:uppercase;cursor:pointer}}
.formbox .btn:disabled{{opacity:.5}}
@media (max-width:700px){{.formbox{{padding:20px}}.formbox form,.optgrid{{grid-template-columns:1fr}}}}
footer{{background:#f7f7f7;padding:50px 0;font-size:14px;color:var(--mut)}}
footer .w{{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}}
footer a{{margin-left:18px;text-decoration:none}}footer a:hover{{color:#111}}
</style>
<section class="sec" id="fragebogen"><div class="w"><h2>Ihr Entwurf. <span class="g">In 24 Stunden.</span></h2><p class="sub">Fünf Minuten Fragebogen, dann bauen wir Ihre neue Startseite. Kostenlos und unverbindlich. Danach zeigen wir sie Ihnen in 15 Minuten.</p>
{form}</div></section>
</main>
<footer><div class="w"><span>© 2026 High Level Performance · Koppelstraße 28, 49593 Bersenbrück</span><span><a href="../">Startseite</a><a href="../impressum/">Impressum</a><a href="../datenschutz/">Datenschutz</a></span></div></footer>
<script>{{const t=document.querySelectorAll('.tabs button');t.forEach(b=>b.addEventListener('click',()=>{{t.forEach(x=>x.setAttribute('aria-selected',x===b));document.querySelectorAll('[data-p]').forEach(p=>p.hidden=p.dataset.p!==b.dataset.t)}}));
const fs=document.querySelectorAll('.feat');const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('on',e.isIntersecting)),{{rootMargin:'-45% 0px -45% 0px'}});fs.forEach(f=>io.observe(f));}}</script>
{scripts}</body></html>"""

out = R / "handwerk-neu"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(HTML)
(out / "danke").mkdir(exist_ok=True)
shutil.copy(R / "handwerk/danke/index.html", out / "danke/index.html")
print("ok", len(HTML))
