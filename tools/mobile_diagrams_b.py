#!/usr/bin/env python3
"""Phone (portrait, 480-unit wide) variants of the figures built by diagrams_products.py and
diagrams_timelines.py: 03, 06, 07, 08, 09, 10, 11, 12, 17.

Same labels, nodes and arrows as the desktop figures (the data dicts are imported from the desktop
modules, nothing is retyped); panels that sit side by side are stacked into one column. Output:
docs/assets/diagrams/<stem>-mobile.<lang>.svg and .png (rsvg-convert -w 960).

    python3 tools/mobile_diagrams_b.py
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import diagrams_products as P  # noqa: E402
import diagrams_timelines as T  # noqa: E402
import diagrams_core as core  # noqa: E402
from svgkit import (Canvas, text, wrap, ROOT, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, MUTED, INK,  # noqa: E402
                    LINE, FS_SMALL)

OUT = "docs/assets/diagrams/"
W = 480
BX, BW = 36, 408          # box column used where side rails are drawn
LRAIL, RRAIL = 18, 462
right, left, top, bottom, mh, pan = P.right, P.left, P.top, P.bottom, P.mh, P.pan


# --- helpers ----------------------------------------------------------------------------------
def head(cv, title, sub, tag):
    cv.add(text(16, 26, tag, 15, TEAL, "start", 700, 2, 448))
    y = 56
    for ln in wrap(title, 22, 448, True):
        cv.add(text(16, y, ln, 22, INK, "start", 700))
        y += 28
    y -= 6
    if sub:
        for ln in wrap(sub, 15, 448):
            cv.add(text(16, y, ln, 15, MUTED))
            y += 19
        y -= 4
    return y + 20


def para(cv, x, y, s, width, color=MUTED, size=15, weight=400, anchor="start"):
    for ln in wrap(s, size, width, weight >= 600):
        cv.add(text(x, y, ln, size, color, anchor, weight))
        y += size + 5
    return y


def vlegend(cv, y, items):
    """items [(kind, colour, text)] stacked; the text is always words."""
    for kind, col, s in items:
        mid = cv._marker(col)
        dash = " stroke-dasharray='7 6'" if kind == "dashed" else ""
        cv.add("<line x1='16' y1='%s' x2='56' y2='%s' stroke='%s' stroke-width='2'%s marker-end='url(#%s)'/>"
               % (y - 5, y - 5, col, dash, mid))
        y = para(cv, 66, y, s, 400, MUTED, 15)
        y += 6
    return y


def mid_y(b):
    return b[1] + b[3] / 2


def into_right(b):
    return (b[0] + b[2] + 4, mid_y(b))


def fan_out(cv, src, tgts, rail=LRAIL, color=TEAL):
    for t in tgts:
        cv.arrow([left(src), (rail, mid_y(src)), (rail, mid_y(t)), left(t)], color=color)


def fan_in(cv, srcs, dst, rail=RRAIL, color=TEAL):
    for s in srcs:
        cv.arrow([right(s), (rail, mid_y(s)), (rail, mid_y(dst)), into_right(dst)], color=color)


def down(cv, a, b, color=TEAL, **kw):
    cv.arrow([bottom(a), top(b)], color=color, **kw)


def row2(cv, y, specs, x0=16, w=218, gap=12):
    """Two boxes side by side of equal height; returns (rects, bottom y)."""
    hmax = max(mh(w, s) for s in specs)
    rects = []
    for i, s in enumerate(specs):
        rects.append(cv.box(x0 + i * (w + gap), y, w, h=hmax, **s))
    return rects, y + hmax


def render(stem, lang, title, desc, draw):
    probe = Canvas(W, 9000, title, desc)
    end = draw(probe)
    cv = Canvas(W, int(end + 16), title, desc)
    draw(cv)
    rel = OUT + "%s-mobile.%s.svg" % (stem, lang)
    cv.save(rel)
    png = rel[:-3] + "png"
    subprocess.run(["rsvg-convert", "-w", "960", os.path.join(ROOT, rel), "-o", os.path.join(ROOT, png)], check=True)
    return [rel, png]


# --- 08 cognitive stack -----------------------------------------------------------------------
def f08(lang):
    c = P.STACK[lang]

    def draw(cv):
        y = head(cv, c["title"], c["sub"], c["tag"])
        user = cv.box(BX, y, BW, c["user"][0], c["user"][1], stroke=INK, center=True, title_size=16)
        y += user[3] + 24
        ins = []
        for t, ln, s in c["inp"]:
            b = core.sbox(cv, BX, y, BW, t, ln, [s], title_size=16)
            ins.append(b)
            y += b[3] + 14
        y += 12
        t, ln, s = c["ai"]
        ai = core.sbox(cv, BX, y, BW, t, ln, [s], title_size=17, center=True)
        y += ai[3] + 24
        outs = []
        for t, ln, s in c["out"]:
            b = core.sbox(cv, BX, y, BW, t, ln, [s], title_size=16, center=True)
            outs.append(b)
            y += b[3] + 14
        fan_out(cv, user, ins)
        fan_in(cv, ins, ai)
        for t in outs:
            cv.arrow([left(ai), (LRAIL, mid_y(ai)), (LRAIL, mid_y(t)), left(t)], color=MUTED, dashed=True,
                     animate=False)
        return core.legend_row(cv, 16, y + 20, c["leg"], 448) + 4

    return render("08-cognitive-stack", lang, c["title"], c["desc"], draw)


# --- 09 DAAT loop -----------------------------------------------------------------------------
def f09(lang):
    c = P.LOOP[lang]
    note = {"en": "Metrics are target outcomes; full study results are pending",
            "ru": "Метрики — целевые результаты; полные итоги исследования ожидаются"}[lang]

    def draw(cv):
        y = head(cv, c["title"], note, c["tag"])
        dc = cv.box(BX, y, BW, c["dc"][0], c["dc"][1], stroke=VIOLET, center=True, title_size=16)
        y += dc[3] + 30
        worn = cv.box(BX, y, BW, c["worn"][0], c["worn"][1], stroke=INK, center=True, title_size=16)
        y += worn[3] + 24
        sens = []
        for t, ln, col in c["sens"]:
            b = cv.box(BX, y, BW, t, ln, stroke=col, title_size=16)
            sens.append(b)
            y += b[3] + 14
        y += 12
        ai = cv.box(BX, y, BW, c["ai"][0], c["ai"][1], stroke=VIOLET, center=True, title_size=16)
        y += ai[3] + 30
        met = cv.box(BX, y, BW, c["met"][0], c["met"][1], [(c["met_st"], AMBER)], stroke=AMBER, center=True,
                     title_size=16)
        y += met[3] + 30
        prem = cv.box(BX, y, BW, c["prem"][0], c["prem"][1], [(c["prem_st"], AMBER)], stroke=VIOLET, center=True,
                      title_size=16)
        y += prem[3]
        down(cv, dc, worn)
        fan_out(cv, worn, sens)
        fan_in(cv, sens, ai)
        down(cv, ai, met)
        down(cv, met, prem)
        return y

    return render("09-daat-loop", lang, c["title"], c["desc"], draw)


# --- 10 Banchenko-Market ----------------------------------------------------------------------
def f10(lang):
    c = P.BANCH[lang]

    def draw(cv):
        y = head(cv, c["title"], c["sub"], c["tag"])
        bs = []
        for t, ln, s in c["n"]:
            b = core.sbox(cv, BX, y, BW, t, ln, s, center=True, title_size=16)
            bs.append(b)
            y += b[3] + 32
        for i, (a, b) in enumerate(zip(bs, bs[1:])):
            live = i == 0  # only the entry step runs today
            down(cv, a, b, TEAL if live else MUTED, dashed=not live, animate=False)
        return core.legend_row(cv, 16, y - 32 + 40, c["leg"], 448) + 4

    return render("10-banchenko-market", lang, c["title"], c["desc"], draw)


# --- 11 cross-promotion -----------------------------------------------------------------------
def f11(lang):
    c = P.PROMO[lang]

    def draw(cv):
        y = head(cv, c["title"], c["sub"], c["tag"])
        cont = core.sbox(cv, BX, y, BW, *c["content"], title_size=16)
        y += cont[3] + 34
        cv.add(text(BX, y, c["layer"], 15, VIOLET, "start", 700, 1.2, BW))
        y += 14
        banners = []
        for kb, k1, k2 in (("int", "buy", "rev"), ("ext", "pbuy", "fee")):
            b = core.sbox(cv, BX, y, BW, *c[kb], title_size=16)
            banners.append(b)
            y += b[3] + 30
            (p, r), y2 = row2(cv, y, [dict(title=c[k1][0], lines=c[k1][1], stroke=TEAL, title_size=16, center=True),
                                      dict(title=c[k2][0], lines=c[k2][1], stroke=TEAL, title_size=16, center=True)],
                              x0=BX, w=188, gap=BW - 2 * 188)
            cv.arrow([(p[0] + 40, b[1] + b[3] + 3), (p[0] + 40, p[1] - 4)])
            cv.arrow([right(p), left(r)])
            y = y2 + 34
        fan_out(cv, cont, banners)
        y -= 34
        y += 28
        t, lines = c["ex"]
        slot = len(cv.o)
        cv.add(text(36, y + 32, t, 15, MUTED, "start", 700, 1.2, 400))
        yy = y + 56
        for ln in lines:
            yy = para(cv, 36, yy, ln, 408, INK, 15) + 6
        frag = cv.o[slot:]
        del cv.o[slot:]
        cv.panel(16, y, 448, yy - y + 4, None, LINE)
        cv.o.extend(frag)
        return core.legend_row(cv, 16, yy + 40, c["leg"], 448) + 4

    return render("11-cross-promo", lang, c["title"], c["desc"], draw)


# --- 17 media strategy ------------------------------------------------------------------------
def f17(lang):
    c = P.MEDIA[lang]

    def draw(cv):
        y = head(cv, c["title"], c["sub"], c["tag"])
        boxes = []
        for t, l in c["boxes"]:
            b = cv.box(BX, y, BW, t, l, stroke=TEAL, title_size=16)
            if boxes:
                down(cv, boxes[-1], b)
            boxes.append(b)
            y = b[1] + b[3] + 30
        d = cv.box(BX, y, BW, c["dis"][0], c["dis"][1], stroke=VIOLET, title_size=16)
        down(cv, boxes[-1], d)
        y = d[1] + d[3] + 30
        l = cv.box(BX, y, BW, c["lead"][0], c["lead"][1], [(c["planned"], AMBER)], stroke=VIOLET, title_size=16)
        down(cv, d, l)
        y = l[1] + l[3] + 30
        m = cv.box(BX, y, BW, c["manual"][0], c["manual"][1], stroke=MUTED, title_size=16)
        # asset -> manual track (left rail, dashed); manual -> discovery (right rail, dashed, upwards)
        cv.arrow([left(boxes[0]), (LRAIL, mid_y(boxes[0])), (LRAIL, mid_y(m)), left(m)], color=MUTED, dashed=True)
        cv.arrow([right(m), (RRAIL, mid_y(m)), (RRAIL, mid_y(d)), into_right(d)], color=MUTED, dashed=True)
        y = m[1] + m[3] + 34
        return vlegend(cv, y, c["leg"])

    return render("17-media-strategy", lang, c["title"], c["desc"], draw)


# --- 06 funding stack -------------------------------------------------------------------------
def f06(lang):
    c = T.FUND[lang]

    def draw(cv):
        y = head(cv, c["title"], c["sub"], c["tag"])
        srcs = T.fund_cards(cv, c, BX, y, 402)
        y = srcs[-1][1] + srcs[-1][3] + 30
        ops = cv.box(BX, y, 402, c["ops"], [], stroke=TEAL, title_size=17, center=True)
        y += ops[3] + 30
        prod = cv.box(BX, y, 402, c["prod"], [], stroke=TEAL, title_size=17, center=True)
        y += prod[3]
        for s in srcs:
            cv.arrow([right(s), (460, mid_y(s))], color=MUTED)
        cv.add("<line x1='460' y1='%s' x2='460' y2='%s' stroke='%s' stroke-width='2'/>" % (mid_y(srcs[0]), mid_y(ops), MUTED))
        cv.arrow([(460, mid_y(ops)), into_right(ops)], color=MUTED)
        down(cv, ops, prod, MUTED)
        cv.arrow([left(prod), (LRAIL, mid_y(prod)), (LRAIL, mid_y(srcs[0])), left(srcs[0])], color=VIOLET, dashed=True)
        y += 12
        for ln in wrap(c["loop"], 15, 402, True):
            y += 20
            cv.add(text(BX, y, ln, 15, VIOLET, "start", 600))
        y += 24
        slot = len(cv.o)
        end = T.fund_note(cv, c, 36, y + 36, 400)
        frag = cv.o[slot:]
        del cv.o[slot:]
        cv.panel(16, y, 448, end - y, None, LINE)
        cv.o.extend(frag)
        return core.legend_row(cv, 16, end + 34, c["legend"], 448) + 4

    return render("06-funding-stack", lang, c["title"], c["desc"], draw)


# --- 07 frequency ladder ----------------------------------------------------------------------
def f07(lang):
    c = T.LAD[lang]
    r = c["rungs"]
    desc = (c["title"] + ". " + "; ".join("%s: %s" % (n, ", ".join(b)) for n, b, _ in r) + ". "
            + c["aff"][0] + " (" + " ".join(c["aff_lab"]) + ").")

    def draw(cv):
        y = head(cv, c["title"], c["sub"], c["tag"])
        bs = []
        for i, (name, body, col) in enumerate(r):
            b = cv.box(16 + i * 20, y, 300, name, body, stroke=col, title_size=16, center=True)
            bs.append(b)
            y += b[3] + 30
        for a, b in zip(bs, bs[1:]):
            ax = b[0] + 40
            cv.arrow([(ax, a[1] + a[3] + 3), (ax, b[1] - 4)], color=MUTED)
        y += 14 + 26   # clear gap: the affiliate sale is not a rung, only the dashed arrow links it
        aff = cv.box(16, y, 260, c["aff"][0], c["aff"][1], stroke=AMBER, title_size=16, center=True)
        m = bs[1]
        cv.arrow([right(m), (RRAIL + 4, mid_y(m)), (RRAIL + 4, mid_y(aff)), into_right(aff)], color=VIOLET, dashed=True)
        for i, ln in enumerate(c["aff_lab"]):
            cv.label(362, mid_y(aff) - 26 + i * 17, ln, FS_SMALL, INK, "middle", 600, 184)
        y += aff[3]
        return vlegend(cv, y + 34, [("dashed", VIOLET, c["legend"])])

    return render("07-frequency-ladder", lang, c["title"], desc, draw)


# --- 03 / 12 timelines ------------------------------------------------------------------------
def lane_panels(cv, y, lanes, lang, break_txt, with_sub=False):
    """One panel per lane, events as stacked boxes in date order; the axis break between 2018 and 2024
    is written inside a lane that has events on both sides. Year-only events carry the year bar."""
    bars = []
    for lane in lanes:
        evs = sorted(lane["events"], key=lambda e: (e["date"][0], e["date"][1] or 0, e["date"][2] or 0))
        specs, meta = [], []
        if with_sub and lane.get("sub"):
            specs.append([dict(lines=lane["sub"], stroke=LINE)])
            meta.append(None)
        crossed = False
        has_old = any(e["date"][0] < 2019 for e in evs)
        for e in evs:
            if has_old and not crossed and e["date"][0] >= 2024:
                specs.append([dict(lines=break_txt, stroke=LINE)])
                meta.append(None)
                crossed = True
            title = e["title"] if e["title"][:1] in "■▲●◆★○◐×©" else ((e["glyph"] + " " + e["title"]).strip())
            specs.append([dict(title=title, lines=e["lines"], stroke=e.get("color", lane["color"]), title_size=16)])
            meta.append(e)
        title = (lane["glyph"] + " " + lane["name"]).strip()
        p, rects = pan(cv, 16, y, 448, title, lane["color"], specs)
        for e, rr in zip(meta, rects):
            if e is not None and e["date"][1] is None:
                b = rr[0]
                cv.add("<rect x='%.1f' y='%.1f' width='40' height='8' rx='4' fill='%s' fill-opacity='0.7'/>"
                       % (b[0] + b[2] - 54, b[1] + 14, e.get("color", lane["color"])))
                bars.append(e)
        y = p[1] + p[3] + 20
    return y, bool(bars)


def bar_note(cv, y, s):
    cv.add("<rect x='16' y='%s' width='40' height='8' rx='4' fill='%s' fill-opacity='0.7'/>" % (y - 8, MUTED))
    return para(cv, 66, y, s, 400, MUTED, 15)


def f03(lang):
    c = T.ACC[lang]
    lanes0 = T.acc_lanes(lang)
    desc = c["title"] + ". " + T.words(lang, lanes0)

    def draw(cv):
        y = head(cv, c["title"], c["sub"], c["tag"])
        labs = [e[0][0] for e in c["epochs"]]
        for i in range(0, len(labs), 2):
            specs = [dict(title=l, stroke=MUTED, title_size=16, center=True, pad=8) for l in labs[i:i + 2]]
            _, y = row2(cv, y, specs)
            y += 12
        y += 12
        y, has_bar = lane_panels(cv, y, T.acc_lanes(lang), lang, c["break"], with_sub=True)
        if has_bar:
            y = bar_note(cv, y + 4, c["bar"])
        return y

    return render("03-accreditations-timeline", lang, c["title"], desc, draw)


def f12(lang):
    c = T.EPOCH12[lang]
    lanes0 = T.company_lanes(lang)
    desc = c["title"] + ". " + T.words(lang, lanes0)

    def draw(cv):
        y = head(cv, c["title"], c["sub"], c["tag"])
        y, has_bar = lane_panels(cv, y, T.company_lanes(lang), lang, T.ACC[lang]["break"], with_sub=True)
        if has_bar:
            y = bar_note(cv, y + 4, c["bar"])
        return y

    return render("12-company-epochs", lang, c["title"], desc, draw)


def build():
    out = []
    for lang in ("en", "ru"):
        for f in (f03, f06, f07, f08, f09, f10, f11, f12, f17):
            out += f(lang)
    return out


if __name__ == "__main__":
    build()
