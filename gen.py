#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 world-news page (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
INK = (24, 28, 38); PAPER = (244, 238, 225); NAVY = (18, 30, 54)
GOLD = (201, 154, 58); RED = (164, 44, 38); TEAL = (22, 102, 104)
CARD = (252, 249, 240); MUT = (96, 100, 110); LINE = (198, 188, 166)
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

# number, tag, confidence, headline, deck, motif, accent
HEROES = [
 (1, "PAKISTAN · CONFLICT", "REPORTED", "Hostage siege at Reko Diq mine ends; 8 hostages dead",
  "Pakistan said forces ended the Balochistan camp attack Saturday: 8 hostages and all 7 gunmen killed, 1 soldier dead. A Baloch separatist group claimed the Barrick project raid.", "mine", RED),
 (2, "UKRAINE · KYIV", "CONFIRMED", "Russian strikes hit Kyiv; at least 12 killed across Ukraine",
  "Officials said overnight and Saturday attacks killed at least 12. Kyiv reported a missile hit a shopping centre; Zaporizhzhia drones injured 5, including 2 children.", "city", NAVY),
 (3, "CHINA · FUJIAN", "CONFIRMED", "Fujian tunnel truck fire kills 26",
  "A truck fire in a highway tunnel killed 26, many in a bus. Police detained 5 people, including the driver, state media reported.", "tunnel", (178, 92, 30)),
]
CARDS = [
 (4, "GAMBIA · VOTE", "CONFIRMED", "Gambians vote on Barrow's third term", "President Adama Barrow faces 6 challengers, incl. Ousainou Darboe; ~1.1m registered, marbles into drums at 1,700+ stations.", "vote", TEAL),
 (5, "USA · FORT HOOD", "CONFIRMED/SCHED.", "Fort Hood execution set for Saturday", "Nidal Hasan, who killed 13 in 2009, was scheduled for execution by firing squad Saturday; Supreme Court declined to halt it.", "base", NAVY),
 (6, "HORMUZ · F-16", "CLAIM", "Iran: F-16 downed by friendly fire", "Iran first claimed it shot the US jet down Friday, then said friendly fire; pilot rescued by drone boat, US investigating.", "jet", RED),
 (7, "UKRAINE · DAM", "CLAIM", "Kaniv dam named a main target", "PM Koretskyi said the Kaniv hydroelectric dam on the Dnipro was a primary target; strike damaged it and closed it to traffic.", "dam", TEAL),
 (8, "SAUDI · RIYADH", "REPORTED", "Houthis threaten Riyadh landmarks", "Drones aimed at Riyadh were intercepted; a missile hit a Farasan pier. Houthis reported 91 Saudi attacks in 24 hours.", "skyline", (146, 90, 32)),
 (9, "QATAR · DOHA", "REPORTED", "Iran holds firm on Hormuz terms", "Araghchi told Doha Forum: no exceptions or discounts to reopen Hormuz — diplomacy or a new war, he warned Washington.", "forum", TEAL),
 (10, "UAE · FUJAIRAH", "REPORTED", "Tankers hit by explosions off UAE", "UKMTO reported incidents off Fujairah and Dibba; an Indian tanker with 33 crew was targeted, all crew safe.", "tanker", NAVY),
 (11, "RUSSIA · SAROV", "REPORTED", "Blast at Sarov nuclear centre kills 5", "Five workers died in a fire and explosion at Russia's main nuclear weapons research centre; radiation said normal.", "lab", RED),
 (12, "USA · WALTZ", "REPORTED", "Waltz named White House press secretary", "Trump picked UN ambassador Mike Waltz to start in January; he left the NSA job after the Signal chat episode.", "podium", NAVY),
 (13, "LEBANON · HEZBOLLAH", "REPORTED", "Hezbollah launches political campaign", "Naim Qassem vowed a campaign to defend the group's existence; supporters blocked Beirut roads for days.", "road", (110, 70, 130)),
]
ALSO = [
 (14, "Ukraine: 123 drones, 25 cruise missiles fired", "CONFIRMED"),
 (15, "Bitcoin slides below $41,000 on encryption fears", "REPORTED"),
 (16, "FBI adds ARTEX fingerprints in new AI-hacking alert", "CLAIM"),
 (17, "Floods hit Gaza tent camps holding ~1.4m displaced", ""),
 (18, "Nvidia's Huang: 250+ 'I don't recall' in testimony", ""),
 (19, "S&P 500 falls 1.47% on AI worries", ""),
 (20, "MI6 chief in Doha: 600,000+ Russian troops killed", ""),
 (21, "US employers cut 6,000 jobs in November", ""),
 (22, "Brent crude falls 1.41% to $91.63", ""),
 (23, "India's RBI raises rates by 50 basis points", ""),
 (24, "TSMC lifts Arizona buildout to $265 billion", ""),
 (25, "UN: El Niño strongest on record; Somalia cholera +60%", ""),
 (26, "Gaia unveils map of 2 billion stars", ""),
 (27, "China's Tianwen-2 collects first asteroid samples", ""),
 (28, "Trial Ebola vaccine brings hope in DR Congo", ""),
 (29, "Ethiopia approves presidential system for Abiy", ""),
 (30, "Papua unrest death toll reaches 62, 69 injured", ""),
 (31, "Gunmen kill at least 50 in Nigeria's Plateau State", ""),
 (32, "Seoul court cuts Yoon's sentence to 23 years", ""),
 (33, "Spain: PP + Vox hold 186 of 350 seats", ""),
 (34, "John Bolton sentenced to six months", ""),
 (35, "Plane drops 'free elections' leaflets over Havana", ""),
 (36, "Three die on Channel crossings in two days", ""),
]
KPIS = [("26", "FUJIAN TUNNEL DEAD"), ("12+", "UKRAINE STRIKE DEAD"), ("123", "DRONES AT UKRAINE"),
        ("25", "CRUISE MISSILES"), ("8", "REKO HOSTAGES DEAD"), ("1.1M", "GAMBIA VOTERS"),
        ("<$41K", "BITCOIN SLIDES")]
PINS = {1: (0.72, 0.30), 2: (0.55, 0.18), 3: (0.82, 0.42), 4: (0.44, 0.46), 5: (0.20, 0.34),
        6: (0.64, 0.42), 7: (0.60, 0.30), 8: (0.59, 0.48), 9: (0.67, 0.52), 10: (0.69, 0.36),
        11: (0.67, 0.16), 12: (0.25, 0.28), 13: (0.55, 0.37)}

def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text_block(d, x, y, text, font, fill, width, leading, max_lines=9):
    for ln in wrap(d, text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill); y += leading
    return y

def scene(d, box, motif, accent, seed):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    sky = [(206, 220, 232), (232, 214, 190), (214, 228, 218), (226, 208, 214)][seed % 4]
    d.rectangle(box, fill=sky)
    d.ellipse([x1 - 34, y0 + 8, x1 - 12, y0 + 30], fill=(240, 200, 90))
    gy = y1 - max(14, h // 5)
    d.rectangle([x0, gy, x1, y1], fill=(120, 128, 110))
    if motif in ("mine", "city", "skyline", "lab", "base"):
        for i in range(6):
            bw = w // 7; bx = x0 + 6 + i * bw; bh = (h // 3) + ((i * 37 + seed * 13) % max(10, h // 3))
            d.rectangle([bx, gy - bh, bx + bw - 5, gy], fill=(88 + i * 9, 96, 116))
            for r in range(3):
                d.rectangle([bx + 4, gy - bh + 6 + r * 11, bx + 10, gy - bh + 11 + r * 11], fill=(246, 226, 160))
        if motif == "mine":
            d.polygon([(x0 + 8, gy), (x0 + w // 3, y0 + 12), (x0 + w // 2, gy)], fill=(150, 118, 86))
            d.rectangle([x1 - 58, gy - 16, x1 - 18, gy - 4], fill=accent)
            d.ellipse([x1 - 52, gy - 8, x1 - 42, gy + 2], fill=INK); d.ellipse([x1 - 30, gy - 8, x1 - 20, gy + 2], fill=INK)
        if motif == "city":
            d.arc([x0 + 10, y0 + 4, x1 - 30, gy], 200, 330, fill=RED, width=3)
            d.polygon([(x1 - 44, y0 + 26), (x1 - 30, y0 + 40), (x1 - 52, y0 + 42)], fill=RED)
        if motif == "base":
            d.line([x0 + 22, gy, x0 + 22, y0 + 14], fill=INK, width=3)
            d.rectangle([x0 + 22, y0 + 14, x0 + 58, y0 + 32], fill=NAVY)
            d.rectangle([x0 + 22, y0 + 14, x0 + 58, y0 + 20], fill=RED)
        if motif == "lab":
            d.ellipse([x1 - 74, y0 + 8, x1 - 26, y0 + 40], fill=(238, 150, 70))
            d.ellipse([x1 - 60, y0 + 16, x1 - 40, y0 + 34], fill=(250, 210, 110))
    elif motif in ("tanker", "jet", "dam"):
        d.rectangle([x0, gy - 6, x1, y1], fill=(64, 110, 148))
        for i in range(5):
            yy = gy + 2 + i * 6
            d.arc([x0 + 8 + i * 26, yy, x0 + 44 + i * 26, yy + 10], 0, 180, fill=(210, 232, 244), width=2)
        if motif == "tanker":
            d.polygon([(x0 + 18, gy - 8), (x1 - 24, gy - 8), (x1 - 40, gy + 6), (x0 + 34, gy + 6)], fill=(52, 58, 70))
            d.rectangle([x0 + 40, gy - 24, x0 + 96, gy - 8], fill=accent)
            d.line([x1 - 52, gy - 8, x1 - 52, gy - 34], fill=INK, width=3)
        if motif == "jet":
            cx, cy = x0 + w // 2, y0 + h // 3
            d.polygon([(cx - 52, cy + 10), (cx + 46, cy - 8), (cx + 58, cy), (cx - 30, cy + 18)], fill=(70, 80, 96))
            d.polygon([(cx - 6, cy + 6), (cx - 26, cy + 30), (cx + 12, cy + 12)], fill=accent)
            d.line([cx - 52, cy + 12, x0 + 12, cy + 34], fill=(250, 250, 250), width=3)
        if motif == "dam":
            d.rectangle([x0 + 16, y0 + 14, x1 - 16, gy + 4], fill=(150, 152, 156))
            for i in range(4):
                d.rectangle([x0 + 30 + i * (w // 4), y0 + 20, x0 + 44 + i * (w // 4), gy], fill=(210, 232, 244))
    elif motif == "tunnel":
        d.rectangle([x0 + 14, y0 + 12, x1 - 14, gy + 8], fill=(96, 92, 88))
        d.pieslice([x0 + 34, y0 + 20, x1 - 34, gy + 26], 180, 360, fill=(34, 32, 34))
        d.rectangle([x0 + 34, (y0 + gy) // 2 + 8, x1 - 34, gy + 8], fill=(34, 32, 34))
        for i in range(5):
            fx = x0 + 52 + i * ((w - 110) // 4)
            d.polygon([(fx, gy + 4), (fx + 9, gy - 30 - (i % 3) * 8), (fx + 18, gy + 4)], fill=(232, 116, 40))
            d.polygon([(fx + 5, gy + 4), (fx + 9, gy - 16), (fx + 14, gy + 4)], fill=(250, 204, 92))
    elif motif == "vote":
        d.rectangle([x0 + w // 2 - 30, gy - 34, x0 + w // 2 + 30, gy], fill=accent)
        d.rectangle([x0 + w // 2 - 30, gy - 34, x0 + w // 2 + 30, gy - 26], fill=GOLD)
        for i, dx in enumerate((-52, -34, 40, 58)):
            d.ellipse([x0 + w // 2 + dx, gy - 12 - (i % 2) * 8, x0 + w // 2 + dx + 13, gy + 1 - (i % 2) * 8], fill=[RED, GOLD, TEAL, NAVY][i])
        d.ellipse([x0 + w // 2 - 7, gy - 54, x0 + w // 2 + 7, gy - 40], fill=RED)
    elif motif in ("forum", "podium", "road"):
        if motif == "forum":
            d.pieslice([x0 + 30, y0 + 14, x1 - 30, gy + 30], 180, 360, fill=(226, 216, 196))
            d.rectangle([x0 + 30, (y0 + gy) // 2 + 4, x1 - 30, gy], fill=(226, 216, 196))
            for i in range(5):
                cx = x0 + 48 + i * ((w - 96) // 4)
                d.rectangle([cx, (y0 + gy) // 2 + 10, cx + 8, gy], fill=accent)
        if motif == "podium":
            d.polygon([(x0 + w // 2 - 34, gy), (x0 + w // 2 + 34, gy), (x0 + w // 2 + 22, gy - 30), (x0 + w // 2 - 22, gy - 30)], fill=NAVY)
            d.ellipse([x0 + w // 2 - 11, gy - 56, x0 + w // 2 + 11, gy - 34], fill=(222, 184, 150))
            d.line([x0 + w // 2 + 20, gy - 28, x0 + w // 2 + 32, gy - 46], fill=INK, width=3)
            d.ellipse([x0 + w // 2 + 27, gy - 54, x0 + w // 2 + 39, gy - 42], fill=INK)
        if motif == "road":
            d.polygon([(x0 + w // 2 - 16, gy + 12), (x0 + w // 2 + 16, gy + 12), (x1 - 20, y0 + 30), (x0 + 20, y0 + 30)], fill=(70, 72, 78))
            for i in range(3):
                bx = x0 + 26 + i * ((w - 70) // 2)
                d.rectangle([bx, gy - 22, bx + 34, gy - 8], fill=(238, 170, 60))
                d.line([bx, gy - 22, bx + 34, gy - 8], fill=INK, width=3)
    d.rectangle(box, outline=LINE, width=1)

def badge(d, x, y, num, accent):
    d.ellipse([x, y, x + 24, y + 24], fill=accent)
    t = str(num); f = F(SANSB, 13)
    d.text((x + 12 - d.textlength(t, font=f) / 2, y + 4), t, font=f, fill=(255, 255, 255))

def panel(d, box, story, hero=False):
    num, tag, conf, head, deck, motif, accent = story
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=CARD, outline=LINE, width=1)
    d.rectangle([x0, y0, x1, y0 + 5], fill=accent)
    sh = 84 if hero else 46
    scene(d, (x0 + 7, y0 + 11, x1 - 7, y0 + 11 + sh), motif, accent, num)
    badge(d, x0 + 11, y0 + 15, num, accent)
    ty = y0 + 17 + sh
    d.text((x0 + 9, ty), tag, font=F(SANSB, 10 if hero else 9), fill=accent)
    cw = d.textlength(conf, font=F(SANSB, 9))
    d.text((x1 - 9 - cw, ty), conf, font=F(SANSB, 9), fill=MUT)
    ty += 15 if hero else 13
    ty = text_block(d, x0 + 9, ty, head, F(SERIF, 19 if hero else 14), INK, x1 - x0 - 18, 22 if hero else 16, 3)
    text_block(d, x0 + 9, ty + 2, deck, F(SANS, 11.5 if hero else 10), (52, 56, 66), x1 - x0 - 18, 14 if hero else 12, 5)

def world_map(d, box):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(38, 74, 92), outline=LINE, width=1)
    blobs = [(0.04, 0.16, 0.30, 0.44), (0.20, 0.48, 0.32, 0.82), (0.44, 0.14, 0.62, 0.40),
             (0.46, 0.42, 0.62, 0.78), (0.60, 0.12, 0.92, 0.46), (0.76, 0.56, 0.94, 0.80)]
    for a, b, c, e in blobs:
        d.rounded_rectangle([x0 + a * w, y0 + b * h, x0 + c * w, y0 + e * h], 16, fill=(168, 184, 150))
    for i in range(1, 6):
        d.line([x0 + i * w / 6, y0, x0 + i * w / 6, y1], fill=(196, 210, 216), width=1)
        d.line([x0, y0 + i * h / 6, x1, y0 + i * h / 6], fill=(196, 210, 216), width=1)
    for num, (fx, fy) in PINS.items():
        px, py = x0 + fx * w, y0 + fy * h
        d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=RED, outline=(255, 255, 255), width=2)
        t = str(num); f = F(SANSB, 11)
        d.text((px - d.textlength(t, font=f) / 2, py - 7), t, font=f, fill=(255, 255, 255))
    d.text((x0 + 10, y1 - 24), "PINS 1-13 = ILLUSTRATED PANELS", font=F(SANSB, 10), fill=(255, 255, 255))

def render(out):
    img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 102], fill=(232, 196, 110))
    d.rectangle([0, 102, W, 107], fill=NAVY)
    d.text((22, 12), "SATURDAY · WORLD IN ONE PAGE", font=F(SANSB, 15), fill=RED)
    d.text((20, 34), "5 DECEMBER 2026", font=F(SERIF, 52), fill=NAVY)
    for i, ln in enumerate(["36 STORIES", "13 SCENES", "6 CONTINENTS"]):
        f = F(SANSB, 17); d.text((W - 24 - d.textlength(ln, font=f), 14 + i * 26), ln, font=f, fill=NAVY)
    kw = (W - 32) / 7
    for i, (num, lab) in enumerate(KPIS):
        x = 16 + i * kw
        d.rectangle([x + 2, 114, x + kw - 2, 158], fill=NAVY, outline=NAVY, width=1)
        d.rectangle([x + 2, 114, x + kw - 2, 119], fill=[RED, GOLD, TEAL, (240, 240, 240)][i % 4])
        f = F(SERIF, 23); d.text((x + kw / 2 - d.textlength(num, font=f) / 2, 120), num, font=f, fill=(255, 255, 255))
        f2 = F(SANSB, 8.5); d.text((x + kw / 2 - d.textlength(lab, font=f2) / 2, 146), lab, font=f2, fill=(214, 220, 232))
    widths = [398, 332, 262]; x = 16
    for story, wd in zip(HEROES, widths):
        panel(d, (x, 166, x + wd, 366), story, hero=True); x += wd + 8
    cw = (W - 32 - 32) / 5
    for i, story in enumerate(CARDS):
        cx = 16 + (i % 5) * (cw + 8); cy = 374 + (i // 5) * 172
        panel(d, (cx, cy, cx + cw, cy + 164), story)
    d.text((616, 722), "WHERE IT HAPPENED", font=F(SANSB, 13), fill=NAVY)
    world_map(d, (616, 742, 1008, 966))
    d.text((16, 722), "ALSO ON SATURDAY — STORIES 14-36", font=F(SANSB, 13), fill=NAVY)
    d.rectangle([16, 742, 600, 966], fill=CARD, outline=LINE, width=1)
    for i, (num, txt, conf) in enumerate(ALSO):
        col, row = divmod(i, 12)
        x = 26 + col * 292; y = 750 + row * 18
        d.ellipse([x, y + 1, x + 17, y + 18], fill=TEAL if col == 0 else NAVY)
        t = str(num); f = F(SANSB, 9.5)
        d.text((x + 8.5 - d.textlength(t, font=f) / 2, y + 3), t, font=f, fill=(255, 255, 255))
        label = txt + ((" · " + conf) if conf else "")
        text_block(d, x + 22, y + 1, label, F(SANS, 10.5), INK, 262, 12, 1)
    d.rectangle([16, 974, 1008, 1002], fill=(250, 240, 214), outline=GOLD, width=1)
    d.text((24, 979), "DATE CHECK:", font=F(SANSB, 11.5), fill=RED)
    dc = ("Fort Hood = scheduled Saturday, not pre-reported as done · F-16 fell Friday, claim updated Saturday · "
          "Fujian fire Friday night, toll confirmed Saturday · no Sunday results included.")
    text_block(d, 112, 979, dc, F(SANS, 10.5), INK, 888, 12, 2)
    d.text((16, 1006), "Sources: Reuters · BBC · Al Jazeera · Guardian · AP · CNBC · UKMTO · officials named in panels. "
           "CONFIRMED / REPORTED / CLAIM = strength of sourcing.", font=F(SANS, 9.5), fill=MUT)
    img.save(out, "PNG")

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    render(os.path.join(here, "entry.png"))
    print("entry.png written")
