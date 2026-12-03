#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261203.

A one-page broadsheet front page summing up the world's news of
Thursday 3 December 2026, drawn entirely in code with Pillow:
no photos, no AI image model, every pixel rendered here.

Stories (as reported on 3 December 2026, Reuters / BBC / NYT /
Washington Post):
  LEAD  Kyiv under fire — Russian drones hit the German embassy and
        the National Opera House; 17 killed across Ukraine.
  BEIJING  Kim Jong Un's first state visit to China in 44 years;
        summit with Xi Jinping; he heads home on Thursday.
  IRAN  Washington Post: Iran used Starlink satellites in attacks
        on US forces.
  LEBANON  UN report: reasonable grounds Israel committed war
        crimes in Lebanon.
  WASHINGTON  US Supreme Court weighs state bans on assault-style
        rifles.
  ARABIAN SEA  EU force boards a suspected Russian shadow-fleet
        ship.
  TICKER  Trump calls Israel's Eisenkot on Iran; Pentagon says
        China tested a space weapon; US stocks fall a second day.

Run: python3 gen.py  ->  writes entry.png (1024x1024, < 1 MiB).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)      # newsprint off-white
INK = (20, 20, 20)           # near-black ink
RED = (178, 32, 44)          # masthead / kicker red
BLUE = (31, 58, 110)         # deep news blue
GOLD = (196, 148, 44)        # accent gold
GREY = (90, 86, 78)          # muted grey
LIGHT = (233, 227, 212)      # panel tint

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def star_points(cx, cy, r_out, r_in, points=5, rot=-90):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / points)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_flag(d, x, y, w, h, colour, star_colour=GOLD):
    """A small waving-ish flag on a pole, with one star."""
    d.line([(x, y), (x, y + h + 26)], fill=INK, width=3)
    d.rectangle([x, y, x + w, y + h], fill=colour, outline=INK, width=2)
    d.polygon(star_points(x + w * 0.32, y + h * 0.5, h * 0.28, h * 0.11),
              fill=star_colour)


def draw_explosion(d, cx, cy, r):
    """Orange-yellow starburst with smoke puffs."""
    for k in range(12):
        a = math.radians(k * 30 + 7)
        a2 = math.radians(k * 30 + 22)
        d.polygon([(cx, cy),
                   (cx + r * math.cos(a), cy + r * math.sin(a)),
                   (cx + r * 0.45 * math.cos(a2), cy + r * 0.45 * math.sin(a2))],
                  fill=(232, 120, 30))
    d.ellipse([cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42],
              fill=(245, 190, 60))
    d.ellipse([cx - r * 0.2, cy - r * 0.2, cx + r * 0.2, cy + r * 0.2],
              fill=(255, 236, 160))
    for dx, dy, rr in [(-r * 0.9, -r * 0.7, r * 0.34), (r * 0.8, -r * 0.9, r * 0.3),
                       (-r * 1.1, r * 0.2, r * 0.28), (r * 1.0, r * 0.5, r * 0.26)]:
        d.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr, cy + dy + rr],
                  fill=(120, 116, 108))


def draw_kyiv_scene(d, x, y, w, h):
    """Night skyline: opera house dome, embassy block, blast, drones."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    # stars
    for sx, sy in [(0.12, 0.18), (0.3, 0.1), (0.52, 0.22), (0.78, 0.12),
                   (0.9, 0.3), (0.05, 0.42), (0.64, 0.06)]:
        d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2, y + h * sy + 2],
                  fill=(220, 220, 235))
    base = y + h
    # distant blocks
    for bx, bw, bh in [(0.0, 0.14, 0.34), (0.16, 0.1, 0.5), (0.86, 0.14, 0.4)]:
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base],
                    fill=(30, 40, 70))
    # opera house: columns + dome
    ox, ow = x + w * 0.30, w * 0.34
    d.rectangle([ox, base - h * 0.52, ox + ow, base], fill=(52, 62, 96))
    d.pieslice([ox - ow * 0.08, base - h * 0.78, ox + ow * 1.08, base - h * 0.42],
               180, 360, fill=(74, 88, 130))
    for i in range(5):
        cx = ox + ow * (0.14 + i * 0.18)
        d.rectangle([cx, base - h * 0.48, cx + 5, base], fill=(210, 205, 190))
    # embassy block with flag
    ex, ew = x + w * 0.68, w * 0.26
    d.rectangle([ex, base - h * 0.44, ex + ew, base], fill=(40, 50, 84))
    d.rectangle([ex + ew * 0.12, base - h * 0.36, ex + ew * 0.32, base - h * 0.22],
                fill=(240, 210, 90))
    d.rectangle([ex + ew * 0.55, base - h * 0.36, ex + ew * 0.75, base - h * 0.22],
                fill=(240, 210, 90))
    draw_flag(d, ex + ew * 0.4, base - h * 0.62, 26, 16, (30, 60, 140))
    # blast between the two buildings + drone dots
    draw_explosion(d, x + w * 0.62, base - h * 0.62, 26)
    for dx, dy in [(0.2, 0.3), (0.45, 0.16), (0.82, 0.45)]:
        d.ellipse([x + w * dx - 3, y + h * dy - 3, x + w * dx + 3, y + h * dy + 3],
                  fill=(255, 90, 60))
        d.line([(x + w * dx, y + h * dy), (x + w * dx - 14, y + h * dy + 8)],
               fill=(255, 90, 60), width=2)


def draw_beijing_scene(d, x, y, w, h):
    """Great Hall columns, red flags, armoured train."""
    d.rectangle([x, y, x + w, y + h], fill=(196, 36, 36))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(120, 18, 22))
    # hall: pediment + columns
    d.polygon([(x + w * 0.08, y + h * 0.34), (x + w * 0.92, y + h * 0.34),
               (x + w * 0.5, y + h * 0.12)], fill=(232, 190, 90))
    for i in range(6):
        cx = x + w * (0.14 + i * 0.145)
        d.rectangle([cx, y + h * 0.36, cx + 8, y + h * 0.62], fill=(245, 235, 210))
    draw_flag(d, x + w * 0.06, y + h * 0.06, 30, 18, (178, 32, 44))
    draw_flag(d, x + w * 0.82, y + h * 0.06, 30, 18, (178, 32, 44))
    # armoured train
    d.rectangle([x + w * 0.1, y + h * 0.72, x + w * 0.9, y + h * 0.88],
                fill=(40, 40, 44), outline=GOLD, width=2)
    for i in range(4):
        d.rectangle([x + w * (0.16 + i * 0.18), y + h * 0.76,
                     x + w * (0.28 + i * 0.18), y + h * 0.84],
                    fill=(250, 220, 130))
    d.polygon([(x + w * 0.9, y + h * 0.72), (x + w * 0.97, y + h * 0.8),
               (x + w * 0.9, y + h * 0.88)], fill=(60, 60, 66))


def draw_satellite_scene(d, x, y, w, h):
    """Satellite beaming down over a desert ridge."""
    d.rectangle([x, y, x + w, y + h], fill=(14, 30, 52))
    for sx, sy in [(0.1, 0.15), (0.28, 0.3), (0.85, 0.12), (0.92, 0.4), (0.6, 0.08)]:
        d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2, y + h * sy + 2],
                  fill=(220, 220, 235))
    # desert ridge
    d.polygon([(x, y + h), (x, y + h * 0.78), (x + w * 0.35, y + h * 0.66),
               (x + w * 0.7, y + h * 0.82), (x + w, y + h * 0.72), (x + w, y + h)],
              fill=(150, 110, 60))
    # satellite body + panels
    cx, cy = x + w * 0.5, y + h * 0.34
    d.polygon([(cx - 52, cy - 8), (cx - 30, cy - 20), (cx - 8, cy - 8),
               (cx - 30, cy + 4)], fill=(70, 110, 180), outline=INK)
    d.polygon([(cx + 52, cy - 8), (cx + 30, cy - 20), (cx + 8, cy - 8),
               (cx + 30, cy + 4)], fill=(70, 110, 180), outline=INK)
    d.rectangle([cx - 16, cy - 12, cx + 16, cy + 12], fill=(220, 220, 225),
                outline=INK, width=2)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    # signal beams down to the ridge
    for k, col in enumerate([(255, 220, 90), (255, 220, 90), (255, 220, 90)]):
        d.arc([cx - 26 - k * 12, cy + 8 - k * 4, cx + 26 + k * 12, cy + 60 + k * 12],
              20, 160, fill=col, width=4)


def draw_un_scene(d, x, y, w, h):
    """UN blue field, scales of justice, olive branches."""
    d.rectangle([x, y, x + w, y + h], fill=(28, 90, 168))
    d.ellipse([x + w * 0.5 - 52, y + h * 0.5 - 52, x + w * 0.5 + 52, y + h * 0.5 + 52],
              outline=(255, 255, 255), width=3)
    # scales
    cx, cy = x + w * 0.5, y + h * 0.5
    d.line([(cx, cy - 34), (cx, cy + 34)], fill=(255, 255, 255), width=4)
    d.line([(cx - 34, cy - 26), (cx + 34, cy - 26)], fill=(255, 255, 255), width=4)
    for sx in (cx - 34, cx + 34):
        d.line([(sx, cy - 26), (sx - 12, cy - 4)], fill=(255, 255, 255), width=3)
        d.line([(sx, cy - 26), (sx + 12, cy - 4)], fill=(255, 255, 255), width=3)
        d.pieslice([sx - 13, cy - 6, sx + 13, cy + 12], 0, 180, fill=(255, 255, 255))
    d.ellipse([cx - 5, cy - 40, cx + 5, cy - 30], fill=(255, 255, 255))
    d.rectangle([cx - 22, cy + 34, cx + 22, cy + 40], fill=(255, 255, 255))
    # olive sprigs in the corners
    for gx, gy in [(0.12, 0.82), (0.88, 0.82)]:
        for k in range(3):
            d.ellipse([x + w * gx - 8 + k * 7, y + h * gy - 4 - k * 8,
                       x + w * gx + 2 + k * 7, y + h * gy + 4 - k * 8],
                      fill=(180, 210, 140))


def draw_court_scene(d, x, y, w, h):
    """US Supreme Court: pediment, columns, flag."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 216, 200))
    d.polygon([(x + w * 0.06, y + h * 0.36), (x + w * 0.94, y + h * 0.36),
               (x + w * 0.5, y + h * 0.1)], fill=(250, 246, 236),
              outline=INK, width=2)
    for i in range(6):
        cx = x + w * (0.13 + i * 0.145)
        d.rectangle([cx, y + h * 0.38, cx + 9, y + h * 0.86], fill=(255, 252, 244),
                    outline=INK, width=1)
    d.rectangle([x + w * 0.06, y + h * 0.86, x + w * 0.94, y + h * 0.94],
                fill=(200, 192, 172))
    draw_flag(d, x + w * 0.84, y + h * 0.04, 26, 16, (178, 32, 44))


def draw_ship_scene(d, x, y, w, h):
    """Tanker at sea under a ring of EU stars."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 68, 110))
    for wy in (0.62, 0.72, 0.82):
        for k in range(5):
            d.arc([x + w * (0.05 + k * 0.19), y + h * wy, x + w * (0.2 + k * 0.19),
                   y + h * (wy + 0.14)], 0, 180, fill=(120, 170, 220), width=3)
    # hull + containers + bridge
    d.polygon([(x + w * 0.08, y + h * 0.5), (x + w * 0.92, y + h * 0.5),
               (x + w * 0.86, y + h * 0.66), (x + w * 0.14, y + h * 0.66)],
              fill=(40, 40, 44))
    for i, col in enumerate([(178, 32, 44), (232, 120, 30), (60, 120, 70)]):
        d.rectangle([x + w * (0.16 + i * 0.2), y + h * 0.36,
                     x + w * (0.32 + i * 0.2), y + h * 0.5], fill=col, outline=INK)
    d.rectangle([x + w * 0.78, y + h * 0.3, x + w * 0.9, y + h * 0.5],
                fill=(240, 240, 235), outline=INK)
    # ring of EU stars above
    for k in range(8):
        a = math.radians(k * 45 - 90)
        sx = x + w * 0.5 + w * 0.16 * math.cos(a)
        sy = y + h * 0.24 + h * 0.2 * math.sin(a)
        d.polygon(star_points(sx, sy, 5, 2), fill=(255, 220, 90))


def panel(d, x, y, w, h, scene, kicker, headline, body, head_size=30, illo_h=108,
          body_size=19):
    """One story panel: illustration on top, kicker, headline, body."""
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    scene(d, x + 2, y + 2, w - 4, illo_h - 4)
    d.line([(x, y + illo_h), (x + w, y + illo_h)], fill=INK, width=2)
    ty = y + illo_h + 12
    d.text((x + 12, ty), kicker, font=font(SANS_B, 19), fill=RED)
    ty += 26
    for line in wrap(d, headline, font(SERIF_B, head_size), w - 24):
        d.text((x + 12, ty), line, font=font(SERIF_B, head_size), fill=INK)
        ty += head_size + 4
    ty += 4
    for line in wrap(d, body, font(SANS, body_size), w - 24):
        d.text((x + 12, ty), line, font=font(SANS, body_size), fill=(40, 38, 34))
        ty += body_size + 5


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=INK)
    d.text((W // 2, 16), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 62), fill=PAPER, anchor="ma")
    d.text((W // 2, 92), "T H U R S D A Y   3   D E C E M B E R   2 0 2 6",
           font=font(SANS_B, 30), fill=(245, 200, 90), anchor="ma")
    d.line([(36, 156), (W - 36, 156)], fill=INK, width=3)
    d.line([(36, 162), (W - 36, 162)], fill=INK, width=1)

    # ---- lead story: Kyiv ----
    d.text((36, 178), "UKRAINE  •  WAR IN EUROPE", font=font(SANS_B, 22), fill=RED)
    d.text((36, 206), "KYIV UNDER", font=font(SERIF_B, 74), fill=INK)
    d.text((36, 282), "FIRE", font=font(SERIF_B, 74), fill=RED)
    lead = ("Russian drones hit the German embassy and the National "
            "Opera House — 17 killed across Ukraine.")
    ty = 372
    for line in wrap(d, lead, font(SANS, 24), 560):
        d.text((36, ty), line, font=font(SANS, 24), fill=(40, 38, 34))
        ty += 31
    draw_kyiv_scene(d, 624, 178, 364, 262)
    d.rectangle([624, 178, 988, 440], outline=INK, width=2)
    d.text((624, 446), "A day after the envoy's home was hit.",
           font=font(SANS, 15), fill=GREY)
    d.line([(36, 478), (W - 36, 478)], fill=INK, width=3)

    # ---- middle row: three panels ----
    pw, gap = 304, 16
    x0 = 36
    panel(d, x0, 496, pw, 276, draw_beijing_scene, "CHINA",
          "KIM IN BEIJING", "First state visit to China in 44 years; "
          "summit with Xi Jinping. He heads home on Thursday.",
          head_size=28, body_size=17)
    panel(d, x0 + pw + gap, 496, pw, 276, draw_satellite_scene, "IRAN",
          "IRAN 'USED STARLINK'", "Tehran used SpaceX satellites in "
          "strikes on US forces, the Post reports.",
          head_size=28, body_size=17)
    panel(d, x0 + 2 * (pw + gap), 496, pw, 276, draw_un_scene, "LEBANON",
          "UN: ISRAEL WAR CRIMES", "UN: reasonable grounds Israel "
          "committed war crimes in Lebanon.", head_size=28, body_size=17)
    d.line([(36, 788), (W - 36, 788)], fill=INK, width=2)

    # ---- bottom row: two wide panels ----
    bw = 476
    panel(d, 36, 800, bw, 150, draw_court_scene, "UNITED STATES",
          "COURT WEIGHS RIFLE BANS", "Supreme Court weighs bans on "
          "assault-style rifles.", head_size=24, illo_h=56,
          body_size=16)
    panel(d, 512, 800, bw, 150, draw_ship_scene, "ARABIAN SEA",
          "EU BOARDS SHADOW FLEET", "EU boards a suspected Russian "
          "shadow-fleet tanker.", head_size=24, illo_h=56,
          body_size=16)

    # ---- ticker ----
    d.rectangle([0, 962, W, H], fill=INK)
    ticker = ("ALSO TODAY:  Trump calls Eisenkot on Iran  •  "
              "Pentagon: China tested a space weapon  •  US stocks fall")
    tf = font(SANS_B, 18)
    while d.textlength(ticker, font=tf) > W - 24:
        tf = font(SANS_B, tf.size - 1)
    d.text((W // 2, 978), ticker, font=tf, fill=PAPER, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
