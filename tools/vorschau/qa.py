#!/usr/bin/env python3
"""Qualitäts-Check vor jeder Auslieferung.
Prüft im fertig gerenderten Zuschnitt (Desktop + Handy):
  1. Abgeschnittene Köpfe/Personen: jedes Gesicht in jedem sichtbaren Bild muss samt Kopf (Haare, Kinn) komplett sichtbar sein
     – oder komplett außerhalb liegen. Teilweise sichtbare Köpfe = Fehler.
  2. Text über Gesichtern: kein Element darf über einem Gesicht liegen.
  3. Verdeckter Text: Überschriften/Absätze/Buttons dürfen von nichts überdeckt werden.
  4. Horizontales Überlaufen der Seite.
  5. SEO-Grundlage (seo.py): Titel, Beschreibung, eine H1, Firmendaten als JSON-LD, Alt-Texte, Bildgrößen.
Aufruf: python3 tools/vorschau/qa.py vorschau/<slug>    (Exit 1 bei Fehlern)
"""
import sys, json
from pathlib import Path
import cv2, numpy as np

MODEL = Path(__file__).parent / "models" / "face_detection_yunet_2023mar.onnx"
VIEWS = [("Desktop", 1440, 900, 1, False), ("Laptop", 1280, 800, 1, False), ("Handy", 390, 844, 2, True)]
_cache = {}

def faces(path: Path):
    """Gesichter im Originalbild: Liste (x,y,w,h) relativ 0..1."""
    k = str(path)
    if k in _cache: return _cache[k]
    raw = cv2.imread(k, cv2.IMREAD_UNCHANGED)
    if raw is None: _cache[k] = []; return []
    if raw.ndim == 3 and raw.shape[2] == 4:  # transparente PNG/WebP auf Weiß legen
        a = raw[:, :, 3:4] / 255.0; raw = (raw[:, :, :3] * a + 255 * (1 - a)).astype(np.uint8)
    elif raw.ndim == 2: raw = cv2.cvtColor(raw, cv2.COLOR_GRAY2BGR)
    h, w = raw.shape[:2]; s = min(1.0, 1600 / max(w, h))
    im = cv2.resize(raw, (round(w * s), round(h * s))) if s < 1 else raw
    det = cv2.FaceDetectorYN.create(str(MODEL), "", (im.shape[1], im.shape[0]), 0.72)
    r = det.detect(im)[1]
    out = [] if r is None else [tuple(float(v) for v in (x[0] / im.shape[1], x[1] / im.shape[0], x[2] / im.shape[1], x[3] / im.shape[0])) for x in r
                                if x[2] * x[3] > 0.0004 * im.shape[0] * im.shape[1]]
    _cache[k] = out; return out

JS_IMGS = """() => [...document.images].map((im,i)=>{const r=im.getBoundingClientRect();const cs=getComputedStyle(im);
 return {i, src:im.currentSrc||im.src, w:r.width, h:r.height, top:r.top+scrollY, nw:im.naturalWidth, nh:im.naturalHeight,
 fit:cs.objectFit, pos:cs.objectPosition, vis:cs.visibility!=='hidden'&&cs.display!=='none'&&r.width>30&&r.height>30&&parseFloat(cs.opacity)>0.05}})"""

JS_PROBE = """([i, pts]) => { document.querySelectorAll('#pop,.stab,.bot,.hlp-note,.mcall,.side').forEach(e=>e.style.display='none'); const im=document.images[i]; const r=im.getBoundingClientRect(); return pts.map(([x,y])=>{
 if(x<0||y<0||x>=innerWidth||y>=innerHeight) return 'off';
 if(x<r.left-1||x>r.right+1||y<r.top-1||y>r.bottom+1) return 'out';
 const e=document.elementFromPoint(x,y); if(!e) return 'out'; if(e===im) return 'ok';
 if(e.contains(im)) return 'clip';
 return 'cover:'+e.tagName.toLowerCase()+(typeof e.className==='string'&&e.className?'.'+e.className.split(' ')[0]:'')+' "'+(e.textContent||'').trim().slice(0,40)+'"';});}"""

JS_TEXT = """() => { document.querySelectorAll('#pop,.stab,.bot,.hlp-note,.mcall,.side').forEach(e=>e.style.display='none'); const out=[]; const sel='h1,h2,h3,p,li,a.btn,button,blockquote,figcaption,.eyebrow,small,label';
 const vis=e=>{const cs=getComputedStyle(e);return cs.visibility!=='hidden'&&cs.display!=='none'&&parseFloat(cs.opacity)>0.05};
 document.querySelectorAll(sel).forEach(el=>{ if(!vis(el)||el.closest('.pv,.robo,.bot,.callbar,[aria-hidden=true]')) return;
  if(el.closest('blockquote')&&!el.closest('blockquote.on')&&el.closest('.quotes')) return;
  const r=el.getBoundingClientRect(); if(r.width<4||r.height<4) return;
  let over=false; const scx=(()=>{let a=el.parentElement;while(a&&a!==document.body){const ox=getComputedStyle(a).overflowX;if(ox==='auto'||ox==='scroll')return true;a=a.parentElement}return false})(); if(/^H[1-3]$/.test(el.tagName)&&!scx){const rg=document.createRange();rg.selectNodeContents(el);for(const cr of rg.getClientRects()){if(cr.right>innerWidth+1||cr.left<-1)over=true}}
  out.push({top:r.top+scrollY, left:r.left, w:r.width, h:r.height, t:(el.innerText||'').trim().slice(0,50), tag:el.tagName, over}); }); return out; }"""

JS_TPROBE = """([b]) => { const res=[]; const xs=[.12,.5,.88], ys=[.3,.7];
 for(const fx of xs) for(const fy of ys){ const x=b.left+b.w*fx, y=b.top-scrollY+b.h*fy; if(y<0||y>=innerHeight||x<0||x>=innerWidth) continue;
  const e=document.elementFromPoint(x,y); if(!e) continue;
  const own=document.elementsFromPoint(x,y).find(n=>n.innerText&&n.innerText.trim().slice(0,50)===b.t);
  if(own && (e===own||own.contains(e)||e.contains(own))) continue;
  if(!own) continue;
  res.push(e.tagName.toLowerCase()+(typeof e.className==='string'&&e.className?'.'+e.className.split(' ')[0]:'')); } return res; }"""

PIX_MAX = 1.35
JS_PIX = """async (dpr) => { const out=[]; const skip=e=>e.closest('.robo,.bot,.pv,.callbar,.top,footer');
 for(const im of document.images){ const r=im.getBoundingClientRect(); const cs=getComputedStyle(im);
  if(skip(im)||cs.display==='none'||parseFloat(cs.opacity)<0.05||r.width<80||!im.naturalWidth) continue;
  const s=(cs.objectFit==='contain'?Math.min(r.width/im.naturalWidth,r.height/im.naturalHeight):Math.max(r.width/im.naturalWidth,r.height/im.naturalHeight))*dpr;
  out.push([(im.currentSrc||im.src).split('/').pop(), s, r.width, r.height]); }
 for(const el of document.querySelectorAll('.hero-bg,[style*="background-image"]')){ const cs=getComputedStyle(el); if(cs.display==='none'||parseFloat(cs.opacity)<0.05) continue;
  const m=/url\\(["']?([^"')]+)/.exec(cs.backgroundImage); if(!m||/hero-bg/.test(m[1])) continue;
  const r=el.getBoundingClientRect(); const i=new Image(); i.src=m[1]; try{await i.decode()}catch(e){continue}
  out.push([m[1].split('/').pop(), Math.max(r.width/i.naturalWidth,r.height/i.naturalHeight)*dpr, r.width, r.height]); }
 return out; }"""

def visible_src_box(o):
    """Welcher Ausschnitt des Originalbilds (0..1) ist im Element sichtbar? (object-fit cover/contain/fill)"""
    W, H, nw, nh = o["w"], o["h"], o["nw"], o["nh"]
    if not nw or not nh: return None
    kw = {"left": "0%", "top": "0%", "center": "50%", "right": "100%", "bottom": "100%"}
    px, py = [float(v.strip("%")) / 100 if v.endswith("%") else .5 for v in [kw.get(t, t) for t in (o["pos"].split() + ["50%"])[:2]]]
    if o["fit"] == "cover": s = max(W / nw, H / nh)
    elif o["fit"] == "contain": s = min(W / nw, H / nh)
    elif o["fit"] == "fill": return (0, 0, W / nw, H / nh, 0, 0)  # gestreckt
    else: s = 1
    dw, dh = nw * s, nh * s
    ox, oy = (W - dw) * px, (H - dh) * py   # Versatz des Bildes im Element (px)
    return (s, s, None, None, ox, oy)

def check_page(br, page_dir: Path, shots=None):
    url = (page_dir / "index.html").as_uri() + "?qa=1"
    errs = []
    for name, vw, vh, dpr, mob in VIEWS:
        pg = br.new_page(viewport={"width": vw, "height": vh}, device_scale_factor=dpr, is_mobile=mob, has_touch=mob)
        pg.goto(url); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(700)
        # alle Lazy-Bilder laden
        H = pg.evaluate("document.documentElement.scrollHeight")
        for y in range(0, H, vh // 2): pg.evaluate(f"scrollTo(0,{y})"); pg.wait_for_timeout(40)
        pg.evaluate("[...document.images].forEach(i=>i.loading='eager')")
        pg.evaluate("Promise.race([Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r}))),new Promise(r=>setTimeout(r,8000))])")
        pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(200)
        ow = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
        if ow > 1: errs.append(f"[{name}] Seite läuft {ow}px seitlich über")
        nsvc = pg.evaluate("document.querySelectorAll('.svc-list li').length") if pg.evaluate("!!document.querySelector('#svcm') && getComputedStyle(document.querySelector('#svcm')).display!=='none'") else 0
        nsl = pg.evaluate("document.querySelectorAll('.hm-main img,.hs-s').length")
        passes = [None] + [("svc", k) for k in range(nsvc)] + [("sl", k) for k in range(1, nsl)]
        for ps in passes:
          if ps is not None and ps[0] == "svc":
            pg.evaluate(f"document.querySelectorAll('.svc-list li')[{ps[1]}].dispatchEvent(new Event('mouseenter'))"); pg.wait_for_timeout(50)
          if ps is not None and ps[0] == "sl":
            pg.evaluate(f"window.__slide({ps[1]})"); pg.wait_for_timeout(50)
          for o in pg.evaluate(JS_IMGS):
            if not o["vis"]: continue
            if ps is not None and ps[0] == "svc" and "svc" not in pg.evaluate(f"document.images[{o['i']}].parentElement.id||''"): continue
            if ps is not None and ps[0] == "sl" and not pg.evaluate(f"!!document.images[{o['i']}].closest('.hm-main')"): continue
            p = Path(o["src"].replace("file://", "").split("?")[0])
            fs = faces(p)
            if not fs: continue
            m = visible_src_box(o)
            if not m: continue
            sx, sy, _, _, ox, oy = m
            sx = o["w"] / o["nw"] if m[2] is not None else sx
            sy = o["h"] / o["nh"] if m[3] is not None else sy
            # Element in die Bildschirmmitte scrollen
            pg.evaluate(f"scrollTo(0,{max(0, o['top'] + o['h']/2 - vh/2)})"); pg.wait_for_timeout(60)
            r = pg.evaluate(f"(()=>{{const r=document.images[{o['i']}].getBoundingClientRect();return [r.left,r.top]}})()")
            for (fx, fy, fw, fh) in fs:
                X, Y, Wf, Hf = fx * o["nw"] * sx + ox + r[0], fy * o["nh"] * sy + oy + r[1], fw * o["nw"] * sx, fh * o["nh"] * sy
                if Wf < 14: continue  # winzig (z. B. Gesicht auf Werbeplakat im Hintergrund)
                if not all(np.isfinite([X, Y, Wf, Hf])): errs.append(f"[{name}] {p.name}: Zuschnitt nicht berechenbar ({o['fit']} {o['pos']})"); continue
                face = [(X + Wf * a, Y + Hf * b) for a in (.2, .5, .8) for b in (.2, .5, .85)]
                head = [(X + Wf * a, Y - Hf * .3) for a in (.25, .5, .75)] + [(X - Wf * .12, Y + Hf * .4), (X + Wf * 1.12, Y + Hf * .4), (X + Wf * .5, Y + Hf * 1.12)]
                # Punkte, die schon im Originalfoto außerhalb liegen, kann kein Zuschnitt retten -> nur werten, wenn das Gesicht selbst knapp am Rand klebt
                src_ok = lambda hx, hy: 0 <= (hx - ox - r[0]) / (o["nw"] * sx) <= 1 and 0 <= (hy - oy - r[1]) / (o["nh"] * sy) <= 1
                if fy > fh * .12 and fx > fw * .1 and fx + fw < 1 - fw * .1:
                    head = [pt for pt in head if src_ok(*pt)]
                rf = pg.evaluate(JS_PROBE, [o["i"], face]); rh = pg.evaluate(JS_PROBE, [o["i"], head])
                if "ok" not in rf:
                    if "ok" in rh: errs.append(f"[{name}] {p.name}: Person angeschnitten, Gesicht fehlt im Zuschnitt")
                    continue
                cov = [v[6:] for v in rf if v.startswith("cover:")]
                if cov: errs.append(f"[{name}] {p.name}: Gesicht überdeckt von {cov[0]}")
                if any(v in ("out", "clip") for v in rf + rh):
                    errs.append(f"[{name}] {p.name}: Kopf/Gesicht abgeschnitten (Zuschnitt {o['w']:.0f}x{o['h']:.0f}px)")
        if nsl > 1: pg.evaluate("window.__slide(0)")
        # Pixel: kein Bild darf sichtbar hochskaliert (verpixelt) werden
        lim = 2.4 if mob else PIX_MAX
        for k in range(max(1, nsl)):
            if nsl > 1: pg.evaluate(f"window.__slide({k})")
            for src, sc, w, h in pg.evaluate(JS_PIX, dpr):
                if sc > lim: errs.append(f"[{name}] {src}: {sc:.2f}x hochskaliert ({w:.0f}x{h:.0f}px Fläche) – verpixelt, größeres Bild oder kleinere Fläche nehmen")
        if nsl > 1: pg.evaluate("window.__slide(0)")
        # Texte
        for b in pg.evaluate(JS_TEXT):
            if b.get("over"): errs.append(f"[{name}] Überschrift \"{b['t'][:40]}\" läuft aus dem Bildschirm")
            pg.evaluate(f"scrollTo(0,{max(0, b['top'] + b['h']/2 - vh/2)})")
            hit = pg.evaluate(JS_TPROBE, [b])
            if hit: errs.append(f"[{name}] Text \"{b['t'][:40]}\" ({b['tag']}) wird verdeckt von {hit[0]}")
        if shots is not None:
            pg.evaluate("scrollTo(0,0)")
            sp = Path(shots) / f"qa-{page_dir.name}-{name.lower()}.jpg"
            pg.screenshot(path=str(sp), full_page=True, type="jpeg", quality=70)
        pg.close()
    return sorted(set(errs))

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    d = Path(sys.argv[1]).resolve()
    with sync_playwright() as p:
        br = p.chromium.launch()
        e = check_page(br, d, shots=sys.argv[2] if len(sys.argv) > 2 else None)
        br.close()
    print("\n".join(e) if e else "QA OK: keine abgeschnittenen Köpfe, kein verdeckter Text.")
    # 5. SEO-Grundlage (Titel, Beschreibung, H1, Firmendaten, Alt-Texte, Bildgrößen)
    sys.path.insert(0, str(Path(__file__).parent))
    import seo
    rows = seo.check((d / "index.html").read_text()) + seo.check_ordner(d)
    print("SEO:\n" + seo.bericht(rows))
    sys.exit(1 if e or any(a == "FEHLER" for a, _ in rows) else 0)
