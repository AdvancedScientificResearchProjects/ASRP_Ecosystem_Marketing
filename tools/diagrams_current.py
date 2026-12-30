#!/usr/bin/env python3
"""The nine main-page figures as of the current quarter: NAME-2026q4[-mobile].{en,ru}.svg (+ PNG twins).

    python3 tools/diagrams_current.py            write the SVGs and their PNG twins (tools/build_diagrams.py runs it too)
    python3 tools/diagrams_current.py --check    exit 1 if an SVG on disk differs from the data, or a PNG twin is missing

The Q2 2026 figures of the same names (without the suffix) stay as they are, on docs/HISTORY_2026Q2(.ru).md.

Names, facts, amounts and stages of everything that is on the money wheel come from docs/data/money_wheel.json through
tools/money_wheel.py, whose drawing rules hold here too: a line's stage sets its style, dots travel only along running
and built lines, the static frame is complete, prefers-reduced-motion stops everything. Facts that are not in that file
(course prices, launch dates, stages of single functions) are written here once, English beside Russian.
The <desc> is assembled from the same cards and links that are drawn, so it cannot fall behind the picture.
"""
import math
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import money_wheel as mw  # noqa: E402
from money_wheel import DATA, EDGE, NB, STYLE, Fig, amounts, cubic, evidence, f1, money, poly, stage_word  # noqa: E402
from money_wheel import FS_SMALL, FS_HEAD  # noqa: E402
from svgkit import (ROOT, INK, LINE, MUTED, PANEL, PANEL_HI, TEAL, GOLD, RADIUS, FS_KICKER,  # noqa: E402
                    svg_open, text_width, wrap)

SUFFIX = "-2026q4"
DIAGRAMS, INFO = "docs/assets/diagrams/", "docs/assets/infographics/"
STAGES = mw.STAGES
assert DATA["as_of"] == "2026-12-29", "docs/data/money_wheel.json has a new date: review the figures and AS_OF below"
AS_OF = {"en": "As of 29 December 2026.", "ru": "На 29 декабря 2026 года."}


def glue(s):
    """No-break spaces of the wheel, and between a number and the word after it."""
    return re.sub(r"(?<=\d) (?=[^\W\d_])", NB, re.sub(r"(?<=\d) to (?=\d)", NB + "to" + NB, mw.glue(s)))


def st(line_or_node):
    """Stage of a JSON line (L14) or node (school)."""
    return (EDGE.get(line_or_node) or mw.NODE[line_or_node])["stage"]


class Cur(Fig):
    """Fig of the money wheel plus named cards, links between them and a description built from both."""

    def __init__(self, lang, title, sub, intro, phone=False, attention=True, pays=True, bank=False):
        super().__init__(480 if phone else 1200, lang)
        self.phone, self.title, self.intro = phone, title, intro
        self.kinds = (attention, pays)
        self.bank, self.dots_last = bank, False
        self.nodes, self.box, self.links, self.notes = {}, {}, [], []
        # contour tabs (the mark of figures 19 and 21): on a card where a contour takes money, on a line that belongs to one
        self.tabs, self.link_tabs, self.tab_note, self.samples = {}, [], "", True
        self.M = 16 if phone else 24
        self.W = self.w - 2 * self.M
        self.y = 40 if phone else 46
        for ln in wrap(title, 24 if phone else 28, self.W, True):
            self.t(self.M, self.y, ln, 24 if phone else 28, INK, "start", 700)
            self.y += 28
        self.y = self.para(self.M, self.y - (2 if phone else 1), sub + " " + AS_OF[lang], self.W, FS_SMALL if phone else FS_KICKER, lead=21) + 8

    def L(self, en, ru):
        return en if self.lang == "en" else ru

    # --- cards
    def node(self, i, title, body=(), amount=(), stage=None, items=()):
        self.nodes[i] = {"t": glue(title), "b": [glue(b) for b in body if b], "a": [glue(a) for a in amount], "s": stage,
                         "i": [(s, glue(n), glue(d)) for s, n, d in items]}

    def jnode(self, i, body=None, stage=None, title=None):
        """A card for a node of money_wheel.json: its name, fact and stage unless told otherwise."""
        self.node(i, title or mw.name(i, self.lang), [mw.fact(i, self.lang)] if body is None else body, (), stage or st(i))

    def item(self, i, fact=None, stage=None):
        return (stage or st(i), mw.name(i, self.lang), mw.fact(i, self.lang) if fact is None else fact)

    def node_rows(self, i, w):
        n = self.nodes[i]
        return self.rows(w, n["t"], n["b"], n["a"], n["s"])

    def need(self, i, w):
        n = self.nodes[i]
        h = self.card_h(self.node_rows(i, w))
        for s, name, d in n["i"]:
            h += self.item_h(name, d, w - 24)
        return h + (6 if n["i"] else 0) + (6 if i in self.tabs else 0)

    def tab_row(self, x, y, nums, anchor="start"):
        """Contour tabs side by side; x is the left edge (or the right one), y their middle."""
        if anchor == "end":
            x -= 30 * len(nums) - 4
        for k, n in enumerate(nums):
            self.badge(x + 13 + 30 * k, y, n)

    def link_tab(self, cap, nums, x, y, anchor="start"):
        self.link_tabs.append((glue(cap), nums))
        self.tab_row(x, y, nums, anchor)

    def item_h(self, name, d, w):
        return 20 * (len(wrap(name, FS_SMALL, w - 20, True)) + (len(wrap(d, FS_SMALL, w - 20)) if d else 0)) + 6

    def draw_item(self, x, y, w, s, name, d):
        """Glyph, bold name, muted fact. (x, y) is the first baseline; returns the next one."""
        if s:
            self.glyph(x + 6, y - 5, s)
        for ln in wrap(name, FS_SMALL, w - 20, True):
            self.t(x + 20, y, ln, FS_SMALL, INK, "start", 700)
            y += 20
        for ln in wrap(d, FS_SMALL, w - 20) if d else ():
            self.t(x + 20, y, ln, FS_SMALL, MUTED)
            y += 20
        return y + 6

    def place(self, i, x, y, w, h=None, border=None, title_color=INK, gate=False):
        """Draw card i; text from the top, the stage on the bottom line. Returns its bottom."""
        n, rows = self.nodes[i], self.node_rows(i, w)
        h = h or self.need(i, w)
        assert h >= self.need(i, w) - 0.1, "card %s needs %s" % (i, self.need(i, w))
        s = n["s"]
        dash = {"dev": " stroke-dasharray='10 6'", "plan": " stroke-dasharray='2 4'"}.get(s, "")
        self.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='%s'%s/>"
                        % (f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL_HI if gate else PANEL, INK if gate else border or mw.COLOR.get(s, LINE),
                           2.6 if gate else 2.2 if border else 1.4, "" if gate else dash))
        if gate:
            self.gate_tab(x + w - 12, y - 4)
        ty = y + 23
        for k, (line, col, weight) in enumerate(rows):
            if line is None:
                self.stage(x + 12, y + h - 12, col)
            else:
                self.t(x + 12, ty, line, FS_SMALL, title_color if col == INK and weight == 700 else col, "start", weight)
                ty += 20
        ty += 4
        for it in n["i"]:
            ty = self.draw_item(x + 12, ty, w - 24, *it)
        if i in self.tabs:      # on the stage line, at the right edge
            self.tab_row(x + w - 10, y + h - 18, self.tabs[i], "end")
        self.box[i] = (x, y, w, h)
        return y + h

    def row(self, ids, x, y, ws, gap, border=None, gate=()):
        """Cards of equal height side by side; ws is one width or a list. Returns the bottom."""
        ws = ws if isinstance(ws, (list, tuple)) else [ws] * len(ids)
        h = max(self.need(i, w) for i, w in zip(ids, ws))
        for i, w in zip(ids, ws):
            self.place(i, x, y, w, h, (border or {}).get(i), gate=i in gate)
            x += w + gap
        return y + h

    # --- links
    def link(self, a, b, stage, kind="money", cap="", cv=None, both=False):
        """Register the link for the description and draw it (straight between facing sides unless a curve is given)."""
        self.links.append((a, b, stage, cap))
        self.line(cv or self.between(a, b), stage, kind, both=both)

    def between(self, a, b, da=0, db=0):
        """Curve from card a to card b: sideways when they do not overlap in x, else vertical. da, db shift the ends."""
        (ax, ay, aw, ah), (bx, by, bw, bh) = self.box[a], self.box[b]
        if ax + aw <= bx or bx + bw <= ax:
            right = ax + aw <= bx
            p0 = (ax + aw + 2 if right else ax - 2, ay + ah / 2 + da)
            p1 = (bx - 7 if right else bx + bw + 7, by + bh / 2 + db)
            if abs(p0[1] - p1[1]) < 1:
                return poly(p0, p1)
            k = (p1[0] - p0[0]) * 0.5
            return cubic(p0, (p0[0] + k, p0[1]), (p1[0] - k, p1[1]), p1)
        down = ay + ah <= by
        lo, hi = max(ax, bx), min(ax + aw, bx + bw)
        p0 = ((lo + hi) / 2 + da, ay + ah + 2 if down else ay - 2)
        p1 = ((lo + hi) / 2 + db, by - 7 if down else by + bh + 7)
        if abs(p0[0] - p1[0]) < 1:
            return poly(p0, p1)
        k = (p1[1] - p0[1]) * 0.5
        return cubic(p0, (p0[0], p0[1] + k), (p1[0], p1[1] - k), p1)

    def cap(self, x, y, s, stage=None, w=200, anchor="middle", fill=MUTED):
        """A caption with its stage under it; y is the first baseline."""
        y = self.para(x, y, s, w, anchor=anchor, fill=fill)
        if stage:
            self.stage(x, y, stage, anchor)
            y += 20
        return y

    def cap_above(self, x, last, s, stage=None, w=200, anchor="middle"):
        """The same, but `last` is the baseline of the last row: for captions that sit on a line."""
        rows = len(wrap(glue(s), FS_SMALL, w)) + (1 if stage else 0)
        self.cap(x, last - 20 * (rows - 1), s, stage, w, anchor)

    def head(self, x, y, s):
        self.t(x, y, s, FS_HEAD, TEAL, "start", 700)

    def panel(self, x, y, w, h, fill=PANEL_HI, opacity=0.45):
        self.under.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' fill-opacity='%s' stroke='%s'/>"
                          % (f1(x), f1(y), f1(w), f1(h), RADIUS + 2, fill, opacity, LINE))

    def note(self, s, y=None, fill=INK):
        """A sentence across the figure; it is part of the description."""
        self.notes.append(glue(s))
        self.y = self.para(self.M, y or self.y, s, self.W, fill=fill)

    def chain(self, ids, y, links, x=None, w=None, gap=52):
        """Phone: cards one under another, a captioned line between each two. links = [(stage, kind, caption), ...]."""
        x, w = x or self.M, w or self.W
        for k, i in enumerate(ids):
            y = self.place(i, x, y, w)
            if k < len(ids) - 1:
                s, kind, cap = links[k][:3]
                lines = wrap(glue(cap), FS_SMALL, w - 60) if cap else []
                g = max(gap, 20 * len(lines) + 34)
                self.links.append((i, ids[k + 1], s, cap))
                self.line(poly((x + 24, y + 2), (x + 24, y + g - 8)), s, kind)
                ty = y + (g - 20 * (len(lines) + 1)) / 2 + 14
                for ln in lines:
                    self.t(x + 48, ty, ln, FS_SMALL, MUTED)
                    ty += 20
                self.stage(x + 48, ty, s)
                if len(links[k]) > 3:
                    self.link_tab(cap, links[k][3], x + 48 + text_width(stage_word(s, self.lang), FS_SMALL, True) + 32, ty - 2)
                y += g
        return y

    # --- frame
    def legend(self, y):
        """Line styles, moving dots and, when the figure shows amounts, what they are not."""
        ui = mw.UI[self.lang]
        x, m = self.M, self.M
        self.top.append("<path d='M%s,%s H%s' stroke='%s'/>" % (m, f1(y), self.w - m, LINE))
        y += 26
        if self.samples:
            self.t(x, y, ui["lg_line"], FS_SMALL, INK, "start", 700)
            if self.phone:
                y += 26
            else:
                x += text_width(ui["lg_line"], FS_SMALL, True) + 30
            words = [76 + text_width(stage_word(s, self.lang), FS_SMALL, True) for s in STAGES]
            gap = (self.w - m - x - sum(words)) / 3
            for i, s in enumerate(STAGES):
                lx, ly = (x + (i % 2) * 224, y + (i // 2) * 26) if self.phone else (x + sum(words[:i]) + i * gap, y)
                self.sample(lx, ly - 5, s)
                self.stage(lx + 58, ly, s)
            y += 26 * (2 if self.phone else 1)
        x = m
        names = [(ui["attention"], INK, 3.5)] * self.kinds[0] + [(ui["money"], GOLD, 4.8)] * self.kinds[1]
        if names:
            self.t(x, y, ui["lg_dot"], FS_SMALL, INK, "start", 700)
            x += text_width(ui["lg_dot"], FS_SMALL, True) + 22
            for word, col, r in names:
                self.top.append("<circle cx='%s' cy='%s' r='%s' fill='%s'/>" % (f1(x), f1(y - 5), r, col))
                self.t(x + 12, y, word, FS_SMALL, MUTED)
                x += text_width(word, FS_SMALL) + 36
        rest = [self.L("Dots move only on running and built lines.", "Точки идут только по линиям «работает» и «построено».")] if self.dots or names else []
        rest += [ui["lg_bank"]] if self.bank else []
        if rest and (self.phone or text_width(" ".join(rest), FS_SMALL) > self.w - m - x - 4):
            y = self.para(m, y + (21 if names else 0), " ".join(rest), self.W)
        elif rest:
            x -= 4 * (not names)
            self.t(x + 4, y, " ".join(rest), FS_SMALL, MUTED, "start", 400, self.w - m - x - 4)
            y += 20
        if self.tabs or self.link_tabs:
            y += 8
            self.badge(m + 13, y - 5, "№")
            y = self.para(m + 36, y, self.tab_note, self.W - 36)
        return y

    def desc(self):
        def card(n):
            inner = n["a"] + n["b"] + ([stage_word(n["s"], self.lang)] if n["s"] else [])
            out = n["t"] + (" (%s)" % "; ".join(inner) if inner else "")
            if n["i"]:
                out += ": " + ", ".join(
                    name + (" (%s)" % "; ".join([d] * bool(d) + ([stage_word(s, self.lang)] if s else [])) if d or s else "") for s, name, d in n["i"])
            return out

        cards = "; ".join(card(n) for n in self.nodes.values())
        lines = "; ".join("%s → %s (%s)" % (self.nodes[a]["t"], self.nodes[b]["t"], (glue(c) + ", " if c else "") + stage_word(s, self.lang))
                          for a, b, s, c in self.links)
        out = [glue(self.intro), AS_OF[self.lang], self.L("Cards: ", "Карточки: ") + cards + "."]
        if lines:
            out.append(self.L("Links: ", "Связи: ") + lines + ".")
        out += self.notes
        if self.tabs or self.link_tabs:
            marked = ["%s — %s" % (self.nodes[i]["t"], ", ".join(map(str, ns))) for i, ns in self.tabs.items() if i in self.box]
            marked += ["%s — %s" % (c, ", ".join(map(str, ns))) for c, ns in self.link_tabs]
            out.append(glue(self.tab_note) + " " + "; ".join(marked) + ".")
        out.append(self.L("Line styles: solid is running, double is built, long dashes are in development, dots are planned.",
                          "Стили линий: сплошная — работает, двойная — построено, длинный штрих — в разработке, точечная — план."))
        if self.bank:
            out.append(mw.UI[self.lang]["lg_bank"])
        return " ".join(out)

    def finish(self, y, desc=None):
        h = int(math.ceil(self.legend(y) + 2))
        dots = "<g class='mv' opacity='0'><set attributeName='opacity' to='1' begin='0s'/>\n%s\n</g>" % "\n".join(self.dots) if self.dots else ""
        self.text = desc or self.desc()
        return (svg_open(self.w, h, self.title, self.text) + STYLE + "\n"
                + "\n".join(self.under + self.lines + ([] if self.dots_last else [dots]) + self.top + ([dots] if self.dots_last else [])) + "\n</svg>\n")


def amount_rows(lid, lang):
    """(amounts, evidence and unit lines) of a JSON money line."""
    am = amounts(lid)
    vals = [money(a["value"], a["currency"], lang, a.get("approx", False)) for a in am]
    return vals, ([am[0]["unit_" + lang]] if len(am) == 1 else []) + [evidence(am[0]["evidence"], lang)]


def price(v, lang):
    return money(v, "USD", lang)


def course_range(lang):
    a = amounts("L14")[0]
    return ("USD %s to %s".replace(" ", NB) if lang == "en" else "от %s до %s долларов") % (mw.number(a["low"], lang), mw.number(a["high"], lang))


# --- 02 money flow: who pays for what ------------------------------------------------------------------------
SALES = (("students", "school", "L14"), ("supporters", "donate", "L18"), ("readers", "reading", "L16"),
         ("collectors", "art", "L17"), ("buyers", "shop", "L15"))
OUTSIDE = (("clients", "contracts", "L28"), ("givers", "patrons", "L27"), ("funds", "grants", "L30"), ("states", "b2b", "L31"))


def money_nodes(f):
    L, lang = f.L, f.lang
    for i, en, ru in (("students", "Students", "Ученики"), ("supporters", "Supporters", "Сторонники"), ("readers", "Readers", "Читатели"),
                      ("collectors", "Art buyers", "Покупатели искусства"), ("buyers", "Goods buyers", "Покупатели товаров"),
                      ("backers", "Campaign backers", "Участники кампаний"), ("clients", "Client companies", "Заказчики разработки"),
                      ("givers", "Patrons", "Меценаты"), ("funds", "Grant funds", "Грантовые фонды"),
                      ("states", "Companies and states", "Компании и государство")):
        f.node(i, L(en, ru))
    ev = evidence("price", lang)
    f.jnode("school", [L("course fee, ", "плата за курс, ") + course_range(lang), ev,
                       L("courses have been sold, owner-stated", "курсы уже продавались, со слов владельца")], st("L14"))
    f.jnode("donate", stage=st("L18"))
    f.jnode("reading", stage=st("L16"))
    f.jnode("art", stage=st("L17"))
    f.jnode("shop", [L("DAAT crystal ", "кристалл DAAT ") + price(amounts("L15")[0]["value"], lang), ev], st("L15"))
    f.jnode("crowdfunding")
    vals, more = amount_rows("L28", lang)
    f.node("contracts", mw.name("contracts", lang), more, vals, st("L28"))
    vals, more = amount_rows("L27", lang)
    f.node("patrons", L("Gifts, not revenue", "Дары, не выручка"), more, vals, st("L27"))
    f.jnode("grants")
    f.jnode("b2b", title=L("Forecasts and licences", "Прогнозы и лицензии"),
            body=[L("GFS forecasting, licensing; no contract signed", "прогнозы GFS, лицензии; договоров пока нет")])
    f.jnode("payment", [L("one payment for every connected product", "одна оплата на все подключённые продукты")])
    f.jnode("author_share", [])
    f.jnode("platform_share", [L("ASRP earns here", "здесь зарабатывает ASRP")])
    f.jnode("research", [mw.fact("research", lang)])
    f.node("ads", L("Advertising", "Реклама"), [L("banners on ASRP.media run; no advertiser revenue on record; the media's share of sales is being made",
                                                  "баннеры на ASRP.media работают; дохода от рекламодателей в записях нет; доля СМИ от продаж создаётся")], (), st("L24"))
    f.node("kapusta", L("Kapusta", "«Капуста»"), [L("internal user balance: no token and no transaction fees", "внутренний баланс пользователя: ни токена, ни комиссий за операции")])


def money_flow(lang):
    def make(phone):
        en = lang == "en"
        return Cur(lang, "Money flow: who pays for what" if en else "Поток денег: кто за что платит",
                   "On the left the person who pays, then what they pay for, then where the money goes." if en
                   else "Сначала тот, кто платит, потом за что, потом куда идут деньги.",
                   "Who pays ASRP, for what, and where the money goes." if en else "Кто платит ASRP, за что и куда идут деньги.",
                   phone, attention=False, bank=True)

    def tabs(f):
        """Where each contour takes money (its money points in docs/data/product_lines.json)."""
        f.tabs = {"school": (1, 2, 5), "reading": (2,), "shop": (1, 3, 7), "grants": (8,), "b2b": (4,), "ads": (2, 3)}
        f.tab_note = f.L("The number of a contour of figure 21 that takes money through this card. Contour 6 is a long-term vision and takes no money today.",
                         "Номер контура с рисунка 21, который берёт деньги через эту карточку. Контур 6 — долгосрочное видение и сегодня денег не берёт.")

    f = make(False)
    L = f.L
    money_nodes(f)
    tabs(f)
    AX, AW, BX, BW, CX, CW, DX, DW = 24, 190, 280, 330, 730, 190, 990, 186
    y = f.y + 14
    f.head(AX, y, L("Who pays", "Кто платит"))
    f.head(BX, y, L("For what", "За что"))
    f.head(CX, y, L("Where it goes", "Куда идёт"))
    y += 14
    top = y

    def payer(p, what, lid, y):
        h = f.need(what, BW)
        f.place(what, BX, y, BW, h)
        ph = f.need(p, AW)
        f.place(p, AX, y + (h - ph) / 2, AW, ph)
        f.link(p, what, st(lid))
        return y + h + 12

    for p, what, lid in SALES:
        y = payer(p, what, lid, y)
    mid = (top + y - 12) / 2
    h = f.need("payment", CW)
    f.place("payment", CX, mid - h / 2, CW, h)
    for k, (_, what, lid) in enumerate(SALES):
        f.link(what, "payment", st(lid), cap=EDGE[lid][lang], cv=f.between(what, "payment", 0, (k - 2) * 18))
    h1, h2 = f.need("author_share", DW), f.need("platform_share", DW)
    f.place("author_share", DX, mid - h1 - 24, DW, h1)
    f.place("platform_share", DX, mid + 24, DW, h2, GOLD)
    f.link("payment", "author_share", st("L19"), cv=f.between("payment", "author_share", -14))
    f.link("payment", "platform_share", st("L20"), cv=f.between("payment", "platform_share", 14))

    y += 34
    low = y
    f.head(AX, y - 12, L("Money from outside", "Деньги извне"))
    y = payer("backers", "crowdfunding", "L29", y)
    f.link("crowdfunding", "shop", st("L29"), cap=EDGE["L29"][lang])
    first = y
    for p, what, lid in OUTSIDE:
        y = payer(p, what, lid, y)
    rh = f.need("research", 210)
    ry = first + 40
    f.place("research", 830, ry, 210, rh)
    for k, (_, what, lid) in enumerate(OUTSIDE):
        f.link(what, "research", st(lid), cv=f.between(what, "research", 0, (k - 1.5) * 16))
    px = DX + 20
    f.link("platform_share", "research", st("L21"), cap=EDGE["L21"][lang],
           cv=cubic((px, mid + 24 + h2 + 2), (px, mid + 24 + h2 + 100), (px, ry - 90), (px, ry - 7)))
    f.cap(DX + 34, (mid + 24 + h2 + ry) / 2 - 24, EDGE["L21"][lang], st("L21"), 146, "start")
    ny = max(ry + rh + 40, y - 12 - max(f.need("ads", 230), f.need("kapusta", 200)))
    f.head(730, ny - 12, L("Not a source of income today", "Сегодня не источник дохода"))
    f.row(("ads", "kapusta"), 730, ny, (246, 190), 10)
    d = f.finish(max(y, f.box["ads"][1] + f.box["ads"][3]) + 14)
    desc = f.text

    p = make(True)
    money_nodes(p)
    tabs(p)
    M, y = 16, p.y + 12

    def group(rows, y, pw=142):
        for a, what, lid in rows:
            ww = 432 - pw - 34
            h = max(p.need(what, ww), p.need(a, pw))
            ah = p.need(a, pw)
            p.place(a, M + 8, y + (h - ah) / 2, pw, ah)
            p.place(what, M + 8 + pw + 34, y, ww, h)
            p.link(a, what, st(lid))
            y += h + 8
        return y

    p.head(M + 8, y + 10, L("Sales", "Продажи"))
    y0 = y - 10
    y = group(SALES, y + 22)
    p.panel(M, y0, 448, y - y0 + 4)
    p.line(poly((240, y + 6), (240, y + 34)), mw.arc_stage([x[2] for x in SALES]))
    y = p.place("payment", M + 60, y + 42, 328) + 40
    wy = y
    p.row(("author_share", "platform_share"), M, y, 218, 12, {"platform_share": GOLD})
    y = wy + p.box["author_share"][3]
    p.link("payment", "author_share", st("L19"))
    p.link("payment", "platform_share", st("L20"))
    p.place("research", 246, y + 92, 218)
    p.link("platform_share", "research", st("L21"))
    p.cap(338, y + 28, EDGE["L21"][lang], st("L21"), 180, "end")
    ry = y + 92 + p.box["research"][3]
    y = ry + 86
    y0 = y
    for x, lid in ((258, "L28"), (376, "L30")):
        p.line(poly((x, y0 - 2), (x, ry + 7)), st(lid))
        p.stage(x + 12, ry + 48, st(lid))
    p.head(M + 8, y + 24, L("Money from outside, for research", "Деньги извне, на исследования"))
    y = group(OUTSIDE, y + 36)
    p.panel(M, y0, 448, y - y0 + 4)
    y += 36
    p.head(M, y, L("Money to launch goods", "Деньги на запуск товаров"))
    p.nodes["goods"] = {"t": mw.name("shop", lang), "b": [], "a": [], "s": st("shop"), "i": []}
    y = group((("backers", "crowdfunding", "L29"),), y + 12)
    y = p.place("goods", M + 180, y + 28, 260)
    p.link("crowdfunding", "goods", st("L29"))
    y += 34
    p.head(M, y, L("Not a source of income today", "Сегодня не источник дохода"))
    y = p.row(("ads", "kapusta"), M, y + 12, 218, 12)
    return d, p.finish(y + 20, desc)


# --- 11 cross-promotion --------------------------------------------------------------------------------------
def cross_promo(lang):
    def make(phone):
        en = lang == "en"
        f = Cur(lang, "Cross-promotion: how a banner leads to a sale" if en else "Кросс-промо: как баннер приводит к продаже",
                "One project shows a banner of another; the payment is common." if en else "Один проект показывает баннер другого, а оплата общая.",
                "The path from a banner to a sale, and the path of the tag that has to prove where the sale came from." if en
                else "Путь от баннера до продажи и путь метки, которая должна показать, откуда пришла продажа.", phone)
        L = f.L
        f.node("content", L("Content with a banner", "Материал с баннером"),
               [L("ASRP.media articles; banner places on the school, journal and ASRP.art sites", "статьи ASRP.media; места для баннеров на сайтах школы, журнала и ASRP.art")], (), "on")
        f.node("course", L("School course", "Курс школы"), [course_range(lang), evidence("price", lang)], (), st("school"))
        f.node("goods", mw.name("shop", lang), [L("DAAT crystal ", "кристалл DAAT ") + price(3500, lang), evidence("price", lang)], (), st("shop"))
        f.jnode("payment", [L("through asrp.tech", "через asrp.tech")])
        f.jnode("author_share", [])
        f.jnode("platform_share", [])
        f.node("share", L("The media's share of the sale", "Доля СМИ от продажи"), [L("the size of the share is not recorded yet", "размер доли пока не записан")], (), st("L24"))
        f.node("tag1", L("Tag in the banner link", "Метка в ссылке баннера"), [L("a UTM tag added automatically", "UTM-метка ставится сама")], (), "dev")
        f.node("tag2", L("Tag saved at sign-up", "Метка при регистрации"), [L("the account remembers its source", "аккаунт помнит источник")], (), "on")
        f.node("tag3", L("Tag carried into the order", "Метка в заказе"), [L("ties the sale to the banner", "связывает продажу с баннером")], (), "dev")
        f.node("a1", L("Article on lucid dreams", "Статья об осознанных снах"))
        f.node("b1", L("Lucid Dreams course", "Курс «Осознанные сновидения»"), [price(3740, lang)])
        f.node("a2", L("Breathing Practices course", "Курс «Дыхательные практики»"))
        f.node("b2", "Inspira-X", [L("campaign planned for 13 April 2027", "кампания намечена на 13 апреля 2027")])
        f.node("a3", L("Artifacts course", "Курс «Артефакты»"))
        f.node("b3", L("DAAT crystal", "Кристалл DAAT"), [L("campaign planned for 12 January 2027", "кампания намечена на 12 января 2027")])
        return f

    f = make(False)
    L = f.L
    pair = L("a banner that could be shown", "возможный баннер")
    H1, H2, H3 = (L("From a banner to a sale", "От баннера до продажи"), L("What lets the media earn its share", "Что позволит СМИ получать долю"),
                  L("Possible pairs", "Возможные пары"))
    last = L("A pair shares a subject; it does not confirm an effect of the product. Outside advertising and partner programmes: no revenue on record.",
             "Пару связывает тема; она не подтверждает действие товара. Внешняя реклама и партнёрские программы: дохода в записях нет.")
    y = f.y + 14
    f.head(24, y, H1)
    y += 14
    hc, hg = f.need("course", 250), f.need("goods", 250)
    f.place("course", 400, y, 250, hc)
    bottom = f.place("goods", 400, y + hc + 22, 250, hg)
    mid = (y + bottom) / 2
    f.place("content", 24, mid - f.need("content", 250) / 2, 250)
    f.place("payment", 760, mid - f.need("payment", 170) / 2, 170)
    f.place("author_share", 1000, mid - f.need("author_share", 176) - 11, 176)
    f.place("platform_share", 1000, mid + 11, 176, None, GOLD)
    f.link("content", "course", "on", "attention", L("banner", "баннер"), f.between("content", "course", -14))
    f.link("content", "goods", st("L10"), "attention", L("banner to a goods page", "баннер на страницу товара"), f.between("content", "goods", 14))
    f.link("course", "payment", st("L14"), cap=EDGE["L14"][lang], cv=f.between("course", "payment", 0, -14))
    f.link("goods", "payment", st("L15"), cap=EDGE["L15"][lang], cv=f.between("goods", "payment", 0, 14))
    f.link("payment", "author_share", st("L19"), cv=f.between("payment", "author_share", -12))
    f.link("payment", "platform_share", st("L20"), cv=f.between("payment", "platform_share", 12))
    y = bottom + 46
    f.head(24, y, H2)
    y = f.row(("tag1", "tag2", "tag3", "share"), 24, y + 14, 240, 64)
    for a, b in (("tag1", "tag2"), ("tag2", "tag3"), ("tag3", "share")):
        f.link(a, b, "dev", "attention" if a == "tag1" else "money")
    y += 40
    f.head(24, y, H3)
    y += 14
    h = max(f.need(i, w) for i, w in (("a1", 166), ("a2", 166), ("a3", 166), ("b1", 166), ("b2", 166), ("b3", 166)))
    for k in (1, 2, 3):
        x = 24 + (k - 1) * 398
        f.place("a%d" % k, x, y, 166, h)
        f.place("b%d" % k, x + 200, y, 166, h)
        f.link("a%d" % k, "b%d" % k, "plan", "attention", pair)
    f.note(last, y + h + 32, MUTED)
    d = f.finish(f.y)
    desc = f.text

    p = make(True)
    y = p.y + 12
    p.head(16, y, H1)
    y = p.place("content", 16, y + 12, 448) + 44
    p.row(("course", "goods"), 16, y, 218, 12)
    y += p.box["course"][3]
    p.link("content", "course", "on", "attention")
    p.link("content", "goods", st("L10"), "attention")
    p.t(252, p.box["course"][1] - 18, L("banner", "баннер"), FS_SMALL, MUTED, "middle")
    p.place("payment", 90, y + 40, 300)
    p.link("course", "payment", st("L14"))
    p.link("goods", "payment", st("L15"))
    y += 40 + p.box["payment"][3] + 40
    p.row(("author_share", "platform_share"), 16, y, 218, 12, {"platform_share": GOLD})
    p.link("payment", "author_share", st("L19"))
    p.link("payment", "platform_share", st("L20"))
    y += p.box["author_share"][3] + 36
    p.head(16, y, H2)
    y = p.chain(("tag1", "tag2", "tag3", "share"), y + 12, [("dev", "attention", ""), ("dev", "money", ""), ("dev", "money", "")]) + 36
    p.head(16, y, H3)
    y += 12
    for k in (1, 2, 3):
        a, b = "a%d" % k, "b%d" % k
        y = p.row((a, b), 16, y, 206, 36) + 10
        p.link(a, b, "plan", "attention")
    p.note(last, y + 20, MUTED)
    return d, p.finish(p.y, desc)


# --- ecosystem flow: what each part hands to the next ---------------------------------------------------------
def ecosystem_flow(lang):
    def make(phone):
        en = lang == "en"
        f = Cur(lang, "How the parts of ASRP feed each other" if en else "Как части ASRP питают друг друга",
                "What each part contains and what it hands to the next one." if en else "Что входит в каждую часть и что она передаёт следующей.",
                "Four parts in a circle: research, publications and audience, points of sale, ecosystem payment. Outside inflows feed research; "
                "AION, the agents and the knowledge layer support every part." if en else
                "Четыре части по кругу: исследования, публикации и аудитория, точки продажи, общая оплата. Внешние притоки питают исследования; "
                "AION, агенты и слой знаний помогают каждой части.", phone, bank=True)
        L = f.L

        def amt(lid):
            vals, more = amount_rows(lid, lang)
            return " + ".join(vals) + ", " + more[-1]
        f.node("inflow", mw.RING["inflow"][lang], items=[
            f.item("contracts", amt("L28")), f.item("patrons", amt("L27")), f.item("grants"), f.item("b2b")])
        f.node("research", mw.name("research", lang), items=[
            ("on", L("Studies", "Реестр исследований"), mw.fact("research", lang)),
            (None, L("Patent applications", "Патентные заявки"), L("7 in 6 families, filed by individuals, none granted", "7 в 6 семействах, поданы физическими лицами, ни одна не выдана"))])
        f.node("audience", L("Publications and audience", "Публикации и аудитория"), items=[f.item(i) for i in ("journal", "media", "social", "press", "geo", "bot")])
        f.node("sale", mw.RING["sale"][lang], items=[f.item(i, "" if i in ("reading", "art", "donate") else None) for i in ("school", "donate", "reading", "art")]
               + [f.item("shop", L("DAAT crystal ", "кристалл DAAT ") + price(3500, lang) + L("; launches during 2027, by crowdfunding first", "; запуски в течение 2027, сначала через краудфандинг"))])
        f.node("payment", mw.name("payment", lang), items=[f.item("author_share"), f.item("platform_share")])
        f.jnode("aion")
        f.jnode("agents")
        f.jnode("knowledge")
        f.tab_note = L("The number of a contour of figure 21 that this line belongs to.", "Номер контура с рисунка 21, к которому относится эта линия.")
        return f

    f = make(False)
    L = f.L
    pays = L("pays in one place", "платит в одном месте")
    pay_stage = mw.arc_stage(mw.ARCS[2])
    base_t, base_s = mw.UI[lang]["bridge"], L("not sold, but supports every part", "не продаются, но помогают каждой части")
    X1, W1, X2, W2, X3, W3 = 24, 270, 400, 290, 860, 316
    y = f.y + 12
    ha = f.need("audience", W3)
    f.place("audience", X3, y, W3)
    hr = f.need("research", W2)
    f.place("research", X2, y + 40, W2, hr)
    f.place("inflow", X1, y, W1)
    y2 = y + ha + 86
    hs = f.need("sale", W3)
    f.place("sale", X3, y2, W3)
    hp = f.need("payment", W2)
    f.place("payment", X2, y2 + hs - hp, W2, hp)
    ra, rs, rr = f.box["audience"], f.box["sale"], f.box["research"]
    ym = rr[1] + 46
    f.link("research", "audience", st("L01"), "attention", EDGE["L01"][lang], poly((X2 + W2 + 2, ym), (X3 - 7, ym)))
    f.cap((X2 + W2 + X3) / 2, ym + 32, EDGE["L01"][lang], st("L01"), 150)
    f.link_tab(EDGE["L01"][lang], (2,), X2 + W2 + 16, ym)
    f.link("audience", "sale", st("L03"), "attention", EDGE["L03"][lang], poly((X3 + 40, y + ha + 2), (X3 + 40, y2 - 7)))
    f.cap(X3 + 84, y + ha + 36, EDGE["L03"][lang], st("L03"), 230, "start")
    f.link_tab(EDGE["L03"][lang], (3, 7), X3 + 12, y + ha + 30)
    py = f.box["payment"][1] + hp / 2
    f.link("sale", "payment", pay_stage, "money", pays, poly((X3 - 2, py), (X2 + W2 + 7, py)))
    f.cap_above((X2 + W2 + X3) / 2, py - 20, pays, pay_stage, 160)
    f.link_tab(pays, (4, 6), X3 - 14, py, "end")
    pt = f.box["payment"][1]
    f.link("payment", "research", st("L21"), "money", EDGE["L21"][lang], poly((X2 + 50, pt - 2), (X2 + 50, rr[1] + hr + 7)))
    f.cap(X2 + 34, (pt + rr[1] + hr) / 2 - 12, EDGE["L21"][lang], st("L21"), 190, "end")
    # research becomes a course and a product: two curves down into the points of sale
    for lid, dx, ey in (("L23", 18, rs[1] + 60), ("L22", -28, rs[1] + 156)):
        x0 = X2 + W2 - 36 + dx
        f.link("research", "sale", st(lid), "attention", EDGE[lid][lang],
               cubic((x0, rr[1] + hr + 2), (x0, ey - 10), (X3 - 90, ey), (X3 - 7, ey)))
    f.cap(X2 + W2 + 4, rr[1] + hr + 26, EDGE["L23"][lang], st("L23"), 140, "start")
    f.cap(X2 + 66, rr[1] + hr + 40, EDGE["L22"][lang], st("L22"), 136, "start")
    f.link_tab(EDGE["L23"][lang], (5,), X2 + W2 - 31, rr[1] + hr + 24)
    f.link_tab(EDGE["L22"][lang], (1,), X2 + W2 - 77, rr[1] + hr + 24)
    ib = f.box["inflow"]
    iy = rr[1] + hr / 2
    f.link("inflow", "research", st("L28"), "money", L("contracts and gifts", "договоры и дары"), poly((X1 + W1 + 2, iy - 26), (X2 - 7, iy - 26)))
    f.link("inflow", "research", st("L30"), "money", L("grants, company and state contracts", "гранты, договоры с компаниями и государством"), poly((X1 + W1 + 2, iy + 26), (X2 - 7, iy + 26)))
    f.link_tab(mw.name("grants", lang), (8,), X1 + W1 + 16, iy + 26)
    y = max(y2 + hs, ib[1] + ib[3]) + 32
    top = y
    f.t(40, y + 28, base_t, FS_KICKER, INK, "start", 700)
    f.t(40 + text_width(base_t, FS_KICKER, True) + 14, y + 28, base_s, FS_SMALL, MUTED)
    y = f.row(("aion", "agents", "knowledge"), 40, y + 44, 250, 185)
    f.panel(24, top, 1152, y - top + 16)
    f.link("aion", "agents", st("L35"), "attention", EDGE["L35"][lang])
    f.link("knowledge", "agents", st("L37"), "attention", EDGE["L37"][lang])
    by = f.box["aion"][1] + f.box["aion"][3] / 2 - 14
    f.cap_above(40 + 250 + 92, by, EDGE["L35"][lang], None, 170)
    f.cap_above(40 + 685 + 92, by, EDGE["L37"][lang], None, 170)
    f.links.append(("agents", "audience", st("L34"), EDGE["L34"][lang]))
    f.links.append(("knowledge", "audience", st("L36"), EDGE["L36"][lang]))
    d = f.finish(y + 38)
    desc = f.text

    p = make(True)
    y = p.place("inflow", 16, p.y + 8, 448)
    for x, lid in ((76, "L28"), (280, "L30")):
        p.line(poly((x, y + 2), (x, y + 36)), st(lid))
        p.stage(x + 16, y + 24, st(lid))
    p.link_tab(mw.name("grants", lang), (8,), 280 + 16 + text_width(stage_word(st("L30"), lang), FS_SMALL, True) + 32, y + 21)
    # the circle, with the planned return on the left margin
    x, w = 48, 416
    y = p.chain(("research", "audience", "sale", "payment"), y + 44,
                [(st("L01"), "attention", EDGE["L01"][lang], (2,)), (st("L03"), "attention", EDGE["L03"][lang], (3, 7)), (pay_stage, "money", pays, (4, 6))], x, w)
    rb, pb = p.box["research"], p.box["payment"]
    a, b = pb[1] + pb[3] / 2, rb[1] + rb[3] / 2
    p.line(poly((x - 2, a), (24, a), (24, b), (x - 7, b)), st("L21"))
    y = p.cap(16, y + 28, EDGE["L21"][lang] + L(": the dotted line on the left", ": точечная линия слева"), st("L21"), 448, "start") + 4
    for lid, n in (("L23", 5), ("L22", 1)):
        y = p.cap(16, y, EDGE[lid][lang], st(lid), 448, "start")
        p.link_tab(EDGE[lid][lang], (n,), 16 + text_width(stage_word(st(lid), lang), FS_SMALL, True) + 32, y - 22)
        y += 8
    top = y
    p.t(28, y + 28, base_t, FS_KICKER, INK, "start", 700)
    y = p.para(28, y + 50, base_s, 424) + 0
    for i, lid in (("aion", "L35"), ("agents", "L34"), ("knowledge", "L36")):
        y = p.place(i, 28, y, 424) + 8
    p.panel(16, top, 448, y - top + 6)
    return d, p.finish(y + 28, desc)


# --- 06 funding stack ----------------------------------------------------------------------------------------
def funding(lang):
    def make(phone):
        en = lang == "en"
        f = Cur(lang, "Funding stack: where the money comes from" if en else "Стек финансирования: откуда приходят деньги",
                "Each source with its stage and with what is known about the amount." if en else "У каждого источника — стадия и то, что известно о сумме.",
                "Seven sources of money and what each is meant for: research, launches of goods or the media." if en else
                "Семь источников денег и то, на что каждый предназначен: исследования, запуск товаров или СМИ.", phone, attention=False, bank=True)
        L = f.L
        for i, lid in (("contracts", "L28"), ("patrons", "L27")):
            vals, more = amount_rows(lid, lang)
            extra = [L("two clients, work delivered in 2025–2026", "два клиента, работы сданы в 2025–2026 годах")] if i == "contracts" else [L("gifts, not revenue", "дары, не выручка")]
            f.node(i, mw.name(i, lang), more + extra, vals, st(lid))
        f.node("platform_share", L("Platform's share of sales", "Доля платформы с продаж"),
               [L("20% of each sale through the ecosystem payment; the return to research is planned", "20 % с каждой продажи через общую оплату; возврат в исследования — план")], (), st("L20"))
        f.jnode("grants")
        f.jnode("b2b", [L("GFS forecasting, licensing; no contract signed", "прогнозы GFS, лицензии; договоров пока нет")])
        f.node("crowdfunding", mw.name("crowdfunding", lang), stage=st("crowdfunding"), body=[
            L("DAAT crystal: 12 January 2027", "кристалл DAAT: 12 января 2027"), L("ASRP.art prints: 2 March 2027", "принты ASRP.art: 2 марта 2027"),
            L("Inspira-X: 13 April 2027", "Inspira-X: 13 апреля 2027"), L("Tarot study cards: June 2027", "учебные карты Таро: июнь 2027"),
            L("embedded kit: September 2027", "набор по встроенным системам: сентябрь 2027")])
        f.node("mediashare", L("The media's share of banner sales", "Доля СМИ от продаж по баннеру"),
               [L("banners run; no advertiser revenue on record", "баннеры работают; дохода от рекламодателей в записях нет")], (), st("L24"))
        f.jnode("research", [L("studies, publications, new products", "исследования, публикации, новые продукты")])
        f.node("goods", L("Launches of goods", "Запуск товаров"), [L("first batches; the shop follows", "первые партии; затем магазин")], (), st("shop"))
        f.jnode("media", [L("interviews and articles", "интервью и статьи")])
        return f

    links = (("contracts", "L28"), ("patrons", "L27"), ("platform_share", "L21"), ("grants", "L30"), ("b2b", "L31"))
    last = ("Co-operation with investors without a share in the company is described for information only: it is not an offer." if lang == "en" else
            "Сотрудничество с инвесторами без доли в компании описано только для информации: это не предложение.")
    f = make(False)
    L = f.L
    H = (L("Sources", "Источники"), L("What the money is meant for", "На что предназначены деньги"))
    y = f.y + 14
    f.head(24, y, H[0])
    f.head(860, y, H[1])
    y += 14
    SW, top = 520, y
    for i, _ in links:
        y = f.place(i, 24, y, SW) + 12
    h = f.need("research", 316)
    f.place("research", 860, (top + y - 12 - h) / 2, 316, h)
    for k, (i, lid) in enumerate(links):
        f.link(i, "research", st(lid), cv=f.between(i, "research", 0, (k - 2) * 15))
    for i, dest, lid in (("crowdfunding", "goods", "L29"), ("mediashare", "media", "L24")):
        y += 14
        h = f.need(i, SW)
        f.place(i, 24, y, SW, h)
        dh = f.need(dest, 316)
        f.place(dest, 860, y + (h - dh) / 2, 316, dh)
        f.link(i, dest, st(lid))
        y += h + 12
    f.note(last, y + 24, MUTED)
    d = f.finish(f.y)
    desc = f.text

    p = make(True)
    y = p.y + 4
    top = y
    p.head(28, y + 24, L("For research", "На исследования"))
    y += 36
    for i, _ in links:
        y = p.place(i, 28, y, 424) + 8
    p.panel(16, top, 448, y - top + 4)
    y += 4
    for x, lid in ((60, "L28"), (280, "L30")):
        p.line(poly((x, y + 2), (x, y + 38)), st(lid))
        p.stage(x + 16, y + 26, st(lid))
    y = p.place("research", 16, y + 46, 448) + 34
    for i, dest, lid in (("crowdfunding", "goods", "L29"), ("mediashare", "media", "L24")):
        y = p.chain((i, dest), y, [(st(lid), "money", "")]) + 34
    p.note(last, y - 4, MUTED)
    return d, p.finish(p.y, desc)


# --- 01 taxonomy ---------------------------------------------------------------------------------------------
def kapusta_item(L):
    return ("built", L("Kapusta", "«Капуста»"), L("internal user balance, no token", "внутренний баланс пользователя, без токена"))


def clusters(lang):
    """(id, title, stage of the link to ASRP ID or None, items) of the taxonomy."""
    L = lambda en, ru: en if lang == "en" else ru  # noqa: E731
    I = lambda i, fact=None, s=None: (s or st(i), mw.name(i, lang), mw.fact(i, lang) if fact is None else fact)  # noqa: E731, E741
    gms = {n["id"]: n for n in mw.LINES["frontier"]["nodes"]}       # members of GMS: names, facts and stages of the GMS map
    G = lambda i, fact=None: (gms[i]["stage"], gms[i][lang], gms[i]["fact_" + lang] if fact is None else fact)  # noqa: E731
    M = lambda k: (lambda c: (c["stage"], c[lang], c["fact_" + lang].split(";")[0]))(mw.LINES["frontier"]["more"]["cells"][k])  # noqa: E731
    return (
        ("edu", L("Education", "Образование"), "on", [
            I("school"), I("bot", L("leads readers to a course", "ведёт читателя на курс")),
            ("dev", L("UAP reverse engineering course", "Курс «Реверс-инжиниринг UAP»"), L("not on sale yet", "пока не в продаже")),
            ("on", L("Accreditation and diploma", "Аккредитация и диплом"), L("after every course, the gate to a role (owner-stated, not verified); serial number planned",
                                                                             "после каждого курса, вход в роль (со слов владельца, не проверено); серийный номер в планах")),
            I("operator")]),
        ("sci", L("Science and media", "Наука и СМИ"), "on", [
            I("journal"), I("media"), I("reading"), I("social", L("YouTube, TikTok and other channels", "YouTube, TikTok и другие каналы")), I("press")]),
        ("art", L("Art, goods, support", "Искусство, товары, поддержка"), "built", [
            I("art"), I("donate"),
            ("dev", L("DAAT crystal", "Кристалл DAAT"), L("numbered product, ", "нумерованный товар, ") + price(3500, lang) + L("; campaign planned for 12 January 2027", "; кампания намечена на 12 января 2027")),
            ("dev", "Inspira-X", L("breathing trainer, working unit; campaign planned for 13 April 2027", "дыхательный тренажёр, рабочий образец; кампания намечена на 13 апреля 2027")),
            ("dev", L("Shop", "Магазин"), L("follows the crowdfunding launches", "откроется после краудфандинговых запусков"))]),
        ("gfs", L("Global Mental System (GMS)", "Global Mental System (GMS)"), "plan", [
            ("built", L("GFS: plans, API keys, subscriptions", "GFS: тарифы, ключи API, подписки"), L("GFS is a subproject of GMS", "GFS — подпроект GMS")),
            ("dev", L("GFS: billing and the flow of forecasts", "GFS: выставление счетов и поток прогнозов"), L("no accuracy is claimed", "точность не заявлена")),
            ("plan", L("GFS: connection to ASRP ID", "GFS: подключение к ASRP ID"), L("not connected yet", "пока не подключено")),
            G("database"), G("exchange"), G("dance"), M(0), M(1), M(2)]),
        ("res", mw.name("research", lang), None, [
            ("on", L("Studies", "Реестр исследований"), mw.fact("research", lang)),
            (None, L("Patent applications", "Патентные заявки"), L("7 in 6 families, filed by individuals, none granted", "7 в 6 семействах, поданы физическими лицами, ни одна не выдана")),
            G("uap", L("11 tracks, open; stands outside GMS", "11 направлений, открытое; стоит вне GMS")),
            ("dev", "ASRP EcoMonitor", L("monitoring of nature; a demo works in the browser", "наблюдение за природой; демоверсия работает в браузере"))]),
        ("base", mw.UI[lang]["bridge"], None, [I("aion"), I("agents"), I("knowledge")]),
    )


def taxonomy(lang):
    def make(phone):
        en = lang == "en"
        f = Cur(lang, "What ASRP consists of" if en else "Из чего состоит ASRP",
                "What is ASRP made of? Parts of the ecosystem by subject; every item has its own stage." if en else "Из каких частей состоит ASRP? Части экосистемы по темам; у каждого элемента своя стадия.",
                "One account (ASRP ID) and one payment on top; three clusters are connected to them, the Global Mental System with GFS is not yet; "
                "research and operations stand beside them." if en else
                "Сверху один аккаунт (ASRP ID) и одна оплата; к ним подключены три кластера, Global Mental System с GFS пока нет; "
                "исследования и управление стоят рядом.", phone, pays=False)
        L = f.L
        f.node("core", L("Backbone: asrp.tech", "Хребет: asrp.tech"), items=[f.item("asrp_id"), f.item("payment"), kapusta_item(L)])
        for i, title, _, items in clusters(lang):
            f.node(i, title, items=items)
        return f

    sign = "one account" if lang == "en" else "один аккаунт"

    def band(f, i, x, y, w, name_w, cols):
        """Cluster as a band: title on the left, items in columns. Returns the bottom."""
        n = f.nodes[i]
        cw = (w - name_w - 24) / cols
        cells = [f.item_h(nm, d, cw - 16) for _, nm, d in n["i"]]
        hs = [max(cells[r:r + cols]) for r in range(0, len(cells), cols)]
        h = max(sum(hs) + 22, 20 * len(wrap(n["t"], FS_KICKER, name_w - 24, True)) + 26)
        f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s'/>" % (f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL, LINE))
        ty = y + 27
        for ln in wrap(n["t"], FS_KICKER, name_w - 24, True):
            f.t(x + 16, ty, ln, FS_KICKER, INK, "start", 700)
            ty += 22
        for k, it in enumerate(n["i"]):
            f.draw_item(x + name_w + (k % cols) * cw, y + 27 + sum(hs[:k // cols]), cw - 16, *it)
        f.box[i] = (x, y, w, h)
        return y + h

    f = make(False)
    y = band(f, "core", 24, f.y + 8, 1152, 210, 3)
    core = y
    y += 26
    ends = []
    for i, _, s, _ in clusters(lang):
        y0 = y
        y = band(f, i, 84 if s else 24, y, 1092 if s else 1152, 210 - (60 if s else 0) + (10 if s else 0), 3) + 14
        if s:
            ends.append((i, s, y0 + 32))
    for i, s, ey in reversed(ends):
        x = {"on": 64, "built": 50, "plan": 36}[s]
        f.link("core", i, s, "attention", sign if s != "plan" else "", poly((x, core + 2), (x, ey), (77, ey)))
    d = f.finish(y + 6)
    desc = f.text

    p = make(True)
    y = p.place("core", 16, p.y + 4, 448)
    core = y
    y += 26
    ends = []
    for i, _, s, _ in clusters(lang):
        y0 = y
        y = p.place(i, 56 if s else 16, y, 408 if s else 448) + 12
        if s:
            ends.append((i, s, y0 + 24))
    for i, s, ey in reversed(ends):
        x = {"on": 42, "built": 31, "plan": 20}[s]
        p.line(poly((x, core + 2), (x, ey), (49, ey)), s, "attention")
    return d, p.finish(y + 6, desc)


# --- maturity map ----------------------------------------------------------------------------------------------
def maturity(lang):
    def make(phone):
        en = lang == "en"
        f = Cur(lang, "How far each part is built" if en else "Насколько построена каждая часть",
                "The same ecosystem sorted by stage, from what runs to what is planned." if en else "Та же экосистема по стадиям: от того, что работает, до планов.",
                "Four columns, one per stage." if en else "Четыре колонки, по одной на стадию.", phone, attention=False, pays=False)
        L = f.L

        def J(i, fact=""):
            return (None, mw.name(i, lang), fact)
        col = {
            "on": [J("asrp_id", mw.fact("asrp_id", lang)), J("school", L("14 courses on sale", "14 курсов в продаже")), J("journal"), J("media"), J("bot"), J("social"), J("donate"),
                   (None, L("Banners on articles", "Баннеры на статьях"), ""), (None, L("Authors' personal-key servers", "Серверы авторов с личным ключом"), L("journal, media, school, art", "журнал, СМИ, школа, арт")),
                   J("agents", mw.fact("agents", lang)), J("knowledge", L("memory and open hubs", "память и открытые хабы"))],
            "built": [J("payment", L("80% to the author or seller, 20% to the platform", "80 % автору или продавцу, 20 % платформе")), J("reading", mw.fact("reading", lang)),
                      J("art", mw.fact("art", lang)),
                      (None, L("GFS plans, API keys, subscriptions", "Тарифы, ключи API и подписки GFS"), "")],
            "dev": [J("shop", L("delivery, stock and returns inside the ecosystem payment", "доставка, склад и возвраты внутри общей оплаты")), (None, L("Course programmes", "Программы курсов"), L("the programmes of 10 courses on sale are being written", "программы 10 курсов в продаже ещё пишутся")),
                    (None, L("UAP reverse engineering course", "Курс «Реверс-инжиниринг UAP»"), ""), (None, L("The media's share of banner sales", "Доля СМИ от продаж по баннеру"), ""),
                    (None, L("GFS billing and forecasts", "Счета и прогнозы GFS"), L("no accuracy is claimed", "точность не заявлена")),
                    (None, L("Kapusta for subscriptions", "Оплата подписок «Капустой»"), L("an internal balance, no token", "внутренний баланс, без токена")),
                    (None, L("Research tariff of the school", "Исследовательский тариф школы"), L("a discount for consent to use anonymised data", "скидка за согласие на использование обезличенных данных")),
                    (None, "ASRP EcoMonitor", L("environmental monitoring; a demo works in the browser", "экологический мониторинг; демоверсия работает в браузере")), J("aion", L("internal prototype", "внутренний прототип"))],
            "plan": [(None, L("DAAT crystal campaign", "Кампания кристалла DAAT"), L("12 January 2027", "12 января 2027")), (None, L("ASRP.art prints campaign", "Кампания принтов ASRP.art"), L("2 March 2027", "2 марта 2027")),
                     (None, L("Inspira-X campaign", "Кампания Inspira-X"), L("13 April 2027", "13 апреля 2027")), (None, L("Tarot study cards", "Учебные карты Таро"), L("June 2027", "июнь 2027")),
                     (None, L("Embedded kit with book", "Набор по встроенным системам с книгой"), L("September 2027", "сентябрь 2027")),
                     J("operator", L("serial numbers on school diplomas come first", "сначала нужны номера дипломов школы")), (None, L("Automatic payouts to authors", "Автоматические выплаты авторам"), ""),
                     (None, L("Platform's share into research", "Доля платформы в исследования"), ""),
                     (None, L("Global Mental System", "Global Mental System"), L("the GMS database with authors' rights, ASRP.exchange, ASRP.dance, ASRP.drift, ASRP.fashion, Body Food System",
                                                                              "база GMS с правами авторов, ASRP.exchange, ASRP.dance, ASRP.drift, ASRP.fashion, Body Food System"))],
        }
        for s in STAGES:
            f.node(s, stage_word(s, lang).capitalize(), items=col[s])
        return f

    def column(f, s, x, y, w, h):
        n = f.nodes[s]
        dash = {"dev": " stroke-dasharray='10 6'", "plan": " stroke-dasharray='2 4'"}.get(s, "")
        f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='1.4'%s/>"
                     % (f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL, mw.COLOR[s], dash))
        f.glyph(x + 20, y + 24, s)
        f.t(x + 34, y + 30, n["t"], FS_KICKER, mw.COLOR[s], "start", 700)
        f.stripes.append((x + 14, y + 48, w - 28, s))
        ty = y + 76
        for _, nm, d in n["i"]:
            for ln in wrap(nm, FS_SMALL, w - 28, True):
                f.t(x + 14, ty, ln, FS_SMALL, INK, "start", 700)
                ty += 20
            for ln in wrap(d, FS_SMALL, w - 28) if d else ():
                f.t(x + 14, ty, ln, FS_SMALL, MUTED)
                ty += 20
            ty += 7

    def col_h(f, s, w):
        return 72 + sum(20 * (len(wrap(nm, FS_SMALL, w - 28, True)) + (len(wrap(d, FS_SMALL, w - 28)) if d else 0)) + 7 for _, nm, d in f.nodes[s]["i"])

    def stripes(f):
        """The line sample under each heading is drawn over the panel, so it goes to the top layer with its dots."""
        n0 = len(f.lines)
        for x, y, w, s in f.stripes:
            f.line(poly((x, y), (x + w, y)), s, "attention", head=0)
        f.top += f.lines[n0:]
        del f.lines[n0:]

    f = make(False)
    f.stripes, f.samples = [], False
    y, w = f.y + 6, 276
    h = max(col_h(f, s, w) for s in STAGES)
    for k, s in enumerate(STAGES):
        column(f, s, 24 + k * 292, y, w, h)
    y += h
    stripes(f)
    f.dots_last = True
    d = f.finish(y + 18)
    desc = f.text
    p = make(True)
    p.stripes, p.samples = [], False
    y = p.y + 2
    for s in STAGES:
        h = col_h(p, s, 448)
        column(p, s, 16, y, 448, h)
        y += h + 12
    stripes(p)
    p.dots_last = True
    return d, p.finish(y + 6, desc)


# --- 07 frequency ladder ---------------------------------------------------------------------------------------
def ladder(lang):
    def make(phone):
        en = lang == "en"
        f = Cur(lang, "Frequency ladder: from a study to a course" if en else "Частотная лестница: от исследования к курсу",
                "The same research told for a wider audience, then the way to a course." if en else "Одно и то же исследование для всё более широкой аудитории, затем путь к курсу.",
                "A ladder of four steps and the reader's way from the media to a course." if en else "Лестница из четырёх ступеней и путь читателя от СМИ к курсу.", phone, pays=False)
        L = f.L
        f.node("research", L("1. Study", "1. Исследование"), [L("for researchers", "для исследователей"), mw.fact("research", lang)], (), st("research"))
        f.node("journal", L("2. Journal article", "2. Статья в журнале"), [L("ASRP.science, for specialists", "ASRP.science, для специалистов"), mw.fact("journal", lang)], (), st("journal"))
        f.node("media", L("3. Article or interview", "3. Статья или интервью"), [L("ASRP.media, for any reader", "ASRP.media, для любого читателя"), L("29 documents in the catalogue", "29 документов в каталоге")], (), st("media"))
        f.node("social", L("4. Post or video", "4. Пост или видео"), [L("for those who scroll a feed", "для тех, кто листает ленту"),
               L("followers on 30 June 2026, stated by the project:", "подписчики на 30 июня 2026, со слов проекта:"), L("YouTube 447, TikTok 6,014", "YouTube 447, TikTok 6 014")], (), st("social"))
        f.node("bot", mw.name("bot", lang), [L("free entry to the school", "бесплатный вход в школу")], (), st("bot"))
        f.jnode("school")
        return f

    links = (("research", "journal", "L01"), ("journal", "media", "L02"), ("social", "media", "L04"), ("media", "bot", "L07"), ("bot", "school", "L08"))
    f = make(False)
    L = f.L
    last = L("The numbers are what is on record, not targets of reach. The first task is the planned link: none of the three journal articles has been retold by the media yet.",
             "Числа — то, что есть в записях, а не цели по охвату. Первая задача — запланированная связь: ни одну из трёх статей журнала СМИ пока не пересказало.")
    ids, W = ("research", "journal", "media", "social"), 258
    top = f.y + 10
    hs = [f.need(i, W) for i in ids]
    step = 74
    base = top + 3 * step
    xs = [24 + k * 298 for k in range(4)]
    for k, i in enumerate(ids):
        f.place(i, xs[k], base - k * step, W, max(hs[:3]) if k < 3 else hs[3])
    for a, b, lid in links[:3]:
        A, B = f.box[a], f.box[b]
        if a == "social":   # posts lead back down to the article
            cv = poly((A[0] - 2, A[1] + A[3] - 24), (B[0] + B[2] + 7, A[1] + A[3] - 24))
        else:
            x = A[0] + W - 40
            cv = cubic((x, A[1] - 2), (x, A[1] - 40), (B[0] - 50, B[1] + 28), (B[0] - 7, B[1] + 28))
        f.link(a, b, st(lid), "attention", EDGE[lid][lang], cv)
    f.cap_above(xs[1] - 70, base - step + 5, EDGE["L01"][lang], st("L01"), 190)
    f.cap_above(xs[2] - 70, base - 2 * step + 5, EDGE["L02"][lang], st("L02"), 190)
    sb, mb = f.box["social"], f.box["media"]
    f.cap(xs[3] + 6, sb[1] + sb[3] + 24, EDGE["L04"][lang], st("L04"), 228, "start")
    y = max(mb[1] + mb[3] + 92, base + max(hs[:3]) + 40)
    h = max(f.need("bot", W), f.need("school", W))
    f.place("bot", xs[2], y, W, h)
    f.place("school", xs[3], y, W, h)
    f.link("media", "bot", st("L07"), "attention", EDGE["L07"][lang], poly((xs[2] + 30, mb[1] + mb[3] + 2), (xs[2] + 30, y - 7)))
    f.cap(xs[2] + 46, (mb[1] + mb[3] + y) / 2 - 8, EDGE["L07"][lang], st("L07"), 240, "start")
    f.link("bot", "school", st("L08"), "attention", EDGE["L08"][lang])
    f.notes.append(glue(last))
    f.para(24, y + 24, last, 540, fill=INK)
    d = f.finish(y + h + 24)
    desc = f.text

    p = make(True)
    y = p.chain(("research", "journal", "media"), p.y + 6, [(st("L01"), "attention", EDGE["L01"][lang]), (st("L02"), "attention", EDGE["L02"][lang])])
    y0 = y
    p.place("social", 16, y0 + 78, 448)
    b = p.box["social"]
    p.line(poly((40, b[1] - 2), (40, y0 + 7)), st("L04"), "attention")
    p.t(64, y0 + 32, EDGE["L04"][lang], FS_SMALL, MUTED)
    p.stage(64, y0 + 52, st("L04"))
    y = b[1] + b[3] + 74
    p.head(16, y - 40, L("From the media to a course", "От СМИ к курсу"))
    p.cap(16, y - 18, EDGE["L07"][lang], None, 300, "start")
    p.stage(464, y - 18, st("L07"), "end")
    y = p.chain(("bot", "school"), y, [(st("L08"), "attention", EDGE["L08"][lang])])
    # the way from step 3 to the bot runs down the right margin, past step 4
    mb, bb = p.box["media"], p.box["bot"]
    p.line(poly((mb[0] + mb[2] + 2, mb[1] + mb[3] / 2), (473, mb[1] + mb[3] / 2), (473, bb[1] + bb[3] / 2), (bb[0] + bb[2] + 7, bb[1] + bb[3] / 2)), st("L07"), "attention")
    p.note(last, y + 28)
    return d, p.finish(p.y, desc)


# --- 09 DAAT crystal: the way of the product -------------------------------------------------------------------
NO_CLAIM = {"en": "No cognitive, therapeutic or health effect is claimed. The crystal is a numbered product; the patent application (not granted) covers the field system and does not name the crystal.",
            "ru": "Когнитивное, лечебное или оздоровительное действие не заявляется. Кристалл — нумерованный товар; патентная заявка (патент не выдан) — на полевую систему, кристалл в ней не назван."}


DONE = {"en": "finished the course", "ru": "окончил курс"}
DISCOUNT = {"en": "the buyer of a crystal gets a discount on the course; its size is not set", "ru": "покупатель кристалла получает скидку на курс; размер не установлен"}


def daat_product(lang):
    def make(phone):
        en = lang == "en"
        f = Cur(lang, "DAAT crystal: from the workshop to the buyer" if en else "Кристалл DAAT: от мастерской до покупателя",
                "How does the crystal reach a buyer, and how does a buyer become the one who checks the next crystals?" if en else "Как кристалл доходит до покупателя и как покупатель становится тем, кто проверяет следующие?",
                "The way of the DAAT crystal as a product (contour 1), with the school course, accreditation as the gate and the planned certified operator beside it." if en else
                "Путь кристалла DAAT как товара (контур 1); рядом курс школы, аккредитация как вход в роль и запланированный сертифицированный оператор.", phone, attention=False, pays=False, bank=True)
        L = f.L
        f.node("crystal", L("DAAT crystal disc", "Диск-кристалл DAAT"), [L("copper sulphate, numbered series of 32", "медный купорос, нумерованная серия из 32"), evidence("price", lang)], [price(3500, lang)], "dev")
        f.jnode("crowdfunding")
        f.node("shop", L("ASRP shop", "Магазин ASRP"), [L("follows the campaign; delivery, stock and returns are being added to the payment", "после кампании; доставка, склад и возвраты добавляются к оплате")], (), st("shop"))
        f.jnode("payment", [mw.name("author_share", lang) + "; " + mw.name("platform_share", lang)])
        f.node("course", L("Extrasensory Perception course", "Курс «Экстрасенсорика»"), [evidence("price", lang), L("one of two courses named for the operator, with Artifacts, USD 3,374; the choice is being decided", "один из двух курсов для оператора; второй — «Артефакты», 3 374 доллара; выбор решается")], [price(3420, lang)], "on")
        f.node("gate", L("Accreditation and diploma", "Аккредитация и диплом"), [L("the school's rule for every course; owner-stated, not verified; serial number planned", "правило школы для каждого курса; со слов владельца, не проверено; серийный номер в планах")], (), "on")
        f.jnode("operator")
        f.node("orders", L("Orders so far", "Заказы на сегодня"), [L("contracts or prepayments for 10 crystals at list price; 3 of the 10 below full price or on prepayment terms; shipment pending", "договоры или предоплаты на 10 кристаллов по прайсу; 3 из 10 ниже полной цены или на условиях предоплаты; отгрузка впереди"),
                                                                     evidence("owner", lang)])
        f.node("dhl", L("Delivery of goods", "Доставка товаров"), [L("with DHL", "через DHL"), evidence("owner", lang)])
        return f

    chain = (("crystal", "crowdfunding", "plan", "money", ""), ("crowdfunding", "shop", st("L29"), "money", ""), ("shop", "payment", st("L15"), "money", ""))
    f = make(False)
    L = f.L
    H = (L("The product", "Товар"), L("The course and the operator", "Курс и оператор"), L("What the owner reports", "Что сообщает владелец"))
    y = f.y + 14
    f.head(24, y, H[0])
    y = f.row(("crystal", "crowdfunding", "shop", "payment"), 24, y + 14, 246, 56)
    for a, b, s, k, c in chain:
        f.link(a, b, s, k, c)
    b = f.box["shop"]
    y2 = y + 156
    f.head(326, y2 - 24, H[1])
    f.row(("course", "gate", "operator"), 24, y2, 246, 56, gate=("gate",))
    f.link("course", "gate", "on", "attention", DONE[lang])
    f.link("gate", "operator", st("L25"), "attention", EDGE["L25"][lang])
    o, c = f.box["operator"], f.box["crystal"]
    f.link("operator", "shop", st("L26"), "attention", EDGE["L26"][lang], poly((b[0] + 40, o[1] - 2), (b[0] + 40, y + 7)))
    f.cap(b[0] + 56, y + 32, EDGE["L26"][lang], st("L26"), 180, "start")
    f.link("crystal", "course", "plan", "attention", DISCOUNT[lang], poly((c[0] + 40, y + 2), (c[0] + 40, y2 - 7)))
    f.cap(c[0] + 56, y + 32, DISCOUNT[lang], "plan", 220, "start")
    y = o[1] + o[3] + 44
    f.head(24, y, H[2])
    y = f.row(("orders", "dhl"), 24, y + 14, [700, 396], 56)
    f.note(NO_CLAIM[lang], y + 34)
    d = f.finish(f.y)
    desc = f.text

    p = make(True)
    y = p.y + 8
    p.head(16, y, H[0])
    y = p.chain(("crystal", "crowdfunding", "shop", "payment"), y + 12, [(s, k, "") for _, _, s, k, _ in chain]) + 34
    p.head(16, y, H[1])
    lines = wrap(glue(DISCOUNT[lang]), FS_SMALL, 388)      # the planned link from the crystal into the course
    g = 20 * len(lines) + 34
    y += 14
    p.line(poly((40, y + 2), (40, y + g - 8)), "plan", "attention")
    for k, ln in enumerate(lines):
        p.t(64, y + 24 + 20 * k, ln, FS_SMALL, MUTED)
    p.stage(64, y + 24 + 20 * len(lines), "plan")
    y += g
    for k, i in enumerate(("course", "gate", "operator")):
        if k:
            s_, cap_ = (("on", DONE[lang]), (st("L25"), EDGE["L25"][lang]))[k - 1]
            p.links.append((("course", "gate", "operator")[k - 1], i, s_, cap_))
            lines = wrap(glue(cap_), FS_SMALL, 388)
            g = 20 * len(lines) + 34 + (16 if i == "gate" else 0)
            p.line(poly((40, y + 2), (40, y + g - 8)), s_, "attention")
            ty = y + 24
            for ln in lines:
                p.t(64, ty, ln, FS_SMALL, MUTED)
                ty += 20
            p.stage(64, ty, s_)
            y += g
        y = p.place(i, 16, y, 448, gate=i == "gate")
    lines = wrap(glue(EDGE["L26"][lang]), FS_SMALL, 388)      # and from the operator back to the shop
    g = 20 * len(lines) + 34
    p.line(poly((40, y + 2), (40, y + g - 8)), st("L26"), "attention")
    for k, ln in enumerate(lines):
        p.t(64, y + 24 + 20 * k, ln, FS_SMALL, MUTED)
    p.stage(64, y + 24 + 20 * len(lines), st("L26"))
    p.nodes["shop_again"] = dict(p.nodes["shop"], b=[], a=[], i=[])
    y = p.place("shop_again", 16, y + g, 448) + 40
    p.head(16, y, H[2])
    y = p.place("orders", 16, y + 12, 448)
    y = p.place("dhl", 16, y + 10, 448)
    p.note(NO_CLAIM[lang], y + 30)
    return d, p.finish(p.y, desc)


# --- 08 DAAT crystal: what the study asks ----------------------------------------------------------------------
def daat_study(lang):
    def make(phone):
        en = lang == "en"
        f = Cur(lang, "DAAT crystal: what is sold and what is studied" if en else "Кристалл DAAT: что продаётся и что изучается",
                "The product and the study are kept apart: a question is not a promise." if en else "Товар и исследование разделены: вопрос — это не обещание.",
                "Two separate parts. The product promises nothing about the mind or health; the study plans measurements and has no published results." if en else
                "Две отдельные части. Товар ничего не обещает о сознании или здоровье; исследование планирует измерения, опубликованных результатов нет.", phone, attention=False, pays=False)
        L = f.L
        f.node("crystal", L("What a buyer gets", "Что получает покупатель"), [L("a crystal disc of copper sulphate with its number in a series of 32", "диск-кристалл из медного купороса со своим номером в серии из 32"),
               evidence("price", lang)], [price(3500, lang)], "dev")
        f.node("promise", L("What is not promised", "Чего не обещают"), [L("no cognitive, therapeutic or health effect", "никакого когнитивного, лечебного или оздоровительного действия")])
        f.node("launch", L("First sale to the public", "Первая открытая продажа"), [L("crowdfunding campaign planned for 12 January 2027", "краудфандинговая кампания намечена на 12 января 2027")], (), "plan")
        f.node("study", L("DAAT crystal study", "Исследование кристалла DAAT"), [L("one of the 14 studies of the Research Hub, not published yet", "одно из 14 исследований Научного хаба, пока не опубликовано")])
        f.node("m1", L("Brain signals", "Сигналы мозга"), [L("EEG", "ЭЭГ")], (), "plan")
        f.node("m2", L("Heart rhythm", "Ритм сердца"), [L("heart-rate variability", "вариабельность ритма")], (), "plan")
        f.node("m3", L("Skin response", "Реакция кожи"), [L("electrodermal sensor", "электрокожный датчик")], (), "plan")
        f.node("m4", L("Breathing", "Дыхание"), [L("Inspira-X belts", "ремни Inspira-X")], (), "plan")
        f.node("q1", L("Does working memory change at all?", "Меняется ли вообще рабочая память?"))
        f.node("q2", L("Does mental noise change?", "Меняется ли ментальный шум?"))
        f.node("q3", L("Does the load a person can handle change?", "Меняется ли посильная человеку нагрузка?"))
        f.node("result", L("Results", "Результаты"), [L("none published; nothing can be concluded yet", "не опубликованы; выводов пока сделать нельзя")])
        return f

    ms, qs = ("m1", "m2", "m3", "m4"), ("q1", "q2", "q3")
    f = make(False)
    L = f.L
    H = (L("The product", "Товар"), L("The study: planned measurements and questions", "Исследование: запланированные измерения и вопросы"))
    cap = (L("measured together", "измеряются вместе"), L("answer after publication", "ответ после публикации"))
    y = f.y + 6
    top = y
    f.t(40, y + 28, H[0], FS_KICKER, INK, "start", 700)
    f.t(380, y + 28, H[1], FS_KICKER, INK, "start", 700)
    y += 46
    yl = f.place("promise", 40, f.place("crystal", 40, y, 270) + 12, 270)
    yl = f.place("launch", 40, yl + 12, 270)
    f.place("study", 380, y, 780)
    y = f.box["study"][1] + f.box["study"][3] + 34
    mh = max(f.need(i, 196) for i in ms)
    for k, i in enumerate(ms):
        f.place(i, 380, y + k * (mh + 10), 196, mh)
    bottom = y + 4 * mh + 30
    mid = (y + bottom) / 2
    qh = max(f.need(i, 210) for i in qs)
    for k, i in enumerate(qs):
        f.place(i, 670, mid + (k - 1) * (qh + 26) - qh / 2, 210, qh)
    rh = f.need("result", 190)
    f.place("result", 970, mid - rh / 2, 190, rh)
    # all four measurements serve all three questions: a common bar between the columns instead of twelve lines
    bar = 624
    f.under.append("<rect x='%s' y='%s' width='6' height='%s' rx='3' fill='%s'/>" % (bar - 3, f1(y + 10), f1(bottom - y - 20), LINE))
    for i in ms:
        bx = f.box[i]
        f.line(poly((578, bx[1] + bx[3] / 2), (bar - 9, bx[1] + bx[3] / 2)), "plan", "attention")
    for k, i in enumerate(qs):
        bx = f.box[i]
        f.line(poly((bar + 5, bx[1] + bx[3] / 2), (663, bx[1] + bx[3] / 2)), "plan", "attention")
        f.link(i, "result", "plan", "attention", cap[1] if k == 0 else "", f.between(i, "result", 0, (k - 1) * 14))
    f.notes.append(L("All four measurements serve all three questions.", "Все четыре измерения отвечают на все три вопроса."))
    y = max(bottom, yl)
    f.panel(24, top, 302, y - top + 16)
    f.panel(364, top, 812, y - top + 16)
    d = f.finish(y + 38)
    desc = f.text

    p = make(True)
    y = p.y
    top = y
    p.t(28, y + 28, H[0], FS_KICKER, INK, "start", 700)
    y = p.place("promise", 28, p.place("crystal", 28, y + 42, 424) + 10, 424)
    y = p.place("launch", 28, y + 10, 424)
    p.panel(16, top, 448, y - top + 12)
    y += 34
    top = y
    y = p.para(28, y + 28, H[1], 424, FS_KICKER, INK, weight=700, lead=22)
    y = p.place("study", 28, y, 424) + 12
    y = p.row(("m1", "m2"), 28, y, 207, 10) + 10
    y = p.row(("m3", "m4"), 28, y, 207, 10)
    p.line(poly((60, y + 2), (60, y + 34)), "plan", "attention")
    p.t(84, y + 24, cap[0], FS_SMALL, MUTED)
    y += 42
    for i in qs:
        y = p.place(i, 28, y, 424) + 8
    p.line(poly((60, y - 6), (60, y + 28)), "plan", "attention")
    p.t(84, y + 18, cap[1], FS_SMALL, MUTED)
    y = p.place("result", 28, y + 36, 424)
    p.panel(16, top, 448, y - top + 12)
    return d, p.finish(y + 34, desc)


# --- output ----------------------------------------------------------------------------------------------------
FIGURES = ((DIAGRAMS + "02-money-flow", money_flow), (DIAGRAMS + "11-cross-promo", cross_promo), (INFO + "ecosystem-flow", ecosystem_flow),
           (DIAGRAMS + "06-funding-stack", funding), (DIAGRAMS + "01-taxonomy", taxonomy), (INFO + "maturity-map", maturity),
           (DIAGRAMS + "07-frequency-ladder", ladder), (DIAGRAMS + "09-daat-loop", daat_product), (DIAGRAMS + "08-cognitive-stack", daat_study))


def figures():
    for stem, fn in FIGURES:
        for lang in ("en", "ru"):
            desktop, phone = fn(lang)
            yield "%s%s.%s.svg" % (stem, SUFFIX, lang), desktop, 1800
            yield "%s%s-mobile.%s.svg" % (stem, SUFFIX, lang), phone, 960


def build():
    rsvg = shutil.which("rsvg-convert") or "/opt/homebrew/bin/rsvg-convert"
    for rel, svg, width in figures():
        p = os.path.join(ROOT, rel)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(svg)
        subprocess.run([rsvg, "-w", str(width), p, "-o", p[:-3] + "png"], check=True)
        print("wrote", rel, len(svg.encode("utf-8")))


def check():
    bad = []
    for rel, svg, _ in figures():
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != svg:
            bad.append("%s is stale: run python3 tools/diagrams_current.py" % rel)
        if not os.path.exists(p[:-3] + "png"):
            bad.append("%spng is missing" % rel[:-3])
    print("\n".join(bad) or "current figures: %d match the data" % (4 * len(FIGURES)))
    return 1 if bad else 0


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        sys.exit(check())
    build()
