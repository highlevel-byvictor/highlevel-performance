#!/usr/bin/env python3
"""Baut die Ortsseiten aus dem Rahmen von webdesign-osnabrueck/. Aufruf im Hauptordner: python3 tools/build_orte.py"""
import json, os, re
from html import escape
B = "https://www.highlevel-performance.de/"
KOSTEN = "Es gibt einen Einmalbetrag für Aufbau und Einrichtung und einen Monatsbetrag für die laufende Betreuung. Den genauen Preis nennen wir im kostenlosen Erstgespräch. Sie sehen den Entwurf, bevor Sie zahlen."
STEPS = [("Fragebogen ausfüllen", "5 Minuten: Betrieb, Leistungen, Region und was gerade fehlt."),
         ("Entwurf in 24 Stunden", "Sie bekommen einen Vorschau-Link zu Ihrer neuen Startseite."),
         ("Gespräch in 15 Minuten", "Wir zeigen Ihnen den Entwurf. Dann entscheiden Sie, ob es weitergeht.")]
ORTE = [
 dict(slug="webdesign-bersenbrueck", ort="Bersenbrück", kick="Webdesign · Samtgemeinde Bersenbrück",
  desc="Webdesign direkt aus Bersenbrück: Websites und Werbung für Betriebe aus der Samtgemeinde. Kostenloser Entwurf in 24 Stunden, erst sehen, dann zahlen.",
  h1="Ihre Webdesign-Agentur <em>direkt in Bersenbrück</em>.",
  lead="Wir sitzen in der Koppelstraße. Sie können vorbeikommen, uns gegenübersitzen und Ihre neue Website am Bildschirm sehen, bevor Sie einen Cent zahlen.",
  s1=("Kein Callcenter, sondern Nachbarn", ["Wer eine Website braucht, landet oft bei einem Anbieter, den er nie zu Gesicht bekommt. Bei uns kennen Sie den Menschen, der Ihre Seite baut, und wissen, wo er sitzt.",
   "Für Fotos und Videos sind die Wege kurz: Wir kommen in Ihre Werkstatt, auf Ihre Baustelle oder in Ihren Laden. Oder Sie kommen zu uns ins Studio."]),
  h2="Was Betriebe aus Bersenbrück bei uns bekommen",
  cards=[("Website mit eigener Marke", "Damit man Ihren Betrieb erkennt und nicht mit dem Nächsten verwechselt."), ("Fotos aus Ihrem Betrieb", "Ihre Leute, Ihre Arbeit, Ihre Maschinen. Aufgenommen hier vor Ort."), ("Werbung im Umkreis", "Anzeigen bei Google, Facebook und Instagram, nur dort, wo Sie auch hinfahren.")],
  s3=("Auch in den Nachbargemeinden", "Zur Samtgemeinde gehören neben Bersenbrück sechs weitere Gemeinden. Überall dort sind wir schnell bei Ihnen:", ["Bersenbrück","Alfhausen","Ankum","Eggermühlen","Gehrde","Kettenkamp","Rieste"]),
  faq=[("Wo genau finde ich Sie in Bersenbrück?", "In der Koppelstraße 28, 49593 Bersenbrück. Rufen Sie am besten kurz vorher an, damit wir Zeit für Sie haben."), ("Kann ich mir den Entwurf bei Ihnen vor Ort ansehen?", "Ja. Wir zeigen Ihnen den Entwurf persönlich in Bersenbrück, bei Ihnen im Betrieb oder per Videocall."), ("Was kostet eine Website?", KOSTEN)],
  cta="Kommen Sie auf ein Gespräch vorbei"),
 dict(slug="webdesign-bramsche", ort="Bramsche", kick="Webdesign · Bramsche und Ortsteile",
  desc="Webdesign für Betriebe in Bramsche: Website und Werbung, mit denen Kunden Sie finden, bevor sie in Osnabrück suchen. Kostenloser Entwurf in 24 Stunden.",
  h1="Webdesign für Bramsche. <em>Damit Kunden bei Ihnen landen.</em>",
  lead="Osnabrück liegt vor der Tür, und mit der Stadt auch viele Mitbewerber. Wir sorgen dafür, dass Kunden aus Bramsche zuerst Ihren Betrieb sehen.",
  s1=("Zwischen Bramsche und Osnabrück zählt der erste Eindruck", ["Wer in Bramsche einen Handwerker, ein Autohaus oder einen Dienstleister sucht, bekommt bei Google oft auch Betriebe aus Osnabrück angezeigt. Ist deren Seite besser, klingelt das Telefon dort.",
   "Deshalb sagt Ihre Website sofort, was Sie machen, wo Sie arbeiten und wie man Sie erreicht. Wir kommen aus Bersenbrück, also aus der direkten Nachbarschaft, und kennen diese Lage."]),
  h2="So holen wir Kunden aus Bramsche zu Ihnen",
  cards=[("Klare Startseite", "In wenigen Sekunden versteht jeder, was Sie anbieten und dass Sie aus Bramsche kommen."), ("Google-Profil", "Wir richten Ihr Unternehmensprofil ordentlich ein: Leistungen, Fotos, Öffnungszeiten und Bewertungen."), ("Anzeigen nach Gebiet", "Sie entscheiden, ob wir nur in Bramsche werben oder auch in Richtung Osnabrück.")],
  s3=("Für die Stadt und die Ortsteile", "Ihre Kunden suchen nicht nur in der Innenstadt. Wir denken die Ortsteile gleich mit:", ["Bramsche","Achmer","Engter","Epe","Hesepe","Kalkriese","Pente","Schleptrup","Ueffeln"]),
  faq=[("Haben Sie ein Büro in Bramsche?", "Nein. Unser Sitz ist in Bersenbrück, nur wenige Kilometer nördlich. Zum Gespräch kommen wir gern zu Ihnen nach Bramsche."), ("Kann ich auch Kunden aus Osnabrück gewinnen?", "Ja. Website und Anzeigen lassen sich auf beide Orte ausrichten. Was sinnvoll ist, klären wir im Gespräch."), ("Was kostet eine Website für meinen Betrieb in Bramsche?", KOSTEN)],
  cta="Zeigen Sie Bramsche, was Sie können"),
 dict(slug="webdesign-quakenbrueck", ort="Quakenbrück", kick="Webdesign · Quakenbrück und Artland",
  desc="Webdesign für Quakenbrück und das Artland: Websites und Werbung, die Kunden und Mitarbeiter aus drei Landkreisen erreichen. Entwurf in 24 Stunden.",
  h1="Webdesign für Quakenbrück <em>und das ganze Artland</em>.",
  lead="Ihre Kunden kommen aus Quakenbrück, aus den Dörfern ringsum und von jenseits der Kreisgrenze. Ihre Website sollte sie alle erreichen.",
  s1=("Ihr Einzugsgebiet endet nicht am Ortsschild", ["Quakenbrück liegt im Norden des Landkreises Osnabrück, die Landkreise Cloppenburg und Vechta sind ganz nah. Viele Betriebe arbeiten in allen dreien. Auf der Website steht davon oft kein Wort.",
   "Wir zeigen klar, wo Sie im Einsatz sind, und richten die Werbung genau danach aus. Das hilft auch bei der Suche nach Mitarbeitern, denn gute Leute fahren für einen guten Betrieb gern ein paar Kilometer."]),
  h2="Was wir für Betriebe im Artland machen",
  cards=[("Website mit Einsatzgebiet", "Kunden sehen sofort, ob Sie auch zu ihnen kommen."), ("Bewerbung übers Handy", "Ein paar kurze Fragen statt Anschreiben. So melden sich auch Leute, die gerade Arbeit haben."), ("Anzeigen über die Kreisgrenze", "Google, Facebook und Instagram genau in den Orten, aus denen Ihre Kunden kommen.")],
  s3=("Im Artland und drumherum", "Diese Orte liegen in Ihrem direkten Umfeld:", ["Quakenbrück","Badbergen","Menslage","Nortrup","Essen (Oldenburg)","Löningen","Dinklage"]),
  faq=[("Kommen Sie auch nach Quakenbrück?", "Ja. Wir sitzen in Bersenbrück, südlich von Quakenbrück, und besuchen Sie gern im Betrieb."), ("Kann die Website auch Mitarbeiter bringen?", "Sie kann es Bewerbern sehr leicht machen: mit einer Karriereseite und einer kurzen Bewerbung übers Handy. Eine bestimmte Zahl an Bewerbungen versprechen wir nicht."), ("Was kostet eine Website für Betriebe im Artland?", KOSTEN)],
  cta="Mehr Kunden aus dem Artland"),
]
NAV = [("website-fuer-handwerker","Website für Handwerker"),("webdesign-osnabrueck","Webdesign Osnabrück")] + [(o["slug"],"Webdesign "+o["ort"]) for o in ORTE]

def main():
    src = open("webdesign-osnabrueck/index.html", encoding="utf-8").read()
    style = re.search(r"<style>.*?</style><script>.*?</script>", src, re.S).group(0)
    org = next(g for g in json.loads(re.search(r'ld\+json">(.*?)</script>', src, re.S).group(1))["@graph"] if g["@type"] == "ProfessionalService")
    foot = "".join(f'<a href="../{s}/">{n}</a>' for s, n in NAV)
    for o in ORTE:
        url, title, d = f'{B}{o["slug"]}/', f'Webdesign {o["ort"]} | High Level Performance', o["desc"]
        ld = {"@context":"https://schema.org","@graph":[org,
          {"@type":"WebPage","@id":url,"url":url,"name":title,"description":d,"inLanguage":"de-DE","isPartOf":{"@id":B+"#website"},"about":{"@id":B+"#organisation"}},
          {"@type":"WebSite","@id":B+"#website","url":B,"name":"High Level Performance","inLanguage":"de-DE"},
          {"@type":"Service","name":"Webdesign "+o["ort"],"serviceType":"Webdesign","provider":{"@id":B+"#organisation"},"areaServed":o["s3"][2],"url":url},
          {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate([("Startseite",B),("Business",B+"business/"),("Webdesign "+o["ort"],url)])]},
          {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in o["faq"]]}]}
        cards = "".join(f"<div class=\"card\"><h3>{h}</h3><p>{p}</p></div>" for h,p in o["cards"])
        html = f'''<!doctype html><html lang="de"><head><script>if(location.protocol==="http:"&&/highlevel-performance\\.de$/.test(location.hostname))location.replace("https://"+location.host+location.pathname+location.search+location.hash)</script><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{escape(d)}"><meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{escape(d)}"><meta property="og:image" content="{B}assets/team-2f12b1-v2.jpg"><meta property="og:locale" content="de_DE"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" as="image" href="../assets/team-2f12b1-v2.jpg">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{style}
</head><body>
<header><div class="wrap"><a class="logo" href="../business/"><b>HIGH LEVEL</b><span>PERFORMANCE</span></a><a class="btn sm" href="../website-business/#fragebogen">Kostenloser Entwurf</a></div></header>
<main>
<div class="hero"><div class="wrap"><div><span class="kick">{o["kick"]}</span><h1>{o["h1"]}</h1><p class="lead">{o["lead"]}</p><div class="ctas"><a class="btn" href="../website-business/#fragebogen">Jetzt kostenlosen Entwurf anfordern</a></div><p class="note">Kostenlos · unverbindlich · Entwurf in 24 Stunden · Tel. <a href="tel:+4915901036387">+49 1590 1036387</a></p></div>
<img src="../assets/team-2f12b1-v2.jpg" alt="Das Team von High Level Performance aus Bersenbrück" width="900" height="700" fetchpriority="high"></div></div>
<section><div class="wrap"><h2>{o["s1"][0]}</h2>{"".join(f"<p>{p}</p>" for p in o["s1"][1])}</div></section>
<section class="alt"><div class="wrap"><h2>{o["h2"]}</h2><div class="grid">{cards}</div></div></section>
<section><div class="wrap"><h2>{o["s3"][0]}</h2><p>{o["s3"][1]}</p><div class="tags">{"".join(f"<span>{t}</span>" for t in o["s3"][2])}</div></div></section>
<section class="alt"><div class="wrap"><h2>So läuft es ab</h2><ol class="steps">{"".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h,p in STEPS)}</ol><p style="margin-top:24px">Wie das am Ende aussieht, sehen Sie bei unseren <a href="../business/#b-referenzen">Referenzen</a>.</p></div></section>
<section><div class="wrap"><h2>Häufige Fragen</h2>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in o["faq"])}</div></section>
<section><div class="wrap"><div class="cta"><h2>{o["cta"]}</h2><p>In 24 Stunden bekommen Sie einen kostenlosen Entwurf Ihrer neuen Startseite. Danach zeigen wir ihn Ihnen in 15 Minuten.</p><a class="btn" href="../website-business/#fragebogen">Kostenlosen Entwurf anfordern</a></div></div></section>
</main>
<footer><div class="wrap"><span>© 2026 High Level Performance · Koppelstraße 28, 49593 Bersenbrück</span><span><a href="../business/">Business</a>{foot}<a href="../impressum/">Impressum</a><a href="../datenschutz/">Datenschutz</a></span></div></footer>
<script>window.HLP_META='1365750992103370'</script><script src="../assets/hlp-ads.js"></script><script>HLP_ADS.banner()</script></body></html>
'''
        os.makedirs(o["slug"], exist_ok=True); open(o["slug"]+"/index.html","w",encoding="utf-8").write(html)
        print(o["slug"], len(title), len(d))
if __name__ == "__main__": main()
