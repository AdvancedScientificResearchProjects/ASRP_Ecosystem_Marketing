#!/usr/bin/env python3
"""The founder's flow (27): one road from a study to the shop and back, and where money comes in.

Six stations on one road. The form of a line is the stage of the link, as in tools/build_header.py: solid = works, double = built,
dashed = in development, dotted = planned. A coin is full only where money comes in today; elsewhere it is an empty outline.
Light runs only along links that work or are built; planned links and links in development stand still. Motion is CSS and stops
under prefers-reduced-motion; the first frame is complete.

Night, dome, marks, fonts and colours are those of the cover and of pictures 25 and 26 (build_header, ecosystem_pictures).
The words of the stations are typed here; the stage of every link that docs/data/money_wheel.json also knows is compared with it,
and the build stops if the two differ.

Writes docs/assets/diagrams/27-founder-flow (.en/.ru, desktop 1200 wide, -mobile 480 wide, SVG and PNG).

    python3 tools/founder_flow.py            # write
    python3 tools/founder_flow.py --check    # exit 1 if a file differs from what would be written
    python3 tools/founder_flow.py --no-png   # SVG only
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_header as H  # noqa: E402
import ecosystem_pictures as E  # noqa: E402

ROOT = os.path.dirname(HERE)
OUT = os.path.join("docs", "assets", "diagrams")
NAME = "27-founder-flow"
f1 = H.f1
MOVES = ("on", "built")                     # stages whose links carry moving light
# link: (stage, its line in docs/data/money_wheel.json or None)
LINKS = {"research-journal": ("on", "L01"), "journal-media": ("plan", "L02"), "media-school": ("on", "L08"), "school-operator": ("plan", "L25"),
         "operator-shop": ("plan", "L26"), "shop-payment": ("dev", "L15"), "payment-research": ("plan", "L21"), "school-shop": ("dev", None)}
# station: icon, stage of its money (None: no money comes in here), stages of its rows
STATIONS = (("journal", "own", "plan", ("on", "plan")), ("media", "media", "dev", ("plan", "dev")), ("school", "cap", "on", ("on", "on")),
            ("operator", "lens", None, ("plan",)), ("shop", "bag", "dev", ("dev", "dev", "dev")), ("payment", "card", None, ("built",)))
# plain drawings in the line of ecosystem_pictures.ICONS; the open book and the sheet are taken from there
E.ICONS.update({
    "cap": (["M0,-19 L34,-4 L0,11 L-34,-4Z", "M-19,3 V17 Q0,28 19,17 V3 M34,-4 V16"], [(0, -19), (-34, -4), (34, -4), (34, 16)]),
    "lens": (["M14,-5 A17,17 0 1 1 -20,-5 A17,17 0 1 1 14,-5Z M9,8 L26,25", "M-3,-15 L4,-5 L-3,6 L-10,-5Z"], [(26, 25), (-3, -15), (-3, 6)]),
    "bag": (["M-22,-8 H22 L26,24 H-26Z", "M-11,-1 V-11 A11,11 0 0 1 11,-11 V-1"], [(-22, -8), (22, -8), (26, 24), (-26, 24)]),
    "card": (["M-30,-20 H30 V20 H-30Z M-30,-8 H30", "M-21,9 H-5"], [(-30, -20), (30, -20), (30, 20), (-30, 20)]),
})
# "_" is a space that must not break
T = {
    "ru": dict(
        title="Путь денег: от_исследования к_магазину и_обратно",
        sub="Где в этом потоке появляются деньги и что уже работает. На 30_декабря 2026_года.",
        stage=dict(on="работает", built="построено", dev="в_разработке", plan="план"),
        research="Исследование ASRP", back="доля платформы предназначена следующему исследованию", branch="Курс Таро → учебные карты в_магазине",
        money=dict(on="продажа открыта сегодня", dev="продажи готовятся", plan="продажи в планах"),
        coin="продажа открыта", empty="ещё не открыта",
        names=("Журнал ASRP.science", "ASRP.media", "Школа Arcanum12th", "Сертифицированный оператор", "Магазин", "Общая оплата"),
        rows=(("публикует наши исследования, 3_статьи_с_DOI", "платные публикации других авторов"),
              ("материал по_статье из журнала", "баннер ведёт к_товару, СМИ получает долю с_продажи"),
              ("читатель приходит учиться", "14_курсов в_продаже, от_1_480 до_9_990_долларов"),
              ("выпускник школы проверяет каждый кристалл перед продажей и_получает долю",),
              ("кристалл DAAT: сбор средств 12_января 2027", "учебные карты Таро: июнь_2027", "шоколад для сна: без_даты"),
              ("80_% внешнему автору или продавцу, 20_%_платформе",)),
        desc="Одна дорога с шестью станциями; она начинается у обсерватории «Исследование ASRP» (работает) и возвращается к ней. "
             "1. Журнал ASRP.science публикует наши исследования, 3 статьи с DOI (работает); платные публикации других авторов (план): здесь должны появиться деньги (план). "
             "2. ASRP.media: материал о работе, опубликованной в журнале (план); баннер ведёт к товару, СМИ получает долю с продажи (в разработке): продажи готовятся. "
             "3. Школа Arcanum12th: читатель приходит учиться, 14 курсов в продаже, от 1 480 до 9 990 долларов (работает). Это единственная станция, где продажа уже открыта: только здесь монета полная, на других станциях она пустая. "
             "4. Сертифицированный оператор: выпускник школы проверяет каждый кристалл перед продажей и получает долю (план). "
             "5. Магазин: кристалл DAAT, сбор средств 12 января 2027; учебные карты Таро, июнь 2027; шоколад для сна, без даты (всё в разработке): продажи готовятся. "
             "6. Общая оплата: 80 % внешнему автору или продавцу, 20 % платформе (построено). На собственные продажи ASRP это правило не распространяется. "
             "Связи по порядку: исследование – журнал (работает), журнал – ASRP.media (план), ASRP.media – школа (работает), школа – оператор (план), оператор – магазин (план), магазин – общая оплата (в разработке). "
             "Точечная стрелка ведёт от общей оплаты обратно к исследованию: доля платформы предназначена следующему исследованию (план). "
             "Боковая ветка: курс Таро, затем учебные карты в магазине (в разработке). Огоньки движутся только по связям, которые работают."),
    "en": dict(
        title="The road of money: from_a_study to_the_shop and_back",
        sub="Where money appears in this flow and what already works. As of 30_December_2026.",
        stage=dict(on="works", built="built", dev="in_development", plan="planned"),
        research="ASRP study", back="the platform's share is meant for the next study", branch="Tarot course → study cards in_the_shop",
        money=dict(on="on sale today", dev="sales in preparation", plan="sales planned"),
        coin="on sale", empty="not on sale yet",
        names=("ASRP.science journal", "ASRP.media", "Arcanum12th school", "Certified operator", "Shop", "Ecosystem payment"),
        rows=(("publishes our studies, 3_articles_with_DOI", "paid publications by other authors"),
              ("coverage of a journal article", "a_banner leads to a_product, the outlet gets a_share_of_the_sale"),
              ("readers come to learn", "14_courses on sale, from_1,480 to_9,990_dollars"),
              ("a_school graduate checks every crystal before sale and gets_a_share",),
              ("DAAT crystal: fundraiser on 12_January 2027", "Tarot study cards: June_2027", "chocolate for sleep: no_date"),
              ("80% to the external creator or seller, 20%_to_the_platform",)),
        desc="One road with six stations; it starts at the observatory 'ASRP study' (works) and comes back to it. "
             "1. ASRP.science journal publishes our studies, 3 articles with DOI (works); paid publications by other authors (planned): money is planned here. "
             "2. ASRP.media: coverage of a journal article (planned); a banner leads to a product, the outlet gets a share of the sale (in development): sales are in preparation. "
             "3. Arcanum12th school: readers come to learn, 14 courses on sale, from 1,480 to 9,990 dollars (works). This is the only station where sales are already open: the coin is full only here, at the other stations it is empty. "
             "4. Certified operator: a school graduate checks every crystal before sale and gets a share (planned). "
             "5. Shop: DAAT crystal, fundraiser on 12 January 2027; Tarot study cards, June 2027; chocolate for sleep, no date (all in development): sales are in preparation. "
             "6. Ecosystem payment: 80% to the external creator or seller, 20% to the platform (built). This split excludes ASRP’s own sales. "
             "Links in order: study to journal (works), journal to ASRP.media (planned), ASRP.media to school (works), school to operator (planned), operator to shop (planned), shop to payment (in development). "
             "A dotted arrow leads from the payment back to the study: the platform's share is meant for the next study (planned). "
             "Side branch: the Tarot course, then study cards in the shop (in development). Lights move only along links that work."),
}


def verify():
    lines = {l["id"]: l["stage"] for l in json.load(open(os.path.join(ROOT, "docs", "data", "money_wheel.json"), encoding="utf-8"))["lines"]}
    bad = [f"{k}: {st} here, {lines.get(ref)} in {ref}" for k, (st, ref) in LINKS.items() if ref and lines.get(ref) != st]
    if bad:
        sys.exit("founder_flow: stage differs from docs/data/money_wheel.json: " + "; ".join(bad))


# ---------------------------------------------------------------- parts
def nb(s):
    return s.replace("_", "\u00a0")


def wrap(s, size, maxw):
    """H.wrap breaks at every space; here a no-break space holds."""
    out, cur = [], ""
    for w in nb(s).split(" "):
        cand = (cur + " " + w).strip(" ")
        if cur and wide(cand, size) > maxw:
            out.append(cur)
            cur = w
        else:
            cur = cand
    return out + [cur]


def wide(s, size, bold=False):
    return H.approx_w(s.replace("\u00a0", " "), size, bold) * .95


def road(c, key, d, end, ang):
    """One link: line by its stage, arrow head at `end` looking along `ang` (degrees), light only if it works."""
    st = LINKS[key][0]
    col = H.STAGE[st]
    x, y = end
    a = math.radians(ang)
    tip = [(x, y)] + [(x + 15 * math.cos(a + s), y + 15 * math.sin(a + s)) for s in (math.pi - .5, math.pi + .5)]
    c.add(f"<g data-link='{key}' data-stage='{st}'>" + H.stage_line(d, st, 3))
    if st in MOVES:
        c.add(f"<path class='go' d='{d}' fill='none' stroke='{col}' stroke-opacity='.35' stroke-width='15' stroke-linecap='round' stroke-dasharray='.1 71.9' stroke-dashoffset='-18'/>"
              f"<path class='go' d='{d}' fill='none' stroke='#ffffff' stroke-width='7' stroke-linecap='round' stroke-dasharray='.1 71.9' stroke-dashoffset='-18'/>")
    c.add(f"<path d='{H.path(tip, True)}' fill='{col}'/></g>")


def coin(c, x, y, st, r=16):
    """Full where money comes in today, otherwise an empty outline in the line of its stage."""
    if st == "on":
        c.add(c.glow(x, y, r * 2.7, E.GOLD, .75, cls="br"), f"<circle cx='{f1(x)}' cy='{f1(y)}' r='{r}' fill='{E.GOLD}' stroke='#ffffff' stroke-width='1.6'/>")
    else:
        dash = {"dev": " stroke-dasharray='6 3.6'", "plan": " stroke-dasharray='.1 4.4' stroke-linecap='round'"}[st]
        c.add(f"<circle cx='{f1(x)}' cy='{f1(y)}' r='{r}' fill='{E.BG}' stroke='{E.GOLD}' stroke-width='2.2'{dash}/>")
    c.add(c.text(x, y + r * .4, "$", f1(r * 1.2), E.BG if st == "on" else E.GOLD, 700, "middle"))


def medal(c, i, x, y, r):
    """A stop on the road: disc, drawing, coin."""
    key, ico, money, _ = STATIONS[i]
    lit = money == "on"
    c.add(c.glow(x, y, r * 1.9, E.GOLD if lit else "#5aa9f0", .3), f"<circle cx='{f1(x)}' cy='{f1(y)}' r='{r}' fill='{E.BG}' stroke='{E.GOLD if lit else '#7dd3fc'}' stroke-opacity='{1 if lit else .55}' stroke-width='{2.6 if lit else 1.6}'/>")
    E.icon(c, ico, x, y, r / 50)
    if money:
        coin(c, x + r * .78, y - r * .72, money, 19 if lit else 16)


def facts(c, i, L, x, y, maxw, size, lead, centre):
    """Rows of a station: mark and words; a centred block or flush left. Returns the next free line."""
    blocks = [(st, wrap(s, size, maxw - 24)) for st, s in zip(STATIONS[i][3], L["rows"][i])]
    if centre:
        x -= (24 + max(wide(s, size) for _, b in blocks for s in b)) / 2
    for st, b in blocks:
        c.add(E.mark(x + 8, y - size * .33, st))
        for s in b:
            c.add(c.text(x + 24, y, s, size, "#ffffff" if st == "on" else "#d3def2", 600 if st == "on" else 500))
            y += lead
        y += 4
    return y


def money_line(c, L, st, x, y, size, anchor):
    c.add(c.text(x, y, L["money"][st], size, E.GOLD, 700 if st == "on" else 500, anchor))


def staged(c, L, st, x, y, size, anchor="start"):
    s = nb(L["stage"][st])
    if anchor == "middle":
        x -= (22 + wide(s, size)) / 2
    c.add(E.mark(x + 7, y - size * .33, st), c.text(x + 22, y, s, size, H.STAGE[st], 600))


def night(c, hz, amps):
    """The sky of picture 26 with low hills and water at the bottom."""
    W, HT = c.w, c.h
    c.add("<defs><path id='fl' d='M0-10L.7-.7 10 0 .7.7 0 10-.7.7-10 0-.7-.7Z'/></defs>", c.glow(120, 40, 460, "#6d3fd6", .26, 260), c.glow(W * .88, 120, 420, "#8a3fc9", .16, 240))
    c.add(f"<rect width='{W}' height='{hz + 4}' fill='{c.lin(0, hz * .5, 0, hz, [(0, '#1d4ed8', 0), (.6, '#1d74b8', .13), (1, '#22a6c4', .28)])}'/>")
    for amp, (sd, step, a, b) in zip(amps, ((3, 58, "#33457f", "#1d4377"), (8, 42, "#1f3468", "#122c5a"))):
        c.add(f"<path d='M-10,{hz + 2} L{H.P(H.ridge(W, hz - 3, amp, sd, step)).replace(' ', ' L')} L{W + 20},{hz + 2}Z' fill='{c.lin(0, hz - amp, 0, hz, [(0, a, .55), (1, b, .75)])}'/>")
    c.add(f"<rect y='{hz}' width='{W}' height='{HT - hz}' fill='{c.lin(0, hz, 0, HT, [(0, '#1b4a73', 1), (.25, '#142f5c', 1), (1, '#070b26', 1)])}'/>", f"<path d='M0,{hz} H{W}' stroke='#c8f5f5' stroke-opacity='.3'/>")


def done(c, L):
    """The finished SVG without the background stars that would stand on a word and read as a full stop."""
    boxes = []
    for x, y, size, anchor, s in re.findall(r"<text x='([\d.]+)' y='([\d.]+)' font-size='([\d.]+)'[^>]*text-anchor='(\w+)'[^>]*>([^<]*)<", "".join(c.body)):
        x, y, size = float(x), float(y), float(size)
        w = H.approx_w(s, size, True)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        boxes.append((x - 9, y - size, x + w + 9, y + size * .4))
    free = lambda m: "" if any(a <= float(m[1]) <= p and b <= float(m[2]) <= q for a, b, p, q in boxes) else m[0]
    svg = c.finish((L["title"].replace("_", " "), L["desc"]))
    return H.tight(re.sub(r"<circle cx='(\d+)' cy='(\d+)' r='[\d.]+' fill='#e0f2fe'[^>]*/>", free, svg))


def css(c):
    c.css.append(".go{animation:go 2.4s linear infinite}@keyframes go{from{stroke-dashoffset:-18px}to{stroke-dashoffset:-90px}}")


# ---------------------------------------------------------------- desktop
def desktop(lang):
    L, W, HT, hz = T[lang], 1200, 880, 790
    c = H.Canvas(W, HT, lang, {})
    css(c)
    night(c, hz, (34, 18))
    X, Y, R = 158, 330, 56
    top = Y + R * .42
    c.add(c.glow(X, Y, 230, "#4fc3ea", .3, 170),
          f"<path d='M-10,{hz + 2} V{f1(top + 26)} C30,{f1(top + 6)} 60,{f1(top)} 90,{f1(top)} H222 C262,{f1(top + 4)} 276,{f1(top + 70)} 290,470 C306,600 330,720 420,{hz + 2}Z' fill='{c.lin(0, top, 0, hz, [(0, '#1b3a6c', 1), (.3, '#0b1a3c', 1), (1, '#050b20', 1)])}'/>",
          "<path d='" + H.pine(38, top + 12, 46, 3) + H.pine(62, top + 6, 34, 4) + "' fill='#050d24'/>")
    xs, r, y1, y2 = (420, 712, 1000), 42, 182, 540
    road(c, "research-journal", f"M{X},{Y - R - 14} C{X},205 210,{y1} {xs[0] - r - 16},{y1}", (xs[0] - r - 5, y1), 0)
    road(c, "journal-media", f"M{xs[0] + r + 6},{y1} H{xs[1] - r - 18}", (xs[1] - r - 5, y1), 0)
    road(c, "media-school", f"M{xs[1] + r + 6},{y1} H{xs[2] - r - 16}", (xs[2] - r - 5, y1), 0)
    road(c, "school-operator", f"M{xs[2] + r + 6},{y1} H1120 Q1166,{y1} 1166,{y1 + 46} V{y2 - 46} Q1166,{y2} 1120,{y2} H{xs[2] + r + 18}", (xs[2] + r + 5, y2), 180)
    road(c, "operator-shop", f"M{xs[2] - r - 6},{y2} H{xs[1] + r + 18}", (xs[1] + r + 5, y2), 180)
    road(c, "shop-payment", f"M{xs[1] - r - 6},{y2} H{xs[0] + r + 16}", (xs[0] + r + 5, y2), 180)
    road(c, "payment-research", f"M{xs[0] - r - 6},{y2} H{X + 40} Q{X},{y2} {X},{y2 - 34} V462", (X, 448), -90)
    bx, by = 872, 430
    road(c, "school-shop", f"M{bx - 8},{by - 6} H{xs[1] + 44} Q{xs[1]},{by - 6} {xs[1]},{by + 38} V{y2 - r - 17}", (xs[1], y2 - r - 5), 90)
    E.home(c, X, Y, R)
    c.add(c.text(W / 2, 56, nb(L["title"]), 33, "#ffffff", 700, "middle"), c.text(W / 2, 90, nb(L["sub"]), 20, H.LILAC, 500, "middle"),
          c.text(X, 402, L["research"], 22, "#ffffff", 700, "middle"))
    staged(c, L, "on", X, 428, 17.5, "middle")
    y = 578
    for s in wrap(L["back"], 17.5, 230):
        c.add(c.text(X, y, s, 17.5, "#d3def2", 500, "middle"))
        y += 23
    staged(c, L, "plan", X, y + 2, 17.5, "middle")
    for i, (x, y) in enumerate([(x, y1) for x in xs] + [(x, y2) for x in xs[::-1]]):
        medal(c, i, x, y, r)
        for s in wrap(f"{i + 1}._{L['names'][i]}", 21, 285):
            c.add(c.text(x, y + 72, s, 21, "#ffffff", 700, "middle"))
            y += 25
        y -= 25
        st = STATIONS[i][2]
        if st:
            money_line(c, L, st, x, y + 97, 18, "middle")
        facts(c, i, L, x, y + (125 if st else 101), 262, 17.5, 23, True)
    x, y = bx, by
    c.add(E.mark(x + 7, y - 5.8, "dev"))
    for s in wrap(L["branch"], 17.5, 240):
        c.add(c.text(x + 22, y, s, 17.5, "#d3def2", 500))
        y += 23
    # key
    size, y = 17.5, 842
    parts = [(st, nb(L["stage"][st])) for st in E.ORDER]
    total = sum(68 + wide(s, size) + 24 for _, s in parts) + 2 * 40 + wide(L["coin"], size) + wide(L["empty"], size) + 44
    x = (W - total) / 2
    for st, s in parts:
        c.add(H.stage_line(f"M{f1(x)},{y - 6} h34", st, 2.4, "#122c5a"), E.mark(x + 51, y - 6, st), c.text(x + 66, y, s, size, H.INK2))
        x += 68 + wide(s, size) + 24
    x += 20
    for st, s in (("on", L["coin"]), ("dev", L["empty"])):
        coin(c, x + 12, y - 6, st, 14)
        c.add(c.text(x + 34, y, s, size, H.INK2))
        x += 40 + wide(s, size) + 24
    return done(c, L)


# ---------------------------------------------------------------- phone
def phone(lang):
    L, W, size, lead, r, rx, tx = T[lang], 480, 17, 23, 34, 58, 112
    # heights first: every station takes the lines it needs
    probe, tops, y = H.Canvas(W, 100, lang, {}), [], 446
    maxw = 416 - tx
    fit = lambda i: maxw - 14 * (i == 3)       # the side branch passes station 4
    head = lambda i: wrap(f"{i + 1}._{L['names'][i]}", 20, maxw - 14)
    for i in range(6):
        tops.append(y)
        y += lead * (len(head(i)) - 1)
        y = facts(probe, i, L, tx, y + (52 if STATIONS[i][2] else 27), fit(i), size, lead, False)
        if i == 2:
            branch_y = y + 6
            y += 6 + lead * len(wrap(L["branch"], size, maxw - 24))
        y += 34
    end = y
    HT = end + 250
    c = H.Canvas(W, HT, lang, {})
    css(c)
    night(c, end + 96, (26, 14))
    X, Y, R = 240, 262, 46
    top = Y + R * .42
    c.add(c.glow(X, Y, 200, "#4fc3ea", .3, 130),
          f"<path d='M30,392 C80,384 110,{f1(top + 3)} 160,{f1(top)} H322 C370,{f1(top + 3)} 400,384 450,392Z' fill='{c.lin(0, top, 0, 392, [(0, '#1b3a6c', 1), (.5, '#0b1a3c', .9), (1, '#050b20', 0)])}'/>",
          "<path d='" + H.pine(150, top + 4, 36, 3) + H.pine(132, top + 12, 28, 4) + "' fill='#050d24'/>")
    my = [t + 8 for t in tops]
    road(c, "research-journal", f"M{X - R * 1.14 - 10:.1f},{Y - 6} H92 Q{rx},{Y - 6} {rx},{Y + 28} V{my[0] - r - 16}", (rx, my[0] - r - 5), 90)
    for i, k in enumerate(("journal-media", "media-school", "school-operator", "operator-shop", "shop-payment")):
        road(c, k, f"M{rx},{my[i] + r + 6} V{my[i + 1] - r - 17}", (rx, my[i + 1] - r - 5), 90)
    ex, back = 456, end - 6
    road(c, "payment-research", f"M{rx},{my[5] + r + 6} V{back - 24} Q{rx},{back} {rx + 24},{back} H{ex - 24} Q{ex},{back} {ex},{back - 24} V{Y + 28} Q{ex},{Y - 6} {ex - 34},{Y - 6} H{X + R * 1.14 + 22:.1f}", (X + R * 1.14 + 10, Y - 6), 180)
    lines = wrap(L["branch"], size, maxw - 24)
    bx, by = tx + 24 + wide(lines[-1], size) + 8, branch_y + lead * (len(lines) - 1) - 6
    name5 = tx + wide("5. " + L["names"][4], 20, True)
    road(c, "school-shop", f"M{f1(bx)},{f1(by)} H410 Q430,{f1(by)} 430,{f1(by + 20)} V{my[4] - 34} Q430,{my[4] - 14} 410,{my[4] - 14} H{f1(name5 + 28)}", (name5 + 16, my[4] - 14), 180)
    E.home(c, X, Y, R)
    y = 48
    for s in wrap(L["title"], 25, 400):
        c.add(c.text(W / 2, y, s, 25, "#ffffff", 700, "middle"))
        y += 31
    y += 2
    for s in wrap(L["sub"], size, 430):
        c.add(c.text(W / 2, y, s, size, H.LILAC, 500, "middle"))
        y += 23
    c.add(c.text(X, 316, L["research"], 21, "#ffffff", 700, "middle"))
    staged(c, L, "on", X, 342, size, "middle")
    for i, y in enumerate(tops):
        medal(c, i, rx, my[i], r)
        for k, s in enumerate(head(i)):
            y += lead * (k > 0)
            c.add(c.text(tx, y, s, 20, "#ffffff", 700))
        st = STATIONS[i][2]
        if st:
            money_line(c, L, st, tx, y + 25, size, "start")
        facts(c, i, L, tx, y + (52 if st else 27), fit(i), size, lead, False)
    c.add(E.mark(tx + 8, branch_y - 5.6, "dev"))
    for k, s in enumerate(lines):
        c.add(c.text(tx + 24, branch_y + lead * k, s, size, "#d3def2", 500))
    y = end + 22
    for s in wrap(L["back"], size, 330):
        c.add(c.text(tx, y, s, size, "#d3def2", 500))
        y += lead
    staged(c, L, "plan", tx, y + 1, size)
    y += 68
    for k, st in enumerate(E.ORDER):
        x, yy = 28 + 216 * (k % 2), y + 30 * (k // 2)
        c.add(H.stage_line(f"M{x},{yy - 6} h34", st, 2.4, "#122c5a"), E.mark(x + 51, yy - 6, st), c.text(x + 66, yy, nb(L["stage"][st]), size, H.INK2))
    x, y = 28, y + 68
    for st, s in (("on", L["coin"]), ("dev", L["empty"])):
        coin(c, x + 13, y - 6, st, 14)
        c.add(c.text(x + 34, y, s, size, H.INK2))
        x += 50 + wide(s, size)
    return done(c, L)


# ---------------------------------------------------------------- files
def outputs():
    """{relative path: svg text}"""
    verify()
    return {os.path.join(OUT, f"{NAME}{m}.{lang}.svg"): draw(lang).replace("role='img'", 'role="img"')
            for lang in ("en", "ru") for m, draw in (("", desktop), ("-mobile", phone))}


def main(argv):
    check, bad, rsvg = "--check" in argv, [], shutil.which("rsvg-convert")
    for path, text in outputs().items():
        p = os.path.join(ROOT, path)
        png = p[:-4] + ".png"
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if old != text:
            bad.append(path)
        if check:
            if not os.path.exists(png):
                bad.append(path[:-4] + ".png (missing)")
            continue
        if old != text:
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        if "--no-png" not in argv and (old != text or not os.path.exists(png)):
            if not rsvg:
                sys.exit("founder_flow: rsvg-convert not found (use --no-png)")
            subprocess.run([rsvg, "-z", "2" if "-mobile" in path else "1.5", "-o", png, p], check=True)
    if check:
        print("out of date: " + ", ".join(bad) if bad else "ok founder_flow --check: 4 SVG + 4 PNG")
        return 1 if bad else 0
    print("written: " + (", ".join(bad) or "nothing"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
