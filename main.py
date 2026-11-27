"""The World in One Day - Friday, 27 November 2026.

Draws a 1024x1024 newspaper-style front page summing up six verified
news stories from 27 November 2026. Deterministic: no randomness, no
clock, no network. If PIL is unavailable, falls back to copying the
pre-rendered entry.png shipped beside this file.
"""

import os
import shutil
import sys

OUTPUT_NAME = "entry.png"
WIDTH = 1024
HEIGHT = 1024

PAPER = (250, 247, 238)
INK = (20, 20, 20)
RED = (178, 34, 34)
GREY = (90, 90, 90)
PANEL = (255, 255, 255)
RULE = (40, 40, 40)

BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def _repo_dir():
    return os.path.dirname(os.path.abspath(__file__))


def _out_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, OUTPUT_NAME)


def _fallback_copy():
    src = os.path.join(_repo_dir(), OUTPUT_NAME)
    dst = _out_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)


def _draw_with_pil():
    from PIL import Image, ImageDraw, ImageFont

    def bold(size):
        try:
            return ImageFont.truetype(BOLD_PATH, size)
        except Exception:
            return ImageFont.load_default()

    def regular(size):
        try:
            return ImageFont.truetype(REG_PATH, size)
        except Exception:
            return ImageFont.load_default()

    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.text((512, 34), "THE WORLD IN ONE DAY", font=bold(62),
           fill=INK, anchor="mt")
    d.text((512, 112), "FRIDAY, 27 NOVEMBER 2026",
           font=bold(30), fill=RED, anchor="mt")
    d.line([(40, 158), (984, 158)], fill=RULE, width=4)
    d.line([(40, 166), (984, 166)], fill=RULE, width=2)

    def wrap(text, font, max_w):
        words = text.split()
        lines, cur = [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if d.textlength(trial, font=font) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def pictogram(kind, x, y, s):
        """Simple shape pictogram inside a box at (x, y), size s."""
        cx, cy = x + s // 2, y + s // 2
        if kind == "burst":
            # explosion starburst
            pts = []
            import math
            for i in range(16):
                ang = math.pi * i / 8
                r = s // 2 if i % 2 == 0 else s // 4
                pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
            d.polygon(pts, fill=RED)
            d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=PAPER)
        elif kind == "flame":
            d.polygon([(cx, y + 6), (cx + s // 3, cy + 6),
                       (cx + s // 6, y + s - 8), (cx - s // 6, y + s - 8),
                       (cx - s // 3, cy + 6)], fill=RED)
            d.rectangle([x + 6, y + s - 8, x + s - 6, y + s - 2], fill=INK)
        elif kind == "storm":
            d.ellipse([x + 6, y + 10, x + s // 2 + 10, y + s // 2 + 6],
                      fill=GREY)
            d.ellipse([x + s // 3, y + 2, x + s - 6, y + s // 2 + 2],
                      fill=GREY)
            for i, yy in enumerate((y + s // 2 + 12, y + s // 2 + 22,
                                    y + s // 2 + 32)):
                d.line([(x + 10 + i * 6, yy), (x + s - 14, yy)],
                       fill=INK, width=4)
        elif kind == "bag":
            d.rectangle([x + 10, y + 22, x + s - 10, y + s - 6],
                        outline=INK, width=4)
            d.arc([cx - 18, y + 2, cx + 18, y + 40], 180, 360,
                  fill=INK, width=4)
            d.text((cx, y + 48), "%", font=bold(30), fill=RED, anchor="mm")
        elif kind == "bolt":
            d.polygon([(cx + 8, y + 4), (cx - 22, cy + 8), (cx - 2, cy + 8),
                       (cx - 10, y + s - 4), (cx + 22, cy - 4),
                       (cx + 2, cy - 4)], fill=RED)
        elif kind == "cross":
            d.ellipse([x + 4, y + 4, x + s - 4, y + s - 4],
                      outline=RED, width=4)
            d.rectangle([cx - 7, y + 18, cx + 7, y + s - 18], fill=RED)
            d.rectangle([x + 18, cy - 7, x + s - 18, cy + 7], fill=RED)

    def panel(x, y, w, h, kicker, headline, summary, icon):
        d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=INK, width=3)
        d.rectangle([x, y, x + w, y + 6], fill=RED)
        tx = x + 18
        d.text((tx, y + 18), kicker, font=bold(24), fill=RED)
        icon_box = 64
        ix = x + w - icon_box - 14
        iy = y + 52
        pictogram(icon, ix, iy, icon_box)
        text_w = w - icon_box - 44
        hl_lines = wrap(headline, bold(27), text_w)
        yy = y + 52
        for line in hl_lines:
            d.text((tx, yy), line, font=bold(27), fill=INK)
            yy += 33
        yy += 6
        for line in wrap(summary, regular(20), text_w):
            d.text((tx, yy), line, font=regular(20), fill=INK)
            yy += 26

    # ---- Hero: Gaza (full width) ----
    panel(40, 186, 944, 160, "GAZA",
          "Drone strike kills three in Gaza City",
          "Israeli drone strike kills three Palestinians in Gaza City.",
          "burst")
    # ---- Row 2 ----
    panel(40, 360, 464, 225, "KUWAIT",
          "Iranian attack hits critical site in Kuwait",
          "Four people injured in the attack on a critical site.",
          "flame")
    panel(520, 360, 464, 225, "USA",
          "Thanksgiving storm disrupts East Coast flights",
          "56-mph gusts at LaGuardia; Macy's parade moved.",
          "storm")
    # ---- Row 3 ----
    panel(40, 599, 464, 225, "BLACK FRIDAY",
          "Shoppers hunt essentials as well as gifts",
          "Discounts run deeper than last year, retailers say.",
          "bag")
    panel(520, 599, 464, 225, "UKRAINE",
          "Zelenskyy warns of a new attack on the power grid",
          "Kyiv says it struck Savasleyka air base, damaging MiG-31 jets.",
          "bolt")
    # ---- Row 4: DR Congo (full width) ----
    panel(40, 838, 944, 150, "DR CONGO",
          "Ebola outbreak passes 12,000 cases",
          "Nearly 6,000 deaths confirmed in the DR Congo outbreak.",
          "cross")

    dst = _out_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    img.save(dst, format="PNG")


def main():
    try:
        import PIL  # noqa: F401
    except ImportError:
        _fallback_copy()
        return 0
    _draw_with_pil()
    return 0


if __name__ == "__main__":
    sys.exit(main())
