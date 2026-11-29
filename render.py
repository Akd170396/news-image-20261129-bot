#!/usr/bin/env python3
"""Render the front page for Sunday 29 November 2026 into entry.png.

All 40 stories below were first reported on 29 November 2026 (UTC), or
late on 28 November UTC when it was already the 29th across Asia-Pacific,
and were gathered from the day's wires and front pages: BBC, Reuters,
Al Jazeera, AP, CNA, ABC Australia and Indonesian media (see SOURCES.md).
Illustrations and the world map are simple geometric drawings; no
photographs are used.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 30, 30)
GREY = (90, 86, 78)
LIGHT = (233, 227, 209)
LAND = (198, 190, 164)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, maxw, leading, fill=INK, max_lines=None):
    lines = wrap(draw, text, font, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


BIG = [
    ("MYANMAR JUNTA AIR STRIKES HIT WEDDING AND SCHOOL; DOZENS DEAD",
     "Myanmar's military carried out air strikes on a wedding venue and a "
     "school, killing dozens of civilians in attacks reported across the "
     "country in recent days, residents and media said.",
     "BBC News", "burst"),
    ("SPAIN VOTES IN SNAP ELECTION; SANCHEZ FIGHTS FOR SURVIVAL",
     "Spaniards vote today in a snap general election that could end Pedro "
     "Sanchez's eight years in office; housing costs dominated a campaign "
     "the prime minister insists he can still win.",
     "Reuters / AP / Al Jazeera", "ballot"),
    ("BLAST BESIDE AFGHAN SCHOOL KILLS 10 STUDENTS, 100+ HURT",
     "An explosion beside a school in Afghanistan's Kunar province killed "
     "at least 10 students and injured more than 100, an official said; "
     "the Taliban blamed negligence at a nearby mining depot.",
     "BBC / Al Jazeera", "school"),
    ("ISRAELI STRIKE ON GAZA CLINIC KILLS TWO OF OUR STAFF, MSF SAYS",
     "Medecins Sans Frontieres said two of its staff were killed in an "
     "Israeli strike that directly hit its medical clinic in Gaza, the "
     "latest blow to the enclave's shattered health system.",
     "BBC / Al Jazeera", "clinic"),
]

BRIEFS = [
    ("Magnitude-5 quake shakes Los Angeles",
     "A magnitude 5 earthquake hit the LA area, spawning 40+ aftershocks; a pilot aborted a landing at LAX as the runway shook. (BBC)"),
    ("Netanyahu floats unity government",
     "Netanyahu proposes an Israeli unity government in which rival Gadi Eisenkot would serve as prime minister first. (BBC)"),
    ("Opposition holds Taipei in Taiwan vote",
     "Taiwan's opposition fended off a Beijing critic to hold the Taipei mayoralty in local elections watched closely by China. (BBC / Reuters)"),
    ("UK benefits systems hit by cyber attack",
     "Britain's DWP confirms a cyber attack forced pension and benefits systems offline; payments are said to be unaffected. (BBC / Reuters)"),
    ("OpenAI counter-sues Apple",
     "OpenAI has counter-sued Apple over alleged theft of trade secrets for its hardware plans; Apple denies the claims. (BBC)"),
    ("Macy's parade returns at last",
     "New York's 100th Macy's Thanksgiving Day Parade finally marched after the storm forced a historic postponement. (BBC)"),
    ("Duterte murder trial reopens old wounds",
     "The ex-president's murder trial re-opens memories of the Philippines' violent drug war for thousands of victims' families. (BBC)"),
    ("Falklands drilling bid by Argentina fails",
     "A court rejected Argentina's request to stop British oil activity near the Falkland Islands. (BBC / Al Jazeera)"),
    ("Black Friday online sales hit a record",
     "US Black Friday online spending rose 11% to a record $13.1 billion as shoppers hunted bargains. (Reuters)"),
    ("Victoria rejects Labor in state election",
     "Australia's Victoria election: a Wilson win called a 'catastrophic rejection' of Labor as the Greens hail a historic result. (ABC Australia)"),
    ("UN rapporteur barred by Costa Rica",
     "Costa Rica barred UN rapporteur Francesca Albanese from entering to receive an honour; she travelled on to Mexico. (BBC / Reuters)"),
    ("Cyclone seeds threaten Indonesian waters",
     "Indonesia's BMKG warns two tropical cyclone seeds near Sumatra and Kalimantan could bring extreme weather. (Indonesian media)"),
]

LINERS = [
    "Zelensky questions the 'strange' Trump-Putin friendship in a BBC interview (BBC)",
    "Trump and Putin set to meet in Alaska today on a Ukraine ceasefire (wires)",
    "Brentford thrash Man Utd 4-0; Pochettino's home debut turns sour (Reuters)",
    "Real Madrid stunned at home by Alaves; Bellingham sent off (Reuters)",
    "Sosa seals Palmeiras' fourth Libertadores crown over Estudiantes (Reuters)",
    "Russell beats champion Antonelli to Qatar Grand Prix pole (Reuters)",
    "New Zealand dig deep to beat England 26-8 in third-place playoff (Reuters)",
    "Alcaraz stars as Spain reach the Davis Cup final; GB miss out (BBC)",
    "Lazio win 2-1 at Torino to stretch Serie A lead; Inter beat Genoa (Reuters)",
    "PSG extend Ligue 1 lead as Lens's five-goal Sima steals the show (Reuters)",
    "Bayern held as Kimmich sees red; Paderborn rout Schalke 8-1 (Reuters)",
    "Rangers go top on Naderi's 99th-minute penalty retake v Falkirk (BBC)",
    "Five-try Ireland beat Australia to end the year on a high (BBC)",
    "Kabayel makes quick work of Hysa to keep the WBC heavyweight belt (Reuters)",
    "Two American Airlines jets clip wings at Reagan airport; none hurt (BBC)",
    "Iowa: no elevated lead in water after explosion, EPA finds (BBC)",
    "Eight killed in Peruvian military helicopter crash (BBC)",
    "Greece retrieves two dead migrants, rescues 41 near Crete (Reuters)",
    "14 migrants found dead after boat rescue near the Canary Islands (Reuters)",
    "Saudi Arabia intercepts missiles; Houthis CLAIM Riyadh airport hit (Reuters)",
    "Tanker ablaze in the Strait of Hormuz as Yemen fighting flares (Guardian live)",
    "Iran's rial sinks to a record low near 3 million per dollar (Reuters)",
    "Trump-backed World Liberty crypto token halves in overnight trade (Reuters)",
    "Harry's surprise visit to the King leads Britain's Sunday papers (BBC)",
]

# (label, lon, lat)
PINS = [
    ("Myanmar", 96, 20), ("Madrid", -4, 40), ("Kunar", 71, 35),
    ("Gaza", 34, 31), ("Los Angeles", -118, 34), ("Taipei", 121, 25),
    ("London", 0, 51), ("Jakarta", 107, -6), ("Melbourne", 145, -38),
    ("Riyadh", 47, 25), ("Lima", -77, -12), ("Wellington", 175, -41),
]

# Simplified continent outlines as (lon, lat) polygons.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-80, 73), (-75, 62), (-65, 60), (-55, 52), (-60, 46), (-70, 44),
     (-74, 40), (-76, 35), (-80, 32), (-80, 26), (-84, 22), (-90, 20),
     (-97, 16), (-105, 20), (-110, 24), (-117, 33), (-122, 37), (-124, 46),
     (-130, 55), (-150, 60), (-165, 60)],
    [(-97, 16), (-92, 15), (-86, 13), (-83, 9), (-79, 9), (-77, 4),
     (-80, -3), (-81, -6), (-77, -12), (-70, -18), (-70, -23), (-70, -30),
     (-71, -38), (-73, -44), (-74, -50), (-69, -54), (-66, -55), (-68, -50),
     (-65, -45), (-62, -41), (-58, -34), (-52, -32), (-41, -23), (-39, -18),
     (-35, -9), (-38, -5), (-44, -3), (-50, 0), (-53, 4), (-59, 8),
     (-62, 10), (-68, 11), (-72, 12), (-77, 8), (-83, 9), (-86, 13)],
    [(-17, 15), (-10, 29), (-6, 35), (0, 36), (10, 37), (20, 32), (30, 31),
     (32, 31), (35, 28), (38, 22), (40, 15), (43, 12), (48, 11), (51, 12),
     (44, 0), (41, -8), (40, -16), (38, -22), (35, -28), (32, -29),
     (27, -33), (20, -35), (17, -32), (15, -27), (13, -18), (12, -10),
     (13, -2), (9, 4), (-2, 5), (-8, 5), (-13, 8), (-17, 12)],
    [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-5, 48), (0, 49), (2, 51),
     (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64),
     (14, 67), (18, 69), (25, 71), (31, 70), (40, 68), (45, 66), (40, 64),
     (35, 60), (30, 60), (28, 59), (24, 58), (21, 56), (19, 55), (18, 56),
     (14, 54), (10, 54), (6, 53), (3, 51), (-2, 50), (-5, 48), (-2, 47),
     (-2, 44)],
    [(-5, 50), (-3, 53), (-5, 55), (-3, 57), (-2, 58), (-5, 58), (-8, 55),
     (-8, 54), (-6, 52), (-5, 51)],
    [(28, 41), (30, 46), (30, 55), (35, 60), (40, 64), (50, 68), (65, 69),
     (80, 73), (95, 76), (110, 74), (125, 72), (140, 72), (155, 71),
     (169, 69), (178, 66), (172, 64), (162, 60), (157, 52), (150, 44),
     (141, 40), (140, 36), (135, 35), (130, 33), (127, 35), (126, 39),
     (122, 38), (121, 32), (120, 27), (117, 25), (110, 20), (108, 15),
     (107, 10), (104, 3), (101, 6), (99, 10), (98, 15), (95, 16), (92, 21),
     (89, 22), (86, 20), (82, 16), (80, 13), (77, 8), (75, 13), (72, 19),
     (69, 22), (66, 25), (61, 25), (57, 27), (54, 26), (51, 28), (49, 30),
     (47, 30), (44, 29), (42, 20), (40, 15), (39, 21), (35, 28), (36, 36),
     (30, 36), (27, 37)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44),
     (140, 45), (138, 39), (135, 34), (132, 33)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -30), (153, -25), (151, -24), (146, -19), (142, -15), (142, -11),
     (140, -17), (136, -15), (135, -12), (132, -11), (130, -12), (126, -14),
     (122, -17), (118, -20)],
    [(167, -45), (170, -43), (173, -41), (174, -39), (176, -38), (174, -37),
     (172, -40), (170, -42), (168, -46)],
    [(95, 5), (100, 0), (105, -5), (110, -3), (115, -2), (120, -3),
     (125, -1), (131, -3), (136, -2), (141, -3), (141, -8), (136, -7),
     (131, -8), (125, -9), (120, -10), (115, -8), (110, -7), (105, -6),
     (100, -2), (96, 2)],
]


def draw_icon(draw, kind, x, y, s):
    if kind == "burst":  # rooftops under a burst
        for i, h in enumerate((16, 28, 20, 32, 14)):
            bx = x + 2 + i * (s // 5)
            draw.rectangle([bx, y + s - 8 - h, bx + 9, y + s - 8], outline=INK, width=2)
        cx, cy = x + s - 12, y + 8
        for dx, dy in ((0, -6), (5, -4), (6, 2), (3, 6), (-3, 6), (-6, 2), (-5, -4)):
            draw.line([(cx, cy), (cx + dx, cy + dy)], fill=RED, width=2)
    elif kind == "ballot":  # ballot box with a paper going in
        draw.rectangle([x + 8, y + 22, x + s - 8, y + s - 6], outline=INK, width=2)
        draw.line([(x + 16, y + 30), (x + s - 16, y + 30)], fill=INK, width=2)
        draw.rectangle([x + s // 2 - 9, y + 2, x + s // 2 + 9, y + 26], outline=INK, width=2)
        draw.line([(x + s // 2 - 5, y + 8), (x + s // 2 + 2, y + 8)], fill=RED, width=2)
        draw.line([(x + s // 2 - 5, y + 13), (x + s // 2 + 5, y + 13)], fill=INK, width=1)
    elif kind == "school":  # schoolhouse with a flag
        draw.rectangle([x + 8, y + 20, x + s - 8, y + s - 6], outline=INK, width=2)
        draw.polygon([(x + 4, y + 20), (x + s - 4, y + 20), (x + s // 2, y + 8)], outline=INK)
        draw.line([(x + s // 2, y + 8), (x + s // 2, y + 0)], fill=INK, width=2)
        draw.polygon([(x + s // 2, y + 0), (x + s // 2 + 10, y + 3), (x + s // 2, y + 6)], fill=RED)
        draw.rectangle([x + s // 2 - 5, y + s - 20, x + s // 2 + 5, y + s - 6], outline=INK, width=2)
    else:  # clinic: a cross in a circle over a bed line
        cx, cy, r = x + s // 2, y + 18, 13
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=2)
        draw.line([(cx, cy - 8), (cx, cy + 8)], fill=RED, width=4)
        draw.line([(cx - 8, cy), (cx + 8, cy)], fill=RED, width=4)
        draw.line([(x + 6, y + s - 14), (x + s - 6, y + s - 14)], fill=INK, width=2)
        draw.line([(x + 10, y + s - 14), (x + 10, y + s - 6)], fill=INK, width=2)
        draw.line([(x + s - 10, y + s - 14), (x + s - 10, y + s - 6)], fill=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 22  # margin

    # ---- masthead ----
    d.text((W // 2, 4), "THE WORLD TODAY", font=F(SERIFB, 52), fill=INK, anchor="ma")
    d.line([(M, 68), (W - M, 68)], fill=INK, width=3)
    d.text((W // 2, 74), "Sunday, 29 November 2026", font=F(SERIFB, 30), fill=RED, anchor="ma")
    d.text((W // 2, 110), "40 STORIES  ·  ONE DAY  ·  EVERY CONTINENT  ·  ALL FIRST REPORTED TODAY",
           font=F(SANSB, 13), fill=GREY, anchor="ma")
    d.line([(M, 130), (W - M, 130)], fill=INK, width=1)

    # ---- big stories: 2 x 2 ----
    top, bh, bw = 136, 122, (W - 2 * M - 12) // 2
    for i, (head, body, src, icon) in enumerate(BIG):
        x = M + (i % 2) * (bw + 12)
        y = top + (i // 2) * (bh + 6)
        d.rectangle([x, y, x + bw, y + bh], fill=(252, 250, 243), outline=INK, width=1)
        draw_icon(d, icon, x + 8, y + 10, 52)
        tx = x + 68
        yy = text_block(d, tx, y + 8, head, F(SERIFB, 15), bw - 76, 18, max_lines=3)
        text_block(d, tx, yy + 2, body, F(SERIF, 11), bw - 76, 14, max_lines=4)
        d.text((x + bw - 6, y + bh - 6), src, font=F(SANS, 9), fill=GREY, anchor="rs")

    # ---- world map band ----
    my = top + 2 * bh + 12
    d.rectangle([M, my, W - M, my + 148], fill=LIGHT, outline=INK, width=1)
    d.text((M + 8, my + 4), "THE DAY ON THE MAP — WHERE TODAY HAPPENED", font=F(SANSB, 12), fill=INK)
    mw, mh = 600, 118
    mx0, my0 = M + 10, my + 24

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * mw, my0 + (78 - lat) / 136 * mh)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND)
    for label, lon, lat in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))
    lx = mx0 + mw + 16
    d.text((lx, my + 22), "PINNED:", font=F(SANSB, 11), fill=INK)
    for j, (label, _, _) in enumerate(PINS):
        cx = lx + (j // 6) * 150
        cy = my + 40 + (j % 6) * 16
        d.text((cx, cy), "· " + label, font=F(SANS, 11), fill=INK)

    # ---- briefs: 3 columns x 4 ----
    by = my + 156
    d.line([(M, by - 4), (W - M, by - 4)], fill=INK, width=2)
    d.text((M, by), "IN BRIEF", font=F(SERIFB, 16), fill=INK)
    by += 22
    cw = (W - 2 * M - 24) // 3
    for i, (head, body) in enumerate(BRIEFS):
        x = M + (i % 3) * (cw + 12)
        y = by + (i // 3) * 50
        yy = text_block(d, x, y, head, F(SANSB, 12), cw, 15, max_lines=1)
        text_block(d, x, yy, body, F(SANS, 10), cw, 12, max_lines=2)

    # ---- one-liners: 2 columns x 12 ----
    ly = by + 4 * 50 + 4
    d.line([(M, ly - 4), (W - M, ly - 4)], fill=INK, width=2)
    d.text((M, ly), "ALSO TODAY — 24 MORE STORIES", font=F(SERIFB, 16), fill=INK)
    ly += 22
    cw2 = (W - 2 * M - 16) // 2
    f9 = F(SANS, 9)
    for i, line in enumerate(LINERS):
        x = M + (i // 12) * (cw2 + 16)
        y = ly + (i % 12) * 13
        t = "• " + line
        while d.textlength(t, font=f9) > cw2 and len(t) > 10:
            t = t[:-1]
        d.text((x, y), t, font=f9, fill=INK)

    # ---- footer: timeline + date check ----
    fy = ly + 12 * 13 + 6
    d.rectangle([M, fy, W - M, fy + 28], fill=INK)
    tl = ("THE DAY IN UTC:  ~00:00 Spain wakes to election day, Alaska summit ahead  ·  ~01:00 MSF "
          "reports two staff killed in Gaza  ·  ~01:50 magnitude-5 quake shakes Los Angeles  ·  "
          "~02:00 Taiwan counts its local-election votes  ·  morning: Myanmar strike toll rises")
    text_block(d, M + 8, fy + 4, tl, F(SANSB, 10), W - 2 * M - 16, 11, fill=PAPER, max_lines=2)
    fy2 = fy + 34
    d.line([(M, fy2), (W - M, fy2)], fill=INK, width=1)
    foot = ("DATE CHECK: every story above was first reported on Sunday 29 November 2026 (UTC), or late "
            "28 Nov UTC when it was already the 29th across Asia-Pacific. Left out as earlier news: the "
            "Kuwait drone attack that killed two Italians (27 Nov) and the Jazan refinery strike (26 Nov). "
            "Claims are tagged CLAIM; the Houthi airport claim is unconfirmed.")
    text_block(d, M, fy2 + 3, foot, F(SANS, 10), W - 2 * M, 11, fill=GREY, max_lines=3)

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
