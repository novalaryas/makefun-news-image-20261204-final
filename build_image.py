#!/usr/bin/env python3
"""Render entry.png: program-drawn broadsheet for Friday 4 December 2026.

Every word and shape is drawn by code with Pillow. The 43 stories come from
the verified dataset for news-image-20261204; nothing is invented here.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

INK = (18, 18, 20)
PAPER = (250, 248, 243)
RED = (178, 24, 24)
NAVY = (24, 52, 96)
TEAL = (14, 110, 110)
GOLD = (176, 124, 16)
GRAY = (105, 105, 108)
LIGHT = (236, 232, 222)
CONF = {"CONFIRMED": (22, 122, 54), "OFFICIAL": (24, 80, 160),
        "REPORTED": (150, 100, 10), "CLAIM": (160, 40, 40)}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrap(draw, text, fnt, x, y, width, fill, leading):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def center(draw, text, fnt, y, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text((x0 + (x1 - x0 - w) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- stories
# (headline, summary, source, confidence, region)
HEROES = [
    ("US employers shed 6,000 jobs; unemployment 4.0%",
     "Payrolls fell 6,000 vs +90,000 forecast; 178,000 left the labour force.",
     "BLS via Reuters", "CONFIRMED"),
    ("US F-16 down near Hormuz; pilot rescued by drone boat",
     "Pilot ejected off Oman, in good condition; Saronic Corsair made first pickup.",
     "CENTCOM; Reuters; WSJ", "CONFIRMED"),
    ("Lula warns Mercosur 'red line' crossed; Milei takes presidency",
     "Lula: Brazil may negotiate alone. Milei rejects veto on Argentina's deals.",
     "Reuters", "CONFIRMED"),
]

TEN = [
    ("Truck fire in Fujian tunnel kills 26",
     "Semi-trailer fire 15:50 UTC, Jikeng tunnel; driver detained.",
     "CCTV; Xinhua; Reuters", "CONFIRMED", "flame"),
    ("Papua unrest toll rises to 62, police say",
     "69 injured, 39 deaths in Wamena, 11,000+ displaced.",
     "AP; Indonesian police", "OFFICIAL", "people"),
    ("EU disburses EUR1.8bn defence aid to Ukraine",
     "Ninth payment under EUR90bn loan: air defence, drones, ammo.",
     "Kyiv Post (EC)", "OFFICIAL", "shield"),
    ("Hong Kong jury convicts three of Abby Choi murder",
     "Life sentences after 51-day trial; verdict near noon.",
     "Reuters; AP", "CONFIRMED", "scales"),
    ("India central bank hikes repo rate 50bp to 6%",
     "Inflation 6.09% breached ceiling; FY27 growth 7.5%.",
     "RBI via Hindu BusinessLine", "OFFICIAL", "bank"),
    ("Bolton sentenced to six months, fined $2.25m",
     "For unlawfully retaining national defence information.",
     "AP; Reuters", "CONFIRMED", "gavel"),
    ("November first month past 2C, Copernicus data show",
     "Averaged 2.05C above pre-industrial, a record first.",
     "Copernicus via AFP", "CONFIRMED", "thermo"),
    ("Tanker hit by projectile off Fujairah, crew injured",
     "UKMTO: unknown projectile 9nm east of Fujairah.",
     "UKMTO", "OFFICIAL", "ship"),
    ("TSMC breaks ground on fifth Arizona fab",
     "Phoenix ceremony with Trump; US total stays $265bn.",
     "TSMC; Reuters", "CONFIRMED", "chip"),
    ("Flooding raises health risks in Gaza tent camps",
     "Rains submerged shelters for ~1.4m displaced people.",
     "SCMP; CBS News", "CONFIRMED", "tent"),
]

# Remaining 30: (brief, source code, confidence initial)
BRIEFS = [
    ("UK-EU deal opens civilian missions to British experts", "EU PERSPECTIVES", "O"),
    ("European leaders meet in Paris on shadow fleet", "ABC; LE MONDE", "C"),
    ("Russia summons UK, French envoys over transcript", "ABC; FRANCE 24", "C"),
    ("Ukraine says it hit Sverdlov explosives plant", "REUTERS/ST", "K"),
    ("Germany receives fifth Poseidon submarine hunter", "DEFENSE NEWS", "R"),
    ("Looted bronzes handed back to China after Paris pull", "SCMP", "O"),
    ("Hezbollah 'day of rage' protests grip Lebanon, day 4", "JPOST; MEE", "C"),
    ("Grenade attack injures Lebanese soldiers", "AL JAZEERA", "R"),
    ("Huge crowd answers Sadr reform prayer call, Baghdad", "AL JAZEERA", "R"),
    ("Settlers vandalise Palestinian homes in Huwwara", "MEE", "R"),
    ("Senators subpoena Nvidia board after Huang testimony", "NPR", "R"),
    ("DoorDash: AI used to access delivery addresses", "BI (DOORDASH)", "O"),
    ("US stocks fall: S&P 500 -1.47%, Nasdaq -2.37%", "ONE TURN; HORIZON", "R"),
    ("Anthropic to join Nasdaq-100 after record IPO", "THE NEURON", "R"),
    ("Sara Duterte testifies, calls impeachment politicised", "SCMP", "C"),
    ("MiniMax shares surge 42% on M4 model debut", "SCMP", "R"),
    ("Seven hospitalised in Jurong Island silo fire", "BUSINESS TIMES", "R"),
    ("New Asia Forum closes in Bali, $194bn pipeline", "CAIXIN GLOBAL", "R"),
    ("Bougainville rejects Marape 15-year self-govt offer", "PACNEWS", "O"),
    ("Fiji court allows destruction of 644.5kg cocaine", "FIJI SUN/PACNEWS", "O"),
    ("Envoys of 20+ countries gather in Cairo on Sudan", "GRAND-STAR", "R"),
    ("Gambia campaigning ends, Barrow seeks third term", "AFP/NAMPA", "C"),
    ("Nigeria mobilises 50,000 youths for iDICE programme", "NAIRAMETRICS", "R"),
    ("Argentina probes sea contamination after PECOM fire", "EURONEWS", "R"),
    ("IMO net-zero shipping framework postponed to 2027", "SHIP & BUNKER", "C"),
    ("OECD raises 2026 global growth forecast to 3.2%", "EURONEWS (OECD)", "O"),
    ("Asia markets slide ahead of US jobs report", "INVESTINGLIVE", "R"),
    ("Google introduces MedGemma 2 healthcare AI model", "THE NEURON", "R"),
    ("Cyclist Paret-Peintre diagnosed with lymphoma", "TRENDMONEY", "O"),
    ("Tech giants agree 10 AI rules after meeting King", "BBC", "R"),
]

EXCLUDED = [
    "Kyiv Oasis mall strike kills five - Thu 3 Dec",
    "Sarov nuclear centre fire kills five - Thu eve 3 Dec",
    "WMO strongest El Nino warning - Thu 3 Dec",
    "Gonzalez returns to Venezuela - landed Thu 3 Dec",
    "Huang Senate hearing on chip smuggling - Thu 3 Dec",
    "EU asylum solidarity pool agreed - Thu 3 Dec",
]

REGIONS = [("Europe", 7), ("Middle East", 7), ("North America", 7),
           ("Asia-Pacific", 10), ("Africa", 3), ("Latin America", 2),
           ("Global", 4), ("Tech/Sport", 3)]
REGION_COLORS = [(24, 52, 96), (178, 24, 24), (22, 122, 54), (14, 110, 110),
                 (176, 124, 16), (120, 60, 160), (90, 90, 95), (200, 110, 20)]

NUMBERS = [("-6,000", "US NOV PAYROLLS"), ("4.0%", "US UNEMPLOYMENT"),
           ("26", "FUJIAN TUNNEL DEAD"), ("62", "PAPUA UNREST TOLL"),
           ("EUR1.8bn", "EU AID TO UKRAINE"), ("-1.47%", "S&P 500 FRIDAY")]

TIMELINE = [("04:00", "HK jury convicts three, Abby Choi case"),
            ("05:00", "India RBI hikes repo rate to 6%"),
            ("11:00", "Tanker hit off Fujairah"),
            ("13:30", "US payrolls fall 6,000"),
            ("15:50", "Fujian tunnel fire starts"),
            ("18:40", "Bolton sentenced, six months"),
            ("EVE", "Mercosur clash; Milei president")]


# ---------------------------------------------------------------- artwork
def hero_art(d, idx, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240), outline=INK, width=2)
    if idx == 0:  # falling jobs chart
        base = y + h - 14
        d.line([x + 12, base, x + w - 12, base], fill=INK, width=2)
        heights = [46, 40, 34, 22, 10]
        bw = (w - 40) // 5
        for i, bh in enumerate(heights):
            bx = x + 16 + i * bw
            d.rectangle([bx, base - bh, bx + bw - 6, base], fill=NAVY if i < 4 else RED)
        d.line([x + 16, y + 22, x + w - 20, base - 16], fill=RED, width=4)
        d.polygon([(x + w - 20, base - 16), (x + w - 34, base - 18), (x + w - 24, base - 30)], fill=RED)
        d.text((x + w - 72, y + 5), "-6,000", font=font(SANS_B, 15), fill=RED)
    elif idx == 1:  # jet + drone boat
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 175, 215))
        for i in range(5):
            wx = x + 10 + i * (w // 5)
            d.arc([wx, y + h - 30, wx + 34, y + h - 14], 0, 180, fill=(240, 248, 255), width=2)
        cx, cy = x + w // 2, y + 26
        d.polygon([(cx - 52, cy + 10), (cx + 40, cy - 8), (cx + 56, cy + 4), (cx - 30, cy + 16)], fill=INK)
        d.polygon([(cx - 6, cy + 8), (cx - 22, cy + 26), (cx + 10, cy + 12)], fill=INK)
        d.polygon([(cx - 48, cy + 8), (cx - 62, cy - 8), (cx - 38, cy + 2)], fill=RED)
        d.line([cx + 6, cy + 16, cx + 6, y + h - 34], fill=GRAY, width=2)
        d.ellipse([cx, y + h - 40, cx + 12, y + h - 28], fill=GOLD, outline=INK)
        bx = x + w - 66
        d.rectangle([bx, y + h - 40, bx + 48, y + h - 28], fill=TEAL, outline=INK)
        d.rectangle([bx + 18, y + h - 50, bx + 32, y + h - 40], fill=TEAL, outline=INK)
        d.text((x + 12, y + 6), "HORMUZ", font=font(SANS_B, 13), fill=NAVY)
    else:  # two flags, clash
        for fx, col, lab in ((x + 26, (22, 122, 54), "BRA"), (x + w - 66, (90, 160, 220), "ARG")):
            d.line([fx, y + 12, fx, y + h - 12], fill=INK, width=3)
            d.rectangle([fx, y + 12, fx + 40, y + 36], fill=col, outline=INK)
            d.text((fx + 4, y + 18), lab, font=font(SANS_B, 11), fill=(255, 255, 255))
        mx = x + w // 2
        d.polygon([(mx - 4, y + 30), (mx + 10, y + 30), (mx + 2, y + 46), (mx + 12, y + 46),
                   (mx - 6, y + 68), (mx - 2, y + 50), (mx - 12, y + 50)], fill=GOLD, outline=INK)
        d.text((x + 12, y + h - 24), "MONTEVIDEO", font=font(SANS_B, 12), fill=RED)


def icon(d, kind, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=LIGHT, outline=INK, width=1)
    c = x + s // 2
    if kind == "flame":
        d.polygon([(c, y + 5), (c + 9, y + s - 8), (c - 9, y + s - 8)], fill=(230, 110, 20))
        d.polygon([(c, y + 16), (c + 5, y + s - 8), (c - 5, y + s - 8)], fill=GOLD)
    elif kind == "people":
        for dx in (-10, 0, 10):
            d.ellipse([c + dx - 4, y + 9, c + dx + 4, y + 17], fill=NAVY)
            d.rectangle([c + dx - 5, y + 18, c + dx + 5, y + s - 6], fill=NAVY)
    elif kind == "shield":
        d.polygon([(c, y + 5), (c + 11, y + 10), (c + 11, y + 20), (c, y + s - 5),
                   (c - 11, y + 20), (c - 11, y + 10)], fill=NAVY)
        d.text((c - 5, y + 13), "E", font=font(SANS_B, 13), fill=(255, 255, 255))
    elif kind == "scales":
        d.line([c, y + 7, c, y + s - 8], fill=INK, width=2)
        d.line([c - 12, y + 11, c + 12, y + 11], fill=INK, width=2)
        d.polygon([(c - 12, y + 11), (c - 17, y + 20), (c - 7, y + 20)], fill=GOLD)
        d.polygon([(c + 12, y + 11), (c + 7, y + 20), (c + 17, y + 20)], fill=GOLD)
    elif kind == "bank":
        d.polygon([(c - 13, y + 14), (c + 13, y + 14), (c, y + 5)], fill=TEAL)
        for dx in (-9, -3, 3, 9):
            d.line([c + dx, y + 16, c + dx, y + s - 9], fill=TEAL, width=3)
        d.line([c - 13, y + s - 7, c + 13, y + s - 7], fill=INK, width=2)
    elif kind == "gavel":
        d.line([c - 10, y + s - 8, c + 4, y + 16], fill=(120, 80, 40), width=4)
        d.rectangle([c - 2, y + 7, c + 12, y + 15], fill=INK)
    elif kind == "thermo":
        d.rectangle([c - 3, y + 6, c + 3, y + s - 12], fill=(255, 255, 255), outline=INK)
        d.rectangle([c - 3, y + 12, c + 3, y + s - 12], fill=RED)
        d.ellipse([c - 7, y + s - 16, c + 7, y + s - 2], fill=RED, outline=INK)
    elif kind == "ship":
        d.polygon([(c - 14, y + s - 14), (c + 14, y + s - 14), (c + 9, y + s - 6), (c - 9, y + s - 6)], fill=NAVY)
        d.rectangle([c - 8, y + s - 22, c + 6, y + s - 14], fill=RED)
        d.line([c - 14, y + s - 4, c + 14, y + s - 4], fill=(120, 175, 215), width=2)
    elif kind == "chip":
        d.rectangle([c - 9, y + 10, c + 9, y + s - 10], fill=INK)
        d.rectangle([c - 4, y + 15, c + 4, y + s - 15], fill=GOLD)
        for dx in (-9, 0, 9):
            d.line([c + dx, y + 5, c + dx, y + 10], fill=INK, width=2)
            d.line([c + dx, y + s - 10, c + dx, y + s - 5], fill=INK, width=2)
    else:  # tent
        d.polygon([(c, y + 7), (c + 14, y + s - 8), (c - 14, y + s - 8)], fill=TEAL, outline=INK)
        d.polygon([(c, y + 18), (c + 6, y + s - 8), (c - 6, y + s - 8)], fill=INK)
        d.line([c - 14, y + s - 4, c + 14, y + s - 4], fill=(120, 175, 215), width=2)


# Simplified continent polygons in unit map space (lon/lat-ish).
CONTINENTS = [
    [(0.03, 0.18), (0.16, 0.08), (0.27, 0.12), (0.30, 0.24), (0.26, 0.34), (0.20, 0.42), (0.14, 0.40), (0.08, 0.32)],
    [(0.20, 0.46), (0.30, 0.48), (0.33, 0.60), (0.29, 0.78), (0.25, 0.86), (0.22, 0.66)],
    [(0.44, 0.16), (0.56, 0.12), (0.58, 0.24), (0.52, 0.30), (0.46, 0.28)],
    [(0.45, 0.34), (0.58, 0.34), (0.60, 0.50), (0.55, 0.68), (0.50, 0.66), (0.46, 0.50)],
    [(0.56, 0.12), (0.86, 0.10), (0.92, 0.22), (0.84, 0.36), (0.74, 0.44), (0.66, 0.52), (0.60, 0.38), (0.56, 0.26)],
    [(0.78, 0.58), (0.92, 0.58), (0.93, 0.72), (0.82, 0.74)],
]
PINS = [("1", 0.15, 0.26), ("2", 0.62, 0.30), ("3", 0.50, 0.20), ("4", 0.80, 0.30),
        ("5", 0.52, 0.48), ("6", 0.27, 0.62), ("7", 0.85, 0.52), ("8", 0.70, 0.44)]


def in_poly(px, py, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > py) != (y2 > py):
            xin = x1 + (py - y1) * (x2 - x1) / (y2 - y1)
            if px < xin:
                inside = not inside
    return inside


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 238, 246), outline=INK, width=2)
    step = 7
    gx = x + 4
    while gx < x + w - 3:
        gy = y + 4
        while gy < y + h - 3:
            u, v = (gx - x) / w, (gy - y) / h
            if any(in_poly(u, v, p) for p in CONTINENTS):
                d.ellipse([gx - 2, gy - 2, gx + 2, gy + 2], fill=(90, 120, 150))
            gy += step
        gx += step
    for label, u, v in PINS:
        px, py = x + u * w, y + v * h
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
        f = font(SANS_B, 11)
        tw = d.textlength(label, font=f)
        d.text((px - tw / 2, py - 6), label, font=f, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=4)
    M = 22  # margin
    inner = W - 2 * M

    # 1. Masthead + giant date + red lead
    center(d, "FRIDAY  -  43 STORIES  -  8 REGIONS  -  ALL TIMES UTC", font(SANS_B, 13), 10, GRAY)
    center(d, "THE WORLD ON FRIDAY", font(SERIF_B, 40), 28, INK)
    center(d, "4 DECEMBER 2026", font(SERIF_B, 46), 70, NAVY)
    d.line([M, 122, W - M, 122], fill=INK, width=3)
    lead = "US jobs shock -6,000  -  F-16 down near Hormuz, pilot rescued  -  Mercosur red-line clash"
    center(d, lead, font(SANS_B, 16), 128, RED)
    d.line([M, 150, W - M, 150], fill=INK, width=1)

    # 2. Day in numbers
    y = 156
    bw = inner // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = M + i * bw
        d.rectangle([x, y, x + bw - 6, y + 40], fill=LIGHT, outline=INK, width=1)
        f1 = font(SANS_B, 19 if len(num) <= 6 else 16)
        center(d, num, f1, y + 3, RED if i in (0, 2, 3, 5) else NAVY, x, x + bw - 6)
        center(d, lab, font(SANS_B, 8), y + 26, INK, x, x + bw - 6)

    # 3. Region bar
    y = 202
    d.text((M, y), "REGIONS:", font=font(SANS_B, 10), fill=INK)
    bx = M + 62
    avail = inner - 62
    total = sum(c for _, c in REGIONS)
    for i, (name, cnt) in enumerate(REGIONS):
        seg = int(avail * cnt / total)
        d.rectangle([bx, y, bx + seg - 2, y + 13], fill=REGION_COLORS[i])
        bx += seg
    legend = "  ".join(f"{n} {c}" for n, c in REGIONS)
    d.text((M + 62, y + 15), legend, font=font(SANS_B, 9), fill=INK)

    # 4. UTC timeline
    y = 234
    d.text((M, y), "UTC TIMELINE", font=font(SANS_B, 11), fill=NAVY)
    colw = inner // 4
    for i, (t, txt) in enumerate(TIMELINE):
        cx = M + (i % 4) * colw
        cy = y + 15 + (i // 4) * 15
        d.text((cx, cy), t, font=font(SANS_B, 9), fill=RED)
        d.text((cx + 34, cy), txt, font=font(SANS, 8), fill=INK)

    # 5. Three heroes
    y = 282
    d.line([M, y - 4, W - M, y - 4], fill=INK, width=2)
    cw = (inner - 16) // 3
    for i, (head, summ, src, conf) in enumerate(HEROES):
        x = M + i * (cw + 8)
        hero_art(d, i, x, y, cw, 74)
        hy = draw_wrap(d, head, font(SANS_B, 13), x, y + 78, cw, INK, 15)
        sy = draw_wrap(d, summ, font(SANS, 10), x, hy + 1, cw, (40, 40, 44), 12)
        d.ellipse([x, sy + 2, x + 8, sy + 10], fill=CONF[conf])
        d.text((x + 11, sy), f"{conf} - {src}", font=font(SANS_B, 8), fill=CONF[conf])

    # 6. Ten more illustrated stories (2 columns x 5 rows)
    y = 474
    d.line([M, y - 6, W - M, y - 6], fill=INK, width=2)
    d.text((M, y), "TEN MORE STORIES", font=font(SANS_B, 12), fill=NAVY)
    y += 18
    colw = (inner - 10) // 2
    for i, (head, summ, src, conf, kind) in enumerate(TEN):
        x = M + (i % 2) * (colw + 10)
        ry = y + (i // 2) * 42
        icon(d, kind, x, ry, 34)
        tx = x + 40
        d.text((tx, ry), head[:52], font=font(SANS_B, 10), fill=INK)
        d.text((tx, ry + 13), summ[:62], font=font(SANS, 9), fill=(45, 45, 48))
        d.ellipse([tx, ry + 26, tx + 7, ry + 33], fill=CONF[conf])
        d.text((tx + 10, ry + 25), f"{conf} - {src}"[:58], font=font(SANS_B, 7), fill=CONF[conf])

    # 7. Also on Friday briefs (30 remaining stories)
    y = 710
    d.line([M, y - 6, W - M, y - 6], fill=INK, width=2)
    d.text((M, y), "ALSO ON FRIDAY - 30 BRIEFS  (C=CONFIRMED O=OFFICIAL R=REPORTED K=CLAIM)",
           font=font(SANS_B, 11), fill=NAVY)
    y += 17
    colw = (inner - 10) // 2
    cmap = {"C": CONF["CONFIRMED"], "O": CONF["OFFICIAL"], "R": CONF["REPORTED"], "K": CONF["CLAIM"]}
    for i, (brief, code, ci) in enumerate(BRIEFS):
        x = M + (i % 2) * (colw + 10)
        ry = y + (i // 2) * 12
        d.ellipse([x, ry + 2, x + 6, ry + 8], fill=cmap[ci])
        line = f"{brief} [{code}]"
        bf = font(SANS, 8)
        while line and d.textlength(line, font=bf) > colw - 12:
            line = line[:-1]
        d.text((x + 9, ry), line, font=bf, fill=INK)

    # 8-10. Map, DATE CHECK, HOW SURE
    y = 914
    d.line([M, y - 6, W - M, y - 6], fill=INK, width=2)
    draw_map(d, M, y, 430, 92)
    d.rectangle([M, y + 80, M + 430, y + 92], fill=(228, 238, 246))
    d.text((M + 4, y + 81), "1 US  2 Hormuz  3 Europe  4 Fujian  5 Gaza  6 Mercosur  7 Papua  8 India",
           font=font(SANS_B, 8), fill=NAVY)
    fx = M + 442
    d.text((fx, y), "DATE CHECK - EXCLUDED (EARLIER DAY):", font=font(SANS_B, 9), fill=RED)
    for i, ex in enumerate(EXCLUDED):
        d.text((fx, y + 12 + i * 11), "- " + ex, font=font(SANS, 8), fill=INK)
    hy = y + 80
    d.text((fx, hy), "HOW SURE:", font=font(SANS_B, 9), fill=INK)
    hx = fx + 62
    for name in ("CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM"):
        d.ellipse([hx, hy + 2, hx + 8, hy + 10], fill=CONF[name])
        d.text((hx + 10, hy), name, font=font(SANS_B, 8), fill=CONF[name])
        hx += 12 + int(d.textlength(name, font=font(SANS_B, 8))) + 10
    d.text((fx, hy + 14), "43 stories total: 3 heroes + 10 + 30 briefs. No invented lines.",
           font=font(SANS, 8), fill=GRAY)

    img.save("entry.png", format="PNG", optimize=False)


if __name__ == "__main__":
    main()
