#!/usr/bin/env python3
"""Draw the front page for Friday 4 December 2026 world news.

One 1024x1024 PNG, drawn programmatically with Pillow. No network,
no external assets: every pixel is computed here from the story list
below, which was verified by web search at ~01:05 UTC on 4 Dec 2026.
Run:  python3 build_image.py [output_path]
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 24, 22)
NAVY = (20, 38, 74)
NAVY_LT = (38, 62, 110)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GREY = (90, 88, 82)
RULE = (180, 172, 150)
PANEL_BG = (255, 253, 247)
TICKER_BG = (20, 38, 74)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)             # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)        # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)               # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, color=INK):
    """Draw a wrapped paragraph; return the y just below it."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, xy, text, fnt, max_w, leading, color=INK):
    return para(draw, xy, text, fnt, max_w, leading, color)


def kicker(draw, xy, text, color=RED):
    draw.text(xy, text, font=SANS_B(17), fill=color)


def rule(draw, x0, y, x1, width=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def draw_lead_scene(draw, x0, y0, x1, y1):
    """Supermarket shelf with a misleading price ticket."""
    draw.rectangle([x0, y0, x1, y1], fill=(233, 226, 205),
                   outline=NAVY, width=3)
    # "MISLEADING" stamp across the top, clear of the shelves
    draw.rectangle([x0 + 16, y0 + 16, x0 + 206, y0 + 52],
                   outline=RED, width=4)
    draw.text((x0 + 26, y0 + 22), "MISLEADING", font=SANS_B(24), fill=RED)
    # shelf back wall
    draw.rectangle([x0 + 14, y0 + 62, x1 - 14, y1 - 118], fill=(214, 205, 180))
    # shelf boards + products
    for shelf_y, items in ((y0 + 112, ("red", "green", "gold")),
                           (y0 + 188, ("green", "gold", "red"))):
        draw.rectangle([x0 + 14, shelf_y, x1 - 14, shelf_y + 10],
                       fill=(120, 92, 60))
        for i, col in enumerate(items):
            px = x0 + 30 + i * 118
            palette = {"red": (178, 60, 48), "green": (64, 120, 74),
                       "gold": (201, 162, 39)}
            draw.rectangle([px, shelf_y - 52, px + 72, shelf_y],
                           fill=palette[col], outline=INK, width=2)
            draw.rectangle([px + 8, shelf_y - 40, px + 64, shelf_y - 28],
                           fill=(247, 243, 234))
    # big price ticket pinned below the shelves
    tx0, ty0, tx1, ty1 = x0 + 52, y0 + 212, x1 - 52, y1 - 12
    draw.rectangle([tx0, ty0, tx1, ty1], fill=(255, 250, 205),
                   outline=RED, width=4)
    draw.text((tx0 + 16, ty0 + 6), "PRICES DROPPED",
              font=SANS_B(24), fill=RED)
    draw.text((tx0 + 16, ty0 + 38), "WAS $8.00",
              font=SANS_B(24), fill=GREY)
    draw.line([(tx0 + 14, ty0 + 56), (tx0 + 168, ty0 + 56)],
              fill=RED, width=5)
    draw.text((tx0 + 16, ty0 + 64), "NOW $5.00",
              font=SANS_B(26), fill=INK)


def draw_ivf_scene(draw, x0, y0, x1, y1):
    """Clinic building with a broken padlock."""
    draw.rectangle([x0, y0, x1, y1], fill=(220, 232, 238),
                   outline=NAVY, width=3)
    draw.text((x0 + 16, y0 + 12), "DATA BREACH", font=SANS_B(20), fill=RED)
    # broken padlock, top right, clear of the label
    lx, ly = x1 - 76, y0 + 10
    draw.arc([lx + 8, ly, lx + 48, ly + 40], 180, 330, fill=RED, width=7)
    draw.rectangle([lx, ly + 26, lx + 56, ly + 70],
                   fill=(201, 162, 39), outline=INK, width=3)
    draw.ellipse([lx + 20, ly + 40, lx + 36, ly + 56], fill=INK)
    draw.rectangle([lx + 24, ly + 52, lx + 32, ly + 64], fill=INK)
    # clinic building, lower half of the scene
    bx0, by0, bx1, by1 = x0 + 40, y0 + 74, x1 - 40, y1 - 12
    draw.rectangle([bx0, by0, bx1, by1], fill=(245, 245, 240),
                   outline=INK, width=2)
    # green cross sign on the roof
    cx = (bx0 + bx1) // 2
    draw.rectangle([cx - 34, by0 - 26, cx + 34, by0 + 6],
                   fill=(64, 120, 74), outline=INK, width=2)
    draw.text((cx - 9, by0 - 24), "+", font=SANS_B(24), fill=(255, 255, 255))
    for r in range(2):
        for c in range(3):
            wx = bx0 + 18 + c * 58
            wy = by0 + 14 + r * 44
            draw.rectangle([wx, wy, wx + 36, wy + 24],
                           fill=(170, 205, 225), outline=INK, width=2)


def draw_victoria_scene(draw, x0, y0, x1, y1):
    """Parliament house with columns and a flag."""
    draw.rectangle([x0, y0, x1, y1], fill=(226, 228, 214),
                   outline=NAVY, width=3)
    # flag pole + flag
    draw.line([(x0 + 150, y0 + 18), (x0 + 150, y0 + 66)],
              fill=INK, width=4)
    draw.polygon([(x0 + 150, y0 + 18), (x0 + 206, y0 + 30),
                  (x0 + 150, y0 + 44)], fill=NAVY)
    # parliament building
    bx0, by0, bx1, by1 = x0 + 34, y0 + 66, x1 - 34, y1 - 18
    draw.polygon([(bx0 + 30, by0), (bx1 - 30, by0), (bx1, by0 + 34),
                  (bx0, by0 + 34)], fill=(150, 140, 110))
    draw.rectangle([bx0, by0 + 34, bx1, by1], fill=(245, 243, 235),
                   outline=INK, width=2)
    for i in range(4):
        cx = bx0 + 26 + i * 58
        draw.rectangle([cx, by0 + 44, cx + 22, by1 - 14],
                       fill=(220, 214, 190), outline=INK, width=2)
    draw.rectangle([bx0, by1 - 14, bx1, by1], fill=(150, 140, 110))


def draw_tame_scene(draw, x0, y0, x1, y1):
    """Big quotation mark and a megaphone."""
    draw.rectangle([x0, y0, x1, y1], fill=(238, 226, 214),
                   outline=NAVY, width=3)
    draw.text((x0 + 12, y0 + 2), "\u201c", font=SERIF_B(104), fill=RED)
    # megaphone, centred in the lower half
    mx, my = x0 + 78, y0 + 92
    draw.polygon([(mx, my + 20), (mx + 96, my), (mx + 96, my + 68),
                  (mx, my + 48)], fill=(201, 162, 39), outline=INK, width=3)
    draw.rectangle([mx - 28, my + 16, mx + 2, my + 52],
                   fill=NAVY, outline=INK, width=2)
    draw.line([(mx - 28, my + 52), (mx - 42, my + 76)], fill=INK, width=5)
    # sound arcs to the right of the horn
    for r in (18, 30):
        draw.arc([mx + 104, my + 34 - r, mx + 104 + 2 * r, my + 34 + r],
                 270, 90, fill=RED, width=5)


def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # ---- masthead ----
    d.rectangle([14, 14, W - 15, 128], fill=NAVY)
    d.text((512, 26), "THE WORLD IN ONE DAY", font=SERIF_B(52),
           fill=(247, 243, 234), anchor="ma")
    d.text((512, 88), "FRIDAY  4  DECEMBER  2026",
           font=SANS_B(26), fill=GOLD, anchor="ma")
    d.text((40, 138), "EARLY EDITION  •  THE DAY'S NEWS IN ONE IMAGE",
           font=SANS_B(15), fill=GREY)
    d.text((984, 138), "No. 338", font=SANS_B(15), fill=GREY, anchor="ra")
    rule(d, 40, 160, 984, 2, INK)

    # ---- lead story: Woolworths ----
    kicker(d, (40, 176), "AUSTRALIA  •  CONSUMER LAW")
    y = headline(d, (40, 200),
                 "Court: Woolworths'\ndiscounts were a sham",
                 SERIF_B(38), 520, 46)
    y = para(d, (40, y + 8),
             "The Federal Court found Woolworths misled shoppers with "
             "its \u201cPrices Dropped\u201d deals: prices were raised "
             "briefly, then cut and sold as savings.",
             SANS(20), 520, 27) + 8
    para(d, (40, y),
         "Justice O'Bryan ruled all 12 tickets tested at trial were "
         "misleading. The ACCC case covered 266 products; penalties "
         "come later.",
         SANS(20), 520, 27)
    draw_lead_scene(d, 584, 176, 984, 500)

    rule(d, 40, 522, 984, 2, INK)

    # ---- three panels ----
    panels = [
        ("MONASH IVF BREACH", "Health data copied in hack",
         "Monash IVF says a breach copied patients' health records, "
         "and may have taken Medicare numbers and bank details.",
         draw_ivf_scene),
        ("VICTORIA", "Wilson ministry sworn in",
         "Jess Wilson's full cabinet takes office after the "
         "Coalition's landslide win. Labor, down to two seats, loses "
         "opposition status to the Greens.",
         draw_victoria_scene),
        ("AUSTRALIA", "Tame: resignations \u2018a vindication\u2019",
         "Grace Tame calls Matt Handbury's resignations \u201ca "
         "vindication\u201d for survivors. The Murdoch nephew quit two "
         "boards after his remark about her.",
         draw_tame_scene),
    ]
    px, pw, gap = 40, 296, 28
    for i, (kick, head, body, scene) in enumerate(panels):
        x0 = px + i * (pw + gap)
        x1 = x0 + pw
        kicker(d, (x0, 540), kick)
        headline(d, (x0, 564), head, SERIF_B(27), pw, 32)
        scene(d, x0, 640, x1, 800)
        para(d, (x0, 814), body, SANS(16), pw, 21)

    rule(d, 40, 922, 984, 2, INK)

    # ---- briefs ticker ----
    d.rectangle([40, 936, 984, 994], fill=TICKER_BG)
    d.text((56, 944),
           "ALSO TODAY:   NSW pledges to end native-forest logging by 2030",
           font=SANS_B(15), fill=(247, 243, 234))
    d.text((56, 966),
           "New dietary guidelines cap red meat at 350-500g a week  •  "
           "Chess: Game 9 today; Sindarov leads 5-3",
           font=SANS_B(15), fill=(247, 243, 234))

    # ---- footer ----
    d.text((40, 1002),
           "Early edition \u2014 verified by web search ~01:05 UTC, 4 Dec "
           "2026. All stories first reported Friday 4 December in some "
           "time zone.",
           font=SANS(12), fill=GREY)
    img.save(path, "PNG", optimize=True)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    build(out)
    print("wrote", out, os.path.getsize(out), "bytes")
