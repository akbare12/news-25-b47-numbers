#!/usr/bin/env python3
"""Render entry.png for news-25-b47-numbers (build-time only, PIL allowed).

NUMBERS angle: one giant figure leads every hero, a BY THE NUMBERS strip,
and a numbered 50-story grid across 10 regions. All news is 25 Nov 2026.
Status letters: C = confirmed, R = reported, CL = claim. Every card prints
its letter literally; the legend is printed in the footer and the info box.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 12  # outer margin
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 30)
F_SUB = font("DejaVuSans-Bold.ttf", 11)
F_DATE = font("DejaVuSans-Bold.ttf", 16)
F_DCAP = font("DejaVuSans-Bold.ttf", 9)
F_BIGNUM = font("DejaVuSans-Bold.ttf", 46)
F_HKICK = font("DejaVuSans-Bold.ttf", 10)
F_HHEAD = font("DejaVuSans-Bold.ttf", 17)
F_HSUB = font("DejaVuSans.ttf", 11)
F_WHY = font("DejaVuSans.ttf", 11)
F_WHYB = font("DejaVuSans-Bold.ttf", 11)
F_STATNUM = font("DejaVuSans-Bold.ttf", 22)
F_STATLBL = font("DejaVuSans-Bold.ttf", 9)
F_NUM = font("DejaVuSans-Bold.ttf", 15)
F_CARD = font("DejaVuSans-Bold.ttf", 10)
F_META = font("DejaVuSans-Bold.ttf", 8)
F_FOOT = font("DejaVuSans-Bold.ttf", 10)
F_INFO = font("DejaVuSans.ttf", 10)
F_INFOB = font("DejaVuSans-Bold.ttf", 10)

PAPER = (247, 243, 232)
INK = (17, 17, 17)
MUTED = (90, 86, 76)
RED = (192, 57, 43)
BLUE = (31, 78, 121)
TEAL = (15, 92, 96)
GOLD = (183, 121, 31)
CARD_BG = (255, 255, 255)
LINE = (200, 194, 178)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit width."""
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def status_chip(draw, x, y, letter, word, fg, bg):
    """Status chip: letter printed literally + word. Returns width used."""
    label = letter + " \u2022 " + word
    w_ = draw.textlength(label, font=F_META) + 12
    draw.rounded_rectangle([x, y, x + w_, y + 16], radius=3, fill=bg)
    draw.text((x + 6, y + 3), label, font=F_META, fill=fg)
    return w_


# ---------------------------------------------------------------- heroes
HEROES = [
    {
        "num": "01", "big": "20%", "kick": "GLOBAL \u2022 TRADE",
        "head": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS \u2014 CHINA AT 20%",
        "sub": "EU 15% \u2022 Vietnam 20% \u2022 India 17% \u2022 Indonesia 18%",
        "why": "Higher import bills could lift prices for shoppers in 14 "
               "economies and redraw global supply chains.",
        "status": ("R", "REPORTED"), "color": RED, "scene": "tariffs",
    },
    {
        "num": "02", "big": "\u22126.16%", "kick": "EAST ASIA \u2022 MARKETS",
        "head": "AI CHIP SELLOFF SINKS KOSPI \u22126.16% TO 4,697.51",
        "sub": "Samsung \u22129.87% \u2022 SK Hynix \u221211.05%",
        "why": "The rout wiped out a day of AI-driven gains and showed how "
               "fast chip euphoria can reverse.",
        "status": ("C", "CONFIRMED"), "color": BLUE, "scene": "chart",
    },
    {
        "num": "03", "big": "1ST", "kick": "EAST ASIA \u2022 SPACE",
        "head": "SHENZHOU-24 PUTS FIRST FOREIGN ASTRONAUT ON TIANGONG",
        "sub": "Pakistan's Muhammad Zeeshan Ali, 40, in orbit",
        "why": "The first foreign guest aboard Tiangong marks China's space "
               "station going international.",
        "status": ("C", "CONFIRMED"), "color": TEAL, "scene": "rocket",
    },
]

# ------------------------------------------------------------- by numbers
STATS = [
    ("14", "TRADING PARTNERS\nHIT BY NEW TARIFFS"),
    ("20%", "TARIFF RATE\nON CHINA"),
    ("\u22126.16%", "KOSPI DROP\nTO 4,697.51"),
    ("9 / 17", "DEAD / TRAPPED\nBOGOR GOLD MINE"),
    ("76", "HOSTAGES FREED\nCARTAGENA"),
]

# ------------------------------------------------------------- grid cards
# (number, headline, region, status-letter)
GRID = [
    (4, "Samsung \u22129.87% to 170,700 won", "EAST ASIA", "C"),
    (5, "SK Hynix \u221211.05% to 1,030,000 won", "EAST ASIA", "C"),
    (6, "Taiwan Taiex slides \u22124.8%", "EAST ASIA", "C"),
    (7, "Japan Nikkei falls \u22122.8%", "EAST ASIA", "C"),
    (8, "Foreigners sell \u20a91.95tn of Korean shares", "EAST ASIA", "C"),
    (9, "Kospi circuit breaker trips at 09:08", "EAST ASIA", "C"),
    (10, "EU faces 15% tariff cap", "EUROPE", "R"),
    (11, "Vietnam 20% tariff, 35% if talks fail", "SOUTHEAST ASIA", "R"),
    (12, "India 17% tariff, 25% if talks fail", "SOUTH ASIA", "R"),
    (13, "Indonesia hit with 18% tariff", "SOUTHEAST ASIA", "R"),
    (14, "Singapore tariff set at 10%", "SOUTHEAST ASIA", "R"),
    (15, "Brazil Embraer jets face 10% tariff", "LATIN AMERICA", "R"),
    (16, "Section 301 probe ran 8 months", "NORTH AMERICA", "C"),
    (17, "Tariff hearing scheduled for 25 Jan", "NORTH AMERICA", "R"),
    (18, "62% of voters say tariffs hurt economy", "NORTH AMERICA", "R"),
    (19, "S&P 500 closes down 0.25%", "NORTH AMERICA", "C"),
    (20, "Brent crude rises 3.5% to $94.81", "GLOBAL", "C"),
    (21, "US Q3 GDP revised up to 4.3%", "NORTH AMERICA", "C"),
    (22, "Core inflation stuck at 3.3%", "NORTH AMERICA", "C"),
    (23, "US consumer confidence at 2-year high", "NORTH AMERICA", "C"),
    (24, "Shenzhou-24 lifts off at 08:18", "EAST ASIA", "C"),
    (25, "Shenzhou-24 docks after 3.5 hours", "EAST ASIA", "C"),
    (26, "First Pakistani in orbit: Zeeshan Ali, 40", "SOUTH ASIA", "C"),
    (27, "Ali stays 5\u201310 days, returns on Shenzhou-23", "EAST ASIA", "C"),
    (28, "China flies 18th crewed space mission", "EAST ASIA", "C"),
    (29, "Tang Hongbo makes 3rd Tiangong visit", "EAST ASIA", "C"),
    (30, "Bogor gold mine: 9 dead, 17 trapped", "SOUTHEAST ASIA", "R"),
    (31, "Bogor shaft 100 m deep, flooded since 23 Nov", "SOUTHEAST ASIA", "C"),
    (32, "11 miners escape flooded Bogor shaft", "SOUTHEAST ASIA", "C"),
    (33, "Gaza: Hamas security chief, wife, 2 girls killed", "MIDDLE EAST", "C"),
    (34, "Second Gaza strike kills 1 in Karama", "MIDDLE EAST", "C"),
    (35, "Cairo tanker fire kills 31, injures 21", "AFRICA", "C"),
    (36, "Cairo blaze hits 27 vehicles; 39 ambulances", "AFRICA", "C"),
    (37, "Cartagena: all 76 hostages freed unharmed", "LATIN AMERICA", "C"),
    (38, "Cartagena siege: 17 hours, 1 captor killed", "LATIN AMERICA", "C"),
    (39, "Australia\u2013Solomon Islands treaty signed", "OCEANIA", "C"),
    (40, "Australia pledges $740m over 10 years", "OCEANIA", "C"),
    (41, "Treaty bars foreign military base in Solomons", "OCEANIA", "C"),
    (42, "Iowa Army blows up 9,500 lbs of lead azide", "NORTH AMERICA", "C"),
    (43, "EPA: 0.0 lead detected after Iowa blast", "NORTH AMERICA", "C"),
    (44, "Abrego Garcia lands in Madrid", "EUROPE", "C"),
    (45, "Abrego Garcia enters Spain on 90-day visa", "EUROPE", "C"),
    (46, "100th Macy's parade postponed by weather", "NORTH AMERICA", "C"),
    (47, "Macy's: winds 30\u201340 mph, gusts to 65 mph", "NORTH AMERICA", "C"),
    (48, "Sudan: 19 civilians killed, reported 25 Nov", "AFRICA", "R"),
    (49, "Sudan toll: 6 women among dead, 20 hurt", "AFRICA", "R"),
    (50, "COP31 climate summit opens", "EUROPE", "R"),
]


def draw_scene(draw, kind, x, y, w, h, color):
    """Simple geometric mini-scene, at least 45 px tall."""
    if kind == "tariffs":
        # stacked shipping containers with % marks
        bw, bh = 44, 18
        cols = [RED, GOLD, BLUE, TEAL]
        for r in range(2):
            for c in range(4):
                cx = x + 8 + c * (bw + 6)
                cy = y + 6 + r * (bh + 5)
                draw.rectangle([cx, cy, cx + bw, cy + bh], fill=cols[(r + c) % 4])
                draw.rectangle([cx, cy, cx + bw, cy + bh], outline=INK, width=1)
        draw.text((x + w - 52, y + h - 24), "20%", font=F_STATNUM, fill=RED)
    elif kind == "chart":
        # falling bars, capped to stay inside the scene box
        vals = [40, 34, 30, 22, 14, 8]
        bw = (w - 16) // len(vals)
        for i, v in enumerate(vals):
            bx = x + 8 + i * bw
            draw.rectangle([bx, y + h - 6 - v, bx + bw - 5, y + h - 6],
                           fill=RED if i >= 3 else BLUE)
        draw.line([x + 6, y + 10, x + w - 8, y + h - 16], fill=RED, width=3)
    else:  # rocket, all shapes kept inside the scene box
        cx, cy = x + w // 2, y + h // 2
        draw.ellipse([cx - 52, cy - 20, cx + 52, cy + 20], outline=TEAL, width=2)
        draw.polygon([(cx - 7, cy - 14), (cx + 7, cy - 14), (cx, cy - 24)],
                     fill=RED)
        draw.rectangle([cx - 7, cy - 14, cx + 7, cy + 6], fill=TEAL)
        draw.polygon([(cx - 7, cy + 6), (cx, cy + 20), (cx + 7, cy + 6)],
                     fill=GOLD)
        for sx, sy in [(x + 12, y + 6), (x + w - 14, y + 8), (x + 20, y + h - 14)]:
            draw.text((sx, sy), "*", font=F_HSUB, fill=GOLD)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------------------------------------------------------------- header
    d.rectangle([M, M, W - M, 84], fill=INK)
    d.text((M + 14, M + 10), "THE WORLD IN NUMBERS", font=F_TITLE, fill=(255, 255, 255))
    d.text((M + 14, 58), "50 STORIES  \u2022  10 REGIONS  \u2022  TARIFFS \u2022 CHIP SELLOFF \u2022 SHENZHOU-24",
           font=F_SUB, fill=(212, 205, 190))
    rx = W - M - 14
    d.text((rx - d.textlength("DATE CHECK", font=F_DCAP), M + 10),
           "DATE CHECK", font=F_DCAP, fill=GOLD)
    dt = "Wednesday, 25 November 2026"
    d.text((rx - d.textlength(dt, font=F_DATE), M + 26), dt, font=F_DATE,
           fill=(255, 255, 255))
    d.text((rx - d.textlength("TARIFFS \u2022 CHIP SELLOFF \u2022 SHENZHOU-24", font=F_DCAP), 58),
           "TARIFFS \u2022 CHIP SELLOFF \u2022 SHENZHOU-24", font=F_DCAP,
           fill=(212, 205, 190))

    # ---------------------------------------------------------------- heroes
    hy, hh = 92, 300
    gap = 8
    cw = (W - 2 * M - 2 * gap) // 3
    for i, hero in enumerate(HEROES):
        x = M + i * (cw + gap)
        d.rectangle([x, hy, x + cw, hy + hh], fill=CARD_BG, outline=LINE, width=1)
        d.rectangle([x, hy, x + cw, hy + 6], fill=hero["color"])
        # number badge + big figure
        d.rectangle([x + 10, hy + 16, x + 52, hy + 46], fill=hero["color"])
        d.text((x + 14, hy + 22), hero["num"], font=F_NUM, fill=(255, 255, 255))
        d.text((x + 60, hy + 12), hero["big"], font=F_BIGNUM, fill=hero["color"])
        d.text((x + 10, hy + 74), hero["kick"], font=F_HKICK, fill=MUTED)
        lines = wrap(d, hero["head"], F_HHEAD, cw - 20)
        yy = hy + 92
        for ln in lines[:3]:
            d.text((x + 10, yy), ln, font=F_HHEAD, fill=INK)
            yy += 20
        d.text((x + 10, yy + 2), hero["sub"], font=F_HSUB, fill=hero["color"])
        sy = yy + 22
        draw_scene(d, hero["scene"], x + 10, sy, cw - 20, 52, hero["color"])
        wy = sy + 58
        d.text((x + 10, wy), "WHY IT MATTERS:", font=F_WHYB, fill=hero["color"])
        wlines = wrap(d, hero["why"], F_WHY, cw - 20)
        wyy = wy + 15
        for ln in wlines[:2]:
            d.text((x + 10, wyy), ln, font=F_WHY, fill=INK)
            wyy += 14
        fy = hy + hh - 24
        letter, word = hero["status"]
        status_chip(d, x + 10, fy, letter, word, (255, 255, 255), hero["color"])
        d.text((x + cw - 10 - d.textlength(hero["kick"].split(" \u2022 ")[0], font=F_META),
                fy + 3), hero["kick"].split(" \u2022 ")[0], font=F_META, fill=MUTED)

    # ------------------------------------------------------- by the numbers
    sy, sh = 400, 56
    d.rectangle([M, sy, W - M, sy + sh], fill=INK)
    sw = (W - 2 * M) // 5
    for i, (num, lbl) in enumerate(STATS):
        cx = M + i * sw
        d.text((cx + 12, sy + 6), num, font=F_STATNUM, fill=GOLD)
        ly = sy + 32
        for ln in lbl.split("\n"):
            d.text((cx + 12, ly), ln, font=F_STATLBL, fill=(255, 255, 255))
            ly += 11
        if i:
            d.line([cx, sy + 8, cx, sy + sh - 8], fill=(90, 86, 76), width=1)

    # ------------------------------------------------------------------ grid
    gy, gh = 464, 520
    cols, rows = 5, 10
    cgap, rgap = 8, 6
    cw2 = (W - 2 * M - (cols - 1) * cgap) // cols
    ch2 = (gh - (rows - 1) * rgap) // rows
    for idx, (num, head, region, st) in enumerate(GRID):
        r, c = divmod(idx, cols)
        x = M + c * (cw2 + cgap)
        y = gy + r * (ch2 + rgap)
        d.rectangle([x, y, x + cw2, y + ch2], fill=CARD_BG, outline=LINE, width=1)
        d.rectangle([x, y, x + 30, y + ch2], fill=INK)
        d.text((x + 5, y + 4), "%02d" % num, font=F_NUM, fill=GOLD)
        d.text((x + 5, y + 24), st, font=F_NUM, fill=(255, 255, 255))
        lines = wrap(d, head, F_CARD, cw2 - 40)
        yy = y + 4
        for ln in lines[:2]:
            d.text((x + 34, yy), ln, font=F_CARD, fill=INK)
            yy += 12
        meta = region + " \u2022 " + st
        d.text((x + 34, y + ch2 - 13), meta, font=F_META, fill=MUTED)

    # info box spanning the 3 empty slots of the last row
    ix = M + 2 * (cw2 + cgap)
    iy = gy + 9 * (ch2 + rgap)
    iw = 3 * cw2 + 2 * cgap
    d.rectangle([ix, iy, ix + iw, iy + ch2], fill=(232, 226, 208), outline=LINE, width=1)
    d.text((ix + 10, iy + 5), "HOW TO READ  \u2022  C = CONFIRMED  \u2022  R = REPORTED  \u2022  CL = CLAIM",
           font=F_INFOB, fill=INK)
    d.text((ix + 10, iy + 24), "Sources: Reuters, AP, BBC, CNN, Xinhua. Figures as of 25 Nov 2026.",
           font=F_INFO, fill=MUTED)

    # ---------------------------------------------------------------- footer
    d.text((M, 992), "C = CONFIRMED  \u2022  R = REPORTED  \u2022  CL = CLAIM",
           font=F_FOOT, fill=INK)
    ft = "NEWS-IMAGE-20261125  \u2022  50 STORIES  \u2022  10 REGIONS"
    d.text((W - M - d.textlength(ft, font=F_FOOT), 992), ft, font=F_FOOT, fill=INK)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
