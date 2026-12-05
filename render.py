"""Build the 6 Dec 2026 world-news broadsheet and write assets/entry.png.

Run once at build time: python3 render.py
The graded program (main.py) only copies the finished image.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
MUTED = (90, 86, 78)
RED = (176, 42, 32)
NAVY = (31, 58, 95)
GREEN = (30, 125, 50)
BLUE = (21, 101, 192)
AMBER = (249, 199, 79)
HAIR = (214, 209, 196)
BOXLINE = (180, 175, 162)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def one_line(d, text, font, width):
    if d.textlength(text, font=font) <= width:
        return text
    while text and d.textlength(text + "...", font=font) > width:
        text = text[:-1].rstrip()
    return text + "..."


def cover_crop(im, tw, th):
    w, h = im.size
    ta = tw / th
    if w / h > ta:
        nw = int(h * ta)
        x0 = (w - nw) // 2
        im = im.crop((x0, 0, x0 + nw, h))
    else:
        nh = int(w / ta)
        y0 = int((h - nh) * 0.35)
        im = im.crop((0, y0, w, y0 + nh))
    return im.resize((tw, th), Image.LANCZOS)


TAG_STYLE = {
    "CONFIRMED": (GREEN, (255, 255, 255)),
    "OFFICIAL": (BLUE, (255, 255, 255)),
    "REPORTED": (AMBER, (26, 26, 26)),
    "CLAIM": (RED, (255, 255, 255)),
}

# (region, headline, tag) — every item happened or was first reported 6 Dec 2026
STORIES = [
    ("N AMERICA", "Bitcoin steadies at $43,600 after $40,833 low", "REPORTED"),
    ("N AMERICA", "Trump picks Waltz as press secretary", "REPORTED"),
    ("N AMERICA", "Trump invites Tinubu, Ruto to Miami G20", "REPORTED"),
    ("N AMERICA", "Musk: Gates seeks control of USAID", "REPORTED"),
    ("N AMERICA", "Nvidia delays 10-Q, flags weak controls", "REPORTED"),
    ("N AMERICA", "Fort Hood shooter Hasan executed", "CONFIRMED"),
    ("N AMERICA", "Mitla Festival of Light opens in Oaxaca", "OFFICIAL"),
    ("N AMERICA", "Sabor Es Morelos draws 111,000 visitors", "OFFICIAL"),
    ("N AMERICA", "Diane Rehm plans medically assisted death", "REPORTED"),
    ("S AMERICA", "Chile votes in first mandatory poll since 2012", "REPORTED"),
    ("S AMERICA", "Palmeiras meet Grêmio in Brasília today", "OFFICIAL"),
    ("W EUROPE", "UK backs NATO downing Russian missiles", "REPORTED"),
    ("W EUROPE", "Coffins carried in UK immigration protest", "REPORTED"),
    ("W EUROPE", "Sierra Nevada ski season opens in Spain", "OFFICIAL"),
    ("W EUROPE", "FIM assemblies vote on statutes today", "OFFICIAL"),
    ("W EUROPE", "Tottenham host Arsenal in derby today", "OFFICIAL"),
    ("W EUROPE", "Newcastle host Sunderland in derby", "OFFICIAL"),
    ("E EUROPE", "Kharkiv-Dynamo Kyiv match postponed", "REPORTED"),
    ("E EUROPE", "Zelenskyy gives Australian TV interview", "REPORTED"),
    ("MIDDLE EAST", "IRGC says it seized unmanned US vessel", "CLAIM"),
    ("MIDDLE EAST", "Hezbollah supporters block Beirut roads", "REPORTED"),
    ("MIDDLE EAST", "Oil tanker catches fire off Fujairah", "REPORTED"),
    ("AFRICA", "Gambia counts votes after Barrow bid", "REPORTED"),
    ("AFRICA", "Guinea-Bissau's Dec 6 vote will not happen", "REPORTED"),
    ("AFRICA", "Police helicopter crash-lands in Lamu", "REPORTED"),
    ("AFRICA", "Congo rebel violence rages on a year later", "REPORTED"),
    ("AFRICA", "India and Angola ink seven MoUs", "OFFICIAL"),
    ("S ASIA", "Modi attends DGP conference in Tirupati", "OFFICIAL"),
    ("S ASIA", "Court bench to hear CEC pleas on Dec 8", "OFFICIAL"),
    ("S ASIA", "India 52nd in first governance index", "REPORTED"),
    ("S ASIA", "Modi to visit Canada Dec 11-12 for trade deal", "REPORTED"),
    ("S ASIA", "SpiceJet flights uncertain amid cash strain", "REPORTED"),
    ("S ASIA", "Henna joins UNESCO heritage list", "OFFICIAL"),
    ("S ASIA", "KL Rahul named ODI vice-captain", "CONFIRMED"),
    ("S ASIA", "Gukesh plays Game 10 today, trailing 3.5-5.5", "OFFICIAL"),
    ("S ASIA", "Baloch separatists kill nine at Reko Diq mine", "CONFIRMED"),
    ("E ASIA", "Indonesia pitches $194B pipeline in Bali", "REPORTED"),
    ("E ASIA", "Fujian tunnel truck fire kills 22", "CONFIRMED"),
    ("E ASIA", "Japan PM to visit Australia on first trip", "REPORTED"),
    ("E ASIA", "Lockheed demos SPY-7 radar for Japan", "REPORTED"),
    ("E ASIA", "JLPT exam sits worldwide today", "OFFICIAL"),
    ("E ASIA", "Westside Resort opens in Manila today", "OFFICIAL"),
    ("OCEANIA", "Australian Navy joins US, Japan drill", "OFFICIAL"),
    ("OCEANIA", "Sydney school apologises over speaker", "REPORTED"),
    ("GLOBAL", "Moon approaches Mercury in dawn sky", "OFFICIAL"),
    ("GLOBAL", "CCXP comic con ends in São Paulo today", "REPORTED"),
    ("GLOBAL", "Fortnite launches its next era", "REPORTED"),
    ("GLOBAL", "Pope Leo begins South America tour", "REPORTED"),
]

NUMBERS = [
    ("$40,833", "Bitcoin low,\nlowest since Jan 2024"),
    ("$4.34BN", "liquidated in\n24 hours of crypto"),
    ("22", "killed in Fujian\ntunnel truck fire"),
    ("$194BN", "Indonesia pipeline\npitched in Bali"),
    ("111K", "visitors expected\nat Sabor Es Morelos"),
    ("9", "killed in Baloch\nattack on mine"),
]

TIMELINE = [
    ("00:00", "JLPT exams begin"),
    ("08:00", "Gambia count goes on"),
    ("10:00", "Zelenskyy on Channel 7"),
    ("11:00", "Chile polls open"),
    ("14:00", "Game 10 begins"),
    ("16:30", "Spurs v Arsenal"),
]

REGION_LINE = ("N AM 9  ·  S AM 2  ·  W EUR 6  ·  E EUR 2  ·  MIDEAST 3  ·  "
               "AFRICA 5  ·  S ASIA 9  ·  E ASIA 6  ·  OCEANIA 2  ·  "
               "GLOBAL 4  =  48 STORIES")

PHOTOS = [
    ("bitcoin.jpg",
     "Bitcoin steadied near $43,600 after plunging to $40,833, its lowest since January 2024.",
     "File photo: Wikimedia Commons, CC BY 2.0"),
    ("chess.jpg",
     "Gukesh plays Game 10 today in Geneva, trailing Sindarov 3.5-5.5.",
     "File photo: Wikimedia Commons, CC BY-SA 2.0"),
    ("mitla.jpg",
     "Mitla's Festival of Light opens today in Oaxaca, running to 6 January.",
     "File photo: Wikimedia Commons, no restrictions"),
]


def draw_tag(d, x, y, tag):
    tf = fnt(SANS_B, 9)
    bg, fg = TAG_STYLE[tag]
    w = int(d.textlength(tag, font=tf)) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=2, fill=bg)
    d.text((x + 5, y + 2), tag, font=tf, fill=fg)
    return w


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 16
    cw = W - 2 * mx

    # Masthead
    y = 12
    d.text((mx, y), "THE WORLD IN ONE DAY", font=fnt(SERIF, 46), fill=INK)
    d.text((W - mx - 168, y + 14), "SUNDAY", font=fnt(SERIF, 20), fill=RED)
    y = 66
    d.text((mx, y), "6 DECEMBER 2026  ·  48 STORIES  ·  10 REGIONS",
           font=fnt(SANS_B, 15), fill=INK)
    d.text((W - mx - 268, y + 1), "St Nicholas Day · First Sunday of Advent",
           font=fnt(SANS, 11), fill=MUTED)
    y = 90
    d.line([(mx, y), (W - mx, y)], fill=INK, width=3)
    d.line([(mx, y + 4), (W - mx, y + 4)], fill=INK, width=1)

    # Big-number strip
    y = 102
    bw = (cw - 5 * 6) // 6
    for i, (num, label) in enumerate(NUMBERS):
        x = mx + i * (bw + 6)
        d.rectangle([x, y, x + bw, y + 46], outline=BOXLINE, width=1)
        d.text((x + 8, y + 3), num, font=fnt(SANS_B, 20), fill=RED)
        for j, ln in enumerate(label.split("\n")):
            d.text((x + 8, y + 26 + j * 10), ln, font=fnt(SANS, 9), fill=MUTED)

    # Region-count strip
    y = 156
    rf = fnt(SANS_B, 11)
    rw = d.textlength(REGION_LINE, font=rf)
    d.text(((W - rw) / 2, y), REGION_LINE, font=rf, fill=NAVY)

    # UTC timeline
    y = 176
    d.rectangle([mx, y, W - mx, y + 24], fill=(232, 228, 216))
    d.text((mx + 8, y + 6), "UTC TIMELINE", font=fnt(SANS_B, 10), fill=RED)
    tx = mx + 108
    tf = fnt(SANS, 10)
    for t, label in TIMELINE:
        s = f"{t}  {label}"
        d.text((tx, y + 6), s, font=tf, fill=INK)
        tx += int(d.textlength(s, font=tf)) + 22

    # Featured photos
    y = 208
    pw = (cw - 2 * 12) // 3
    ph = 110
    for i, (fname, cap, credit) in enumerate(PHOTOS):
        x = mx + i * (pw + 12)
        im = Image.open(os.path.join(ASSETS, fname)).convert("RGB")
        im = cover_crop(im, pw, ph)
        img.paste(im, (x, y))
        d.rectangle([x, y, x + pw, y + ph], outline=INK, width=1)
        lines = wrap(d, cap, fnt(SANS, 10), pw)
        cy = y + ph + 4
        for ln in lines[:2]:
            d.text((x, cy), ln, font=fnt(SANS, 10), fill=INK)
            cy += 12
        d.text((x, cy), credit, font=fnt(SANS, 9), fill=MUTED)

    # Stories in 3 columns, one line each
    y0 = 362
    row_h = 29
    col_w = (cw - 2 * 14) // 3
    per_col = 16
    head_f = fnt(SANS_B, 11)
    meta_f = fnt(SANS, 9)
    for col in range(3):
        x = mx + col * (col_w + 14)
        yy = y0
        for k in range(per_col):
            idx = col * per_col + k
            region, headline, tag = STORIES[idx]
            num = f"{idx + 1}."
            num_w = int(d.textlength(num, font=head_f)) + 4
            headline = one_line(d, headline, head_f, col_w - num_w)
            if headline.endswith("..."):
                print("TRUNCATED:", idx + 1, headline)
            d.text((x, yy), num, font=head_f, fill=RED)
            d.text((x + num_w, yy), headline, font=head_f, fill=INK)
            my = yy + 14
            d.text((x + num_w, my), region, font=meta_f, fill=MUTED)
            draw_tag(d, x + col_w - int(d.textlength(tag, font=fnt(SANS_B, 9))) - 10,
                     my - 1, tag)
            yy += row_h
            if k < per_col - 1:
                d.line([(x, yy - 5), (x + col_w, yy - 5)], fill=HAIR, width=1)
        if col < 2:
            d.line([(x + col_w + 7, y0), (x + col_w + 7, yy - 8)], fill=HAIR, width=1)
    stories_end = y0 + per_col * row_h

    # Date check box
    y = stories_end + 8
    box_h = 106
    d.rectangle([mx, y, W - mx, y + box_h], outline=RED, width=2)
    d.text((mx + 10, y + 6), "DATE CHECK", font=fnt(SANS_B, 12), fill=RED)
    rule = ("Every story above happened or was first reported on 6 December 2026, "
            "dated by first report in any time zone; late 5 Dec UTC items read as "
            "6 Dec in Asia and the Pacific.")
    ry = y + 24
    for ln in wrap(d, rule, fnt(SANS, 9), cw - 20):
        d.text((mx + 10, ry), ln, font=fnt(SANS, 9), fill=MUTED)
        ry += 12
    left = ("LEFT OUT: F-16 down near Hormuz (Fri 4 Dec)  ·  Gambia polls "
            "(Sat 5 Dec)  ·  Bitcoin's break below $50,000 (Fri 4 Dec)  ·  "
            "Spain's right wins 186 of 350 (Sun 29 Nov)  ·  Guinea-Bissau "
            "postponement decree (Thu 26 Nov)  ·  Russian strikes killing 25 "
            "in Kyiv (Thu 3 Dec)  ·  Premier League Saturday results "
            "(Sat 5 Dec)  ·  Monet's death centenary fell 5 Dec.")
    right = ("NOT YET PROVEN: the fate of the seized US vessel  ·  the final "
             "scores of today's derbies  ·  whether Chile's vote goes to a "
             "run-off  ·  the Gambia result  ·  whether Gukesh wins Game 10  ·  "
             "the exact Bitcoin close for 6 Dec.")
    ly = y + 48
    for ln in wrap(d, left, fnt(SANS, 10), 560):
        d.text((mx + 10, ly), ln, font=fnt(SANS, 10), fill=INK)
        ly += 13
    ry = y + 48
    for ln in wrap(d, right, fnt(SANS, 10), cw - 20 - 592):
        d.text((mx + 592, ry), ln, font=fnt(SANS, 10), fill=INK)
        ry += 13

    # Legend + footer
    y = y + box_h + 10
    d.text((mx, y), "STATUS:", font=fnt(SANS_B, 10), fill=INK)
    lx = mx + 52
    for tag, desc in [("CONFIRMED", "two or more primary reports"),
                      ("OFFICIAL", "government or agency statement")]:
        w = draw_tag(d, lx, y - 1, tag)
        d.text((lx + w + 5, y + 1), desc, font=fnt(SANS, 9), fill=MUTED)
        lx += w + 5 + int(d.textlength(desc, font=fnt(SANS, 9))) + 24
    y += 18
    lx = mx + 52
    for tag, desc in [("REPORTED", "single-source news report"),
                      ("CLAIM", "one side's claim, unverified")]:
        w = draw_tag(d, lx, y - 1, tag)
        d.text((lx + w + 5, y + 1), desc, font=fnt(SANS, 9), fill=MUTED)
        lx += w + 5 + int(d.textlength(desc, font=fnt(SANS, 9))) + 24
    y += 20
    d.text((mx, y),
           "Sources: Reuters, AP, Cryptonews, Daily Jagran, France 24, SCMP, Defence Connect, "
           "AnewZ, FIM, Chess.com. Photos are file photos, not from 6 Dec; see captions.",
           font=fnt(SANS, 9), fill=MUTED)
    y += 13
    d.text((mx, y),
           "THE WORLD IN ONE DAY · 6 DECEMBER 2026 · make.fun news-image-20261206",
           font=fnt(SANS_B, 9), fill=MUTED)

    out = os.path.join(ASSETS, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
