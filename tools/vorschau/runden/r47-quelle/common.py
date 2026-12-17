"""Akquise DM 17.12.2026: gemeinsame Helfer (Handwerk)."""
from lib import *
RUNDE = 'Akquise DM 17.12.2026'

def site(**kw):
    s = dict(kw); s.setdefault('du', False); s.setdefault('branche', 'Handwerksbetrieb'); s.setdefault('runde', RUNDE); return s

def BOT(name, tag, firma, s, qa, tour):
    return dict(name=name, tag=tag, hello=f'Guten Tag! Ich bin <b>{name}</b>. Soll ich Ihnen kurz zeigen, was Sie bei {firma} erwartet?',
                hi=f'Guten Tag, ich bin {name} von {firma}. Wobei darf ich helfen?', qa=[list(x) for x in qa], tour=[[t] for t in tour])

def BOTDU(name, tag, firma, s, qa, tour):
    return dict(name=name, tag=tag, hello=f'Hallo! Ich bin <b>{name}</b>. Soll ich dir kurz zeigen, was dich bei {firma} erwartet?',
                hi=f'Hallo, ich bin {name} von {firma}. Wobei darf ich helfen?', qa=[list(x) for x in qa], tour=[[t] for t in tour])

R = '/home/claude/r47raw/'
V = '--bg:#fff;--ink:{ink};--mute:{mute};--p:{p};--p-ink:{pi};--a:{p};--a-ink:{pi};--dk:{dk};--s:#fff;--s2:{s2};--fh:{fh};--fb:{fb};--r:0px;--r2:0px;--br:2px;--mq-bg:{dk};--mq-ink:#fff;--hd-bg:rgba(255,255,255,.97);--hd-ink:{ink};--logo-h:{lh}px;--ft-bg:{ft};--hp-bg:{s2}'
DKHD = ';--hd-bg:{c};--hd-ink:#fff'
# kantig, aber runde Akzente: Buttons, Chips, Play-Knöpfe rund
RUND = '.hz h1,.h2{hyphens:manual;-webkit-hyphens:manual;overflow-wrap:normal}@media(max-width:820px){.sc .arr{display:none}}.btn{border-radius:999px}.chip{border-radius:999px}.play span{border-radius:50%}.tag{border-radius:999px}.mcall a{border-radius:999px}.gl .grid figure{border-radius:0}.st figure,.st figure img{border-radius:0}.dk .ey{color:rgba(255,255,255,.78)}.tm.dk figcaption span{color:rgba(255,255,255,.82)}.hz .hz-big{opacity:.35}@media(max-width:820px){.hz-ub b{font-size:13px;hyphens:auto;-webkit-hyphens:auto;overflow-wrap:normal}.hz-ub{gap:10px}}'

def preise(id, ey, h2, lead, groups, note='', cls=''):
    """Preisliste: groups = [(titel, [(leistung, detail, preis), ...]), ...] – nur Preise aus der eigenen Preisliste."""
    g = ''
    for t, rows in groups:
        r = ''.join(f'<li><div><b>{a}</b>{f"<small>{b}</small>" if b else ""}</div><span>{c}</span></li>' for a, b, c in rows)
        g += f'<div class="pg" data-r><h3>{t}</h3><ul>{r}</ul></div>'
    n = f'<p class="note" style="margin-top:18px">{note}</p>' if note else ''
    return f'<section class="sec pl {cls}" id="{id}"><div class="w"><div data-r>{head(ey,h2,lead)}</div><div class="pgs">{g}</div>{n}</div></section>'

PCSS = ('.pl .pgs{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:28px;margin-top:36px}.pl .pg h3{font-family:var(--fh);font-size:24px;padding-bottom:12px;border-bottom:2px solid var(--p);margin-bottom:6px}'
        '.pl ul{list-style:none;padding:0;margin:0}.pl li{display:flex;justify-content:space-between;gap:18px;padding:14px 0;border-bottom:1px solid rgba(0,0,0,.08)}.pl li b{display:block;font-weight:600}.pl li small{display:block;color:var(--mute);font-size:13.5px;margin-top:3px;line-height:1.45}.pl li span{white-space:nowrap;font-weight:700}'
        '.dk.pl li{border-color:rgba(255,255,255,.14)}.dk.pl li small{color:rgba(255,255,255,.7)}')

def stimmen(id, ey, h2, items, quelle, cls=''):
    """Kundenstimmen, die wörtlich auf der eigenen Website stehen (keine Sterne, keine erfundenen Texte)."""
    c = ''.join(f'<figure class="qt" data-r><blockquote>„{t}“</blockquote><figcaption>{n}</figcaption></figure>' for t, n in items)
    return f'<section class="sec qs {cls}" id="{id}"><div class="w"><div data-r>{head(ey,h2)}</div><div class="qg">{c}</div><p class="note" style="margin-top:16px">{quelle}</p></div></section>'

QCSS = ('.qs .qg{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;margin-top:32px}.qs .qt{margin:0;padding:30px;background:var(--s);border-left:3px solid var(--p)}'
        '.qs blockquote{margin:0;font-family:var(--fh);font-size:21px;line-height:1.45}.qs figcaption{margin-top:14px;color:var(--mute);font-size:14px}')

FIX = ('@media(max-width:820px){.ap .row{height:auto!important}.ap .pn.on{flex:none!important;height:360px}.kt .map{height:320px}.kt .map img{position:absolute;inset:0;height:100%!important}}.mcall a:first-child{color:var(--p-ink)}.bot-b{color:var(--p-ink)!important}' '.kt .bx{align-self:start}' '.hd,.hd.lt{background:var(--hd-bg,#fff)!important;color:var(--hd-ink,var(--ink))!important;box-shadow:0 1px 0 rgba(0,0,0,.08);padding:10px 0!important}'
       '.hd .burger{color:var(--hd-ink,var(--ink))}.sv .row{grid-template-columns:repeat(3,1fr)}'
       '.rd .road::before{height:2px;top:24px;background:color-mix(in srgb,var(--p) 45%,transparent)}.rd .road::after{display:none}'
       '.h2,.hz h1,.hs h1,.hp h1,.hx h1{hyphens:manual!important;overflow-wrap:break-word}.nb,.tl b,.rd .road>div::before{font-variant-numeric:lining-nums}'
       '@media(max-width:1000px){.sv .row{grid-template-columns:1fr}}'
       '@media(max-width:900px){.rd .road::before{width:2px;height:auto;left:20px;top:0}}'
       '@media(max-width:820px){.sc .top{display:block}.sc .top .arr{margin-top:20px}}')

def css_hw(p, dk, extra=''):
    return (f'''.h2,.hz h1{{font-weight:800;letter-spacing:-.015em}}.h2 em,.hz h1 em{{font-style:normal;color:{p}}}.dk .h2 em{{color:#fff;text-decoration:underline;text-decoration-color:{p};text-underline-offset:.12em}}
.mq.wm span{{font-weight:700;font-size:15px}}.alt{{background:var(--s2)}}.sv .row div{{border-top:4px solid {p}}}.st.dk{{background:{dk};color:#fff}}.st.dk .lead{{color:rgba(255,255,255,.86)}}.st.dk .tl b{{color:#fff}}.rd .road div h3{{color:{p}}}
.sec.gl{{display:block!important}}.gl .grid{{grid-auto-flow:dense}}.gl .grid figure{{border-radius:0!important}}.btn{{border-radius:999px!important}}.kt .info i{{border-radius:50%!important}}
@media(max-width:820px){{.hz h1{{font-size:31px!important;hyphens:none!important;overflow-wrap:normal!important;word-break:normal!important}}.gl .grid{{grid-auto-rows:150px}}}}''' + extra)
def hz(s2, p, ink='#161616', mute='#444'):
    return f'.hz{{--hz-bg:{s2};--hz-ink:{ink};--hz-mute:{mute};--hz-stroke:rgba(0,0,0,.07);--hz-cols:46fr 54fr}}.hz h1{{font-size:clamp(34px,4.2vw,64px)}}.hz .ey{{color:{p}}}'
ABL = [('Anliegen schicken', 'Über das Formular oder direkt per Telefon. Sagen Sie kurz, worum es geht.'),
       ('Termin vor Ort', 'Wir schauen uns alles bei Ihnen an und beraten Sie persönlich.'),
       ('Saubere Ausführung', 'Wir arbeiten zuverlässig, sorgfältig und termintreu.')]

