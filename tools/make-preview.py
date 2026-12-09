# -*- coding: utf-8 -*-
"""Render the 1200x630 link-preview card for the portfolio page."""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG      = (13, 17, 23)
PANEL   = (22, 27, 34)
LINE    = (48, 54, 61)
TEXT    = (230, 237, 243)
MUTED   = (145, 152, 161)
GREEN   = (126, 231, 135)
GREEN_D = (46, 160, 67)
BLUE    = (121, 192, 255)

F = "C:/Windows/Fonts/"
def ui(size, weight="b"):
    return ImageFont.truetype(F + {"b": "segoeuib.ttf", "r": "segoeui.ttf",
                                   "sb": "seguisb.ttf", "l": "segoeuil.ttf"}[weight], size)
def mono(size, bold=False):
    return ImageFont.truetype(F + ("consolab.ttf" if bold else "consola.ttf"), size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# --- 30px grid ------------------------------------------------------------
grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grid)
for x in range(0, W, 30):
    gd.line([(x, 0), (x, H)], fill=(*LINE, 70))
for y in range(0, H, 30):
    gd.line([(0, y), (W, y)], fill=(*LINE, 70))
img = Image.alpha_composite(img.convert("RGBA"), grid)

# --- green glow, top right ------------------------------------------------
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
cx, cy, rx, ry = int(W * 0.88), -70, 620, 430
steps = 140
for i in range(steps, 0, -1):
    f = i / steps
    a = int(52 * (1 - f) ** 2.1)
    if a <= 0:
        continue
    gd.ellipse([cx - rx * f, cy - ry * f, cx + rx * f, cy + ry * f],
               fill=(*GREEN_D, a))
img = Image.alpha_composite(img, glow).convert("RGB")
d = ImageDraw.Draw(img)

def tracked(xy, text, font, fill, spacing=0.0):
    """Draw text with extra letter spacing; returns the x advance."""
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + spacing
    return x - xy[0]

def rrect(box, radius, fill, outline):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=1)

PAD = 70

# --- eyebrow --------------------------------------------------------------
tracked((PAD, 58), "PYTHON  ·  GO  ·  RUST  ·  BACKEND & AUTOMATION", ui(20, "b"), GREEN, 2.8)

# --- name -----------------------------------------------------------------
d.text((PAD - 4, 92), "Matvei Karyakin", font=ui(86, "b"), fill=TEXT)

# --- role -----------------------------------------------------------------
y = 205
part1 = "Пишу ту часть системы, "
part2 = "которая должна что-то пережить"
f_r, f_b = ui(29, "r"), ui(29, "b")
d.text((PAD, y), part1, font=f_r, fill=MUTED)
d.text((PAD + d.textlength(part1, font=f_r), y), part2, font=f_b, fill=TEXT)

# --- stat cards -----------------------------------------------------------
stats = [("12",      "открытых репозиториев"),
         ("728",     "тестов, CI зелёный"),
         ("Linux + Windows", "Python, Rust, WebAssembly"),
         ("5",       "отчётов открыть в браузере")]
top, bot, gap = 288, 452, 18
cw = (W - 2 * PAD - gap * (len(stats) - 1)) / len(stats)
for i, (num, label) in enumerate(stats):
    x0 = PAD + i * (cw + gap)
    rrect([x0, top, x0 + cw, bot], 14, PANEL, LINE)
    if num == "Linux + Windows":
        fn = ui(33, "b")
        d.text((x0 + 22, top + 26), "Linux +", font=fn, fill=GREEN)
        d.text((x0 + 22, top + 64), "Windows", font=fn, fill=GREEN)
        ly = top + 112
    else:
        d.text((x0 + 22, top + 20), num, font=ui(52, "b"), fill=GREEN)
        ly = top + 92
    fl = ui(17, "r")
    words, line, lines = label.split(), "", []
    for w in words:
        trial = (line + " " + w).strip()
        if d.textlength(trial, font=fl) > cw - 40 and line:
            lines.append(line); line = w
        else:
            line = trial
    lines.append(line)
    for n, ln in enumerate(lines[:2]):
        d.text((x0 + 22, ly + n * 22), ln, font=fl, fill=MUTED)

# --- footer ---------------------------------------------------------------
fy = 520
d.text((PAD, fy), "seeravstm-dot.github.io/portfolio", font=mono(27, True), fill=BLUE)
tg = "Telegram @undkkk"
f_tg = mono(24)
d.text((W - PAD - d.textlength(tg, font=f_tg), fy + 3), tg, font=f_tg, fill=MUTED)

# --- accent rule ----------------------------------------------------------
d.rectangle([0, H - 7, W, H], fill=GREEN_D)

out = sys.argv[1]
img.save(out, "PNG", optimize=True)
print("wrote", out, img.size)
