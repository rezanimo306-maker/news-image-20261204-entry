#!/usr/bin/env python3
"""Render entry.png: a one-page world-news front page for Friday 4 Dec 2026.

Layout: newspaper masthead, a big lead story, then seven region sections
of short briefs flowing down three columns. Not run by the grader; it
produced the entry.png that main.py copies to /output/entry.png.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 28
GUTTER = 18
COLS = 3

PAPER = (250, 247, 240)
INK = (26, 26, 26)
NAVY = (31, 58, 95)
RED = (158, 27, 27)
GRAY = (95, 95, 95)
LIGHT = (205, 200, 188)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
LSERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
LSERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
LSANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
LSANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


LEAD_KICKER = "LEAD STORY \u00b7 MIDDLE EAST"
LEAD_HEAD = "U.S. F-16 GOES DOWN NEAR STRAIT OF HORMUZ; PILOT RESCUED BY DRONE BOAT"
LEAD_SUM = (
    "A U.S. Air Force F-16 went down near the Strait of Hormuz on Friday. The pilot "
    "ejected off Oman and was picked up by an unmanned drone boat, then a rescue "
    "task force. CENTCOM says the pilot is well; U.S. sources suspect an Iranian "
    "shoot-down, Tehran first claimed the kill, then blamed friendly fire. It is "
    "the latest loss in the nine-month U.S.\u2013Iran war, at the world's key oil chokepoint."
)

SECTIONS = [
    ("NORTH AMERICA", [
        ("U.S. sheds 6,000 jobs in November",
         "Payrolls fell vs +90,000 expected; jobless rate 4%."),
        ("Trump defends Iran war at Reagan forum",
         "Says strikes \u201cobliterated\u201d Iran's enrichment capacity."),
        ("Democrats win 260th House seat",
         "Minnesota recount flips MN-01; biggest majority since 1990."),
        ("John Bolton sentenced to six months",
         "Also fined $2.25m for retaining defence information."),
        ("Trump names Mike Waltz press secretary",
         "UN ambassador takes the job on 1 Jan 2027."),
        ("Canada concedes 2030 emissions target",
         "Carney pairs climate plan with Alberta\u2013Pacific pipeline."),
    ]),
    ("LATIN AMERICA", [
        ("Gonz\u00e1lez returns to Venezuela from exile",
         "2024 winner figure back after 2+ years in Spain."),
        ("Mercosur summit: Lula warns of \u201cred line\u201d",
         "Leaders clash over separate trade deals in Montevideo."),
        ("Leaflets dropped over Havana",
         "Canadian pilot breached Cuban airspace; U.S. denied involvement."),
        ("Bolivia jails ex-army chief for 2024 coup bid",
         "Z\u00fa\u00f1iga gets 15 years for uprising against President Arce."),
    ]),
    ("EUROPE", [
        ("Blast at Russia's Sarov nuclear centre kills 5",
         "Powder charge detonated at Federal Nuclear Centre; radiation normal."),
        ("Poland warns NATO lacks air defence",
         "Three Russian cruise missiles entered Polish airspace."),
        ("Russia reads out fake Burnham\u2013Macron transcript",
         "Purported call claimed Ukraine collusion; London, Paris call it fake."),
        ("Sweden's new four-party government takes office",
         "Kristersson's coalition sworn in; Ebba Busch foreign minister."),
        ("Europe vows tougher line on Russia's shadow fleet",
         "EU, E5, NATO, Ukraine demand Moscow set a peace-talks date."),
        ("Three charged over UK nuclear-sub steel plant",
         "National Security Act charges over Sheffield Forgemasters."),
    ]),
]
SECTIONS += [
    ("MIDDLE EAST", [
        ("Gaza stabilisation force could enter in 30\u201360 days",
         "U.S.-led force, up to 500 troops; Rafah pilot first."),
        ("Houthis strike Saudi base, kill Syria's navy chief",
         "Missile toward Riyadh intercepted; debris hit office tower."),
        ("Three tankers hit mines in Hormuz, IRGC says",
         "Guards claim three ships struck mines; tanker burned off Fujairah."),
        ("Eisenkot nears Israeli government",
         "Deadline 6 Dec; Netanyahu accepts state inquiry into 7 Oct."),
        ("Hezbollah \u201cFriday of Rage\u201d in Beirut",
         "Attack wounded three soldiers; roads blocked a fourth day."),
        ("U.S. blockade cost Iran $33bn+, CENTCOM says",
         "\u201cOperation Economic Outcast\u201d: salary cuts, blackouts in Tehran."),
    ]),
    ("AFRICA", [
        ("DR Congo rebels seize Luvungi; Ebola deaths top 6,000",
         "M23-linked rebels took town; thousands fled to Burundi."),
        ("The Gambia votes Saturday \u2014 with marbles",
         "1.14m voters drop a marble in a coloured drum; Barrow seeks term 3."),
        ("23 migrants die in shipwreck off Tunisia",
         "Boat sank off Chebba; bodies recovered, survivors rescued."),
        ("Kenya inflation hits 7.6%; first oil pumped",
         "Inflation up a fifth month; commercial oil began in Turkana."),
        ("Nigeria grows 4.99%, fastest in five years",
         "Q3 growth up from 3.98%; NNPC deal to restart two refineries."),
    ]),
    ("ASIA-PACIFIC", [
        ("Papua unrest death toll rises to 62",
         "Police: 62 dead, 11,111 displaced after dormitory arson."),
        ("Fire in Chinese expressway tunnel kills 26",
         "A truck fire in a Fujian tunnel killed 26 people."),
        ("China-linked hackers aided by AI breached U.S. agencies",
         "Intrusions into CIA, FBI and Agriculture systems, officials say."),
        ("Sara Duterte testifies at impeachment trial",
         "Philippine VP questioned over alleged $13m undisclosed wealth."),
        ("Yoon's sentence cut from 30 to 23 years",
         "Appeals court merged counts; he already serves life."),
        ("PNG rejects Bougainville independence 81\u201325",
         "Parliament voted against ratifying 2019 referendum (97.7% for)."),
    ]),
    ("GLOBAL \u00b7 TECH \u00b7 MARKETS \u00b7 SPORT", [
        ("Wall Street slides; Bitcoin crashes below $50k",
         "S&P -1.47%, Nasdaq -2.37%; Nvidia -8%; Bitcoin under $50,000."),
        ("OpenAI struggling to hit revenue targets",
         "WSJ: November revenue about 20% below target."),
        ("Big Tech and NSA urge post-quantum encryption switch",
         "Eight firms, NSA call for urgent migration; UK target 2031."),
        ("MiniMax releases 2.74-trillion-parameter M4",
         "On Huawei chips; cyber abilities weakened for public release."),
        ("Utah beats Texas Tech 34\u201333 for Big 12 title",
         "Walk-off TD keeps No. 2 Utah undefeated."),
    ]),
]

TOTAL_STORIES = 1 + sum(len(b) for _, b in SECTIONS)


def wrap_mixed(draw, segments, max_w):
    """Wrap [(text, font, color), ...] into lines of (word, font, color, width)."""
    words = []
    for text, fnt, color in segments:
        for w in text.split():
            words.append((w, fnt, color, draw.textlength(w, font=fnt)))
    space_w = {}
    lines, cur, cur_w = [], [], 0.0
    for w, fnt, color, ww in words:
        sw = space_w.setdefault(fnt, draw.textlength(" ", font=fnt))
        add = ww if not cur else sw + ww
        if cur and cur_w + add > max_w:
            lines.append(cur)
            cur, cur_w = [(w, fnt, color, ww)], ww
        else:
            cur.append((w, fnt, color, ww))
            cur_w += add
    if cur:
        lines.append(cur)
    return lines


def draw_mixed(draw, x, y, segments, max_w, line_h):
    """Draw wrapped mixed-font text; return the y just below it."""
    for line in wrap_mixed(draw, segments, max_w):
        cx = x
        for w, fnt, color, ww in line:
            draw.text((cx, y), w, font=fnt, fill=color)
            cx += ww + draw.textlength(" ", font=fnt)
        y += line_h
    return y


def mixed_height(draw, segments, max_w, line_h):
    return len(wrap_mixed(draw, segments, max_w)) * line_h


def centered(draw, y, text, fnt, color):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=color)
    return y


def hline(draw, y, x0=MARGIN, x1=W - MARGIN, color=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def draw_masthead(draw):
    y = 22
    centered(draw, y, "ALL THE WORLD'S NEWS \u2014 IN ONE PAGE", F(LSANS_B, 13), RED)
    y += 22
    centered(draw, y, "THE WORLD IN ONE PAGE", F(SERIF_B, 46), INK)
    y += 56
    hline(draw, y, width=3)
    y += 6
    hline(draw, y, width=1)
    y += 10
    draw.text((MARGIN, y), "FRIDAY 4 DECEMBER 2026", font=F(LSANS_B, 23), fill=NAVY)
    tag = "%d STORIES \u00b7 7 REGIONS \u00b7 ONE DAY" % TOTAL_STORIES
    tw = draw.textlength(tag, font=F(LSANS_B, 14))
    draw.text((W - MARGIN - tw, y + 8), tag, font=F(LSANS_B, 14), fill=GRAY)
    y += 38
    hline(draw, y, width=1)
    return y + 12


def draw_lead(draw, y):
    draw.text((MARGIN, y), LEAD_KICKER, font=F(LSANS_B, 15), fill=RED)
    y += 24
    y = draw_mixed(draw, MARGIN, y, [(LEAD_HEAD, F(LSERIF_B, 30), INK)],
                   W - 2 * MARGIN, 36)
    y += 4
    y = draw_mixed(draw, MARGIN, y, [(LEAD_SUM, F(LSERIF, 15), INK)],
                   W - 2 * MARGIN, 19)
    y += 10
    hline(draw, y, width=3)
    y += 6
    hline(draw, y, width=1)
    return y + 14


BRIEF_LINE_H = 15
BRIEF_GAP = 4
HEAD_H = 22
HEAD_GAP = 4


def brief_segments(head, summ):
    return [(head + "\u2014", F(LSANS_B, 13), INK),
            (summ, F(LSANS, 13), (45, 45, 45))]


def build_blocks(draw, col_w):
    """Blocks: ('head', title, height) or ('brief', segments, height).
    A section header is fused with its first brief so it never strands
    at the bottom of a column."""
    blocks = []
    for title, briefs in SECTIONS:
        first = True
        for head, summ in briefs:
            segs = brief_segments(head, summ)
            h = mixed_height(draw, segs, col_w, BRIEF_LINE_H) + BRIEF_GAP
            if first:
                blocks.append(("headbrief", title, segs,
                               HEAD_H + HEAD_GAP + h))
                first = False
            else:
                blocks.append(("brief", None, segs, h))
    return blocks


def draw_header(draw, x, y, col_w, title):
    draw.rectangle([x, y, x + col_w, y + HEAD_H], fill=NAVY)
    draw.text((x + 8, y + 4), title, font=F(LSANS_B, 13), fill=(255, 255, 255))
    return y + HEAD_H + HEAD_GAP


def draw_briefs(draw, top, bottom):
    col_w = (W - 2 * MARGIN - (COLS - 1) * GUTTER) // COLS
    blocks = build_blocks(draw, col_w)
    total = sum(b[3] for b in blocks)
    target = total / COLS
    columns, cur, cur_h = [], [], 0
    for b in blocks:
        # Break to the next column when this block lands closer to the
        # target height in the next column than in the current one.
        if (cur and len(columns) < COLS - 1
                and cur_h + b[3] - target > target - cur_h):
            columns.append(cur)
            cur, cur_h = [], 0
        cur.append(b)
        cur_h += b[3]
    columns.append(cur)
    for i, col in enumerate(columns):
        x = MARGIN + i * (col_w + GUTTER)
        y = top
        for kind, title, segs, h in col:
            if kind == "headbrief":
                y = draw_header(draw, x, y, col_w, title)
            y = draw_mixed(draw, x, y, segs, col_w, BRIEF_LINE_H)
            y += BRIEF_GAP
        if y - BRIEF_GAP > bottom:
            raise SystemExit("column %d overflows: %d > %d" % (i, y, bottom))
        if i < COLS - 1:
            dx = x + col_w + GUTTER // 2
            draw.line([(dx, top), (dx, bottom)], fill=LIGHT, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
    y = draw_masthead(draw)
    y = draw_lead(draw, y)
    footer_y = H - 40
    draw_briefs(draw, y, footer_y - 10)
    hline(draw, footer_y)
    centered(draw, footer_y + 8,
             "Friday 4 December 2026 \u00b7 Compiled from AP, Reuters, BBC, "
             "Al Jazeera, WSJ and CNN reports \u00b7 One page, seven regions",
             F(LSANS, 12), GRAY)
    out = "entry.png"
    img.save(out, optimize=True)
    print("wrote", out, img.size, "stories:", TOTAL_STORIES)


if __name__ == "__main__":
    main()
