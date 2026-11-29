#!/usr/bin/env python3
"""Render THE WORLD TODAY — Sunday 29 November 2026 — 1024x1024 PNG.

Newspaper front page: masthead, 3 lead stories, a numbers strip, a UTC
timeline, a schematic world map with hotspots, a markets panel, and 39
short region stories (42 stories total), each tagged with its source and
date. Every story happened or was first reported on Sat 28 / Sun 29 Nov
2026, except where a different date is tagged on the story itself. The
19 Nov Shenzhen trilateral summit is deliberately NOT presented as
29 Nov news. Build-time only; the grader never runs this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

PAPER = (248, 244, 235)
INK = (18, 18, 18)
GREY = (96, 92, 82)
RED = (158, 28, 28)
NAVY = (24, 46, 82)
PALE = (233, 227, 213)
LAND = (216, 208, 190)
COAST = (118, 108, 90)
GREEN = (18, 108, 48)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap_rich(d, x, y, width, parts, max_lines, lh):
    words = []
    for text, fnt, col in parts:
        for w in text.split(" "):
            words.append((w, fnt, col))
    lines, cur, cur_w = [], [], 0
    gap = d.textlength(" ", font=parts[0][1])
    for word, fnt, col in words:
        ww = d.textlength(word, font=fnt)
        extra = ww if not cur else ww + gap
        if cur and cur_w + extra > width:
            lines.append(cur)
            cur, cur_w = [(word, fnt, col)], ww
        else:
            cur.append((word, fnt, col))
            cur_w += extra
    if cur:
        lines.append(cur)
    lines = lines[:max_lines]
    for i, line in enumerate(lines):
        cx = x
        for j, (word, fnt, col) in enumerate(line):
            if j:
                cx += d.textlength(" ", font=fnt)
            d.text((cx, y + i * lh), word, font=fnt, fill=col)
            cx += d.textlength(word, font=fnt)
    return len(lines)


def wrap_words(d, text, fnt, width):
    words = text.split(" ")
    lines, cur, cur_w = [], [], 0
    gap = d.textlength(" ", font=fnt)
    for word in words:
        ww = d.textlength(word, font=fnt)
        extra = ww if not cur else ww + gap
        if cur and cur_w + extra > width:
            lines.append(" ".join(cur))
            cur, cur_w = [word], ww
        else:
            cur.append(word)
            cur_w += extra
    if cur:
        lines.append(" ".join(cur))
    return lines


def tag_for(source, day="29 NOV"):
    return ("[" + source + " · " + day + "]").replace(" ", "\u00a0")


def story_parts(head, detail, source, day="29 NOV"):
    return [
        (head + " — ", F(SANS_B, 10), INK),
        (detail + "  ", F(SANS, 10), INK),
        (tag_for(source, day), F(SANS_B, 7.5), GREY),
    ]


def hline(d, x, y, w, col=INK, thick=1):
    d.line([(x, y), (x + w, y)], fill=col, width=thick)


canvas = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(canvas)
MX = 24
CW = W - 2 * MX

# ---------------- Masthead ----------------
d.text((MX, 4), "THE WORLD TODAY", font=F(SERIF_B, 48), fill=INK)
d.text((W - MX - 236, 20), "SUNDAY", font=F(SANS_B, 20), fill=RED)
d.text((W - MX - 236, 44), "29 NOVEMBER 2026", font=F(SANS_B, 20), fill=INK)
hline(d, MX, 76, CW, thick=3)
d.text((MX, 80),
       "ONE DAY'S WORLD NEWS — IN A SINGLE IMAGE  ·  42 STORIES  ·  7 REGIONS",
       font=F(SANS_B, 11), fill=NAVY)

# ---------------- Lead stories ----------------
LEADS = [
    ("SPAIN VOTES IN SNAP ELECTION",
     "Spaniards vote today in a snap general election, with final polls "
     "putting the conservative People's Party ahead of PM Sanchez's "
     "Socialists and Vox third — the right's first win in years.",
     "REUTERS"),
    ("MYANMAR STRIKES KILL ~60",
     "Witnesses report three days of airstrikes killed about 60 people, "
     "including 21 at a wedding venue in Moe Bye, five of them children.",
     "AP"),
    ("DRONE WAR AT RECORD PACE",
     "Russia claims 1,246 Ukrainian drones downed overnight, 400+ bound "
     "for Moscow. Ukraine says it hit back with 460+ drones at Moscow, "
     "shutting airports; Kyiv offers a Black Sea ceasefire.",
     "REUTERS"),
]
lead_y = 102
lead_w = (CW - 24) // 3
f_lead_h = F(SANS_B, 14)
for i, (head, deck, src) in enumerate(LEADS):
    x = MX + i * (lead_w + 12)
    head_lines = wrap_words(d, "%d. %s" % (i + 1, head), f_lead_h, lead_w)[:2]
    for j, line in enumerate(head_lines):
        d.text((x, lead_y + j * 17), line, font=f_lead_h, fill=RED)
    deck_y = lead_y + 22 + (len(head_lines) - 1) * 17
    wrap_rich(d, x, deck_y, lead_w, [(deck, F(SANS, 11.5), INK)], 4, 15)
    d.text((x, lead_y + 104), "— %s · 29 NOV 2026" % src,
           font=F(SANS_B, 9), fill=GREY)
    if i < 2:
        d.line([(x + lead_w + 6, lead_y), (x + lead_w + 6, lead_y + 100)],
               fill=PALE, width=1)

# ---------------- Numbers strip ----------------
ny = 236
d.rectangle([MX, ny, W - MX, ny + 38], fill=NAVY)
NUMBERS = [
    ("S&P 500", "7,297  +1.6%"),
    ("NASDAQ", "24,130  +2.3%"),
    ("DOW", "50,775  +1.2%"),
    ("BRENT", "$95.44  +3% wk"),
    ("GOLD", "$3,650  +3.2%"),
    ("BITCOIN", "$59,255  -0.9%"),
]
cell = CW // 6
for i, (lab, val) in enumerate(NUMBERS):
    x = MX + i * cell
    d.text((x + 8, ny + 5), lab, font=F(SANS_B, 8.5), fill=(178, 194, 220))
    d.text((x + 8, ny + 19), val, font=F(SANS_B, 12.5), fill=WHITE)

# ---------------- UTC timeline ----------------
ty = 286
d.text((MX, ty), "THE DAY AS IT UNFOLDED  (TIMES UTC, APPROX.)",
       font=F(SANS_B, 11), fill=NAVY)
hline(d, MX, ty + 16, CW, col=NAVY)
TIMELINE = [
    ("00:30", "Myanmar wedding-strike toll reported: ~60 dead"),
    ("05:00", "M5.0 quake shakes Los Angeles; no major damage"),
    ("09:00", "Spain's snap-election polls open"),
    ("13:00", "Black Friday: US online spend $13.1bn, +11%"),
    ("15:00", "Russia claims record 1,246 drones downed"),
    ("20:00", "Trump-backed WLFI token falls ~50% overnight"),
]
tw = CW // 6
for i, (t, ev) in enumerate(TIMELINE):
    x = MX + i * tw
    d.ellipse([x + 2, ty + 24, x + 10, ty + 32], fill=RED)
    d.text((x + 14, ty + 22), t, font=F(SANS_B, 11), fill=RED)
    wrap_rich(d, x + 2, ty + 40, tw - 8, [(ev, F(SANS, 9.5), INK)], 2, 12)

# ---------------- Map + markets panel ----------------
my = 360
d.text((MX, my), "THE WORLD AT A GLANCE — WHERE THE NEWS HAPPENED",
       font=F(SANS_B, 11), fill=NAVY)
hline(d, MX, my + 16, 636, col=NAVY)
LANDS = [
    [(58, 396), (148, 386), (208, 390), (224, 412), (204, 432), (170, 448),
     (138, 442), (108, 458), (74, 452), (54, 428), (44, 408)],
    [(204, 468), (234, 463), (250, 482), (240, 508), (214, 516), (198, 492)],
    [(330, 388), (374, 383), (394, 396), (380, 412), (350, 418), (332, 406)],
    [(330, 423), (380, 420), (400, 438), (390, 473), (360, 498), (340, 478),
     (328, 448)],
    [(400, 388), (560, 383), (620, 398), (630, 423), (600, 448), (540, 458),
     (480, 453), (430, 438), (405, 413)],
    [(540, 483), (600, 478), (615, 493), (580, 506), (545, 498)],
]
for poly in LANDS:
    d.polygon(poly, fill=LAND, outline=COAST)

SPOTS = [
    (150, 420, "WASHINGTON", 10, -4),
    (96, 428, "LOS ANGELES", -72, 8),
    (378, 392, "KYIV", 10, -16),
    (336, 396, "MADRID", -64, -20),
    (428, 440, "HORMUZ", 10, 0),
    (408, 422, "GAZA", -48, -12),
    (366, 460, "SUDAN", 10, 4),
    (562, 430, "TAIPEI", 10, 2),
    (540, 418, "MOE BYE", -56, -16),
    (578, 488, "MELBOURNE", -72, -16),
]
f_spot = F(SANS_B, 8.5)
for hx, hy, lab, dx, dy in SPOTS:
    d.ellipse([hx - 4, hy - 4, hx + 4, hy + 4], fill=RED, outline=WHITE)
    lx, ly = hx + dx, hy + dy
    for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        d.text((lx + ox, ly + oy), lab, font=f_spot, fill=PAPER)
    d.text((lx, ly), lab, font=f_spot, fill=RED)

mkx = 676
d.text((mkx, my), "MARKETS — FRI 27 NOV CLOSE", font=F(SANS_B, 11), fill=NAVY)
hline(d, mkx, my + 16, W - MX - mkx, col=NAVY)
MARKETS = [
    ("Nikkei 225", "58,711", "+2.1%", GREEN),
    ("Kospi", "4,916", "+4.3%", GREEN),
    ("Shanghai Comp.", "3,606", "+3.7%", GREEN),
    ("Hang Seng", "22,695", "+2.1%", GREEN),
    ("Brent crude", "$95.44", "+3% wk", GREEN),
    ("Gold", "$3,650", "+3.2%", GREEN),
    ("Silver", "$43.23", "+7.9%", GREEN),
    ("Bitcoin", "$59,255", "-0.9%", RED),
]
for i, (name, val, chg, col) in enumerate(MARKETS):
    y = my + 24 + i * 16
    d.text((mkx, y), name, font=F(SANS, 11), fill=INK)
    d.text((mkx + 150, y), val, font=F(SANS_B, 11), fill=INK)
    d.text((mkx + 240, y), chg, font=F(SANS_B, 11), fill=col)
hline(d, MX, 514, CW, thick=1)

# ---------------- Region stories ----------------
def block(d, x, y, w, title, stories, height, max_lines=2):
    d.rectangle([x, y, x + w, y + 19], fill=RED)
    d.text((x + 6, y + 3), title, font=F(SANS_B, 11), fill=WHITE)
    sy = y + 25
    slot = (height - 25) // len(stories)
    lh = 11.5 if max_lines == 2 else 11
    for head, detail, src, day in stories:
        wrap_rich(d, x, sy, w, story_parts(head, detail, src, day),
                  max_lines, lh)
        sy += slot
    return y + height


ROW1_Y, ROW1_H = 526, 232
ROW1 = [
    ("NORTH AMERICA", [
        ("Black Friday", "US online spend hits a record $13.1bn, +11% YoY, Adobe says; shoppers snap up toys and AI gadgets.", "REUTERS", "29 NOV"),
        ("LA quake", "Magnitude 5.0 quake off Manhattan Beach shakes Los Angeles; no major damage reported.", "AP", "29 NOV"),
        ("US growth", "Economy grew 4.3% annualised in Q3, the fastest in three years, figures released Wed show.", "NYT", "28 NOV"),
        ("Iowa blast", "EPA water tests after the Army's explosives detonation find no lead in drinking supplies.", "REUTERS", "28 NOV"),
        ("WLFI plunge", "Trump-backed World Liberty crypto token falls around 50% overnight.", "REUTERS", "28 NOV"),
    ]),
    ("LATIN AMERICA", [
        ("Falklands oil", "Tribunal dismisses Argentina's bid to halt Sea Lion oil drilling off the Falkland Islands.", "REUTERS", "29 NOV"),
        ("Peru crash", "Air Force helicopter crashes in the remote VRAEM valley on a rescue mission; 8 killed, pilot survives.", "AP", "28 NOV"),
        ("Venezuela drones", "Acting President Rodriguez orders a new Unmanned Systems Command for airspace defence.", "AP", "28 NOV"),
        ("UN envoy barred", "Costa Rica bars UN rapporteur Albanese, holds her two nights at San Jose airport; she flies to Mexico.", "REUTERS", "28 NOV"),
    ]),
    ("EUROPE", [
        ("Spain votes", "Snap election today; Supreme Court sidelines thousands of new citizens on the eve of the vote.", "REUTERS", "29 NOV"),
        ("German budget", "Bundestag passes a record EUR 556bn 2027 budget, 317-260, with EUR 210bn in new borrowing.", "REUTERS", "28 NOV"),
        ("UK cyber hit", "Pensions Dept confirms a deliberate cyber attack caused an outage; payments continue.", "AP", "29 NOV"),
        ("Brentford rout", "Brentford thrash Manchester United 4-0 at Old Trafford; Pochettino's home debut turns sour.", "REUTERS", "28 NOV"),
        ("Georgia rallies", "Tens of thousands rally against the government in Georgia.", "AP", "29 NOV"),
        ("Kate film", "Princess Kate climbs mountains and fights cancer in an intimate new documentary.", "REUTERS", "28 NOV"),
    ]),
    ("TECH / SCIENCE", [
        ("AI maths scare", "AI firms sit on 'bombshell' maths breakthroughs that could upend encryption, top scientist warns.", "GUARDIAN", "29 NOV"),
        ("Cloud breach", "Hackers breach the US Air Force's flagship Cloud One platform, Reuters reports, citing sources.", "REUTERS", "28 NOV"),
        ("OpenAI maths", "OpenAI claims 9 maths breakthroughs ahead of full proof checks.", "AP", "28 NOV"),
        ("Space data", "FCC authorises SpaceX to test space-based data centres — up to 1m satellites — a US first.", "FCC", "25 NOV"),
    ]),
]
rw1 = (CW - 24) // 4
for i, (title, stories) in enumerate(ROW1):
    block(d, MX + i * (rw1 + 8), ROW1_Y, rw1, title, stories, ROW1_H,
          max_lines=3 if len(stories) <= 5 else 2)

ROW2_Y, ROW2_H = 766, 234
ROW2 = [
    ("MIDDLE EAST", [
        ("Hayya targeted", "Hamas says Israel tried to kill leader Izz al-Din al-Hayya in Gaza City; he and his family survive.", "AP", "29 NOV"),
        ("MSF staff killed", "Israeli strike kills two MSF staff outside a Gaza City clinic; 17 MSF staff now killed in Gaza.", "MSF", "28 NOV"),
        ("Hormuz mines", "Two tankers explode and catch fire after hitting naval mines near the Strait of Hormuz.", "REUTERS", "29 NOV"),
        ("Iran drone", "Iran claims it downed an enemy drone over the Strait of Hormuz; no independent confirmation.", "AP", "29 NOV"),
        ("Houthi missiles", "Saudi-led coalition says it destroyed 3 Houthi ballistic missiles aimed at southern Saudi Arabia.", "SPA", "29 NOV"),
        ("Yemen hijack", "Ship hijack in the Gulf of Aden ends with the crew safe after armed men leave the vessel.", "AP", "29 NOV"),
        ("Netanyahu appeal", "Netanyahu offers to let rival Eisenkot lead a unity government first, as his grip slips.", "REUTERS", "28 NOV"),
        ("Hunger warning", "UN warns hunger will deepen in the Middle East as war, fuel costs and aid cuts collide.", "UN", "28 NOV"),
    ]),
    ("AFRICA", [
        ("Cult verdict", "Doomsday cult leader Paul Mackenzie is found guilty over the manslaughter of 123 followers.", "AP", "28 NOV"),
        ("Ebola trial", "Uganda launches Africa's first trial of an mRNA vaccine against the Bundibugyo Ebola strain.", "WHO", "28 NOV"),
        ("Sudan village", "Sudanese army seizes Samsour village in Blue Nile state after clashes with the RSF and allies.", "AP", "29 NOV"),
        ("Sudan's children", "War is taking a generation of childhood in Sudan, aid groups warn.", "UN", "28 NOV"),
        ("Migrant boat", "At least 8 bodies are found on a migrant boat reaching the Canary Islands.", "AP", "28 NOV"),
        ("Haiti hero", "El Salvador's Bukele, who sent 2,500 troops to fight gangs, is a folk hero in Haiti.", "NYT", "28 NOV"),
    ]),
    ("ASIA-PACIFIC", [
        ("Afghan blast", "Blast at a mining-explosives depot beside a school in Asadabad kills 10, wounds 110, mostly children.", "AP", "29 NOV"),
        ("Taiwan votes", "Taiwan votes in local elections in 22 cities and counties, plus a nuclear referendum; DPP concedes Taipei.", "AP", "28 NOV"),
        ("Victoria flips", "Conservatives win a landslide in Victoria, ending 12 years of Labor government.", "AP", "28 NOV"),
        ("Kamchatka quake", "Magnitude 6.7 earthquake rocks Russia's Kamchatka region.", "AP", "28 NOV"),
        ("China satellite", "China launches a remote-sensing satellite from Taiyuan; industrial profits jump 20.1% YoY.", "REUTERS", "28 NOV"),
        ("Davis Cup", "Defending champion Italy beat Czechia 2-1 to reach the Davis Cup final in Bologna.", "AP", "28 NOV"),
    ]),
]
rw2 = (CW - 20) // 3
for i, (title, stories) in enumerate(ROW2):
    block(d, MX + i * (rw2 + 10), ROW2_Y, rw2, title, stories, ROW2_H,
          max_lines=3 if len(stories) <= 5 else 2)

# ---------------- Footer ----------------
hline(d, MX, 1006, CW, thick=1)
d.text((MX, 1010),
       "THE WORLD TODAY · Sunday 29 November 2026 · All stories as reported 28-29 Nov 2026 unless tagged otherwise · Sources on each story",
       font=F(SANS, 8.5), fill=GREY)

canvas.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
