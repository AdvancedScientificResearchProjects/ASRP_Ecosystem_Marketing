#!/usr/bin/env python3
"""ASRP money contours and product lines: draws docs/assets/diagrams/20-line-<id>[-mobile].{en,ru}.svg (+ PNG) from docs/data/product_lines.json.

    python3 tools/product_lines.py            write every SVG and its PNG twin
    python3 tools/product_lines.py --check    exit 1 if an SVG differs from the data, a PNG is missing, or
                                              docs/PRODUCT_LINES*.md lacks a step or a link of the data

Same visual language as the money wheel (tools/money_wheel.py, whose line styles, stage words and money format are used):
  * the STAGE of a card or a line sets colour and style: running = solid, built = double, in development = long dash, planned = dots;
  * something travels only along running and built lines, and its shape says what: circle = person, gold coin = money,
    square = item or material, diamond = right or role. The same shape stands still next to every caption;
  * after a sale the two shares take the stage of the sale (never better than "built"), so a sale that is not open yet
    never shows moving money.
A contour (the founder's eight loops, docs/MONEY_ENGINE_TZ.md) is a ring of cards that returns to step 1; in the middle stand
the places where money is taken and what the next round gains. A step with "gate" (accreditation between a student and a
role) has a gold frame. A line is a numbered road (three cards in a row, turning at the end like a snake; one column on the phone), then what
joins or leaves the road, then who pays and who receives. The frontier figure is the map of the Global Mental System:
GMS is the container with its database in the middle; GFS, the school and the loop of a dream stand round it; the UAP study stands outside
and is tied to GFS only by a gold dotted vision link, never with travellers.
Moving parts are invisible in the static frame and hidden under prefers-reduced-motion.
"""
import json
import math
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import money_wheel as mw  # noqa: E402
from money_wheel import COLOR, MOVES, STAGES, STYLE, evidence, f1, money, poly, stage_word  # noqa: E402
from svgkit import (ROOT, BG0, PANEL, PANEL_HI, LINE, INK, MUTED, TEAL, GOLD, RADIUS, svg_open, text,  # noqa: E402
                    text_width, wrap, _TABLES)

DATA = json.load(open(os.path.join(ROOT, "docs", "data", "product_lines.json"), encoding="utf-8"))
OUT = "docs/assets/diagrams/20-line-%s%s.%s.svg"
FS, LEAD, PAD = 16, 21, 13          # 16 units on 1200 stay above 11 px in GitHub's 830 px column
KINDS = ("person", "money", "product", "right")
VISION = mw.VISION_DASH
RANK = {"on": 4, "built": 3, "dev": 2, "plan": 1, "vision": 0}     # "vision" = long-term vision, the fifth stage key

UI = {
    "en": {
        "sides": "What joins the road and where else it leads", "money": "Where the money goes", "step": "step %d",
        "pay": "Ecosystem payment", "unset": "price not set", "from": "from USD %s to %s",
        "legend": mw.UI["en"]["lg_line"], "moves": "What travels",
        "note": "Shapes move only along running and built lines.", "bank": "No amount here is bank-confirmed.",
        "asof": "As of %s.", "road": "A road of %d steps", "map": "A map with the GMS database in the middle",
        "loop": "A closed contour of %d steps", "taken": "Where money is taken", "returns": "Why the next round is stronger",
        "back": "back to step" + mw.NB + "1", "joins": "What joins the contour and where else it leads",
        "gate": "accreditation: the gate to a role", "gate_tab": "gate to a role", "taken_mark": "money is taken here",
        "vision": "long-term vision: no plan and no date", "vision_label": "Long-term vision. Not a product, not a forecast, not an offer.",
        "inside": "everything inside the frame is a part of it", "outside": "outside GMS",
        "stages": "The mark shows how far a thing is built", "dash": "a work or a document: it has no stage",
    },
    "ru": {
        "sides": "Что подходит к дороге и куда ещё она ведёт", "money": "Куда идут деньги", "step": "шаг %d",
        "pay": "Общая оплата экосистемы", "unset": "цена не назначена", "from": "от %s до %s долларов",
        "legend": mw.UI["ru"]["lg_line"], "moves": "Что движется",
        "note": "Фигуры движутся только по линиям «работает» и «построено».", "bank": "Ни одна сумма здесь не подтверждена банком.",
        "asof": "На %s.", "road": "Дорога, шагов: %d", "map": "Карта, в центре которой база GMS",
        "loop": "Замкнутый контур, шагов: %d", "taken": "Где берутся деньги", "returns": "Чем сильнее следующий круг",
        "back": "обратно к шагу" + mw.NB + "1", "joins": "Что подходит к контуру и куда ещё он ведёт",
        "gate": "аккредитация: вход в роль", "gate_tab": "вход в роль", "taken_mark": "здесь берутся деньги",
        "vision": "долгосрочное видение: без плана и даты", "vision_label": "Долгосрочное видение. Не продукт, не прогноз и не предложение.",
        "inside": "всё, что внутри рамки, — его части", "outside": "вне GMS",
        "stages": "Значок показывает, насколько вещь готова", "dash": "работа или документ: стадии нет",
    },
}


def glue(s):
    """The wheel's non-breaking spaces, and no line that begins with a dash."""
    return mw.glue(s).replace(" — ", mw.NB + "— ")


def low(s):
    return s[:1].lower() + s[1:]


def price(a, lang):
    """Amount in words; (text, evidence word or None)."""
    if a.get("unset"):
        return UI[lang]["unset"], None
    if "low" in a:
        lo, hi = (mw.number(a[k], lang) for k in ("low", "high"))
        s = UI[lang]["from"] % (lo, hi)
    else:
        s = money(a["value"], a["currency"], lang)
    return glue(s), evidence(a["evidence"], lang)


def passing(a, b):
    """The unnamed link between two cells of a thread: as far as the less finished end."""
    if "stage" not in a:
        return {"stage": None, "kind": None}      # dated documents: the arrow is only the order in time
    return {"stage": min(a["stage"], b["stage"], key=RANK.get), "kind": "product"}


def share_stage(sale, to):
    return to.get("stage") or min(sale["stage"], "built", key=RANK.get)


def narrow(s):
    """Width in Arial, the narrower font of the stack."""
    return sum(_TABLES[False][0].get(ch, 600) for ch in s) * FS / 1000


def money_text(m, lang):
    """A place where money is taken, with its price if there is one."""
    if "amount" not in m:
        return m[lang]
    p, e = price(m["amount"], lang)
    return m[lang] + (": " if e else ", ") + p + (", " + e if e else "")


# --- the text equivalent ----------------------------------------------------------------------------------
def describe(line, lang):
    ui, w = UI[lang], lambda st: stage_word(st, lang)
    out = []

    def body(n):
        bits = [n["fact_" + lang]] if n["fact_" + lang] else []
        if "amount" in n:
            p, e = price(n["amount"], lang)
            bits.append(p + (", " + e if e else ""))
        return "%s (%s)" % (n[lang], "; ".join(bits + [w(n["stage"])]) if "stage" in n else "; ".join(bits))

    if "steps" in line:
        steps, links = line["steps"], line["links"]
        out.append(ui["loop" if "returns_en" in line else "road"] % len(steps) + ": " + "; ".join(
            "%d. %s%s" % (i + 1, body(s), " → %s (%s)" % (links[i][lang], w(links[i]["stage"])) if i < len(steps) - 1 else "")
            for i, s in enumerate(steps)))
        if line.get("sides"):
            out.append(ui["joins" if "returns_en" in line else "sides"] + ": " + "; ".join(
                "%s %s %s: %s (%s)" % (body(s), "→" if s["dir"] == "in" else "←", ui["step"] % s["step"], s["link"][lang], w(s["link"]["stage"]))
                for s in line["sides"]))
    else:
        nm = {n["id"]: n[lang] for n in line["nodes"]}
        out.append(line["container"][lang])
        out.append(ui["map"] + ": " + "; ".join(body(n) for n in line["nodes"]))
        out.append(("Links" if lang == "en" else "Связи") + ": " + "; ".join(
            "%s → %s: %s (%s)" % (nm[e["from"]], nm[e["to"]], e[lang], w(e["stage"])) for e in line["links"]))
        v = line["vision"]
        out.append("%s GFS ↔ UAP, %s; %s" % (UI[lang]["vision_label"], v["link_" + lang].split(": ")[1], vision_text(v, lang).rstrip(".")))
        out.append(line["idea"][lang].rstrip(".") + ": " + "; ".join(body(c) for c in line["idea"]["cells"]))
    if "container_en" in line:
        out.append(line["container_" + lang])
    if "steps" in line and is_vision(line):
        out.append(UI[lang]["vision_label"].rstrip("."))
    if "returns_en" in line:
        out[0] += " → %s: %s (%s)" % (ui["back"], line["links"][-1][lang], w(line["links"][-1]["stage"]))
        out.append(ui["taken"] + ": " + "; ".join(money_text(m, lang) + " (" + w(m["stage"]) + ")" for m in line["money"]))
        out.append(ui["returns"] + ": " + line["returns_" + lang].rstrip("."))
        out.append(ui["bank"].rstrip("."))
    if line.get("more"):
        out.append(line["more"][lang] + ": " + "; ".join(body(c) for c in line["more"]["cells"]))
    if line.get("thread"):
        out.append(line["thread"][lang].rstrip(".") + ": " + " → ".join(body(c) for c in line["thread"]["cells"]))
    if line.get("sales"):
        rows = []
        for s in line["sales"]:
            p, e = price(s["amount"], lang) if "amount" in s else ("", None)
            rows.append("%s, %s%s (%s) → %s" % (ui["step"] % s["step"], low(s[lang]), ", " + p + (", " + e if e else "") if p else "", w(s["stage"]),
                                                ", ".join("%s (%s)" % (low(t[lang]), w(share_stage(s, t))) for t in s["to"])))
        out.append(ui["money"] + ": " + "; ".join(rows))
        out.append(ui["bank"].rstrip("."))
    out.append(ui["asof"].rstrip(".") % mw.date(lang))
    return glue(". ".join(out) + ".")


# --- drawing ----------------------------------------------------------------------------------------------
class Fig(mw.Fig):
    """The wheel's canvas with 16-unit text and four kinds of travellers."""

    def __init__(self, w, lang):
        super().__init__(w, lang)
        self.used = set()          # kinds of travellers this figure shows: only they stand in its legend

    def t(self, x, y, s, size=FS, fill=INK, anchor="start", weight=400, box=None):
        self.top.append(text(f1(x), f1(y), s, size, fill, anchor, weight, 0, box))

    def para(self, x, y, s, width, size=FS, fill=MUTED, anchor="start", weight=400, lead=LEAD):
        return super().para(x, y, s, width, size, fill, anchor, weight, lead)

    def stage(self, x, y, st, anchor="start"):
        word = stage_word(st, self.lang)
        w = text_width(word, FS, True) + 19
        x -= {"middle": w * 0.47, "end": w}.get(anchor, 0)
        self.glyph(x + 6, y - 5.5, st)
        self.t(x + 19, y, word, FS, COLOR[st], "start", 700)
        return w

    @staticmethod
    def shape(kind, k=1.0):
        """A traveller centred on 0,0."""
        r = 5 * k
        if kind == "money":
            return "<circle r='%s' fill='%s' stroke='%s' stroke-width='1.4'/>" % (f1(r * 1.15), GOLD, BG0)
        if kind == "person":
            return "<circle r='%s' fill='%s' stroke='%s' stroke-width='1.4'/>" % (f1(r * 0.95), INK, BG0)
        s = r * 0.92 if kind == "product" else r * 1.35
        d = "M%s,%s h%s v%s h-%s z" % (f1(-s), f1(-s), f1(2 * s), f1(2 * s), f1(2 * s)) if kind == "product" else \
            "M0,%s L%s,0 L0,%s L%s,0 z" % (f1(-s), f1(s), f1(s), f1(-s))
        return "<path d='%s' fill='%s' stroke='%s' stroke-width='1.4'/>" % (d, INK, BG0)

    def mark(self, x, y, kind, count=True):
        if count:
            self.used.add(kind)
        self.top.append("<g transform='translate(%s,%s)'>%s</g>" % (f1(x), f1(y), self.shape(kind)))

    def link(self, cv, st, kind, both=False):
        if st is None:
            (x0, y0), (x, y) = cv.pts[0], cv.pts[-1]
            dx, dy = (x > x0) - (x < x0), (y > y0) - (y < y0)
            self.lines.append("<path d='%s' fill='none' stroke='%s' stroke-width='1.6'/>" % (cv.d, MUTED))
            self.lines.append("<path d='M%s,%s L%s,%s L%s,%s z' fill='%s'/>" % (
                *(f1(v) for v in (x + 5 * dx, y + 5 * dy, x - 6 * dx + 5 * dy, y - 6 * dy + 5 * dx, x - 6 * dx - 5 * dy, y - 6 * dy - 5 * dx)), MUTED))
            return
        self.line(cv, st, "money", 2.6, 8, both, move=False)
        self.used.add(kind)
        if st in MOVES:
            speed, gap = (46, 74) if st == "on" else (26, 110)
            n, dur = max(1, round(cv.length / gap)), max(2.0, cv.length / speed)
            for i in range(n):
                self.dots.append("<g>%s<animateMotion dur='%.1fs' begin='-%.2fs' repeatCount='indefinite' path='%s'/></g>"
                                 % (self.shape(kind, 1.1), dur, dur * i / n, cv.d))

    def caption(self, x, y, s, st, kind, width, anchor="start"):
        """Kind mark + words, then the stage, from the baseline y downwards; returns the next baseline."""
        d = 18 if anchor == "start" else -18      # the mark stands between the line and the words
        self.mark(x + d * 0.4, y - 5.5, kind)
        for ln in wrap(glue(s), FS, width - 18):
            self.t(x + d, y, ln, FS, INK, anchor)
            y += LEAD
        self.stage(x + d, y, st, anchor)
        return y + LEAD

    def over(self, cx, mid, e, room):
        """Caption centred over a level line, the stage under it."""
        lines = wrap(glue(e[self.lang]), FS, room)
        y = mid - 13 - LEAD * (len(lines) - 1)
        self.mark(cx + 9 - narrow(lines[0]) / 2 - 14, y - 5.5, e["kind"])
        for j, ln in enumerate(lines):
            self.t(cx + (9 if j == 0 else 0), y, ln, FS, INK, "middle")
            y += LEAD
        word = stage_word(e["stage"], self.lang)
        if e["stage"] == "vision" and text_width(word, FS, True) + 19 > room + 24 and " " in word:
            a, b = word.split(" ", 1)
            w = text_width(a, FS, True) + 19
            self.glyph(cx - w / 2 + 6, mid + 22.5, e["stage"])
            self.t(cx - w / 2 + 19, mid + 28, a, FS, COLOR[e["stage"]], "start", 700)
            self.t(cx, mid + 28 + LEAD, b, FS, COLOR[e["stage"]], "middle", 700)
        else:
            self.stage(cx, mid + 28, e["stage"], "middle")

    # cards: rows are (text, colour, weight); (None, stage, 0) is the stage row and stays at the bottom
    def node_rows(self, n, w, stage=True):
        inner, lang = w - 2 * PAD, self.lang
        rows = [(ln, INK, 700) for ln in wrap(glue(n[lang]), FS, inner, True)]
        if "amount" in n:
            p, e = price(n["amount"], lang)
            rows += [(ln, GOLD if e else MUTED, 700) for ln in wrap(p, FS, inner, True)]
            rows += [(ln, MUTED, 400) for ln in wrap(e, FS, inner)] if e else []
        if n.get("fact_" + lang):
            rows += [(ln, MUTED, 400) for ln in wrap(glue(n["fact_" + lang]), FS, inner)]
        return rows + ([(None, n["stage"], 0)] if stage and "stage" in n else [])

    def card_h(self, rows):
        return LEAD * len(rows) + 23

    def card(self, x, y, w, rows, st=None, h=None, num=None, border=None, fill=PANEL, vision=False, gate=False):
        lift = 0 if h or (rows and rows[-1][0] is None) else 2.5      # a card of words only is centred
        h = h or self.card_h(rows)
        dash = {"dev": " stroke-dasharray='10 6'", "plan": " stroke-dasharray='2 4'"}.get(st, "")
        vision = vision or st == "vision"
        self.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='%s'%s/>"
                        % (f1(x), f1(y), f1(w), f1(h), RADIUS, fill, border or COLOR.get(st, LINE), "2.6" if border else "1.6", dash))
        if gate or vision:
            self.top[-1] = "<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='%s'%s/>" % (
                f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL_HI if gate else PANEL, INK, "2.6" if gate else "2.2", "" if gate else VISION)
        if gate:
            self.gate_tab(x + w - 12, y - 6)
        ty = y + 25 + lift
        for s, col, weight in rows:
            if s is None:
                self.stage(x + PAD, y + h - 14, col)
            else:
                self.t(x + PAD, ty, s, FS, col, "start", weight)
            ty += LEAD
        if num:
            self.number(x + 4, y - 6, num)
        return (x, y, w, h)

    def number(self, x, y, n, r=15):
        self.top.append("<circle cx='%s' cy='%s' r='%s' fill='%s' stroke='%s' stroke-width='2'/>" % (f1(x), f1(y), r, BG0, INK))
        self.t(x, y + 5.5, str(n), FS, INK, "middle", 700)

    def head(self, x, y, s, width):
        for ln in wrap(glue(s), 18, width, True):
            self.t(x, y, ln, 18, TEAL, "start", 700)
            y += 24
        return y - 24

    # the road
    def road(self, x0, y, width, items, links, cols, gap, vgap, numbers=True):
        """Cards in rows of `cols`, every second row from right to left; returns the lower edge."""
        w = (width - (cols - 1) * gap) / cols
        rows = [self.node_rows(n, w) for n in items]
        prev = None
        for r in range(0, len(items), cols):
            part = range(r, min(r + cols, len(items)))
            h = max(self.card_h(rows[i]) for i in part)
            back = (r // cols) % 2 == 1
            if links and len(part) > 1:   # room for captions above and below the middle of the row
                need = [2 * LEAD * len(wrap(glue(links[i - 1][self.lang]), FS, gap - 30)) + 34 for i in part if i != part[0]]
                h = max([h] + need)
            for i in part:
                k = i - r
                col = cols - 1 - k if back else k
                x = x0 + col * (w + gap)
                self.card(x, y, w, rows[i], items[i].get("stage"), h, i + 1 if numbers else None, gate=items[i].get("gate"))
                if i:
                    e = links[i - 1] if links else passing(items[i - 1], items[i])
                    if i == r:      # down from the row above; a gate tab keeps the right half of the upper edge
                        cx = x + 56 if items[i].get("gate") else x + w / 2
                        self.link(poly((cx, prev + 2), (cx, y - 8)), e["stage"], e["kind"])
                        if links:
                            side = "end" if col == cols - 1 else "start"
                            self.caption(cx + (-18 if side == "end" else 14), prev + 27, e[self.lang], e["stage"], e["kind"], 560, side)
                    else:
                        a, b = (x + w + gap - 3, x + w + 8) if back else (x - gap + 3, x - 8)
                        mid = y + h / 2
                        self.link(poly((a, mid), (b, mid)), e["stage"], e["kind"])
                        if links:
                            self.over((a + b) / 2, mid, e, gap - 30)
            prev = y + h
            y += h + vgap
        return prev

    def road_phone(self, x, y, w, items, links, numbers=True):
        for i, n in enumerate(items):
            if i:
                e = links[i - 1] if links else passing(items[i - 1], n)
                nxt = self.caption(x + 44, y + 25, e[self.lang], e["stage"], e["kind"], w - 60) if links else y + 40
                self.link(poly((x + 26, y + 2), (x + 26, nxt - 8)), e["stage"], e["kind"])
                y = nxt
            y += self.card(x, y, w, self.node_rows(n, w), n.get("stage"), num=i + 1 if numbers else None, gate=n.get("gate"))[3]
        return y

    # the closed contour
    def hub(self, line, x, y, w, h=None):
        """The middle of the ring: where money is taken and what the next round gains. Without h only the height is returned."""
        lang, ui, inner = self.lang, UI[self.lang], w - 32
        sw = {st: text_width(stage_word(st, lang), FS, True) + 19 for st in RANK}
        below = inner < 520      # a narrow card: the stage stands under the words, not beside them
        rows = [(wrap(glue(money_text(m, lang)), FS, inner - 22 - (0 if below else sw[m["stage"]] + 14)), m["stage"]) for m in line["money"]]
        back = wrap(glue(line["returns_" + lang]), FS, inner)
        need = 34 + sum(LEAD * (len(r) + below) + 7 for r, _ in rows) + 34 + LEAD * len(back) + 18
        if h is None:
            return need
        self.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='2.4'/>"
                        % (f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL_HI, GOLD))
        x, y = x + 16, y + 30 + (h - need) / 2
        self.t(x, y, ui["taken"], FS, GOLD, "start", 700)
        y += 27
        for ls, st in rows:
            self.mark(x + 7, y - 5.5, "money", False)
            if not below:
                self.stage(x + inner, y, st, "end")
            for ln in ls:
                self.t(x + 22, y, ln)
                y += LEAD
            if below:
                self.stage(x + 22, y, st)
                y += LEAD
            y += 7
        self.t(x, y + 6, ui["returns"], FS, TEAL, "start", 700)
        self.para(x, y + 32, glue(line["returns_" + lang]), inner)
        return need

    def ring(self, line, X, y, W, gap=168):
        """6, 7 or 8 cards round the middle, clockwise from the upper left corner; the last arrow returns to step 1."""
        steps, links, n = line["steps"], line["links"], len(line["steps"])
        w = (W - 2 * gap) / 3
        rows = [self.node_rows(s, w) for s in steps]
        top, bottom = [0, 1, 2], [3, 4, 5] if n == 6 else [4, 5, 6]

        def height(part, joined):
            hs = [self.card_h(rows[i]) for i in part]
            if joined:
                hs += [2 * LEAD * len(wrap(glue(links[i][self.lang]), FS, gap - 30)) + 34 for i in part[:-1]]
            return max(hs)
        h0, h2 = height(top, True), height(bottom, True)
        side = height([i for i in (3, 7) if i < n], False) if n > 6 else 0
        hub = self.hub(line, 0, 0, W - 600)
        vg = max(100, (hub + 56 - side) / 2) if side else hub + 56
        y1 = y + h0 + vg
        y2 = y1 + side + vg if side else y1
        box = {}

        def put(i, x, yy, h):
            box[i] = self.card(x, yy, w, rows[i], steps[i]["stage"], h, i + 1, gate=steps[i].get("gate"))
        for part, yy, h in ((top, y, h0), (bottom, y2, h2)):
            for k, i in enumerate(part):
                put(i, X + (k if part is top else 2 - k) * (w + gap), yy, h)
        for i, x in ((3, X + W - w), (7, X)):
            if side and i < n:
                put(i, x, y1, side)
        self.hub(line, X + 300, (y + h0 + y2 - hub) / 2, W - 600, hub)
        for i, e in enumerate(links):
            a, b = box[i], box[(i + 1) % n]
            if abs(a[0] - b[0]) < 1:             # up or down along the outer edge
                right = a[0] > X + 1
                lx = X + W - 34 if right else X + 34
                p, q = (a[1] + a[3] + 3, b[1] - 8) if right else (a[1] - 3, b[1] + b[3] + 8)
                self.link(poly((lx, p), (lx, q)), e["stage"], e["kind"])
                k = len(wrap(glue(e[self.lang]), FS, 200))
                self.caption(lx + (-14 if right else 14), (p + q) / 2 - k * LEAD / 2 + 5, e[self.lang], e["stage"], e["kind"], 218,
                             "end" if right else "start")
            else:
                right = b[0] > a[0]
                p, q = (a[0] + w + 3, b[0] - 8) if right else (a[0] - 3, b[0] + w + 8)
                mid = a[1] + a[3] / 2
                self.link(poly((p, mid), (q, mid)), e["stage"], e["kind"])
                self.over((p + q) / 2, mid, e, gap - 30)
        return y2 + h2

    def frame(self, top, x, y, w, words, vision=False):
        """A container round what is drawn above: its upper edge as points from left to right, its name along the bottom.
        A plain container has a solid light edge; the long-term vision has sparse dots and a star. Returns the lower edge."""
        lines = wrap(glue(words), FS, w - (24 if vision else 0), True)
        if vision:
            self.glyph(x + 8, y + 26.5, "vision")
        for i, ln in enumerate(lines):
            self.t(x + (24 if vision else 0), y + 32 + LEAD * i, ln, FS, INK, "start", 700)
        low_y = y + 24 + LEAD * len(lines)
        pts = [(top[0][0], low_y)] + top + [(top[-1][0], low_y)]
        self.under.append("<path d='M%s z' fill='%s' fill-opacity='.28' stroke='%s' stroke-width='%s' stroke-linejoin='round'%s/>" % (
            " L".join("%s,%s" % (f1(a), f1(b)) for a, b in pts), PANEL_HI, INK, "2.2" if vision else "1.6", VISION if vision else ""))
        return low_y

    # what joins and leaves the road
    def side(self, s, x, y, w, h=None, phone=False):
        rows, e = self.node_rows(s, w if phone else 300), s["link"]
        cw = w if phone else 300
        if phone:
            if s["dir"] == "in":
                y += self.card(x, y, cw, rows, s["stage"])[3]
                nxt = self.caption(x + 44, y + 25, e[self.lang], e["stage"], e["kind"], w - 60)
                self.link(poly((x + 26, y + 2), (x + 26, nxt - 8)), e["stage"], e["kind"])
                self.number(x + 26, nxt + 14, s["step"])
                self.t(x + 50, nxt + 19.5, UI[self.lang]["step"] % s["step"], FS, INK, "start", 700)
                return nxt + 30
            self.number(x + 26, y + 15, s["step"])
            self.t(x + 50, y + 20.5, UI[self.lang]["step"] % s["step"], FS, INK, "start", 700)
            y += 32
            nxt = self.caption(x + 44, y + 23, e[self.lang], e["stage"], e["kind"], w - 60)
            self.link(poly((x + 26, y + 2), (x + 26, nxt - 8)), e["stage"], e["kind"])
            return nxt + self.card(x, nxt, cw, rows, s["stage"])[3]
        h = h or self.card_h(rows)
        mid = y + h / 2
        if s["dir"] == "in":
            self.card(x, y, cw, rows, s["stage"], h)
            a, b, nx = x + cw + 4, x + w - 44, x + w - 20
        else:
            self.card(x + w - cw, y, cw, rows, s["stage"], h)
            a, b, nx = x + 40, x + w - cw - 8, x + 20
        self.link(poly((a, mid), (b, mid)), e["stage"], e["kind"])
        self.number(nx, mid, s["step"], 18)
        self.over((a + b) / 2, mid, e, abs(b - a) - 30)
        return y + h

    # who pays, who receives
    def pay_rows(self, s, w):
        n = {k: s[k] for k in ("en", "ru", "stage") if k in s}
        if "amount" in s:
            n["amount"] = s["amount"]
        return self.node_rows(n, w)

    def sale(self, s, x, y):
        """Desktop: payer -> ecosystem payment -> a stack of shares."""
        pw, cw, tw, g = 310, 210, 488, 76
        rows = self.pay_rows(s, pw)
        to = [self.node_rows(dict(t, stage=share_stage(s, t)), tw, False) for t in s["to"]]
        th = [self.card_h(r) for r in to]
        stack = sum(th) + 10 * (len(to) - 1)
        prow = [(ln, INK, 700) for ln in wrap(UI[self.lang]["pay"], FS, cw - 2 * PAD, True)]
        h = max(self.card_h(rows), stack, self.card_h(prow))
        x1, mid = x + pw + g, y + h / 2
        ph = self.card_h(prow)
        self.card(x, mid - self.card_h(rows) / 2, pw, rows, s["stage"], None, s["step"])
        self.card(x1, mid - ph / 2, cw, prow, None, border=GOLD, fill=PANEL_HI)
        self.link(poly((x + pw + 3, mid), (x1 - 9, mid)), s["stage"], "money")
        x2, ty = x1 + cw + g, y + (h - stack) / 2
        for t, r, hh in zip(s["to"], to, th):
            st = share_stage(s, t)
            self.card(x2, ty, tw, r, st)
            m = ty + hh / 2
            sw = text_width(stage_word(st, self.lang), FS, True) + 19
            if text_width(r[0][0], FS, True) + sw + 2 * PAD + 14 <= tw:
                self.stage(x2 + tw - PAD, ty + hh / 2 + 5.5, st, "end")
            else:
                raise SystemExit("share row too long: %r" % t[self.lang])
            p0, p1 = (x1 + cw + 3, mid), (x2 - 9, m)
            self.link(poly(p0, p1) if abs(m - mid) < 1 else mw.cubic(p0, (p0[0] + 40, mid), (p1[0] - 44, m), p1), st, "money")
            ty += hh + 10
        return y + h

    def sale_phone(self, s, x, y, w):
        y += self.card(x, y, w, self.pay_rows(s, w), s["stage"], num=s["step"])[3]
        self.link(poly((x + w / 2, y + 2), (x + w / 2, y + 32)), s["stage"], "money")
        y += 40
        y += self.card(x, y, w, [(UI[self.lang]["pay"], INK, 700)], None, border=GOLD, fill=PANEL_HI)[3]
        top, gx = y, x + 11 + 9 * len(s["to"])
        for t in s["to"]:
            st = share_stage(s, t)
            y += 14
            rows = self.node_rows(dict(t, stage=st), w - 56)
            h = self.card(x + 56, y, w - 56, rows, st)[3]
            self.link(poly((gx, top + 2), (gx, y + h / 2), (x + 48, y + h / 2)), st, "money")
            gx -= 9
            y += h
        return y

    def legend(self, x, y, w, phone=False, sums=True, marks=(), kinds=None, samples=True):
        """The one legend of the family: a rule, the four stages (line + icon + word), what travels (only the kinds this
        figure shows), the special marks of this figure ("gate", "taken", "vision"), then the notes. The sentence about
        movement stands only where something moves."""
        ui = UI[self.lang]
        if kinds is None:
            kinds = [k for k in KINDS if k in self.used]
        self.top.append("<path d='M%s,%s h%s' stroke='%s' stroke-width='1'/>" % (f1(x), f1(y - 24), f1(w), LINE))
        title, lead = ui["legend" if samples else "stages"], 58 if samples else 0      # a figure without links shows no line samples
        self.t(x, y, title, FS, INK, "start", 700)
        if phone:
            y += 28
            for i, st in enumerate(STAGES):
                lx, ly = x + (i % 2) * w / 2, y + (i // 2) * 28
                if samples:
                    self.line(poly((lx, ly - 5), (lx + 44, ly - 5)), st, move=False)
                self.stage(lx + lead, ly, st)
            y += 28 * 2 + 6
        else:
            x0 = x + text_width(title, FS, True) + 30
            words = [lead + 19 + text_width(stage_word(st, self.lang), FS, True) for st in STAGES]
            if x + w - x0 - sum(words) < 3 * 30:      # a long title: the stages take the next row
                x0, y = x, y + 28
            gap = (x + w - x0 - sum(words)) / 3 if samples else 44
            for i, st in enumerate(STAGES):
                lx = x0 + sum(words[:i]) + i * gap
                if samples:
                    self.line(poly((lx, y - 5), (lx + 44, y - 5)), st, move=False)
                self.stage(lx + lead, y, st)
            y += 30
        if kinds:
            self.t(x, y, ui["moves"], FS, INK, "start", 700)
            dx = x + text_width(ui["moves"], FS, True) + 26
            if phone:
                y, dx = y + 26, x + 8
            for i, k in enumerate(kinds):
                word = DATA["kinds"][k][self.lang]
                if phone and i == 2:
                    y, dx = y + 26, x + 8
                self.mark(dx, y - 5.5, k)
                self.t(dx + 13, y, word, FS, MUTED)
                dx += w / 2 if phone else text_width(word, FS) + 40
            y += 28
        dx = x
        for m in marks:
            word = ui[{"gate": "gate", "taken": "taken_mark", "vision": "vision", "dash": "dash"}[m]]
            need = text_width(word, FS) + 62
            if dx > x and dx + need > x + w:
                y, dx = y + 28, x
            if m == "gate":
                self.top.append("<rect x='%s' y='%s' width='34' height='22' rx='11' fill='%s' stroke='%s' stroke-width='1.8'/>" % (f1(dx), f1(y - 16.5), BG0, INK))
                self.gate_icon(dx + 17, y - 6.5)
            elif m == "taken":
                self.top.append("<rect x='%s' y='%s' width='34' height='22' rx='6' fill='%s' stroke='%s' stroke-width='2.4'/>" % (f1(dx), f1(y - 16.5), PANEL_HI, GOLD))
                self.top.append("<g transform='translate(%s,%s)'>%s</g>" % (f1(dx + 17), f1(y - 5.5), self.shape("money")))
            elif m == "dash":
                self.top.append("<path d='M%s,%s h9' stroke='%s' stroke-width='2'/>" % (f1(dx + 12), f1(y - 5.5), MUTED))
            else:
                self.line(poly((dx, y - 5), (dx + 22, y - 5)), "vision", head=0, move=False)
                self.glyph(dx + 30, y - 5.5, "vision")
            self.t(dx + 46, y, word, FS, MUTED)
            dx += need + 28
        if marks:
            y += 28
        notes = ([ui["note"]] if self.dots else []) + ([ui["bank"]] if sums else [])
        return self.para(x, y - 2, " ".join(notes), w) if notes else y - 8

    def done(self, y, line):
        h = int(math.ceil(y))
        head = svg_open(self.w, h, line[self.lang], describe(line, self.lang))
        dots = "<g class='mv' opacity='0'><set attributeName='opacity' to='1' begin='0s'/>\n%s\n</g>" % "\n".join(self.dots)
        return head + STYLE + "\n" + "\n".join(self.under + self.lines + [dots] + self.top) + "\n</svg>\n"


def opening(f, line, x, w, size):
    y = 46 if size == 28 else 40
    for ln in wrap(glue(line.get("title_" + f.lang, line[f.lang])), size, w, True):
        f.t(x, y, ln, size, INK, "start", 700)
        y += size + 6
    return f.para(x, y - 4, glue(line["sub_" + f.lang] + " " + (UI[f.lang]["asof"] % mw.date(f.lang)).replace(" ", mw.NB)), w, 17 if size == 28 else FS)


def desktop(line, lang):
    f, X, W = Fig(1200, lang), 20, 1160
    y = opening(f, line, X, W, 28) + 14
    y = f.road(X, y, W, line["steps"], line["links"], 3, 168, 74)
    return tail(f, line, y, X, W)


def contour_desktop(line, lang):
    f, X, W = Fig(1200, lang), 20, 1160
    top = opening(f, line, X, W, 28) + (38 if framed(line) else 14)
    y = f.ring(line, X, top, W)
    if framed(line):
        y = f.frame([(X - 10, top - 32), (X + W + 10, top - 32)], X + 6, y, W - 32, frame_words(line, lang), is_vision(line))
    return tail(f, line, y, X, W)


def is_vision(line):
    """Contour 6 is the long-term vision as a whole (the economy of states of mind)."""
    return bool(line.get("vision_layer") or line.get("number") == 6)


def framed(line):
    return "container_en" in line or is_vision(line)


def frame_words(line, lang):
    return UI[lang]["vision_label"] if is_vision(line) else line["container_" + lang]


def marks(line):
    """The special marks a figure uses, for its legend."""
    out = ["gate"] if any(s.get("gate") for s in line.get("steps", ())) else []
    out += ["taken"] if "returns_en" in line or line.get("sales") else []
    staged = list(line.get("steps", ())) + list(line.get("links", ())) + list(line.get("money", ())) + list(line.get("sides", ()))
    return out + (["vision"] if is_vision(line) or any(s.get("stage") == "vision" for s in staged) else [])


def tail(f, line, y, X, W):
    """Desktop: what stands under a road or a ring."""
    ui, lang = UI[f.lang], f.lang
    if line.get("thread"):
        y = f.head(X, y + 52, line["thread"][lang], W)
        y = f.road(X, y + 18, W, line["thread"]["cells"], None, min(5, len(line["thread"]["cells"])), 46, 40, False)
    if line.get("sides"):
        y = f.head(X, y + 52, ui["joins" if "returns_en" in line else "sides"], W) + 18
        s = line["sides"]
        for i in range(0, len(s), 2):
            pair = s[i:i + 2]
            h = max([f.card_h(f.node_rows(p, 300)) for p in pair] + [110])
            for k, p in enumerate(pair):
                f.side(p, X + k * (W / 2 + 10), y, W / 2 - 10, h)
            y += h + 18
        y -= 18
    if line.get("sales"):
        y = f.head(X, y + 52, ui["money"], W) + 34
        for s in line["sales"]:
            y = f.sale(s, X, y) + 26
    else:
        y += 26
    return f.done(f.legend(X, y + 34, W, marks=marks(line)) - 2, line)


def phone(line, lang):
    f, ui, X, W = Fig(480, lang), UI[lang], 18, 444
    y = opening(f, line, X, W, 24) + (38 if framed(line) else 14)
    if "returns_en" in line:
        rw, top = W - 34, y
        end = f.road_phone(X, y, rw, line["steps"], line["links"][:-1])
        e, h1 = line["links"][-1], f.card_h(f.node_rows(line["steps"][0], rw))
        hn = f.card_h(f.node_rows(line["steps"][-1], rw))
        f.link(poly((X + rw + 3, end - hn / 2), (X + W - 6, end - hn / 2), (X + W - 6, top + h1 / 2), (X + rw + 9, top + h1 / 2)), e["stage"], e["kind"])
        y = f.caption(X, end + 28, e[lang] + ", " + ui["back"], e["stage"], e["kind"], W)
        y += f.hub(line, X, y, W, f.hub(line, 0, 0, W))
        if framed(line):
            y = f.frame([(X - 10, top - 28), (X + W + 10, top - 28)], X, y, W, frame_words(line, lang), is_vision(line))
    else:
        y = f.road_phone(X, y, W, line["steps"], line["links"])
    if line.get("thread"):
        y = f.head(X, y + 46, line["thread"][lang], W)
        y = f.road_phone(X, y + 16, W, line["thread"]["cells"], None, False)
    if line.get("sides"):
        y = f.head(X, y + 46, ui["joins" if "returns_en" in line else "sides"], W) + 18
        for k, s in enumerate(line["sides"]):
            if k:       # a thin rule keeps the groups apart
                f.top.append("<path d='M%s,%s h%s' stroke='%s' stroke-width='1'/>" % (f1(X), f1(y - 22), f1(W), LINE))
            y = f.side(s, X, y, W, phone=True) + 44
        y -= 44
    if line.get("sales"):
        y = f.head(X, y + 46, ui["money"], W) + 34
        for s in line["sales"]:
            y = f.sale_phone(s, X, y, W) + 32
    else:
        y += 32
    return f.done(f.legend(X, y + 24, W, True, marks=marks(line)) - 2, line)


# --- the GMS map -----------------------------------------------------------------------------------------
FLOW = ("person", "entry", "database", "rights", "exchange", "reward")   # the loop of a dream, numbered on the map


def vision_text(v, lang):
    """The words of the vision panel; a sentence about the look of an earlier drawing is left out."""
    return ". ".join(x for x in v["text_" + lang].split(". ") if "gold frame" not in x and "Золотая рамка" not in x)


def vision_panel(f, m, x, y, w, phone=False):
    """The long-term vision as its own layer: a starred frame, its label, GFS and UAP joined by the vision link."""
    lang, v, node = f.lang, m["vision"], {n["id"]: n for n in m["nodes"]}
    top = y
    f.glyph(x + 24, y + 30, "vision")
    yy = y + 36
    for ln in wrap(UI[lang]["vision_label"], 18, w - 64, True):
        f.t(x + 42, yy, ln, 18, INK, "start", 700)
        yy += 24
    yy += 2
    words = glue(v["link_" + lang].split(": ")[1])
    if phone:
        cw = w - 32
        yy += f.card(x + 16, yy, cw, [(ln, INK, 700) for ln in wrap(node["gfs"][lang], FS, cw - 2 * PAD, True)], None, vision=True)[3]
        ls = wrap(words, FS, cw - 60)
        f.line(poly((x + 42, yy + 4), (x + 42, yy + 22 + LEAD * len(ls))), "vision", head=0, move=False)
        f.para(x + 60, yy + 27, words, cw - 60, fill=INK)
        yy += 26 + LEAD * len(ls)
        yy += f.card(x + 16, yy, cw, [(node["uap"][lang], INK, 700)], None, vision=True)[3] + 8
    else:
        cw = 250
        rows = [[(ln, INK, 700) for ln in wrap(node[i][lang], FS, cw - 2 * PAD, True)] for i in ("gfs", "uap")]
        h = max(map(f.card_h, rows))
        f.card(x + 20, yy, cw, rows[0], None, h, vision=True)
        f.card(x + w - 20 - cw, yy, cw, rows[1], None, h, vision=True)
        f.line(poly((x + 20 + cw + 10, yy + h / 2 + 14), (x + w - 30 - cw, yy + h / 2 + 14)), "vision", w=3.4, head=0, move=False)
        f.glyph(x + w / 2 - text_width(words, FS, True) / 2 - 14, yy + h / 2 - 7, "vision")
        f.t(x + w / 2 + 6, yy + h / 2 - 1, words, FS, INK, "middle", 700)
        yy += h + 10
    yy = f.para(x + 20, yy + 20, glue(vision_text(v, lang)), w - 40, fill=INK)
    f.under.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' fill-opacity='.6' stroke='%s' stroke-width='2.2'%s/>" % (
        f1(x), f1(top), f1(w), f1(yy - top), RADIUS + 2, BG0, INK, VISION))
    return yy


def frontier_desktop(m, lang):
    """GMS as the container with the numbered loop of a dream inside; the UAP study stands outside; the vision has its own panel."""
    f, X, W, cw = Fig(1200, lang), 20, 1160, 278
    gap = (W - 3 * cw) / 2
    ui, node = UI[lang], {n["id"]: n for n in m["nodes"]}
    top = opening(f, m, X, W, 28) + 12
    name, _, rest = m["container"][lang].partition(": ")
    f.t(X + 8, top + 36, name, 22, INK, "start", 700)
    f.para(X + 8, top + 60, low(rest) + "; " + ui["inside"], 2 * cw + gap - 10)
    y = top + 96 + 104      # two lanes above the first row join the school and the UAP study
    E, pos = {(e["from"], e["to"]): e for e in m["links"]}, {}
    for r, ids in enumerate((("school", "gfs", "uap"), ("entry", "database", "rights"), ("person", "reward", "exchange"))):
        rows = [f.node_rows(node[i], cw) for i in ids]
        h = max(max(map(f.card_h, rows)), 150)
        for c, i in enumerate(ids):
            hub = node[i].get("hub")
            pos[i] = f.card(X + c * (cw + gap), y, cw, rows[c], node[i]["stage"], h, FLOW.index(i) + 1 if i in FLOW else None,
                            border=INK if hub else None, fill=PANEL_HI if hub else PANEL)
        y += h + (134, 100, 0)[r]

    def flat(a, b, k=0.5):
        e, p, q = E[a, b], pos[a], pos[b]
        right, mid = q[0] > p[0], p[1] + p[3] * k
        x0, x1 = (p[0] + cw + 4, q[0] - 8) if right else (p[0] - 4, q[0] + cw + 9)
        f.link(poly((x0, mid), (x1, mid)), e["stage"], e["kind"])
        f.over((x0 + x1) / 2, mid, e, gap - 30)

    def tall(a, b, x, side="start", width=250):
        e, p, q = E[a, b], pos[a], pos[b]
        y0, y1 = (p[1] + p[3] + 3, q[1] - 8) if q[1] > p[1] else (p[1] - 3, q[1] + q[3] + 8)
        f.link(poly((x, y0), (x, y1)), e["stage"], e["kind"])
        k = len(wrap(glue(e[lang]), FS, width - 18))
        f.caption(x + (14 if side == "start" else -14), (y0 + y1) / 2 - k * LEAD / 2 + 5, e[lang], e["stage"], e["kind"], width, side)

    def lane(a, b, y, xa, xb):
        """A link over the top of the first row, with its words and its stage on one line above it."""
        e = E[a, b]
        f.link(poly((xa, pos[a][1] - 3), (xa, y), (xb, y), (xb, pos[b][1] - 8)), e["stage"], e["kind"])
        x = pos["gfs"][0] - 110
        f.mark(x + 7, y - 14.5, e["kind"])
        f.t(x + 20, y - 9, glue(e[lang]), FS, INK)
        f.stage(x + 20 + text_width(glue(e[lang]), FS) + 18, y - 9, e["stage"])

    flat("school", "gfs")
    flat("entry", "database")
    flat("database", "rights")
    flat("exchange", "reward")
    flat("reward", "person")
    sx, gx, px = pos["school"][0], pos["gfs"][0], pos["uap"][0]
    row = pos["school"][1]
    lane("school", "uap", row - 78, sx + 70, px + 110)
    lane("uap", "school", row - 32, px + 60, sx + 120)
    tall("school", "entry", sx + 40)
    tall("database", "gfs", gx + 24, width=125)
    tall("gfs", "database", gx + 165, width=150)
    tall("person", "entry", sx + 40)
    tall("rights", "exchange", px + 40)
    f.t(px + cw, pos["uap"][1] - 16, ui["outside"], FS, MUTED, "end")
    y = f.head(X + 8, y + 46, m["parts"][lang], W) + 18
    cells = [n for n in m["nodes"] if n.get("part")] + m["more"]["cells"]
    pw = (W - 16 - 14 * (len(cells) - 1)) / len(cells)
    rows = [f.node_rows(n, pw) for n in cells]
    h = max(map(f.card_h, rows))
    for i, (n, r) in enumerate(zip(cells, rows)):
        f.card(X + 8 + i * (pw + 14), y, pw, r, n["stage"], h)
    y += h + 18
    # the container goes round the UAP study, which stands outside it
    step, edge = pos["uap"][1] + pos["uap"][3] + 40, gx + cw + gap / 2
    f.under.append("<path d='M%s z' fill='%s' fill-opacity='.3' stroke='%s' stroke-width='2' stroke-linejoin='round'/>" % (
        " L".join("%s,%s" % (f1(a), f1(b)) for a, b in ((X - 10, top), (edge, top), (edge, step), (X + W + 10, step), (X + W + 10, y), (X - 10, y))), PANEL_HI, INK))
    y = vision_panel(f, m, X - 10, y + 30, W + 20)
    y = f.head(X, y + 52, m["idea"][lang], W) + 18
    cells = [f.node_rows(c, 370, False) for c in m["idea"]["cells"]]
    h = max(map(f.card_h, cells))
    for i, (c, r) in enumerate(zip(m["idea"]["cells"], cells)):
        f.card(X + i * 395, y, 370, r, c.get("stage"), h)
    y = f.head(X, y + h + 52, m["thread"][lang], W)
    y = f.road(X, y + 18, W, m["thread"]["cells"], None, 4, 46, 40, False)
    return f.done(f.legend(X, y + 60, W, False, False, ["vision"]) - 2, m)


def frontier_phone(m, lang):
    """The same links one under another: a card in full the first time, only its name afterwards."""
    f, X, W = Fig(480, lang), 18, 444
    ui = UI[lang]
    top = opening(f, m, X, W, 24) + 12
    node, seen, last = {n["id"]: n for n in m["nodes"]}, set(), None
    name, _, rest = m["container"][lang].partition(": ")
    f.t(X + 6, top + 34, name, 20, INK, "start", 700)
    y = f.para(X + 6, top + 58, low(rest) + "; " + ui["inside"], W - 12) + 8
    IX, IW = X + 6, W - 12

    def show(i, y, x=IX, w=IW):
        n = node[i]
        rows = f.node_rows(n, w) if i not in seen else [(ln, INK, 700) for ln in wrap(n[lang], FS, w - 2 * PAD, True)]
        seen.add(i)
        hub = n.get("hub")
        return y + f.card(x, y, w, rows, n["stage"], num=FLOW.index(i) + 1 if i in FLOW else None,
                          border=INK if hub else None, fill=PANEL_HI if hub else PANEL)[3]

    def chain(links, y, x, w):
        last = None
        for e in links:
            if e["from"] != last:
                y = show(e["from"], y + (28 if last else 0), x, w)
            nxt = f.caption(x + 44, y + 25, e[lang], e["stage"], e["kind"], w - 60)
            f.link(poly((x + 26, y + 2), (x + 26, nxt - 8)), e["stage"], e["kind"])
            y = show(e["to"], nxt, x, w)
            last = e["to"]
        return y

    y = chain([e for e in m["links"] if "uap" not in (e["from"], e["to"])], y + 2, IX, IW)
    y = f.head(IX, y + 44, m["parts"][lang], IW) + 16
    for n in [n for n in m["nodes"] if n.get("part")] + m["more"]["cells"]:
        y += f.card(IX, y, IW, f.node_rows(n, IW), n["stage"])[3] + 10
    y += 4
    f.under.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' fill-opacity='.3' stroke='%s' stroke-width='2'/>" % (
        f1(X - 8), f1(top), f1(W + 16), f1(y - top), RADIUS + 2, PANEL_HI, INK))
    f.t(X, y + 40, ui["outside"][:1].upper() + ui["outside"][1:], 18, TEAL, "start", 700)
    y = chain([e for e in m["links"] if "uap" in (e["from"], e["to"])], y + 58, X, W)
    y = vision_panel(f, m, X - 8, y + 30, W + 16, True)
    y = f.head(X, y + 44, m["idea"][lang], W) + 16
    for c in m["idea"]["cells"]:
        y += f.card(X, y, W, f.node_rows(c, W, False), c.get("stage"))[3] + 10
    y = f.head(X, y + 38, m["thread"][lang], W)
    y = f.road_phone(X, y + 16, W, m["thread"]["cells"], None, False)
    return f.done(f.legend(X, y + 56, W, True, False, ["vision"]) - 2, m)


# --- output -----------------------------------------------------------------------------------------------
def figures():
    for lang in ("en", "ru"):
        for ln in DATA["contours"] + DATA["lines"]:
            yield OUT % (ln["id"], "", lang), (contour_desktop if "returns_en" in ln else desktop)(ln, lang), 1800
            yield OUT % (ln["id"], "-mobile", lang), phone(ln, lang), 960
        m = DATA["frontier"]
        yield OUT % (m["id"], "", lang), frontier_desktop(m, lang), 1800
        yield OUT % (m["id"], "-mobile", lang), frontier_phone(m, lang), 960


def build():
    rsvg = shutil.which("rsvg-convert") or "/opt/homebrew/bin/rsvg-convert"
    for rel, svg, width in figures():
        p = os.path.join(ROOT, rel)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(svg)
        subprocess.run([rsvg, "-w", str(width), p, "-o", p[:-3] + "png"], check=True)
        print("wrote", rel, len(svg.encode("utf-8")))


def step_line(i, s, lang):
    """A step as docs/PRODUCT_LINES*.md must list it."""
    return "%d. **%s** — %s. %s" % (i + 1, s[lang], stage_word(s["stage"], lang), s["detail_" + lang])


def link_row(m, e, lang):
    """A link of the frontier map as the page must list it."""
    nm = {n["id"]: n[lang] for n in m["nodes"]}
    return "| %s → %s | %s<br>*%s:* %s |" % (nm[e["from"]], nm[e["to"]], e["detail_" + lang], {"en": "Stage", "ru": "Стадия"}[lang], stage_word(e["stage"], lang))


def check():
    bad, n = [], 0
    for rel, svg, _ in figures():
        n += 1
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != svg:
            bad.append("%s differs from docs/data/product_lines.json; run python3 tools/product_lines.py" % rel)
        if not os.path.exists(p[:-3] + "png"):
            bad.append("%spng is missing" % rel[:-3])
    for lang, page in (("en", "docs/PRODUCT_LINES.md"), ("ru", "docs/PRODUCT_LINES.ru.md")):
        p = os.path.join(ROOT, page)
        have = set(open(p, encoding="utf-8").read().split("\n")) if os.path.exists(p) else set()
        want = [step_line(i, s, lang) for ln in DATA["contours"] + DATA["lines"] for i, s in enumerate(ln["steps"])]
        want += [link_row(DATA["frontier"], e, lang) for e in DATA["frontier"]["links"]]
        bad += ["%s lacks: %s" % (page, w) for w in want if w not in have]
    print("\n".join(bad) or "contours and lines: %d figures and both pages match the data" % n)
    return 1 if bad else 0


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        sys.exit(check())
    build()
