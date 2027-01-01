# -*- coding: utf-8 -*-
"""Lern-Schaubild Protonenzerfall / Super-Kamiokande, 1920x1080 (16:9)."""
from PIL import Image, ImageDraw, ImageFont

import os
import glob

S = 2
W, H = 1920, 1080

def find_font_dir():
    candidates = [os.environ.get('DEJAVU_FONT_DIR', ''), '/usr/share/fonts/truetype/dejavu/',
                  '/usr/share/fonts/dejavu/', 'C:/Windows/Fonts/']
    candidates += glob.glob('/home/*/.local/lib/python3*/site-packages/matplotlib/mpl-data/fonts/ttf/')
    candidates += glob.glob('/usr/local/lib/python3*/site-packages/matplotlib/mpl-data/fonts/ttf/')
    for c in candidates:
        if c and os.path.exists(os.path.join(c, 'DejaVuSans.ttf')):
            return c
    raise SystemExit('DejaVuSans.ttf nicht gefunden. Bitte DEJAVU_FONT_DIR auf den Ordner mit den DejaVu-Schriften setzen.')

FONT_DIR = find_font_dir()
FN = {'regular': 'DejaVuSans.ttf', 'bold': 'DejaVuSans-Bold.ttf',
      'italic': 'DejaVuSans-Oblique.ttf', 'bolditalic': 'DejaVuSans-BoldOblique.ttf'}

BG = '#F5F7FA'
INK = '#16233A'
MUTED = '#55617A'
FAINT = '#6B7690'
CARD_BORDER = '#DFE5EE'
CHIP_BG = '#FDECEC'
CHIP_LINE = '#F1A7A7'
CHIP_INK = '#B42318'

STAGES = [
    {'color': '#2563EB', 'title': 'Teilchen & Theorie',
     'q': 'Was wird beobachtet — und was hält es für stabil?'},
    {'color': '#0D9488', 'title': 'Zerfall & Bausteine',
     'q': 'Was zerfällt — und welche Trümmer bleiben?'},
    {'color': '#7C3AED', 'title': 'Licht & Falschsignale',
     'q': 'Wie wird es sichtbar — und wie täuscht das Licht?'},
    {'color': '#D97706', 'title': 'Messmenge',
     'q': 'Wie viel Wasser wird wie lange beobachtet?'},
    {'color': '#DC2626', 'title': 'Grenzwert',
     'q': 'Was folgt aus null Treffern und einem Kandidaten?'},
]

_fonts = {}
def font(size, style='regular'):
    key = (size, style)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(FONT_DIR + FN[style], max(1, int(round(size * S))))
    return _fonts[key]

img = Image.new('RGB', (W * S, H * S), BG)
d = ImageDraw.Draw(img)

def rect(x, y, w, h, fill=None, outline=None, width=1, radius=0):
    box = [x * S, y * S, (x + w) * S, (y + h) * S]
    if radius:
        d.rounded_rectangle(box, radius=radius * S, fill=fill, outline=outline, width=max(1, int(width * S)))
    else:
        d.rectangle(box, fill=fill, outline=outline, width=max(1, int(width * S)))

def ellipse(cx, cy, rx, ry, fill=None, outline=None, width=1):
    d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S],
              fill=fill, outline=outline, width=max(1, int(width * S)))

def line(points, fill, width=1):
    d.line([(x * S, y * S) for x, y in points], fill=fill, width=max(1, int(width * S)), joint='curve')

def polygon(points, fill=None, outline=None):
    d.polygon([(x * S, y * S) for x, y in points], fill=fill, outline=outline)

def text(x, y, s, size=18, style='regular', fill=INK, anchor='lt'):
    d.text((x * S, y * S), s, font=font(size, style), fill=fill, anchor=anchor)

def tw(s, size, style='regular'):
    return d.textlength(s, font=font(size, style)) / S

def wrap(s, size, style, maxw):
    lines = []
    for para in s.split('\n'):
        words, cur = para.split(' '), ''
        for word in words:
            trial = word if not cur else cur + ' ' + word
            if tw(trial, size, style) <= maxw or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines

def arrow(x1, y1, x2, y2, color, width=2.5, head=9):
    line([(x1, y1), (x2, y2)], color, width)
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    for da in (math.radians(155), math.radians(-155)):
        line([(x2, y2), (x2 + head * math.cos(ang + da), y2 + head * math.sin(ang + da))], color, width)

# ---------------------------------------------------------------- icons
def i_proton(cx, cy, c):
    ellipse(cx, cy, 13, 13, fill=c)
    line([(cx - 6, cy), (cx + 6, cy)], '#FFFFFF', 2.4)
    line([(cx, cy - 6), (cx, cy + 6)], '#FFFFFF', 2.4)

def i_frame(cx, cy, c):
    rect(cx - 14, cy - 12, 28, 24, outline=c, width=2, radius=3)
    for dx in (-7, 0, 7):
        ellipse(cx + dx, cy, 2.4, 2.4, fill=c)

def i_gut(cx, cy, c):
    for dy in (-9, 0, 9):
        line([(cx - 15, cy + dy), (cx - 1, cy)], c, 2)
    line([(cx - 1, cy), (cx + 10, cy)], c, 2.6)
    arrow(cx + 4, cy, cx + 15, cy, c, 2.6, 7)

def i_decay(cx, cy, c):
    ellipse(cx, cy, 4.5, 4.5, fill=c)
    arrow(cx + 5, cy - 5, cx + 15, cy - 13, c, 2.2, 6)
    arrow(cx - 5, cy + 5, cx - 15, cy + 13, c, 2.2, 6)

def i_quarks(cx, cy, c):
    ellipse(cx, cy, 14, 14, outline=c, width=2)
    for dx, dy in ((-5, -4), (5, -4), (0, 6)):
        ellipse(cx + dx, cy + dy, 3, 3, fill=c)

def i_pion(cx, cy, c):
    for sx, sy in ((-9, 7), (9, -7)):
        ellipse(cx + sx, cy + sy, 3.4, 3.4, fill=c)
        for a in range(0, 360, 45):
            import math
            r1, r2 = 5.5, 9
            line([(cx + sx + r1 * math.cos(math.radians(a)), cy + sy + r1 * math.sin(math.radians(a))),
                  (cx + sx + r2 * math.cos(math.radians(a)), cy + sy + r2 * math.sin(math.radians(a)))], c, 1.6)
    line([(cx - 4, cy + 3), (cx + 4, cy - 3)], c, 1.8)

def i_anti(cx, cy, c):
    for dx, r in ((-7, 6), (7, 9)):
        ellipse(cx + dx, cy, r, r, outline=c, width=2)
        line([(cx + dx - 3, cy), (cx + dx + 3, cy)], c, 1.8)
        line([(cx + dx, cy - 3), (cx + dx, cy + 3)], c, 1.8)

def i_ring(cx, cy, c):
    import math
    for a in range(0, 360, 30):
        ellipse(cx + 13 * math.cos(math.radians(a)), cy + 9 * math.sin(math.radians(a)), 1.8, 1.8, fill=c)
    ellipse(cx, cy, 2.6, 2.6, fill=c)
    line([(cx, cy), (cx - 12, cy - 8)], c, 1.4)
    line([(cx, cy), (cx + 12, cy - 8)], c, 1.4)

def i_neutrino(cx, cy, c):
    import math
    for a in range(0, 360, 45):
        ellipse(cx + 10 * math.cos(math.radians(a)), cy + 7 * math.sin(math.radians(a)) + 5, 1.7, 1.7, fill=c)
    text(cx, cy - 15, 'ν', 17, 'bold', c, anchor='mt')
    arrow(cx, cy - 5, cx, cy + 1, c, 1.8, 5)

def i_fiducial(cx, cy, c):
    rect(cx - 14, cy - 12, 28, 24, outline=c, width=2, radius=2)
    x0, y0, x1, y1 = cx - 8, cy - 6, cx + 8, cy + 6
    for x in range(int(x0), int(x1), 4):
        line([(x, y0), (min(x + 2, x1), y0)], c, 1.6)
        line([(x, y1), (min(x + 2, x1), y1)], c, 1.6)
    for y in range(int(y0), int(y1), 4):
        line([(x0, y), (x0, min(y + 2, y1))], c, 1.6)
        line([(x1, y), (x1, min(y + 2, y1))], c, 1.6)

def i_exposure(cx, cy, c):
    polygon([(cx - 8, cy - 12), (cx - 13, cy - 1), (cx - 13, cy + 4),
             (cx - 8, cy + 9), (cx - 3, cy + 4), (cx - 3, cy - 1)], fill=c)
    ellipse(cx + 7, cy + 1, 8, 8, outline=c, width=2)
    line([(cx + 7, cy + 1), (cx + 7, cy - 4)], c, 1.8)
    line([(cx + 7, cy + 1), (cx + 11, cy + 3)], c, 1.8)

def i_hourglass(cx, cy, c):
    line([(cx - 9, cy - 13), (cx + 9, cy - 13)], c, 2.2)
    line([(cx - 9, cy + 13), (cx + 9, cy + 13)], c, 2.2)
    polygon([(cx - 7, cy - 11), (cx + 7, cy - 11), (cx, cy)], outline=c)
    polygon([(cx - 7, cy + 11), (cx + 7, cy + 11), (cx, cy)], outline=c)
    line([(cx - 7, cy - 11), (cx, cy), (cx + 7, cy - 11)], c, 1.8)
    line([(cx - 7, cy + 11), (cx, cy), (cx + 7, cy + 11)], c, 1.8)
    ellipse(cx, cy + 7, 2.6, 2.6, fill=c)

ICONS = {'proton': i_proton, 'frame': i_frame, 'gut': i_gut, 'decay': i_decay,
         'quarks': i_quarks, 'pion': i_pion, 'anti': i_anti, 'ring': i_ring,
         'neutrino': i_neutrino, 'fiducial': i_fiducial, 'exposure': i_exposure,
         'hourglass': i_hourglass}

# ---------------------------------------------------------------- content
CARDS = [
    [  # Etappe 1
        {'name': 'Proton', 'en': 'proton', 'level': 'A', 'icon': 'proton',
         'label': 'Positiver Wasserstoffkern, Baustein des Wassers',
         'merks': ['→ Zwei davon stecken in jedem H₂O-Molekül']},
        {'name': 'Standardmodell', 'en': 'Standard Model', 'level': 'A', 'icon': 'frame',
         'label': 'Rahmenwerk der Teilchenphysik',
         'merks': ['→ Hier gilt das Proton als stabil']},
        {'name': 'Große vereinheitlichte Theorien (GUT)', 'en': 'Grand Unified Theories', 'level': 'A', 'icon': 'gut',
         'label': 'Vereint drei Grundkräfte',
         'merks': ['→ Erweitert das Standardmodell, sagt Zerfall voraus']},
    ],
    [  # Etappe 2
        {'name': 'Protonenzerfall', 'en': 'proton decay', 'level': 'A', 'icon': 'decay',
         'label': 'Zerfall in zwei Teilchen',
         'merks': ['→ Gesucht: p → e⁺π⁰ und p → μ⁺π⁰']},
        {'name': 'Quarks', 'en': 'quarks', 'level': 'B', 'icon': 'quarks',
         'label': 'Drei Quarks bilden ein Proton',
         'merks': ['→ Familiewechsel möglich']},
        {'name': 'Neutrales Pion (π⁰)', 'en': 'neutral pion', 'level': 'B', 'icon': 'pion',
         'label': 'Zerfällt sofort in zwei Lichtblitze',
         'merks': ['→ Fliegt entgegengesetzt zu e⁺ / μ⁺']},
        {'name': 'Positron / Antimyon', 'en': 'positron / antimuon', 'level': 'B', 'icon': 'anti',
         'label': 'Anti-Elektron bzw. Anti-Myon',
         'merks': ['→ e⁺ leicht, μ⁺ schwerer']},
    ],
    [  # Etappe 3
        {'name': 'Cherenkov-Ring', 'en': 'Cherenkov ring', 'level': 'B', 'icon': 'ring',
         'label': 'Lichtkegel → Ring an der Wand',
         'merks': ['→ Aus Ringen folgt die Flugrichtung']},
        {'name': 'Atmosphärischer Neutrino-Untergrund', 'en': 'atmospheric neutrino background', 'level': 'B', 'icon': 'neutrino',
         'label': 'Neutrinos erzeugen ähnliche Lichtringe',
         'merks': ['→ Erwarteter Untergrund: 0,94 (μ⁺) / 0,59 (e⁺) Ereignisse'],
         'chip': '1 Treffer ≠ Nachweis'},
    ],
    [  # Etappe 4
        {'name': 'Ausgewerteter Innenbereich', 'en': 'fiducial volume', 'level': 'B', 'icon': 'fiducial',
         'label': 'Zone mit Mindestabstand zur Tankwand',
         'merks': ['→ Wandabstand 2 m → 1 m: 22.500 → 27.200 t Wasser']},
        {'name': 'Exposition (kton·Jahre)', 'en': 'kton · years exposure', 'level': 'B', 'icon': 'exposure',
         'label': 'Beobachtete Wassermasse × Zeit',
         'merks': ['→ 450.000 t · 1 Jahr = 450 kton·Jahre']},
    ],
    [  # Etappe 5
        {'name': 'Partielle Lebensdauer', 'en': 'partial lifetime · 90-%-Untergrenze', 'level': 'A', 'icon': 'hourglass',
         'label': 'Kehrwert der höchstens erlaubten Zerfallsrate',
         'merks': ['→ e⁺-Modus: mehr als 2,4·10³⁴ Jahre',
                   '→ μ⁺-Modus: mehr als 1,6·10³⁴ Jahre, 90 % Sicherheitsniveau'],
         'note': 'Beobachtet: 0 Kandidaten (e⁺), 1 Kandidat (μ⁺) — passt zum erwarteten Untergrund.',
         'chip': 'Untergrenze ≠ gemessene Lebensdauer'},
    ],
]

# ---------------------------------------------------------------- measure / draw cards
PAD = 12
ICON = 32

def card_metrics(c, w):
    text_w = w - PAD * 2 - ICON - 10
    inner_w = w - PAD * 2
    name_style = 'bold' if c['level'] == 'A' else 'regular'
    name_size = 21 if c['level'] == 'A' else 20
    m = {'text_w': text_w, 'inner_w': inner_w, 'name_lines': wrap(c['name'], name_size, name_style, text_w),
         'en_lines': wrap(c['en'], 13.5, 'italic', inner_w) if c.get('en') else [],
         'label_lines': wrap(c['label'], 17.5, 'regular', inner_w),
         'merk_lines': [ln for mk in c.get('merks', []) for ln in wrap(mk, 15, 'italic', inner_w)],
         'note_lines': wrap(c['note'], 13.5, 'regular', inner_w) if c.get('note') else [],
         'chip_lines': wrap(c['chip'], 15, 'bold', inner_w - 20) if c.get('chip') else []}
    return m

def measure(c, w):
    m = card_metrics(c, w)
    h = PAD + max(len(m['name_lines']) * 25, ICON) + 6
    if m['en_lines']:
        h += len(m['en_lines']) * 17 + 4
    h += len(m['label_lines']) * 22 + 4
    if m['merk_lines']:
        h += len(m['merk_lines']) * 19 + 4
    if m['note_lines']:
        h += len(m['note_lines']) * 16 + 6
    if m['chip_lines']:
        h += 2 + 12 + len(m['chip_lines']) * 20
    h += PAD
    return h

def draw_card(c, x, y, w, stage_color):
    m = card_metrics(c, w)
    inner_w = m['inner_w']
    text_x = x + PAD + ICON + 10
    is_a = c['level'] == 'A'
    rect(x, y, w, measure(c, w), fill='#FFFFFF', outline=stage_color if is_a else CARD_BORDER,
         width=1.4 if is_a else 1, radius=10)
    ICONS[c['icon']](x + PAD + ICON / 2, y + PAD + ICON / 2, stage_color)
    name_style = 'bold' if is_a else 'regular'
    name_size = 21 if is_a else 20
    name_color = INK if is_a else '#24314D'
    ny = y + PAD
    for i, ln in enumerate(m['name_lines']):
        text(text_x, ny + i * 25, ln, name_size, name_style, name_color)
    if is_a:
        rect(x + w - PAD - 24, y + PAD, 24, 22, fill=stage_color, radius=6)
        text(x + w - PAD - 12, y + PAD + 11, 'A', 13, 'bold', '#FFFFFF', anchor='mm')
    ny = y + PAD + max(len(m['name_lines']) * 25, ICON) + 6
    for ln in m['en_lines']:
        text(x + PAD, ny, ln, 13.5, 'italic', FAINT)
        ny += 17
    if m['en_lines']:
        ny += 4
    for ln in m['label_lines']:
        text(x + PAD, ny, ln, 17.5, 'regular', '#33415C')
        ny += 22
    ny += 4
    for ln in m['merk_lines']:
        text(x + PAD, ny, ln, 15, 'italic', MUTED)
        ny += 19
    if m['merk_lines']:
        ny += 4
    for ln in m['note_lines']:
        text(x + PAD, ny, ln, 13.5, 'regular', FAINT)
        ny += 16
    if m['note_lines']:
        ny += 6
    if m['chip_lines']:
        ny += 2
        chip_h = 12 + len(m['chip_lines']) * 20 + 8 - 8
        rect(x + PAD, ny, inner_w, chip_h, fill=CHIP_BG, outline=CHIP_LINE, width=1, radius=7)
        cy = ny + 6
        for ln in m['chip_lines']:
            text(x + PAD + 10, cy, ln, 15, 'bold', CHIP_INK)
            cy += 20

# ---------------------------------------------------------------- header
text(64, 30, 'LERN-SCHAUBILD · PROTONENZERFALL BEI SUPER-KAMIOKANDE', 15, 'bold', MUTED)
hook = ('Tief unter einem japanischen Berg lagert ein Tank mit reinem Wasser: Zerfallen seine positiv '
        'geladenen Wasserstoffkerne von selbst — oder bleiben sie für immer unverändert? Gesucht wird seit '
        'Jahrzehnten. Gefunden wurde ein einziger Treffer, der auch ein harmloses Störsignal sein kann.')
hy = 60
for ln in wrap(hook, 23.5, 'regular', 1110):
    text(64, hy, ln, 23.5, 'regular', INK)
    hy += 32

# Leit-Illustration: Berg, Wassertank, Sensoren, Lichtringe
mx0, mx1 = 1226, 1856
polygon([(mx0, 96), (mx0 + 70, 52), (mx0 + 130, 78), (mx0 + 210, 30), (mx0 + 290, 74),
         (mx0 + 370, 44), (mx0 + 450, 82), (mx0 + 520, 56), (mx1, 96)], fill='#C3CFDF')
rect(mx0, 96, mx1 - mx0, 76, fill='#E9EEF5')
line([(mx0, 96), (mx1, 96)], '#AEBCCd'.upper(), 1.5)
tx0, ty0, tx1, ty1 = 1400, 106, 1682, 164
rect(tx0, ty0, tx1 - tx0, ty1 - ty0, fill='#DBEAFE', outline='#475569', width=2, radius=8)
import math
for sx in range(tx0 + 14, tx1 - 8, 22):
    ellipse(sx, ty0 + 7, 1.9, 1.9, fill='#0F172A')
for sy in range(ty0 + 18, ty1 - 6, 20):
    ellipse(tx0 + 7, sy, 1.9, 1.9, fill='#0F172A')
    ellipse(tx1 - 7, sy, 1.9, 1.9, fill='#0F172A')
for rx, ry in ((30, 11), (17, 6)):
    ellipse(1540, 138, rx, ry, outline='#0284C7', width=1.8)
ellipse(1540, 138, 2.6, 2.6, fill='#0284C7')
text(1226, 182, 'Schema: Wassertank mit Lichtsensoren an der Innenwand (Super-Kamiokande)', 13, 'regular', FAINT)
line([(64, 208), (1856, 208)], '#DDE3EC', 1)

# ---------------------------------------------------------------- columns
MARGIN, GAP, COL_W = 64, 52, 316
total_w = 5 * COL_W + 4 * GAP
x0 = (W - total_w) / 2
BAND_Y, BAND_H = 224, 104
TOP, BOTTOM = BAND_Y + BAND_H + 16, 948

for i, stage in enumerate(STAGES):
    x = x0 + i * (COL_W + GAP)
    c = stage['color']
    rect(x, BAND_Y, COL_W, BAND_H, fill=c, radius=12)
    rect(x, BAND_Y + BAND_H / 2, COL_W, BAND_H / 2, fill=c)
    text(x + 16, BAND_Y + 12, f'ETAPPE {i + 1}', 13, 'bold', '#FFFFFF')
    text(x + 16, BAND_Y + 32, stage['title'], 21, 'bold', '#FFFFFF')
    qy = BAND_Y + 64
    for ln in wrap(stage['q'], 13.5, 'regular', COL_W - 32):
        text(x + 16, qy, ln, 13.5, 'regular', '#EAF0FF')
        qy += 17
    if i < 4:
        ax = x + COL_W + GAP / 2
        arrow(ax - 15, 645, ax + 15, 645, '#94A3B8', 3, 10)

    cards = CARDS[i]
    heights = [measure(cd, COL_W) for cd in cards]
    n = len(cards)
    space = (BOTTOM - TOP) - sum(heights)
    if n == 1:
        ys = [TOP + max(0, space) * 0.30]
    else:
        extra = max(0, space - 18 * (n - 1))
        gap = 18 + min(30, extra // (n - 1))
        used = sum(heights) + gap * (n - 1)
        y = TOP + max(0, (BOTTOM - TOP - used)) * 0.25
        ys = []
        for h in heights:
            ys.append(y)
            y += h + gap
    for cd, y in zip(cards, ys):
        draw_card(cd, x, y, COL_W, c)

# ---------------------------------------------------------------- footer
rect(64, 962, 1792, 46, fill='#FEF3C7', outline='#FCD34D', width=1, radius=10)
ellipse(90, 985, 11, 11, fill='#B45309')
text(90, 985, '!', 15, 'bold', '#FFFFFF', anchor='mm')
text(112, 985, 'Offen: Zerfallen die Kerne überhaupt? Geprüft wurden nur zwei Zerfallsmodi — der eine Treffer kann atmosphärischer Neutrino-Untergrund sein.',
     17, 'bold', '#92400E', anchor='lm')
text(64, 1022, 'Quellen: scinexx.de „Riesentank untersucht, ob Protonen von selbst zerfallen können“ (1.1.2027) · Super-Kamiokande-Kollaboration, Physical Review D 102, 112011 (2020)',
     13.5, 'regular', '#64748B')
text(64, 1044, 'Badge A = Stufe-A-Begriff (zentral) · ohne Badge = Stufe B · ≠-Anker = häufiger Denkfehler · Pfeile = Lernreihenfolge · Etiketten, Leitfragen und Anker: didaktische Ergänzungen, keine Zitate.',
     13, 'regular', '#94A3B8')

img = img.resize((W, H), Image.LANCZOS)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lern_schaubild_protonenzerfall_16x9.png')
img.save(out)
print('saved', out, img.size)
