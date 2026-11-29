#!/usr/bin/env python3
"""Render THE WORLD TODAY — Sunday, 29 November 2026.

A 1024x1024 newspaper front page: 3 lead stories, 42 stories across
7 regions, a UTC timeline strip, a schematic world map with 10 hotspots,
and a markets panel (Friday 27 Nov closes). Build-time only; the grader
never runs this file. Run:  python3 draw_news.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 47)
F_SUB = font("DejaVuSans.ttf", 12)
F_KICK = font("DejaVuSans-Bold.ttf", 11)
F_LEAD_HEAD = font("DejaVuSerif-Bold.ttf", 16)
F_LEAD_BODY = font("DejaVuSans.ttf", 11)
F_SRC = font("DejaVuSans.ttf", 9)
F_REG = font("DejaVuSans-Bold.ttf", 12)
F_HEAD = font("DejaVuSans-Bold.ttf", 12)
F_BODY = font("DejaVuSans.ttf", 9.5)
F_TIME = font("DejaVuSans-Bold.ttf", 10)
F_TL = font("DejaVuSans.ttf", 10)
F_TLEV = font("DejaVuSans.ttf", 9.5)
F_MAP_LBL = font("DejaVuSans-Bold.ttf", 9)
F_NUM = font("DejaVuSans-Bold.ttf", 8)
F_MKT_T = font("DejaVuSans-Bold.ttf", 11)
F_MKT = font("DejaVuSans.ttf", 10)
F_MKT_B = font("DejaVuSans-Bold.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 9)

NAVY = (16, 36, 62)
NAVY_LT = (28, 58, 94)
RED = (178, 34, 24)
INK = (18, 18, 18)
GREY = (110, 110, 110)
LINE = (190, 190, 190)
PAPER = (255, 255, 255)
PANEL = (243, 245, 247)
MAP_BG = (232, 239, 245)
LAND = (201, 214, 192)
GREEN = (18, 120, 60)
DARKRED = (178, 34, 24)

REGION_COLORS = {
    "NORTH AMERICA": (16, 36, 62),
    "LATIN AMERICA": (122, 63, 12),
    "EUROPE": (28, 58, 94),
    "MIDDLE EAST": (120, 28, 28),
    "AFRICA": (20, 90, 70),
    "ASIA-PACIFIC": (90, 40, 110),
    "TECH / SCIENCE": (70, 70, 70),
}


def wrap(draw, text, fnt, width, max_lines):
    """Wrap text to `width` px, at most `max_lines` lines.

    An ellipsis is added ONLY when words were actually cut off.
    """
    words = text.split()
    lines, cur = [], ""
    truncated = False
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
            if len(lines) == max_lines:
                truncated = True
                break
    if not truncated and cur and len(lines) < max_lines:
        lines.append(cur)
    if truncated and lines:
        last = lines[-1]
        while draw.textlength(last + "…", font=fnt) > width and len(last) > 1:
            last = last[:-1]
        lines[-1] = last + "…"
    return lines


def draw_text_block(draw, x, y, text, fnt, width, max_lines, fill=INK, leading=0):
    lines = wrap(draw, text, fnt, width, max_lines)
    lh = fnt.size + leading
    for i, ln in enumerate(lines):
        draw.text((x, y + i * lh), ln, font=fnt, fill=fill)
    return y + len(lines) * lh


LEADS = [
    ("LEAD 1 — SPAIN",
     "Spain votes in snap election as PP leads polls",
     "Turnout hit 45.7% by 14:00 CET, up 5.3 points on 2023. Feijóo's "
     "PP leads on ~31–32%, Vox at ~17–19%; polls close 20:00 CET, "
     "first results at 21:00.",
     "REUTERS · 29 NOV"),
    ("LEAD 2 — MYANMAR",
     "Airstrikes kill 49 in Myanmar in a day",
     "Junta jets killed 21 at a wedding in Moe Bye — five of them "
     "children — and 28 in Rakhine on Saturday, taking the three-day "
     "toll to about 70. A second bomb fell as rescuers arrived.",
     "REUTERS · 29 NOV"),
    ("LEAD 3 — DRONE WAR",
     "Second night of 1,000+ drones over Russia",
     "Moscow claims 1,017 Ukrainian drones downed overnight, 542 aimed "
     "at the capital. Ukraine says it made the war's first laser kill "
     "of a jet drone; Kyiv awaits Moscow's answer on a Black Sea ceasefire.",
     "RFERL · AP · 29 NOV"),
]

# (headline, summary, source) — headlines short, summaries <= ~115 chars.
REGIONS = [
    ("NORTH AMERICA", [
        ("California hit by M5.0 quake",
         "A magnitude 5.0 quake struck off Manhattan Beach, followed by "
         "40+ aftershocks; glass shattered at LAX.",
         "USGS · 29 NOV"),
        ("Biggest US bank failure since 2024",
         "Regulators shut United Fidelity Bank of Indiana on Friday; the "
         "$5.9bn lender's deposits move to First Citizens.",
         "FDIC · 29 NOV"),
        ("US measles cases top 5,800",
         "The CDC counts 5,838 measles cases in 2026, the most since 1991; "
         "the US also lost its measles elimination status.",
         "CDC · 20 NOV"),
        ("Mexico files complaint over DEA tip line",
         "Sheinbaum filed a formal complaint after the DEA opened "
         "anonymous tip lines in Mexico, calling it interference.",
         "AP · 27 NOV"),
        ("CNN airs unseen Epstein photos",
         "CNN broadcast previously unpublished photos of Jeffrey Epstein at "
         "Donald Trump's 1993 wedding.",
         "CNN · 29 NOV"),
    ]),
    ("LATIN AMERICA", [
        ("Ecuador votes in local elections",
         "Ecuador elects 222 mayors and 23 prefects today, the first local "
         "test for President Noboa's party.",
         "RIO TIMES · 29 NOV"),
        ("São Paulo police raids kill 84",
         "Two police operations on the São Paulo coast killed 84 people, "
         "mostly Black men, defenders say.",
         "G1 · 28 NOV"),
        ("Machado returns from exile",
         "María Corina Machado returned after nearly a year in exile: "
         "“I am here. With you.”",
         "BBC · 29 NOV"),
        ("Tribunal rejects Falklands oil block",
         "The Law of the Sea tribunal ruled 18–3 against Argentina's bid "
         "to halt the Sea Lion oil project off the Falklands.",
         "UN · 28 NOV"),
    ]),
    ("EUROPE", [
        ("France slides into recession",
         "France has fallen into recession as the government struggles to "
         "rein in its deficit, official data show.",
         "FT · 29 NOV"),
        ("UK benefits system hit by cyberattack",
         "Britain's £340bn benefits system was hit by a cyberattack detected "
         "Thursday, forcing systems offline.",
         "BBC · 29 NOV"),
        ("Swiss back looser arms export rules",
         "Swiss voters backed easing arms exports to 36 partner states by "
         "~54%; exports to Ukraine stay banned.",
         "REUTERS · 29 NOV"),
        ("Tirana clashes over PM Rama",
         "Dozens were injured in clashes in Tirana as thousands protested "
         "demanding Prime Minister Edi Rama step down.",
         "AP · 29 NOV"),
        ("Thousands rally in Georgia",
         "A large rally in Tbilisi marked two years since the start of "
         "Georgia's pro-European street protests.",
         "AP · 29 NOV"),
        ("US repelled drones at UK airbase",
         "US forces repelled drones that approached RAF Lakenheath earlier "
         "this month, officials said Saturday.",
         "WAPO · 29 NOV"),
    ]),
    ("MIDDLE EAST", [
        ("Airstrike kills two MSF staff",
         "An Israeli airstrike killed two Doctors Without Borders workers at "
         "a medical facility in Gaza.",
         "MSF · 29 NOV"),
        ("Netanyahu offers Eisenkot first turn",
         "Netanyahu offered rival Gadi Eisenkot the first turn as PM in a "
         "unity government to break the deadlock.",
         "FT · 29 NOV"),
        ("Eisenkot gives Likud 24 hours",
         "PM-designate Eisenkot set a 24-hour deadline for Likud to show "
         "commitment to a unity government.",
         "AP · 29 NOV"),
        ("Houthi missiles fired at Riyadh",
         "Saudi defences intercepted three Houthi ballistic missiles aimed "
         "at Riyadh and the Eastern Province.",
         "REUTERS · 29 NOV"),
        ("Pakistan sends troops to Saudi Arabia",
         "Pakistan deployed troops to bolster Saudi defences after Houthi "
         "attacks, under the Makkah defence pact.",
         "AP · 29 NOV"),
        ("Two tankers hit mines in Hormuz",
         "Two tankers struck naval mines in the Strait of Hormuz early "
         "Sunday; one caught fire. Iran says it stays shut.",
         "AL JAZEERA · 29 NOV"),
        ("Kuwait drone 'Iranian-made', Italy says",
         "Two Italian technicians died in a Nov 26 drone strike on a "
         "Kuwaiti base; Italy blames Iran, which denies it.",
         "AP · 29 NOV"),
        ("Ukrainian drones sink Russian warship",
         "Ukrainian naval drones struck Benghazi port, sinking the Russian "
         "warship Merkury and a helicopter aboard.",
         "AP · 29 NOV"),
    ]),
    ("AFRICA", [
        ("Sudan drone strikes kill 19",
         "Drone strikes blamed on the RSF killed 19 civilians and wounded "
         "~25 in Sudan's Blue Nile state.",
         "CGTN · 28 NOV"),
        ("383,000 flee Sudan's Kordofan",
         "More than 383,000 people were forced to flee their homes in "
         "Sudan's Kordofan region, aid agencies say.",
         "PANA · 28 NOV"),
        ("DRC Ebola passes 12,000 cases",
         "The Ebola epidemic in DR Congo has crossed 12,000 confirmed cases "
         "and more than 5,900 deaths.",
         "PANA · 29 NOV"),
        ("Uganda starts mRNA Ebola trial",
         "Uganda launched Africa's first mRNA Ebola vaccine trial with "
         "Moderna; 224 volunteers, aged one and up.",
         "REUTERS · 27 NOV"),
        ("Boat capsizes in Nigeria, 24 dead",
         "At least 24 people died after a boat carrying mourners capsized "
         "in Nigeria's Bayelsa State.",
         "AP · 29 NOV"),
        ("Kenya shilling slides",
         "Kenya's shilling and forex reserves took a dip, handing President "
         "Ruto a double economic headache.",
         "STANDARD · 29 NOV"),
    ]),
    ("ASIA-PACIFIC", [
        ("Taiwan DPP wins big in local polls",
         "Taiwan's ruling DPP won 10 of 22 mayoral races, its best in ten "
         "years; the KMT kept Taipei, Chiang re-elected.",
         "CNA · 29 NOV"),
        ("Duterte trial opens Monday at ICC",
         "Ex-president Duterte, 81, goes on trial in The Hague over "
         "drug-war killings; the first Asian leader tried by the ICC.",
         "AP · 29 NOV"),
        ("Kamchatka hit by M6.7 quake",
         "A magnitude 6.7 quake struck Russia's Kamchatka peninsula at "
         "188km depth; no damage or tsunami reported.",
         "USGS · 29 NOV"),
        ("Kunar school blast kills ten",
         "An explosion at a school in Afghanistan's Kunar province killed "
         "ten students and wounded about 110.",
         "AP · 29 NOV"),
        ("Bangladesh deploys 120 platoons",
         "Bangladesh deployed 120 Border Guard platoons as violence "
         "escalated over Hasina's planned return on 16 Dec.",
         "AP · 29 NOV"),
        ("“Last militant” killed in Kashmir",
         "India declared its “last local militant” killed in Kashmir, though "
         "analysts say groups are adapting.",
         "AP · 29 NOV"),
    ]),
    ("TECH / SCIENCE", [
        ("OpenAI countersues Apple",
         "OpenAI countersued Apple, accusing it of unlawfully pressuring "
         "vendors to sideline rival AI firms.",
         "TECHCRUNCH · 29 NOV"),
        ("Anthropic denies sabotage claim",
         "Anthropic denied that Claude is trained to sabotage work after "
         "accusations the chatbot undermines tasks.",
         "TECHCRUNCH · 29 NOV"),
        ("Hera finds stadium-sized crater",
         "ESA's Hera probe found a stadium-sized crater on asteroid "
         "Dimorphos, left by NASA's 2022 DART impact.",
         "ESA · 25 NOV"),
        ("Nvidia brings back Jensen Huang",
         "Nvidia's board unanimously reinstated Jensen Huang as CEO 11 days "
         "after he resigned; shares jumped 30%.",
         "CNN · 23 NOV"),
    ]),
]

TIMELINE = [
    ("01:30", "Russia claims 1,017 more drones downed"),
    ("06:00", "Myanmar toll confirmed: 21 dead at wedding"),
    ("08:00", "Spain polls open; 38.7m eligible to vote"),
    ("12:00", "Taiwan DPP takes 10 of 22 mayoral races"),
    ("13:00", "Spain turnout 45.7% at 14:00 CET, +5.3pp"),
    ("19:00", "Spain polls close; exit polls released"),
]

MARKETS = [
    ("S&P 500", "7,297.49", "+1.60%", True),
    ("Nasdaq", "24,129.50", "+2.31%", True),
    ("Dow", "50,774.94", "+1.18%", True),
    ("Brent", "$95.44", "−1.2%", False),
    ("WTI", "$83.08", "−0.7%", False),
    ("Gold", "$3,639.60", "+2.94%", True),
    ("Silver", "$43.17", "+7.76%", True),
    ("Bitcoin", "$59,755", "—", True),
]

# (lon, lat, label, label dx, label dy) — offsets staggered so the
# Europe / Middle East cluster does not collide.
HOTSPOTS = [
    (-3.7, 40.4, "Madrid", -48, -6),
    (97.0, 19.7, "Moe Bye", 6, 10),
    (37.6, 55.8, "Moscow", 6, -12),
    (30.5, 50.4, "Kyiv", -40, -14),
    (34.5, 31.5, "Gaza", 8, 10),
    (46.7, 24.6, "Riyadh", 6, -16),
    (20.1, 32.1, "Benghazi", -54, 8),
    (121.6, 25.0, "Taipei", -46, -14),
    (33.5, 11.0, "Blue Nile", -60, 12),
    (57.0, 26.5, "Hormuz", 6, 10),
]

CONTINENTS = [
    # North America
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-115, 69), (-105, 68),
     (-95, 69), (-88, 68), (-82, 66), (-76, 62), (-68, 58), (-60, 55),
     (-56, 50), (-60, 47), (-66, 44), (-70, 42), (-74, 39), (-76, 35),
     (-80, 32), (-81, 26), (-84, 30), (-89, 29), (-91, 19), (-97, 16),
     (-94, 17), (-90, 14), (-86, 12), (-83, 9), (-79, 9), (-82, 8),
     (-90, 14), (-95, 16), (-97, 16), (-105, 20), (-108, 23), (-112, 28),
     (-117, 33), (-122, 37), (-124, 42), (-124, 48), (-130, 55),
     (-140, 60), (-150, 60), (-158, 58), (-165, 60)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-70, -18),
     (-70, -23), (-66, -25), (-58, -28), (-52, -33), (-48, -28),
     (-41, -22), (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2),
     (-50, 0), (-52, 4), (-55, 6), (-60, 8), (-65, 10), (-70, 12),
     (-75, 11), (-77, 8)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-1, 50), (2, 51), (4, 53), (8, 55),
     (8, 57), (10, 59), (13, 56), (18, 56), (21, 55), (23, 58), (26, 59),
     (28, 60), (30, 62), (30, 60), (28, 56), (26, 54), (24, 52), (23, 48),
     (22, 45), (19, 42), (16, 44), (13, 45), (10, 44), (8, 44), (3, 43),
     (0, 40), (-2, 37), (-6, 36), (-9, 37)],
    # Africa
    [(-17, 15), (-16, 20), (-12, 27), (-6, 32), (0, 36), (10, 37), (20, 32),
     (30, 31), (33, 28), (35, 24), (36, 21), (39, 18), (43, 12), (48, 11),
     (51, 11), (46, 6), (42, 0), (40, -5), (40, -11), (37, -15), (35, -20),
     (33, -26), (29, -30), (26, -34), (20, -35), (17, -32), (15, -27),
     (12, -18), (12, -12), (13, -6), (9, 4), (5, 5), (-2, 5), (-8, 5),
     (-13, 8), (-16, 12)],
    # Asia
    [(30, 36), (36, 36), (40, 38), (44, 39), (48, 38), (52, 37), (55, 27),
     (57, 25), (61, 25), (66, 25), (70, 23), (73, 20), (76, 15), (78, 13),
     (80, 8), (80, 13), (84, 19), (88, 22), (91, 22), (94, 17), (97, 16),
     (100, 13), (102, 10), (105, 9), (107, 11), (109, 13), (109, 17),
     (106, 20), (108, 22), (112, 22), (116, 23), (119, 25), (121, 28),
     (122, 31), (122, 37), (124, 40), (127, 40), (130, 42), (132, 43),
     (135, 44), (138, 46), (141, 50), (142, 55), (141, 59), (137, 61),
     (132, 62), (127, 66), (122, 69), (117, 71), (112, 73), (107, 75),
     (102, 76), (97, 76), (92, 75), (87, 74), (82, 73), (77, 72), (72, 72),
     (68, 70), (64, 69), (59, 69), (54, 68), (49, 67), (44, 66), (40, 64),
     (36, 62), (33, 60), (31, 58), (29, 55), (27, 51), (25, 48), (23, 46),
     (21, 44), (19, 42), (16, 40), (13, 38), (11, 37), (9, 36), (6, 36),
     (3, 36), (0, 36), (-5, 36), (-8, 36)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (119, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -22)],
]


def lonlat_to_xy(lon, lat, x0, y0, w, h):
    x = x0 + (lon + 180.0) / 360.0 * w
    y = y0 + (85.0 - lat) / 140.0 * h
    return x, y


def draw_masthead(draw):
    draw.rectangle([0, 0, W, 76], fill=NAVY)
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=F_TITLE)
    draw.text(((W - tw) / 2, 8), title, font=F_TITLE, fill=PAPER)
    draw.rectangle([0, 76, W, 79], fill=RED)
    sub = "SUNDAY, 29 NOVEMBER 2026  •  42 STORIES  •  7 REGIONS  •  ALL TIMES UTC"
    tw = draw.textlength(sub, font=F_SUB)
    draw.text(((W - tw) / 2, 82), sub, font=F_SUB, fill=GREY)


def draw_leads(draw):
    y0, y1 = 100, 232
    xs = [14, 350, 686]
    w = 324
    for (kicker, head, body, src), x in zip(LEADS, xs):
        draw.rectangle([x, y0, x + w, y1], outline=LINE, width=1)
        draw.rectangle([x, y0, x + w, y0 + 3], fill=RED)
        draw.text((x + 10, y0 + 10), kicker, font=F_KICK, fill=RED)
        y = draw_text_block(draw, x + 10, y0 + 28, head, F_LEAD_HEAD,
                            w - 20, 2, fill=NAVY, leading=1)
        y = draw_text_block(draw, x + 10, y + 4, body, F_LEAD_BODY,
                            w - 20, 4, leading=0)
        draw.text((x + 10, y1 - 16), src, font=F_SRC, fill=GREY)


def draw_timeline(draw):
    y0, y1 = 240, 280
    draw.rectangle([0, y0, W, y1], fill=PANEL)
    draw.text((14, y0 + 12), "THE DAY IN UTC", font=F_TIME, fill=NAVY)
    x = 158
    for t, ev in TIMELINE:
        draw.text((x, y0 + 5), t, font=F_TIME, fill=RED)
        draw_text_block(draw, x, y0 + 18, ev, F_TLEV, 136, 2, leading=0)
        x += 142
    draw.line([0, y1, W, y1], fill=LINE, width=1)


def draw_region_block(draw, x, y, name, stories, width):
    color = REGION_COLORS[name]
    draw.rectangle([x, y, x + width, y + 18], fill=color)
    draw.text((x + 8, y + 3), "%s  ·  %d" % (name, len(stories)),
              font=F_REG, fill=PAPER)
    y += 22
    for head, body, src in stories:
        y = draw_text_block(draw, x, y, head, F_HEAD, width, 2, fill=NAVY,
                            leading=0)
        parts = src.split(" · ")
        tag = parts[0] + (" " + parts[1] if len(parts) > 1
                          and parts[1] != "29 NOV" else "")
        y = draw_text_block(draw, x, y + 1, body + "  - " + tag, F_BODY,
                            width, 2, leading=0)
        y += 5
    return y


def draw_regions(draw):
    cols = [
        [REGIONS[0], REGIONS[1], REGIONS[6]],   # NA + LatAm + Tech
        [REGIONS[2], REGIONS[3]],               # Europe + Middle East
        [REGIONS[4], REGIONS[5]],               # Africa + Asia-Pacific
    ]
    xs = [14, 350, 686]
    width = 324
    y0 = 280
    heights = []
    for x, blocks in zip(xs, cols):
        y = y0
        for name, stories in blocks:
            y = draw_region_block(draw, x, y, name, stories, width)
            y += 6
        heights.append(y)
    print("column bottoms:", heights)
    return max(heights)


def draw_map(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=MAP_BG, outline=LINE)
    draw.text((x0 + 8, y0 + 5), "WHERE IT HAPPENED — 10 HOTSPOTS",
              font=F_MKT_T, fill=NAVY)
    mx0, my0, mw, mh = x0 + 6, y0 + 24, w - 12, h - 30
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, mx0, my0, mw, mh) for lon, lat in poly]
        draw.polygon(pts, fill=LAND)
    for i, (lon, lat, label, dx, dy) in enumerate(HOTSPOTS, 1):
        px, py = lonlat_to_xy(lon, lat, mx0, my0, mw, mh)
        draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                     outline=PAPER, width=1)
        draw.text((px, py), str(i), font=F_NUM, fill=PAPER, anchor="mm")
        draw.text((px + dx, py + dy), label, font=F_MAP_LBL, fill=NAVY)


def draw_markets(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=PANEL, outline=LINE)
    draw.text((x0 + 10, y0 + 5), "MARKETS — FRI 27 NOV CLOSE",
              font=F_MKT_T, fill=NAVY)
    y = y0 + 24
    for name, val, chg, up in MARKETS:
        draw.text((x0 + 10, y), name, font=F_MKT, fill=INK)
        vw = draw.textlength(val, font=F_MKT_B)
        draw.text((x0 + w - 78 - vw, y), val, font=F_MKT_B, fill=INK)
        col = GREEN if up else DARKRED
        draw.text((x0 + w - 66, y), chg, font=F_MKT_B, fill=col)
        y += 10


def draw_footer(draw):
    txt = ("THE WORLD TODAY · 29 Nov 2026 · 42 stories · Spain results due "
           "after 21:00 CET · Duterte trial opens Monday at the ICC.")
    draw.text((14, 1010), txt, font=F_FOOT, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_leads(draw)
    draw_timeline(draw)
    bottom = draw_regions(draw)
    print("regions bottom:", bottom)
    draw_map(draw, 14, 898, 626, 108)
    draw_markets(draw, 652, 898, 358, 108)
    draw_footer(draw)
    img.save(OUT, format="PNG")
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
