"""Draw the 27 November 2026 world-news poster (1024x1024 PNG).

One page, one day: a dark lead panel on the Gulf war widening, eight
story cards, and a ticker of the day's other news. Every story was
checked against wire reporting of 27 November 2026 before it was drawn.
Deterministic: fixed layout, fixed fonts, no timestamps, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
MUTED = (92, 88, 80)
RED = (178, 32, 44)
NAVY = (20, 33, 61)
NAVY2 = (28, 46, 84)
CARD = (255, 255, 255)
RULE = (60, 58, 52)
ORANGE = (232, 90, 20)
GOLD = (245, 180, 40)
TEAL = (14, 122, 110)
BLUE = (36, 84, 160)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, fnt, fill, spacing=3):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def flame(d, cx, cy, s):
    """A small flame: orange outer teardrop, yellow inner."""
    d.polygon([(cx - s * 0.42, cy + s * 0.35), (cx - s * 0.30, cy - s * 0.25),
               (cx, cy - s * 0.62), (cx + s * 0.28, cy - s * 0.10),
               (cx + s * 0.42, cy + s * 0.35)],
              fill=ORANGE)
    d.polygon([(cx - s * 0.20, cy + s * 0.30), (cx - s * 0.14, cy - s * 0.12),
               (cx, cy - s * 0.34), (cx + s * 0.14, cy - s * 0.02),
               (cx + s * 0.20, cy + s * 0.30)],
              fill=GOLD)


def tanker(d, x, y, w, h):
    """A burning tanker on dark water, seen side-on."""
    d.rectangle([x, y + h * 0.52, x + w, y + h * 0.68], fill=(52, 52, 52))
    d.polygon([(x, y + h * 0.52), (x + w * 0.10, y + h * 0.68),
               (x + w * 0.10, y + h * 0.52)], fill=(40, 40, 40))
    d.rectangle([x + w * 0.66, y + h * 0.18, x + w * 0.78, y + h * 0.52],
                fill=(178, 32, 44))
    d.rectangle([x + w * 0.12, y + h * 0.30, x + w * 0.58, y + h * 0.52],
                fill=(110, 110, 110))
    for i, r in enumerate((7, 5, 4)):
        d.ellipse([x + w * 0.70 + i * 8 - r, y + h * 0.18 - 14 - i * 12 - r,
                   x + w * 0.70 + i * 8 + r, y + h * 0.18 - 14 - i * 12 + r],
                  fill=(150, 150, 150))
    flame(d, x + w * 0.22, y + h * 0.22, 34)
    flame(d, x + w * 0.48, y + h * 0.26, 26)
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(24, 68, 110))
    for i in range(5):
        d.arc([x + i * w / 5, y + h * 0.74, x + (i + 1) * w / 5, y + h * 0.92],
              start=0, end=180, fill=(210, 225, 240), width=2)


def drone(d, cx, cy, s):
    """A quadcopter drone, top-down."""
    d.ellipse([cx - s * 0.22, cy - s * 0.16, cx + s * 0.22, cy + s * 0.16],
              fill=(30, 30, 30))
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        ax, ay = cx + sx * s * 0.42, cy + sy * s * 0.34
        d.line([(cx, cy), (ax, ay)], fill=(30, 30, 30), width=3)
        d.ellipse([ax - s * 0.30, ay - 3, ax + s * 0.30, ay + 3],
                  fill=(120, 120, 120))
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)


def missile(d, x, y, w, h):
    """A missile flying right: nose, body, fins, flame trail."""
    d.polygon([(x + w * 0.62, y + h * 0.30), (x + w * 0.98, y + h * 0.50),
               (x + w * 0.62, y + h * 0.70)], fill=(70, 70, 70))
    d.rectangle([x + w * 0.18, y + h * 0.34, x + w * 0.64, y + h * 0.66],
                fill=(90, 90, 90))
    d.polygon([(x + w * 0.18, y + h * 0.34), (x + w * 0.02, y + h * 0.14),
               (x + w * 0.30, y + h * 0.36)], fill=(178, 32, 44))
    d.polygon([(x + w * 0.18, y + h * 0.66), (x + w * 0.02, y + h * 0.86),
               (x + w * 0.30, y + h * 0.64)], fill=(178, 32, 44))
    flame(d, x + w * 0.02, y + h * 0.50, 18)


def tower(d, x, y, w, h, colour):
    d.rectangle([x + w * 0.18, y + h * 0.08, x + w * 0.82, y + h], fill=colour)
    d.rectangle([x + w * 0.38, y, x + w * 0.62, y + h * 0.10], fill=colour)
    for r in range(4):
        for c in range(3):
            d.rectangle([x + w * (0.28 + c * 0.20), y + h * (0.20 + r * 0.20),
                         x + w * (0.40 + c * 0.20), y + h * (0.30 + r * 0.20)],
                        fill=PAPER)


def stars_ring(d, cx, cy, r, colour):
    import math
    for i in range(8):
        a = math.pi * 2 * i / 8 - math.pi / 2
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.polygon([(sx, sy - 6), (sx + 2, sy - 2), (sx + 6, sy),
                   (sx + 2, sy + 2), (sx, sy + 6), (sx - 2, sy + 2),
                   (sx - 6, sy), (sx - 2, sy - 2)], fill=colour)


def chart_down(d, x, y, w, h, colour):
    pts = [(x, y + h * 0.25), (x + w * 0.30, y + h * 0.35),
           (x + w * 0.55, y + h * 0.60), (x + w * 0.80, y + h * 0.70)]
    d.line(pts, fill=colour, width=4, joint="curve")
    d.polygon([(x + w, y + h * 0.78), (x + w - 12, y + h * 0.62),
               (x + w - 2, y + h * 0.98)], fill=colour)


def barrel(d, x, y, w, h, colour):
    d.rounded_rectangle([x + w * 0.20, y + h * 0.10, x + w * 0.80, y + h * 0.95],
                        radius=6, fill=colour)
    d.line([(x + w * 0.20, y + h * 0.32), (x + w * 0.80, y + h * 0.32)],
           fill=PAPER, width=2)
    d.line([(x + w * 0.20, y + h * 0.68), (x + w * 0.80, y + h * 0.68)],
           fill=PAPER, width=2)
    d.ellipse([x + w * 0.42, y + h * 0.42, x + w * 0.58, y + h * 0.58],
              fill=GOLD)


def dove(d, x, y, w, h, colour):
    d.ellipse([x + w * 0.08, y + h * 0.35, x + w * 0.68, y + h * 0.78],
              fill=colour)
    d.ellipse([x + w * 0.55, y + h * 0.18, x + w * 0.82, y + h * 0.48],
              fill=colour)
    d.polygon([(x + w * 0.08, y + h * 0.50), (x - w * 0.06, y + h * 0.62),
               (x + w * 0.14, y + h * 0.66)], fill=colour)
    d.polygon([(x + w * 0.30, y + h * 0.30), (x + w * 0.55, y + h * 0.05),
               (x + w * 0.62, y + h * 0.34)], fill=colour)
    d.polygon([(x + w * 0.82, y + h * 0.30), (x + w * 0.96, y + h * 0.34),
               (x + w * 0.82, y + h * 0.40)], fill=ORANGE)


def rocket(d, x, y, w, h, colour):
    d.polygon([(x + w * 0.50, y), (x + w * 0.74, y + h * 0.45),
               (x + w * 0.62, y + h * 0.62), (x + w * 0.38, y + h * 0.62),
               (x + w * 0.26, y + h * 0.45)], fill=colour)
    d.ellipse([x + w * 0.40, y + h * 0.22, x + w * 0.60, y + h * 0.38],
              fill=PAPER)
    d.polygon([(x + w * 0.38, y + h * 0.62), (x + w * 0.28, y + h * 0.82),
               (x + w * 0.48, y + h * 0.68)], fill=colour)
    d.polygon([(x + w * 0.62, y + h * 0.62), (x + w * 0.72, y + h * 0.82),
               (x + w * 0.52, y + h * 0.68)], fill=colour)
    flame(d, x + w * 0.50, y + h * 0.82, 22)


CARDS = [
    ("UKRAINE", RED, "missile",
     "155 drones hit Ukraine overnight",
     "155 drones, 83 jet-powered; 110 downed, Kyiv says. One killed; Estonia scrambled NATO jets."),
    ("GAZA", RED, "tower",
     "Hamas chief's son survives strike",
     "Izzeldeen al-Hayya and his family survive a dawn strike, Hamas says, a day after 10 were killed."),
    ("RUSSIA", BLUE, "chart",
     "Record $609bn defence budget",
     "Moscow approves a record defence budget for 2027, the largest since the Soviet era."),
    ("LIBYA", NAVY, "rocket",
     "Russian flotilla turns back",
     "Convoy bound for Libya turns back after sea drones sank a corvette in Benghazi, sources say."),
    ("NEW ZEALAND", TEAL, "dove",
     "Hung parliament after final count",
     "Luxon's coalition holds 65 of 130 seats, one short; Opportunity, with seven seats, is kingmaker."),
    ("OIL", (120, 72, 0), "barrel",
     "Brent near $98 as Gulf burns",
     "Oil heads for its first weekly gain in four; OPEC+ meets Sunday amid fears of tighter Gulf supply."),
    ("AMERICA", BLUE, "stars",
     "Thanksgiving storms cut power",
     "A nor'easter leaves 900,000+ homes dark on the US East Coast; the Macy's parade is postponed."),
    ("AVIATION", ORANGE, "flame",
     "Norse Atlantic grounds fleet",
     "Airline suspends all flights and will file for bankruptcy as the Iran war lifts jet fuel prices."),
]

ICONS = {
    "missile": lambda d, x, y, w, h, c: missile(d, x, y, w, h),
    "tower": lambda d, x, y, w, h, c: tower(d, x, y, w, h, c),
    "stars": lambda d, x, y, w, h, c: stars_ring(d, x + w / 2, y + h / 2, w * 0.34, c),
    "chart": lambda d, x, y, w, h, c: chart_down(d, x, y, w, h, c),
    "barrel": lambda d, x, y, w, h, c: barrel(d, x, y, w, h, c),
    "flame": lambda d, x, y, w, h, c: flame(d, x + w / 2, y + h / 2, w * 0.85),
    "rocket": lambda d, x, y, w, h, c: rocket(d, x, y, w, h, c),
    "dove": lambda d, x, y, w, h, c: dove(d, x, y, w, h, c),
}


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 40
    # --- masthead ---
    d.text((M, 20), "THE WORLD IN ONE DAY", font=F(SERIF, 52), fill=INK)
    d.text((M, 86), "FRIDAY  \u2022  27 NOVEMBER 2026", font=F(SANS_B, 26),
           fill=RED)
    d.text((W - M - 210, 90), "ONE DAY \u2022 ONE PAGE", font=F(SANS_B, 18),
           fill=MUTED)
    d.line([(M, 124), (W - M, 124)], fill=RULE, width=3)
    d.line([(M, 129), (W - M, 129)], fill=RULE, width=1)

    # --- lead: dark panel on the widening Gulf war ---
    px, py, pw, ph = M, 140, W - 2 * M, 250
    d.rectangle([px, py, px + pw, py + ph], fill=NAVY)
    d.rectangle([px, py, px + pw, py + ph], outline=(10, 18, 38), width=2)
    lx = px + 24
    d.text((lx, py + 16), "THE GULF  \u2022  IRAN WAR \u2014 WIDENS",
           font=F(SANS_B, 19), fill=(255, 138, 112))
    head = wrap(d, "US DISABLES SHIP AS TWO MORE TANKERS HIT MINES",
                F(SERIF, 36), 560)
    y = draw_lines(d, lx, py + 46, head, F(SERIF, 36), (255, 255, 255), 2)
    deck = wrap(d,
                "CENTCOM disabled the Pacific Archer in the Gulf of Oman as it "
                "tried to run the US blockade. Two tankers hit mines in Hormuz; "
                "Kuwait summoned Iran's envoy; Trump claims \u201cvictory at hand\u201d.",
                F(SANS, 17), 560)
    draw_lines(d, lx, y + 8, deck, F(SANS, 17), (214, 220, 232), 4)
    # illustration: burning tanker under a drone, right of the panel
    ix, iy, iw, ih = px + pw - 330, py + 18, 306, 200
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(150, 195, 225))
    tanker(d, ix + 18, iy + 78, iw - 36, 96)
    drone(d, ix + iw - 62, iy + 34, 56)
    d.text((ix, iy + ih + 8), "The Gulf, 27 Nov: blockade, mines, fire",
           font=F(SANS, 14), fill=(160, 170, 190))

    # --- story cards: 2 columns x 4 rows ---
    gx, gy = M, 402
    cw = (W - 2 * M - 14) // 2
    ch, gap = 116, 12
    for i, (tag, colour, icon, head, deck) in enumerate(CARDS):
        cx = gx + (i % 2) * (cw + 14)
        cy = gy + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=(200, 196, 186))
        d.rectangle([cx, cy, cx + cw, cy + 6], fill=colour)
        tx = cx + 14
        d.text((tx, cy + 14), tag, font=F(SANS_B, 16), fill=colour)
        hw = cw - 28 - 52
        hl = wrap(d, head, F(SERIF, 21), hw)
        y = draw_lines(d, tx, cy + 36, hl[:2], F(SERIF, 21), INK, 1)
        dl = wrap(d, deck, F(SANS, 14), hw)
        draw_lines(d, tx, y + 2, dl[:2], F(SANS, 14), (52, 52, 52), 2)
        ICONS[icon](d, cx + cw - 52, cy + 44, 40, 44, colour)

    # --- ticker of the day's other news ---
    ty = gy + 4 * ch + 3 * gap + 12
    d.line([(M, ty), (W - M, ty)], fill=RULE, width=2)
    ticker = ("ALSO:  Zelenskyy warns of a new mass Russian strike  \u2022  "
              "Trump welcomes Putin at Florida G20  \u2022  Karachi collapse "
              "toll rises to 7; 14 missing  \u2022  Spain votes Sunday  "
              "\u2022  Italy bans burqas in schools  \u2022  Niger attack kills "
              "13 guards  \u2022  Congo Ebola passes 12,000 cases  \u2022  "
              "France slips into recession")
    tl = wrap(d, ticker, F(SANS_B, 15), W - 2 * M)
    draw_lines(d, M, ty + 10, tl, F(SANS_B, 15), INK, 4)
    fy = ty + 10 + len(tl) * 19 + 8
    d.line([(M, fy), (W - M, fy)], fill=(180, 176, 168), width=1)
    d.text((M, fy + 8),
           "Reported 27 Nov 2026  \u2022  Sources: Reuters, AP, AFP, Al Jazeera, "
           "Gulf News, Kyiv Post, Dawn, Moneycontrol  \u2022  Claims labelled "
           "as reported.",
           font=F(SANS, 13), fill=MUTED)
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
