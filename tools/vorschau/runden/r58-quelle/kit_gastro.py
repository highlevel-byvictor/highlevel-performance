"""Akquise-Agent 11.12.2026 (Freitag, Restaurants/Cafés): 5 Betriebe mit schwacher Website.
Texte, Gerichte, Preise, Bilder und Logos stammen von den Originalseiten bzw. deren Aushängen und Speisekarten. Keine erfundenen
Gerichte, Preise oder Stimmen. Google-Sterne nicht gezeigt (nicht geprüft). Instagram nicht geprüft (Chrome offline)."""
from common import *

def karte(id, ey, h2, lead, cols, cls='', note=''):
    """Speisekarten-Auszug: cols = [(titel, [(gericht, beschreibung, preis), ...]), ...]"""
    c = ''
    for t, items in cols:
        li = ''.join(f'<li><div><b>{n}</b>{"<small>"+d+"</small>" if d else ""}</div>{"<span>"+p+"</span>" if p else ""}</li>' for n, d, p in items)
        c += f'<div class="kk" data-r><h3>{t}</h3><ul>{li}</ul></div>'
    nt = f'<p class="note" style="margin-top:22px">{note}</p>' if note else ''
    return f'<section class="sec kkx {cls}" id="{id}"><div class="w"><div data-r>{head(ey, h2, lead)}</div><div class="kks">{c}</div>{nt}</div></section>'

def angebot(id, ey, h2, lead, items, cls=''):
    """Saison-Angebote mit Bild: (img, tag, titel, text, pos)"""
    c = ''.join(f'<article class="ao" data-r><figure><img src="img/{i}" alt="{E(t)}" loading="lazy" style="object-position:{p}"><span>{g}</span></figure><div><h3>{t}</h3><p>{x}</p><a class="lnk" href="#kontakt">Jetzt anfragen {AR}</a></div></article>' for i, g, t, x, p in items)
    return f'<section class="sec aos {cls}" id="{id}"><div class="w"><div data-r>{head(ey, h2, lead)}</div><div class="aog">{c}</div></div></section>'

KCSS = '''.kks{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:26px;margin-top:34px}
.kk{background:var(--s);border:1px solid rgba(0,0,0,.08);padding:28px 28px 20px;border-radius:0 0 22px 0}.dk .kk{background:rgba(255,255,255,.05);border-color:rgba(255,255,255,.12)}
.kk h3{font:600 24px/1.15 var(--fh);margin:0 0 14px;color:var(--p)}.kk ul{list-style:none;margin:0;padding:0}
.kk li{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-top:1px dashed rgba(0,0,0,.14)}.dk .kk li{border-color:rgba(255,255,255,.16)}
.kk li b{display:block;font-weight:600}.kk li small{display:block;color:var(--mute);font-size:14px;line-height:1.45;margin-top:2px}.kk li span{white-space:nowrap;font-weight:600;color:var(--ink)}
.aog{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px;margin-top:34px}
.ao{background:#fff;border:1px solid rgba(0,0,0,.08);overflow:hidden;display:flex;flex-direction:column;border-radius:0 0 22px 0}
.ao figure{margin:0;position:relative;aspect-ratio:4/3;overflow:hidden}.ao img{width:100%;height:100%;object-fit:cover}
.ao figure span{position:absolute;left:14px;top:14px;background:var(--p);color:#fff;font:700 11px/1 var(--fb);letter-spacing:.12em;text-transform:uppercase;padding:8px 12px;border-radius:999px}
.ao div{padding:22px 24px 26px;display:flex;flex-direction:column;gap:10px;flex:1}.ao h3{font:600 22px/1.2 var(--fh);margin:0}.ao p{margin:0;color:var(--mute);line-height:1.6;flex:1}
.ao .lnk{display:inline-flex;align-items:center;gap:8px;font-weight:700;color:var(--p);text-decoration:none}.ao .lnk svg{width:18px;height:18px}
@media(max-width:820px){.kk{padding:22px 20px 14px}}'''

