#!/usr/bin/env python3
"""ASRP money wheel: draws docs/assets/diagrams/19-money-wheel[-mobile].{en,ru}.svg (+ PNG) from docs/data/money_wheel.json.

    python3 tools/money_wheel.py            write the four SVGs and their PNG twins
    python3 tools/money_wheel.py --check    exit 1 if an SVG on disk differs from the data, or a PNG twin is missing

Names, facts, amounts, stages and evidence words come from the JSON; UI below holds only headings, short captions and
the legend sentences. How a line is drawn:
  * its STAGE sets colour and style: running = solid, built = double, in development = long dash, planned = dots;
  * dots travel only along running and built lines; the other two only march slowly;
  * a ring arc stands for several lines of the JSON and takes their median stage (the lower one when even), so one
    running shop window cannot make a whole step look finished;
  * one coin makes the full circuit: gold on running and built arcs, an empty outline on the others;
  * a line that stands for a link of the JSON is drawn with its id (`lid`), a card with its node (`nid`); `misdrawn()`
    then checks that both ends of the line touch the cards the JSON names, so a link cannot point at a neighbour.
Moving parts are invisible in the static frame (what rsvg-convert renders) and hidden under prefers-reduced-motion.
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from svgkit import (ROOT, C, BG0, PANEL, PANEL_HI, LINE, INK, MUTED, TEAL, VIOLET, GOLD, GREEN, PLANNED,  # noqa: E402
                    RADIUS, FS_KICKER, svg_open, text, text_width, wrap)

# One type scale for every figure of this family (wheel, contours and roads, current-quarter figures, overviews):
# title 28 (24 on the phone), subtitle 17, section head 18, body and captions 16. 16 units on a 1200 canvas stay
# above 11 px in GitHub's 830 px column; nothing is drawn smaller.
FS_SMALL = 16
FS_HEAD = 18

DATA = json.load(open(os.path.join(ROOT, "docs", "data", "money_wheel.json"), encoding="utf-8"))
NODE = {n["id"]: n for n in DATA["nodes"]}
EDGE = {e["id"]: e for e in DATA["lines"]}
RING = {r["id"]: r for r in DATA["rings"]}
ASSET = {a["node"]: a for a in DATA["assets"]}
OUT = "docs/assets/diagrams/19-money-wheel%s.%s.svg"
NB = "\u00a0"

STAGES = ("on", "built", "dev", "plan")
COLOR = {"on": GREEN, "built": TEAL, "dev": VIOLET, "plan": PLANNED, "vision": INK}
# The fifth layer is not a stage of the data: the long-term vision has no plan and no date. It is drawn in its own
# way everywhere (sparse light dots, a four-point star, its words) and never carries gold or travellers.
VISION_WORD = {"en": "long-term vision", "ru": "долгосрочное видение"}
VISION_DASH = " stroke-dasharray='0.1 7' stroke-linecap='round'"
# where each of the founder's eight contours (figure 21, docs/data/product_lines.json) touches the wheel: arc index
# Contour 8 (grants and funds) is not on the ring: its mark stands on the Grants card of the outside inflows, as on
# the flow figure of the current quarter.
CONTOUR_ARC = {1: 1, 2: 4, 3: 0, 4: 2, 5: 1, 6: 2, 7: 0, 8: None}
CONTOUR_CARD = {8: "grants"}
LINES = json.load(open(os.path.join(ROOT, "docs", "data", "product_lines.json"), encoding="utf-8"))
CONTOURS = LINES["contours"]
MOVES = ("on", "built")

# five stations, clockwise from the upper left; the arc after each station and the JSON lines it stands for
STATIONS = ("attention", "account", "sale", "payment", "research")
ANGLES = (-126, -54, 18, 90, 162)
ARCS = (("L03", "L06"), ("L09", "L10", "L11", "L12", "L13", "L38"), ("L14", "L15", "L16", "L17", "L18", "L39"), ("L21",), ("L01",))
ARC_KIND = ("attention", "attention", "money", "money", "attention")
SOURCES = ("media", "journal", "social", "press", "geo", "bot")
SALES = (("shop", "L10"), ("school", "L09"), ("reading", "L11"), ("art", "L12"), ("donate", "L13"), ("gms", "L38"))
# Outside inflows in the order of the founder's contour 8: gifts, then grants, then agreements for research results.
# Contract engineering stands last: it is outside the eight contours and has its own page.
INFLOWS = (("patrons", "L27"), ("grants", "L30"), ("b2b", "L31"), ("contracts", "L28"))
LAUNCH = ("crowdfunding", "L29")   # an outside inflow that feeds the shop, not research
# lines leave the ring at a station; the JSON names the node behind it
STATION_NODES = {"account": ("asrp_id",), "sale": ("asrp_id",), "payment": ("payment",), "research": ("research",)}
ROUND = {n for ns in STATION_NODES.values() for n in ns}
PATH = ("L02", "L07", "L08")        # journal -> media -> school bot -> school
BASE = ("aion", "agents", "knowledge")

UI = {
    "en": {
        "title": "ASRP money wheel", "sub": "The path of a sale through the shared payment. As of" + NB + "%s.",
        "sources": "Attention sources", "sales": "Points of sale", "inflows": "Outside inflows",
        "arcs": [EDGE["L03"]["en"], "picks a course, product or article", "pays in one place", EDGE["L21"]["en"], EDGE["L01"]["en"]],
        "hub": ["Attention", "becomes money,", "money becomes", "research"],
        "base": "not sold, but supports every step of the wheel", "est": "estimate P50: %s", "loops": "Side loops",
        "about": "about ",
        "lg_line": "The line shows how far a link is built", "lg_dot": "What travels",
        "attention": "attention", "money": "money",
        "lg_note": "Dots move only on running and built lines. The coin is empty where the wheel is not closed yet.",
        "lg_ev": "How an amount is known", "lg_bank": "No amount here is bank-confirmed.",
        "earn": ["ASRP receives 20%", "on works by others"], "path": "Reader's path",
        "bridge": "Operations and knowledge", "gate_tab": "gate to a role", "c": "contour ", "ckey": "Where the eight contours touch the wheel",
        "cnote": "The contours are the founder's model of how projects feed one another: figure 21 shows all eight.",
        "one": "one of them is the %s", "among": "The Research station includes: %s.",
    },
    "ru": {
        "title": "Колесо денег ASRP", "sub": "Путь продажи через общую оплату. На" + NB + "%s.",
        "sources": "Источники внимания", "sales": "Точки продажи", "inflows": "Внешние притоки",
        "arcs": [EDGE["L03"]["ru"], "выбирает курс, товар или статью", "платит в одном месте", EDGE["L21"]["ru"], EDGE["L01"]["ru"]],
        "hub": ["Внимание", "становится деньгами,", "деньги —", "исследованиями"],
        "base": "не продаются, но помогают на каждом шаге колеса", "est": "оценка P50: %s", "loops": "Боковые петли",
        "about": "около ",
        "lg_line": "Линия показывает, насколько звено построено", "lg_dot": "Что движется",
        "attention": "внимание", "money": "деньги",
        "lg_note": "Точки идут только по линиям «работает» и «построено». Монета пустая там, где круг ещё не замкнут.",
        "lg_ev": "Откуда известна сумма", "lg_bank": "Ни одна сумма не подтверждена банком.",
        "earn": ["ASRP получает 20 %", "с чужих работ"], "path": "Путь читателя",
        "bridge": "Управление и знания", "gate_tab": "вход в роль", "c": "контур ", "ckey": "Где восемь контуров касаются колеса",
        "cnote": "Контуры — модель основателя о том, как проекты питают друг друга: все восемь на рисунке 21.",
        "one": "одно из них — %s", "among": "Станция «Исследования» включает: %s.",
    },
}


# --- words and numbers ------------------------------------------------------------------------------------
def glue(s):
    """No-break spaces inside numbers and between a number and its unit, so a wrapped line never splits an amount."""
    s = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", NB, s)
    s = re.sub(r"(?<=\d) (?=(%|доллар|евро|тыс|млн))", NB, s)
    s = re.sub(r"(?<=тыс\.) (?=доллар|евро)|(?<=млн) (?=доллар|евро)", NB, s)
    return re.sub(r"(?<=USD) (?=\d)|(?<=EUR) (?=\d)", NB, s)


def number(v, lang):
    s = "{:,.2f}".format(v) if v != int(v) else "{:,}".format(int(v))
    return s if lang == "en" else s.replace(",", NB).replace(".", ",")


def ru_unit(v, currency):
    if currency == "EUR":
        return "евро"
    if v != int(v):
        return "доллара"
    n = int(v) % 100
    if 11 <= n <= 14 or n % 10 == 0 or n % 10 >= 5:
        return "долларов"
    return "доллар" if n % 10 == 1 else "доллара"


def money(v, currency, lang, approx=False):
    """USD 41,666.67 / 41 666,67 доллара; an approximate amount in thousands; a round estimate in millions."""
    scale, word = 1, {"en": "", "ru": ""}
    if approx and v % 1000 == 0:
        scale, word = 1000, {"en": "k", "ru": NB + "тыс."}
    elif v >= 500000 and v % 10000 == 0:
        scale, word = 1000000, {"en": "M", "ru": NB + "млн"}
    x = v / scale
    n = ("%g" % x if scale > 1 else number(v, lang))
    if lang == "en":
        return UI["en"]["about"] * approx + currency + NB + n + word["en"]
    return UI["ru"]["about"] * approx + n.replace(".", ",") + word["ru"] + NB + (
        "долларов" if scale > 1 and currency == "USD" else ru_unit(v, currency))


def low(s):
    return s if s[:2].isupper() else s[:1].lower() + s[1:]


def date(lang):
    y, m, d = DATA["as_of"].split("-")
    return DATA["as_of"] if lang == "en" else "%s.%s.%s" % (d, m, y)


def name(nid, lang):
    return glue(NODE[nid][lang])


def fact(nid, lang):
    return glue(NODE[nid]["fact_" + lang])


def said(nid, lang):
    """What the wheel says under a name: the node's fact, or its note where the fact is empty."""
    return fact(nid, lang) or glue(NODE[nid].get("note_" + lang, ""))


def stage_word(st, lang):
    return VISION_WORD[lang] if st == "vision" else DATA["stages"][st][lang]


def evidence(ev, lang):
    return DATA["evidence"][ev][lang]


def amounts(lid):
    e = EDGE[lid]
    return e.get("amounts") or ([e["amount"]] if "amount" in e else [])


def arc_stage(ids):
    ranks = sorted((DATA["stages"][EDGE[i]["stage"]]["rank"], EDGE[i]["stage"]) for i in ids)
    return ranks[(len(ranks) - 1) // 2][1]


def used_evidence():
    used = {a["evidence"] for lid in ("L14", "L15", "L27", "L28") for a in amounts(lid)} | {a["evidence"] for a in DATA["assets"]}
    return [k for k in DATA["evidence"] if k in used]


def describe(lang):
    """Full text equivalent of the figure (the page folds it under the picture)."""
    en = lang == "en"
    w = lambda st: stage_word(st, lang)  # noqa: E731
    arcs = [arc_stage(a) for a in ARCS]
    ring = [RING[s][lang] for s in STATIONS]
    ring[1] += " (%s)" % name("asrp_id", lang)
    ring[3] = name("payment", lang)

    def listed(ids, facts=True):
        out = []
        for i in ids:
            f = said(i, lang) if facts else ""
            out.append("%s (%s%s)" % (name(i, lang), f + "; " if f else "", w(NODE[i]["stage"])))
        return ", ".join(out)

    def inflow(i, lid):
        a = amounts(lid)
        if a:
            unit = [glue(x["unit_" + lang]) for x in a] if len(a) == 1 else [""]
            s = (" and " if en else " и ").join(money(x["value"], x["currency"], lang, x.get("approx", False)) for x in a)
            s += (" " + unit[0] if unit[0] else "") + ", " + evidence(a[0]["evidence"], lang)
        else:
            s = fact(i, lang)
        return "%s: %s (%s)" % (name(i, lang), s, w(EDGE[lid]["stage"]))

    def base(i):
        a = ASSET.get(i)
        est = "; " + UI[lang]["est"] % money(a["p50"], a["currency"], lang) + ", " + evidence(a["evidence"], lang) if a else ""
        return "%s: %s%s (%s)" % (name(i, lang), fact(i, lang), est, w(NODE[i]["stage"]))

    steps = ["%s → %s (%s)" % (ring[i], ring[(i + 1) % 5], w(arcs[i])) for i in range(5)]
    inflows = "; ".join(inflow(*x) for x in INFLOWS)
    bases = "; ".join(base(i) for i in BASE)
    op = [EDGE[x][lang] for x in ("L25", "L26")]
    earn = " ".join(UI[lang]["earn"])
    path = "; ".join("%s → %s (%s)" % (name(EDGE[x]["from"], lang), name(EDGE[x]["to"], lang), w(EDGE[x]["stage"])) for x in PATH)
    if en:
        return glue(
            "A wheel of five stations, read clockwise: %s. Each arc carries the median stage of the links it stands for. "
            "Attention comes from: %s. Points of sale: %s. %s When someone else's work is sold, the price is split: %s, %s (%s); %s (%s), "
            "so the wheel is not closed yet. The payment station is marked: %s. Outside inflows are meant for research: %s. One more inflow goes to "
            "the shop: %s, %s. Two side loops: %s (%s); %s, %s (%s). Reader's path: %s. "
            "Under the wheel, %s: %s. Line styles: solid is running, double is built, long dashes are in development, dots are "
            "planned; moving dots appear only on running and built lines, and the coin that goes round the wheel is an empty "
            "outline on the others. %s No amount is bank-confirmed; patrons' gifts are not revenue. As of %s."
            % ("; ".join(steps), listed(SOURCES), listed([s for s, _ in SALES]), UI[lang]["among"] % listed(["uap"]), name("author_share", lang), name("platform_share", lang),
               w(EDGE["L19"]["stage"]), UI[lang]["arcs"][3], w(EDGE["L21"]["stage"]), earn, inflows, inflow(*LAUNCH), EDGE["L29"][lang], EDGE["L24"][lang], w(EDGE["L24"]["stage"]),
               op[0], op[1], w(EDGE["L25"]["stage"]), path, UI[lang]["bridge"].lower(), bases, contour_words(lang), date(lang)))
    return glue(
        "Колесо из пяти станций, читается по часовой стрелке: %s. Каждая дуга показывает среднюю (медианную) стадию звеньев, "
        "которые она объединяет. Внимание приходит из источников: %s. Точки продажи: %s. %s Когда продаётся чужая работа, цена делится: %s, %s (%s); "
        "%s (%s), поэтому круг ещё не замкнут. У станции оплаты отмечено: %s. Внешние притоки предназначены для исследований: %s. "
        "Ещё один приток идёт в магазин: %s, %s. Две боковые петли: %s (%s); %s, %s (%s). Путь читателя: %s. Под колесом — %s: %s. Стили линий: сплошная — работает, двойная — построено, длинный "
        "штрих — в разработке, точечная — план; движущиеся точки есть только на линиях «работает» и «построено», а монета, "
        "которая обходит круг, на остальных дугах превращается в пустой контур. %s Ни одна сумма не подтверждена банком; "
        "меценатство — не выручка. Данные на %s."
        % ("; ".join(steps), listed(SOURCES), listed([s for s, _ in SALES]), UI[lang]["among"] % listed(["uap"]), name("author_share", lang), name("platform_share", lang),
           w(EDGE["L19"]["stage"]), UI[lang]["arcs"][3], w(EDGE["L21"]["stage"]), earn, inflows, inflow(*LAUNCH), EDGE["L29"][lang], EDGE["L24"][lang], w(EDGE["L24"]["stage"]),
           op[0], op[1], w(EDGE["L25"]["stage"]), path, UI[lang]["bridge"].lower(), bases, contour_words(lang), date(lang)))


def contour_words(lang):
    """Which arc of the wheel each contour mark stands on."""
    ring = [RING[s][lang] for s in STATIONS]
    def where(n):
        i = CONTOUR_ARC[n]
        return "%s (%s) → %s" % (RING["inflow"][lang], name(CONTOUR_CARD[n], lang), ring[4]) if i is None else "%s → %s" % (ring[i], ring[(i + 1) % 5])

    items = "; ".join("%s%d %s: %s" % (UI[lang]["c"], c["number"], c["name_" + lang], where(c["number"])) for c in CONTOURS)
    return "%s: %s. %s" % (UI[lang]["ckey"], items, UI[lang]["cnote"])


# --- geometry ---------------------------------------------------------------------------------------------
def polar(cx, cy, r, deg):
    a = math.radians(deg)
    return (cx + r * math.cos(a), cy + r * math.sin(a))


def f1(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


class Curve:
    """A path with its length and the direction it arrives (and leaves) in, so heads and dots can be placed."""

    def __init__(self, d, pts):
        self.d, self.pts = d, pts
        self.length = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


def cubic(p0, c0, c1, p1):
    pts = []
    for i in range(41):
        t = i / 40
        k = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
        pts.append(tuple(sum(k[j] * p[a] for j, p in enumerate((p0, c0, c1, p1))) for a in (0, 1)))
    return Curve("M%s,%s C%s,%s %s,%s %s,%s" % tuple(f1(v) for p in (p0, c0, c1, p1) for v in p), pts)


def poly(*pts):
    return Curve("M" + " L".join("%s,%s" % (f1(x), f1(y)) for x, y in pts), list(pts))


def arc(cx, cy, r, a0, a1):
    pts = [polar(cx, cy, r, a0 + (a1 - a0) * i / 40) for i in range(41)]
    return Curve("M%s,%s A%s,%s 0 0 1 %s,%s" % (f1(pts[0][0]), f1(pts[0][1]), f1(r), f1(r), f1(pts[-1][0]), f1(pts[-1][1])), pts)


# --- figure -----------------------------------------------------------------------------------------------
STYLE = ("<style>.dv,.pl{animation:m 4s linear infinite}.dv{animation-duration:8s}.pl{animation-duration:12s}"
         "@keyframes m{to{stroke-dashoffset:-88}}"
         "@media (prefers-reduced-motion: reduce){.mv{display:none}.dv,.pl{animation:none}}</style>")


class Fig:
    def __init__(self, w, lang, crop=0):
        self.w, self.lang, self.crop = w, lang, crop      # crop: units cut from the left and right margin (phone)
        self.boxes, self.links = {}, []                   # node id -> its cards; (line id, first point, last point)
        self.under, self.lines, self.dots, self.top = [], [], [], []

    # text and glyphs
    def t(self, x, y, s, size=FS_SMALL, fill=INK, anchor="start", weight=400, box=None):
        self.top.append(text(f1(x), f1(y), s, size, fill, anchor, weight, 0, box))

    def para(self, x, y, s, width, size=FS_SMALL, fill=MUTED, anchor="start", weight=400, lead=20):
        for ln in wrap(glue(s), size, width, weight >= 600):
            self.t(x, y, ln, size, fill, anchor, weight)
            y += lead
        return y

    def glyph(self, x, y, st):
        """Shape of a stage: full disc, ring with a dot, half disc, empty dotted circle."""
        c = COLOR[st]
        ring = "<circle cx='%s' cy='%s' r='5.5' fill='none' stroke='%s' stroke-width='1.8'%s/>"
        if st == "vision":      # a four-point star
            self.top.append("<path d='M%s,%s l2,5 l5,2 l-5,2 l-2,5 l-2,-5 l-5,-2 l5,-2 z' fill='%s'/>" % (f1(x), f1(y - 7), c))
            return
        self.top.append({
            "on": "<circle cx='%s' cy='%s' r='6' fill='%s'/>" % (f1(x), f1(y), c),
            "built": ring % (f1(x), f1(y), c, "") + "<circle cx='%s' cy='%s' r='2.3' fill='%s'/>" % (f1(x), f1(y), c),
            "dev": ring % (f1(x), f1(y), c, "") + "<path d='M%s,%s a5.5,5.5 0 0 0 0,11z' fill='%s'/>" % (f1(x), f1(y - 5.5), c),
            "plan": ring % (f1(x), f1(y), c, " stroke-dasharray='2 2.3'"),
        }[st])

    def stage(self, x, y, st, anchor="start"):
        """Glyph + stage word; (x, y) is the text baseline of the pair's start or middle."""
        word = stage_word(st, self.lang)
        w = text_width(word, FS_SMALL, True) + 18
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        self.glyph(x + 6, y - 5, st)
        self.t(x + 18, y, word, FS_SMALL, COLOR[st], "start", 700)

    # lines
    def line(self, cv, st, kind="money", w=2.6, head=8, both=False, move=True, lid=None):
        """One link: style from its stage, dots (attention or money) only if it runs or is built. `lid`: line(s) of the JSON it stands for."""
        for i in (lid,) if isinstance(lid, str) else lid or ():
            self.links.append((i, cv.pts[0], cv.pts[-1]))
        c = COLOR[st]
        base = "<path d='%s' fill='none' stroke='%s' stroke-width='%s'%s/>"
        if st == "on":
            self.lines.append(base % (cv.d, c, w, ""))
        elif st == "built":
            self.lines.append(base % (cv.d, c, f1(w * 2.1), "") + base % (cv.d, BG0, f1(w * 0.95), ""))
        elif st == "dev":
            self.lines.append(base % (cv.d, c, w, " stroke-dasharray='14 8' class='dv'"))
        elif st == "vision":
            self.lines.append(base % (cv.d, c, f1(w * 0.85), VISION_DASH))
        else:
            dot = w * (1.25 if w < 4 else 0.85)
            gap = 88 / round(88 / (dot * 2.15))   # the march moves 88 units, a whole number of periods
            self.lines.append(base % (cv.d, c, f1(dot), " stroke-dasharray='0.1 %.3f' stroke-linecap='round' class='pl'" % (gap - 0.1)))
        if head:
            ends = [(cv.pts[-1], cv.pts[-3 if len(cv.pts) > 9 else -2])] + ([(cv.pts[0], cv.pts[2 if len(cv.pts) > 9 else 1])] if both else [])
            for (x, y), (px, py) in ends:
                a = math.atan2(y - py, x - px)
                tri = [(x + head * 0.6 * math.cos(a), y + head * 0.6 * math.sin(a))]
                tri += [(x + head * 1.25 * math.cos(a + s), y + head * 1.25 * math.sin(a + s)) for s in (2.35, -2.35)]
                self.lines.append("<path d='M%s z' fill='%s'/>" % (" L".join("%s,%s" % (f1(p), f1(q)) for p, q in tri), c))
        if move and st in MOVES:
            speed, gap = (52, 62) if st == "on" else (24, 120)
            n = max(1, round(cv.length / gap))
            dur = max(1.6, cv.length / speed)
            r = max(3.2, w * 0.95)
            for i in range(n):
                self.dots.append("<circle r='%s' fill='%s'><animateMotion dur='%.1fs' begin='-%.2fs' repeatCount='indefinite' "
                                 "path='%s'/></circle>" % (f1(r + (kind == "money")), GOLD if kind == "money" else INK, dur, dur * i / n, cv.d))

    # cards
    def rows(self, w, title=None, body=(), amount=(), stage=None, note=None, pad=12):
        inner = w - 2 * pad
        out = [(ln, INK, 700) for ln in wrap(title, FS_SMALL, inner, True)] if title else []
        for s in amount:
            out += [(ln, GOLD, 700) for ln in wrap(s, FS_SMALL, inner, True)]
        for s in body:
            out += [(ln, MUTED, 400) for ln in wrap(s, FS_SMALL, inner)] if s else []
        if note:
            out += [(ln, MUTED, 400) for ln in wrap(note, FS_SMALL, inner)]
        if stage:
            out.append((None, stage, 0))
        return out

    def card_h(self, rows):
        return 20 * len(rows) + 15

    def spot(self, nid, x, y, w, h):
        """Remember where a node is drawn (a node may stand in several places)."""
        self.boxes.setdefault(nid, []).append((x, y, w, h))

    def card(self, x, y, w, rows, st=None, pad=12, border=None, nid=None):
        h = self.card_h(rows)
        if nid:
            self.spot(nid, x, y, w, h)
        dash = {"dev": " stroke-dasharray='10 6'", "plan": " stroke-dasharray='2 4'"}.get(st, "")
        self.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='1.4'%s/>"
                        % (f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL, border or COLOR.get(st, LINE), dash))
        ty = y + 23
        for s, col, weight in rows:
            if s is None:
                self.stage(x + pad, ty, col)
            else:
                self.t(x + pad, ty, s, FS_SMALL, col, "start", weight)
            ty += 20
        return (x, y, w, h)

    # wheel
    def wheel(self, cx, cy, R, r, size, w=7):
        """Track, five arcs, coin and stations. Returns the station centres."""
        self.under.append("<circle cx='%s' cy='%s' r='%s' fill='none' stroke='%s' stroke-width='%s'/>" % (cx, cy, R, PANEL_HI, f1(w * 3.6)))
        trim = math.degrees(2 * math.asin(r / (2 * R)))
        for i, ids in enumerate(ARCS):
            self.line(arc(cx, cy, R, ANGLES[i] + trim + 1, ANGLES[i] + 72 - trim - math.degrees(w * 2.1 / R)),
                      arc_stage(ids), ARC_KIND[i], w, head=w * 2.3)
        sx, sy = polar(cx, cy, R, ANGLES[0])
        ex, ey = polar(cx, cy, R, ANGLES[0] + 180)
        ring = "M%s,%s A%s,%s 0 0 1 %s,%s A%s,%s 0 0 1 %s,%s" % tuple(f1(v) for v in (sx, sy, R, R, ex, ey, R, R, sx, sy))
        full = ["1" if arc_stage(a) in MOVES else "0" for a in ARCS]
        empty = ["0" if v == "1" else "1" for v in full]
        # the switch happens half-way under a station, where the coin is out of sight
        tog = "<animate attributeName='opacity' calcMode='discrete' dur='14s' repeatCount='indefinite' keyTimes='0;.2;.4;.6;.8' values='%s'/>"
        k = w * 1.65
        self.dots.append(
            "<g><animateMotion dur='14s' repeatCount='indefinite' path='%s'/>"
            "<g>%s<circle r='%s' fill='%s' fill-opacity='.3'/><circle r='%s' fill='%s' stroke='%s' stroke-width='2'/></g>"
            "<circle r='%s' fill='%s' stroke='%s' stroke-width='2' stroke-dasharray='4 3' opacity='0'>%s</circle></g>"
            % (ring, tog % ";".join(full), f1(k * 1.7), GOLD, f1(k), GOLD, INK, f1(k), BG0, PLANNED, tog % ";".join(empty)))
        # the eight contours: a numbered tab where each of them touches the wheel (on the track, or inside it on the phone)
        inside = R < 200
        for i in range(5):
            ids = [n for n in sorted(CONTOUR_ARC) if CONTOUR_ARC[n] == i]
            step = math.degrees(32 / R)
            a0 = ANGLES[i] + trim + 1 + math.degrees(21 / R)
            for k, n in enumerate(ids):   # on the phone the stations leave room for one tab only: two stand one behind the other
                self.badge(*(polar(cx, cy, R - 27 - 28 * k, ANGLES[i] + 36) if inside else polar(cx, cy, R, a0 + k * step)), n)
        spots = []
        for i, s in enumerate(STATIONS):
            x, y = polar(cx, cy, R, ANGLES[i])
            spots.append((x, y))
            self.top.append("<circle cx='%s' cy='%s' r='%s' fill='%s' stroke='%s' stroke-width='3'/>" % (f1(x), f1(y), r, PANEL_HI, INK))
            for nid in STATION_NODES.get(s, ()):
                self.spot(nid, x - r, y - r, 2 * r, 2 * r)
            lines = wrap(RING[s][self.lang], size, 2 * r - 6, True)
            extra = name("asrp_id", self.lang) if s == "account" else None
            n = len(lines) + (1 if extra else 0)
            ty = y - n * 10 + 24
            self.t(x, ty - 22, str(i + 1), FS_KICKER, MUTED, "middle", 700)
            for ln in lines:
                self.t(x, ty, ln, size, INK, "middle", 700)
                ty += 20
            if extra:
                self.t(x, ty, extra, FS_SMALL, MUTED, "middle")
        return spots

    def gate_icon(self, x, y):
        """An arch with a keyhole: the gate. (x, y) is its centre."""
        self.top.append("<path d='M%s,%s v-9 a7,7 0 0 1 14,0 v9 z' fill='none' stroke='%s' stroke-width='1.8'/><circle cx='%s' cy='%s' r='1.9' fill='%s'/>"
                        % (f1(x - 7), f1(y + 8), INK, f1(x), f1(y + 1), INK))

    def gate_tab(self, right, y):
        """The mark of accreditation on the upper edge of a card: the icon and the words, never a colour alone."""
        word = UI[self.lang]["gate_tab"]
        w = text_width(word, FS_SMALL, True) + 44
        self.top.append("<rect x='%s' y='%s' width='%s' height='26' rx='13' fill='%s' stroke='%s' stroke-width='1.8'/>" % (f1(right - w), f1(y - 13), f1(w), BG0, INK))
        self.gate_icon(right - w + 18, y - 1)
        self.t(right - w + 32, y + 5.5, word, FS_SMALL, INK, "start", 700)

    def badge(self, x, y, n):
        """Mark of contour n: a small tab with its number, the same on figure 21."""
        self.top.append("<rect x='%s' y='%s' width='26' height='24' rx='6' fill='%s' stroke='%s' stroke-width='1.8'/>" % (f1(x - 13), f1(y - 12), BG0, INK))
        self.t(x, y + 5.5, str(n), FS_SMALL, INK, "middle", 700)

    def contour_key(self, x, y, w, cols):
        """The key of the eight tabs: number and name, then the sentence that ties the wheel to figure 21."""
        ui = UI[self.lang]
        self.t(x, y, ui["ckey"], FS_HEAD, TEAL, "start", 700)
        y += 30
        cw = w / cols
        for r in range(0, len(CONTOURS), cols):
            part = CONTOURS[r:r + cols]
            rows = [wrap(glue(c["name_" + self.lang]), FS_SMALL, cw - 56) for c in part]
            for k, (c, ls) in enumerate(zip(part, rows)):
                self.badge(x + k * cw + 13, y - 5, c["number"])
                for j, ln in enumerate(ls):
                    self.t(x + k * cw + 38, y + 20 * j, ln, FS_SMALL, INK)
            y += 20 * max(map(len, rows)) + 10
        return self.para(x, y + 6, ui["cnote"], w)

    def sample(self, x, y, st):
        self.line(poly((x, y), (x + 44, y)), st, move=False)

    def svg(self, h):
        ui = UI[self.lang]
        head = svg_open(self.w - 2 * self.crop, h, ui["title"], describe(self.lang))
        dots = "<g class='mv' opacity='0'><set attributeName='opacity' to='1' begin='0s'/>\n%s\n</g>" % "\n".join(self.dots)
        body = "\n".join(self.under + self.lines + [dots] + self.top)
        if self.crop:
            body = "<g transform='translate(-%d,0)'>\n%s\n</g>" % (self.crop, body)
        return head + STYLE + "\n" + body + "\n</svg>\n"


REACH = 12      # units: how far the end of a line may stay from the edge of the card it belongs to


def off_box(p, box):
    """Distance from a point to the edge of a box: 0 on the edge, positive outside and inside alike."""
    x, y, w, h = box
    dx, dy = max(x - p[0], 0, p[0] - x - w), max(y - p[1], 0, p[1] - y - h)
    return math.hypot(dx, dy) if dx or dy else min(p[0] - x, x + w - p[0], p[1] - y, y + h - p[1])


def misdrawn(f):
    """Links whose drawn ends do not touch the cards the JSON names, and links that must be drawn and are not."""
    bad = []
    for lid, *ends in f.links:
        for p, side in zip(ends, ("from", "to")):
            nid = EDGE[lid][side]
            boxes = f.boxes.get(nid, [])
            # a station is a circle, its box touches the circle in four points only: any point within the box counts
            if not any(off_box(p, b) <= REACH or nid in ROUND and b[0] - REACH <= p[0] <= b[0] + b[2] + REACH and b[1] - REACH <= p[1] <= b[1] + b[3] + REACH
                       for b in boxes):
                bad.append("%s: the %s end is not at %s" % (lid, side, nid))
    drawn = {x[0] for x in f.links}
    return bad + ["%s is not drawn" % lid for _, lid in SALES + INFLOWS + (LAUNCH,) if lid not in drawn]


def sale_rows(f, nid, w, stage=True):
    lid = {"shop": "L15", "school": "L14"}.get(nid)
    ev = evidence(amounts(lid)[0]["evidence"], f.lang) if lid else None
    first, _, rest = fact(nid, f.lang).partition("; ")   # the evidence word stands next to the priced item only
    return f.rows(w, name(nid, f.lang), [first, ev, rest], stage=NODE[nid]["stage"] if stage else None)


def inflow_rows(f, nid, lid, w, stage=True):
    am = amounts(lid)
    # in a card "about" is the sign ≈ glued to its amount: the lone word used to end a line
    vals = [money(a["value"], a["currency"], f.lang, a.get("approx", False)).replace(UI[f.lang]["about"], "≈" + NB) for a in am]
    # a narrow card: the amount may break once, before its currency word
    vals = [v if text_width(v, FS_SMALL, True) <= w - 24 else " ".join(v.rsplit(NB, 1)) for v in vals]
    body = [glue(am[0]["unit_" + f.lang])] if len(am) == 1 else [] if am else [fact(nid, f.lang)]
    return f.rows(w, name(nid, f.lang), body, vals, EDGE[lid]["stage"] if stage else None, evidence(am[0]["evidence"], f.lang) if am else None)


def base_rows(f, nid, w):
    a = ASSET.get(nid)
    est = [UI[f.lang]["est"] % money(a["p50"], a["currency"], f.lang)] if a else []
    return f.rows(w, name(nid, f.lang), ([evidence(a["evidence"], f.lang)] if a else []) + [fact(nid, f.lang)], est, NODE[nid]["stage"])


def legend(f, x, y, w, cols):
    ui = UI[f.lang]
    f.t(x, y, ui["lg_line"], FS_SMALL, INK, "start", 700, w)
    y += 26
    for i, st in enumerate(STAGES):
        lx, ly = x + (i % cols) * (w / cols), y + (i // cols) * 26
        f.sample(lx, ly - 5, st)
        f.stage(lx + 58, ly, st)
    y += 26 * ((len(STAGES) + cols - 1) // cols) + 8
    f.t(x, y, ui["lg_dot"], FS_SMALL, INK, "start", 700)
    dx = x + text_width(ui["lg_dot"], FS_SMALL, True) + 22
    for word, col, r in ((ui["attention"], INK, 3.5), (ui["money"], GOLD, 4.8)):
        f.top.append("<circle cx='%s' cy='%s' r='%s' fill='%s'/>" % (f1(dx), f1(y - 5), r, col))
        f.t(dx + 12, y, word, FS_SMALL, MUTED)
        dx += text_width(word, FS_SMALL) + 36
    y = f.para(x, y + 22, ui["lg_note"], w) + 8
    f.t(x, y, ui["lg_ev"], FS_SMALL, INK, "start", 700, w)
    y = f.para(x, y + 21, (NB + "· ").join(evidence(e, f.lang).replace(" ", NB) for e in used_evidence()) + ".", w)
    return f.para(x, y, ui["lg_bank"], w, fill=INK)


def studies(lang, narrow=False):
    """The fact of the Research station and the study it names; on the phone one short line per part."""
    parts = fact("research", lang).split(", ")
    one = UI[lang]["one"] % low(name("uap", lang))
    if not narrow:
        return [", ".join(parts) + ",", one]
    cut = one.rindex(" ", 0, one.rindex(" "))
    return [p + "," for p in parts] + [one[:cut], one[cut + 1:]]


def reader_path(f, y):
    """One row across the figure: journal, media, school bot, school, with a captioned line between each two."""
    ui, lang = UI[f.lang], f.lang
    f.t(16, y, ui["path"], FS_HEAD, TEAL, "start", 700)
    ids = [EDGE[PATH[0]]["from"]] + [EDGE[x]["to"] for x in PATH]
    ws = [text_width(name(i, lang), FS_SMALL, True) + 28 for i in ids]
    gap = (1168 - sum(ws)) / len(PATH)
    tall = max(len(wrap(EDGE[k][lang], FS_SMALL, gap - 16)) for k in PATH)
    y, x = y + 12 + 20 * tall, 16
    for k, i in enumerate(ids):
        b = f.card(x, y, ws[k], f.rows(ws[k], name(i, lang)), NODE[i]["stage"], nid=i)
        mid = y + b[3] / 2
        if k < len(PATH):
            e, x1 = EDGE[PATH[k]], x + ws[k]
            f.line(poly((x1 + 6, mid), (x1 + gap - 8, mid)), e["stage"], "attention", lid=PATH[k])
            lines = wrap(e[lang], FS_SMALL, gap - 16)
            for j, ln in enumerate(lines):
                f.t(x1 + gap / 2, mid - 12 - 20 * (len(lines) - 1 - j), ln, FS_SMALL, MUTED, "middle")
            f.stage(x1 + gap / 2, mid + 26, e["stage"], "middle")
        x += ws[k] + gap
    return y + b[3] + 34


# --- desktop ----------------------------------------------------------------------------------------------
def desktop(lang):
    f, ui = Fig(1200, lang), UI[lang]
    f.t(24, 46, ui["title"], 28, INK, "start", 700)
    f.t(24, 73, ui["sub"] % date(lang), FS_KICKER, MUTED, "start", 400, 1150)
    cx, cy, R, r = 607, 470, 255, 72
    spots = f.wheel(cx, cy, R, r, 16)
    att, _, sale, pay, res = spots
    LX, LW, RX, RW = 16, 236, 948, 226

    # hub and arc captions, inside the ring
    for i, s in enumerate(ui["hub"]):
        f.t(cx, cy - 45 + i * 23, s, FS_KICKER, INK if i in (0, 3) else MUTED, "middle", 700 if i in (0, 3) else 400)
    for i, (x, y, w) in enumerate(((cx, cy - 205, 150), (cx + 148, cy - 98, 150), (cx + 100, cy + 106, 135),
                                   (cx - 86, cy + 112, 150), (cx - 148, cy - 98, 150))):
        y = f.para(x, y, ui["arcs"][i], w, anchor="middle", fill=INK)
        f.stage(x, y, arc_stage(ARCS[i]), "middle")

    lines = studies(lang)
    for i, ln in enumerate(lines):   # beside the Research station
        f.t(res[0] + r + 9, res[1] - 4 + (i - len(lines) + 1) * 20, ln, FS_SMALL, MUTED)

    # attention sources -> station 1
    y = 114
    f.t(LX, y, ui["sources"], FS_HEAD, TEAL, "start", 700)
    y += 12
    boxes = {}
    for n in SOURCES:
        long = n == "geo"
        boxes[n] = f.card(LX, y, LW, f.rows(LW, name(n, lang), [] if long else [said(n, lang)]), NODE[n]["stage"], nid=n)
        y += boxes[n][3] + 8
    for i, n in enumerate(SOURCES):
        b, a = boxes[n], 228 - i * 14
        p0 = (LX + LW, b[1] + b[3] - 14 if n == "media" else b[1] + b[3] / 2)
        p1, c1 = polar(*att, r + 7, a), polar(*att, r + 62, a)
        f.line(cubic(p0, (p0[0] + 55, p0[1]), c1, p1), NODE[n]["stage"], "attention")

    # outside inflows -> station 5
    y = max(y + 26, 505)
    f.t(LX, y, ui["inflows"], FS_HEAD, TEAL, "start", 700)
    y += 12
    for i, (n, lid) in enumerate(INFLOWS):
        b = f.card(LX, y, LW, inflow_rows(f, n, lid, LW), EDGE[lid]["stage"], nid=n)
        for num, card in CONTOUR_CARD.items():
            if card == n:
                f.badge(LX + LW - 24, b[1] + 1, num)
        y += b[3] + 10
        a = (166, 143, 120, 99, 78)[i]
        p0, p1, c1 = (LX + LW, b[1] + b[3] / 2), polar(*res, r + 7, a), polar(*res, r + 40 + 45 * i, a)
        f.line(cubic(p0, (p0[0] + 24 + 24 * i, p0[1]), c1, p1), EDGE[lid]["stage"], lid=lid)
    left_end = y - 10

    # points of sale, with the certified operator above them
    y = 126
    op = f.card(RX, y, RW, f.rows(RW, name("operator", lang), [fact("operator", lang)], stage=NODE["operator"]["stage"]), NODE["operator"]["stage"], nid="operator")
    y += op[3] + 34
    pos = {}
    for n, _ in SALES:
        pos[n] = f.card(RX, y, RW, sale_rows(f, n, RW), NODE[n]["stage"], nid=n)
        y += pos[n][3] + 10
        if n == "shop":   # crowdfunding sits under the shop and feeds it
            y += 20
            cf = f.card(RX, y, RW, inflow_rows(f, *LAUNCH, RW), EDGE["L29"]["stage"], nid=LAUNCH[0])
            f.line(poly((RX + RW / 2, y - 2), (RX + RW / 2, y - 23)), EDGE["L29"]["stage"], lid="L29")
            y += cf[3] + 10
    for n, lid in SALES:
        b = pos[n]
        p1 = (RX - 7, b[1] + b[3] / 2 + (14 if n == "shop" else 0))
        a = 0.85 * math.degrees(math.atan2(p1[1] - sale[1], 130))   # leave the station towards the card: no crossings
        f.line(cubic(polar(*sale, r + 2, a), polar(*sale, r + 8 + abs(p1[1] - sale[1]) * 0.2, a), (p1[0] - 26, p1[1]), p1), EDGE[lid]["stage"], "attention", lid=lid)
    right_end = y - 10
    # side loop 1: school -> operator -> shop
    sh, sc = pos["shop"], pos["school"]
    f.line(poly((RX + RW / 2, op[1] + op[3] + 2), (RX + RW / 2, sh[1] - 7)), EDGE["L26"]["stage"], lid="L26")
    e = RX + RW
    f.line(cubic((e, sc[1] + sc[3] / 2), (e + 22, sc[1]), (e + 22, op[1] + op[3]), (e + 6, op[1] + op[3] / 2)), EDGE["L25"]["stage"], lid="L25")
    # side loop 2: banner on the media -> goods, share back
    m = boxes["media"]
    p1 = (RX - 7, sh[1] + sh[3] / 2 - 16)
    f.line(cubic((LX + LW + 7, m[1] + 14), (cx - 120, 104), (cx + 250, 92), p1), EDGE["L24"]["stage"], both=True, lid="L24")
    f.para(cx, 98, EDGE["L24"][lang] + " · " + stage_word(EDGE["L24"]["stage"], lang), 710, anchor="middle", fill=VIOLET)

    # the split at station 4
    au = f.rows(166, name("author_share", lang), stage=EDGE["L19"]["stage"])
    b = f.card(734, pay[1] - f.card_h(au) / 2 + 34, 166, au, EDGE["L19"]["stage"], nid="author_share")
    f.line(poly((pay[0] + math.sqrt(r * r - 34 * 34) + 2, pay[1] + 34), (b[0] - 8, pay[1] + 34)), EDGE["L19"]["stage"], lid="L19")
    ew = max(text_width(x, 18, True) for x in ui["earn"]) + 36
    ey = pay[1] + r + 26
    f.spot("platform_share", pay[0] - ew / 2, ey, ew, 84)
    f.line(poly((pay[0], pay[1] + r + 2), (pay[0], ey - 8)), EDGE["L20"]["stage"], lid="L20")
    f.top.append("<rect x='%s' y='%s' width='%s' height='84' rx='%d' fill='%s' stroke='%s' stroke-width='2.4'/>"
                 % (f1(pay[0] - ew / 2), f1(ey), f1(ew), RADIUS, PANEL, GOLD))
    for i, x in enumerate(ui["earn"]):
        f.t(pay[0], ey + 27 + i * 23, glue(x), 18, GOLD, "middle", 700)
    f.stage(pay[0], ey + 73, EDGE["L20"]["stage"], "middle")

    # legend in the space under the wheel, then the base band
    end = legend(f, 420, ey + 84 + 36, 480, 2)
    y = f.contour_key(16, max(left_end, right_end, end) + 40, 1168, 4)
    y = reader_path(f, y + 22)
    rows = [base_rows(f, n, 370) for n in BASE]
    h = max(f.card_h(x) for x in rows)
    f.under.append("<rect x='10' y='%s' width='1180' height='%s' rx='%d' fill='%s' stroke='%s'/>" % (f1(y), f1(h + 56), RADIUS + 2, PANEL_HI, LINE))
    title = ui["bridge"]
    f.t(24, y + 28, title, FS_KICKER, INK, "start", 700)
    f.t(24 + text_width(title, FS_KICKER, True) + 14, y + 28, ui["base"], FS_SMALL, MUTED)
    for i, n in enumerate(BASE):
        while f.card_h(rows[i]) < h:
            rows[i].insert(-1, ("", MUTED, 400))
        f.card(22 + i * 393, y + 42, 370, rows[i], NODE[n]["stage"])
    return f, int(math.ceil(y + h + 56 + 12))


# --- phone ------------------------------------------------------------------------------------------------
def phone(lang):
    f, ui = Fig(480, lang, 5), UI[lang]      # 470 units wide: 16 units stay above 11 px on a 390 px screen
    W, M = 480, 16
    f.t(M, 40, ui["title"], 24, INK, "start", 700, W - 2 * M)
    y = f.para(M, 66, ui["sub"] % date(lang), W - 2 * M)

    # attention sources, two columns over the wheel
    y += 12
    f.t(M, y, ui["sources"], FS_HEAD, TEAL, "start", 700)
    y += 12
    cw, tops, last = 218, [y, y], []
    for i, n in enumerate(SOURCES):
        k = 0 if tops[0] <= tops[1] else 1
        b = f.card(M + k * (cw + 12), tops[k], cw, f.rows(cw, name(n, lang), [] if n == "geo" else [said(n, lang)]), NODE[n]["stage"], nid=n)
        tops[k] += b[3] + 8
        last.append(b)
    y = max(tops)
    r, R, cx = 71, 164, 240
    cy = y + 58 + r + R * math.sin(math.radians(54))
    att, acc, sale, pay, res = f.wheel(cx, round(cy, 1), R, r, FS_SMALL, 6)
    sts = {NODE[n]["stage"] for n in SOURCES}
    st = min(sts, key=lambda s: DATA["stages"][s]["rank"])
    for k in (0, 1):
        x0 = M + k * (cw + 12) + cw / 2 - 30 * k
        p1 = polar(*att, r + 7, (-108, -62)[k])
        f.line(cubic((x0, tops[k] - 7), (x0, y + 30), polar(*att, r + 36, (-108, -62)[k]), p1), st, "attention")
    for i, s in enumerate(ui["hub"]):
        f.t(cx, cy - 38 + i * 21, s, FS_SMALL, INK if i in (0, 3) else MUTED, "middle", 700 if i in (0, 3) else 400)
    return f, y, cy, (att, acc, sale, pay, res), r


def phone_full(lang):
    f, _, cy, (att, acc, sale, pay, res), r = phone(lang)
    ui, W, M = UI[lang], 480, 16

    f_y = cy + 172   # the studies, under the Research station
    for ln in studies(lang, True):
        f.t(26, f_y, ln, FS_SMALL, MUTED)
        f_y += 20

    # the split at station 4: what ASRP keeps on the left, the author's share on the right
    y, w = pay[1] + r + 34, 230
    earn = [(ln, GOLD, 700) for x in ui["earn"] for ln in wrap(glue(x), FS_SMALL, w - 24, True)] + [(None, EDGE["L20"]["stage"], 0)]
    earn += f.rows(w, None, [ui["arcs"][3]], stage=EDGE["L21"]["stage"])
    b1 = f.card(32, y, w, earn, border=GOLD, nid="platform_share")
    b2 = f.card(270, y, 178, f.rows(178, name("author_share", lang), stage=EDGE["L19"]["stage"]), EDGE["L19"]["stage"], nid="author_share")
    for lid, dx in (("L20", -26), ("L19", 26)):
        f.line(poly((pay[0] + dx, pay[1] + math.sqrt(r * r - dx * dx) + 2), (pay[0] + dx * 1.7, y - 8)), EDGE[lid]["stage"], lid=lid)
    y += max(b1[3], b2[3]) + 40

    # inflows on the left under Research, points of sale on the right under station 3; one line per stage group
    LX, RX, CW = 26, 246, 208

    def groups(items, order):
        out = []
        for st in order:
            g = [(n, lid) for n, lid in items if EDGE[lid]["stage"] == st]
            if g:
                out.append((st, g))
        return out

    ends = []
    for side, items, head in ((0, INFLOWS, ui["inflows"]), (1, SALES, ui["sales"])):
        x, yy = (LX, RX)[side], y
        f.t(x, yy, head, FS_HEAD, TEAL, "start", 700, CW)
        yy += 14
        gs = groups(items, STAGES)
        for gi, (st, g) in enumerate(gs):
            first = yy
            f.stage(x, yy + 15, st)
            yy += 25
            for n, lid in g:
                rw = inflow_rows(f, n, lid, CW, False) if side == 0 else sale_rows(f, n, CW, False)
                b = f.card(x, yy, CW, rw, st, nid=n)
                for num, card in CONTOUR_CARD.items():
                    if card == n:
                        f.badge(x + CW - 24, yy + 1, num)
                yy += b[3] + 8
                if n == EDGE["L29"]["to"]:      # crowdfunding right under the shop and into it
                    yy += 22
                    f.line(poly((x + CW / 2, yy - 2), (x + CW / 2, b[1] + b[3] + 7)), EDGE["L29"]["stage"], lid="L29")
                    yy += f.card(x, yy, CW, inflow_rows(f, *LAUNCH, CW), EDGE["L29"]["stage"], nid=LAUNCH[0])[3] + 8
            for n, _ in g:      # the line of a stage ends at the stage word over its cards and stands for all of them
                f.spot(n, x, first, CW, yy - 8 - first)
            gy = first + 10
            if side == 0:   # up the left margin into Research
                gx = 18 - 9 * gi
                p1 = polar(*res, r + 7, (118, 142)[gi])
                turn = res[1] + r + 40
                f.line(Curve("M%s,%s L%s,%s L%s,%s C%s,%s %s,%s %s,%s" % tuple(f1(v) for v in (
                    x - 3, gy, gx, gy, gx, turn, gx, turn - 30, p1[0] - 8, p1[1] + 28, *p1)),
                    [(x - 3, gy), (gx, gy), (gx, turn), (p1[0] - 6, p1[1] + 14), p1]), st, lid=[lid for _, lid in g])
            else:           # from station 3 down the right margin
                gx = W - 22 + 5 * gi
                a = (68, 48, 28, 10)[gi]
                p0 = polar(*sale, r + 2, a)
                turn = sale[1] + r + 40
                wx = x + text_width(stage_word(st, lang), FS_SMALL, True) + 32
                f.line(Curve("M%s,%s C%s,%s %s,%s %s,%s L%s,%s L%s,%s" % tuple(f1(v) for v in (
                    *p0, p0[0] + 6, p0[1] + 20, gx, turn - 30, gx, turn, gx, gy, wx, gy)),
                    [p0, (gx, turn), (gx, gy), (wx, gy)]), st, "attention", lid=[lid for _, lid in g])
            yy += 10
        ends.append(yy)
    y = max(ends) + 14

    # side loops
    f.t(M, y, ui["loops"], FS_HEAD, TEAL, "start", 700)
    y += 12

    def loop(y, lids, stage, caption, both):
        """Two names side by side, three names one under another (the longest does not fit a third of the width)."""
        ids = [EDGE[lids[0]]["from"]] + [EDGE[i]["to"] for i in lids]
        n, side = len(ids), len(ids) == 2
        w = 200 if side else 300
        rows = [f.rows(w, name(i, lang)) for i in ids]
        for k, q in enumerate(rows):
            b = f.card(M + k * (W - 2 * M - w) if side else 90, y, w, q, nid=ids[k])
            mid = b[1] + b[3] / 2
            if side and k:
                f.line(poly((M + w + 8, mid), (b[0] - 8, mid)), stage, both=both, lid=lids[k - 1])
            elif not side:
                if k < n - 1:
                    f.line(poly((W / 2, b[1] + b[3] + 2), (W / 2, b[1] + b[3] + 21)), stage, lid=lids[k])
                y += b[3] + 28
        y = f.para(M, (y + b[3] if side else y - 28) + 24, caption, W - 2 * M)
        f.stage(M, y, stage)
        return y + 20

    y = loop(y, ("L24",), EDGE["L24"]["stage"], EDGE["L24"][lang], True)
    y = loop(y, ("L25", "L26"), EDGE["L25"]["stage"], EDGE["L25"][lang] + "; " + EDGE["L26"][lang], False)

    # reader's path: four names, the line between two of them captioned
    y += 14
    f.t(M, y, ui["path"], FS_HEAD, TEAL, "start", 700)
    y += 12
    ids = [EDGE[PATH[0]]["from"]] + [EDGE[x]["to"] for x in PATH]
    for k, i in enumerate(ids):
        b = f.card(M, y, 448, f.rows(448, name(i, lang)), NODE[i]["stage"], nid=i)
        y += b[3]
        if k < len(PATH):
            e = EDGE[PATH[k]]
            f.line(poly((M + 24, y + 2), (M + 24, y + 30)), e["stage"], "attention", lid=PATH[k])
            f.t(M + 46, y + 24, e[lang], FS_SMALL, MUTED)
            f.stage(M + 46 + text_width(e[lang], FS_SMALL) + 8, y + 24, e["stage"])
            y += 38
    y += 14

    # base band
    y += 6
    top = y
    f.t(M + 8, y + 28, ui["bridge"], FS_KICKER, INK, "start", 700, 430)
    y = f.para(M + 8, y + 50, ui["base"], 430)
    for n in BASE:
        y += f.card(M + 4, y, 440, base_rows(f, n, 440), NODE[n]["stage"])[3] + 8
    f.under.append("<rect x='10' y='%s' width='460' height='%s' rx='%d' fill='%s' stroke='%s'/>" % (f1(top), f1(y - top + 4), RADIUS + 2, PANEL_HI, LINE))
    y = f.contour_key(M, y + 40, 448, 1)
    y = legend(f, M, y + 22, 448, 2)
    return f, int(math.ceil(y + 4))


# --- output -----------------------------------------------------------------------------------------------
def figures():
    """(path, svg, PNG width, links drawn to the wrong card) of the four figures"""
    for lang in ("en", "ru"):
        for tail, draw, width in (("", desktop, 1800), ("-mobile", phone_full, 960)):
            f, h = draw(lang)
            yield OUT % (tail, lang), f.svg(h), width, misdrawn(f)


def build():
    rsvg = shutil.which("rsvg-convert") or "/opt/homebrew/bin/rsvg-convert"
    paths = []
    for rel, svg, width, wrong in figures():
        if wrong:
            sys.exit("%s: %s" % (rel, "; ".join(wrong)))
        p = os.path.join(ROOT, rel)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(svg)
        subprocess.run([rsvg, "-w", str(width), p, "-o", p[:-3] + "png"], check=True)
        print("wrote", rel, len(svg.encode("utf-8")))
        paths += [rel, rel[:-3] + "png"]
    return paths


def check():
    bad = []
    for rel, svg, _, wrong in figures():
        bad += ["%s: %s" % (rel, x) for x in wrong]
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != svg:
            bad.append("%s differs from docs/data/money_wheel.json; run python3 tools/money_wheel.py" % rel)
        if not os.path.exists(p[:-3] + "png"):
            bad.append("%spng is missing" % rel[:-3])
    print("\n".join(bad) or "money wheel: 4 figures match the data, every drawn link ends at its own card")
    return 1 if bad else 0


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        sys.exit(check())
    build()
