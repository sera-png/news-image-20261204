#!/usr/bin/env python3
"""Draw news-image v2: 24 dated stories of Friday 4 December 2026.

Layout (1024x1024, deterministic PIL render, no network, no randomness):
  masthead (navy) -> date-check strip -> schematic world map with
  numbered story dots -> 24 stories in 3 columns x 8 rows -> sources footer.
All facts were verified against reports published on 4 December 2026
(AP, Reuters, BBC, WMO, Jagran Josh, Euronews, stock exchange wires).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 247)
INK = (26, 26, 26)
NAVY = (18, 42, 84)
GOLD = (201, 162, 39)
GREY = (110, 108, 100)
RULE = (214, 210, 196)
SEA = (232, 238, 242)
LAND = (216, 213, 204)
LAND_EDGE = (178, 172, 158)

F_DIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(F_DIR + name, size)

F_TITLE = font("DejaVuSans-Bold.ttf", 46)
F_SUB = font("DejaVuSans-Bold.ttf", 17)
F_CHECK = font("DejaVuSans-Bold.ttf", 16)
F_CHECK2 = font("DejaVuSans.ttf", 15)
F_MAPCAP = font("DejaVuSans-Bold.ttf", 12)
F_TAG = font("DejaVuSans-Bold.ttf", 11)
F_HEAD = font("DejaVuSans-Bold.ttf", 15)
F_BODY = font("DejaVuSans.ttf", 12)
F_NUM = font("DejaVuSans-Bold.ttf", 12)
F_DOT = font("DejaVuSans-Bold.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 11)
F_LBL = font("DejaVuSans-Bold.ttf", 10)

# (tag, colour, headline, detail, map dot lon/lat or None)
STORIES = [
    ("VENEZUELA", (16, 110, 140), "González returns home after two years in exile",
     "Exiled opposition leader lands in Caracas; crowds chant 'elections now'.",
     (-66.9, 10.5)),
    ("MIDDLE EAST", (43, 94, 167), "Iran takes US blockade to the UN",
     "Tehran asks the UN to press Washington to lift its naval blockade of Iranian oil ports.",
     (56.5, 26.5)),
    ("INDIA", (14, 122, 107), "India passes women's reservation bills",
     "Parliament clears the women's reservation and delimitation bills; Rajya Sabha 177–65.",
     (77.2, 28.6)),
    ("TECHNOLOGY", (106, 63, 181), "Nvidia chief grilled in US Senate",
     "Huang faces senators over China chip rules; says AI chips were likely smuggled into China.",
     (-77.0, 38.9)),
    ("GERMANY", (31, 58, 95), "Berlin summons Russian envoy",
     "Berlin protests a drone strike on its Kyiv embassy and pledges more IRIS-T missiles.",
     (13.4, 52.5)),
    ("UKRAINE", (176, 58, 46), "Russian strike hits Kyiv mall; four killed",
     "A strike on a shopping mall kills four; Moscow claims it downed over 900 Ukrainian drones.",
     (30.5, 50.4)),
    ("EUROPE", (43, 94, 167), "EU cuts asylum relocation pledges",
     "States agree a pool of 30,000 relocations or €600m for 2027, below the Commission's plan.",
     None),
    ("SERBIA", (155, 89, 30), "Ruling party boycotts presidential vote",
     "Vučić's party pulls out of the 27 December race, clearing the way for the Student List.",
     None),
    ("ASIA", (14, 122, 107), "Kim ends state visit to China",
     "Kim Jong Un concludes his visit after talks with Xi Jinping on bilateral cooperation.",
     (116.4, 39.9)),
    ("THE HAGUE", (106, 63, 181), "Ressa testifies at Duterte trial",
     "Nobel laureate Maria Ressa testifies on days 3–4 of the ex-president's ICC trial.",
     (4.3, 52.1)),
    ("USA", (31, 58, 95), "Trump signs energy and jobs act",
     "Trump signs the Affordability and Jobs Act, speeding energy and infrastructure permitting.",
     None),
    ("USA", (31, 58, 95), "Democrats flip House seat by 317 votes",
     "Jake Johnson wins Minnesota's 1st in a recount, taking Democrats to 260 House seats.",
     None),
    ("ENERGY", (155, 89, 30), "Oil prices fall on oversupply",
     "Brent falls $2.39 to $92.94, WTI $2.63 to $84.36, as record US output outweighs Gulf risks.",
     None),
    ("CLIMATE", (214, 110, 0), "Record El Niño to peak in Dec–Jan",
     "The WMO calls the 2026–27 El Niño the strongest since 1950; November first passed 2°C.",
     None),
    ("AFRICA", (46, 125, 50), "UAE quits Sudan peace group",
     "The UAE quits the international Quad on Sudan over differences on how to reach peace.",
     None),
    ("AFRICA", (46, 125, 50), "UN seeks $2.8bn for Horn of Africa",
     "The UN appeals for $2.8bn to tackle famine risk and malnutrition across the Horn of Africa.",
     (38.7, 9.0)),
    ("TURKEY", (176, 58, 46), "Magnitude 5.5 quake hits central Turkey",
     "A magnitude 5.5 earthquake strikes Çorum province, Turkey's disaster agency reports.",
     (32.9, 39.9)),
    ("SPORT", (16, 110, 140), "Newcastle beat Man Utd 2–1",
     "Harvey Barnes scores twice as Newcastle deepen Manchester United's relegation worries.",
     (-1.6, 55.0)),
    ("SPORT", (16, 110, 140), "Gukesh draws game 7 in Geneva",
     "World champion D Gukesh draws with Javokhir Sindarov at the World Chess Championship.",
     None),
    ("SCIENCE", (106, 63, 181), "Gaia maps the Milky Way in detail",
     "Europe's Gaia telescope produces its most detailed map yet of the Milky Way.",
     None),
    ("CANADA", (176, 58, 46), "Canada contains federal cyberattack",
     "Ottawa contains an attack on 125,000 documents and warns of AI-enabled security threats.",
     None),
    ("SOUTH AMERICA", (14, 122, 107), "Brazil economy shrinks, first in five years",
     "Brazil records its first quarterly economic contraction in five years.",
     (-47.9, -15.8)),
    ("TECHNOLOGY", (106, 63, 181), "Tech giants urge encryption upgrade",
     "OpenAI, Google, Microsoft and Apple jointly urge faster encryption upgrades against AI risks.",
     None),
    ("OCEANIA", (155, 89, 30), "Australia's growth slows",
     "Australia's economy slows while New Zealand confronts mounting public debt.",
     (149.1, -35.3)),
]

def wrap(text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

# --- schematic continents (lon, lat) polygons, equirectangular ---
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-55, 47),
     (-70, 42), (-75, 35), (-80, 25), (-90, 20), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-158, 58), (-165, 60)],
    [(-58, 64), (-40, 70), (-30, 76), (-20, 70), (-25, 60), (-45, 60)],
    [(-80, 10), (-70, 12), (-60, 8), (-50, 0), (-40, -5), (-35, -8), (-40, -20),
     (-48, -28), (-58, -38), (-65, -45), (-70, -52), (-73, -40), (-72, -20), (-77, -12), (-80, -3)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (28, 70), (20, 70), (12, 65),
     (5, 60), (5, 58), (-2, 55), (-8, 52), (-10, 43), (-9, 37)],
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (37, 22), (43, 12), (48, 11),
     (51, 12), (44, 0), (40, -10), (35, -18), (32, -26), (28, -33), (20, -35),
     (15, -27), (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 15), (-17, 20),
     (-15, 27), (-10, 31)],
    [(30, 62), (40, 68), (50, 69), (60, 70), (70, 72), (80, 73), (90, 75), (100, 77),
     (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 66), (162, 60),
     (158, 52), (150, 60), (142, 55), (140, 45), (135, 43), (130, 35), (127, 35),
     (122, 30), (120, 25), (110, 20), (108, 12), (105, 9), (100, 8), (98, 15),
     (95, 16), (92, 21), (90, 22), (86, 20), (80, 15), (77, 8), (75, 12), (72, 20),
     (68, 23), (66, 25), (60, 25), (57, 26), (52, 26), (48, 29), (44, 29), (40, 31),
     (36, 36), (33, 36), (30, 41), (28, 45), (30, 50), (32, 55), (35, 60)],
    [(113, -22), (114, -30), (115, -33), (120, -34), (129, -32), (132, -32), (135, -35),
     (137, -35), (140, -38), (142, -39), (145, -38), (147, -39), (150, -37), (153, -32),
     (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 38), (141, 41), (143, 43),
     (145, 44), (142, 45), (140, 40), (138, 37), (135, 34)],
    [(44, -16), (47, -15), (50, -16), (50, -20), (47, -24), (44, -25), (43, -20)],
    [(167, -45), (170, -42), (174, -39), (176, -38), (174, -41), (170, -43)],
]
ISLANDS = [(100, -2), (110, -5), (118, -3), (128, -2), (95, 5), (105, -8), (140, -5)]

MAP_X0, MAP_X1, MAP_Y0, MAP_Y1 = 24, 1000, 126, 262
def project(lon, lat):
    x = MAP_X0 + (lon + 180.0) / 360.0 * (MAP_X1 - MAP_X0)
    y = MAP_Y0 + (75.0 - lat) / 130.0 * (MAP_Y1 - MAP_Y0)
    return (x, y)

def draw_map(d):
    d.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], fill=SEA)
    for poly in CONTINENTS:
        d.polygon([project(lon, lat) for lon, lat in poly], fill=LAND, outline=LAND_EDGE)
    for lon, lat in ISLANDS:
        x, y = project(lon, lat)
        d.ellipse([x - 4, y - 3, x + 4, y + 3], fill=LAND, outline=LAND_EDGE)
    labels = [("NORTH AMERICA", -100, 55), ("SOUTH AMERICA", -60, -25),
              ("EUROPE", 5, 68), ("AFRICA", 20, -5), ("ASIA", 90, 60),
              ("OCEANIA", 115, -42)]
    for text, lon, lat in labels:
        x, y = project(lon, lat)
        w = F_LBL.getlength(text)
        d.text((x - w / 2, y - 5), text, font=F_LBL, fill=(140, 136, 126))
    # numbered story dots
    for i, story in enumerate(STORIES, start=1):
        if story[4] is None:
            continue
        x, y = project(*story[4])
        r = 9
        d.ellipse([x - r, y - r, x + r, y + r], fill=NAVY, outline=(255, 255, 255), width=1)
        num = str(i)
        nw = F_DOT.getlength(num)
        d.text((x - nw / 2, y - 7), num, font=F_DOT, fill=(255, 255, 255))

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 96], fill=NAVY)
    title = "FRIDAY 4 DECEMBER 2026"
    tw = F_TITLE.getlength(title)
    d.text(((W - tw) / 2, 12), title, font=F_TITLE, fill=(255, 255, 255))
    sub = "T H E   W O R L D   I N   O N E   P A G E   —   2 4   S T O R I E S   ·   S I X   C O N T I N E N T S"
    sw = F_SUB.getlength(sub)
    d.text(((W - sw) / 2, 66), sub, font=F_SUB, fill=(212, 175, 55))
    d.rectangle([0, 96, W, 100], fill=GOLD)

    # date-check strip
    d.rectangle([0, 100, W, 124], fill=(238, 234, 220))
    check = "✓ DATE CHECK:  Friday 4 December 2026 — every story below happened or was first reported today."
    d.text((24, 106), check, font=F_CHECK, fill=NAVY)

    # map
    draw_map(d)
    cap = "WHERE TODAY HAPPENED — numbered dots match the stories below"
    cw = F_MAPCAP.getlength(cap)
    d.text(((W - cw) / 2, 266), cap, font=F_MAPCAP, fill=GREY)

    # stories grid: 3 columns x 8 rows
    col_x = [24, 344, 664]
    col_w = 312
    row_y0, row_h = 280, 88
    for idx, (tag, colour, headline, detail, _dot) in enumerate(STORIES):
        col, row = idx % 3, idx // 3
        x = col_x[col]
        y = row_y0 + row * row_h
        if row > 0:
            d.line([x, y - 3, x + col_w, y - 3], fill=RULE, width=1)
        # number circle + tag
        r = 10
        d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=NAVY)
        num = str(idx + 1)
        nw = F_NUM.getlength(num)
        d.text((x + r - nw / 2, y + 2), num, font=F_NUM, fill=(255, 255, 255))
        d.text((x + 26, y + 3), tag, font=F_TAG, fill=colour)
        # headline, max 2 lines (fail loudly rather than truncate silently)
        hlines = wrap(headline, F_HEAD, col_w)
        assert len(hlines) <= 2, headline
        hy = y + 20
        for line in hlines:
            d.text((x, hy), line, font=F_HEAD, fill=INK)
            hy += 17
        # detail, max 2 lines
        dlines = wrap(detail, F_BODY, col_w)
        assert len(dlines) <= 2, detail
        dy = hy + 1
        for line in dlines:
            d.text((x, dy), line, font=F_BODY, fill=(68, 66, 60))
            dy += 14

    # footer
    d.rectangle([0, 984, W, H], fill=(238, 234, 220))
    foot = "Sources: AP · Reuters · BBC · WMO · Euronews · Jagran Josh — compiled from reports published 4 December 2026"
    fw = F_FOOT.getlength(foot)
    d.text(((W - fw) / 2, 995), foot, font=F_FOOT, fill=GREY)

    img.save("entry.png", optimize=True)

if __name__ == "__main__":
    main()
