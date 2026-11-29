"""Holz- & Dachbau-Vorlage (Runde 33): holt Material eines Betriebs von seiner eigenen Website.
Aufruf: python3 -I crawl.py <domain> <key>
Legt unter /home/claude/r33raw/<key>/ ab: i/NN.ext (Bilder >= 500 px), logo-*.*, texte.json (Titel, Überschriften, Absätze je Unterseite), farben.json, videos.txt.
Nur Material des Betriebs selbst. Nichts wird erfunden."""
import re, sys, json, html, subprocess, urllib.parse, collections, os
from pathlib import Path
from PIL import Image
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 Safari/605.1.15'
def get(u, binary=False):
    p = subprocess.run(['curl', '-s', '-L', '-m', '20', '-A', UA, u], capture_output=True)
    if binary: return p.stdout
    b = p.stdout; m = re.search(rb'charset=["\']?([\w-]+)', b[:3000], re.I)
    enc = (m.group(1).decode() if m else 'utf-8').lower()
    try: return b.decode('cp1252' if enc in ('windows-1252', 'iso-8859-1', 'latin1') else enc)
    except Exception: return b.decode('utf-8', 'ignore')
def txt(h):
    h = re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>', ' ', h)
    h = re.sub(r'(?s)<(header|nav|footer)\b.*?</\1>', ' ', h)
    return h
def clean(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def main(domain, key):
    domain = domain.rstrip('/')
    out = Path('/home/claude/r33raw') / key; (out / 'i').mkdir(parents=True, exist_ok=True)
    base = 'https://' + domain if not domain.startswith('http') else domain
    home = get(base); host = urllib.parse.urlparse(base).netloc.replace('www.', '')
    links = []
    for l in re.findall(r'<a\b[^>]*href=["\']([^"\'#]+)["\']', home, re.I) + re.findall(r'<i?frame\b[^>]*src=["\']([^"\'#]+)["\']', home, re.I):
        u = urllib.parse.urljoin(base + '/', l)
        if host in urllib.parse.urlparse(u).netloc and not re.search(r'\.(pdf|jpe?g|png|gif|zip|docx?|css|js|ico|xml)(\?|$)|impressum|datenschutz|agb|cookie|wp-json|feed|login|mailto|tel:', u, re.I) and u not in links:
            links.append(u)
    pages = [(base, home)]
    for u in links[:16]:
        h2 = get(u); pages.append((u, h2))
        for l in re.findall(r'<i?frame\b[^>]*src=["\']([^"\'#]+)["\']', h2, re.I):
            fu = urllib.parse.urljoin(u, l)
            if host in fu and fu not in links: links.append(fu)
    texte, imgs, css_hex, vids = [], [], collections.Counter(), set()
    for u, h in pages:
        t = txt(h)
        texte.append(dict(url=u, title=clean(''.join(re.findall(r'(?s)<title>(.*?)</title>', h)[:1])),
            h=[clean(x) for x in re.findall(r'(?s)<h[1-4][^>]*>(.*?)</h[1-4]>', t) if 2 < len(clean(x)) < 160],
            p=[clean(x) for x in re.findall(r'(?s)<(?:p|li)[^>]*>(.*?)</(?:p|li)>', t) if len(clean(x)) > 25][:60]))
        for m in re.findall(r'(?:src|data-src|data-lazy-src|href)=["\']([^"\']+\.(?:jpe?g|png|webp))(?:\?[^"\']*)?["\']', h, re.I) + re.findall(r'url\(["\']?([^)"\']+\.(?:jpe?g|png|webp))', h, re.I) + [x.split()[0] for s in re.findall(r'srcset=["\']([^"\']+)', h, re.I) for x in s.split(',') if x.strip()]:
            a = urllib.parse.urljoin(u, html.unescape(m))
            if a not in imgs: imgs.append(a)
        css_hex.update(x.lower() for x in re.findall(r'#[0-9a-fA-F]{6}\b', h))
        for v in re.findall(r'(https?://[^"\'\s]+\.mp4|youtube\.com/embed/[\w-]+|youtu\.be/[\w-]+|vimeo\.com/\d+)', h): vids.add(v)
    n = 0; logos = []
    for a in imgs:
        b = get(a, True)
        if len(b) < 3000: continue
        ext = (re.search(r'\.(jpe?g|png|webp)', a.lower()) or re.search('(jpg)', 'jpg')).group(1)
        isl = bool(re.search(r'logo|signet|emblem', a, re.I))
        f = out / (f'logo-{len(logos):02d}.{ext}' if isl else f'i/{n:02d}.{ext}')
        f.write_bytes(b)
        try:
            w, hh = Image.open(f).size
        except Exception:
            f.unlink(); continue
        if isl: logos.append(dict(datei=f.name, quelle=a, w=w, h=hh)); continue
        if max(w, hh) < 500: f.unlink(); continue
        imgs_meta = dict(datei=f.name, quelle=a, w=w, h=hh); n += 1
        (out / 'bilder.jsonl').open('a').write(json.dumps(imgs_meta) + '\n')
    json.dump(texte, open(out / 'texte.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(dict(haeufig=css_hex.most_common(12), logos=logos), open(out / 'farben.json', 'w'), ensure_ascii=False, indent=1)
    (out / 'videos.txt').write_text('\n'.join(sorted(vids)))
    print(f'{key}: {len(pages)} Seiten, {n} Bilder, {len(logos)} Logos, {len(vids)} Videos -> {out}')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
