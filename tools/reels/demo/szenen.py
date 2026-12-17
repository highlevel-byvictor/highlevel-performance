#!/usr/bin/env python3
"""Macht aus den Vollseiten-PNGs (aufnahme.js) Scroll-Clips 1080x1920 mit Kennzeichnung „Beispiel-Website“.
Aufruf: python3 szenen.py SHOTS_ORDNER ZIEL_ORDNER. Szene = Seite, Buchstabe (oder ""), Keyframes (Sekunde, y)."""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SZ = {
 "makler_a_scroll": ("makler_a", "A", [(0, 0), (.5, 0), (5, 1150)]),
 "makler_b_scroll": ("makler_b", "B", [(0, 0), (1.9, 0), (3.1, 1880), (6, 2300)]),
 "makler_a_ohne": ("makler_a", "", [(0, 0), (5, 900)]),
 "makler_hero": ("makler_b", "", [(0, 0), (6, 60)]),
 "makler_verkauft": ("makler_b", "", [(0, 1850), (5, 2450)]),
 "makler_schritte": ("makler_b", "", [(0, 3600), (5, 4000)]),
 "makler_form": ("makler_b", "", [(0, 4700), (5, 4900)]),
 "kueche_hero": ("kueche", "", [(0, 0), (6, 60)]),
 "kueche_schrift": ("kueche", "", [(0, 1750), (5, 1900)]),
 "kueche_luft": ("kueche", "", [(0, 2300), (5, 4100)]),
 "kueche_button": ("kueche", "", [(0, 5250), (5, 5420)]),
 "fahrschule_vorher": ("fahrschule_a", "", [(0, 0), (6, 40)]),
 "fahrschule_vorher_scroll": ("fahrschule_a", "", [(0, 100), (4, 1318)]),
 "fahrschule_nachher": ("fahrschule_b", "", [(0, 0), (6, 40)]),
 "fahrschule_nachher_scroll": ("fahrschule_b", "", [(0, 1180), (5, 1318)]),
}
def badge(letter, p):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(F, 34); t = "Beispiel-Website"; w = d.textlength(t, font=f)
    x = (1080 - w) / 2; y = 1520
    d.rounded_rectangle([x - 30, y - 14, x + w + 30, y + 62], radius=38, fill=(11, 22, 48, 225)); d.text((x, y), t, font=f, fill="white")
    if letter:
        g = ImageFont.truetype(F, 190); d.ellipse([800, 60, 1040, 300], fill=(24, 119, 242, 255), outline="white", width=10)
        d.text((920, 180), letter, font=g, fill="white", anchor="mm")
    im.save(p)
shots, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
for n, (page, let, kf) in SZ.items():
    e = str(kf[-1][1])
    for (t0, y0), (t1, y1) in reversed(list(zip(kf, kf[1:]))):
        u = f"((t-{t0})/{t1 - t0})"; e = f"if(lt(t,{t1}),{y0}+({y1 - y0})*{u}*{u}*(3-2*{u}),{e})"
    b = f"/tmp/badge_{let or 'x'}.png"; badge(let, b)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "7", "-i", f"{shots}/{page}.png", "-i", b, "-filter_complex",
        f"[0:v]crop=1080:1920:0:'{e}':exact=1[a];[a][1:v]overlay=0:0,format=yuv420p", "-c:v", "libx264", "-crf", "20", "-preset", "fast", f"{out}/beispiel_{n}.mp4"], check=True)
