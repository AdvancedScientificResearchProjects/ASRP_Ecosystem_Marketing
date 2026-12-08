#!/usr/bin/env python3
"""Phone (portrait, 480-unit wide) variants of the hero banner, ecosystem-flow, maturity-map and
money-engine-v2 figures.

    python3 tools/mobile_visuals.py

Writes <stem>-mobile.{en,ru}.svg and .png next to the desktop files. All content is imported from the
desktop generators (tools/build_visuals.py, tools/money_engine_v2.py), the existing assets are not touched.
Static (no <animate>). money-engine-v2.svg is a hand-built fallback inside money_engine_v2.svg_fallback();
its labels are re-stated below from that function (they are inline strings there, not module constants).
"""
import math
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_visuals as bv  # noqa: E402
import money_engine_v2 as me  # noqa: E402
from svgkit import (BG0, INK, MUTED, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, PANEL, LINE, RADIUS,  # noqa: E402
                    FS_SMALL, FS_KICKER, ROOT, svg_open, text, text_width, wrap, esc, FONT)

W = 480
PAD = 24
BANNER_DIR = "docs/assets/banner"
INFO_DIR = "docs/assets/infographics"


def block(x, y, s, size, fill, weight=400, width=W - 2 * PAD, lh=None, anchor="start", spacing=0):
    """Wrapped text; returns (svg fragments, y after the block). y is the baseline of the first line."""
    lh = lh or round(size * 1.35)
    out = []
    for ln in wrap(s, size, width - spacing * len(s) * 0, weight >= 600):
        out.append(text(x, y, ln, size, fill, anchor, weight, spacing))
        y += lh
    return out, y


def header(c, title, sub, tag, y=40):
    o = []
    o.append(text(PAD, y, tag, 15, TEAL, "start", 700, 1.5, W - 2 * PAD))
    y += 34
    f, y = block(PAD, y, title, 24, INK, 700, lh=30)
    o += f
    y += 2
    f, y = block(PAD, y, sub, 15, MUTED, 400, lh=21)
    o += f
    return o, y


def finish(stem, lang, H, title, desc, body):
    svg = svg_open(W, H, title, desc) + "\n".join(body) + "\n</svg>\n"
    rel = "%s/%s-mobile.%s.svg" % (stem[0], stem[1], lang)
    path = os.path.join(ROOT, rel)
    open(path, "w", encoding="utf-8").write(svg)
    png = path[:-4] + ".png"
    subprocess.run(["rsvg-convert", "-w", "960", path, "-o", png], check=True)
    return [path, png]


# --- hero banner -----------------------------------------------------------------------------
def banner(lang):
    c = bv.BANNER[lang]
    o = []
    o.append(text(W / 2, 44, c["tag"], 15, MUTED, "middle", 700, 1.5, W - 2 * PAD))
    f, y = block(W / 2, 90, c["kicker"],
                 15, TEAL, 700, W - 2 * PAD - 20, 20, "middle", 1.2)
    o += f
    f, y = block(W / 2, y + 30, c["title"], 48, INK, 800, W - 2 * PAD, 54, "middle")
    o += f
    y -= 24
    for line in c["sub"]:
        f, y = block(W / 2, y + 22, line, 17, MUTED, 400, W - 2 * PAD, 23, "middle")
        o += f
        y -= 22
    y += 36
    cx, cy, rx, ry = W / 2, y + 30 + 125, 128, 112
    pts = [(cx + rx * math.cos(math.radians(-90 + 60 * i)), cy + ry * math.sin(math.radians(-90 + 60 * i)))
           for i in range(6)]
    ring = " ".join("%s%.1f,%.1f" % ("M" if i == 0 else "L", px, py) for i, (px, py) in enumerate(pts)) + " Z"
    o.append("<path d='%s' fill='none' stroke='%s' stroke-opacity='0.55'/>" % (ring, LINE))
    for i, (px, py) in enumerate(pts):
        o.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='1.8' stroke-opacity='0.75' "
                 "stroke-dasharray='5 7'/>" % (cx, cy, px, py, bv.NODE_COLORS[i]))
    o.append("<circle cx='%.1f' cy='%.1f' r='38' fill='%s' stroke='%s' stroke-width='2' filter='url(#glow)'/>"
             % (cx, cy, PANEL, TEAL))
    o.append(text(cx, cy + 7, "ASRP", 20, INK, "middle", 800, 1))
    for i, (px, py) in enumerate(pts):
        o.append("<circle cx='%.1f' cy='%.1f' r='9' fill='%s' stroke='%s' stroke-width='2.4'/>"
                 % (px, py, BG0, bv.NODE_COLORS[i]))
        label = c["nodes"][i]
        # side nodes: the label lies outward of the vertical hexagon edge (left nodes end at the node,
        # right nodes start at it), above the upper node and below the lower one, so no line touches text
        if i in (0, 3):
            lx, anc, tw = px, "middle", 2 * min(px, W - px) - 8
            ly = py - 18 if i == 0 else py + 28
        elif i in (4, 5):
            lx, anc, tw = px + 6, "end", px + 6 - 8
            ly = py - 16 if i == 5 else py + 28
        else:
            lx, anc, tw = px - 6, "start", W - (px - 6) - 8
            ly = py - 16 if i == 1 else py + 28
        o.append(text("%.1f" % lx, "%.1f" % ly, label, 16, INK, anc, 600, 0, tw))
    y = cy + ry + 70
    # chips, one per row so that Russian fits
    for i, chip in enumerate(c["chips"]):
        w = text_width(chip, 17, True) + 40
        col = [GOLD, TEAL, GREEN][i]
        o.append("<rect x='%.1f' y='%.1f' width='%.1f' height='40' rx='20' fill='%s' fill-opacity='0.08' stroke='%s'/>"
                 % (cx - w / 2, y, w, col, col))
        o.append(text("%.1f" % cx, "%.1f" % (y + 26), chip, 17, INK, "middle", 700))
        y += 52
    H = int(y + 12)
    return finish((BANNER_DIR, "hero-banner"), lang, H, c["title"], c["desc"], o)


# --- maturity map ----------------------------------------------------------------------------
def maturity(lang):
    c = bv.MATURITY[lang]
    hdr, y = header(None, c["title"], c["sub"], c["tag"])
    o = list(hdr)
    y += 10
    active = [n.replace("(forecasting system)", "(прогнозирование)") if lang == "ru" else n for n in bv.ACTIVE]
    lists = [[(n, None) for n in bv.LIVE], [(n, None) for n in active],
             [(n, None) for n in c["planned"]], c["research"]]
    cw = W - 2 * 16
    for i, (name, count, mark, col, hint) in enumerate(c["cols"]):
        g = []
        ty = 44
        g.append(text(18, ty, "%s %s · %s" % (mark, name, count), 17, col, "start", 800, 0, cw - 36))
        f, ty = block(18, ty + 24, hint, 15, MUTED, 400, cw - 36, 20)
        g += f
        g.append("<line x1='18' y1='%d' x2='%d' y2='%d' stroke='%s'/>" % (ty - 8, cw - 18, ty - 8, LINE))
        ty += 14
        for item, sub in lists[i]:
            g.append("<circle cx='24' cy='%d' r='3.5' fill='%s'/>" % (ty - 5, col))
            f, ty = block(36, ty, item, 17, INK, 600, cw - 54, 22)
            g += f
            if sub:
                f, ty = block(36, ty - 1, sub, 15, MUTED, 400, cw - 54, 20)
                g += f
                ty += 6
            else:
                ty += 6
        ch = ty - 6
        o.append("<g transform='translate(16 %d)'><rect width='%d' height='%d' rx='%d' fill='%s' stroke='%s'/>"
                 "<rect x='18' y='14' width='%d' height='5' rx='2.5' fill='%s'/>%s</g>"
                 % (y, cw, ch, RADIUS, PANEL, LINE, cw - 36, col, "".join(g)))
        y += ch + 14
    f, y = block(PAD, y + 14, c["foot"], 15, MUTED, 400, W - 2 * PAD, 21)
    o += f
    return finish((INFO_DIR, "maturity-map"), lang, int(y + 6), c["title"], c["desc"], o)


# --- ecosystem flow --------------------------------------------------------------------------
def flow(lang):
    c = bv.FLOW[lang]
    hdr, y = header(None, c["title"], c["sub"], c["tag"])
    o = ["<defs><marker id='as' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='8' markerHeight='8' orient='auto'>"
         "<path d='M0,0 L10,5 L0,10z' fill='%s'/></marker><marker id='ad' viewBox='0 0 10 10' refX='9' refY='5' "
         "markerWidth='8' markerHeight='8' orient='auto'><path d='M0,0 L10,5 L0,10z' fill='%s'/></marker></defs>"
         % (TEAL, AMBER)] + hdr
    bx, bw = 52, 288
    ax = bx + 40  # x of vertical arrows
    strokes = [GREEN, GOLD, GREEN, AMBER]
    y += 14

    def card(x, y, title, body, stat, stroke):
        g = []
        ty = 32
        f, ty = block(16, ty, title, 17, INK, 700, bw - 28, 22)
        g += f
        for ln in body:
            f, ty = block(16, ty + 4, ln, 16, MUTED, 400, bw - 28, 21)
            g += f
        for ln, col in stat:
            f, ty = block(16, ty + 4, ln, 15, col, 800, bw - 28, 21)
            g += f
        h = ty + 8
        return ("<g transform='translate(%d %d)'><rect width='%d' height='%d' rx='%d' fill='%s' stroke='%s' "
                "stroke-width='1.6'/>%s</g>" % (x, y, bw, h, RADIUS, PANEL, stroke, "".join(g))), h

    mids, tops, bots = [], [], []
    for i, (title, body, stat) in enumerate(c["boxes"]):
        frag, h = card(bx, y, title, body, stat, strokes[i])
        o.append(frag)
        tops.append(y)
        bots.append(y + h)
        mids.append(y + h / 2)
        y += h
        if i < 3:
            gap = 62
            dashed = i == 2
            col = AMBER if dashed else TEAL
            if dashed:
                o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='2.4' stroke-dasharray='7 6' "
                         "marker-end='url(#ad)'/>" % (ax, y + 4, ax, y + gap - 5, col))
            else:
                o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='2.4' marker-end='url(#as)'/>"
                         % (ax, y + 4, ax, y + gap - 5, col))
            f, _ = block(ax + 14, y + gap / 2 + 5, c["edges"][i], 16, AMBER if dashed else INK, 600, 250, 20)
            o += f
            y += gap
    # funding box under Commerce
    y += 70
    ftitle, fstat = c["fund"]
    frag, fh = card(bx, y, ftitle, [], fstat, VIOLET)
    o.append(frag)
    ftop = y
    # funding lane: left of the column, into R&D
    lx = 22
    yf = ftop + fh / 2
    o.append("<path d='M%d,%.0f H%d V%.0f H%d' fill='none' stroke='%s' stroke-width='2.4' marker-end='url(#as)'/>"
             % (bx - 2, yf, lx, mids[1], bx - 4, TEAL))
    # label turned along the vertical stretch of the line it names (left of it), clear of every box
    lmid = (mids[1] + yf) / 2
    o.append("<g transform='translate(%d %.0f) rotate(-90)'>%s</g>"
             % (lx - 8, lmid, text(0, 0, c["edges"][4], 16, INK, "middle", 600)))
    # revenue lane: right of the column, Commerce back to R&D (target)
    rx_ = bx + bw + 22
    o.append("<path d='M%d,%.0f H%d V%.0f H%d' fill='none' stroke='%s' stroke-width='2.4' stroke-dasharray='7 6' "
             "marker-end='url(#ad)'/>" % (bx + bw + 2, mids[3], rx_, mids[1], bx + bw + 4, AMBER))
    lab = c["edges"][3]
    parts = lab.split(" (")
    lines = [parts[0]] + (["(" + parts[1]] if len(parts) > 1 else [])
    ly = (mids[1] + mids[3]) / 2 - 10
    for k, ln in enumerate(lines):
        o.append(text(rx_ + 10, "%.0f" % (ly + 21 * k), ln, 16, AMBER, "start", 600, 0, W - rx_ - 14))
    y = ftop + fh + 36
    # legend
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='2.4' marker-end='url(#as)'/>"
             % (PAD, y - 5, PAD + 44, y - 5, TEAL))
    f, y1 = block(PAD + 58, y, c["legend"][0], 16, MUTED, 400, W - PAD - 58 - PAD, 21)
    o += f
    y = y1 + 14
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='2.4' stroke-dasharray='7 6' "
             "marker-end='url(#ad)'/>" % (PAD, y - 5, PAD + 44, y - 5, AMBER))
    f, y1 = block(PAD + 58, y, c["legend"][1], 16, MUTED, 400, W - PAD - 58 - PAD, 21)
    o += f
    return finish((INFO_DIR, "ecosystem-flow"), lang, int(y1 + 14), c["title"], c["desc"], o)


# --- money engine v2 -------------------------------------------------------------------------
# Strings below are the inline strings of money_engine_v2.svg_fallback(); parse them from the
# desktop file so that the two cannot drift.
def _me_texts(lang):
    import re
    import html
    src = open(os.path.join(ROOT, INFO_DIR, "money-engine-v2.%s.svg" % lang), encoding="utf-8").read()
    title = html.unescape(re.search(r'<title id="t">(.*?)</title>', src).group(1))
    sub = html.unescape(re.search(r'<desc id="d">(.*?)</desc>', src).group(1))
    tag = html.unescape(re.search(r'text-anchor="end"[^>]*>(.*?)</text>', src).group(1))
    hub = [html.unescape(m) for m in re.findall(r'<text x="900"[^>]*>(.*?)</text>', src)]
    foot = html.unescape(re.search(r'<text x="40" y="1050"[^>]*>(.*?)</text>', src).group(1))
    nodes = []
    for m in re.finditer(r'<line class="edge"[^>]*stroke="(#\w+)".*?<text[^>]*>(.*?)</text><text[^>]*>(.*?)</text>', src):
        nodes.append((html.unescape(m.group(2)), html.unescape(m.group(3)), m.group(1)))
    return title, sub, tag, hub, nodes, foot


def money(lang):
    title, sub, tag, hub, nodes, foot = _me_texts(lang)
    assert len(nodes) == 8 and len(hub) == 2, (len(nodes), hub)
    hdr, y = header(None, title, sub, tag)
    o = list(hdr)
    y += 22
    # hub
    cx = W / 2
    o.append("<rect x='%d' y='%d' width='%d' height='86' rx='43' fill='#15284c' stroke='%s' stroke-width='3'/>"
             % (PAD + 60, y, W - 2 * PAD - 120, GOLD))
    o.append(text(cx, y + 38, hub[0], 22, "#ffffff", "middle", 700))
    o.append(text(cx, y + 64, hub[1], 16, MUTED, "middle", 400, 0, W - 2 * PAD - 140))
    hub_bottom = y + 86
    y = hub_bottom + 30
    sx = 40
    top_spine = hub_bottom
    for label, hint, col in nodes:
        lines = wrap(label, 18, W - 2 * PAD - 70, True)
        h = 18 + 24 * len(lines) + 26
        o.append("<line x1='%d' y1='%.0f' x2='%d' y2='%.0f' stroke='%s' stroke-width='2.4' stroke-opacity='0.8' "
                 "stroke-dasharray='9 8'/>" % (sx, y + h / 2, 64, y + h / 2, col))
        o.append("<g transform='translate(64 %.0f)'><rect width='%d' height='%d' rx='14' fill='#101c37' stroke='%s' "
                 "stroke-width='2'/>" % (y, W - 64 - PAD, h, col))
        ty = 30
        for ln in lines:
            o.append(text(16, ty, ln, 18, INK, "start", 700))
            ty += 24
        o.append(text(16, ty, hint, 16, col, "start", 400, 0, W - 64 - PAD - 32))
        o.append("</g>")
        last_mid = y + h / 2
        y += h + 14
    o.insert(len(hdr), "<line x1='%d' y1='%.0f' x2='%d' y2='%.0f' stroke='#f2c14e' stroke-width='2.4' stroke-opacity='0.8'/>"
             % (sx, top_spine, sx, last_mid))
    y += 14
    f, y = block(PAD, y, foot, 15, MUTED, 400, W - 2 * PAD, 21)
    o += f
    return finish((INFO_DIR, "money-engine-v2"), lang, int(y + 10), title, sub, o)


def build():
    out = []
    for lang in ("en", "ru"):
        for fn in (banner, maturity, flow, money):
            out += fn(lang)
    return out


if __name__ == "__main__":
    for p in build():
        print("wrote", os.path.relpath(p, ROOT))
