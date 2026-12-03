#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news summary image (1024x1024 PNG).

Design: a newspaper front page. Masthead names the day; a lead story plus five
more, across regions and fields, each with a short headline, a one-line summary
and a small flat icon. All text is drawn with PIL (crisp, no garbled text).
Stories verified against Reuters / AP / BBC coverage of 3 December 2026.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (20, 33, 61)
NAVY_LT = (38, 58, 94)
GOLD = (233, 196, 106)
RED = (193, 39, 45)
BLUE = (42, 111, 151)
ORANGE = (231, 111, 81)
TEAL = (42, 157, 143)
GREEN = (67, 142, 67)
INK = (28, 28, 28)
GRAY = (110, 110, 105)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)
BAND_BG = (232, 237, 242)

F_BLACK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
F_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F_MED = "/usr/share/fonts/truetype/noto/NotoSans-Medium.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def star_points(cx, cy, r_out, r_in, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_flag(draw, x, y, w, h, pole_h):
    """A red flag on a pole with a gold star."""
    draw.rectangle([x, y, x + 4, y + pole_h], fill=NAVY)
    draw.ellipse([x - 2, y - 4, x + 6, y + 4], fill=GOLD)
    draw.rectangle([x + 4, y, x + 4 + w, y + h], fill=RED)
    draw.polygon(star_points(x + 4 + w * 0.32, y + h * 0.5, h * 0.32, h * 0.13), fill=GOLD)


def draw_skyline(draw, x, y, w, h, color):
    """A simple city skyline silhouette."""
    heights = [0.45, 0.75, 0.55, 0.9, 0.65, 1.0, 0.5, 0.8]
    bw = w / len(heights)
    for i, f in enumerate(heights):
        bh = h * f
        draw.rectangle([x + i * bw + 1, y + h - bh, x + (i + 1) * bw - 1, y + h], fill=color)
    # pagoda roof accent
    draw.polygon([(x + w * 0.42, y + h * 0.05), (x + w * 0.58, y + h * 0.05),
                  (x + w * 0.5, y - h * 0.08)], fill=GOLD)


def draw_building_burst(draw, x, y, s):
    """Embassy building with an orange burst above it."""
    # burst
    cx, cy = x + s * 0.62, y + s * 0.2
    draw.polygon(star_points(cx, cy, s * 0.2, s * 0.08, n=8), fill=ORANGE)
    # building
    bx, by, bw, bh = x + s * 0.08, y + s * 0.45, s * 0.6, s * 0.5
    draw.rectangle([bx, by, bx + bw, by + bh], fill=NAVY_LT)
    draw.polygon([(bx - 4, by), (bx + bw + 4, by), (bx + bw * 0.5, by - s * 0.12)], fill=NAVY)
    for i in range(3):
        wx = bx + bw * (0.18 + i * 0.3)
        draw.rectangle([wx, by + bh * 0.25, wx + bw * 0.14, by + bh * 0.55], fill=GOLD)
    # small flag
    draw.rectangle([bx + bw * 0.5 - 1, by - s * 0.28, bx + bw * 0.5 + 1, by - s * 0.12], fill=NAVY)
    draw.rectangle([bx + bw * 0.5 + 1, by - s * 0.28, bx + bw * 0.5 + s * 0.16, by - s * 0.2], fill=BLUE)


def draw_boat(draw, x, y, s):
    """Waves and a small boat."""
    # waves: three rows of arcs
    for row, col in enumerate((BLUE, TEAL, NAVY_LT)):
        wy = y + s * (0.55 + row * 0.16)
        for i in range(4):
            wx = x + i * (s * 0.26)
            draw.arc([wx, wy, wx + s * 0.26, wy + s * 0.2], 180, 360, fill=col, width=4)
    # hull
    draw.polygon([(x + s * 0.2, y + s * 0.42), (x + s * 0.8, y + s * 0.42),
                  (x + s * 0.68, y + s * 0.58), (x + s * 0.32, y + s * 0.58)], fill=NAVY)
    # sail
    draw.polygon([(x + s * 0.5, y + s * 0.08), (x + s * 0.5, y + s * 0.42),
                  (x + s * 0.78, y + s * 0.42)], fill=RED)


def draw_chip(draw, x, y, s):
    """A microchip."""
    c = s * 0.24
    draw.rectangle([x + c, y + c, x + s - c, y + s - c], fill=NAVY)
    draw.rectangle([x + s * 0.36, y + s * 0.36, x + s * 0.64, y + s * 0.64], fill=TEAL)
    for i in range(3):
        t = s * (0.32 + i * 0.18)
        draw.line([x + t, y + s * 0.06, x + t, y + c], fill=NAVY, width=4)
        draw.line([x + t, y + s - c, x + t, y + s - s * 0.06], fill=NAVY, width=4)
        draw.line([x + s * 0.06, y + t, x + c, y + t], fill=NAVY, width=4)
        draw.line([x + s - c, y + t, x + s - s * 0.06, y + t], fill=NAVY, width=4)


def draw_parliament(draw, x, y, s):
    """A parliament dome with columns and a small tricolour flag."""
    # dome
    draw.pieslice([x + s * 0.22, y + s * 0.08, x + s * 0.78, y + s * 0.64], 180, 360, fill=NAVY_LT)
    draw.rectangle([x + s * 0.22, y + s * 0.36, x + s * 0.78, y + s * 0.42], fill=NAVY_LT)
    # columns
    for i in range(4):
        cx = x + s * (0.26 + i * 0.16)
        draw.rectangle([cx, y + s * 0.44, cx + s * 0.07, y + s * 0.86], fill=NAVY)
    draw.rectangle([x + s * 0.16, y + s * 0.86, x + s * 0.84, y + s * 0.92], fill=NAVY)
    # tricolour flag
    fx = x + s * 0.48
    draw.rectangle([fx, y, fx + 2, y + s * 0.12], fill=NAVY)
    for i, col in enumerate(((255, 153, 51), (255, 255, 255), (19, 136, 8))):
        draw.rectangle([fx + 2, y + i * s * 0.04, fx + s * 0.2, y + (i + 1) * s * 0.04], fill=col)


def draw_globe(draw, x, y, s):
    """A globe with a check mark."""
    cx, cy, r = x + s / 2, y + s / 2, s * 0.38
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=5)
    draw.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r], outline=NAVY, width=3)
    draw.line([cx - r, cy, cx + r, cy], fill=NAVY, width=3)
    draw.arc([cx - r, cy - r * 0.5, cx + r, cy + r * 0.5], 0, 360, fill=NAVY, width=3)
    # check
    draw.line([cx - r * 0.1, cy + r * 0.05, cx + r * 0.15, cy + r * 0.3], fill=GREEN, width=7)
    draw.line([cx + r * 0.15, cy + r * 0.3, cx + r * 0.55, cy - r * 0.25], fill=GREEN, width=7)


def story_cell(draw, x, y, w, h, tag, tag_color, headline, summary, icon_fn, icon_size=96):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL)
    draw.rectangle([x, y, x + w, y + 5], fill=tag_color)
    pad = 16
    tx = x + pad
    ty = y + 16
    f_tag = font(F_BOLD, 16)
    draw.text((tx, ty), tag, font=f_tag, fill=tag_color)
    ty += 26
    f_head = font(F_BOLD, 27)
    avail_w = w - pad * 2 - (icon_size + 8 if icon_fn else 0)
    hl = wrap(draw, headline, f_head, avail_w)
    for line in hl[:2]:
        draw.text((tx, ty), line, font=f_head, fill=INK)
        ty += 32
    ty += 4
    f_sum = font(F_REG, 19)
    sl = wrap(draw, summary, f_sum, avail_w)
    for line in sl[:3]:
        draw.text((tx, ty), line, font=f_sum, fill=(60, 60, 60))
        ty += 25
    if icon_fn:
        icon_fn(draw, x + w - icon_size - 12, y + h - icon_size - 10, icon_size)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    # ---------- masthead ----------
    d.rectangle([M, 24, W - M, 160], fill=NAVY)
    d.rectangle([M, 160, W - M, 164], fill=GOLD)
    f_kicker = font(F_BOLD, 22)
    kicker = "T H E   D A Y   I N   W O R L D   N E W S"
    kw = d.textlength(kicker, font=f_kicker)
    d.text(((W - kw) / 2, 40), kicker, font=f_kicker, fill=GOLD)
    f_date = font(F_BLACK, 62)
    date = "THURSDAY 3 DECEMBER 2026"
    # shrink to fit if needed
    size = 62
    while d.textlength(date, font=font(F_BLACK, size)) > W - 2 * M - 20 and size > 30:
        size -= 2
    f_date = font(F_BLACK, size)
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 78), date, font=f_date, fill=WHITE)
    # ---------- lead story ----------
    ly, lh = 176, 264
    d.rectangle([M, ly, W - M, ly + lh], fill=PANEL)
    d.rectangle([M, ly, M + 9, ly + lh], fill=RED)
    lx = M + 30
    f_tag = font(F_BOLD, 18)
    d.text((lx, ly + 18), "ASIA  ·  DIPLOMACY", font=f_tag, fill=RED)
    f_head = font(F_BLACK, 50)
    d.text((lx, ly + 48), "KIM JONG UN", font=f_head, fill=INK)
    d.text((lx, ly + 102), "IN BEIJING", font=f_head, fill=INK)
    f_sum = font(F_REG, 23)
    summary = "North Korea's leader arrives for his first state visit to China in 15 years, at Xi Jinping's invitation."
    for i, line in enumerate(wrap(d, summary, f_sum, 600)):
        d.text((lx, ly + 172 + i * 30), line, font=f_sum, fill=(60, 60, 60))
    # lead icon: flag + skyline
    ix, iy = 700, ly + 30
    draw_flag(d, ix, iy, 120, 70, 190)
    draw_skyline(d, ix - 10, iy + 170, 260, 46, NAVY)
    # ---------- grid 2x2 ----------
    gw = (W - 2 * M - 20) // 2
    gh = 184
    gy0 = 452
    cells = [
        (M, gy0, "EUROPE  ·  WAR", ORANGE,
         "Russian strikes kill 25 in Ukraine",
         "Nine dead in Kyiv, six at a Kharkiv bus terminal; shrapnel damages Germany's embassy.",
         draw_building_burst),
        (M + gw + 20, gy0, "AFRICA  ·  MIGRATION", BLUE,
         "Migrant boat toll climbs past 100",
         "Boat left Senegal with about 300 aboard; the toll may reach 224 as the count grows.",
         draw_boat),
        (M, gy0 + gh + 10, "TECH  ·  UNITED STATES", TEAL,
         "Nvidia chief grilled in Congress",
         "Jensen Huang faces lawmakers' questions on how the firm's AI chips reached China.",
         draw_chip),
        (M + gw + 20, gy0 + gh + 10, "ASIA  ·  POLITICS", NAVY_LT,
         "India votes to expand parliament",
         "Lok Sabha passes the Delimitation Bill: 850 seats, up from 790, with a 33% women's quota.",
         draw_parliament),
    ]
    for (x, y, tag, col, head, summ, icon) in cells:
        story_cell(d, x, y, gw, gh, tag, col, head, summ, icon, icon_size=92)
    # ---------- bottom band ----------
    by, bh = 842, 114
    d.rectangle([M, by, W - M, by + bh], fill=BAND_BG)
    d.rectangle([M, by, M + 9, by + bh], fill=NAVY)
    f_tag2 = font(F_BOLD, 18)
    d.text((M + 30, by + 14), "MIDDLE EAST", font=f_tag2, fill=NAVY)
    f_head2 = font(F_BOLD, 29)
    d.text((M + 30, by + 40), "Trump clears Syria for US military aid", font=f_head2, fill=INK)
    f_sum2 = font(F_REG, 20)
    d.text((M + 30, by + 78), "Washington takes a further step toward normalising ties with Damascus.",
           font=f_sum2, fill=(60, 60, 60))
    draw_globe(d, W - M - 118, by + 8, 100)
    # ---------- footer ----------
    f_foot = font(F_REG, 16)
    foot = "The day's most consequential stories  ·  Sources: Reuters, AP, BBC  ·  3 December 2026"
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, 972), foot, font=f_foot, fill=GRAY)
    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
