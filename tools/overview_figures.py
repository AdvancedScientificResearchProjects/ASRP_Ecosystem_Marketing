#!/usr/bin/env python3
"""Four overview figures of ASRP: docs/assets/diagrams/{21-eight-contours,22-person-roads,23-research-roots,24-project-map}[-mobile].{en,ru}.svg (+ PNG).

    python3 tools/overview_figures.py            write the sixteen SVGs and their PNG twins
    python3 tools/overview_figures.py --check    exit 1 if an SVG on disk differs from what this file draws, or a PNG twin is missing

  21  the founder's eight contours round ASRP's research: every contour is a small loop whose segments are its steps in
      their stages, with its money point; lines between contours show where one feeds another; under the ring stand the
      three things that join the projects: one account, the shared payment and the school (a node, not the centre)
  22  all roads of one person: the trunk reader -> one account -> student -> accreditation and diploma on the left,
      what opens at each point on the right
  23  the research roots: dreams; the hyperbolic field with one emitter family; the UAP hub; what stands beside them.
      Columns: works (the start of every row, highlighted), applications, school courses, products. Meeting points are hypotheses
  24  all projects on one map: the five stations of the money wheel as bands from top to bottom, research first as the
      centre and the planned return of money to it up the margin; every project at its station with its stage and the
      tabs of its contours, the school with its rule among the points of sale; under them the Global Mental System (what is being built, with the long-term vision as its own layer), EcoMonitor,
      the money from outside and operations and knowledge. The phone variant stacks the same groups

One visual system with the money wheel and the contour figures (tools/money_wheel.py, tools/product_lines.py): the
same type scale, card, stage encoding (colour + line style + icon + word), legend, gold only where money is taken,
the gate tab for accreditation, the starred dotted layer for the long-term vision. Names, stages, steps and money
points of the contours come from docs/data/product_lines.json; the wording of roles and research rows is written
here once, English beside Russian. Moving parts are invisible in the static frame and hidden under
prefers-reduced-motion; travellers move only along running links.
"""
import math
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import money_wheel as mw  # noqa: E402
import product_lines as pl  # noqa: E402
from money_wheel import COLOR, STAGES, STYLE, arc, f1, poly, stage_word  # noqa: E402
from product_lines import FS, LEAD, PAD, glue  # noqa: E402
from svgkit import FONT, esc, ROOT, BG0, PANEL, PANEL_HI, LINE, INK, MUTED, TEAL, GOLD, RADIUS, svg_open, text_width, wrap  # noqa: E402

OUT = "docs/assets/diagrams/%s%s.%s.svg"
CONTOURS = pl.DATA["contours"]
K = {"en": "contour ", "ru": "контур "}
PHONE = 470      # width of a phone figure: 16 units stay above 11 px in the 324 px column of a 390 px screen
ALL_STAGES = STAGES + ("vision",)


class Fig(pl.Fig):
    def L(self, pair):
        return glue(pair[0 if self.lang == "en" else 1])

    def opening(self, title, sub, x, w, phone):
        size = 24 if phone else 28
        y = 40 if phone else 46
        for ln in wrap(title, size, w, True):
            self.t(x, y, ln, size, INK, "start", 700)
            y += size + 6
        asof = (pl.UI[self.lang]["asof"] % mw.date(self.lang)).replace(" ", mw.NB)
        return self.para(x, y - 4, glue(sub + " " + asof), w, FS if phone else 17)

    def panel(self, x, y, w, h, stroke=LINE, fill=PANEL_HI, opacity=0.3, width=1.2):
        self.under.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' fill-opacity='%s' stroke='%s' stroke-width='%s'/>"
                          % (f1(x), f1(y), f1(w), f1(h), RADIUS + 2, fill, opacity, stroke, width))

    def chip(self, x, y, s):
        """A small round letter that ties a line to its row in the list under the picture."""
        self.top.append("<circle cx='%s' cy='%s' r='12' fill='%s' stroke='%s' stroke-width='1.5'/>" % (f1(x), f1(y), BG0, MUTED))
        self.t(x, y + 5.5, s, FS, INK, "middle", 700)

    def station(self, x, y, n, r=17):
        """A station of the money wheel: the round mark with its number, as on figure 19."""
        self.top.append("<circle cx='%s' cy='%s' r='%s' fill='%s' stroke='%s' stroke-width='%s'/>" % (f1(x), f1(y), r, PANEL_HI, INK, "2.4" if r > 12 else "1.6"))
        self.t(x, y + 5.5, str(n), FS, INK, "middle", 700)

    def items_h(self, items, w):
        return sum(LEAD * (len(wrap(self.L(n), FS, w - 22, True)) + (len(wrap(self.L(d), FS, w - 22)) if self.L(d) else 0)) + 8 for _, n, d in items)

    def items(self, x, y, w, items):
        """Rows of a list card: stage icon (or a neutral dash), bold name, muted fact. y is the first baseline."""
        for st, n, d in items:
            if st:
                self.glyph(x + 6, y - 5.5, st)
            else:
                self.top.append("<path d='M%s,%s h9' stroke='%s' stroke-width='2'/>" % (f1(x + 1.5), f1(y - 5.5), MUTED))
            for ln in wrap(self.L(n), FS, w - 22, True):
                self.t(x + 22, y, ln, FS, INK, "start", 700)
                y += LEAD
            for ln in wrap(self.L(d), FS, w - 22) if self.L(d) else ():
                self.t(x + 22, y, ln, FS, MUTED)
                y += LEAD
            y += 8
        return y

    def flow(self, x, y, w, items, draw=True, inline=False):
        """A compact list: stage icon (or a neutral dash), then the bold name and its muted fact as one running text.
        Every item starts a row, or (inline) items follow each other on a row while they fit. y is the first baseline;
        returns the baseline after the list."""
        sp = text_width(" ", FS)
        cx = 0.0

        def put(seg, sx, yy):
            if not (draw and seg):
                return
            runs = []
            for t, b in seg:
                if runs and runs[-1][1] == b:
                    runs[-1][0].append(t)
                else:
                    runs.append(([t], b))
            spans = "".join("<tspan fill='%s' font-weight='%d'%s>%s</tspan>" % (
                INK if b else MUTED, 700 if b else 400, " dx='%s'" % f1(sp) if k else "", esc(" ".join(ts))) for k, (ts, b) in enumerate(runs))
            self.top.append("<text x='%s' y='%s' font-family=\"%s\" font-size='%d' text-anchor='start'>%s</text>" % (f1(x + sx), f1(yy), FONT, FS, spans))

        for st, n, d in items:
            toks = [(t, True) for t in (self.L(n) + (":" if self.L(d) else "")).split(" ")] + [(t, False) for t in self.L(d).split(" ") if t]
            tws = [text_width(t, FS, b) for t, b in toks]
            unit = 22 + sum(tws) + sp * (len(toks) - 1)
            if cx and (not inline or cx + 18 + min(unit, w) > w):
                y, cx = y + LEAD + (0 if inline else 5), 0.0
            gx = cx + (18 if cx else 0)
            if draw:
                if st:
                    self.glyph(x + gx + 6, y - 5.5, st)
                else:
                    self.top.append("<path d='M%s,%s h9' stroke='%s' stroke-width='2'/>" % (f1(x + gx + 1.5), f1(y - 5.5), MUTED))
            cx = gx + 22
            seg, sx = [], cx
            for (t, b), tw in zip(toks, tws):
                if seg and cx + sp + tw > w:
                    put(seg, sx, y)
                    y, cx, seg, sx = y + LEAD, 22.0, [], 22.0
                cx += (sp if seg else 0) + tw
                seg.append((t, b))
            put(seg, sx, y)
        return y + LEAD

    def finish(self, y, title, desc):
        h = int(math.ceil(y))
        dots = "<g class='mv' opacity='0'><set attributeName='opacity' to='1' begin='0s'/>\n%s\n</g>" % "\n".join(self.dots)
        return svg_open(self.w, h, title, desc) + STYLE + "\n" + "\n".join(self.under + self.lines + [dots] + self.top) + "\n</svg>\n"


def words(st, lang):
    return stage_word(st, lang)


# ==========================================================================================================
# 21  the eight contours
# ==========================================================================================================
T21 = {
    "title": ("The eight contours of ASRP", "Восемь контуров ASRP"),
    "sub": ("What turns the wheel? Eight loops of the founder's model round ASRP's research; each is meant to close on itself and come back stronger.",
            "Что вращает колесо? Восемь кругов из модели основателя вокруг исследований ASRP; каждый должен замыкаться и возвращаться сильнее."),
    "loop": ("Loop: ", "Круг: "), "steps": ("Steps: %d", "Шагов: %d"),
    "research": ("The centre: ASRP's research", "Центр: исследования ASRP"),
    "research_fact": ("everything starts here; 14 studies, 5 public, all results are preliminary", "отсюда всё начинается; 14 исследований, 5 открытых, все результаты предварительные"),
    "return": ("money is meant to return here", "сюда должны возвращаться деньги"),
    "join": ("What joins the projects", "Что соединяет проекты"),
    "account": ("One account (ASRP ID)", "Один аккаунт (ASRP ID)"),
    "account_fact": ("one registration for the connected projects", "одна регистрация на все подключённые проекты"),
    "pay": ("Ecosystem payment", "Общая оплата экосистемы"),
    "pay_fact": ("80% to the author or seller, 20% to the platform", "80 % автору или продавцу, 20 % платформе"),
    "school": ("Arcanum12th school", "Школа Arcanum12th"),
    "school_fact": ("a reader becomes a participant: course, accreditation and diploma, the road to a role",
                    "читатель становится участником: курс, аккредитация и диплом, дорога к роли"),
    "centre": ("Research is the centre: everything starts there, and money is meant to return there (planned). The school has a step in contours 1, 2, 4 and 5; sales in contours 1, 2, 3, 5 and 7 are to go through the shared payment.",
               "Центр — исследования: отсюда всё начинается, и сюда должны возвращаться деньги (план). У школы есть шаг в контурах 1, 2, 4 и 5; продажи контуров 1, 2, 3, 5 и 7 должны идти через общую оплату."),
    "wheel": ("The wheel is the mechanism (figure 19), the contours are the story.", "Колесо — механизм (рисунок 19), контуры — сюжет."),
    "cross": ("Where one contour feeds another", "Где один контур питает другой"),
    "two": ("Contours 1 and 5 give two professions from one school: the certified operator and the engineer (planned).",
            "Контуры 1 и 5 дают две профессии из одной школы: сертифицированного оператора и инженера (план)."),
    "model": ("The contours are the founder's model, not a report of income. Each loop is drawn from its steps: a segment has the line of its step's stage. The contours light up in turn only as a guide for the eye.",
              "Контуры — модель основателя, а не отчёт о доходах. Каждый круг собран из шагов: у сегмента линия стадии его шага. Контуры подсвечиваются по очереди только как подсказка глазу."),
}
# what joins the projects: key, stage, the contours with a step or a sale there (docs/data/product_lines.json)
NODES21 = (("account", "on", ()), ("pay", "built", (1, 2, 3, 5, 7)), ("school", "on", (1, 2, 4, 5)))
LOOPS = {1: ("a crystal → one more operator", "кристалл → ещё один оператор"),
         2: ("a study → the next study", "исследование → следующее исследование"),
         3: ("an article → more content", "статья → новые материалы"),
         4: ("a dream → more dreams and data", "сон → новые сны и данные"),
         5: ("an open study → more students", "открытое исследование → новые ученики"),
         6: ("an idea of 2023 → a market that pays for science", "идея 2023 года → рынок, который оплачивает науку"),
         7: ("sleep content → new research", "материалы о сне → новые исследования"),
         8: ("trust → more trust", "доверие → ещё больше доверия")}
# (letter, from, to, stage, what travels, words)
CROSS = (("a", 2, 1, "plan", "product", ("a paper becomes a course; the operator's course is being decided", "статья становится курсом; курс для оператора выбирают")),
         ("b", 2, 8, "on", "product", ("publications are the grounds for a grant application", "публикации — основание для заявки в фонд")),
         ("c", 3, 2, "on", "person", ("readers for the course", "читатели для курса")),
         ("d", 3, 4, "on", "person", ("readers for the bot with the dream diary", "читатели для бота с дневником снов")),
         ("e", 3, 7, "on", "person", ("readers for the goods for sleep", "читатели для товаров для сна")),
         ("f", 4, 6, "plan", "product", ("dreams and forecasts are goods of the exchange", "сны и прогнозы — товары биржи")),
         ("g", 6, 1, "plan", "right", ("one skill of expert review, for artworks and for crystals", "один навык экспертной оценки: для работ и для кристаллов")),
         ("h", 7, 1, "dev", "product", ("one emitter and one scheme of channel names", "один излучатель и одна схема названий каналов")))


def mix(c):
    return [(st, sum(1 for s in c["steps"] if s["stage"] == st)) for st in ALL_STAGES]


def contour_card(f, c, x, y, w, h=None):
    """One contour: its loop (segments = steps in their stages), name, what the loop does, the money point, the stage mix.
    Without h only the needed height is returned."""
    lang, n = f.lang, c["number"]
    name = wrap(glue(c["name_" + lang]), FS, w - 104, True)
    loop = wrap(f.L(T21["loop"]) + f.L(LOOPS[n]), FS, w - 2 * PAD)
    m = c["money"][0]
    money = wrap(glue(pl.money_text(m, lang)), FS, w - 2 * PAD - 24)
    vis = pl.is_vision(c)
    need = 96 + LEAD * len(loop) + 8 + LEAD * (len(money) + 1) + 8 + LEAD + 12
    if h is None:
        return need
    f.card(x, y, w, [], None, h, vision=vis)
    cx, cy, r = x + 50, y + 50, 31
    k = len(c["steps"])
    n0 = len(f.lines)
    for i, s in enumerate(c["steps"]):
        a0 = -90 + i * 360 / k
        f.line(arc(cx, cy, r, a0 + 6, a0 + 360 / k - 6), s["stage"], w=3.4, head=0, move=False)
    f.top += f.lines[n0:]          # the loop is drawn on its card, not under it
    del f.lines[n0:]
    f.badge(cx, cy, n)
    # the halo that lights the contours in turn: on the card, absent from the still frame and under reduced motion
    f.top.append("<g class='mv' opacity='0'><set attributeName='opacity' to='1' begin='0s'/>"
                 "<circle cx='%s' cy='%s' r='41' fill='none' stroke='%s' stroke-width='2.5' opacity='0'>"
                 "<animate attributeName='opacity' values='0;1;1;0;0' keyTimes='0;0.02;0.1;0.125;1' dur='16s' begin='%ds' repeatCount='indefinite'/></circle></g>"
                 % (f1(cx), f1(cy), INK, 2 * (n - 1)))
    ty = cy + 6 - (len(name) - 1) * LEAD / 2 - (LEAD / 2 if vis else 0)
    for ln in name:
        f.t(x + 96, ty, ln, FS, INK, "start", 700)
        ty += LEAD
    if vis:
        f.glyph(x + 102, ty - 5.5, "vision")
        f.t(x + 114, ty, words("vision", lang), FS, INK, "start", 400)
    ty = y + 96 + 16
    for ln in loop:
        f.t(x + PAD, ty, ln, FS, MUTED)
        ty += LEAD
    ty += 8
    f.mark(x + PAD + 7, ty - 5.5, "money")
    for ln in money:
        f.t(x + PAD + 24, ty, ln, FS, INK)
        ty += LEAD
    f.stage(x + PAD + 24, ty, m["stage"])
    ty = y + h - 14
    s = f.L(T21["steps"]) % k
    f.t(x + PAD, ty, s, FS, MUTED)
    dx = x + PAD + text_width(s, FS) + 18
    for st, cnt in mix(c):
        if cnt:
            f.glyph(dx + 6, ty - 5.5, st)
            f.t(dx + 18, ty, str(cnt), FS, COLOR[st], "start", 700)
            dx += 18 + text_width(str(cnt), FS, True) + 16
    return need


def hub21(f, x, y, w, h=None):
    """The centre: ASRP's research, and the money that is meant to come back to it. Without h only the needed height."""
    rows = wrap(f.L(T21["research"]), 20, w - 2 * PAD, True)
    fact = wrap(f.L(T21["research_fact"]), FS, w - 2 * PAD)
    back = wrap(f.L(T21["return"]), FS, w - 2 * PAD - 24)
    need = 26 * len(rows) + LEAD * (len(fact) + len(back) + 2) + 10 + 30
    if h is None:
        return need
    f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='3.2'/>"
                 % (f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL_HI, INK))
    ty = y + (h - need) / 2 + 35
    for ln in rows:
        f.t(x + PAD, ty, ln, 20, INK, "start", 700)
        ty += 26
    for ln in fact:
        f.t(x + PAD, ty, ln, FS, MUTED)
        ty += LEAD
    f.stage(x + PAD, ty, "on")
    ty += LEAD + 10
    f.mark(x + PAD + 7, ty - 5.5, "money")
    for ln in back:
        f.t(x + PAD + 24, ty, ln, FS, INK)
        ty += LEAD
    f.stage(x + PAD + 24, ty, "plan")
    return need


def node21(f, node, x, y, w, h=None):
    """One of the three things that join the projects; tabs name the contours that pass through it."""
    key, st, contours = node
    pay, gate = key == "pay", key == "school"
    rows = wrap(f.L(T21[key]), FS, w - 2 * PAD, True)
    fact = wrap(f.L(T21[key + "_fact"]), FS, w - 2 * PAD - (24 if pay else 0))
    need = LEAD * (len(rows) + len(fact) + 1) + 23 + (10 if contours else 0)
    if h is None:
        return need
    f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='%s'/>"
                 % (f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL, GOLD if pay else INK if gate else COLOR[st], "2.2" if pay or gate else "1.6"))
    if gate:
        f.gate_tab(x + w - 12, y - 5)
    ty = y + 25
    for ln in rows:
        f.t(x + PAD, ty, ln, FS, INK, "start", 700)
        ty += LEAD
    if pay:
        f.mark(x + PAD + 7, ty - 5.5, "money")
    for ln in fact:
        f.t(x + PAD + (24 if pay else 0), ty, ln, FS, MUTED)
        ty += LEAD
    f.stage(x + PAD, ty, st)
    for k, n in enumerate(reversed(contours)):
        f.badge(x + w - 24 - 30 * k, y + h, n)
    return need


def cross_list(f, x, y, w, cols):
    """The lines between contours as words: letter, from -> to, what crosses, its stage."""
    lang = f.lang
    y = f.head(x, y, f.L(T21["cross"]), w) + 30
    cw = (w - 30 * (cols - 1)) / cols
    per = math.ceil(len(CROSS) / cols)
    ends = []
    for k in range(cols):
        yy = y
        for letter, a, b, st, kind, wd in CROSS[k * per:(k + 1) * per]:
            cx = x + k * (cw + 30)
            f.chip(cx + 12, yy - 5.5, letter)
            f.badge(cx + 49, yy - 5.5, a)
            f.t(cx + 78, yy, "→", FS, INK, "middle", 700)
            f.badge(cx + 107, yy - 5.5, b)
            f.stage(cx + 136, yy, st)
            for ln in wrap(f.L(wd), FS, cw - 34):
                yy += LEAD
                f.t(cx + 34, yy, ln, FS, MUTED)
            yy += LEAD + 10
        ends.append(yy)
    return max(ends) - LEAD - 10


def desc21(lang):
    L = lambda p: glue(p[0 if lang == "en" else 1])  # noqa: E731
    out = [L(T21["sub"]).rstrip("."), "%s: %s (%s); %s (%s)" % (L(T21["research"]), L(T21["research_fact"]), words("on", lang), L(T21["return"]), words("plan", lang)),
           L(T21["join"]) + ": " + "; ".join("%s: %s (%s%s)" % (
               L(T21[k]), L(T21[k + "_fact"]), words(st, lang), "; " + K[lang].strip() + " " + ", ".join(map(str, cs)) if cs else "") for k, st, cs in NODES21),
           L(T21["centre"]).rstrip(".")]
    for c in CONTOURS:
        m = c["money"][0]
        mixs = ", ".join("%s %d" % (words(st, lang), n) for st, n in mix(c) if n)
        out.append("%s%d %s%s: %s; %s: %s (%s); %s: %s" % (
            K[lang], c["number"], c["name_" + lang], " (%s)" % words("vision", lang) if pl.is_vision(c) else "", L(LOOPS[c["number"]]),
            pl.UI[lang]["taken"].lower(), glue(pl.money_text(m, lang)), words(m["stage"], lang), (L(T21["steps"]) % len(c["steps"])).lower(), mixs))
    out.append(L(T21["cross"]) + ": " + "; ".join("%s%d → %s%d: %s (%s)" % (K[lang], a, K[lang], b, L(wd), words(st, lang)) for _, a, b, st, _, wd in CROSS))
    out += [L(T21["two"]).rstrip("."), L(T21["wheel"]).rstrip("."), L(T21["model"]).rstrip("."), pl.UI[lang]["bank"].rstrip("."),
            (pl.UI[lang]["asof"] % mw.date(lang)).rstrip(".")]
    return glue(". ".join(out) + ".")


def contours_desktop(lang):
    f, X, W, cw = Fig(1200, lang), 44, 1112, 326
    g = (W - 3 * cw) / 2
    y = f.opening(f.L(T21["title"]), f.L(T21["sub"]), X, W, False) + 16
    H = max(contour_card(f, c, 0, 0, cw) for c in CONTOURS)
    G = 78
    col = [X + i * (cw + g) for i in range(3)]
    row = [y + i * (H + G) for i in range(3)]
    place = {1: (0, 0), 2: (1, 0), 3: (2, 0), 4: (2, 1), 5: (2, 2), 6: (1, 2), 7: (0, 2), 8: (0, 1)}
    for c in CONTOURS:
        i, j = place[c["number"]]
        contour_card(f, c, col[i], row[j], cw, H)
    hub21(f, col[1], row[1], cw, H)
    c1, c2, c3 = col
    r1, r2, r3 = row
    # One lane in the middle of each gutter and one in each outer margin. Neighbours are joined straight; the two long
    # links go round the outside (e, h) or up the gutter beside the centre (g), so only b and g cross, once and squarely.
    m1, m2, g1x = r1 + H + G / 2, r2 + H + G / 2, c1 + cw + g / 2
    left, right, low = X - 26, X + W + 26, r3 + H + 30
    mid1, mid3 = c1 + cw / 2, c3 + cw / 2
    paths = {
        "a": ([(c2 - 3, r1 + H / 2), (c1 + cw + 8, r1 + H / 2)], 0),
        "c": ([(c3 - 3, r1 + H / 2), (c2 + cw + 8, r1 + H / 2)], 0),
        "d": ([(mid3, r1 + H + 3), (mid3, r2 - 8)], 0),
        "b": ([(c2 + 60, r1 + H + 3), (c2 + 60, m1), (mid1, m1), (mid1, r2 - 8)], 1),
        "f": ([(mid3, r2 + H + 3), (mid3, m2), (c2 + cw - 60, m2), (c2 + cw - 60, r3 - 8)], 1),
        "g": ([(c2 + 60, r3 - 3), (c2 + 60, m2), (g1x, m2), (g1x, r1 + H - 44), (c1 + cw + 8, r1 + H - 44)], 2),
        "e": ([(c3 + cw + 3, r1 + H / 2), (right, r1 + H / 2), (right, low), (mid1, low), (mid1, r3 + H + 8)], 1),
        "h": ([(X - 3, r3 + H / 2), (left, r3 + H / 2), (left, r1 + H / 2), (X - 8, r1 + H / 2)], 1),
    }
    for letter, a, b, st, kind, wd in CROSS:
        pts, seg = paths[letter]
        f.link(poly(*pts), st, kind)
        (x0, y0), (x1, y1) = pts[seg], pts[seg + 1]
        f.chip((x0 + x1) / 2, (y0 + y1) / 2, letter)
    y = f.head(X, low + 54, f.L(T21["join"]), W) + 26
    h = max(node21(f, n, 0, 0, cw) for n in NODES21)
    for i, n in enumerate(NODES21):
        node21(f, n, col[i], y, cw, h)
    y = cross_list(f, X, y + h + 58, W, 2)
    y = f.para(X, y + 34, f.L(T21["centre"]) + " " + f.L(T21["two"]) + " " + f.L(T21["wheel"]), W, fill=INK)
    y = f.para(X, y + 4, f.L(T21["model"]), W)
    y = f.legend(X, y + 40, W, False, True, ["gate", "taken", "vision"], ("person", "product", "right"))
    return f.finish(y - 2, f.L(T21["title"]), desc21(lang))


def contours_phone(lang):
    f, X, W = Fig(PHONE, lang), 13, 444
    y = f.opening(f.L(T21["title"]), f.L(T21["sub"]), X, W, True) + 26
    h = hub21(f, X, y, W)
    hub21(f, X, y, W, h)
    y = f.head(X, y + h + 44, f.L(T21["join"]), W) + 26
    for n in NODES21:
        y += 14 if n[0] == "school" else 0      # the gate tab clears the contour tabs of the card above
        h = node21(f, n, 0, 0, W)
        node21(f, n, X, y, W, h)
        y += h + 26
    y = f.para(X, y + 14, f.L(T21["centre"]), W, fill=INK) + 4
    for c in CONTOURS:
        h = contour_card(f, c, 0, 0, W)
        contour_card(f, c, X, y, W, h)
        y += h + 12
    y = cross_list(f, X, y + 36, W, 1)
    y = f.para(X, y + 34, f.L(T21["two"]) + " " + f.L(T21["wheel"]), W, fill=INK)
    y = f.para(X, y + 4, f.L(T21["model"]), W)
    y = f.legend(X, y + 40, W, True, True, ["gate", "taken", "vision"], ())
    return f.finish(y - 2, f.L(T21["title"]), desc21(lang))


# ==========================================================================================================
# 22  the person's roads
# ==========================================================================================================
T22 = {
    "title": ("The roads of one person", "Дороги одного человека"),
    "sub": ("Where can a reader go? One trunk for everybody: reader, one account, student, accreditation and diploma. Roles branch off at each point.",
            "Куда может прийти читатель? Ствол один для всех: читатель, один аккаунт, ученик, аккредитация и диплом. Роли отходят от каждой точки."),
    "rule": ("The rule of all roads: pass a course, be accredited and receive a diploma; accreditation is the gate to a role. Today no role opens automatically when a course is bought: each has its own admission.",
             "Правило всех дорог: прошёл курс — получил аккредитацию и диплом; аккредитация открывает вход в роль. Сегодня ни одна роль не открывается автоматически покупкой курса: у каждой свой приём."),
    "topics": ("Roads by subject (Tarot, lucid dreams, operator, art expert, author, engineering) are drawn step by step in the road figures.",
               "Дороги по темам (Таро, осознанные сновидения, оператор, эксперт, автор, инженерия) нарисованы по шагам на рисунках дорог."),
    "pay": ("pay: ", "оплата: "),
}
OWNER = ("owner-stated, not verified", "со слов владельца, не проверено")
TRUNK = (
    {"id": "reader", "stage": "on", "name": ("Reader", "Читатель"),
     "fact": ("reads an article, watches a video, sees a post", "читает статью, смотрит видео, видит пост"),
     "panel": ("Open to a reader", "Открыто читателю"),
     "next": ("on", "person", ("registers once", "регистрируется один раз")),
     "roles": (
         {"stage": "on", "name": ("Dreamer in the school bot", "Сновидец в боте школы"),
          "fact": ("keeps a dream diary; comparison of dreams with events (GFS) is in development", "ведёт дневник снов; сравнение снов с событиями (GFS) в разработке"),
          "pay": (("activity points in Kapusta, an internal balance", "баллы «Капусты» за активность, внутренний баланс"), "built")},
         {"stage": "on", "name": ("Patron", "Меценат"),
          "fact": ("gives to research (" + OWNER[0] + "); gifts are not revenue", "даёт деньги на исследования (" + OWNER[1] + "); дары — не выручка"), "pay": None},
         {"stage": "plan", "name": ("Backer of a launch", "Участник кампании"),
          "fact": ("supports a product at its crowdfunding launch; the first is planned for 12 January 2027", "поддерживает товар на краудфандинге; первая кампания намечена на 12 января 2027"), "pay": None},
     )},
    {"id": "account", "stage": "on", "name": ("One account: ASRP ID", "Один аккаунт: ASRP ID"),
     "fact": ("one registration for all connected products", "одна регистрация на все подключённые продукты"),
     "panel": ("With one account", "С одним аккаунтом"),
     "next": ("built", "money", ("buys a course through the ecosystem payment", "покупает курс через общую оплату")),
     "roles": (
         {"stage": "built", "name": ("Author", "Автор"),
          "fact": ("one author accreditation on asrp.tech for all products (its e-mails are in development); people review and publish", "одна аккредитация автора на asrp.tech для всех продуктов (её письма в разработке); проверяют и публикуют люди"),
          "pay": (("80% to the author", "80 % автору"), "built")},
         {"stage": "built", "name": ("Artist on ASRP.art", "Художник на ASRP.art"),
          "fact": ("a passport of the work, three experts, a certificate, then the sale", "паспорт работы, три эксперта, сертификат, затем продажа"),
          "pay": (("80% to the seller", "80 % продавцу"), "built")},
         {"stage": "dev", "name": ("Client of forecasts", "Клиент прогнозов"),
          "fact": ("a GFS plan and an API key are built; billing and the forecasts are in development", "тариф GFS и ключ API построены; счета и сами прогнозы в разработке"), "pay": None},
     )},
    {"id": "student", "stage": "on", "name": ("Student of the school", "Ученик школы"),
     "fact": ("learns in a group, with homework and curators; 14 courses are on sale", "учится в группе, с домашними заданиями и кураторами; в продаже 14 курсов"),
     "panel": ("Open to a student", "Открыто ученику"),
     "next": ("on", "right", ("finished the course", "окончил курс")),
     "roles": (
         {"stage": "dev", "name": ("Research participant and co-author", "Участник исследований и соавтор"),
          "fact": ("the research tariff: a discount for voluntary consent that can be withdrawn; then an article with a DOI", "исследовательский тариф: скидка за добровольное согласие, которое можно отозвать; затем статья с DOI"), "pay": None},
         {"stage": "plan", "name": ("Member of a team trained together", "Участник команды, которая учится вместе"),
          "fact": ("teams learn to work in step; ASRP.drift is the planned platform", "команды учатся работать согласованно; ASRP.drift — запланированная платформа"), "pay": None},
     )},
    {"id": "gate", "stage": "on", "gate": True, "name": ("Accreditation and diploma", "Аккредитация и диплом"),
     "fact": ("ASRP accredits the graduate and issues a diploma (" + OWNER[0] + "); the serial number is planned",
              "ASRP аккредитует выпускника и выдаёт диплом (" + OWNER[1] + "); серийный номер в планах"),
     "panel": ("After accreditation: roles", "После аккредитации: роли"),
     "next": None,
     "roles": (
         {"stage": "plan", "name": ("Certified operator of crystals", "Сертифицированный оператор кристаллов"),
          "fact": ("checks every DAAT crystal before the sale; the certification programme is planned", "проверяет каждый кристалл DAAT перед продажей; программа сертификации в планах"),
          "pay": (("the operator's share, not set", "доля оператора, размер не установлен"), "plan")},
         {"stage": "built", "name": ("Expert on ASRP.art", "Эксперт ASRP.art"),
          "fact": ("reviews a work blind, with two other experts; checks rules and documents", "оценивает работу вслепую вместе с двумя другими экспертами; проверяет правила и документы"),
          "pay": (("payment to the expert", "оплата эксперту"), "plan")},
         {"stage": "plan", "name": ("Teacher and mentor", "Преподаватель и наставник"),
          "fact": ("helps with homework, teaches, gives lectures", "помогает с домашними заданиями, ведёт занятия, читает лекции"), "pay": None},
         {"stage": "plan", "name": ("UAP engineer", "Инженер UAP"),
          "fact": ("the course is in development; then ASRP projects and tenders", "курс в разработке; затем проекты ASRP и тендеры"),
          "pay": (("contracts; none exists", "контракты; их пока нет"), "plan")},
         {"stage": "plan", "name": ("Dance specialist of ASRP.dance", "Специалист ASRP.dance"),
          "fact": ("checks and teaches certified protocols of movement", "проверяет сертифицированные протоколы движения и учит им"), "pay": None},
         {"stage": "plan", "name": ("Specialist in states of mind for GMS", "Специалист по состояниям сознания в GMS"),
          "fact": ("assesses states, art or movement in the projects of the network", "оценивает состояния, искусство или движение в проектах сети"), "pay": None},
     )},
)


def role_rows(f, r, w):
    rows = [(ln, INK, 700) for ln in wrap(f.L(r["name"]), FS, w - 2 * PAD, True)]
    rows += [(ln, MUTED, 400) for ln in wrap(f.L(r["fact"]), FS, w - 2 * PAD)]
    pay = wrap(f.L(r["pay"][0]) + " ·" + mw.NB + words(r["pay"][1], f.lang).replace(" ", mw.NB), FS, w - 2 * PAD - 22) if r["pay"] else []
    return rows, pay


def role_card(f, r, x, y, w, h=None):
    """A role: name, what the person does, where the pay comes from (a coin and its own stage), then the stage of the role."""
    rows, pay = role_rows(f, r, w)
    need = LEAD * (len(rows) + len(pay) + 1) + 23 + (4 if pay else 0)
    if h is None:
        return need
    f.card(x, y, w, rows + [("", MUTED, 400)] * len(pay) + [(None, r["stage"], 0)], r["stage"], h)
    ty = y + 25 + LEAD * len(rows) + 4
    if pay:
        f.mark(x + PAD + 7, ty - 5.5, "money")
    for ln in pay:
        f.t(x + PAD + 22, ty, ln, FS, INK)
        ty += LEAD
    return need


def trunk_h(f, t, w):
    return 24 * len(wrap(f.L(t["name"]), 18, w - 2 * PAD, True)) + LEAD * (len(wrap(f.L(t["fact"]), FS, w - 2 * PAD)) + 1) + 26


def trunk_card(f, t, x, y, w, num):
    h = trunk_h(f, t, w)
    gate = t.get("gate")
    f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='%s'/>"
                 % (f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL_HI, INK if gate else COLOR[t["stage"]], 2.6 if gate else 2.2))
    if gate:
        f.gate_tab(x + w - 12, y - 5)
    ty = y + 28
    for ln in wrap(f.L(t["name"]), 18, w - 2 * PAD, True):
        f.t(x + PAD, ty, ln, 18, INK, "start", 700)
        ty += 24
    ty -= 2
    for ln in wrap(f.L(t["fact"]), FS, w - 2 * PAD):
        f.t(x + PAD, ty, ln, FS, MUTED)
        ty += LEAD
    f.stage(x + PAD, y + h - 14, t["stage"])
    f.number(x + 4, y - 4, num)
    return h


def desc22(lang):
    L = lambda p: glue(p[0 if lang == "en" else 1])  # noqa: E731
    out = [L(T22["sub"])]
    for i, t in enumerate(TRUNK):
        s = "%d. %s (%s; %s)" % (i + 1, L(t["name"]), L(t["fact"]), words(t["stage"], lang))
        if t["next"]:
            s += " → %s (%s)" % (L(t["next"][2]), words(t["next"][0], lang))
        roles = "; ".join("%s (%s; %s%s)" % (L(r["name"]), L(r["fact"]), (L(T22["pay"]) + L(r["pay"][0]) + ", " + words(r["pay"][1], lang) + "; ") if r["pay"] else "",
                                             words(r["stage"], lang)) for r in t["roles"])
        out.append(s + ". " + L(t["panel"]) + ": " + roles)
    out += [L(T22["rule"]).rstrip("."), L(T22["topics"]).rstrip("."), (pl.UI[lang]["asof"] % mw.date(lang)).rstrip(".")]
    return glue(". ".join(out) + ".")


def roads_desktop(lang):
    f, X, W = Fig(1200, lang), 24, 1152
    y = f.opening(f.L(T22["title"]), f.L(T22["sub"]), X, W, False) + 26
    tw, px = 300, X + 300 + 46
    pw = X + W - px
    cols, gap = 3, 14
    cw = (pw - 2 * 16 - (cols - 1) * gap) / cols
    prev = None
    for i, t in enumerate(TRUNK):
        hs = [role_card(f, r, 0, 0, cw) for r in t["roles"]]
        rows = [max(hs[k:k + cols]) for k in range(0, len(hs), cols)]
        th = trunk_h(f, t, tw)
        ph = max(48 + sum(rows) + gap * (len(rows) - 1) + 16, th)
        f.panel(px, y, pw, ph)
        f.t(px + 16, y + 30, f.L(t["panel"]), 18, TEAL, "start", 700)
        for k, r in enumerate(t["roles"]):
            role_card(f, r, px + 16 + (k % cols) * (cw + gap), y + 48 + sum(rows[:k // cols]) + gap * (k // cols), cw, rows[k // cols])
        trunk_card(f, t, X, y, tw, i + 1)
        f.link(poly((X + tw + 4, y + th / 2), (px - 9, y + th / 2)), None, None)
        if prev:
            st, kind, wd = prev[1]
            x = X + 34
            f.link(poly((x, prev[0] + 3), (x, y - 8)), st, kind)
            k = len(wrap(f.L(wd), FS, tw - 70))
            f.caption(x + 14, (prev[0] + y) / 2 - k * LEAD / 2 + 3, f.L(wd), st, kind, tw - 50)
        prev = (y + th, t["next"])
        y += ph + 22
        if t["next"] and ph + 22 - th < 92:      # room for the caption of the trunk link
            y += 92 - (ph + 22 - th)
    y = f.para(X, y + 22, f.L(T22["rule"]), W, fill=INK)
    y = f.para(X, y + 4, f.L(T22["topics"]), W)
    y = f.legend(X, y + 40, W, False, True, ["gate", "taken"])
    return f.finish(y - 2, f.L(T22["title"]), desc22(lang))


def roads_phone(lang):
    f, X, W = Fig(PHONE, lang), 13, 444
    y = f.opening(f.L(T22["title"]), f.L(T22["sub"]), X, W, True) + 26
    for i, t in enumerate(TRUNK):
        y += trunk_card(f, t, X, y, W, i + 1)
        top = y + 14                                  # the roles of this point: a panel to the right of the trunk line
        yy = top + 44
        f.t(X + 64, top + 28, f.L(t["panel"]), 18, TEAL, "start", 700)
        for r in t["roles"]:
            h = role_card(f, r, 0, 0, W - 76)
            role_card(f, r, X + 64, yy, W - 76, h)
            yy += h + 10
        f.panel(X + 52, top, W - 52, yy - top + 2)
        if t["next"]:
            st, kind, wd = t["next"]
            nxt = f.caption(X + 44, yy + 34, f.L(wd), st, kind, W - 60)
            f.link(poly((X + 26, y + 2), (X + 26, nxt - 2)), st, kind)
            y = nxt + 6
        else:
            y = yy + 2
    y = f.para(X, y + 30, f.L(T22["rule"]), W, fill=INK)
    y = f.para(X, y + 4, f.L(T22["topics"]), W)
    y = f.legend(X, y + 40, W, True, True, ["gate", "taken"])
    return f.finish(y - 2, f.L(T22["title"]), desc22(lang))


# ==========================================================================================================
# 23  the research roots
# ==========================================================================================================
T23 = {
    "title": ("The research roots of ASRP", "Исследовательские корни ASRP"),
    "sub": ("What stands behind the courses and the products? Two roots (dreams; the hyperbolic field with one emitter family), the UAP hub beside them. Research is where every row starts; the school is where a study becomes a course.",
            "Что стоит за курсами и товарами? Два корня (сны; гиперболическое поле с одним семейством излучателей), рядом узел UAP. С исследований начинается каждая строка; в школе исследование становится курсом."),
    "cols": (("Works and articles", "Работы и статьи"), ("Applications and rights", "Заявки и права"),
             ("School courses", "Курсы школы"), ("Products and systems", "Продукты и системы")),
    "contours": ("contours", "контуры"), "meets": ("meets at", "встречи"),
    "status": ("All results are preliminary; no study confirms the effect of any product. Reading a row from left to right means a shared subject, not a proof.",
               "Все результаты предварительные; ни одно исследование не подтверждает действие какого-либо товара. Строка слева направо означает общую тему, а не доказательство."),
    "meet": ("Where the roots meet: hypotheses only", "Где корни встречаются: только гипотезы"),
    "after": ("After every course: accreditation and a diploma.", "После каждого курса — аккредитация и диплом."),
    "names": ("The channel numbers 17, 19 and 21 are ASRP's own naming scheme that follows the Tree of Life numbering described in article 002; it is not a physical claim.",
              "Номера каналов 17, 19 и 21 — собственная схема названий ASRP, которая следует нумерации каналов Древа жизни, описанной в статье 002; это не физическое утверждение."),
}
NO_PATENT = ("under examination, no patent granted", "на экспертизе, патент не выдан")
WRITING = ("on sale, the programme is being written", "в продаже, программа пишется")
LANES = (
    {"id": "dreams", "name": ("Root 1. Dreams", "Корень 1. Сны"), "contours": (4, 6, 7),
     "cells": (
         ((None, ("2023: inducing lucid dreams", "2023: как вызвать осознанный сон"), ("self-reports, no EEG", "самоотчёты, без ЭЭГ")),
          (None, ("2023: Banchenko-Market", "2023: «Рынок-Банченко»"), ("an economic concept", "экономическая концепция")),
          (None, ("2024: dream synchronisation", "2024: синхронизация сновидений"), ("no comparison group", "без группы сравнения")),
          (None, ("2024: forecasting", "2024: прогнозирование"), ("no statistically significant result", "статистически значимого результата нет")),
          (None, ("2024: stress diagnostics", "2024: диагностика стресса"), ("the first step before dream work", "первый шаг перед работой со снами")),
          (None, ("2025: architecture of GMS and GFS", "2025: архитектура GMS и GFS"), ("a design, not deployed", "проект, не развёрнут"))),
         ((None, ("Application KZ 2025/1096.1 (GFS)", "Заявка KZ 2025/1096.1 (GFS)"), NO_PATENT),
          (None, ("Copyright of 2018", "Авторское право 2018 года"), ("protects a text, not a system", "защищает текст, а не систему"))),
         (("on", ("Lucid Dreams", "«Осознанные сновидения»"), ("built on the 2023 paper", "построен на статье 2023 года")),),
         (("on", ("School bot", "Бот школы"), ("the dream diary", "дневник снов")),
          ("built", ("Kapusta", "«Капуста»"), ("an internal balance, no token", "внутренний баланс, без токена")),
          ("dev", ("GFS", "GFS"), ("no accuracy is claimed", "точность не заявлена")),
          ("plan", ("GMS database and ASRP.exchange", "База GMS и ASRP.exchange"), ("", ""))),
     )},
    {"id": "field", "name": ("Root 2. The hyperbolic field: one emitter family", "Корень 2. Гиперболическое поле: одно семейство излучателей"), "contours": (1, 2, 7, 8),
     "cells": (
         ((None, ("Theory: hypercomplex numbers, Finsler geometry", "Теория: гиперкомплексные числа, финслерова геометрия"), ("a hypothesis", "гипотеза")),
          (None, ("Article 002", "Статья 002"), ("a review essay; the Tree of Life channels", "обзорное эссе; каналы Древа жизни")),
          (None, ("Blood plasma, January–February 2026", "Плазма крови, январь–февраль 2026"), ("no effect is confirmed", "действие не подтверждено")),
          (None, ("Yeast, April 2026", "Дрожжи, апрель 2026"), ("ASRP's laboratory in Moldova (" + OWNER[0] + "); no reproducible effect yet", "лаборатория ASRP в Молдове (" + OWNER[1] + "); воспроизводимого эффекта пока нет")),
          (None, ("Plants, pilots of May–June 2026", "Растения, пилоты мая–июня 2026"), ("designed, no results", "опыт спланирован, результатов нет")),
          (None, ("Article 003, July 2026", "Статья 003, июль 2026"), ("a signal that needs a larger sample, not a proof", "сигнал, которому нужна бóльшая выборка, а не доказательство"))),
         ((None, ("Application KZ 2025/1095.1 (field system)", "Заявка KZ 2025/1095.1 (полевая система)"), NO_PATENT),),
         (("on", ("Extrasensory Perception", "«Экстрасенсорика»"), ("for the operator: this course or Artifacts, being decided", "для оператора: этот курс или «Артефакты», решается")),
          ("on", ("Artifacts", "«Артефакты»"), WRITING),
          ("on", ("Finsler Geometry", "«Финслерова геометрия»"), WRITING)),
         (("dev", ("DAAT crystal", "Кристалл DAAT"), ("its own study is designed, no results", "своё исследование спланировано, результатов нет")),
          ("dev", ("Channel 19 chocolate", "Шоколад «Канал 19»"), ("carries the channel number as a name", "несёт номер канала как название")),
          ("plan", ("Emitter programmes", "Программы излучателя"), ("a planned study", "исследование в планах"))),
     )},
    {"id": "uap", "name": ("The UAP hub", "Узел UAP"), "contours": (5,),
     "cells": (
         (("on", ("Open UAP study", "Открытое исследование UAP"), ("11 tracks; one group session, descriptive results", "11 направлений; одна групповая сессия, результаты описательные")),
          (None, ("Two interviews of 2025", "Два интервью 2025 года"), ("in ASRP.media", "в ASRP.media"))),
         ((None, ("No patent application", "Патентных заявок нет"), ("", "")),),
         (("dev", ("UAP Reverse Engineering", "«Реверс-инжиниринг UAP»"), ("not on sale yet", "пока не в продаже")),),
         (("plan", ("Projects and contracts", "Проекты и контракты"), ("for accredited engineers; no contract exists", "для аккредитованных инженеров; контрактов нет")),),
     )},
    {"id": "beside", "name": ("Beside the roots: body and art", "Рядом с корнями: тело и искусство"), "contours": (2, 6, 7),
     "cells": (
         ((None, ("Article 001: Inspira-X", "Статья 001: Inspira-X"), ("no comparison group; not a clinical validation", "без группы сравнения; не клиническая проверка")),
          (None, ("Study of the reaction to art", "Исследование реакции на искусство"), ("closed, no results", "закрытое, результатов нет"))),
         ((None, ("Applications KZ 2025/0914.1 (Inspira-X) and KZ 2025/0592.1 (art)", "Заявки KZ 2025/0914.1 (Inspira-X) и KZ 2025/0592.1 (искусство)"), ("no patent granted", "патенты не выданы")),),
         (("on", ("Breathing Practices", "«Дыхательные практики»"), WRITING),),
         (("dev", ("Inspira-X", "Inspira-X"), ("a breathing trainer; campaign planned for 13 April 2027", "дыхательный тренажёр; кампания намечена на 13 апреля 2027")),
          ("built", ("ASRP.art", "ASRP.art"), ("review of rules and documents", "проверка правил и документов")),
          ("plan", ("ASRP.drift", "ASRP.drift"), ("", ""))),
     )},
)
# (number, lane, lane, words)
MEET = ((1, "dreams", "field", ("Dreams and the field: the forecasting paper offers the brain as an antenna for the field; not tested",
                                 "Сны и поле: статья о прогнозировании предлагает мозг как антенну для поля; не проверено")),
        (2, "field", "uap", ("The field and UAP: that the two lines converge is the project's own statement; not verified",
                             "Поле и UAP: то, что две линии сходятся, — утверждение самого проекта; не проверено")),
        (3, "dreams", "uap", ("Dreams and UAP: they meet only in the long-term vision; today they share no data and no product",
                              "Сны и UAP: встречаются только в долгосрочном видении; сегодня у них нет общих данных и общего продукта")))


def lane_head(f, ln, x, y, w, h=None):
    name = wrap(f.L(ln["name"]), 18, w - 2 * PAD, True)
    per = max(1, int((w - 2 * PAD) // 40))
    need = 24 * len(name) + 20 + LEAD + 12
    if h is None:
        return need
    f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='2'/>" % (f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL_HI, INK))
    ty = y + 30
    for s in name:
        f.t(x + PAD, ty, s, 18, INK, "start", 700)
        ty += 24
    ty += 12
    cw_ = f.L(T23["contours"])
    f.t(x + PAD, ty, cw_, FS, MUTED)
    bx = x + PAD + text_width(cw_, FS) + 22
    for k, n in enumerate(ln["contours"]):
        f.badge(bx + k * 31, ty - 5.5, n)
    meets = [n for n, a, b, _ in MEET if ln["id"] in (a, b)]
    if meets:
        mw_ = f.L(T23["meets"])
        mx = x + w - PAD - 30 * len(meets) - text_width(mw_, FS) - 8
        f.t(mx, ty, mw_, FS, MUTED)
        for k, n in enumerate(meets):
            f.chip(x + w - PAD - 30 * (len(meets) - k) + 16, ty - 5.5, str(n))
    return need


def balanced(f, works, w):
    """Cut a list of rows into two columns of the nearest heights."""
    cut = min(range(1, len(works)), key=lambda k: abs(f.items_h(works[:k], w) - f.items_h(works[k:], w))) if len(works) > 1 else 1
    return works[:cut], works[cut:]


def meet_list(f, x, y, w):
    y = f.head(x, y, f.L(T23["meet"]), w) + 30
    for n, _, _, wd in MEET:
        f.chip(x + 12, y - 5.5, str(n))
        for s in wrap(f.L(wd), FS, w - 36):
            f.t(x + 36, y, s, FS, MUTED)
            y += LEAD
        y += 8
    return y - 8


def desc23(lang):
    L = lambda p: glue(p[0 if lang == "en" else 1])  # noqa: E731
    out = [L(T23["sub"])]
    for ln in LANES:
        cells = []
        for head, cell in zip(T23["cols"], ln["cells"]):
            cells.append(L(head) + ": " + ", ".join(
                L(n) + (" (%s)" % "; ".join([L(d)] * bool(L(d)) + ([words(st, lang)] if st else [])) if L(d) or st else "") for st, n, d in cell))
        out.append("%s (%s %s): %s" % (L(ln["name"]), L(T23["contours"]), ", ".join(str(n) for n in ln["contours"]), "; ".join(cells)))
    out.append(L(T23["meet"]) + ": " + "; ".join(L(wd) for _, _, _, wd in MEET))
    out += [L(T23["after"]).rstrip("."), L(T23["names"]).rstrip("."), L(T23["status"]).rstrip("."), (pl.UI[lang]["asof"] % mw.date(lang)).rstrip(".")]
    return glue(". ".join(out) + ".")


def roots_desktop(lang):
    f, X, gap = Fig(1200, lang), 24, 12
    y = f.opening(f.L(T23["title"]), f.L(T23["sub"]), X, 1152, False) + 30
    ws = (446, 204, 246, 220)
    xs = [X + sum(ws[:i]) + gap * i for i in range(4)]
    heads = [wrap(f.L(head), FS, ws[i] - 30, True) for i, head in enumerate(T23["cols"])]
    for i, rows in enumerate(heads):
        for k, ln_ in enumerate(rows):
            f.t(xs[i] + (26 if i else 0), y + k * LEAD, ln_, FS, TEAL, "start", 700)
        if i:
            f.link(poly((xs[i] - 2, y - 5.5), (xs[i] + 16, y - 5.5)), None, None)
    y += LEAD * max(map(len, heads)) + 2
    half = (ws[0] - 2 * PAD - 16) / 2
    for ln in LANES:
        # the lane: its name, the numbers of its meeting points and its contours on one line, then four cells
        name = wrap(f.L(ln["name"]), 18, ws[0] + ws[1] - 190, True)
        for k, s in enumerate(name):
            f.t(X, y + 24 + 24 * k, s, 18, INK, "start", 700)
        meets = [n for n, a, b, _ in MEET if ln["id"] in (a, b)]
        if meets:
            mx = X + text_width(name[-1], 18, True) + 22
            mw_ = f.L(T23["meets"])
            f.t(mx, y + 24 * len(name), mw_, FS, MUTED)
            for k, n in enumerate(meets):
                f.chip(mx + text_width(mw_, FS) + 20 + k * 30, y + 24 * len(name) - 5.5, str(n))
        cw_ = f.L(T23["contours"])
        f.t(xs[3], y + 24, cw_, FS, MUTED)
        for k, n in enumerate(ln["contours"]):
            f.badge(xs[3] + text_width(cw_, FS) + 22 + k * 31, y + 18.5, n)
        hy = y + 24 * len(name) + 12
        parts = balanced(f, ln["cells"][0], half)
        hs = [max(f.items_h(c, half) for c in parts)] + [f.items_h(c, w - 2 * PAD) for c, w in zip(ln["cells"][1:], ws[1:])]
        h = max(hs) + 2 * PAD - 6
        for i, (c, w) in enumerate(zip(ln["cells"], ws)):
            f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='%s'/>" % (
                f1(xs[i]), f1(hy), f1(w), f1(h), RADIUS, PANEL if i else PANEL_HI, LINE if i else INK, "1.2" if i else "2.2"))
            if i:
                f.items(xs[i] + PAD, hy + PAD + 12, w - 2 * PAD, c)
        for k, c in enumerate(parts):
            f.items(xs[0] + PAD + k * (half + 16), hy + PAD + 12, half, c)
        y = hy + h + 14
    y -= 14
    # under the column of courses: what a finished course gives
    note = wrap(f.L(T23["after"]), FS, ws[2] - 2 * PAD)
    f.link(poly((xs[2] + 34, y + 3), (xs[2] + 34, y + 18)), None, None)
    f.card(xs[2], y + 26, ws[2], [(t, INK, 400) for t in note], None, gate=True)
    y += 28 + LEAD * len(note) + 4
    # the meeting points stand in the room to the left of the band's foot
    y1 = meet_list(f, X, y - 28 - LEAD * len(note) - 4 + 46, xs[2] - X - 30)
    half = (1152 - 40) / 2
    y2 = f.para(X + half + 40, y + 13 + 58, f.L(T23["status"]), half, fill=INK)
    y3 = f.para(X + half + 40, y2 + 8, f.L(T23["names"]), half)
    y2 = y1 + LEAD
    y = f.legend(X, max(y2, y3) + 28, 1152, False, False, ["dash", "gate"], (), samples=False)
    return f.finish(y - 2, f.L(T23["title"]), desc23(lang))


def roots_phone(lang):
    f, X, W = Fig(PHONE, lang), 13, 444
    y = f.opening(f.L(T23["title"]), f.L(T23["sub"]), X, W, True) + 24
    for ln in LANES:
        h = lane_head(f, ln, 0, 0, W)
        lane_head(f, ln, X, y, W, h)
        y += h + 10
        for i, (head, c) in enumerate(zip(T23["cols"], ln["cells"])):
            ih = f.items_h(c, W - 28 - 2 * PAD)
            hh = 34 + ih + PAD
            f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='%s'/>"
                         % (f1(X + 28), f1(y), f1(W - 28), f1(hh), RADIUS, PANEL if i else PANEL_HI, LINE if i else INK, 1.2 if i else 2.2))
            f.t(X + 28 + PAD, y + 26, f.L(head), FS, TEAL, "start", 700)
            f.items(X + 28 + PAD, y + 30 + 22, W - 28 - 2 * PAD, c)
            f.under.append("<path d='M%s,%s V%s H%s' fill='none' stroke='%s' stroke-width='1.6'/>" % (f1(X + 12), f1(y - 10), f1(y + 20), f1(X + 28), MUTED))
            y += hh + 10
        y += 16
    note = wrap(f.L(T23["after"]), FS, W - 2 * PAD)
    f.card(X, y + 8, W, [(s, INK, 400) for s in note], None, gate=True)
    y = meet_list(f, X, y + 8 + f.card_h(note) + 44, W)
    y = f.para(X, y + 40, f.L(T23["status"]), W, fill=INK)
    y = f.para(X, y + 8, f.L(T23["names"]), W)
    y = f.legend(X, y + 44, W, True, False, ["dash", "gate"], (), samples=False)
    return f.finish(y - 2, f.L(T23["title"]), desc23(lang))


# ==========================================================================================================
# 24  all projects on one map
# ==========================================================================================================
T24 = {
    "title": ("All projects of ASRP on one map", "Все проекты ASRP на одной карте"),
    "sub": ("What does ASRP consist of? The five stations of the money wheel, every project at its station. Research comes first: it is the centre, everything starts there. Under the stations: what is being built, the money from outside and what keeps the work going.",
            "Из чего состоит ASRP? Пять станций колеса денег, каждый проект стоит на своей станции. Первыми идут исследования: это центр, отсюда всё начинается. Под станциями: то, что строится, деньги извне и то, что обеспечивает работу."),
    "notes": (("where a person first meets ASRP", "где человек впервые встречает ASRP"),
              ("asrp.tech: one registration, then every product", "asrp.tech: одна регистрация, затем любой продукт"),
              ("what a person can buy or support", "что человек может купить или поддержать"),
              ("one checkout for every sale", "одна касса для каждой продажи"),
              ("the centre: everything starts here. 14 studies, 5 public; all results are preliminary", "центр: отсюда всё начинается. 14 исследований, 5 открытых; все результаты предварительные")),
    "station": ("station %d", "станция %d"),
    "back": ("back to research, station 5", "обратно к исследованиям, станция 5"),
    "rule": (("course", "курс"), ("accreditation and diploma", "аккредитация и диплом"), ("role", "роль")),
    "rule_word": ("The rule of the school", "Правило школы"),
    "gms": ("What ASRP is building: the Global Mental System (GMS)", "Что строит ASRP: Global Mental System (GMS)"),
    "gms_note": ("A network of people and their states of mind; GFS is one of its subprojects. A design, not deployed: only the entrance runs. The entrance is a source of attention (station 1); ASRP.exchange and GFS are planned points of sale (station 3).",
                 "Сеть людей и состояний их сознания; GFS — один из её подпроектов. Это проект, сеть не развёрнута: работает только вход. Вход — источник внимания (станция 1); ASRP.exchange и GFS — будущие точки продажи (станция 3)."),
    "parts": ("How a record is meant to move", "Как должна двигаться запись"), "inside": ("Projects inside the network", "Проекты внутри сети"),
    "vision": ("The economy of states of mind (contour 6): a recorded state has an author and can be licensed, and a fee on each exchange pays for basic science. The idea comes from the Banchenko-Market paper of 2023. No token and no marketplace exists.",
               "Экономика сознания (контур 6): у записанного состояния есть автор, его можно лицензировать, а комиссия с каждого обмена оплачивает фундаментальную науку. Идея взята из статьи «Рынок-Банченко» 2023 года. Ни токена, ни площадки не существует."),
    "nature": ("What ASRP is building: monitoring of nature", "Что строит ASRP: наблюдение за природой"),
    "nature_note": ("a separate project: outside GMS and the contours", "отдельный проект: вне GMS и вне контуров"),
    "outside": ("Money from outside", "Деньги извне"),
    "outside_note": ("for research and first batches; gifts and grants are not sales", "на исследования и первые партии; дары и гранты — не продажи"),
    "ops": ("Operations and knowledge", "Управление и знания"),
    "ops_note": ("not sold; they support every station", "не продаются; помогают на каждой станции"),
    "key": ("The eight contours: the numbered tabs on the cards", "Восемь контуров: номерные метки на карточках"),
    "key_note": ("A circle with a number is a station of the money wheel (figure 19). A tab with a number is a contour of the founder's model (figure 21): it stands on every project the contour passes through.",
                 "Круг с номером — станция колеса денег (рисунок 19). Метка с номером — контур из модели основателя (рисунок 21): она стоит на каждом проекте, через который проходит контур."),
    "earn80": ("80% of each sale goes to the author or seller", "80 % с каждой продажи получает автор или продавец"),
    "more": ("The roads of a person are on figure 22, the research behind the courses and goods on figure 23.",
             "Дороги человека — на рисунке 22, исследования за курсами и товарами — на рисунке 23."),
}
ORDER24 = (4, 0, 1, 2, 3)      # research first: the centre; the circle of the wheel is the same
ARC_KIND24 = ("person", "person", "money", "money", "product")


def G(gid, name, stage, contours=(), fact=None, items=(), money=None, gate=False):
    return {"id": gid, "name": name, "stage": stage, "contours": contours, "fact": fact, "items": items, "money": money, "gate": gate}


def _f(nid):
    return (mw.fact(nid, "en"), mw.fact(nid, "ru"))


def _n(nid):
    return (mw.name(nid, "en"), mw.name(nid, "ru"))


PRICE = tuple(mw.evidence("price", lang) for lang in ("en", "ru"))
PATRONS = tuple("%s %s; %s. %s" % (mw.money(165000, "USD", lang, True), mw.EDGE["L27"]["amount"]["unit_" + lang], OWNER[i],
                                   ("Gifts, not revenue.", "Это дары, а не выручка.")[i]) for i, lang in enumerate(("en", "ru")))
BANDS = (
    (G("media", ("ASRP.media and its channels", "ASRP.media и каналы"), "on", (2, 3, 7), None, (
        ("on", ("ASRP.media", "ASRP.media"), _f("media")),
        ("on", _n("social"), ("", "")),
        ("on", ("Press archive", "Архив прессы"), _f("press")),
        ("on", _n("geo"), _f("geo")))),
     G("journal", _n("journal"), "on", (2, 8),
       ("ASRP's own journal: 3 articles with DOI. Here a study becomes a publication.",
        "Собственный журнал ASRP: 3 статьи с DOI. Здесь исследование становится публикацией.")),
     G("bot", ("School bot with the dream diary", "Бот школы с дневником снов"), "on", (4,),
       ("A dream diary in Telegram and the way to the courses; the only running entrance to the Global Mental System.",
        "Дневник снов в Telegram и путь к курсам; единственный работающий вход в Global Mental System."))),
    (G("id", _n("asrp_id"), "on", (),
       ("One registration for the media, the journal, the school, the bot and ASRP.art.",
        "Одна регистрация для СМИ, журнала, школы, бота и ASRP.art.")),
     G("accreditation", ("Author accreditation", "Аккредитация автора"), "dev", (),
       ("One application for all products; e-mails to new applicants are in development.",
        "Одна заявка на все продукты; письма новым заявителям в разработке.")),
     G("banners", ("Banners, coupons and tags", "Баннеры, купоны и метки"), "on", (3, 7),
       ("A banner leads from an article or a course to another product; counting its sales is in development.",
        "Баннер ведёт со статьи или курса к другому продукту; учёт его продаж в разработке."))),
    (G("shop", ("ASRP shop and goods", "Магазин ASRP и товары"), "dev", (1, 2, 3, 7), None, (
        ("dev", ("DAAT crystal", "Кристалл DAAT"), ("campaign planned for 12 January 2027", "кампания намечена на 12 января 2027")),
        ("dev", ("“Channel 19” chocolate", "Шоколад «Канал 19»"), ("no date", "без даты")),
        ("dev", ("Tarot study cards", "Учебные карты Таро"), ("June 2027", "июнь 2027")),
        ("plan", ("Full Tarot deck", "Полная колода Таро"), ("", "")),
        ("dev", ("“Thirty Mornings” dream diary", "Дневник снов «Тридцать утр»"), ("", "")),
        ("dev", ("Inspira-X", "Inspira-X"), ("a breathing trainer; campaign planned for 13 April 2027", "дыхательный тренажёр; кампания намечена на 13 апреля 2027")),
        ("dev", ("ASRP.art prints", "Принты ASRP.art"), ("2 March 2027", "2 марта 2027")),
        ("dev", ("Pages or files exist", "Есть страницы или файлы"), ("“Bench cards”, emitter audio programs, the “Same Night” app", "«Карты для стенда», аудиопрограммы излучателя, приложение «Та же ночь»")),
        ("plan", ("Embedded kit", "Набор по встроенным системам"), ("September 2027", "сентябрь 2027")),
        ("plan", ("Four books, honey, “living water”", "Четыре книги, мёд, «живая вода»"), ("no date", "без даты"))),
        (("DAAT crystal: USD 3,500, " + PRICE[0], "Кристалл DAAT: 3 500 долларов, " + PRICE[1]), "dev")),
     G("school", _n("school"), "on", (1, 2, 4, 5),
       ("Of the 14 courses on sale, 4 have a finished programme; the programmes of the other 10 are still being written. ASRP accredits the graduate and issues a diploma (" + OWNER[0] + "); the serial number is planned.",
        "Из 14 курсов в продаже программа готова у 4, у остальных 10 она ещё пишется. ASRP аккредитует выпускника и выдаёт диплом (" + OWNER[1] + "); серийный номер в планах."), (
        ("on", ("Consciousness and practice", "Сознание и практика"),
         ("Lucid Dreams; Tarot: Semiotics and Hermeneutics; Extrasensory Perception; Artifacts", "«Осознанные сновидения»; «Таро: семиотика и герменевтика»; «Экстрасенсорика»; «Артефакты»")),
        ("on", ("Body", "Тело"), ("Breathing Practices; Bodybuilding for Women", "«Дыхательные практики»; «Бодибилдинг для женщин»")),
        ("on", ("Engineering and science", "Инженерия и наука"),
         ("Embedded Systems; Microelectronics; RTOS and Embedded OS; Communication Protocols and Telemetry; Robotics; Security, SSH and Debugging; AI Agents; Finsler Geometry",
          "«Встроенные системы»; «Микроэлектроника»; «RTOS и встраиваемые ОС»; «Протоколы связи и телеметрия»; «Робототехника»; «Безопасность, SSH и отладка»; «ИИ-агенты»; «Финслерова геометрия»")),
        ("dev", ("Research tariff", "Исследовательский тариф"), ("a discount for voluntary consent that can be withdrawn", "скидка за добровольное согласие, которое можно отозвать")),
        ("on", ("Training for company teams", "Обучение команд компаний"), ("by request", "по запросу")),
        ("plan", ("Certified operator", "Сертифицированный оператор"), ("a role for a graduate who checks crystals", "роль выпускника, который проверяет кристаллы"))),
       ((_f("school")[0] + ", " + PRICE[0], _f("school")[1] + ", " + PRICE[1]), "on"), gate=True),
     G("art", _n("art"), "built", (6,),
       ("a passport of the work; three experts check rules and documents", "паспорт работы; три эксперта проверяют правила и документы"),
       (), (("sale of a work", "продажа работы"), "built")),
     G("reading", _n("reading"), "built", (2, 3), _f("reading"), (), (("paid access", "платный доступ"), "built")),
     G("donate", _n("donate"), "on", (), None, (), (("a reader supports an author", "читатель поддерживает автора"), "on"))),
    (G("payment", _n("payment"), "built", (), _f("payment")),),
    (G("dreams", ("Dreams and forecasting", "Сны и прогнозирование"), "on", (4, 6),
       ("Six papers of 2023–2025, from lucid dreams to the design of GMS and GFS. No accuracy of forecasts is claimed.",
        "Шесть статей 2023–2025 годов, от осознанных снов до проекта GMS и GFS. Точность прогнозов не заявлена.")),
     G("field", ("The hyperbolic field", "Гиперболическое поле"), "on", (1, 2, 7, 8), None, (
         ("on", ("Blood plasma, yeast", "Плазма крови, дрожжи"), ("pilots; no effect is confirmed", "пилоты; действие не подтверждено")),
         ("plan", ("Agriculture, plants, fish caviar, DAAT crystal, emitter programmes", "Агро, растения, икра рыб, кристалл DAAT, программы излучателя"),
          ("no results", "результатов нет")))),
     G("uap", ("UAP study and the engineering course", "Исследование UAP и инженерный курс"), "on", (5,), None, (
         ("on", ("Open UAP study", "Открытое исследование UAP"), ("11 tracks; claims are hypotheses", "11 направлений; утверждения — гипотезы")),
         ("dev", ("Course “UAP Reverse Engineering”", "Курс «Реверс-инжиниринг UAP»"), ("not on sale yet", "пока не продаётся")))),
     G("rights", ("Applications, rights and further studies", "Заявки, права и другие исследования"), None, (2, 6), None, (
         (None, ("7 patent applications in 6 families", "7 патентных заявок в 6 семействах"), ("none granted", "патенты не выданы")),
         (None, ("3 US copyright registrations", "3 регистрации авторского права США"), ("works, not patents", "произведения, а не патенты")),
         (None, ("Inspira-X study; study of the reaction to art", "Исследование Inspira-X; исследование реакции на искусство"), ("", "")),
         (None, ("Designs on paper", "Проекты на бумаге"), ("the QTDSA sensor array, the biophotonic system", "массив датчиков QTDSA, биофотонная система"))))),
)
GMS_PARTS = (
    G("entry", ("Entry", "Вход"), "on", (4,),
      ("a dream comes through the school bot; an event diary and a neurointerface are planned", "сон приходит через бот школы; дневник событий и нейроинтерфейс в планах")),
    G("database", ("GMS database", "База GMS"), "plan", (4, 6), ("stores a record and gives it an identifier", "хранит запись и даёт ей идентификатор")),
    G("rights_gms", ("Rights of the author", "Права автора"), "plan", (6,), ("keep the record, sell it in full or give a licence", "оставить запись себе, продать целиком или дать лицензию")),
    G("exchange", ("ASRP.exchange", "ASRP.exchange"), "plan", (4, 6),
      ("dreams, insights, forecasts, Tarot readings, certified art and movement", "сны, озарения, прогнозы, расклады Таро, сертифицированное искусство и движение"),
      (), (("fee on each deal", "комиссия с каждой сделки"), "plan")),
    G("kapusta", ("Kapusta", "«Капуста»"), "built", (4, 6),
      ("an internal balance today; planned as the reward, the unit and the rating of the network; no token has been issued",
       "сегодня внутренний баланс; по плану — награда, единица и рейтинг сети; токен не выпускался")),
)
GMS_LINKS = (("product", ("gets a number", "получает номер")), ("right", ("the author decides", "автор решает")), ("right", ("a right or a licence", "право или лицензия")),
             ("money", ("the buyer pays, the author is rewarded", "покупатель платит, автор получает награду")))
GMS_IN = (
    G("gfs", ("GFS: Global Forecasting System", "GFS: глобальная система прогнозирования"), "dev", (4,),
      ("A subproject of GMS: it compares dreams with later events. Subscriptions and API keys are built, the forecast flow is in development. No accuracy is claimed.",
       "Подпроект GMS: сравнивает сны с последующими событиями. Подписки и ключи API построены, выдача прогнозов в разработке. Точность не заявлена."),
      (), (("subscriptions and forecasts", "подписки и прогнозы"), "plan")),
    G("others", ("Other planned parts of the network", "Другие запланированные части сети"), "plan", (6, 7), None, (
        ("plan", ("ASRP.drift", "ASRP.drift"), ("synchronising a team", "синхронизация команды")),
        ("plan", ("ASRP.dance", "ASRP.dance"), ("certified protocols of movement", "сертифицированные протоколы движения")),
        ("plan", ("ASRP.fashion", "ASRP.fashion"), ("clothing from living textiles", "одежда из живых тканей")),
        ("plan", ("Body Food System", "Body Food System"), ("personal nutrition", "персональное питание")))),
)
NATURE = G("ecomonitor", ("ASRP EcoMonitor", "ASRP EcoMonitor"), "dev", (),
           ("Instruments, satellite layers, archives and people's reports on one map; each record is to show its source and how far it can be trusted. A demo works in the browser, there is no public service yet.",
            "Приборы, спутниковые слои, архивы и сообщения людей на одной карте; у каждой записи будет виден источник и то, насколько ей можно доверять. Демоверсия работает в браузере, общедоступного сервиса пока нет."), (
               ("plan", ("Link to GFS", "Связь с GFS"), ("dated records of real events as an independent check of forecasts", "записи о реальных событиях с датами как независимая проверка прогнозов")),
               ("plan", ("Link to the UAP study", "Связь с исследованием UAP"), ("reports compared with weather, lightning and flight records", "сверка сообщений с данными о погоде, молниях и полётах"))),
           (("installation and support, a workspace for companies, data services", "установка и поддержка, рабочее место для предприятий, услуги на основе данных"), "plan"))
OUTSIDE = (
    G("patrons", _n("patrons"), "on", (8,), PATRONS),
    G("grants", ("Grants and funds", "Гранты и фонды"), "plan", (8,), _f("grants")),
    G("crowdfunding", _n("crowdfunding"), "plan", (1, 2), ("five launches of goods in 2027; they feed the shop", "пять запусков товаров в 2027 году; они питают магазин")),
    G("b2b", ("Agreements with companies and states", "Договоры с компаниями и государством"), "plan", (4, 5),
      ("GFS forecasts, licences; none is signed", "прогнозы GFS, лицензии; ни один не подписан")),
    G("contracts", _n("contracts"), "on", (), ("software for outside clients; outside the contours", "программы для внешних заказчиков; вне контуров")),
)
OPS = (
    G("aion", _n("aion"), "dev", (), _f("aion")),
    G("agents", _n("agents"), "on", (), (_f("agents")[0] + "; a newsroom of agents drafts, people publish", _f("agents")[1] + "; редакция из агентов готовит черновики, публикуют люди")),
    G("knowledge", _n("knowledge"), "on", (), _f("knowledge")),
)
INLINE = ("media", "others", "rights")
BORDER = {"dev": " stroke-dasharray='10 6'", "plan": " stroke-dasharray='2 4'"}


def money_words(f, g):
    return f.L(g["money"][0]) + mw.NB + "· " + words(g["money"][1], f.lang).replace(" ", mw.NB)


def project_card(f, g, x, y, w, h=None, big=False):
    """One group of projects: name, fact, its members with their stages, where it meets the wheel, where money is taken,
    its own stage; the tabs of its contours sit on the lower edge. Without h only the needed height is returned."""
    inner, size, lead = w - 2 * PAD, (18 if big else FS), (24 if big else LEAD)
    d = h is not None
    if d:
        st = g["stage"]
        f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='%s'%s/>" % (
            f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL_HI if g["gate"] else PANEL, INK if g["gate"] else COLOR.get(st, LINE),
            "2.6" if g["gate"] else "1.6", "" if g["gate"] else BORDER.get(st, "")))
        if g["gate"]:
            f.gate_tab(x + w - 12, y - 5)
    ty = y + (30 if big else 25)
    name = wrap(f.L(g["name"]), size, inner, True)
    for ln in name:
        if d:
            f.t(x + PAD, ty, ln, size, INK, "start", 700)
        ty += lead
    if g["gate"]:      # the rule of the school: three steps in a row
        ty += 6
        px = x + PAD
        for k, wd in enumerate(T24["rule"]):
            s = f.L(wd)
            pw = text_width(s, FS, True) + 22
            if px + pw > x + w - PAD:      # the next step does not fit: it starts a new row
                px, ty = x + PAD, ty + 36
            if d:
                f.top.append("<rect x='%s' y='%s' width='%s' height='28' rx='14' fill='%s' stroke='%s' stroke-width='1.8'/>" % (f1(px), f1(ty - 19), f1(pw), BG0, INK))
                f.t(px + 11, ty, s, FS, INK, "start", 700)
                if k < 2:
                    f.link(poly((px + pw + 3, ty - 5), (px + pw + 18, ty - 5)), None, None)
            px += pw + 26
        ty += 34
    if g["fact"] and f.L(g["fact"]):
        for ln in wrap(f.L(g["fact"]), FS, inner):
            if d:
                f.t(x + PAD, ty, ln, FS, MUTED)
            ty += LEAD
    if g["items"]:
        ty += 6
        ty = f.flow(x + PAD, ty, inner, g["items"], d, g["id"] in INLINE)
    if g["money"]:
        ty += 4
        if d:
            f.mark(x + PAD + 7, ty - 5.5, "money")
        for ln in wrap(money_words(f, g), FS, inner - 24):
            if d:
                f.t(x + PAD + 24, ty, ln, FS, INK)
            ty += LEAD
    if g["stage"]:
        ty += 4
        if d:
            f.stage(x + PAD, y + h - 14, g["stage"])
        ty += LEAD
    need = ty - y - LEAD + (18 if g["contours"] else 14)
    if d:
        for k, n in enumerate(reversed(g["contours"])):
            f.badge(x + w - 24 - 30 * k, y + h, n)
    return need


def card_row(f, groups, x, y, w, gap=14, widths=None, big=()):
    """Cards side by side with one height; returns the lower edge."""
    ws = widths or [(w - gap * (len(groups) - 1)) / len(groups)] * len(groups)
    h = max(project_card(f, g, 0, 0, cw, None, g["id"] in big) for g, cw in zip(groups, ws))
    for k, (g, cw) in enumerate(zip(groups, ws)):
        project_card(f, g, x + sum(ws[:k]) + gap * k, y, cw, h, g["id"] in big)
    return y + h


def payment_card(f, g, x, y, w, phone):
    """Station 4: the one place where ASRP takes its share. Gold frame, the 20% in gold, the 80% beside it."""
    lang = f.lang
    earn = [glue(s) for s in mw.UI[lang]["earn"]]
    cols = [w] * 3 if phone else [w * 0.4, w * 0.3, w * 0.3]
    fact = wrap(f.L(g["fact"]), FS, cols[0] - 2 * PAD)
    share = wrap(f.L(T24["earn80"]), FS, cols[2] - 2 * PAD - 24)
    hs = (25 + LEAD * (1 + len(fact)) + 16, 25 + 24 * len(earn) + LEAD + 10, 25 + LEAD * (len(share) + 1) + 10)
    h = sum(hs) - 20 if phone else max(hs)
    f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='2.6'/>" % (f1(x), f1(y), f1(w), f1(h), RADIUS, PANEL_HI, GOLD))
    xs = [x] * 3 if phone else [x, x + cols[0], x + cols[0] + cols[1]]
    ys = [y, y + hs[0] - 14, y + hs[0] + hs[1] - 24] if phone else [y] * 3
    ty = ys[0] + 25
    f.t(xs[0] + PAD, ty, f.L(g["name"]), FS, INK, "start", 700)
    for ln in fact:
        ty += LEAD
        f.t(xs[0] + PAD, ty, ln, FS, MUTED)
    f.stage(xs[0] + PAD, ty + LEAD + 4, g["stage"])
    ty = ys[1] + 29
    f.mark(xs[1] + PAD + 7, ty - 6.5, "money")
    for ln in earn:
        f.t(xs[1] + PAD + 24, ty, ln, 18, GOLD, "start", 700)
        ty += 24
    f.stage(xs[1] + PAD + 24, ty - 2, mw.EDGE["L20"]["stage"])
    ty = ys[2] + 25
    f.mark(xs[2] + PAD + 7, ty - 5.5, "money")
    for ln in share:
        f.t(xs[2] + PAD + 24, ty, ln, FS, INK)
        ty += LEAD
    f.stage(xs[2] + PAD + 24, ty, mw.EDGE["L19"]["stage"])
    return y + h


def band_head(f, i, x, y, w):
    """Panel head of a station: the number as on the wheel, the name, what the station is."""
    lang = f.lang
    f.station(x + 28, y + 28, i + 1, 17)
    name = mw.RING[mw.STATIONS[i]][lang]
    f.t(x + 56, y + 34, name, 18, TEAL, "start", 700)
    nx = x + 56 + text_width(name, 18, True) + 16
    note = f.L(T24["notes"][i])
    if text_width(note, FS) <= x + w - 16 - nx:
        f.t(nx, y + 34, note, FS, MUTED)
        return y + 56
    return f.para(x + 56, y + 34 + LEAD, note, w - 72) + 4      # a narrow figure: the note stands under the name


def arc_caption(f, i, x, y, w, tail=None):
    """Words of the wheel's arc after station i+1 and its stage, on one line if they fit; the tail names where it leads."""
    lang = f.lang
    st = mw.arc_stage(mw.ARCS[i])
    s = glue(mw.UI[lang]["arcs"][i])
    f.mark(x + 6, y - 5.5, ARC_KIND24[i])
    sw = text_width(stage_word(st, lang), FS, True) + 19
    lines = wrap(s, FS, w - 20 - sw - 16)
    for k, ln in enumerate(lines):
        f.t(x + 20, y + LEAD * k, ln, FS, INK)
    sx = x + 20 + text_width(lines[-1], FS) + 14
    f.stage(sx, y + LEAD * (len(lines) - 1), st)
    if tail and sx + sw + 24 + text_width("→ " + tail, FS) <= x + w:
        f.t(sx + sw + 24, y + LEAD * (len(lines) - 1), "→ " + tail, FS, MUTED)
    elif tail:
        f.t(x + 20, y + LEAD * len(lines), "→ " + tail, FS, MUTED)
    return st


def section_head(f, x, y, s, note, w):
    f.t(x, y, s, 18, TEAL, "start", 700)
    nx = x + text_width(s, 18, True) + 16
    if text_width(note, FS) <= x + w - nx:
        f.t(nx, y, note, FS, MUTED)
        return y
    return f.para(x, y + LEAD + 2, note, w) - LEAD


def vision_strip(f, x, y, w):
    lang, top = f.lang, y
    f.glyph(x + 24, y + 30, "vision")
    yy = y + 36
    for ln in wrap(pl.UI[lang]["vision_label"], 18, w - 64, True):
        f.t(x + 42, yy, ln, 18, INK, "start", 700)
        yy += 24
    yy = f.para(x + 20, yy + 4, f.L(T24["vision"]), w - 40, fill=INK)
    f.under.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' fill-opacity='.6' stroke='%s' stroke-width='2.2'%s/>" % (
        f1(x), f1(top), f1(w), f1(yy - top), RADIUS + 2, BG0, INK, mw.VISION_DASH))
    return yy


def contour_key24(f, x, y, w, cols):
    lang = f.lang
    y = f.head(x, y, f.L(T24["key"]), w) + 30
    cw = w / cols
    for r in range(0, len(CONTOURS), cols):
        part = CONTOURS[r:r + cols]
        rows = [wrap(glue(c["name_" + lang]), FS, cw - 56) for c in part]
        for k, (c, ls) in enumerate(zip(part, rows)):
            f.badge(x + k * cw + 13, y - 5, c["number"])
            for j, ln in enumerate(ls):
                f.t(x + k * cw + 38, y + LEAD * j, ln, FS, INK)
            if pl.is_vision(c):
                f.glyph(x + k * cw + 38 + text_width(ls[-1], FS) + 14, y + LEAD * (len(ls) - 1) - 5.5, "vision")
        y += LEAD * max(map(len, rows)) + 10
    return f.para(x, y + 6, f.L(T24["key_note"]) + " " + f.L(T24["more"]), w)


def gms_layer(f, x, y, w, phone):
    """What is being built: the frame of GMS, its four working parts in the paper's order, the projects inside, the vision."""
    lang, top, pad = f.lang, y, 14 if phone else 20
    yy = y + 36
    head = wrap(f.L(T24["gms"]), 18, w - 2 * pad, True)
    for ln in head:
        f.t(x + pad, yy, ln, 18, INK, "start", 700)
        yy += 24
    if phone:
        f.stage(x + pad, yy - 2, "plan")
        yy += LEAD
    else:
        f.stage(x + pad + text_width(head[-1], 18, True) + 18, yy - 24, "plan")
    yy = f.para(x + pad, yy, f.L(T24["gms_note"]), w - 2 * pad)
    yy += 12
    f.t(x + pad, yy, f.L(T24["parts"]), FS, TEAL, "start", 700)
    yy += 16
    iw = w - 2 * pad
    if phone:
        yy += 8
        for k, g in enumerate(GMS_PARTS):
            h = project_card(f, g, 0, 0, iw - 30)
            project_card(f, g, x + pad + 30, yy, iw - 30, h)
            f.number(x + pad + 34, yy - 2, k + 1, 13)
            if k < len(GMS_PARTS) - 1:
                kind, wd = GMS_LINKS[k]
                f.link(poly((x + pad + 12, yy + h / 2), (x + pad + 12, yy + h + 44)), "plan", kind)
                f.mark(x + pad + 36, yy + h + 23.5, kind)
                f.t(x + pad + 50, yy + h + 29, f.L(wd), FS, INK)
            yy += h + 44
        yy -= 20
    else:
        gap = 24
        cw = (iw - 4 * gap) / 5
        h = max(project_card(f, g, 0, 0, cw) for g in GMS_PARTS)
        yy += 6
        for k, g in enumerate(GMS_PARTS):
            cx = x + pad + k * (cw + gap)
            project_card(f, g, cx, yy, cw, h)
            f.number(cx + 4, yy - 2, k + 1, 13)
            if k < len(GMS_PARTS) - 1:
                f.link(poly((cx + cw + 4, yy + h / 2), (cx + cw + gap - 8, yy + h / 2)), "plan", GMS_LINKS[k][0])
        yy += h + 24
    yy += 16
    f.t(x + pad, yy, f.L(T24["inside"]), FS, TEAL, "start", 700)
    yy += 16
    if phone:
        for g in GMS_IN:
            yy = card_row(f, [g], x + pad, yy, iw) + 22
        yy -= 4
    else:
        yy = card_row(f, GMS_IN, x + pad, yy, iw, 16) + 26
    yy = vision_strip(f, x + pad, yy, iw) + pad
    f.under.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' fill-opacity='.35' stroke='%s' stroke-width='2'/>" % (
        f1(x), f1(top), f1(w), f1(yy - top), RADIUS + 2, PANEL, INK))
    return yy


def ops_strip(f, x, y, w, cols):
    """Operations and knowledge: three things that are not sold, as one quiet band without cards."""
    top = y
    yy = section_head(f, x + 16, y + 32, f.L(T24["ops"]), f.L(T24["ops_note"]), w - 32) + 30
    cw = (w - 32 - 24 * (cols - 1)) / cols
    ends = []
    for k, g in enumerate(OPS):
        item = [(g["stage"], g["name"], g["fact"])]
        if cols == 1:
            yy = f.flow(x + 16, yy, cw, item) + 5
        else:
            ends.append(f.flow(x + 16 + k * (cw + 24), yy, cw, item))
    yy = (yy - 5 if cols == 1 else max(ends)) - LEAD + 18
    f.panel(x, top, w, yy - top)
    return yy


def group_words(g, lang):
    L = lambda p: glue(p[0 if lang == "en" else 1])  # noqa: E731
    bits = []
    if g["gate"]:
        bits.append(L(T24["rule_word"]) + ": " + " → ".join(L(r) for r in T24["rule"]))
    if g["fact"] and L(g["fact"]):
        bits.append(L(g["fact"]).rstrip("."))
    for st, n, dsc in g["items"]:
        bits.append(L(n) + (" (%s)" % "; ".join([L(dsc)] * bool(L(dsc)) + ([words(st, lang)] if st else [])) if L(dsc) or st else ""))
    if g["money"]:
        bits.append("%s: %s (%s)" % (pl.UI[lang]["taken"].lower(), L(g["money"][0]), words(g["money"][1], lang)))
    head = L(g["name"])
    tags = ([words(g["stage"], lang)] if g["stage"] else []) + ([K[lang].strip() + " " + ", ".join(str(n) for n in g["contours"])] if g["contours"] else [])
    return head + (" (%s)" % "; ".join(tags) if tags else "") + (": " + "; ".join(bits) if bits else "")


def desc24(lang):
    L = lambda p: glue(p[0 if lang == "en" else 1])  # noqa: E731
    out = [L(T24["sub"])]
    for i in ORDER24:
        groups, st = BANDS[i], mw.arc_stage(mw.ARCS[i])
        nxt = L(T24["back"]) if i == 3 else L(T24["station"]) % ((i + 1) % 5 + 1)
        body = ". ".join(group_words(g, lang) for g in groups)
        if i == 3:
            body += ". %s (%s); %s (%s)" % (" ".join(mw.UI[lang]["earn"]), words(mw.EDGE["L20"]["stage"], lang), L(T24["earn80"]), words(mw.EDGE["L19"]["stage"], lang))
        out.append("%s. %s (%s). %s. → %s: %s (%s)" % ((L(T24["station"]) % (i + 1)).capitalize(), mw.RING[mw.STATIONS[i]][lang], L(T24["notes"][i]), body,
                                                    nxt, mw.UI[lang]["arcs"][i], words(st, lang)))
    out.append("%s (%s). %s %s: %s. %s: %s. %s %s" % (
        L(T24["gms"]), words("plan", lang), L(T24["gms_note"]), L(T24["parts"]),
        " → ".join("%d. %s" % (k + 1, group_words(g, lang)) for k, g in enumerate(GMS_PARTS)),
        L(T24["inside"]), ". ".join(group_words(g, lang) for g in GMS_IN), pl.UI[lang]["vision_label"], L(T24["vision"]).rstrip(".")))
    out.append("%s (%s): %s" % (L(T24["nature"]), L(T24["nature_note"]), group_words(NATURE, lang)))
    out.append("%s (%s): %s" % (L(T24["outside"]), L(T24["outside_note"]), ". ".join(group_words(g, lang) for g in OUTSIDE)))
    out.append("%s (%s): %s" % (L(T24["ops"]), L(T24["ops_note"]), ". ".join(group_words(g, lang) for g in OPS)))
    out.append(L(T24["key"]) + ": " + "; ".join("%d %s" % (c["number"], c["name_" + lang]) for c in CONTOURS))
    out += [L(T24["key_note"]).rstrip("."), L(T24["more"]).rstrip("."), pl.UI[lang]["bank"].rstrip("."), (pl.UI[lang]["asof"] % mw.date(lang)).rstrip(".")]
    return glue(". ".join(out) + ".")


def centre24(f, i, x, y, w, h):
    """The panel of a station; research, the centre, has the strong frame."""
    if i == 4:
        f.panel(x, y, w, h, INK, PANEL_HI, 0.8, 3)
    else:
        f.panel(x, y, w, h)


def map_desktop(lang):
    f, X, W = Fig(1200, lang), 24, 1152
    BX, WB, lane = X + 26, W - 26, X + 6       # the bands; the return line runs up the left margin
    y = f.opening(f.L(T24["title"]), f.L(T24["sub"]), X, W, False) + 22
    ix, iw = BX + 16, WB - 32
    tops = []
    for i in ORDER24:
        groups, top = BANDS[i], y
        tops.append(top)
        y = band_head(f, i, BX, y, WB)
        if i == 2:
            sw_, cw_ = 340, 242
            y += 12      # room for the gate tab under the head of the band
            mid = iw - sw_ - cw_ - 28
            shop, school, rest = groups[0], groups[1], groups[2:]
            hs = [project_card(f, g, 0, 0, cw_) for g in rest]
            h = max(project_card(f, shop, 0, 0, sw_), project_card(f, school, 0, 0, mid), sum(hs) + 22 * (len(hs) - 1))
            project_card(f, school, ix, y, mid, h)
            project_card(f, shop, ix + mid + 14, y, sw_, h)
            spare = (h - sum(hs) - 22 * (len(hs) - 1)) / len(hs)
            yy = y
            for g, gh in zip(rest, hs):
                project_card(f, g, ix + sw_ + mid + 28, yy, cw_, gh + spare)
                yy += gh + spare + 22
            y += h
        elif i == 3:
            y = payment_card(f, groups[0], ix, y, iw, False)
        elif i == 4:
            y = card_row(f, groups[:3], ix, y, iw) + 22
            y = card_row(f, groups[3:], ix, y, iw)
        else:
            y = card_row(f, groups, ix, y, iw)
        y += 26
        centre24(f, i, BX, top, WB, y - top)
        st = arc_caption(f, i, BX + 50, y + 30, WB - 60, f.L(T24["back"]) if i == 3 else None)
        if i != 3:
            f.link(poly((BX + 28, y + 3), (BX + 28, y + 50 - 8)), st, ARC_KIND24[i])
            y += 50
        else:      # the planned return: the platform's share goes back to research
            f.link(poly((BX + 28, y + 3), (BX + 28, y + 25), (lane, y + 25), (lane, tops[0] + 28), (BX - 8, tops[0] + 28)), st, ARC_KIND24[i])
            y += 40
    y = gms_layer(f, X, y + 34, W, False)
    y = section_head(f, X, y + 48, f.L(T24["nature"]), f.L(T24["nature_note"]), W) + 18
    y = card_row(f, [NATURE], X, y, W)
    y = section_head(f, X, y + 48, f.L(T24["outside"]), f.L(T24["outside_note"]), W) + 18
    y = card_row(f, OUTSIDE, X, y, W, 12, [290, 190, 210, 240, 174])
    y = ops_strip(f, X, y + 34, W, 3)
    y = contour_key24(f, X, y + 50, W, 4)
    y = f.legend(X, y + 40, W, False, True, ["gate", "taken", "vision", "dash"])
    return f.finish(y - 2, f.L(T24["title"]), desc24(lang))


def map_phone(lang):
    f, X, W = Fig(PHONE, lang), 9, 452
    y = f.opening(f.L(T24["title"]), f.L(T24["sub"]), X, W, True) + 22
    ix, iw = X + 12, W - 24
    for i in ORDER24:
        groups, top = BANDS[i], y
        y = band_head(f, i, X, y, W)
        if i == 4:
            y += 6
        order = groups if i != 2 else (groups[1], groups[0]) + tuple(groups[2:])     # the school first
        for g in order:
            if i == 3:
                y = payment_card(f, g, ix, y, iw, True) + 22
            else:
                h = project_card(f, g, 0, 0, iw)
                project_card(f, g, ix, y + (8 if g["gate"] else 0), iw, h)
                y += h + 22 + (8 if g["gate"] else 0)
        y += 2
        centre24(f, i, X, top, W, y - top)
        st = mw.arc_stage(mw.ARCS[i])
        if i != 3:
            lines = len(wrap(glue(mw.UI[lang]["arcs"][i]), FS, W - 60 - 20 - text_width(stage_word(st, lang), FS, True) - 19 - 16))
            hgap = 36 + LEAD * lines
            f.link(poly((X + 28, y + 3), (X + 28, y + hgap - 8)), arc_caption(f, i, X + 50, y + 28, W - 60), ARC_KIND24[i])
            y += hgap
        else:                          # the return is said in words, with a short line that turns back up
            f.link(poly((X + 28, y + 3), (X + 28, y + 34), (X + 8, y + 34), (X + 8, y + 10)), st, ARC_KIND24[i])
            arc_caption(f, i, X + 50, y + 28, W - 60, f.L(T24["back"]))
            y += 28 + LEAD * 2
    y = gms_layer(f, X, y + 34, W, True)
    y = section_head(f, X, y + 48, f.L(T24["nature"]), f.L(T24["nature_note"]), W) + 18
    y = card_row(f, [NATURE], X, y, W)
    y = section_head(f, X, y + 48, f.L(T24["outside"]), f.L(T24["outside_note"]), W) + 18
    for g in OUTSIDE:
        y = card_row(f, [g], X, y, W) + 22
    y = ops_strip(f, X, y + 12, W, 1)
    y = contour_key24(f, X, y + 50, W, 1)
    y = f.legend(X, y + 40, W, True, True, ["gate", "taken", "vision", "dash"])
    return f.finish(y - 2, f.L(T24["title"]), desc24(lang))


# --- output -----------------------------------------------------------------------------------------------
FIGS = (("21-eight-contours", contours_desktop, contours_phone), ("22-person-roads", roads_desktop, roads_phone),
        ("23-research-roots", roots_desktop, roots_phone), ("24-project-map", map_desktop, map_phone))


def figures():
    for stem, desk, phone in FIGS:
        for lang in ("en", "ru"):
            yield OUT % (stem, "", lang), desk(lang), 1800
            yield OUT % (stem, "-mobile", lang), phone(lang), 960


def build():
    rsvg = shutil.which("rsvg-convert") or "/opt/homebrew/bin/rsvg-convert"
    for rel, svg, width in figures():
        p = os.path.join(ROOT, rel)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(svg)
        subprocess.run([rsvg, "-w", str(width), p, "-o", p[:-3] + "png"], check=True)
        print("wrote", rel, len(svg.encode("utf-8")))


def check():
    bad, n = [], 0
    for rel, svg, _ in figures():
        n += 1
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != svg:
            bad.append("%s is stale: run python3 tools/overview_figures.py" % rel)
        if not os.path.exists(p[:-3] + "png"):
            bad.append("%spng is missing" % rel[:-3])
    print("\n".join(bad) or "overview figures: %d match" % n)
    return 1 if bad else 0


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        sys.exit(check())
    build()
