#!/usr/bin/env python3
"""Phone (portrait, viewBox 0 0 480 H) variants of eleven market figures, EN + RU, SVG + PNG twins.

    python3 tools/mobile_market_figs_b.py

Figures: market-evidence-coverage, market-funding-routes, market-gaps-and-verification, market-horizon,
market-lucid-dream-research, market-nft-volume, market-opposing-views, market-opposing-views-positions,
market-outcome-coverage, market-platform-rules, market-regulatory-gates.

Every number, id, status and wording is read from the registers by the same code as the desktop figure
(tools/gen_market_figures.py, imported; its main() is guarded, importing it draws nothing). This module
holds only the one-column layout. Output: docs/assets/market/<stem>-mobile.<lang>.svg|png.
figures_manifest.json is not touched.
"""
import datetime as _dt
import math
import os
import re
import subprocess
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_market_figures as G  # noqa: E402
from svgkit import (  # noqa: E402
    ROOT, FONT, INK, MUTED, LINE, PANEL, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, BG0, Canvas, esc, text_width, wrap as _wrap, fit,
)

W = 480
MX = 16                      # side margin
CW = W - 2 * MX              # 448: the readable column
S_TITLE, S_BODY, S_SMALL, S_MIN = 22, 16, 15, 15   # typography 03: phone body 16, floor 15 (12.2 px at 390)
FRAME_L, FRAME_R = 8, 470    # build-time frame check: no text may start before 8 or end beyond 470
OUT = G.OUT
tt = G.tt


# ---------------------------------------------------------------------------------------------------
# page kit
NB_ = "\u00a0"
_STATS = sorted(G.STATUS_WORD, key=len, reverse=True)
_STAT_MULTI = re.compile("|".join(re.escape(x) for x in sorted(_STATS + list(G.RU_GLUE), key=len, reverse=True) if " " in x or "-" in x))
_STAT_CNT = re.compile(r"(?<=\d) (?=(?:%s)(?![\w-]))" % "|".join(re.escape(x) for x in _STATS))


def wrap(s, size, width, bold=False):
    """svgkit.wrap, but a status token and a count with its status word ('17 VERIFIED') never break."""
    s = G.loc(s)
    s = _STAT_CNT.sub(NB_, _STAT_MULTI.sub(lambda mo: mo.group(0).replace(" ", NB_), s))
    out = []
    for ln in _wrap(s, size, width, bold):
        out.append(ln.replace(NB_, " "))
    return out


def check_frame(svg, name):
    """Build-time check: no text element may start before FRAME_L or end beyond FRAME_R."""
    for mo in re.finditer(r"<text\b([^>]*)>(.*?)</text>", svg, re.S):
        at, body = mo.groups()
        g = lambda k, d=None: (re.search(k + r"='([^']*)'", at) or [None, d])[1]
        x, size, anc = float(g("x")), float(g("font-size")), g("text-anchor", "start")
        sp = float(g("letter-spacing", 0))
        txt = re.sub(r"<[^>]+>", "", body).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        w = text_width(txt, size, int(g("font-weight", 400)) >= 600) + sp * len(txt)
        x0, x1 = {"start": (x, x + w), "end": (x - w, x), "middle": (x - w / 2, x + w / 2)}[anc]
        if x0 < FRAME_L or x1 > FRAME_R:
            raise SystemExit("TEXT OUTSIDE THE FRAME in %s (%.0f..%.0f, allowed %d..%d): %r" % (name, x0, x1, FRAME_L, FRAME_R, txt))


class Page:
    """Fragments of one SVG. y is the top of the next block; every drawing call returns the new y."""

    def __init__(self):
        self.o = []

    def add(self, frag):                       # lets the generator's rect / line / glyph helpers draw here
        self.o.append(frag)

    def put(self, x, y, s, size=S_BODY, fill=INK, anchor="start", weight=400, box=None, spacing=0):
        """One line of text with its baseline at y; aborts when it does not fit (nothing is ever cut)."""
        s = G.loc(s)
        if size < S_MIN:
            raise SystemExit("font below minimum: %r" % s)
        if box is None:
            box = (W - MX - x) if anchor == "start" else (x - MX) if anchor == "end" else 2 * min(x - MX, W - MX - x)
        fit(s, size, box, weight >= 600, spacing)
        ls = " letter-spacing='%s'" % spacing if spacing else ""
        self.o.append("<text x='%.1f' y='%.1f' font-family=\"%s\" font-size='%s' fill='%s' text-anchor='%s' "
                      "font-weight='%s'%s>%s</text>" % (x, y, FONT, size, fill, anchor, weight, ls, esc(s)))

    def para(self, y, s, size=S_BODY, fill=INK, weight=400, x=MX, width=CW, adv=None, gap=0):
        """Wrapped paragraph from the top y; returns the y after it (+gap)."""
        adv = adv or round(size * 1.38)
        for ln in wrap(s, size, width, weight >= 600):
            self.put(x, y + size + (adv - size) / 2 - 2, ln, size, fill, "start", weight, box=width)
            y += adv
        return y + gap

    def height(self, s, size=S_BODY, weight=400, width=CW, adv=None):
        return len(wrap(s, size, width, weight >= 600)) * (adv or round(size * 1.38))

    def rect(self, x, y, w, h, fill, op=1.0, stroke="none", sw=1.6, rx=3, dash=None):
        G.rect(self, x, y, w, h, fill, op, stroke, sw, rx, dash)

    def line(self, x1, y1, x2, y2, col=LINE, w=1, op=0.6, dash=None):
        G.line(self, x1, y1, x2, y2, col, w, op, dash)

    def glyph(self, kind, cx, cy, col, r=6, hollow=False):
        self.add(G.glyph(kind, cx, cy, col, r, hollow))

    def stripe(self, y, h):
        self.rect(MX - 4, y, CW + 8, h, INK, 0.035, rx=4)

    def legend(self, y, items, size=S_SMALL, adv=24):
        """items: [(shape or None, colour, hollow, label)]; flows over lines; returns y after."""
        x = MX
        for it in items:
            shape, col, hollow, lab = it[:4]
            pat = it[4] if len(it) > 4 else None
            w = 22 + text_width(lab, size) + 18
            if x > MX and x + w - 18 > MX + CW:
                x = MX
                y += adv
            if shape == "bar":
                self.rect(x, y + 4, 14, 12, col, 0.0 if hollow else 0.9, col, 1.4 if hollow else 1, 2, "3 2" if hollow else None)
                if pat:
                    self.add("<rect x='%.1f' y='%.1f' width='14' height='12' rx='2' fill='url(#stripe)'/>" % (x, y + 4))
            elif shape:
                self.glyph(shape, x + 7, y + 10, col, 6, hollow)
            self.put(x + 22, y + 15, lab, size, INK, box=MX + CW - x - 22)
            x += w
        return y + adv

    def header(self, tag, title, sub, take, take_col=INK):
        """Tag, title (20, bold), subtitle and the one-line takeaway; returns y."""
        self.put(MX, 26, tag, S_MIN, TEAL, "start", 700, spacing=1.2)
        y = self.para(36, title, S_TITLE, INK, 700, adv=26)
        y = self.para(y + 2, sub, S_SMALL, MUTED, adv=19)
        self.line(MX, y + 8, W - MX, y + 8, LINE, 1, 0.9)
        return self.para(y + 18, take, S_BODY, take_col, 700, adv=21, gap=10)

    def footer(self, y, cap_text, status):
        """One short muted source line in the picture; the full caption and the status line go to <desc>."""
        self.line(MX, y, W - MX, y, LINE, 1, 0.9)
        lang = "ru" if cap_text.startswith("Источник") else "en"
        y = self.para(y + 12, G.short_source(cap_text, lang, CW, S_MIN), S_MIN, MUTED, adv=18)
        self.desc_tail = "%s %s" % (cap_text, status)
        return y + 12

    def save(self, stem, lang, y_end, title, desc):
        H = int(math.ceil(y_end))
        if getattr(self, "desc_tail", None):
            desc = "%s %s" % (desc, self.desc_tail)
        cv = Canvas(W, H, title, desc)
        cv.o += self.o
        rel = "%s/%s-mobile.%s.svg" % (OUT, stem, lang)
        check_frame("\n".join(self.o), rel)
        cv.save(rel)
        return rel


STRIPE_DEF = ("<defs><pattern id='stripe' width='6' height='6' patternUnits='userSpaceOnUse' patternTransform='rotate(45)'>"
              "<line x1='0' y1='0' x2='0' y2='6' stroke='%s' stroke-opacity='0.55' stroke-width='2'/></pattern></defs>" % BG0)


def capfoot(P, y, ctx, lang, cap=None, status=None):
    if cap is None or status is None:
        c0, s0 = G.captions(ctx, lang)
        cap, status = cap or c0, status or s0
    return P.footer(y, cap[lang], status), cap


def stacked_rows(P, y, rows, scale_max, top_hint=None):
    """rows: dict(name, right, segs=[(n, col, hollow)], counts=[(shape, col, n)] or None, tier=None).
    Name and total on top, a stacked bar scaled to scale_max below, then the per-category counts."""
    for k, r in enumerate(rows):
        rw = text_width(r["right"], S_BODY, True) + 12
        nl = wrap(r["name"], S_BODY, CW - rw, False)
        h = 8 + 21 * len(nl) + 22 + 4 + (22 if r.get("counts") else 0)
        if k % 2 == 0:
            P.stripe(y, h)
        yy = y + 8
        for ln in nl:
            P.put(MX, yy + 15, ln, S_BODY, INK)
            yy += 21
        P.put(W - MX, y + 8 + 15, r["right"], S_BODY, INK, "end", 700, box=rw)
        x = MX
        BW = CW                                            # counts go on their own line under the bar
        for sg in r["segs"]:
            n, col, hollow = sg[:3]
            stripe = len(sg) > 3 and sg[3]
            lab = len(sg) > 4 and sg[4]
            if not n:
                continue
            w_ = n / scale_max * BW
            P.rect(x, yy + 3, w_, 14, col, 0.0 if hollow else 0.92, col, 1.4 if hollow else 0, 2, "3 2" if hollow else None)
            if stripe:
                P.add("<rect x='%.1f' y='%.1f' width='%.1f' height='14' rx='2' fill='url(#stripe)'/>" % (x, yy + 3, w_))
            if lab and w_ >= 17:
                P.put(x + w_ / 2, yy + 15, str(n), S_MIN, BG0 if not hollow else INK, "middle", 800, box=w_)
            x += w_
        if r.get("counts"):
            cx, step = MX + 4, CW / len(r["counts"])
            for shape, col, n in r["counts"]:
                P.glyph(shape, cx + 6, yy + 22 + 10, col, 5)
                P.put(cx + 18, yy + 22 + 15, str(n), S_SMALL, INK if n else MUTED, "start", 700 if n else 400, box=step - 24)
                cx += step
            yy += 22
        yy += 22
        y += h
    return y


# ---------------------------------------------------------------------------------------------------
# 1. evidence coverage
def fig_coverage(lang):
    T = tt(lang)
    ctx = G.Ctx()
    for i in G.FIG:
        ctx.g(i)
    cnt = {r["market_id"]: Counter() for r in G.REG}
    for f in G.FIG.values():
        k = f["status"] if f["status"] in ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE") else "other"
        cnt[f["market_id"]][k] += 1
    tot = {m: sum(c.values()) for m, c in cnt.items()}
    nm = lambda m: G.REG_BY[m]["name_en" if lang == "en" else "name_ru"]
    groups = []
    for g, lab in (("vertical", T("TARGET VERTICALS", "ЦЕЛЕВЫЕ ВЕРТИКАЛИ")),
                   ("ecosystem", T("ECOSYSTEM DIRECTIONS", "НАПРАВЛЕНИЯ ЭКОСИСТЕМЫ"))):
        ms = sorted([r["market_id"] for r in G.REG if r["group"] == g], key=lambda m: (-tot[m], nm(m)))
        groups.append((lab, ms))
    top = max(tot, key=lambda m: tot[m])
    low = min(tot, key=lambda m: tot[m])
    no_ver = sum(1 for m in tot if cnt[m]["VERIFIED"] == 0)
    n_mk = len(G.REG)
    maxtot = tot[top]
    take = T("Evidence is thickest for %s (%d figures) and thinnest for %s (%d); %d of %d markets have no VERIFIED figure.",
             "Больше всего данных по рынку «%s» (%d), меньше всего — по рынку «%s» (%d); "
             "у %d из %d рынков нет ни одной цифры со статусом VERIFIED.")
    keep = lambda m: (G.lower_name(nm(m)) if lang == "en" else nm(m))
    take = take % (keep(top), tot[top], keep(low), tot[low], no_ver, n_mk)
    if no_ver == 0:
        take = take.split("; ")[0] + T("; every one of the %d markets has at least one VERIFIED figure.",
                                       "; у каждого из %d рынков есть хотя бы одна цифра со статусом VERIFIED.") % n_mk
    dates = sorted({f["retrieved_date"] for f in G.FIG.values()})
    cap = {"en": "Source: MARKET_SOURCE_CACHE.csv, all %d rows (the publisher is named in each row) and MARKET_REGISTRY.csv; retrieved %s." % (
               len(G.FIG), G.fmt_dates(dates, "en")),
           "ru": "Источник: MARKET_SOURCE_CACHE.csv, все %d строк (издатель указан в каждой строке) и MARKET_REGISTRY.csv; получено %s." % (
               len(G.FIG), G.fmt_dates(dates, "ru"))}
    status = T("Status - figures counted by their own status: VERIFIED %d, SECONDARY %d, THIRD-PARTY ESTIMATE %d, other %d.",
               "Статус - цифры сгруппированы по собственному статусу: VERIFIED %d, SECONDARY %d, THIRD-PARTY ESTIMATE %d, прочее %d.") % (
        sum(c["VERIFIED"] for c in cnt.values()), sum(c["SECONDARY"] for c in cnt.values()),
        sum(c["THIRD-PARTY ESTIMATE"] for c in cnt.values()), sum(c["other"] for c in cnt.values()))
    ver_total = sum(c["VERIFIED"] for c in cnt.values())
    desc = T("Evidence coverage for %d markets: %d register figures in total, of which %d VERIFIED. %s",
             "Покрытие данными по %d рынкам: всего %d цифр в реестре, из них %d со статусом VERIFIED. %s") % (
        n_mk, len(G.FIG), ver_total, take)
    title = T("How much evidence each market has", "Сколько данных собрано по каждому рынку")
    P = Page()
    y = P.header(T("SOURCED FIGURES BY STATUS", "ЦИФРЫ ПО СТАТУСАМ"), title,
                 T("Register figures per market by status (count; %d in all)", "Цифры реестра по рынкам и статусам (штук; всего %d)") % len(G.FIG), take)
    oth = ", ".join(sorted({f["status"] for f in G.FIG.values()} - {k for k, _, _ in G.CAT}))
    y = P.legend(y, [(shp, col, False, "%s: %d" % (G.sword(key, lang) if key != "other" else T("other (%s)", "прочее (%s)") % oth,
                                                   sum(cc[key] for cc in cnt.values())))
                     for key, shp, col in G.CAT])
    y += 4
    P.put(MX, y + 14, T("market · stacked bar · count per status, tier, total", "рынок · столбик · счёт по статусам, уровень, всего"),
          S_MIN, MUTED, box=CW)
    y += 26
    for lab, ms in groups:
        P.put(MX, y + 20, "%s (%d)" % (lab, len(ms)), S_BODY, TEAL, "start", 800, box=CW, spacing=0.5)
        y += 30
        rows = []
        for m in ms:
            tier = G.REG_BY[m]["tier"]
            rows.append(dict(name=nm(m), right=str(tot[m]),
                             segs=[(cnt[m][key], col, False) for key, shp, col in G.CAT],
                             counts=[(shp, col, cnt[m][key]) for key, shp, col in G.CAT],
                             tier={"core": T("core", "ядро"), "context": T("context", "контекст")}[tier], tier_core=tier == "core"))
        y = stacked_rows(P, y, rows, maxtot) + 6
    y, cap = capfoot(P, y + 4, ctx, lang, cap, status)
    return P.save("market-evidence-coverage", lang, y, title, desc), ctx, cap


# ---------------------------------------------------------------------------------------------------
# panel items (funding routes): the desktop item dicts drawn in one column
PAD = 12


def item_draw(P, y, it, vmax, bw_text_pad=None):
    x0, inner = MX + PAD, CW - 2 * PAD
    t = it["t"]
    if t == "num":
        y = P.para(y, it["label"], S_BODY, INK, 700, x=x0, width=inner)
        P.put(x0, y + 26, it["txt"], 26, it.get("col", TEAL), "start", 800, box=inner)
        y += 36
        return P.para(y, it["sub"], S_MIN, MUTED, x=x0, width=inner, adv=18, gap=4)
    if t == "fact":
        y = P.para(y, it["label"], S_BODY, INK, 700, x=x0, width=inner)
        if it["txt"]:
            y = P.para(y, it["txt"], S_BODY, it.get("col", TEAL), 600, x=x0, width=inner)
        return P.para(y, it["sub"], S_MIN, MUTED, x=x0, width=inner, adv=18, gap=4)
    if t == "hbar":
        y = P.para(y, it["label"], S_BODY, INK, 700, x=x0, width=inner)
        y = P.para(y, it["sub"], S_MIN, MUTED, x=x0, width=inner, adv=18)
        tw = text_width(it["txt"], S_BODY, True) + 12
        wpx = max(it["val"] / vmax * (inner - tw), 3)
        P.rect(x0, y + 2, wpx, 20, TEAL, 0.9, TEAL, 1, 4)
        P.put(x0 + wpx + 8, y + 18, it["txt"], S_BODY, TEAL, "start", 700, box=inner - wpx - 8)
        return y + 32
    return P.para(y, it["s"], S_SMALL, it.get("col", MUTED), it.get("w", 400), x=x0, width=inner, adv=19, gap=4)


def item_height(it):
    probe = Page()
    return item_draw(probe, 0, it, 100) - 0


def panel(P, y, title, unit, items, vmax):
    probe = Page()
    yy = probe.para(PAD + 4, title, S_BODY + 2, INK, 700, x=MX + PAD, width=CW - 2 * PAD, adv=24)
    yy = probe.para(yy, unit, S_MIN, MUTED, x=MX + PAD, width=CW - 2 * PAD, adv=18, gap=6)
    for it in items:
        yy = item_draw(probe, yy, it, vmax) + 4
    h = yy + PAD - 4
    P.rect(MX, y, CW, h, PANEL, 1, LINE, 1.4, 14)
    yy = P.para(y + PAD + 4, title, S_BODY + 2, INK, 700, x=MX + PAD, width=CW - 2 * PAD, adv=24)
    yy = P.para(yy, unit, S_MIN, MUTED, x=MX + PAD, width=CW - 2 * PAD, adv=18, gap=6)
    for it in items:
        yy = item_draw(P, yy, it, vmax) + 4
    return y + h + 12


def capture_frame(fn, lang):
    """Run a desktop figure builder up to its figure_frame call and keep the panels, takeaway and status."""
    got = {}
    orig = G.figure_frame

    def fake(lang_, title, sub, tag, take, take_col, rows, ctx, status, desc_extra=""):
        got.update(title=title, sub=sub, tag=tag, take=take, take_col=take_col, rows=rows, ctx=ctx, status=status)
        return None, ctx, None
    G.figure_frame = fake
    try:
        fn(lang)
    finally:
        G.figure_frame = orig
    return got


def fig_funding(lang):
    d = capture_frame(G.fig_funding, lang)
    P = Page()
    y = P.header(d["tag"], d["title"], d["sub"], d["take"], d["take_col"])
    for row in d["rows"]:
        for p in row:
            y = panel(P, y, p["title"], p["unit"], p["items"], p.get("vmax", 1))
    y, cap = capfoot(P, y + 2, d["ctx"], lang, None, d["status"])
    desc = "%s. %s" % (d["title"], d["take"])
    return P.save("market-funding-routes", lang, y, d["title"], desc), d["ctx"], cap


# ---------------------------------------------------------------------------------------------------
# 3. gaps and verification
def fig_gaps(lang):
    T = tt(lang)
    ctx = G.Ctx()
    for i in G.GAP:
        ctx.g(i)
    per = {}
    for r in G.GAP.values():
        per.setdefault(r["market_id"], Counter())[G.gap_class(r["result"])] += 1
    tot = {m: sum(c.values()) for m, c in per.items()}
    nm = lambda m: T("all markets (cross-cutting claims)", "все рынки (сквозные заявления)") if m == "all" else G.rname(m, lang)
    order = sorted(tot, key=lambda m: (-tot[m], nm(m)))
    allc = Counter()
    for c_ in per.values():
        allc.update(c_)
    others = sorted({r["result"] for r in G.GAP.values() if G.gap_class(r["result"]) == "other"})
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
    groups = [(k, kind) for k in rounds for kind in ("fig", "view") if any(r["rnd"] == k and r["kind"] == kind for r in VL)]
    cnt = lambda pred, gk: sum(1 for r in VL if (r["rnd"], r["kind"]) == gk and pred(r))
    corr = Counter()
    for r in VL:
        if "corrected:" in r["action"]:
            corr.update(x.strip() for x in re.sub(r"\(.*?\)", "", r["action"].split("corrected:")[1]).split(","))
    rows = []
    expl = {
        "CONFIRMED": T("value and quote found at the cited source", "значение и цитата найдены в указанном источнике"),
        "CONFIRMED_WITH_CORRECTION": T("figure kept; a descriptive field corrected, most often %s", "цифра сохранена; исправлено описательное поле, чаще всего %s") % ", ".join(
            "%s (%d)" % (T(k, G.FIELD_RU.get(k, k)), n) for k, n in corr.most_common(3) if k),
        "SOURCE_UNREACHABLE": T("the checker could not read the source; in round 3 such rows were re-read in a browser, outcomes below",
                                "проверяющий не смог прочитать источник; в раунде 3 такие строки перечитаны в браузере, итоги ниже"),
        "NOT_PRIMARY": T("figure present, but the source is not primary", "цифра есть, но источник не первичный"),
        "VALUE_MISMATCH": T("the number at the source differs from the row", "число в источнике отличается от строки"),
        "SCOPE_MISMATCH": T("the row did not match its source text", "строка не соответствует тексту источника"),
        "QUOTE_NOT_FOUND": T("the quoted sentence was not found in the source", "цитата в источнике не найдена")}
    for v in G.VORDER:
        if not any(r["verdict"] == v for r in VL):
            continue
        rows.append((v, expl[v], (lambda v: lambda r: r["verdict"] == v)(v), G.VCOL[v], 0))
        if v == "SOURCE_UNREACHABLE":
            outs = Counter(r["reread"] for r in VL if r["verdict"] == v)
            for o in [x for x in G.VORDER if outs[x]] + ([None] if outs[None] else []):
                lab = (T("→ browser re-read: %s", "→ перечитано: %s") % o) if o else T("→ no browser re-read recorded", "→ перечитывание в браузере не записано")
                rows.append((lab, "", (lambda o: lambda r: r["verdict"] == "SOURCE_UNREACHABLE" and r["reread"] == o)(o), G.VCOL.get(o, MUTED), 1))
    act_rows = [("kept", T("kept in the register", "оставлено в реестре"), T("status kept, or kept with a corrected field", "статус сохранён или исправлено поле"), GREEN),
                ("downgraded", T("downgraded to SECONDARY", "понижено до SECONDARY"), "", AMBER),
                ("removed", T("removed from the register", "исключено из реестра"), T("duplicates, unrelated keyword hits and mismatches; ids are in the log", "дубликаты, посторонние совпадения и расхождения; id - в журнале"), G.RED)]
    n_fig = sum(1 for r in VL if r["kind"] == "fig")
    ok_fig = sum(1 for r in VL if r["kind"] == "fig" and r["verdict"] == "CONFIRMED")
    su = [r for r in VL if r["verdict"] == "SOURCE_UNREACHABLE" and r["rnd"] == max(rounds)]
    su_ok = sum(1 for r in su if r["reread"] in ("CONFIRMED", "CONFIRMED_WITH_CORRECTION"))
    n_rem = sum(1 for r in VL if r["act"] == "removed")
    ks = [k for k, _ in G.GAP_CLASSES if k != "other" and allc[k]]
    take = T("The gap register holds %d rows (%d markets plus cross-cutting claims): %s. Verification ran in %d rounds: of %d figure checks %d were CONFIRMED; of %d round-%d sources the checker could not read, %d were confirmed on a browser re-read; %d rows were removed. The %d checks of sourced positions are counted apart.",
             "В реестре пробелов %d строк (%d рынков и сквозные заявления): %s. Проверка шла в %d раунда: из %d проверок цифр %d CONFIRMED; из %d источников раунда %d, которые проверяющий не смог прочитать, %d подтверждены при перечитывании в браузере; %d строк исключено. %d проверок позиций из источников посчитаны отдельно.") % (
        len(G.GAP), len([m for m in per if m != "all"]), ", ".join("%s %d" % (G.gap_word(k, lang), allc[k]) for k in ks) + ((T(", other %d", ", прочее %d") % allc["other"]) if allc["other"] else ""),
        len(rounds), n_fig, ok_fig, len(su), max(rounds), su_ok, n_rem, len(VL) - n_fig)
    used = sorted({G.FIG[r["base"]]["retrieved_date"] for r in VL if r["base"] in G.FIG} | {G.VIEW[r["base"]]["retrieved_date"] for r in VL if r["base"] in G.VIEW})
    nr = {"en": {2: "two", 3: "three", 4: "four"}, "ru": {2: "два", 3: "три", 4: "четыре"}}
    cap = {"en": "Source: MARKET_GAPS.csv, rows %s (all %d); MARKET_VERIFICATION_LOG.csv, all %d verdict rows (%s rounds); retrieved %s." % (G.idspan(list(G.GAP)), len(G.GAP), len(VL), nr["en"].get(len(rounds), len(rounds)), G.fmt_dates(used, "en")),
           "ru": "Источник: MARKET_GAPS.csv, строки %s (все %d); MARKET_VERIFICATION_LOG.csv, все %d строк вердиктов (%s раунда); получено %s." % (G.idspan(list(G.GAP)), len(G.GAP), len(VL), nr["ru"].get(len(rounds), len(rounds)), G.fmt_dates(used, "ru"))}
    status = T("Status - register bookkeeping, not market figures: gap rows counted by result; verification verdicts and actions counted as logged.",
               "Статус - учёт по реестрам, а не рыночные цифры: пробелы сосчитаны по результату; вердикты и действия проверки - как записаны в журнале.")
    title = T("What is still unknown, and how figures were checked", "Что неизвестно и как проверялись цифры")
    desc = T("Open gaps per market and verification verdicts by round. ", "Открытые пробелы по рынкам и вердикты проверки по раундам. ") + take + " " + "; ".join(
        "%s: %s" % (lab, sum(1 for r in VL if pred(r))) for lab, _, pred, _, _ in rows)
    P = Page()
    y = P.header(T("GAPS AND CHECKS", "ПРОБЕЛЫ И ПРОВЕРКИ"), title,
                 T("Top: gap rows per market. Bottom: verdicts by round", "Вверху: пробелы по рынкам. Внизу: вердикты по раундам"), take)
    # --- gaps per market
    P.put(MX, y + 18, T("GAP ROWS PER MARKET, BY RESULT", "СТРОКИ ПРОБЕЛОВ ПО РЫНКАМ И РЕЗУЛЬТАТУ"), S_MIN, TEAL, "start", 800, box=CW)
    y += 30
    leg = []
    for k, col in G.GAP_CLASSES:
        if k == "other" and not others:
            continue
        leg.append(("bar", col, k in G.GAP_HOLLOW, G.gap_word(k, lang) if k != "other" else T("other", "прочее")))
    y = P.legend(y, leg, S_SMALL, 24)
    if others:
        y = P.para(y + 2, T("other = %s", "прочее = %s") % ", ".join(G.gap_word(o, lang) for o in others), S_MIN, MUTED, adv=18, gap=6)
    mx = max(tot.values())
    grows = [dict(name=nm(m), right=str(tot[m]), segs=[(per[m][cl], col, cl in G.GAP_HOLLOW) for cl, col in G.GAP_CLASSES], counts=None) for m in order]
    y = stacked_rows(P, y, grows, mx) + 10
    # --- verification table
    P.line(MX, y, W - MX, y, LINE, 1, 0.9)
    for k, ln in enumerate(_wrap(T("VERIFICATION LOG: %s VERDICT ROWS, PER ROUND", "ЖУРНАЛ ПРОВЕРКИ: %s СТРОК ВЕРДИКТОВ ПО РАУНДАМ") % G.fnum(len(VL), lang), S_MIN, CW, True)):
        P.put(MX, y + 28, ln, S_MIN, TEAL, "start", 800, box=CW)
        y += 20 if k else 0
    y += 40
    gname = lambda gk: "%s %d %s" % (T("round", "раунд"), gk[0], T("figures", "цифры") if gk[1] == "fig" else T("positions", "позиции"))
    tmax = max([sum(1 for r in VL if pred(r)) for _, _, pred, _, _ in rows] + [sum(1 for r in VL if r["act"] == k) for k, _, _, _ in act_rows])

    def vrow(y, lab, e, pred, col, ind):
        x0 = MX + 18 * ind
        n_ = sum(1 for r in VL if pred(r))
        if not ind:
            P.rect(x0, y + 4, 12, 12, col, 0.95, "none", 1, 2)
        lx = x0 + (20 if not ind else 0)
        P.put(W - MX, y + 16, str(n_), S_BODY, G.TINT_TEXT.get(col, col), "end", 800, box=60)
        y = P.para(y + 2, lab, S_BODY if not ind else S_SMALL, INK if not ind else G.TINT_TEXT.get(col, col), 700, x=lx, width=W - MX - lx - 64, adv=20)
        P.rect(lx, y + 2, max(n_ / tmax * (W - MX - lx), 2), 10, col, 0.9, "none", 1, 2)
        y += 18
        if e:
            y = P.para(y, e, S_SMALL, MUTED, x=lx, width=W - MX - lx, adv=19)
        cells = "; ".join("%s: %s" % (gname(gk), cnt(pred, gk) or "–") for gk in groups)
        return P.para(y, cells, S_MIN, MUTED, x=lx, width=W - MX - lx, adv=18, gap=8)
    for lab, e, pred, col, ind in rows:
        y = vrow(y, lab, e, pred, col, ind)
    P.line(MX, y + 2, W - MX, y + 2, LINE, 1, 0.9)
    P.put(MX, y + 26, T("WHAT HAPPENED TO THE ROW", "ЧТО СТАЛО СО СТРОКОЙ"), S_MIN, TEAL, "start", 800, box=CW, spacing=0.4)
    y += 36
    for key, lab, e, col in act_rows:
        y = vrow(y, lab, e, (lambda key: lambda r: r["act"] == key)(key), col, 0)
    y, cap = capfoot(P, y + 4, ctx, lang, cap, status)
    return P.save("market-gaps-and-verification", lang, y, title, desc), ctx, cap


# ---------------------------------------------------------------------------------------------------
# 4. horizon
def fig_horizon(lang):
    T = tt(lang)
    ctx = G.Ctx()
    today = max(_dt.date.fromisoformat(r["retrieved_date"]) for r in G.FIG.values())
    ev = []
    for lane, kind, ids, field, idx, en, ru in G.HORIZON:
        rs = [ctx.g(i) for i in ids]
        if any(r["basis"] in ("forecast", "market_size_estimate") for r in rs):
            raise SystemExit("horizon: forecast rows are not drawn (%s)" % ids)
        e = dict(lane=lane, kind=kind, rs=rs, label=T(en, ru), prop="(proposal)" in en, id0=rs[0]["id"], id1=rs[0]["id"])
        if kind == "span":
            ys = [int(y) for y in re.findall(r"\b(20\d\d)\b", rs[0][field])[:2]]
            e["d0"], e["d1"] = _dt.date(ys[0], 1, 1), _dt.date(ys[1], 12, 31)
            e["dtxt"] = "%d-%d" % (ys[0], ys[1])
        elif kind == "cluster":
            ds = []
            for r in rs:
                d_ = G.find_dates(re.search(r"closes ([^;.]*)", r["value_text"] + " " + r["metric"]).group(1))
                if len(d_) != 1:
                    raise SystemExit("horizon: a closing date is missing in %s" % r["id"])
                ds.append((d_[0], r["id"]))
            (e["d0"], e["id0"]), (e["d1"], e["id1"]) = min(ds), max(ds)
            e["dtxt"] = "%s - %s" % (G.ddate(e["d0"], lang), G.ddate(e["d1"], lang))
            opened = {d for r in rs for d in G.find_dates(r["period"])}
            if len(opened) != 1:
                raise SystemExit("horizon: the competitions were not read on one date: %s" % ids)
            e["label"] = e["label"].replace("{open}", G.ddate(opened.pop(), lang))
        else:
            ds = G.find_dates(rs[0][field])
            e["d0"] = e["d1"] = ds[idx]
            e["dtxt"] = G.ddate(ds[idx], lang)
        e["label"] = e["label"].replace("{y}", e["dtxt"])
        e["closed"] = [d for r in rs for v in G.VLOG.get(r["id"], []) for m in re.finditer(r"window closed on ([^,;.]*)", v["note"]) for d in G.find_dates(m.group(1))]
        e["past"] = e["d1"] < today
        ev.append(e)
    a0 = _dt.date(min(e["d0"] for e in ev if e["kind"] != "span" or e["d0"].year >= today.year).year, 7, 1)
    a0 = min(a0, _dt.date(today.year, 7, 1))
    a1 = _dt.date(max(e["d1"] for e in ev if e["kind"] != "span").year + 1, 1, 1)
    TX0, TX1 = MX + 8, W - MX - 22
    X = lambda d: TX0 + (min(max(d, a0), a1) - a0).days / float((a1 - a0).days) * (TX1 - TX0)
    for e in ev:
        st = sorted({r["status"] for r in e["rs"]})
        kind_w = {"proposal": T("proposal, not adopted", "предложение, не принято"), "span": T("years only, no day printed", "только годы, дата не напечатана"),
                  "cluster": T("%d competitions", "конкурсов: %d") % len(e["rs"])}.get(e["kind"], "")
        if e["past"]:
            kind_w = T("already applies", "уже применяется")
        if e["closed"]:
            kind_w = (kind_w + "; " if kind_w else "") + T("application window closed %s (verification log)", "приём заявок закрыт %s (журнал проверки)") % G.ddate(max(e["closed"]), lang)
        e["sub"] = " · ".join([G.idspan([r["id"] for r in e["rs"]])] + [G.sword(s, lang) for s in st] + ([kind_w] if kind_w else []))
    ahead = [e for e in ev if not e["past"] and e["kind"] in ("date", "cluster")]
    first, last = min(ahead, key=lambda e: e["d0"]), max(ahead, key=lambda e: e["d1"])
    take = T("%d dated rule and programme events lie ahead in the registers, from %s (%s) to %s (%s). Forecasts are left out; proposals and year-only periods are marked.",
             "Впереди в реестрах %d датированных событий правил и программ: от %s (%s) до %s (%s). Прогнозы не показаны; предложения и периоды без точной даты помечены.") % (
        len(ahead), G.ddate(first["d0"], lang), first["id0"], G.ddate(last["d1"], lang), last["id1"])
    status = G.stat_line("Status - by row status: ", "Статус - по статусу строк: ", list(ctx.ids), lang)
    desc = T("Scheduled events: ", "Запланированные события: ") + "; ".join("%s - %s (%s)" % (e["label"], e["dtxt"], e["rs"][0]["id"]) for e in ev) + ". " + take
    title = T("Horizon: dated rules and programme deadlines", "Горизонт: даты правил и сроки программ")
    P = Page()
    y = P.header(T("HORIZON TO %d" % (a1.year - 1), "ГОРИЗОНТ ДО %d" % (a1.year - 1)), title,
                 T("Dates as printed in the registers; no forecasts", "Даты как напечатаны в реестрах; без прогнозов"), take)
    items = [("diamond", TEAL, False, T("dated event", "событие с датой")), ("diamond", AMBER, True, T("proposal", "предложение")),
             ("diamond", MUTED, True, T("already applies", "уже применяется")),
             ("bar", VIOLET, False, T("period; arrow = runs past the axis", "период; стрелка - за осью"))]
    y = P.legend(y, items)
    P.line(MX, y + 4, MX + 24, y + 4, TEAL, 1.5, 0.9, "5 4")
    P.put(MX + 32, y + 9, T("registers read %s", "реестры прочитаны %s") % G.ddate(today, lang), S_SMALL, INK, box=CW - 32)
    y += 30
    for ln, en, ru in G.LANES:
        es = [e for e in ev if e["lane"] == ln]
        if not es:
            continue
        P.put(MX, y + 18, T(en, ru).upper(), S_BODY, TEAL, "start", 800, box=CW, spacing=0.5)
        y += 28
        # year labels of this lane
        for yv in range(a0.year + 1, a1.year + 1):
            P.put(X(_dt.date(yv, 1, 1)), y + 12, str(yv), S_MIN, MUTED, "middle", box=60)
        y += 18
        for k, e in enumerate(es):
            lines_h = P.height(e["label"], S_BODY, 700) + P.height(e["sub"], S_MIN, adv=18) + 22 + 30
            if k % 2 == 0:
                P.stripe(y, lines_h)
            P.put(MX, y + 18, e["dtxt"], S_BODY, TEAL if not e["past"] else MUTED, "start", 800, box=CW)
            yy = P.para(y + 24, e["label"], S_BODY, INK, 700)
            yy = P.para(yy, e["sub"], S_MIN, MUTED, adv=18)
            ty = yy + 8
            for yv in range(a0.year + 1, a1.year + 1):
                xx = X(_dt.date(yv, 1, 1))
                P.line(xx, ty - 6, xx, ty + 14, LINE, 1, 0.8)
            P.line(TX0, ty + 4, TX1, ty + 4, LINE, 1, 0.5)
            xt = X(today)
            P.line(xt, ty - 6, xt, ty + 14, TEAL, 1.5, 0.9, "5 4")
            if e["kind"] in ("span", "cluster"):
                x0, x1 = X(e["d0"]), X(e["d1"])
                P.rect(x0, ty - 2, max(x1 - x0, 4), 12, VIOLET, 0.5, VIOLET, 1, 2, "5 3" if e["prop"] else None)
                if e["d0"] < a0:
                    P.add("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s'/>" % (x0 - 1, ty + 4, x0 + 10, ty - 4, x0 + 10, ty + 12, VIOLET))
                if e["d1"] > a1:
                    P.add("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s'/>" % (x1 + 1, ty + 4, x1 - 10, ty - 4, x1 - 10, ty + 12, VIOLET))
            else:
                col, hol = (MUTED, True) if e["past"] else (AMBER, True) if e["kind"] == "proposal" else (TEAL, False)
                P.glyph("diamond", X(e["d0"]), ty + 4, col, 7, hol)
            y = ty + 22
        y += 8
    y, cap = capfoot(P, y, ctx, lang, None, status)
    return P.save("market-horizon", lang, y, title, desc), ctx, cap


# ---------------------------------------------------------------------------------------------------
# 5. lucid-dream research
def fig_lucid(lang):
    T = tt(lang)
    ctx = G.Ctx()
    rows = [ctx.g("R8-%03d" % n) for n in range(51, 75)]
    cnts = [float(r["value"]) for r in rows]
    years = [re.match(r"\d{4}", r["period"]).group(0) for r in rows]
    partial = [("partial" in r["period"]) for r in rows]
    n = len(rows)
    d51, d52, c05, r49 = ctx.g("D51"), ctx.g("D52"), ctx.g("C05"), ctx.g("R8-049")
    refs = re.findall(G.RID, d51["formula"])
    y_end, y_start = ctx.g(refs[0])["period"], ctx.g(refs[1])["period"]
    refs52 = re.findall(G.RID, d52["formula"])
    y52a, y52b = ctx.g(refs52[0])["period"], ctx.g(refs52[-1])["period"]
    idx = {rows[i]["period"][:4]: i for i in range(n)}
    note = T("Repository claim C05: %s per year. Probable origin, R8-049 (%s): %s per year for Scopus, %s - a different database and period, not comparable with the PubMed counts below.",
             "Заявление репозитория C05: %s в год. Вероятный источник, R8-049 (%s): %s в год по Scopus, %s - другая база и период, несопоставимо со счётом PubMed ниже.") % (
        G.pct(c05["value"], lang), G.sword(r49["status"], lang), G.pct(r49["value"], lang), r49["period"])
    full = [i for i in range(n) if not partial[i]]
    ipk = max(full, key=lambda i: cnts[i])
    v_at = lambda yy: G.fnum(rows[idx[yy[:4]]]["value"], lang, 0)
    take = T("PubMed records went from %s in %s to %s in %s (D51: %s a year, compound), peaking at %s in %s; %s records in %s–%s.",
             "Записей PubMed: %s в %s и %s в %s (D51: %s в год, сложный процент), максимум - %s в %s; %s записей за %s–%s.") % (
        v_at(y_start), y_start, v_at(y_end), y_end, G.pct(d51["value"], lang), G.fnum(rows[ipk]["value"], lang, 0), years[ipk],
        G.fnum(d52["value"], lang, 0), y52a, y52b)
    status = G.stat_line("Status - live PubMed counts will drift; by row status: ", "Статус - живой счёт PubMed будет меняться; по статусу строк: ",
                         [i for i in ctx.ids if G.FIG_ID.match(i)], lang, [T("C05 is a repository claim", "C05 - заявление репозитория")])
    desc = T("PubMed records for lucid dream* per year. %s Last year %s is partial. Claim C05 %s per year is not comparable.",
             "Записи PubMed по lucid dream* по годам. %s Последний год %s неполный. Заявление C05 %s в год несопоставимо.") % (
        take, rows[-1]["period"][:4], G.pct(c05["value"], lang))
    title = T("Lucid-dream research output", "Научные публикации об осознанных сновидениях")
    P = Page()
    P.add(G.HATCH_DEF)
    y = P.header(G.sword("VERIFIED", lang), title,
                 T("PubMed records per year for “lucid dream*” (count)", "Записи PubMed в год по «lucid dream*» (штук)"), take)
    nh = P.height(note, S_SMALL, adv=19)
    P.rect(MX, y, CW, nh + 20, PANEL, 1, AMBER, 1.4, 12)
    y = P.para(y + 10, note, S_SMALL, INK, adv=19, x=MX + 12, width=CW - 24) + 20
    P.put(MX, y + 14, T("records per year", "записей в год"), S_MIN, MUTED, box=CW)
    y += 26
    X0, BWMAX = MX + 44, 300
    vmax = max(cnts)
    RH = 24
    row_y = {}
    ytop = y
    for i, r in enumerate(rows):
        if i == 3:
            P.line(MX, y + 4, W - MX, y + 4, MUTED, 1.2, 0.8, "4 4")
        if i == 0:
            P.put(MX, y + 14, T("sampled years", "выборочно"), S_MIN, MUTED, box=CW)
            y += 20
        if i == 3:
            P.put(MX, y + 18, T("every year from %s", "каждый год с %s") % years[3], S_MIN, MUTED, box=CW)
            y += 24
        w_ = cnts[i] / vmax * BWMAX
        P.put(MX, y + 16, years[i], S_MIN, MUTED, box=42)
        if cnts[i] <= 0:
            pass
        elif partial[i]:
            P.rect(X0, y + 3, w_, 16, "url(#hatch)", 1, TEAL, 1.6, 2, "5 3")
        else:
            P.rect(X0, y + 3, w_, 16, TEAL, 0.9, TEAL, 1, 2)
        P.put(X0 + w_ + 6, y + 16, G.fnum(r["value"], lang, 0), S_MIN, INK, "start", 700, box=W - MX - 22 - X0 - w_ - 6)
        row_y[years[i]] = y
        y += RH
    # brackets down the right edge
    def bracket(ya, yb, bx, col):
        ya_, yb_ = row_y[ya[:4]] + 3, row_y[yb[:4]] + 19
        P.line(bx, ya_, bx, yb_, col, 2, 1)
        P.line(bx - 6, ya_, bx, ya_, col, 2, 1)
        P.line(bx - 6, yb_, bx, yb_, col, 2, 1)
    bracket(y_start, y_end, W - MX - 14, TEAL)
    bracket(y52a, y52b, W - MX - 3, GREEN)
    y += 8
    P.line(MX, y, MX + 26, y, TEAL, 2, 1)
    y = P.para(y - 9, T("D51: %s per year, compound, %s → %s", "D51: %s в год, сложный процент, %s → %s") % (G.pct(d51["value"], lang), y_start, y_end),
               S_SMALL, TEAL, 700, x=MX + 34, width=CW - 34, adv=19, gap=4)
    P.line(MX, y + 10, MX + 26, y + 10, GREEN, 2, 1)
    y = P.para(y + 1, T("D52: %s records, %s–%s", "D52: %s записей, %s–%s") % (G.fnum(d52["value"], lang, 0), y52a, y52b),
               S_SMALL, GREEN, 700, x=MX + 34, width=CW - 34, adv=19, gap=4)
    P.rect(MX, y + 2, 26, 14, "url(#hatch)", 1, TEAL, 1.6, 2, "5 3")
    y = P.para(y, "%s: %s %s" % (years[-1], T("partial year", "неполный год"), T("(indexing lag)", "(задержка индексации)")),
               S_SMALL, TEAL, 700, x=MX + 34, width=CW - 34, adv=19, gap=4)
    y, cap = capfoot(P, y + 6, ctx, lang, None, status)
    return P.save("market-lucid-dream-research", lang, y, title, desc), ctx, cap


# ---------------------------------------------------------------------------------------------------
# 6. NFT volume
def fig_nft(lang):
    T = tt(lang)
    ctx = G.Ctx()
    cs = {r: ctx.g(r) for r in ("R9-001", "R9-002", "R9-003", "R9-004", "R9-005")}
    da = {r: ctx.g(r) for r in ("R9-006", "R9-007", "R9-009", "R9-010")}
    ctx.g("R9-008")
    c03, c04 = ctx.g("C03"), ctx.g("C04")
    years = sorted({r["period"] for r in cs.values()})
    cs_by = {r["period"]: r for r in cs.values()}
    da_by = {r["period"]: r for r in da.values()}
    allv = [float(r["value"]) for r in list(cs.values()) + list(da.values())] + [float(c03["value"]), float(c04["value"])]
    step = G.nice_step(max(allv), 6)
    vmax = math.ceil(max(allv) / step) * step
    r8 = G.FIG["R9-008"]
    note = T("DappRadar later restated %s to %s (R9-008, %s); not drawn: the definition changed.",
             "DappRadar позже пересчитал %s до %s (R9-008, %s); не нарисовано: определение изменилось.") % (
        r8["period"], G.money(r8["value"], r8["unit"], lang), r8["status"] and G.sword(r8["status"], lang))
    take = T("Two trackers define “NFT volume” differently and give different totals; the repository’s two figures match neither.",
             "Два трекера по-разному определяют «объём NFT» и дают разные суммы; цифры репозитория не совпадают ни с одной.")
    status = G.stat_line("Status - tracker figures by row status: ", "Статус - цифры трекеров по статусу строк: ",
                         [i for i in ctx.ids if G.FIG_ID.match(i)], lang,
                         [T("repository claims C03, C04 are not sourced", "заявления репозитория C03, C04 без источника")])
    fm = lambda r: G.money(r["value"], r["unit"], lang)
    desc = T("NFT market by year. CryptoSlam sales volume: %s in 2021, %s in 2022, %s in 2023, %s in 2024, %s in 2025. "
             "DappRadar trading volume: %s in 2021, %s in 2022, %s in 2023, %s in 2024. Repository claims: peak %s in 2021 and %s now.",
             "Рынок NFT по годам. Объём продаж CryptoSlam: %s в 2021, %s в 2022, %s в 2023, %s в 2024, %s в 2025. "
             "Торговый объём DappRadar: %s в 2021, %s в 2022, %s в 2023, %s в 2024. Заявления репозитория: пик %s в 2021 и %s сейчас.") % (
        tuple(fm(cs_by[yy]) for yy in years) + tuple(fm(da_by[yy]) for yy in years if yy in da_by) +
        (G.money(c03["value"], c03["unit"], lang), G.money(c04["value"], c04["unit"], lang)))
    title = T("NFT market by year", "Рынок NFT по годам")
    P = Page()
    y = P.header(G.sword("SECONDARY", lang), title,
                 T("Annual volume, USD billion; two trackers, two definitions", "Годовой объём, млрд $; два трекера, два определения"), take)
    P.rect(MX, y + 4, 22, 14, TEAL, 0.9, TEAL, 1, 2)
    P.put(MX + 32, y + 16, T("CryptoSlam: sales volume (bars)", "CryptoSlam: объём продаж (столбцы)"), S_SMALL, INK, box=CW - 32)
    P.glyph("diamond", MX + 11, y + 35, VIOLET, 6)
    P.put(MX + 32, y + 40, T("DappRadar: trading volume (diamonds)", "DappRadar: торговый объём (ромбы)"), S_SMALL, INK, box=CW - 32)
    P.line(MX, y + 60, MX + 22, y + 60, AMBER, 2.4, 1, "6 4")
    P.put(MX + 32, y + 64, T("repository claim (dashed)", "заявление репозитория (пунктир)"), S_SMALL, INK, box=CW - 32)
    y += 84
    P.put(MX, y + 12, T("USD billion", "млрд $"), S_MIN, MUTED, box=CW)
    y += 22
    X0, AW = MX + 4, 430
    Xv = lambda v: X0 + v / vmax * AW
    gtop = y + 22
    ytick = []
    # body height first (so gridlines span it)
    blocks = []
    for yr in years:
        n_lines = 2 + (1 if yr in da_by else 1)
        claim = [(c, nm) for c, nm in ((c03, "C03"), (c04, "C04")) if (nm == "C03" and yr == years[0]) or (nm == "C04" and yr == years[-1])]
        blocks.append((yr, claim))
    body = sum(30 + 26 + 30 + 40 * len(cl) for _, cl in blocks)
    k = 0
    while k * step <= vmax + 1e-9:
        val = k * step
        P.line(Xv(val), gtop - 6, Xv(val), gtop + body, LINE, 1, 0.55)
        P.put(Xv(val), gtop - 10, G.fnum(val, lang, 0), S_MIN, MUTED, "middle", box=50)
        P.put(Xv(val), gtop + body + 16, G.fnum(val, lang, 0), S_MIN, MUTED, "middle", box=50)
        k += 1
    yy = gtop
    for yr, claim in blocks:
        P.put(MX, yy + 20, yr, S_BODY, INK, "start", 700, box=CW)
        yy += 30
        r = cs_by[yr]
        w_ = Xv(float(r["value"])) - X0
        P.rect(X0, yy, w_, 20, TEAL, 0.9, TEAL, 1, 3)
        P.put(X0 + w_ + 8, yy + 16, G.fnum(r["value"], lang), S_SMALL, TEAL, "start", 800, box=W - MX - X0 - w_ - 8)
        yy += 26
        if yr in da_by:
            d = da_by[yr]
            dx = Xv(float(d["value"]))
            P.glyph("diamond", dx, yy + 10, VIOLET, 7)
            P.put(dx + 14, yy + 15, G.fnum(d["value"], lang), S_SMALL, VIOLET, "start", 800, box=W - MX - dx - 14)
        else:
            P.put(X0, yy + 15, "%s %s" % (T("no DappRadar", "нет цифры"), T("figure for %s", "DappRadar за %s") % yr), S_SMALL, VIOLET, "start", 700, box=CW)
        yy += 30
        for cr, cname in claim:
            wl = "%s: %s %s" % (cname, T("peak", "пик") if cname == "C03" else T("“now”", "«сейчас»"),
                                G.money(cr["value"], cr["unit"], lang, G.approx(cname, lang)))
            wpx = Xv(float(cr["value"])) - X0
            P.rect(X0, yy, wpx, 12, AMBER, 0.12, AMBER, 2.2, 3, "6 4")
            P.put(X0, yy + 28, wl, S_SMALL, AMBER, "start", 800, box=CW)
            yy += 40
    y = gtop + body + 30
    y = P.para(y + 4, note, S_MIN, MUTED, adv=18, gap=4)
    y, cap = capfoot(P, y + 6, ctx, lang, None, status)
    return P.save("market-nft-volume", lang, y, title, desc), ctx, cap


# ---------------------------------------------------------------------------------------------------
# 7. opposing views (counts) and positions
def fig_views(lang):
    T = tt(lang)
    ctx = G.Ctx()
    for i in G.VIEW:
        ctx.g(i)
    per = {}
    for w in G.VIEW.values():
        per.setdefault(w["market_id"], Counter())[w["stance"]] += 1
    tot = {m: sum(c.values()) for m, c in per.items()}
    allc = Counter()
    for c_ in per.values():
        allc.update(c_)
    nm = lambda m: G.rname(m, lang)
    order = sorted(tot, key=lambda m: (-tot[m], nm(m)))
    bear_more = sum(1 for m in per if per[m]["bear"] > per[m]["bull"])
    take = T("%d sourced positions in %d markets: %d bull, %d mixed, %d bear; bear outnumbers bull in %d markets. A market with more positions is not a bigger or better market.",
             "%d позиций из источников по %d рынкам: %d бычьих, %d смешанных, %d медвежьих; медвежьих больше бычьих на %d рынках. Больше позиций не значит, что рынок больше или лучше.") % (
        len(G.VIEW), len(per), allc["bull"], allc["mixed"], allc["bear"], bear_more)
    status = G.stat_line("Status - positions by row status: ", "Статус - позиции по статусу строк: ", list(G.VIEW), lang)
    desc = T("Sourced opposing positions per market: ", "Позиции из источников по рынкам: ") + "; ".join(
        "%s: bull %d, mixed %d, bear %d" % (nm(m), per[m]["bull"], per[m]["mixed"], per[m]["bear"]) for m in order) + ". " + take
    title = T("Opposing views: positions per market", "Противоположные взгляды: счёт по рынкам")
    P = Page()
    y = P.header(T("OPPOSING VIEWS", "ВЗГЛЯДЫ"), title,
                 T("Bull, mixed and bear positions in MARKET_VIEWS (count)", "Бычьи, смешанные и медвежьи позиции (штук)"), take)
    y = P.legend(y, [(G.VIEW_SHAPE[k], G.VIEW_COL[k], False, "%s: %d" % (G.stance_word(k, lang), allc[k])) for k in ("bull", "mixed", "bear")])
    P.put(MX, y + 14, T("market · stacked bar · bull, mixed, bear count · total", "рынок · столбик · бычьи, смешанные, медвежьи · всего"), S_MIN, MUTED, box=CW)
    y += 24
    mx = max(tot.values())
    rows = [dict(name=nm(m), right=str(tot[m]), segs=[(per[m][k], G.VIEW_COL[k], False) for k in ("bull", "mixed", "bear")],
                 counts=[(G.VIEW_SHAPE[k], G.VIEW_COL[k], per[m][k]) for k in ("bull", "mixed", "bear")]) for m in order]
    y = stacked_rows(P, y, rows, mx)
    y, cap = capfoot(P, y + 8, ctx, lang, None, status)
    return P.save("market-opposing-views", lang, y, title, desc), ctx, cap


def fig_view_pairs(lang):
    T = tt(lang)
    ctx = G.Ctx()
    blocks = []
    for m in G.VIEW_MARKETS:
        pair = []
        for st in ("bull", "bear"):
            w = G.pick_view(m, st)
            ctx.g(w["id"])
            pair.append(dict(w=w, claim=G.reg_text(w["id"], "claim", lang)))
        blocks.append((m, pair))
    take = T("For %d markets that matter to the project, a bull and a bear position side by side: the first VERIFIED one by id, or the only one when none is VERIFIED; markets are not scored, and a position is not an endorsement.",
             "Для %d рынков, важных для проекта, бычья и медвежья позиции стоят рядом: первая по id со статусом VERIFIED, а если такой нет - единственная; рынки не оцениваются, позиция - не одобрение.") % len(G.VIEW_MARKETS)
    status = G.stat_line("Status - positions by row status: ", "Статус - позиции по статусу строк: ", list(ctx.ids), lang)
    desc = T("One bull and one bear position per market. ", "Одна бычья и одна медвежья позиция по рынку. ") + "; ".join(
        "%s: %s - %s; %s - %s" % (G.rname(m, lang), G.ent_ru(p[0]["w"]["who"], lang), p[0]["w"]["id"], G.ent_ru(p[1]["w"]["who"], lang), p[1]["w"]["id"]) for m, p in blocks) + ". " + take
    title = T("Opposing views: one bull, one bear per market", "Бычья и медвежья позиции по рынкам")
    P = Page()
    y = P.header(T("BULL AND BEAR", "БЫЧЬИ И МЕДВЕЖЬИ"), title,
                 T("Who says it, what the claim is, and the register id", "Кто говорит, в чём утверждение, и id строки"), take)
    for m, pair in blocks:
        y = P.para(y + 4, G.rname(m, lang), S_BODY + 2, TEAL, 800, adv=24, gap=6)
        for p in pair:
            w = p["w"]
            col = G.VIEW_COL[w["stance"]]
            iw = CW - 24
            h = 14 + 20 + P.height(G.ent_ru(w["who"], lang), S_BODY, 700, iw) + P.height(p["claim"], S_SMALL, 400, iw, 19) + 34
            P.rect(MX, y, CW, h, PANEL, 1, col, 1.6, 10)
            P.glyph(G.VIEW_SHAPE[w["stance"]], MX + 20, y + 20, col, 6)
            P.put(MX + 36, y + 25, G.stance_word(w["stance"], lang, True).upper(), S_MIN, col, "start", 800, box=200)
            yy = P.para(y + 38, G.ent_ru(w["who"], lang), S_BODY, INK, 700, x=MX + 12, width=iw)
            yy = P.para(yy + 2, p["claim"], S_SMALL, MUTED, x=MX + 12, width=iw, adv=19)
            P.put(MX + 12, yy + 20, "%s · %s" % (w["id"], G.sword(w["status"], lang)), S_MIN, INK, "start", 700, box=iw)
            y += h + 10
        y += 4
    y, cap = capfoot(P, y + 2, ctx, lang, None, status)
    return P.save("market-opposing-views-positions", lang, y, title, desc), ctx, cap


# ---------------------------------------------------------------------------------------------------
# 8. outcome coverage
def fig_outcome_cover(lang):
    T = tt(lang)
    ctx = G.Ctx()
    per = {}
    for i in G.PLY:
        r = ctx.g(i)
        per.setdefault(r["market_id"], Counter())[r["outcome"]] += 1
    for m in per:
        if m not in G.REG_BY:
            raise SystemExit("player market %s is not in the registry" % m)
    tot = {m: sum(c_.values()) for m, c_ in per.items()}
    kn = {m: tot[m] - per[m]["unknown"] for m in per}
    order = sorted(per, key=lambda m: (-kn[m] / tot[m], -tot[m], G.rname(m, "en")))
    allk, alln = sum(kn.values()), sum(tot.values())
    allc = Counter()
    for c_ in per.values():
        allc.update(c_)
    lo, hi = min(100.0 * kn[m] / tot[m] for m in per), max(100.0 * kn[m] / tot[m] for m in per)
    take = T("%d of %d player rows have a recorded outcome (%d markets). Rows, not companies: a company can occupy several rows. Per market, the known outcomes are %s to %s of its rows. Companies that publish accounts are easier to classify, so the known outcomes are not a sample of any market.",
             "У %d из %d строк игроков записан исход (%d рынков). Строки, а не компании: компания может занимать несколько строк. По рынкам известные исходы составляют от %s до %s строк рынка. Компании, публикующие отчётность, классифицировать легче, поэтому известные исходы - не выборка рынка.") % (
        allk, alln, len(per), G.pct(lo, lang), G.pct(hi, lang))
    cap = G.cap4(ctx, lang, "the outcome column of every row of MARKET_PLAYERS.csv, per market", "столбец outcome каждой строки MARKET_PLAYERS.csv по рынкам",
                 lambda i: True)
    cap = {k: v.replace("(ids ", "(player rows ").replace("(id ", "(строки игроков ") for k, v in cap.items()}
    status = G.status_counts(ctx, lang)
    desc = T("Player rows per market by recorded outcome, known and unknown. ", "Строки игроков по рынкам: известные и неизвестные исходы. ") + "; ".join(
        "%s: %d of %d known" % (G.rname(m, lang), kn[m], tot[m]) if lang == "en" else "%s: известно %d из %d" % (G.rname(m, lang), kn[m], tot[m]) for m in order) + ". " + take
    title = T("Recorded outcomes: %d of %d player rows", "Записанные исходы: %d из %d строк игроков") % (allk, alln)
    P = Page()
    P.add(STRIPE_DEF)
    y = P.header(T("OUTCOME COVERAGE", "ПОКРЫТИЕ ИСХОДАМИ"), title,
                 T("Player rows per market, known outcome against unknown (rows)", "Строки игроков по рынкам: известный и неизвестный исход"), take)
    y = P.legend(y, [("bar", G.OUT_COL[o], o in G.OUT_HOLLOW, "%s: %d" % (G.term(o, lang), allc[o]), o == "acquired") for o in G.OUTCOME_ORDER if allc[o]])
    y = P.para(y + 2, T("Cues: acquired is striped, profitable is plain; unknown is hollow with a dashed edge; the number on a segment is its row count.",
                        "Признаки: acquired - полосатый, profitable - сплошной; unknown - пустой, с пунктирной рамкой; число на отрезке - число строк."),
               S_SMALL, MUTED, adv=19, gap=4)
    y = P.para(y, T("market (sorted by share of known outcomes) · known / rows", "рынок (по доле известных исходов) · известно / строк"), S_MIN, MUTED, adv=19, gap=7)
    mxr = max(tot.values())
    rows = [dict(name=G.rname(m, lang), right="%d / %d" % (kn[m], tot[m]),
                 segs=[(per[m][o], G.OUT_COL[o], o in G.OUT_HOLLOW, o == "acquired", True) for o in G.OUTCOME_ORDER], counts=None) for m in order]
    y = stacked_rows(P, y, rows, mxr)
    y, cap = capfoot(P, y + 8, ctx, lang, cap, status)
    return P.save("market-outcome-coverage", lang, y, title, desc), ctx, cap


# ---------------------------------------------------------------------------------------------------
# 9. platform rules
def fig_platforms(lang):
    T = tt(lang)
    ctx = G.Ctx()
    for name, rx, cells in G.PLATFORM_RULES:
        for k, (v, ids, en, ru) in cells.items():
            if v not in G.PVERD or k not in [x[0] for x in G.PCATS]:
                raise SystemExit("platform matrix: bad cell %s/%s" % (name, k))
            for i in ids:
                r = ctx.g(i)
                if not re.search(rx, r["entity"] + " " + r["metric"]):
                    raise SystemExit("platform matrix: row %s is not about %s" % (i, name))
    rows = []
    for name, rx, cells in G.PLATFORM_RULES:
        cl = {}
        for k, (v, ids, en, ru) in cells.items():
            if "{c}" in en:
                cs = re.search(r"lists for (.+?) \(", ctx.g(ids[0])["value_text"]).group(1)
                cs_ru = cs
                for a, b in (("Japan", "Япония"), ("Mexico", "Мексика"), ("Thailand", "Таиланд"), (" and ", ", ")):
                    cs_ru = cs_ru.replace(a, b)
                en, ru = en.replace("{c}", cs), ru.replace("{c}", cs_ru)
            sts = sorted({ctx.g(i)["status"] for i in ids} - {"VERIFIED"})
            idl = ", ".join(ids) + ("".join(" · " + G.sword(s, lang) for s in sts))
            cl[k] = (v, T(en, ru), idl)
        rows.append((name, cl))
    cnt = Counter(v for _, cl in rows for v, _, _ in cl.values())
    n_cells = len(rows) * len(G.PCATS)
    b_inc = sum(1 for _, cl in rows if cl.get("income", ("",))[0] == "B")
    take = T("Of %d platform-category cells with a register row, %d allow the category with conditions (for example an age limit, a licence, registration or approval, no cure or income promises), "
             "%d bar it (%d of them for income claims), %d found no rule and %d allow it without conditions; %d of %d cells have no row and are left empty.",
             "Из %d ячеек «площадка-категория» со строкой реестра %d допускают категорию с условиями (например, возраст, лицензия, регистрация или одобрение, без обещаний лечения или дохода), "
             "%d запрещают (%d из них - обещания дохода), в %d правила не найдено, без условий разрешают %d; %d из %d ячеек без строки оставлены пустыми.") % (
        sum(cnt.values()), cnt["C"], cnt["B"], b_inc, cnt["N"], cnt["A"], n_cells - sum(cnt.values()), n_cells)
    note = T("Each cell is our reading of the rule quoted in the cited rows (an inference, not the platform's wording). Rules are regional and change: read the row before acting.",
             "Каждая ячейка - наше прочтение правила, процитированного в указанных строках (вывод, а не формулировка площадки). Правила зависят от региона и меняются: перед действием прочтите строку.")
    status = G.stat_line("Status - cited rows by status: ", "Статус - указанные строки по статусу: ", list(ctx.ids), lang)
    desc = T("Platform rules by category: ", "Правила площадок по категориям: ") + "; ".join(
        "%s - %s: %s (%s)" % (name, T(en, ru), T(G.PVERD[cl[k][0]][0], G.PVERD[cl[k][0]][1]), ", ".join(dict(G.PLATFORM_RULES_IDX)[name][k][1]))
        for name, cl in rows for k, en, ru in G.PCATS if k in cl) + ". " + take
    title = T("Platform rules for what the group would sell", "Правила площадок для товаров группы")
    take = take.replace(T("have no row and are left empty", "без строки оставлены пустыми"), T("have no row and are not shown (listed per platform)", "без строки не показаны (перечислены у площадки)"))
    P = Page()
    y = P.header(T("PLATFORM RULES", "ПРАВИЛА ПЛОЩАДОК"), title,
                 T("Ad, payment and marketplace rules; each cell cites its rows", "Реклама, платежи, маркетплейсы; у ячейки - её строки"), take)
    items = []
    for v in ("A", "C", "B", "N"):
        en, ru, col, shp, hol = G.PVERD[v]
        items.append((shp, col, hol, T(en, ru)))
    y = P.legend(y, items)
    y = P.para(y + 2, T("Categories with no register row for a platform are not drawn; each platform lists them.",
                        "Категории без строки реестра у площадки не нарисованы; они перечислены у каждой площадки."),
               S_SMALL, MUTED, adv=19, gap=2)
    iw = CW - 24
    for name, cl in rows:
        P.line(MX, y + 4, W - MX, y + 4, LINE, 1, 0.8)
        P.put(MX, y + 28, T(name, name.replace("(US)", "(США)").replace("(content)", "(контент)")), S_BODY + 2, INK, "start", 700, box=CW)
        y += 40
        for key, en, ru in G.PCATS:
            if key not in cl:
                continue
            v, q, idl = cl[key]
            ven, vru, col, shp, hol = G.PVERD[v]
            cat, vw = T(en, ru), T(ven, vru)
            head_w = 18 + text_width(cat, S_SMALL, True) + text_width("  ·  ", S_SMALL) + text_width(vw, S_BODY, True)
            one = head_w <= iw
            h = 10 + (24 if one else 48) + P.height(q, S_BODY, 400, iw, 20) + P.height(idl, S_MIN, 400, iw, 18) + 6
            P.rect(MX, y, CW, h, col, 0.10, col, 1, 8)
            if one:
                mark = {"circle": "\u25cf", "diamond": "\u25c6", "tri_down": "\u25bc"}[shp] if not hol else "\u25cb"
                line_ = "%s  \u00b7  %s %s" % (cat, mark, vw)
                fit(line_, S_SMALL, iw, True)
                P.o.append("<text xml:space='preserve' x='%d' y='%d' font-family=\"%s\" font-size='%d' font-weight='700' fill='%s'>%s"
                           "<tspan fill='%s' font-weight='400'>  \u00b7  </tspan><tspan fill='%s' font-weight='800'>%s %s</tspan></text>"
                           % (MX + 12, y + 22, FONT, S_SMALL, TEAL, esc(cat), MUTED, col, mark, esc(vw)))
                top = y + 32
            else:
                P.put(MX + 12, y + 20, cat, S_SMALL, TEAL, "start", 700, box=iw)
                mark = {"circle": "\u25cf", "diamond": "\u25c6", "tri_down": "\u25bc"}[shp] if not hol else "\u25cb"
                fit("%s %s" % (mark, vw), S_BODY, iw, True)
                P.o.append("<text xml:space='preserve' x='%d' y='%d' font-family=\"%s\" font-size='%d' font-weight='800' fill='%s'>%s %s</text>"
                           % (MX + 12, y + 45, FONT, S_SMALL, col, mark, esc(vw)))
                top = y + 54
            yy = P.para(top, q, S_BODY, INK, x=MX + 12, width=iw, adv=20)
            P.para(yy, idl, S_MIN, MUTED, x=MX + 12, width=iw, adv=18)
            y += h + 8
        miss = [T(en, ru) for key, en, ru in G.PCATS if key not in cl]
        if miss:
            y = P.para(y, T("No register row: ", "Нет строки реестра: ") + ", ".join(miss), S_SMALL, MUTED, adv=19, gap=2)
        y += 4
    P.line(MX, y, W - MX, y, LINE, 1, 0.8)
    y = P.para(y + 10, note, S_MIN, MUTED, adv=18, gap=4)
    y, cap = capfoot(P, y + 4, ctx, lang, None, status)
    return P.save("market-platform-rules", lang, y, title, desc), ctx, cap


# ---------------------------------------------------------------------------------------------------
# 10. regulatory gates
def fig_gates(lang):
    T = tt(lang)
    ctx = G.Ctx()
    rows = []
    order = [r["market_id"] for r in G.REG]
    for rid in G.GATES:
        r = ctx.g(rid)
        rows.append(dict(r=r, m=r["market_id"]))
    rows.sort(key=lambda x: (order.index(x["m"]), x["r"]["id"]))
    DESK_W = 840                    # the text is cut at the same clause boundary as on the desktop figure
    for x in rows:
        r = x["r"]
        vt = r["value_text"].strip()       # verbatim, as on the desktop figure
        x["head"] = G.cap1(G.reg_text(r["id"], "metric", lang))
        x["body"] = G.clip_fact(vt, DESK_W, 3) if vt else ""
    mk = [m for m in order if any(x["m"] == m for x in rows)]
    cnt = Counter(x["r"]["status"] for x in rows)
    take = T("%d rules and gate facts across %d markets decide entry; %s. Each is shown as the register prints it, cut only at a clause boundary.",
             "%d правил и фактов о допуске по %d рынкам определяют вход; %s. Каждое показано так, как напечатано в реестре, с обрезкой только по границе фразы.") % (
        len(rows), len(mk), ", ".join("%d %s" % (cnt[k], k) for k in ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE") if cnt[k]))
    status = G.stat_line("Status - by row status: ", "Статус - по статусу строк: ", [x["r"]["id"] for x in rows], lang)
    desc = T("Regulatory and eligibility gates: ", "Регуляторные условия и допуск: ") + "; ".join(
        "%s - %s (%s)" % (G.rname(x["m"], lang), G.cap1(G.reg_text(x["r"]["id"], "metric", lang)), x["r"]["id"]) for x in rows) + ". " + take
    title = T("Regulatory gates that decide entry", "Регуляторные условия, от которых зависит вход")
    P = Page()
    y = P.header(T("ENTRY GATES", "УСЛОВИЯ ДОПУСКА"), title,
                 T("One row per rule or eligibility fact, as registered", "Одна строка на правило или условие допуска, как в реестре"), take)
    y = P.para(y, T("Bold: the condition. Teal: the quote, in the source's language. Grey: the source. Last line: status and register row.",
                    "Жирным - условие; бирюзовым - цитата на языке источника; серым - источник; внизу - статус и строка реестра."),
               S_SMALL, MUTED, adv=19, gap=6)
    for m in mk:
        rs = [x for x in rows if x["m"] == m]
        y = P.para(y + 4, "%s (%d)" % (G.rname(m, lang), len(rs)), S_BODY + 2, TEAL, 800, adv=24, gap=2)
        for k, x in enumerate(rs):
            r = x["r"]
            h = 8 + P.height(x["head"], S_BODY, 700) + (P.height(x["body"], S_SMALL, adv=19) if x["body"] else 0) + P.height(G.ent_ru(r["entity"], lang), S_MIN, adv=18) + 26
            if k % 2 == 0:
                P.stripe(y, h)
            yy = P.para(y + 8, x["head"], S_BODY, INK, 700)
            if x["body"]:
                yy = P.para(yy, x["body"], S_SMALL, TEAL, adv=19)
            yy = P.para(yy, G.ent_ru(r["entity"], lang), S_MIN, MUTED, adv=18)
            shp, col = G.stat_style(r["status"])
            P.glyph(shp, MX + 7, yy + 12, col, 5)
            P.put(MX + 20, yy + 17, "%s · %s" % (G.sword(r["status"], lang), r["id"]), S_MIN, col, "start", 700, box=CW - 20)
            y += h
        y += 8
    y, cap = capfoot(P, y, ctx, lang, None, status)
    return P.save("market-regulatory-gates", lang, y, title, desc), ctx, cap


FIGURES = [("market-evidence-coverage", fig_coverage), ("market-funding-routes", fig_funding),
           ("market-gaps-and-verification", fig_gaps), ("market-horizon", fig_horizon),
           ("market-lucid-dream-research", fig_lucid), ("market-nft-volume", fig_nft),
           ("market-opposing-views", fig_views), ("market-opposing-views-positions", fig_view_pairs),
           ("market-outcome-coverage", fig_outcome_cover), ("market-platform-rules", fig_platforms),
           ("market-regulatory-gates", fig_gates)]


def build():
    """Write every SVG and PNG twin of this module; returns the list of written paths."""
    written = []
    svgs = []
    for stem, fn in FIGURES:
        for lang in G.LANGS:
            rel, ctx, cap = fn(lang)
            svgs.append(rel)
    tool = G.RSVG if os.path.exists(G.RSVG) else None
    if tool is None:
        import shutil
        tool = shutil.which("rsvg-convert")
    if not tool:
        raise SystemExit("rsvg-convert not found: SVG files written, PNG twins NOT rendered")
    for rel in svgs:
        src = os.path.join(ROOT, rel)
        dst = src[:-4] + ".png"
        r = subprocess.run([tool, "-w", "960", "-o", dst, src], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("rsvg-convert failed for %s: %s" % (rel, r.stderr.strip()))
        written += [src, dst]
    return written


if __name__ == "__main__":
    out = build()
    print("mobile figures (b):", len(out), "files")
