#!/usr/bin/env python3
"""README header for ASRP_Ecosystem_Marketing: concept A, "building section".

Above the street line is how far each part is built, one floor per stage, with one window per part of the main page's
stage table: filled green = running, double sky frame = built, long violet dashes = in development, grey dots = planned;
a star over the roof = long-term vision. The counts are taken from docs/data/hub.json by the code that writes that table
(tools/build_ecosystem.py), so the banner and the table cannot disagree. Stage colours are those of every other figure;
everything that is not a stage is drawn in neutral light tones, and gold is left to money. Below the street, piles go into
hatched ground: what the ecosystem rests on (studies, patent applications, publications and reports, legal entities). Four
arched doors at street level are the ways to join (Partner, Support, Study, Read).

Writes docs/assets/banner/hero-banner.{en,ru}.svg (1200 wide), hero-banner-mobile.{en,ru}.svg (470 wide) and PNG
twins (rsvg-convert; desktop x1.5, phone x2). Stdlib only. Colours and fonts come from tools/theme/asrp-dark.json.
Text is measured with tools/font_widths.json when present (max of Arial and DejaVu widths, +1 %), otherwise with a
conservative estimate; the build aborts if any label overflows its box or is set below 15 units.

    python3 tools/build_header.py            # write SVG + PNG
    python3 tools/build_header.py --check    # exit 1 if the SVGs on disk differ from what would be written
    python3 tools/build_header.py --no-png   # SVG only
"""
import json
import os
import shutil
import subprocess
import sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "docs", "assets", "banner")
sys.path.insert(0, HERE)
from build_ecosystem import Hub  # noqa: E402

THEME = json.load(open(os.path.join(HERE, "theme", "asrp-dark.json"), encoding="utf-8"))
C = THEME["colors"]
FONT = THEME["fonts"]["sans"]
FS_MIN = 15

# ---------------------------------------------------------------- measuring
_FW_PATH = os.path.join(HERE, "font_widths.json")
_FW = json.load(open(_FW_PATH, encoding="utf-8"))["metrics"] if os.path.exists(_FW_PATH) else None
NBSP = "\u00a0"


def _adv(ch, bold):
    if ch == NBSP:
        ch = " "
    if _FW is None:  # conservative estimate: wide Cyrillic/caps-safe
        return 720 if bold else 660
    key = "bold" if bold else "regular"
    vals = [_FW[m][key].get(ch) for m in ("render", "wide")]
    vals = [v for v in vals if v is not None]
    return max(vals) if vals else 1000


def tw(s, size, bold=False, ls=0.0):
    return sum(_adv(ch, bold) for ch in s) * size / 1000 * 1.01 + ls * len(s)


def wrap(s, size, width, bold=False, ls=0.0):
    words, lines, cur = [], [], ""
    for w in s.split(" "):          # a separator dot stays with the word before it
        if w == "·" and words:
            words[-1] += " ·"
        else:
            words.append(w)
    for w in words:
        cand = (cur + " " + w) if cur else w
        if tw(cand, size, bold, ls) <= width or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return [ln[:-2] if ln.endswith(" ·") else ln for ln in lines]


def wrap_balanced(s, size, width, bold=False, ls=0.0):
    """Same line count as wrap(), but the split that makes the longest line shortest (no orphan words)."""
    n = len(wrap(s, size, width, bold, ls))
    if n != 2:
        return wrap(s, size, width, bold, ls)
    words = s.split(" ")
    best = None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        a = a[:-2] if a.endswith(" ·") else a
        m = max(tw(a, size, bold, ls), tw(b, size, bold, ls))
        if m <= width and (best is None or m < best[0]):
            best = (m, [a, b])
    return best[1] if best else wrap(s, size, width, bold, ls)


# ---------------------------------------------------------------- content (EN / RU)
# Stages: counted from docs/data/hub.json (the parts listed on the main page), as of the date of docs/data/money_wheel.json.
# 5 public studies, 11 publications and reports: ASRP_Research_Hub registry (checked 2026-12-21).
# 7 patent applications in 6 families, none granted: README "Research and IP" (6 Kazpatent + PCT/KZ2026/000010,
# deemed withdrawn 2026-05-12). 2 legal entities: ASRP LLC (Florida) and TOO PNIR (Kazakhstan); the UK entity,
# dissolved in 2019, is not counted. 4 ways to join: the four doors.
_hub = Hub()
_stages = [_hub.stage(p["ref"]) for p in _hub.d["parts"]]
N = {k: _stages.count(k) for k in ("on", "built", "dev", "plan", "vision")}
FLOORS = ("plan", "dev", "built", "on")     # from the roof down
_date = json.load(open(os.path.join(ROOT, "docs", "data", "money_wheel.json"), encoding="utf-8"))["as_of"]
Y, M, D = (int(x) for x in _date.split("-"))
MONTH = {"en": "January February March April May June July August September October November December".split()[M - 1],
         "ru": "января февраля марта апреля мая июня июля августа сентября октября ноября декабря".split()[M - 1]}
DATE = {k: f"{D}\u00a0{v}\u00a0{Y}" for k, v in MONTH.items()}

T = {
    "en": {
        "eyebrow": "ADVANCED SCIENTIFIC RESEARCH PROJECTS · ASRP",
        "title": "ASRP Ecosystem",
        "subtitle": "The way into ASRP: what is built, what it rests on, and how to join.",
        "chips": [("live", f"{N['on']} running · {N['built']} built"), ("study", "5 public studies"),
                  ("app", "7 patent applications · not granted"), ("join", "4 ways to join")],
        "asof": f"Stages as of {DATE['en']}. Research counts checked on 21\u00a0December\u00a02026.",
        "built": "HOW FAR IT IS BUILT", "rests": "WHAT IT RESTS ON",
        "stage": {"on": "running", "built": "built", "dev": "in development", "plan": "planned", "vision": "long-term vision"},
        "doors": ["Partner", "Support", "Study", "Read"],
        "piles": [("5", "public studies", "GitHub"),
                  ("7", "patent applications", "6 families · not\u00a0granted"),
                  ("11", "publications and reports", "Research\u00a0Hub"),
                  ("2", "legal entities", "USA · Kazakhstan")],
        "title_svg": "ASRP Ecosystem: what is built, what it rests on, and how to join",
        "desc": ("ASRP Ecosystem header drawn as a building in section. Above the street line is how far "
                 f"each part is built, one floor per stage and one window per part: {N['on']} running (filled green), "
                 f"{N['built']} built (double sky frames), {N['dev']} in development (violet dashes), {N['plan']} planned (grey dots) and "
                 f"{N['vision']} long-term vision (a star over the roof), counted from the stage table of the main page as of {DATE['en']}. "
                 "Piles going into "
                 "the ground show what it rests on: 5 public studies and 11 publications and reports (ASRP Research "
                 "Hub registry, checked 2026-12-21), 7 patent applications in 6 families, none granted (6 Kazakhstan "
                 "national applications and PCT/KZ2026/000010, deemed withdrawn), and 2 legal entities (ASRP LLC, "
                 "Florida, USA; TOO PNIR, Kazakhstan; the UK entity, dissolved in 2019, is not counted). Four doors at "
                 "street level are the 4 ways to join: Partner, Support, Study, Read."),
    },
    "ru": {
        "eyebrow": "ADVANCED SCIENTIFIC RESEARCH PROJECTS · ASRP",
        "title": "Экосистема ASRP",
        "subtitle": "Вход в ASRP: что построено, на\u00a0чём стоит и\u00a0как подключиться.",
        "chips": [("live", f"{N['on']}\u00a0работают · {N['built']}\u00a0построены"),
                  ("study", "5\u00a0открытых исследований"),
                  ("app", "7\u00a0патентных заявок · не\u00a0выданы"), ("join", "4\u00a0способа подключиться")],
        "asof": f"Стадии — на {DATE['ru']}. Числа по исследованиям проверены 21\u00a0декабря\u00a02026.",
        "built": "НАСКОЛЬКО ПОСТРОЕНО", "rests": "НА ЧЁМ СТОИТ",
        "stage": {"on": "работают", "built": "построены", "dev": "в разработке", "plan": "в планах", "vision": "долгосрочное видение"},
        "doors": ["Партнёрство", "Поддержать", "Учиться", "Читать"],
        "piles": [("5", "открытых исследований", "GitHub"),
                  ("7", "патентных заявок", "6\u00a0семейств · не\u00a0выданы"),
                  ("11", "публикаций и\u00a0отчётов", "Research\u00a0Hub"),
                  ("2", "юрлица", "США · Казахстан")],
        "title_svg": "Экосистема ASRP: что построено, на чём стоит и как подключиться",
        "desc": ("Шапка «Экосистема ASRP» нарисована как здание в разрезе. Над линией улицы — насколько "
                 f"построена каждая часть, этаж на стадию и окно на часть: {N['on']} работают (зелёные окна), "
                 f"{N['built']} построены (двойные голубые рамки), {N['dev']} в разработке (фиолетовый штрих), {N['plan']} в планах (серые точки) и "
                 f"{N['vision']} долгосрочное видение (звезда над крышей); подсчёт по таблице стадий главной страницы на {DATE['ru']}. "
                 "Сваи, уходящие в грунт, показывают, на чём это стоит: 5 открытых исследований и 11 "
                 "публикаций и отчётов (реестр ASRP Research Hub, проверено 2026-12-21), 7 патентных заявок в 6 "
                 "семействах, ни одна не выдана (6 национальных заявок в Казахстане и PCT/KZ2026/000010, считается "
                 "отозванной), и 2 юрлица (ASRP LLC, Флорида, США; ТОО ПНИР, Казахстан; британское юрлицо, "
                 "ликвидированное в 2019 году, не считается). Четыре двери на уровне улицы — 4 способа подключиться: "
                 "партнёрство, поддержка, учёба, чтение."),
    },
}

SCOL = {"on": C["verified"], "built": C["accent"], "dev": C["accent2"], "plan": C["planned"], "vision": C["text"]}
PILE_STYLE = [  # (colour, filled, shaft width): neutral tones, a stage colour here would read as a stage
    (C["text"], True, 6), (C["muted"], True, 6), (C["text"], True, 4), (C["muted"], False, 12)]
PILE_COUNTS = [5, 7, 11, 2]
D_STEP = lambda i: (10, 12, 12, 20)[i] if i != 2 else 10
P_STEP = lambda i: (10, 10, 8, 18)[i]


# ---------------------------------------------------------------- SVG writer
class Svg:
    def __init__(self, name):
        self.name, self.parts = name, []

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size, fill, bold=False, anchor="start", ls=0.0, box=None):
        if size < FS_MIN:
            sys.exit(f"build_header[{self.name}]: '{s}' set at {size} < {FS_MIN}")
        if box is not None and tw(s, size, bold, ls) > box + 0.01:
            sys.exit(f"build_header[{self.name}]: '{s}' is {tw(s, size, bold, ls):.1f} wide, box {box:.1f}")
        extra = f' letter-spacing="{ls:g}"' if ls else ""
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        w = ' font-weight="700"' if bold else ""
        self.add(f'<text x="{x:g}" y="{y:g}" font-size="{size:g}"{w} fill="{fill}"{a}{extra}>{escape(s)}</text>')

    def lines(self, x, y, lines, size, lead, fill, bold=False, anchor="start", ls=0.0, box=None):
        for i, ln in enumerate(lines):
            self.text(x, y + i * lead, ln, size, fill, bold, anchor, ls, box)
        return y + (len(lines) - 1) * lead


def r(v):
    return round(v * 2) / 2


def glyph(kind, x, y, s=18):
    """Chip/status glyph centred at (x, y), size s."""
    h = s / 2
    if kind == "live":
        return f'<rect x="{r(x-h+2)}" y="{r(y-h+2)}" width="{s-4}" height="{s-4}" rx="2" fill="{SCOL["on"]}"/>'
    if kind == "study":
        return f'<rect x="{r(x-h+1)}" y="{r(y-h+4)}" width="{s-2}" height="{s-8}" rx="2" fill="{C["text"]}"/>'
    if kind == "app":
        return f'<path d="M{r(x-h+1)} {r(y+h-2)}L{r(x)} {r(y-h+2)}L{r(x+h-1)} {r(y+h-2)}z" fill="{C["muted"]}"/>'
    if kind == "join":
        return (f'<path d="M{r(x-h+3)} {r(y+h-1)}V{r(y-1)}a{h-3:g} {h-3:g} 0 0 1 {s-6} 0V{r(y+h-1)}" '
                f'fill="none" stroke="{C["text"]}" stroke-width="1.8"/>')
    raise ValueError(kind)


CHIP_H, CHIP_PAD, CHIP_ICON, CHIP_GAP = 38, 14, 18, 8


def chip_w(label, size):
    return CHIP_PAD + CHIP_ICON + CHIP_GAP + tw(label, size, True) + CHIP_PAD


def chip(svg, x, y, w, kind, label, size):
    svg.add(f'<rect x="{r(x)}" y="{r(y)}" width="{r(w)}" height="{CHIP_H}" rx="{CHIP_H/2:g}" fill="{C["bg"]}" '
            f'fill-opacity="0.6" stroke="{C["muted"]}" stroke-width="1.6"/>')
    svg.add(glyph(kind, x + CHIP_PAD + CHIP_ICON / 2, y + CHIP_H / 2, CHIP_ICON))
    tx = x + CHIP_PAD + CHIP_ICON + CHIP_GAP
    svg.text(r(tx), r(y + CHIP_H / 2 + size * 0.36), label, size, C["text"], True, box=w - (tx - x) - CHIP_PAD + 0.5)


def pack_chips(widths, avail, gap=10):
    """Greedy rows in the given order; returns list of rows of indexes."""
    rows, cur, cw = [], [], 0
    for i, w in enumerate(widths):
        if w > avail:
            sys.exit(f"build_header: chip {i} is {w:.0f} wide, column {avail}")
        if cur and cw + gap + w > avail:
            rows.append(cur)
            cur, cw = [], 0
        cw = cw + (gap if cur else 0) + w
        cur.append(i)
    rows.append(cur)
    return rows


def frame_open(svg, w, h, lang):
    t = T[lang]
    svg.add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-labelledby="t d" font-family="{escape(FONT, {chr(34): "&quot;"})}" lang="{lang}">')
    svg.add(f'<title id="t">{escape(t["title_svg"])}</title>')
    svg.add(f'<desc id="d">{escape(t["desc"])}</desc>')
    svg.add('<defs><linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{C["bg"]}"/><stop offset="1" stop-color="{C["bg2"]}"/></linearGradient>'
            '<pattern id="earth" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="10" height="10" fill="{C["panel"]}"/>'
            f'<line x1="0" y1="0" x2="0" y2="10" stroke="{C["border"]}" stroke-width="2"/></pattern></defs>')
    svg.add(f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="url(#bgg)" stroke="{C["border"]}" stroke-width="1.5"/>')


def door(svg, cx, ground, wd, ht):
    h = wd / 2
    svg.add(f'<path d="M{r(cx-h)} {ground}V{r(ground-ht+h)}a{h:g} {h:g} 0 0 1 {wd:g} 0V{ground}z" '
            f'fill="{C["bg"]}" stroke="{C["text"]}" stroke-width="1.8"/>')


def window(svg, x, y, w, h, status):
    """One part of ASRP; the frame shows the stage without the colour."""
    c, x, y, w = SCOL[status], r(x), r(y), r(w)
    box = lambda k, extra: (f'<rect x="{x+k:g}" y="{y+k:g}" width="{w-2*k:g}" height="{h-2*k:g}" rx="{3 if k < 2 else 1.5}" '  # noqa: E731
                            f'{extra}/>')
    if status == "on":
        svg.add(box(0, f'fill="{c}"'))
    elif status == "built":
        svg.add(box(0, f'fill="none" stroke="{c}" stroke-width="1.6"') + box(4, f'fill="none" stroke="{c}" stroke-width="1.4"'))
    elif status == "dev":
        svg.add(box(0, f'fill="none" stroke="{c}" stroke-width="1.8" stroke-dasharray="9 5"'))
    else:
        svg.add(box(0, f'fill="none" stroke="{c}" stroke-width="1.6" stroke-dasharray="0.1 4" stroke-linecap="round"'))


def star(svg, x, y, k=11):
    """The mark of the long-term vision, as in the other figures: a four-point star."""
    q = k * 2 / 7
    svg.add(f'<path d="M{x:g} {y-k:g}l{q:g} {k-q:g}l{k-q:g} {q:g}l{q-k:g} {q:g}l{-q:g} {k-q:g}l{-q:g} {q-k:g}l{q-k:g} {-q:g}l{k-q:g} {-q:g}z" '
            f'fill="{SCOL["vision"]}"/>')


def floor(svg, status, x0, x1, y, h=24, widest=64):
    """The windows of one stage, spread evenly over the floor."""
    n = N[status]
    w = min(widest, int((x1 - x0) / max(n, 1)) - 12)
    if w < 18:
        sys.exit(f"build_header: {n} windows do not fit the floor '{status}'")
    for x in even(x0, x1, n, w):
        window(svg, x, y, w, h, status)


def even(x0, x1, n, w):
    """x of n items of width w spread evenly with equal margins in [x0, x1]."""
    step = (x1 - x0) / n
    return [x0 + step * i + (step - w) / 2 for i in range(n)]


def piles(svg, cx, top, depth, n, style, step):
    col, filled, sw = style
    x0 = cx - (n - 1) * step / 2
    for i in range(n):
        x = x0 + i * step
        d = (f'M{r(x-sw/2)} {top}V{top+depth}L{r(x)} {top+depth+sw+4}L{r(x+sw/2)} {top+depth}V{top}z')
        if filled:
            svg.add(f'<path d="{d}" fill="{col}"/>')
        else:
            svg.add(f'<path d="{d}" fill="{C["bg"]}" stroke="{col}" stroke-width="1.6"/>')


def pile_labels(svg, lang, cxs, widths, y, size_num, lead, fs=15):
    """Number, noun, source line under each pile group. Returns bottom baseline."""
    bottom = y
    for i, (num, noun, sub) in enumerate(T[lang]["piles"]):
        cx, w = cxs[i], widths[i]
        svg.text(r(cx), y, num, size_num, C["text"], True, "middle", box=w)
        yy = svg.lines(r(cx), y + lead + 2, wrap(noun, fs, w), fs, lead, C["text"], anchor="middle", box=w)
        yy = svg.lines(r(cx), yy + lead, wrap(sub, fs, w), fs, lead, C["muted"], anchor="middle", box=w)
        bottom = max(bottom, yy)
    return bottom


def pile_label_height(widths, lead, fs=15):
    h = 0
    for lang in T:
        for i, (num, noun, sub) in enumerate(T[lang]["piles"]):
            n = len(wrap(noun, fs, widths[i])) + len(wrap(sub, fs, widths[i]))
            h = max(h, lead + 2 + (n - 1) * lead)
    return h


def max_lines(key, size, width, bold=False, ls=0.0):
    return max(len(wrap(T[l][key], size, width, bold, ls)) for l in T)


def pile_need(step, fs=15):
    """Each pile group's label width: its longest word (EN or RU) or its pile cluster, whichever is wider."""
    need = []
    for i in range(4):
        words = [w for l in T for part in T[l]["piles"][i][1:] for w in part.split(" ")]
        need.append(max([tw(w, fs) for w in words] + [(PILE_COUNTS[i] - 1) * step(i) + 16]))
    return need


def check_row(widths, centres, x0, x1, min_gap, what):
    """Abort if items of these widths, centred on fixed slot centres, overlap or leave [x0, x1]."""
    if centres[0] - widths[0] / 2 < x0 or centres[-1] + widths[-1] / 2 > x1:
        sys.exit(f"build_header: {what} leave the card")
    for (a, ca), (b, cb) in zip(zip(widths, centres), zip(widths[1:], centres[1:])):
        if ca + a / 2 + min_gap > cb - b / 2:
            sys.exit(f"build_header: {what} overlap ({a:.0f}/{b:.0f} on step {cb - ca:.0f})")


# ---------------------------------------------------------------- desktop 1200
def desktop(lang):
    t, W = T[lang], 1200
    PAD, XT, WT = 32, 728, 440
    BX0, BX1, GX = 40, 536, 552          # building and right gutter (status numbers)
    GW = 688 - GX
    # building rows
    FH = 48                              # a floor
    y_head, PL0 = 52, 122
    PL1 = PL0 + FH                       # the planned floor stands back from the walls
    WALL = PL1 + 3 * FH                  # under the last floor of windows
    G = WALL + 60
    SLAB = G + 34
    P_TOP, P_DEPTH = SLAB + 10, 52
    LBL = P_TOP + P_DEPTH + 40
    STEP = (BX1 - BX0) / 4               # one grid: live windows, doors, door labels, pile groups
    SC = [BX0 + STEP * (i + 0.5) for i in range(4)]
    gws = [max(n, STEP - 8) for n in pile_need(D_STEP)]
    lab_h = pile_label_height(gws, 20)
    pic_bottom = LBL + lab_h

    # text column metrics (shared EN/RU geometry)
    eb_lines = max_lines("eyebrow", 15, WT, True, 1.5)
    title_size = 54
    while max(tw(T[l]["title"], title_size, True) for l in T) > WT and title_size > 36:
        title_size -= 1
    sub_lines = max_lines("subtitle", 19, WT)
    asof_lines = max_lines("asof", 15, WT)
    cw = [max(chip_w(T[l]["chips"][i][1], 16) for l in T) for i in range(4)]
    rows = pack_chips(cw, WT)
    text_h = (eb_lines * 22 + 16 + title_size + 18 + sub_lines * 27 + 12 + len(rows) * (CHIP_H + 10) + 14
              + asof_lines * 21)
    H = int(max(pic_bottom + 20 + 24, text_h + 2 * 72))
    H += H % 2

    svg = Svg(f"desktop-{lang}")
    frame_open(svg, W, H, lang)
    svg.text(W - PAD, 52, "ASRP", 18, C["text"], True, "end", 2)

    # ---- picture: earth, slab, piles
    svg.add(f'<rect x="{PAD}" y="{SLAB}" width="{GX + GW - PAD}" height="{H - SLAB - 24}" rx="12" fill="url(#earth)"/>')
    svg.add(f'<line x1="{BX0}" y1="{G}" x2="{BX0}" y2="{SLAB}" stroke="{C["muted"]}" stroke-width="1.2"/>'
            f'<line x1="{BX1}" y1="{G}" x2="{BX1}" y2="{SLAB}" stroke="{C["muted"]}" stroke-width="1.2"/>')
    svg.add(f'<rect x="{BX0-8}" y="{SLAB}" width="{BX1-BX0+16}" height="10" rx="2" fill="{C["panel_hi"]}" '
            f'stroke="{C["muted"]}" stroke-width="1.2"/>')
    check_row(gws, SC, PAD, GX - 8, 6, "desktop pile labels")
    for i in range(4):
        piles(svg, SC[i], P_TOP, P_DEPTH, PILE_COUNTS[i], PILE_STYLE[i], D_STEP(i))
    pile_labels(svg, lang, SC, gws, LBL, 22, 20)
    svg.lines(GX, SLAB + 40, wrap(t["rests"], 15, GW, True, 1.5), 15, 21, C["muted"], True, ls=1.5, box=GW)

    # ---- building above ground
    svg.add(f'<rect x="{BX0+24}" y="{PL0}" width="{BX1-BX0-48}" height="{FH}" fill="none" stroke="{C["planned"]}" '
            f'stroke-width="1.6" stroke-dasharray="0.1 5" stroke-linecap="round"/>')
    svg.add(f'<rect x="{BX0}" y="{PL1}" width="{BX1-BX0}" height="{G-PL1}" fill="{C["panel"]}" stroke="{C["muted"]}" stroke-width="1.2"/>')
    for k, st in enumerate(FLOORS):
        yy = PL0 + k * FH
        if k:
            svg.add(f'<line x1="{BX0}" y1="{yy + FH}" x2="{BX1}" y2="{yy + FH}" stroke="{C["border"]}" stroke-width="1.2"/>')
        floor(svg, st, BX0 + (30 if st == "plan" else 8), BX1 - (30 if st == "plan" else 8), yy + 12)
    dw = [max(tw(T[l]["doors"][i], 15, True) for l in T) for i in range(4)]
    check_row(dw, SC, BX0 + 4, BX1 - 4, 8, "desktop door labels")
    dcx = SC
    for cx in dcx:
        door(svg, r(cx), G, 40, 48)
    svg.add(f'<line x1="{PAD}" y1="{G}" x2="{GX+GW}" y2="{G}" stroke="{C["muted"]}" stroke-width="1.8"/>')
    for i, cx in enumerate(dcx):
        svg.text(r(cx), G + 22, t["doors"][i], 15, C["text"], True, "middle", box=dw[i] + 0.5)
    svg.text(BX0, y_head, t["built"], 15, C["muted"], True, ls=1.5, box=BX0 + 64 - BX0 - 8 + 200)
    mids = {st: PL0 + (k + 0.5) * FH for k, st in enumerate(FLOORS)}
    mids["vision"] = PL0 - 47
    for i in range(N["vision"]):
        star(svg, (BX0 + BX1) / 2 + (i - (N["vision"] - 1) / 2) * 34, mids["vision"] + 8)
    for st, mid in mids.items():
        svg.text(GX, r(mid - 2), str(N[st]), 20, SCOL[st], True, box=GW)
        svg.lines(GX, r(mid + 17), wrap(t["stage"][st], 15, GW), 15, 18, C["muted"], box=GW)

    # ---- text column, vertically centred
    y = (H - text_h) / 2 + 15
    y = max(y, 84)
    y = svg.lines(XT, r(y), wrap_balanced(t["eyebrow"], 15, WT, True, 1.5), 15, 22, C["muted"], True, ls=1.5, box=WT)
    y += 16 + title_size * 0.82
    svg.text(XT, r(y), t["title"], title_size, "#FFFFFF", True, box=WT)
    y += 18 + 19
    y = svg.lines(XT, r(y), wrap(t["subtitle"], 19, WT), 19, 27, C["muted"], box=WT)
    y += 22
    for row in rows:
        x = XT
        for i in row:
            kind, label = t["chips"][i]
            chip(svg, x, y, cw[i], kind, label, 16)
            x += cw[i] + 10
        y += CHIP_H + 10
    y += 14 + 11
    svg.lines(XT, r(y), wrap(t["asof"], 15, WT), 15, 21, C["muted"], box=WT)
    svg.add("</svg>")
    return "\n".join(svg.parts) + "\n"


# ---------------------------------------------------------------- phone 470
def phone(lang):
    """16 units at 470 wide are 11 px in the 324 px column of a 390 px screen. The chips of the desktop banner repeat the
    floors and the piles, so the phone leaves them out."""
    t, W, FS = T[lang], 470, 16
    PAD = 20
    CW = W - 2 * PAD
    svg = Svg(f"phone-{lang}")
    eb = wrap_balanced(t["eyebrow"], FS, CW - 70, True, 1)
    y_eb = 46
    y_title = y_eb + (max_lines("eyebrow", FS, CW - 70, True, 1) - 1) * 21 + 44
    y_sub = y_title + (max_lines("title", 30, CW, True) - 1) * 36 + 30
    y_built = y_sub + (max_lines("subtitle", 17, CW) - 1) * 23 + 38
    BX0, BX1 = PAD, W - PAD
    FH, SIGN = 70, 24                    # a floor: its sign "N stage" above its windows
    PL0 = y_built + 50                   # the star of the vision stands between the heading and the roof
    PL1 = PL0 + FH
    G = PL1 + 3 * FH + 58
    SLAB = G + 34
    P_TOP, P_DEPTH = SLAB + 10, 40
    LBL = P_TOP + P_DEPTH + 40
    # doors and pile groups share four centres; labels of 16 units need more than an equal slot, so they take the width by length
    gws = pile_need(P_STEP, FS)
    gap = (W - 8 - sum(gws)) / 5
    PC = [4 + gap * (i + 1) + sum(gws[:i]) + gws[i] / 2 for i in range(4)]
    y_rests = LBL + pile_label_height(gws, 20, FS) + 30
    earth_bottom = y_rests + 16
    y_asof = earth_bottom + 30
    H = int(y_asof + (max_lines("asof", FS, CW) - 1) * 21 + 22)
    H += H % 2

    frame_open(svg, W, H, lang)
    svg.text(W - PAD, 40, "ASRP", 16, C["text"], True, "end", 2)
    svg.lines(PAD, y_eb, eb, FS, 21, C["muted"], True, ls=1, box=CW - 70)
    svg.lines(PAD, y_title, wrap(t["title"], 30, CW, True), 30, 36, "#FFFFFF", True, box=CW)
    svg.lines(PAD, y_sub, wrap(t["subtitle"], 17, CW), 17, 23, C["muted"], box=CW)
    svg.text(PAD, y_built, t["built"], FS, C["muted"], True, ls=1.2, box=CW)

    # earth + slab + piles
    svg.add(f'<rect x="{PAD-8}" y="{SLAB}" width="{CW+16}" height="{earth_bottom - SLAB}" rx="12" fill="url(#earth)"/>')
    svg.add(f'<rect x="{BX0-6}" y="{SLAB}" width="{BX1-BX0+12}" height="10" rx="2" fill="{C["panel_hi"]}" '
            f'stroke="{C["muted"]}" stroke-width="1.2"/>')
    check_row(gws, PC, 4, W - 4, 2, "pile labels")
    for i in range(4):
        piles(svg, PC[i], P_TOP, P_DEPTH, PILE_COUNTS[i], PILE_STYLE[i], P_STEP(i))
    pile_labels(svg, lang, PC, gws, LBL, 20, 20, FS)

    def sign(x, y, st):
        """Floor sign: the bold count in the stage's colour, then the stage word."""
        nw = tw(str(N[st]), 20, True)
        svg.text(x, y, str(N[st]), 20, SCOL[st], True, box=nw + 1)
        svg.text(r(x + nw + 6), y, t["stage"][st], FS, C["muted"], box=BX1 - x - nw - 6)

    for i in range(N["vision"]):
        star(svg, BX0 + 38 + i * 30, PL0 - 20)
    sign(BX0 + 30 + 30 * N["vision"], PL0 - 14, "vision")
    svg.add(f'<rect x="{BX0+16}" y="{PL0}" width="{BX1-BX0-32}" height="{FH}" fill="none" stroke="{C["planned"]}" '
            f'stroke-width="1.6" stroke-dasharray="0.1 5" stroke-linecap="round"/>')
    svg.add(f'<rect x="{BX0}" y="{PL1}" width="{BX1-BX0}" height="{G-PL1}" fill="{C["panel"]}" stroke="{C["muted"]}" stroke-width="1.2"/>')
    for k, st in enumerate(FLOORS):
        yy, inset = PL0 + k * FH, 20 if st == "plan" else 6
        if k:
            svg.add(f'<line x1="{BX0}" y1="{yy + FH}" x2="{BX1}" y2="{yy + FH}" stroke="{C["border"]}" stroke-width="1.2"/>')
        sign(BX0 + 30 if st == "plan" else BX0 + 14, yy + SIGN, st)
        floor(svg, st, BX0 + inset, BX1 - inset, yy + SIGN + 10, 22)
    # doors; labels in regular weight so RU fits its slot
    dw = [max(tw(T[l]["doors"][i], FS) for l in T) for i in range(4)]
    check_row(dw, PC, 4, W - 4, 3, "door labels")
    for cx in PC:
        door(svg, r(cx), G, 36, 44)
    svg.add(f'<line x1="{PAD-8}" y1="{G}" x2="{W-PAD+8}" y2="{G}" stroke="{C["muted"]}" stroke-width="1.8"/>')
    for i, cx in enumerate(PC):
        svg.text(r(cx), G + 22, t["doors"][i], FS, C["text"], False, "middle", box=dw[i] + 0.5)
    svg.text(PAD + 4, y_rests, t["rests"], FS, C["muted"], True, ls=1.2, box=CW - 8)
    svg.lines(PAD, y_asof, wrap(t["asof"], FS, CW), FS, 21, C["muted"], box=CW)
    svg.add("</svg>")
    return "\n".join(svg.parts) + "\n"


# ---------------------------------------------------------------- main
def outputs():
    out = {}
    for lang in ("en", "ru"):
        out[f"hero-banner.{lang}.svg"] = (desktop(lang), 1.5)
        out[f"hero-banner-mobile.{lang}.svg"] = (phone(lang), 2)
    return out


def main(argv):
    files = outputs()
    if "--check" in argv:
        bad = []
        for name, (svg, _) in sorted(files.items()):
            p = os.path.join(OUT, name)
            if not os.path.exists(p) or open(p, encoding="utf-8").read() != svg:
                bad.append(name)
            if not os.path.exists(p[:-4] + ".png"):
                bad.append(name[:-4] + ".png (missing)")
        if bad:
            print("build_header --check: out of date: " + ", ".join(bad))
            return 1
        print("build_header --check: OK (4 SVG + 4 PNG)")
        return 0
    os.makedirs(OUT, exist_ok=True)
    rsvg = shutil.which("rsvg-convert")
    for name, (svg, zoom) in sorted(files.items()):
        p = os.path.join(OUT, name)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
        if "--no-png" not in argv:
            if not rsvg:
                sys.exit("build_header: rsvg-convert not found (use --no-png)")
            subprocess.run([rsvg, "-z", str(zoom), "-o", p[:-4] + ".png", p], check=True)
        print("wrote", os.path.relpath(p, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
