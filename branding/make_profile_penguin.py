"""Profilbild: Pinguin-Brustbild im Kreis, mit grünem Akzent (passend zur Wortmarke)."""
from PIL import Image, ImageDraw, ImageFilter
import os
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, "..", "pinguin", "mundbewegung")
S = 2160  # intern 2x rendern, dann auf 1080 runter
GREEN = (22, 163, 74)

def radial(c_in, c_out):
    g = Image.new("RGB", (S, S), c_out); m = Image.new("L", (S, S), 0); d = ImageDraw.Draw(m)
    for i in range(60):
        r = S * (0.75 - i * 0.0105); v = int(255 * (i / 59) ** 1.3)
        d.ellipse([S / 2 - r, S * 0.42 - r, S / 2 + r, S * 0.42 + r], fill=v)
    m = m.filter(ImageFilter.GaussianBlur(S * 0.03))
    return Image.composite(Image.new("RGB", (S, S), c_in), g, m)

def make(pose, bg_in, bg_out, ring, name, width=0.88, dy=0.17):
    bg = radial(bg_in, bg_out).convert("RGBA")
    p = Image.open(os.path.join(P, f"pinguin_{pose}_mund_zu.png")).convert("RGBA")
    w = int(S * width); h = int(p.height * w / p.width)
    p = p.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=3, percent=60, threshold=2))
    # weicher Schatten
    d = ImageDraw.Draw(bg)
    if ring:  # dünner grüner Ring hinter dem Pinguin (Pinguin ragt darüber hinaus)
        m = S * 0.05; d.ellipse([m, m, S - m, S - m], outline=GREEN, width=int(S * 0.018))
    sh = Image.new("RGBA", p.size, (0, 0, 0, 0)); sh.putalpha(p.getchannel("A").point(lambda a: int(a * 0.28)))
    sh = sh.filter(ImageFilter.GaussianBlur(S * 0.02))
    x = (S - w) // 2 + int(S * 0.02); y = int(S * dy)
    bg.alpha_composite(sh, (x + int(S * 0.012), y + int(S * 0.02))); bg.alpha_composite(p, (x, y))
    out = bg.resize((1080, 1080), Image.LANCZOS).convert("RGB")
    out.save(os.path.join(D, "out", f"{name}.png")); out.save(os.path.join(D, "out", f"{name}.jpg"), quality=96)

os.makedirs(os.path.join(D, "out"), exist_ok=True)
make("erklaerend", (40, 44, 52), (14, 15, 18), True, "profil_pinguin_dunkel")
make("erklaerend", (233, 246, 236), (196, 228, 205), False, "profil_pinguin_gruen")
make("neutral", (255, 250, 240), (238, 230, 214), True, "profil_pinguin_creme", width=0.82, dy=0.17)
print("ok")
