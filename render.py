#!/usr/bin/env python3
"""THE WORLD TODAY - Saturday 28 November 2026. One-day news image, 1024x1024.
Drawn fresh with Pillow: flat illustrated scenes (not photographs), newspaper layout.
Render: python3 render.py  ->  entry.png (1024x1024, <=1 MiB).
main.py (repo root) only copies entry.png to /output/entry.png.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 241, 227)
PANEL = (255, 253, 246)
INK = (20, 20, 20)
MUTED = (90, 86, 74)
RULE = (60, 58, 50)
RED = (169, 35, 24)
NAVY = (30, 58, 95)
BLUE = (46, 94, 140)
GOLD = (138, 109, 0)
GREEN = (46, 107, 52)
TEAL = (47, 107, 107)

FD = "/usr/share/fonts/truetype/dejavu/"

def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)
SANS_O = lambda s: F("DejaVuSans-Oblique.ttf", s)

CHIP_FILL = {"CONFIRMED": GREEN, "REPORTED": BLUE, "CLAIM": RED, "ONGOING": GOLD}

def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def text_block(d, x, y, text, font, max_w, max_lines, fill=INK, lh=None):
    """Draw wrapped text; assert it fits. Returns y after last line."""
    lines = wrap(d, text, font, max_w)
    assert len(lines) <= max_lines, f"OVERFLOW ({len(lines)}>{max_lines}): {text!r}"
    lh = lh or int(font.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def chip(d, x, y, label):
    f = SANS_B(10)
    w = int(d.textlength(label, font=f)) + 12
    h = 16
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=CHIP_FILL[label])
    d.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return w

def num_badge(d, x, y, n):
    f = SANS_B(11)
    s = str(n)
    w = max(18, int(d.textlength(s, font=f)) + 10)
    d.ellipse([x, y, x + w, y + 18], fill=NAVY)
    d.text((x + (w - d.textlength(s, font=f)) / 2, y + 2), s, font=f, fill=(255, 255, 255))

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 4], fill=INK)
d.text((W / 2, 14), "THE WORLD TODAY", font=SERIF_B(56), fill=INK, anchor="ma")
d.line([24, 88, W - 24, 88], fill=RULE, width=1)
d.text((24, 92), "ONE DAY  ·  ONE PAGE  ·  36 STORIES", font=SANS_B(11), fill=MUTED)
d.text((W / 2, 92), "SATURDAY 28 NOVEMBER 2026", font=SANS_B(20), fill=RED, anchor="ma")
d.text((W - 24, 92), "No. 332", font=SANS_B(11), fill=MUTED, anchor="ra")
d.line([24, 118, W - 24, 118], fill=INK, width=2)

# ---------------------------------------------------------------- 4-number strip (drawn after cards in layout order below)
def draw_strip(y0=304, h=44):
    cells = [
        ("$13.1BN", "BLACK FRIDAY ONLINE SALES (FRI)"),
        ("1,246", "DRONES RUSSIA CLAIMS DOWNED"),
        ("7", "PUPILS KILLED IN KUNAR BLAST"),
        ("50,775", "DOW, +1.2% (FRI)"),
    ]
    d.rectangle([24, y0, W - 24, y0 + h], fill=NAVY)
    cw = (W - 48) // 4
    for i, (num, lab) in enumerate(cells):
        x = 24 + i * cw
        if i:
            d.line([x, y0 + 6, x, y0 + h - 6], fill=(120, 140, 170), width=1)
        d.text((x + cw / 2, y0 + 5), num, font=SANS_B(19), fill=(255, 255, 255), anchor="ma")
        d.text((x + cw / 2, y0 + 27), lab, font=SANS_B(9), fill=(200, 210, 225), anchor="ma")

# ---------------------------------------------------------------- scenes (flat illustrations)
def scene_macys(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 205, 232))
    for bx, bw, bh in [(0, 34, 62), (w - 40, 30, 78), (w - 86, 26, 52)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(52, 68, 96))
        for wy in range(y + h - bh + 6, y + h - 4, 12):
            for wx in range(x + bx + 5, x + bx + bw - 6, 11):
                d.rectangle([wx, wy, wx + 5, wy + 6], fill=(240, 214, 110))
    for cx, cy, r, col in [(w * 0.30, 34, 20, RED), (w * 0.55, 26, 24, GOLD),
                            (w * 0.78, 38, 18, BLUE)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=col)
        d.line([x + cx, y + cy + r, x + cx, y + h - 22], fill=INK, width=1)
    for px, py, col in [(w * 0.12, 58, RED), (w * 0.42, 70, GOLD), (w * 0.66, 62, (255, 255, 255)),
                        (w * 0.88, 66, RED), (w * 0.22, 82, BLUE)]:
        d.rectangle([x + px, y + py, x + px + 5, y + py + 3], fill=col)
    for i in range(9):
        cx = x + 14 + i * (w - 28) / 8
        d.ellipse([cx - 4, y + h - 14, cx + 4, y + h - 6], fill=(30, 30, 30))

def scene_kunar(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 186))
    d.polygon([(x + 18, y + h - 46), (x + w * 0.42, y + h - 46),
               (x + w * 0.42, y + 26), (x + 18, y + 26)], fill=(196, 178, 140))
    d.polygon([(x + 12, y + 28), (x + w * 0.42 + 6, y + 28),
               (x + w * 0.42 - 8, y + 12), (x + 26, y + 12)], fill=(140, 60, 40))
    for wx in range(6):
        d.rectangle([x + 30 + wx * 22, y + 40, x + 44 + wx * 22, y + 56], fill=(60, 60, 60))
    d.rectangle([x + w * 0.20, y + h - 46, x + w * 0.20 + 18, y + h - 18], fill=(70, 50, 40))
    for cx, cy, r in [(w * 0.62, 34, 16), (w * 0.70, 22, 20), (w * 0.78, 38, 14)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=(120, 118, 110))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(150, 132, 104))
    d.line([x + w * 0.55, y + h - 6, x + w * 0.72, y + h - 12], fill=(90, 70, 50), width=2)

def scene_drones(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 28, 52))
    for sx, sy in [(0.06, 0.15), (0.16, 0.08), (0.34, 0.12), (0.48, 0.08), (0.62, 0.16),
                   (0.72, 0.07), (0.85, 0.14), (0.94, 0.22), (0.12, 0.30), (0.55, 0.30)]:
        d.ellipse([x + sx * w - 2, y + sy * h - 2, x + sx * w + 2, y + sy * h + 2], fill=(255, 255, 255))
    # dark skyline silhouette along the base, a few lit windows
    for bx, bw, bh in [(0, 34, 20), (34, 26, 28), (60, 30, 16), (90, 24, 24), (114, 30, 18),
                       (144, 28, 26), (172, 26, 16), (198, 30, 22), (228, 26, 28),
                       (254, 30, 18), (284, 31, 24)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(8, 12, 26))
    for wx, wy in [(0.127, 0.75), (0.311, 0.795), (0.483, 0.773),
                   (0.654, 0.818), (0.749, 0.75), (0.927, 0.795)]:
        d.rectangle([x + wx * w, y + wy * h, x + wx * w + 3, y + wy * h + 4], fill=(240, 190, 60))
    # interception starbursts (orange/red), between and below the drones
    for bx, by, r in [(0.38, 0.62, 12), (0.66, 0.58, 12), (0.92, 0.68, 11)]:
        cx, cy = x + bx * w, y + by * h
        for ux, uy in [(1, 0), (0, 1), (-1, 0), (0, -1),
                       (0.7, 0.7), (0.7, -0.7), (-0.7, 0.7), (-0.7, -0.7)]:
            d.line([cx - ux * r, cy - uy * r, cx + ux * r, cy + uy * r],
                   fill=(255, 140, 40), width=3)
            d.line([cx - ux * r * 0.55, cy - uy * r * 0.55, cx + ux * r * 0.55, cy + uy * r * 0.55],
                   fill=(220, 60, 30), width=2)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 220, 120))
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 255, 255))
    # drones: light-grey body + white outline, bright white rotor lines
    for dx, dy in [(0.24, 0.32), (0.52, 0.18), (0.80, 0.38)]:
        cx, cy = x + dx * w, y + dy * h
        d.rectangle([cx - 14, cy - 5, cx + 14, cy + 5], fill=(205, 210, 220),
                    outline=(255, 255, 255), width=2)
        d.line([cx - 20, cy - 10, cx + 20, cy - 10], fill=(255, 255, 255), width=3)
        d.line([cx - 20, cy + 10, cx + 20, cy + 10], fill=(255, 255, 255), width=3)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)

def scene_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 196))
    d.rectangle([x + 14, y + 14, x + w - 14, y + h - 8], fill=(255, 255, 255))
    d.rectangle([x + 14, y + 14, x + w - 14, y + 22], fill=RED)
    d.rectangle([x + w / 2 - 4, y + 30, x + w / 2 + 4, y + 46], fill=RED)
    d.rectangle([x + w / 2 - 8, y + 34, x + w / 2 + 8, y + 42], fill=RED)
    d.rectangle([x + 26, y + 50, x + 40, y + h - 8], fill=(70, 90, 120))
    d.rectangle([x + w - 40, y + 50, x + w - 26, y + h - 8], fill=(70, 90, 120))

def scene_victoria(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 190))
    d.rectangle([x + w * 0.30, y + 26, x + w * 0.70, y + h - 10], fill=(90, 60, 30))
    d.rectangle([x + w * 0.26, y + 18, x + w * 0.74, y + 28], fill=(70, 45, 20))
    d.rectangle([x + w * 0.44, y + 14, x + w * 0.56, y + 20], fill=(0, 0, 0))
    d.polygon([(x + w * 0.42, y + 2), (x + w * 0.50, y + 12), (x + w * 0.44, y + 16),
               (x + w * 0.52, y + 20), (x + w * 0.62, y + 4)], fill=(255, 255, 255))
    d.line([x + w * 0.42, y + 6, x + w * 0.50, y + 14], fill=GREEN, width=3)
    d.line([x + w * 0.50, y + 14, x + w * 0.62, y + 2], fill=GREEN, width=3)

def scene_taiwan(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 210, 205))
    d.polygon([(x + 12, y + h - 14), (x + 34, y + 22), (x + 60, y + 14),
               (x + 84, y + 30), (x + w - 12, y + h - 14)], fill=(80, 140, 90))
    for px, py in [(0.22, 0.22), (0.5, 0.14), (0.78, 0.24)]:
        cx, cy = x + px * w, y + py * h
        d.polygon([(cx - 12, cy), (cx + 12, cy), (cx + 2, cy - 5), (cx - 2, cy - 5)], fill=(60, 60, 60))
        d.rectangle([cx - 2, cy - 10, cx + 2, cy - 4], fill=(60, 60, 60))
    d.rectangle([x + w * 0.36, y + h - 34, x + w * 0.64, y + h - 10], fill=(120, 60, 40))

def scene_spain(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 220, 180))
    d.polygon([(x + 16, y + 18), (x + w - 16, y + 18), (x + w / 2, y + 6)], fill=(120, 60, 40))
    d.rectangle([x + 16, y + 18, x + w - 16, y + 26], fill=(150, 110, 70))
    for i in range(4):
        cx = x + 30 + i * (w - 60) / 3
        d.rectangle([cx - 5, y + 26, cx + 5, y + h - 12], fill=(240, 235, 220))
    d.rectangle([x + 16, y + h - 12, x + w - 16, y + h - 6], fill=(150, 110, 70))
    d.rectangle([x + w * 0.42, y + 34, x + w * 0.58, y + h - 12], fill=(70, 50, 40))

def scene_germany(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 200, 214))
    d.rectangle([x + 14, y + 34, x + w - 14, y + h - 8], fill=(230, 228, 220))
    d.pieslice([x + w * 0.32, y + 6, x + w * 0.68, y + 42], 180, 360, fill=(90, 110, 130))
    for i in range(4):
        cx = x + 28 + i * (w - 56) / 3
        d.rectangle([cx - 4, y + 40, cx + 4, y + h - 8], fill=(180, 175, 165))
    for i, col in enumerate([(0, 0, 0), RED, (240, 200, 60)]):
        d.rectangle([x + w * 0.62, y + 48 + i * 6, x + w - 22, y + 53 + i * 6], fill=col)

def scene_kenya(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 205, 170))
    d.polygon([(x + 16, y + 20), (x + w - 16, y + 20), (x + w / 2, y + 8)], fill=(110, 80, 50))
    d.rectangle([x + 16, y + 20, x + w - 16, y + 26], fill=(140, 105, 65))
    for i in range(3):
        cx = x + 32 + i * (w - 64) / 2
        d.rectangle([cx - 4, y + 26, cx + 4, y + h - 10], fill=(245, 240, 225))
    d.rectangle([x + 16, y + h - 10, x + w - 16, y + h - 5], fill=(140, 105, 65))
    d.line([x + w * 0.68, y + 44, x + w * 0.86, y + 32], fill=(80, 55, 30), width=3)
    d.rectangle([x + w * 0.80, y + 28, x + w * 0.94, y + 36], fill=(80, 55, 30))

def scene_peru(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(175, 205, 225))
    d.polygon([(x, y + h), (x + w * 0.30, y + 14), (x + w * 0.55, y + h)], fill=(110, 130, 110))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.75, y + 8), (x + w, y + h)], fill=(90, 110, 95))
    d.polygon([(x + w * 0.24, y + 24), (x + w * 0.30, y + 14), (x + w * 0.36, y + 24)], fill=(255, 255, 255))
    cx, cy = x + w * 0.55, y + 26
    d.ellipse([cx - 16, cy - 7, cx + 16, cy + 7], fill=RED)
    d.rectangle([cx + 14, cy - 2, cx + 30, cy + 2], fill=RED)
    d.line([cx - 22, cy - 12, cx + 22, cy - 12], fill=INK, width=2)
    d.line([cx, cy + 7, cx - 4, cy + 16], fill=INK, width=2)

def scene_chess(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(215, 200, 170))
    sq = min(w, h - 8) / 8
    ox, oy = x + (w - sq * 8) / 2, y + 4
    for r in range(8):
        for c in range(8):
            col = (245, 240, 225) if (r + c) % 2 == 0 else (60, 50, 40)
            d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq], fill=col)
    d.ellipse([ox + sq * 2.2, oy + sq * 1.2, ox + sq * 3.0, oy + sq * 2.0], fill=(255, 255, 255),
              outline=INK, width=1)
    d.ellipse([ox + sq * 5.2, oy + sq * 5.2, ox + sq * 6.0, oy + sq * 6.0], fill=INK)

def scene_amazon(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 205, 215))
    d.polygon([(x + 10, y + 22), (x + w - 10, y + 22), (x + w / 2, y + 8)], fill=(70, 80, 95))
    d.rectangle([x + 10, y + 22, x + w - 10, y + h - 8], fill=(140, 150, 165))
    d.rectangle([x + w * 0.42, y + 40, x + w * 0.58, y + h - 8], fill=(50, 55, 65))
    for bx, by, s in [(0.14, 0.62, 12), (0.24, 0.68, 10), (0.72, 0.62, 12)]:
        d.rectangle([x + bx * w, y + by * h, x + bx * w + s, y + by * h + s], fill=(190, 140, 60))
    d.line([x + w * 0.84, y + 30, x + w * 0.84, y + h - 8], fill=INK, width=2)
    d.rectangle([x + w * 0.74, y + 18, x + w * 0.94, y + 32], fill=(255, 255, 255), outline=INK)

def scene_davis(x, y, w, h):
    # Court, kept from v3.
    d.rectangle([x, y, x + w, y + h], fill=(120, 160, 100))
    d.rectangle([x + 10, y + 10, x + w - 10, y + h - 10], fill=(70, 120, 80))
    d.rectangle([x + 10, y + 10, x + w - 10, y + h - 10], outline=(255, 255, 255), width=2)
    d.line([x + w / 2, y + 10, x + w / 2, y + h - 10], fill=(255, 255, 255), width=2)
    # Far player (top half, red shirt) — left of centre so the CONFIRMED
    # chip (top-right) does not cover him; drawn before the net so the net
    # crosses in front of his legs, as on a real court.
    d.ellipse([x + 84, y + 10, x + 92, y + 18], fill=(240, 200, 160), outline=INK)
    d.rectangle([x + 84, y + 18, x + 92, y + 26], fill=RED)
    d.line([x + 86, y + 26, x + 85, y + 30], fill=INK, width=2)
    d.line([x + 90, y + 26, x + 91, y + 30], fill=INK, width=2)
    # Net across the middle: dark band + white top edge + mesh ticks, with
    # posts at both ends — distinct from the white court lines.
    d.rectangle([x + 10, y + 27, x + w - 10, y + 32], fill=(35, 35, 35))
    d.line([x + 10, y + 27, x + w - 10, y + 27], fill=(255, 255, 255), width=2)
    for mx in range(x + 17, x + w - 10, 7):
        d.line([mx, y + 29, mx, y + 32], fill=(110, 110, 110), width=1)
    d.rectangle([x + 8, y + 25, x + 12, y + 34], fill=(30, 30, 30))
    d.rectangle([x + w - 12, y + 25, x + w - 8, y + 34], fill=(30, 30, 30))
    # Near player (bottom half, blue shirt).
    d.ellipse([x + 36, y + 34, x + 44, y + 42], fill=(240, 200, 160), outline=INK)
    d.rectangle([x + 36, y + 42, x + 44, y + 50], fill=BLUE)
    d.line([x + 38, y + 50, x + 36, y + 55], fill=INK, width=2)
    d.line([x + 42, y + 50, x + 44, y + 55], fill=INK, width=2)
    # Racket in the near player's hands: oval head + string grid (chords
    # clipped to the ellipse) + diagonal handle with a grip.
    rcx, rcy, rx, ry = x + 58, y + 36, 10, 12
    for dx in (-5, 0, 5):
        hc = ry * math.sqrt(1 - (dx / rx) ** 2)
        d.line([rcx + dx, rcy - hc, rcx + dx, rcy + hc], fill=(235, 235, 215), width=1)
    for dy in (-6, 0, 6):
        hc = rx * math.sqrt(1 - (dy / ry) ** 2)
        d.line([rcx - hc, rcy + dy, rcx + hc, rcy + dy], fill=(235, 235, 215), width=1)
    d.ellipse([rcx - rx, rcy - ry, rcx + rx, rcy + ry], outline=(150, 110, 60), width=3)
    d.line([rcx - 4, rcy + ry - 1, x + 46, y + 53], fill=(150, 110, 60), width=3)
    d.line([x + 51, y + 49, x + 46, y + 53], fill=(90, 60, 30), width=4)
    # Ball, moved clear of the CONFIRMED chip (bottom-right, fully visible).
    d.ellipse([x + w * 0.81 - 6, y + h * 0.72 - 6, x + w * 0.81 + 6, y + h * 0.72 + 6],
              fill=(220, 230, 60), outline=INK)

SCENES = [scene_macys, scene_kunar, scene_drones, scene_gaza, scene_victoria,
          scene_taiwan, scene_spain, scene_germany, scene_kenya, scene_peru,
          scene_chess, scene_amazon, scene_davis]

# ---------------------------------------------------------------- cards
BIG = [
    ("MACY'S PARADE MARCHES AT LAST",
     "100th Thanksgiving Day Parade steps off in New York, two days late after a storm forced the first postponement in its history.",
     "CONFIRMED"),
    ("BLAST BESIDE A SCHOOL KILLS 7 PUPILS IN KUNAR",
     "Explosion at a depot in Asadabad wounds up to 99; officials suspect negligence at the store beside the middle school.",
     "REPORTED"),
    ("MOSCOW CLAIMS 1,246 DRONES DOWN IN ONE NIGHT",
     "Record claim, unverified; Kyiv proposes a Black Sea ceasefire as Moscow stays silent.",
     "CLAIM"),
]
SMALL = [
    ("ISRAELI STRIKE KILLS TWO MSF STAFF IN GAZA CITY",
     "Hit outside a clinic; MSF counts 17 of its staff killed.",
     "CONFIRMED"),
    ("LIBERALS SWEEP VICTORIA; LABOR'S 12 YEARS END",
     "Jess Wilson set to be the first woman elected premier.",
     "CONFIRMED"),
    ("TAIWAN VOTES AS CHINA SENDS 33 WARPLANES",
     "Local polls in 22 places; a vote on the nuclear-free policy.",
     "CONFIRMED"),
    ("SPAIN PAUSES BEFORE A SNAP ELECTION",
     "Day of reflection; final polls put the PP ahead.",
     "REPORTED"),
    ("GERMANY PASSES RECORD €556BN BUDGET",
     "Bundestag 317–260; €210.4bn borrowed, €12bn for Ukraine.",
     "CONFIRMED"),
    ("DOOMSDAY CULT LEADER GUILTY OF 123 DEATHS",
     "Mackenzie convicted over the Shakahola fast-to-death cult.",
     "CONFIRMED"),
    ("HELICOPTER CRASH KILLS 8 IN PERU'S VRAEM VALLEY",
     "Chopper falls on a rescue mission; the pilot is sole survivor.",
     "REPORTED"),
    ("GUKESH–SINDAROV DRAWN AT 2–2 IN GENEVA",
     "34 moves, 9.Qb1 novelty; Game 5 Sunday, Sindarov White.",
     "CONFIRMED"),
    ("AMAZON WORKERS STRIKE IN 20 COUNTRIES",
     "Global labour walkout runs from Black Friday through Monday.",
     "REPORTED"),
    ("SPAIN BEATS BRITAIN 2–0 TO REACH DAVIS CUP FINAL",
     "Alcaraz sweeps Fery 6-2, 6-1; Spain meets Italy in the final.",
     "CONFIRMED"),
]

def big_card(i, x, y, w, h):
    head, deck, lab = BIG[i]
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=INK, width=1)
    ih = 88
    SCENES[i](x + 1, y + 1, w - 2, ih)
    num_badge(d, x + 8, y + 8, i + 1)
    chip(d, x + w - 8 - (int(d.textlength(lab, font=SANS_B(10))) + 12), y + 8, lab)
    yy = text_block(d, x + 10, y + ih + 10, head, SANS_B(17), w - 20, 2, lh=20)
    text_block(d, x + 10, yy + 2, deck, SANS(10), w - 20, 3, fill=MUTED, lh=13)

def small_card(i, x, y, w, h):
    head, deck, lab = SMALL[i - 3]
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=INK, width=1)
    ih = 58
    SCENES[i](x + 1, y + 1, w - 2, ih)
    num_badge(d, x + 6, y + 6, i + 1)
    chip(d, x + w - 6 - (int(d.textlength(lab, font=SANS_B(10))) + 12), y + 6, lab)
    yy = text_block(d, x + 8, y + ih + 7, head, SANS_B(12), w - 16, 3, lh=13)
    text_block(d, x + 8, yy + 1, deck, SANS(10), w - 16, 2, fill=MUTED, lh=12)

# lead row: 3 big cards
for i in range(3):
    big_card(i, 24 + i * 329, 126, 317, 180)
draw_strip(314, 44)
# two rows of 5 small cards
for r in range(2):
    for c in range(5):
        i = 3 + r * 5 + c
        small_card(i, 24 + c * 197, 366 + r * 144, 187, 136)

# ---------------------------------------------------------------- map + timeline
CONTINENTS = {
    "NA": [(-168, 66), (-155, 70), (-140, 70), (-130, 71), (-120, 72), (-110, 73), (-100, 74),
           (-95, 80), (-88, 82), (-80, 80), (-75, 72), (-68, 62), (-60, 60), (-55, 47),
           (-60, 46), (-65, 44), (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-81, 26),
           (-84, 30), (-82, 28), (-80, 25), (-85, 21), (-90, 21), (-92, 16), (-97, 16),
           (-100, 18), (-105, 20), (-110, 23), (-114, 28), (-117, 32), (-122, 37),
           (-125, 42), (-124, 48), (-130, 55), (-140, 60), (-150, 61), (-158, 58), (-165, 60)],
    "SA": [(-80, 10), (-60, 10), (-50, 0), (-40, -5), (-35, -10), (-40, -20), (-50, -30),
           (-60, -38), (-70, -40), (-73, -50), (-70, -55), (-75, -45), (-80, -30), (-80, -15), (-80, 5)],
    "EU": [(-9, 37), (-9, 43), (-2, 44), (-1, 47), (-4, 48.5), (-1, 49.5), (3, 51),
           (7, 53.5), (8, 55), (8, 57), (10, 59), (5, 60), (6, 62), (12, 65), (18, 69),
           (25, 71), (31, 70), (30, 65), (28, 60), (24, 58), (21, 55), (18, 54),
           (14, 54), (10, 54), (8, 57), (5, 58), (3, 58), (0, 57), (-2, 55), (-5, 53),
           (-5, 50), (-2, 49), (-4, 48), (-2, 46), (-1, 44), (0, 43), (3, 43), (7, 44),
           (10, 44), (12, 44), (14, 42), (16, 40), (18, 40), (20, 39), (23, 37),
           (26, 36), (28, 37), (30, 38), (30, 42), (28, 45), (24, 46), (20, 46),
           (16, 45), (13, 45), (10, 44), (8, 44), (3, 43)],
    "AF": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (40, 20),
           (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (30, -30), (20, -35),
           (15, -30), (12, -18), (10, -5), (9, 4), (-8, 5), (-17, 15)],
    "AS": [(30, 36), (35, 42), (40, 45), (45, 48), (55, 50), (60, 55), (70, 60), (80, 68),
           (90, 72), (100, 75), (110, 76), (130, 72), (150, 70), (160, 66), (170, 66),
           (178, 65), (170, 60), (160, 55), (150, 50), (140, 40), (130, 35), (127, 33),
           (120, 30), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
           (80, 15), (75, 10), (70, 20), (60, 25), (55, 26), (50, 28), (45, 30), (40, 35), (35, 36)],
    "OC": [(113, -22), (114, -30), (115, -35), (120, -34), (130, -32), (135, -35), (140, -38),
           (145, -38), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -15),
           (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
           (118, -20), (113, -22)],
}
# small islands drawn as separate polygons (coastline detail)
ISLANDS = [
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 54), (1, 51), (-2, 50)],  # Britain
    [(-10, 52), (-6, 52), (-6, 55), (-9, 55)],  # Ireland
    [(-22, 64), (-14, 64), (-15, 66), (-20, 66)],  # Iceland
    [(130, 31), (133, 34), (137, 35), (140, 38), (142, 42), (144, 44), (141, 45),
     (139, 40), (136, 36), (132, 33)],  # Japan
    [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (103, -5), (100, -1), (97, 2)],  # Sumatra
    [(105, -6), (110, -7), (114, -8), (114, -7), (108, -6)],  # Java
    [(109, 1), (113, 4), (117, 2), (118, -2), (115, -4), (110, -3)],  # Borneo
    [(131, -1), (136, -2), (141, -3), (146, -6), (147, -8), (142, -8), (137, -6), (132, -4)],  # New Guinea
    [(167, -45), (170, -42), (173, -40), (176, -38), (178, -37), (175, -40),
     (172, -43), (168, -46)],  # New Zealand
    [(44, -16), (47, -15), (50, -17), (49, -22), (46, -25), (44, -22), (43, -18)],  # Madagascar
    [(-84, 22), (-80, 23), (-76, 21), (-74, 20), (-78, 21), (-82, 22)],  # Cuba
    [(80, 9), (81, 7), (80, 6)],  # Sri Lanka
]
# per-continent land shade (fill, lighter inset) — subtle variation, not flat blob
CONT_SHADE = {"NA": ((152, 168, 130), (168, 182, 148)),
              "SA": ((146, 162, 126), (162, 176, 142)),
              "EU": ((160, 174, 140), (176, 188, 156)),
              "AF": ((150, 166, 128), (166, 180, 144)),
              "AS": ((144, 160, 124), (160, 174, 140)),
              "OC": ((156, 170, 134), (172, 184, 150))}
PINS = [(-74, 40.7), (71.1, 34.9), (37.6, 55.7), (34.5, 31.5), (145, -37.8), (121, 25),
        (-3.7, 40.4), (13.4, 52.5), (36.8, -1.3), (-74, -12), (6.1, 46.2), (-122, 47.6),
        (11.3, 44.5)]
PIN_OFF = {2: (21, -6), 6: (-18, 14), 7: (-2, -13), 10: (-17, -14), 12: (15, 16)}  # 0-based: Moscow, Madrid, Berlin, Geneva, Bologna

def draw_map(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(198, 220, 232))
    def px(lon, lat):
        return x0 + (lon + 180) / 360 * w, y0 + (75 - lat) / 135 * h
    # faint ocean graticule, every 30 degrees
    for lon in range(-150, 151, 30):
        gx, _ = px(lon, 0)
        d.line([gx, y0, gx, y0 + h], fill=(172, 196, 211), width=1)
    for lat in (-60, -30, 0, 30, 60):
        _, gy = px(0, lat)
        d.line([x0, gy, x0 + w, gy], fill=(172, 196, 211), width=1)
    def inset(pts, f=0.90):
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        return [(cx + (lo - cx) * f, cy + (la - cy) * f) for lo, la in pts]
    for name, pts in CONTINENTS.items():
        fill, lite = CONT_SHADE[name]
        d.polygon([px(lo, la) for lo, la in pts], fill=fill)
        d.polygon([px(lo, la) for lo, la in inset(pts)], fill=lite)
        d.line([px(lo, la) for lo, la in pts] + [px(*pts[0])], fill=(108, 124, 92), width=1)
    for pts in ISLANDS:
        d.polygon([px(lo, la) for lo, la in pts], fill=(158, 172, 138), outline=(108, 124, 92))
    for i, (lon, lat) in enumerate(PINS):
        cx, cy = px(lon, lat)
        ox, oy = PIN_OFF.get(i, (0, 0))
        dx, dy = cx + ox, cy + oy
        if (ox, oy) != (0, 0):
            # small dot marks the true location; leader to the offset badge
            d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED, outline=(255, 255, 255), width=1)
            d.line([cx, cy, dx, dy], fill=INK, width=1)
        d.ellipse([dx - 7, dy - 7, dx + 7, dy + 7], fill=RED, outline=(255, 255, 255), width=1)
        s = str(i + 1)
        f = SANS_B(9)
        d.text((dx, dy - 1), s, font=f, fill=(255, 255, 255), anchor="mm")

d.rectangle([24, 654, 584, 806], fill=PANEL, outline=INK, width=1)
d.text((36, 660), "WHERE IT HAPPENED — WORLD MAP", font=SANS_B(12), fill=INK)
draw_map(32, 678, 544, 124)

TIMELINE = [
    ("NIGHT", "Houthi cruise missile intercepted over Riyadh — third weapon type in 72 hours."),
    ("MORNING", "Blast at a depot beside a school in Kunar kills 7 pupils."),
    ("MORNING", "Taiwan votes in local elections; China sends 33 warplanes, 8 warships."),
    ("13:30 UTC", "Macy's 100th parade steps off in New York (08:30 ET)."),
    ("AFTERNOON", "Chess Game 4 drawn in Geneva; Gukesh–Sindarov tied 2–2."),
    ("EVENING", "Liberals win Victoria in a landslide; 12 years of Labor end."),
]
d.rectangle([596, 654, 1000, 806], fill=PANEL, outline=INK, width=1)
d.text((608, 660), "THE DAY IN UTC", font=SANS_B(12), fill=INK)
for i, (t, txt) in enumerate(TIMELINE):
    yy = 678 + i * 21
    d.text((608, yy), t, font=SANS_B(10), fill=RED)
    text_block(d, 692, yy, txt, SANS(10), 300, 2, lh=11)

# ---------------------------------------------------------------- ALSO + DATE CHECK
ALSO_L = [
    "NFL: Bills 13–10 Chiefs; Eagles 39–38 Cowboys; Bears 39–35 Lions. (Thu)",
    "EU summit ends with no deal on the €1.582tn budget or a €45bn Ukraine loan. (Fri)",
    "US forces disable the Palau-flagged Pacific Archer in the Gulf of Oman. (Thu/Fri)",
    "Tanker capsizes off Ibiza with 7,000 tonnes of diesel; salvage tow planned. (Fri)",
    "Africa's first trial of an mRNA vaccine against the Bundibugyo Ebola strain begins in Uganda.",
    "At least 8 bodies found on a migrant boat off the Canary Islands.",
]
ALSO_R = [
    "S&P cuts France's credit outlook.",
    "UN peacekeepers prepare to leave southern Lebanon (UNIFIL).",
    "Two American Airlines jets clip wingtips while taxiing at Reagan National.",
    "South Sudan closes voter registration ahead of its first general election.",
    "London: no Tube strike on Saturday, but weekend works shut Paddington.",
    "US markets (Fri): Dow 50,775 (+1.2%), S&P 7,297 (+1.6%), Nasdaq 24,130 (+2.3%).",
]
d.rectangle([24, 814, 664, 966], fill=PANEL, outline=INK, width=1)
d.text((36, 820), "ALSO — FROM THE MORNING PAPERS (FRI 27 NOV)", font=SANS_B(11), fill=INK)
for i, t in enumerate(ALSO_L):
    text_block(d, 36, 838 + i * 21, "•  " + t, SANS(9), 296, 2, lh=11)
for i, t in enumerate(ALSO_R):
    text_block(d, 352, 838 + i * 21, "•  " + t, SANS(9), 296, 2, lh=11)

d.rectangle([676, 814, 1000, 966], fill=PANEL, outline=INK, width=1)
d.text((688, 818), "DATE CHECK", font=SANS_B(12), fill=RED)
d.text((688, 836), "LEFT OUT — NOT 28 NOV", font=SANS_B(10), fill=INK)
for i, t in enumerate(["Merkury sinking — 22 Nov (announced 23 Nov)",
                      "EU summit no-deal — ended Fri 27 Nov",
                      "Black Friday $13.1bn — Fri 27 Nov",
                      "NFL Thursday games — Thu 26 Nov"]):
    d.text((688, 850 + i * 12), "•  " + t, font=SANS(9), fill=MUTED)
d.text((688, 902), "NOT YET — AFTER 28 NOV", font=SANS_B(10), fill=INK)
for i, t in enumerate(["Spain snap election — Sun 29 Nov",
                      "Chess Game 5 — Sun 29 Nov, 15:00 CET",
                      "Davis Cup final — Sun 29 Nov",
                      "Cyber Monday — Mon 30 Nov"]):
    d.text((688, 916 + i * 12), "•  " + t, font=SANS(9), fill=MUTED)

# ---------------------------------------------------------------- footer
d.text((24, 976), "CONFIRMED — verified by ≥2 sources    ·    REPORTED — reported, developing    ·    CLAIM — unverified claim    ·    ONGOING — still developing",
       font=SANS(9), fill=MUTED)
d.text((24, 992), "Scenes are drawn illustrations, not photographs.    Sources: AP · Reuters · BBC · MSF · Adobe Analytics · Barron's — read 29 Nov 2026",
       font=SANS(9), fill=MUTED)
d.text((W - 24, 992), "Times UTC unless noted", font=SANS(9), fill=MUTED, anchor="ra")
d.text((W / 2, 1006), "THE WORLD TODAY  ·  SATURDAY 28 NOVEMBER 2026", font=SANS_B(10), fill=INK, anchor="ma")

img.save(OUT, optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
