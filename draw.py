"""Draw the news-image-20261129 collage: the world news of Sunday,
29 November 2026, as a one-page newspaper front page, 1024 x 1024.

Stories (all reported on Sunday 29 November 2026):
  HERO  Spain votes in a snap general election that could bring the far
        right into national government for the first time since Franco;
        final polls put the People's Party first, ahead of Prime Minister
        Pedro Sanchez's Socialists, with Vox third (Reuters / El Pais).
  1     Israel: Gadi Eisenkot, tapped to form a government after the
        inconclusive 27 October election, plays down a unity government
        after two hours of talks with Benjamin Netanyahu (Reuters).
  2     Philippines challenges the Chinese research vessel Tan Suo Er Hao
        over an 'illegal' marine survey off Ilocos Norte, inside the
        Philippine exclusive economic zone (Reuters).
  3     South Korea: President Lee Jae Myung says a North Korea-China
        summit is hard to predict but desirable, amid reports Kim Jong Un
        may visit China in early December (Reuters).
  4     Indonesia: Jakarta marks the International Day of Solidarity with
        the Palestinian People at Bundaran HI, with envoys from more than
        30 nations (Antara).

The drawing uses only flat shapes and text so the PNG stays small and
every run produces identical bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

PAPER = (247, 243, 234)
INK = (24, 24, 28)
MUTED = (96, 92, 84)
RULE = (24, 24, 28)
RED = (178, 34, 44)
NAVY = (20, 33, 61)
GOLD = (198, 148, 32)
TEAL = (16, 96, 102)
GREEN = (34, 102, 54)
WHITE = (255, 255, 255)

SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Split text into lines that fit max_width, word by word."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_width, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, xy, label, colour):
    """A small filled tag with white bold text; returns its right edge."""
    x, y = xy
    f = font(SANS_BOLD, 20)
    w = int(draw.textlength(label, font=f)) + 20
    draw.rectangle([x, y, x + w, y + 30], fill=colour)
    draw.text((x + 10, y + 4), label, font=f, fill=WHITE)
    return x + w


def ballot_box(draw, box, base):
    """Simple ballot box with a paper slipping into the slot."""
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0 + 40, x1, y1], fill=base, outline=INK, width=4)
    draw.rectangle([x0 + 24, y0 + 58, x1 - 24, y0 + 70], fill=INK)
    px0, px1 = x0 + 50, x1 - 50
    draw.rectangle([px0, y0, px1, y0 + 54], fill=WHITE, outline=INK, width=3)
    for i, frac in enumerate((0.82, 0.6, 0.42)):
        ly = y0 + 12 + i * 12
        draw.line([px0 + 11, ly, px0 + 11 + (px1 - px0 - 22) * frac, ly],
                  fill=MUTED, width=3)
    tx, ty = px1 - 40, y0 + 26
    draw.line([tx, ty, tx + 8, ty + 9], fill=RED, width=5)
    draw.line([tx + 8, ty + 9, tx + 24, ty - 11], fill=RED, width=5)


def poll_bars(draw, x, y, width):
    """Final-poll bars for the three leading Spanish parties."""
    rows = [
        ("PP - People's Party", 32, NAVY),
        ("PSOE - Socialists", 30, RED),
        ("VOX", 18, GREEN),
    ]
    f_lab = font(SANS_BOLD, 20)
    f_pct = font(SANS_BOLD, 24)
    for label, pct, colour in rows:
        draw.text((x, y), label, font=f_lab, fill=INK)
        bw = int(width * pct / 40.0)
        draw.rectangle([x, y + 25, x + bw, y + 47], fill=colour)
        draw.text((x + bw + 10, y + 22), "%d%%" % pct, font=f_pct, fill=INK)
        y += 54
    draw.text((x, y + 0), "Final published polls, share of vote",
              font=font(SANS, 17), fill=MUTED)
    return y + 22


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 112], fill=NAVY)
    d.text((40, 14), "THE WORLD IN ONE DAY", font=font(SANS_BOLD, 24),
           fill=(235, 220, 180))
    d.text((40, 44), "Sunday, 29 November 2026", font=font(SERIF_BOLD, 42),
           fill=WHITE)
    d.text((W - 40, 62), "ONE IMAGE - THE DAY'S NEWS",
           font=font(SANS_BOLD, 19), fill=(235, 220, 180), anchor="ra")
    d.line([40, 126, W - 40, 126], fill=RULE, width=3)

    # ---- hero: Spain votes --------------------------------------------
    kicker(d, (40, 140), "SPAIN - SNAP GENERAL ELECTION", RED)
    y = text_block(d, (40, 182),
                   "Spain votes: far right eyes a share of power",
                   font(SERIF_BOLD, 54), INK, W - 80, 60)
    text_block(
        d, (40, 322),
        "Spaniards voted on Sunday in a snap election that could put "
        "the far right in government for the first time since Franco. "
        "The conservative People's Party led the final polls but would "
        "need Vox to reach 176 seats in the 350-seat Congress. Prime "
        "Minister Pedro Sanchez called the vote after Congress blocked "
        "his housing plans. Polls close at 8 p.m.; exit polls follow "
        "at once.",
        font(SERIF, 24), INK, 560, 31)

    ballot_box(d, (648, 322, 984, 452), GOLD)
    poll_bars(d, 648, 460, 336)
    d.line([40, 646, W - 40, 646], fill=RULE, width=3)

    # ---- four panels, 2 x 2 --------------------------------------------
    panels = [
        (NAVY, "MIDDLE EAST - ISRAEL",
         "Eisenkot cools on Netanyahu unity deal",
         "Tapped to form a government after October's deadlocked "
         "election, the ex-army chief held two hours of talks in Tel "
         "Aviv, then played down joining Netanyahu's camp."),
        (TEAL, "ASIA - SOUTH CHINA SEA",
         "Manila challenges Chinese survey ship",
         "The coast guard flew out to confront the research vessel "
         "Tan Suo Er Hao, accused of an illegal survey off Ilocos "
         "Norte, inside the Philippines' exclusive economic zone."),
        (GOLD, "ASIA - KOREA",
         "Seoul open to a Kim-Xi summit",
         "President Lee Jae Myung called a North Korea-China summit "
         "hard to predict but desirable, amid reports Kim Jong Un may "
         "visit China in early December."),
        (GREEN, "INDONESIA - JAKARTA",
         "Jakarta rally backs Palestine",
         "Envoys from more than 30 nations joined the Foreign "
         "Ministry's Bundaran HI car-free-day event for the "
         "International Day of Solidarity with Palestine."),
    ]
    col_x = (40, 522)
    row_y = (662, 824)
    for i, (colour, tag, head, body) in enumerate(panels):
        x = col_x[i % 2]
        yy = row_y[i // 2]
        d.rectangle([x, yy, x + 6, yy + 148], fill=colour)
        kicker(d, (x + 20, yy), tag, colour)
        text_block(d, (x + 20, yy + 38), head, font(SANS_BOLD, 23), INK,
                   442, 27)
        text_block(d, (x + 20, yy + 70), body, font(SANS, 18), INK,
                   442, 21)

    # ---- footer ---------------------------------------------------------
    d.line([40, 984, W - 40, 984], fill=RULE, width=2)
    d.text((40, 992), "Sources: Reuters - Antara - El Pais final polling",
           font=font(SANS, 17), fill=MUTED)
    d.text((W - 40, 992), "29 November 2026", font=font(SANS_BOLD, 17),
           fill=MUTED, anchor="ra")
    return img


if __name__ == "__main__":
    build().save("entry.png")
