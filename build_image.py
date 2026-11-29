#!/usr/bin/env python3
"""Render the one-page world-news atlas for Saturday 28 November 2026.

Fresh design for this edition ("atlas broadsheet"): a red-ruled masthead
spelling the date out in full, a globe band with a schematic world globe
(dots mark eight of the day's places) beside four "by the numbers" chips,
then six full-width section bands, each with a coloured left rail carrying
the section name and story count, and the stories set in two columns as
short bold-lead labels. 40 stories in total, every one verified as having
happened, or first been reported, on 28 November 2026.

Output: a 1024x1024 PNG, well under the 1 MiB limit.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

W = 1024
H = 1024
OUT = os.path.join(HERE, "entry.png")

# ---- palette ---------------------------------------------------------
PAPER = (248, 244, 236)      # warm newsprint
INK = (24, 24, 24)           # body text
MUTED = (96, 92, 84)         # secondary text
RULE = (198, 190, 174)       # hairlines
RED = (158, 32, 34)          # masthead rule / globe dots
NAVY = (28, 48, 84)          # politics rail
GREEN = (38, 98, 70)         # economy rail
PURPLE = (88, 58, 138)       # technology rail
ORANGE = (176, 92, 8)        # culture rail
TEAL = (12, 108, 134)        # sport rail
WHITE = (255, 255, 255)
CHIP = (255, 255, 255)       # stat chips

# ---- the day's news --------------------------------------------------
# Each story is (bold lead, plain detail). Kept short so each fits two
# lines of 13 px type in a ~400 px column.
SECTIONS = [
    ("WORLD", RED, "8 STORIES", [
        ("Albania protests turn violent",
         "Tirana students mark Independence Day; tear gas fired, PM Rama told to quit"),
        ("Blast beside Afghan school kills 10",
         "Kunar depot blast wounds ~110, mostly children; negligence blamed"),
        ("Myanmar strikes kill dozens",
         "School hit in Magway, wedding hit in Moe Bye; at least 30 and about 20 dead"),
        ("Houthi missiles at Riyadh intercepted",
         "Saudi defences stop a cruise missile; coalition strikes back at Houthi sites"),
        ("Iran vows to break Hormuz blockade",
         "Tehran says strait stays shut to US pressure; US rejects its tanker claims"),
        ("Two MSF staff killed in Gaza",
         "Israeli strike outside a Gaza City clinic; the charity's toll now 17"),
        ("M5.0 quake rattles Los Angeles",
         "Off Manhattan Beach, 40+ aftershocks; no major damage reported"),
        ("14 dead on migrant boat off Canaries",
         "Bodies found on a boat off Spain's Canary Islands, rescuers say"),
    ]),
    ("POLITICS", NAVY, "7 STORIES", [
        ("Taiwan votes: KMT holds Taipei",
         "Chiang Wan-an re-elected with 53.7%; ruling DPP wins 10 of 22 areas"),
        ("Victoria: Labor landslide defeat",
         "Ends 12 years of Labor rule; Jess Wilson set to be premier"),
        ("Spain votes tomorrow; PP leads",
         "Snap election eve: conservatives ahead, far-right Vox close behind"),
        ("Netanyahu offers Eisenkot first turn",
         "Rival to lead first in a rotating unity government, PM proposes"),
        ("Zelenskyy slams 'strange' friendship",
         "Tells BBC the US is too focused on the Middle East, not Russia"),
        ("Falklands oil: court rejects Argentina",
         "Bid to stop UK drilling off the islands fails, judges rule"),
        ("US top court to rule on gun bans",
         "Supreme Court to decide if assault-weapons bans are constitutional"),
    ]),
    ("ECONOMY", GREEN, "6 STORIES", [
        ("Black Friday online sales: $13.1bn",
         "US record, up 11% on last year; shoppers lean on AI deals, Adobe says"),
        ("Global Black Friday sales: $82.7bn",
         "Salesforce: record Friday worldwide, up 5%; US online $19.1bn"),
        ("In-store Black Friday sales up 3.8%",
         "Best since 2022, Mastercard says; store visits down 2.2%"),
        ("Shopify: $7.6bn Black Friday sales",
         "Merchants up 21% on last year; peak $6.8m a minute, firm says"),
        ("Thanksgiving storm: power restored",
         "850,000 East Coast homes lost power; Virginia declared emergency"),
        ("Florida floods win disaster aid",
         "Second federal declaration as St Johns River hits record levels"),
    ]),
    ("TECHNOLOGY", PURPLE, "7 STORIES", [
        ("OpenAI countersues Apple",
         "Accuses Apple of stealing trade secrets and pressuring suppliers"),
        ("AI race to clone GTA 6 for PC",
         "Rivals rush to copy the world's biggest game with AI, BBC reports"),
        ("US Air Force cloud platform hacked",
         "Cloud One breached, Reuters reports; culprit and scope unknown"),
        ("UK benefits systems go offline",
         "DWP takes pensions and Universal Credit portals down after cyber incident"),
        ("Iran used Starlink in US attacks",
         "Washington Post reports satellite link used in strikes on US forces"),
        ("Ukraine laser downs jet drone",
         "Blysk system shoots down a jet-powered Geran, a first, Kyiv says"),
        ("SAP confirms cyber incident",
         "Source code taken via stolen staff GitHub tokens, insiders say"),
    ]),
    ("CULTURE", ORANGE, "6 STORIES", [
        ("Macy's 100th parade marches at last",
         "Delayed two days by storms, 100 balloons fill New York streets"),
        ("WWE star Bronson Reed dies, 38",
         "Australian wrestler dies of medical complications after Saudi injury"),
        ("Queen Camilla: joy of reading",
         "Festive message celebrates the 'joy and magic' of books"),
        ("Keanu Reeves visits Cheste circuit",
         "Actor greets Marc Marquez at the Valencia track, fans cheer"),
        ("Turkey 'destroyed' opposition TV",
         "Channel owner tells BBC officials shut the station down"),
        ("Costa Rica bars UN rapporteur",
         "Francesca Albanese denied entry ahead of honorary doctorate"),
    ]),
    ("SPORT", TEAL, "6 STORIES", [
        ("Man Utd 0-4 Brentford",
         "Pochettino's second straight 4-0 loss; Wilson scores twice"),
        ("Leeds 3-0 Coventry; Ipswich 2-2 Villa",
         "Calvert-Lewin and Longstaff star; Davis rescues Ipswich late"),
        ("Rangers go top in Scotland",
         "Beat Falkirk; St Johnstone hit seven past Dundee United"),
        ("Real Madrid 1-2 Alaves",
         "Champions beaten at home; Alaves stun the Bernabeu"),
        ("New Zealand beat England",
         "All Blacks win the Nations Championship clash at Twickenham"),
        ("Utah 12-0: perfect season",
         "No. 2 Utes beat West Virginia to finish unbeaten"),
    ]),
]

# Places plotted on the schematic globe: (name, longitude, latitude).
GLOBE_DOTS = [
    ("Tirana", 19.8, 41.3),
    ("Kunar", 71.1, 34.9),
    ("Myanmar", 95.0, 20.5),
    ("Riyadh", 46.7, 24.7),
    ("Gaza", 34.5, 31.5),
    ("Los Angeles", -118.2, 34.0),
    ("Taipei", 121.6, 25.0),
    ("Melbourne", 145.0, -37.8),
]

STATS = [
    ("$13.1bn", "US Black Friday\nonline sales — record"),
    ("M5.0", "Los Angeles quake\n40+ aftershocks"),
    ("12-0", "Utah's perfect\ncollege season"),
    ("53.7%", "Chiang re-elected\nTaipei mayor"),
]

FOOTER = ("Sources: Reuters  •  BBC  •  AP  •  Xinhua  •  The Guardian   —   "
          "All 40 stories verified as first reported on Saturday 28 November 2026")


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_DATE = font("DejaVuSerif-Bold.ttf", 44)
F_KICKER = font("DejaVuSans-Bold.ttf", 13)
F_BADGE = font("DejaVuSans-Bold.ttf", 15)
F_SUB = font("DejaVuSans.ttf", 13)
F_GLOBE_CAP = font("DejaVuSans-Bold.ttf", 11)
F_GLOBE_NOTE = font("DejaVuSans.ttf", 10)
F_STAT_NUM = font("DejaVuSans-Bold.ttf", 21)
F_STAT_LAB = font("DejaVuSans.ttf", 10)
F_SEC = font("DejaVuSans-Bold.ttf", 17)
F_COUNT = font("DejaVuSans-Bold.ttf", 11)
F_LEAD = font("DejaVuSans-Bold.ttf", 13)
F_DETAIL = font("DejaVuSans.ttf", 13)
F_FOOT = font("DejaVuSans.ttf", 11)


def layout_mixed(draw, lead, detail, width):
    """Greedy word wrap of a bold lead + regular detail into <=2 lines.

    Returns a list of lines; each line is a list of (word, font) runs.
    The lead and detail are joined with an em dash.
    """
    tokens = [(w, F_LEAD) for w in lead.split()]
    tokens.append(("—", F_DETAIL))
    tokens += [(w, F_DETAIL) for w in detail.split()]
    lines, cur, cur_w = [], [], 0
    for word, fnt in tokens:
        w = draw.textlength(word, font=fnt)
        add = w if not cur else w + draw.textlength(" ", font=fnt)
        if cur and cur_w + add > width:
            lines.append(cur)
            cur, cur_w = [(word, fnt)], w
        else:
            cur.append((word, fnt))
            cur_w += add
    if cur:
        lines.append(cur)
    return lines


def draw_line(draw, x, y, line):
    cx = x
    for word, fnt in line:
        draw.text((cx, y), word, font=fnt, fill=INK)
        cx += draw.textlength(word, font=fnt) + draw.textlength(" ", font=fnt)


def draw_masthead(draw):
    draw.text((24, 12), "THE WORLD IN ONE PAGE  •  A ONE-DAY NEWS ATLAS",
              font=F_KICKER, fill=RED)
    draw.text((24, 34), "Saturday 28 November 2026", font=F_DATE, fill=INK)
    badge = "40 STORIES  •  6 SECTIONS"
    bw = draw.textlength(badge, font=F_BADGE) + 28
    draw.rounded_rectangle([W - 24 - bw, 44, W - 24, 80], radius=6,
                           outline=RED, width=2)
    draw.text((W - 24 - bw + 14, 53), badge, font=F_BADGE, fill=RED)
    draw.text((24, 86), "40 verified stories from every region and every beat — one day, one page.",
              font=F_SUB, fill=MUTED)
    draw.line([24, 106, W - 24, 106], fill=RED, width=3)
    draw.line([24, 111, W - 24, 111], fill=RED, width=1)


def draw_globe_band(draw):
    y0, y1 = 122, 210
    # --- schematic globe, left ---
    cx, cy, r = 78, 166, 42
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=2)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=NAVY, width=1)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=1)
    draw.line([cx - r, cy, cx + r, cy], fill=NAVY, width=1)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 0, 180, fill=NAVY, width=1)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 180, 360, fill=NAVY, width=1)
    for _name, lon, lat in GLOBE_DOTS:
        px = cx + (lon / 180.0) * r * 0.92
        py = cy - (lat / 90.0) * r * 0.92
        dx, dy = px - cx, py - cy
        if dx * dx + dy * dy > (r - 4) ** 2:
            continue
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                     outline=WHITE, width=1)
    draw.text((132, 138), "WHERE IT HAPPENED", font=F_GLOBE_CAP, fill=INK)
    draw.text((132, 156), "Dots mark 8 of today's\nplaces — Tirana to Taipei,\nGaza to Los Angeles.",
              font=F_GLOBE_NOTE, fill=MUTED)
    # --- stat chips, right ---
    chip_x = 300
    chip_w = 168
    gap = 10
    for i, (num, lab) in enumerate(STATS):
        x = chip_x + i * (chip_w + gap)
        draw.rounded_rectangle([x, y0, x + chip_w, y1], radius=8,
                               fill=CHIP, outline=RULE, width=1)
        draw.text((x + 12, y0 + 10), num, font=F_STAT_NUM, fill=RED)
        ly = y0 + 40
        for ln in lab.split("\n"):
            draw.text((x + 12, ly), ln, font=F_STAT_LAB, fill=MUTED)
            ly += 14


def draw_sections(draw):
    band_h = 124
    gap = 4
    y = 220
    col_gap = 16
    rail_w = 150
    content_x = 24 + rail_w + 12
    content_w = W - 24 - content_x
    col_w = (content_w - col_gap) // 2
    row_h = 30
    for name, accent, count, stories in SECTIONS:
        # left rail
        draw.rectangle([24, y, 24 + rail_w, y + band_h], fill=accent)
        draw.text((24 + 12, y + 12), name, font=F_SEC, fill=WHITE)
        draw.text((24 + 12, y + 38), count, font=F_COUNT, fill=(255, 255, 255))
        draw.text((24 + 12, y + 62), "28 NOV 2026", font=F_COUNT,
                  fill=(225, 225, 225))
        # stories in two columns
        half = (len(stories) + 1) // 2
        columns = [stories[:half], stories[half:]]
        for ci, col in enumerate(columns):
            x = content_x + ci * (col_w + col_gap)
            sy = y + 4
            for lead, detail in col:
                lines = layout_mixed(draw, lead, detail, col_w)
                if len(lines) > 2:
                    raise SystemExit(
                        f"story too long for 2 lines ({name}): {lead}")
                ly = sy
                for line in lines:
                    draw_line(draw, x, ly, line)
                    ly += 15
                sy += row_h
        y += band_h + gap
    return y


def draw_footer(draw, y):
    draw.line([24, y, W - 24, y], fill=RULE, width=1)
    fw = draw.textlength(FOOTER, font=F_FOOT)
    draw.text(((W - fw) / 2, y + 8), FOOTER, font=F_FOOT, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_globe_band(draw)
    end_y = draw_sections(draw)
    draw_footer(draw, end_y + 2)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
