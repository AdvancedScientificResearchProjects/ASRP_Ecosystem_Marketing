#!/usr/bin/env python3
"""Phone (portrait, 480-unit wide) variants of eleven market figures, EN + RU, SVG + PNG twins.

    python3 tools/mobile_market_figs_a.py

Figures (stems): market-adjacent-demand, market-anchor-figures, market-claim-check-results, market-claim-checks,
market-cocoa-price, market-company-outcomes, market-cultured-meat, market-deals, market-defense-rd,
market-direction-balance, market-estimate-spread  ->  docs/assets/market/<stem>-mobile.<lang>.svg|png

Rules: the data, wording, formatting and status marks come from tools/gen_market_figures.py (imported, its
`main` is guarded, so importing does not redraw the desktop figures); only the layout is new: one column,
viewBox 0 0 480 H, running text 15 units, smallest text 13 units, long labels wrap. Desktop assets and
figures_manifest.json are not touched.
"""
import math
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_market_figures as gm  # noqa: E402
from gen_market_figures import (  # noqa: E402
    Ctx, tt, term, fnum, money, money_range, pct, times, idspan, sword, period, mon, nice_step, delta_word, der_note,
    stat_line, captions, cap4, status_counts, fmt_row, cap1, reg_text, bar_item, num_item, fact_item, sub_of, pw,
    vmax_of, neg_money, metric_period, ent_ru, stat_style, glyph, lower_name, short_pub, per_short, approx,
    repo_status, page_sections, cited_ids, STATUS_WORD, STATUS_RU, STATUS_EN, CHECK_COL, BASIS_WORDS, RED, BG_LINE,
    SPREAD_RULE, PAIRS, PAIR_NAME, TO_B, DEALS, DEALS_OTHER_CUR, TO_USD_M, DEMAND, deal_money, deal_metric, c17_txt,
    FIG, DER, CLM, REG, GAP, PLY, FIG_ID, RID, NB, LANGS, OUT, RSVG, md,
)
from svgkit import (  # noqa: E402
    ROOT, INK, MUTED, LINE, PANEL, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, FONT, text_width, esc, svg_open, BLOCKED, PLANNED,
)

MW, MX = 480, 16
CW = MW - 2 * MX            # 448
PX, PW = MX + 12, CW - 24   # content inside a panel
S_TITLE, S_BODY, S_SMALL, S_MIN = 22, 16, 15, 15   # typography 03: phone body 16, floor 15 (12.2 px at 390)
FRAME_L, FRAME_R = 8, 470   # build-time frame check: no text may start before 8 or end beyond 470
SAFE = 1.0                  # svgkit.text_width already measures max(Arial, DejaVu) + 1 %


def tw(s, size, bold=False):
    return text_width(s, size, bold) * SAFE


NB_ = "\u00a0"
_UNIT = re.compile(r"(?<=\d) (?=(?:K|M|B|тыс\.|млн|млрд|трлн)(?![\w]))")
_STAT = re.compile("|".join(re.escape(x) for x in sorted(STATUS_WORD + gm.RU_GLUE, key=len, reverse=True) if " " in x or "-" in x))


_CNT = re.compile(r"(?<=\d) (?=(?:%s)(?![\w-]))" % "|".join(re.escape(x) for x in sorted(STATUS_WORD, key=len, reverse=True)))


def _glue(s):
    """No break inside a status token (THIRD-PARTY ESTIMATE), none between a count and its status word, and none
    between a value and its K / M / B unit."""
    s = _STAT.sub(lambda mo: mo.group(0).replace(" ", NB_), s)
    s = _CNT.sub(NB_, s)
    return _UNIT.sub(NB_, s)


def mwrap(s, size, width, bold=False):
    """Greedy word wrap to `width` units; a word wider than the line is split by characters (never cut off).
    Status tokens and value+unit pairs are unbreakable (glued with a no-break space while measuring)."""
    s = gm.loc(s)
    lines, cur = [], ""
    W = lambda t: tw(t.replace(NB_, " "), size, bold)
    for w in _glue(s).split(" "):
        trial = (cur + " " + w) if cur else w
        if cur and W(trial) > width:
            lines.append(cur)
            cur = w
        else:
            cur = trial
        while W(cur) > width and len(cur) > 1:
            k = len(cur)
            while k > 1 and W(cur[:k]) > width:
                k -= 1
            lines.append(cur[:k])
            cur = cur[k:]
    if cur:
        lines.append(cur)
    return [ln.replace(NB_, " ") for ln in lines]


def adv_of(size):
    return int(round(size * 1.36))


class M:
    """One mobile figure under construction: a list of SVG fragments and a running y (top of the next line)."""

    def __init__(self):
        self.o = []
        self.y = 0.0

    def text(self, x, y, s, size=S_BODY, fill=INK, anchor="start", weight=400, spacing=0):
        s = gm.loc(s)
        if size < S_MIN:
            raise SystemExit("font below %d: %r" % (S_MIN, s))
        width = tw(s, size, weight >= 600) + spacing * len(s)
        x0, x1 = {"start": (x, x + width), "end": (x - width, x), "middle": (x - width / 2, x + width / 2)}[anchor]
        if x1 > FRAME_R or x0 < FRAME_L:
            raise SystemExit("TEXT OUTSIDE THE FRAME (%.0f..%.0f, allowed %d..%d): %r" % (x0, x1, FRAME_L, FRAME_R, s))
        ls = " letter-spacing='%s'" % spacing if spacing else ""
        self.o.append("<text x='%.1f' y='%.1f' font-family=\"%s\" font-size='%s' fill='%s' text-anchor='%s' "
                      "font-weight='%s'%s>%s</text>" % (x, y, FONT, size, fill, anchor, weight, ls, esc(s)))

    def para(self, s, size=S_BODY, fill=MUTED, weight=400, x=MX, w=CW, adv=None, gap=0):
        adv = adv or adv_of(size)
        for ln in mwrap(s, size, w, weight >= 600):
            self.text(x, self.y + size, ln, size, fill, "start", weight)
            self.y += adv
        self.y += gap

    def add(self, frag):
        self.o.append(frag)

    def rect(self, x, y, w, h, fill, op=1.0, stroke="none", sw=1.6, rx=3, dash=None):
        d = " stroke-dasharray='%s'" % dash if dash else ""
        self.o.append("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='%s' fill='%s' fill-opacity='%s' "
                      "stroke='%s' stroke-width='%s'%s/>" % (x, y, max(w, 0), h, rx, fill, op, stroke, sw, d))

    def line(self, x1, y1, x2, y2, col=LINE, w=1, op=0.6, dash=None):
        d = " stroke-dasharray='%s'" % dash if dash else ""
        self.o.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='%s' stroke-opacity='%s'%s/>"
                      % (x1, y1, x2, y2, col, w, op, d))

    def hline(self, gap=10):
        self.y += gap
        self.line(MX, self.y, MW - MX, self.y, LINE, 1, 0.9)
        self.y += gap

    # --- panels ---------------------------------------------------------------------------------
    def panel_open(self, col=LINE):
        tok = (len(self.o), self.y, col)
        self.o.append("")
        self.y += 14
        return tok

    def panel_close(self, tok):
        idx, y0, col = tok
        self.y += 6
        self.o[idx] = ("<rect x='%s' y='%.1f' width='%s' height='%.1f' rx='14' fill='%s' fill-opacity='1' stroke='%s'/>"
                       % (MX, y0, CW, self.y - y0, PANEL, col))
        self.y += 12

    def banded(self, tok_y0, y1):
        self.rect(MX + 4, tok_y0, CW - 8, y1 - tok_y0, INK, 0.035, rx=4)

    # --- frame ----------------------------------------------------------------------------------
    def header(self, tag, title, sub, take, take_col=INK):
        self.y = 18
        self.text(MX, self.y + 15, tag, S_MIN, TEAL, "start", 700, 1.2)
        self.y += 26
        self.para(title, S_TITLE, INK, 700, adv=28, gap=4)
        self.para(sub, S_SMALL, MUTED, 400, gap=4)
        self.y += 4
        self.para(take, S_BODY, take_col, 700, gap=6)
        self.y += 6

    def footer(self, cap, status):
        """One short muted source line in the picture; the full caption and the status line go to <desc>."""
        self.line(MX, self.y, MW - MX, self.y, LINE, 1, 0.9)
        self.y += 10
        lang = "ru" if cap.startswith("Источник") else "en"
        self.para(gm.short_source(cap, lang, CW, S_MIN), S_MIN, MUTED, 400, adv=18, gap=4)
        self.desc_tail = "%s %s" % (cap, status)
        self.y += 10

    def save(self, stem, lang, title, desc):
        H = int(math.ceil(self.y))
        body = "\n".join(self.o)
        if getattr(self, "desc_tail", None):
            desc = "%s %s" % (desc, self.desc_tail)
        svg = (svg_open(MW, H, title, desc) + body + "\n</svg>\n")
        rel = "%s/%s-mobile.%s.svg" % (OUT, stem, lang)
        p = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(svg)
        return rel


def legend_rows(m, items, x=MX, w=CW, size=S_SMALL):
    """items: [(draw(cx, cy) -> svg string, label)]; one per line (a phone has no room for rows of legends)."""
    for drw, lab in items:
        lines = mwrap(lab, size, w - 28)
        m.add(drw(x + 8, m.y + size - 4))
        for ln in lines:
            m.text(x + 26, m.y + size, ln, size, INK)
            m.y += adv_of(size)
    return


# ---------------------------------------------------------------------------------------------------
# the panel kit on a phone: bar / num / fact / note items, each panel with its own scale
def draw_item(m, it, vmax, bw):
    t = it["t"]
    x, w = PX, PW
    if t == "bar":
        m.para(it["label"], S_BODY, INK, 700, x, w)
        m.para(it["sub"], S_MIN, MUTED, 400, x, w, adv=18)
        kind = it.get("kind", "solid")
        wpx = max(it["val"] / vmax * bw, 3)
        y = m.y + 2
        if kind == "hollow":
            m.rect(x, y, wpx, 22, AMBER, 0.14, AMBER, 2, 4, "6 4")
            col = AMBER
        else:
            m.rect(x, y, wpx, 22, TEAL, 0.9, TEAL, 1, 4)
            col = TEAL
        m.text(x + wpx + 8, y + 17, it["txt"], S_BODY, col, "start", 700)
        m.y += 30
        if it.get("note"):
            m.para(it["note"], S_SMALL, TEAL, 700, x, w, gap=2)
    elif t == "num":
        m.para(it["label"], S_BODY, INK, 700, x, w)
        big = 28
        while tw(it["txt"], big, True) > w and big > 18:
            big -= 2
        m.text(x, m.y + big, it["txt"], big, it.get("col", TEAL), "start", 800)
        m.y += big + 14
        m.para(it["sub"], S_MIN, MUTED, 400, x, w, adv=18)
    elif t == "fact":
        m.para(it["label"], S_BODY, INK, 700, x, w)
        if it["txt"]:
            m.para(it["txt"], S_BODY, it.get("col", TEAL), 600, x, w)
        m.para(it["sub"], S_MIN, MUTED, 400, x, w, adv=18)
    elif t == "note":
        m.para(it["s"], S_SMALL, it.get("col", MUTED), it.get("w", 400), x, w)
    else:
        raise SystemExit("unknown item %r" % t)


def kit_panel(m, title, unit, items, vmax, col=LINE):
    tok = m.panel_open(col)
    m.para(title, 17, INK, 700, PX, PW, adv=23)
    m.para(unit, S_MIN, MUTED, 400, PX, PW, adv=18, gap=6)
    bars = [it for it in items if it["t"] == "bar"]
    bw = max(PW - max(tw(it["txt"], S_BODY, True) for it in bars) - 14, 60) if bars else None
    for it in items:
        draw_item(m, it, vmax, bw)
        m.y += 8
    m.panel_close(tok)


def kit_rows(m, rows):
    for row in rows:
        for p in row:
            kit_panel(m, p["title"], p["unit"], p["items"], p.get("vmax", 1), p.get("col", LINE))


def finish(m, stem, lang, title, desc, cap, status):
    m.footer(cap[lang] if isinstance(cap, dict) else cap, status)
    return m.save(stem, lang, title, desc)


# ===================================================================================================
# 1. market-claim-checks
def fig_claims(lang):
    T = tt(lang)
    ctx = Ctx()
    g, v = ctx.g, ctx.v
    panels = []
    unit = g("C01")["unit"]
    panels.append(dict(
        title=T("Art market: repository vs Art Basel & UBS", "Арт-рынок: репозиторий и Art Basel & UBS").replace("Art Basel & UBS", NB.join("Art Basel & UBS".split())),
        ratio=T("%s the source (D44)", "%s от источника (D44)") % times(v("D44"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (repo_status("C01", lang), sword(g("R8-001")["status"], lang)),
        bars=[dict(kind="claim", val=float(v("C01")), lab=T("Repository claim", "Заявление репозитория"), lab2="C01", txt=money(v("C01"), unit, lang, approx("C01", lang))),
              dict(kind="src", val=float(v("R8-001")), lab=T("Source", "Источник"), lab2="Art Basel / UBS · R8-001", txt=money(v("R8-001"), g("R8-001")["unit"], lang))],
        note=None))
    panels.append(dict(
        title=T("NFT market “now”: repository vs CryptoSlam", "NFT «сейчас»: репозиторий и CryptoSlam"),
        ratio=T("%s the 2025 volume (D54)", "%s от объёма 2025 (D54)") % times(v("D54"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (repo_status("C04", lang), sword(g("R9-005")["status"], lang)),
        bars=[dict(kind="claim", val=float(v("C04")), lab=T("Repository claim “now”", "Заявление «сейчас»"), lab2="C04", txt=money(v("C04"), g("C04")["unit"], lang, approx("C04", lang))),
              dict(kind="src", val=float(v("R9-004")), lab=T("Source, %s", "Источник, %s") % g("R9-004")["period"], lab2="CryptoSlam · R9-004", txt=money(v("R9-004"), g("R9-004")["unit"], lang)),
              dict(kind="src", val=float(v("R9-005")), lab=T("Source, %s", "Источник, %s") % g("R9-005")["period"], lab2="CryptoSlam · R9-005", txt=money(v("R9-005"), g("R9-005")["unit"], lang))],
        note=None))
    c02 = g("C02")
    lo, hi = float(c02["value_low"]), float(c02["value_high"])
    panels.append(dict(
        title=T("Sleep economy: repository range vs GWI", "Экономика сна: диапазон репозитория и GWI"),
        ratio=T("lower end is %s the source (D50)", "нижняя граница: %s от источника (D50)") % times(v("D50"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (repo_status("C02", lang), sword(g("R8-034")["status"], lang)),
        bars=[dict(kind="range", val=hi, lo=lo, lab=T("Repository claim", "Заявление репозитория"), lab2="C02", txt=money_range(c02["value_low"], c02["value_high"], c02["unit"], lang)),
              dict(kind="src", val=float(v("R8-034")), lab=T("Source: GWI segment", "Источник: сегмент GWI"), lab2="Global Wellness Institute · R8-034", txt=money(v("R8-034"), g("R8-034")["unit"], lang))],
        note=T("Second-hand only: Statista figure via Sleep Foundation, %s (%s, R8-035); not drawn.",
               "Только из вторых рук: Statista через Sleep Foundation, %s (%s, R8-035); не нарисовано.") % (
            money(v("R8-035"), g("R8-035")["unit"], lang), sword(g("R8-035")["status"], lang))))
    c17 = g("C17")
    r5, r6 = g("R6-005"), g("R6-006")
    panels.append(dict(
        title=T("UAP-type programme: repository vs AAWSAP", "Программа типа UAP: репозиторий и AAWSAP"),
        ratio=T("%s the whole documented funding (D30)", "%s от всего документированного (D30)") % times(v("D30"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (repo_status("C17", lang), sword(r5["status"], lang)),
        bars=[dict(kind="claim", val=float(v("C17")), lab=T("Repository claim, per year", "Заявление репозитория, в год"), lab2="C17",
                   txt=money(v("C17"), c17["unit"].replace(" per year", ""), lang, approx("C17", lang))),
              dict(kind="stack", val=float(v("D29")),
                   parts=[(float(v("R6-005")), "R6-005", r5["period"], fnum(v("R6-005"), lang)),
                          (float(v("R6-006")), "R6-006", r6["period"], fnum(v("R6-006"), lang))],
                   lab=T("Source: documented, total", "Источник: документы, всего"), lab2="DIA / AAWSAP · D29", txt=money(v("D29"), DER["D29"]["unit"], lang))],
        note=T("Basis differs: the claim is per year; the source is two single-year amounts, summed: %s and %s.",
               "Основа разная: заявление - в год; источник - сумма двух отдельных лет: %s и %s.") % tuple(
            ("%s: %s" % (period(r["period"], lang), money(r["value"], r["unit"], lang))).replace(" ", NB) for r in (r5, r6))))
    wins, wst = [], set()
    for d in ("D21", "D22", "D24"):
        refs = re.findall(RID, DER[d]["formula"])
        end, start = refs[0], refs[1]
        wst.update((ctx.g(end)["status"], ctx.g(start)["status"]))
        wins.append(dict(kind="src", val=float(v(d)), d=d, lab="%s → %s" % (mon(FIG[start]["period"], lang), mon(FIG[end]["period"], lang)),
                         lab2=T("Source: World Bank · %s", "Источник: Всемирный банк · %s") % d, txt=pct(v(d), lang, True)))
    wlo = min(wins, key=lambda b: b["val"])["d"]
    whi = max(wins, key=lambda b: b["val"])["d"]
    panels.append(dict(
        title=T("Cocoa “rose ~90%”: repository vs World Bank", "Какао «выросло на ~90%»: репозиторий и Всемирный банк"),
        ratio=T("depends on the window: from %s to %s", "зависит от окна: от %s до %s") % (pct(v(wlo), lang), pct(v(whi), lang)),
        status=T("Claim: %s. Source: %s, computed from monthly prices.", "Заявление: %s. Источник: %s, расчёт по месячным ценам.") % (
            repo_status("C06", lang), ", ".join(sword(x, lang) for x in sorted(wst))),
        bars=[dict(kind="claim", val=float(v("C06")), lab=T("Repository claim", "Заявление репозитория"), lab2="C06", txt="~" + pct(v("C06"), lang))] + wins,
        note=None))
    take = T("Each panel has its own scale. The repository figure is shown hollow, the sourced figures solid.",
             "У каждой панели своя шкала. Цифра репозитория - контуром, цифры из источников - заливкой.")
    cap, _ = captions(ctx, lang)
    status = T("Status - repository claims C01, C02, C04, C06, C17 vs sourced figures; each panel states the source status.",
               "Статус - заявления репозитория C01, C02, C04, C06, C17 против цифр из источников; статус указан в каждой панели.")
    desc = T("Repository claims against sourced figures. Art market: repository %s vs Art Basel/UBS %s, %s. "
             "NFT now: %s vs %s in 2025, %s. Sleep economy: lower end %s vs GWI segment %s, %s. "
             "UAP-type funding: %s per year vs %s documented in total, %s. "
             "Cocoa: claim %s vs %s, %s and %s depending on the window.",
             "Заявления репозитория против цифр из источников. Арт-рынок: %s против %s у Art Basel/UBS, %s. "
             "NFT сейчас: %s против %s в 2025 году, %s. Экономика сна: нижняя граница %s против сегмента GWI %s, %s. "
             "Финансирование программ типа UAP: %s в год против %s документированных в сумме, %s. "
             "Какао: заявление %s против %s, %s и %s в зависимости от окна.") % (
        money(v("C01"), g("C01")["unit"], lang), money(v("R8-001"), g("R8-001")["unit"], lang), times(v("D44"), lang),
        money(v("C04"), g("C04")["unit"], lang), money(v("R9-005"), g("R9-005")["unit"], lang), times(v("D54"), lang),
        money(v("D50", "inputs").split(";")[0].split("=")[1], "USD billion", lang),
        money(v("R8-034"), g("R8-034")["unit"], lang), times(v("D50"), lang),
        money(v("C17"), "USD million", lang), money(v("D29"), "USD million", lang), times(v("D30"), lang),
        pct(v("C06"), lang), pct(v("D21"), lang), pct(v("D22"), lang), pct(v("D24"), lang))
    title = T("Repository claims against sources", "Заявления репозитория против источников")
    m = M()
    m.header(T("CLAIM vs SOURCE", "ЗАЯВЛЕНИЕ И ИСТОЧНИК"), title,
             T("Five checks: claim bar vs source bars; units differ by panel", "Пять проверок: заявление и источники; единицы разные"), take, MUTED)
    m.add(gm.HATCH_DEF)
    for p in panels:
        tok = m.panel_open()
        m.para(p["title"], 17, INK, 700, PX, PW, adv=23)
        m.para(p["ratio"], S_BODY, TEAL, 700, PX, PW)
        m.para(p["status"], S_MIN, MUTED, 400, PX, PW, adv=18, gap=8)
        vmax = max(b["val"] for b in p["bars"])
        bw = max(PW - max(tw(b["txt"], S_BODY, True) for b in p["bars"]) - 14, 60)
        for b in p["bars"]:
            m.para(b["lab"], S_BODY, INK, 700, PX, PW)
            m.para(b["lab2"], S_MIN, MUTED, 400, PX, PW, adv=18)
            wpx = b["val"] / vmax * bw
            y = m.y + 2
            xe = PX + wpx
            if b["kind"] == "claim":
                m.rect(PX, y, wpx, 22, AMBER, 0.14, AMBER, 2, 4, "6 4")
            elif b["kind"] == "range":
                x0 = PX + b["lo"] / vmax * bw
                m.rect(x0, y, wpx - (x0 - PX), 22, AMBER, 0.14, AMBER, 2, 11, "6 4")
            elif b["kind"] == "stack":
                xx = PX
                for k, (pv, pid, per, ptxt) in enumerate(b["parts"]):
                    pw_ = pv / vmax * bw
                    m.rect(xx, y, pw_, 22, TEAL, 0.65 if k == 0 else 0.9, "none", 1, 3)
                    if tw(ptxt, S_MIN, True) + 4 <= pw_:
                        m.text(xx + pw_ / 2, y + 16, ptxt, S_MIN, BG_LINE, "middle", 800)
                    xx += pw_
                m.line(PX + b["parts"][0][0] / vmax * bw, y, PX + b["parts"][0][0] / vmax * bw, y + 22, BG_LINE, 2, 1)
            else:
                m.rect(PX, y, wpx, 22, TEAL, 0.9, TEAL, 1, 4)
            m.text(xe + 8, y + 17, b["txt"], S_BODY, AMBER if b["kind"] in ("claim", "range") else TEAL, "start", 700)
            m.y += 32
        if p["note"]:
            m.para(p["note"], S_SMALL, MUTED, 400, PX, PW, gap=2)
        m.panel_close(tok)
    return finish(m, "market-claim-checks", lang, title, desc, cap, status)


# ===================================================================================================
# 2. market-cocoa-price
def fig_cocoa(lang):
    T = tt(lang)
    ctx = Ctx()
    ids = ["R4-%03d" % n for n in range(51, 98)]
    rows = [ctx.g(i) for i in ids]
    for r in rows:
        if r["unit"] != "USD per kg":
            raise SystemExit("unexpected unit in %s: %s" % (r["id"], r["unit"]))
    vals = [float(r["value"]) for r in rows]
    per = [r["period"] for r in rows]
    n = len(vals)
    ipk = max(range(n), key=lambda i: vals[i])
    itr = min(range(ipk, n), key=lambda i: vals[i])
    iaug = per.index(ctx.g("R4-058")["period"])
    ilast = n - 1
    q1, q2 = ctx.g("R4-098"), ctx.g("R4-099")
    c06 = ctx.g("C06")["id"]
    starts = [d for d in ("D21", "D22", "D24") if re.findall(RID, ctx.g(d)["formula"])[1] == rows[iaug]["id"]]
    usd = lambda i: T("$%s/kg", "%s $/кг") % fnum(rows[i]["value"], lang)
    step = nice_step(max(vals), 6)
    vmax = (math.ceil(max(vals) / step) + 1) * step
    take = T("From %s in %s to %s in %s, then down to %s in %s.",
             "От %s в %s до %s в %s, затем снижение до %s в %s.") % (
        usd(iaug), mon(per[iaug], lang), usd(ipk), mon(per[ipk], lang), usd(itr), mon(per[itr], lang))
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - World Bank monthly averages and its stated causes, by row status: ",
                       "Статус - месячные средние Всемирного банка и названные им причины, по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang)
    desc = T("Monthly cocoa price, World Bank Pink Sheet, %s to %s: %s in %s, peak %s in %s, low after the peak %s in %s, latest %s in %s.",
             "Месячная цена какао, Pink Sheet Всемирного банка, %s - %s: %s в %s, максимум %s в %s, минимум после пика %s в %s, последнее значение %s в %s.") % (
        mon(per[0], lang), mon(per[-1], lang), usd(iaug), mon(per[iaug], lang), usd(ipk), mon(per[ipk], lang),
        usd(itr), mon(per[itr], lang), usd(ilast), mon(per[ilast], lang))
    title = T("Cocoa price, monthly average", "Цена какао, месячное среднее")
    m = M()
    m.header(sword("VERIFIED", lang), title,
             T("USD per kg, %s to %s" % (mon(per[0], "en"), mon(per[-1], "en")), "Долл. США за кг, %s - %s" % (mon(per[0], "ru"), mon(per[-1], "ru"))), take)
    x0, x1 = 54, MW - 28
    ytop = m.y + 30
    ybot = ytop + 250
    X = lambda i: x0 + i * (x1 - x0) / (n - 1)
    Y = lambda val: ybot - val / vmax * (ybot - ytop)
    m.text(MX, ytop - 14, T("USD per kg", "$/кг"), S_MIN, MUTED, "start")
    k = 0
    while k * step <= vmax + 1e-9:
        val = k * step
        m.line(x0, Y(val), x1, Y(val), LINE, 1, 0.55)
        m.text(x0 - 8, Y(val) + 5, fnum(val, lang, 0), S_MIN, MUTED, "end")
        k += 1
    for i, p in enumerate(per):
        if p.endswith("-01"):
            m.line(X(i), ybot, X(i), ybot + 6, MUTED, 1, 0.9)
            m.text(X(i), ybot + 24, p[:4], S_MIN, MUTED, "middle")
            m.line(X(i), ytop, X(i), ybot, LINE, 1, 0.25)
    pts = " ".join("%.1f,%.1f" % (X(i), Y(vv)) for i, vv in enumerate(vals))
    m.add("<polygon points='%.1f,%.1f %s %.1f,%.1f' fill='%s' fill-opacity='0.10'/>" % (x0, ybot, pts, X(n - 1), ybot, TEAL))
    m.add("<polyline points='%s' fill='none' stroke='%s' stroke-width='2.6' stroke-linejoin='round'/>" % (pts, TEAL))
    labels = [
        (iaug, VIOLET, "%s: %s" % (mon(per[iaug], lang), usd(iaug)),
         [T("2023 article (vol. 8 no. 8), claim %s", "статья 2023 г. (т. 8, № 8), заявление %s") % c06, T("start of windows %s", "начало окон %s") % ", ".join(starts)]),
        (ipk, GREEN, "%s: %s" % (mon(per[ipk], lang), usd(ipk)), [T("series peak", "максимум ряда")]),
        (itr, AMBER, "%s: %s" % (mon(per[itr], lang), usd(itr)), [T("low after the peak", "минимум после пика")]),
        (ilast, TEAL, "%s: %s" % (mon(per[ilast], lang), usd(ilast)), [T("latest month", "последний месяц")]),
    ]
    offs = {1: (-18, -24), 2: (0, -26), 3: (0, 28), 4: (-6, -26)}      # badge offset from its point (leader line)
    for num_, (i, col, l1, l2) in enumerate(labels, 1):
        px_, py_ = X(i), Y(vals[i])
        bx, by = px_ + offs[num_][0], py_ + offs[num_][1]
        ang = math.atan2(by - py_, bx - px_)
        m.line(px_, py_, bx - 10 * math.cos(ang), by - 10 * math.sin(ang), col, 1.6, 0.95)
        m.add("<circle cx='%.1f' cy='%.1f' r='4' fill='%s' stroke='%s' stroke-width='1.5'/>" % (px_, py_, col, BG_LINE))
        m.add("<circle cx='%.1f' cy='%.1f' r='10' fill='%s' stroke='%s' stroke-width='2'/>" % (bx, by, BG_LINE, col))
        m.text(bx, by + 5, str(num_), S_MIN, col, "middle", 800)
    m.y = ybot + 40
    for num_, (i, col, l1, l2) in enumerate(labels, 1):
        m.add("<circle cx='%.1f' cy='%.1f' r='10' fill='%s' stroke='%s' stroke-width='2'/>" % (MX + 11, m.y + 10, BG_LINE, col))
        m.text(MX + 11, m.y + 15, str(num_), S_MIN, col, "middle", 800)
        y0 = m.y
        m.para(l1, S_BODY, col, 800, MX + 30, CW - 30)
        for s in l2:
            m.para(s, S_MIN, MUTED, 400, MX + 30, CW - 30, adv=18)
        m.y += 8
    # quote box
    quote_lead = T("Period: %s (row %s):", "Период: %s (строка %s), цитата в оригинале:")
    qs = []
    for q in (q1, q2):
        body = "“%s”" % q["value_text"].strip().strip('"')
        qs.append((quote_lead % (period(q["period"], lang), q["id"]), gm.shorten(body, S_SMALL, (CW - 24) * 3 - 40)))
    tok = m.panel_open()
    m.para(T("WHAT THE WORLD BANK STATES AS THE CAUSE", "ЧТО ВСЕМИРНЫЙ БАНК НАЗЫВАЕТ ПРИЧИНОЙ"), S_MIN, MUTED, 800, PX, PW, adv=18, gap=6)
    for lead, body in qs:
        m.para(lead, S_BODY, TEAL, 700, PX, PW)
        m.para(body, S_BODY, INK, 400, PX, PW, gap=8)
    m.panel_close(tok)
    return finish(m, "market-cocoa-price", lang, title, desc, cap, status)


# ===================================================================================================
# 3. market-estimate-spread
def fig_spread(lang):
    T = tt(lang)
    ctx = Ctx()
    ents = []
    for mid, a, b, d in PAIRS:
        ra, rb = ctx.g(a), ctx.g(b)
        for r in (ra, rb):
            if r["unit"] not in TO_B:
                raise SystemExit("unexpected unit %r in %s" % (r["unit"], r["id"]))
        va, vb = float(ra["value"]) * TO_B[ra["unit"]], float(rb["value"]) * TO_B[rb["unit"]]
        lo, hi = (ra, rb) if va <= vb else (rb, ra)
        ents.append(dict(mid=mid, lo=lo, hi=hi, vlo=min(va, vb), vhi=max(va, vb), d=d, spread=float(ctx.v(d)),
                         name=PAIR_NAME[mid][0 if lang == "en" else 1]))
    ents.sort(key=lambda e: -e["spread"])
    big = [e for e in ents if e["spread"] > SPREAD_RULE]
    take = T("A spread above about %s× means the definitions differ: %s.",
             "Разброс больше примерно %s× означает разные определения рынка: %s.") % (
        fnum(SPREAD_RULE, lang, 0), ", ".join("%s %s" % (lower_name(e["name"]), times(DER[e["d"]]["value"], lang)) for e in big))
    lo_dec = math.floor(math.log10(min(e["vlo"] for e in ents)))
    hi_dec = math.log10(max(e["vhi"] for e in ents)) + 0.25
    px0, px1 = MX + 14, MW - MX - 14
    X = lambda vv: px0 + (math.log10(vv) - lo_dec) / (hi_dec - lo_dec) * (px1 - px0)
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - research-agency estimates, by row status: ", "Статус - оценки исследовательских агентств, по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang, [T("definitions not harmonised", "определения не согласованы")])
    desc = T("Where research agencies disagree, 2025 market size estimates on a logarithmic axis. ",
             "Где расходятся исследовательские агентства: оценки рынка 2025 года на логарифмической шкале. ") + "; ".join(
        "%s: %s %s - %s %s, %s" % (e["name"], e["lo"]["publisher"], money(e["lo"]["value"], e["lo"]["unit"], lang),
                                   e["hi"]["publisher"], money(e["hi"]["value"], e["hi"]["unit"], lang), times(DER[e["d"]]["value"], lang)) for e in ents) + ". " + take
    title = T("Where research agencies disagree", "Где агентства расходятся в оценках")
    m = M()
    m.header(sword("THIRD-PARTY ESTIMATE", lang), title,
             T("2025 market size, USD billion, log axis; min and max per market", "Размер рынка 2025, млрд $, логарифмическая шкала; мин. и макс."), take)
    # legend
    legend_rows(m, [(lambda cx, cy: glyph("circle", cx, cy, VIOLET, 6, True), T("lower estimate", "нижняя оценка")),
                    (lambda cx, cy: glyph("circle", cx, cy, VIOLET, 6), T("higher estimate", "верхняя оценка")),
                    (lambda cx, cy: glyph("circle", cx, cy, BLOCKED, 6), T("red = spread above about %s× (rule of thumb)", "красный цвет - разброс больше примерно %s× (эмпирическое правило)") % fnum(SPREAD_RULE, lang, 0))])
    m.y += 6

    def axis(y):
        d = lo_dec
        while d <= hi_dec:
            lab = money(fnum(10 ** d, "en", 0 if d >= 0 else -d), "USD billion", lang)
            wl = tw(lab, S_MIN)
            xg = X(10 ** d)
            if xg - wl / 2 < MX:
                m.text(xg, y, lab, S_MIN, MUTED, "start")      # starts on its gridline
            elif xg + wl / 2 > MW - MX:
                m.text(xg, y, lab, S_MIN, MUTED, "end")
            else:
                m.text(xg, y, lab, S_MIN, MUTED, "middle")
            d += 1
    ytop_ax = m.y + 14
    axis(ytop_ax)
    m.y = ytop_ax + 8
    y_grid0 = m.y
    for k, e in enumerate(ents):
        y_row = m.y
        flag = e["spread"] > SPREAD_RULE
        m.y += 6
        m.para(e["name"], 17, INK, 700, MX + 6, CW - 12, adv=23)
        sp = times(DER[e["d"]]["value"], lang) + " " + T("spread", "разброс") + " (%s)" % e["d"]
        if flag:
            sp += " · " + T("definitions differ", "определения различаются")
        m.para(sp, S_SMALL, BLOCKED if flag else MUTED, 800 if flag else 400, MX + 6, CW - 12)
        cy = m.y + 12
        xa, xb = X(e["vlo"]), X(e["vhi"])
        col = BLOCKED if flag else VIOLET
        m.line(xa, cy, xb, cy, col, 3.5, 0.9)
        m.add(glyph("circle", xa, cy, col, 7, hollow=True))
        m.add(glyph("circle", xb, cy, col, 7))
        m.y = cy + 14
        la = "%s · %s" % (short_pub(e["lo"]["publisher"]), money(e["lo"]["value"], e["lo"]["unit"], lang))
        lb = "%s · %s" % (short_pub(e["hi"]["publisher"]), money(e["hi"]["value"], e["hi"]["unit"], lang))
        for dot, lab in ((glyph("circle", MX + 14, 0, col, 5, True), la), (glyph("circle", MX + 14, 0, col, 5), lb)):
            yy = m.y
            m.add(dot.replace("cy='0.0'", "cy='%.1f'" % (yy + 9)))
            for ln in mwrap(lab, S_SMALL, CW - 40):
                m.text(MX + 28, m.y + S_SMALL, ln, S_SMALL, INK)
                m.y += adv_of(S_SMALL)
        m.y += 6
        if k % 2 == 0:
            m.rect(MX, y_row, CW, m.y - y_row, INK, 0.035, rx=6)
    # decade grid across all rows
    d = lo_dec
    while d <= hi_dec:
        m.line(X(10 ** d), y_grid0, X(10 ** d), m.y, LINE, 1, 0.35)
        d += 1
    axis(m.y + 20)
    m.y += 30
    return finish(m, "market-estimate-spread", lang, title, desc, cap, status)


# ===================================================================================================
# 4. market-anchor-figures
def fig_anchors(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    rows = []
    for r in REG:
        h = r["headline_row"]
        if h:
            rows.append(dict(m=r, f=g(h), gap=None))
        else:
            gids = [x["id"] for x in GAP.values() if x["market_id"] == r["market_id"]]
            if not gids:
                raise SystemExit("market %s has no headline row and no gap row" % r["market_id"])
            for gi in gids:
                g(gi)
            rows.append(dict(m=r, f=None, gap=gids))
    n_all = len(rows)
    with_f = [x for x in rows if x["f"]]
    from collections import Counter
    cnt = Counter(x["f"]["status"] for x in with_f)
    kinds = {x["f"]["basis"] for x in with_f}
    nomark = [x for x in rows if not x["f"]]
    nm = lambda r: r["name_en" if lang == "en" else "name_ru"]
    order_st = [k for k in ("VERIFIED", "THIRD-PARTY ESTIMATE", "SECONDARY", "PUBLIC BUT OLD", "NOT DISCLOSED") if cnt[k]]
    if set(cnt) - set(order_st):
        raise SystemExit("anchor statuses not handled: %s" % (set(cnt) - set(order_st)))
    split = ", ".join("%d %s" % (cnt[k], k) for k in order_st)
    if nomark:
        none_en = "; %s has no sourced size" % ", ".join(lower_name(nm(x["m"])) for x in nomark)
        none_ru = "; у рынка «%s» нет цифры размера из источника" % ", ".join(nm(x["m"]) for x in nomark)
    else:
        none_en = none_ru = ""
    take = T("%d of %d markets have a headline figure: %s%s. The figures are of %d different kinds, so they are not ranked or summed.",
             "У %d из %d рынков есть заголовочная цифра: %s%s. Цифры бывают %d разных видов, поэтому их не ранжируют и не складывают.") % (
        len(with_f), n_all, split, none_en if lang == "en" else none_ru, len(kinds))
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - headline figure of each market, by its own status: ",
                       "Статус - заголовочная цифра каждого рынка по её собственному статусу: ", [x["f"]["id"] for x in with_f], lang,
                       [T("no figure: gap rows %s", "нет цифры: строки пробелов %s") % idspan(sum((x["gap"] for x in nomark), []))] if nomark else None)
    desc = T("Headline figure of each of %d markets as registered: ", "Заголовочная цифра каждого из %d рынков по реестру: ") % n_all + "; ".join(
        "%s %s (%s, %s)" % (nm(x["m"]), fmt_row(x["f"], lang), BASIS_WORDS[x["f"]["basis"]][0 if lang == "en" else 1],
                            sword(x["f"]["status"], lang)) for x in with_f) + ". " + take
    title = T("One headline figure per market", "Одна заголовочная цифра на рынок")
    m = M()
    m.header(T("ANCHOR FIGURES", "ОПОРНЫЕ ЦИФРЫ"), title, T("As registered; kinds of number differ, no bars", "По реестру; виды цифр разные, столбцов нет"), take)
    m.para(T("market (bold = core tier) · headline figure · status · kind of number · period",
             "рынок (жирным - уровень «ядро») · заголовочная цифра · статус · вид цифры · период"), S_MIN, MUTED, 400, adv=18, gap=4)
    for gname, lab in (("vertical", T("TARGET VERTICALS", "ЦЕЛЕВЫЕ ВЕРТИКАЛИ")), ("ecosystem", T("ECOSYSTEM DIRECTIONS", "НАПРАВЛЕНИЯ ЭКОСИСТЕМЫ"))):
        rs = [x for x in rows if x["m"]["group"] == gname]
        m.y += 8
        m.para("%s (%d)" % (lab, len(rs)), 17, TEAL, 800, adv=24, gap=2)
        for k, x in enumerate(rs):
            y0 = m.y
            m.y += 6
            core = x["m"]["tier"] == "core"
            m.para(nm(x["m"]), S_BODY, INK, 700 if core else 400, MX + 8, CW - 16)
            f = x["f"]
            if f:
                m.para(fmt_row(f, lang), 20, TEAL, 800, MX + 8, CW - 16, adv=27)
                shp, col = stat_style(f["status"])
                m.add(glyph(shp, MX + 15, m.y + 10, col, 6))
                m.text(MX + 28, m.y + 15, sword(f["status"], lang), S_SMALL, col, "start", 700)
                m.y += 22
                m.para("%s · %s" % (BASIS_WORDS[f["basis"]][0 if lang == "en" else 1], period(f["period"], lang)), S_SMALL, MUTED, 400, MX + 8, CW - 16)
            else:
                m.para(T("no sourced size", "нет размера"), 18, PLANNED, 800, MX + 8, CW - 16, adv=25)
                m.para("%s · %s" % (T("gap in the register", "пробел в реестре"), idspan(x["gap"])), S_SMALL, PLANNED, 400, MX + 8, CW - 16)
            m.y += 6
            if k % 2 == 0:
                m.rect(MX, y0, CW, m.y - y0, INK, 0.035, rx=6)
    return finish(m, "market-anchor-figures", lang, title, desc, cap, status)


# ===================================================================================================
# 5. market-cultured-meat
def fig_cultured(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    d01 = g("D01")
    inv = [bar_item(ctx, "R1-002", lang, label=period(g("R1-002")["period"], lang), kind="solid"),
           bar_item(ctx, "R1-001", lang, label=period(g("R1-001")["period"], lang), kind="solid")]
    inv[1]["note"] = T("Change 2025 vs 2024: %s (D01)", "Изменение 2025 к 2024: %s (D01)") % pct(d01["value"], lang, True)
    r3 = g("R1-003")
    cum = [dict(t="num", label=cap1(reg_text("R1-003", "metric", lang)), txt=fmt_row(r3, lang),
                sub="R1-003 · %s · %s" % (period(r3["period"], lang), sword(r3["status"], lang)))]
    comp = [bar_item(ctx, "R1-006", lang, label=period(g("R1-006")["period"], lang)),
            bar_item(ctx, "R1-005", lang, label=period(g("R1-005")["period"], lang))]
    clr = [bar_item(ctx, rid, lang, label=cap1(reg_text(rid, "metric", lang))) for rid in ("R1-007", "R1-008")]
    r9 = g("R1-009")
    ban = [dict(t="num", label=cap1(reg_text("R1-009", "metric", lang)), txt=fmt_row(r9, lang),
                sub="R1-009 · %s · %s" % (period(r9["period"], lang), sword(r9["status"], lang)))]
    P = lambda wt, title, unit, items: dict(wt=wt, title=title, unit=unit, items=items, vmax=vmax_of(items))
    apv = [fact_item(ctx, rid, lang, 3, pw((2, 1), 0)) for rid in ("R10-037", "R10-038", "R10-039", "R10-040", "R10-041", "R10-035")]
    r47, r48 = g("R10-047"), g("R10-048")
    cost = [num_item(ctx, "R10-047", lang, label=T("CE Delft model, lowest scenario", "Модель CE Delft, самый низкий сценарий"), sub=sub_of(r47, lang, False)),
            num_item(ctx, "R10-048", lang, label=T("Pasitka et al., 50,000 L perfusion plant", "Pasitka и др., перфузионный завод на 50\u00a0000\u00a0л"), sub=sub_of(r48, lang, False)),
            fact_item(ctx, "R10-046", lang, 2, pw((2, 1), 1))]
    rows = [[P(2, T("Private investment in cultivated meat and seafood, per year", "Частные инвестиции в клеточное мясо и морепродукты, за год"),
               T("USD million; linear scale from 0", "млн $; линейная шкала от 0"), inv),
             P(1, T("Cumulative investment", "Накопленные инвестиции"), T("USD billion; a total, not a yearly figure", "млрд $; сумма, а не годовая цифра"), cum)],
            [P(1, T("Companies dedicated to cultivated meat", "Компании в сфере клеточного мяса"), T("number of companies; linear scale from 0", "число компаний; линейная шкала от 0"), comp),
             P(1, T("Cleared to sell vs selling consistently", "Разрешение на продажу и устойчивые продажи"), T("number of companies; linear scale from 0", "число компаний; линейная шкала от 0"), clr),
             P(1, T("US states with sales bans", "Штаты США с запретом продаж"), T("number of states", "число штатов"), ban)],
            [P(2, T("Approvals and reviews, by jurisdiction", "Одобрения и экспертизы по юрисдикциям"), T("text as printed in the source; counts and dates, no common scale", "текст как в источнике; числа и даты, общей шкалы нет"), apv),
             P(1, T("Modelled production cost", "Модельная себестоимость"), T("models, not observed prices; USD per kg and USD per lb are not converted", "модели, а не наблюдаемые цены; $/кг и $/фунт не пересчитаны"), cost)]]
    take = T("Private investment %s %s, from %s in %s to %s in %s (D01), and the company count went from %s to %s; "
             "%s companies are cleared to sell and %s sell consistently. Modelled production cost: %s (%s) and %s (%s).",
             "Частные инвестиции %s на %s: с %s в %s до %s в %s (D01); число компаний изменилось с %s до %s; "
             "разрешение на продажу есть у %s компаний, устойчиво продают %s. Модельная себестоимость: %s (%s) и %s (%s).") % (
        (delta_word(d01["value"], lang, ("rose", "выросли"), ("fell", "снизились")),
         pct(str(abs(float(d01["value"]))), lang)) + (
            fmt_row(g("R1-002"), lang), g("R1-002")["period"], fmt_row(g("R1-001"), lang), g("R1-001")["period"],
            fnum(g("R1-006")["value"], lang), fnum(g("R1-005")["value"], lang),
            fnum(g("R1-007")["value"], lang), fnum(g("R1-008")["value"], lang),
            fmt_row(r47, lang), r47["status"], fmt_row(r48, lang), r48["status"]))
    status = stat_line("Status - by row status: ", "Статус - по статусу строк: ", [i for i in ctx.ids if FIG_ID.match(i)], lang, [der_note(["D01"], lang)])
    cap, _ = captions(ctx, lang)
    title = T("Cultivated meat: investment, approvals, cost", "Клеточное мясо: инвестиции, допуск, затраты")
    desc = "%s. %s" % (title, take)
    m = M()
    m.header(T("SOURCED FIGURES", "ЦИФРЫ ИЗ ИСТОЧНИКОВ"), title, T("Each panel has its own unit and its own scale", "У каждой панели своя единица и своя шкала"), take)
    kit_rows(m, rows)
    return finish(m, "market-cultured-meat", lang, title, desc, cap, status)


# ===================================================================================================
# 6. market-company-outcomes
def fig_outcomes(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    P = lambda title, unit, items: dict(wt=1, title=title, unit=unit, items=items, vmax=vmax_of(items))
    d63, d64, d69 = g("D63"), g("D64"), g("D69")
    zoe = [bar_item(ctx, rid, lang, label=T("Revenue", "Выручка")) for rid in ("R12-025", "R12-024", "R12-023")]
    zoe[2]["note"] = T("Change vs prior year: %s (D63)", "Изменение к прошлому году: %s (D63)") % pct(d63["value"], lang, True)
    r26 = g("R12-026")
    zoe.append(num_item(ctx, "R12-026", lang, label=T("Operating loss", "Операционный убыток"), txt=neg_money(r26, lang), col=BLOCKED))
    zoe.append(fact_item(ctx, "R12-027", lang, 3, pw((1, 1, 1), 0), label=T("Reason stated by ZOE", "Причина по словам ZOE (цитата)")))
    oura = [bar_item(ctx, "R12-015", lang, label=T("Revenue, fiscal 2024", "Выручка, фискальный 2024")),
            bar_item(ctx, "R12-014", lang, label=T("Revenue, fiscal 2025", "Выручка, фискальный 2025")),
            bar_item(ctx, "R12-016", lang, label=T("Revenue, nine months only", "Выручка, только девять месяцев"))]
    oura[1]["note"] = T("Growth fiscal 2025 vs 2024: %s (D64)", "Рост фискального 2025 к 2024: %s (D64)") % pct(d64["value"], lang, True)
    mar = [bar_item(ctx, "R10-053", lang, label=T("Revenue, 2024", "Выручка, 2024")), bar_item(ctx, "R10-052", lang, label=T("Revenue, 2025", "Выручка, 2025"))]
    r54 = g("R10-054")
    mar.append(num_item(ctx, "R10-054", lang, label=T("Operating loss, 2025", "Операционный убыток, 2025"), txt=neg_money(r54, lang), col=BLOCKED))
    mar.append(dict(t="note", s=T("Operating margin 2025: %s (D69)", "Операционная маржа 2025: %s (D69)") % pct(d69["value"], lang), col=BLOCKED, w=700))
    bolt = [num_item(ctx, "R15-020", lang, label=T("Accumulated deficit", "Накопленный дефицит")),
            num_item(ctx, "R15-021", lang, label=T("Cash and equivalents", "Денежные средства")),
            num_item(ctx, "R15-022", lang, label=T("Net loss, six months", "Чистый убыток, шесть месяцев"), col=BLOCKED),
            fact_item(ctx, "R15-023", lang, 3, pw((1, 1, 1), 1), label=T("Mylo leather", "Кожа Mylo (цитата)"))]
    lin = [num_item(ctx, "R12-028", lang, label=T("Group sales, 2025", "Продажи группы, 2025")),
           num_item(ctx, "R12-029", lang, label=T("EBIT, 2025", "EBIT, 2025")),
           num_item(ctx, "R12-030", lang, label=T("Price effect in organic growth", "Ценовой эффект в органическом росте"), txt=pct(g("R12-030")["value"], lang, True)),
           num_item(ctx, "R12-031", lang, label=T("Volume / mix effect", "Эффект объёма и ассортимента"), txt=pct(g("R12-031")["value"], lang, True), col=BLOCKED)]
    kal = [bar_item(ctx, "R15-043", lang, label=T("Revenue, 2025", "Выручка, 2025")), bar_item(ctx, "R15-044", lang, label=T("Net profit, 2025", "Чистая прибыль, 2025")),
           num_item(ctx, "R15-045", lang, label=T("Caviar share of revenue", "Доля икры в выручке")),
           num_item(ctx, "R15-046", lang, label=T("Caviar sales volume", "Объём продаж икры"))]
    rows = [[P(T("ZOE (personalised nutrition)", "ZOE (персонализированное питание)"), T("GBP thousand, as filed; own scale", "тыс. £, как в отчётности; своя шкала"), zoe),
             P(T("Oura (smart ring)", "Oura (умное кольцо)"), T("USD million; own scale", "млн $; своя шкала"), oura),
             P(T("Marlow Foods (Quorn)", "Marlow Foods (Quorn)"), T("GBP million; own scale", "млн £; своя шкала"), mar)],
            [P(T("Bolt Threads (BSLK)", "Bolt Threads (BSLK)"), T("USD million; a deficit, cash and a half-year loss: no common scale", "млн $; дефицит, деньги и убыток за полгода: общей шкалы нет"), bolt),
             P(T("Lindt & Sprüngli", "Lindt & Sprüngli"), T("CHF billion, CHF million and per cent: no common scale", "млрд CHF, млн CHF и проценты: общей шкалы нет"), lin),
             P(T("Kaluga Queen (caviar)", "Kaluga Queen (икра)"), T("RMB million, per cent and kg; own scale for the bars", "млн RMB, проценты и кг; своя шкала у столбцов"), kal)]]
    take = T("Closest comparables, as filed: ZOE revenue %s in FY2025 vs %s in FY2024 (%s, D63), Oura %s in fiscal 2025 vs %s (%s, D64), Marlow Foods %s operating loss on %s revenue (D69). Each panel has its own currency; no comparison across companies.",
             "Ближайшие аналоги по отчётности: выручка ZOE %s в 2025 ф. г. против %s в 2024 ф. г. (%s, D63), Oura %s в 2025 ф. г. против %s (%s, D64), у Marlow Foods операционный убыток %s при выручке %s (D69). У каждой панели своя валюта; компании между собой не сравниваются.") % (
        fmt_row(g("R12-023"), lang), fmt_row(g("R12-024"), lang), pct(d63["value"], lang, True), fmt_row(g("R12-014"), lang), fmt_row(g("R12-015"), lang),
        pct(d64["value"], lang, True), neg_money(r54, lang)[1:], fmt_row(g("R10-052"), lang))
    status = stat_line("Status - results from company filings, by row status: ", "Статус - результаты из отчётности компаний, по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang, [der_note(["D63", "D64", "D69"], lang)])
    cap, _ = captions(ctx, lang)
    title = T("Closest comparables: what they reported", "Ближайшие аналоги: что они сообщили")
    desc = "%s. %s" % (title, take)
    m = M()
    m.header(T("FROM FILINGS", "ИЗ ОТЧЁТНОСТИ"), title, T("One panel per company, in its own currency and scale", "Одна панель на компанию, своя валюта и шкала"), take)
    kit_rows(m, rows)
    return finish(m, "market-company-outcomes", lang, title, desc, cap, status)


# ===================================================================================================
# log-axis rows (defence R&D, deals): label, sub-line, then a marker on a full-width logarithmic track
def pick_ticks(cands, X, lang):
    """cands: [(t, {lang: label}, strong)] in priority order. A tick is kept only if its label fits (in the wider of
    EN / RU) without touching a kept one, so EN and RU draw the same set; every kept tick has its label AND its
    gridline, a dropped tick has neither. Returns [(t, label_in_lang, strong)] sorted by t."""
    placed, keep = [], []
    for t, labs, strong in cands:
        half = max(tw(v, S_MIN) for v in labs.values()) / 2 + 6
        if X(t) - half + 6 >= 6 and X(t) + half - 6 <= MW - 6 and all(abs(X(t) - xp) > half + hp for xp, hp in placed):
            placed.append((X(t), half))
            keep.append((t, labs[lang], strong))
    return sorted(keep, key=lambda k: k[0])


def tick_row(m, ticks, X):
    """One row of tick labels (centred on their gridlines); advances m.y."""
    for t, lab, _ in ticks:
        m.text(X(t), m.y + 12, lab, S_MIN, MUTED, "middle")
    m.y += 22


# ===================================================================================================
# 7. market-defense-rd
def fig_defense(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    to_m = {"USD billion": 1000.0, "USD million": 1.0}
    pts = []
    for rid in ("R6-001", "R6-002", "R6-003", "R6-004", "R6-005", "R6-006", "R11-005", "R11-006", "R11-007", "R11-008", "R11-013"):
        r = g(rid)
        pts.append(dict(id=rid, kind="src", m=float(r["value"]) * to_m[r["unit"]], label=gm.ent_ru(r["entity"], lang), txt=fmt_row(r, lang),
                        sub=metric_period(rid, r, lang), st=r["status"]))
    d29, c17 = g("D29"), g("C17")
    pts.append(dict(id="D29", kind="sum", m=float(d29["value"]) * to_m[d29["unit"]], label=T("AAWSAP, sum of two fiscal years", "AAWSAP, сумма двух финансовых лет"),
                    txt=money(d29["value"], d29["unit"], lang), sub=T("R6-005 + R6-006 · a total of two single-year amounts", "R6-005 + R6-006 · сумма двух разовых годовых сумм"), st="SECONDARY"))
    pts.append(dict(id="C17", kind="claim", m=float(c17["value"]) * to_m["USD million"], label=T("Repository claim: DoD reverse-engineering spend", "Заявление репозитория: расходы DoD на реверс-инжиниринг"),
                    txt=money(c17["value"], "USD million", lang, True), sub=T("C17 · per year, per technology line", "C17 · в год, на одну технологическую линию"), st="REPOSITORY CLAIM"))
    r7 = g("R6-007")
    pts.sort(key=lambda p: -p["m"])
    if float(c17["value"]) <= max(float(g(i)["value"]) for i in ("R6-005", "R6-006")) or float(c17["value"]) <= float(d29["value"]):
        raise SystemExit("the takeaway sentence about C17 no longer holds")
    note = T("Not on the axis: NATO DIANA (R6-007), %s: %s companies selected - a count, not a budget.",
             "Не на оси: NATO DIANA (R6-007), %s: отобрано компаний - %s; это количество, а не бюджет.") % (
        period(r7["period"], lang).split(" (")[0], fnum(r7["value"], lang, 0))
    lo_dec = math.log10(min(p["m"] for p in pts)) - 0.35
    hi_dec = math.log10(max(p["m"] for p in pts)) + 0.3
    take = T("Budget lines span %s orders of magnitude on this log axis: from %s (%s) to %s (%s); the %s claim C17 sits above every documented AAWSAP amount.",
             "Бюджетные строки охватывают %s порядка на логарифмической оси: от %s (%s) до %s (%s); заявление C17 (%s) выше любой документированной суммы AAWSAP.") % (
        fnum(math.log10(pts[0]["m"] / pts[-1]["m"]), lang, 1), pts[-1]["txt"], pts[-1]["id"], pts[0]["txt"], pts[0]["id"], c17_txt(lang, c17))
    r3, r4 = g("R11-003"), g("R11-004")
    rule_lines = []
    for rr in (r3, r4):
        rule_lines.append((cap1(reg_text(rr["id"], "metric", lang)) + " · " + sub_of(rr, lang), True))
        rule_lines.append(("“%s”" % rr["value_text"].strip(), False))
    d74 = g("D74")
    limits = [bar_item(ctx, "R11-002", lang, label=T("Phase II", "Фаза II"), kind="solid"),
              bar_item(ctx, "R11-001", lang, label=T("Phase I", "Фаза I"), kind="solid")]
    limits[0]["note"] = T("Phase I + Phase II = %s (D74)", "Фаза I + фаза II = %s (D74)") % money(d74["value"], d74["unit"], lang)
    eur = [num_item(ctx, "R11-011", lang, label=T("European Defence Fund, 2026 earmark", "Европейский оборонный фонд, резерв 2026"), sub=sub_of(g("R11-011"), lang)),
           num_item(ctx, "R11-009", lang, label=T("NATO DIANA, contract per selected innovator", "NATO DIANA, контракт на одного инноватора"), sub=sub_of(g("R11-009"), lang)),
           num_item(ctx, "R11-010", lang, label=T("NATO DIANA, Phase 2, up to", "NATO DIANA, фаза 2, до"), sub=sub_of(g("R11-010"), lang))]
    Pn = lambda title, unit, items: dict(title=title, unit=unit, items=items, vmax=vmax_of(items))
    prow = [Pn(T("SBIR/STTR award limits, per award", "Лимиты грантов SBIR/STTR, на один грант"),
               T("USD; a cap per award, not a budget; own scale from 0", "$; предел на один грант, а не бюджет; своя шкала от 0"), limits),
            Pn(T("European lines, in euro", "Европейские строки, в евро"), T("EUR; not converted, not on the USD axis", "€; не пересчитано, не на оси в долларах"), eur)]
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - per row, the marker shape and the word: ", "Статус - у каждой строки форма маркера и слово: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [der_note(["D29"], lang), T("C17: REPOSITORY CLAIM, hollow dashed", "C17: REPOSITORY CLAIM, пунктирный контур")])
    desc = T("Defence and related budget lines on a logarithmic axis: ", "Оборонные и смежные бюджетные строки на логарифмической оси: ") + "; ".join(
        "%s %s (%s, %s)" % (p["label"], p["txt"], p["id"], p["st"]) for p in pts) + ". " + take
    title = T("Defence R&D: budget lines on a log axis", "Оборонные НИОКР: бюджеты, лог. шкала")
    m = M()
    m.header(T("LOG AXIS", "ЛОГ. ШКАЛА"), title,
             T("USD, logarithmic axis: each gridline is 10 times the previous", "Логарифмическая ось: линия сетки = в 10 раз больше предыдущей"), take)
    # key entry fact: ownership rule
    tok = m.panel_open(TEAL)
    m.para(T("KEY ENTRY FACT FOR US SMALL-BUSINESS DEFENCE R&D MONEY", "КЛЮЧЕВОЙ ФАКТ О ДОПУСКЕ К ОБОРОННЫМ НИОКР ДЛЯ МАЛОГО БИЗНЕСА США"), S_MIN, TEAL, 800, PX, PW, adv=18, gap=6)
    for t_, b_ in rule_lines:
        if b_:
            m.para(t_, S_SMALL, MUTED, 700, PX, PW, gap=2)
        else:
            m.para(t_, S_BODY, INK, 400, PX, PW, gap=8)
    m.panel_close(tok)
    # legend
    m.y += 2
    legend_rows(m, [(lambda cx, cy: glyph("circle", cx, cy, GREEN, 6), sword("VERIFIED", lang)),
                    (lambda cx, cy: glyph("square", cx, cy, AMBER, 6), sword("SECONDARY", lang)),
                    (lambda cx, cy: glyph("diamond", cx, cy, AMBER, 6, True), T("sum of SECONDARY rows", "сумма строк SECONDARY")),
                    (lambda cx, cy: "<rect x='%.1f' y='%.1f' width='14' height='14' rx='3' fill='%s' fill-opacity='0.14' stroke='%s' stroke-width='2' stroke-dasharray='4 3'/>" % (cx - 7, cy - 7, AMBER, AMBER),
                     T("repository claim (hollow, dashed)", "заявление репозитория (контур, пунктир)"))])
    m.y += 8
    ax0, ax1 = MX + 14, MW - MX - 14
    X = lambda mm: ax0 + (math.log10(mm) - lo_dec) / (hi_dec - lo_dec) * (ax1 - ax0)
    cands = []
    d = math.ceil(lo_dec)
    while d <= hi_dec:
        v_ = 10 ** d
        labs = {}
        for lg in LANGS:
            labs[lg] = (money(fnum(v_ / 1000.0, "en", 0), "USD billion", lg) if v_ >= 1000 else money(fnum(v_, "en", 0), "USD million", lg)).replace("\u00a0$", "").replace(" $", "")
        cands.append((v_, labs, True))
        d += 1
    ticks = pick_ticks(cands, X, lang)
    m.text(ax0, m.y + 14, T("logarithmic axis, USD", "логарифмическая ось, долл. США"), S_MIN, MUTED)
    m.y += 24
    tick_row(m, ticks, X)
    for k, p in enumerate(pts):
        if k and k % 4 == 0:
            tick_row(m, ticks, X)
        y0 = m.y
        m.y += 6
        m.para(p["label"], S_BODY, INK, 700, MX + 8, CW - 16)
        m.para(p["sub"], S_MIN, MUTED, 400, MX + 8, CW - 16, adv=18)
        cy = m.y + 14
        xv = X(p["m"])
        for t, _, _s in ticks:
            m.line(X(t), cy - 12, X(t), cy + 12, LINE, 1, 0.3)
        m.line(ax0, cy, xv, cy, LINE, 1, 0.5, "2 4")
        col = GREEN if p["st"] == "VERIFIED" else AMBER
        if p["kind"] == "claim":
            m.rect(xv - 8, cy - 8, 16, 16, AMBER, 0.14, AMBER, 2, 3, "4 3")
        else:
            m.add(glyph("diamond" if p["kind"] == "sum" else "circle" if p["st"] == "VERIFIED" else "square", xv, cy, col, 7, p["kind"] == "sum"))
        lab = "%s · %s" % (p["txt"], sword(p["st"], lang))
        m.y = cy + 8
        # value line under the marker, aligned to the marker when it fits, else to the right edge
        lw = tw(lab, S_SMALL, True)
        if xv + lw / 2 <= MW - MX and xv - lw / 2 >= MX:
            m.text(xv, m.y + S_SMALL + 2, lab, S_SMALL, col, "middle", 700)
        elif xv + lw > MW - MX:
            m.text(MW - MX, m.y + S_SMALL + 2, lab, S_SMALL, col, "end", 700)
        else:
            m.text(MX, m.y + S_SMALL + 2, lab, S_SMALL, col, "start", 700)
        m.y += S_SMALL + 14
        if k % 2 == 0:
            m.rect(MX, y0, CW, m.y - y0, INK, 0.035, rx=4)
    tick_row(m, ticks, X)
    m.y += 6
    m.para(note, S_MIN, MUTED, 400, adv=18, gap=10)
    for p in prow:
        kit_panel(m, p["title"], p["unit"], p["items"], p["vmax"])
    return finish(m, "market-defense-rd", lang, title, desc, cap, status)


# ===================================================================================================
# 8. market-deals
def fig_deals(lang):
    T = tt(lang)
    ctx = Ctx()
    pts = []
    for rid, net, lab in DEALS:
        r = ctx.g(rid)
        if r["unit"] not in TO_USD_M:
            raise SystemExit("deal %s is not in USD: %s" % (rid, r["unit"]))
        mm = float(r["value"]) * TO_USD_M[r["unit"]]
        per = re.sub(r"\s*\(.*?\)|;.*$", "", r["period"]).strip()
        per = per[:1].lower() + per[1:] if re.match(r"(Closed|Completed|Announced)\b", per) else per
        p = dict(id=rid, m=mm, st=r["status"], label=lab or r["entity"].replace(" / ", " → ", 1),
                 sub="%s · %s · %s · %s" % (deal_metric(rid, r, lang), period(per, lang), rid, sword(r["status"], lang)))
        if net:
            rn = ctx.g(net)
            p["net"] = float(rn["value"]) * TO_USD_M[rn["unit"]]
            p["net_id"] = net
            p["net_st"] = rn["status"]
        approx_ = "~" if re.search(r"\b(approximately|about)\b", r["value_text"]) else ""
        p["txt"] = approx_ + deal_money(mm, lang) + ((T(" (net %s)", " (нетто %s)") % deal_money(p["net"], lang)) if net else "")
        if net:
            p["sub"] += T("; net price %s", "; нетто-цена %s") % net
        pts.append(p)
    pts.sort(key=lambda p: -p["m"])
    eur = [ctx.g(i) for i in DEALS_OTHER_CUR]
    note = T("Not on the USD axis (another currency, not converted): ", "Не на оси в долларах (другая валюта, без пересчёта): ") + "; ".join(
        "%s, %s (%s, %s, %s)" % (ent_ru(r["entity"], lang).replace(" / ", " → ", 1), fmt_row(r, lang), per_short(r["period"], lang), r["id"], sword(r["status"], lang)) for r in eur) + ". " + T(
        "Prices are of different kinds (cash price, consideration, enterprise value 'up to', assets bought in a Chapter 11 sale); the axis compares sizes only.",
        "Цены разного рода (денежная цена, вознаграждение, стоимость компании «до», активы из процедуры Chapter 11); ось сравнивает только размер.")
    lo_d = math.log10(min(min(p["m"], p.get("net", p["m"])) for p in pts)) - 0.25
    hi_d = math.log10(max(p["m"] for p in pts)) + 0.15
    ax0, ax1 = MX + 14, MW - MX - 14
    X = lambda mm: ax0 + (math.log10(mm) - lo_d) / (hi_d - lo_d) * (ax1 - ax0)
    take = T("Comparable deals in the register run from %s (%s) to %s (%s), %s orders of magnitude apart on a log axis; %d of %d are VERIFIED from filings or company releases.",
             "Сделки-аналоги в реестре - от %s (%s) до %s (%s), разница %s порядка на логарифмической оси; %d из %d - VERIFIED по отчётности или релизам компаний.") % (
        pts[-1]["txt"], pts[-1]["label"], pts[0]["txt"], pts[0]["label"], fnum(math.log10(pts[0]["m"] / pts[-1]["m"]), lang, 1),
        sum(1 for p in pts if p["st"] == "VERIFIED"), len(pts))
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - per deal, the marker shape and the word: ", "Статус - у каждой сделки форма маркера и слово: ", list(ctx.ids), lang)
    desc = T("Acquisition prices on a log axis: ", "Цены приобретений на логарифмической оси: ") + "; ".join("%s %s (%s, %s)" % (p["label"], p["txt"], p["id"], p["st"]) for p in pts) + ". " + take + " " + note
    title = T("Deals and comparables: what buyers paid", "Сделки и аналоги: сколько заплатили")
    m = M()
    m.header(T("LOG AXIS", "ЛОГ. ШКАЛА"), title, T("USD, logarithmic axis: each gridline step is a fixed multiple", "Доллары, лог. ось: шаг сетки - постоянный множитель"), take)
    leg = []
    for s in STATUS_WORD:
        if any(p["st"] == s for p in pts):
            shp, col = stat_style(s)
            leg.append(((lambda shp, col: lambda cx, cy: glyph(shp, cx, cy, col, 6))(shp, col), sword(s, lang)))
    leg.append((lambda cx, cy: glyph("circle", cx, cy, TEAL, 6, True), T("net price, where printed", "нетто-цена, где напечатана")))
    legend_rows(m, leg)
    m.y += 6
    cands = [(b * 10 ** k, {lg: deal_money(b * 10 ** k, lg).replace("\u00a0$", "").replace(" $", "") for lg in LANGS}, str(b * 10 ** k).startswith("1"))
             for k in range(0, 6) for b in (1, 2, 5) if lo_d <= math.log10(b * 10 ** k) <= hi_d]
    cands.sort(key=lambda t: (not t[2], t[0]))
    ticks = pick_ticks(cands, X, lang)
    m.text(ax0, m.y + 14, T("logarithmic axis, USD", "логарифмическая ось, долл. США"), S_MIN, MUTED)
    m.y += 24
    tick_row(m, ticks, X)
    for k, p in enumerate(pts):
        if k and k % 4 == 0:
            tick_row(m, ticks, X)
        y0 = m.y
        m.y += 6
        m.para(p["label"], S_BODY, INK, 700, MX + 8, CW - 16)
        m.para(p["sub"], S_MIN, MUTED, 400, MX + 8, CW - 16, adv=18)
        cy = m.y + 14
        shp, col = stat_style(p["st"])
        for t, _, strong in ticks:
            m.line(X(t), cy - 12, X(t), cy + 12, LINE, 1, 0.45 if strong else 0.25)
        m.line(ax0, cy, X(p["m"]), cy, LINE, 1, 0.5, "2 4")
        if "net" in p:
            m.add(glyph("circle", X(p["net"]), cy, TEAL, 6, True))
        m.add(glyph(shp, X(p["m"]), cy, col, 7))
        m.y = cy + 8
        lw = tw(p["txt"], S_BODY, True)
        xv = X(p["m"])
        if xv + lw / 2 <= MW - MX and xv - lw / 2 >= MX:
            m.text(xv, m.y + S_BODY + 2, p["txt"], S_BODY, col, "middle", 700)
        elif xv + lw > MW - MX:
            m.text(MW - MX, m.y + S_BODY + 2, p["txt"], S_BODY, col, "end", 700)
        else:
            m.text(MX, m.y + S_BODY + 2, p["txt"], S_BODY, col, "start", 700)
        m.y += S_BODY + 14
        if k % 2 == 0:
            m.rect(MX, y0, CW, m.y - y0, INK, 0.035, rx=4)
    tick_row(m, ticks, X)
    m.y += 8
    m.para(note, S_MIN, MUTED, 400, adv=18, gap=6)
    return finish(m, "market-deals", lang, title, desc, cap, status)


# ===================================================================================================
# 9. market-adjacent-demand
def fig_demand(lang):
    T = tt(lang)
    ctx = Ctx()
    items = []
    for (gen, gru), rs in DEMAND:
        for rid, cc, en, ru in rs:
            r = ctx.g(rid)
            cw = {"US": T("United States", "США"), "UK": T("United Kingdom", "Великобритания"),
                  "pooled": T("several countries, pooled", "несколько стран, сводно")}[cc]
            if r["unit"] != "%":
                raise SystemExit("demand row %s is not a share" % rid)
            items.append(dict(grp=T(gen, gru), r=r, cc=cw, lab=T(en, ru), sub="%s · %s · %s · %s · %s" % (cw, ent_ru(r["entity"], lang), period(r["period"], lang), rid, sword(r["status"], lang))))
    lo = min(items, key=lambda i: float(i["r"]["value"]))
    hi = max(items, key=lambda i: float(i["r"]["value"]))
    take = T("Shares who already do, own or report an adjacent thing range from %s (%s, %s) to %s (%s, %s). Each bar is its own survey, country, year and question; the bars share only the 0-100%% axis and add up to no market.",
             "Доли тех, кто уже делает, имеет или отмечает смежное, - от %s (%s, %s) до %s (%s, %s). Каждый столбец - свой опрос, страна, год и вопрос; общая у столбцов только ось 0-100 %%, рынка они не составляют.") % (
        pct(lo["r"]["value"], lang), lo["cc"], lo["r"]["id"], pct(hi["r"]["value"], lang), hi["cc"], hi["r"]["id"])
    groups = []
    for it in items:
        if not groups or groups[-1][0] != it["grp"]:
            groups.append((it["grp"], []))
        groups[-1][1].append(it)
    note = T("Lucid-dreaming shares are a meta-analytic mean pooled over published studies (many student samples), not a population survey.",
             "Доли осознанных сновидений - средняя метаанализа по опубликованным исследованиям (много выборок студентов), а не опрос населения.")
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - by row status: ", "Статус - по статусу строк: ", list(ctx.ids), lang)
    desc = T("Shares of adults who already do adjacent things: ", "Доли взрослых, которые уже делают смежное: ") + "; ".join(
        "%s %s (%s, %s)" % (i["lab"], pct(i["r"]["value"], lang), i["r"]["entity"], period(i["r"]["period"], lang)) for i in items) + ". " + take
    title = T("Who already does the adjacent thing", "Кто уже делает смежное")
    m = M()
    m.header(T("ADJACENT DEMAND", "СМЕЖНЫЙ СПРОС"), title,
             T("Share of respondents, per survey; one 0-100% axis, no common market", "Доля опрошенных по каждому опросу; ось 0-100 %, без общего рынка"), take)
    legend_rows(m, [((lambda shp, col: lambda cx, cy: glyph(shp, cx, cy, col, 6))(*stat_style(s)), sword(s, lang))
                    for s in sorted({i["r"]["status"] for i in items}, key=STATUS_WORD.index)])
    m.y += 8
    BX0 = MX + 8
    BXW = CW - 16 - 96
    X = lambda vv: BX0 + vv / 100.0 * BXW

    def axis():
        for vv in (0, 25, 50, 75, 100):
            m.text(X(vv), m.y + 12, pct(str(vv), lang), S_MIN, MUTED, "middle")
        m.y += 22
    for gname, its in groups:
        axis()
        m.y += 6
        m.para(gname.upper(), 17, TEAL, 800, MX + 8, CW - 16, adv=24, gap=2)
        for k, it in enumerate(its):
            y0 = m.y
            m.y += 4
            m.para(cap1(it["lab"]), S_BODY, INK, 700, MX + 8, CW - 16)
            m.para(it["sub"], S_MIN, MUTED, 400, MX + 8, CW - 16, adv=18)
            vv = float(it["r"]["value"])
            shp, col = stat_style(it["r"]["status"])
            cy = m.y + 14
            m.rect(BX0, cy - 10, BXW, 20, PANEL, 1, LINE, 1, 3)
            for gv in (25, 50, 75):
                m.line(X(gv), cy - 10, X(gv), cy + 10, LINE, 1, 0.5)
            m.rect(BX0, cy - 10, X(vv) - BX0, 20, col, 0.85, "none", 1, 3)
            inside = X(vv) + 14 + 70 <= MW - 10
            gx = X(vv) + 14 if inside else BX0 + BXW + 14
            ptxt = pct(it["r"]["value"], lang)
            if inside:      # the label sits on the track: blank the gridlines under glyph and text
                m.rect(X(vv) + 3, cy - 9, min(gx + 14 + tw(ptxt, S_BODY, True) + 4, BX0 + BXW - 1) - X(vv) - 3, 18, PANEL, 1, "none", 0, 2)
            m.add(glyph(shp, gx, cy, col, 6))
            m.text(gx + 14, cy + 5, ptxt, S_BODY, col, "start", 800)
            m.y = cy + 20
    axis()
    m.y += 8
    m.para(note, S_MIN, MUTED, 400, adv=18, gap=6)
    return finish(m, "market-adjacent-demand", lang, title, desc, cap, status)


# ===================================================================================================
# 10. market-direction-balance
def fig_balance(lang):
    T = tt(lang)
    ctx = Ctx()
    en = page_sections("DIRECTION_DEBATES", "en")
    ru = page_sections("DIRECTION_DEBATES", lang) if lang == "ru" else en
    if [s[0] for s in en] != [s[0] for s in ru]:
        raise SystemExit("DIRECTION_DEBATES: EN and RU headings differ")
    rows = []
    for (num, _, body), (_, title_, _) in zip(en, ru):
        parts = {}
        for blk in re.split(r"^### ", body, flags=re.M)[1:]:
            parts[blk.split("\n")[0].strip()] = blk
        if not {"For", "Against", "Reading"} <= set(parts):
            raise SystemExit("DIRECTION_DEBATES section %s lacks For / Against / Reading" % num)
        op = "\n".join(l for l in parts["Reading"].split("\n") if re.match(r"- \*\*(The rows cannot decide|Next steps):\*\*", l))
        if not op:
            raise SystemExit("DIRECTION_DEBATES section %s: no 'The rows cannot decide' / 'Next steps' lines" % num)
        f, a, o = (cited_ids(ctx, parts["For"]), cited_ids(ctx, parts["Against"]), cited_ids(ctx, op))
        pl = [i for i in cited_ids(ctx, body) if i in PLY]
        rows.append(dict(num=num.rstrip("."), name=title_, f=len(f), a=len(a), o=len(o), pl=len(pl),
                         kn=sum(PLY[i]["outcome"] != "unknown" for i in pl)))
    nf, na = sum(r["f"] for r in rows), sum(r["a"] for r in rows)
    more_f = sum(r["f"] > r["a"] for r in rows)
    more_a = sum(r["a"] > r["f"] for r in rows)
    even = len(rows) - more_f - more_a
    take = T("%d directions: %d register rows cited under For and %d under Against (per direction, summed). For has more rows in %d directions, Against in %d, equal in %d. A count of citations is not a measure of the strength of an argument.",
             "%d направлений: под «За» процитировано %d строк реестров, под «Против» - %d (по направлениям, суммой). Больше строк у «За» в %d направлениях, у «Против» - в %d, поровну - в %d. Число ссылок не мера силы довода.") % (
        len(rows), nf, na, more_f, more_a, even)
    mx = max(max(r["f"], r["a"], r["o"]) for r in rows)
    cap = cap4(ctx, lang, "register ids cited on DIRECTION_DEBATES.md under For, Against and in the rows-cannot-decide and next-steps lines of Reading, counted once per direction and side",
               "id строк реестров, процитированные в DIRECTION_DEBATES.md в блоках «За», «Против» и в строках «Что строки решить не позволяют» и «Следующие шаги» раздела «Разбор», по одному разу на направление и сторону",
               lambda i: i in PLY, True)
    cap = {k: v.replace("(ids ", "(player rows ").replace("(id ", "(строки игроков ") for k, v in cap.items()}
    status = status_counts(ctx, lang)
    desc = T("Per direction, register rows cited under For, under Against and as open items. ", "По направлениям: строки реестров под «За», под «Против» и среди открытых вопросов. ") + "; ".join(
        "%s: %d / %d / %d" % (r["name"], r["f"], r["a"], r["o"]) for r in rows) + ". " + take
    title = T("Direction debates: register rows cited per side", "Дебаты: строки реестров по сторонам")
    m = M()
    m.header(T("DEBATES", "ДЕБАТЫ"), title, T("Distinct ids cited per direction on the debates page (rows)", "Разные id, процитированные по направлениям (строк)"), take)
    sw_ = lambda col: lambda cx, cy: "<rect x='%.1f' y='%.1f' width='13' height='13' rx='2' fill='%s' fill-opacity='0.9'/>" % (cx - 6.5, cy - 6.5, col)
    legend_rows(m, [(sw_(GREEN), T("For: rows cited", "За: процитировано строк")),
                    (sw_(AMBER), T("Against: rows cited", "Против: процитировано строк")),
                    (sw_(BLUE), T("Open: rows named in cannot-decide and next steps", "Открыто: строки в «не позволяют решить» и «шагах»"))])
    m.y += 6
    CX = MW / 2
    HALF = 196
    SC = (HALF - 30) / float(mx)
    m.text(CX, m.y + 14, T("◄ For | Against ►", "◄ За | Против ►"), S_MIN, MUTED, "middle")
    m.y += 24
    y_grid0 = m.y
    for k, r in enumerate(rows):
        y0 = m.y
        m.y += 6
        m.para("%s. %s" % (r["num"], r["name"]), S_BODY, INK, 400, MX + 8, CW - 16)
        cy = m.y + 12
        wf, wa, wo = r["f"] * SC, r["a"] * SC, r["o"] * SC
        m.rect(CX - wf, cy - 9, wf, 18, GREEN, 0.9, rx=2)
        m.line(CX, cy - 13, CX, cy + 13, LINE, 1, 0.9)
        m.rect(CX, cy - 9, wa, 18, AMBER, 0.9, rx=2)
        m.text(CX - wf - 6, cy + 5, str(r["f"]), S_BODY, INK, "end", 700)
        m.text(CX + wa + 6, cy + 5, str(r["a"]), S_BODY, INK, "start", 700)
        m.y = cy + 16
        cy2 = m.y + 12
        m.text(MX + 8, cy2 + 5, T("open", "открыто"), S_SMALL, MUTED)
        ox = MX + 8 + tw(T("open", "открыто"), S_SMALL) + 10
        m.rect(ox, cy2 - 9, wo, 18, BLUE, 0.9, rx=2)
        m.text(ox + wo + 6, cy2 + 5, str(r["o"]), S_BODY, INK, "start", 700)
        m.y = cy2 + 14
        m.para("%s: %s · %s: %s" % (T("player rows", "строк игроков"), r["pl"] if r["pl"] else "0", T("outcome known", "исход известен"),
                                    r["kn"] if r["pl"] else "-"), S_SMALL, INK if r["pl"] else MUTED, 400, MX + 8, CW - 16)
        m.y += 6
        if k % 2 == 0:
            m.rect(MX, y0, CW, m.y - y0, INK, 0.035, rx=4)
    return finish(m, "market-direction-balance", lang, title, desc, cap, status)


# ===================================================================================================
# 11. market-claim-check-results
def fig_claim_matrix(lang):
    T = tt(lang)
    ctx = Ctx()
    for i in CLM:
        ctx.g(i)
    for r in CLM.values():
        for j in re.findall(r"R\d+-[PGV]?\d+|D\d+|S\d+", r["check_rows"]):
            ctx.g(j)
    stats = []
    for r in CLM.values():
        if r["repo_status"] not in stats:
            stats.append(r["repo_status"])
    for s in stats:
        if s not in STATUS_RU:
            raise SystemExit("repo_status %r has no Russian wording in STATUS_RU" % s)
    stats.sort(key=lambda s: (-len([1 for r in CLM.values() if r["repo_status"] == s]), s))
    cell = {(s, k): [i for i, r in CLM.items() if r["repo_status"] == s and r["check_result"] == k] for s in stats for k in md.CHECK_RESULTS}
    colsum = {k: sum(len(cell[(s, k)]) for s in stats) for k in md.CHECK_RESULTS}
    n = len(CLM)
    take = T("%d repository claims: %s. Of the %d claims the repository presents as sourced, %d are consistent, %d unconfirmed and %d contradicted; %d judgement and model claims are not_checked. A check result compares a claim with register rows; it does not rate the project.",
             "%d заявлений репозитория: %s. Из %d заявлений, представленных как подтверждённые источником, consistent - %d, unconfirmed - %d, contradicted - %d; суждения и модельные строки (%d) имеют not_checked. Результат проверки сравнивает заявление со строками реестров и не оценивает проект.") % (
        n, ", ".join("%s %d" % (term(k, lang), colsum[k]) for k in md.CHECK_RESULTS if colsum[k]),
        len([i for i, r in CLM.items() if r["repo_status"] == "presented as sourced"]),
        len(cell[("presented as sourced", "consistent")]), len(cell[("presented as sourced", "unconfirmed")]), len(cell[("presented as sourced", "contradicted")]),
        sum(len(cell[(s, "not_checked")]) for s in stats if s in ("judgement", "model")))
    cols = list(md.CHECK_RESULTS)
    cap = cap4(ctx, lang, "the %d rows of MARKET_REPO_CLAIMS.csv, by repo_status and check_result" % n,
               "%d строк MARKET_REPO_CLAIMS.csv по repo_status и check_result" % n, lambda i: i in CLM)
    status = ("Status - repo_status and check_result are the registers' own words; a check compares a claim with register rows, it is not a valuation."
              if lang == "en" else "Статус - repo_status и check_result даны словами реестра; проверка сравнивает заявление со строками реестров, а не оценивает стоимость.")
    desc = T("Repository claims by status in the repository and by check result. ", "Заявления репозитория по статусу в репозитории и по результату проверки. ") + "; ".join(
        "%s: %s" % (s if lang == "en" else STATUS_RU[s], ", ".join("%s %s" % (k, "+".join(cell[(s, k)])) for k in cols if cell[(s, k)])) for s in stats) + ". " + take
    title = T("Repository claims: status stated against check result", "Заявления репозитория: статус и проверка")
    m = M()
    m.header(T("CLAIM CHECKS", "ПРОВЕРКА ЗАЯВЛЕНИЙ"), title, T("Claim ids; one card per repo_status, the lines inside it are check_result", "Id заявлений; карточка - repo_status, строки внутри - check_result"), take)
    m.para(T("repository's own status", "статус в репозитории"), S_MIN, MUTED, 400, adv=18, gap=4)
    for k_, s in enumerate(stats):
        tok = m.panel_open()
        total = sum(len(cell[(s, k)]) for k in cols)
        m.para("%s (%d)" % (STATUS_EN.get(s, s) if lang == "en" else STATUS_RU[s], total), 16, INK, 700, PX, PW, adv=22, gap=6)
        for k in cols:
            ids = cell[(s, k)]
            m.add(glyph("square", PX + 8, m.y + 10, CHECK_COL[k], 6, k == "not_checked"))
            m.text(PX + 24, m.y + 15, term(k, lang), S_BODY, INK, "start", 700)
            if not ids:
                m.text(PX + PW, m.y + 15, "0", S_BODY, MUTED, "end", 400)
                m.y += 26
                continue
            m.text(PX + PW, m.y + 17, str(len(ids)), 20, CHECK_COL[k], "end", 800)
            m.y += 24
            m.para(", ".join(ids), S_SMALL, MUTED, 400, PX + 24, PW - 24, gap=6)
        m.panel_close(tok)
    m.line(MX, m.y, MW - MX, m.y, LINE, 1, 0.9)
    m.y += 10
    m.para(T("all %d claims" % n, "все %d заявлений" % n), S_BODY, INK, 700, gap=4)
    for k in cols:
        m.add(glyph("square", MX + 8, m.y + 10, CHECK_COL[k], 6, k == "not_checked"))
        m.text(MX + 24, m.y + 15, term(k, lang), S_BODY, INK, "start", 700)
        m.text(MW - MX, m.y + 17, str(colsum[k]), 20, CHECK_COL[k], "end", 800)
        m.y += 28
    return finish(m, "market-claim-check-results", lang, title, desc, cap, status)


FIGS = [fig_claims, fig_cocoa, fig_spread, fig_anchors, fig_cultured, fig_defense, fig_outcomes, fig_demand, fig_deals,
        fig_balance, fig_claim_matrix]


def build():
    written = []
    for fn in FIGS:
        for lang in LANGS:
            rel = fn(lang)
            written.append(rel)
    tool = RSVG if os.path.exists(RSVG) else None
    if not tool:
        raise SystemExit("rsvg-convert not found")
    out = []
    for rel in written:
        src = os.path.join(ROOT, rel)
        dst = src[:-4] + ".png"
        r = subprocess.run([tool, "-w", "960", "-o", dst, src], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("rsvg-convert failed for %s: %s" % (rel, r.stderr))
        out += [rel, rel[:-4] + ".png"]
    return out


if __name__ == "__main__":
    for p in build():
        print("wrote", p)
