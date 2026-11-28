"""One page for Saturday 28 November 2026 — a broadsheet front page.

Original drawing; every item comes from reporting first published on
27-28 November 2026 (AP, Reuters, Bloomberg, Gulf News, AFP, Rio Times,
Africa Brief, RRI). Pure vector geometry with Pillow: no network, fixed
fonts, byte-identical runs.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = Path(__file__).parent / 'repo' / 'entry.png'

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
SEA = '#e4e8e0'
LAND = '#d8d3c4'

im = Image.new('RGB', (W, H), PAPER)
d = ImageDraw.Draw(im)

# Every string drawn is recorded, so the geometry audit can prove that no
# text leaves the margins or collides with another string.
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
    key = (size, face)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(face, int(round(size)))
    return _fonts[key]


def tw(text, face):
    return d.textlength(text, font=face)


def wrap(text, face, width):
    rows, row = [], ''
    for word in text.split():
        test = word if not row else row + ' ' + word
        if tw(test, face) <= width:
            row = test
        else:
            if row:
                rows.append(row)
            row = word
    if row:
        rows.append(row)
    return rows


def body(text, x, y, width, size=12, leading=None, color=BODY, face=SANS, maxrows=99):
    font = f(size, face)
    rows = wrap(text, font, width)
    assert len(rows) <= maxrows, (len(rows), text)
    step = leading or size * 1.26
    for i, row in enumerate(rows):
        d.text((x, y + i * step), row, font=font, fill=color)
    return y + (len(rows) - 1) * step + size


def caps(text, x, y, size=10.5, color=MUTED, face=SANS_B, track=1.4):
    font = f(size, face)
    cx = x
    for ch in text:
        d.text((cx, y), ch, font=font, fill=color)
        cx += tw(ch, font) + track
    BOXES.append((x, y, cx - track, y + font.size, text))
    return cx


def rule(x0, y, x1, color=INK, width=1):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


def vline(x, y0, y1, color=INK, width=1):
    d.line([(x, y0), (x, y1)], fill=color, width=width)


def tag(text, x, y, fill=RED, fg=PAPER, size=10.5):
    font = f(size, SANS_B)
    w = tw(text, font) + 12
    d.rectangle([x, y, x + w, y + size + 8], fill=fill)
    d.text((x + 6, y + 3.4), text, font=font, fill=fg)
    return x + w


# ---------------------------------------------------------------- masthead
rule(34, 26, 990)
caps('WORLD NEWS  \u00b7  ONE DAY, ONE PAGE', 34, 33, 10.5)
caps('FIRST REPORTS 27\u201328 NOV 2026  \u00b7  ALL TIMES UTC', 640, 33, 10.5, color=MUTED)

d.text((30, 50), '28 NOVEMBER 2026', font=f(84, SERIF_B), fill=INK)
caps('SATURDAY', 36, 148, 18, color=RED, track=3.4)
caps('26 STORIES  \u00b7  FIVE REGIONS  \u00b7  ONE PAGE', 560, 152, 11, color=INK, track=1.6)

rule(34, 182, 990, width=2)
caps('INSIDE', 34, 189, 10, color=RED)
caps('THE GULF  \u00b7  EUROPE  \u00b7  ASIA-PACIFIC  \u00b7  AFRICA  \u00b7  THE AMERICAS  \u00b7  TECH  \u00b7  SPORT  \u00b7  MARKETS', 96, 189, 9.2)
rule(34, 204, 990)

# ---------------------------------------------------------------- lead
LX, LW = 34, 596
d.rectangle([LX, 214, LX + LW, 360], fill='#efe6d2')
# sea and blockade line
d.rectangle([LX, 312, LX + LW, 360], fill=SEA)
d.line([(LX, 326), (LX + LW, 326)], fill=BLUE, width=1)
for i in range(9):
    x0 = LX + 24 + i * 62
    d.line([(x0, 338), (x0 + 18, 338)], fill=BLUE, width=1)
# tanker
d.polygon([(LX + 330, 298), (LX + 486, 298), (LX + 474, 322), (LX + 342, 322)], fill=INK)
d.rectangle([LX + 378, 278, (LX + 424), 298], fill=INK)
d.rectangle([LX + 428, 288, LX + 446, 298], fill=INK)
# helicopter
d.line([(LX + 120, 250), (LX + 168, 250)], fill=INK, width=3)
d.line([(LX + 128, 244), (LX + 128, 256)], fill=INK, width=2)
d.line([(LX + 160, 244), (LX + 160, 256)], fill=INK, width=2)
d.ellipse([LX + 132, 250, LX + 158, 266], fill=INK)
d.line([(LX + 158, 256), (LX + 186, 254)], fill=INK, width=2)
# dashed interdiction path from helicopter to ship
for i in range(7):
    x0 = LX + 190 + i * 20
    d.line([(x0, 262 + i * 9), (x0 + 11, 268 + i * 9)], fill=RED, width=2)
# burst on the hull
cx, cy = LX + 400, 298
for ang in range(0, 360, 30):
    r = 20 if ang % 60 == 0 else 12
    d.line([(cx, cy), (cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang)))],
           fill=GOLD, width=3)
tag('THE GULF', LX + 12, 222)
caps('US\u2013IRAN WAR  \u00b7  STRAIT OF HORMUZ', LX + 92, 226, 9.8, color=INK)

body('US stops a ship breaching', LX, 366, LW, 34, 40, INK, SERIF_B, 1)
body('its blockade of Iran', LX, 406, LW, 30, 36, INK, SERIF_B, 1)
body('CENTCOM said its forces stopped a vessel trying to run the American blockade of Iranian ports in the Gulf of Oman, the latest '
     'interdiction since the June tanker strike shut the Strait of Hormuz. Iran said it shot down a reconnaissance drone over the '
     'strait; Qatar\u2019s LNG exports are the highest since the war began.',
     LX, 450, LW, 12.0, 15.1, BODY, SANS, 4)
caps('CENTCOM  \u00b7  AP  \u00b7  ISNA  \u00b7  BLOOMBERG', LX, 508, 9.0)

# ---------------------------------------------------------------- secondary A
SX0, SW0 = 650, 340
vline(SX0 - 14, 214, 490, color='#d5cdb8')
# skyline + missile arc
d.rectangle([SX0 + 8, 244, SX0 + 40, 276], fill=INK)
d.rectangle([SX0 + 46, 230, SX0 + 86, 276], fill=INK)
d.rectangle([SX0 + 92, 254, SX0 + 120, 276], fill=INK)
for i in range(5):
    d.line([(SX0 + 52 + i * 7, 236), (SX0 + 52 + i * 7, 244)], fill=PAPER, width=1)
for i in range(6):
    x0 = SX0 + 132 + i * 18
    d.line([(x0, 256 - i * 6), (x0 + 12, 250 - i * 6)], fill=RED, width=2)
for ang in range(0, 360, 45):
    r = 12 if ang % 90 == 0 else 6
    d.line([(SX0 + 250, 226), (SX0 + 250 + r * math.cos(math.radians(ang)), 226 + r * math.sin(math.radians(ang)))],
           fill=GOLD, width=2)
tag('RIYADH', SX0, 218)
body('Saudi defences stop a Houthi cruise missile', SX0, 282, SW0, 18, 22, INK, SERIF_B, 2)
body('Air defences destroyed a cruise missile aimed at Riyadh; Saudi strikes on Sanaa wounded 13. '
     'Saudi Arabia, Pakistan and Turkey pledged joint defence in Islamabad.',
     SX0, 328, SW0, 10.6, 13.2, BODY, SANS, 3)

# ---------------------------------------------------------------- secondary B
rule(SX0 - 14, 378, 990, color='#d5cdb8')
tag('GAZA', SX0, 384)
body('Israeli strike kills two MSF staff at a clinic', SX0, 406, SW0, 18, 22, INK, SERIF_B, 2)
body('The charity said the clinic was marked and its location known to the Israeli army; Israel called the two '
     '\u201cterrorists\u201d. MSF says 17 of its staff have been killed in Gaza.',
     SX0, 450, SW0, 10.6, 13.2, BODY, SANS, 3)

# ---------------------------------------------------------------- world map
MX, MY, MW, MH = 34, 526, 520, 164
d.rectangle([MX, MY, MX + MW, MY + MH], fill='#eef1ea')

CONTINENTS = [
    [(-168, 65), (-160, 71), (-140, 70), (-125, 70), (-110, 68), (-95, 72), (-80, 70), (-60, 60), (-55, 50), (-65, 45), (-70, 42), (-75, 35), (-81, 25), (-97, 26), (-105, 20), (-115, 30), (-125, 40), (-125, 48), (-135, 58), (-150, 60), (-165, 55)],
    [(-80, 10), (-70, 12), (-60, 8), (-50, 0), (-35, -5), (-38, -15), (-48, -25), (-58, -35), (-62, -42), (-68, -52), (-75, -50), (-73, -40), (-71, -20), (-78, -8)],
    [(-10, 36), (0, 44), (5, 52), (10, 58), (20, 70), (30, 70), (40, 66), (30, 60), (30, 50), (28, 45), (20, 40), (12, 38)],
    [(-17, 15), (-10, 28), (0, 32), (10, 37), (20, 32), (32, 31), (35, 25), (43, 12), (51, 12), (42, -2), (40, -15), (35, -25), (25, -34), (18, -34), (12, -18), (9, 4), (-8, 5)],
    [(30, 70), (50, 70), (70, 75), (90, 76), (110, 75), (130, 72), (145, 70), (160, 68), (178, 65), (178, 55), (160, 55), (145, 45), (140, 35), (125, 30), (122, 22), (110, 20), (100, 10), (95, 15), (88, 22), (80, 10), (72, 20), (62, 25), (56, 25), (50, 30), (45, 38), (40, 45), (35, 50)],
    [(114, -22), (122, -18), (130, -12), (142, -11), (146, -19), (153, -25), (150, -37), (140, -38), (130, -32), (120, -34), (114, -28)],
]


def project(lon, lat):
    return MX + (lon + 180) / 360 * MW, MY + (90 - lat) / 180 * MH


for poly in CONTINENTS:
    d.polygon([project(lon, lat) for lon, lat in poly], fill=LAND, outline='#bdb6a4')


def pin(n, lon, lat):
    x, y = project(lon, lat)
    x, y = int(round(x)), int(round(y))
    d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=RED, outline=PAPER, width=1)
    num = f(9, SANS_B)
    d.text((x - tw(str(n), num) / 2, y - 5), str(n), font=num, fill=PAPER)


pin(1, 57.0, 25.0)     # Hormuz
pin(2, 46.7, 24.7)     # Riyadh
pin(3, 34.5, 31.5)     # Gaza
pin(4, 19.8, 41.3)     # Tirana
pin(5, 121.5, 25.0)    # Taipei
pin(6, 71.0, 34.9)     # Kunar
pin(7, 32.6, -25.9)    # Maputo
pin(8, -47.9, -15.8)   # Brasilia
pin(9, 4.4, 50.8)      # Brussels
pin(10, 30.5, 50.4)    # Kyiv

caps('THE MAP  \u00b7  WHERE THE STORIES BROKE', MX + 8, MY + 5, 9.2, color=INK)
caps('NOT TO SCALE', MX + MW - 8 - 60, MY + 5, 8.8)
caps('1 HORMUZ  2 RIYADH  3 GAZA  4 TIRANA  5 TAIPEI  6 KUNAR  7 MAPUTO  8 BRASILIA  9 BRUSSELS  10 KYIV',
     MX + 8, MY + MH + 6, 8.4, color=MUTED, track=0.7)

# ---------------------------------------------------------------- also today
AX, AW = 576, 414
caps('ALSO TODAY', AX, 530, 11.5, color=RED)
rule(AX, 548, 990)

items = [
    ('BRUSSELS', 'EU summit ends without a 2028\u201334 budget after 15 hours; the deal is deferred to December.'),
    ('KYIV', 'Zelensky likens Trump\u2019s talk of a Putin \u201cfriendship\u201d to calling Hitler a friend; a laser downs a drone.'),
    ('KABUL', 'An explosion at a depot near a school in Kunar kills seven students and injures up to 99.'),
    ('SEATTLE', 'Amazon buys AI start-up Decart\u2019s technology in a reported $7.5bn deal for its chips and cloud.'),
    ('SANTIAGO', 'The Event Horizon Telescope resolves the geometry of a black-hole jet in unprecedented detail.'),
]
yy = 554
for place, text in items:
    caps(place, AX, yy, 9.2, color=BLUE, track=1.1)
    bsize = 10.4
    while len(wrap(text, f(bsize, SANS), AW)) > 2 and bsize > 9.0:
        bsize -= 0.2
    yy = body(text, AX, yy + 12, AW, bsize, bsize * 1.22, BODY, SANS, 2) + 5

# ---------------------------------------------------------------- regions
rule(34, 708, 990, width=2)
COLW = 230
REGIONS = [
    ('EUROPE', [
        ('EU backs \u20ac45bn Ukraine loan', '24 states support it; the final decision slips to December.'),
        ('S\u00e1nchez fights to hold power', 'Conservatives press Spain\u2019s PM as inflation cools to 4.1%.'),
        ('Albania protest turns violent', 'Students demanding PM Edi Rama resign clash with police in Tirana.'),
        ('UK and EU near mobility deal', 'Youth mobility and trade are close at their summit.'),
    ]),
    ('ASIA-PACIFIC', [
        ('Taiwan\u2019s ruling party gains', 'The DPP picks up cities; the KMT\u2019s Chiang Wan-an leads in Taipei.'),
        ('China profits up 16%', 'Industrial earnings for January to October outpace last year.'),
        ('India cuts aluminium prices', 'NALCO trims list prices 4% as Chinese output and weak demand weigh.'),
        ('Seoul tracks a Kim visit to China', 'South Korea says reports of a possible trip are monitored closely.'),
    ]),
    ('AFRICA', [
        ('Mozambique names 18 strategic minerals', 'A decree puts lithium, graphite and rare earths under state control.'),
        ('Uganda to quit Lubero', 'Its troops leave eastern DR Congo within two weeks, handing security to Kinshasa.'),
        ('AU hands five bases to Somalia', 'The union starts a troop drawdown as Somali forces take over posts.'),
        ('Burkina Faso restarts Perkoa mine', 'The state reopens the zinc mine four years after a flood killed eight.'),
    ]),
    ('THE AMERICAS', [
        ('Brazil\u2019s real jumps 4%', 'Lula names Bradesco\u2019s Trabuco finance minister; stocks give back a 3.8% rise.'),
        ('Mexico slams a US cartel hotline', 'The government calls the tip line interference in its security.'),
        ('Canada upholds Quebec\u2019s Bill 21', 'The top court keeps the ban on religious symbols for public servants.'),
        ('Peru warns 2.5 million of landslides', 'Seven regions face high risk after days of rain in the Andes.'),
    ]),
]

for ci, (name, rows) in enumerate(REGIONS):
    x = 34 + ci * (COLW + 12)
    caps(name, x, 714, 10.4, color=RED, track=1.5)
    rule(x, 731, x + COLW, color='#bdb6a4')
    yy = 738
    for head, text in rows:
        size = 11.8
        while len(wrap(head, f(size, SANS_B), COLW)) > 1 and size > 9.4:
            size -= 0.2
        yy = body(head, x, yy, COLW, size, size * 1.19, INK, SANS_B, 1)
        bsize = 9.6
        while len(wrap(text, f(bsize, SANS), COLW)) > 2 and bsize > 8.4:
            bsize -= 0.2
        yy = body(text, x, yy + 1, COLW, bsize, bsize * 1.23, BODY, SANS, 2) + 4
        if ci < 3:
            rule(x, yy - 3, x + COLW, color='#ddd6c4')

# ---------------------------------------------------------------- markets / sport
rule(34, 906, 990, width=2)
caps('MARKETS  \u00b7  FRIDAY CLOSE', 34, 912, 9.4, color=RED)
figures = [
    ('7,297', 'S&P 500  +1.60%'),
    ('24,130', 'Nasdaq  +2.31%'),
    ('23.81', 'VIX  \u221211.2%'),
    ('4.94%', 'US 10-year'),
    ('$149.5bn', 'US goods deficit, Oct'),
]
for i, (value, label) in enumerate(figures):
    x = 34 + i * 128
    d.text((x, 926), value, font=f(17, SERIF_B), fill=INK)
    d.text((x, 948), label, font=f(8.6, SANS), fill=MUTED)

caps('SPORT', 700, 912, 9.4, color=RED)
body('Davis Cup: Spain 2-0 Britain, Italy next', 700, 927, 290, 9.5, 11.6, BODY, SANS, 1)
body('CAF: Esp\u00e9rance 3, Zamalek and Pyramids win', 700, 945, 290, 9.5, 11.6, BODY, SANS, 1)

rule(34, 966, 990)
caps('REPORTS: AP  REUTERS  BLOOMBERG  AFP  GULF NEWS  CENTCOM  ISNA  THE RIO TIMES  \u00b7  EVENTS OF 28 NOV 2026  \u00b7  DATE CHECK 2026-11-28',
     34, 973, 8.6, color=MUTED)

OUT.parent.mkdir(parents=True, exist_ok=True)
im.save(OUT)

# ---- audit: text stays inside the margins and never collides ----
collisions = []
for i, a in enumerate(BOXES):
    if a[0] < 30 or a[2] > 994 or a[1] < 18 or a[3] > 1006:
        collisions.append(('OUT', a[4][:40], round(a[0]), round(a[2]), round(a[3])))
    if len(a[4]) < 2:
        continue
    for b in BOXES[i + 1:]:
        ox = min(a[2], b[2]) - max(a[0], b[0])
        oy = min(a[3], b[3]) - max(a[1], b[1])
        if ox > 2 and oy > 2:
            collisions.append(('HIT', a[4][:30], b[4][:30], round(ox), round(oy)))
print('wrote', OUT, im.size, OUT.stat().st_size, 'bytes; boxes', len(BOXES), 'collisions', len(collisions))
for c in collisions[:40]:
    print('  ', c)
