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
        sso = cv.box(M, y, CW, c["sso"][0], c["sso"][1], stroke=TEAL, center=True, title_size=17)
        y = sso[1] + sso[3] + 30
        for i, (name, col, lines, status) in enumerate(c["clusters"]):
            b = cv.box(56, y, 408, name, lines, status, stroke=col, title_size=16)
            xb = 32 - 6 * i  # buses stay left of the arrowheads (tip at 52, head ~12 wide)
            cv.arrow([(xb, sso[1] + sso[3] + 3), (xb, b[1] + b[3] / 2), (52, b[1] + b[3] / 2)], color=col)
            y = b[1] + b[3] + 16
        return y - 16
    return make("01-taxonomy", lang, c["title"], c["desc"], c["tag"], c["title"], c["sub"], body, [])


# --- 02 money flow --------------------------------------------------------------------------
def money(lang):
    c = core.MONEY[lang]
    LX, RX, BW = 12, 272, 196
    U = 96
    gaps = [22, 22, 58, 22, 22, 22, 22]

    def body(cv, y):
        cv.label(LX, y, c["cols"][0], FS_SMALL, MUTED, "start", 800, 250)
        cv.label(W - 12, y, c["cols"][1], FS_SMALL, TEAL, "end", 800, 150)
        y0 = y + 14
        tops = []
        t = y0
        for i in range(8):
            tops.append(t)
            t += U + (gaps[i] if i < 7 else 0)

        def span(a, b):
            return tops[a], tops[b] + U - tops[a]

        def cy(i):
            return tops[i] + U / 2
        src, mid, pay = c["src"], c["mid"], c["pay"]
        spec_l = [(mid[0], 0, 1, TEAL), (src[0], 2, 2, GREEN), (mid[1], 3, 4, VIOLET), (src[1], 5, 5, BLUE),
                  (src[2], 6, 6, GREEN), (src[3], 7, 7, AMBER)]
        spec_r = [(pay[0], 0, 0), (pay[1], 1, 3), (pay[2], 4, 4), (pay[3], 5, 5), (pay[4], 6, 7)]
        for (tl, ln), a, b, col in spec_l:
            yy, hh = span(a, b)
            cv.box(LX, yy, BW, tl, ln, stroke=col, h=hh, title_size=16)
        for (tl, ln), a, b in spec_r:
            yy, hh = span(a, b)
            cv.box(RX, yy, BW, tl, ln, stroke=TEAL, h=hh, title_size=16)
        xa, xb = LX + BW + 3, RX - 4
        for r in (0, 1, 3, 4, 5, 6, 7):
            cv.arrow([(xa, cy(r)), (xb, cy(r))], color=TEAL)
        # data feed: bot (row 2) -> GMS (row 3), dashed, in the left column
        bx = 40
        cv.arrow([(bx, tops[2] + U + 3), (bx, tops[3] - 4)], color=VIOLET, dashed=True)
        for i, ln in enumerate(wrap(c["feed"], FS_SMALL, 140)):
            cv.label(bx + 12, tops[2] + U + 33 + i * 17 - 8 * 0, ln, FS_SMALL, VIOLET, "start", 600)
        return tops[7] + U
    return make("02-money-flow", lang, c["title"], c["desc"], c["tag"], c["title"], c["sub"], body, c["legend"])


# --- 18 data flow ---------------------------------------------------------------------------
def data_flow(lang):
    c = core.DATA[lang]
    e = c["e"]
    CX, CWD = 28, 396          # card column inside panels
    PX, PW = 12, 428           # panels

    def body(cv, y):
        # RAW DATA panel
        slot = len(cv.o)
        y0 = y
        courses = cv.box(CX, y + 40, CWD, c["courses"][0], c["courses"][1], stroke=GREEN)
        bot = cv.box(CX, courses[1] + courses[3] + 16, CWD, c["bot"][0], c["bot"][1], stroke=GREEN)
        pb = bot[1] + bot[3] + 12
        behind(cv, slot, cv.panel, PX, y0, PW, pb - y0, c["p_src"], GREEN)
        # analytical layer
        gap = 78
        lt = pb + gap
        layer = cv.box(CX, lt, CWD, c["layer"][0], c["layer"][1], stroke=TEAL, title_size=16)
        ym = pb + gap / 2
        # courses -> layer (left gutter), label right of the run
        cv.arrow([(CX - 4, courses[1] + courses[3] / 2), (20, courses[1] + courses[3] / 2), (20, ym),
                  (60, ym), (60, lt - 4)])
        for i, ln in enumerate(wrap(e[0], FS_SMALL, 200)):
            cv.label(72, ym - 6 + i * 17, ln, FS_SMALL, INK, "start", 600)
        # bot -> layer
        bxa = 300
        cv.arrow([(bxa, bot[1] + bot[3] + 3), (bxa, lt - 4)])
        lab = wrap(e[1], FS_SMALL, 150)
        for i, ln in enumerate(lab):
            cv.label(bxa + 12, pb + gap / 2 - 4 + i * 17 + (-8 if len(lab) > 1 else 0) + 4, ln, FS_SMALL, INK, "start", 600)
        # OUTPUTS panel
        oy = layer[1] + layer[3] + 34
        slot = len(cv.o)
        outs = []
        yy = oy + 74
        for key in ("pubs", "gfs", "gms"):
            b = cv.box(CX, yy, CWD, c[key][0], c[key][1], stroke=VIOLET)
            outs.append(b)
            yy = b[1] + b[3] + 40
        ob = outs[-1][1] + outs[-1][3] + 12
        behind(cv, slot, cv.panel, PX, oy, PW, ob - oy, c["p_out"], VIOLET)
        lcy = layer[1] + layer[3] / 2
        for b, lab in zip(outs, e[2:5]):
            yh = b[1] - 22
            cv.arrow([(CX - 4, lcy), (20, lcy), (20, yh), (90, yh), (90, b[1] - 4)])
            cv.label(102, b[1] - 9, lab, FS_SMALL, INK, "start", 600, 300)
        # KAPUSTA panel
        ky = ob + 64
        slot = len(cv.o)
        kap = cv.box(CX, ky + 44, CWD, c["kap"][0], c["kap"][1], stroke=VIOLET, title_size=15)
        rows = []
        ry = kap[1] + kap[3] + 36
        lane_for = [(e[7], layer, 448), (e[8], bot, 458), (e[6], courses, 468)]
        for lab, target, lx in lane_for:
            fit(lab, FS_SMALL, 300, True)
            cv.label(CX, ry, lab, FS_SMALL, VIOLET, "start", 600)
            from svgkit import text_width
            x0 = CX + text_width(lab, FS_SMALL, True) + 10
            ty = target[1] + target[3] / 2
            cv.arrow([(x0, ry - 5), (lx, ry - 5), (lx, ty), (target[0] + target[2] + 4, ty)], color=VIOLET, dashed=True)
            ry += 30
        kb = ry - 30 + 16
        behind(cv, slot, cv.panel, PX, ky, PW, kb - ky, c["p_kap"], VIOLET)
        # GFS forecasts -> Kapusta
        g = outs[1]
        ygap = (ob + ky) / 2
        cv.arrow([(g[0] + g[2] + 3, g[1] + g[3] / 2), (434, g[1] + g[3] / 2), (434, ygap), (400, ygap), (400, kap[1] - 4)],
                 color=VIOLET, dashed=True)
        cv.label(390, ygap - 7, e[5], FS_SMALL, VIOLET, "end", 600, 300)
        return kb
    return make("18-data-flow", lang, c["title"], c["desc"], c["tag"], c["head"], c["sub"], body, c["legend"])


# --- funnels --------------------------------------------------------------------------------
def fun_legend(lang, extra=()):
    a, b = fun.LEG_STEP[lang]
    return [("solid", TEAL, a), ("dot", VIOLET, b)] + list(extra)


def uap(lang):
    c = fun.UAP[lang]

    def body(cv, y):
        return vchain(cv, y + 12, [(str(i + 1), t, l, []) for i, (t, l) in enumerate(c["st"])])[1]
    return make("04-uap-funnel", lang, c["title"], c["desc"], c["tag"], c["title"], None, body, fun_legend(lang))


def plasma(lang):
    c = fun.PLASMA[lang]

    def body(cv, y):
        boxes, y = vchain(cv, y + 12, [(str(i + 1), t, l, []) for i, (t, l) in enumerate(c["st"])], last_final=False)
        last = boxes[-1]
        y += 34
        for n, t, l, s in c["out"]:
            b = fun.stage(cv, 56, y, 408, None, n, t, l, s, final=True)
            cy = b[1] + b[3] / 2
            cv.arrow([(40, last[1] + last[3] + 3), (40, cy), (52, cy)])
            y = b[1] + b[3] + 16
        return y - 16
    return make("13-plasma-funnel", lang, c["title"], c["desc"], c["tag"], c["title"], None, body, fun_legend(lang))


def agri(lang):
    c = fun.AGRI[lang]

    def body(cv, y):
        return vchain(cv, y + 12, [(str(i + 1), t, l, []) for i, (t, l) in enumerate(c["st"])])[1]
    return make("14-agri-funnel", lang, c["title"], c["desc"], c["tag"], c["head"], c["sub"], body, fun_legend(lang))


def gfs(lang):
    c = fun.GFS[lang]

    def body(cv, y):
        bw = 432
        bot = fun.stage(cv, M, y + 12, bw, None, "1", c["bot"][0], c["bot"][1])
        ds = fun.stage(cv, M, bot[1] + bot[3] + 30, bw, None, "2", c["ds"][0], c["ds"][1])
        vstack_arrow(cv, bot, ds)
        py = ds[1] + ds[3] + 30
        slot = len(cv.o)
        fy = []
        yy = py + 44
        for t, l in c["fund"]:
            b = cv.box(44, yy, 380, t, l, (), stroke=AMBER, title_size=15, center=True)
            fy.append(b)
            yy = b[1] + b[3] + 12
        pb = yy - 12 + 14
        behind(cv, slot, fun.dashed_panel, cv, M, py, bw, pb - py, c["panel"], AMBER)
        my = pb + 36
        model = fun.stage(cv, M, my, bw, None, "3", c["model"][0], c["model"][1])
        # one dashed trunk (drawn once, so overlapping dash phases never read as a solid line)
        cy0 = fy[0][1] + fy[0][3] / 2
        cv.arrow([(30, cy0), (30, my - 18), (110, my - 18), (110, my - 4)], color=AMBER, dashed=True)
        for b in fy[1:]:
            cy = b[1] + b[3] / 2
            cv.add("<path d='M%.1f,%.1f L30,%.1f' fill='none' stroke='%s' stroke-width='2' stroke-dasharray='7 6'/>"
                   % (b[0] - 4, cy, cy, AMBER))
        cv.add("<path d='M%.1f,%.1f L30,%.1f' fill='none' stroke='%s' stroke-width='2' stroke-dasharray='7 6'/>"
               % (fy[0][0] - 4, cy0, cy0, AMBER))
        dcy, mcy = ds[1] + ds[3] / 2, model[1] + model[3] / 2
        cv.arrow([(ds[0] + ds[2] + 3, dcy), (464, dcy), (464, mcy), (model[0] + model[2] + 4, mcy)])
        fc = fun.stage(cv, M, model[1] + model[3] + 30, bw, None, "4", c["fc"][0], c["fc"][1])
        vstack_arrow(cv, model, fc)
        y = fc[1] + fc[3] + 34
        for k, (t, l) in enumerate(c["buy"]):
            b = fun.stage(cv, 56, y, 408, None, "5a" if k == 0 else "5b", t, l, final=True)
            cy = b[1] + b[3] / 2
            cv.arrow([(40, fc[1] + fc[3] + 3), (40, cy), (52, cy)])
            y = b[1] + b[3] + 26
        return y - 26
    return make("15-gfs-with-funding", lang, c["title"], c["desc"], c["tag"], c["title"], None, body,
                fun_legend(lang, [("dashed", AMBER, c["leg"])]))


def engagement(lang):
    c = fun.ENG[lang]

    def body(cv, y):
        y += 12
        boxes = []
        cases = {5: "case6", 6: "case7"}
        prev = None
        AX = 90
        for i, (t, l) in enumerate(c["st"]):
            b = fun.stage(cv, M, y, CW, None, str(i + 1), t, l, final=(i == len(c["st"]) - 1))
            boxes.append(b)
            if prev is not None:
                cv.arrow([(AX, prev[1] + prev[3] + 3), (AX, b[1] - 4)])
            y = b[1] + b[3]
            if i in cases:
                ct, cl, cs = c[cases[i]]
                cb = cv.box(120, y + 46, 344, ct, cl, cs, stroke=VIOLET, title_size=15, center=True)
                cv.arrow([(170, y + 3), (170, cb[1] - 4)], color=VIOLET, dashed=True)
                cv.label(182, y + 30, c["cur"], FS_SMALL, INK, "start", 600, 300)
                y = cb[1] + cb[3]
            prev = b
            y += 30
        return y - 30
    return make("16-engagement-funnel", lang, c["title"], c["desc"], c["tag"], c["head"], c["sub"], body,
                fun_legend(lang, [("dashed", VIOLET, c["leg"])]))


def build():
    out = []
    for lang in ("en", "ru"):
        for fn in (taxonomy, money, data_flow, uap, plasma, agri, gfs, engagement):
            out += fn(lang)
    return out


if __name__ == "__main__":
    build()
