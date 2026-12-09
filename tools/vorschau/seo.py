"""SEO-Baustein für HLP-Websites (Entwürfe und fertige Kundenseiten).

1) Im Generator (lib.page):  head = seo.head_tags(s)          -> Entwurf: noindex, aber schon vollständige Firmendaten
2) Beim Livegang:            python3 seo.py live <ordner> --domain https://www.kunde.de [--out <ziel>]
   -> schaltet auf index, setzt Canonical/Open Graph/URL, entfernt Entwurfs-Hinweise,
      schreibt sitemap.xml + robots.txt + SEO-CHECKLISTE.md
3) Prüfen:                   python3 seo.py check <index.html>  -> Bericht (Titel, Beschreibung, H1, Bilder ohne Alt-Text ...)

Nichts wird erfunden: Firmendaten kommen nur aus dem Site-Dict (Originalseite des Betriebs).
Keine Bewertungssterne im Schema (Google wertet Eigenbewertungen von LocalBusiness nicht und kann sie abstrafen).
"""
import html as _html
import json
import re
import sys
from datetime import date
from pathlib import Path

E = lambda x: _html.escape(str(x), quote=True)

# Branche -> schema.org-Typ (genauer Typ hilft Google bei der Einordnung)
TYPEN = [
    (r'makler|immobilien', 'RealEstateAgent'),
    (r'zimmer|holzbau|dachdeck|dach', 'RoofingContractor'),
    (r'maler|lackier', 'HousePainter'),
    (r'elektr', 'Electrician'),
    (r'sanit|heizung|install|bad', 'Plumber'),
    (r'maurer|bau|rohbau|hochbau', 'GeneralContractor'),
    (r'tischler|schreiner|küche|kueche', 'HomeAndConstructionBusiness'),
    (r'fahrschul', 'DrivingSchool'),
    (r'kosmetik|beauty|nagel|lash|wimpern|friseur', 'BeautySalon'),
    (r'café|cafe', 'CafeOrCoffeeShop'),
    (r'restaurant|gastro|imbiss', 'Restaurant'),
    (r'optik|optiker', 'Optician'),
    (r'zahnarzt', 'Dentist'),
    (r'physio', 'Physiotherapy'),
    (r'schornstein|kamin', 'HomeAndConstructionBusiness'),
]

TAGE = {'mo': 'Monday', 'di': 'Tuesday', 'mi': 'Wednesday', 'do': 'Thursday', 'fr': 'Friday', 'sa': 'Saturday', 'so': 'Sunday'}
TAGFOLGE = list(TAGE)


def typ(s):
    b = (s.get('branche') or '').lower()
    for pat, t in TYPEN:
        if re.search(pat, b):
            return t
    return 'LocalBusiness'


def adresse(a):
    """'Von-Ketteler-Straße 10a, 33106 Paderborn' -> PostalAddress"""
    m = re.match(r'\s*(.+?),\s*(\d{5})\s+(.+?)\s*$', a or '')
    if not m:
        return {'@type': 'PostalAddress', 'streetAddress': a, 'addressCountry': 'DE'} if a else None
    return {'@type': 'PostalAddress', 'streetAddress': m.group(1), 'postalCode': m.group(2),
            'addressLocality': m.group(3), 'addressCountry': 'DE'}


def _tage(txt):
    t = txt.lower().replace('–', '-').replace('—', '-').replace(' bis ', '-')
    out = []
    for teil in re.split(r'[,/&+]| und ', t):
        teil = teil.strip()
        m = re.match(r'^(mo|di|mi|do|fr|sa|so)\w*\.?\s*(?:-\s*(mo|di|mi|do|fr|sa|so)\w*\.?)?$', teil)
        if not m:
            return None
        a = TAGFOLGE.index(m.group(1))
        b = TAGFOLGE.index(m.group(2)) if m.group(2) else a
        out += [TAGE[TAGFOLGE[i]] for i in range(a, b + 1)]
    return out or None


def _zeiten(txt):
    t = txt.replace('–', '-').replace('—', '-').replace('Uhr', '').replace(' bis ', '-')
    res = []
    def f(z):
        z = z.replace('.', ':')
        h, _, m = z.partition(':')
        return f'{int(h):02d}:{(m or "00"):0<2}'
    for a, b in re.findall(r'(\d{1,2}(?:[:.]\d{2})?)\s*-\s*(\d{1,2}(?:[:.]\d{2})?)', t):
        res.append((f(a), f(b)))
    return res


def oeffnungszeiten(hours):
    """Nur eindeutig lesbare Zeilen werden übernommen ('nach Absprache' u. Ä. bleibt weg)."""
    spec = []
    for tag, zeit in hours or []:
        d = _tage(tag)
        z = _zeiten(zeit)
        if d and z:
            for o, c in z:
                spec.append({'@type': 'OpeningHoursSpecification', 'dayOfWeek': d, 'opens': o, 'closes': c})
    return spec


def jsonld(s, url=None):
    g = {'@context': 'https://schema.org', '@type': typ(s), 'name': s['firma']}
    if s.get('desc'):
        g['description'] = s['desc']
    if url:
        g['url'] = url
        g['@id'] = url.rstrip('/') + '/#firma'
        img = s.get('og_img') or 'img/h1.jpg'
        g['image'] = url.rstrip('/') + '/' + img
        if s.get('logo') and str(s['logo']).endswith(('.png', '.jpg', '.svg', '.webp')):
            g['logo'] = url.rstrip('/') + '/img/' + s['logo']
    if s.get('tel_i'):
        g['telephone'] = s['tel_i']
    if s.get('mail'):
        g['email'] = s['mail']
    a = adresse(s.get('adresse'))
    if a:
        g['address'] = a
    oh = oeffnungszeiten(s.get('hours'))
    if oh:
        g['openingHoursSpecification'] = oh
    if s.get('orte'):
        orte = [o if isinstance(o, str) else o[0] for o in s['orte']]
        g['areaServed'] = [{'@type': 'City', 'name': re.sub('<[^>]+>', '', o)} for o in orte]
    same = [u for _, u in (s.get('social') or []) if str(u).startswith('http')]
    if same:
        g['sameAs'] = same
    if s.get('gruendung'):
        g['foundingDate'] = str(s['gruendung'])
    return g


def faq_jsonld(items):
    """items: [(frage, antwort), ...] – nur wenn die FAQ wirklich auf der Seite steht."""
    clean = lambda x: re.sub('<[^>]+>', '', str(x)).strip()
    return {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': clean(q), 'acceptedAnswer': {'@type': 'Answer', 'text': clean(a)}} for q, a in items]}


def head_tags(s, live=False, url=None):
    """Alles, was nach <meta viewport> in den <head> gehört (ersetzt robots/title/description)."""
    title = s['title']
    if live:
        title = re.sub(r'\s*\|\s*Entwurf\s*$', '', title)
    t = [f'<meta name="robots" content="{"index,follow,max-image-preview:large" if live else "noindex,nofollow"}">',
         f'<title>{E(title)}</title>',
         f'<meta name="description" content="{E(s["desc"])}">',
         '<meta name="format-detection" content="telephone=no">',
         f'<meta property="og:type" content="website"><meta property="og:locale" content="de_DE">',
         f'<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(s["desc"])}">',
         f'<meta property="og:site_name" content="{E(s["firma"])}">',
         '<meta name="twitter:card" content="summary_large_image">']
    if url:
        img = url.rstrip('/') + '/' + (s.get('og_img') or 'img/h1.jpg')
        t += [f'<link rel="canonical" href="{E(url)}">', f'<meta property="og:url" content="{E(url)}">',
              f'<meta property="og:image" content="{E(img)}">']
    blocks = [jsonld(s, url)]
    if s.get('faq_items'):
        blocks.append(faq_jsonld(s['faq_items']))
    for b in blocks:
        t.append('<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False).replace('</', '<\\/') + '</script>')
    return ''.join(t)


# ───────────────────────── Prüfung ─────────────────────────
def check(html):
    """Gibt eine Liste (stufe, text) zurück. stufe: OK / WARN / FEHLER."""
    r = []
    add = lambda st, tx: r.append((st, tx))
    m = re.search(r'<title>(.*?)</title>', html, re.S)
    tl = len(_html.unescape(m.group(1)).strip()) if m else 0
    add('FEHLER' if not m else 'OK' if 30 <= tl <= 65 else 'WARN', f'Seitentitel: {tl} Zeichen (ideal 30–65)')
    m = re.search(r'<meta name="description" content="(.*?)"', html, re.S)
    dl = len(_html.unescape(m.group(1))) if m else 0
    add('FEHLER' if not m else 'OK' if 70 <= dl <= 160 else 'WARN', f'Beschreibung: {dl} Zeichen (ideal 70–160)')
    h1 = len(re.findall(r'<h1[\s>]', html))
    add('OK' if h1 == 1 else 'WARN' if h1 > 1 else 'FEHLER', f'Überschriften H1: {h1} (genau 1)')
    add('OK' if 'lang="de"' in html else 'FEHLER', 'Sprache lang="de"')
    add('OK' if 'name="viewport"' in html else 'FEHLER', 'Handy-Ansicht (viewport)')
    lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    ok = []
    for x in lds:
        try:
            ok.append(json.loads(x.replace('<\\/', '</')))
        except Exception:
            add('FEHLER', 'Strukturierte Daten (JSON-LD) nicht lesbar')
    add('OK' if ok else 'FEHLER', f'Strukturierte Firmendaten (JSON-LD): {len(ok)} Block/Blöcke')
    for g in ok:
        if g.get('@type') != 'FAQPage':
            fehlt = [k for k in ('name', 'telephone', 'address') if k not in g]
            add('OK' if not fehlt else 'WARN', 'Firmendaten vollständig' if not fehlt else 'Firmendaten fehlen: ' + ', '.join(fehlt))
            add('OK' if g.get('openingHoursSpecification') else 'WARN', 'Öffnungszeiten maschinenlesbar' if g.get('openingHoursSpecification') else 'Öffnungszeiten nicht maschinenlesbar (z. B. „nach Absprache“) – im Google-Unternehmensprofil pflegen')
    imgs = re.findall(r'<img\b[^>]*>', html)
    leer = [i for i in imgs if re.search(r'alt=""', i) or 'alt=' not in i]
    add('OK' if not leer else 'WARN', f'Bilder ohne Alt-Text: {len(leer)} von {len(imgs)}' + (' (Deko-Bilder dürfen leer sein, Projektbilder sollten beschrieben sein)' if leer else ''))
    lazy = sum('loading="lazy"' in i for i in imgs)
    add('OK', f'Bilder mit Lazy Loading: {lazy} von {len(imgs)}')
    tel = 'href="tel:' in html
    add('OK' if tel else 'WARN', 'Telefonnummer antippbar' if tel else 'Keine antippbare Telefonnummer')
    robots = re.search(r'<meta name="robots" content="([^"]+)"', html)
    add('OK', 'Indexierung: ' + (robots.group(1) if robots else 'nicht gesetzt (= index)'))
    if robots and 'noindex' not in robots.group(1):
        add('OK' if 'rel="canonical"' in html else 'FEHLER', 'Canonical-Link gesetzt' if 'rel="canonical"' in html else 'Canonical-Link fehlt')
        for rest, txt in (('<div class="hlp-note"', 'Entwurfs-Hinweisleiste'), ('<section class="hlpa', 'HLP-Anfrageformular'), ('id="hlp-anfrage"><', 'HLP-Anfrageformular'), ('>Grober Entwurf', 'Text „Grober Entwurf“')):
            if rest in html:
                add('FEHLER', f'{txt} ist noch auf der Live-Seite')
    kb = len(html.encode()) // 1024
    add('OK' if kb < 600 else 'WARN', f'HTML-Größe: {kb} KB')
    return r


def check_ordner(d):
    d = Path(d)
    r = []
    for p in (d / 'img').glob('*') if (d / 'img').exists() else []:
        kb = p.stat().st_size // 1024
        if p.suffix.lower() in ('.jpg', '.jpeg', '.png', '.webp') and kb > 450:
            r.append(('WARN', f'Großes Bild {p.name}: {kb} KB (unter 450 KB halten)'))
        if p.suffix.lower() == '.mp4' and kb > 8000:
            r.append(('WARN', f'Großes Video {p.name}: {kb // 1024} MB'))
    return r


# ───────────────────────── Livegang ─────────────────────────
CHECKLISTE = """# SEO-Checkliste {firma}

Stand {datum} · Domain {domain}

## Erledigt durch den Livegang (automatisch)
- [x] Seite für Google freigegeben (index, follow), Canonical und Open-Graph-Vorschau gesetzt
- [x] Strukturierte Firmendaten (Name, Adresse, Telefon, Öffnungszeiten, Einzugsgebiet, Social-Profile)
- [x] sitemap.xml und robots.txt
- [x] Entwurfs-Hinweise und HLP-Anfrageformular entfernt

## Beim Livegang von Hand
- [ ] Impressum und Datenschutzerklärung des Kunden verlinkt (Pflicht, nicht von HLP formulieren lassen)
- [ ] Cookie-Banner nur, wenn Statistik/Werbe-Tools eingebunden sind
- [ ] Domain in der Google Search Console anlegen und sitemap.xml einreichen
- [ ] Google-Unternehmensprofil (Maps): Website-Link, Kategorie, Leistungen, Öffnungszeiten, 10+ echte Fotos
- [ ] Gleiche Schreibweise von Name, Adresse, Telefon überall (Website, Google, Facebook, Branchenbücher)
- [ ] Projektbilder mit Alt-Text beschreiben (z. B. „Dachstuhl aus Fichte, Einfamilienhaus in Bersenbrück“)
- [ ] PageSpeed-Test am Handy (pagespeed.web.dev), Ziel: grün

## Laufend (Paket „Lokale Sichtbarkeit“)
- [ ] Jeden Monat neue echte Projektbilder/Videos auf Website und Google-Profil
- [ ] Kunden nach Bewertungen fragen (nie gegen Rabatt oder Geschenk)
- [ ] Eigene Seiten je Leistung und Ort, nur mit echtem Inhalt (z. B. „Carport Quakenbrück“ mit eigenem Projekt)
- [ ] Search Console monatlich: Suchbegriffe, Klicks, Fehler

Hinweis: Platzierungen bei Google kann niemand garantieren. Diese Punkte schaffen die Grundlage, dass die Seite gefunden wird.
"""

DRAFT_RE = [
    (r'<div class="hlp-note">.*?</div>', ''),
    (r'<section[^>]*id="hlp-anfrage".*?</section>', ''),
    (r'<small>Grober Entwurf:[^<]*</small>', ''),
    (r'<div class="cp">Grober Entwurf[^<]*</div>', '<div class="cp">© {jahr} {firma}</div>'),
]


def live(src, domain, out=None, s=None):
    """Macht aus einem gebauten Entwurf eine indexierbare Live-Seite."""
    src = Path(src)
    out = Path(out) if out else src
    html = (src / 'index.html').read_text()
    url = domain.rstrip('/') + '/'
    firma = s['firma'] if s else _html.unescape(re.search(r'property="og:site_name" content="([^"]+)"', html).group(1)) if 'og:site_name' in html else ''
    for pat, rep in DRAFT_RE:
        html = re.sub(pat, rep.format(jahr=date.today().year, firma=E(firma)), html, flags=re.S)
    html = re.sub(r'<title>(.*?)\s*\|\s*Entwurf\s*</title>', r'<title>\1</title>', html)
    if s:
        neu = head_tags(s, live=True, url=url)
        html = re.sub(r'<meta name="robots".*?(?=<style)', neu, html, count=1, flags=re.S)
    else:
        html = html.replace('content="noindex,nofollow"', 'content="index,follow,max-image-preview:large"', 1)
        extra = f'<link rel="canonical" href="{E(url)}"><meta property="og:url" content="{E(url)}"><meta property="og:image" content="{E(url)}img/h1.jpg">'
        html = html.replace('</title>', '</title>' + extra, 1)

        def _url(m):
            g = json.loads(m.group(1).replace('<\\/', '</'))
            if g.get('@type') != 'FAQPage':
                g.update({'url': url, '@id': url + '#firma', 'image': url + 'img/h1.jpg'})
            return '<script type="application/ld+json">' + json.dumps(g, ensure_ascii=False).replace('</', '<\\/') + '</script>'
        html = re.sub(r'<script type="application/ld\+json">(.*?)</script>', _url, html, flags=re.S)
    if out != src:
        import shutil
        shutil.copytree(src, out, dirs_exist_ok=True)
    (out / 'index.html').write_text(html)
    (out / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{E(url)}</loc><lastmod>{date.today().isoformat()}</lastmod></url>\n</urlset>\n')
    (out / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {url}sitemap.xml\n')
    (out / 'SEO-CHECKLISTE.md').write_text(CHECKLISTE.format(firma=firma, datum=date.today().strftime('%d.%m.%Y'), domain=url))
    return out


def bericht(rows):
    sym = {'OK': '✓', 'WARN': '!', 'FEHLER': '✗'}
    return '\n'.join(f'{sym[a]} {b}' for a, b in rows)


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('check', 'live'):
        print(__doc__)
        sys.exit(1)
    if sys.argv[1] == 'check':
        p = Path(sys.argv[2])
        f = p / 'index.html' if p.is_dir() else p
        rows = check(f.read_text()) + check_ordner(f.parent)
        print(bericht(rows))
        sys.exit(1 if any(a == 'FEHLER' for a, _ in rows) else 0)
    args = sys.argv[2:]
    dom = args[args.index('--domain') + 1]
    out = args[args.index('--out') + 1] if '--out' in args else None
    o = live(args[0], dom, out)
    print('Live-Version:', o)
    print(bericht(check((o / 'index.html').read_text()) + check_ordner(o)))
