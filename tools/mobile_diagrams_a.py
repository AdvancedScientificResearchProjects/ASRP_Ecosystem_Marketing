#!/usr/bin/env python3
"""Phone (portrait, viewBox 480 wide) variants of the diagrams built by diagrams_core.py and
diagrams_funnels.py: 01, 02, 18, 04, 13, 14, 15, 16.

Labels, relations and order are read from the desktop generators' own dictionaries (imported), so
the phone figure carries exactly the same text; only the arrangement changes (one column, top to
bottom). Output: docs/assets/diagrams/<stem>-mobile.<lang>.svg + .png (rsvg-convert -w 960).

    python3 tools/mobile_diagrams_a.py
"""
import math
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import diagrams_core as core  # noqa: E402
import diagrams_funnels as fun  # noqa: E402
from svgkit import (Canvas, text, wrap, fit, ROOT, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, MUTED, INK,  # noqa: E402
                    FS_SMALL, FS_KICKER)

OUT = "docs/assets/diagrams/"
RSVG = "/opt/homebrew/bin/rsvg-convert"
W = 480
M = 16
CW = W - 2 * M  # 448


# --- shared helpers -------------------------------------------------------------------------
def header(cv, tag, head, sub=None):
    cv.add(text(M, 34, tag, FS_KICKER, TEAL, "start", 700, 2, CW))
    y = 66
    for ln in wrap(head, 22, CW, True):
        cv.add(text(M, y, ln, 22, INK, "start", 700))
        y += 28
    y -= 28
    if sub:
        for ln in wrap(sub, FS_SMALL, CW):
            y += 22
            cv.add(text(M, y, ln, FS_SMALL, MUTED))
    return y + 30


def draw_legend(cv, y, items):
    for it in items:
        fit(it[2], FS_SMALL, 400)
        cv.legend(M, y + 14, [it])
        y += 26
    return y


def behind(cv, slot, fn, *a):
    """Run a drawing call and move what it drew to position `slot` (behind boxes drawn earlier)."""
    n = len(cv.o)
    fn(*a)
    frag = cv.o[n:]
    del cv.o[n:]
    cv.o[slot:slot] = frag


def make(stem, lang, title, desc, tag, head, sub, body, legend):
    H = 4000
    for _ in range(2):
        cv = Canvas(W, H, title, desc)
        y = header(cv, tag, head, sub)
        y = body(cv, y)
        y = draw_legend(cv, y + 8, legend)
        H = int(math.ceil(y + 14))
    rel = OUT + "%s-mobile.%s.svg" % (stem, lang)
    cv.save(rel)
    png = rel[:-3] + "png"
    tool = RSVG if os.path.exists(RSVG) else shutil.which("rsvg-convert")
    if not tool:
        print("rsvg-convert not found: PNG not rendered", file=sys.stderr)
        return [rel]
    r = subprocess.run([tool, "-w", "960", os.path.join(ROOT, rel), "-o", os.path.join(ROOT, png)],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("rsvg-convert failed for %s: %s" % (rel, r.stderr.strip()))
    return [rel, png]


def vstack_arrow(cv, a, b, x=None, color=TEAL, dashed=False):
    x = a[0] + a[2] / 2 if x is None else x
    cv.arrow([(x, a[1] + a[3] + 3), (x, b[1] - 4)], color=color, dashed=dashed)


def vchain(cv, y, stages, x=M, w=CW, gap=30, last_final=True):
    boxes = []
    for i, (n, t, l, s) in enumerate(stages):
        b = fun.stage(cv, x, y, w, None, n, t, l, s, final=(last_final and i == len(stages) - 1))
        boxes.append(b)
        y = b[1] + b[3] + gap
    for a, b in zip(boxes, boxes[1:]):
        vstack_arrow(cv, a, b)
    return boxes, y - gap


# --- 01 taxonomy ----------------------------------------------------------------------------
def taxonomy(lang):
    c = core.TAX[lang]

    def body(cv, y):
        sso = core.sbox(cv, M, y, CW, c["sso"][0], c["sso"][1], core.sso_status(lang, c), stroke=TEAL,
                        dashed=False, title_size=17)
        y = sso[1] + sso[3] + 22
        mids = []
        for name, groups in c["clusters"]:
            # status word on its own row, items under it: the phone column is too narrow for two columns
            b = core.tax_band(cv, 44, y, W - M - 44, name, groups, size=16, col_w=core.GW + 1)
            mids.append(b[1] + 30)
            y = b[1] + b[3] + 12
        for m in mids:
            cv.arrow([(26, sso[1] + sso[3] + 3), (26, m), (40, m)], color=TEAL)
        return core.legend_row(cv, M, y + 22, c["legend"], CW)
    return make("01-taxonomy", lang, c["title"], c["desc"], c["tag"], c["title"], c["sub"], body, [])


# --- 02 money flow --------------------------------------------------------------------------
def money(lang):
    c = core.MONEY[lang]
    LX, RX, BW = 12, 264, 204
    gaps = [22, 22, 58, 22, 22, 22, 22]

    def need(t, ln, st=()):
        cv0 = Canvas(10, 10, "t", "d")
        if st:
            return core.sbox(cv0, 0, 0, BW, t, ln, st, title_size=16)[3]
        return cv0.box(0, 0, BW, t, ln, title_size=16)[3]

    def body(cv, y):
        cv.label(LX, y, c["cols"][0], FS_SMALL, MUTED, "start", 800, 250)
        cv.label(W - 12, y, c["cols"][1], FS_SMALL, TEAL, "end", 800, 150)
        y0 = y + 14
        pay, st = c["pay"], c["pay_st"]
        src, mid = c["src"], c["mid"]
        # every card is sized to its own text (no stretched cards); a card that serves two rows sits centred on
        # them and its arrows branch in the gutter (fan-out left, fan-in right)
        spec_l = [(mid[0], 0, 1), (src[0], 2, 2), (mid[1], 3, 4), (src[1], 5, 5), (src[2], 6, 6), (src[3], 7, 7)]
        spec_r = [(pay[0], 0, 0), (pay[1], 1, 3), (pay[2], 4, 4), (pay[3], 5, 5), (pay[4], 6, 7)]
        hl = [need(t_, ln_) for (t_, ln_), _, _ in spec_l]
        hrr = [need(t_, ln_, [st[k]]) for k, ((t_, ln_), _, _) in enumerate(spec_r)]
        both = list(zip(hl, spec_l)) + list(zip(hrr, spec_r))
        hr = [0] * 8
        for hh, (_, a, b) in both:
            if a == b:
                hr[a] = max(hr[a], hh)
        hr = [max(h, 46) for h in hr]
        for hh, (_, a, b) in both:
            if a != b:  # a spanning card must still fit its rows
                short = hh - (sum(hr[a:b + 1]) + sum(gaps[a:b]))
                for i in range(a, b + 1):
                    hr[i] += max(short, 0) / (b - a + 1)
        tops = []
        t = y0
        for i in range(8):
            tops.append(t)
            t += hr[i] + (gaps[i] if i < 7 else 0)

        def cy(i):
            return tops[i] + hr[i] / 2

        def place(hh, a, b):
            return (tops[a] + tops[b] + hr[b]) / 2 - hh / 2
        lb = [cv.box(LX, place(hh, a, b), BW, tl, ln, stroke=MUTED, h=hh, title_size=16)
              for hh, ((tl, ln), a, b) in zip(hl, spec_l)]
        rb = [core.sbox(cv, RX, place(hh, a, b), BW, tl, ln, [st[k]], h=hh, title_size=16)
              for k, (hh, ((tl, ln), a, b)) in enumerate(zip(hrr, spec_r))]
        gx_l, gx_r = LX + BW + 12, RX - 14
        # (left card, right card, row of the link)
        for li, ri, r in [(0, 0, 0), (0, 1, 1), (2, 1, 3), (2, 2, 4), (3, 3, 5), (4, 4, 6), (5, 4, 7)]:
            a, b = lb[li], rb[ri]
            ya, yb, yr = a[1] + a[3] / 2, b[1] + b[3] / 2, cy(r)
            pts = [(LX + BW + 3, ya)]
            if abs(ya - yr) > 1:
                pts += [(gx_l, ya), (gx_l, yr)]
            if abs(yb - yr) > 1:
                pts += [(gx_r, yr), (gx_r, yb)]
            pts.append((RX - 4, yb))
            cv.arrow(pts, color=TEAL)
        # data feed: bot -> GMS, dashed, in the left column
        bot, gm = lb[1], lb[2]
        bx = 40
        cv.arrow([(bx, bot[1] + bot[3] + 3), (bx, gm[1] - 4)], color=VIOLET, dashed=True)
        fl = wrap(c["feed"], FS_SMALL, 140)
        fy = (bot[1] + bot[3] + gm[1]) / 2 + 5 - (len(fl) - 1) * 8.5
        for i, ln in enumerate(fl):
            cv.label(bx + 12, "%.1f" % (fy + i * 17), ln, FS_SMALL, VIOLET, "start", 600)
        y = max(b[1] + b[3] for b in lb + rb)
        return core.legend_row(cv, M, y + 34, c["legend"], CW)
    return make("02-money-flow", lang, c["title"], c["desc"], c["tag"], c["title"], c["sub"], body, [])


# --- 18 data flow ---------------------------------------------------------------------------
def data_flow(lang):
    c = core.DATA[lang]
    X, BWD = 44, 400           # card column; left rail: feedback path, right rail: layer -> outputs

    def body(cv, y):
        def col_label(y, s):
            cv.label(X, y, s, FS_SMALL, MUTED, "start", 700, BWD)
            return y + 14
        y = col_label(y + 4, c["cols"][0])
        courses = core.sbox(cv, X, y, BWD, *c["courses"], title_size=16)
        bot = core.sbox(cv, X, courses[1] + courses[3] + 16, BWD, *c["bot"], title_size=16)
        y = col_label(bot[1] + bot[3] + 40, c["cols"][1])
        layer = core.sbox(cv, X, y, BWD, *c["layer"], title_size=16)
        vstack_arrow(cv, bot, layer, x=X + BWD - 60)
        cy, ly = courses[1] + courses[3] / 2, layer[1] + layer[3] / 2
        cv.arrow([(X + BWD + 3, cy), (X + BWD + 14, cy), (X + BWD + 14, ly), (X + BWD + 4, ly)])
        y = col_label(layer[1] + layer[3] + 40, c["cols"][2])
        outs = []
        for k in ("pubs", "gms", "gfs"):  # GFS last: its arrow to the rating then crosses no card
            b = core.sbox(cv, X, y, BWD, *c[k], title_size=16)
            outs.append(b)
            y = b[1] + b[3] + 16
        rail = X + BWD + 8
        for b in outs:
            cv.arrow([(X + BWD - 60, layer[1] + layer[3] + 3), (X + BWD - 60, layer[1] + layer[3] + 22),
                      (rail, layer[1] + layer[3] + 22), (rail, b[1] + b[3] / 2), (X + BWD + 4, b[1] + b[3] / 2)])
        y = col_label(y + 24, c["cols"][3])
        kap = core.sbox(cv, X, y + 28, BWD, *c["kap"], title_size=16)
        g = outs[2]
        cv.arrow([(X + 120, g[1] + g[3] + 3), (X + 120, kap[1] - 4)], color=VIOLET, dashed=True)
        cv.label(X + 132, kap[1] - 10, c["e_out"], FS_SMALL, VIOLET, "start", 600, 280)
        # feedback: from the rating up the left rail into the sources
        cv.arrow([(X - 4, kap[1] + kap[3] / 2), (20, kap[1] + kap[3] / 2), (20, bot[1] + bot[3] / 2),
                  (X - 4, bot[1] + bot[3] / 2)], color=VIOLET, dashed=True)
        y = kap[1] + kap[3] + 24
        for ln in wrap(c["e_back"], FS_SMALL, CW):
            cv.label(M, y, ln, FS_SMALL, VIOLET, "start", 600)
            y += 20
        return core.legend_row(cv, M, y + 14, c["legend"], CW)
    return make("18-data-flow", lang, c["title"], c["desc"], c["tag"], c["head"], c["sub"], body, [])


# --- funnels --------------------------------------------------------------------------------
def fun_legend(lang, extra=()):
    a, b = fun.LEG_STEP[lang]
    return [("solid", TEAL, a), ("dot", VIOLET, b)] + list(extra)


def status_legend(cv, y, items):
    return core.legend_row(cv, M, y + 22, items, CW)


def uap(lang):
    c = fun.UAP[lang]

    def body(cv, y):
        y = vchain(cv, y + 12, [(str(i + 1), t, l, s) for i, (t, l, s) in enumerate(c["st"])])[1]
        return status_legend(cv, y + 6, c["leg"])
    return make("04-uap-funnel", lang, c["title"], c["desc"], c["tag"], c["title"], c["sub"], body, [])


def plasma(lang):
    c = fun.PLASMA[lang]

    def body(cv, y):
        boxes, y = vchain(cv, y + 12, [(str(i + 1), t, l, st) for i, (t, l, st) in enumerate(c["st"])],
                          last_final=False)
        last = boxes[-1]
        y += 34
        for n, t, l, s in c["out"]:
            b = fun.stage(cv, 56, y, 408, None, n, t, l, s, final=True)
            cy = b[1] + b[3] / 2
            cv.arrow([(40, last[1] + last[3] + 3), (40, cy), (52, cy)])
            y = b[1] + b[3] + 16
        return status_legend(cv, y - 10, c["leg"])
    return make("13-plasma-funnel", lang, c["title"], c["desc"], c["tag"], c["title"], c["sub"], body, [])


def agri(lang):
    c = fun.AGRI[lang]

    def body(cv, y):
        y = vchain(cv, y + 12, [(str(i + 1), t, l, s) for i, (t, l, s) in enumerate(c["st"])])[1]
        return status_legend(cv, y + 6, c["leg"])
    return make("14-agri-funnel", lang, c["title"], c["desc"], c["tag"], c["head"], c["sub"], body, [])


def gfs(lang):
    c = fun.GFS[lang]

    def body(cv, y):
        bw = 432  # leaves a rail at x = 464 for the money arrow into the model
        boxes, y = vchain(cv, y + 12, c["chain"], w=bw, last_final=False)
        model, fc = boxes[2], boxes[3]
        y += 34
        for n, t, l, s in c["buy"]:
            b = fun.stage(cv, 56, y, bw - 40, None, n, t, l, s, final=True)
            cy = b[1] + b[3] / 2
            cv.arrow([(36, fc[1] + fc[3] + 3), (36, cy), (52, cy)])
            y = b[1] + b[3] + 16
        pr, _ = fun.gfs_panel(cv, M, y + 40, bw, c, 1)
        mcy = model[1] + model[3] / 2
        cv.arrow([(pr[0] + pr[2] + 3, pr[1] + 30), (464, pr[1] + 30), (464, mcy),
                  (model[0] + model[2] + 4, mcy)], color=MUTED)
        cv.label(pr[0] + pr[2] - 4, pr[1] - 12, c["funds"] + " ↑", FS_SMALL, MUTED, "end", 600, 300)
        return status_legend(cv, pr[1] + pr[3] + 6, c["leg"])
    return make("15-gfs-with-funding", lang, c["title"], c["desc"], c["tag"], c["title"], c["sub"], body, [])


def engagement(lang):
    c = fun.ENG[lang]

    def body(cv, y):
        y += 12
        boxes = []
        cases = {5: "case6", 6: "case7"}
        prev = None
        AX = 90
        for i, (t, l) in enumerate(c["st"]):
            last = i == len(c["st"]) - 1
            b = fun.stage(cv, M, y, CW, None, str(i + 1), t, l, [c["sst"][i]], final=last)
            boxes.append(b)
            if prev is not None:
                cv.arrow([(AX, prev[1] + prev[3] + 3), (AX, b[1] - 4)])
            y = b[1] + b[3]
            if i in cases:
                ct, cl, cs = c[cases[i]]
                cb = core.sbox(cv, 120, y + 46, 344, ct, cl, cs, stroke=VIOLET, title_size=15, center=True)
                cv.arrow([(170, y + 3), (170, cb[1] - 4)], color=VIOLET, dashed=True)
                cv.label(182, y + 30, c["cur"], FS_SMALL, INK, "start", 600, 300)
                y = cb[1] + cb[3]
            prev = b
            y += 30
        return status_legend(cv, y - 24, [("arrow", TEAL, False, fun.LEG_STEP[lang][0]),
                                          ("arrow", VIOLET, True, c["leg"])] + c["sleg"])
    return make("16-engagement-funnel", lang, c["title"], c["desc"], c["tag"], c["head"], c["sub"], body, [])


def build():
    out = []
    for lang in ("en", "ru"):
        for fn in (taxonomy, money, data_flow, uap, plasma, agri, gfs, engagement):
            out += fn(lang)
    return out


if __name__ == "__main__":
    build()
