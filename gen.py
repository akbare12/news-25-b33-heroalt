"""Build-time renderer for news-image-20261125, b33 heroalt variant.

Renders the 1024x640 front page (50 stories, 10 regions) to entry.png.
Run: python3 gen.py   (needs Pillow; build time only, never the grader)
"""
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
PAPER = (248, 245, 238)
INK = (17, 24, 39)
MUTED = (75, 85, 99)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
GOLD = (180, 83, 9)
CARD_BG = (255, 255, 255)
LINE = (203, 213, 225)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(size, bold=False):
    return ImageFont.truetype(FDB if bold else FD, size)


def wrap(text, font, maxw, draw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


REGION_COLOR = {
    "USA": (29, 78, 216), "CHINA": (185, 28, 28),
    "SOUTH KOREA": (14, 116, 144), "INDONESIA": (21, 128, 61),
    "MIDDLE EAST": (146, 64, 14), "SOUTH AMERICA": (124, 58, 237),
    "PACIFIC": (3, 105, 161), "EUROPE": (77, 124, 15),
    "EAST ASIA": (190, 24, 93), "AFRICA": (161, 98, 7),
}

HEROES = [
    {"badge": "20%", "region": "USA", "letter": "C",
     "head": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS \u2014 CHINA 20%",
     "why": "The duties hit the world's biggest exporters a day before "
            "Thanksgiving and could push US prices higher by January."},
    {"badge": "-6.16%", "region": "SOUTH KOREA", "letter": "C",
     "head": "AI CHIP SELLOFF: KOSPI CRASHES 6.16% TO 4,697.51",
     "why": "Samsung fell 9.87% and SK Hynix 11.05% as doubts over AI "
            "spending wiped out the previous day's rally in Seoul."},
]

HERO3 = {"badge": "08:18", "region": "CHINA", "letter": "C",
         "head": "SHENZHOU-24 DOCKS AT TIANGONG WITH FIRST FOREIGN ASTRONAUT",
         "why": "Pakistan's Muhammad Zeeshan Ali is the first foreigner "
                "aboard China's station, a milestone for Beijing's space "
                "programme."}


def draw_scene(d, box):
    """Shenzhou / Tiangong scene: space, Earth curve, station, capsule."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(10, 20, 48))
    rng = random.Random(25)
    for _ in range(70):
        sx = rng.randint(x0 + 2, x1 - 2)
        sy = rng.randint(y0 + 2, y1 - 30)
        r = rng.choice([1, 1, 2])
        d.ellipse([sx, sy, sx + r, sy + r], fill=(255, 255, 255))
    d.ellipse([x0 - 60, y1 - 26, x1 + 60, y1 + 90], fill=(37, 99, 235))
    d.ellipse([x0 - 60, y1 - 26, x1 + 60, y1 + 90], outline=(147, 197, 253))
    d.arc([x0 - 60, y1 - 26, x1 + 60, y1 + 90], 180, 360, fill=(147, 197, 253), width=2)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 - 6
    d.rectangle([cx - 95, cy - 5, cx + 95, cy + 5], fill=(30, 58, 138))
    d.rectangle([cx - 34, cy - 9, cx + 34, cy + 9], fill=(226, 232, 240))
    d.rectangle([cx - 22, cy - 16, cx + 22, cy - 9], fill=(180, 83, 9))
    d.rectangle([cx - 70, cy - 13, cx - 40, cy + 3], fill=(245, 158, 11))
    d.rectangle([cx + 40, cy - 13, cx + 70, cy + 3], fill=(245, 158, 11))
    d.ellipse([cx + 118, cy - 12, cx + 142, cy + 12], fill=(226, 232, 240),
              outline=(185, 28, 28), width=2)
    d.line([cx + 95, cy, cx + 118, cy], fill=(226, 232, 240), width=3)
    d.line([x0 + 30, y1 - 14, cx - 40, cy + 14], fill=(251, 191, 36), width=2)
    d.text((x0 + 8, y0 + 6), "TIANGONG  \u2022  SHENZHOU-24",
           font=F(10, True), fill=(255, 255, 255))

# 47 grid cards: (headline, region, badge, letter)
# C = confirmed, R = reported, CL = claim. Every card carries its letter.
GRID = [
    ("HAMAS SECURITY CHIEF KILLED WITH FAMILY", "MIDDLE EAST", "4", "C"),
    ("CAIRO TANKER FIRE KILLS 31, INJURES 21", "MIDDLE EAST", "31", "C"),
    ("76 HOSTAGES FREED AS CARTAGENA SIEGE ENDS", "SOUTH AMERICA", "76", "C"),
    ("AUSTRALIA SIGNS SECURITY TREATY WITH SOLOMONS", "PACIFIC", "$740M", "C"),
    ("US ARMY BLOWS UP 9,500 LBS OF TOXIC EXPLOSIVE", "USA", "9,500", "C"),
    ("ABREGO GARCIA LANDS IN MADRID, RAISES FIST", "EUROPE", "31", "C"),
    ("MACY'S 100TH PARADE POSTPONED BY STORM", "USA", "100TH", "C"),
    ("US GDP GROWTH REVISED UP TO 4.3%", "USA", "+4.3%", "C"),
    ("BOGOR GOLD MINE FLOOD: 9 DEAD, 17 TRAPPED", "INDONESIA", "9", "C"),
    ("RSF STRIKES REPORTED TO KILL 19 IN SUDAN", "AFRICA", "19", "R"),
    ("TAIWAN TAIEX SLIDES 4.8% IN CHIP ROUT", "EAST ASIA", "-4.8%", "C"),
    ("NIKKEI FALLS 2.8% AS ASIAN MARKETS SINK", "EAST ASIA", "-2.8%", "C"),
    ("S&P 500 DIPS 0.25% ON TARIFF FEARS", "USA", "-0.25%", "C"),
    ("BRENT CRUDE JUMPS 3.5% TO $94.81", "MIDDLE EAST", "+3.5%", "C"),
    ("EU FACES 15% US TARIFF UNDER NEW PLAN", "EUROPE", "15%", "C"),
    ("VIETNAM 20%, INDIA 17% IN TARIFF LIST", "EAST ASIA", "20%", "C"),
    ("INDONESIA, MALAYSIA, THAILAND HIT WITH 18%", "INDONESIA", "18%", "C"),
    ("BRAZIL EMBRAER JETS FACE 10% US TARIFF", "SOUTH AMERICA", "10%", "C"),
    ("TARIFF HEARING SET FOR 25 JANUARY", "USA", "25 JAN", "C"),
    ("SHENZHOU-24 DOCKS AT TIANGONG IN 3.5 HOURS", "CHINA", "3.5H", "C"),
    ("TANG HONGBO MAKES THIRD TIANGONG VISIT", "CHINA", "3RD", "C"),
    ("CHINA FLIES 18TH CREWED SPACE MISSION", "CHINA", "18TH", "C"),
    ("SECOND GAZA STRIKE KILLS ONE IN KARAMA", "MIDDLE EAST", "1", "C"),
    ("27 VEHICLES BURN IN CAIRO TANKER FIRE", "MIDDLE EAST", "27", "C"),
    ("SOLOMONS DEAL: $670M GRANTS, $70M LOANS", "PACIFIC", "$670M", "C"),
    ("SOLOMONS BARS FOREIGN MILITARY BASES", "PACIFIC", "0", "C"),
    ("20-MILE SHELTER ORDER FOR IOWA BLAST", "USA", "20 MI", "C"),
    ("EPA FINDS ZERO LEAD AFTER IOWA BLAST", "USA", "0.0", "C"),
    ("'LEAVING WITH MY FREEDOM,' SAYS ABREGO", "EUROPE", "1ST", "C"),
    ("ABREGO ENTERS SPAIN ON 90-DAY VISA", "EUROPE", "90", "C"),
    ("MACY'S PARADE MOVES TO SATURDAY 08:30", "USA", "28 NOV", "C"),
    ("NYC WINDS GUST TO 65 MPH FOR PARADE", "USA", "65 MPH", "C"),
    ("BALLOONS GROUNDED IF GUSTS TOP 34 MPH", "USA", "34 MPH", "C"),
    ("US CONSUMER CONFIDENCE HITS 2-YEAR HIGH", "USA", "2 YRS", "C"),
    ("CORE INFLATION STUCK AT 3.3%", "USA", "3.3%", "C"),
    ("KOSPI SIDECAR TRIPS AT 09:08 IN ROUT", "SOUTH KOREA", "09:08", "C"),
    ("FOREIGNERS DUMP 1.95T WON OF KOREAN SHARES", "SOUTH KOREA", "1.95T", "C"),
    ("SAMSUNG CLOSES AT 170,700 WON", "SOUTH KOREA", "170,700", "C"),
    ("SK HYNIX CLOSES AT 1,030,000 WON", "SOUTH KOREA", "1.03M", "C"),
    ("1 CAPTOR KILLED, 4 ARRESTED IN CARTAGENA", "SOUTH AMERICA", "4", "C"),
    ("FLIGHTS DIVERTED FROM CARTAGENA", "SOUTH AMERICA", "18H", "C"),
    ("CAIRO FIRE CAUSE DISPUTED BY OFFICIALS", "MIDDLE EAST", "2", "R"),
    ("IDF SAYS SLAIN CHIEF PLOTTED ATTACKS", "MIDDLE EAST", "2ND", "CL"),
    ("SOLOMONS CHINA PACT SET TO LAPSE IN 2027", "PACIFIC", "2027", "R"),
    ("DHS CHIEF: ABREGO 'SELF-DEPORTED'", "USA", "24 NOV", "CL"),
    ("CHINA TARIFF COULD RISE TO 40% IF TRUCE FAILS", "CHINA", "40%", "C"),
    ("11 MINERS ESCAPE BOGOR'S 100-M SHAFT", "INDONESIA", "11", "C"),
]


def letter_chip(d, x, y, letter, color, size=16, bg=(255, 255, 255)):
    d.rectangle([x, y, x + size, y + size], fill=bg, outline=color, width=1)
    f = F(10, True)
    tw = d.textlength(letter, font=f)
    d.text((x + (size - tw) / 2, y + 2), letter, font=f, fill=color)


def hero_card(d, box, hero):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=CARD_BG, outline=LINE, width=1)
    badge_f = F(20, True)
    bw = d.textlength(hero["badge"], font=badge_f)
    d.text((x1 - 8 - bw, y0 + 6), hero["badge"], font=badge_f, fill=RED)
    head_w = (x1 - x0 - 16) - (bw + 14)
    lines = wrap(hero["head"], F(13, True), head_w, d)[:2]
    y = y0 + 7
    for ln in lines:
        d.text((x0 + 8, y), ln, font=F(13, True), fill=INK)
        y += 16
    y += 3
    d.text((x0 + 8, y), hero["region"], font=F(9, True),
           fill=REGION_COLOR[hero["region"]])
    y += 13
    d.text((x0 + 8, y), "WHY IT MATTERS", font=F(8, True), fill=RED)
    y += 10
    for ln in wrap(hero["why"], F(8), 460, d)[:2]:
        d.text((x0 + 8, y), ln, font=F(8), fill=MUTED)
        y += 10
    letter_chip(d, x1 - 24, y1 - 22, hero["letter"], RED)


def hero_scene_panel(d, box, hero):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=CARD_BG, outline=LINE, width=1)
    gx0, gy0, gx1, gy1 = x0 + 1, y0 + 1, x1 - 1, y0 + 85
    draw_scene(d, (gx0, gy0, gx1, gy1))
    # Solid light panel under the text zone: the Earth ellipse in
    # draw_scene spills below the scene rect, so clip it here — no scene
    # element may enter the headline + WHY area. Redraw the card outline
    # (the spill also ate the side borders in the text zone).
    d.rectangle([x0 + 1, gy1, x1 - 1, y1 - 1], fill=CARD_BG)
    d.rectangle(box, outline=LINE, width=1)
    bf = F(12, True)
    bw = d.textlength(hero["badge"], font=bf)
    d.rectangle([gx1 - bw - 16, gy0 + 6, gx1 - 6, gy0 + 24], fill=GOLD)
    d.text((gx1 - bw - 11, gy0 + 8), hero["badge"], font=bf, fill=(255, 255, 255))
    letter_chip(d, gx1 - 24, gy1 - 22, hero["letter"], RED)
    y = gy1 + 6
    for ln in wrap(hero["head"], F(13, True), x1 - x0 - 16, d)[:2]:
        d.text((x0 + 8, y), ln, font=F(13, True), fill=INK)
        y += 16
    y += 3
    d.text((x0 + 8, y), hero["region"], font=F(9, True),
           fill=REGION_COLOR[hero["region"]])
    y += 13
    d.text((x0 + 8, y), "WHY IT MATTERS", font=F(8, True), fill=RED)
    y += 10
    for ln in wrap(hero["why"], F(9), x1 - x0 - 16, d)[:2]:
        d.text((x0 + 8, y), ln, font=F(9), fill=MUTED)
        y += 11


def grid_card(d, x, y, w, h, item):
    head, region, badge, letter = item
    color = REGION_COLOR[region]
    d.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=LINE, width=1)
    d.rectangle([x + 1, y + 1, x + w - 1, y + 15], fill=color)
    d.text((x + 5, y + 3), badge, font=F(10, True), fill=(255, 255, 255))
    letter_chip(d, x + w - 19, y + 2, letter, color, size=13)
    lines = wrap(head, F(8, True), w - 8, d)
    yy = y + 17
    for ln in lines[:2]:
        d.text((x + 4, yy), ln, font=F(8, True), fill=INK)
        yy += 10
    d.text((x + 4, y + h - 10), region, font=F(7, True), fill=color)
    return len(lines)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.text((8, 4), "THE WORLD IN ONE PAGE", font=F(22, True), fill=INK)
    r = "50 STORIES  \u2022  10 REGIONS"
    d.text((W - 8 - d.textlength(r, font=F(11, True)), 10), r,
           font=F(11, True), fill=MUTED)
    d.rectangle([8, 30, W - 8, 46], fill=RED)
    d.text((14, 33), "DATE CHECK:  WEDNESDAY 25 NOVEMBER 2026",
           font=F(12, True), fill=(255, 255, 255))
    d.text((W - 8 - d.textlength("TRUMP TARIFFS  \u2022  AI CHIP SELLOFF  \u2022  SHENZHOU-24",
                                  font=F(10, True)), 35),
           "TRUMP TARIFFS  \u2022  AI CHIP SELLOFF  \u2022  SHENZHOU-24",
           font=F(10, True), fill=(255, 255, 255))
    hero_scene_panel(d, (8, 48, 496, 232), HERO3)
    hero_card(d, (504, 48, 1016, 138), HEROES[0])
    hero_card(d, (504, 142, 1016, 232), HEROES[1])
    d.text((8, 235), "ALSO \u2014 47 MORE STORIES", font=F(10, True), fill=RED)
    leg = "C CONFIRMED  \u2022  R REPORTED  \u2022  CL CLAIM"
    d.text((W - 8 - d.textlength(leg, font=F(8)), 237), leg,
           font=F(8), fill=MUTED)
    clipped = 0
    for i, item in enumerate(GRID):
        cx = 8 + (i % 7) * (140 + 4)
        cy = 246 + (i // 7) * (50 + 4)
        clipped += (grid_card(d, cx, cy, 140, 50, item) > 2)
    d.text((8, 626), "Sources: Reuters  \u2022  AP  \u2022  BBC  \u2022  CNN  \u2022  "
           "Xinhua  \u2022  Korea Exchange  \u2022  pm.gov.au",
           font=F(7), fill=MUTED)
    img.save("entry.png", optimize=True)
    regions = {h["region"] for h in HEROES} | {HERO3["region"]} | \
              {g[1] for g in GRID}
    all_text = " ".join([h["head"] + h["why"] for h in HEROES] +
                        [HERO3["head"] + HERO3["why"]] +
                        [g[0] for g in GRID])
    print("stories=%d regions=%d clipped=%d" % (3 + len(GRID), len(regions), clipped))
    print("regions:", sorted(regions))
    print("186/161 present:", ("186" in all_text or "161" in all_text))
    print("date check: Wednesday 25 November 2026")
    assert 3 + len(GRID) == 50 and len(regions) == 10 and clipped == 0
    assert "186" not in all_text and "161" not in all_text
    import os
    print("entry.png bytes:", os.path.getsize("entry.png"))


if __name__ == "__main__":
    main()
