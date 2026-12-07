#!/usr/bin/env python3
"""Market-analysis figures (EN + RU, SVG + PNG twins) generated from the market registers.

    python3 tools/gen_market_figures.py

Rules (docs/market/MARKET_METHODOLOGY.md, tools/svgkit.py):
  * every drawn number is read from docs/market/data/*.csv at run time, by register id; this file holds
    layout constants, wording and translations only (SPREAD_RULE is the brief's rule of thumb, not data);
  * a missing id aborts the run; numbers of different basis never share an axis;
  * EN and RU come from one code path (`tt`); Russian uses a decimal comma and "млрд / млн / тыс.";
  * each figure has a title, a one-line subtitle, a source caption, a status in words, <title>/<desc>;
  * figures_manifest.json lists, per figure, the register ids drawn and the caption texts.
Output: docs/assets/market/NAME.{en,ru}.{svg,png}; PNG via rsvg-convert (missing tool: message + exit 1).
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import market_data as md  # noqa: E402
from svgkit import (  # noqa: E402
    ROOT, INK, MUTED, LINE, PANEL, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE,
    FS_KICKER, FS_BODY, FS_SMALL, FS_MIN, Canvas, text, wrap, fit, text_width,
)

W = 1200
OUT = "docs/assets/market"
RSVG = "/opt/homebrew/bin/rsvg-convert"
SPREAD_RULE = 2.0          # brief's rule of thumb: "a spread above about 2x means the definitions differ"
NB = " "
LANGS = ("en", "ru")

# ---------------------------------------------------------------------------------------------------
# registers
FIG = md.figures()
DER = {r["id"]: r for r in md.load("MARKET_DERIVED.csv")}
CLM = {r["id"]: r for r in md.load("MARKET_REPO_CLAIMS.csv")}
ASM = {r["id"]: r for r in md.load("MARKET_SCENARIO_ASSUMPTIONS.csv")}
REG = md.load("MARKET_REGISTRY.csv")
REG_BY = {r["market_id"]: r for r in REG}
TABLES = {"R": FIG, "D": DER, "S": DER, "C": CLM, "A": ASM}


class Ctx:
    """Per-figure access to the registers; remembers every id that is read (-> manifest)."""

    def __init__(self):
        self.ids = []

    def g(self, i):
        tab = TABLES.get(i[:1])
        if tab is None or i not in tab:
            raise SystemExit("MISSING REGISTER ID %s - the figure cannot be drawn" % i)
        if i not in self.ids:
            self.ids.append(i)
        return tab[i]

    def v(self, i, key="value"):
        s = self.g(i)[key]
        if s == "":
            raise SystemExit("EMPTY %s in register row %s" % (key, i))
        return s


def tt(lang):
    return lambda en, ru: en if lang == "en" else ru


# ---------------------------------------------------------------------------------------------------
# number and name formatting
def places(s):
    s = str(s).replace(",", "")
    return len(s.split(".")[1]) if "." in s else 0


def fnum(x, lang, p=None):
    """Format a register value keeping the register's own precision; RU decimal comma."""
    if isinstance(x, str):
        if p is None:
            p = places(x)
        x = float(x.replace(",", ""))
    p = 0 if p is None else p
    s = "{:,.{}f}".format(x, p)
    return s if lang == "en" else s.replace(",", NB).replace(".", ",")


def money(s, unit, lang, approx=False):
    """USD billion / USD million register values: $59.6 B | 59,6 млрд $."""
    pre = "~" if approx else ""
    n = fnum(s, lang)
    scale = "B" if "billion" in unit else "M" if "million" in unit else ""
    cur = "$" if "USD" in unit else "€" if "EUR" in unit else ""
    if lang == "en":
        return "%s%s%s%s" % (pre, cur, n, (" " + scale) if scale else "")
    ru = {"B": "млрд", "M": "млн", "": ""}[scale]
    return "%s%s%s %s" % (pre, n, (NB + ru) if ru else "", cur) if cur else pre + n


def money_range(lo, hi, unit, lang):
    """A register range with one currency sign and one scale: $400–600 B | 400–600 млрд $."""
    a, b = money(lo, unit, lang), money(hi, unit, lang)
    n_lo, n_hi = fnum(lo, lang), fnum(hi, lang)
    if not (n_lo in a and n_hi in b):
        raise SystemExit("cannot format range %s-%s %s" % (lo, hi, unit))
    return b.replace(n_hi, "%s–%s" % (n_lo, n_hi), 1)


def plain_money(v, cur, lang):
    n = fnum(v, lang, 0)
    return "%s%s" % (cur, n) if lang == "en" else "%s%s%s" % (n, NB, cur)


def kfmt(v, cur, lang):
    """Compact 3-significant-digit money: $20 K, $1.1 M | 20 тыс. $, 1,1 млн $."""
    if v >= 1e6:
        n, en_u, ru_u = v / 1e6, "M", "млн"
    elif v >= 1e3:
        n, en_u, ru_u = v / 1e3, "K", "тыс."
    else:
        n, en_u, ru_u = v, "", ""
    p = 0 if n >= 100 or n == int(n) else 1 if n >= 10 else 2
    s = fnum(n, lang, p)
    return "%s%s%s" % (cur, s, (" " + en_u) if en_u else "") if lang == "en" else \
        "%s%s %s" % (s, (NB + ru_u) if ru_u else "", cur)


def pct(s, lang, sign=False):
    n = fnum(s, lang)
    if sign and not n.startswith("-"):
        n = "+" + n
    return n + ("%" if lang == "en" else NB + "%")


def times(s, lang):
    return fnum(s, lang) + "×"


def nice_step(vmax, target=6):
    raw = vmax / target
    mag = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * mag:
            return m * mag
    return 10 * mag


def idspan(ids):
    """Compress R4-051, R4-052, R4-053 ... into 'R4-051…R4-097'."""
    def key(i):
        m = re.match(r"([A-Z]\d?)-?(\d+)$", i)
        return (m.group(1), int(m.group(2)), len(m.group(2))) if m else (i, 0, 0)
    ks = sorted(set(ids), key=key)
    out, run = [], []

    def flush():
        if len(run) >= 3:
            out.append("%s…%s" % (run[0], run[-1]))
        else:
            out.extend(run)
    for i in ks:
        if run and key(run[-1])[0] == key(i)[0] and key(i)[1] == key(run[-1])[1] + 1:
            run.append(i)
        else:
            flush()
            run = [i]
    flush()
    return ", ".join(out)


# The repository keeps the status vocabulary in Latin capitals on Russian pages too
# (docs/market/MARKET_METHODOLOGY.ru.md), so the RU figures use the same words.
STATUS_WORD = ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE", "REPOSITORY CLAIM", "SCENARIO",
               "PUBLIC BUT OLD", "NOT DISCLOSED")


def sword(status, lang):
    if status not in STATUS_WORD:
        raise SystemExit("unknown status %r" % status)
    return status


MONTHS = {"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
          "ru": ["янв.", "фев.", "мар.", "апр.", "май", "июн.", "июл.", "авг.", "сен.", "окт.", "ноя.", "дек."]}


def mon(period, lang):
    y, m = period.split("-")
    return "%s %s" % (MONTHS[lang][int(m) - 1], y)


RU_MONTH_FULL = {"January": "январь", "February": "февраль", "March": "март", "April": "апрель", "May": "май",
                 "June": "июнь", "July": "июль", "August": "август", "September": "сентябрь",
                 "October": "октябрь", "November": "ноябрь", "December": "декабрь"}
ROMAN = {"1": "I", "2": "II", "3": "III", "4": "IV"}


def period(s, lang):
    """A register period string in the figure language: 2023Q4 - Feb 2024 | IV кв. 2023 - фев. 2024."""
    if lang == "en":
        return s
    s = re.sub(r"\b(\d{4})Q([1-4])\b", lambda m: "%s%sкв.%s%s" % (ROMAN[m.group(2)], NB, NB, m.group(1)), s)
    s = re.sub(r"\bFY(\d{4})\b", lambda m: "%s%sф.%sг." % (m.group(1), NB, NB), s)
    for en, ru in RU_MONTH_FULL.items():
        s = re.sub(r"\b%s\b" % en, ru, s)
    for k, en in enumerate(MONTHS["en"]):
        s = re.sub(r"\b%s\b" % en, MONTHS["ru"][k], s)
    if re.search(r"[A-Za-z]", re.sub(r"\b[IV]+\b", "", s)):
        raise SystemExit("period has words left untranslated: %r" % s)
    return s


def lower_name(n):
    """A market name inside a sentence: lower-case first letter unless it is an acronym (БАД)."""
    w = n.split(" ")[0]
    return n if w.isupper() else n[:1].lower() + n[1:]


PUB_RU = ((r"\(citing ", "(со ссылкой на "), (r"\(search-engine summary\)", "(по сводке поисковой системы)"),
          (r"\(Prospects Group data blog\)", "(блог Prospects Group)"),
          (r"\(institutional APC cost data\)", "(данные о затратах учреждений на APC)"))


def pub_ru(s):
    """Our own notes inside publisher names ("citing ...") in Russian; the names themselves stay as published."""
    for a, b in PUB_RU:
        s = re.sub(a, b, s)
    return s


def short_pub(p):
    if len(p) > 45 and " (" in p:
        return p.split(" (")[0]
    return p


def short_name(name, size, box, bold=False):
    """Registry name, cut at ':' or ',' only when the full name does not fit."""
    for cand in (name, name.split(":")[0], name.split(",")[0]):
        if text_width(cand, size, bold) <= box:
            return cand
    raise SystemExit("name does not fit even short: %r" % name)


def shorten(s, size, box):
    if text_width(s, size) <= box:
        return s
    words = s.split(" ")
    while words and text_width(" ".join(words) + " …", size) > box:
        words.pop()
    return " ".join(words) + " …"


# ---------------------------------------------------------------------------------------------------
# drawing helpers
def put(c, x, y, s, size=FS_SMALL, fill=MUTED, anchor="start", weight=400, box=None, spacing=0):
    if box is None:
        if anchor == "start":
            box = W - 24 - x
        elif anchor == "end":
            box = x - 24
        else:
            box = 2 * min(x - 24, W - 24 - x)
    c.add(text(round(x, 1), round(y, 1), s, size, fill, anchor, weight, spacing, box))


def lines_put(c, x, y, s, width, size=FS_SMALL, fill=MUTED, weight=400, adv=None):
    """Wrapped text block; returns the y after the block."""
    adv = adv or size + 6
    for ln in wrap(s, size, width, weight >= 600):
        put(c, x, y, ln, size, fill, "start", weight, box=width)
        y += adv
    return y


def block_h(s, width, size=FS_SMALL, weight=400, adv=None):
    return len(wrap(s, size, width, weight >= 600)) * (adv or size + 6)


def glyph(kind, cx, cy, col, r=6, hollow=False):
    f = "none" if hollow else col
    if kind == "circle":
        return "<circle cx='%.1f' cy='%.1f' r='%s' fill='%s' stroke='%s' stroke-width='2'/>" % (cx, cy, r, f, col)
    if kind == "square":
        return ("<rect x='%.1f' y='%.1f' width='%s' height='%s' fill='%s' stroke='%s' stroke-width='2'/>"
                % (cx - r, cy - r, 2 * r, 2 * r, f, col))
    if kind == "triangle":
        return ("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s' stroke='%s' stroke-width='2' "
                "stroke-linejoin='round'/>" % (cx, cy - r - 1, cx + r + 1, cy + r, cx - r - 1, cy + r, f, col))
    return ("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s' stroke='%s' stroke-width='2'/>"
            % (cx, cy - r - 2, cx + r + 2, cy, cx, cy + r + 2, cx - r - 2, cy, f, col))


def line(c, x1, y1, x2, y2, col=LINE, w=1, op=0.6, dash=None):
    d = " stroke-dasharray='%s'" % dash if dash else ""
    c.add("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='%s' stroke-opacity='%s'%s/>"
          % (x1, y1, x2, y2, col, w, op, d))


def rect(c, x, y, w, h, fill, op=1.0, stroke="none", sw=1.6, rx=3, dash=None):
    d = " stroke-dasharray='%s'" % dash if dash else ""
    c.add("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='%s' fill='%s' fill-opacity='%s' "
          "stroke='%s' stroke-width='%s'%s/>" % (x, y, w, h, rx, fill, op, stroke, sw, d))


HATCH_DEF = ("<defs><pattern id='hatch' width='8' height='8' patternUnits='userSpaceOnUse' "
             "patternTransform='rotate(45)'><rect width='8' height='8' fill='%s' fill-opacity='0.12'/>"
             "<line x1='0' y1='0' x2='0' y2='8' stroke='%s' stroke-width='3'/></pattern></defs>" % (TEAL, TEAL))


def captions(ctx, lang, pubs_override=None, rows_override=None):
    """Source caption + status line from the ids that were read."""
    T = tt(lang)
    r_ids = [i for i in ctx.ids if i[0] == "R"]
    c_ids = [i for i in ctx.ids if i[0] == "C"]
    d_ids = [i for i in ctx.ids if i[0] == "D"]
    s_ids = [i for i in ctx.ids if i[0] == "S"]
    a_ids = [i for i in ctx.ids if i[0] == "A"]
    pubs = []
    for i in r_ids:
        p = short_pub(FIG[i]["publisher"])
        ent = FIG[i]["entity"]
        bare_twin = "(" not in p and any(FIG[j]["publisher"].startswith(p + " (") for j in r_ids)
        if bare_twin and ent.startswith(p + " ("):      # "World Bank" next to "World Bank (Pink Sheet)":
            p = ent                                        # name the outlet of the bare one from its row
        if p not in pubs:
            pubs.append(p)
    dates = sorted({FIG[i]["retrieved_date"] for i in r_ids})
    date = dates[0] if len(dates) == 1 else "%s…%s" % (dates[0], dates[-1])
    parts_en, parts_ru = [], []
    if r_ids:
        p = pubs_override or "; ".join(pubs)
        rows = rows_override or idspan(r_ids)
        parts_en.append("%s (rows %s)" % (p, rows))
        parts_ru.append("%s (строки %s)" % (p, rows))
    if c_ids:
        parts_en.append("repository claims %s" % idspan(c_ids))
        parts_ru.append("заявления репозитория %s" % idspan(c_ids))
    if a_ids:
        parts_en.append("assumptions %s" % idspan(a_ids))
        parts_ru.append("допущения %s" % idspan(a_ids))
    if d_ids or s_ids:
        parts_en.append("derived %s" % idspan(d_ids + s_ids))
        parts_ru.append("расчёт %s" % idspan(d_ids + s_ids))
    cap = {"en": "Source: %s; retrieved %s." % ("; ".join(parts_en), date),
           "ru": "Источник: %s; получено %s." % (pub_ru("; ".join(parts_ru)), date)}
    by = {}
    for i in r_ids:
        by.setdefault(FIG[i]["status"], []).append(i)
    st = []
    for k in ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE", "PUBLIC BUT OLD", "NOT DISCLOSED"):
        if k in by:
            st.append("%s: %s" % (sword(k, lang), idspan(by[k])))
    if c_ids:
        st.append("%s: %s" % (sword("REPOSITORY CLAIM", lang), idspan(c_ids)))
    if s_ids:
        st.append("%s: %s" % (sword("SCENARIO", lang), idspan(s_ids)))
    status = ("Status - " if lang == "en" else "Статус - ") + "; ".join(st) + "."
    return cap, status


def footer_lines(cap, status, lang):
    out = [(ln, MUTED, 400) for ln in wrap(cap[lang], FS_MIN, W - 48)]
    out += [(ln, GOLD, 700) for ln in wrap(status, FS_MIN, W - 48, True)]
    return out


def foot_h(lines):
    return 14 + 21 * len(lines) + 10


def draw_footer(c, ytop, lines):
    line(c, 24, ytop, W - 24, ytop, LINE, 1, 0.9)
    y = ytop + 24
    for s, col, wgt in lines:
        put(c, 24, y, s, FS_MIN, col, "start", wgt, box=W - 48)
        y += 21


def make_canvas(H, title, sub, tag, desc):
    fit(title, 26, W - 24 - 24 - 360, True)
    c = Canvas(W, H, title, desc, heading=title, sub=sub)
    put(c, W - 24, 46, tag, FS_KICKER, TEAL, "end", 700, box=340)
    return c


def manifest_entry(ctx, cap, extra=None):
    e = {"register_ids": list(ctx.ids), "source_caption": {"en": cap["en"], "ru": cap["ru"]}}
    if extra:
        e.update(extra)
    return e


def banner(c, y, s, col=GOLD):
    """One-line takeaway, possibly wrapped; returns y after it."""
    return lines_put(c, 24, y, s, W - 48, FS_BODY, col, 700, 22)


# ===================================================================================================
# 1. evidence coverage
CAT = [("VERIFIED", "circle", GREEN), ("SECONDARY", "square", AMBER),
       ("THIRD-PARTY ESTIMATE", "triangle", VIOLET), ("other", "diamond", MUTED)]


def fig_coverage(lang):
    T = tt(lang)
    ctx = Ctx()
    for i in FIG:
        ctx.g(i)
    cnt = {r["market_id"]: Counter() for r in REG}
    for f in FIG.values():
        k = f["status"] if f["status"] in ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE") else "other"
        cnt[f["market_id"]][k] += 1
    tot = {m: sum(c.values()) for m, c in cnt.items()}
    nm = lambda m: REG_BY[m]["name_en" if lang == "en" else "name_ru"]
    groups = []
    for g, lab in (("vertical", T("TARGET VERTICALS", "ЦЕЛЕВЫЕ ВЕРТИКАЛИ")),
                   ("ecosystem", T("ECOSYSTEM DIRECTIONS", "НАПРАВЛЕНИЯ ЭКОСИСТЕМЫ"))):
        ms = sorted([r["market_id"] for r in REG if r["group"] == g], key=lambda m: (-tot[m], nm(m)))
        groups.append((lab, ms))
    top = max(tot, key=lambda m: tot[m])
    low = min(tot, key=lambda m: tot[m])
    no_ver = sum(1 for m in tot if cnt[m]["VERIFIED"] == 0)
    n_mk = len(REG)
    maxtot = tot[top]
    take = T("Evidence is thickest for %s (%d figures) and thinnest for %s (%d); %d of %d markets have no VERIFIED figure.",
             "Больше всего данных по рынку «%s» (%d), меньше всего — по рынку «%s» (%d); "
             "у %d из %d рынков нет ни одной цифры со статусом VERIFIED.")
    keep = lambda m: nm(m).replace(" ", NB)          # a market name is never split across lines
    take = take % (keep(top), tot[top], keep(low), tot[low], no_ver, n_mk)

    RH, GH = 27, 34
    take_h = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + take_h + 14
    y_col = y_leg + 34
    y_rows = y_col + 28
    ch = y_rows + sum(GH + len(ms) * RH for _, ms in groups) + 12
    cap, status = captions(ctx, lang)
    dates = sorted({f["retrieved_date"] for f in FIG.values()})
    cap = {"en": "Source: MARKET_SOURCE_CACHE.csv, all %d rows (the publisher is named in each row) and MARKET_REGISTRY.csv; retrieved %s." % (
               len(FIG), dates[0] if len(dates) == 1 else "%s…%s" % (dates[0], dates[-1])),
           "ru": "Источник: MARKET_SOURCE_CACHE.csv, все %d строк (издатель указан в каждой строке) и MARKET_REGISTRY.csv; получено %s." % (
               len(FIG), dates[0] if len(dates) == 1 else "%s…%s" % (dates[0], dates[-1]))}
    status = T("Status - figures counted by their own status: VERIFIED, SECONDARY, THIRD-PARTY ESTIMATE, other.",
               "Статус - цифры сгруппированы по собственному статусу: VERIFIED, SECONDARY, THIRD-PARTY ESTIMATE, прочее.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    ver_total = sum(c["VERIFIED"] for c in cnt.values())
    desc = T("Evidence coverage for %d markets: %d register figures in total, of which %d VERIFIED. %s",
             "Покрытие данными по %d рынкам: всего %d цифр в реестре, из них %d со статусом VERIFIED. %s") % (
        n_mk, len(FIG), ver_total, take)
    c = make_canvas(H, T("How much evidence each market has", "Сколько данных собрано по каждому рынку"),
                    T("Register figures per market by status (count)", "Цифры реестра по рынкам и статусам (штук)"),
                    T("SOURCED FIGURES BY STATUS", "ЦИФРЫ ПО СТАТУСАМ"), desc)
    banner(c, 106, take)
    # legend
    x = 24
    for key, shape, col in CAT:
        lab = (sword(key, lang) if key != "other" else T("other: PUBLIC BUT OLD, NOT DISCLOSED", "прочее: PUBLIC BUT OLD, NOT DISCLOSED"))
        c.add(glyph(shape, x + 8, y_leg - 5, col))
        put(c, x + 24, y_leg, lab, FS_SMALL, INK, box=400)
        x += 24 + text_width(lab, FS_SMALL) + 32
    bx0, bw = 612, 260
    colx = [915, 970, 1025, 1080]
    put(c, 24, y_col + 4, T("market", "рынок"), FS_MIN, MUTED, box=300)
    put(c, 514, y_col + 4, T("tier", "уровень"), FS_MIN, MUTED, box=90)
    put(c, bx0, y_col + 4, T("stacked bar", "столбик"), FS_MIN, MUTED, box=bw)
    for (key, shape, col), cx in zip(CAT, colx):
        c.add(glyph(shape, cx, y_col - 2, col, 5))
    put(c, 1145, y_col + 4, T("total", "всего"), FS_MIN, MUTED, "middle", box=70)
    y = y_rows
    px = bw / maxtot
    for lab, ms in groups:
        put(c, 24, y + 22, "%s (%d)" % (lab, len(ms)), FS_KICKER, TEAL, "start", 800, box=600, spacing=0.6)
        y += GH
        for k, m in enumerate(ms):
            if k % 2 == 0:
                rect(c, 20, y - 2, W - 40, RH, "#ffffff", 0.035, rx=4)
            put(c, 24, y + 17, short_name(nm(m), FS_SMALL, 480), FS_SMALL, INK, box=480)
            tier = REG_BY[m]["tier"]
            tword = {"core": T("core", "ядро"), "context": T("context", "контекст")}[tier]
            put(c, 514, y + 17, tword, FS_SMALL, INK if tier == "core" else MUTED, box=90, weight=600 if tier == "core" else 400)
            xx = bx0
            for key, shape, col in CAT:
                w = cnt[m][key] * px
                if w:
                    rect(c, xx, y + 4, w, 16, col, 0.9, rx=2)
                xx += w
            for (key, shape, col), cx in zip(CAT, colx):
                n_ = cnt[m][key]
                put(c, cx, y + 17, str(n_), FS_SMALL, INK if n_ else MUTED, "middle", 700 if n_ else 400, box=50)
            put(c, 1145, y + 17, str(tot[m]), FS_SMALL, INK, "middle", 700, box=60)
            y += RH
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
# 2. claim checks
REPO_ST = {"NOT VERIFIED": ("not verified by the repository's own evidence table",
                            "не подтверждено собственной таблицей доказательств репозитория"),
           "presented as sourced": ("presented as sourced, but no source row supports it",
                                    "подаётся как подтверждённое источником, но строки-источника нет")}


def repo_status(cid, lang):
    s = CLM[cid]["repo_status"]
    for k, v in REPO_ST.items():
        if s.startswith(k):
            return v[0 if lang == "en" else 1]
    raise SystemExit("unknown repo_status %r for %s" % (s, cid))


def approx(cid, lang):
    row = CLM[cid]
    return bool(re.search(r"[~≈]\s*\$?\s*" + re.escape(row["value"] or "x"), row["claim_quote"]))


def fig_claims(lang):
    T = tt(lang)
    ctx = Ctx()
    g, v = ctx.g, ctx.v
    BW, BX, LX = 290, 700, 410
    panels = []

    # --- art
    unit = g("C01")["unit"]
    panels.append(dict(
        title=T("Art market: repository vs Art Basel & UBS", "Арт-рынок: репозиторий и Art Basel & UBS").replace("Art Basel & UBS", NB.join("Art Basel & UBS".split())),
        ratio=T("%s the source (D44)", "%s от источника (D44)") % times(v("D44"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (
            repo_status("C01", lang), sword(g("R8-001")["status"], lang)),
        bars=[dict(kind="claim", val=float(v("C01")), lab=T("Repository claim", "Заявление репозитория"),
                   lab2="C01", txt=money(v("C01"), unit, lang, approx("C01", lang))),
              dict(kind="src", val=float(v("R8-001")), lab=T("Source", "Источник"),
                   lab2="Art Basel / UBS · R8-001", txt=money(v("R8-001"), g("R8-001")["unit"], lang))],
        note=None))
    # --- NFT
    panels.append(dict(
        title=T("NFT market “now”: repository vs CryptoSlam", "NFT «сейчас»: репозиторий и CryptoSlam"),
        ratio=T("%s the 2025 volume (D54)", "%s от объёма 2025 (D54)") % times(v("D54"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (
            repo_status("C04", lang), sword(g("R9-005")["status"], lang)),
        bars=[dict(kind="claim", val=float(v("C04")), lab=T("Repository claim “now”", "Заявление «сейчас»"),
                   lab2="C04", txt=money(v("C04"), g("C04")["unit"], lang, approx("C04", lang))),
              dict(kind="src", val=float(v("R9-004")), lab=T("Source, %s", "Источник, %s") % g("R9-004")["period"],
                   lab2="CryptoSlam · R9-004", txt=money(v("R9-004"), g("R9-004")["unit"], lang)),
              dict(kind="src", val=float(v("R9-005")), lab=T("Source, %s", "Источник, %s") % g("R9-005")["period"],
                   lab2="CryptoSlam · R9-005", txt=money(v("R9-005"), g("R9-005")["unit"], lang))],
        note=None))
    # --- sleep
    c02 = g("C02")
    lo, hi = float(c02["value_low"]), float(c02["value_high"])
    panels.append(dict(
        title=T("Sleep economy: repository range vs GWI", "Экономика сна: диапазон репозитория и GWI"),
        ratio=T("lower end is %s the source (D50)", "нижняя граница: %s от источника (D50)") % times(v("D50"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (
            repo_status("C02", lang), sword(g("R8-034")["status"], lang)),
        bars=[dict(kind="range", val=hi, lo=lo, lab=T("Repository claim", "Заявление репозитория"), lab2="C02",
                   txt=money_range(c02["value_low"], c02["value_high"], c02["unit"], lang)),
              dict(kind="src", val=float(v("R8-034")), lab=T("Source: GWI segment", "Источник: сегмент GWI"),
                   lab2="Global Wellness Institute · R8-034",
                   txt=money(v("R8-034"), g("R8-034")["unit"], lang))],
        note=T("Second-hand only: Statista figure via Sleep Foundation, %s (%s, R8-035); not drawn.",
               "Только из вторых рук: Statista через Sleep Foundation, %s (%s, R8-035); не нарисовано.") % (
            money(v("R8-035"), g("R8-035")["unit"], lang), sword(g("R8-035")["status"], lang))))
    # --- UAP
    c17 = g("C17")
    r5, r6 = g("R6-005"), g("R6-006")
    panels.append(dict(
        title=T("UAP-type programme: repository vs AAWSAP", "Программа типа UAP: репозиторий и AAWSAP"),
        ratio=T("%s the whole documented funding (D30)", "%s от всего документированного (D30)") % times(v("D30"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (
            repo_status("C17", lang), sword(r5["status"], lang)),
        bars=[dict(kind="claim", val=float(v("C17")),
                   lab=T("Repository claim, per year", "Заявление репозитория, в год"), lab2="C17",
                   txt=money(v("C17"), c17["unit"].replace(" per year", ""), lang, approx("C17", lang))),
              dict(kind="stack", val=float(v("D29")),
                   parts=[(float(v("R6-005")), "R6-005", r5["period"], fnum(v("R6-005"), lang)),
                          (float(v("R6-006")), "R6-006", r6["period"], fnum(v("R6-006"), lang))],
                   lab=T("Source: documented, total", "Источник: документы, всего"),
                   lab2="DIA / AAWSAP · D29", txt=money(v("D29"), DER["D29"]["unit"], lang))],
        note=T("Basis differs: the claim is per year; the source is two single-year amounts, summed: %s and %s.",
               "Основа разная: заявление - в год; источник - сумма двух отдельных лет: %s и %s.") % tuple(
            # one non-breaking item per year, so a line never splits a year from its amount
            ("%s: %s" % (period(r["period"], lang), money(r["value"], r["unit"], lang))).replace(" ", NB)
            for r in (r5, r6))))
    # --- cocoa
    wins, wst = [], set()
    for d in ("D21", "D22", "D24"):
        refs = re.findall(r"R\d-\d{3}", DER[d]["formula"])
        end, start = refs[0], refs[1]
        wst.update((ctx.g(end)["status"], ctx.g(start)["status"]))
        wins.append(dict(kind="src", val=float(v(d)), d=d,
                         lab="%s → %s" % (mon(FIG[start]["period"], lang), mon(FIG[end]["period"], lang)),
                         lab2=T("Source: World Bank · %s", "Источник: Всемирный банк · %s") % d, txt=pct(v(d), lang, True)))
    wlo = min(wins, key=lambda b: b["val"])["d"]
    whi = max(wins, key=lambda b: b["val"])["d"]
    panels.append(dict(
        title=T("Cocoa “rose ~90%”: repository vs World Bank", "Какао «выросло на ~90%»: репозиторий и Всемирный банк"),
        ratio=T("depends on the window: from %s to %s", "зависит от окна: от %s до %s") % (
            pct(v(wlo), lang), pct(v(whi), lang)),
        status=T("Claim: %s. Source: %s, computed from monthly prices.", "Заявление: %s. Источник: %s, расчёт по месячным ценам.") % (
            repo_status("C06", lang), ", ".join(sword(x, lang) for x in sorted(wst))),
        bars=[dict(kind="claim", val=float(v("C06")), lab=T("Repository claim", "Заявление репозитория"), lab2="C06",
                   txt=T("~", "~") + pct(v("C06"), lang))] + wins,
        note=None))

    # layout ------------------------------------------------------------------------------------
    LW = 350
    ROW = 44
    ph = []
    for p in panels:
        left = (block_h(p["title"], LW, FS_BODY, 700, 22) + 6 + block_h(p["ratio"], LW, FS_SMALL, 700) + 6 +
                block_h(p["status"], LW, FS_MIN))
        right = len(p["bars"]) * ROW + (block_h(p["note"], W - 68 - LX, FS_MIN) + 14 if p["note"] else 0)
        ph.append(max(left, right) + 34)
    take = T("Each pair has its own scale. The repository figure is shown hollow, the sourced figure solid.",
             "У каждой пары своя шкала. Цифра репозитория - контуром, цифра из источника - заливкой.")
    y0 = 100 + 22 + 12
    ch = y0 + sum(ph) + 12 * len(ph)
    cap, status = captions(ctx, lang)
    status = T("Status - repository claims C01, C02, C04, C06, C17 vs sourced figures; each panel states the source status.",
               "Статус - заявления репозитория C01, C02, C04, C06, C17 против цифр из источников; статус указан в каждой панели.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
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
    c = make_canvas(H, T("Repository claims against sources", "Заявления репозитория против источников"),
                    T("Five checks, a pair of bars each; units differ between panels", "Пять проверок, пара столбцов в каждой; единицы разные"),
                    T("CLAIM vs SOURCE", "ЗАЯВЛЕНИЕ И ИСТОЧНИК"), desc)
    c.add(HATCH_DEF)
    banner(c, 106, take, MUTED)
    y = y0
    for p, h in zip(panels, ph):
        c.panel(24, y, W - 48, h)
        ty = y + 28
        ty = lines_put(c, 44, ty, p["title"], LW, FS_BODY, INK, 700, 22) + 0
        ty = lines_put(c, 44, ty, p["ratio"], LW, FS_SMALL, GOLD, 700) + 2
        lines_put(c, 44, ty, p["status"], LW, FS_MIN, MUTED)
        vmax = max(b["val"] for b in p["bars"])
        by = y + 14
        for b in p["bars"]:
            put(c, LX, by + 17, b["lab"], FS_SMALL, INK, "start", 700, box=BX - LX - 14)
            put(c, LX, by + 36, b["lab2"], FS_MIN, MUTED, box=BX - LX - 14)
            wpx = b["val"] / vmax * BW
            if b["kind"] == "claim":
                rect(c, BX, by + 6, wpx, 26, AMBER, 0.14, AMBER, 2, 4, "6 4")
            elif b["kind"] == "range":
                x0 = BX + b["lo"] / vmax * BW
                rect(c, x0, by + 6, wpx - (x0 - BX), 26, AMBER, 0.14, AMBER, 2, 13, "6 4")
            elif b["kind"] == "stack":
                xx = BX
                for k, (pv, pid, per, ptxt) in enumerate(b["parts"]):
                    w = pv / vmax * BW
                    rect(c, xx, by + 6, w, 26, TEAL, 0.65 if k == 0 else 0.9, "none", 1, 4)
                    put(c, xx + w / 2, by + 24, ptxt, FS_SMALL, BG_LINE, "middle", 800, box=w - 4)
                    xx += w
                line(c, BX + b["parts"][0][0] / vmax * BW, by + 6, BX + b["parts"][0][0] / vmax * BW, by + 32, BG_LINE, 2, 1)
            else:
                rect(c, BX, by + 6, wpx, 26, TEAL, 0.9, TEAL, 1, 4)
            put(c, BX + wpx + 10, by + 25, b["txt"], FS_SMALL, AMBER if b["kind"] in ("claim", "range") else TEAL, "start", 800,
                box=W - 40 - (BX + wpx + 10))
            by += ROW
        if p["note"]:
            lines_put(c, LX, by + 14, p["note"], W - 68 - LX, FS_MIN, MUTED)
        y += h + 12
    draw_footer(c, ch, fl)
    return c, ctx, cap


BG_LINE = "#070b18"


# ===================================================================================================
# 3. cocoa price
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
    starts = [d for d in ("D21", "D22", "D24")
              if re.findall(r"R\d-\d{3}", ctx.g(d)["formula"])[1] == rows[iaug]["id"]]
    usd = lambda i: T("$%s/kg", "%s $/кг") % fnum(rows[i]["value"], lang)
    x0, x1 = 100, 1130
    ytop, ybot = 150, 520
    step = nice_step(max(vals), 6)
    vmax = (math.ceil(max(vals) / step) + 1) * step
    X = lambda i: x0 + i * (x1 - x0) / (n - 1)
    Y = lambda val: ybot - val / vmax * (ybot - ytop)
    QW = W - 48 - 32
    quote_lead = T("Period: %s (row %s):", "Период: %s (строка %s), цитата в оригинале:")
    qs = []
    for q in (q1, q2):
        body = "“%s”" % q["value_text"].strip().strip('"')
        qs.append((quote_lead % (period(q["period"], lang), q["id"]), shorten(body, FS_SMALL, QW * 2 - 40)))
    qlines = []
    for lead, body in qs:
        qlines.append((lead, wrap(body, FS_SMALL, QW)))
    qh = 46 + sum(22 + 21 * len(b) + 8 for _, b in qlines) + 6
    take = T("From %s in %s to %s in %s, then back to %s in %s.",
             "От %s в %s до %s в %s, затем снижение до %s в %s.") % (
        usd(iaug), mon(per[iaug], lang), usd(ipk), mon(per[ipk], lang), usd(itr), mon(per[itr], lang))
    ch = ybot + 46 + 14 + qh + 14
    cap, status = captions(ctx, lang)
    status = T("Status - VERIFIED: monthly averages published by the World Bank (rows R4-051…R4-097) and its stated causes.",
               "Статус - VERIFIED: месячные средние Всемирного банка (строки R4-051…R4-097) и названные им причины.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Monthly cocoa price, World Bank Pink Sheet, %s to %s: %s in %s, peak %s in %s, low after the peak %s in %s, latest %s in %s.",
             "Месячная цена какао, Pink Sheet Всемирного банка, %s - %s: %s в %s, максимум %s в %s, минимум после пика %s в %s, последнее значение %s в %s.") % (
        mon(per[0], lang), mon(per[-1], lang), usd(iaug), mon(per[iaug], lang), usd(ipk), mon(per[ipk], lang),
        usd(itr), mon(per[itr], lang), usd(ilast), mon(per[ilast], lang))
    c = make_canvas(H, T("Cocoa price, monthly average", "Цена какао, месячное среднее"),
                    T("USD per kg, %s to %s" % (mon(per[0], "en"), mon(per[-1], "en")),
                      "Долл. США за кг, %s - %s" % (mon(per[0], "ru"), mon(per[-1], "ru"))),
                    sword("VERIFIED", lang), desc)
    banner(c, 106, take, GOLD)
    # axes
    k = 0
    while k * step <= vmax + 1e-9:
        val = k * step
        line(c, x0, Y(val), x1, Y(val), LINE, 1, 0.55)
        put(c, x0 - 10, Y(val) + 5, fnum(val, lang, 0), FS_MIN, MUTED, "end", box=60)
        k += 1
    put(c, x0 - 10, ytop - 22, T("USD per kg", "$/кг"), FS_MIN, MUTED, "end", box=140)
    for i, p in enumerate(per):
        if p.endswith("-01"):
            line(c, X(i), ybot, X(i), ybot + 6, MUTED, 1, 0.9)
            put(c, X(i), ybot + 26, p[:4], FS_MIN, MUTED, "middle", box=60)
            line(c, X(i), ytop, X(i), ybot, LINE, 1, 0.25)
    pts = " ".join("%.1f,%.1f" % (X(i), Y(v)) for i, v in enumerate(vals))
    c.add("<polygon points='%.1f,%.1f %s %.1f,%.1f' fill='%s' fill-opacity='0.10'/>" % (x0, ybot, pts, X(n - 1), ybot, TEAL))
    c.add("<polyline points='%s' fill='none' stroke='%s' stroke-width='2.6' stroke-linejoin='round'/>" % (pts, TEAL))
    # labelled points: (index, up/down, anchor, colour, line1, line2)
    labels = [
        (iaug, "down", "start", GOLD, "%s: %s" % (mon(per[iaug], lang), usd(iaug)),
         [T("2023 article (vol. 8 no. 8), claim %s", "статья 2023 г. (т. 8, № 8), заявление %s") % c06,
          T("start of windows %s", "начало окон %s") % ", ".join(starts)]),
        (ipk, "up", "middle", GREEN, "%s: %s" % (mon(per[ipk], lang), usd(ipk)), [T("series peak", "максимум ряда")]),
        (itr, "down", "middle", AMBER, "%s: %s" % (mon(per[itr], lang), usd(itr)), [T("low after the peak", "минимум после пика")]),
        (ilast, "up", "end", TEAL, "%s: %s" % (mon(per[ilast], lang), usd(ilast)), [T("latest month", "последний месяц")]),
    ]
    for i, d, anc, col, l1, l2 in labels:
        px_, py_ = X(i), Y(vals[i])
        if d == "up":
            ly = py_ - 44 if i != ilast else py_ - 52
            line(c, px_, py_ - 6, px_, ly + 6, col, 1.5, 0.9)
            put(c, px_, ly - 18, l1, FS_SMALL, col, anc, 800, box=300)
            put(c, px_, ly, l2[0], FS_MIN, MUTED, anc, 400, box=300)
        else:
            ly = py_ + 30
            line(c, px_, py_ + 6, px_, ly - 14, col, 1.5, 0.9)
            put(c, px_ - (6 if anc == "start" else 0), ly + 4, l1, FS_SMALL, col, anc, 800, box=300)
            for k, ln in enumerate(l2):
                put(c, px_ - (6 if anc == "start" else 0), ly + 22 + 19 * k, ln, FS_MIN, MUTED, anc, 400, box=400)
        c.add("<circle cx='%.1f' cy='%.1f' r='6' fill='%s' stroke='%s' stroke-width='2'/>" % (px_, py_, BG_LINE, col))
    # quote box
    qy = ybot + 46 + 14
    c.panel(24, qy, W - 48, qh, T("WHAT THE WORLD BANK STATES AS THE CAUSE", "ЧТО ВСЕМИРНЫЙ БАНК НАЗЫВАЕТ ПРИЧИНОЙ"), LINE)
    yy = qy + 56
    for lead, body in qlines:
        put(c, 44, yy, lead, FS_SMALL, GOLD, "start", 700, box=QW)
        yy += 22
        for ln in body:
            put(c, 44, yy, ln, FS_SMALL, INK, "start", 400, box=QW)
            yy += 21
        yy += 8
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
# 4. NFT volume by year
def fig_nft(lang):
    T = tt(lang)
    ctx = Ctx()
    cs = {r: ctx.g(r) for r in ("R9-001", "R9-002", "R9-003", "R9-004", "R9-005")}
    da = {r: ctx.g(r) for r in ("R9-006", "R9-007", "R9-009", "R9-010")}
    ctx.g("R9-008")
    c03, c04 = ctx.g("C03"), ctx.g("C04")
    years = sorted({r["period"] for r in cs.values()})
    cs_by = {r["period"]: r for r in cs.values()}
    da_by = {r["period"]: r for r in da.values()}
    allv = [float(r["value"]) for r in list(cs.values()) + list(da.values())] + [float(c03["value"]), float(c04["value"])]
    step = nice_step(max(allv), 6)
    vmax = math.ceil(max(allv) / step) * step
    x0, x1 = 100, 1130
    ytop, ybot = 220, 640
    gw = (x1 - x0) / len(years)
    Y = lambda v: ybot - v / vmax * (ybot - ytop)
    miss = [y for y in years if y not in da_by]
    r8 = FIG["R9-008"]
    note = T("DappRadar later restated %s to %s (R9-008, %s); not drawn: the definition changed.",
             "DappRadar позже пересчитал %s до %s (R9-008, %s); не нарисовано: определение изменилось.") % (
        r8["period"], money(r8["value"], r8["unit"], lang), r8["status"] and sword(r8["status"], lang))
    take = T("Two trackers define “NFT volume” differently and give different totals; the repository’s two figures match neither.",
             "Два трекера по-разному определяют «объём NFT» и дают разные суммы; цифры репозитория не совпадают ни с одной.")
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    ytop = 96 + th + 14 + 34 + 40
    ybot = ytop + 400
    ch = ybot + 34 + 30 + block_h(note, W - 48, FS_MIN) + 6
    cap, status = captions(ctx, lang)
    status = T("Status - SECONDARY: figures relayed by press (R9-001…R9-010); repository claims C03, C04 are not sourced.",
               "Статус - SECONDARY: цифры пересказаны прессой (R9-001…R9-010); заявления репозитория C03, C04 без источника.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    fm = lambda r: money(r["value"], r["unit"], lang)
    desc = T("NFT market by year. CryptoSlam sales volume: %s in 2021, %s in 2022, %s in 2023, %s in 2024, %s in 2025. "
             "DappRadar trading volume: %s in 2021, %s in 2022, %s in 2023, %s in 2024. Repository claims: peak %s in 2021 and %s now.",
             "Рынок NFT по годам. Объём продаж CryptoSlam: %s в 2021, %s в 2022, %s в 2023, %s в 2024, %s в 2025. "
             "Торговый объём DappRadar: %s в 2021, %s в 2022, %s в 2023, %s в 2024. Заявления репозитория: пик %s в 2021 и %s сейчас.") % (
        tuple(fm(cs_by[y]) for y in years) + tuple(fm(da_by[y]) for y in years if y in da_by) +
        (money(c03["value"], c03["unit"], lang), money(c04["value"], c04["unit"], lang)))
    c = make_canvas(H, T("NFT market by year", "Рынок NFT по годам"),
                    T("Annual volume, USD billion; two trackers, two definitions", "Годовой объём, млрд $; два трекера, два определения"),
                    sword("SECONDARY", lang), desc)
    banner(c, 106, take, GOLD)
    ly = 96 + th + 14 + 14
    # legend
    lx = 24
    rect(c, lx, ly - 12, 22, 14, TEAL, 0.9, TEAL, 1, 2)
    t1 = T("CryptoSlam: sales volume (bars)", "CryptoSlam: объём продаж (столбцы)")
    put(c, lx + 32, ly, t1, FS_SMALL, INK, box=380)
    lx += 32 + text_width(t1, FS_SMALL) + 34
    c.add(glyph("diamond", lx + 8, ly - 5, VIOLET, 6))
    t2 = T("DappRadar: trading volume (diamonds)", "DappRadar: торговый объём (ромбы)")
    put(c, lx + 26, ly, t2, FS_SMALL, INK, box=400)
    lx += 26 + text_width(t2, FS_SMALL) + 34
    line(c, lx, ly - 5, lx + 34, ly - 5, AMBER, 2.4, 1, "6 4")
    t3 = T("repository claim (dashed)", "заявление репозитория (пунктир)")
    put(c, lx + 44, ly, t3, FS_SMALL, INK, box=W - 24 - lx - 44)
    # axes
    k = 0
    while k * step <= vmax + 1e-9:
        val = k * step
        line(c, x0, Y(val), x1, Y(val), LINE, 1, 0.55)
        put(c, x0 - 10, Y(val) + 5, fnum(val, lang, 0), FS_MIN, MUTED, "end", box=60)
        k += 1
    put(c, x0 - 10, ytop - 26, T("USD billion", "млрд $"), FS_MIN, MUTED, "end", box=140)
    for gi, y in enumerate(years):
        gx = x0 + gi * gw
        put(c, gx + gw / 2, ybot + 26, y, FS_SMALL, INK, "middle", 700, box=100)
        bx = gx + 34
        r = cs_by[y]
        rect(c, bx, Y(float(r["value"])), 72, ybot - Y(float(r["value"])), TEAL, 0.9, TEAL, 1, 3)
        put(c, bx + 36, Y(float(r["value"])) - 8, fnum(r["value"], lang), FS_SMALL, TEAL, "middle", 800, box=72)
        if y in da_by:
            d = da_by[y]
            dx = gx + 150
            c.add(glyph("diamond", dx, Y(float(d["value"])), VIOLET, 7))
            put(c, dx, Y(float(d["value"])) - 20, fnum(d["value"], lang), FS_SMALL, VIOLET, "middle", 800, box=60)
        else:                   # say what is missing, at the top of the column, in the DappRadar colour
            for k, ln in enumerate((T("no DappRadar", "нет цифры"), T("figure for %s", "DappRadar за %s") % y)):
                put(c, gx + gw - 6, ytop + 22 + 20 * k, ln, FS_MIN, VIOLET, "end", 700, box=gw - 12)
    # claim references
    for cr, year, cname in ((c03, years[0], "C03"), (c04, years[-1], "C04")):
        gi = years.index(year)
        gx = x0 + gi * gw
        yv = Y(float(cr["value"]))
        line(c, gx + 4, yv, gx + gw - 4, yv, AMBER, 2.4, 1, "6 4")
        # the legend says "dashed = repository claim"; the label names the row and its value
        wl = ["%s: %s" % (cname, T("peak", "пик") if cname == "C03" else T("“now”", "«сейчас»")),
              money(cr["value"], cr["unit"], lang, approx(cname, lang))]
        if cname == "C03":      # below the line, over the bar column (the DappRadar diamond sits right of it)
            yy = yv + 22
        else:
            yy = yv - 12 - 19 * (len(wl) - 1)
        for ln in wl:
            put(c, gx + 8, yy, ln, FS_MIN, AMBER, "start", 800, box=gw - 76 if cname == "C03" else gw - 12)
            yy += 19
    lines_put(c, 24, ybot + 66, note, W - 48, FS_MIN, MUTED)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
# 5. estimate spread (log axis)
PAIRS = [("sports_nutrition", "R4-015", "R4-018", "D17"), ("dietary_supplements", "R3-010", "R3-012", "D13"),
         ("sleep_dream_economy", "R8-037", "R8-040", "D49"), ("premium_chocolate", "R4-110", "R4-113", "D19"),
         ("blood_plasma_biomed", "R2-052", "R2-054", "D09"), ("gut_health_beverages", "R3-036", "R3-037", "D15"),
         ("pharma", "R3-004", "R3-007", "D14"), ("microalgae", "R2-015", "R2-017", "D07")]
PAIR_NAME = {"sports_nutrition": ("Sports nutrition", "Спортивное питание"),
             "dietary_supplements": ("Dietary supplements", "БАД"),
             "sleep_dream_economy": ("Sleep aids", "Средства для сна"),
             "premium_chocolate": ("Premium chocolate", "Премиальный шоколад"),
             "blood_plasma_biomed": ("Plasma fractionation", "Фракционирование плазмы"),
             "gut_health_beverages": ("Kombucha", "Комбуча"),
             "pharma": ("Scar treatment", "Лечение рубцов"),
             "microalgae": ("Astaxanthin", "Астаксантин")}
TO_B = {"USD billion": 1.0, "USD million": 1e-3}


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
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    lo_dec = math.floor(math.log10(min(e["vlo"] for e in ents)))
    hi_dec = math.log10(max(e["vhi"] for e in ents)) + 0.25
    px0, px1 = 260, 880
    X = lambda v: px0 + (math.log10(v) - lo_dec) / (hi_dec - lo_dec) * (px1 - px0)
    EH = 66
    ytop = 96 + th + 16
    ybot = ytop + len(ents) * EH
    ch = ybot + 34 + 40
    cap, status = captions(ctx, lang)
    status = T("Status - THIRD-PARTY ESTIMATE: commercial research agencies; definitions not harmonised.",
               "Статус - THIRD-PARTY ESTIMATE: коммерческие исследовательские агентства; определения не согласованы.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Where research agencies disagree, 2025 market size estimates on a logarithmic axis. ",
             "Где расходятся исследовательские агентства: оценки рынка 2025 года на логарифмической шкале. ") + "; ".join(
        "%s: %s %s - %s %s, %s" % (e["name"], e["lo"]["publisher"], money(e["lo"]["value"], e["lo"]["unit"], lang),
                                   e["hi"]["publisher"], money(e["hi"]["value"], e["hi"]["unit"], lang),
                                   times(DER[e["d"]]["value"], lang)) for e in ents) + ". " + take
    c = make_canvas(H, T("Where research agencies disagree", "Где агентства расходятся в оценках"),
                    T("2025 market size, USD billion, log axis; min and max per market", "Размер рынка 2025, млрд $, логарифмическая шкала; мин. и макс."),
                    sword("THIRD-PARTY ESTIMATE", lang), desc)
    banner(c, 106, take, GOLD)
    # decade grid
    d = lo_dec
    while d <= hi_dec:
        gx = X(10 ** d)
        line(c, gx, ytop, gx, ybot, LINE, 1, 0.55)
        put(c, gx, ybot + 24, money(fnum(10 ** d, "en", 0 if d >= 0 else -d), "USD billion", lang), FS_MIN, MUTED, "middle", box=110)
        d += 1
    y = ytop
    for k, e in enumerate(ents):
        if k % 2 == 0:
            rect(c, 20, y + 2, W - 40, EH - 4, "#ffffff", 0.035, rx=6)
        flag = e["spread"] > SPREAD_RULE
        put(c, 36, y + 26, e["name"], FS_BODY, INK, "start", 700, box=520)
        sp = times(DER[e["d"]]["value"], lang) + " " + T("spread", "разброс") + " (%s)" % e["d"]
        if flag:
            sp += " · " + T("definitions differ", "определения различаются")
        put(c, W - 36, y + 26, sp, FS_SMALL, GOLD if flag else MUTED, "end", 800 if flag else 400, box=560)
        cy = y + 48
        xa, xb = X(e["vlo"]), X(e["vhi"])
        line(c, xa, cy, xb, cy, GOLD if flag else VIOLET, 3.5, 0.9)
        c.add(glyph("circle", xa, cy, GOLD if flag else VIOLET, 7, hollow=True))
        c.add(glyph("circle", xb, cy, GOLD if flag else VIOLET, 7))
        la = "%s · %s" % (short_pub(e["lo"]["publisher"]), money(e["lo"]["value"], e["lo"]["unit"], lang))
        lb = "%s · %s" % (short_pub(e["hi"]["publisher"]), money(e["hi"]["value"], e["hi"]["unit"], lang))
        put(c, xa - 14, cy + 5, la, FS_SMALL, INK, "end", 400, box=xa - 14 - 30)
        put(c, xb + 14, cy + 5, lb, FS_SMALL, INK, "start", 400, box=W - 30 - (xb + 14))
        y += EH
    lx = 24
    draw_footer(c, ch, fl)
    # legend for dots (right of axis caption row)
    c.add(glyph("circle", 32, ybot + 50, VIOLET, 6, hollow=True))
    put(c, 46, ybot + 55, T("lower estimate", "нижняя оценка"), FS_MIN, MUTED, box=180)
    c.add(glyph("circle", 250, ybot + 50, VIOLET, 6))
    put(c, 264, ybot + 55, T("higher estimate", "верхняя оценка"), FS_MIN, MUTED, box=180)
    put(c, 470, ybot + 55, T("gold = spread above about %s× (rule of thumb)", "золотой цвет - разброс больше примерно %s× (эмпирическое правило)")
        % fnum(SPREAD_RULE, lang, 0), FS_MIN, GOLD, box=W - 494)
    return c, ctx, cap


# ===================================================================================================
# 6. scenarios
SC_ROWS = ["S01", "S02", "S03", "S08"]
SC_REF = {"S02": ("C15", ("education", "образование")), "S03": ("C14", ("ads + affiliate", "реклама + партнёрки"))}
A_PARAM_RU = {"A01": "платных статей в год", "A02": "платящих участников", "A03": "продажи по партнёрским ссылкам ASRP в год, $"}
UNIT_RU = {"EUR per year": "евро в год", "USD per year": "долл. США в год", "USD": "долл. США"}


def fig_scen(lang):
    T = tt(lang)
    ctx = Ctx()
    rows = []
    for sid in SC_ROWS:
        d = ctx.g(sid)
        vals = [float(x.replace(",", "")) for x in d["value"].split("…")]
        cur = "€" if "EUR" in d["unit"] else "$"
        aid = sorted(set(re.findall(r"A\d\d", d["formula"])))
        if aid:
            a = ctx.g(aid[0])
            par = a["parameter"] if lang == "en" else A_PARAM_RU[aid[0]]
            asm = T("Assumption %s: %s, low / base / high = %s.", "Допущение %s: %s, низкое / базовое / высокое = %s.") % (
                aid[0], par, " / ".join(fnum(a[k], lang, 0) for k in ("value_low", "value_base", "value_high")))
        else:
            c07, f52 = ctx.g("C07"), ctx.g("R9-052")
            asm = T("Inputs: repository goal C07, low / high = %s / %s; platform fee R9-052 = %s.",
                    "Входные данные: цель из репозитория C07, низкая / высокая = %s / %s; комиссия платформы R9-052 = %s.") % (
                fnum(c07["value_low"], lang, 0), fnum(c07["value_high"], lang, 0), pct(f52["value"], lang))
        for rid_ in re.findall(r"R\d-\d{3}", d["formula"]):
            ctx.g(rid_)          # registered inputs of the formula (provenance, named in the caption)
        ref = None
        if sid in SC_REF:
            rid, scope = SC_REF[sid]
            r = ctx.g(rid)
            ref = (rid, float(r["value_low"]), float(r["value_high"]), scope[0 if lang == "en" else 1])
        rows.append(dict(id=sid, d=d, vals=vals, cur=cur, asm=asm, ref=ref,
                         label=d["label_en" if lang == "en" else "label_ru"], formula=d["formula"], unit=d["unit"]))
    LW = 380
    PX0, PX1 = 450, 1010
    heads = []
    ph = []
    for r in rows:
        left = block_h(r["label"], LW, FS_SMALL, 700) + 6 + block_h(r["asm"], LW, FS_MIN)
        right = 134 + (50 if r["ref"] else 0)
        ftxt = "%s %s: %s" % (T("Formula", "Формула"), r["id"], r["formula"])
        r["ftxt"] = ftxt
        fh = block_h(ftxt, W - 88, FS_MIN)
        ph.append(max(left + 24, right) + fh + 14)
    take = T("Illustration only: outputs follow from the assumptions A01–A03 and registered inputs; no revenue is evidenced yet.",
             "Только иллюстрация: результаты следуют из допущений A01–A03 и зарегистрированных входных данных; выручка не подтверждена.")
    y0 = 96 + block_h(take, W - 48, FS_BODY, 700, 22) + 16
    ch = y0 + sum(ph) + 12 * len(ph)
    cap, status = captions(ctx, lang)
    status = T("Status - SCENARIO: S01, S02, S03, S08 are computed from assumptions, not observed; C14, C15 are the repository's own model lines.",
               "Статус - SCENARIO: S01, S02, S03, S08 рассчитаны из допущений, а не наблюдаются; C14, C15 - собственные модельные строки репозитория.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    cs = lambda r, i: plain_money(r["vals"][i], r["cur"], lang)
    desc = T("SCENARIO, not a fact. Low / base / high outputs: ", "SCENARIO, не факт. Низкий / базовый / высокий результат: ") + "; ".join(
        "%s %s" % (r["id"], " / ".join(cs(r, i) for i in range(len(r["vals"])))) for r in rows) + ". " + T(
        "Repository model lines for comparison: C15 %s to %s, C14 %s to %s per year.",
        "Для сравнения модельные строки репозитория: C15 от %s до %s, C14 от %s до %s в год.") % (
        kfmt(float(CLM["C15"]["value_low"]), "$", lang), kfmt(float(CLM["C15"]["value_high"]), "$", lang),
        kfmt(float(CLM["C14"]["value_low"]), "$", lang), kfmt(float(CLM["C14"]["value_high"]), "$", lang))
    c = make_canvas(H, T("SCENARIO — not a fact: ASRP revenue lines", "SCENARIO — не факт: линии выручки ASRP"),
                    T("Low / base / high; each row has its own linear scale from 0", "Низкий / базовый / высокий; у каждой строки своя шкала от 0"),
                    sword("SCENARIO", lang), desc)
    banner(c, 106, take, AMBER)
    y = y0
    for r, h in zip(rows, ph):
        c.panel(24, y, W - 48, h, None, AMBER)
        ty = lines_put(c, 44, y + 28, r["label"], LW, FS_SMALL, INK, 700) + 4
        lines_put(c, 44, ty, r["asm"], LW, FS_MIN, MUTED)
        top = max([r["vals"][-1]] + ([r["ref"][2]] if r["ref"] else [])) * 1.12
        X = lambda v: PX0 + v / top * (PX1 - PX0)
        cy = y + 76
        put(c, W - 40, y + 26, r["unit"] if lang == "en" else UNIT_RU[r["unit"]], FS_MIN, MUTED, "end", box=200)
        line(c, PX0, cy, PX1, cy, LINE, 1.5, 0.9)
        line(c, PX0, cy - 6, PX0, cy + 6, MUTED, 1.5, 0.9)          # the scale starts at 0 here
        line(c, X(r["vals"][0]), cy, X(r["vals"][-1]), cy, AMBER, 4, 0.8)
        names = [T("low", "низкий"), T("base", "базовый"), T("high", "высокий")] if len(r["vals"]) == 3 else [T("low", "низкий"), T("high", "высокий")]
        last_end, tier = -1e9, 0
        for i, v in enumerate(r["vals"]):
            xx = X(v)
            base = len(r["vals"]) == 3 and i == 1
            c.add(glyph("diamond" if base else "circle", xx, cy, AMBER, 7, hollow=not base))
            lab = "%s %s" % (names[i], plain_money(v, r["cur"], lang))
            wd = text_width(lab, FS_SMALL, True)
            if base:                # the base case sits under the line, low and high above it
                put(c, xx, cy + 30, lab, FS_SMALL, INK, "middle", 800, box=wd + 6)
                continue
            tier = 1 if xx - wd / 2 < last_end + 8 and tier == 0 else 0
            ly = cy - 20 - 22 * tier
            if tier:
                line(c, xx, cy - 9, xx, ly + 4, AMBER, 1, 0.7)
            else:
                last_end = xx + wd / 2
            put(c, xx, ly, lab, FS_SMALL, INK, "middle", 800, box=wd + 6)
        if r["ref"]:
            rid, lo, hi, scope = r["ref"]
            rect(c, X(lo), cy + 44, X(hi) - X(lo), 16, VIOLET, 0.25, VIOLET, 1.6, 8)
            rl = T("repository model %s (%s): %s – %s", "модель репозитория %s (%s): %s – %s") % (
                rid, scope, kfmt(lo, r["cur"], lang), kfmt(hi, r["cur"], lang))
            put(c, PX0, cy + 82, rl, FS_MIN, VIOLET, "start", 700, box=W - 40 - PX0)
        lines_put(c, 44, y + h - block_h(r["ftxt"], W - 88, FS_MIN) - 2 + 0, r["ftxt"], W - 88, FS_MIN, MUTED)
        y += h + 12
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
# 7. lucid-dream research
def fig_lucid(lang):
    T = tt(lang)
    ctx = Ctx()
    rows = [ctx.g("R8-%03d" % n) for n in range(51, 75)]
    cnts = [float(r["value"]) for r in rows]
    years = [re.match(r"\d{4}", r["period"]).group(0) for r in rows]
    partial = [("partial" in r["period"]) for r in rows]
    n = len(rows)
    d51, d52, c05, r49 = ctx.g("D51"), ctx.g("D52"), ctx.g("C05"), ctx.g("R8-049")
    refs = re.findall(r"R\d-\d{3}", d51["formula"])        # end, start
    y_end, y_start = ctx.g(refs[0])["period"], ctx.g(refs[1])["period"]
    refs52 = re.findall(r"R\d-\d{3}", d52["formula"])
    y52a, y52b = ctx.g(refs52[0])["period"], ctx.g(refs52[-1])["period"]
    idx = {rows[i]["period"][:4] if not partial[i] else rows[i]["period"][:4]: i for i in range(n)}
    pk = lambda y: idx[y]
    x0, x1 = 80, 1140
    pitch = (x1 - x0) / n
    bw = pitch * 0.62
    note = T("Repository claim C05: %s per year. Probable origin, R8-049 (%s): %s per year for Scopus, %s - a different database and period, not comparable with the PubMed counts below.",
             "Заявление репозитория C05: %s в год. Вероятный источник, R8-049 (%s): %s в год по Scopus, %s - другая база и период, несопоставимо со счётом PubMed ниже.") % (
        pct(c05["value"], lang), sword(r49["status"], lang), pct(r49["value"], lang), r49["period"])
    nh = block_h(note, W - 80, FS_SMALL)
    take = T("Publications on lucid dreaming grew %s a year from %s to %s (compound); %s records in %s–%s.",
             "Число публикаций об осознанных сновидениях росло на %s в год с %s по %s (сложный процент); %s записей за %s–%s.") % (
        pct(d51["value"], lang), y_start, y_end, fnum(d52["value"], lang, 0), y52a, y52b)
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    yn = 96 + th + 12
    ytop = yn + nh + 30 + 40
    ybot = ytop + 300
    ch = ybot + 136
    cap, status = captions(ctx, lang)
    status = T("Status - VERIFIED: live PubMed counts (R8-051…R8-074), will drift; R8-049 is SECONDARY; C05 is a repository claim.",
               "Статус - VERIFIED: живой счёт PubMed (R8-051…R8-074), будет меняться; R8-049 - SECONDARY; C05 - заявление репозитория.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("PubMed records for lucid dream* per year. %s Last year %s is partial. Claim C05 %s per year is not comparable.",
             "Записи PubMed по lucid dream* по годам. %s Последний год %s неполный. Заявление C05 %s в год несопоставимо.") % (
        take, rows[-1]["period"][:4], pct(c05["value"], lang))
    c = make_canvas(H, T("Lucid-dream research output", "Научные публикации об осознанных сновидениях"),
                    T("PubMed records per year for “lucid dream*” (count)", "Записи PubMed в год по «lucid dream*» (штук)"),
                    sword("VERIFIED", lang), desc)
    c.add(HATCH_DEF)
    banner(c, 106, take, GOLD)
    c.panel(24, yn, W - 48, nh + 24, None, AMBER)
    lines_put(c, 44, yn + 26, note, W - 80, FS_SMALL, INK)
    step = nice_step(max(cnts), 5)
    vmax = math.ceil(max(cnts) / step) * step
    Y = lambda v: ybot - v / vmax * (ybot - ytop)
    k = 0
    while k * step <= vmax + 1e-9:
        val = k * step
        line(c, x0, Y(val), x1, Y(val), LINE, 1, 0.55)
        put(c, x0 - 10, Y(val) + 5, fnum(val, lang, 0), FS_MIN, MUTED, "end", box=60)
        k += 1
    put(c, x0 - 10, ytop - 26, T("records", "записей"), FS_MIN, MUTED, "end", box=140)
    for i, r in enumerate(rows):
        bx = x0 + i * pitch + (pitch - bw) / 2
        yv = Y(cnts[i])
        if partial[i]:
            rect(c, bx, yv, bw, ybot - yv, "url(#hatch)", 1, TEAL, 1.6, 2, "5 3")
        else:
            rect(c, bx, yv, bw, ybot - yv, TEAL, 0.9, TEAL, 1, 2)
        put(c, bx + bw / 2, yv - 7, fnum(r["value"], lang, 0), FS_MIN, INK, "middle", 700, box=pitch)
        put(c, bx + bw / 2, ybot + 22, years[i], FS_MIN, MUTED, "middle", 400, box=pitch + 6)
    # sampled years separator
    nsamp = sum(1 for y in years if int(y) < int(years[0]) + 20 and years.index(y) < 3)
    sx = x0 + 3 * pitch
    line(c, sx, ytop, sx, ybot + 30, MUTED, 1.2, 0.8, "4 4")
    put(c, x0 + 4, ytop + 20, T("sampled years", "выборочно"), FS_MIN, MUTED, "start", 400, box=3 * pitch - 6)
    put(c, sx + 8, ytop + 20, T("every year from %s", "каждый год с %s") % years[3], FS_MIN, MUTED, "start", 400, box=300)
    # partial label
    put(c, x1, ytop + 20, T("%s: partial year", "%s: неполный год") % years[-1], FS_MIN, TEAL, "end", 700, box=260)
    put(c, x1, ytop + 40, T("(indexing lag)", "(задержка индексации)"), FS_MIN, TEAL, "end", 400, box=260)
    # brackets
    def bracket(ya, yb, yy, label, col):
        xa = x0 + pk(ya) * pitch + (pitch - bw) / 2
        xb = x0 + pk(yb) * pitch + (pitch + bw) / 2
        line(c, xa, yy, xb, yy, col, 2, 1)
        line(c, xa, yy - 6, xa, yy, col, 2, 1)
        line(c, xb, yy - 6, xb, yy, col, 2, 1)
        mid = (xa + xb) / 2
        wd = text_width(label, FS_SMALL, True)
        mx = min(max(mid, 24 + wd / 2), W - 24 - wd / 2)
        put(c, mx, yy + 22, label, FS_SMALL, col, "middle", 700, box=wd + 4)
    bracket(y_start, y_end, ybot + 46, T("D51: %s per year, compound, %s → %s", "D51: %s в год, сложный процент, %s → %s") % (
        pct(d51["value"], lang), y_start, y_end), GOLD)
    bracket(y52a, y52b, ybot + 100, T("D52: %s records, %s–%s", "D52: %s записей, %s–%s") % (
        fnum(d52["value"], lang, 0), y52a, y52b), GREEN)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
FIGURES = [("market-evidence-coverage", fig_coverage), ("market-claim-checks", fig_claims),
           ("market-cocoa-price", fig_cocoa), ("market-nft-volume", fig_nft),
           ("market-estimate-spread", fig_spread), ("market-scenarios", fig_scen),
           ("market-lucid-dream-research", fig_lucid)]


def main():
    man = {"generated_by": "tools/gen_market_figures.py", "figures": {}}
    svgs = []
    for stem, fn in FIGURES:
        entry = None
        for lang in LANGS:
            c, ctx, cap = fn(lang)
            rel = "%s/%s.%s.svg" % (OUT, stem, lang)
            c.save(rel)
            svgs.append(rel)
            if entry is None:
                entry = {"register_ids": list(ctx.ids), "source_caption": {}}
            if entry["register_ids"] != list(ctx.ids):
                raise SystemExit("EN and RU read different ids for %s" % stem)
            entry["source_caption"][lang] = cap[lang]
        entry["files"] = ["%s.%s.%s" % (stem, lg, ext) for lg in LANGS for ext in ("svg", "png")]
        man["figures"][stem] = entry
    mp = os.path.join(ROOT, OUT, "figures_manifest.json")
    with open(mp, "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("wrote", OUT + "/figures_manifest.json")
    tool = RSVG if os.path.exists(RSVG) else shutil.which("rsvg-convert")
    if not tool:
        print("rsvg-convert not found: SVG files written, PNG twins NOT rendered", file=sys.stderr)
        return 1
    bad = 0
    for rel in svgs:
        src = os.path.join(ROOT, rel)
        dst = src[:-4] + ".png"
        r = subprocess.run([tool, "-o", dst, src], capture_output=True, text=True)
        if r.returncode:
            bad += 1
            print("rsvg-convert failed for", rel, r.stderr.strip(), file=sys.stderr)
    print("png twins:", len(svgs) - bad, "of", len(svgs))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
