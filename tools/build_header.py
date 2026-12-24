#!/usr/bin/env python3
"""README header for ASRP_Ecosystem_Marketing: concept A, "building section".

Above the street line is what is built (docs/ECOSYSTEM.md, Component Status, 2026-Q2): lit gold windows = live,
sky outlines = in development, a dashed top floor = planned. Below it, piles go into hatched ground: what the
ecosystem rests on (studies, patent applications, publications and reports, legal entities). Four arched doors at
street level are the ways to join (Partner, Support, Study, Read).

Writes docs/assets/banner/hero-banner.{en,ru}.svg (1200 wide), hero-banner-mobile.{en,ru}.svg (480 wide) and PNG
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
# Counts: docs/ECOSYSTEM.md -> Component Status (2026-Q2, stated by the project): 4 "Live & Ready to Scale",
# 12 "Active Development", 3 "Planned" (asserted by count_components() below).
# 5 public studies, 11 publications and reports: ASRP_Research_Hub registry (checked 2026-12-21).
# 7 patent applications in 6 families, none granted: README "Research and IP" (6 Kazpatent + PCT/KZ2026/000010,
# deemed withdrawn 2026-05-12). 2 legal entities: ASRP LLC (Florida) and TOO PNIR (Kazakhstan); the UK entity,
# dissolved in 2019, is not counted. 4 ways to join: README "Start here".
N_LIVE, N_DEV, N_PLAN = 4, 12, 3

T = {
    "en": {
        "eyebrow": "ADVANCED SCIENTIFIC RESEARCH PROJECTS · ASRP",
        "title": "ASRP Ecosystem",
        "subtitle": "The way into ASRP: what is built, what it rests on, and how to join.",
        "chips": [("live", f"{N_LIVE} live · {N_DEV} in development"), ("study", "5 public studies"),
                  ("app", "7 patent applications · not granted"), ("join", "4 ways to join")],
        "asof": "As of 2026-Q2 (components) · 2026-12-21 (repos)",
        "built": "WHAT IS BUILT", "rests": "WHAT IT RESTS ON",
        "plan": "planned", "dev": "in development", "live": "live",
        "doors": ["Partner", "Support", "Study", "Read"],
        "piles": [("5", "public studies", "GitHub"),
                  ("7", "patent applications", "6 families · not\u00a0granted"),
                  ("11", "publications and reports", "Research\u00a0Hub"),
                  ("2", "legal entities", "USA · Kazakhstan")],
        "title_svg": "ASRP Ecosystem: what is built, what it rests on, and how to join",
        "desc": ("ASRP Ecosystem header drawn as a building in section. Above the street line is what is built: "
                 "4 live components (lit gold windows), 12 in development (sky outlines) and 3 planned (dashed top "
                 "floor), as stated by the project in docs/ECOSYSTEM.md, Component Status, 2026-Q2. Piles going into "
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
        "chips": [("live", f"{N_LIVE}\u00a0работают · {N_DEV}\u00a0в\u00a0разработке"),
                  ("study", "5\u00a0открытых исследований"),
                  ("app", "7\u00a0патентных заявок · не\u00a0выданы"), ("join", "4\u00a0способа подключиться")],
        "asof": "По состоянию на 2026-Q2 (компоненты) · 2026-12-21 (репозитории)",
        "built": "ЧТО ПОСТРОЕНО", "rests": "НА ЧЁМ СТОИТ",
        "plan": "в планах", "dev": "в разработке", "live": "работают",
        "doors": ["Партнёрство", "Поддержать", "Учиться", "Читать"],
        "piles": [("5", "открытых исследований", "GitHub"),
                  ("7", "патентных заявок", "6\u00a0семейств · не\u00a0выданы"),
                  ("11", "публикаций и\u00a0отчётов", "Research\u00a0Hub"),
                  ("2", "юрлица", "США · Казахстан")],
        "title_svg": "Экосистема ASRP: что построено, на чём стоит и как подключиться",
        "desc": ("Шапка «Экосистема ASRP» нарисована как здание в разрезе. Над линией улицы то, что построено: "
                 "4 работающих компонента (горящие золотые окна), 12 в разработке (голубые контуры) и 3 в планах "
                 "(пунктирный верхний этаж), по данным проекта в docs/ECOSYSTEM.ru.md, «Статус компонентов», "
                 "2026-Q2. Сваи, уходящие в грунт, показывают, на чём это стоит: 5 открытых исследований и 11 "
                 "публикаций и отчётов (реестр ASRP Research Hub, проверено 2026-12-21), 7 патентных заявок в 6 "
                 "семействах, ни одна не выдана (6 национальных заявок в Казахстане и PCT/KZ2026/000010, считается "
                 "отозванной), и 2 юрлица (ASRP LLC, Флорида, США; ТОО ПНИР, Казахстан; британское юрлицо, "
                 "ликвидированное в 2019 году, не считается). Четыре двери на уровне улицы — 4 способа подключиться: "
                 "партнёрство, поддержка, учёба, чтение."),
    },
}

CHIP_COL = {"live": C["implemented"], "study": C["accent"], "app": C["accent2"], "join": C["verified"]}
PILE_STYLE = [  # (colour, filled, shaft width)
    (C["accent"], True, 6), (C["accent2"], True, 6), (C["text"], True, 4), (C["muted"], False, 12)]
PILE_COUNTS = [5, 7, 11, 2]
D_STEP = lambda i: (10, 12, 12, 20)[i] if i != 2 else 10
P_STEP = lambda i: (10, 10, 8, 18)[i]


def count_components():
    """Re-count docs/ECOSYSTEM.md Component Status so the header cannot drift from the data."""
    path = os.path.join(ROOT, "docs", "ECOSYSTEM.md")
    if not os.path.exists(path):
        return
    sec, n = None, {"live": 0, "dev": 0, "plan": 0}
    in_status = False
    for line in open(path, encoding="utf-8"):
        if line.startswith("## "):
            in_status = line.strip() == "## Component Status"
            sec = None
        elif in_status and line.startswith("### "):
            h = line[4:].strip().lower()
            sec = "live" if h.startswith("live") else "dev" if h.startswith("active") else "plan" if h.startswith("planned") else None
        elif in_status and sec and line.startswith("- "):
            n[sec] += 1
    got = (n["live"], n["dev"], n["plan"])
    if got != (N_LIVE, N_DEV, N_PLAN):
        sys.exit(f"build_header: docs/ECOSYSTEM.md Component Status counts {got} != header {(N_LIVE, N_DEV, N_PLAN)}")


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
        return f'<rect x="{r(x-h+2)}" y="{r(y-h+2)}" width="{s-4}" height="{s-4}" rx="2" fill="{C["implemented"]}"/>'
    if kind == "study":
        return f'<rect x="{r(x-h+1)}" y="{r(y-h+4)}" width="{s-2}" height="{s-8}" rx="2" fill="{C["accent"]}"/>'
    if kind == "app":
        return f'<path d="M{r(x-h+1)} {r(y+h-2)}L{r(x)} {r(y-h+2)}L{r(x+h-1)} {r(y+h-2)}z" fill="{C["accent2"]}"/>'
    if kind == "join":
        return (f'<path d="M{r(x-h+3)} {r(y+h-1)}V{r(y-1)}a{h-3:g} {h-3:g} 0 0 1 {s-6} 0V{r(y+h-1)}" '
                f'fill="none" stroke="{C["verified"]}" stroke-width="1.8"/>')
    raise ValueError(kind)


CHIP_H, CHIP_PAD, CHIP_ICON, CHIP_GAP = 38, 14, 18, 8


def chip_w(label, size):
    return CHIP_PAD + CHIP_ICON + CHIP_GAP + tw(label, size, True) + CHIP_PAD


def chip(svg, x, y, w, kind, label, size):
    col = CHIP_COL[kind]
    svg.add(f'<rect x="{r(x)}" y="{r(y)}" width="{r(w)}" height="{CHIP_H}" rx="{CHIP_H/2:g}" fill="{C["bg"]}" '
            f'fill-opacity="0.6" stroke="{col}" stroke-width="1.6"/>')
    svg.add(glyph(kind, x + CHIP_PAD + CHIP_ICON / 2, y + CHIP_H / 2, CHIP_ICON))
    tx = x + CHIP_PAD + CHIP_ICON + CHIP_GAP
    svg.text(r(tx), r(y + CHIP_H / 2 + size * 0.36), label, size, col, True, box=w - (tx - x) - CHIP_PAD + 0.5)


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
            f'fill="{C["bg"]}" stroke="{C["verified"]}" stroke-width="1.8"/>')


def window(svg, x, y, w, h, status):
    if status == "live":
        svg.add(f'<rect x="{r(x)}" y="{r(y)}" width="{w:g}" height="{h:g}" rx="3" fill="{C["implemented"]}"/>')
    elif status == "dev":
        svg.add(f'<rect x="{r(x)}" y="{r(y)}" width="{w:g}" height="{h:g}" rx="3" fill="none" stroke="{C["accent"]}" stroke-width="1.8"/>')
    else:
        svg.add(f'<rect x="{r(x)}" y="{r(y)}" width="{w:g}" height="{h:g}" rx="3" fill="none" stroke="{C["planned"]}" '
                f'stroke-width="1.2" stroke-dasharray="4 4"/>')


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


def pile_labels(svg, lang, cxs, widths, y, size_num, lead):
    """Number, noun, source line under each pile group. Returns bottom baseline."""
    bottom = y
    for i, (num, noun, sub) in enumerate(T[lang]["piles"]):
        col = PILE_STYLE[i][0]
        cx, w = cxs[i], widths[i]
        svg.text(r(cx), y, num, size_num, col, True, "middle", box=w)
        yy = svg.lines(r(cx), y + lead + 2, wrap(noun, 15, w), 15, lead, C["text"], anchor="middle", box=w)
        yy = svg.lines(r(cx), yy + lead, wrap(sub, 15, w), 15, lead, C["muted"], anchor="middle", box=w)
        bottom = max(bottom, yy)
    return bottom


def pile_label_height(widths, lead):
    h = 0
    for lang in T:
        for i, (num, noun, sub) in enumerate(T[lang]["piles"]):
            n = len(wrap(noun, 15, widths[i])) + len(wrap(sub, 15, widths[i]))
            h = max(h, lead + 2 + (n - 1) * lead)
    return h


def max_lines(key, size, width, bold=False, ls=0.0):
    return max(len(wrap(T[l][key], size, width, bold, ls)) for l in T)


def pile_need(step):
    """Each pile group's label width: its longest word (EN or RU) or its pile cluster, whichever is wider."""
    need = []
    for i in range(4):
        words = [w for l in T for part in T[l]["piles"][i][1:] for w in part.split(" ")]
        need.append(max([tw(w, 15) for w in words] + [(PILE_COUNTS[i] - 1) * step(i) + 16]))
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
    y_head, PL0, PL1 = 52, 68, 116
    DV1, LV1, G = 196, 240, 300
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
    svg.text(W - PAD, 52, "ASRP", 18, C["accent"], True, "end", 2)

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
    svg.add(f'<rect x="{BX0+64}" y="{PL0}" width="{BX1-BX0-128}" height="{PL1-PL0}" fill="none" stroke="{C["planned"]}" '
            f'stroke-width="1.2" stroke-dasharray="6 5"/>')
    for x in even(BX0 + 64, BX1 - 64, N_PLAN, 56):
        window(svg, x, PL0 + 12, 56, 24, "plan")
    svg.add(f'<rect x="{BX0}" y="{PL1}" width="{BX1-BX0}" height="{G-PL1}" fill="{C["panel"]}" stroke="{C["muted"]}" stroke-width="1.2"/>')
    for yy in (DV1, LV1):
        svg.add(f'<line x1="{BX0}" y1="{yy}" x2="{BX1}" y2="{yy}" stroke="{C["border"]}" stroke-width="1.2"/>')
    per = N_DEV // 2
    for row in range(2):
        for x in even(BX0 + 16, BX1 - 16, per, 52):
            window(svg, x, PL1 + 14 + row * 34, 52, 22, "dev")
    if N_LIVE > 4:
        sys.exit("build_header[desktop]: more than 4 live windows do not fit the door grid")
    for k in range(N_LIVE):
        window(svg, SC[k] - 32, DV1 + 11, 64, 22, "live")
    dw = [max(tw(T[l]["doors"][i], 15, True) for l in T) for i in range(4)]
    check_row(dw, SC, BX0 + 4, BX1 - 4, 8, "desktop door labels")
    dcx = SC
    for cx in dcx:
        door(svg, r(cx), G, 40, 48)
    svg.add(f'<line x1="{PAD}" y1="{G}" x2="{GX+GW}" y2="{G}" stroke="{C["muted"]}" stroke-width="1.8"/>')
    for i, cx in enumerate(dcx):
        svg.text(r(cx), G + 22, t["doors"][i], 15, C["verified"], True, "middle", box=dw[i] + 0.5)
    svg.text(BX0, y_head, t["built"], 15, C["muted"], True, ls=1.5, box=BX0 + 64 - BX0 - 8 + 200)
    for num, word, col, mid in ((N_PLAN, t["plan"], C["planned"], (PL0 + PL1) / 2),
                                (N_DEV, t["dev"], C["accent"], (PL1 + DV1) / 2),
                                (N_LIVE, t["live"], C["implemented"], (DV1 + LV1) / 2)):
        svg.text(GX, r(mid - 2), str(num), 20, col, True, box=GW)
        svg.text(GX, r(mid + 18), word, 15, C["muted"], box=GW)

    # ---- text column, vertically centred
    y = (H - text_h) / 2 + 15
    y = max(y, 84)
    y = svg.lines(XT, r(y), wrap_balanced(t["eyebrow"], 15, WT, True, 1.5), 15, 22, C["accent2"], True, ls=1.5, box=WT)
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
    svg.lines(XT, r(y), wrap(t["asof"], 15, WT), 15, 21, C["implemented"], box=WT)
    svg.add("</svg>")
    return "\n".join(svg.parts) + "\n"


# ---------------------------------------------------------------- phone 480
def phone(lang):
    t, W = T[lang], 480
    PAD = 24
    CW = W - 2 * PAD
    svg = Svg(f"phone-{lang}")
    eb = wrap_balanced(t["eyebrow"], 15, CW - 70, True, 1.2)
    eb_n = max_lines("eyebrow", 15, CW - 70, True, 1.2)
    title_n = max_lines("title", 30, CW, True)
    sub_n = max_lines("subtitle", 16, CW)
    y = 48
    head = []  # deferred: we need H first
    y_eb = y
    y = y_eb + (eb_n - 1) * 21 + 14 + 30
    y_title = y
    y = y_title + (title_n - 1) * 36 + 12 + 16
    y_sub = y
    y = y_sub + (sub_n - 1) * 22 + 36
    y_built = y
    # one grid of 4 equal slots across the building: window columns, doors, door labels and pile groups share it
    BX0, BX1 = PAD, W - PAD
    STEP = (BX1 - BX0) / 4
    SC = [BX0 + STEP * (i + 0.5) for i in range(4)]
    WW = 60                              # window width
    FL = 26                              # floor sign: baseline of "N status" above the windows
    PL0 = y_built + 16
    PL1 = PL0 + FL + 10 + 22 + 12
    DV1 = PL1 + FL + 12 + 2 * 32 + 20 + 14
    LV1 = DV1 + FL + 12 + 20 + 14
    G = LV1 + 58
    SLAB = G + 34
    P_TOP, P_DEPTH = SLAB + 10, 40
    LBL = P_TOP + P_DEPTH + 40
    gws = pile_need(P_STEP)
    lab_h = pile_label_height(gws, 20)
    y_rests = LBL + lab_h + 30
    earth_bottom = y_rests + 16
    cw = [max(chip_w(T[l]["chips"][i][1], 15) for l in T) for i in range(4)]
    for i, w in enumerate(cw):
        if w > CW:
            sys.exit(f"build_header[phone]: chip {i} {w:.0f} > {CW}")
    y_chips = earth_bottom + 24
    asof_n = max_lines("asof", 15, CW)
    y_asof = y_chips + 4 * (CHIP_H + 10) + 18
    H = int(y_asof + (asof_n - 1) * 21 + 28)
    H += H % 2

    frame_open(svg, W, H, lang)
    svg.text(W - PAD, 40, "ASRP", 16, C["accent"], True, "end", 2)
    svg.lines(PAD, y_eb, eb, 15, 21, C["accent2"], True, ls=1.2, box=CW - 70)
    svg.lines(PAD, y_title, wrap(t["title"], 30, CW, True), 30, 36, "#FFFFFF", True, box=CW)
    svg.lines(PAD, y_sub, wrap(t["subtitle"], 16, CW), 16, 22, C["muted"], box=CW)
    svg.text(PAD, y_built, t["built"], 15, C["muted"], True, ls=1.2, box=CW)

    # earth + slab + piles: each pile group centred on its slot
    svg.add(f'<rect x="{PAD-8}" y="{SLAB}" width="{CW+16}" height="{earth_bottom - SLAB}" rx="12" fill="url(#earth)"/>')
    svg.add(f'<rect x="{BX0-6}" y="{SLAB}" width="{BX1-BX0+12}" height="10" rx="2" fill="{C["panel_hi"]}" '
            f'stroke="{C["muted"]}" stroke-width="1.2"/>')
    check_row(gws, SC, PAD - 6, W - PAD + 6, 4, "pile labels")
    for i in range(4):
        piles(svg, SC[i], P_TOP, P_DEPTH, PILE_COUNTS[i], PILE_STYLE[i], P_STEP(i))
    pile_labels(svg, lang, SC, gws, LBL, 20, 20)

    def sign(y, num, word, col):
        """Floor sign at the top-left of a floor: bold coloured count, then the status word."""
        x = BX0 + 14
        nw = max(tw(str(num), 20, True), 1)
        svg.text(x, y, str(num), 20, col, True, box=nw + 1)
        svg.text(x + nw + 6, y, word, 15, C["muted"], box=BX1 - BX0 - 40 - nw)

    # building: a set-back dashed top floor over the first N_PLAN slots, then 3 rows of 4 dev windows, 4 live, doors
    px0 = BX0 + STEP * 0 + 8
    px1 = BX0 + STEP * N_PLAN - 8
    if N_PLAN > 4:
        sys.exit("build_header[phone]: more than 4 planned components do not fit the top floor")
    svg.add(f'<rect x="{r(px0)}" y="{PL0}" width="{r(px1-px0)}" height="{PL1-PL0}" fill="none" stroke="{C["planned"]}" '
            f'stroke-width="1.2" stroke-dasharray="6 5"/>')
    sign(PL0 + FL - 2, N_PLAN, t["plan"], C["planned"])
    for i in range(N_PLAN):
        window(svg, SC[i] - WW / 2, PL0 + FL + 10, WW, 22, "plan")
    svg.add(f'<rect x="{BX0}" y="{PL1}" width="{BX1-BX0}" height="{G-PL1}" fill="{C["panel"]}" stroke="{C["muted"]}" stroke-width="1.2"/>')
    for yy in (DV1, LV1):
        svg.add(f'<line x1="{BX0}" y1="{yy}" x2="{BX1}" y2="{yy}" stroke="{C["border"]}" stroke-width="1.2"/>')
    if N_DEV > 12 or N_LIVE > 4:
        sys.exit("build_header[phone]: window grid is 3 x 4 dev and 1 x 4 live; counts no longer fit")
    sign(PL1 + FL, N_DEV, t["dev"], C["accent"])
    for k in range(N_DEV):
        window(svg, SC[k % 4] - WW / 2, PL1 + FL + 12 + (k // 4) * 32, WW, 20, "dev")
    sign(DV1 + FL, N_LIVE, t["live"], C["implemented"])
    for k in range(N_LIVE):
        window(svg, SC[k] - WW / 2, DV1 + FL + 12, WW, 20, "live")
    # doors under the window columns; labels in regular weight so RU fits the 108 u slot at 15 u
    dw = [max(tw(T[l]["doors"][i], 15) for l in T) for i in range(4)]
    check_row(dw, SC, PAD - 4, W - PAD + 4, 4, "door labels")
    for cx in SC:
        door(svg, r(cx), G, 36, 44)
    svg.add(f'<line x1="{PAD-8}" y1="{G}" x2="{W-PAD+8}" y2="{G}" stroke="{C["muted"]}" stroke-width="1.8"/>')
    for i, cx in enumerate(SC):
        svg.text(r(cx), G + 22, t["doors"][i], 15, C["verified"], False, "middle", box=dw[i] + 0.5)
    svg.text(PAD + 4, y_rests, t["rests"], 15, C["muted"], True, ls=1.2, box=CW - 8)

    # chips, one per row, full width
    y = y_chips
    for i, (kind, label) in enumerate(t["chips"]):
        chip(svg, PAD, y, CW, kind, label, 15)
        y += CHIP_H + 10
    svg.lines(PAD, y_asof, wrap(t["asof"], 15, CW), 15, 21, C["implemented"], box=CW)
    svg.add("</svg>")
    return "\n".join(svg.parts) + "\n"


# ---------------------------------------------------------------- main
def outputs():
    count_components()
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
