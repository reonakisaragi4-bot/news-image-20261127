#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news poster, 1024x1024, deterministic.

Every story below comes from ~/workspace/makefun/rkstore89/news-image-27-notes.md
(draft 1-32 plus TOP-UP PART 1 ~09:00 WIB Sat and TOP-UP PART 2 ~15:45 WIB Sat,
both complete). Final 30: draft 1-19, 21-23, 25-32 (with #2+#3 combined into
one Mecca-pact panel) plus alternate A8 (Duterte trial, verified on icc-cpi.int).
Dropped: #20 AFP cyberattack (date trap — attack began Thu 26 Nov 00:30 GMT),
#24 NBA Cup finales (never verified on a wire at build time), A1 Hasina
(announced Tue 24 Nov, not Fri), A9 NATO statement wording (still unverified).
Florida-Florida State is cited ONLY as 26-10 + bowl-elimination angle, never
with a team record (one AP copy lists Florida 8-4, conflicting with 5-7
elsewhere). No story from the 24/25/26 Nov posters is re-added.

The program draws the poster in memory and writes ONLY to
$MAKEFUN_OUTPUT_DIR — it never writes into its own repo directory (the
24 Nov entry was rejected with run_completes exit 1 because its program
wrote into the repo dir while the grader mounts /bot read-only).
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
GAP = 12

NAVY = (13, 27, 46)
NAVY_SOFT = (24, 45, 74)
GOLD = (201, 162, 39)
PAPER = (247, 244, 236)
CARD = (255, 255, 255)
INK = (18, 24, 34)
MUTED = (90, 98, 112)
RULE = (201, 162, 39)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
    "/usr/share/fonts/truetype/noto",
]


def pick_font(bold, serif, size):
    names = []
    if serif:
        names = ["DejaVuSerif-Bold.ttf", "LiberationSerif-Bold.ttf",
                 "NotoSerif-Bold.ttf"]
    elif bold:
        names = ["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf",
                 "NotoSans-Bold.ttf"]
    else:
        names = ["DejaVuSans.ttf", "LiberationSans-Regular.ttf",
                 "NotoSans-Regular.ttf"]
    for d in FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


F_MAST = pick_font(True, True, 54)
F_DATE = pick_font(True, False, 21)
F_FEAT_HEAD = pick_font(True, False, 19)
F_FEAT_CAP = pick_font(False, False, 13)
F_TAG = pick_font(True, False, 10)
F_HEAD = pick_font(True, False, 13)
F_CAP = pick_font(False, False, 11)
F_FOOT = pick_font(False, False, 12)
F_NUM = pick_font(True, False, 11)

CATS = {
    "CONFLICT": (178, 34, 34),
    "MARKETS": (30, 132, 73),
    "DIPLOMACY": (36, 113, 163),
    "TRADE": (120, 72, 20),
    "ECONOMY": (30, 132, 73),
    "SPORT": (202, 111, 30),
    "ASIA": (36, 113, 163),
    "AMERICAS": (108, 52, 131),
    "TECH": (125, 60, 152),
    "HEALTH": (0, 128, 128),
    "EUROPE": (36, 113, 163),
    "CLIMATE": (20, 143, 119),
    "LAW": (90, 98, 112),
    "WEATHER": (20, 143, 119),
    "AFRICA": (150, 84, 20),
}

FEATURES = [
    ("MARKETS", "Wall Street's best week in a year",
     "Dow 50,774.94 +1.18%; S&P 7,297.49 +1.60%; Nasdaq 24,129.50 +2.31% "
     "in the short Black Friday session."),
    ("DIPLOMACY", "Mecca pact: Pakistan, Turkey back Saudi",
     "Pakistan and Turkey pledge support for Saudi Arabia against Houthi "
     "attacks; Turkey ratifies the mutual-defence pact."),
    ("CONFLICT", "Russia fires 155 drones overnight",
     "Defences down 110; strikes hit 27 locations, 1 killed in "
     "Zaporizhzhia; Estonia scrambles NATO jets over drone activity."),
]

STORIES = [
    ("ASIA", "New Zealand parliament deadlocked",
     "Final count: coalition 65 of 130, one short; Opportunity Party's "
     "7 seats decide the government."),
    ("CONFLICT", "US disables another blockade ship",
     "US military disables a second ship breaching the Iran naval blockade "
     "in the Gulf of Oman."),
    ("WEATHER", "Thanksgiving storm cleanup",
     "Heavy rain winds down; power restored to hundreds of thousands on "
     "the East Coast after ~1m lost it."),
    ("MARKETS", "Brent nears $98 as oil rallies",
     "Brent ~$97.71, first weekly gain in four weeks; gold steadies "
     "~$3,565 after a 15-month low."),
    ("ASIA", "Karachi collapse toll rises to 8",
     "Rescuers pull more bodies from the Baloch Colony rubble; 10-14 "
     "still missing."),
    ("LAW", "Kenya cult leader guilty of 123 deaths",
     "Paul Mackenzie guilty of manslaughter of 123 followers told to "
     "starve to meet Jesus."),
    ("LAW", "Canada upholds Quebec symbols ban",
     "Supreme Court upholds Bill 21, barring religious symbols for "
     "public servants."),
    ("TECH", "UK pensions dept hit by cyber attack",
     "Minister calls the incident at the pensions department 'serious'."),
    ("HEALTH", "UN warns hunger to worsen in 16 spots",
     "FAO/WFP: famine risk in parts of Sudan and South Sudan; five "
     "highest-concern hotspots named."),
    ("AFRICA", "Uganda trials mRNA Ebola vaccine",
     "Africa's first trial of an mRNA Bundibugyo Ebola vaccine launches."),
    ("EUROPE", "Spain campaign ends, vote on Sunday",
     "Sanchez defies the polls as campaign wraps; Vox leader Abascal "
     "nears power as kingmaker."),
    ("AMERICAS", "Mexico complains over DEA tip line",
     "Sheinbaum files a formal complaint over a US tip line for "
     "anonymous reports on criminals."),
    ("AMERICAS", "Pizza Hut co-founder Dan Carney dies",
     "Carney dies nearly seven decades after launching the first "
     "Pizza Hut with his brother."),
    ("TECH", "LA schools block Google AI features",
     "LA Unified, ~500,000 students, blocks Google AI tools and may "
     "drop Google products."),
    ("DIPLOMACY", "Nine Ukrainian children returned",
     "Nine children return from Russia and occupied areas, mediated by "
     "Melania Trump; youngest is 8."),
    ("CONFLICT", "Zelenskyy warns of new mass strike",
     "Zelenskyy repeats the warning after Kyiv strikes; Trump says he "
     "pressed Putin to pull back."),
    ("SPORT", "Steelers beat Broncos 27-5",
     "Watt and Ramsey score defensive TDs off Bo Nix turnovers; "
     "Denver's winning streak ends."),
    ("SPORT", "College football: Texas, Utah win",
     "Texas 16-6 Texas A&M; Utah 52-28 West Virginia; Florida 26-10 "
     "Florida State; Iowa, Ole Miss win."),
    ("ECONOMY", "Black Friday: record spending",
     "Necessities join gifts in carts; AI and higher costs steer "
     "spending despite inflation fears."),
    ("TECH", "US Air Force Cloud One breached",
     "Reuters: hackers breached the flagship computing platform; scope "
     "and stolen data unknown."),
    ("ECONOMY", "France falls into technical recession",
     "Quarterly revisions put France in a technical recession."),
    ("EUROPE", "Germany passes 2027 budget",
     "Bundestag approves the 2027 federal budget."),
    ("ECONOMY", "Iraq seeks higher OPEC quota",
     "Iraq in talks with OPEC for a bigger quota before the OPEC+ "
     "meeting on 29 November."),
    ("HEALTH", "Measles deaths hit historic low",
     "WHO: global measles deaths fall to a historic low in 2025."),
    ("AMERICAS", "Cargo ship sinks off Cuba",
     "One dead and three missing after a cargo ship sinks off Cuba."),
    ("AFRICA", "Eight dead on migrant boat",
     "At least eight found dead on a boat off Spain's Canary Islands."),
    ("LAW", "Duterte trial opens on Monday",
     "ICC: trial opens Mon 30 Nov in The Hague; three counts of crimes "
     "against humanity, 2011-2018."),
]


def wrap(draw, text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_tag(draw, x, y, label):
    col = CATS.get(label, (90, 98, 112))
    w = draw.textlength(label, font=F_TAG) + 12
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=4, fill=col)
    draw.text((x + 6, y + 2), label, font=F_TAG, fill=(255, 255, 255))
    return w


def draw_feature(draw, x, y, w, h, idx, tag, head, cap):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=CARD)
    draw.rectangle([x, y, x + w, y + 5], fill=CATS.get(tag, (90, 98, 112)))
    draw_tag(draw, x + 12, y + 14, tag)
    num = "TOP %d" % (idx + 1)
    nw = draw.textlength(num, font=F_NUM)
    draw.text((x + w - 12 - nw, y + 15), num, font=F_NUM, fill=MUTED)
    lines = wrap(draw, head, F_FEAT_HEAD, w - 24)
    ty = y + 36
    for ln in lines[:2]:
        draw.text((x + 12, ty), ln, font=F_FEAT_HEAD, fill=INK)
        ty += 22
    clines = wrap(draw, cap, F_FEAT_CAP, w - 24)
    for ln in clines[:3]:
        draw.text((x + 12, ty), ln, font=F_FEAT_CAP, fill=MUTED)
        ty += 16


def draw_cell(draw, x, y, w, h, idx, tag, head, cap):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD)
    draw.rectangle([x, y, x + 4, y + h], fill=CATS.get(tag, (90, 98, 112)))
    draw_tag(draw, x + 12, y + 7, tag)
    num = "%02d" % idx
    draw.text((x + w - 12 - draw.textlength(num, font=F_NUM), y + 8),
              num, font=F_NUM, fill=MUTED)
    lines = wrap(draw, head, F_HEAD, w - 22)
    ty = y + 26
    for ln in lines[:2]:
        draw.text((x + 11, ty), ln, font=F_HEAD, fill=INK)
        ty += 16
    clines = wrap(draw, cap, F_CAP, w - 22)
    for ln in clines[:2]:
        draw.text((x + 11, ty), ln, font=F_CAP, fill=MUTED)
        ty += 13


def build():
    assert len(FEATURES) == 3 and len(STORIES) == 27, (
        f"expected 3 features + 27 stories, got {len(FEATURES)} + {len(STORIES)}")
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 8], fill=GOLD)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=F_MAST)
    d.text(((W - tw) / 2, 24), title, font=F_MAST, fill=PAPER)
    date = "FRIDAY 27 NOVEMBER 2026"
    dw = d.textlength(date, font=F_DATE)
    d.text(((W - dw) / 2, 84), date, font=F_DATE, fill=GOLD)
    d.line([(MARGIN, 116), (W - MARGIN, 116)], fill=RULE, width=2)

    fw = (W - 2 * MARGIN - 2 * GAP) // 3
    fh = 148
    fy = 128
    for i, (tag, head, cap) in enumerate(FEATURES):
        draw_feature(d, MARGIN + i * (fw + GAP), fy, fw, fh, i, tag, head, cap)

    gy = fy + fh + GAP
    gh = 70
    gw = fw
    vgap = 8
    for r in range(9):
        for c in range(3):
            k = r * 3 + c
            if k >= len(STORIES):
                break
            tag, head, cap = STORIES[k]
            draw_cell(d, MARGIN + c * (gw + GAP), gy + r * (gh + vgap),
                      gw, gh, k + 4, tag, head, cap)

    foot = "30 stories  |  Every event above happened or was first reported on 27 November 2026"
    fw2 = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw2) / 2, 992), foot, font=F_FOOT, fill=(160, 170, 185))
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    build().save(path, format="PNG", optimize=True)
    print("wrote", path)


if __name__ == "__main__":
    main()
