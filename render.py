"""Saturday 28 November 2026 on one page — a one-day infographic front page.

Redrawn after judging feedback: the earlier broadsheet put 26 stories in small
type and lost on legibility at thumbnail size. This one keeps the day's breadth
but builds a ladder: huge date, four hard numbers, three illustrated leads, a
numbered world map, then the briefs. Everything comes from reporting first
published on 27-28 November 2026 (AP, Reuters, Bloomberg, AFP, Gulf News,
Centcom, Isna, The Rio Times, RRI, Africa Brief). Pure vector geometry with
Pillow: no network, fixed fonts, byte-identical runs.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = Path(__file__).parent / 'entry.png'

SANS = '/usr/share/fonts/opentype/urw-base35/NimbusSans-Regular.otf'
SANS_B = '/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf'
SERIF = '/usr/share/fonts/opentype/urw-base35/NimbusRoman-Regular.otf'
SERIF_B = '/usr/share/fonts/opentype/urw-base35/NimbusRoman-Bold.otf'

PAPER = '#f7f2e7'
INK = '#16232c'
BODY = '#33454e'
MUTED = '#6b7a7d'
RED = '#a5342e'
BLUE = '#25506b'
GOLD = '#b8862f'
LAND = '#d8d3c4'

im = Image.new('RGB', (W, H), PAPER)
d = ImageDraw.Draw(im)

BOXES = []
_orig_text = d.text


def _text(xy, text, *a, **k):
    font = k.get('font')
    if font is not None:
        x, y = xy[0], xy[1]
        BOXES.append((x, y, x + d.textlength(text, font=font), y + font.size, text))
    return _orig_text(xy, text, *a, **k)


d.text = _text

_fonts = {}


def f(size, face=SANS):
    key = (round(size, 1), face)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(face, int(round(size)))
    return _fonts[key]


def tw(text, font):
    return d.textlength(text, font=font)


def wrap(text, font, width):
    rows, row = [], ''
    for word in text.split():
        test = word if not row else row + ' ' + word
        if tw(test, font) <= width:
            row = test
        else:
            if row:
                rows.append(row)
            row = word
    if row:
        rows.append(row)
    return rows


def body(text, x, y, width, size=13, leading=None, color=BODY, face=SANS, maxrows=99):
    font = f(size, face)
    rows = wrap(text, font, width)
    assert len(rows) <= maxrows, (len(rows), text)
    step = leading or size * 1.26
    for i, row in enumerate(rows):
        d.text((x, y + i * step), row, font=font, fill=color)
    return y + (len(rows) - 1) * step + size


def fit(text, x, y, width, size, min_size, color=INK, face=SERIF_B, maxrows=2, leading=1.16):
    """Headline that shrinks until it fits the box and the row budget."""
    s = size
    while s > min_size and len(wrap(text, f(s, face), width)) > maxrows:
        s -= 0.5
    return body(text, x, y, width, s, s * leading, color, face, maxrows)


def caps(text, x, y, size=10.5, color=MUTED, face=SANS_B, track=1.4):
    font = f(size, face)
    cx = x
    for ch in text:
        d.text((cx, y), ch, font=font, fill=color)
        cx += tw(ch, font) + track
    BOXES.append((x, y, cx - track, y + font.size, text))
    return cx - track


def rule(x0, y, x1, color=INK, width=1):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


def vline(x, y0, y1, color=INK, width=1):
    d.line([(x, y0), (x, y1)], fill=color, width=width)


def tag(text, x, y, fill=RED, fg=PAPER, size=11.5):
    font = f(size, SANS_B)
    w = tw(text, font) + 14
    d.rectangle([x, y, x + w, y + size + 9], fill=fill)
    d.text((x + 7, y + 4), text, font=font, fill=fg)
    return x + w


# ---------------------------------------------------------------- masthead
rule(34, 26, 990, width=2)
caps('WORLD NEWS  \u00b7  ONE DAY, ONE PAGE', 34, 34, 11.5)
right = 'FIRST REPORTS 27\u201328 NOV  ·  ALL TIMES UTC'
rw = sum(tw(ch, f(10.6, SANS_B)) + 1.0 for ch in right)
caps(right, 990 - rw, 34, 10.6, color=MUTED, track=1.0)

d.text((30, 56), '28 NOVEMBER', font=f(86, SERIF_B), fill=INK)
y2 = 148
d.text((30, y2), '2026', font=f(86, SERIF_B), fill=RED)
caps('SATURDAY', 320, y2 + 12, 30, color=RED, track=5)
body('19 stories  \u00b7  five regions  \u00b7  nine fields', 320, y2 + 56, 640, 19, 23, BODY, SANS, 1)

rule(34, 246, 990, width=2)

# ---------------------------------------------------------------- numbers
NUMBERS = [
    ('13', 'hurt in Saudi air strikes on Sanaa, Houthi media say'),
    ('\u20ac45bn', 'Ukraine loan for 2027, backed by 24 of the EU\u2019s 27'),
    ('$7.5bn', 'Amazon\u2019s reported deal for Decart\u2019s AI chips'),
    ('2\u20130', 'Spain into the Davis Cup final; Alcaraz beat Fery'),
]
for i, (value, label) in enumerate(NUMBERS):
    x = 34 + i * 240
    d.text((x, 258), value, font=f(44, SERIF_B), fill=RED)
    body(label, x, 310, 218, 12.4, 15.2, BODY, SANS, 2)
    if i:
        vline(x - 12, 260, 340, color='#d5cdb8')

caps('FOUR NUMBERS OF THE DAY', 34, 348, 9.4, color=MUTED, track=1.2)
rule(34, 366, 990, width=2)

# ---------------------------------------------------------------- leads
LEADS = [
    ('THE GULF',
     'US stops a ship trying to run its blockade of Iran',
     'CENTCOM said its forces stopped a vessel trying to run the American blockade of Iranian '
     'ports in the Gulf of Oman. Iran said it shot down a drone over the strait.',
     'CENTCOM  \u00b7  AP  \u00b7  ISNA'),
    ('RIYADH',
     'Saudi jets down a missile aimed at Riyadh',
     'Saudi air defences downed a Houthi cruise missile aimed at the capital; strikes on Sanaa '
     'wounded 13. Saudi Arabia, Pakistan and Turkey pledged joint defence.',
     'GULF NEWS  \u00b7  REUTERS'),
    ('GAZA',
     'Israeli strike kills two MSF staff at a clinic',
     'The charity says the clinic was marked and its location known to the army; Israel called '
     'the two \u201cterrorists\u201d. MSF says 17 of its staff have been killed in Gaza.',
     'MSF  \u00b7  AFP'),
]


def icon_ship(x, y):
    d.rectangle([x, y + 40, x + 150, y + 62], fill='#dfe8ea')
    for i in range(5):
        d.line([(x + 8 + i * 30, y + 52), (x + 22 + i * 30, y + 52)], fill=BLUE, width=2)
    d.polygon([(x + 34, y + 22), (x + 118, y + 22), (x + 110, y + 40), (x + 42, y + 40)], fill=INK)
    d.rectangle([x + 60, y + 6, x + 92, y + 22], fill=INK)
    d.rectangle([x + 96, y + 13, x + 106, y + 22], fill=INK)
    # burst on the hull
    cx, cy = x + 104, y + 22
    for ang in range(0, 360, 30):
        r = 15 if ang % 60 == 0 else 9
        d.line([(cx, cy), (cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang)))],
               fill=GOLD, width=3)


def icon_city(x, y):
    for dx, w, h in ((0, 26, 34), (30, 34, 52), (68, 26, 26), (98, 30, 42)):
        d.rectangle([x + dx, y + 62 - h, x + dx + w, y + 62], fill=INK)
    for i in range(5):
        d.line([(x + 6 + i * 5, y + 34), (x + 6 + i * 5, y + 40)], fill=PAPER, width=1)
    for i in range(6):
        px = x + 112 + i * 9
        d.line([(px, y + 46 - i * 5), (px + 7, y + 42 - i * 5)], fill=RED, width=2)
    bx, by = x + 136, y + 8
    for ang in range(0, 360, 45):
        r = 13 if ang % 90 == 0 else 7
        d.line([(bx, by), (bx + r * math.cos(math.radians(ang)), by + r * math.sin(math.radians(ang)))],
               fill=GOLD, width=3)


def icon_clinic(x, y):
    d.rectangle([x + 4, y + 20, x + 96, y + 62], fill=INK)
    d.rectangle([x + 24, y + 36, x + 76, y + 62], fill=PAPER)
    d.rectangle([x + 44, y + 26, x + 56, y + 36], fill=PAPER)
    for i in range(3):
        d.rectangle([x + 30 + i * 16, y + 44, x + 38 + i * 16, y + 56], fill=RED)
    # medical cross
    cx, cy = x + 128, y + 30
    d.rectangle([cx - 6, cy - 18, cx + 6, cy + 18], fill=RED)
    d.rectangle([cx - 18, cy - 6, cx + 18, cy + 6], fill=RED)


for i, (place, head, deck, src) in enumerate(LEADS):
    x = 34 + i * 322
    iw = 296
    if i == 0:
        icon_ship(x, 362)
    elif i == 1:
        icon_city(x, 362)
    else:
        icon_clinic(x, 362)
    tag(place, x, 432)
    yy = fit(head, x, 456, iw, 25, 19, INK, SERIF_B, 3, 1.16)
    body(deck, x, 546, iw, 13.2, 16.6, BODY, SANS, 4)
    caps(src, x, 616, 10.2, color=MUTED, track=1.0)
    if i:
        vline(x - 14, 360, 630, color='#d5cdb8')

rule(34, 640, 990, width=2)

# ---------------------------------------------------------------- map
MX, MY, MW, MH = 34, 660, 560, 130
d.rectangle([MX, MY, MX + MW, MY + MH], fill='#eef1ea')

CONTINENTS = [
    [(-168, 65), (-160, 71), (-140, 70), (-125, 70), (-110, 68), (-95, 72), (-80, 70), (-60, 60), (-55, 50),
     (-65, 45), (-70, 42), (-75, 35), (-81, 25), (-97, 26), (-105, 20), (-115, 30), (-125, 40), (-125, 48),
     (-135, 58), (-150, 60), (-165, 55)],
    [(-80, 10), (-70, 12), (-60, 8), (-50, 0), (-35, -5), (-38, -15), (-48, -25), (-58, -35), (-62, -42),
     (-68, -52), (-75, -50), (-73, -40), (-71, -20), (-78, -8)],
    [(-10, 36), (0, 44), (5, 52), (10, 58), (20, 70), (30, 70), (40, 66), (30, 60), (30, 50), (28, 45),
     (20, 40), (12, 38)],
    [(-17, 15), (-10, 28), (0, 32), (10, 37), (20, 32), (32, 31), (35, 25), (43, 12), (51, 12), (42, -2),
     (40, -15), (35, -25), (25, -34), (18, -34), (12, -18), (9, 4), (-8, 5)],
    [(30, 70), (50, 70), (70, 75), (90, 76), (110, 75), (130, 72), (145, 70), (160, 68), (178, 65), (178, 55),
     (160, 55), (145, 45), (140, 35), (125, 30), (122, 22), (110, 20), (100, 10), (95, 15), (88, 22), (80, 10),
     (72, 20), (62, 25), (56, 25), (50, 30), (45, 38), (40, 45), (35, 50)],
    [(114, -22), (122, -18), (130, -12), (142, -11), (146, -19), (153, -25), (150, -37), (140, -38),
     (130, -32), (120, -34), (114, -28)],
]


def project(lon, lat):
    return MX + (lon + 180) / 360 * MW, MY + (90 - lat) / 180 * MH


for poly in CONTINENTS:
    d.polygon([project(lon, lat) for lon, lat in poly], fill=LAND, outline='#bdb6a4')

PINS = [
    (1, 57.0, 25.0, 'HORMUZ'),
    (2, 46.7, 24.7, 'RIYADH'),
    (3, 34.5, 31.5, 'GAZA'),
    (4, 19.8, 41.3, 'TIRANA'),
    (5, 121.5, 25.0, 'TAIPEI'),
    (6, 71.0, 34.9, 'KUNAR'),
    (7, 32.6, -25.9, 'MAPUTO'),
    (8, -47.9, -15.8, 'BRASILIA'),
    (9, 4.4, 50.8, 'BRUSSELS'),
    (10, 30.5, 50.4, 'KYIV'),
]
for n, lon, lat, _name in PINS:
    px, py = project(lon, lat)
    px, py = int(round(px)), int(round(py))
    d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=RED, outline=PAPER, width=2)
    num = f(11, SANS_B)
    d.text((px - tw(str(n), num) / 2, py - 6), str(n), font=num, fill=PAPER)

caps('WHERE THE STORIES BROKE', MX + 10, MY + 6, 11.0, color=INK)
LEG_A = '  '.join('%d %s' % (n, name) for n, _lon, _lat, name in PINS[:5])
LEG_B = '  '.join('%d %s' % (n, name) for n, _lon, _lat, name in PINS[5:])
caps(LEG_A, MX, MY + MH + 2, 8.2, color=MUTED, track=0.3)
caps(LEG_B, MX, MY + MH + 12, 8.2, color=MUTED, track=0.3)

# ---------------------------------------------------------------- also today
AX, AW = 618, 372
caps('ALSO TODAY', AX, 662, 13.0, color=RED)
rule(AX, 682, 990)

also = [
    ('KYIV', 'Zelensky likens Trump\u2019s talk of a Putin \u201cfriendship\u201d to Hitler.'),
    ('KABUL', 'A blast at a depot near a school in Kunar kills seven.'),
    ('BRASILIA', 'Brazil\u2019s real jumps 4% on Lula\u2019s new finance minister.'),
    ('BRUSSELS', 'EU summit ends after 15 hours with no 2028\u201334 budget.'),
]
yy = 678
for place, text in also:
    caps(place, AX, yy, 10.2, color=BLUE, track=1.0)
    yy = body(text, AX, yy + 14, AW, 12.4, 15.0, BODY, SANS, 1) + 6

# ---------------------------------------------------------------- briefs
rule(34, 800, 990, width=2)
caps('THE REST OF THE DAY', 34, 814, 13.0, color=RED)
caps('TWELVE MORE STORIES', 830, 814, 11.0, color=MUTED, track=1.0)

BRIEFS = [
    ('EUROPE', 'Spain\u2019s S\u00e1nchez fights to hold power as inflation cools to 4.1%.'),
    ('EUROPE', 'In Tirana, students demanding the PM step down clash with police.'),
    ('EUROPE', 'UK and EU edge toward a youth-mobility and trade deal.'),
    ('ASIA', 'Taiwan\u2019s DPP gains cities; the KMT leads in Taipei.'),
    ('ASIA', 'China industrial profits rise 16% in January to October.'),
    ('ASIA', 'India\u2019s NALCO cuts aluminium list prices by 4%.'),
    ('AFRICA', 'Mozambique puts lithium and rare earths under state control.'),
    ('AFRICA', 'Uganda to pull its troops from Lubero within two weeks.'),
    ('AFRICA', 'The AU hands five bases to Somali forces as its drawdown starts.'),
    ('AMERICAS', 'Canada\u2019s top court upholds Quebec\u2019s symbols ban.'),
    ('AMERICAS', 'Mexico calls a US cartel tip line interference in its security.'),
    ('AMERICAS', 'Peru warns 2.5m people of landslide risk after rain.'),
]
for i, (region, text) in enumerate(BRIEFS):
    col, row = i % 2, i // 2
    x = 34 + col * 488
    y = 832 + row * 19
    caps(region, x, y + 1, 9.2, color=BLUE, track=0.8)
    body(text, x + 82, y, 392, 12.0, 14.6, BODY, SANS, 1)

# ---------------------------------------------------------------- markets / sport
rule(34, 948, 990, width=1)
caps('MARKETS  \u00b7  FRIDAY CLOSE', 34, 954, 10.2, color=RED)
d.text((34, 970), 'S&P 7,297 +1.60%   Nasdaq 24,130 +2.31%   VIX 23.81 \u221211.2%', font=f(12.2, SANS_B), fill=INK)
caps('SPORT', 640, 954, 10.2, color=RED)
d.text((640, 970), 'Esp\u00e9rance scored three; Zamalek, Pyramids won.', font=f(12.2, SANS_B), fill=INK)

rule(34, 988, 990)
caps('REPORTS: AP  REUTERS  BLOOMBERG  AFP  GULF NEWS  CENTCOM  ISNA  RRI  RIO TIMES  \u00b7  EVENTS OF 28 NOV 2026',
     34, 994, 8.6, color=MUTED, track=0.35)

OUT.parent.mkdir(parents=True, exist_ok=True)
im.save(OUT)

# ---- audit: text inside the margins, no two strings collide ----
problems = []
for i, a in enumerate(BOXES):
    if a[0] < 28 or a[2] > 996 or a[1] < 18 or a[3] > 1012:
        problems.append(('OUT', a[4][:40], round(a[0]), round(a[2]), round(a[3])))
    if len(a[4]) < 2:
        continue
    for b in BOXES[i + 1:]:
        if len(b[4]) < 2:
            continue
        ox = min(a[2], b[2]) - max(a[0], b[0])
        oy = min(a[3], b[3]) - max(a[1], b[1])
        if ox > 2 and oy > 2:
            problems.append(('HIT', a[4][:30], b[4][:30], round(ox), round(oy)))
print('wrote', OUT, im.size, OUT.stat().st_size, 'bytes; boxes', len(BOXES), 'problems', len(problems))
for p in problems[:40]:
    print('  ', p)
