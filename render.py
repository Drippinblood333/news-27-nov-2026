#!/usr/bin/env python3
"""Draw the 27 Nov 2026 one-page news poster (1024x1024, deterministic)."""

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
MARGIN = 40
CONTENT_W = SIZE - 2 * MARGIN

CREAM = (247, 243, 232)
INK = (24, 24, 24)
NAVY = (26, 38, 66)
RED = (178, 34, 34)
GREY = (110, 110, 108)
CARD_BG = (255, 255, 255)
CARD_EDGE = (205, 200, 190)
SKY = (150, 196, 228)
SEA = (18, 64, 110)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width, max_lines=None):
    """Greedy word wrap; optionally clamp to max_lines with an ellipsis."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        while draw.textlength(lines[-1] + " ...", font=fnt) > width and len(lines[-1]) > 1:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + " ..."
    return lines


def masthead(draw):
    title = font(SERIF_B, 62)
    draw.text((MARGIN, 22), "THE WORLD IN ONE DAY", font=title, fill=INK)
    date_f = font(SANS_B, 25)
    draw.text((MARGIN, 100), "FRIDAY  \u2022  27 NOVEMBER 2026", font=date_f, fill=RED)
    tag_f = font(SANS_B, 20)
    tag = "ONE DAY \u2022 ONE PAGE"
    draw.text((SIZE - MARGIN - draw.textlength(tag, font=tag_f), 104), tag,
              font=tag_f, fill=GREY)
    draw.line([(MARGIN, 136), (SIZE - MARGIN, 136)], fill=INK, width=3)
    draw.line([(MARGIN, 142), (SIZE - MARGIN, 142)], fill=INK, width=1)


def lead_art(draw, x, y, w, h):
    """Small flat illustration: tanker on fire, drone above, waves below."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    # drone: body + four rotors
    cx, cy = x + w - 70, y + 34
    draw.ellipse([cx - 12, cy - 8, cx + 12, cy + 8], fill=(40, 40, 40))
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
    for dx, dy in ((-34, -16), (34, -16), (-34, 16), (34, 16)):
        draw.ellipse([cx + dx - 16, cy + dy - 3, cx + dx + 16, cy + dy + 3],
                     fill=(90, 90, 90))
    draw.line([(cx, cy), (cx - 30, cy - 14)], fill=(60, 60, 60), width=2)
    draw.line([(cx, cy), (cx + 30, cy - 14)], fill=(60, 60, 60), width=2)
    draw.line([(cx, cy), (cx - 30, cy + 14)], fill=(60, 60, 60), width=2)
    draw.line([(cx, cy), (cx + 30, cy + 14)], fill=(60, 60, 60), width=2)
    # smoke puffs
    for sx, sy, r in ((cx - 44, cy + 44, 7), (cx - 30, cy + 62, 9), (cx - 52, cy + 78, 6)):
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(235, 235, 235))
    # tanker: hull, deck boxes, funnel
    hy = y + h - 58
    draw.polygon([(x + 18, hy), (x + w - 18, hy), (x + w - 34, hy + 26),
                  (x + 34, hy + 26)], fill=(30, 30, 34))
    draw.rectangle([x + 44, hy - 26, x + w - 120, hy], fill=(105, 105, 108))
    draw.rectangle([x + w - 108, hy - 42, x + w - 66, hy], fill=RED)
    # flames on deck
    for fx in (x + 90, x + 190):
        draw.polygon([(fx - 14, hy - 26), (fx, hy - 62), (fx + 14, hy - 26)],
                     fill=(255, 140, 0))
        draw.polygon([(fx - 7, hy - 26), (fx, hy - 46), (fx + 7, hy - 26)],
                     fill=(255, 215, 0))
    # waves
    wy = y + h - 26
    draw.rectangle([x, wy, x + w, y + h], fill=SEA)
    for wx in range(x + 8, x + w - 8, 34):
        draw.arc([wx, wy - 8, wx + 30, wy + 10], 180, 360, fill=(255, 255, 255), width=2)


def lead_block(draw):
    top, height = 150, 226
    draw.rectangle([MARGIN, top, SIZE - MARGIN, top + height], fill=NAVY)
    lx = MARGIN + 16
    text_w = 560
    kicker = font(SANS_B, 21)
    draw.text((lx, top + 14), "THE GULF  \u2022  IRAN WAR \u2014 WIDENS",
              font=kicker, fill=(232, 120, 90))
    head = font(SERIF_B, 36)
    lines = wrap(draw, "US DISABLES SHIP, TWO TANKERS HIT MINES", head, text_w)
    yy = top + 46
    for line in lines:
        draw.text((lx, yy), line, font=head, fill=(255, 255, 255))
        yy += 43
    body = font(SANS, 19)
    blurb = ("CENTCOM disabled the Pacific Archer in the Gulf of Oman as it tried "
             "to run the US blockade. Two tankers hit mines in Hormuz; Kuwait "
             "summoned Iran's envoy.")
    yy += 6
    for line in wrap(draw, blurb, body, text_w, max_lines=3):
        draw.text((lx, yy), line, font=body, fill=(215, 220, 230))
        yy += 25
    ax, ay, aw, ah = SIZE - MARGIN - 16 - 300, top + 14, 300, 168
    lead_art(draw, ax, ay, aw, ah)
    cap = font(SANS, 15)
    draw.text((ax, ay + ah + 8), "The Gulf, 27 Nov: blockade, mines, fire",
              font=cap, fill=(180, 186, 196))


def glyph(draw, kind, x, y, s, colour):
    """One tiny pictogram per card, drawn from rectangles and polygons."""
    if kind == "drone":
        draw.ellipse([x + s // 2 - 8, y + s // 2 - 5, x + s // 2 + 8, y + s // 2 + 5],
                     fill=colour)
        for dx in (-18, 18):
            draw.ellipse([x + s // 2 + dx - 12, y + s // 2 - 3,
                          x + s // 2 + dx + 12, y + s // 2 + 3], fill=colour)
    elif kind == "building":
        draw.rectangle([x + 14, y + 6, x + s - 14, y + s - 6], fill=colour)
        for row in range(3):
            for col in range(2):
                draw.rectangle([x + 20 + col * 14, y + 12 + row * 16,
                                x + 28 + col * 14, y + 20 + row * 16],
                               fill=CREAM)
    elif kind == "chart":
        bars = [14, 26, 40]
        for i, bh in enumerate(bars):
            draw.rectangle([x + 8 + i * 18, y + s - 8 - bh, x + 20 + i * 18, y + s - 8],
                           fill=colour)
        draw.line([(x + 4, y + s - 44), (x + s - 4, y + 8)], fill=RED, width=3)
    elif kind == "ship":
        draw.polygon([(x + 6, y + s - 18), (x + s - 6, y + s - 18),
                      (x + s - 14, y + s - 6), (x + 14, y + s - 6)], fill=colour)
        draw.rectangle([x + s // 2 - 2, y + 8, x + s // 2 + 2, y + s - 18], fill=colour)
        draw.polygon([(x + s // 2 + 2, y + 10), (x + s - 10, y + 26),
                      (x + s // 2 + 2, y + 26)], fill=RED)
    elif kind == "ballot":
        draw.rectangle([x + 8, y + 16, x + s - 8, y + s - 8], fill=colour)
        draw.rectangle([x + 16, y + 8, x + s - 16, y + 16], fill=INK)
        draw.line([(x + 16, y + s - 24), (x + s - 16, y + s - 24)],
                  fill=CREAM, width=3)
    elif kind == "barrel":
        draw.rectangle([x + 14, y + 8, x + s - 14, y + s - 8], fill=colour)
        draw.line([(x + 14, y + 20), (x + s - 14, y + 20)], fill=CREAM, width=3)
        draw.line([(x + 14, y + s - 20), (x + s - 14, y + s - 20)], fill=CREAM, width=3)
    elif kind == "storm":
        for cx, cy, r in ((x + 20, y + 26, 12), (x + 32, y + 20, 14), (x + 44, y + 28, 11)):
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
        draw.polygon([(x + 34, y + 34), (x + 24, y + s - 8), (x + 32, y + s - 8),
                      (x + 26, y + 44), (x + 38, y + 44), (x + 30, y + s - 8)],
                     fill=(255, 200, 0))
    elif kind == "plane":
        draw.polygon([(x + 6, y + s // 2), (x + s - 6, y + s // 2 - 8),
                      (x + s - 6, y + s // 2 + 8)], fill=colour)
        draw.polygon([(x + s // 2 - 6, y + s // 2 - 6), (x + s // 2 + 10, y + 4),
                      (x + s // 2 + 16, y + 4), (x + s // 2 + 2, y + s // 2 - 6)],
                     fill=colour)
        draw.polygon([(x + s // 2 - 6, y + s // 2 + 6), (x + s // 2 + 10, y + s - 4),
                      (x + s // 2 + 16, y + s - 4), (x + s // 2 + 2, y + s // 2 + 6)],
                     fill=colour)


CARDS = [
    ("UKRAINE", (178, 34, 34), "drone",
     "155 drones hit Ukraine overnight",
     "155 drones, 83 jet-powered; 110 downed, Kyiv says. One killed; Estonia scrambled NATO jets."),
    ("GAZA", (178, 34, 34), "building",
     "Hamas chief's son survives strike",
     "Izzeldeen al-Hayya and his family survive a dawn strike, Hamas says, a day after 10 were killed."),
    ("RUSSIA", (24, 68, 140), "chart",
     "Record $609bn defence budget",
     "Moscow approves a record defence budget for 2027, the largest since the Soviet era."),
    ("LIBYA", (26, 38, 66), "ship",
     "Russian flotilla turns back",
     "Convoy bound for Libya turns back after sea drones sank a corvette in Benghazi, sources say."),
    ("NEW ZEALAND", (0, 120, 110), "ballot",
     "Hung parliament after final count",
     "Luxon coalition holds 65 of 130 seats, one short; Opportunity, with seven seats, is kingmaker."),
    ("OIL", (140, 90, 0), "barrel",
     "Brent near $98 as Gulf burns",
     "Oil heads for its first weekly gain in four; OPEC+ meets Sunday amid fears of tighter Gulf supply."),
    ("AMERICA", (24, 68, 140), "storm",
     "Thanksgiving storms cut power",
     "A nor'easter leaves 900,000+ homes dark on the US East Coast; the Macy's parade is postponed."),
    ("AVIATION", (220, 90, 0), "plane",
     "Norse Atlantic grounds fleet",
     "Airline suspends all flights and will file for bankruptcy as the Iran war lifts jet fuel prices."),
]


def card_grid(draw):
    x0, y0 = MARGIN, 390
    cw, ch, gap = (CONTENT_W - 16) // 2, 126, 16
    tag_f = font(SANS_B, 18)
    head_f = font(SERIF_B, 23)
    body_f = font(SANS, 15)
    for i, (tag, colour, kind, headline, body) in enumerate(CARDS):
        col, row = i % 2, i // 2
        x = x0 + col * (cw + gap)
        y = y0 + row * (ch + 8)
        draw.rectangle([x, y, x + cw, y + ch], fill=CARD_BG, outline=CARD_EDGE, width=1)
        draw.rectangle([x, y, x + cw, y + 5], fill=colour)
        draw.text((x + 12, y + 11), tag, font=tag_f, fill=colour)
        text_w = cw - 24 - 62
        hlines = wrap(draw, headline, head_f, text_w, max_lines=2)
        yy = y + 34
        for line in hlines:
            draw.text((x + 12, yy), line, font=head_f, fill=INK)
            yy += 25
        yy += 2
        for line in wrap(draw, body, body_f, text_w, max_lines=2):
            draw.text((x + 12, yy), line, font=body_f, fill=(60, 60, 60))
            yy += 18
        glyph(draw, kind, x + cw - 62, y + 34, 52, colour)


def ticker_and_footer(draw):
    items = ("Zelenskyy warns of a new mass Russian strike \u2022 Trump welcomes "
             "Putin at Florida G20 \u2022 Karachi collapse toll rises to 7; 14 missing "
             "\u2022 Spain votes Sunday \u2022 Italy bans burqas in schools \u2022 "
             "Niger attack kills 13 guards \u2022 Congo Ebola passes 12,000 cases "
             "\u2022 France slips into recession")
    tick_f = font(SANS_B, 17)
    yy = 922
    for line in wrap(draw, "ALSO: " + items, tick_f, CONTENT_W):
        draw.text((MARGIN, yy), line, font=tick_f, fill=INK)
        yy += 22
    draw.line([(MARGIN, 998), (SIZE - MARGIN, 998)], fill=GREY, width=1)
    foot_f = font(SANS, 13)
    draw.text((MARGIN, 1004),
              "Reported 27 Nov 2026  \u2022  Sources: Reuters, AP, AFP, Al Jazeera, "
              "Gulf News, Kyiv Post, Dawn, Moneycontrol  \u2022  Claims labelled as reported.",
              font=foot_f, fill=GREY)


def main():
    canvas = Image.new("RGB", (SIZE, SIZE), CREAM)
    draw = ImageDraw.Draw(canvas)
    masthead(draw)
    lead_block(draw)
    card_grid(draw)
    ticker_and_footer(draw)
    canvas.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
