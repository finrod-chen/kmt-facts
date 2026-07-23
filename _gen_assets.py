"""Generate favicon.svg and apple-touch-icon.png for kmt-facts.pages.dev.

Style matches the site: paper bg, ink mark, red signature rule.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"D:\BLOG\kmt-facts")

# ---- Palette ----
PAPER = (0xED, 0xEE, 0xE9)
INK   = (0x1C, 0x1F, 0x1B)
RED   = (0xA3, 0x2C, 0x24)


# ---- 1) favicon.svg ----
favicon_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" fill="#{PAPER[0]:02X}{PAPER[1]:02X}{PAPER[2]:02X}"/>
  <text x="32" y="42" font-family="'Noto Serif TC','Times New Roman',serif" font-size="40" font-weight="900" text-anchor="middle" fill="#{INK[0]:02X}{INK[1]:02X}{INK[2]:02X}">K</text>
  <rect x="8" y="52" width="48" height="4" fill="#{RED[0]:02X}{RED[1]:02X}{RED[2]:02X}"/>
</svg>
"""
(ROOT / "favicon.svg").write_text(favicon_svg, encoding="utf-8")
print("WROTE favicon.svg", (ROOT / "favicon.svg").stat().st_size, "bytes")


# ---- 2) apple-touch-icon.png (180x180) ----
def pick_font(candidates, size):
    for base in [r"C:\Windows\Fonts", r"C:\WINDOWS\Fonts"]:
        for name in candidates:
            p = Path(base) / name
            if p.exists():
                try:
                    return ImageFont.truetype(str(p), size)
                except Exception:
                    pass
    return ImageFont.load_default()


serif = pick_font([
    "NotoSerifTC-Bold.ttf", "NotoSerifTC-Black.ttf", "NotoSerifTC-Regular.ttf",
    "msjhbd.ttc", "msjh.ttc", "kaiu.ttf",
], 150)

img = Image.new("RGB", (180, 180), PAPER)
d = ImageDraw.Draw(img)
# K letterform, vertically centered
text = "K"
bbox = d.textbbox((0, 0), text, font=serif)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
x = (180 - tw) // 2 - bbox[0]
y = (180 - th) // 2 - bbox[1] - 6
d.text((x, y), text, fill=INK, font=serif)
# red signature rule
d.rectangle([20, 150, 160, 158], fill=RED)

img.save(ROOT / "apple-touch-icon.png", "PNG", optimize=True)
print("WROTE apple-touch-icon.png", (ROOT / "apple-touch-icon.png").stat().st_size, "bytes")
