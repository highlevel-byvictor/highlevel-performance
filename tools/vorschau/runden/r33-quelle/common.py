"""Runde 33 · Branchen-Vorlage Holz- & Dachbau (Zimmerei, Holzbau, Dachdecker).
Feste Reihenfolge nach Verkaufsstrategie: Hero mit Top-Leistung → Leistungen → Projekt-Check (KI) → Ablauf → Referenzen
→ Über uns → Karriere (Kurzbewerbung) → Kontakt → Inhaber-Formular. Pro Betrieb nur Texte, Farben, Bilder tauschen.
Material: nur vom Betrieb selbst (crawl.py). Nichts erfinden: keine Zahlen, Stimmen, Preise, die nicht auf der Originalseite stehen."""
from lib import *

R = '/home/claude/r33raw/'
PROJ = ['Neuer Dachstuhl / neues Dach', 'Dachsanierung & Dämmung', 'Carport / Terrassendach', 'Anbau, Aufstockung, Holzhaus', 'Sturmschaden / Reparatur', 'Etwas anderes']

def site(**kw):
    s = dict(kw); s.setdefault('du', False); s.setdefault('branche', 'Zimmerei / Holzbau'); s.setdefault('runde', 'Runde 33 Holz- und Dachbau Welle 1')
    s.setdefault('form_lbl', 'Projekt'); s.setdefault('form_opts', PROJ)
    s.setdefault('form_h3', 'Projekt anfragen'); s.setdefault('form_btn', 'Anfrage senden')
    s.setdefault('form_p', 'Schreiben Sie uns kurz, was Sie vorhaben. Wir melden uns und vereinbaren einen Termin vor Ort.')
    s.setdefault('cta', 'Projekt anfragen'); s.setdefault('kt_ey', 'Kontakt'); s.setdefault('kt_h2', 'Erzählen Sie uns <em>von Ihrem Projekt.</em>')
    s.setdefault('kt_p', 'Ein Anruf oder ein paar Zeilen reichen. Den Rest besprechen wir am besten vor Ort.')
    return s

def BOT(s, name, plz=(), qa=(), rec=None, karriere=None, tour=None):
    f = s['firma']
    return dict(name=name, tag='Digitaler Assistent', tel=s['tel'], tel_i=s['tel_i'], plz=list(plz), karriere=karriere,
        hello=f'Guten Tag! Ich bin <b>{name}</b>, der digitale Assistent von {f}, eine KI. Soll ich Ihre Anfrage in 30 Sekunden vorbereiten?',
        hi=f'Guten Tag, ich bin {name}, eine KI und der digitale Assistent von {f}. Ich stelle Ihnen vier kurze Fragen, dann ist Ihre Anfrage fertig.',
        qa=[list(x) for x in qa], rec=rec or {}, tour=tour or [['#leistungen', 'Das machen wir.'], ['#ablauf', 'So läuft Ihr Projekt ab.'], ['#referenzen', 'Ein paar unserer Projekte.'], ['#kontakt', 'Hier erreichen Sie uns.']])

V = '--bg:{bg};--ink:{ink};--mute:{mute};--p:{p};--p-ink:#fff;--a:{p};--a-ink:#fff;--dk:{dk};--s:#fff;--s2:{s2};--fh:{fh};--fb:{fb};--r:0px;--r2:0px;--br:2px;--mq-bg:{dk};--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:{ink};--logo-h:{lh}px;--ft-bg:{dk};--hp-bg:{s2};--bot-glow:{glow}'

def cards(id, ey, h2, lead, items, cls=''):
    """Leistungskarten mit Bild: (img, titel, text, pos)."""
    c = ''.join(f'<article class="gc" data-r><figure><img src="img/{i}" alt="{E(t)}" loading="lazy" style="object-position:{p}"></figure><div><h3>{t}</h3><p>{x}</p></div></article>' for i, t, x, p in items)
    return f'<section class="sec gk {cls}" id="{id}"><div class="w"><div data-r>{head(ey,h2,lead)}</div><div class="gcs">{c}</div></div></section>'

def checkband(h2, p, btn='Projekt-Check starten'):
    """Band, das den KI-Assistenten öffnet (Projekt, Start, PLZ, Budget → Formular vorausgefüllt)."""
    return f'<section class="cb"><div class="w" data-r><div><small>In 30 Sekunden zur fertigen Anfrage</small><h2>{h2}</h2><p>{p}</p></div><a class="btn btn-w" href="#kontakt" data-check>{btn} {AR}</a></div></section>'

def ablauf(items=None):
    items = items or [('Anfrage', 'Sie rufen an oder schreiben uns kurz, was Sie vorhaben.'), ('Termin vor Ort', 'Wir schauen uns alles in Ruhe an und beraten Sie ehrlich.'),
                      ('Klares Angebot', 'Sie bekommen ein schriftliches Angebot, verständlich und nachvollziehbar.'), ('Ausführung', 'Wir bauen sauber, termintreu und räumen hinterher auf.')]
    r = ''.join(f'<div data-r><i>{n+1:02d}</i><h3>{a}</h3><p>{b}</p></div>' for n, (a, b) in enumerate(items))
    return f'<section class="sec ab" id="ablauf"><div class="w">{head("So läuft es ab", "Von der Anfrage <em>bis zum fertigen Dach.</em>")}<div class="abr">{r}</div></div></section>'

def karriere(s, img, h2, txt, pts, jobs=('Zimmerer (m/w/d)', 'Dachdecker (m/w/d)', 'Ausbildung', 'Helfer (m/w/d)')):
    li = ''.join(f'<li>{p}</li>' for p in pts)
    o = ''.join(f'<option>{j}</option>' for j in jobs)
    return (f'<section class="sec kr" id="karriere"><div class="w"><figure data-r><img src="img/{img}" alt="" loading="lazy"></figure><div data-r="2"><p class="ey">Karriere bei {s["kurz"]}</p><h2 class="h2">{h2}</h2><p class="lead">{txt}</p><ul>{li}</ul>'
            f'<form class="kb"><b>Bewerbung in 60 Sekunden</b><small>Ohne Anschreiben, ohne Lebenslauf. Wir rufen Sie zurück.</small><div class="two"><input required placeholder="Ihr Name"><input required type="tel" placeholder="Ihre Telefonnummer"></div><select>{o}</select><button class="btn btn-a">Kurz bewerben {AR}</button><em>Grober Entwurf: Das Formular verschickt noch nichts.</em></form></div></div></section>')

def css_h(p, dk, extra=''):
    return ('''.h2 em,.hs h1 em{font-style:normal;color:var(--p)}.dk .h2 em{color:#fff}
.gcs{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px;margin-top:34px}
.gc{background:#fff;border:1px solid rgba(0,0,0,.08);overflow:hidden}.gc:nth-child(3n+1){border-radius:0 0 22px 0}.gc figure{margin:0;aspect-ratio:4/3;overflow:hidden}.gc img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.gc:hover img{transform:scale(1.05)}
.gc div{padding:20px 22px 24px}.gc h3{font:700 21px/1.2 var(--fh);margin:0 0 8px;color:var(--ink)}.gc p{margin:0;color:var(--mute);line-height:1.6}
.cb{background:var(--p);color:#fff;padding:46px 0}.cb .w{display:flex;gap:28px;align-items:center;justify-content:space-between;flex-wrap:wrap}.cb small{letter-spacing:.14em;text-transform:uppercase;font-size:12px;opacity:.85}.cb h2{font:700 clamp(26px,3vw,38px)/1.15 var(--fh);margin:6px 0 8px}.cb p{margin:0;max-width:640px;opacity:.92}
.btn-w{background:#fff!important;color:var(--p)!important;border-radius:999px!important}
.ab .abr{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:30px}.ab .abr>div{background:var(--s2);padding:26px 22px;border-top:4px solid var(--p)}.ab i{font:700 30px var(--fh);color:var(--p);font-style:normal}.ab h3{margin:10px 0 6px;font:700 20px var(--fh)}.ab p{margin:0;color:var(--mute)}
.kr .w{display:grid;grid-template-columns:1fr 1.1fr;gap:48px;align-items:center}.kr figure{margin:0;border-radius:0 40px 0 0;overflow:hidden;aspect-ratio:4/5}.kr figure img{width:100%;height:100%;object-fit:cover}.kr ul{padding-left:20px;line-height:1.8}
.kb{background:var(--s2);padding:22px;margin-top:22px;display:grid;gap:10px}.kb small{color:var(--mute);margin-top:-6px}.kb .two{display:grid;grid-template-columns:1fr 1fr;gap:10px}.kb input,.kb select{padding:13px 14px;border:1px solid rgba(0,0,0,.15);font:inherit;background:#fff}.kb em{font-size:12px;color:var(--mute)}
.btn{border-radius:999px!important}.gl .grid figure{border-radius:0!important}.kt .info i{border-radius:50%!important}.ft img{background:#fff;padding:8px 12px;height:66px}
.hs h1{font-weight:800;text-shadow:0 2px 18px rgba(0,0,0,.45)}.hs .sub,.hs .ey{text-shadow:0 1px 10px rgba(0,0,0,.5)}
@media(max-width:820px){.hs .ov{background:linear-gradient(0deg,rgba(0,0,0,.82) 30%,rgba(0,0,0,.5))!important}.h2{hyphens:none!important}.ab .abr{grid-template-columns:1fr 1fr}.kr .w{grid-template-columns:1fr}.kr figure{aspect-ratio:4/3}.kb .two{grid-template-columns:1fr}.hs h1{font-size:34px!important;hyphens:none!important}}
@media(max-width:480px){.ab .abr{grid-template-columns:1fr}}''' + extra)
