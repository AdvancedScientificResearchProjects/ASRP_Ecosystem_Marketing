#!/usr/bin/env python3
"""Ranked tables and bar lists for six market figures (round 2 of the redesign, 2026-12-21).

    imported by tools/gen_market_figures.py (desktop, 1200 wide) and tools/mobile_market_figs_a/b.py (phone, 480 wide)

Figures: market-company-outcomes, market-cultured-meat, market-funding-routes, market-gaps-and-verification,
market-regulatory-gates, and the bottom table of market-defense-rd.

One model per figure is built from the registers (through gen_market_figures: Ctx, fmt_row, period, ...); the desktop
and the phone renderer draw the SAME model, so both variants carry the same words and numbers (tests check it).
Model:
  figure  dict(title, sub, tag, take, sections, ctx, cap, status, desc)
  section dict(head, legend=[(mark, label)], cols=[(header, width)], name_w, bar_w, bar_lab_w, scale, rows, note,
               phone_inline)
  row     dict(name, sub, cells=[dict(v, col, sub)], bars=[dict(segs=[(n, col, hollow)], txt, lab)], scale, mark, note)
  mark    dict(kind, col, hollow, word)   kind: circle / square / triangle / diamond / x / check / dash
Status is always a word plus a glyph; gold is not used (nothing here is live / built).
"""
import datetime as _dt
import math
import os
import re
from collections import Counter

import gen_market_figures as G
from svgkit import (ROOT, FONT, INK, MUTED, LINE, PANEL, TEAL, VIOLET, GREEN, BLOCKED, PLANNED, T1, T2,
                    text_width, text, svg_open, esc, wrap as _plain_wrap)

DASH = "\u2014"


# ---------------------------------------------------------------------------------------------------
# marks (status word + glyph)
def mark_svg(kind, cx, cy, col, hollow=False):
    if kind == "x":
        r = 5.5
        return ("<path d='M%.1f,%.1f L%.1f,%.1f M%.1f,%.1f L%.1f,%.1f' stroke='%s' stroke-width='2.6' stroke-linecap='round'/>"
                % (cx - r, cy - r, cx + r, cy + r, cx - r, cy + r, cx + r, cy - r, col))
    if kind == "check":
        return ("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='2.6' stroke-linecap='round' "
                "stroke-linejoin='round'/>" % (cx - 6, cy, cx - 1.5, cy + 5, cx + 6.5, cy - 5.5, col))
    if kind == "dash":
        return ("<rect x='%.1f' y='%.1f' width='13' height='13' rx='2' fill='none' stroke='%s' stroke-width='1.8' "
                "stroke-dasharray='3 2'/>" % (cx - 6.5, cy - 6.5, col))
    return G.glyph(kind, cx, cy, col, 6, hollow)


def status_mark(st, lang):
    shp, col = G.stat_style(st)
    return dict(kind=shp, col=col, hollow=False, word=G.sword(st, lang))


def one_status(sec, lang):
    """A section whose rows all share one status says it once, in its legend, instead of on every row."""
    words = {r["mark"]["word"] for r in sec["rows"] if r.get("mark")}
    if len(words) == 1 and all(r.get("mark") for r in sec["rows"]):
        mk = sec["rows"][0]["mark"]
        sec["legend"] = (sec.get("legend") or []) + [(mk, ("all rows: %s" if lang == "en" else "все строки: %s") % mk["word"])]
        for r in sec["rows"]:
            r["mark"] = None


def txt_col(col):
    return G.TINT_TEXT.get(col, col)


TINT_ALPHA = {T1: (GREEN, 0.45), T2: (BLOCKED, 0.45)}   # derived tints drawn as their theme key at alpha (no off-theme hex)


def bar_svg(x, y, w, h, col, hollow):
    w = max(w, 2)
    if not hollow and col in TINT_ALPHA:
        base, op = TINT_ALPHA[col]
        return "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='2' fill='%s' fill-opacity='%.2f'/>" % (x, y, w, h, base, op)
    if hollow:
        return ("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='2' fill='none' stroke='%s' stroke-width='1.4' "
                "stroke-dasharray='4 2'/>" % (x + 0.7, y + 0.7, max(w - 1.4, 1), h - 1.4, col))
    return "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='2' fill='%s' fill-opacity='0.95'/>" % (x, y, w, h, col)


# ---------------------------------------------------------------------------------------------------
# desktop renderer (1200 wide, gen_market_figures canvas)
L, R = 24, G.W - 24
PADX, GAP = 14, 18
ADV_D = 21


def _lines(s, size, width, bold=False):
    return G.wrap(s, size, width, bold) if s else []


def d_layout(sec):
    """x and width of every column: name, cells, bars, mark."""
    x = L + PADX
    out = dict(name=(x, sec["name_w"]))
    x += sec["name_w"] + GAP
    cells = []
    for _, w in sec.get("cols", []):
        cells.append((x, w))
        x += w + GAP
    out["cells"] = cells
    if sec.get("bar_w"):
        out["bars"] = (x, sec["bar_w"])
        x += sec["bar_w"] + GAP
    out["mark"] = (x, R - PADX - x)
    if out["mark"][1] < 0:
        raise SystemExit("table section %r is wider than the canvas" % sec["head"])
    return out


def d_main_h(sec, lay, row):
    """Height of a row without its note line(s)."""
    nx, nw = lay["name"]
    nsz, nbd = (G.FS_MIN, False) if sec.get("dense") else (G.FS_BODY, True)
    h = ADV_D * (len(_lines(row["name"], nsz, nw, nbd)) + len(_lines(row.get("sub", ""), G.FS_MIN, nw)))
    for (cx, cw), cell in zip(lay["cells"], row.get("cells", [])):
        sz, bd = (G.FS_MIN, False) if cell.get("small") else (G.FS_BODY, True)
        h = max(h, ADV_D * (len(_lines(cell["v"], sz, cw, bd)) + len(_lines(cell.get("sub", ""), G.FS_MIN, cw))))
    if row.get("bars"):
        h = max(h, 26 * len(row["bars"]) - 4)
    if row.get("mark"):
        h = max(h, ADV_D * len(_lines(row["mark"]["word"], G.FS_MIN, lay["mark"][1] - 22, True)))
    return h + (6 if sec.get("dense") else 16)


def d_row_h(sec, lay, row):
    h = d_main_h(sec, lay, row)
    if row.get("note"):
        h += ADV_D * len(_lines(row["note"], G.FS_MIN, R - PADX - lay["name"][0])) + 2
    return h


def d_section_h(sec):
    lay = d_layout(sec)
    h = 40 + (26 if sec.get("legend") else 0) + (26 if sec.get("cols") or sec.get("bar_head") else 0)
    h += sum(d_row_h(sec, lay, r) for r in sec["rows"])
    if sec.get("note"):
        h += 8 + ADV_D * len(_lines(sec["note"], G.FS_MIN, R - L - 2 * PADX))
    return h + 14


def d_legend(c, x, y, items, right):
    for mk, lab in items:
        w = 22 + text_width(G.loc(lab), G.FS_MIN) + 26
        if x + w - 26 > right:
            raise SystemExit("legend does not fit: %r" % lab)
        if mk.get("bar"):
            c.add(bar_svg(x, y - 11, 16, 12, mk["col"], mk.get("hollow")))
        else:
            c.add(mark_svg(mk["kind"], x + 8, y - 5, mk["col"], mk.get("hollow")))
        G.put(c, x + 22, y, lab, G.FS_MIN, INK, box=right - x - 22)
        x += w


def d_mark(c, x, y, w, mk):
    c.add(mark_svg(mk["kind"], x + 7, y - 5, mk["col"], mk.get("hollow")))
    for k, ln in enumerate(_lines(mk["word"], G.FS_MIN, w - 22, True)):
        G.put(c, x + 22, y + ADV_D * k, ln, G.FS_MIN, txt_col(mk["col"]), "start", 700, box=w - 22)


def d_bars(c, x, w, y, row, sec):
    scale = row.get("scale") or sec.get("scale") or 1
    lw = sec.get("bar_lab_w", 0)
    tw = max(text_width(G.loc(b["txt"]), G.FS_SMALL, True) for b in row["bars"]) + 10
    bw = w - lw - tw
    for k, b in enumerate(row["bars"]):
        yy = y + 26 * k
        if b.get("lab"):
            G.put(c, x, yy + 12, b["lab"], G.FS_MIN, MUTED, box=lw - 8)
        xx = x + lw
        for n, col, hol in b["segs"]:
            if n:
                wd = n / scale * bw
                c.add(bar_svg(xx, yy, wd, 16, col, hol))
                xx += wd
        G.put(c, xx + 8, yy + 13, b["txt"], G.FS_SMALL, txt_col(b.get("txt_col", INK)), "start", 700, box=x + w - xx - 8)


def d_section(c, y, sec):
    lay = d_layout(sec)
    h = d_section_h(sec)
    c.panel(L, y, R - L, h, None, LINE)
    G.put(c, L + PADX, y + 28, sec["head"], G.FS_MIN, MUTED, "start", 700, box=R - L - 2 * PADX, spacing=1.2)
    y += 40
    if sec.get("legend"):
        d_legend(c, L + PADX, y + 12, sec["legend"], R - PADX)
        y += 26
    if sec.get("cols") or sec.get("bar_head"):
        for (cx, cw), (hd, _) in zip(lay["cells"], sec.get("cols", [])):
            G.put(c, cx, y + 12, hd, G.FS_MIN, MUTED, box=cw)
        if sec.get("bar_head"):
            G.put(c, lay["bars"][0], y + 12, sec["bar_head"], G.FS_MIN, MUTED, box=lay["bars"][1])
        y += 26
    for k, row in enumerate(sec["rows"]):
        rh = d_row_h(sec, lay, row)
        if k % 2 == 0:
            G.rect(c, L + 6, y - 2, R - L - 12, rh - (0 if sec.get("dense") else 4), INK, 0.035, rx=4)
        nx, nw = lay["name"]
        yy = y + (14 if sec.get("dense") else 16)
        nsz, nbd = (G.FS_MIN, False) if sec.get("dense") else (G.FS_BODY, True)
        for ln in _lines(row["name"], nsz, nw, nbd):
            G.put(c, nx, yy, ln, nsz, INK, "start", 700 if nbd else 400, box=nw)
            yy += ADV_D
        for ln in _lines(row.get("sub", ""), G.FS_MIN, nw):
            G.put(c, nx, yy, ln, G.FS_MIN, MUTED, box=nw)
            yy += ADV_D
        for (cx, cw), cell in zip(lay["cells"], row.get("cells", [])):
            cy = y + 16
            sz, bd = (G.FS_MIN, False) if cell.get("small") else (G.FS_BODY, True)
            for ln in _lines(cell["v"], sz, cw, bd):
                G.put(c, cx, cy, ln, sz, txt_col(cell.get("col", INK)), "start", 700 if bd else 400, box=cw)
                cy += ADV_D
            for ln in _lines(cell.get("sub", ""), G.FS_MIN, cw):
                G.put(c, cx, cy, ln, G.FS_MIN, MUTED, box=cw)
                cy += ADV_D
        if row.get("bars"):
            d_bars(c, lay["bars"][0], lay["bars"][1], y + (1 if sec.get("dense") else 3), row, sec)
        if row.get("mark"):
            d_mark(c, lay["mark"][0], y + 16, lay["mark"][1], row["mark"])
        if row.get("note"):
            ny = y + d_main_h(sec, lay, row) - 2
            for ln in _lines(row["note"], G.FS_MIN, R - PADX - nx):
                G.put(c, nx, ny, ln, G.FS_MIN, MUTED, box=R - PADX - nx)
                ny += ADV_D
        y += rh
    if sec.get("note"):
        y += 8
        for ln in _lines(sec["note"], G.FS_MIN, R - L - 2 * PADX):
            G.put(c, L + PADX, y + 12, ln, G.FS_MIN, MUTED, box=R - L - 2 * PADX)
            y += ADV_D
    return y + 14 + 12


def desktop(fig):
    """The whole desktop figure: header, takeaway, sections, one source line; returns (canvas, ctx, cap)."""
    lang = fig["lang"]
    G.tt(lang)
    th = G.block_h(fig["take"], G.W - 48, G.FS_BODY, 700, 22)
    y0 = 96 + th + 16
    ch = y0 + sum(d_section_h(s) + 12 for s in fig["sections"])
    fl = G.footer_lines(fig["cap"], fig["status"], lang)
    H = ch + G.foot_h(fl)
    c = G.make_canvas(H, fig["title"], fig["sub"], fig["tag"], fig["desc"])
    G.banner(c, 106, fig["take"])
    y = y0
    for s in fig["sections"]:
        y = d_section(c, y, s)
    G.draw_footer(c, ch, fl)
    return c, fig["ctx"], fig["cap"]


# ---------------------------------------------------------------------------------------------------
# phone renderer (480 wide); draws into a list of fragments with a running y
MW, MX = 480, 16
CW = MW - 2 * MX
S_TITLE, S_BODY, S_MIN = 22, 16, 15
ADV_P = 21


def p_lines(s, size, width, bold=False):
    if not s:
        return []
    return [ln for ln in _plain_wrap(G.loc(s), size, width, bold)]


class Phone:
    def __init__(self, out=None, y=0.0):
        self.o = out if out is not None else []
        self.y = y

    def add(self, frag):
        self.o.append(frag)

    def put(self, x, y, s, size=S_BODY, fill=INK, anchor="start", weight=400, box=None, spacing=0):
        s = G.loc(s)
        if box is None:
            box = MW - MX - x if anchor == "start" else x - MX
        self.o.append(text(round(x, 1), round(y, 1), s, size, fill, anchor, weight, spacing, box))

    def para(self, s, size=S_MIN, fill=MUTED, weight=400, x=MX, w=CW, adv=None, gap=0):
        adv = adv or (ADV_P if size <= 16 else round(size * 1.25))
        for ln in p_lines(s, size, w, weight >= 600):
            self.put(x, self.y + size, ln, size, fill, "start", weight, box=w)
            self.y += adv
        self.y += gap


def p_mark_line(P, x, w, mk, tail):
    """Glyph + status word, then the muted tail on the same line when it fits (one text element), else below."""
    word = G.loc(mk["word"])
    ww = text_width(word, S_MIN, True)
    P.add(mark_svg(mk["kind"], x + 7, P.y + 10, mk["col"], mk.get("hollow")))
    if ww + 22 > w:
        P.para(word, S_MIN, txt_col(mk["col"]), 700, x + 22, w - 22)
        P.para(tail, S_MIN, MUTED, 400, x, w)
        return
    rest = "\u00a0· " + G.loc(tail) if tail else ""     # no-break space: a leading plain space is dropped at the tspan seam
    if rest and text_width(rest, S_MIN) + ww + 22 <= w:
        # the space before '·' is an explicit dx: renderers drop a space at a tspan seam (r5: "VERIFIED· R1-…")
        P.add("<text x='%.1f' y='%.1f' font-family=\"%s\" font-size='%d' text-anchor='start'><tspan fill='%s' font-weight='700'>%s</tspan>"
              "<tspan fill='%s' font-weight='400' dx='%.1f'>%s</tspan></text>" % (x + 22, P.y + S_MIN, FONT, S_MIN, txt_col(mk["col"]), esc(word), MUTED,
                                                                                text_width(" ", S_MIN), esc(rest.lstrip("\u00a0"))))
        P.y += ADV_P
        return
    P.put(x + 22, P.y + S_MIN, word, S_MIN, txt_col(mk["col"]), "start", 700, box=w - 22)
    P.y += ADV_P
    P.para(tail, S_MIN, MUTED, 400, x, w)


def p_bars(P, row, sec, x, w):
    scale = row.get("scale") or sec.get("scale") or 1
    tw = max(text_width(G.loc(b["txt"]), S_MIN + 1, True) for b in row["bars"]) + 10
    lw = max([text_width(G.loc(b["lab"]), S_MIN) + 10 for b in row["bars"] if b.get("lab")] + [0])
    for b in row["bars"]:
        if b.get("lab"):
            P.put(x, P.y + 14, b["lab"], S_MIN, MUTED, box=lw)
        bw = w - lw - tw
        xx = x + lw
        for n, col, hol in b["segs"]:
            if n:
                wd = n / scale * bw
                P.add(bar_svg(xx, P.y + 2, wd, 16, col, hol))
                xx += wd
        P.put(xx + 8, P.y + 15, b["txt"], S_MIN + 1, txt_col(b.get("txt_col", INK)), "start", 700, box=x + w - xx - 8)
        P.y += 24


def p_section(P, sec):
    """One section on a phone; P.y advances."""
    x, w = MX + 8, CW - 16
    P.y += 6
    P.para(sec["head"], S_MIN, MUTED, 700, MX, CW, adv=20, gap=6)
    if sec.get("legend"):
        lx = MX
        for mk, lab in sec["legend"]:
            lw = 22 + text_width(G.loc(lab), S_MIN) + 18
            if lx > MX and lx + lw - 18 > MX + CW:
                lx = MX
                P.y += 22
            if mk.get("bar"):
                P.add(bar_svg(lx, P.y + 4, 16, 12, mk["col"], mk.get("hollow")))
            else:
                P.add(mark_svg(mk["kind"], lx + 8, P.y + 10, mk["col"], mk.get("hollow")))
            P.put(lx + 22, P.y + 15, lab, S_MIN, INK, box=MX + CW - lx - 22)
            lx += lw
        P.y += 28
    if sec.get("bar_head"):
        P.para(sec["bar_head"], S_MIN, MUTED, 400, MX, CW, gap=4)
    for k, row in enumerate(sec["rows"]):
        y0 = P.y
        P.o.append("")                      # placeholder for the zebra stripe
        slot = len(P.o) - 1
        dense = sec.get("dense")
        P.y += 3 if dense else 6
        P.para(row["name"], S_MIN if dense else S_BODY, INK, 400 if dense else 700, x, w, adv=19 if dense else None)
        if row.get("mark"):
            p_mark_line(P, x, w, row["mark"], row.get("sub", ""))
        else:
            P.para(row.get("sub", ""), S_MIN, MUTED, 400, x, w)
        cells = row.get("cells", [])
        if cells and sec.get("phone_inline"):
            P.para(" · ".join(c_["v"] for c_ in cells if c_["v"]), S_MIN, MUTED, 400, x, w)
        elif cells:
            hdrs = [h_[0] for h_ in sec.get("cols", [])] if (len(sec.get("cols", [])) > 1 or sec.get("bar_w")) else []
            pairs = [(hdrs[i] if i < len(hdrs) else "", c_) for i, c_ in enumerate(cells) if c_["v"]]
            one = len(pairs) == 1
            cw2 = w if one else (w - 16) / 2
            for i in range(0, len(pairs), 2):
                ytop, ybot = P.y + 2, P.y + 2
                for j, (hd, cell) in enumerate(pairs[i:i + 2]):
                    cx = x + j * (cw2 + 16)
                    Q = Phone(P.o, ytop)
                    if hd:
                        Q.para(hd, S_MIN, MUTED, 400, cx, cw2, adv=19)
                    Q.para(cell["v"], S_BODY + 1, txt_col(cell.get("col", INK)), 700, cx, cw2, adv=22)
                    Q.para(cell.get("sub", ""), S_MIN, MUTED, 400, cx, cw2, adv=19)
                    ybot = max(ybot, Q.y)
                P.y = ybot + 4
        if row.get("bars"):
            P.y += 0 if dense else 2
            p_bars(P, row, sec, x, w)
        if row.get("note"):
            P.para(row["note"], S_MIN, MUTED, 400, x, w)
        P.y += 2 if dense else 6
        if k % 2 == 0:
            P.o[slot] = "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='4' fill='%s' fill-opacity='0.035'/>" % (
                MX, y0, CW, P.y - y0, INK)
    if sec.get("note"):
        P.y += 4
        P.para(sec["note"], S_MIN, MUTED, 400, MX, CW)
    P.y += 10


def p_header(P, tag, title, sub, take):
    P.put(MX, 26, tag, S_MIN, TEAL, "start", 700, spacing=1.2)
    P.y = 36
    P.para(title, S_TITLE, INK, 700, adv=27)
    P.y += 2
    P.para(sub, S_MIN, MUTED, 400, adv=19)
    P.add("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1' stroke-opacity='0.9'/>" % (MX, P.y + 8, MW - MX, P.y + 8, LINE))
    P.y += 18
    P.para(take, S_BODY, INK, 700, adv=21, gap=10)


def p_footer(P, cap_text, lang):
    P.add("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1' stroke-opacity='0.9'/>" % (MX, P.y, MW - MX, P.y, LINE))
    P.y += 10
    P.para(G.short_source(cap_text, lang, CW, S_MIN), S_MIN, MUTED, 400, adv=18)
    P.y += 10


def phone(fig, stem):
    """Write docs/assets/market/<stem>-mobile.<lang>.svg from the model; returns the relative path."""
    lang = fig["lang"]
    G.tt(lang)
    P = Phone()
    p_header(P, fig["tag"], fig["title"], fig["sub"], fig["take"])
    for s in fig["sections"]:
        p_section(P, s)
    cap_text = fig["cap"][lang]
    p_footer(P, cap_text, lang)
    desc = "%s %s %s" % (fig["desc"], cap_text, fig["status"])
    H = int(math.ceil(P.y))
    rel = "%s/%s-mobile.%s.svg" % (G.OUT, stem, lang)
    p = os.path.join(ROOT, rel)
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_open(MW, H, fig["title"], desc) + "\n".join(P.o) + "\n</svg>\n")
    return rel


def finish(fig, lang, title, sub, tag, take, sections, ctx, cap=None, status=None, desc_extra=""):
    if cap is None or status is None:
        c0, s0 = G.captions(ctx, lang)
        cap, status = cap or c0, status or s0
    fig.update(lang=lang, title=title, sub=sub, tag=tag, take=take, sections=sections, ctx=ctx, cap=cap, status=status,
               desc=("%s %s %s" % (title + ".", take, desc_extra)).strip())
    return fig


# ---------------------------------------------------------------------------------------------------
# 1. market-company-outcomes: one row per company, word + glyph for loss / profit
def outcomes(lang):
    T = G.tt(lang)
    ctx = G.Ctx()
    g = ctx.g
    d63, d64, d69 = g("D63"), g("D64"), g("D69")
    per = lambda rid: G.period(g(rid)["period"], lang)
    LOSS = dict(kind="x", col=BLOCKED, word=T("loss", "убыток"))
    PROF = dict(kind="check", col=GREEN, word=T("profit", "прибыль"))
    NONE = dict(kind="circle", col=PLANNED, hollow=True, word=T("profit not filed", "прибыль не раскрыта"))
    cell = lambda rid, sub, col=INK, v=None: dict(v=v or G.fmt_row(g(rid), lang), col=col, sub=sub)
    empty = lambda sub: dict(v=DASH, col=MUTED, sub=sub)
    g("R12-027"), g("R15-023")                 # paraphrased in the notes below; read so the caption cites them
    if float(g("R12-016")["value"]) <= float(g("R12-014")["value"]):
        raise SystemExit("Oura note: nine months no longer above fiscal 2025")
    rows = [
        dict(name="ZOE", sub=T("personalised nutrition, UK", "персонализированное питание, Великобритания"), mark=LOSS,
             cells=[cell("R12-023", "%s · R12-023" % per("R12-023")),
                    cell("R12-024", T("%s · change %s (D63)", "%s · изменение %s (D63)") % (per("R12-024"), G.pct(d63["value"], lang, True))),
                    cell("R12-026", T("operating loss · R12-026", "операционный убыток · R12-026"), BLOCKED, G.neg_money(g("R12-026"), lang))],
             note=T("Reason given by ZOE: revenue fell mainly because membership prices were cut (R12-027).",
                    "Причина по словам ZOE: выручка снизилась в основном из-за снижения цен на членство (R12-027).")),
        dict(name="Marlow Foods (Quorn)", sub=T("mycoprotein foods, UK", "продукты из микопротеина, Великобритания"), mark=LOSS,
             cells=[cell("R10-052", "%s · R10-052" % per("R10-052")), cell("R10-053", "%s · R10-053" % per("R10-053")),
                    cell("R10-054", T("operating loss; margin %s (D69) · R10-054", "операционный убыток; маржа %s (D69) · R10-054") % G.pct(d69["value"], lang),
                         BLOCKED, G.neg_money(g("R10-054"), lang))]),
        dict(name="Bolt Threads (BSLK)", sub=T("bio-based materials, US", "биоматериалы, США"), mark=LOSS,
             cells=[empty(T("no revenue row in the register", "строки выручки в реестре нет")), empty(""),
                    cell("R15-022", T("net loss, %s · R15-022", "чистый убыток, %s · R15-022") % per("R15-022"), BLOCKED,
                         "-" + G.fmt_row(g("R15-022"), lang))],      # filed as a positive "net loss"; signed like the other losses
             note=T("Accumulated deficit %s and cash %s at 2025-06-30 (R15-020, R15-021); Mylo leather dropped in early 2023 (R15-023).",
                    "Накопленный дефицит %s и денежные средства %s на 2025-06-30 (R15-020, R15-021); от кожи Mylo отказались в начале 2023 г. (R15-023).") % (
                 G.fmt_row(g("R15-020"), lang), G.fmt_row(g("R15-021"), lang))),
        dict(name="Oura", sub=T("smart ring", "умное кольцо"), mark=NONE,
             cells=[cell("R12-014", "%s · R12-014" % per("R12-014")),
                    cell("R12-015", T("%s · change %s (D64)", "%s · изменение %s (D64)") % (per("R12-015"), G.pct(d64["value"], lang, True))),
                    empty(T("no profit row in the register", "строки прибыли в реестре нет"))],
             note=T("Nine months to 30 Jun 2026: %s (R12-016), already more than the whole of fiscal 2025.",
                    "За девять месяцев по 30 июня 2026: %s (R12-016) \u2013 уже больше, чем за весь 2025 ф. г.") % G.fmt_row(g("R12-016"), lang)),
        dict(name="Lindt & Sprüngli", sub=T("chocolate, Switzerland", "шоколад, Швейцария"), mark=PROF,
             cells=[cell("R12-028", T("group sales, %s · R12-028", "продажи группы, %s · R12-028") % per("R12-028")),
                    cell("R12-030", T("price effect in organic growth; volume / mix %s (R12-030, R12-031)",
                                      "ценовой эффект в органическом росте; объём / ассортимент %s (R12-030, R12-031)") % G.pct(g("R12-031")["value"], lang, True),
                         INK, G.pct(g("R12-030")["value"], lang, True)),
                    cell("R12-029", T("EBIT, %s · R12-029", "EBIT, %s · R12-029") % per("R12-029"), GREEN)]),
        dict(name="Kaluga Queen", sub=T("caviar, China", "икра, Китай"), mark=PROF,
             cells=[cell("R15-043", "%s · R15-043" % per("R15-043")), empty(T("no prior-year row", "строки за прошлый год нет")),
                    cell("R15-044", T("net profit · R15-044", "чистая прибыль · R15-044"), GREEN)],
             note=T("Caviar is %s of revenue; %s sold in 2025 (R15-045, R15-046).", "Икра \u2013 %s выручки; продано %s в 2025 г. (R15-045, R15-046).") % (
                 G.pct(g("R15-045")["value"], lang), G.fmt_row(g("R15-046"), lang))),
    ]
    sts = {g(i)["status"] for i in ctx.ids if G.FIG_ID.match(i)}
    if sts != {"VERIFIED"}:
        raise SystemExit("company-outcomes: subtitle says all rows VERIFIED, found %s" % sts)
    loss = [r["name"].split(" (")[0] for r in rows if r["mark"] is LOSS]
    prof = [r["name"].split(" (")[0] for r in rows if r["mark"] is PROF]
    take = T("Of %d closest comparables, %d report a loss (%s) and %d a profit (%s); Oura's revenue grew %s, but no profit figure is filed.",
             "Из %d ближайших аналогов %d показывают убыток (%s), %d \u2013 прибыль (%s); выручка Oura выросла на %s, но цифры прибыли нет.") % (
        len(rows), len(loss), ", ".join(loss), len(prof), ", ".join(prof), G.pct(d64["value"], lang, True))
    sec = dict(head=T("RESULTS AS FILED, LATEST YEAR", "РЕЗУЛЬТАТЫ ПО ОТЧЁТНОСТИ, ПОСЛЕДНИЙ ГОД"), name_w=232,
               cols=[(T("Revenue, latest", "Выручка, последняя"), 196), (T("Earlier, or change", "Раньше или изменение"), 250),
                     (T("Profit or loss", "Прибыль или убыток"), 214)], rows=rows)
    status = G.stat_line("Status \u2013 results from company filings, by row status: ", "Статус \u2013 результаты из отчётности компаний, по статусу строк: ",
                         [i for i in ctx.ids if G.FIG_ID.match(i)], lang, [G.der_note(["D63", "D64", "D69"], lang)])
    cap, _ = G.captions(ctx, lang)
    return finish({}, lang, T("Closest comparables: who makes money", "Ближайшие аналоги: кто зарабатывает"),
                  T("As filed, each in its own currency; all rows VERIFIED; companies are not compared by amount",
                    "По отчётности, каждая в своей валюте; все строки проверены; суммы компаний не сравниваются"),
                  T("FROM FILINGS", "ИЗ ОТЧЁТНОСТИ"), take, [sec], ctx, cap, status)


# ---------------------------------------------------------------------------------------------------
# 2. market-cultured-meat: money falls, approvals spread, costs are models
def cultured(lang):
    T = G.tt(lang)
    ctx = G.Ctx()
    g = ctx.g
    d01 = g("D01")
    RU_CASE = (("с сентябрь", "с сентября"), ("к конец", "к концу"))      # period() gives the nominative; fix the two cases used here
    per = lambda rid: __import__("functools").reduce(lambda s, ab: s.replace(*ab), RU_CASE if lang == "ru" else (), G.period(g(rid)["period"], lang))
    st = lambda rid: status_mark(g(rid)["status"], lang)
    one = lambda rid, lab: dict(segs=[(float(g(rid)["value"]), TEAL, False)], txt=G.fmt_row(g(rid), lang), lab=lab)
    rows_a = [
        dict(name=T("Private investment, per year", "Частные инвестиции за год"), sub="R1-002, R1-001", mark=st("R1-001"),
             bars=[one("R1-002", per("R1-002")), one("R1-001", per("R1-001"))],
             cells=[dict(v=G.pct(d01["value"], lang, True), col=BLOCKED if float(d01["value"]) < 0 else GREEN, sub="D01")],
             note=T("Cumulative 2016–2025: %s (R1-003, %s).", "Нарастающим итогом за 2016–2025: %s (R1-003, %s).") % (
                 G.fmt_row(g("R1-003"), lang), G.sword(g("R1-003")["status"], lang))),
        dict(name=T("Companies dedicated to cultivated meat", "Компании, занятые культивируемым мясом"), sub="R1-006, R1-005", mark=st("R1-005"),
             bars=[one("R1-006", per("R1-006")), one("R1-005", per("R1-005"))], cells=[dict(v="", sub="")]),
        dict(name=T("Cleared to sell, and selling consistently", "Разрешение на продажу и устойчивые продажи"), sub="R1-007, R1-008", mark=st("R1-007"),
             bars=[one("R1-007", T("cleared", "разрешено")), one("R1-008", T("selling", "продают"))], cells=[dict(v="", sub="")]),
    ]
    for r in rows_a:
        r["scale"] = max(b["segs"][0][0] for b in r["bars"])
    if g("R1-001")["status"] != g("R1-002")["status"] or g("R1-005")["status"] != g("R1-006")["status"] or g("R1-007")["status"] != g("R1-008")["status"]:
        raise SystemExit("cultured-meat: a pair of bars has two statuses")
    fsanz_d = _dt.datetime.strptime(g("R10-037")["value_text"].strip(), "%d %B %Y").date()
    apv = [
        ("R10-037", T("FSANZ (Australia, New Zealand)", "FSANZ (Австралия, Новая Зеландия)"),
         T("Approved cell-cultured quail (Vow)", "Одобрена культивируемая перепёлка (Vow)"), INK, G.ddate(fsanz_d, lang)),
        ("R10-038", "US FDA / USDA-FSIS", T("Three approvals: Wildtype, Mission Barns, Believer", "Три одобрения: Wildtype, Mission Barns, Believer"), INK, per("R10-038")),
        ("R1-009", T("US states", "Штаты США"), T("%s states ban sales, for now or indefinitely", "%s штатов запрещают продажу, временно или бессрочно") % G.fmt_row(g("R1-009"), lang),
         BLOCKED, per("R1-009")),
        ("R10-039", T("EFSA (EU)", "EFSA (ЕС)"), T("First application received, and so far the only one", "Получена первая и пока единственная заявка"), INK, per("R10-039")),
        ("R10-040", T("UK FSA / FSS", "FSA / FSS (Великобритания)"), T("Sandbox: two risk assessments", "«Песочница»: две оценки рисков"), INK, per("R10-040")),
        ("R10-041", T("Singapore Food Agency", "Агентство по пищевым продуктам Сингапура"), T("A novel-food review takes nine to 12 months", "Рассмотрение нового продукта занимает от девяти до 12 месяцев"),
         INK, per("R10-041")),
        ("R10-035", T("GFI, whole sector", "GFI, вся отрасль"), T("%s safety evaluations completed", "Завершено оценок безопасности: %s") % G.fnum(g("R10-035")["value"], lang, 0),
         INK, per("R10-035")),
    ]
    if g("R10-040")["value"] != "2" or g("R10-041")["value_text"].strip() != "nine to 12 month" or "Wildtype, Mission Barns, Believer" not in g("R10-038")["metric"]:
        raise SystemExit("cultured-meat: approvals wording no longer matches the register")
    rows_b = [dict(name=who, sub=rid, cells=[dict(v=what, col=col, sub=when)], mark=st(rid)) for rid, who, what, col, when in apv]
    MODEL = dict(kind="dash", col=VIOLET, word=T("model", "модель"))
    rows_c = [
        dict(name=T("CE Delft, lowest scenario", "CE Delft, самый низкий сценарий"), sub=T("%s · R10-047 · source %s", "%s · R10-047 · источник %s") % (per("R10-047"), G.sword(g("R10-047")["status"], lang)),
             cells=[dict(v=G.fmt_row(g("R10-047"), lang), col=VIOLET, sub="")], mark=MODEL),
        dict(name=T("Pasitka et al., 50,000 L perfusion plant", "Pasitka и др., перфузионный завод на 50\u00a0000\u00a0л"),
             sub=T("%s · R10-048 · source %s; per lb, not converted", "%s · R10-048 · источник %s; за фунт, без пересчёта") % (per("R10-048"), G.sword(g("R10-048")["status"], lang)),
             cells=[dict(v=G.fmt_row(g("R10-048"), lang), col=VIOLET, sub="")], mark=MODEL),
        dict(name=T("CE Delft: share of cost from the culture medium", "CE Delft: доля среды для клеток в себестоимости"),
             sub=T("%s · R10-046 · source %s", "%s · R10-046 · источник %s") % (per("R10-046"), G.sword(g("R10-046")["status"], lang)),
             cells=[dict(v=T("the vast majority", "подавляющая часть"), col=VIOLET, sub="")], mark=MODEL),
    ]
    secs = [dict(head=T("MONEY AND COMPANIES", "ДЕНЬГИ И КОМПАНИИ"), name_w=330, bar_w=430, bar_lab_w=100,
                 bar_head=T("each row on its own scale from 0", "у каждой строки своя шкала от 0"),
                 cols=[(T("change", "изменение"), 120)], rows=rows_a),
            dict(head=T("WHERE IT MAY BE SOLD, AND HOW FAST", "ГДЕ МОЖНО ПРОДАВАТЬ И КАК БЫСТРО"), name_w=290,
                 cols=[(T("what the source says", "что говорит источник"), 600)], rows=rows_b),
            dict(head=T("PRODUCTION COST: MODELS, NOT PRICES", "СЕБЕСТОИМОСТЬ: МОДЕЛИ, А НЕ ЦЕНЫ"), name_w=520,
                 cols=[(T("modelled cost", "модельная стоимость"), 370)], rows=rows_c)]
    take = T("Private investment fell %s in 2025 (%s → %s) and companies went from %s to %s; %s are cleared to sell, %s sell consistently, and %s US states ban sales.",
             "Частные инвестиции упали на %s в 2025 г. (%s → %s), компаний стало %s вместо %s; разрешение на продажу есть у %s, устойчиво продают %s, а %s штатов США запрещают продажу.")
    take = take % ((G.pct(str(abs(float(d01["value"]))), lang), G.fmt_row(g("R1-002"), lang), G.fmt_row(g("R1-001"), lang)) + (
        (G.fnum(g("R1-006")["value"], lang), G.fnum(g("R1-005")["value"], lang)) if lang == "en" else (G.fnum(g("R1-005")["value"], lang), G.fnum(g("R1-006")["value"], lang))) + (
        G.fnum(g("R1-007")["value"], lang), G.fnum(g("R1-008")["value"], lang), G.fnum(g("R1-009")["value"], lang)))
    if float(d01["value"]) >= 0:
        raise SystemExit("cultured-meat: the takeaway says investment fell")
    status = G.stat_line("Status \u2013 by row status: ", "Статус \u2013 по статусу строк: ", [i for i in ctx.ids if G.FIG_ID.match(i)], lang,
                         [G.der_note(["D01"], lang), T("modelled costs (R10-046..048) are models; the sources are VERIFIED",
                                                       "модельная себестоимость (R10-046..048) \u2013 это модели; источники проверены")])
    cap, _ = G.captions(ctx, lang)
    return finish({}, lang, T("Cultivated meat: money down, few companies selling", "Культивируемое мясо: денег меньше, продаж мало"),
                  T("Investment and companies, where it may be sold, and modelled cost", "Инвестиции и компании, где можно продавать, модельная себестоимость"),
                  T("SOURCED FIGURES", "ЦИФРЫ ИЗ ИСТОЧНИКОВ"), take, secs, ctx, cap, status)


# ---------------------------------------------------------------------------------------------------
# 3. market-funding-routes: success rates first (one 0-30 % scale), then the ceilings per entity
def funding(lang):
    T = G.tt(lang)
    ctx = G.Ctx()
    g = ctx.g
    st = lambda rid: status_mark(g(rid)["status"], lang)
    rates = []
    for rid in ("R22-135", "R22-139", "R22-143", "R22-147", "R22-151"):
        r = g(rid)
        coarse = G.places(r["value_text"]) <= 2
        rates.append(dict(name=T("US · NIH research grants, %s", "США · гранты NIH, %s") % G.period(r["period"], lang),
                          sub=rid + (T(" · whole per cent in the file", " · в файле до целого процента") if coarse else ""), mark=st(rid),
                          bars=[dict(segs=[(float(r["value"]), TEAL, False)], txt=G.pct(r["value"], lang))], val=float(r["value"])))
    for rid in ("R29-027", "R29-026", "R29-029", "R29-028"):
        r = g(rid)
        stage = re.search(r"stage (\d)", r["metric"]).group(1)
        a, b = re.match(r"(\d+) of (\d+)", r["value_text"]).groups()
        rates.append(dict(name=T("KZ · QazInnovations stage %s, %s", "Казахстан · QazInnovations, этап %s, %s") % (stage, G.period(r["period"], lang)),
                          sub=T("%s of %s · %s", "%s из %s · %s") % (a, b, rid), mark=st(rid),
                          bars=[dict(segs=[(float(r["value"]), TEAL, False)], txt=G.pct(r["value"], lang))], val=float(r["value"])))
    r19, r17_, r18_ = g("R22-119"), g("R22-117"), g("R22-118")
    rates.append(dict(name=T("KZ · Science Committee grants, %s", "Казахстан · гранты Комитета науки, %s") % re.match(r"(\d{4}-\d{4})", r19["period"]).group(1),
                      sub=T("%s of %s projects · R22-117, R22-118, R22-119", "%s из %s проектов · R22-117, R22-118, R22-119") % (
                          G.fnum(r18_["value"], lang), G.fnum(r17_["value"], lang)), mark=st("R22-119"),
                      bars=[dict(segs=[(float(r19["value"]), TEAL, False)], txt=G.pct(r19["value"], lang))], val=float(r19["value"])))
    top = max(r["val"] for r in rates)
    scale = 10 * math.ceil(top / 10.0)
    lo, hi = min(rates, key=lambda r: r["val"]), max(rates, key=lambda r: r["val"])

    def money_row(rid, name, v=None, sub=None):
        r = g(rid)
        return dict(name=name, sub=sub or "%s · %s" % (rid, G.per_short(r["period"], lang)), cells=[dict(v=v or G.amount(r, lang), col=INK, sub="")], mark=st(rid))
    r37 = g("R29-037")
    call_amts = G.amounts_in(r37["value_text"], lang)
    n_proj = re.search(r"up to (\w+) projects", r37["value_text"]).group(1)
    per_proj = [G.cur_amt(float(n.replace(",", "")), c, lang) for c, n in re.findall(r"(USD|GBP) ([\d,]+)", r37["scope"].split("per project", 1)[1])]
    if len(call_amts) != 2 or len(per_proj) != 2:
        raise SystemExit("R29-037: call or per-project amounts not found")
    us = [money_row("R22-122", T("SBIR/STTR Phase I, largest award without an SBA waiver", "SBIR/STTR, фаза I: наибольший грант без разрешения SBA")),
          money_row("R22-123", T("SBIR/STTR Phase II, largest award without an SBA waiver", "SBIR/STTR, фаза II: наибольший грант без разрешения SBA"))]
    usuk = [money_row("R29-037", T("Space Florida + UK Space Agency joint call, in total", "Совместный конкурс Space Florida + UK Space Agency, всего"),
                    "%s + %s" % tuple(call_amts),
                    T("up to %s projects, each up to %s + %s · R29-037", "до %s проектов, каждый до %s + %s · R29-037") % (
                        T(n_proj, {"two": "двух"}.get(n_proj, n_proj)), per_proj[0], per_proj[1]))]
    e78, e81, e82, r86 = g("R22-078"), g("R22-081"), g("R22-082"), g("R22-086")
    uk = [money_row("R29-016", T("SEIS: the most a company may raise", "SEIS: максимум, который компания может привлечь")),
          money_row("R29-018", T("Innovate UK: minimal financial assistance cap, rolling %s financial years", "Innovate UK: потолок малой господдержки за %s скользящих финансовых года") %
                    re.search(r"rolling (\d+) financial years", g("R29-018")["unit"]).group(1)),
          money_row("R22-085", T("EIC Accelerator grant component, up to (UK via Horizon Europe)", "EIC Accelerator, грантовая часть, до (Великобритания через Horizon Europe)")),
          money_row("R22-086", T("EIC Fund equity per company", "Доля EIC Fund на компанию"), T("%s to %s", "от %s до %s") % tuple(G.amounts_in(r86["value_text"], lang))),
          dict(name=T("EIC Accelerator: requested by the %s companies selected", "EIC Accelerator: запросили %s отобранных компаний") % G.fnum(e81["value"], lang),
               sub=T("R22-081, R22-082 · round announced %s", "R22-081, R22-082 · раунд объявлен %s") % G.ddate(_dt.date.fromisoformat(e81["source_date"]), lang),
               cells=[dict(v=G.money(e82["value"], e82["unit"], lang), col=INK, sub="")], mark=st("R22-082"),
               note=T("%s full applications came in for the %s cut-off (R22-078), a different round: no success rate is computed.",
                      "На срок подачи %s пришло %s полных заявок (R22-078) \u2013 это другой раунд, поэтому доля успеха не считается.") % (
                   (G.fnum(e78["value"], lang), G.period(re.sub(r"\s*cut-off$", "", e78["period"]), lang)) if lang == "en" else
                   (G.period(re.sub(r"\s*cut-off$", "", e78["period"]), lang), G.fnum(e78["value"], lang))))]
    kz = [money_row("R29-024", T("QazInnovations innovation grant, stage 2, up to", "QazInnovations, инновационный грант, этап 2, до")),
          dict(money_row("R29-030", T("Science Fund: largest grant per project", "Научный фонд: наибольший грант на проект")),
               note=T("Share, not an amount: an existing company must co-finance at least %s of the grant, in money (R29-032).",
                      "Доля, а не сумма: действующая компания софинансирует не менее %s гранта, деньгами (R29-032).") % G.pct(g("R29-032")["value"], lang))]
    cols = [(T("amount, own currency", "сумма, своя валюта"), 330)]
    secs = [dict(head=T("SHARE OF APPLICATIONS THAT GOT MONEY", "ДОЛЯ ЗАЯВОК, ПОЛУЧИВШИХ ДЕНЬГИ"), name_w=420, bar_w=520, scale=scale,
                 bar_head=T("one scale, 0 to %d%%", "одна шкала, от 0 до %d %%") % scale, rows=rates,
                 note=T("NIH: all competing applications, not SBIR only. QazInnovations shares are our division of the printed counts; stage-2 applicants have passed stage 1.",
                        "NIH: все конкурсные заявки, не только SBIR. Доли QazInnovations \u2013 наше деление напечатанных чисел; на этап 2 подают прошедшие этап 1.")),
            dict(head=T("LARGEST AMOUNTS, BY THE ENTITY THAT CAN APPLY", "НАИБОЛЬШИЕ СУММЫ ПО ЮРЛИЦУ, КОТОРОЕ МОЖЕТ ПОДАТЬ ЗАЯВКУ"), name_w=600, cols=cols,
                 rows=[dict(r, name=T("US · ", "США · ") + r["name"]) for r in us] +
                 [dict(r, name=T("US + UK · ", "США + Великобритания · ") + r["name"]) for r in usuk] +
                 [dict(r, name=T("UK · ", "Великобритания · ") + r["name"]) for r in uk] +
                 [dict(r, name=T("KZ · ", "Казахстан · ") + r["name"]) for r in kz])]
    for sec in secs:
        one_status(sec, lang)
    take = T("Between %s and %s of applications get money; the largest awards are %s (SBIR Phase II), %s (EIC grant) and %s (Science Fund), not converted.",
             "Деньги получают от %s до %s заявок; наибольшие суммы \u2013 %s (SBIR, фаза II), %s (грант EIC) и %s (Научный фонд), без пересчёта.") % (
        lo["bars"][0]["txt"], hi["bars"][0]["txt"], G.amount(g("R22-123"), lang), G.amount(g("R22-085"), lang), G.amount(g("R29-030"), lang))
    status = G.stat_line("Status \u2013 by row status: ", "Статус \u2013 по статусу строк: ", [i for i in ctx.ids if G.FIG_ID.match(i)], lang)
    cap, _ = G.captions(ctx, lang)
    return finish({}, lang, T("Funding routes: odds and ceilings", "Финансирование: шансы и потолки"),
                  T("Success rates on one scale; ceilings in their own currency", "Доли успеха на одной шкале; потолки в своей валюте"),
                  T("FUNDING ROUTES", "ФИНАНСИРОВАНИЕ"), take, secs, ctx, cap, status)


# ---------------------------------------------------------------------------------------------------
# 4. market-gaps-and-verification: four gap classes per market, verdict totals, what happened to the rows
GAP4 = [("closed", GREEN, False), ("partly", T1, False), ("open", PLANNED, True), ("contra", BLOCKED, False)]


def gap4(res):
    if res.startswith("CLOSED"):
        return "closed"
    if res in ("PARTLY CLOSED", "CONFIRMED with caveat"):
        return "partly"
    if res == "CONTRADICTED":
        return "contra"
    return "open"


def verdict_word(v, lang):
    return v.replace("_", " ").lower() if lang == "en" else G.term(v, lang)


def gaps(lang):
    T = G.tt(lang)
    ctx = G.Ctx()
    for i in G.GAP:
        ctx.g(i)
    per = {}
    for r in G.GAP.values():
        per.setdefault(r["market_id"], Counter())[gap4(r["result"])] += 1
    tot = {m: sum(c.values()) for m, c in per.items()}
    allc = Counter()
    for c_ in per.values():
        allc.update(c_)
    nm = lambda m: T("all markets (cross-cutting claims)", "все рынки (сквозные заявления)") if m == "all" else G.rname(m, lang)
    order = sorted(tot, key=lambda m: (-tot[m], nm(m)))
    label = {"closed": T("closed", "закрыто"), "partly": T("partly closed", "частично закрыто"),
             "open": T("still open", "ещё открыто"), "contra": T("contradicted", "опровергнуто")}
    open_kinds = sorted({r["result"] for r in G.GAP.values() if gap4(r["result"]) == "open"})
    VL = G.md.load("MARKET_VERIFICATION_LOG.csv")
    for r in VL:
        r["rnd"] = G.vlog_round(r["note"])
        r["kind"] = "view" if G.VIEW_ID.match(r["id"]) else "fig"
        r["base"] = r["id"].split(" ")[0]
        m = re.search(r"browser re-read ([A-Z_]+)", r["action"])
        r["reread"] = m.group(1) if m else None
        r["act"] = "removed" if r["action"].startswith("removed") else "downgraded" if r["action"].startswith("downgraded") else "kept"
    unknown_v = {r["verdict"] for r in VL} - set(G.VORDER)
    if unknown_v:
        raise SystemExit("new verdict classes, give them a colour and a sentence: %s" % unknown_v)
    for r in VL:
        if r["base"] not in G.FIG and r["base"] not in G.VIEW and r["act"] != "removed":
            raise SystemExit("verification row %s points at no register row" % r["id"])
    rounds = sorted({r["rnd"] for r in VL})
    vc = Counter(r["verdict"] for r in VL)
    su = [r for r in VL if r["verdict"] == "SOURCE_UNREACHABLE" and r["rnd"] == max(rounds)]
    su_ok = sum(1 for r in su if r["reread"] in ("CONFIRMED", "CONFIRMED_WITH_CORRECTION"))
    corr = Counter()
    for r in VL:
        if "corrected:" in r["action"]:
            corr.update(x.strip() for x in re.sub(r"\(.*?\)", "", r["action"].split("corrected:")[1]).split(","))
    expl = {
        "CONFIRMED": T("value and quote found at the cited source", "значение и цитата найдены в указанном источнике"),
        "CONFIRMED_WITH_CORRECTION": T("figure kept; a descriptive field corrected, most often %s", "цифра сохранена; исправлено описательное поле, чаще всего %s") % ", ".join(
            "%s (%d)" % (T(k, G.FIELD_RU.get(k, k)), n) for k, n in corr.most_common(3) if k),
        "SOURCE_UNREACHABLE": T("the checker could not read the source; round %d: %d of %d confirmed on a browser re-read",
                                "проверяющий не смог прочитать источник; раунд %d: %d из %d подтверждены при перечитывании в браузере") % (max(rounds), su_ok, len(su)),
        "NOT_PRIMARY": T("figure present, but the source is not primary", "цифра есть, но источник не первичный"),
        "VALUE_MISMATCH": T("the number at the source differs from the row", "число в источнике отличается от строки"),
        "SCOPE_MISMATCH": T("the row did not match its source text", "строка не соответствует тексту источника"),
        "QUOTE_NOT_FOUND": T("the quoted sentence was not found in the source", "цитата в источнике не найдена")}
    HOLLOW_V = {"SOURCE_UNREACHABLE"}
    vrows = [dict(name=verdict_word(v, lang), sub=expl[v], bars=[dict(segs=[(vc[v], G.VCOL[v], v in HOLLOW_V)], txt=G.fnum(vc[v], lang, 0))])
             for v in G.VORDER if vc[v]]
    ac = Counter(r["act"] for r in VL)
    arows = [dict(name=lab, sub=e, bars=[dict(segs=[(ac[k], col, False)], txt=G.fnum(ac[k], lang, 0))])
             for k, lab, e, col in (("kept", T("kept in the register", "оставлено в реестре"), T("status kept, or kept with a corrected field", "статус сохранён или исправлено поле"), GREEN),
                                    ("downgraded", T("downgraded to SECONDARY", "понижено до «вторичного источника»"), "", PLANNED),
                                    ("removed", T("removed from the register", "исключено из реестра"), T("duplicates, unrelated keyword hits and mismatches; ids are in the log", "дубликаты, посторонние совпадения и расхождения; id \u2013 в журнале"), BLOCKED))
             if ac[k]]
    vmax = max(max(vc.values()), max(ac.values()))
    grows = [dict(name=nm(m), sub="", bars=[dict(segs=[(per[m][k], col, hol) for k, col, hol in GAP4], txt=str(tot[m]))])
             for m in order]
    legend = [(dict(bar=True, col=col, hollow=hol), "%s %d" % (label[k], allc[k])) for k, col, hol in GAP4]
    secs = [dict(head=T("GAP ROWS PER MARKET", "ПРОБЕЛЫ ПО РЫНКАМ"), name_w=470, bar_w=610, scale=max(tot.values()), legend=legend, rows=grows, dense=True,
                 note=T("Still open = %s; partly closed includes one CONFIRMED with caveat.", "Ещё открыто = %s; частично закрыто включает одну строку CONFIRMED с оговоркой.") % ", ".join(
                     G.gap_word(k, lang) for k in open_kinds)),
            dict(head=T("VERIFICATION: %s VERDICTS IN %d ROUNDS", "ПРОВЕРКА: %s ВЕРДИКТОВ ЗА %d РАУНДА") % (G.fnum(len(VL), lang, 0), len(rounds)),
                 name_w=470, bar_w=610, scale=vmax, rows=vrows),
            dict(head=T("WHAT HAPPENED TO THE CHECKED ROWS", "ЧТО СТАЛО С ПРОВЕРЕННЫМИ СТРОКАМИ"), name_w=470, bar_w=610, scale=vmax, rows=arows)]
    # the headline counts exactly what the verdict panel draws: every logged verdict (figure and view rows, all rounds)
    take = T("%d of %d gap rows are still open, %d are closed or partly closed and %d contradicted. Of %s logged verdicts (%d rounds), %s were CONFIRMED; %d checked rows were removed.",
             "%d из %d пробелов ещё открыты, %d закрыты полностью или частично, %d опровергнуты. Из %s вердиктов в журнале (%d раунда) %s CONFIRMED; %d проверенных строк исключено.") % (
        allc["open"], len(G.GAP), allc["closed"] + allc["partly"], allc["contra"], G.fnum(len(VL), lang, 0), len(rounds), G.fnum(vc["CONFIRMED"], lang, 0), ac["removed"])
    used = sorted({G.FIG[r["base"]]["retrieved_date"] for r in VL if r["base"] in G.FIG} | {G.VIEW[r["base"]]["retrieved_date"] for r in VL if r["base"] in G.VIEW})
    nr = {"en": {2: "two", 3: "three", 4: "four"}, "ru": {2: "два", 3: "три", 4: "четыре"}}
    cap = {"en": "Source: MARKET_GAPS.csv, rows %s (all %d); MARKET_VERIFICATION_LOG.csv, all %s verdict rows (%s rounds); retrieved %s." % (
               G.idspan(list(G.GAP)), len(G.GAP), G.fnum(len(VL), "en", 0), nr["en"].get(len(rounds), len(rounds)), G.fmt_dates(used, "en")),
           "ru": "Источник: MARKET_GAPS.csv, строки %s (все %d); MARKET_VERIFICATION_LOG.csv, все %s строк вердиктов (%s раунда); получено %s." % (
               G.idspan(list(G.GAP)), len(G.GAP), G.fnum(len(VL), "ru", 0), nr["ru"].get(len(rounds), len(rounds)), G.fmt_dates(used, "ru"))}
    status = T("Status \u2013 register bookkeeping, not market figures: gap rows counted by result; verification verdicts and actions counted as logged.",
               "Статус \u2013 учёт по реестрам, а не рыночные цифры: пробелы сосчитаны по результату; вердикты и действия проверки \u2013 как записаны в журнале.")
    return finish({}, lang, T("What is still unknown, and how figures were checked", "Что неизвестно и как проверялись цифры"),
                  T("Gap rows per market, then the verification verdicts", "Пробелы по рынкам, затем вердикты проверки"),
                  T("GAPS AND CHECKS", "ПРОБЕЛЫ И ПРОВЕРКИ"), take, secs, ctx, cap, status,
                  "; ".join("%s: %s" % (r["name"], r["bars"][0]["txt"]) for r in vrows + arows) + ".")


# ---------------------------------------------------------------------------------------------------
# 5. market-regulatory-gates: the 26 rules grouped by what they decide
GATE_KIND = {"approval": ["R10-037", "R10-038", "R10-039", "R10-041", "R10-018", "R11-029", "R11-030", "R11-031"],
             "who": ["R11-003", "R11-004", "R11-012", "R14-034", "R14-035", "R14-036", "R14-037", "R15-009"],
             "claims": ["R13-003", "R13-005", "R13-013", "R13-014", "R13-015"],
             "scope": ["R10-017", "R10-019", "R13-012", "R15-006", "R15-007"]}


# what each rule requires, in at most 8 words: a plain reading of the row's own quote (MARKET_SOURCE_CACHE.csv),
# EN and RU; numbers are the row's (24 criteria, 5 and 10 articles, 9-12 months, >50 %)
GATE_REQ = {
    "R11-003": ("Over 50% owned by US citizens or residents", "Более 50 % - у граждан или резидентов США"),
    "R11-004": ("A place of business in the US", "Место ведения бизнеса в США"),
    "R11-012": ("May take part, but without EDF funding", "Участие возможно, но без денег EDF"),
    "R13-013": ("No probiotic or prebiotic health claim authorised", "Ни одного разрешённого заявления о пробиотиках"),
    "R13-014": ("\"Probiotic\" on food is a health claim", "«Пробиотик» на этикетке - уже заявление о здоровье"),
    "R13-015": ("No approved health claims for probiotics", "Одобренных заявлений о пробиотиках нет"),
    "R13-003": ("A disease claim makes a supplement a drug", "Заявление о болезни делает добавку лекарством"),
    "R13-012": ("Live organisms against disease: a biological product", "Живые организмы против болезни - биопрепарат"),
    "R13-005": ("Food claims only from nutritive value", "У обычной еды - только эффекты питательной ценности"),
    "R10-017": ("Stimulates plant nutrition, not by its nutrients", "Стимулирует питание растений, не за счёт питательных веществ"),
    "R10-018": ("Notified-body assessment required (no Module A)", "Нужна оценка нотифицированным органом (без модуля A)"),
    "R10-019": ("Out of plant-protection rules since 15 July 2019", "Вне правил о защите растений с 15 июля 2019 г."),
    "R10-037": ("Cultured quail permitted as food, 18 June 2025", "Культивированная перепёлка разрешена 18 июня 2025 г."),
    "R10-038": ("FDA / USDA clearance; three cleared in 2025", "Допуск FDA / USDA; трое допущены в 2025 г."),
    "R10-039": ("EFSA: one application so far, none approved", "EFSA: пока одна заявка, одобрений нет"),
    "R10-041": ("Review takes 9 to 12 months", "Рассмотрение занимает от 9 до 12 месяцев"),
    "R15-009": ("Authorised firms may not deal in NFTs", "Лицензированным фирмам NFT запрещены"),
    "R15-006": ("Unique non-fungible crypto-assets are outside MiCA", "Уникальные невзаимозаменяемые криптоактивы - вне MiCA"),
    "R15-007": ("NFTs in a series may fall under MiCA", "NFT в серии могут подпадать под MiCA"),
    "R14-034": ("Meet 24 quality criteria", "Соответствовать 24 критериям качества"),
    "R14-035": ("New journals judged on those criteria only", "Новые журналы оцениваются только по ним"),
    "R14-036": ("At least 5 research articles a year", "Не менее 5 научных статей в год"),
    "R14-037": ("10 open-access articles before applying", "10 статей в открытом доступе до заявки"),
    "R11-029": ("Class I, no premarket notification", "Класс I, без предрыночного уведомления"),
    "R11-030": ("Minimally manipulated, homologous use only", "Минимальная обработка, только гомологичное применение"),
    "R11-031": ("Otherwise regulated as a drug, device or biologic", "Иначе - как лекарство, изделие или биопрепарат"),
}


def gates(lang):
    T = G.tt(lang)
    ctx = G.Ctx()
    kind_of = {rid: k for k, ids in GATE_KIND.items() for rid in ids}
    if sorted(kind_of) != sorted(G.GATES) or len(kind_of) != sum(len(v) for v in GATE_KIND.values()):
        raise SystemExit("regulatory-gates: every gate row needs exactly one kind")
    if set(GATE_REQ) != set(G.GATES) or any(len(en.split()) > 8 for en, _ in GATE_REQ.values()):
        raise SystemExit("regulatory-gates: every gate row needs a requirement of at most 8 words")
    req = lambda rid: GATE_REQ[rid][0 if lang == "en" else 1]
    rows = [ctx.g(rid) for rid in G.GATES]
    order = [r["market_id"] for r in G.REG]
    heads = {"approval": T("HOW A PRODUCT GETS TO MARKET", "КАК ПРОДУКТ ПОПАДАЕТ НА РЫНОК"),
             "who": T("WHO MAY TAKE PART", "КТО МОЖЕТ УЧАСТВОВАТЬ"),
             "claims": T("WHAT A LABEL MAY CLAIM", "ЧТО МОЖНО ЗАЯВЛЯТЬ НА ЭТИКЕТКЕ"),
             "scope": T("WHAT A RULE COVERS", "НА ЧТО РАСПРОСТРАНЯЕТСЯ ПРАВИЛО")}
    secs = []
    for k in ("approval", "who", "claims", "scope"):
        rs = sorted([r for r in rows if kind_of[r["id"]] == k], key=lambda r: (order.index(r["market_id"]), r["id"]))
        secs.append(dict(head="%s (%d)" % (heads[k], len(rs)), name_w=450, phone_inline=True,
                         cols=[(T("market", "рынок"), 210), (T("authority or text · row", "орган или документ · строка"), 270)],
                         rows=[dict(name=req(r["id"]), sub=T("rule: ", "правило: ") + G.reg_text(r["id"], "metric", lang),
                                    mark=status_mark(r["status"], lang),
                                    cells=[dict(v=G.rname(r["market_id"], lang), col=INK, sub="", small=True),
                                           dict(v="%s · %s" % (G.ent_ru(r["entity"], lang), r["id"]), col=MUTED, sub="", small=True)])
                               for r in rs]))
    cnt = Counter(r["status"] for r in rows)
    n_k = {k: len(v) for k, v in GATE_KIND.items()}
    mk = {r["market_id"] for r in rows}
    take = T("%d rules decide entry in %d markets: %d set how a product gets to market, %d who may take part, %d what a label may claim and %d what a rule covers; %s.",
             "%d правил определяют вход на %d рынков: %d - как продукт попадает на рынок, %d - кто может участвовать, %d - что можно заявлять на этикетке и %d - на что распространяется правило; %s.") % (
        len(rows), len(mk), n_k["approval"], n_k["who"], n_k["claims"], n_k["scope"],
        ", ".join("%d %s" % (cnt[s], s) for s in ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE") if cnt[s]))
    status = G.stat_line("Status - by row status: ", "Статус - по статусу строк: ", [r["id"] for r in rows], lang)
    cap, _ = G.captions(ctx, lang)
    desc_extra = T("Rules: ", "Правила: ") + "; ".join("%s - %s: %s (%s)" % (G.rname(r["market_id"], lang), G.cap1(G.reg_text(r["id"], "metric", lang)), req(r["id"]), r["id"]) for r in rows) + "."
    fig = finish({}, lang, T("Regulatory gates that decide entry", "Регуляторные условия, от которых зависит вход"),
                 T("What each rule requires, grouped by what it decides; rule names as registered", "Что требует каждое правило, по тому, что оно решает; названия правил из реестра"),
                 T("ENTRY GATES", "УСЛОВИЯ ДОПУСКА"), take, secs, ctx, cap, status, desc_extra)
    return fig


# ---------------------------------------------------------------------------------------------------
# 6. market-defense-rd: the per-award caps and euro lines under the log axis (not on it)
def defense_caps(ctx, lang):
    T = G.tt(lang)
    g = ctx.g
    st = lambda rid: status_mark(g(rid)["status"], lang)
    d74, r7 = g("D74"), g("R6-007")
    idper = lambda rid: "%s · %s" % (rid, G.per_short(g(rid)["period"], lang))      # status is the mark, not repeated here
    row = lambda rid, name, v=None, sub=None: dict(name=name, sub=sub or idper(rid), cells=[dict(v=v or G.fmt_row(g(rid), lang), col=INK, sub="")], mark=st(rid))
    rows = [row("R11-001", T("SBIR/STTR Phase I, limit per award", "SBIR/STTR, фаза I: лимит на грант")),
            row("R11-002", T("SBIR/STTR Phase II, limit per award", "SBIR/STTR, фаза II: лимит на грант"),
                sub=idper("R11-002") + T(" · Phase I + II = %s (D74)", " · фаза I + II = %s (D74)") % G.money(d74["value"], d74["unit"], lang)),
            row("R11-011", T("European Defence Fund, 2026 earmark", "Европейский оборонный фонд, резерв 2026")),
            row("R11-009", T("NATO DIANA, contract per selected innovator", "NATO DIANA, контракт на одного инноватора")),
            row("R11-010", T("NATO DIANA, Phase 2, up to", "NATO DIANA, фаза 2, до")),
            row("R6-007", T("NATO DIANA, companies selected", "NATO DIANA, отобрано компаний"),
                T("%s companies", "%s компаний") % G.fnum(r7["value"], lang, 0),
                T("%s · R6-007 · a count, not a budget", "%s · R6-007 · количество, а не бюджет") % G.period(r7["period"], lang).split(" (")[0])]
    return dict(head=T("PER-AWARD LIMITS AND EURO LINES (NOT ON THE AXIS)", "ЛИМИТЫ НА ГРАНТ И СТРОКИ В ЕВРО (НЕ НА ОСИ)"), name_w=470,
                cols=[(T("amount, not converted", "сумма, без пересчёта"), 330)], rows=rows)
