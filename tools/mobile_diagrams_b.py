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
    note = {"en": "Outcomes are targets; full study results are pending",
            "ru": "Результаты целевые; полные итоги исследования ожидаются"}[lang]

    def draw(cv):
        y = head(cv, c["title"], note, c["tag"])
        user = cv.box(BX, y, BW, c["user"][0], c["user"][1], stroke=INK, center=True, title_size=16)
        y += user[3] + 24
        ins = []
        for t, ln, col in c["inp"]:
            b = cv.box(BX, y, BW, t, ln, stroke=col, title_size=16)
            ins.append(b)
            y += b[3] + 14
        y += 12
        ai = cv.box(BX, y, BW, c["ai"][0], c["ai"][1], stroke=VIOLET, title_size=17, center=True)
        y += ai[3] + 24
        outs = []
        for t, ln in c["out"]:
            b = cv.box(BX, y, BW, t, ln, stroke=GREEN, title_size=16, center=True)
            outs.append(b)
            y += b[3] + 14
        fan_out(cv, user, ins)
        fan_in(cv, ins, ai)
        fan_out(cv, ai, outs)
        return y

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
        met = cv.box(BX, y, BW, c["met"][0], c["met"][1], stroke=AMBER, center=True, title_size=16)
        y += met[3] + 30
        prem = cv.box(BX, y, BW, c["prem"][0], c["prem"][1], stroke=GREEN, center=True, title_size=16)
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
        y = head(cv, c["title"], None, c["tag"])
        bs = []
        for t, ln, col in c["n"]:
            b = cv.box(BX, y, BW, t, ln, stroke=col, center=True, title_size=16)
            bs.append(b)
            y += b[3] + 32
        for a, b in zip(bs, bs[1:]):
            down(cv, a, b)
        return y - 32

    return render("10-banchenko-market", lang, c["title"], c["desc"], draw)


# --- 11 cross-promotion -----------------------------------------------------------------------
def f11(lang):
    c = P.PROMO[lang]

    def draw(cv):
        y = head(cv, c["title"], None, c["tag"])
        cont = cv.box(16, y, 448, c["content"][0], c["content"][1], stroke=BLUE, title_size=16)
        y += cont[3] + 40
        panel, rows = pan(cv, 16, y, 448, c["layer"], VIOLET,
                          [[dict(title=c["int"][0], lines=c["int"][1], stroke=GREEN, title_size=16),
                            dict(title=c["ext"][0], lines=c["ext"][1], stroke=AMBER, title_size=16)]])
        ib, eb = rows[0]
        y = panel[1] + panel[3] + 40
        (buy, pbuy), y2 = row2(cv, y, [dict(title=c["buy"][0], lines=c["buy"][1], stroke=TEAL, title_size=16, center=True),
                                       dict(title=c["pbuy"][0], lines=c["pbuy"][1], stroke=TEAL, title_size=16, center=True)],
                               x0=ib[0], w=ib[2], gap=eb[0] - ib[0] - ib[2])
        y = y2 + 40
        (rev, fee), y3 = row2(cv, y, [dict(title=c["rev"][0], lines=c["rev"][1], stroke=VIOLET, title_size=16, center=True),
                                      dict(title=c["fee"][0], lines=c["fee"][1], stroke=VIOLET, title_size=16, center=True)],
                              x0=ib[0], w=ib[2], gap=eb[0] - ib[0] - ib[2])
        for b in (ib, eb):
            cv.arrow([(b[0] + b[2] / 2, cont[1] + cont[3] + 3), (b[0] + b[2] / 2, panel[1] - 4)])
        down(cv, ib, buy)
        down(cv, eb, pbuy)
        down(cv, buy, rev)
        down(cv, pbuy, fee)
        return y3

    return render("11-cross-promo", lang, c["title"], c["desc"], draw)


# --- 17 media strategy ------------------------------------------------------------------------
def f17(lang):
    c = dict(P.MEDIA[lang])
    # a number stays with the word it counts (no line break between them)
    c["raw"] = (re.sub(r"(\d) (?=[^\W\d])", "\\1\u00a0", c["raw"][0]), c["raw"][1])
    X, PW = 52, 384   # left lane is wide enough for the turned 'B2B direct' label beside its arrowhead
    rows1 = lambda spec_rows: [[s] for r in spec_rows for s in (r if isinstance(r, list) else [r])]

    def draw(cv):
        y = head(cv, c["title"], None, c["tag"])
        raw, rb = pan(cv, X, y, PW, c["raw"][0], MUTED, [c["raw"][1]])
        ai, ab = pan(cv, X, raw[1] + raw[3] + 40, PW, c["ai"][0], BLUE, [c["ai"][1]])
        pub, pb = pan(cv, X, ai[1] + ai[3] + 40, PW, c["pub"][0], AMBER, [c["pub"][1]])
        vid, vb = pan(cv, X, pub[1] + pub[3] + 40, PW, c["vid"][0], GREEN, rows1(c["vid"][1]))
        txt, tb = pan(cv, X, vid[1] + vid[3] + 34, PW, c["txt"][0], AMBER, rows1(c["txt"][1]))
        par, qb = pan(cv, X, txt[1] + txt[3] + 34, PW, c["par"][0], MUTED, rows1(c["par"][1]))
        dis, db = pan(cv, X, par[1] + par[3] + 40, PW, c["dis"][0], VIOLET, rows1(c["dis"][1]))
        fun, fb = pan(cv, X, dis[1] + dis[3] + 40, PW, c["fun"][0], AMBER, [c["fun"][1]])
        cx = X + PW / 2
        # raw -> AI -> publisher -> video fan-out
        cv.arrow([(cx, raw[1] + raw[3] + 3), (cx, ai[1] - 4)], label=c["ingest"],
                 label_at=(cx + 12, raw[1] + raw[3] + 25), anchor="start", label_color=MUTED, label_box=120)
        cv.arrow([(cx, ai[1] + ai[3] + 3), (cx, pub[1] - 4)], label=c["produce"],
                 label_at=(cx + 12, ai[1] + ai[3] + 25), anchor="start", label_color=MUTED, label_box=130)
        cv.arrow([(cx, pub[1] + pub[3] + 3), (cx, vid[1] - 4)])
        # publisher -> text fan-out (left lane)
        py, ty = pub[1] + pub[3] / 2, txt[1] + txt[3] / 2
        cv.arrow([(X - 3, py), (22, py), (22, ty), (X - 4, ty)])
        # raw -> parallel tracks (manual, left margin lane)
        cv.arrow([(X - 3, raw[1] + 40), (8, raw[1] + 40), (8, par[1] + 60), (X - 4, par[1] + 60)], color=MUTED, dashed=True)
        # fan-outs -> discovery (right lane), parallel tracks -> discovery
        dy = dis[1] + dis[3] / 2
        for tgt in (vid, txt):
            ym = tgt[1] + tgt[3] / 2
            cv.arrow([(X + PW + 3, ym), (456, ym), (456, dy), (X + PW + 4, dy)], color=VIOLET, dashed=True)
        cv.arrow([(cx, par[1] + par[3] + 3), (cx, dis[1] - 4)], color=VIOLET, dashed=True)
        # discovery -> funnel; LinkedIn long-form -> funnel as B2B direct
        cv.arrow([(cx, dis[1] + dis[3] + 3), (cx, fun[1] - 4)], color=AMBER)
        li = qb[2][0]
        fy = fun[1] + fun[3] / 2
        cv.arrow([(li[0] - 4, mid_y(li)), (22, mid_y(li)), (22, fy), (X - 4, fy)], color=AMBER)
        cv.add("<g transform='translate(%d %.0f) rotate(-90)'>%s</g>"
               % (X - 7, fy - 48, text(0, 0, c["b2b"], FS_SMALL, AMBER, "middle", 600, 0, 110)))
        y = fun[1] + fun[3] + 34
        return vlegend(cv, y, [("dashed", VIOLET, c["leg"][0]), ("dashed", MUTED, c["leg"][1]),
                               ("solid", TEAL, c["leg"][2])])

    return render("17-media-strategy", lang, c["title"], c["desc"], draw)


# --- 06 funding stack -------------------------------------------------------------------------
def f06(lang):
    c = T.FUND[lang]

    def draw(cv):
        y = head(cv, c["title"], c["sub"], c["tag"])
        srcs = []
        for name, body in c["src"]:
            tone = {"●": GREEN, "◐": TEAL, "○": AMBER}[body[-1][0]]
            b = cv.box(BX, y, 390, name, body[:-1], [(body[-1], tone)], stroke=BLUE, title_size=16, center=True)
            srcs.append(b)
            y += b[3] + 12
        y += 18
        ops = cv.box(BX, y, 390, c["ops"], [], stroke=GREEN, title_size=17, center=True)
        y += ops[3] + 30
        prod = cv.box(BX, y, 390, c["prod"], [], stroke=AMBER, title_size=17, center=True)
        y += prod[3]
        for s in srcs:
            cv.arrow([right(s), (456, mid_y(s))], color=MUTED)
        cv.add("<line x1='456' y1='%s' x2='456' y2='%s' stroke='%s' stroke-width='2'/>" % (mid_y(srcs[0]), mid_y(ops), MUTED))
        cv.arrow([(456, mid_y(ops)), into_right(ops)], color=MUTED)
        down(cv, ops, prod, MUTED)
        cv.arrow([left(prod), (LRAIL, mid_y(prod)), (LRAIL, mid_y(srcs[0])), left(srcs[0])], color=VIOLET, dashed=True)
        return vlegend(cv, y + 34, [("dashed", VIOLET, c["legend"])])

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
            title = e["title"] if e["title"][:1] in "■▲●◆★○◐" else ((e["glyph"] + " " + e["title"]).strip())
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
        y, has_bar = lane_panels(cv, y, T.acc_lanes(lang), lang, c["break"])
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
