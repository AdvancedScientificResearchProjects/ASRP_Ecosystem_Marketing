#!/usr/bin/env python3
"""Phone (portrait, 480-unit wide) variants of the valuation infographics.

    python3 tools/mobile_valuation_visuals.py

Writes docs/assets/infographics/valuation-<stem>-mobile.{en,ru}.{svg,png} for every stem that
tools/valuation_visuals.py builds (dashboard, subsystems, scenarios, tenders, crowdfunding, map,
lenses, bridge, store, funding, banchenko).

All numbers, labels, statuses and footer notes are read from the desktop generator's own data
(VAL_* dictionaries and numeric constants imported from tools/valuation_visuals.py); nothing is
retyped here. Only the layout differs: one column, stacked panels, text >= 15 units.
The desktop generator and its assets are not touched.
"""
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import valuation_visuals as V  # noqa: E402
from valuation_visuals import (  # noqa: E402
    BG0, INK, MUTED, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, LINE, RADIUS,
    text, wrap, svg_open, write, text_width, fmt_usd, glass, bar3d_h, radial_glow, starfield, _shade,
    CORE, AION, HIER, OTHER, SEG_COLORS,
)
from svgkit import ROOT  # noqa: E402
import svgkit as _svgkit  # noqa: E402

W, M = 480, 16
CW = W - 2 * M          # 448
OUT = "docs/assets/infographics"
RSVG = "/opt/homebrew/bin/rsvg-convert"
CREDIT = "design: art-direction · UX/UI · motion agents"   # same string as the desktop credit()


NB = "\u00a0"


def nbjoin(s):
    """Glue words that must not be split by wrapping: a number and its unit, a '/' with both neighbours,
    and one- to three-letter words (prepositions, 'of', 'to') with the word after them."""
    w = s.split(" ")
    out = []
    i = 0
    while i < len(w):
        cur = w[i]
        while i + 1 < len(w):
            nxt = w[i + 1]
            has_digit = any(ch.isdigit() for ch in cur)
            if (has_digit and (len(nxt) <= 5 and nxt[:1].isalpha() or nxt == "/" or nxt.startswith("/"))) \
                    or cur == "/" or nxt == "/" \
                    or (cur.isalpha() and len(cur) <= 3 and cur.lower() not in ("and", "the")) and nxt:
                cur = cur + NB + nxt
                i += 1
            else:
                break
        out.append(cur)
        i += 1
    return " ".join(out)


def unit_label(v, lang):
    """Axis tick label: true value, M/K in English, 'млн'/'тыс.' in Russian; 1M / 1.2M from one million up."""
    if v == 0:
        return "0"
    if v >= 1e6:
        n, u = v / 1e6, ("M" if lang == "en" else " млн")
    else:
        n, u = v / 1e3, ("K" if lang == "en" else " тыс.")
    t = ("%g" % n)
    if lang == "ru":
        t = t.replace(".", ",")
    return t + u


class Page:
    """Sequential single-column layout; y is the top of the next free line."""

    def __init__(self, c, glow_cols, seed, flat=False):
        """flat=True: the family style of the README figures (no starfield, glow, 3D edge or credit line)."""
        self.c, self.o, self.y = c, [], 0
        self.glow_cols, self.seed, self.flat = glow_cols, seed, flat
        self.marker = False
        self.o.append(text(M, 32, c["tag"], 16, TEAL, "start", 700, 2, CW))
        self.y = 46
        self.lines(c["title"], 22, INK, 700, gap=6)
        self.lines(c["sub"], 15, MUTED, 400, gap=16)

    # -- text ------------------------------------------------------------------------------
    def lines(self, s, size, fill, weight=400, x=M, width=CW, spacing=0, gap=0):
        pitch = round(size * 1.35)
        for ln in wrap(nbjoin(s), size, width * (0.93 if spacing else 1), weight >= 600):
            ln = ln.replace(NB, " ")
            self.o.append(text(x, self.y + size, ln, size, fill, "start", weight, spacing, width))
            self.y += pitch
        self.y += gap

    def num(self, s, size, col, x=M, gap=0, width=CW):
        """Number with the desktop's soft glow."""
        base = self.y + size
        self.o.append("<g opacity='0.85' filter='url(#glow)'>%s</g>" % text(x, base, s, size, col, "start", 800, 0, width))
        self.o.append(text(x, base, s, size, INK, "start", 800, 0, width))
        self.y += round(size * 1.3) + gap

    # -- cards -----------------------------------------------------------------------------
    def open_card(self, x=M, w=CW, pad=14):
        self.cx, self.cwid, self.pad = x, w, pad
        tok = (len(self.o), self.y, x, w)
        self.y += pad
        return tok

    @property
    def ix(self):
        return self.cx + self.pad

    @property
    def iw(self):
        return self.cwid - 2 * self.pad

    def close_card(self, tok, col, op=0.5, glow=False, edge=True, dashed=False):
        idx, y0, x, w = tok
        self.y += 6
        h = int(self.y - y0)
        if self.flat:
            tmp = []
            V.vpanel(tmp, x, y0, w, h, dashed=dashed)
            self.o[idx:idx] = tmp
            self.y += 16
            return
        tmp = []
        glass(tmp, x, int(y0), w, h, col, op, RADIUS, glow_col=col if glow else None)
        if edge:
            tmp.append("<path d='M%d,%d L%d,%d L%d,%d L%d,%d Z' fill='%s' opacity='0.85'/>"
                       % (x, y0, x + w, y0, x + w + 8, y0 - 8, x + 8, y0 - 8, _shade(col, 1.5)))
        if dashed:
            tmp.append("<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='none' stroke='%s' "
                       "stroke-width='1.4' stroke-dasharray='4 10' opacity='0.75'>"
                       "<animate attributeName='stroke-dashoffset' from='56' to='0' dur='6s' "
                       "repeatCount='indefinite'/></rect>" % (x + 3, y0 + 3, w - 6, h - 6, RADIUS - 2, col))
        self.o[idx:idx] = tmp
        self.y += 24

    def chip(self, s, col):
        """Pill-like glass chip, text wrapped inside."""
        tok = self.open_card(M, CW, 12)
        self.lines(s, 15, INK, 700, self.ix, self.iw)
        self.close_card(tok, col, 0.5, edge=False)
        self.y -= 8

    # -- bars ------------------------------------------------------------------------------
    def bar(self, lo_x, hi_x, col, glow=False, h=20):
        bar3d_h(self.o, lo_x, self.y + 8, max(hi_x - lo_x, 4), h, col, depth=7, shimmer=(hi_x - lo_x > 60), glow=glow)

    def track(self, x0, x1):
        self.o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-opacity='0.55' stroke-width='2'/>"
                      % (x0, self.y + 18, x1, self.y + 18, LINE))

    def axis(self, x0, x1, vmax, step, lang):
        n = int(vmax / step + 1e-9) + 1
        for i in range(n):
            v = i * step
            x = x0 + v * (x1 - x0) / vmax
            self.o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-opacity='0.8'/>"
                          % (x, self.y - 2, x, self.y + 4, MUTED))
            anchor = "start" if i == 0 else ("end" if x1 - x < 20 else "middle")
            xx = x0 if i == 0 else x
            if anchor == "end":
                xx = x1 + 8
            self.o.append(text("%.1f" % xx, self.y + 22, unit_label(v, lang), 15, MUTED, anchor, 400, 0, 80))
        self.y += 34

    def arrow_down(self, x=M + 24, col=TEAL, ln=14):
        self.y += 16                      # clear the slanted top band of the next card (8 units tall)
        if not self.marker:
            self.marker = True
            self.o.append("<defs><marker id='vup' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' "
                          "orient='auto'><path d='M0,0 L10,5 L0,10z' fill='%s'/></marker></defs>" % TEAL)
        self.o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='2.4' marker-end='url(#vup)'/>"
                      % (x, self.y - 34, x, self.y - 20, col))

    # -- output ----------------------------------------------------------------------------
    def finish(self, stem, lang, foot=True):
        c = self.c
        if foot and c.get("foot"):
            self.lines(c["foot"], 15, MUTED, 400, gap=6)
        if self.flat:
            H = int(self.y) + 12
            return "\n".join([svg_open(W, H, c["title"], c["desc"])] + self.o + ["</svg>\n"]), H
        self.o.append(text(W - M, self.y + 15, CREDIT, 15, MUTED, "end", 400, 0, CW))
        self.y += 26
        H = int(self.y) + 6
        pre = [svg_open(W, H, c["title"], c["desc"])]
        radial_glow(pre, W - 40, 110, 220, self.glow_cols[0], 0.13)
        radial_glow(pre, 50, H - 140, 200, self.glow_cols[1], 0.12)
        starfield(pre, W, H, n=max(30, int(H / 16)), seed=self.seed, y0=40, y1=H - 24)
        svg = "\n".join(pre + self.o + ["</svg>\n"])
        return svg, H


def scen_row(P, label, sub, lo, hi, vmax, col, val, glow=False, vsize=17):
    P.lines(label, 16, INK, 700)
    if sub:
        P.lines(sub, 15, MUTED, 400)
    P.lines(val, vsize, col, 800, gap=0)
    x0, x1 = M, W - M - 8
    ppm = (x1 - x0) / vmax
    P.track(x0, x1)
    P.bar(x0 + lo * ppm, x0 + hi * ppm, col, glow)
    P.y += 8 + 20 + 14


# --- dashboard ----------------------------------------------------------------------------------
def dashboard(lang):
    c = V.VAL_DASH[lang]
    P = Page(c, (VIOLET, TEAL), 7, flat=True)
    P.lines(c["scen_lbl"], 15, MUTED, 700, spacing=0.8, gap=10)
    x0, x1, vmax = M, W - M - 8, 24e6
    ppm = (x1 - x0) / vmax
    for label, sub, (lo, hi), kind, val in c["scen"]:
        V.vglyph(P.o, kind, M, P.y + 16)
        P.lines(label, 16, INK, 700, M + V.VGW, CW - V.VGW)
        P.lines(sub, 15, MUTED, 400, M + V.VGW, CW - V.VGW)
        P.lines(val, 18, INK, 700, M + V.VGW, CW - V.VGW)
        P.o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1.2'/>"
                   % (x0, P.y + 15, x1, P.y + 15, LINE))
        V.vbar(P.o, x0 + lo * ppm, P.y + 5, max((hi - lo) * ppm, 6), 20, kind)
        P.y += 48
    P.axis(x0, x1, vmax, 5e6, lang)
    P.y += 8

    tok = P.open_card(pad=16)
    V.vglyph(P.o, "computed", P.ix, P.y + 15)
    P.lines(c["core_lbl"], 15, TEAL, 700, P.ix + V.VGW, P.iw - V.VGW, spacing=0.8, gap=10)
    total = CORE[1]
    x = P.ix
    for i, v in enumerate([AION[1], HIER[1], OTHER[1]]):
        w = P.iw * v / total
        P.o.append("<rect x='%.1f' y='%d' width='%.1f' height='24' rx='3' fill='%s'/>" % (x, P.y, w - 3, SEG_COLORS[i]))
        x += w
    P.y += 34
    for i, name in enumerate(c["seg_lbl"]):
        P.o.append("<rect x='%d' y='%d' width='13' height='13' rx='2' fill='%s'/>" % (P.ix, P.y + 4, SEG_COLORS[i]))
        P.lines(name, 15, INK, 700, P.ix + V.VGW, P.iw - V.VGW)
    P.lines(c["other_note"], 15, MUTED, 400, P.ix, P.iw, gap=10)
    P.lines(V.usd(total, lang), 30, INK, 800, P.ix, P.iw)
    P.lines(c["core_total"], 15, TEAL, 700, P.ix, P.iw, gap=14)
    P.lines(c["range_lbl"], 15, MUTED, 400, P.ix, P.iw, gap=4)
    wx0, wx1, wvmax = P.ix + 4, P.ix + P.iw - 4, 2.5e6
    wy = P.y + 12
    pos = [wx0 + v * (wx1 - wx0) / wvmax for v in CORE]
    P.o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1.8'/>" % (pos[0], wy, pos[2], wy, TEAL))
    for xx, v, lbl in zip(pos, CORE, (c["core_p10"], c["core_p50"], c["core_p90"])):
        P.o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1.8'/>" % (xx, wy - 8, xx, wy + 8, TEAL))
        P.o.append(text("%.1f" % xx, wy + 28, lbl, 15, INK, "middle", 700, 0, 60))
    P.y = wy + 40
    for v, lbl in zip(CORE, (c["core_p10"], c["core_p50"], c["core_p90"])):
        P.lines("%s %s" % (lbl, V.usd(v, lang)), 15, INK, 700 if lbl == "P50" else 400, P.ix, P.iw)
    P.close_card(tok, LINE)

    P.lines(c["ref_lbl"], 15, MUTED, 700, spacing=0.8, gap=10)
    for head, sub, kind in c["chips"]:
        tok = P.open_card(pad=14)
        V.vglyph(P.o, kind, P.ix, P.y + 17)
        P.lines(head, 17, INK, 700, P.ix + V.VGW, P.iw - V.VGW)
        P.lines(sub, 15, MUTED, 400, P.ix, P.iw)
        P.close_card(tok, LINE, dashed=(kind == "cond"))
    for kind, word in c["legend"]:
        V.vglyph(P.o, kind, M, P.y + 15)
        P.lines(word, 15, MUTED, 400, M + V.VGW, CW - V.VGW, gap=4)
    P.y += 10
    return P.finish("dashboard", lang)


# --- subsystems ---------------------------------------------------------------------------------
def subsystems(lang):
    c = V.VAL_SUB[lang]
    P = Page(c, (BLUE, VIOLET), 11)
    vmax = float(AION[1])
    bx0, bmax = M + 18, 300.0
    for label, v, col, computed in c["rows"]:
        dot = TEAL if computed else GOLD
        P.o.append("<circle cx='%d' cy='%d' r='5' fill='%s'/>" % (M + 5, P.y + 11, dot))
        P.lines(label, 15, INK, 600, M + 18, CW - 18)
        bw = max(bmax * v / vmax, 2)
        P.bar(bx0, bx0 + bw, col, glow=(v == AION[1]), h=16)
        end = bx0 + bw + 6
        P.o.append(text("%.1f" % (end + 8), P.y + 8 + 14, fmt_usd(v), 16, INK, "start", 700, 0, W - M - end - 8))
        P.y += 8 + 16 + 14
    label, note = c["no_bar"]
    P.lines(label, 15, INK, 600, gap=0)
    P.lines(note, 15, MUTED, 400, gap=10)
    for i, s in enumerate(c["legend"]):
        P.o.append("<circle cx='%d' cy='%d' r='5' fill='%s'/>" % (M + 5, P.y + 11, TEAL if i == 0 else GOLD))
        P.lines(s, 15, MUTED, 400, M + 18, CW - 18)
    P.y += 6
    return P.finish("subsystems", lang)


# --- scenarios ----------------------------------------------------------------------------------
def scenarios(lang):
    c = V.VAL_SCEN[lang]
    P = Page(c, (GOLD, GREEN), 23)
    for label, (lo, hi), col, val in c["scen"]:
        scen_row(P, label, None, lo, hi, 24e6, col, val, glow=("Upside" in label or "Верхний" in label))
    P.axis(M, W - M - 8, 24e6, 5e6, lang)
    P.y += 6
    P.lines(c["ladder_lbl"], 17, TEAL, 800, spacing=0.4, gap=22)
    n = len(c["steps"])
    for i, (title, line, val, col) in enumerate(c["steps"]):
        dashed = i == n - 1
        tok = P.open_card()
        if i == 0:
            P.o.append("<rect x='%d' y='%d' width='126' height='20' rx='10' fill='%s' opacity='0.25'/>"
                       % (W - M - 150, tok[1] + 12, GREEN))
            P.o.append(text(W - M - 87, tok[1] + 27, "YOU ARE HERE" if lang == "en" else "ВЫ ЗДЕСЬ",
                            15, GREEN, "middle", 800, 0, 120))
        P.lines(title, 16, INK, 700, P.ix, P.iw)
        P.lines(line, 15, MUTED, 400, P.ix, P.iw, gap=2)
        P.num(val, 17, MUTED if dashed else col, P.ix, width=P.iw)
        P.close_card(tok, col, 0.5, glow=not dashed, edge=not dashed)
        if i < n - 2:
            P.arrow_down(W // 2, TEAL)
    P.y += 2
    return P.finish("scenarios", lang)


# --- tenders ------------------------------------------------------------------------------------
def tenders(lang):
    c = V.VAL_TENDERS[lang]
    P = Page(c, (GREEN, GOLD), 31)
    for i, (name, note, col) in enumerate(c["stages"]):
        tok = P.open_card()
        P.lines(name, 17, INK, 700, P.ix, P.iw)
        P.lines(note, 15, MUTED, 400, P.ix, P.iw)
        P.close_card(tok, col, 0.55, glow=True)
        P.y -= 8
        for item, status in c["cols"][i]:
            tok = P.open_card(M + 14, CW - 14, 12)
            P.lines(item, 16, INK, 600, P.ix, P.iw, gap=2)
            P.lines(status, 15, col, 800, P.ix, P.iw)
            P.close_card(tok, col, 0.42, edge=False)
            P.y -= 8
        P.y += 14
        if i < len(c["stages"]) - 1:
            P.arrow_down(W // 2, TEAL)
    P.y += 6
    tok = P.open_card(M, CW, 12)
    P.lines(c["envelope"], 15, INK, 700, P.ix, P.iw)
    P.close_card(tok, GOLD, 0.4, edge=False)
    return P.finish("tenders", lang)


# --- crowdfunding -------------------------------------------------------------------------------
def crowdfunding(lang):
    c = V.VAL_CF[lang]
    P = Page(c, (VIOLET, GOLD), 47)
    for i, (label, (lo, hi), col, val) in enumerate(c["scen"]):
        scen_row(P, label, None, lo, hi, 1.2e6, col, val, glow=(i == 2))
    P.axis(M, W - M - 8, 1.2e6, 200e3, lang)
    P.y += 6
    for s_txt, col in c["chips"]:
        P.chip(s_txt, col)
    return P.finish("crowdfunding", lang)


# --- component map ------------------------------------------------------------------------------
def comp_map(lang):
    c = V.VAL_MAP[lang]
    P = Page(c, (TEAL, VIOLET), 59, flat=True)
    for title, lines, method, kind, word in c["cards"]:
        tok = P.open_card(pad=14)
        P.lines(title, 17, INK, 700, P.ix, P.iw, gap=4)
        status_row(P, kind, word)
        for ln in lines:
            P.lines(ln, 15, INK, 400, P.ix, P.iw)
        P.lines(method, 15, MUTED, 400, P.ix, P.iw)
        P.close_card(tok, LINE, dashed=(kind == "cond"))
    legend(P, c["legend"])
    return P.finish("map", lang)


def status_row(P, kind, word):
    """Glyph + bold status word (family grammar) inside a card."""
    V.vglyph(P.o, kind, P.ix, P.y + 15)
    col = V.VKIND[kind] if kind in ("computed", "model", "app") else MUTED
    P.lines(word, 15, col, 700, P.ix + V.VGW, P.iw - V.VGW, gap=6)


def legend(P, items):
    for kind, word in items:
        V.vglyph(P.o, kind, M, P.y + 15)
        P.lines(word, 15, MUTED, 400, M + V.VGW, CW - V.VGW, gap=4)
    P.y += 10


# --- lenses -------------------------------------------------------------------------------------
def lenses(lang):
    c = V.VAL_LENSES[lang]
    P = Page(c, (TEAL, GOLD), 97, flat=True)
    for title, sub, lines, method, kind, word in c["cards"]:
        tok = P.open_card(pad=14)
        P.lines(title, 17, INK, 700, P.ix, P.iw, spacing=0.8)
        P.lines(sub, 15, MUTED, 400, P.ix, P.iw, gap=6)
        status_row(P, kind, word)
        for ln in lines:
            P.lines(ln, 16, INK, 400, P.ix, P.iw, gap=2)
        P.lines(method, 15, MUTED, 400, P.ix, P.iw)
        P.close_card(tok, LINE, dashed=(kind == "cond"))
    legend(P, c["legend"])
    return P.finish("lenses", lang)


# --- bridge -------------------------------------------------------------------------------------
def _scenario_value(val, lang):
    """'$4–6 · $10–22M' -> '$4–6M · $10–22M' (RU: 'млн' on both); the numbers are the data's own."""
    parts = [p.strip() for p in val.split("·")]
    u = "M" if lang == "en" else " млн"
    out = []
    for p in parts:
        m = re.match(r"^(≈?\$[\d.,–-]+)", p)
        out.append(m.group(1) + u if m else p)
    return " · ".join(out)


# Which bridge steps add and which are totals follows the desktop bridge (tools/valuation_visuals.py):
# repos + web = grand measured; grand measured + IP + education + traction = as-is floor; the last step is
# the scenario pair, not a sum. Steps carry no bars: a card per step, "+" / "=" / arrow between them.
def bridge(lang):
    c = V.VAL_BRIDGE[lang]
    P = Page(c, (VIOLET, GREEN), 83)
    steps = c["steps"]
    n = len(steps)
    for i, (label, val, col) in enumerate(steps):
        is_total = i in (2, 6)
        is_scen = i == n - 1
        lab = label[2:] if label.startswith("+ ") else label
        v = _scenario_value(val, lang) if is_scen else val
        vw = text_width(v, 18, True) + 4
        tok = P.open_card(M, CW, 14)
        top = P.y
        P.o.append(text("%.1f" % (P.ix + P.iw), top + 18, v, 18, col, "end", 800, 0, P.iw))
        P.lines(lab, 17, INK, 700 if (is_total or is_scen) else 600, P.ix, P.iw - vw - 12)
        P.close_card(tok, col, 0.55 if (is_total or is_scen) else 0.4, glow=(is_total or is_scen), edge=True,
                     dashed=is_scen)
        if i < n - 1:
            if i + 1 == n - 1:
                P.arrow_down(W // 2, TEAL)
            else:
                P.y += 14
                sym = "=" if (i + 1) in (2, 6) else "+"
                P.o.append(text(W // 2, P.y - 14, sym, 26, TEAL, "middle", 800, 0, 40))
    P.y += 4
    P.lines(c["drivers_lbl"], 15, TEAL, 700, gap=8)
    return P.finish("bridge", lang)


# --- store --------------------------------------------------------------------------------------
def store_chart(lang):
    c = V.VAL_STORE[lang]
    P = Page(c, (GREEN, GOLD), 71)
    vmax, bmax = 620000.0, 300.0
    for label, (lo, hi), col, val in c["bars"]:
        P.lines(label, 15, INK, 700, gap=0)
        bw = max(bmax * hi / vmax, 6)
        P.bar(M, M + bw, col, h=22)
        end = M + bw + 7
        P.o.append(text("%.1f" % (end + 10), P.y + 8 + 17, val, 16, col, "start", 800, 0, W - M - end - 10))
        P.y += 8 + 22 + 16
    P.y += 4
    tok = P.open_card()
    P.lines(c["split_lbl"], 17, TEAL, 800, P.ix, P.iw, spacing=0.6, gap=6)
    for name, v, col in c["split"]:
        P.lines(name, 15, INK, 600, P.ix, P.iw)
        P.lines(v, 16, col, 800, P.ix, P.iw, gap=6)
    P.lines(c["stated"], 15, GOLD, 700, P.ix, P.iw)
    P.close_card(tok, LINE, 0.55, edge=False)
    return P.finish("store", lang)


# --- funding ------------------------------------------------------------------------------------
def funding(lang):
    c = V.VAL_FUNDING[lang]
    P = Page(c, (BLUE, GOLD), 101)
    vmax, bmax = 100000.0, 300.0
    for label, ev, col, note in c["rows"]:
        P.lines(label, 15, INK, 600, gap=0)
        bw = max(bmax * ev / vmax, 4)
        P.bar(M, M + bw, col, h=18)
        end = M + bw + 6
        P.o.append(text("%.1f" % (end + 8), P.y + 8 + 15, "$%s" % "{:,}".format(ev).replace(",", " "),
                        16, col, "start", 800, 0, W - M - end - 8))
        P.y += 8 + 18 + 6
        P.lines(note, 15, MUTED, 400, gap=10)
    P.y += 4
    tok = P.open_card()
    P.lines(c["total_lbl"], 17, INK, 800, P.ix, P.iw, spacing=0.6, gap=4)
    P.num(c["total_val"], 30, GREEN, P.ix, width=P.iw)
    P.lines(c["total_range"], 15, MUTED, 400, P.ix, P.iw, gap=6)
    P.lines(c["cal_lbl"], 15, MUTED, 400, P.ix, P.iw)
    P.close_card(tok, GOLD, 0.5, glow=True)
    return P.finish("funding", lang)


# --- banchenko ----------------------------------------------------------------------------------
def _fmt_b(v, lang):
    s = "%g" % (v / 1e9)
    return s.replace(".", ",") if lang == "ru" else s


def banchenko(lang):
    c = V.VAL_BANCHENKO[lang]
    P = Page(c, (GOLD, VIOLET), 113)
    vmax, bmax = float(c["vmax"]), 300.0
    unit = " млрд" if lang == "ru" else "B"
    for label, (lo, hi), col, note in c["bars"]:
        P.lines(label, 15, INK, 600, gap=0)
        bw = max(bmax * hi / vmax, 4)
        P.bar(M, M + bw, col, h=18)
        end = M + bw + 6
        P.o.append(text("%.1f" % (end + 8), P.y + 8 + 15, "$%s–%s%s" % (_fmt_b(lo, lang), _fmt_b(hi, lang), unit),
                        15, col, "start", 700, 0, W - M - end - 8))
        P.y += 8 + 18 + 6
        P.lines(note, 15, MUTED, 400, gap=10)
    P.y += 4
    tok = P.open_card()
    P.lines(c["growth_note"], 15, TEAL, 700, P.ix, P.iw, gap=4)
    P.lines(c["cocoa_note"], 15, GOLD, 700, P.ix, P.iw)
    P.close_card(tok, LINE, 0.5, edge=False)
    tok = P.open_card()
    P.lines(c["loop_lbl"], 17, TEAL, 800, P.ix, P.iw, spacing=0.6, gap=6)
    for st in c["loop_steps"]:
        P.lines("→ " + st, 15, INK, 600, P.ix, P.iw, gap=2)
    P.close_card(tok, TEAL, 0.45, glow=True)
    tok = P.open_card()
    P.lines(c["token_lbl"], 17, GOLD, 800, P.ix, P.iw, spacing=0.6, gap=6)
    for name, vals in c["token_scen"]:
        P.lines(name, 15, INK, 600, P.ix, P.iw)
        P.lines(vals, 15, GOLD, 700, P.ix, P.iw, gap=6)
    P.close_card(tok, GOLD, 0.45)
    return P.finish("banchenko", lang)


CHARTS = {
    "banchenko": banchenko, "bridge": bridge, "crowdfunding": crowdfunding, "dashboard": dashboard,
    "funding": funding, "lenses": lenses, "map": comp_map, "scenarios": scenarios,
    "store": store_chart, "subsystems": subsystems, "tenders": tenders,
}


# Lowest gradient id of each VALUATION-only phone file as published (2026-12-21). The README figures (dashboard,
# lenses, map) went flat and no longer draw gradients; pinning the counter keeps the owner's files byte-identical.
_ID_START = {
    ("banchenko", "en"): 1, ("bridge", "en"): 16, ("crowdfunding", "en"): 26, ("funding", "en"): 49,
    ("scenarios", "en"): 84, ("store", "en"): 98, ("subsystems", "en"): 106, ("tenders", "en"): 131,
    ("banchenko", "ru"): 146, ("bridge", "ru"): 161, ("crowdfunding", "ru"): 171, ("funding", "ru"): 194,
    ("scenarios", "ru"): 229, ("store", "ru"): 243, ("subsystems", "ru"): 251, ("tenders", "ru"): 276,
}


def build():
    paths = []
    for lang in ("en", "ru"):
        for stem, fn in CHARTS.items():
            if (stem, lang) in _ID_START:
                V._DEFCOUNT[0] = _ID_START[(stem, lang)] - 1
            _svgkit.LEGACY_MEASURE[0] = stem in V.VALUATION_ONLY
            svg, H = fn(lang)
            _svgkit.LEGACY_MEASURE[0] = False
            rel = "%s/valuation-%s-mobile.%s.svg" % (OUT, stem, lang)
            write(rel, svg)
            ET.fromstring(svg.encode("utf-8"))          # must parse
            paths.append(rel)
            png = rel[:-3] + "png"
            if os.path.exists(RSVG):
                subprocess.run([RSVG, "-w", "960", os.path.join(ROOT, rel), "-o", os.path.join(ROOT, png)], check=True)
                paths.append(png)
            else:
                print("rsvg-convert not found: PNG not rendered for", rel, file=sys.stderr)
    return paths


if __name__ == "__main__":
    out = build()
    print(len(out), "files")
