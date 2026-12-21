#!/usr/bin/env python3
"""Phone (portrait, viewBox 480 wide) variants of eleven market figures, EN + RU, SVG + PNG.

    python3 tools/mobile_market_figs_c.py

Figures (stems): market-russian-market, market-scenarios, market-scholarly-publishing, market-segment-outcomes,
market-target-companies-1..3, market-time-series, market-valuation-assumptions, market-wearable-prices,
market-wound-care.  Output: docs/assets/market/<stem>-mobile.<lang>.{svg,png}.

Data, wording, constants and helpers come from tools/gen_market_figures.py (imported; its main() is guarded, so
importing does not regenerate the desktop figures).  The panel-kit figures (russian, scholarly, wound care,
wearables) call the desktop functions themselves with the page width set to 480 and the panels stacked into one
column; time-series is the desktop function with a one-column grid; the rest are drawn here from the same
register reads.  Nothing under docs/assets/market that exists already is touched.
"""
import inspect
import os
import re
import subprocess
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_market_figures as gmf  # noqa: E402
from svgkit import FONT, esc  # noqa: E402
from gen_market_figures import (  # noqa: E402
    ROOT, OUT, INK, MUTED, LINE, PANEL, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, FS_KICKER, FS_BODY, FS_SMALL, FS_MIN,
    Canvas, text, wrap, text_width, tt, term, Ctx, put, lines_put, block_h, glyph, line, rect, banner, footer_lines, foot_h,
    draw_footer, sword, captions, fnum, pct, plain_money, kfmt, fmt_row, reg_text, stat_style, stat_line, der_note,
    status_legend, PAD,
)

MW = 480
NB = "\u00a0"
_UNITS = r"(?:K|M|B|T|k|bn|mn|%|\u0442\u044b\u0441\.|\u043c\u043b\u043d|\u043c\u043b\u0440\u0434|\u0442\u0440\u043b\u043d|\$|\u20ac)"
_DASH = "[\u2013\u2014-]"


def _glue(s):
    """Non-breaking joins: multi-word statuses, number + unit, and a range 'a - b unit' stay on one line."""
    for st in gmf.STATUS_WORD + gmf.RU_GLUE:
        if " " in st:
            s = s.replace(st, st.replace(" ", NB))
    s = re.sub(r"(\d) (" + _UNITS + r")(?![\w])", lambda m: m.group(1) + NB + m.group(2), s)
    s = re.sub(r"(" + _UNITS + r"|\d) (" + _DASH + r") (?=[\$\u20ac]?\d)", lambda m: m.group(1) + NB + m.group(2) + NB, s)
    s = re.sub(r"(\d" + NB + _UNITS + r"|\d) (/|per|\u0432) (" + _UNITS + r")(?![\w])", lambda m: m.group(1) + NB + m.group(2) + NB + m.group(3), s)
    return s


from svgkit import fit as gmf_fit  # noqa: E402


def _m_wrap_plain(s, size, width, bold=False):
    """Greedy word wrap; words joined with NBSP by _glue are never split (the generator's wrap, plus _glue)."""
    s = gmf.loc(s)
    lines, cur = [], ""
    for w in _glue(s).split(" "):
        trial = (cur + " " + w).strip()
        if cur and text_width(trial.replace(NB, " "), size, bold) > width:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    if cur:
        lines.append(cur)
    lines = [ln.replace(NB, " ") for ln in lines]
    for ln in lines:
        gmf_fit(ln, size, width, bold)
    return lines


def m_wrap(s, size, width, bold=False):
    return gmf.sep_wrap(s, size, width, bold, _m_wrap_plain)


wrap = m_wrap
VIOLATIONS = []
X_MIN, X_MAX = 8, 470
_TXT = re.compile(r"<text x='([-\d.]+)' y='[-\d.]+'[^>]*?font-size='(\d+)'[^>]*?text-anchor='(\w+)' font-weight='(\d+)'( letter-spacing='([\d.]+)')?>(.*?)</text>")


def check_text(fragment, where):
    """Build-time self-check: no text may end beyond x = 470 or start before x = 8 (generator's text_width)."""
    import html
    m = _TXT.match(fragment)
    if not m:
        return
    x, size, anc, wt = float(m.group(1)), float(m.group(2)), m.group(3), int(m.group(4))
    sp = float(m.group(6) or 0)
    s = html.unescape(m.group(7))
    w = text_width(s, size, wt >= 600) + sp * len(s)
    x0 = x if anc == "start" else x - w if anc == "end" else x - w / 2
    if x0 < X_MIN - 0.01 or x0 + w > X_MAX + 0.01:
        VIOLATIONS.append("%s: %r spans %.0f..%.0f" % (where, s, x0, x0 + w))


RSVG = gmf.RSVG
SUFFIX = "-mobile"


# ---------------------------------------------------------------------------------------------------
# page frame: header (tag, wrapped title, wrapped subtitle) at 480 width; the body is drawn in the desktop
# coordinates (banner baseline 106) and shifted by dy
class MCanvas(Canvas):
    def __init__(self, w, h, title, desc, dy):
        Canvas.__init__(self, w, h, title, desc)
        self.dy = dy

    def add(self, fragment):
        check_text(fragment, "%s/%s" % (CUR["stem"], CUR["lang"]))
        Canvas.add(self, fragment)

    def start_body(self):
        if self.dy:
            self.o.append("<g transform='translate(0,%s)'>" % self.dy)

    def save(self, rel):
        from svgkit import write as _w
        _w(rel, "\n".join(self.o + (["</g>"] if self.dy else []) + ["</svg>\n"]))


def m_make_canvas(H, title, sub, tag, desc):
    ttl = wrap(title, 22, MW - 48, True)
    sbl = wrap(sub, FS_KICKER - 2, MW - 48)
    y = 32
    parts = [text(24, y, tag, FS_MIN, TEAL, "start", 700, 2, MW - 48)]
    y += 12
    for s in ttl:
        y += 28
        parts.append(text(24, y - 4 + 0, s, 22, INK, "start", 700, 0, MW - 48))
    y += 4
    for s in sbl:
        y += 20
        parts.append(text(24, y, s, FS_KICKER - 2, MUTED, "start", 400, 0, MW - 48))
    banner_y = y + 28
    dy = banner_y - 106
    c = MCanvas(MW, H + dy, title, desc, dy)
    for p in parts:
        c.add(p)
    c.start_body()
    return c


# ---------------------------------------------------------------------------------------------------
# patches for the desktop module while the mobile figures are built
def m_figure_frame(lang, title, sub, tag, take, take_col, rows, ctx, status, desc_extra=""):
    flat = []
    for row in rows:
        for p in row:
            items = []
            for it in p["items"]:
                items.append(dict(it, t="bar") if it["t"] == "hbar" else it)
            flat.append([dict(p, items=items)])
    if CUR["wear"] and status:
        status = status.rstrip() + {"en": " Rows without their own date: " + WEAR_DATE["en"] + ".", "ru": " Строки без своей даты: " + WEAR_DATE["ru"] + "."}[lang]
    return _orig["figure_frame"](lang, title, sub, tag, take, take_col, flat, ctx, status, desc_extra)


def m_pw(wts, k, n_gap=12):
    """The desktop clip width of a fact (so the quoted text is cut exactly as on the desktop figure)."""
    usable = 1200 - 48 - n_gap * (len(wts) - 1)
    return usable * wts[k] / sum(wts) - 2 * PAD


def m_status_legend(c, x, y, sts, lang, box=None):
    cx, yy = x, y
    for st in sts:
        w = 22 + text_width(sword(st, lang), FS_SMALL) + 28
        if cx > x and cx + w > MW - 24:
            cx, yy = x, yy + 22
        shp, col = stat_style(st)
        c.add(glyph(shp, cx + 8, yy - 5, col, 6))
        put(c, cx + 22, yy, sword(st, lang), FS_SMALL, INK, box=300)
        cx += w
    return cx


def leg_extra(sts, lang):
    cx, rows = 0, 0
    for st in sts:
        w = 22 + text_width(sword(st, lang), FS_SMALL) + 28
        if cx > 0 and cx + w > MW - 48:
            cx, rows = 0, rows + 1
        cx += w
    return 22 * rows


_orig = {}
CUR = {"stem": "", "lang": "", "wear": False}
WEAR_DATE = {"en": "page as of 2026-12-08", "ru": "страница на 2026-12-08"}
PANEL_PAD = 14          # space under the last item's returned y (which already ends one line below the last baseline)
SLACK = []              # (stem, lang, title, space under the last item) of every panel drawn by m_draw_panel


def scale_text(items, vmax, lang):
    """'scale: 0-<value of the longest bar>' in the generator's own number format (its value text)."""
    bars = [it for it in items if it["t"] in ("bar", "hbar")]
    if not bars:
        return None
    it = max(bars, key=lambda b: b["val"])
    txt = it["txt"]
    if it.get("kind") == "range":
        m = re.match(r"^(.*?)\s*[-\u2013]\s*(.*)$", txt)
        if m:           # the currency written before the low end ("DKK 49-52 B") belongs to the high end as well
            pre = re.match(r"^\D*", m.group(1)).group(0)
            txt = m.group(2) if m.group(2)[:1].isdigit() is False or pre.strip() == "" else pre + m.group(2)
    return ("scale: 0\u2013%s" if lang == "en" else "\u0448\u043a\u0430\u043b\u0430: 0\u2013%s") % txt


def m_draw_bar(c, x, y, w, it, vmax, bw):
    """Bar item: name and caption, the bar tight under them, its value at the bar's end, and clearly more space
    (about 24 units) after the bar than before it, so the bar visibly belongs to the heading above it."""
    inner = w - 2 * PAD
    x0 = x + PAD
    y = lines_put(c, x0, y + 16, it["label"], inner, FS_SMALL, INK, 700)
    y = lines_put(c, x0, y, it["sub"], inner, FS_MIN, MUTED) - 10     # bar top ~3 units under the caption's descenders
    kind = it.get("kind", "solid")
    if kind == "range":
        xa = x0 + it["lo"] / vmax * bw
        wpx = it["val"] / vmax * bw
        rect(c, xa, y + 4, wpx - (xa - x0), 24, TEAL, 0.22, TEAL, 1.6, 4)
        col = TEAL
    else:
        wpx = max(it["val"] / vmax * bw, 3)
        col = AMBER if kind == "hollow" else TEAL
        if kind == "hollow":
            rect(c, x0, y + 4, wpx, 24, AMBER, 0.14, AMBER, 2, 4, "6 4")
        else:
            rect(c, x0, y + 4, wpx, 24, TEAL, 0.9, TEAL, 1, 4)
    vw = text_width(it["txt"], FS_SMALL, True)
    if x0 + wpx + 10 + vw <= x0 + inner:
        put(c, x0 + wpx + 10, y + 22, it["txt"], FS_SMALL, col, "start", 700, box=vw + 4)
    else:                                                      # long bar: the value sits inside its end
        put(c, x0 + wpx - 8, y + 22, it["txt"], FS_SMALL, gmf.BG0, "end", 700, box=vw + 4)
    y += 28
    if it.get("note"):
        y = lines_put(c, x0, y + 16, it["note"], inner, FS_MIN, TEAL, 700) - 4
    return y + 12        # the panel loop adds 8: 20 under the bar, ~24 to the next heading's cap line


def m_draw_panel(c, x, y, w, h, title, unit, items, vmax, col=LINE):
    inner = w - 2 * PAD
    c.panel(x, y, w, h, None, col)
    ty = gmf.lines_put(c, x + PAD, y + 14 + 18, title, inner, FS_BODY, INK, 700, 22)
    ty = gmf.lines_put(c, x + PAD, ty - 2, unit, inner, FS_MIN, MUTED) + 4
    sc = scale_text(items, vmax, CUR["lang"])
    if sc:
        ty = gmf.lines_put(c, x + PAD, ty - 2, sc, inner, FS_MIN, TEAL, 700) + 4
    bars = [it for it in items if it["t"] == "bar"]
    bw = max(inner - max(text_width(it["txt"], FS_SMALL, True) + 12 for it in bars), 40) if bars else None
    for it in items:
        if it["t"] == "bar":
            ty = m_draw_bar(c, x, ty, w, it, vmax, bw) + 8
        elif it["t"] == "num":      # numeral kept clear of its caption line (about 14 units below, not 8)
            x0 = x + PAD
            yy = lines_put(c, x0, ty + 16, it["label"], inner, FS_SMALL, INK, 700)
            put(c, x0, yy + 22, it["txt"], 28, it.get("col", TEAL), "start", 800, box=inner)
            ty = lines_put(c, x0, yy + 22 + 24, it["sub"], inner, FS_MIN, MUTED) + 8
        else:
            ty = gmf.draw_item(c, x, ty, w, it, vmax, bw) + 8
    SLACK.append((CUR["stem"], CUR["lang"], title, y + h - ty + 8))
    return ty


def m_panel_h(w, title, unit, items):
    probe = Canvas(MW, 10, "p", "p")
    n = len(SLACK)
    ty = m_draw_panel(probe, 0, 0, w, 10, title, unit, items, gmf.vmax_of(items))
    del SLACK[n:]
    return ty + PANEL_PAD


def m_sub_of(r, lang, with_metric=False, limit=None):
    sub = _orig["sub_of"](r, lang, with_metric, limit)
    if CUR["wear"]:
        sub = sub.replace(" · " + WEAR_DATE[lang] + " ·", " ·")
    return sub


def _patch():
    for k in ("W", "wrap", "make_canvas", "figure_frame", "pw", "status_legend", "panel_h", "draw_panel", "sub_of"):
        _orig[k] = getattr(gmf, k)
    gmf.W = MW
    gmf.wrap = m_wrap
    gmf.make_canvas = m_make_canvas
    gmf.figure_frame = m_figure_frame
    gmf.pw = m_pw
    gmf.status_legend = m_status_legend
    gmf.mob_leg_extra = leg_extra
    gmf.panel_h = m_panel_h
    gmf.draw_panel = m_draw_panel
    gmf.sub_of = m_sub_of


def _unpatch():
    for k, v in _orig.items():
        setattr(gmf, k, v)
    for k in ("mob_leg_extra", "mob_fig_series"):
        if hasattr(gmf, k):
            delattr(gmf, k)


def make_series_fn():
    src = inspect.getsource(gmf.fig_series)
    for a, b in (("def fig_series(", "def mob_fig_series("),
                 ("NC, GAPX = 3, 12", "NC, GAPX = 1, 12"),
                 ("CH = 150", "CH = 125"),
                 ("+ CH + 36 for rw in rows]", "+ CH + 48 for rw in rows]"),
                 ("gy1 = y + h - 36 - 19 * len(p[\"il\"])", "gy1 = y + h - 48 - 19 * len(p[\"il\"])"),
                 ("y + h - 12 - 19 * (len(p[\"il\"]) - 1 - j)", "y + h - 24 - 19 * (len(p[\"il\"]) - 1 - j)"),
                 ("cand = [Y(p[\"vs\"][i]) - 12, Y(p[\"vs\"][i]) + 24]", "cand = [Y(p[\"vs\"][i]) - 12, Y(p[\"vs\"][i]) + 24]"),
                 ("                x0_ = xl if anc == \"start\" else xl - wl if anc == \"end\" else xl - wl / 2\n",
                  "                x0_ = xl if anc == \"start\" else xl - wl if anc == \"end\" else xl - wl / 2\n"
                  "                if cut and i < cut and x0_ + wl > xb - 6:   # would run onto the method-break rule: right-align it to the left of the rule\n"
                  "                    anc, xl = \"end\", xb - 6\n"
                  "                    x0_ = xl - wl\n"),
                 ("                    cand.reverse()\n", "                    cand.reverse()\n                cand += [Y(p[\"vs\"][i]) - 34, Y(p[\"vs\"][i]) + 46]\n"),
                 ("or abs(yl - b[2]) > 19 for b in placed):", "or abs(yl - b[2]) > 19 for b in placed) and all(not (x0_ - 6 < XS(j) < x0_ + wl + 6 and abs(Y(p[\"vs\"][j]) - (yl - 5)) < 14) for j in range(n)) and (not cut or not (x0_ - 6 < xb < x0_ + wl + 6)):"),
                 ("y0 = y_leg + 20\n", "y0 = y_leg + 20 + mob_leg_extra([s for s in STATUS_WORD if any(r['status'] == s for p in panels for r in p['rs'])], lang)\n")):
        if a not in src:
            raise SystemExit("series source changed: %r not found" % a)
        src = src.replace(a, b, 1)
    exec(compile(src, "<mob_fig_series>", "exec"), gmf.__dict__)
    return gmf.mob_fig_series


# ---------------------------------------------------------------------------------------------------
# generic helpers for the hand-drawn figures
def card(c, y, fn, col=LINE, gap=12, x=24, w=None, bg=None):
    """Draw fn(canvas, y) -> y_end inside a panel sized by a probe pass; returns the y after the panel."""
    w = w or MW - 48
    probe = Canvas(MW, 10, "p", "p")
    ye = fn(probe, y)
    c.panel(x, y, w, ye - y + 16, None, col)
    fn(c, y)
    return ye + 16 + gap


def run_two_pass(draw, fl_fn):
    """draw(c) -> y_end (body only, desktop coordinates). Returns (canvas-maker args): measures first."""
    probe = Canvas(MW, 10, "p", "p")
    return draw(probe)


# ---------------------------------------------------------------------------------------------------
# market-scenarios
def fig_scen_m(lang):
    T = tt(lang)
    ctx = Ctx()
    rows = []
    for sid in gmf.SC_ROWS:
        d = ctx.g(sid)
        vals = [float(x.replace(",", "")) for x in d["value"].split("…")]
        cur = "€" if "EUR" in d["unit"] else "$"
        aid = sorted(set(re.findall(r"A\d\d", d["formula"])))
        if aid:
            a = ctx.g(aid[0])
            par = a["parameter"] if lang == "en" else gmf.A_PARAM_RU[aid[0]]
            asm = T("Assumption %s: %s, low / base / high = %s.", "Допущение %s: %s, низкое / базовое / высокое = %s.") % (
                aid[0], par, " / ".join(fnum(a[k], lang, 0) for k in ("value_low", "value_base", "value_high")))
        else:
            c07, f52 = ctx.g("C07"), ctx.g("R9-052")
            asm = T("Inputs: repository goal C07, low / high = %s / %s; platform fee R9-052 = %s.",
                    "Входные данные: цель из репозитория C07, низкая / высокая = %s / %s; комиссия платформы R9-052 = %s.") % (
                fnum(c07["value_low"], lang, 0), fnum(c07["value_high"], lang, 0), pct(f52["value"], lang))
        for rid_ in re.findall(gmf.RID, d["formula"]):
            ctx.g(rid_)
        ref = None
        if sid in gmf.SC_REF:
            rid, scope = gmf.SC_REF[sid]
            r = ctx.g(rid)
            ref = (rid, float(r["value_low"]), float(r["value_high"]), scope[0 if lang == "en" else 1])
        rows.append(dict(id=sid, d=d, vals=vals, cur=cur, asm=asm, ref=ref,
                         label=d["label_en" if lang == "en" else "label_ru"], formula=d["formula"], unit=d["unit"],
                         ftxt="%s %s: %s" % (T("Formula", "Формула"), sid, d["formula"])))
    take = T("Illustration only: outputs follow from the assumptions A01–A03 and registered inputs; no revenue is evidenced yet.",
             "Только иллюстрация: результаты следуют из допущений A01–A03 и зарегистрированных входных данных; выручка не подтверждена.")
    cap, _ = captions(ctx, lang)
    status = T("Status - SCENARIO: S01, S02, S03, S08 are computed from assumptions, not observed; C14, C15 are the repository's own model lines.",
               "Статус - SCENARIO: S01, S02, S03, S08 рассчитаны из допущений, а не наблюдаются; C14, C15 - собственные модельные строки репозитория.")
    fl = footer_lines(cap, status, lang)
    cs = lambda r, i: plain_money(r["vals"][i], r["cur"], lang)
    desc = T("SCENARIO, not a fact. Low / base / high outputs: ", "SCENARIO, не факт. Низкий / базовый / высокий результат: ") + "; ".join(
        "%s %s" % (r["id"], " / ".join(cs(r, i) for i in range(len(r["vals"])))) for r in rows) + ". " + T(
        "Repository model lines for comparison: C15 %s to %s, C14 %s to %s per year.",
        "Для сравнения модельные строки репозитория: C15 от %s до %s, C14 от %s до %s в год.") % (
        kfmt(float(gmf.CLM["C15"]["value_low"]), "$", lang), kfmt(float(gmf.CLM["C15"]["value_high"]), "$", lang),
        kfmt(float(gmf.CLM["C14"]["value_low"]), "$", lang), kfmt(float(gmf.CLM["C14"]["value_high"]), "$", lang))
    IW = MW - 48 - 32            # text width inside a card
    X0, X1 = 52, MW - 52

    def row_fn(r):
        def fn(c, y):
            ty = lines_put(c, 40, y + 28, r["label"], IW, FS_SMALL, INK, 700)
            unit = r["unit"] if lang == "en" else gmf.UNIT_RU[r["unit"]]
            ty = lines_put(c, 40, ty, unit, IW, FS_MIN, MUTED)
            ty = lines_put(c, 40, ty + 2, r["asm"], IW, FS_MIN, MUTED)
            top = max([r["vals"][-1]] + ([r["ref"][2]] if r["ref"] else [])) * 1.12
            X = lambda v: X0 + v / top * (X1 - X0)
            cy = ty + 22
            line(c, X0, cy, X1, cy, LINE, 1.5, 0.9)
            line(c, X0, cy - 6, X0, cy + 6, MUTED, 1.5, 0.9)
            line(c, X(r["vals"][0]), cy, X(r["vals"][-1]), cy, AMBER, 4, 0.8)
            names = ([T("low", "низкий"), T("base", "базовый"), T("high", "высокий")] if len(r["vals"]) == 3
                     else [T("low", "низкий"), T("high", "высокий")])
            for i, v in enumerate(r["vals"]):
                base = len(r["vals"]) == 3 and i == 1
                c.add(glyph("diamond" if base else "circle", X(v), cy, AMBER, 7, hollow=not base))
            ly = cy + 34
            for i, v in enumerate(r["vals"]):
                base = len(r["vals"]) == 3 and i == 1
                c.add(glyph("diamond" if base else "circle", 52, ly - 5, AMBER, 6, hollow=not base))
                put(c, 68, ly, "%s %s" % (names[i], plain_money(v, r["cur"], lang)), FS_SMALL, INK, "start", 800, box=IW - 28)
                ly += 24
            ty = ly - 4
            if r["ref"]:
                rid, lo, hi, scope = r["ref"]
                rect(c, X(lo), ty + 4, X(hi) - X(lo), 16, VIOLET, 0.25, VIOLET, 1.6, 8)
                rl = T("repository model %s (%s): %s – %s", "модель репозитория %s (%s): %s – %s") % (
                    rid, scope, kfmt(lo, r["cur"], lang), kfmt(hi, r["cur"], lang))
                ty = lines_put(c, 40, ty + 40, rl, IW, FS_MIN, VIOLET, 700)
            return lines_put(c, 40, ty + 8, r["ftxt"], IW, FS_MIN, MUTED)
        return fn

    def draw(c):
        y = banner(c, 106, take) + 6
        for r in rows:
            y = card(c, y, row_fn(r), AMBER)
        return y
    probe = Canvas(MW, 10, "p", "p")
    ch = draw(probe)
    H = ch + foot_h(fl)
    c = m_make_canvas(H, T("SCENARIO — not a fact: ASRP revenue lines", "SCENARIO — не факт: линии выручки ASRP"),
                      T("Low / base / high; each row has its own linear scale from 0", "Низкий / базовый / высокий; у каждой строки своя шкала от 0"),
                      sword("SCENARIO", lang), desc)
    draw(c)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
# market-target-companies-N
def fig_targets_m(lang, part):
    T = tt(lang)
    ctx = Ctx()
    allrows = gmf.target_rows(ctx, lang)
    parts = gmf.target_split()
    mk = parts[part - 1]
    mine = [(m, [x for x in allrows if x["p"]["market_id"] == m]) for m in mk]
    own = [x for _, rs in mine for x in rs]
    for x in allrows:           # the phone shows every fact whole (no clause cut), in both languages
        x["full"] = gmf.enum_text(gmf.reg_text(x["p"]["id"], "fact", lang), lang)
    n_hl = sum(1 for x in allrows if x["hl"])
    cnt = Counter(x["p"]["status"] for x in allrows)
    n_co = len({x["p"]["player"] for x in allrows})
    take = T("%d register rows on %d companies named in TARGET_MARKETS; %d of the rows show a changed state or a contradicted or unconfirmed claim (highlighted). "
             "Row status: %s.",
             "%d строк реестра о %d компаниях, названных в TARGET_MARKETS; в %d строках - изменившееся состояние либо опровергнутое или неподтверждённое утверждение (выделено). "
             "Статус строк: %s.") % (len(allrows), n_co, n_hl, ", ".join("%s %d" % (sword(k, lang), cnt[k]) for k in ("VERIFIED", "SECONDARY", "UNKNOWN") if k in cnt))
    sub_ctx = gmf.ctx_sub(ctx, own)
    cap, status = captions(sub_ctx, lang)
    status = stat_line("Status - row status of each company in MARKET_PLAYERS.csv: ", "Статус - статус строки каждой компании в MARKET_PLAYERS.csv: ",
                       [x["p"]["id"] for x in own], lang, [T("highlighted = state changed, or gap result CONTRADICTED / UNCONFIRMED", "выделено = состояние изменилось либо результат пробела CONTRADICTED / UNCONFIRMED")])
    fl = footer_lines(cap, status, lang)
    N = len(parts)
    desc = T("Companies named in TARGET_MARKETS, part %d of %d: ", "Компании, названные в TARGET_MARKETS, часть %d из %d: ") % (part, N) + "; ".join(
        "%s (%s)%s" % (x["p"]["player"], sword(x["p"]["status"], lang), (" - " + x["tag"]) if x["tag"] else "") for x in own) + ". " + take
    TW = MW - 40 - 20           # text width inside a company card (x 36 .. MW-24)

    def one(c, y, x, k):
        yy = y + 14
        for ln in wrap(x["p"]["player"], FS_SMALL, TW, True):
            put(c, 36, yy + 2, ln, FS_SMALL, TEAL if x["hl"] else INK, "start", 700, box=TW)
            yy += 21
        shp, col = stat_style(x["p"]["status"])
        c.add(glyph(shp, 43, yy + 1, col, 6))
        sw_ = sword(x["p"]["status"], lang)
        text("0", 0, "%s · %s" % (sw_, x["p"]["id"]), FS_MIN, INK, "start", 700, 0, TW)      # fit check only
        c.add("<text x='58' y='%s' font-family=\"%s\" font-size='%s' fill='%s' font-weight='700'>%s"
              "<tspan dx='6' fill='%s' font-weight='400'>· %s</tspan></text>" % (yy + 6, FONT, FS_MIN, col, esc(sw_), MUTED, esc(x["p"]["id"])))
        yy += 24
        if x["tag"]:
            tag = x["tag"]
            if " · " in tag:            # "RESULT · GAP-ID": name it as the gap line, not a second status
                res_, gid_ = tag.split(" · ", 1)
                tag = T("gap %s: %s", "пробел %s: %s") % (gid_, gmf.gap_word(res_, lang))
            for ln in wrap(tag, FS_MIN, TW, True):
                put(c, 36, yy + 4, ln, FS_MIN, TEAL, "start", 700, box=TW)
                yy += 20
        for ln in wrap(x["full"], FS_MIN, TW):
            put(c, 36, yy + 4, ln, FS_MIN, INK, "start", 400, box=TW)
            yy += 20
        return yy + 12

    def draw(c):
        y = banner(c, 106, take) + 6
        for m, rs in mine:
            y = lines_put(c, 24, y + 22, "%s (%d)" % (gmf.rname(m, lang), len(rs)), MW - 48, FS_KICKER, TEAL, 800, 22) + 2
            for k, x in enumerate(rs):
                probe = Canvas(MW, 10, "p", "p")
                ye = one(probe, y, x, k)
                h = ye - y
                if x["hl"]:
                    rect(c, 20, y - 4, MW - 40, h, TEAL, 0.11, TEAL, 1.2, 4)
                    rect(c, 20, y - 4, 5, h, TEAL, 1, "none", 1, 2)
                else:
                    rect(c, 20, y - 4, MW - 40, h, INK, 0.035 if k % 2 == 0 else 0.0, rx=4)
                one(c, y, x, k)
                y = ye + 2
            y += 8
        return y
    probe = Canvas(MW, 10, "p", "p")
    ch = draw(probe)
    H = ch + foot_h(fl)
    c = m_make_canvas(H, T("Target companies: current state (%d of %d)", "Целевые компании: текущее состояние (%d из %d)") % (part, N),
                      T("Register fact per company; highlighted = changed or contradicted", "Факт реестра по компании; выделено = изменилось или опровергнуто"),
                      T("TARGET COMPANIES", "ЦЕЛЕВЫЕ КОМПАНИИ"), desc)
    draw(c)
    draw_footer(c, ch, fl)
    return c, sub_ctx, cap


# ---------------------------------------------------------------------------------------------------
# market-segment-outcomes
def fig_segments_m(lang):
    T = tt(lang)
    ctx = Ctx()
    en = gmf.page_sections("PRODUCT_SEGMENTS", "en")
    ru = gmf.page_sections("PRODUCT_SEGMENTS", lang) if lang == "ru" else en
    if [s[0] for s in en] != [s[0] for s in ru]:
        raise SystemExit("PRODUCT_SEGMENTS: EN and RU headings differ")
    rows = []
    for (num, _, body), (_, title, _) in zip(en, ru):
        ids = gmf.cited_ids(ctx, body)
        pl = sorted((i for i in ids if i in gmf.PLY), key=lambda i: (gmf.OUTCOME_ORDER.index(gmf.PLY[i]["outcome"]), i))
        gp = sorted((i for i in ids if i in gmf.GAP), key=lambda i: ([c for c, _ in gmf.GAP_CLASSES].index(gmf.gap_class(gmf.GAP[i]["result"])), i))
        rows.append(dict(num=num.rstrip("."), name=title, pl=pl, gp=gp))
    allp = [i for r in rows for i in r["pl"]]
    allg = [i for r in rows for i in r["gp"]]
    oc, gc = Counter(gmf.PLY[i]["outcome"] for i in allp), Counter(gmf.gap_class(gmf.GAP[i]["result"]) for i in allg)
    none_p = sum(1 for r in rows if not r["pl"])
    known = len(allp) - oc["unknown"]
    take = T("%d segments: %d player rows are cited, %d with a known outcome and %d unknown; %d segments cite no player row. The page also cites %d gap rows, %d of them UNKNOWN. Rows, not companies; the cited rows are not a sample of any segment.",
             "%d сегментов: процитировано %d строк игроков, у %d исход известен, у %d неизвестен; в %d сегментах нет ни одной строки игрока. Страница цитирует и %d строк пробелов, из них %d - UNKNOWN. Строки, а не компании; процитированные строки - не выборка сегмента.") % (
        len(rows), len(allp), known, oc["unknown"], none_p, len(allg), gc["UNKNOWN"])
    # phone cue besides the colour: a mark shape per outcome / gap class (unknown = hollow in both)
    O_SHAPE = {"acquired": "diamond", "acquisition_agreed": "diamond"}
    G_SHAPE = {"CONTRADICTED": "diamond", "UNCONFIRMED": "triangle", "SECONDARY only": "tri_down", "NOT DISCLOSED": "square"}
    legA = [(gmf.OUT_COL[o], o in gmf.OUT_HOLLOW, O_SHAPE.get(o, "square"), "%s: %d" % (gmf.term(o, lang), oc[o])) for o in gmf.OUTCOME_ORDER if oc[o]]
    legB = [(col, k in gmf.GAP_HOLLOW, G_SHAPE.get(k, "circle"), "%s: %d" % (gmf.gap_word(k, lang), gc[k])) for k, col in gmf.GAP_CLASSES if gc[k]]

    def m_legend(c, x, y, items, width, adv=24):
        cx = x
        for col, hollow, shp, lab in items:
            w = 20 + text_width(lab, FS_SMALL) + 26
            if cx > x and cx + w > x + width:
                cx = x
                y += adv
            c.add(glyph(shp, cx + 6, y - 5, col, 4 if shp == "diamond" else 5, hollow))
            put(c, cx + 20, y, lab, FS_SMALL, INK, box=width)
            cx += w
        return y + adv
    cap = gmf.cap4(ctx, lang, "player rows and gap rows cited in each section of PRODUCT_SEGMENTS.md, by recorded outcome and by gap result",
                   "строки игроков и пробелов, процитированные в каждом разделе PRODUCT_SEGMENTS.md, по записанному исходу и по результату пробела",
                   lambda i: i in gmf.PLY or i in gmf.GAP)
    fl = footer_lines(cap, gmf.status_counts(ctx, lang, lambda i: i in gmf.PLY), lang)
    desc = T("Per product segment: player rows cited by recorded outcome, and gap rows cited by result. ", "По сегментам продуктов: процитированные строки игроков по исходу и строки пробелов по результату. ") + "; ".join(
        "%s: %d player rows, %d gap rows" % (r["name"], len(r["pl"]), len(r["gp"])) if lang == "en" else
        "%s: строк игроков %d, строк пробелов %d" % (r["name"], len(r["pl"]), len(r["gp"])) for r in rows) + ". " + take
    IW = MW - 48 - 32
    PITCH = 15
    PER = int(IW // PITCH)

    def seg(c, y, k, r):
        nm = wrap("%s. %s" % (r["num"], gmf.cut_name(r["name"], FS_MIN, 10 ** 4)), FS_SMALL, IW, True)
        ty = y + 26
        for ln in nm:
            put(c, 40, ty, ln, FS_SMALL, INK, "start", 700, box=IW)
            ty += 21
        # players
        put(c, 40, ty + 4, T("players", "игроки") + ": ", FS_MIN, MUTED, box=100)
        put(c, 40 + text_width(T("players", "игроки") + ": ", FS_MIN) + 4, ty + 4, str(len(r["pl"])), FS_SMALL, INK if r["pl"] else MUTED, "start", 700, box=60)
        ty += 14
        if not r["pl"]:
            put(c, 40, ty + 10, T("no player row cited", "строк игроков не процитировано"), FS_MIN, MUTED, box=IW)
            ty += 22
        for j, i in enumerate(r["pl"]):
            o = gmf.PLY[i]["outcome"]
            xx, yy = 40 + (j % PER) * PITCH, ty + 8 + (j // PER) * 18
            c.add(glyph(O_SHAPE.get(o, "square"), xx + 5, yy - 1, gmf.OUT_COL[o], 4 if o in O_SHAPE else 5, o in gmf.OUT_HOLLOW))
        if r["pl"]:
            ty += 8 + ((len(r["pl"]) - 1) // PER) * 18 + 18
        put(c, 40, ty + 14, T("gaps", "пробелы") + ": ", FS_MIN, MUTED, box=100)
        put(c, 40 + text_width(T("gaps", "пробелы") + ": ", FS_MIN) + 4, ty + 14, str(len(r["gp"])), FS_SMALL, INK if r["gp"] else MUTED, "start", 700, box=60)
        ty += 22
        for j, i in enumerate(r["gp"]):
            gk = gmf.gap_class(gmf.GAP[i]["result"])
            col = dict(gmf.GAP_CLASSES)[gk]
            c.add(glyph(G_SHAPE.get(gk, "circle"), 45 + (j % PER) * PITCH, ty + 8 + (j // PER) * 18 - 3, col, 4 if gk == "CONTRADICTED" else 5, gk in gmf.GAP_HOLLOW))
        if r["gp"]:
            ty += 8 + ((len(r["gp"]) - 1) // PER) * 18 + 14
        return ty + 4

    def draw(c):
        y = banner(c, 106, take) + 6
        y = lines_put(c, 24, y + 14, T("Player rows by outcome (colour and shape; hollow = unknown)", "Строки игроков по исходу (цвет и форма; пустой = unknown)"), MW - 48, FS_MIN, MUTED, 700) - 2
        y = m_legend(c, 24, y + 14, legA, MW - 48)
        y = lines_put(c, 24, y + 6, T("Gap rows by result (colour and shape; hollow = UNKNOWN)", "Строки пробелов по результату (цвет и форма; пустой = UNKNOWN)"), MW - 48, FS_MIN, MUTED, 700) - 2
        y = m_legend(c, 24, y + 14, legB, MW - 48)
        y = lines_put(c, 24, y + 6, T("one mark per player row or gap row", "один знак = строка игрока или строка пробела"), MW - 48, FS_MIN, MUTED) + 6
        for k, r in enumerate(rows):
            y = card(c, y, (lambda k, r: lambda cc, yy: seg(cc, yy, k, r))(k, r), LINE, 8)
        return y
    probe = Canvas(MW, 10, "p", "p")
    ch = draw(probe)
    H = ch + foot_h(fl)
    c = m_make_canvas(H, T("Product segments: recorded outcomes and open gaps", "Сегменты: исходы игроков и пробелы"),
                      T("One mark per register row the page cites in each segment", "Один знак на строку реестра, процитированную в сегменте"),
                      T("SEGMENTS", "СЕГМЕНТЫ"), desc)
    draw(c)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
# market-valuation-assumptions
def fig_valuation_m(lang):
    T = tt(lang)
    ctx = Ctx()
    md = gmf.md
    en = gmf.page_sections("VALUATION_RECONCILIATION", "en", "###", r"6\.\d")
    ru = gmf.page_sections("VALUATION_RECONCILIATION", lang, "###", r"6\.\d") if lang == "ru" else en
    if [s[0] for s in en] != [s[0] for s in ru]:
        raise SystemExit("VALUATION_RECONCILIATION: EN and RU section 6 headings differ")
    vw_en = gmf.verdict_words("VALUATION_RECONCILIATION", "en", "Verdict words")
    vw = gmf.verdict_words("VALUATION_RECONCILIATION", lang, "Verdict words" if lang == "en" else "Слова вердикта")
    by_len = sorted(range(len(vw_en)), key=lambda k: -len(vw_en[k]))
    groups = []
    for (num, _, body), (_, title, _) in zip(en, ru):
        paras = [m for m in re.finditer(r"^\*\*(.+?)\*\*(.*)$", body, re.M) if "VAL:" in m.group(1)]
        if not paras:
            raise SystemExit("VALUATION_RECONCILIATION %s: no assumption paragraphs found" % num)
        cnt, opn = Counter(), Counter()
        for m in paras:
            ids = [i for i in gmf.cited_ids(ctx, m.group(0)) if i in gmf.CLM]
            res = {gmf.CLM[i]["check_result"] for i in ids}
            bad = res - set(md.CHECK_RESULTS)
            if bad:
                raise SystemExit("unknown check_result %s" % bad)
            cnt[gmf.NOCLAIM if not res else gmf.MIXED if len(res) > 1 else next(iter(res))] += 1
            lead = m.group(2).strip().lower()
            hit = next((k for k in by_len if lead.startswith(vw_en[k].lower())), None)
            opn[gmf.OTHER_OPEN if hit is None else hit] += 1
        groups.append(dict(num=num, name=title, n=len(paras), cnt=cnt, opn=opn))
    tot, otot = Counter(), Counter()
    for g_ in groups:
        tot.update(g_["cnt"])
        otot.update(g_["opn"])
    n_all = sum(g_["n"] for g_ in groups)
    order = list(md.CHECK_RESULTS) + [gmf.MIXED, gmf.NOCLAIM]
    col = dict(gmf.CHECK_COL, **{gmf.MIXED: TEAL, gmf.NOCLAIM: gmf.OTHER_COL})
    word = lambda k: {gmf.MIXED: T("more than one result", "несколько результатов"), gmf.NOCLAIM: T("no repository-claim row", "нет строки заявления репозитория")}.get(k, term(k, lang))
    oorder = list(range(len(vw))) + [gmf.OTHER_OPEN]
    ocol = lambda k: MUTED if k == gmf.OTHER_OPEN else gmf.VERDICT_COL[k]
    oword = lambda k: T("opens otherwise", "иное начало") if k == gmf.OTHER_OPEN else vw[k]
    legA = [(col[k], False, "%s: %d" % (word(k), tot[k])) for k in order]
    legB = [(ocol(k), k == gmf.OTHER_OPEN, "%s: %d" % (oword(k), otot[k])) for k in oorder]
    take = T("%d assumption paragraphs in %d groups. By check_result of the repository-claim rows they cite: %s; %d cite none. By the verdict word the paragraph opens with: %s. Opening words and check_result are two readings, and neither rates the valuation as a whole.",
             "%d абзацев о допущениях в %d группах. По check_result цитируемых строк заявлений: %s; %d не цитируют ни одной. По слову вердикта в начале абзаца: %s. Начальное слово и check_result - два разных прочтения; ни одно не выносит вердикт по оценке стоимости в целом.") % (
        n_all, len(groups), ", ".join("%s %d" % (word(k), tot[k]) for k in order if tot[k] and k != gmf.NOCLAIM), tot[gmf.NOCLAIM],
        ", ".join("%s %d" % (oword(k), otot[k]) for k in oorder if otot[k]))
    cap = gmf.cap4(ctx, lang, "assumption paragraphs of section 6 of VALUATION_RECONCILIATION.md (paragraphs that name a VAL line), classed by the check_result of the repository-claim rows they cite and by the verdict word they open with",
                   "абзацы о допущениях раздела 6 VALUATION_RECONCILIATION.md (абзацы, называющие строку VAL), по check_result цитируемых ими строк заявлений репозитория и по слову вердикта в начале",
                   lambda i: i in gmf.CLM)
    cap = {k: v.replace("(ids ", "(claim rows ").replace("(id ", "(строки заявлений ") for k, v in cap.items()}
    st = ("Status - the registers' check_result words and the page's verdict words are shown as written; neither is a valuation."
          if lang == "en" else "Статус - слова check_result реестра и слова вердикта страницы даны как написаны; ни те, ни другие не являются оценкой стоимости.")
    fl = footer_lines(cap, st, lang)
    desc = T("Assumption paragraphs by group, by claim-check result and by opening verdict word. ", "Абзацы о допущениях по группам, по результату проверки заявлений и по начальному слову вердикта. ") + "; ".join(
        "%s: %d (%s; %s)" % (g_["name"], g_["n"], ", ".join("%s %d" % (word(k), g_["cnt"][k]) for k in order if g_["cnt"][k]),
                              ", ".join("%s %d" % (oword(k), g_["opn"][k]) for k in oorder if g_["opn"][k])) for g_ in groups) + ". " + take
    IW = MW - 48 - 32
    mx = max(g_["n"] for g_ in groups)
    allrow = dict(num="", name=T("All of section 6", "Весь раздел 6"), n=n_all, cnt=tot, opn=otot)

    def grp(c, y, g_, last):
        lab = ("%s %s" % (g_["num"], g_["name"])).strip()
        ty = y + 26
        for ln in wrap(lab, FS_SMALL, IW, True):
            put(c, 40, ty, ln, FS_SMALL, INK, "start", 700 if last else 400, box=IW)
            ty += 21
        put(c, 40, ty + 2, "%s: %d" % (T("paragraphs", "абзацев"), g_["n"]), FS_MIN, INK, "start", 700, box=IW)
        ty += 14
        sc = IW / (n_all if last else mx)
        for keys, cnts, cf, hol in ((order, g_["cnt"], lambda q: col[q], False), (oorder, g_["opn"], ocol, True)):
            x = 40
            for key in keys:
                n_ = cnts[key]
                if not n_:
                    continue
                w_ = n_ * sc
                bar_hollow = hol and key == gmf.OTHER_OPEN
                rect(c, x, ty, w_, 26, cf(key), 0.0 if bar_hollow else 0.9, cf(key) if hol else "none", 1.4, 2)
                if w_ >= 22:
                    put(c, x + w_ / 2, ty + 19, str(n_), FS_SMALL, INK if bar_hollow else gmf.BG_LINE, "middle", 800, box=max(w_, 22))
                x += w_
            ty += 32
        return ty

    def draw(c):
        y = banner(c, 106, take) + 6
        y = lines_put(c, 24, y + 14, T("Bar 1 - check_result of the claim rows cited", "Столбик 1 - check_result цитируемых строк заявлений"), MW - 48, FS_MIN, MUTED, 700) - 2
        y = gmf.legend_block(c, 24, y + 14, legA, MW - 48)
        y = lines_put(c, 24, y + 6, T("Bar 2 - verdict word the paragraph opens with (page vocabulary)", "Столбик 2 - слово вердикта в начале абзаца (словарь страницы)"), MW - 48, FS_MIN, MUTED, 700) - 2
        y = gmf.legend_block(c, 24, y + 14, legB, MW - 48)
        y = lines_put(c, 24, y + 6, T("group (page heading); paragraphs: bar 1 above, bar 2 below", "группа (заголовок страницы); абзацы: сверху столбик 1, снизу столбик 2"), MW - 48, FS_MIN, MUTED) + 6
        for k, g_ in enumerate(groups + [allrow]):
            y = card(c, y, (lambda g_, last: lambda cc, yy: grp(cc, yy, g_, last))(g_, k == len(groups)), LINE, 8)
        return y
    probe = Canvas(MW, 10, "p", "p")
    ch = draw(probe)
    H = ch + foot_h(fl)
    c = m_make_canvas(H, T("Valuation assumptions: check result and verdict word", "Допущения оценки: проверка и слово вердикта"),
                      T("Assumption paragraphs of section 6, two readings of each", "Абзацы о допущениях раздела 6, два прочтения каждого"),
                      T("ASSUMPTIONS", "ДОПУЩЕНИЯ"), desc)
    draw(c)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
def figures():
    nt = len(gmf.target_split())
    out = [("market-russian-market", gmf.fig_russian), ("market-scenarios", fig_scen_m),
           ("market-scholarly-publishing", gmf.fig_scholarly), ("market-segment-outcomes", fig_segments_m)]
    out += [("market-target-companies-%d" % k, (lambda k: lambda lang: fig_targets_m(lang, k))(k)) for k in range(1, nt + 1)]
    out += [("market-time-series", None), ("market-valuation-assumptions", fig_valuation_m),
            ("market-wearable-prices", gmf.fig_wearables), ("market-wound-care", gmf.fig_wound)]
    return out


def build():
    written = []
    _patch()
    try:
        series = make_series_fn()
        for stem, fn in figures():
            fn = fn or series
            for lang in gmf.LANGS:
                CUR.update(stem=stem, lang=lang, wear=stem == "market-wearable-prices")
                c, ctx, cap = fn(lang)
                rel = "%s/%s%s.%s.svg" % (OUT, stem, SUFFIX, lang)
                c.save(rel)
                written.append(rel)
    finally:
        _unpatch()
    if VIOLATIONS:
        raise SystemExit("SELF-CHECK FAILED: text outside x %d..%d:\n  %s" % (X_MIN, X_MAX, "\n  ".join(VIOLATIONS)))
    print("self-check: no text outside x %d..%d in %d figures" % (X_MIN, X_MAX, len(written)))
    tool = RSVG if os.path.exists(RSVG) else None
    if tool is None:
        import shutil
        tool = shutil.which("rsvg-convert")
    if not tool:
        print("rsvg-convert not found: SVG files written, PNG twins NOT rendered", file=sys.stderr)
        return written
    import xml.dom.minidom
    pngs = []
    for rel in written:
        src = os.path.join(ROOT, rel)
        xml.dom.minidom.parse(src)
        dst = src[:-4] + ".png"
        r = subprocess.run([tool, "-w", "960", "-o", dst, src], capture_output=True, text=True)
        if r.returncode:
            print("rsvg-convert failed for", rel, r.stderr.strip(), file=sys.stderr)
        else:
            pngs.append(os.path.relpath(dst, ROOT))
    return written + pngs


if __name__ == "__main__":
    res = build()
    print("wrote %d files" % len(res))
    if gmf.RU_FALLBACK:
        print("RU texts missing, English shown: %d" % len(gmf.RU_FALLBACK))
    sys.exit(0)
