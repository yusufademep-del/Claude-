"""Börsenlehre-Wortmarke: 'börsenlehre.' in Montserrat Black, ö-Punkte = zwei Kerzen (grün/rot), grüner Schlusspunkt."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(D, "..", "video-tools", "pkgs", "expo-google-fonts-montserrat-0.2.3", "package", "Montserrat_900Black.ttf")
GREEN, RED = (22, 163, 74), (220, 38, 38)

def wordmark(size, ink=(17, 17, 17), track=-0.045):
    f = ImageFont.truetype(FONT, size)
    word = "borsenlehre"
    # Breite mit engerem Zeichenabstand
    xs, x = [], 0
    for ch in word:
        xs.append(x); x += f.getlength(ch) + track * size
    w = int(x + size * 0.45); asc, desc = f.getmetrics(); h = int((asc + desc) * 1.35)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    top = int(h - (asc + desc)) - int(size * 0.02)
    for ch, xx in zip(word, xs):
        d.text((xx, top), ch, font=f, fill=ink)
    # Kerzen statt Umlautpunkte über dem "o" (Index 1)
    ob = f.getbbox("o"); ox = xs[1] + ob[0]; ow = ob[2] - ob[0]; otop = top + ob[1]
    cw = ow * 0.23; gap = ow * 0.14
    cx1 = ox + ow / 2 - gap / 2 - cw; cx2 = ox + ow / 2 + gap / 2
    base = otop - size * 0.08
    for cx, col, bh, off in ((cx1, GREEN, size * 0.2, 0), (cx2, RED, size * 0.14, size * 0.04)):
        wick = cw * 0.24; mid = cx + cw / 2
        d.rectangle([mid - wick / 2, base - bh - off - size * 0.05, mid + wick / 2, base - off + size * 0.025], fill=col)
        d.rounded_rectangle([cx, base - bh - off, cx + cw, base - off], radius=cw * 0.18, fill=col)
    # grüner Schlusspunkt
    r = size * 0.115; px = x + size * 0.07; py = top + ob[3] - r
    d.ellipse([px, py - r, px + 2 * r, py + r], fill=GREEN)
    return im.crop(im.getbbox())

def place(canvas, mark, maxw, maxh, cy=None):
    s = min(maxw / mark.width, maxh / mark.height)
    m = mark.resize((int(mark.width * s), int(mark.height * s)), Image.LANCZOS)
    cy = canvas.height // 2 if cy is None else cy
    canvas.alpha_composite(m, ((canvas.width - m.width) // 2, cy - m.height // 2))

def monogram(ink=(17, 17, 17), size=900):
    f = ImageFont.truetype(FONT, size)
    im = Image.new("RGBA", (int(size * 1.2), int(size * 1.3)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((0, 0), "b", font=f, fill=ink)
    bb = f.getbbox("b"); r = size * 0.115
    px = bb[2] + size * 0.05; py = bb[3] - r
    d.ellipse([px, py - r, px + 2 * r, py + r], fill=GREEN)
    return im.crop(im.getbbox())

out = os.path.join(D, "out"); os.makedirs(out, exist_ok=True)
wm = wordmark(400)
# 1) Wortmarke transparent + weiß (für Banner, Website, Wasserzeichen)
t = Image.new("RGBA", (wm.width + 160, wm.height + 160), (0, 0, 0, 0)); t.alpha_composite(wm, (80, 80)); t.save(f"{out}/boersenlehre_wortmarke_transparent.png")
w = Image.new("RGBA", (2400, 1200), (255, 255, 255, 255)); place(w, wm, 2000, 900); w.convert("RGB").save(f"{out}/boersenlehre_wortmarke_weiss.png")
# 2) Profilbild Wortmarke (wie Vorlage) – kreissicher
p = Image.new("RGBA", (1080, 1080), (255, 255, 255, 255)); place(p, wm, 860, 400); p.convert("RGB").save(f"{out}/profil_wortmarke_weiss.png")
wmw = wordmark(400, ink=(255, 255, 255))
p = Image.new("RGBA", (1080, 1080), (17, 17, 17, 255)); place(p, wmw, 860, 400); p.convert("RGB").save(f"{out}/profil_wortmarke_dunkel.png")
# 3) Profilbild Monogramm "b." (gut lesbar im kleinen Kreis)
mg = monogram()
p = Image.new("RGBA", (1080, 1080), (255, 255, 255, 255)); place(p, mg, 620, 620, cy=560); p.convert("RGB").save(f"{out}/profil_monogramm_weiss.png")
p = Image.new("RGBA", (1080, 1080), (17, 17, 17, 255)); place(p, monogram(ink=(255, 255, 255)), 620, 620, cy=560); p.convert("RGB").save(f"{out}/profil_monogramm_dunkel.png")
print("ok")
