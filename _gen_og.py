"""Generate a 1200x630 OG / Twitter card image for kmt-facts.pages.dev.

Style matches the site (newspaper archive look) using:
  paper    #EDEEE9
  card     #FBFBF8
  ink      #1C1F1B
  muted    #6B6F68
  rule     #D7D9D1
  red      #A32C24
  gold     #9A6B00
  blue     #00159A
  slate    #566372
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


# ---- Palette (matches site CSS tokens) ----
PAPER    = (0xED, 0xEE, 0xE9)
CARD     = (0xFB, 0xFB, 0xF8)
INK      = (0x1C, 0x1F, 0x1B)
MUTED    = (0x6B, 0x6F, 0x68)
RULE     = (0xD7, 0xD9, 0xD1)
HAIR     = (0xBF, 0xC2, 0xB8)
RED      = (0xA3, 0x2C, 0x24)
GOLD     = (0x9A, 0x6B, 0x00)
BLUE     = (0x00, 0x15, 0x9A)
SLATE    = (0x56, 0x63, 0x72)
INK_SOFT = (0x33, 0x37, 0x2F)

W, H = 1200, 630
PAD = 72


# ---- Font resolution ----
def pick_font(candidates: list[str], size: int) -> ImageFont.FreeTypeFont:
    """Try fonts in order; fall back to PIL default if none found."""
    font_dir_candidates = [
        r"C:\Windows\Fonts",
        r"C:\WINDOWS\Fonts",
    ]
    for base in font_dir_candidates:
        for name in candidates:
            p = Path(base) / name
            if p.exists():
                try:
                    return ImageFont.truetype(str(p), size)
                except Exception:
                    pass
    # Fallback: None triggers PIL's default bitmap font (ugly but works)
    return ImageFont.load_default()


SERIF = pick_font([
    "NotoSerifTC-Bold.ttf",
    "NotoSerifTC-Black.ttf",
    "NotoSerifTC-Regular.ttf",
    "msjh.ttc",
    "msjhbd.ttc",
    "kaiu.ttf",
], 104)
SERIF_BOLD = pick_font([
    "NotoSerifTC-Bold.ttf",
    "NotoSerifTC-Black.ttf",
    "msjhbd.ttc",
    "kaiu.ttf",
], 104)
SERIF_REG = pick_font([
    "NotoSerifTC-Regular.ttf",
    "NotoSerifTC-Bold.ttf",
    "msjh.ttc",
    "kaiu.ttf",
], 50)
SANS_BOLD = pick_font([
    "NotoSansTC-Bold.ttf",
    "NotoSansTC-Regular.ttf",
    "msjhbd.ttc",
], 24)
SANS_BIG = pick_font([
    "NotoSansTC-Bold.ttf",
    "NotoSansTC-Regular.ttf",
    "msjhbd.ttc",
], 22)
SANS_SM  = pick_font([
    "NotoSansTC-Regular.ttf",
    "NotoSansTC-Bold.ttf",
    "msjh.ttc",
], 16)
MONO_BIG = pick_font([
    "consolab.ttf", "consola.ttf",
    "lucon.ttf", "courbd.ttf",
], 16)
MONO_SM  = pick_font([
    "consola.ttf", "lucon.ttf", "cour.ttf",
], 10)


# ---- Helpers ----
def measure(draw: ImageDraw.ImageDraw, text: str, font) -> tuple[int, int]:
    """Return (width, height) of rendered text using the actual renderer."""
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


# ---- Build ----
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# subtle top hairline
d.line([(PAD, 100), (W - PAD, 100)], fill=HAIR, width=1)

# eyebrow
eyebrow = "PUBLIC ACCOUNTABILITY LEDGER   ·   FACT-CHECK ARCHIVE   ·   2026"
d.text((PAD + 4, 44), eyebrow, fill=MUTED, font=MONO_BIG)

# red signature rule
d.line([(PAD, 110), (W - PAD, 110)], fill=RED, width=4)

# main title (build from Unicode codepoints to avoid any encoding risks)
TITLE = "".join(chr(c) for c in [0x4E2D, 0x570B, 0x570B, 0x6C11, 0x9EE8,
                                 0x5F0A, 0x6848, 0x7D00, 0x9304])
d.text((PAD - 4, 142), TITLE, fill=INK, font=SERIF_BOLD)

# subtitle (em-dash + 事實查核檔案)
SUB = chr(0x2014) + " " + "".join(chr(c) for c in [0x4E8B, 0x5BE6, 0x67E5,
                                                    0x6838, 0x6A94, 0x6848])
d.text((PAD - 4, 286), SUB, fill=MUTED, font=SERIF_REG)

# description
DESC = "以 PTT 論壇「中國國民黨貪腐一覽表」為底本，逐案比對判決、新聞報導與公開資料。"
d.text((PAD - 2, 372), DESC, fill=INK_SOFT, font=SANS_BOLD)

# stats chips
chips_y = 470
chip_w = 244
chip_h = 76
chip_gap = 16
chip_x = PAD

CHIP_DEFS = [
    ("CONVICTED",  RED,   0x5DF2, 0x5B9A, 0x7F6A),
    ("ON TRIAL",   GOLD,  0x5BE9, 0x7406, 0x4E2D),
    ("ACQUITTED",  BLUE,  0x7121, 0x7F6A, 0x5B9A, 0x8B7D),
    ("PENDING",    SLATE, 0x5F85, 0x67E5, 0x8B49),
]

for label, color, *name_codepoints in CHIP_DEFS:
    name = "".join(chr(c) for c in name_codepoints)
    # card
    d.rectangle([chip_x, chips_y, chip_x + chip_w, chips_y + chip_h],
                fill=CARD, outline=RULE, width=1)
    # dot
    cx, cy = chip_x + 26, chips_y + 36
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=color, outline=color)
    # name + label
    d.text((chip_x + 46, chips_y + 14), name, fill=INK, font=SANS_BIG)
    d.text((chip_x + 46, chips_y + 48), label, fill=MUTED, font=MONO_SM)
    chip_x += chip_w + chip_gap

# bottom ink rule
d.line([(PAD, 580), (W - PAD, 580)], fill=INK, width=2)

# footer left
FOOT = "資料來源：PTT 論壇、司裁判決書、央通社、自由新聞網、聯合影音網、公視新聞、維基百科"
d.text((PAD - 2, 596), FOOT, fill=MUTED, font=SANS_SM)

# footer right (URL)
URL = "kmt-facts.pages.dev"
uw = measure(d, URL, MONO_BIG)[0]
d.text((W - PAD - uw - 2, 596), URL, fill=INK, font=MONO_BIG)

# save
out = Path(r"D:\BLOG\kmt-facts\og-image.png")
out.parent.mkdir(parents=True, exist_ok=True)
img.save(out, "PNG", optimize=True)
print(f"SAVED={out}")
print(f"BYTES={out.stat().st_size}")
print(f"DIM={img.width}x{img.height}")
