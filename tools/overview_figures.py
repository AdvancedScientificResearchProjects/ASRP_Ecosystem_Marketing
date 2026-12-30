#!/usr/bin/env python3
"""Three overview figures of ASRP: docs/assets/diagrams/{21-eight-contours,22-person-roads,23-research-roots}[-mobile].{en,ru}.svg (+ PNG).

    python3 tools/overview_figures.py            write the twelve SVGs and their PNG twins
    python3 tools/overview_figures.py --check    exit 1 if an SVG on disk differs from what this file draws, or a PNG twin is missing

  21  the founder's eight contours round the school and the shared payment: every contour is a small loop whose
      segments are its steps in their stages, with its money point; lines between contours show where one feeds another
  22  all roads of one person: the trunk reader -> one account -> student -> accreditation and diploma on the left,
      what opens at each point on the right
  23  the research roots: dreams; the hyperbolic field with one emitter family; the UAP hub; what stands beside them.
      Columns: works, applications, school courses (the common trunk), products. Meeting points are hypotheses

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
from svgkit import ROOT, BG0, PANEL, PANEL_HI, LINE, INK, MUTED, TEAL, GOLD, RADIUS, svg_open, text_width, wrap  # noqa: E402

OUT = "docs/assets/diagrams/%s%s.%s.svg"
CONTOURS = pl.DATA["contours"]
K = {"en": "contour ", "ru": "контур "}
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
    "sub": ("What turns the wheel? Eight loops of the founder's model round the school and the shared payment; each is meant to close on itself and come back stronger.",
            "Что вращает колесо? Восемь кругов из модели основателя вокруг школы и общей оплаты; каждый должен замыкаться и возвращаться сильнее."),
    "loop": ("Loop: ", "Круг: "), "steps": ("Steps: %d", "Шагов: %d"),
    "school": ("Arcanum12th school", "Школа Arcanum12th"),
    "school_fact": ("teaches, accredits and issues a diploma: the gate to a role", "учит, аккредитует и выдаёт диплом: вход в роль"),
    "pay": ("Ecosystem payment", "Общая оплата экосистемы"),
    "pay_fact": ("80% to the author or seller, 20% to the platform", "80 % автору или продавцу, 20 % платформе"),
    "centre": ("Every contour passes through the school or the shared payment.", "Каждый контур проходит через школу или общую оплату."),
    "wheel": ("The wheel is the mechanism (figure 19), the contours are the story.", "Колесо — механизм (рисунок 19), контуры — сюжет."),
    "cross": ("Where one contour feeds another", "Где один контур питает другой"),
    "two": ("Contours 1 and 5 give two professions from one school: the certified operator and the engineer (planned).",
            "Контуры 1 и 5 дают две профессии из одной школы: сертифицированного оператора и инженера (план)."),
    "model": ("The contours are the founder's model, not a report of income. Each loop is drawn from its steps: a segment has the line of its step's stage. The contours light up in turn only as a guide for the eye.",
              "Контуры — модель основателя, а не отчёт о доходах. Каждый круг собран из шагов: у сегмента линия стадии его шага. Контуры подсвечиваются по очереди только как подсказка глазу."),
}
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


def hub21(f, x, y, w, h):
    """The centre: the school (the gate) over the shared payment (where money is taken)."""
    hh = (h - 14) / 2
    for k, (key, st, gate) in enumerate((("school", "on", True), ("pay", "built", False))):
        rows = wrap(f.L(T21[key]), 18, w - 2 * PAD, True)
        fact = wrap(f.L(T21[key + "_fact"]), FS, w - 2 * PAD - (0 if gate else 24))
        yy = y + k * (hh + 14)
        f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='2.6'/>"
                     % (f1(x), f1(yy), f1(w), f1(hh), RADIUS, PANEL_HI, INK if gate else GOLD))
        if gate:
            f.gate_tab(x + w - 12, yy - 5)
        need = 24 * len(rows) + LEAD * (len(fact) + 1)
        ty = yy + (hh - need) / 2 + 20
        for ln in rows:
            f.t(x + PAD, ty, ln, 18, INK, "start", 700)
            ty += 24
        if not gate:
            f.mark(x + PAD + 7, ty - 5.5, "money")
        for ln in fact:
            f.t(x + PAD + (0 if gate else 24), ty, ln, FS, MUTED)
            ty += LEAD
        f.stage(x + PAD, ty, st)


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
    out = [L(T21["sub"]), L(T21["school"]) + ": " + L(T21["school_fact"]) + " (%s)" % words("on", lang),
           L(T21["pay"]) + ": " + L(T21["pay_fact"]) + " (%s)" % words("built", lang), L(T21["centre"]).rstrip(".")]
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
    y = cross_list(f, X, low + 54, W, 2)
    y = f.para(X, y + 34, f.L(T21["centre"]) + " " + f.L(T21["two"]) + " " + f.L(T21["wheel"]), W, fill=INK)
    y = f.para(X, y + 4, f.L(T21["model"]), W)
    y = f.legend(X, y + 40, W, False, True, ["gate", "taken", "vision"], ("person", "product", "right"))
    return f.finish(y - 2, f.L(T21["title"]), desc21(lang))


def contours_phone(lang):
    f, X, W = Fig(480, lang), 18, 444
    y = f.opening(f.L(T21["title"]), f.L(T21["sub"]), X, W, True) + 26
    hub21(f, X, y, W, 236)
    y = f.para(X, y + 236 + 30, f.L(T21["centre"]), W, fill=INK) + 4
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
         {"stage": "built", "name": ("Research participant and co-author", "Участник исследований и соавтор"),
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
    f, X, W = Fig(480, lang), 18, 444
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
    "sub": ("What stands behind the courses and the products? Two roots (dreams; the hyperbolic field with one emitter family), the UAP hub beside them, and the school as the common trunk.",
            "Что стоит за курсами и товарами? Два корня (сны; гиперболическое поле с одним семейством излучателей), рядом узел UAP, а общий ствол — школа."),
    "cols": (("Works and articles", "Работы и статьи"), ("Applications and rights", "Заявки и права"),
             ("School courses: the trunk", "Курсы школы: ствол"), ("Products and systems", "Продукты и системы")),
    "contours": ("contours", "контуры"), "meets": ("meets at", "встречи"),
    "status": ("All results are preliminary; no study confirms the effect of any product. Reading a row from left to right means a shared subject, not a proof.",
               "Все результаты предварительные; ни одно исследование не подтверждает действие какого-либо товара. Строка слева направо означает общую тему, а не доказательство."),
    "meet": ("Where the roots meet: hypotheses only", "Где корни встречаются: только гипотезы"),
    "trunk": ("After every course: accreditation and a diploma.", "После каждого курса — аккредитация и диплом."),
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
    out += [L(T23["trunk"]).rstrip("."), L(T23["names"]).rstrip("."), L(T23["status"]).rstrip("."), (pl.UI[lang]["asof"] % mw.date(lang)).rstrip(".")]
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
    top = y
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
            if i != 2:
                f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='1.2'/>" % (f1(xs[i]), f1(hy), f1(w), f1(h), RADIUS, PANEL, LINE))
            if i:
                f.items(xs[i] + PAD, hy + PAD + 12, w - 2 * PAD, c)
        for k, c in enumerate(parts):
            f.items(xs[0] + PAD + k * (half + 16), hy + PAD + 12, half, c)
        y = hy + h + 14
    y -= 14
    # the school: one band through every lane, closed by the gate
    note = wrap(f.L(T23["trunk"]), FS, ws[2] - 2 * PAD)
    f.under.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='2.6'/>"
                   % (f1(xs[2]), f1(top - 4), f1(ws[2]), f1(y - top + 4 + 28 + LEAD * len(note) + 4), RADIUS, PANEL_HI, INK))
    for k, s in enumerate(note):
        f.t(xs[2] + PAD, y + 28 + k * LEAD, s, FS, INK)
    y += 28 + LEAD * len(note) + 4
    f.gate_tab(xs[2] + ws[2] - 12, y)
    # the meeting points stand in the room to the left of the band's foot
    y1 = meet_list(f, X, y - 28 - LEAD * len(note) - 4 + 46, xs[2] - X - 30)
    half = (1152 - 40) / 2
    y2 = f.para(X + half + 40, y + 13 + 40, f.L(T23["status"]), half, fill=INK)
    y3 = f.para(X + half + 40, y2 + 8, f.L(T23["names"]), half)
    y2 = y1 + LEAD
    y = f.legend(X, max(y2, y3) + 28, 1152, False, False, ["dash", "gate"], (), samples=False)
    return f.finish(y - 2, f.L(T23["title"]), desc23(lang))


def roots_phone(lang):
    f, X, W = Fig(480, lang), 18, 444
    y = f.opening(f.L(T23["title"]), f.L(T23["sub"]), X, W, True) + 24
    for ln in LANES:
        h = lane_head(f, ln, 0, 0, W)
        lane_head(f, ln, X, y, W, h)
        y += h + 10
        for i, (head, c) in enumerate(zip(T23["cols"], ln["cells"])):
            ih = f.items_h(c, W - 28 - 2 * PAD)
            hh = 34 + ih + PAD
            f.top.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='%s'/>"
                         % (f1(X + 28), f1(y), f1(W - 28), f1(hh), RADIUS, PANEL_HI if i == 2 else PANEL, INK if i == 2 else LINE, 2.6 if i == 2 else 1.2))
            f.t(X + 28 + PAD, y + 26, f.L(head), FS, TEAL, "start", 700)
            f.items(X + 28 + PAD, y + 30 + 22, W - 28 - 2 * PAD, c)
            f.under.append("<path d='M%s,%s V%s H%s' fill='none' stroke='%s' stroke-width='1.6'/>" % (f1(X + 12), f1(y - 10), f1(y + 20), f1(X + 28), MUTED))
            y += hh + 10
        y += 16
    note = wrap(f.L(T23["trunk"]), FS, W - 2 * PAD)
    f.card(X, y + 8, W, [(s, INK, 400) for s in note], None, gate=True)
    y = meet_list(f, X, y + 8 + f.card_h(note) + 44, W)
    y = f.para(X, y + 40, f.L(T23["status"]), W, fill=INK)
    y = f.para(X, y + 8, f.L(T23["names"]), W)
    y = f.legend(X, y + 44, W, True, False, ["dash", "gate"], (), samples=False)
    return f.finish(y - 2, f.L(T23["title"]), desc23(lang))


# --- output -----------------------------------------------------------------------------------------------
FIGS = (("21-eight-contours", contours_desktop, contours_phone), ("22-person-roads", roads_desktop, roads_phone),
        ("23-research-roots", roots_desktop, roots_phone))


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
