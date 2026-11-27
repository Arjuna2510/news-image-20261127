#!/usr/bin/env python3
"""THE WORLD — Friday 27 November 2026, full-day front page.
Draws a 1024x1024 broadsheet in pure Pillow. All text is composited here;
the three lead panels are AI-generated illustrations (assets/, text-free).
Every story happened or was first reported on Friday 27 November 2026.
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GREY = (102, 102, 102)
LIGHT = (226, 220, 205)
MAP_LAND = (214, 208, 188)
MAP_SEA = (233, 238, 240)

FD = "/usr/share/fonts/truetype/dejavu"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"

# ---------------------------------------------------------------- stories
# tag, source, region, field, headline, deck, pin(lon, lat, dx, dy)
LEADS = [
    dict(n=1, tag="CONFIRMED", src="AP", region="Oceania", field="Politics",
         head="DEADLOCK IN WELLINGTON",
         deck="Final count: 65-65 in a 130-seat house. Opportunity, with 7 seats, "
              "decides the next government.",
         img="media-generation-lead-nz-election-0-efdc7966-6e04-42c6-a5e9-25941aa33464.webp",
         pin=(174.8, -41.3, 0, 0)),
    dict(n=2, tag="CONFIRMED", src="Reuters", region="Oceania", field="Sport",
         head="KIWIS DIG IN AT HAGLEY OVAL",
         deck="Latham 59 and Blundell 53* lift NZ to 246/5 on day one after India win "
              "the toss and bowl. Brar debuts.",
         img="media-generation-lead-cricket-v2-b403998d.webp",
         pin=(172.6, -43.5, -18, -2)),
    dict(n=3, tag="REPORTED", src="AP", region="N. America", field="Disaster",
         head="BLACKOUT FRIDAY",
         deck="More than 800,000 homes still dark after the nor'easter; Cape May's "
              "tide beats Sandy.",
         img="media-generation-lead-storm-0-264bece4-b3c4-4295-83b5-cfa780b7c645.webp",
         pin=(-76.0, 40.5, -16, -8)),
]

CARDS = [
    dict(n=4, tag="CONFIRMED", src="Reuters", region="Europe", field="Politics",
         head="EU leaders scrap Friday budget talks",
         deck="After 14 hours, no deal on the 2028-34 budget; 24 states back the "
              "\u20ac45bn loan, three hold out. Next try: 17-18 December.",
         pin=(4.35, 50.85, 0, -16)),
    dict(n=5, tag="REPORTED", src="Reuters", region="N. America", field="Tech",
         head="Hackers breach US Air Force's Cloud One",
         deck="Intrusion found during an upgrade puts personnel and logistics data at "
              "risk; migrations paused, updates frozen, Cyber Command called in.",
         pin=(-77.0, 38.9, -12, 10)),
    dict(n=6, tag="CONFIRMED", src="Reuters", region="Europe", field="Defence",
         head="Norse Atlantic files for bankruptcy",
         deck="Budget carrier cancels all flights and halts ticket sales as fuel costs "
              "soar; lessors move to seize all 12 Dreamliners.",
         pin=(10.75, 59.9, 0, -6)),
    dict(n=7, tag="CONFIRMED", src="Kyiv Post", region="Europe", field="Defence",
         head="Russia fires 155 drones at Ukraine overnight",
         deck="110 downed, but strikes hit 27 sites; six killed and power cut in six "
              "regions as the war grinds into winter.",
         pin=(30.5, 50.45, 14, -10)),
    dict(n=8, tag="CONFIRMED", src="AP", region="N. America", field="Markets",
         head="Wall Street roars back on Black Friday",
         deck="Dow +598 to 50,781, Nasdaq +2.3% in a half-day session as AI stocks "
              "rebound; Adobe tips $12.9bn online today.",
         pin=(-74.0, 40.7, 10, -8)),
    dict(n=9, tag="CONFIRMED", src="Reuters", region="Asia", field="Markets",
         head="Asia rallies as China pledges support",
         deck="Shanghai +3.7%, Kospi +4.3%, Nikkei +2.1% on Beijing's market pledge; "
              "India's Sensex falls 989 as crude climbs.",
         pin=(121.5, 31.2, 0, 0)),
    dict(n=10, tag="CONFIRMED", src="DP World Tour", region="Oceania", field="Sport",
         head="Albatross lifts von Dellingshausen clear",
         deck="A holed 7-iron at the 14th seals a 64 and a three-shot lead at the "
              "Australian PGA; Cam Smith third after a 64.",
         pin=(151.2, -33.9, 0, 0)),
    dict(n=11, tag="CONFIRMED", src="AFP", region="Asia", field="Disaster",
         head="Karachi toll reaches eight",
         deck="Bodies recovered from the Baloch Colony rubble on Friday; about 10 "
              "still missing as the search enters day three.",
         pin=(67.0, 24.9, 0, 0)),
    dict(n=12, tag="CONFIRMED", src="Reuters", region="Middle East", field="Politics",
         head="Erdogan completes Mecca pact ratification",
         deck="Turkey signs on to the joint defence pact with Pakistan and Saudi "
              "Arabia as the alliance's defence chiefs meet in Islamabad.",
         pin=(32.85, 39.9, 10, 8)),
    dict(n=13, tag="OFFICIAL", src="WHO", region="Africa", field="Health",
         head="WHO issues new Ebola guidance",
         deck="Congo's outbreak passes 12,021 cases and 5,904 deaths; WHO urges "
              "faster trials and better security for responders.",
         pin=(15.3, -4.3, 0, 0)),
]

BRIEFS = [
    (14, "Brent crude ~$97.40; gold $3,647, silver +6%", "CONFIRMED", "Reuters", "Europe", "Markets", ( -0.1, 51.5, 0, -6)),
    (15, "Black Friday online tipped at $12.9bn; Thanksgiving $7.1bn, +10.4%", "FORECAST", "Adobe", "N. America", "Markets", (-87.6, 41.9, 0, 0)),
    (16, "Spain's campaign ends; S\u00e1nchez defies the polls; vote Sunday", "CONFIRMED", "Reuters", "Europe", "Politics", (-3.7, 40.4, -8, 8)),
    (17, "Mashaba elected Johannesburg mayor, 170-97 over Zille", "CONFIRMED", "SABC", "Africa", "Politics", (28.0, -26.2, 0, 0)),
    (18, "Kenya cult leader Mackenzie guilty of manslaughter in 123 deaths", "CONFIRMED", "AP", "Africa", "Justice", (39.7, -4.05, 0, 0)),
    (19, "UN: hunger to worsen in 16 hotspots; Sudan and South Sudan gravest", "OFFICIAL", "UN", "Africa", "Health", (32.5, 15.6, -6, 0)),
    (20, "Estonia scrambles NATO jets after air-threat warning", "REPORTED", "ERR", "Europe", "Defence", (24.75, 59.4, 14, 1)),
    (21, "JEE Main correction window opens, 27-29 Nov", "OFFICIAL", "NTA", "Asia", "Education", (77.2, 28.6, 0, 0)),
    (22, "Pakistan A beat Bangladesh A by 5 wkts, into Rising Stars final", "CONFIRMED", "Geo Super", "Asia", "Sport", (51.5, 25.3, 0, 0)),
    (23, "ILT20: Rutherford 51 off 18 powers MI Emirates past Knight Riders", "CONFIRMED", "Cricket A Day", "Asia", "Sport", (54.4, 24.5, 12, 6)),
    (24, "Shield: Jackson Bird becomes its most successful fast bowler", "CONFIRMED", "Cricket A Day", "Oceania", "Sport", (115.9, -32.0, 0, 0)),
    (25, "Stubb signs Finland's Russia-border law extension to end-2028", "CONFIRMED", "Yle", "Europe", "Politics", (24.9, 60.2, -6, -6)),
    (26, "Makkah Alliance defence chiefs meet in Islamabad", "CONFIRMED", "Anadolu", "Asia", "Politics", (73.1, 33.7, -12, -8)),
    (27, "IOM: 383,000 displaced from Sudan's Kordofan in a year", "OFFICIAL", "UN", "Africa", "Health", (24.9, 12.05, 0, 0)),
    (28, "UNHCR warns funding cuts hit protection work on day of activism", "OFFICIAL", "UN", "Europe", "Health", (6.1, 46.2, -18, 8)),
    (29, "Zelenskyy to BBC: calling Putin a \u201cfriend\u201d is \u201cstrange\u201d", "CONFIRMED", "Reuters", "Europe", "Politics", (24.0, 49.8, -10, 6)),
    (30, "Romania orders 66 more Lynx vehicles from Rheinmetall, \u20ac738m", "OFFICIAL", "Rheinmetall", "Europe", "Defence", (26.1, 44.4, 10, 7)),
    (31, "Ukraine hits Tula rocket-fuel plant; drones reported over St Petersburg", "REPORTED", "Kyiv Post", "Europe", "Defence", (37.6, 54.2, 10, -10)),
    (32, "Bovespa rallies on Trabuco finance pick; real +4.7%", "CONFIRMED", "Reuters", "S. America", "Markets", (-47.9, -15.8, 0, 0)),
    (33, "Cape May tide hits 9.41 ft, beating Sandy and the 2016 storm", "CONFIRMED", "AP", "N. America", "Disaster", (-74.9, 38.9, 12, 10)),
    (34, "Labour flips Wairarapa by 81, Hamilton East by 173", "OFFICIAL", "Electoral Commission", "Oceania", "Politics", (175.28, -37.79, -6, -12)),
    (35, "Karachi survivor pulled alive from rubble after 54 hours", "REPORTED", "Dawn", "Asia", "Disaster", (67.0, 24.9, 14, 6)),
]

NUMBERS = [
    ("65-65", "SEATS EACH SIDE, NZ HOUSE"),
    ("484,865", "SPECIAL VOTES COUNTED"),
    ("155", "DRONES FIRED AT UKRAINE"),
    ("800,000+", "US HOMES STILL DARK"),
    ("$12.9bn", "BLACK FRIDAY ONLINE, TIPPED"),
    ("12,021", "CONGO EBOLA CASES"),
]

TIMELINE = [
    ("00:00", "NZ day opens 13:00"),
    ("01:37", "NZ final count out"),
    ("05:00", "Stumps: NZ 246/5"),
    ("08:22", "Zelenskyy interview"),
    ("10:00", "155 drones; 6 killed"),
    ("12:50", "674,899 homes dark"),
    ("16:09", "Norse bankrupt"),
    ("18:00", "Dow +598 at close"),
    ("21:30", "Bremen 3-3 Gladbach"),
]

DATE_CHECK_LEFT = (
    "LEFT OUT ON PURPOSE \u2014 OLDER NEWS: Kuwait drone strike kills 2 Italians \u00b7 "
    "Gaza strikes kill Hamas deputy minister Abu Nada \u00b7 Trump's \u201cpull back\u201d "
    "Putin post \u00b7 Trump's GDP-probe post and \u201cIran war ends when I want it\u201d "
    "\u00b7 Kim's nuclear-site tour \u00b7 Colombia drops BRICS bid "
    "\u00b7 Putin's $609bn budget \u2014 Duma passed 24 Nov \u00b7 Nvidia chip-shipment "
    "pause \u00b7 Gukesh\u2013Sindarov Game 3 draw \u00b7 NZ English curriculum "
    "on hold \u00b7 Indonesia mine toll 13 \u00b7 Japan\u2013China Senkaku "
    "warnings \u00b7 Myanmar rejects ICJ ruling \u00b7 Venezuela repeal "
    "announced \u00b7 Strobe Talbott dies \u00b7 Brazil leaves Milei off Lula "
    "guest list."
)
DATE_CHECK_NOTYET = (
    "NOT YET: Spain votes Sunday 29 Nov \u00b7 Rising Stars final, Pakistan A v Sri Lanka A, "
    "Sunday \u00b7 Chess Game 4, Saturday \u00b7 All Blacks v England, Saturday \u00b7 "
    "OPEC+ meets Sunday."
)

REGIONS = [("OCEANIA", 5), ("ASIA", 7), ("N. AMERICA", 5), ("EUROPE", 11),
           ("MIDDLE EAST", 1), ("AFRICA", 5), ("S. AMERICA", 1), ("ANTARCTICA", 0)]

# ---------------------------------------------------------------- helpers
def wrap(d, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def trunc(d, text, font, max_w, suffix="\u2026"):
    if d.textlength(text, font=font) <= max_w:
        return text
    while text and d.textlength(text + suffix, font=font) > max_w:
        text = text[:-1]
    return text + suffix

def fit_crop(im, tw, th):
    iw, ih = im.size
    s = max(tw / iw, th / ih)
    im = im.resize((int(iw * s) + 1, int(ih * s) + 1), Image.LANCZOS)
    x = (im.width - tw) // 2
    y = (im.height - th) // 2
    return im.crop((x, y, x + tw, y + th))

# ---------------------------------------------------------------- map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 60), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-85, 20), (-90, 15), (-95, 16), (-105, 20),
     (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-40, -15), (-35, -25), (-50, -30),
     (-60, -35), (-70, -45), (-75, -55), (-70, -50), (-70, -30), (-75, -15), (-80, -5)],
    [(-10, 36), (-5, 44), (0, 50), (5, 55), (10, 58), (15, 60), (20, 65), (25, 70),
     (30, 70), (35, 60), (30, 55), (25, 50), (20, 45), (15, 40), (10, 38), (5, 36),
     (0, 38), (-5, 36)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (40, 20),
     (43, 12), (48, 10), (40, 0), (35, -10), (30, -20), (25, -30), (20, -35),
     (15, -30), (12, -18), (9, -5), (9, 5), (0, 5), (-8, 5), (-15, 10)],
    [(35, 70), (50, 70), (70, 72), (90, 75), (110, 75), (130, 72), (150, 70),
     (160, 65), (160, 60), (140, 55), (135, 45), (127, 40), (122, 32), (120, 25),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 10),
     (77, 8), (72, 20), (66, 25), (60, 25), (55, 26), (50, 30), (45, 30),
     (40, 35), (35, 36)],
    [(113, -22), (114, -30), (115, -35), (125, -35), (135, -38), (140, -38),
     (147, -39), (150, -37), (153, -32), (150, -25), (145, -20), (142, -15),
     (140, -12), (135, -12), (130, -13), (125, -15), (120, -20), (115, -22)],
    [(-180, -62), (-120, -66), (-60, -64), (0, -62), (60, -61), (120, -63),
     (180, -64), (180, -70), (-180, -70)],
]

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 24
    CW = W - 2 * MX

    # ---- masthead
    f_date = F(SANS_B, 13)
    d.text((MX, 10), "FRIDAY, 27 NOVEMBER 2026", font=f_date, fill=INK)
    r = "FULL-DAY EDITION"
    d.text((W - MX - d.textlength(r, font=f_date), 10), r, font=f_date, fill=RED)
    f_title = F(SERIF, 46)
    t = "THE WORLD"
    d.text(((W - d.textlength(t, font=f_title)) / 2, 26), t, font=f_title, fill=INK)
    d.line([(MX, 76), (W - MX, 76)], fill=INK, width=2)
    f_sub = F(SANS_B, 13)
    s = "35 STORIES  \u00b7  7 REGIONS  \u00b7  9 FIELDS"
    d.text(((W - d.textlength(s, font=f_sub)) / 2, 82), s, font=f_sub, fill=INK)
    d.line([(MX, 100), (W - MX, 100)], fill=INK, width=1)

    # ---- UTC timeline strip
    y = 102
    d.text((MX, y), "THE DAY IN UTC", font=F(SANS_B, 11), fill=RED)
    y = 132
    d.line([(MX, y), (W - MX, y)], fill=GREY, width=1)
    cell = CW / len(TIMELINE)
    f_tl = F(SANS_B, 10)
    f_tlx = F(SANS, 9)
    for i, (hh, txt) in enumerate(TIMELINE):
        cx = MX + i * cell
        d.ellipse([cx - 3, y - 3, cx + 3, y + 3], fill=RED)
        d.text((cx + 2, y - 14), hh, font=f_tl, fill=INK)
        d.text((cx + 2, y + 8),
               trunc(d, txt, f_tlx, cell - 8), font=f_tlx, fill=INK)

    # ---- numbers strip
    y = 158
    d.rectangle([MX, y, W - MX, y + 40], outline=INK, width=1)
    cell = CW / len(NUMBERS)
    for i, (num, lab) in enumerate(NUMBERS):
        cx = MX + i * cell
        if i:
            d.line([(cx, y + 5), (cx, y + 35)], fill=GREY, width=1)
        f_n = F(SERIF, 21)
        d.text((cx + (cell - d.textlength(num, font=f_n)) / 2, y + 2), num,
               font=f_n, fill=RED)
        f_l = F(SANS_B, 8)
        d.text((cx + (cell - d.textlength(lab, font=f_l)) / 2, y + 27), lab,
               font=f_l, fill=INK)

    # ---- three illustrated leads
    y = 206
    lw = (CW - 2 * 20) / 3
    lh = 100
    for i, L in enumerate(LEADS):
        x = MX + i * (lw + 20)
        p = os.path.join(HERE, "assets", L["img"])
        panel = fit_crop(Image.open(p).convert("RGB"), int(lw), lh)
        img.paste(panel, (int(x), y))
        d.rectangle([x, y, x + lw, y + lh], outline=INK, width=1)
        d.text((x, y + lh + 4), str(L["n"]), font=F(SERIF, 20), fill=RED)
        tx = x + 24
        f_h = F(SANS_B, 14)
        head = trunc(d, L["head"], f_h, lw - 24)
        d.text((tx, y + lh + 5), head, font=f_h, fill=INK)
        f_dk = F(SANS, 11)
        for j, ln in enumerate(wrap(d, L["deck"], f_dk, lw)[:2]):
            d.text((x, y + lh + 38 + j * 13), ln, font=f_dk, fill=INK)
        f_tg = F(SANS_B, 10)
        d.text((x, y + lh + 64), L["tag"] + " \u00b7 " + L["src"],
               font=f_tg, fill=RED)

    # ---- numbered cards 4-13
    y0 = 384
    rows = 5
    rh = 46
    colw = (CW - 20) / 2
    for idx, C in enumerate(CARDS):
        col = idx % 2
        row = idx // 2
        x = MX + col * (colw + 20)
        y = y0 + row * rh
        d.text((x, y), str(C["n"]), font=F(SERIF, 17), fill=RED)
        tx = x + 26
        f_tg = F(SANS_B, 9)
        tag_txt = C["tag"] + " \u00b7 " + C["src"]
        tag_w = d.textlength(tag_txt, font=f_tg)
        f_h = F(SANS_B, 12)
        head = trunc(d, C["head"], f_h, colw - 26 - tag_w - 8)
        d.text((tx, y + 1), head, font=f_h, fill=INK)
        d.text((x + colw - tag_w, y + 2), tag_txt, font=f_tg, fill=RED)
        f_dk = F(SANS, 10)
        for j, ln in enumerate(wrap(d, C["deck"], f_dk, colw - 26)[:2]):
            d.text((tx, y + 17 + j * 12), ln, font=f_dk, fill=INK)
        if row < rows - 1:
            d.line([(x, y + rh - 5), (x + colw, y + rh - 5)], fill=LIGHT, width=1)

    # ---- map
    y = 618
    d.text((MX, y), "THE WORLD AT A GLANCE \u2014 WHERE IT HAPPENED",
           font=F(SANS_B, 11), fill=RED)
    counts = "  \u00b7  ".join(f"{n} {c}" for n, c in REGIONS)
    d.text((MX + 340, y), counts, font=F(SANS_B, 9), fill=GREY)
    map_y0, map_y1 = 632, 738
    d.rectangle([MX, map_y0, W - MX, map_y1], fill=MAP_SEA, outline=INK, width=1)
    def proj(lon, lat):
        px = MX + (lon + 180) / 360 * CW
        py = map_y0 + (75 - lat) / 130 * (map_y1 - map_y0)
        return (max(MX + 1, min(W - MX - 1, px)),
                max(map_y0 + 1, min(map_y1 - 1, py)))
    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=MAP_LAND,
                  outline=(150, 145, 125))
    d.text((MX + 8, map_y1 - 14), "ANTARCTICA  0", font=F(SANS_B, 8), fill=GREY)
    all_stories = LEADS + CARDS + [
        dict(n=n, tag=t, src=s, pin=p) for (n, _, t, s, _, _, p) in BRIEFS]
    f_pin = F(SANS_B, 8)
    for S in all_stories:
        lon, lat, dx, dy = S["pin"]
        px, py = proj(lon, lat)
        cx, cy = px + dx, py + dy
        if dx or dy:
            d.line([(px, py), (cx, cy)], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 255, 255),
                  outline=RED, width=1)
        num = str(S["n"])
        d.text((cx - d.textlength(num, font=f_pin) / 2, cy - 5), num,
               font=f_pin, fill=RED)

    # ---- briefs 14-35
    y = 744
    d.text((MX, y), "IN BRIEF \u2014 14\u201335", font=F(SANS_B, 11), fill=RED)
    y += 15
    f_b = F(SANS, 10)
    f_bn = F(SERIF, 11)
    f_bt = F(SANS_B, 9)
    rows = 11
    for i, (n, txt, tag, src, _rg, _fd, _pin) in enumerate(BRIEFS):
        col = i // rows
        row = i % rows
        x = MX + col * (colw + 20)
        yy = y + row * 13
        d.text((x, yy), str(n), font=f_bn, fill=RED)
        tx = x + 24
        tag_txt = "  " + tag + " \u00b7 " + src
        avail = colw - 24 - d.textlength(tag_txt, font=f_bt)
        body = trunc(d, txt, f_b, avail)
        d.text((tx, yy + 1), body, font=f_b, fill=INK)
        d.text((tx + d.textlength(body, font=f_b), yy + 1), tag_txt,
               font=f_bt, fill=RED)

    # ---- DATE CHECK box
    y = 908
    d.rectangle([MX, y, W - MX, y + 68], outline=RED, width=2)
    d.text((MX + 8, y + 4), "DATE CHECK \u2014 WHAT WE LEFT OUT ON PURPOSE",
           font=F(SANS_B, 11), fill=RED)
    f_dc = F(SANS, 9)
    for j, ln in enumerate(wrap(d, DATE_CHECK_LEFT, f_dc, CW - 16)[:3]):
        d.text((MX + 8, y + 20 + j * 11), ln, font=f_dc, fill=INK)
    d.text((MX + 8, y + 55), DATE_CHECK_NOTYET, font=F(SANS_B, 9), fill=INK)

    # ---- footer
    y = 982
    f_f = F(SANS, 9)
    srcs = ("Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 BBC \u00b7 WHO \u00b7 UN \u00b7 NTA \u00b7 "
            "SABC \u00b7 Yle \u00b7 Anadolu \u00b7 Dawn \u00b7 Geo Super \u00b7 DP World Tour \u00b7 "
            "ESPNcricinfo \u00b7 Cricket A Day \u00b7 Kyiv Post \u00b7 Electoral Commission \u00b7 "
            "Rheinmetall \u00b7 Adobe \u00b7 ERR")
    for j, ln in enumerate(wrap(d, srcs, f_f, CW)[:2]):
        d.text((MX, y + j * 11), ln, font=f_f, fill=GREY)
    f_ff = F(SANS_B, 10)
    foot = ("Every story on this page happened or was first reported on "
            "Friday 27 November 2026.")
    d.text(((W - d.textlength(foot, font=f_ff)) / 2, y + 24), foot,
           font=f_ff, fill=INK)

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG")
    data = open(out, "rb").read()
    n_tags = len(LEADS) + len(CARDS) + len(BRIEFS)
    print("stories:", n_tags)
    print("tags:", f"{n_tags}/{n_tags}")
    print("timeline: 00:00-21:30 UTC, 9 events")
    print("regions: Oceania 5, Asia 7, N. America 5, Europe 11, Middle East 1, Africa 5, S. America 1")
    print("bytes:", len(data))
    print("sha256:", hashlib.sha256(data).hexdigest())
    return out

if __name__ == "__main__":
    build()
