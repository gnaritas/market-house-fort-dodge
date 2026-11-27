#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Market House (Fort Dodge, IA), t_d3705cb9.
Layout is left-aligned editorial (NOT marisol's centered stack): bark ground,
marigold rules top+bottom, mono kicker, caps sans headline 3 lines (line 3 marigold),
serif body copy, flat marigold stub block, arched shop-window art on the right.
Geometry guard (art left edge) >= 838, enforced by assertion."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1200, 630
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public", "og.png")
BARK = (36, 26, 20); ESPRESSO = (28, 19, 14)
CREAM = (247, 241, 230); MARIGOLD = (227, 160, 23); MARIGOLD_L = (240, 182, 58)
CLAY = (180, 85, 45); SAGE = (97, 128, 90); LINEN = (251, 247, 239)

def SANS(size, bold=True):
    for c in (f"/System/Library/Fonts/Supplemental/Futura.ttc",
              "/System/Library/Fonts/Helvetica.ttc"):
        try:
            return ImageFont.truetype(c, size, index=(1 if bold and "Futura" in c else 0))
        except OSError:
            pass
    return ImageFont.load_default()

def SERIF(size, italic=False, bold=False):
    for c in ("/System/Library/Fonts/Supplemental/Times New Roman.ttf",
              "/System/Library/Fonts/Times.ttc"):
        try:
            return ImageFont.truetype(c, size, index=(1 if (italic or bold) else 0))
        except OSError:
            pass
    return ImageFont.load_default()

def MONO(size):
    for c in ("/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/Monaco.ttf"):
        try:
            return ImageFont.truetype(c, size, index=1 if size >= 16 else 0)
        except OSError:
            pass
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), BARK)
d = ImageDraw.Draw(img)

# top + bottom marigold rules
d.rectangle([0, 0, W, 10], fill=MARIGOLD)
d.rectangle([0, H - 10, W, H], fill=MARIGOLD)

# left editorial column
MX = 64
y = 74
K = MONO(17)
d.text((MX, y), "S 25TH ST  \u00b7  FORT DODGE, IOWA", font=K, fill=MARIGOLD_L)
y += 44
def measure(f, s):
    bb = d.textbbox((0, 0), s, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]

H1 = SANS(76)
w1, h1 = measure(H1, "MARKET HOUSE")
d.text((MX, y), "MARKET HOUSE", font=H1, fill=CREAM); y += h1 + 12
H1b = SANS(40)
d.text((MX, y), "SHOP IT. MAKE IT.", font=H1b, fill=CREAM); y += measure(H1b, "SHOP IT. MAKE IT.")[1] + 8
d.text((MX, y), "TAKE IT HOME.", font=H1b, fill=MARIGOLD_L); y += measure(H1b, "TAKE IT HOME.")[1] + 26

B = SERIF(22)
sub = ("Charm bar \u00b7 permanent jewelry \u00b7 candle making \u00b7 custom\n"
       "perfume \u00b7 hats & totes \u00b7 embroidered apparel \u00b7 gifts \u00b7\n"
       "classes \u00b7 The Workshop \u2014 a rentable party room")
w2, h2 = measure(B, sub)
d.multiline_text((MX, y), sub, font=B, fill=CREAM, spacing=9); y += h2 + 34 + 18

# flat marigold stub block (not pill, not centered)
ST = MONO(19)
stub = "OPENED NOVEMBER 20, 2026  \u2014  NEXT DOOR TO PERFECT FITZ"
w3, h3 = measure(ST, stub)
d.rectangle([MX, y, MX + w3 + 34, y + h3 + 24], fill=MARIGOLD)
d.text((MX + 17, y + 11), stub, font=ST, fill=ESPRESSO)
stub_bottom = y + h3 + 24

F = MONO(16)
d.text((MX, H - 64), "info@fdmarkethouse.com   \u00b7   320 S 25th Street", font=F, fill=(201, 184, 158))

# ---- right art: arched shop window + charm chain + candle + spool
ART_LEFT = 838
cx = (ART_LEFT + W - 30) // 2   # arch center
d = ImageDraw.Draw(img)
def arc(cx0, cy0, r, a0, a1, width, fill):
    d.arc([cx0 - r, cy0 - r, cx0 + r, cy0 + r], a0, a1, fill=fill, width=width)
AX, AY, AR = cx, 210, 120   # arch center of arc top
d.line([(AX - AR, 460), (AX - AR, AY)], fill=CREAM, width=9)
d.line([(AX + AR, 460), (AX + AR, AY)], fill=CREAM, width=9)
arc(AX, AY, AR, 180, 360, 9, CREAM)
# inner arch
R2 = AR - 26
d.line([(AX - R2, 460), (AX - R2, AY)], fill=(120, 105, 88), width=3)
d.line([(AX + R2, 460), (AX + R2, AY)], fill=(120, 105, 88), width=3)
arc(AX, AY, R2, 180, 360, 3, (120, 105, 88))
d.line([(AX, AY - AR), (AX, 460)], fill=(120, 105, 88), width=3)
# sill
d.line([(AX - AR - 14, 466), (AX + AR + 14, 466)], fill=MARIGOLD, width=9)
# charm chain swag across arch
swag = []
import math
for t in range(21):
    tt = t / 20
    x = AX - 96 + 192 * tt
    yy = AY - 46 + 78 * math.sin(math.pi * tt) ** 1.25
    swag.append((x, yy))
d.line(swag, fill=MARIGOLD, width=5, joint="curve")
# rings + charms
for (ox, col, shape) in [(AX - 66, CREAM, "ring"), (AX, MARIGOLD_L, "heart"),
                         (AX + 66, CREAM, "ring")]:
    idx = min(range(21), key=lambda i: abs(swag[i][0] - ox))
    sy = swag[idx][1]
    d.line([(ox, sy), (ox, sy + 22)], fill=CREAM, width=3)
    cy0 = sy + 22
    if shape == "ring":
        d.ellipse([ox - 14, cy0, ox + 14, cy0 + 28], outline=col, width=3)
    else:
        d.ellipse([ox - 16, cy0 + 2, ox + 16, cy0 + 34], fill=col)
        d.polygon([(ox - 15, cy0 + 20), (ox + 15, cy0 + 20), (ox, cy0 + 44)], fill=col)
# star + drop side charms
d.line([(AX - 30, AY - 30), (AX - 30, AY - 8)], fill=CREAM, width=3)
def star(x, yy, r, col):
    pts = []
    for k in range(10):
        ang = math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(ang), yy - rr * math.sin(ang)))
    d.polygon(pts, fill=col)
star(AX - 30, AY + 8, 13, SAGE)
star(AX + 30, AY - 44, 8, MARIGOLD)
# candle jar lower-left of arch
jx, jy = AX - 150, 380
d.rectangle([jx, jy, jx + 56, jy + 52], fill=CREAM)
d.rectangle([jx, jy, jx + 56, jy + 14], fill=MARIGOLD)
d.line([(jx + 28, jy - 10), (jx + 28, jy)], fill=CREAM, width=4)
d.ellipse([jx + 19, jy - 30, jx + 37, jy - 8], fill=MARIGOLD)
d.ellipse([jx + 23, jy - 24, jx + 33, jy - 10], fill=LINEN)
# spool lower-right
sx, sy2 = AX + 96, 386
d.rectangle([sx, sy2, sx + 46, sy2 + 46], fill=SAGE)
d.rectangle([sx - 5, sy2 - 6, sx + 51, sy2 + 6], fill=CREAM)
d.rectangle([sx - 5, sy2 + 40, sx + 51, sy2 + 52], fill=CREAM)
for k in range(3):
    d.line([(sx + 5, sy2 + 14 + k * 10), (sx + 41, sy2 + 14 + k * 10)], fill=ESPRESSO, width=3)
# sparkles + dots
def plus_star(x, yy, r, col):
    d.line([(x - r, yy), (x + r, yy)], fill=col, width=3)
    d.line([(x, yy - r), (x, yy + r)], fill=col, width=3)
plus_star(ART_LEFT + 26, 120, 10, MARIGOLD)
plus_star(W - 60, 320, 7, CREAM)
d.ellipse([W - 100, 150, W - 86, 164], fill=CLAY)
d.ellipse([ART_LEFT + 8, 320, ART_LEFT + 20, 332], fill=SAGE)

assert MX + max(w1, 0) < ART_LEFT, "headline collides with art"
assert MX + w2 < ART_LEFT, "sub copy collides with art"
assert stub_bottom < H - 74, "stub block collides with footer line"
os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG")
print("wrote", OUT)
