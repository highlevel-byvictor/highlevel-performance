#!/usr/bin/env python3
"""Baut die Landingpages im Stil hears.com:
  /handwerk-neu/  (Zimmerer)   Formular + Skripte aus handwerk/index.html
  /website-neu/   (alle)       Formular + Skripte aus website-business/index.html
Live seit 23.12.2026; alte Versionen liegen unter /handwerk-alt/ und /website-business-alt/."""
import re, shutil, pathlib

R = pathlib.Path(__file__).resolve().parent.parent

def parts(path, form_start, form_wrap):
    s = (R / path).read_text()
    i = s.index(form_start)
    e = s.index("</form>", i) + len("</form>")
    form = s[i:e]
    if form_wrap:
        form = '<div class="formbox">' + form + "</div>"
    else:
        form = form + "</div>"  # form_start beginnt bei <div class="formbox">
    scripts = s[s.index("</footer>") + len("</footer>"):].replace("</body></html>", "").replace("</body>", "").replace("</html>", "")
    scripts = re.sub(r"<script>\(function\(\)\{var p=document.getElementById\('prog'\).*?</script>", "", scripts, flags=re.S)
    scripts = re.sub(r'<div id="stick">.*?</div>', "", scripts, flags=re.S)
    m = re.search(r'<script>function loadScript.*?</script>', s, re.S)
    return form, scripts, (m.group(0) if m else "")

BLAU = '\n/* Haupt-Buttons immer im HLP-Blau */\n.pill,.formbox .btn{background:#1877F2;color:#fff;border-color:#1877F2}\n.pill:hover,.formbox .btn:hover{background:#0F66D8}\n.panel .pill{box-shadow:0 0 0 2px #fff}\n'


def seo_kopf(c):
    """Vorschaubild und strukturierte Daten; Firmendaten kommen aus webdesign-osnabrueck/."""
    import json, os
    B = "https://www.highlevel-performance.de/"; u = f'{B}{c["slug"]}/'
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "webdesign-osnabrueck", "index.html"), encoding="utf-8").read()
    org = next(g for g in json.loads(re.search(r'ld\+json">(.*?)</script>', src, re.S).group(1))["@graph"] if g["@type"] == "ProfessionalService")
    plain = lambda x: re.sub("<[^>]+>", "", x)
    svc = "Websites und Anzeigen für Zimmereien" if c["slug"] == "handwerk" else "Websites und Onlineshops für Betriebe"
    g = [org, {"@type": "WebPage", "@id": u, "url": u, "name": c["title"], "description": c["desc"], "inLanguage": "de-DE", "about": {"@id": B + "#organisation"}},
         {"@type": "Service", "name": svc, "serviceType": "Webdesign", "provider": {"@id": B + "#organisation"}, "url": u},
         {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in c["faq"]]}]
    return (f'<meta property="og:type" content="website"><meta property="og:url" content="{u}"><meta property="og:title" content="{c["title"]}"><meta property="og:description" content="{c["desc"]}">'
            f'<meta property="og:image" content="{B}assets/{c["hero_img"]}"><meta property="og:locale" content="de_DE"><meta name="twitter:card" content="summary_large_image">'
            '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + '</script>')


CSS = r"""
@font-face{font-family:IT;src:url(../assets/fonts/inter-tight-latin-300-normal.woff2) format("woff2");font-weight:300;font-display:swap}
@font-face{font-family:IT;src:url(../assets/fonts/inter-tight-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:IT;src:url(../assets/fonts/inter-tight-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:IT;src:url(../assets/fonts/inter-tight-latin-600-normal.woff2) format("woff2");font-weight:600;font-display:swap}
:root{--ink:#111;--mut:#6b6b6b;--soft:#f3f3f3;--line:#e6e6e6;--acc:#1877F2;--acc2:#38C8FF;--grad:linear-gradient(90deg,#1877F2,#38C8FF);--brand:"Poppins","Helvetica Neue",Arial,sans-serif;--sigf:"Mr Dafoe","Brush Script MT",cursive}
*{box-sizing:border-box;margin:0;min-width:0}html{scroll-behavior:smooth;scroll-padding-top:80px}
body{background:#fff;color:var(--ink);font:400 16px/1.55 IT,"Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
img,video{max-width:100%;display:block}a{color:inherit}
.w{width:min(1320px,100% - 48px);margin-inline:auto}
h1,h2,h3{font-weight:400;letter-spacing:-.035em;line-height:1.05}
h2{font-size:clamp(32px,4.2vw,56px)}
.g{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{color:var(--mut);font-size:17px;max-width:56ch;margin-top:14px}
.pill{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 28px;border-radius:999px;font:500 14px IT,sans-serif;letter-spacing:.04em;text-transform:uppercase;text-decoration:none;border:0;cursor:pointer;transition:transform .2s}
.pill:hover{transform:translateY(-1px)}
.p-w{background:#fff;color:#111}.p-b{background:#111;color:#fff}.p-o{background:#fff;color:var(--acc);box-shadow:0 0 0 1px var(--line),0 8px 24px -12px rgba(0,0,0,.25)}
.top{background:var(--grad);color:#fff;text-align:center;font:600 13px IT;letter-spacing:.06em;text-transform:uppercase;padding:9px 12px}
header{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.92);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
header .w{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:70px}
nav a{font-size:13px;text-transform:uppercase;letter-spacing:.04em;text-decoration:none;margin-right:26px}nav a:hover{color:var(--acc)}
.logo{display:inline-flex;flex-direction:column;line-height:1;text-decoration:none;gap:2px;color:#0B1630;justify-self:center}
.logo .l1{font-family:var(--brand);font-weight:900;font-size:20px;letter-spacing:.01em}
.logo .l2{font-family:var(--brand);font-weight:500;font-size:9.5px;letter-spacing:.42em;opacity:.8}
.logo .sig{font-family:var(--sigf);font-size:22px;line-height:.6;align-self:flex-end;margin-top:-2px;margin-right:-6px;color:var(--acc)}
header .pill{justify-self:end;min-height:40px;padding:0 20px;font-size:12px}
@media (max-width:820px){nav{display:none}header .w{grid-template-columns:auto 1fr}.logo{justify-self:start}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.hero{position:relative;height:min(86vh,800px);min-height:560px;color:#fff;overflow:hidden;background:#222}
.hero>img,.hero>video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:kb 22s ease-out both}
@keyframes kb{from{transform:scale(1.08)}to{transform:scale(1)}}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.65),rgba(0,0,0,.12) 62%),linear-gradient(0deg,rgba(0,0,0,.45),transparent 45%)}
.hero .w{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:56px}
.hero h1{font-size:clamp(40px,5.6vw,80px);font-weight:300;max-width:13ch}
.hero p{font-size:clamp(16px,1.4vw,19px);max-width:46ch;margin-top:18px;opacity:.92}
.hero .pill{margin-top:28px;align-self:flex-start}
.proof{margin-top:22px;font-size:14px;opacity:.92;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.proof i{width:8px;height:8px;border-radius:50%;background:var(--acc2);box-shadow:0 0 0 4px rgba(56,200,255,.25)}
.sec{padding:110px 0}.sec.s{padding:80px 0}
.vid{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:center}
.vid video{border-radius:18px;width:100%;background:#000}
.sig2{display:flex;gap:14px;align-items:center;margin-top:26px}
.sig2 img{width:52px;height:52px;border-radius:50%;object-fit:cover}
.sig2 span{display:block;color:var(--mut);font-size:14px}
.logos{display:flex;flex-wrap:wrap;gap:20px 56px;align-items:center;justify-content:center;margin-top:28px}
.logos img{height:42px;width:auto;object-fit:contain;filter:grayscale(1);opacity:.75}
.head{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:34px}
.head a{font-size:15px;text-decoration:none}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.card{text-decoration:none}
.card img{border-radius:14px;aspect-ratio:16/11;width:100%;object-fit:cover}
.card .lb{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-top:14px;font-size:16px}
.card p{color:var(--mut);font-size:15px;margin-top:6px;max-width:40ch}
.split{display:grid;grid-template-columns:1.1fr .9fr;gap:60px;align-items:start}
.split .l{position:sticky;top:110px}
.split .l img{border-radius:14px;margin-top:34px;aspect-ratio:4/3;object-fit:cover;width:100%}
.feat{border-left:4px solid var(--line);padding:4px 0 4px 22px;margin-bottom:30px;transition:border-color .3s}
.feat:hover,.feat.on{border-color:var(--acc)}
.feat h3{font-size:clamp(24px,2.3vw,32px)}
.feat p{color:var(--mut);margin-top:8px;max-width:44ch}
.panel{background:linear-gradient(135deg,#0f5fd0,#1877F2 55%,#38C8FF);border-radius:22px;color:#fff;display:grid;grid-template-columns:1fr 1fr;gap:30px;padding:36px;min-height:540px;overflow:hidden}
.tabs{display:inline-flex;flex-wrap:wrap;background:rgba(0,0,0,.18);border-radius:28px;padding:5px}
.tabs button{border:0;background:transparent;color:#fff;font:500 15px IT;padding:10px 20px;border-radius:999px;cursor:pointer;min-height:44px}
.tabs button[aria-selected=true]{background:#fff;color:#111}
.box{background:rgba(0,0,0,.16);border-radius:16px;padding:18px 20px;margin-top:16px;max-width:440px}.box b{font-weight:600}
.items{list-style:none;padding:0;margin-top:14px;display:grid;gap:9px}
.items li{display:inline-flex;align-items:center;gap:12px;background:rgba(0,0,0,.16);border-radius:999px;padding:8px 18px 8px 8px;width:max-content;max-width:100%;font-size:15px}
.items li::before{content:"+";display:grid;place-items:center;width:26px;height:26px;flex:none;border:1px solid rgba(255,255,255,.7);border-radius:50%;font-size:16px}
.panel .pic{border-radius:16px;overflow:hidden;align-self:stretch}.panel .pic img{width:100%;height:100%;object-fit:cover}
.panel small{display:block;margin-top:18px;opacity:.88;font-size:14px;max-width:46ch}
.res{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:40px;text-align:left}
.res div{background:var(--soft);border-radius:16px;padding:28px}
.res b{display:block;font-weight:300;font-size:clamp(56px,7vw,96px);letter-spacing:-.05em;line-height:1}
.res span{color:var(--mut);display:block;margin-top:10px}
.res .ph{padding:0;overflow:hidden;min-height:200px}.res .ph img{width:100%;height:100%;object-fit:cover}
.dark{background:#111 var(--bg) right center/cover;border-radius:22px;color:#fff;padding:54px 40px;position:relative;overflow:hidden}
.dark::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#111 35%,rgba(17,17,17,.35))}
.dark>*{position:relative}.dark h2{font-size:clamp(28px,3vw,40px)}
.dark p{opacity:.85;max-width:52ch;margin-top:14px}.dark .pill{margin-top:24px}
.dark small{display:block;margin-top:16px;opacity:.7;font-size:13px;max-width:70ch}
.mq{overflow:hidden;white-space:nowrap;padding:40px 0 10px}
.mq div{display:inline-block;animation:mq 30s linear infinite;font-size:clamp(44px,6vw,88px);font-weight:300;letter-spacing:-.04em;color:#cfd4dc}
.mq span{margin-right:80px}@keyframes mq{to{transform:translateX(-50%)}}
.strip{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 max(24px,(100vw - 1320px)/2) 10px}
.strip figure{flex:0 0 clamp(220px,22vw,300px);scroll-snap-align:start;position:relative}
.strip img{border-radius:14px;aspect-ratio:3/4;width:100%;object-fit:cover}
.strip figcaption{position:absolute;left:14px;bottom:12px;color:#fff;font-size:14px;text-shadow:0 1px 8px rgba(0,0,0,.6)}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:36px}
.steps div{border-top:1px solid #111;padding-top:18px}.steps em{font-style:normal;color:var(--mut);font-size:14px}
.steps h3{font-size:26px;margin-top:8px}.steps p{color:var(--mut);margin-top:8px}
.faq{margin-top:30px;max-width:860px}.faq details{border-bottom:1px solid var(--line)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;padding:22px 0;font-size:19px;min-height:44px}
.faq summary::after{content:"+";font-size:22px;line-height:1}.faq details[open] summary::after{content:"–"}
.faq summary::-webkit-details-marker{display:none}.faq p{color:var(--mut);padding-bottom:22px;max-width:70ch}
#fragebogen{background:var(--soft)}
.formbox{background:#fff;border-radius:22px;padding:34px;margin-top:30px;max-width:900px}
.formbox form{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.formbox form>*{grid-column:1/-1}
.formbox form>label:not(.chk){grid-column:auto}
.formbox label{display:grid;gap:6px;font-size:14px;color:var(--mut)}
.formbox input[type=text],.formbox input[type=email],.formbox input[type=tel],.formbox input[type=url],.formbox textarea,.formbox select{font:16px IT,sans-serif;padding:14px 16px;border:1px solid var(--line);border-radius:12px;background:#fff;color:#111;width:100%}
.formbox input:focus,.formbox textarea:focus,.formbox select:focus{outline:2px solid var(--acc);outline-offset:1px}
.hp{position:absolute!important;left:-9999px}
[hidden]{display:none!important}
.qhead{font-size:18px;color:#111;margin-bottom:6px}
.qf{border:0;padding:0;margin:14px 0 0}.qf legend{font-size:15px;color:#111;margin-bottom:10px}.qf.err legend{color:#d33}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip input,.formbox .chips input{position:absolute;opacity:0}
.chip span{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--line);color:#111;font-size:15px;cursor:pointer}
.chip input:checked+span{background:#111;color:#fff;border-color:#111}
.chip input:focus-visible+span{outline:2px solid var(--acc)}
.opt summary,.formbox details summary{cursor:pointer;color:#111;padding:8px 0}
.optgrid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:10px}
.chk{display:flex!important;gap:10px;align-items:flex-start;color:var(--mut)}
.chk input{margin-top:4px;width:18px;height:18px;flex:none}
.formbox .btn{justify-self:start;display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 32px;border-radius:999px;border:0;background:#111;color:#fff;font:500 14px IT,sans-serif;letter-spacing:.04em;text-transform:uppercase;cursor:pointer}
.formbox .btn:disabled{opacity:.5}
footer{background:#f7f7f7;padding:50px 0;font-size:14px;color:var(--mut)}
footer .w{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}
footer a{margin-left:18px;text-decoration:none}footer a:hover{color:#111}
@media (max-width:900px){.vid,.split{grid-template-columns:1fr;gap:28px}.split .l{position:static}.panel{grid-template-columns:1fr;padding:22px}.panel .pic{height:280px}.items li{width:auto}}
@media (max-width:820px){.cards{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;padding-bottom:8px}.card{flex:0 0 82%;scroll-snap-align:start}.res,.steps{grid-template-columns:1fr}.logos img{height:32px}}
@media (max-width:700px){.formbox{padding:20px}.formbox form,.optgrid{grid-template-columns:1fr}.formbox form>label:not(.chk){grid-column:1/-1}}
"""

JS = """<script>{const t=document.querySelectorAll('.tabs button');t.forEach(b=>b.addEventListener('click',()=>{t.forEach(x=>x.setAttribute('aria-selected',x===b));document.querySelectorAll('[data-p]').forEach(p=>p.hidden=p.dataset.p!==b.dataset.t)}));
const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('on',e.isIntersecting)),{rootMargin:'-45% 0px -45% 0px'});document.querySelectorAll('.feat').forEach(f=>io.observe(f));}</script>"""

LOGO = '<a class="logo" href="../"><span class="l1">HIGH LEVEL</span><span class="l2">PERFORMANCE</span><span class="sig">by Victor</span></a>'

def li(xs): return "".join(f"<li>{x}</li>" for x in xs)

def page(c, form, scripts, metricool):
    cards = "".join(f'<a class="card" href="#fragebogen"><img src="../assets/{i}" alt="{a}" loading="lazy"><div class="lb"><span>{t}</span><span>&rarr;</span></div><p>{p}</p></a>' for i, a, t, p in c["cards"])
    feats = "".join(f'<div class="feat"><h3>{h}</h3><p>{p}</p></div>' for h, p in c["feats"])
    tabs = "".join(f'<button role="tab" aria-selected="{"true" if n == 0 else "false"}" data-t="t{n}">{k["name"]}</button>' for n, k in enumerate(c["pakete"]))
    pans = "".join(f'<div data-p="t{n}"{"" if n == 0 else " hidden"}><div class="box">{k["box"]}</div><ul class="items">{li(k["items"])}</ul></div>' for n, k in enumerate(c["pakete"]))
    strip = "".join(f'<figure><img src="../assets/{i}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>' for i, cap in c["strip"])
    steps = "".join(f'<div><em>Schritt {n+1}</em><h3>{h}</h3><p>{p}</p></div>' for n, (h, p) in enumerate(c["steps"]))
    faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in c["faq"])
    mq = "".join(f"<span>{x}</span>" for x in c["mq"] * 2)
    logos = ""
    if c.get("logos"):
        logos = '<section class="sec s" style="padding:50px 0 0"><div class="w" style="text-align:center"><p style="color:var(--mut);font-size:14px;text-transform:uppercase;letter-spacing:.08em">' + c["logos_title"] + '</p><div class="logos">' + "".join(f'<img src="../assets/{l}" alt="{a}" loading="lazy">' for l, a in c["logos"]) + "</div></div></section>"
    res = ""
    if c.get("res"):
        r = c["res"]
        res = f'<section class="sec" id="ergebnis"><div class="w" style="text-align:center"><h2>{r["h"]}</h2><p class="sub" style="margin-inline:auto">{r["p"]}</p><div class="res">' + "".join(f'<div><b class="g">{n}</b><span>{t}</span></div>' for n, t in r["nums"]) + f'<div class="ph"><img src="../assets/{r["img"]}" alt="" loading="lazy"></div></div></div></section>'
    return f"""<!doctype html><html lang="de"><head><script>if(location.protocol==="http:"&&/highlevel-performance\\.de$/.test(location.hostname))location.replace("https://"+location.host+location.pathname+location.search+location.hash)</script><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{c["title"]}</title><meta name="description" content="{c["desc"]}"><link rel="canonical" href="https://www.highlevel-performance.de/{c["slug"]}/">{seo_kopf(c)}
<link rel="preload" href="../assets/fonts/inter-tight-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/fonts.css"><style>{CSS}{c.get("theme","")}{BLAU}</style>{metricool}</head><body>
<div class="top">Kostenloser Entwurf in 24 Stunden · Erst sehen, dann zahlen</div>
<header><div class="w"><nav>{c["nav"]}</nav>{LOGO}<a class="pill p-b" href="#fragebogen">Entwurf anfordern</a></div></header>
<main>
<section class="hero"><img src="../assets/{c["hero_img"]}" alt="" style="object-position:{c.get("hero_pos","center")}">
<div class="w"><h1>{c["h1"]}</h1><p>{c["lead"]}</p><a class="pill p-w" href="#fragebogen">Kostenlosen Entwurf anfordern</a><div class="proof"><i></i>{c["proof"]}</div></div></section>

<section class="sec" style="padding:80px 0"><div class="w vid"><div><h2>{c["vid_h"]}</h2><p class="sub">{c["vid_p"]}</p>
<div class="sig2"><img src="../assets/team-viktor-b.jpg" alt="Viktor Fehl"><div><b style="font-weight:500">Viktor Fehl</b><span>Gründer, High Level Performance</span></div></div></div>
<video controls playsinline preload="metadata" poster="../assets/lp-willkommen-poster.jpg"><source src="../assets/lp-willkommen.mp4" type="video/mp4"></video></div></section>
{logos}
<section class="sec"><div class="w"><div class="head"><h2>{c["cards_h"]}</h2><a href="#fragebogen">Entwurf anfordern &rarr;</a></div><div class="cards">{cards}</div></div></section>

<section class="sec" id="leistungen" style="padding-top:20px"><div class="w split"><div class="l"><h2>{c["split_h"]}</h2><p class="sub">{c["split_p"]}</p><img src="../assets/{c["split_img"]}" alt="" loading="lazy"></div><div>{feats}</div></div></section>

<section class="sec s" id="pakete"><div class="w"><div class="panel"><div><div class="tabs" role="tablist">{tabs}</div>{pans}
<small>{c["pakete_note"]}</small><a class="pill p-w" href="#fragebogen" style="margin-top:22px">Entwurf anfordern</a></div>
<div class="pic"><img src="../assets/{c["pakete_img"]}" alt="" loading="lazy"></div></div></div></section>
{res}
<section class="sec s" style="padding-top:{"0" if res else "30px"}"><div class="w"><div class="dark" style="--bg:url(../assets/{c["dark_img"]})"><h2>{c["dark_h"]}</h2><p>{c["dark_p"]}</p><a class="pill p-w" href="#fragebogen">Entwurf anfordern</a><small>{c["dark_small"]}</small></div></div></section>

<div class="mq" aria-hidden="true"><div>{mq}</div></div>

<section class="sec s" style="padding-top:50px"><div class="w" style="text-align:center;margin-bottom:34px"><h2>{c["strip_h"]}</h2><p class="sub" style="margin-inline:auto">{c["strip_p"]}</p></div>
<div class="strip">{strip}</div><div style="text-align:center;margin-top:30px"><a class="pill p-o" href="#fragebogen">Entwurf anfordern</a></div></section>

<section class="sec" id="ablauf" style="background:var(--soft)"><div class="w"><h2>So einfach geht's.</h2><p class="sub">Drei Schritte. Ihr Aufwand: 5 Minuten.</p><div class="steps">{steps}</div></div></section>

<section class="sec" id="faq"><div class="w"><h2>Ihre Fragen.</h2><div class="faq">{faq}</div></div></section>

<section class="sec" id="fragebogen"><div class="w"><h2>Ihr Entwurf. <span class="g">In 24 Stunden.</span></h2><p class="sub">Fünf Minuten Fragebogen, dann bauen wir Ihre neue Startseite. Kostenlos und unverbindlich. Danach zeigen wir sie Ihnen in 15 Minuten.</p>
{form}</div></section>
</main>
<footer><div class="w"><span>© 2026 High Level Performance · Koppelstraße 28, 49593 Bersenbrück</span><span><a href="../">Startseite</a><a href="../impressum/">Impressum</a><a href="../datenschutz/">Datenschutz</a></span></div></footer>
{JS}
{scripts}</body></html>"""

STEPS = [("Fragebogen ausfüllen", "5 Minuten: Betrieb, Leistungen, Region und was gerade fehlt."),
         ("Entwurf in 24 Stunden", "Sie bekommen einen Vorschau-Link zu Ihrer neuen Startseite."),
         ("Gespräch in 15 Minuten", "Wir zeigen Ihnen den Entwurf und klären, was Ihr Betrieb braucht. Dann entscheiden Sie.")]
MQ = ["Sichtbarkeit und Websites, die selbst verkaufen.", "Marketing mit HLP, leicht gemacht."]

HANDWERK = dict(
    theme='\n:root{--acc:#9A5B2A;--acc2:#D9A066;--grad:linear-gradient(90deg,#7A4520,#C98B4F 60%,#E2B67E);--soft:#F4EDE3;--line:#E6DCCD;--mut:#6E6458}\nbody{background:#FFFCF7}\nheader{background:rgba(255,252,247,.92);border-bottom-color:var(--line)}\n.panel{background:linear-gradient(135deg,#4A2A12,#7A4520 50%,#B87A44)}\n.p-o{color:#7A4520}\n.dark::before{background:linear-gradient(90deg,#1E140C 35%,rgba(30,20,12,.35))}\n.dark{background-color:#1E140C}\n.proof i{background:#E2B67E;box-shadow:0 0 0 4px rgba(226,182,126,.3)}\n.res div{background:var(--soft)}\n.chip input:checked+span{background:#4A2A12;border-color:#4A2A12}\n.formbox .btn,.p-b{background:#2A1A0E}\nfooter{background:#F4EDE3}\n.mq div{color:#E2D3BF}\n.feat:hover,.feat.on{border-color:#C98B4F}\n',
    slug="handwerk",
    title="Gute Leute und Aufträge für Zimmereien und Holzbau",
    desc="Das Leuchtturm-System für Zimmereien und Holzbau: Website mit Bewerbung in 60 Sekunden plus Anzeigen. Kostenloser Entwurf in 24 Stunden.",
    nav='<a href="#leistungen">Leistungen</a><a href="#ergebnis">Ergebnis</a><a href="#pakete">Pakete</a><a href="#faq">Fragen</a>',
    hero_img="vm-p05.jpg", hero_pos="center 40%",
    h1="Mehr Aufträge. Und die Leute dafür.",
    lead="Für Zimmereien in ganz Deutschland: Wir bauen Ihre Website neu oder um, mit eigenen Fotos und Videos. Auf Wunsch kommt unser Kamerateam zu Ihnen und dreht vor Ort.",
    proof="Zimmerei aus dem Emsland: 30 Anfragen und 4 neue Mitarbeiter",
    vid_h="Ihr Betrieb gehört auf den Berg, nicht unter den Tisch.",
    vid_p="Eine Lampe stellt man nicht unter den Tisch, sondern so, dass alle ihr Licht sehen. Ihr Betrieb hat Können, gute Arbeit und gute Leute. Wir machen das sichtbar, wie ein Leuchtturm: für Kunden und für Fachkräfte.",
    cards_h="Was fehlt Ihrem Betrieb gerade?",
    cards=[("vm-kran.jpg", "Holzrahmenbau am Kran", "Gute Leute", "Die Stelle ist seit Monaten offen. Die Guten wechseln nur, wenn es einfach geht: Handy raus, ein paar Fragen, fertig."),
           ("vm-p03.jpg", "Dachstuhl im Bau", "Passende Aufträge", "Neue Kunden kommen nur über Empfehlung. Wer Sie googelt, findet eine alte Seite ohne Projekte und ruft den Nächsten an."),
           ("vm-buero.jpg", "Büro einer Zimmerei", "Zeit für den Betrieb", "Abends sitzen Sie noch im Büro. Wir sorgen dafür, dass alles sortiert auf Ihrem Handy landet.")],
    split_h='HLP macht Ihren Betrieb <span class="g">sichtbar</span>', split_p="Website, Anzeigen und Betreuung aus einer Hand. Sie bleiben auf der Baustelle.", split_img="vm-abbund.jpg",
    feats=[("Bewerbung in 60 Sekunden", "Karriereseite mit Schnellbewerbung: ein paar Fragen übers Handy, ohne Anschreiben und ohne Lebenslauf. Sie bekommen Name und Nummer."),
           ("Bilder und Film in Top-Qualität", "Ein halber Drehtag bei Ihnen: Fotos vom Team und von Ihren Projekten, dazu ein Recruiting-Film. Gedreht und geschnitten von uns, mit über 15 Jahren Erfahrung."),
           ("Anzeigen, die die Richtigen erreichen", "Facebook und Instagram in Ihrer Region. Auf Bewerber oder auf Aufträge, je nachdem, was gerade fehlt."),
           ("Alles direkt aufs Handy", "Jede Bewerbung und jede Anfrage kommt sofort per SMS und E-Mail. Sie sehen auf einen Blick, wen Sie zurückrufen."),
           ("KI-Assistent auf der Website", "Beantwortet Fragen zu Leistungen und offenen Stellen, auch abends und am Wochenende."),
           ("Alles gehört Ihnen", "Website, Fotos und Videos gehören Ihrem Betrieb. Hosting, Pflege und Monatsbericht sind dabei, mit festen Ansprechpartnern in Bersenbrück.")],
    pakete=[dict(name="Leuchtturm-System", box="<b>Empfohlen.</b> Gute Leute und passende Aufträge, Monat für Monat.", items=["Alles aus Website-Neubau", "Karriereseite mit Bewerbung in 60 Sekunden", "Halber Drehtag mit Fotos und Recruiting-Film", "Live 14 Tage nach dem Dreh", "Anzeigen bei Facebook und Instagram", "Zwei neue Anzeigen-Motive im Monat", "KI-Assistent und Monatsbericht"]),
            dict(name="Website-Neubau", box="<b>Die neue Website</b> für Ihren Betrieb.", items=["Website neu oder Umbau der alten", "Ihre Projekte und Leistungen gut sichtbar", "Anfrageformular, Anfragen aufs Handy", "Google-Unternehmensprofil", "Hosting und Pflege"])],
    pakete_note="Welcher Weg passt und was er kostet, klären wir nach Ihrem Entwurf im kostenlosen Gespräch. Gründungskunden: Die ersten drei Betriebe bekommen das Leuchtturm-System zu Sonderkonditionen, und wir dürfen ihre Ergebnisse zeigen.",
    pakete_img="vm-p08.jpg",
    res=dict(h="Das Ergebnis bei einer Zimmerei aus dem Emsland", p="Neue Website mit Karriereseite, dazu Anzeigen bei Facebook und Instagram.", nums=[("30", "Anfragen über Website und Anzeigen"), ("4", "neue Mitarbeiter")], img="vm-p12.jpg"),
    dark_img="vm-chef.jpg", dark_h='30-Tage-<span class="g">Ergebnis</span>-Garantie',
    dark_p="Wir arbeiten 30 Tage für Ihren Betrieb. Kommt in dieser Zeit keine passende Bewerbung oder Anfrage, arbeiten wir weitere 30 Tage kostenlos.",
    dark_small="Bedingung: Ihre Anzeigen laufen mit dem vereinbarten Budget, und Sie rufen innerhalb von 48 Stunden zurück. Erst sehen, dann zahlen: Gefällt Ihnen die fertige Website nicht, zahlen Sie nichts.",
    mq=MQ, strip_h="Echte Bilder. Echte Betriebe.", strip_p="Kein Stock, keine KI. So sieht Material aus einem unserer Drehtage aus.",
    strip=[("vm-kran.jpg", "Holzrahmenbau"), ("vm-balken.jpg", "Abbund"), ("vm-p01.jpg", "Dachstuhl"), ("vm-planung.jpg", "Planung"), ("vm-p03.jpg", "Neubau"), ("vm-p08.jpg", "Montage"), ("vm-p12.jpg", "Fertig")],
    steps=STEPS,
    faq=[("Was kostet der Entwurf?", "Nichts. Sie sehen Ihre neue Startseite, bevor Sie irgendetwas entscheiden."),
         ("Was kostet das Leuchtturm-System?", "Es gibt einen Einmalbetrag für Aufbau und Dreh und einen Monatsbetrag für Anzeigen, Betreuung und Pflege. Den Preis nennen wir im Gespräch, er hängt von Größe und Region ab. Das Werbebudget zahlen Sie direkt an Meta."),
         ("Was, wenn es nicht klappt?", "Dann arbeiten wir kostenlos weiter. Kommt in den ersten 30 Tagen keine passende Bewerbung oder Anfrage, arbeiten wir weitere 30 Tage kostenlos. Bedingung: Ihre Anzeigen laufen mit dem vereinbarten Budget, und Sie rufen innerhalb von 48 Stunden zurück."),
         ("Wie schnell geht das?", "Ihr Entwurf kommt in 24 Stunden. Nach dem Drehtag sind Website, Karriereseite und Anzeigen spätestens in 14 Tagen live."),
         ("Was brauchen Sie von mir?", "Ihre Leistungen, Ihre Region und Ihr Logo. Fotos und Video machen wir beim Dreh selbst."),
         ("Wie lange binde ich mich?", "Der Website-Neubau ist ein Einmalprojekt plus Pflege. Das Leuchtturm-System läuft mindestens 6 Monate, weil Anzeigen Zeit brauchen, bis sie die Richtigen finden."),
         ("Wem gehören Website, Fotos und Videos?", "Ihnen. Nach vollständiger Zahlung nutzen Sie alles unbegrenzt, auch wenn wir nicht mehr zusammenarbeiten.")],
)

WEBSITE = dict(
    slug="website-business",
    title="Websites, die selbst verkaufen | High Level Performance",
    desc="Websites und Onlineshops für Handwerk, Dienstleister und Händler: mit KI-Assistent, eigenem CRM und Marketingstrategie. Kostenloser Entwurf in 24 Stunden.",
    nav='<a href="#leistungen">Leistungen</a><a href="#pakete">Pakete</a><a href="#ablauf">Ablauf</a><a href="#faq">Fragen</a>',
    hero_img="biz-hero-v3.jpg", hero_pos="70% center",
    h1="Websites, die selbst verkaufen.",
    lead="Für Handwerk, Dienstleister und Händler: hochwertig gebaut, mit KI-Assistent, eigenem CRM und einer Marketingstrategie, die genau zu Ihrem Betrieb passt.",
    proof="Entwurf in 24 Stunden. Erst sehen, dann zahlen.",
    vid_h="Ihre Website arbeitet, während Sie arbeiten.",
    vid_p="Anfragen sammeln, Besucher führen, Anrufe annehmen. Die meisten Websites sind Visitenkarten. Unsere arbeiten wie ein Verkäufer. Sehen Sie es, bevor Sie sich entscheiden.",
    logos_title="Betriebe, die uns vertrauen",
    logos=[("ref-zilm.webp", "Autohaus Zilm"), ("ref-fwk.webp", "Fehl und Kollegen"), ("ref-winderholler.webp", "Winderholler")],
    cards_h="Für wen wir bauen.",
    cards=[("vm-p05.jpg", "Handwerksbetrieb auf der Baustelle", "Handwerk", "Sie stehen auf der Baustelle, das Telefon klingelt. Die Website nimmt die Anfrage auf, Sie rufen zurück, wenn Sie Zeit haben."),
           ("biz-web-v3.jpg", "Dienstleister am Handy", "Dienstleister", "Ihr Kalender lebt von Terminen. Der KI-Assistent beantwortet Fragen und führt Besucher bis zur Anfrage, auch am Wochenende."),
           ("biz-sys-anfrage-v1.jpg", "Händler mit Bestellung am Handy", "Händler und Onlineshops", "Viele schauen, zu wenige kaufen. Ihr Angebot steht ganz vorne, E-Mail-Marketing holt Interessenten zurück.")],
    split_h='Ihre Website lebt. <span class="g">Und sie verkauft.</span>', split_p="Ob Website oder Onlineshop: Wir bauen nicht nur ein schönes Layout, sondern das ganze System dahinter. KI-optimiert nach neuesten Standards.", split_img="biz-ablauf-plan-v2.jpg",
    feats=[("Eigenes CRM", "Jede Anfrage landet mit Name, Telefonnummer und Stand in Ihrem CRM. Sie sehen, woher der Kunde kommt und wen Sie zurückrufen müssen."),
           ("KI-Assistent auf der Website", "Begrüßt Besucher, beantwortet Fragen und führt sie Schritt für Schritt zur Anfrage. Auch nachts und am Wochenende."),
           ("Gefunden bei Google und in der KI", "Saubere Technik, schnelle Ladezeit und Inhalte, die Google und KI-Suchen wie ChatGPT verstehen."),
           ("KI-Telefon-Agent", "Auf Wunsch nimmt er Anrufe an, wenn Sie beim Kunden sind, fragt nach, was gebraucht wird, und trägt Termine ein."),
           ("Social Media verknüpft", "Facebook, Instagram und TikTok laufen live auf Ihrer Website zusammen. Alle Kanäle an einem Ort."),
           ("Feste Ansprechpartner", "Hosting, Sicherheit und Updates übernehmen wir. Bei Fragen erreichen Sie feste Ansprechpartner bei uns in Bersenbrück.")],
    pakete=[dict(name="Start", box="<b>Start.</b> Die professionelle Website, die Anfragen bringt.", items=["Website neu oder Umbau, mit Anfrageformular", "Alle Social-Media-Kanäle verknüpft", "Google-Unternehmensprofil", "Impressum und Datenschutz", "Hosting und Pflege"]),
            dict(name="Smart", box="<b>Smart.</b> Keine Anfrage mehr verpassen, auch abends und am Wochenende.", items=["Alles aus Start", "KI-Assistent beantwortet Kundenfragen", "Social-Media-Beiträge live auf der Website", "Ihr aktuelles Angebot ganz oben", "Jede Anfrage sofort per SMS und E-Mail"]),
            dict(name="Wachstum", box="<b>Empfohlen.</b> Planbar neue Kunden statt nur einer Website.", items=["Alles aus Smart", "CRM: alle Kunden und Anfragen im Blick", "Automatisches E-Mail-Marketing", "Werbung bei Google, Facebook und Instagram", "Videodreh und Telefonservice mit Terminen"]),
            dict(name="Komplett", box="<b>Komplett.</b> Für Betriebe, die schnell wachsen wollen.", items=["Alles aus Wachstum", "Telefon-Roboter rund um die Uhr", "Bis zu 2 Werbespots pro Monat", "Werbung auch auf TikTok", "Verkaufsgespräche durch unser Team"])],
    pakete_note="Welche Stufe passt und was sie kostet, klären wir nach Ihrem Entwurf im kostenlosen Gespräch. Ehrlich, auch wenn es nicht passt.",
    pakete_img="biz-sys-sichtbar-v1.jpg",
    dark_img="biz-video-v3.jpg", dark_h='Erst sehen, <span class="g">dann zahlen.</span>',
    dark_p="Ihr Entwurf kommt in 24 Stunden und kostet nichts. Gefällt Ihnen die fertige Website nicht, zahlen Sie nichts.",
    dark_small="Alles gehört Ihnen: Nach vollständiger Zahlung nutzen Sie Website, Texte und Bilder unbegrenzt.",
    mq=MQ, strip_h="So sieht Werbung für Ihren Betrieb aus.", strip_p="Website, Video und Anzeigen aus einer Hand. Beispiele aus unserer Arbeit.",
    strip=[("story-frank.webp", "Dachdecker"), ("story-jana.webp", "Friseurin"), ("story-michael.webp", "Fensterbauer"), ("biz-sys-sichtbar-v1.jpg", "Videodreh"), ("biz-phone-v3.jpg", "Telefonservice"), ("biz-ads-mix-v1.jpg", "Anzeigen")],
    steps=[("Fragebogen ausfüllen", "5 Minuten: Firma, Leistungen, Region und vorhandene Bilder."), STEPS[1], ("Gespräch in 15 Minuten", "Wir zeigen Ihnen den Entwurf und klären, was Sie brauchen. Dann entscheiden Sie.")],
    faq=[("Was kostet der Entwurf?", "Nichts. Sie sehen Ihre Startseite, bevor Sie etwas zahlen."),
         ("Was brauchen Sie von mir?", "Ihre Leistungen, Ihre Region, Logo und ein paar Fotos. Fehlen Fotos, kümmern wir uns darum."),
         ("Wem gehört die Website?", "Ihnen. Nach vollständiger Zahlung dürfen Sie sie unbegrenzt nutzen."),
         ("Kann ich später etwas ändern lassen?", "Ja. In der Betreuung sind Änderungen enthalten, größere Erweiterungen zum Festpreis."),
         ("Bringt die Website auch Kunden?", "Die Website macht aus Besuchern Anfragen. Für planbare Kunden kombinieren wir sie mit Werbung und Telefonservice."),
         ("Baut ihr auch Onlineshops?", "Ja. Onlineshops mit Bezahlung und Versand, verknüpft mit Social Media und E-Mail-Marketing.")],
)

def build(slug, cfg, src, form_start, wrap, danke):
    form, scripts, met = parts(src, form_start, wrap)
    out = R / slug
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page(cfg, form, scripts, met))
    if (R / danke).exists():
        (out / "danke").mkdir(exist_ok=True)
        shutil.copy(R / danke, out / "danke/index.html")
    print("ok", slug)

build("handwerk", HANDWERK, "handwerk-alt/index.html", '<div class="formbox">', False, "handwerk-alt/danke/index.html")
build("website-business", WEBSITE, "website-business-alt/index.html", '<form id="lpForm"', True, "website-business-alt/danke/index.html")
