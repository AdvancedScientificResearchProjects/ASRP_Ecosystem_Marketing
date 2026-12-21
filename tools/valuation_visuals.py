#!/usr/bin/env python3
"""Valuation infographics v2 for the ASRP ecosystem marketing repository.

Called from tools/build_visuals.py (so tests run this code with every build).

Every figure is a sourced copy, never an invention:
  * computed assets come from the sibling repositories' live valuation models, both dated
    2026-12-01: ASRP_Agents_Hierarchy/AGENT_VALUATION.md (scripts/agent_valuation.py) and
    ASRP_AION_Command_Center/docs/00-overview/AION_VALUATION.md (tools/aion_valuation.py --check);
  * this repository's own ranges come from docs/VALUATION.md (scorecard, comparables, options).
Nothing here is a realized value: every chart carries the "potential, not realized" wording.

ASRP visual standard (tools/svgkit.py): title/desc/viewBox/role, measured text that must fit,
statuses as words, one token palette. Languages stay separated: *.en.svg vs *.ru.svg.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import (  # noqa: E402,F401,F403
    BG0, PANEL, LINE, INK, MUTED, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE,
    FS_KICKER, FS_BODY, FS_SMALL, FS_MIN, RADIUS,
    text, fit, wrap as _wrap_plain, svg_open, write, text_width,
)
import re as _re_w
import svgkit as _svgkit  # noqa: E402

_GLUE_UNIT = _re_w.compile(r"^(/|млн|млрд|тыс\.?|т\.?|м|к|B|M|K|%|мес\.?|год|лет|yr|mo|months?|years?)[,.;:)]*$")


def wrap(s, size, width, bold=False):
    """Greedy word wrap that never breaks a number from its unit ('$2 / млн', '$5 M')
    nor a lone '+' / '−' from the word after it: glued tokens are wrapped as one unit."""
    # a parenthesised status in capitals ("(НЕ ПРОВЕРЕНО)") is one unit
    s = _re_w.sub(r"\([A-ZА-ЯЁ][A-ZА-ЯЁ /]*[A-ZА-ЯЁ]\)", lambda m: m.group(0).replace(" ", "\x01"), s)
    toks, out = s.split(" "), []
    for t in toks:
        prev = out[-1] if out else None
        if prev is not None and (
                (_re_w.search(r"\d", prev.split("\x00")[-1]) and _GLUE_UNIT.match(t))
                or prev.split("\x00")[-1] == "/" or (len(out) == 1 and prev in ("+", "−"))):   # a leading '+' stays with its word
            out[-1] = prev + "\x00" + t
        else:
            out.append(t)
    lines, cur = [], ""
    for g in out:
        g = g.replace("\x00", " ").replace("\x01", " ")
        trial = (cur + " " + g).strip()
        if cur and text_width(trial, size, bold) > width:
            lines.append(cur)
            cur = g
        else:
            cur = trial
    if cur:
        lines.append(cur)
    for ln in lines:
        fit(ln, size, width, bold)
    return lines

# --- sourced numbers (USD) --------------------------------------------------------------------
# (p10, p50, p90) for computed assets; point values repeated across the tuple.
HIER = (244937, 425308, 713906)          # ASRP Agents Hierarchy, AGENT_VALUATION.md 2026-12-01
AION = (122547, 739287, 1392310)         # AION Command Center as-is, AION_VALUATION.md v2
UAP_COURSE = (64000, 64000, 64000)       # AION_VALUATION.md section A2 (separate asset)
VAULT = (32000, 32000, 32000)            # curation only; models themselves $0 (open source)
UAP_KB = (20000, 20000, 20000)           # AION_VALUATION.md section A2
BRAND = (2000, 2000, 2000)               # relief-from-royalty, AION_VALUATION.md section A2
OTHER = tuple(sum(x) for x in zip(UAP_COURSE, VAULT, UAP_KB, BRAND))
CORE = tuple(sum(x) for x in zip(HIER, AION, OTHER))  # 485 484 / 1 282 595 / 2 224 216

STAFF_EQ = 114722000                     # reference metric, never added to any value
TENDER_LO, TENDER_HI = 5_000_000, 25_000_000   # program envelope IF contracted (AAWSAP-class)
CF_BASE = (50000, 250000)                # crowdfunding base goal, planned not launched

CONSERV = (1.2e6, 2.0e6)   # cost floor: core P10 + measured repos discounted (raw corpora)
BASE = (4.0e6, 6.0e6)      # scorecard mid + measured portfolio $2.32M + patron validation
UPSIDE = (10.0e6, 22.0e6)  # patents granted AND B2G/B2B contracts landed
DASH_CONSERV = (1.5e6, 2.2e6)  # dashboard only: conservative as in docs/VALUATION.md scenario table (cost floor + IP mid)


def fmt_usd(v):
    return "${:,}".format(int(round(v))).replace(",", " ")


# --- shared small components ------------------------------------------------------------------
def range_bar(o, y, lo, hi, vmax, tx0, tx1, color, label, sub, value_text):
    """One scenario range bar. Label/sub on the left, value text to the right of the bar."""
    label_w = tx0 - 24 - 16
    o.append(text(24, y + 21, label, 15, INK, "start", 700, 0, label_w))
    if sub:
        o.append(text(24, y + 44, sub, FS_SMALL, MUTED, "start", 400, 0, label_w))
    ppm = (tx1 - tx0) / vmax
    x0, x1 = tx0 + lo * ppm, tx0 + hi * ppm
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-opacity='0.6'/>"
             % (tx0, y + 23, tx1, y + 23, LINE))
    o.append("<rect x='%.1f' y='%d' width='%.1f' height='26' rx='13' fill='%s' fill-opacity='0.25' "
             "stroke='%s' stroke-width='1.8'/>" % (x0, y + 10, x1 - x0, color, color))
    box = 1200 - (x1 + 10) - 24
    if box >= 95:
        o.append(text("%.1f" % (x1 + 10), y + 28, value_text, 15, color, "start", 800, 0, box))
    else:
        o.append(text("%.1f" % (x1 - 12), y + 28, value_text, 15, INK, "end", 800, 0, x1 - x0 - 24))


def _tick_label(val, ru=False):
    """True tick value in USD as a short label: 0, 200K, 1M, 1.2M (RU: 200 тыс., 1,2 млн)."""
    if val == 0:
        return "0"
    if val >= 1e6:
        n, u = "%g" % round(val / 1e6, 3), (" млн" if ru else "M")
    else:
        n, u = "%g" % round(val / 1e3, 3), (" тыс." if ru else "K")
    return (n.replace(".", ",") if ru else n) + u


def axis_ticks(o, y, vmax, tx0, tx1, unit, step, ru=False):
    for v in range(0, int(vmax / step) + 1):
        x = tx0 + v * step * (tx1 - tx0) / vmax
        lbl = _tick_label(v * step, ru)
        o.append(text("%.1f" % x, y, lbl, FS_MIN, MUTED, "middle", 400, 0, 90))


def chip(o, x, y, w, s, color, box_extra=None):
    o.append("<rect x='%d' y='%d' width='%d' height='36' rx='18' fill='%s' fill-opacity='0.08' stroke='%s'/>"
             % (x, y, w, color, color))
    bw = w - 24 if box_extra is None else box_extra
    o.append(text(x + w / 2, y + 23, s, FS_SMALL, INK, "middle", 700, 0, bw))



# --- v3 design system (art-direction & UX/UI agent team) --------------------------------------
# layered depth: starfields, nebulae, glass panels, extruded 3D bars, shimmer sweeps, glow pulses.
import random as _rnd

def _shade(hex_color, f):
    """f<1 darker, f>1 lighter. Outside the VALUATION-only figures the family palette has no derived shades: the
    colour is returned as it is (flat faces; depth comes from opacity and outline)."""
    if not _svgkit.LEGACY_MEASURE[0]:
        return hex_color
    h = hex_color.lstrip('#')
    r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    if f <= 1:
        r, g, b = (int(c * f) for c in (r, g, b))
    else:
        r, g, b = (min(255, int(c + (255 - c) * (f - 1))) for c in (r, g, b))
    return '#%02x%02x%02x' % (r, g, b)

_DEFCOUNT = [0]

def _uid():
    _DEFCOUNT[0] += 1
    return "g%d" % _DEFCOUNT[0]

def lin_grad(o, c1, c2, x1=0, y1=0, x2=0, y2=1):
    gid = _uid()
    o.append("<defs><linearGradient id='%s' x1='%s' y1='%s' x2='%s' y2='%s'>"
             "<stop offset='0' stop-color='%s'/><stop offset='1' stop-color='%s'/></linearGradient></defs>"
             % (gid, x1, y1, x2, y2, c1, c2))
    return gid

def radial_glow(o, cx, cy, r, col, op=0.30):
    gid = _uid()
    o.append("<defs><radialGradient id='%s'><stop offset='0' stop-color='%s' stop-opacity='%.2f'/>"
             "<stop offset='1' stop-color='%s' stop-opacity='0'/></radialGradient></defs>" % (gid, col, op, col))
    o.append("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='url(#%s)' data-decor='1'/>" % (cx, cy, r, gid))

def starfield(o, W, H, n=110, seed=42, y0=76, y1=None):
    y1 = H - 24 if y1 is None else y1
    rnd = _rnd.Random(seed)
    o.append("<g>")
    for _ in range(n):
        x, y = rnd.uniform(10, W - 10), rnd.uniform(y0, y1)
        r = rnd.choice([0.8, 1.0, 1.4, 1.9])
        col = rnd.choice([INK, TEAL, GOLD, VIOLET, BLUE, MUTED])
        dur = rnd.uniform(2.4, 5.6); beg = rnd.uniform(0, 4)
        o.append(("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s' opacity='0.55'>"
                  "<animate attributeName='opacity' values='0.55;0.08;0.55' dur='%.1fs' begin='%.1fs' repeatCount='indefinite'/>"
                  "</circle>" % (x, y, r, col, dur, beg)).replace("<circle ", '<circle data-decor="1" '))
    o.append("</g>")

def glass(o, x, y, w, h, col=LINE, op=0.62, rx=14, glow_col=None):
    """Glass panel: translucent body, gradient border, top highlight, optional under-glow."""
    bg = lin_grad(o, _shade(col, 0.9), _shade(col, 1.35))
    if glow_col:
        o.append("<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' opacity='0.16' filter='url(#glow)'/>"
                 % (x + 3, y + 3, w, h, rx, glow_col))
    o.append("<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' fill-opacity='%.2f' stroke='url(#%s)' stroke-width='1.4'/>"
             % (x, y, w, h, rx, PANEL, op, bg))
    o.append("<rect x='%d' y='%d' width='%d' height='%.1f' rx='%d' fill='#ffffff' opacity='0.05'/>"
             % (x + 2, y + 2, w - 4, h * 0.16, rx - 2))

def bar3d_h(o, x, y, w, h, color, depth=7, shimmer=True, glow=False, label_clip=None):
    """Extruded horizontal bar: gradient front + gloss + top face + right side; shimmer sweep."""
    light = _shade(color, 1.5); dark = _shade(color, 0.55)
    if glow:
        o.append("<rect x='%d' y='%d' width='%.1f' height='%d' rx='6' fill='%s' opacity='0.35' filter='url(#glow)'/>"
                 % (x, y - 2, w + depth, h + 4, color))
    g = lin_grad(o, light, color, 0, 0, 0, 1)
    o.append("<rect x='%d' y='%d' width='%.1f' height='%d' fill='url(#%s)' stroke='%s' stroke-width='1'/>"
             % (x, y, w, h, g, dark))
    o.append("<rect x='%d' y='%d' width='%.1f' height='%.1f' fill='#ffffff' opacity='0.16'/>"
             % (x + 1, y + 1, max(w - 2, 2), h * 0.32))
    o.append("<path d='M%d,%d L%.1f,%d L%.1f,%d L%.1f,%d Z' fill='%s'/>"
             % (x, y, x + w, y, x + w + depth, y - depth, x + depth, y - depth, light))
    o.append("<path d='M%.1f,%d L%.1f,%d L%.1f,%d L%.1f,%d Z' fill='%s'/>"
             % (x + w, y, x + w + depth, y - depth, x + w + depth, y + h - depth, x + w, y + h, dark))
    if shimmer and w > 60:
        cid = _uid()
        o.append("<defs><clipPath id='%s'><rect x='%d' y='%d' width='%.1f' height='%d'/></clipPath></defs>"
                 % (cid, x, y, w, h))
        o.append("<g clip-path='url(#%s)'><rect data-decor='1' x='%d' y='%d' width='34' height='%d' fill='#ffffff' opacity='0.28'>"
                 "<animate attributeName='x' from='%d' to='%.1f' dur='2.6s' repeatCount='indefinite'/>"
                 "</rect></g>" % (cid, x - 40, y, h, x - 40, x + w + 6))

def glow_num(o, x, y, s, size, col, anchor="middle", weight=800, box=None):
    """Number with a soft glow behind (blur copy)."""
    o.append("<g opacity='0.85' filter='url(#glow)'>%s</g>" % text(x, y, s, size, col, anchor, weight, 0, box))
    o.append(text(x, y, s, size, INK, anchor, weight, 0, box))

def credit(o, W, H, s_en):
    o.append(text(W - 24, H - 6, "design: art-direction · UX/UI · motion agents", FS_MIN,
                  MUTED, "end", 400, 0, 420))

# --- dashboard --------------------------------------------------------------------------------
VAL_DASH = {
    "en": {
        "title": "ASRP ecosystem valuation — modelled scenarios, not a market price",
        "desc": ("Valuation dashboard. Modelled scenarios, not a market price: conservative 1.5 to 2.2 million "
                 "dollars (cost floor: cost basis at floor plus the patent applications at cost, mid), base 4 to 6 "
                 "million (scorecard mid plus a cost basis of about 1.95 million plus patron validation), upside 10 "
                 "to 22 million (conditional: only if patents are granted and B2G/B2B contracts are signed). "
                 "Computed asset core from the sibling repositories' live models, 2026-12-01: AION 739,287 dollars, "
                 "Agents Hierarchy 425,308 dollars, other assets 118,000 dollars, total 1,282,595 dollars at P50; "
                 "range 485,484 to 2,224,216 dollars P10 to P90. Cost basis and references: cost basis about 1.95 "
                 "million dollars (human-team nominal 2.62 million); tender envelope 5 to 25 million dollars per "
                 "program, only if contracted; staffing equivalent 114.7 million dollars per year is a reference "
                 "metric, never added to value. The crowdfunding goal of 50 to 250 thousand dollars is planned and "
                 "not shown."),
        "sub": "Ranges from docs/VALUATION.md; asset core from the sibling repositories' live models (2026-12-01)",
        "tag": "ASRP · VALUATION",
        "scen_lbl": "MODELLED SCENARIOS — NOT A MARKET PRICE",
        "scen": [
            ("Conservative — cost floor", "cost basis at floor + patent applications at cost", DASH_CONSERV, "model",
             "$1.5–2.2M"),
            ("Base — scorecard + cost basis", "scorecard mid + ≈$1.95M cost basis", BASE, "model", "$4–6M"),
            ("Upside — conditional", "only if patents are granted and contracts land", UPSIDE, "cond", "$10–22M"),
        ],
        "core_lbl": "COMPUTED ASSET CORE — LIVE MODELS, 2026-12-01",
        "core_total": "P50 total, computed",
        "core_p10": "P10",
        "core_p50": "P50",
        "core_p90": "P90",
        "seg_lbl": ["AION", "Hierarchy", "Other"],
        "other_note": "Other = UAP course · Vault curation · knowledge base · brand",
        "range_lbl": "P10 – P90 range of the core",
        "ref_lbl": "COST BASIS AND REFERENCES",
        "chips": [
            ("Cost basis ≈$1.95M", "measured, AI-calibrated · human-team nominal $2.62M", "computed"),
            ("Tender envelope $5–25M", "per program, only if contracted", "cond"),
            ("Staffing equivalent $114.7M/yr", "reference metric, never added to value", "ref"),
        ],
        "legend": [("computed", "computed (live model)"), ("model", "modelled range"),
                   ("cond", "conditional / only if contracted"), ("ref", "reference, never added")],
        "foot": "Potential, not realized. No revenue booked, no patent granted, no signed customer. Not a public offer.",
    },
    "ru": {
        "title": "Оценка экосистемы ASRP — модельные сценарии, не рыночная цена",
        "desc": ("Панель оценки. Модельные сценарии, не рыночная цена: консервативный 1,5–2,2 млн долларов "
                 "(затратный пол: затратная база на полу плюс патентные заявки по затратам, середина), базовый "
                 "4–6 млн (середина скоринга плюс затратная база около 1,95 млн плюс валидация меценатами), "
                 "верхний 10–22 млн (условный: только при выданных патентах и подписанных контрактах B2G/B2B). "
                 "Вычисленное ядро активов из живых моделей смежных репозиториев, 2026-12-01: AION 739 287 "
                 "долларов, иерархия агентов 425 308 долларов, прочие активы 118 000 долларов, итого 1 282 595 "
                 "доллара на P50; диапазон 485 484 – 2 224 216 долларов P10–P90. Затратная база и справочные "
                 "цифры: затратная база около 1,95 млн долларов (номинал команды 2,62 млн); тендерный коридор "
                 "5–25 млн долларов на программу, только при контракте; штатный эквивалент 114,7 млн долларов "
                 "в год — справочная метрика, никогда не прибавляется к стоимости. Цель краудфандинга "
                 "50–250 тыс. долларов в планах и не показана."),
        "sub": "Диапазоны из docs/VALUATION.ru.md; ядро активов из живых моделей смежных репозиториев (2026-12-01)",
        "tag": "ASRP · ОЦЕНКА",
        "scen_lbl": "МОДЕЛЬНЫЕ СЦЕНАРИИ — НЕ РЫНОЧНАЯ ЦЕНА",
        "scen": [
            ("Консервативный — затратный пол", "затратная база на полу + патентные заявки по затратам",
             DASH_CONSERV, "model", "$1,5–2,2 млн"),
            ("Базовый — скоринг + затратная база", "середина скоринга + затратная база ≈$1,95 млн", BASE, "model",
             "$4–6 млн"),
            ("Верхний — условный", "только если патенты выданы и есть контракты", UPSIDE, "cond", "$10–22 млн"),
        ],
        "core_lbl": "ВЫЧИСЛЕННОЕ ЯДРО АКТИВОВ — ЖИВЫЕ МОДЕЛИ, 2026-12-01",
        "core_total": "итого P50, вычислено",
        "core_p10": "P10",
        "core_p50": "P50",
        "core_p90": "P90",
        "seg_lbl": ["AION", "Иерархия", "Прочее"],
        "other_note": "Прочее = курс UAP · курация Vault · база знаний · бренд",
        "range_lbl": "Диапазон ядра P10 – P90",
        "ref_lbl": "ЗАТРАТНАЯ БАЗА И СПРАВОЧНЫЕ ЦИФРЫ",
        "chips": [
            ("Затратная база ≈$1,95 млн", "измерено, AI-калибровка · номинал команды $2,62 млн", "computed"),
            ("Тендерный коридор $5–25 млн", "на программу, только при контракте", "cond"),
            ("Штатный эквивалент $114,7\u00a0млн/год", "справочно, к стоимости не прибавляется", "ref"),
        ],
        "legend": [("computed", "вычислено (живая модель)"), ("model", "модельный диапазон"),
                   ("cond", "условно / только при контракте"), ("ref", "справочно, не прибавляется")],
        "foot": "Потенциал, не реализовано. Выручки нет, патенты не выданы, подписанных клиентов нет. Не публичная офферта.",
    },
}
# --- family flat style (README figures: dashboard, lenses, map) -------------------------------
# No starfield, glow, 3D or credit line: card gradient + PANEL cards with a border, flat bars, status = glyph + word.
SEG_COLORS = [TEAL, VIOLET, MUTED]
# kind -> colour of the glyph and of its word. computed = sky filled; model = violet outline; cond = slate dashed
# (conditional / only if contracted / analogy); stated = slate diamond; app = violet triangle (patent application,
# never "portfolio"); ref = slate hollow circle (reference metric, never added).
VKIND = {"computed": TEAL, "model": VIOLET, "cond": MUTED, "stated": MUTED, "app": VIOLET, "ref": MUTED}
VGW = 21   # glyph 13 + gap 8


def usd(v, lang):
    """$1,282,595 in English, $1 282 595 (NBSP) in Russian."""
    s = "${:,}".format(int(round(v)))
    return s if lang == "en" else s.replace(",", "\u00a0")


def vglyph(o, kind, x, y):
    """13-unit status glyph, left edge x, sitting on text baseline y."""
    col, t = VKIND[kind], y - 12
    if kind == "computed":
        o.append("<rect x='%.1f' y='%.1f' width='13' height='13' rx='2' fill='%s'/>" % (x, t, col))
    elif kind == "model":
        o.append("<rect x='%.1f' y='%.1f' width='12' height='12' rx='2' fill='none' stroke='%s' stroke-width='1.8'/>"
                 % (x + .5, t + .5, col))
    elif kind == "cond":
        o.append("<rect x='%.1f' y='%.1f' width='12' height='12' rx='2' fill='none' stroke='%s' stroke-width='1.6' "
                 "stroke-dasharray='3 2.4'/>" % (x + .5, t + .5, AMBER))
    elif kind == "stated":   # absolute points: the acceptance gate reads every pair as a position
        o.append("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s'/>"
                 % (x + 6.5, t, x + 13, t + 6.5, x + 6.5, t + 13, x, t + 6.5, col))
    elif kind == "app":
        o.append("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s'/>" % (x, t + 13, x + 6.5, t + 1, x + 13, t + 13, col))
    elif kind == "ref":
        o.append("<circle cx='%.1f' cy='%.1f' r='5.6' fill='none' stroke='%s' stroke-width='1.6'/>" % (x + 6.5, t + 6.5, col))


def vstatus(o, kind, word, x, y, width, size=FS_SMALL):
    """Glyph + bold status word in the status colour."""
    vglyph(o, kind, x, y)
    o.append(text(x + VGW, y, word, size, VKIND[kind] if kind not in ("cond", "ref", "stated") else MUTED,
                  "start", 700, 0, width - VGW))


def vpanel(o, x, y, w, h, dashed=False, stroke=LINE):
    dash = " stroke-dasharray='7 5'" if dashed else ""
    o.append("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='%d' fill='%s' stroke='%s' stroke-width='1.4'%s/>"
             % (x, y, w, h, RADIUS, PANEL, AMBER if dashed else stroke, dash))


def vbar(o, x, y, w, h, kind):
    """Flat range bar: 25 % tint + outline in the status colour; conditional = dashed slate outline only."""
    if kind == "cond":
        o.append("<rect x='%.1f' y='%.1f' width='%.1f' height='%d' rx='4' fill='none' stroke='%s' stroke-width='1.8' "
                 "stroke-dasharray='6 4'/>" % (x, y, w, h, AMBER))
    else:
        col = VKIND[kind]
        o.append("<rect x='%.1f' y='%.1f' width='%.1f' height='%d' rx='4' fill='%s' fill-opacity='0.3' stroke='%s' "
                 "stroke-width='1.8'/>" % (x, y, w, h, col, col))


def vlegend(o, x, y, items, width, size=FS_SMALL, gap=28, pitch=24):
    """One legend line (wraps when needed): glyph then word in muted. Returns the last baseline."""
    x0 = x
    for kind, word in items:
        need = VGW + text_width(word, size)
        if x > x0 and x + need > x0 + width:
            x, y = x0, y + pitch
        vglyph(o, kind, x, y)
        o.append(text(x + VGW, y, word, size, MUTED, "start", 400, 0, need - VGW + 2))
        x += need + gap
    return y


def vhead(o, c, W, tag_w=230):
    """Title (26 bold, wraps to 2 lines), subtitle, tag top right. Returns the y below the subtitle."""
    y = 46
    for ln in wrap(c["title"], 26, W - 48 - tag_w - 24, True):
        o.append(text(24, y, ln, 26, INK, "start", 700, 0, W - 48 - tag_w - 24))
        y += 32
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, tag_w))
    for ln in wrap(c["sub"], FS_KICKER, W - 48):
        o.append(text(24, y - 6, ln, FS_KICKER, MUTED, "start", 400, 0, W - 48))
        y += 24
    return y


def caps(o, x, y, s, width, col=MUTED):
    o.append(text(x, y, s, FS_SMALL, col, "start", 700, 1.4, width))


def dashboard(lang):
    c = VAL_DASH[lang]
    W = 1200
    o = []
    y = vhead(o, c, W) + 14

    # 1. modelled scenarios: label | value | flat bar on a 0-24M track
    caps(o, 24, y, c["scen_lbl"], W - 48)
    y += 14
    lx, vx, tx0, tx1, vmax = 24, 536, 696, 1160, 24e6
    ppm = (tx1 - tx0) / vmax
    for label, sub, (lo, hi), kind, val in c["scen"]:
        vglyph(o, kind, lx, y + 26)
        o.append(text(lx + VGW, y + 26, label, 16, INK, "start", 700, 0, vx - lx - VGW - 16))
        o.append(text(lx + VGW, y + 48, sub, FS_SMALL, MUTED, "start", 400, 0, vx - lx - VGW - 16))
        o.append(text(vx, y + 34, val, 18, INK, "start", 700, 0, tx0 - vx - 16))
        o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='1.2'/>"
                 % (tx0, y + 29, tx1, y + 29, LINE))
        vbar(o, tx0 + lo * ppm, y + 18, (hi - lo) * ppm, 22, kind)
        y += 66
    for i in range(0, 5):
        xx = tx0 + i * 5e6 * ppm
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1.2'/>" % (xx, y + 2, xx, y + 8, MUTED))
        o.append(text("%.1f" % xx, y + 26, _tick_label(i * 5e6, lang == "ru"), FS_MIN, MUTED, "middle", 400, 0, 90))
    y += 52

    # 2. computed asset core: stacked flat bar, P50 total, P10-P90 whisker
    py, ph = y, 214
    vpanel(o, 24, py, W - 48, ph)
    vglyph(o, "computed", 48, py + 34)
    caps(o, 48 + VGW, py + 34, c["core_lbl"], 760, TEAL)
    cx0, cw = 48, 640
    total = CORE[1]
    x = cx0
    for i, v in enumerate([AION[1], HIER[1], OTHER[1]]):
        w = cw * v / total
        o.append("<rect x='%.1f' y='%d' width='%.1f' height='26' rx='3' fill='%s'/>" % (x, py + 54, w - 3, SEG_COLORS[i]))
        if i == 2:   # the narrow last segment: label right-aligned to its end
            o.append(text("%.1f" % (x + w - 3), py + 102, c["seg_lbl"][i], FS_SMALL, INK, "end", 700, 0, 120))
        else:
            o.append(text("%.1f" % (x + (w - 3) / 2), py + 102, c["seg_lbl"][i], FS_SMALL, INK, "middle", 700, 0,
                          max(w - 4, 60)))
        x += w
    rx = cx0 + cw + 48
    o.append(text(rx, py + 82, usd(total, lang), 32, INK, "start", 800, 0, W - 48 - rx))
    o.append(text(rx, py + 106, c["core_total"], FS_SMALL, TEAL, "start", 700, 0, W - 48 - rx))
    for j, ln in enumerate(wrap(c["other_note"], FS_SMALL, W - 48 - rx - 16)):
        o.append(text(rx, py + 140 + j * 21, ln, FS_SMALL, MUTED, "start", 400, 0, W - 48 - rx - 16))
    wy, wvmax = py + 152, 2.5e6
    o.append(text(cx0, wy - 18, c["range_lbl"], FS_SMALL, MUTED, "start", 400, 0, cw))
    pos = [cx0 + v * cw / wvmax for v in CORE]
    o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1.8'/>" % (pos[0], wy, pos[2], wy, TEAL))
    for xx, v, lbl in zip(pos, CORE, (c["core_p10"], c["core_p50"], c["core_p90"])):
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='1.8'/>"
                 % (xx, wy - 8, xx, wy + 8, TEAL))
        o.append(text("%.1f" % xx, wy + 30, "%s %s" % (lbl, usd(v, lang)), FS_SMALL, INK, "middle", 700 if lbl == "P50" else 400,
                      0, 190))
    y = py + ph + 40

    # 3. cost basis and references: three flat cards
    caps(o, 24, y, c["ref_lbl"], W - 48)
    y += 14
    gap = 16
    bw = (W - 48 - 2 * gap) / 3
    heads = [wrap(head, 17, bw - 32 - VGW, True) for head, _, _ in c["chips"]]
    body = [wrap(sub, FS_SMALL, bw - 32) for _, sub, _ in c["chips"]]
    nh = max(len(h) for h in heads)
    bh = 62 + 23 * (nh - 1) + 21 * max(len(b) for b in body)
    for i, (head, sub, kind) in enumerate(c["chips"]):
        bx = 24 + i * (bw + gap)
        vpanel(o, bx, y, bw, bh, dashed=(kind == "cond"))
        vglyph(o, kind, bx + 16, y + 32)
        for j, ln in enumerate(heads[i]):
            o.append(text("%.1f" % (bx + 16 + VGW), y + 32 + j * 23, ln, 17, INK, "start", 700, 0, bw - 32 - VGW))
        for j, ln in enumerate(body[i]):
            o.append(text("%.1f" % (bx + 16), y + 58 + 23 * (len(heads[i]) - 1) + j * 21, ln, FS_SMALL, MUTED, "start", 400, 0,
                          bw - 32))
    y += bh + 36
    y = vlegend(o, 24, y, c["legend"], W - 48)
    y += 34
    for ln in wrap(c["foot"], FS_SMALL, W - 48):
        o.append(text(24, y, ln, FS_SMALL, MUTED, "start", 400, 0, W - 48))
        y += 21
    H = int(y + 6)
    o.insert(0, svg_open(W, H, c["title"], c["desc"]))
    o.append("</svg>\n")
    return "\n".join(o)


# --- subsystem bars ---------------------------------------------------------------------------
VAL_SUB = {
    "en": {
        "title": "Subsystem valuation map — mid values, potential",
        "desc": ("Horizontal bars of subsystem values: repositories measured by tools/ecosystem_valuation.py "
                 "across local clones (cost approach, COCOMO II "
                 "AI-calibrated code channel plus authored-pages channel, maturity-discounted): AION "
                 "739,287 P50 and Agents Hierarchy 425,308 P50 from their live models; hypercomplex "
                 "numbers knowledge base 106,136 (corpus excluded); Arcanum12th school platform 109,455; "
                 "crowdfunding research 85,002; education and audience mid of 0 to 250 thousand = "
                 "125,000; DAAT Crystal study 44,496; patron traction mid 82,050; All Memory 28,173; "
                 "ASRP.art 27,885; IP portfolio mid 65,000; marketing hub 27,204; UAP course 64,000; "
                 "Models Vault curation 32,000; UAP knowledge base 20,000; AION brand 2,000; nine "
                 "smaller repos 37,510. GFS (private code) and commerce platforms are option-value "
                 "items without bars. All values potential."),
        "sub": "Measured by tools/ecosystem_valuation.py on local clones (2026-12-01); ranged rows are mid-points",
        "tag": "ASRP · VALUATION",
        "rows": [
            ("AION Command Center — as-is P50", AION[1], BLUE, True),
            ("ASRP Agents Hierarchy — P50", HIER[1], TEAL, True),
            ("Hypercomplex KB (corpus excluded)", 106136, VIOLET, True),
            ("Arcanum12th course platform (school)", 109455, TEAL, True),
            ("Crowdfunding research & campaign tooling", 85002, GOLD, True),
            ("Education & audience — mid of $0–250K", 125000, GOLD, False),
            ("DAAT Crystal study (protocols + analysis)", 44496, AMBER, True),
            ("Patron traction — 0.5–1× of $164.1K", 82050, GREEN, False),
            ("All Memory — organisational knowledge base", 28173, VIOLET, True),
            ("ASRP.art platform (Axionetic)", 27885, GOLD, True),
            ("IP portfolio — mid of at-cost $30–100K", 65000, GOLD, False),
            ("Ecosystem marketing hub (this repo)", 27204, AMBER, True),
            ("UAP course content", UAP_COURSE[1], AMBER, True),
            ("Open AI Models Vault — curation only", VAULT[1], VIOLET, True),
            ("UAP Study knowledge base", UAP_KB[1], AMBER, True),
            ("AION brand", BRAND[1], BLUE, True),
            ("9 smaller repos (newsroom, legal, UOS, …)", 37510, MUTED, True),
            ("Web: asrp.media platform (analogy)", 40000, GOLD, False),
            ("Web: asrp.science journal platform (analogy)", 50000, GOLD, False),
            ("Web: asrp.tech site platform (analogy)", 25000, GOLD, False),
            ("Web content: 4 sites, 1,360 localized URLs", 22388, TEAL, True),
        ],
        "no_bar": ("GFS (code private) · commerce platforms", "not measurable here — option value"),
        "legend": ["computed: live valuation model output", "ranged: mid of a potential range"],
        "foot": "Bars to scale against the largest bar (AION $739,287). Measured = tools/ecosystem_valuation.py, cost approach. Nothing realized; not a public offer.",
    },
    "ru": {
        "title": "Карта оценки подсистем — средние значения, потенциал",
        "desc": ("Горизонтальные полосы значений подсистем в долларах, измеренных 2026-12-01 скриптом "
                 "tools/ecosystem_valuation.py по локальным клонам (затратный подход: COCOMO II с "
                 "AI-калибровкой для кода плюс канал написанных страниц, со скидкой на зрелость): AION "
                 "739 287 P50 и иерархия агентов 425 308 P50 из их живых моделей; корпус «гиперкомплексные "
                 "числа» 106 136 (без корпуса); платформа школы Arcanum12th 109 455; краудфандинг "
                 "85 002; образование и аудитория — середина 0–250 тыс. = 125 000; исследование DAAT "
                 "Crystal 44 496; меценатская тракция — середина 82 050; All Memory 28 173; ASRP.art "
                 "27 885; портфель ИС — середина 65 000; маркетинговый хаб 27 204; курс UAP 64 000; "
                 "курация Models Vault 32 000; база знаний UAP 20 000; бренд AION 2 000; девять меньших "
                 "репо 37 510. GFS (приватный код) и коммерческие платформы — опционные статьи без "
                 "полос. Все значения потенциальные."),
        "sub": "Измерено tools/ecosystem_valuation.py по локальным клонам (2026-12-01); диапазонные строки — середины",
        "tag": "ASRP · ОЦЕНКА",
        "rows": [
            ("AION Command Center — как есть P50", AION[1], BLUE, True),
            ("Иерархия агентов ASRP — P50", HIER[1], TEAL, True),
            ("«Гиперкомплексные числа» (без корпуса)", 106136, VIOLET, True),
            ("Платформа курса Arcanum12th (школа)", 109455, TEAL, True),
            ("Краудфандинг: исследования и инструменты", 85002, GOLD, True),
            ("Образование и аудитория (mid $0–250 т.)", 125000, GOLD, False),
            ("DAAT Crystal study (протоколы, анализ)", 44496, AMBER, True),
            ("Меценатская тракция (0,5–1× $164,1 т.)", 82050, GREEN, False),
            ("All Memory — база знаний организации", 28173, VIOLET, True),
            ("Платформа ASRP.art (Axionetic)", 27885, GOLD, True),
            ("Портфель ИС (mid себест. $30–100 т.)", 65000, GOLD, False),
            ("Маркетинговый хаб (этот репо)", 27204, AMBER, True),
            ("Контент курса UAP", UAP_COURSE[1], AMBER, True),
            ("Open AI Models Vault — только курация", VAULT[1], VIOLET, True),
            ("База знаний UAP Study", UAP_KB[1], AMBER, True),
            ("Бренд AION", BRAND[1], BLUE, True),
            ("9 меньших репо (ньюсрум, юрреестр, …)", 37510, MUTED, True),
            ("Веб: платформа asrp.media (аналогия)", 40000, GOLD, False),
            ("Веб: платформа asrp.science (аналогия)", 50000, GOLD, False),
            ("Веб: платформа asrp.tech (аналогия)", 25000, GOLD, False),
            ("Веб-контент: 4 сайта, 1 360 URL", 22388, TEAL, True),
        ],
        "no_bar": ("GFS (приватно) · коммерция", "не измерить — опционная стоимость"),
        "legend": ["вычислено: выход живой модели оценки", "диапазон: середина потенциального диапазона"],
        "foot": "Масштаб к наибольшей полосе. Измерено = tools/ecosystem_valuation.py. Потенциал; не офферта.",
    },
}


def subsystems(lang):
    c = VAL_SUB[lang]
    W = 1200
    foot_lines = wrap(c["foot"], FS_MIN, W - 48)
    # rows (40 px each from y=118) + the no-bar row, then legend (H-92) and footer (H-40...)
    H = max(1010, 118 + 40 * len(c["rows"]) + 15 + 60 + 92 + 18 * (len(foot_lines) - 1))
    o = [svg_open(W, H, c["title"], c["desc"])]
    radial_glow(o, 1000, 90, 260, BLUE, 0.13)
    radial_glow(o, 150, H - 130, 240, VIOLET, 0.12)
    starfield(o, W, H, n=100, seed=11)
    o.append(text(24, 46, c["title"], 26, INK, "start", 700, 0, 830))
    o.append(text(24, 72, c["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, 290))

    tx0, tx1 = 460, 1128
    vmax = float(AION[1])
    y = 118
    for label, v, col, computed in c["rows"]:
        lw = tx0 - 24 - 14
        o.append(text(24, y + 15, label, FS_SMALL, INK, "start", 600, 0, lw))
        bw = max((tx1 - tx0) * v / vmax, 2)
        bar3d_h(o, tx0, y, bw, 18, col, depth=6, shimmer=(bw > 120), glow=(v == AION[1]))
        end = tx0 + bw
        box = 1200 - (end + 8) - 24
        if box >= 110:
            o.append(text("%.1f" % (end + 8), y + 14, fmt_usd(v), FS_SMALL, INK, "start", 700, 0, box))
        else:
            o.append(text("%.1f" % (end - 10), y + 14, fmt_usd(v), FS_SMALL, BG0, "end", 700, 0, bw - 24))
        if computed:
            o.append("<circle cx='%d' cy='%d' r='4' fill='%s'><animate attributeName='opacity' values='1;0.25;1' dur='2.4s' repeatCount='indefinite'/></circle>"
                     % (tx0 - 8, y + 9, col))
        y += 40
    label, note = c["no_bar"]
    o.append(text(24, y + 15, label, FS_SMALL, INK, "start", 600, 0, tx0 - 24 - 14))
    o.append(text(tx0, y + 15, note, FS_SMALL, MUTED, "start", 400, 0, 420))

    lx = 24
    ly = H - 92
    o.append("<circle cx='%d' cy='%d' r='5' fill='%s'/>" % (lx + 6, ly - 4, TEAL))
    o.append(text(lx + 20, ly, c["legend"][0], FS_SMALL, MUTED, "start", 400, 0, 420))
    lx = lx + 20 + int(text_width(c["legend"][0], FS_SMALL)) + 34
    o.append("<circle cx='%d' cy='%d' r='5' fill='%s'/>" % (lx + 6, ly - 4, GOLD))
    o.append(text(lx + 20, ly, c["legend"][1], FS_SMALL, MUTED, "start", 400, 0, 420))
    for j, ln in enumerate(foot_lines):
        o.append(text(24, H - 40 - 18 * (len(foot_lines) - 1 - j), ln, FS_MIN, MUTED, "start", 400, 0, W - 48))
    credit(o, W, H, 1)
    o.append("</svg>\n")
    return "\n".join(o)


# --- scenarios + uplift ladder ---------------------------------------------------------------
VAL_SCEN = {
    "en": {
        "title": "Aggregate scenarios and modelled value growth path",
        "desc": ("Top: aggregate ecosystem scenario ranges on one scale, conservative 0.8 to 1.5 million "
                 "dollars, base 3 to 5 million, upside 10 to 22 million dollars, all potential. Bottom: "
                 "modelled milestone ladder with cumulative typical values: today as-is core P50 "
                 "1,282,595 dollars; cure AION chain of title adds about 111 thousand dollars (AION to "
                 "about 850 thousand); AION first paying pilot lifts AION to about 1.05 million (core "
                 "about 1.70 million); three letters of intent plus a seed round lift AION to about "
                 "1.30 million (core about 1.95 million); one patent granted lifts IP to 100 thousand "
                 "to 1 million plus (ecosystem base about 3.5 to 6 million); first B2G/B2B contract opens "
                 "the upside branch 10 to 22 million; a funded UAP or defense program adds a 5 to 25 "
                 "million dollar program envelope, revenue over program years, outside asset value. "
                 "Frontier breakthrough options are kept outside the range: at one in a million chance "
                 "and a 10 billion dollar payoff discounted 25 percent over 15 years the option is "
                 "worth about 350 dollars today; 1 million dollars would need about 0.28 percent "
                 "probability, which no evidence supports. Everything potential, nothing realized."),
        "sub": "Scenarios from docs/VALUATION.md; ladder modelled from sibling-repository valuations",
        "tag": "ASRP · VALUATION",
        "scen": [
            ("Conservative", CONSERV, AMBER, "$0.8–1.5M"),
            ("Base", BASE, GREEN, "$3–5M"),
            ("Upside", UPSIDE, VIOLET, "$10–22M"),
        ],
        "ladder_lbl": "Modelled uplift ladder — cumulative typical values (potential)",
        "steps": [
            ("1 · Today — as-is", "computed core, live models", "$1.28M P50", BLUE),
            ("2 · Cure AION title", "~$6K legal, ~1 month", "core → $1.39M", TEAL),
            ("3 · AION first paid pilot", "per AION valuation v2", "core → $1.70M", TEAL),
            ("4 · 3 LOIs + seed round", "per AION valuation v2", "core → $1.95M", TEAL),
            ("5 · ≥1 patent granted", "IP -> $100K+", "ecosystem → $3.5–6M", GOLD),
            ("6 · First B2G/B2B contract", "scorecard + VC branch", "ecosystem → $10–22M", VIOLET),
            ("7 · Funded UAP program", "revenue envelope, 1–2 years", "+$5–25M program", GREEN),
            ("Frontier options", "breakthroughs, p ≈ 10⁻⁶", "≈$0 today — outside", MUTED),
        ],
        "foot": "Ladder values are model outputs of the sibling valuations (2026-12-01); step 7 is a revenue envelope, not an asset value.",
    },
    "ru": {
        "title": "Сценарии и модельная лестница роста стоимости",
        "desc": ("Сверху: диапазоны сводных сценариев экосистемы на одной шкале — консервативный 0,8–1,5 "
                 "млн долларов, базовый 3–5 млн, верхний 10–22 млн, всё потенциально. Снизу: модельная "
                 "лестница вех с накопленными типовыми значениями: сегодня как есть — ядро P50 "
                 "1 282 595 долларов; устранение разрыва прав на AION добавляет около 111 тыс. долларов "
                 "(AION до ~850 тыс.); первый платный пилот AION поднимает AION до ~1,05 млн (ядро ~1,70 млн); "
                 "три письма о намерениях плюс seed-раунд — AION до ~1,30 млн (ядро ~1,95 млн); выдача "
                 "хотя бы одного патента поднимает ИС до 100 тыс. – 1 млн+ (экосистема ~3,5–6 млн); "
                 "первый контракт B2G/B2B открывает верхнюю ветвь 10–22 млн; профинансированная программа "
                 "UAP или обороны добавляет тендерный коридор 5–25 млн долларов — выручка на годы "
                 "программы, вне стоимости активов. Пограничные прорывные опционы остаются вне диапазона: "
                 "при вероятности один к миллиону и выплате 10 млрд долларов с дисконтом 25% на 15 лет "
                 "опцион стоит сегодня около 350 долларов; для 1 млн долларов нужна вероятность около "
                 "0,28%, подтверждений которой нет. Всё потенциально, ничего не реализовано."),
        "sub": "Сценарии из docs/VALUATION.ru.md; лестница смоделирована по оценкам смежных репозиториев",
        "tag": "ASRP · ОЦЕНКА",
        "scen": [
            ("Консервативный", CONSERV, AMBER, "$0,8–1,5 млн"),
            ("Базовый", BASE, GREEN, "$3–5 млн"),
            ("Верхний", UPSIDE, VIOLET, "$10–22 млн"),
        ],
        "ladder_lbl": "Модельная лестница роста — накопленные типовые значения (потенциал)",
        "steps": [
            ("1 · Сегодня — как есть", "ядро из живых моделей", "$1,28 млн P50", BLUE),
            ("2 · Права AION оформлены", "~$6 тыс., ~1 месяц", "ядро → $1,39 млн", TEAL),
            ("3 · Первый пилот AION", "по оценке AION v2", "ядро → $1,70 млн", TEAL),
            ("4 · 3 LOI + seed-раунд", "по оценке AION v2", "ядро → $1,95 млн", TEAL),
            ("5 · Выдан ≥1 патент", "ИС → $100 тыс.+", "экосистема → $3,5–6 млн", GOLD),
            ("6 · Контракт B2G/B2B", "ветвь скоринга и VC", "экосистема → $10–22 млн", VIOLET),
            ("7 · Программа UAP", "коридор выручки, 1–2 года", "+$5–25 млн программа", GREEN),
            ("Пограничные опционы", "прорывы, p ≈ 10⁻⁶", "≈$0 — вне диапазона", MUTED),
        ],
        "foot": "Значения лестницы — выходы моделей смежных оценок (2026-12-01); шаг 7 — коридор выручки, не стоимость актива.",
    },
}


def scenarios(lang):
    c = VAL_SCEN[lang]
    W, H = 1200, 820
    o = [svg_open(W, H, c["title"], c["desc"])]
    radial_glow(o, 980, 110, 280, GOLD, 0.13)
    radial_glow(o, 160, 700, 260, GREEN, 0.11)
    starfield(o, W, H, n=110, seed=23)
    o.append(text(24, 46, c["title"], 26, INK, "start", 700, 0, 830))
    o.append(text(24, 72, c["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, 290))

    tx0, tx1, vmax = 402, 1128, 24e6
    ppm = (tx1 - tx0) / vmax
    y = 112
    for label, (lo, hi), col, val in c["scen"]:
        o.append(text(24, y + 22, label, 15, INK, "start", 700, 0, tx0 - 24 - 16))
        x0, x1 = tx0 + lo * ppm, tx0 + hi * ppm
        o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-opacity='0.55' stroke-width='2'/>"
                 % (tx0, y + 24, tx1, y + 24, LINE))
        bar3d_h(o, x0, y + 14, x1 - x0, 24, col, depth=7, shimmer=True, glow=("Upside" in label or "Верхний" in label))
        vb = 1200 - (x1 + 12) - 24
        if vb >= 120:
            o.append(text("%.1f" % (x1 + 12), y + 31, val, 16, col, "start", 800, 0, vb))
        else:
            o.append(text("%.1f" % (x1 - 12), y + 31, val, 15, INK, "end", 800, 0, x1 - x0 - 24))
        y += 66
    axis_ticks(o, y + 6, vmax, tx0, tx1, "M", 5e6, lang == "ru")

    # glass ladder panel
    py = 350
    glass(o, 24, py, W - 48, 356, LINE, 0.55, RADIUS + 2, glow_col=VIOLET)
    o.append(text(40, py + 30, c["ladder_lbl"], FS_KICKER, TEAL, "start", 800, 0.6, 900))
    bw, bh, gap = 262, 122, 14
    for i, (title, line, val, col) in enumerate(c["steps"]):
        row, col_i = divmod(i, 4)
        x = 40 + col_i * (bw + gap)
        by = py + 56 + row * (bh + 26)
        dashed = i == 7
        glass(o, x, by, bw, bh, col, 0.5, 12, glow_col=None if dashed else col)
        if not dashed:
            # 3D top edge
            o.append("<path d='M%d,%d L%d,%d L%d,%d L%d,%d Z' fill='%s' opacity='0.8'/>"
                     % (x, by, x + bw, by, x + bw + 8, by - 8, x + 8, by - 8, _shade(col, 1.5)))
        if i == 0:
            o.append("<rect x='%d' y='%d' width='126' height='20' rx='10' fill='%s' opacity='0.25'>"
                     "<animate attributeName='opacity' values='0.25;0.6;0.25' dur='2s' repeatCount='indefinite'/>"
                     "</rect>" % (x + bw - 132, by - 10, GREEN))
            o.append(text(x + bw - 69, by + 4, "YOU ARE HERE" if lang == "en" else "ВЫ ЗДЕСЬ",
                          FS_MIN, GREEN, "middle", 800, 0, 120))
        o.append(text(x + 14, by + 30, title, 15, INK, "start", 700, 0, bw - 28))
        o.append(text(x + 14, by + 56, line, FS_SMALL, MUTED, "start", 400, 0, bw - 28))
        glow_num(o, x + 14, by + 90, val, 15, col if not dashed else MUTED, "start", 800, bw - 28)
        if col_i < 3 and i < 6:
            ax = x + bw + 2
            ay = by + bh / 2
            o.append("<line x1='%.0f' y1='%.0f' x2='%.0f' y2='%.0f' stroke='%s' stroke-width='2.4' "
                     "marker-end='url(#vup)' opacity='0.9'>"
                     "<animate attributeName='opacity' values='0.35;1;0.35' dur='1.8s' begin='%.1fs' repeatCount='indefinite'/>"
                     "</line>" % (ax, ay, ax + gap - 4, ay, col, i * 0.25))
    o.append("<defs><marker id='vup' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' "
             "orient='auto'><path d='M0,0 L10,5 L0,10z' fill='%s'/></marker></defs>" % TEAL)

    o.append(text(24, H - 40, c["foot"], FS_MIN, MUTED, "start", 400, 0, W - 48))
    credit(o, W, H, 1)
    o.append("</svg>\n")
    return "\n".join(o)


# --- tender / contract pipeline --------------------------------------------------------------
VAL_TENDERS = {
    "en": {
        "title": "Tender and contract pipeline — funding sources",
        "desc": ("Four pipeline stages. Stage 1 targets: DoD primes via the UAP study (target); "
                 "foundations FQxI and Templeton class for the temporal-research direction (target from "
                 "owner research, not verified); Tuttle Capital and the UFOD ETF (letter drafted, not sent). "
                 "Stage 2 access and portal: DARPA BAA proposal-portal access since September 2025 (stated; "
                 "portal access, not an award); agri grants UA and MD (pipeline, not verified); Cortical Labs "
                 "sponsored-research talks (ongoing, stated). Stage 3 proposals submitted: NCI SBIR FY26 "
                 "pediatric and rare cancers — applied August 2025, systemically cancelled October 2025. "
                 "Stage 4 programs and contracts: none signed yet. Envelope if a program is won: 5 to 25 "
                 "million dollars per program, AAWSAP-class program-cost comparable (about 10 million dollars "
                 "per 2 years); that envelope is revenue over program years, not an asset valuation."),
        "sub": "Statuses are words with evidence levels; an access right is not an award",
        "tag": "ASRP · VALUATION",
        "stages": [
            ("1 · Targets", "outreach lists", MUTED),
            ("2 · Access / portal", "rights and talks", BLUE),
            ("3 · Proposal submitted", "under evaluation", GOLD),
            ("4 · Program / contract", "funding flows", GREEN),
        ],
        "cols": [
            [
                ("DoD primes — via UAP study", "TARGET"),
                ("Foundations: FQxI · Templeton-class", "TARGET · owner research"),
                ("Tuttle Capital / UFOD ETF", "LETTER DRAFTED · NOT SENT"),
            ],
            [
                ("DARPA BAA proposal portal", "ACCESS · STATED (not an award)"),
                ("Agri grants UA / MD", "PIPELINE · NOT VERIFIED"),
                ("Cortical Labs — sponsored research", "TALKS ONGOING · STATED"),
            ],
            [
                ("NCI SBIR FY26 — pediatric & rare cancers", "APPLIED AUG 2025 · CANCELLED OCT 2025"),
            ],
            [
                ("No signed contract yet", "—"),
            ],
        ],
        "envelope": "Envelope if won: $5–25M per program (AAWSAP ~$10M / 2 yrs — COST comparator; revenue over years, not asset value)",
        "foot": "DARPA item = proposal-portal access, not an award. Evidence: docs/RESEARCH_AND_IP.md · docs/TRACK_RECORD.md · docs/FUNDING.md",
    },
    "ru": {
        "title": "Тендеры и конвейер — источники финансирования",
        "desc": ("Четыре стадии конвейера. Стадия 1, цели: primes DoD через исследование UAP (цель); "
                 "фонды класса FQxI и Templeton для направления темпоральных исследований (цель из "
                 "собственных проработок владельца, не проверено); Tuttle Capital и ETF UFOD (письмо "
                 "составлено, не отправлено). Стадия 2, доступ и порталы: доступ к порталу заявок DARPA BAA "
                 "с сентября 2025 (заявлено; доступ к порталу, не награда); агрогранты UA и MD (в работе, "
                 "не проверено); переговоры о спонсируемом исследовании с Cortical Labs (идут, заявлено). "
                 "Стадия 3, поданные заявки: NCI SBIR FY26 по детским и редким ракам — подана в августе "
                 "2025, системно отменена в октябре 2025. Стадия 4, программы и контракты: подписанных "
                 "нет. Коридор при выигрыше программы: 5–25 млн долларов на программу, компаратор затрат "
                 "госпрограмм класса AAWSAP (около 10 млн долларов за 2 года); этот коридор — выручка "
                 "на годы программы, а не оценка стоимости актива."),
        "sub": "Статусы — слова с уровнем доказательности; право доступа — не награда",
        "tag": "ASRP · ОЦЕНКА",
        "stages": [
            ("1 · Цели", "списки аутрича", MUTED),
            ("2 · Доступ / портал", "права и переговоры", BLUE),
            ("3 · Заявка подана", "на рассмотрении", GOLD),
            ("4 · Программа / контракт", "финансирование", GREEN),
        ],
        "cols": [
            [
                ("Primes DoD — через исследование UAP", "ЦЕЛЬ"),
                ("Фонды: FQxI · класса Templeton", "ЦЕЛЬ · проработка владельца"),
                ("Tuttle Capital / ETF UFOD", "ПИСЬМО СОСТАВЛЕНО · НЕ ОТПРАВЛЕНО"),
            ],
            [
                ("Портал заявок DARPA BAA", "ДОСТУП · ЗАЯВЛЕНО (не награда)"),
                ("Агрогранты UA / MD", "В РАБОТЕ · НЕ ПРОВЕРЕНО"),
                ("Cortical Labs — спонсируемое исследование", "ПЕРЕГОВОРЫ · ЗАЯВЛЕНО"),
            ],
            [
                ("NCI SBIR FY26 — детские и редкие раки", "ПОДАНО АВГ 2025 · ОТМЕНЕНО ОКТ 2025"),
            ],
            [
                ("Подписанных контрактов нет", "—"),
            ],
        ],
        "envelope": "Коридор при выигрыше: $5–25 млн на программу (AAWSAP ~$10 млн/2 года — затраты, не оценка актива)",
        "foot": "Пункт DARPA = доступ к порталу, не награда. Доказательства: docs/RESEARCH_AND_IP.ru.md · docs/TRACK_RECORD.ru.md",
    },
}


def tenders(lang):
    c = VAL_TENDERS[lang]
    W = 1200
    cw, gap = 272, 20
    x0 = 24

    def _card_lines(item, status):
        return wrap(item, FS_SMALL, cw - 28, True), wrap(status, FS_MIN, cw - 28, True)

    def _card_h(item, status):
        a, b = _card_lines(item, status)
        return max(88, 34 + 19 * len(a) + 18 * len(b))

    nrows = max(len(col_items) for col_items in c["cols"])
    row_h = [max([_card_h(*col_items[r]) for col_items in c["cols"] if r < len(col_items)] or [88])
             for r in range(nrows)]
    env_y = max(556, 196 + sum(row_h) + 16 * nrows + 16)
    H = env_y + 108
    o = [svg_open(W, H, c["title"], c["desc"])]
    radial_glow(o, 950, 100, 260, GREEN, 0.12)
    radial_glow(o, 170, H - 104, 240, GOLD, 0.11)
    starfield(o, W, H, n=90, seed=31)
    o.append(text(24, 46, c["title"], 26, INK, "start", 700, 0, 830))
    o.append(text(24, 72, c["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, 290))

    for i, (name, note, col) in enumerate(c["stages"]):
        x = x0 + i * (cw + gap)
        glass(o, x, 104, cw, 64, col, 0.55, RADIUS, glow_col=col)
        o.append("<path d='M%d,%d L%d,%d L%d,%d L%d,%d Z' fill='%s' opacity='0.85'/>"
                 % (x, 104, x + cw, 104, x + cw + 8, 96, x + 8, 96, _shade(col, 1.5)))
        o.append(text(x + 14, 130, name, 15, INK, "start", 700, 0, cw - 28))
        o.append(text(x + 14, 154, note, FS_SMALL, MUTED, "start", 400, 0, cw - 28))
        yy = 196
        for r, (item, status) in enumerate(c["cols"][i]):
            ih = row_h[r]
            glass(o, x, yy, cw, ih, col, 0.42, RADIUS)
            lines, slines = _card_lines(item, status)
            ty = yy + 26
            for ln in lines:
                o.append(text(x + 14, ty, ln, FS_SMALL, INK, "start", 600, 0, cw - 28))
                ty += 19
            for sl in slines:
                o.append(text(x + 14, ty + 6, sl, FS_MIN, col, "start", 800, 0, cw - 28))
                ty += 18
            yy += ih + 16
        if i < 3:
            o.append("<line x1='%d' y1='136' x2='%d' y2='136' stroke='%s' stroke-width='2.6' "
                     "marker-end='url(#vup)'><animate attributeName='stroke-dashoffset' from='26' to='0' "
                     "dur='1.4s' repeatCount='indefinite'/></line>"
                     % (x + cw + 2, x + cw + gap - 4, TEAL))
    o.append("<defs><marker id='vup' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' "
             "orient='auto'><path d='M0,0 L10,5 L0,10z' fill='%s'/></marker></defs>" % TEAL)
    glass(o, 24, env_y, 1148, 38, GOLD, 0.4, 19)
    o.append(text(598, env_y + 24, c["envelope"], FS_SMALL, INK, "middle", 700, 0, 1114))
    o.append(text(24, H - 38, c["foot"], FS_MIN, MUTED, "start", 400, 0, W - 48))
    credit(o, W, H, 1)
    o.append("</svg>\n")
    return "\n".join(o)


# --- crowdfunding forecast -------------------------------------------------------------------
VAL_CF = {
    "en": {
        "title": "Crowdfunding forecast — Inspira-X (planned)",
        "desc": ("Three forecast scenario bars on one scale: pessimistic 15 to 50 thousand dollars, base "
                 "goal 50 to 250 thousand, optimistic 250 thousand to 1 million (only with a major media "
                 "push). Method: benchmark of 15 to 25 comparable hardware and medtech campaigns gives a "
                 "median raise of about 30 to 150 thousand dollars and a top decile of 1 to 2 million; "
                 "forecast = audience times conversion times average pledge. The campaign is planned, "
                 "not launched; the forecast is a scenario, never a commitment; nothing here is realized "
                 "revenue."),
        "sub": "Forecast = audience × conversion × average pledge; benchmark: 15–25 comparable campaigns",
        "tag": "ASRP · VALUATION",
        "scen": [
            ("Pessimistic — soft launch to patrons", (15e3, 50e3), AMBER, "$15–50K"),
            ("Base goal — Kickstarter-class campaign", CF_BASE, GREEN, "$50–250K"),
            ("Optimistic — only with a major media push", (250e3, 1e6), VIOLET, "$250K–1M"),
        ],
        "chips": [
            ("Status: PLANNED — NOT LAUNCHED", GOLD),
            ("Donate link live: asrp.tech/en/donate/asrp", TEAL),
        ],
        "foot": "Median comparable raise ~$30–150K; top decile $1–2M. A forecast is a scenario, never a commitment.",
    },
    "ru": {
        "title": "Прогноз краудфандинга — Inspira-X (в планах)",
        "desc": ("Три прогнозных сценария на одной шкале: пессимистичный 15–50 тыс. долларов, базовая "
                 "цель 50–250 тыс., оптимистичный 250 тыс. – 1 млн (только при крупной медиа-кампании). "
                 "Метод: бенчмарк 15–25 сопоставимых hardware- и medtech-кампаний даёт медиану сбора "
                 "~30–150 тыс. долларов и верхний дециль 1–2 млн; прогноз = аудитория × конверсия × "
                 "средний чек. Кампания в планах, не запущена; прогноз — сценарий, никогда не "
                 "обязательство; здесь нет реализованной выручки."),
        "sub": "Прогноз = аудитория × конверсия × средний чек; бенчмарк: 15–25 сопоставимых кампаний",
        "tag": "ASRP · ОЦЕНКА",
        "scen": [
            ("Пессимистичный — мягкий запуск", (15e3, 50e3), AMBER, "$15–50 тыс."),
            ("Базовая цель — кампания Kickstarter", CF_BASE, GREEN, "$50–250 тыс."),
            ("Оптимистичный — при медиа-кампании", (250e3, 1e6), VIOLET, "$0,25–1 млн"),
        ],
        "chips": [
            ("Статус: В ПЛАНАХ — НЕ ЗАПУЩЕНА", GOLD),
            ("Донат-ссылка работает: asrp.tech/ru/donate/asrp", TEAL),
        ],
        "foot": "Медиана сопоставимых сборов ~$30–150 тыс.; верхний дециль $1–2 млн. Прогноз — сценарий, не обязательство.",
    },
}


def crowdfunding(lang):
    c = VAL_CF[lang]
    W, H = 1200, 520
    o = [svg_open(W, H, c["title"], c["desc"])]
    radial_glow(o, 960, 110, 260, VIOLET, 0.13)
    radial_glow(o, 170, 440, 230, GOLD, 0.12)
    starfield(o, W, H, n=80, seed=47)
    o.append(text(24, 46, c["title"], 26, INK, "start", 700, 0, 830))
    o.append(text(24, 72, c["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, 290))

    tx0, tx1, vmax = 402, 1128, 1.2e6
    ppm = (tx1 - tx0) / vmax
    y = 118
    for i, (label, (lo, hi), col, val) in enumerate(c["scen"]):
        o.append(text(24, y + 22, label, 15, INK, "start", 700, 0, tx0 - 24 - 16))
        x0, x1 = tx0 + lo * ppm, tx0 + hi * ppm
        o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-opacity='0.55' stroke-width='2'/>"
                 % (tx0, y + 24, tx1, y + 24, LINE))
        bar3d_h(o, x0, y + 14, x1 - x0, 24, col, depth=7, shimmer=True, glow=(i == 2))
        vb = 1200 - (x1 + 12) - 24
        if vb >= 120:
            o.append(text("%.1f" % (x1 + 12), y + 31, val, 16, col, "start", 800, 0, vb))
        else:
            o.append(text("%.1f" % (x1 - 12), y + 31, val, 15, INK, "end", 800, 0, x1 - x0 - 24))
        y += 68
    axis_ticks(o, y + 6, vmax, tx0, tx1, "K", 200e3, lang == "ru")
    rnd = _rnd.Random(5)
    for _ in range(14):
        px = rnd.uniform(430, 1140); py0 = rnd.uniform(300, 440)
        dd = rnd.uniform(3.0, 6.0); bb = rnd.uniform(0, 4)
        o.append(("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s' opacity='0.5'>"
                  "<animate attributeName='cy' values='%.1f;%.1f' dur='%.1fs' begin='%.1fs' repeatCount='indefinite'/>"
                  "<animate attributeName='opacity' values='0.5;0' dur='%.1fs' begin='%.1fs' repeatCount='indefinite'/>"
                  "</circle>" % (px, py0, rnd.choice([1.6, 2.2, 2.8]), GOLD, py0, py0 - 60, dd, bb, dd, bb)).replace("<circle ", '<circle data-decor="1" '))
    x = 24
    for s_txt, col in c["chips"]:
        w = int(text_width(s_txt, FS_SMALL, True)) + 30
        glass(o, x, 396, w, 38, col, 0.5, 19)
        o.append(text(x + w / 2, 420, s_txt, FS_SMALL, INK, "middle", 700, 0, w - 22))
        x += w + 12
    o.append(text(24, H - 42, c["foot"], FS_MIN, MUTED, "start", 400, 0, W - 48))
    credit(o, W, H, 1)
    o.append("</svg>\n")
    return "\n".join(o)


# --- component cards (regenerated replacement for the hand-made valuation-map) ----------------
VAL_MAP = {
    "en": {
        "title": "Component valuation map — computed and modelled, not a market price",
        "desc": ("Nine component cards with value ranges, methods and a status each. Computed from live models: "
                 "ASRP Agents Hierarchy, computed asset 425,308 dollars P50, 837 agents, 810 tool-verified; AION "
                 "Command Center, as-is 739,287 dollars P50, eleven methods, Monte Carlo 20 thousand runs, 0.85 "
                 "million if the chain of title is cured; UAP course, Vault, knowledge base, brand: 64, 32, 20 and "
                 "2 thousand dollars. 7 patent applications in 6 families, none granted (6 Kazakhstan national "
                 "applications plus PCT/KZ2026/000010, deemed withdrawn): 30 to 100 thousand dollars at cost, option "
                 "value only after a grant; US copyright records are works, not patents. Research programs plasma, "
                 "agri, yeast, DAAT: lab stage, funding-ceiling analogy only. UAP and defense-adjacent R&D: 5 to 25 "
                 "million per program only if contracted; revenue envelope, not equity value. Education and "
                 "audience: 0 to 250 thousand, media revenue not verified. Patron traction: about 165 thousand, "
                 "stated, counted at 0.5 to 1 as validation. Commerce platforms and GFS: option value, pre-revenue, "
                 "not quantified. Every figure is potential, not a market price."),
        "sub": "Computed cards from live sibling-repository models (2026-12-01); ranged cards from docs/VALUATION.md",
        "tag": "ASRP · VALUATION",
        "cards": [
            ("ASRP Agents Hierarchy", ["837 agents · 810 tool-verified (96.8%)",
                                        "Computed asset: $425,308 P50",
                                        "P10 $245K · P90 $714K (20k runs)"], "Method: COCOMO II AI-calibrated + contracts",
             "computed", "computed, live model"),
            ("AION Command Center", ["Prototype 0.1.0-alpha.4",
                                      "As-is: $739,287 P50 (P10 $123K · P90 $1.39M)",
                                      "Title cured: $0.85M P50"], "Method: 11 methods · Monte Carlo 20k",
             "computed", "computed, live model"),
            ("UAP course · Vault · KB · brand", ["Course $64K · Vault curation $32K",
                                                  "UAP knowledge base $20K · brand $2K"],
             "Method: cost + income halves (AION §A2)", "computed", "computed point values"),
            ("7 patent applications · 6 families, not granted", ["6 KZ national + PCT (deemed withdrawn)",
                                                                 "At cost: $30–100K · post-grant $100K–1M+, speculative"],
             "Method: cost-based + real options", "app", "patent applications, none granted"),
            ("Research programs (plasma, agri, yeast)", ["Lab stage; no private comparables",
                                                          "AAWSAP ~$10M/2yr is a program COST analogy"],
             "Method: funding-ceiling analogy", "cond", "analogy only, not a value"),
            ("UAP / defense-adjacent R&D", ["Envelope: $5–25M per program",
                                             "revenue over program years, not equity value"],
             "Method: program-cost comparables", "cond", "only if contracted"),
            ("Education & audience", ["$0–250K audience asset (mid $125K)",
                                       "media revenue not verified"], "Method: scorecard audience factor",
             "model", "modelled range"),
            ("Patron traction", ["≈$165K cumulative ($164.1K repo-summed)",
                                  "counted at 0.5–1× as validation only"], "Method: traction multiplier",
             "stated", "stated, not audited"),
            ("Commerce platforms · GFS", ["Exchange, art, Kapusta: pre-revenue",
                                           "GFS: back-solve needs revenue that does not exist"],
             "Method: real options", "cond", "option value, not quantified"),
        ],
        "legend": [("computed", "computed (live model)"), ("model", "modelled range"),
                   ("cond", "conditional / analogy / option"), ("stated", "stated, not audited"),
                   ("app", "patent application, not granted")],
        "foot": "Round ranges only — uncertainty at this stage is measured in multiples, not percentages. Nothing realized; not a public offer.",
    },
    "ru": {
        "title": "Карта оценки компонентов — вычислено и смоделировано, не рыночная цена",
        "desc": ("Девять карточек компонентов с диапазонами, методами и статусом. Вычислено живыми моделями: "
                 "иерархия агентов ASRP, вычисленный актив 425 308 долларов P50, 837 агентов, 810 инструментально "
                 "проверены; AION Command Center, как есть 739 287 долларов P50, одиннадцать методов, Монте-Карло "
                 "20 тыс. прогонов, 0,85 млн при оформленных правах; курс UAP, Vault, база знаний, бренд: 64, 32, "
                 "20 и 2 тыс. долларов. 7 патентных заявок в 6 семействах, патенты не выданы (6 национальных "
                 "заявок Казахстана плюс PCT/KZ2026/000010, считается отозванной): 30–100 тыс. долларов по "
                 "затратам, опционная стоимость только после выдачи; записи авторского права США — произведения, "
                 "не патенты. Исследовательские программы плазма, агро, дрожжи, DAAT: лабораторная стадия, только "
                 "аналогия потолка финансирования. UAP и смежные оборонные НИОКР: 5–25 млн на программу только при "
                 "контракте; коридор выручки, не стоимость доли. Образование и аудитория: 0–250 тыс., доходы медиа "
                 "не проверены. Меценатская тракция: около 165 тыс., заявлено, в пересчёте 0,5–1 как валидация. "
                 "Коммерческие платформы и GFS: опционная стоимость, без выручки, не квантифицирована. Каждая "
                 "цифра — потенциал, не рыночная цена."),
        "sub": "Вычисленные карточки из живых моделей смежных репозиториев (2026-12-01); диапазонные из docs/VALUATION.ru.md",
        "tag": "ASRP · ОЦЕНКА",
        "cards": [
            ("Иерархия агентов ASRP", ["837 агентов · 810 проверены (96,8%)",
                                        "Вычисленный актив: $425 308 P50",
                                        "P10 $245 тыс. · P90 $714 тыс. (20 тыс. прогонов)"],
             "Метод: COCOMO II с AI-калибровкой + контракты", "computed", "вычислено, живая модель"),
            ("AION Command Center", ["Прототип 0.1.0-alpha.4",
                                      "Как есть: $739 287 P50 (P10 $123 тыс. · P90 $1,39 млн)",
                                      "Права оформлены: $0,85 млн P50"], "Метод: 11 методик · Монте-Карло 20 тыс.",
             "computed", "вычислено, живая модель"),
            ("Курс UAP · Vault · база · бренд", ["Курс $64 тыс. · курация Vault $32 тыс.",
                                                  "База знаний UAP $20 тыс. · бренд $2 тыс."],
             "Метод: затраты + доход, пополам (AION §A2)", "computed", "вычисленные точечные значения"),
            ("7 патентных заявок · 6 семейств, не выданы", ["6 национальных KZ + PCT (считается отозванной)",
                                                            "По затратам: $30–100 тыс. · после выдачи $100\u00a0тыс.–1\u00a0млн+, спекулятивно"],
             "Метод: затратный + реальные опционы", "app", "заявки, патенты не выданы"),
            ("Исследовательские программы (плазма, агро, дрожжи)", ["Лабораторная стадия; частных компараторов нет",
                                                                     "AAWSAP ~$10 млн/2 года — аналогия ЗАТРАТ программы"],
             "Метод: аналогия потолка финансирования", "cond", "только аналогия, не стоимость"),
            ("UAP / смежные оборонные НИОКР", ["Коридор: $5–25 млн на программу",
                                                "выручка на годы программы, не стоимость доли"],
             "Метод: компараторы затрат госпрограмм", "cond", "только при контракте"),
            ("Образование и аудитория", ["Актив аудитории $0–250 тыс. (середина $125 тыс.)",
                                          "доходы медиа не проверены"], "Метод: скоринг, фактор аудитории",
             "model", "модельный диапазон"),
            ("Меценатская тракция", ["≈$165 тыс. накоплено (в репо $164,1 тыс.)",
                                     "в пересчёте 0,5–1 — только валидация"], "Метод: мультипликатор тракции",
             "stated", "заявлено, без аудита"),
            ("Коммерческие платформы · GFS", ["Биржа, арт, Kapusta: без выручки",
                                               "GFS: обратный расчёт требует несуществующей выручки"],
             "Метод: реальные опционы", "cond", "опцион, не квантифицировано"),
        ],
        "legend": [("computed", "вычислено (живая модель)"), ("model", "модельный диапазон"),
                   ("cond", "условно / аналогия / опцион"), ("stated", "заявлено, без аудита"),
                   ("app", "патентная заявка, не выдана")],
        "foot": "Только округлённые диапазоны — неопределённость измеряется кратностями. Потенциал; не офферта.",
    },
}


def comp_map(lang):
    c = VAL_MAP[lang]
    W = 1200
    cw, gap, pad = 373, 16, 18
    iw = cw - 2 * pad

    def _layout(title, lines, method):
        """Wrapped text blocks of one card and the card height they need."""
        tl = wrap(title, 17, iw, True)
        body = [ln for line in lines for ln in wrap(line, FS_SMALL, iw)]
        ml = wrap(method, FS_SMALL, iw)
        return tl, body, ml, 22 + 23 * len(tl) + 30 + 21 * len(body) + 21 * len(ml) + 14

    lay = [_layout(t, ls, m) for (t, ls, m, _, _) in c["cards"]]
    o = []
    y0 = vhead(o, c, W) + 10
    nrows = (len(lay) + 2) // 3
    row_h = [max(lay[i][3] for i in range(r * 3, min(len(lay), r * 3 + 3))) for r in range(nrows)]
    row_y = [y0 + sum(row_h[:r]) + gap * r for r in range(nrows)]
    for i, (title, lines, method, kind, word) in enumerate(c["cards"]):
        row, col_i = divmod(i, 3)
        x, y, ch = 24 + col_i * (cw + gap), row_y[row], row_h[row]
        vpanel(o, x, y, cw, ch, dashed=(kind == "cond"))
        tl, body, ml, _ = lay[i]
        ty = y + 32
        for t in tl:
            o.append(text(x + pad, ty, t, 17, INK, "start", 700, 0, iw))
            ty += 23
        vstatus(o, kind, word, x + pad, ty + 4, iw)
        ty += 32
        for ln in body:
            o.append(text(x + pad, ty, ln, FS_SMALL, INK, "start", 400, 0, iw))
            ty += 21
        for ln in ml:
            o.append(text(x + pad, ty, ln, FS_SMALL, MUTED, "start", 400, 0, iw))
            ty += 21
    y = row_y[-1] + row_h[-1] + 34
    y = vlegend(o, 24, y, c["legend"], W - 48) + 30
    for ln in wrap(c["foot"], FS_SMALL, W - 48):
        o.append(text(24, y, ln, FS_SMALL, MUTED, "start", 400, 0, W - 48))
        y += 21
    H = int(y + 6)
    o.insert(0, svg_open(W, H, c["title"], c["desc"]))
    o.append("</svg>\n")
    return "\n".join(o)




# --- acceptance gate (QA: nothing may leave the canvas) ---------------------------------------
import re as _re

def acceptance_gate(svg_text, W, H, name):
    """Geometry acceptance: every structural rect/circle/text/path must stay inside the canvas.
    Decorative layers (marked data-decor) and <defs> content are exempt; clipped sweeps are decor."""
    body = _re.sub(r"<defs>.*?</defs>", "", svg_text, flags=_re.S)
    bad = []
    for m in _re.finditer(r"<rect([^>]*)>", body):
        a = m.group(1)
        if 'data-decor' in a:
            continue
        def _at(k, d=0.0):
            mm = _re.search(r"(?:^|\s)%s='([-.\d]+)'" % k, a)
            return float(mm.group(1)) if mm else d
        x, y = _at('x'), _at('y')
        w, h = _at('width'), _at('height')
        if x + w > W + 2 or y + h > H + 2 or x < -2 or y < -2:
            bad.append('rect@%d: x=%.0f y=%.0f w=%.0f h=%.0f' % (m.start(), x, y, w, h))
    for m in _re.finditer(r"<circle([^>]*)>", body):
        a = m.group(1)
        if 'data-decor' in a:
            continue
        def _at2(k, d=0.0):
            mm = _re.search(r"(?:^|\s)%s='([-.\d]+)'" % k, a)
            return float(mm.group(1)) if mm else d
        cx, cy, r = _at2('cx'), _at2('cy'), _at2('r')
        if cx - r < -2 or cy - r < -2 or cx + r > W + 2 or cy + r > H + 2:
            bad.append('circle@%d: cx=%.0f cy=%.0f r=%.0f' % (m.start(), cx, cy, r))
    for m in _re.finditer(r"<text x='([-.\d]+)' y='([-.\d]+)'", body):
        x, y = float(m.group(1)), float(m.group(2))
        if x < -2 or x > W + 2 or y < 0 or y > H + 2:
            bad.append('text@%d: x=%.0f y=%.0f' % (m.start(), x, y))
    for m in _re.finditer(r"<path[^>]*d='([^']*)'", body):
        if 'data-decor' in m.group(0):
            continue
        pts = [float(v) for v in _re.findall(r'-?\d+\.?\d*', m.group(1))]
        for i in range(0, len(pts) - 1, 2):
            px, py = pts[i], pts[i + 1]
            if px < -2 or px > W + 2 or py < -2 or py > H + 2:
                bad.append('path@%d: point (%.0f, %.0f)' % (m.start(), px, py))
                break
    if bad:
        print("ACCEPTANCE FAIL (%s): %d violation(s)" % (name, len(bad)))
        for b in bad[:8]:
            print("   ", b)
        return False
    return True


# --- store / bridge / four lenses (v2.4) ------------------------------------------------------
VAL_STORE = {
    "en": {
        "title": "ASRP.shop store potential — year-1 sales scenarios",
        "desc": ("Store revenue model for the planned ASRP.shop storefront selling the two products "
                 "already sold to date. DAAT Crystal at 3,500 dollars per unit (10 sold, stated): "
                 "conservative 12 units per year = 42,000 dollars; base 36 units = 126,000 dollars; "
                 "upside 96 units = 336,000 dollars. 19-channel irradiated chocolate 80 g at 50 euro "
                 "per bar (60 bars sold, stated): conservative 360 bars = 18,000 euro (~19,440 "
                 "dollars); base 1,200 bars = 60,000 euro (~64,800 dollars); upside 4,800 bars = "
                 "240,000 euro (~259,200 dollars). Year-1 totals: conservative 61,440 dollars, base "
                 "190,800 dollars, upside 595,200 dollars. Assumptions: linear monthly ramp, "
                 "patrons/community + storefront channel, audience ~20K, store build ~15,000 dollars "
                 "by analogy. Model, not statements; nothing realized beyond stated sales."),
        "sub": "Forecast = units ramp × price; channel: patrons + community + storefront (planned)",
        "tag": "ASRP · STORE",
        "bars": [
            ("Conservative — steady community sales", (61440, 61440), AMBER, "$61.4K"),
            ("Base — storefront launched + content engine", (190800, 190800), GREEN, "$190.8K"),
            ("Upside — validated efficacy + media push", (595200, 595200), VIOLET, "$595.2K"),
        ],
        "split_lbl": "Year-1 split, base scenario",
        "split": [("DAAT Crystal — 36 units × $3,500", "$126,000", BLUE),
                  ("Chocolate 19-ch — 1,200 bars × €50", "$64,800", GOLD)],
        "stated": "Stated to date: 10 crystals ($35K), 60 bars (~$3.2K) — total $38,240 (NOT VERIFIED)",
        "foot": "Model assumptions disclosed in docs/valuation/data/store_model.json; store build ~$15K (analogy). Potential, not realized.",
    },
    "ru": {
        "title": "Потенциал магазина ASRP.shop — год 1",
        "desc": ("Модель выручки планируемого витринного магазина ASRP.shop по двум продуктам, которые "
                 "уже продаются. Кристалл DAAT по 3 500 долларов за штуку (продано 10, заявлено): "
                 "консервативно 12 штук в год = 42 000 долларов; база 36 штук = 126 000; верх 96 штук = "
                 "336 000. Шоколад, облучённый 19-каналом, 80 г по 50 евро за плитку (продано 60 "
                 "плиток, заявлено): консервативно 360 плиток = 18 000 евро (~19 440 долларов); база "
                 "1 200 плиток = 60 000 евро (~64 800); верх 4 800 плиток = 240 000 евро (~259 200). "
                 "Итоги года 1: консервативный 61 440 долларов, база 190 800, верх 595 200. Допущения: "
                 "линейный месячный разгон, канал меценаты/сообщество + витрина, аудитория ~20 тыс., "
                 "сборка магазина ~15 тыс. долларов по аналогии. Модель, а не утверждения; за пределами "
                 "заявленных продаж ничего не реализовано."),
        "sub": "Прогноз = разгон штук × цена; канал: меценаты + сообщество + витрина (в планах)",
        "tag": "ASRP · МАГАЗИН",
        "bars": [
            ("Консервативный — продажи сообществу", (61440, 61440), AMBER, "$61,4 тыс."),
            ("База — витрина запущена + контент-машина", (190800, 190800), GREEN, "$190,8 тыс."),
            ("Верх — подтверждённая эффективность + медиа", (595200, 595200), VIOLET, "$595,2 тыс."),
        ],
        "split_lbl": "Разрез года 1, базовый сценарий",
        "split": [("DAAT Crystal — 36 шт. × $3 500", "$126 000", BLUE),
                  ("Шоколад 19-канал — 1 200 плиток × €50", "$64 800", GOLD)],
        "stated": "Заявлено: 10 кристаллов ($35 тыс.), 60 плиток (~$3,2 тыс.) — итого $38 240 (НЕ ПРОВЕРЕНО)",
        "foot": "Допущения модели раскрыты в docs/valuation/data/store_model.json; сборка магазина ~$15 тыс. (аналогия). Потенциал, не реализовано.",
    },
}

VAL_BRIDGE = {
    "en": {
        "title": "Capitalization bridge — from measured floor to scenarios",
        "desc": ("Bridge from the measured cost floor to the aggregate scenarios. Steps: repositories "
                 "measured 1,727,606 dollars; web disclosed +140,713 = grand measured 1,868,319; IP "
                 "portfolio mid +65,000 ≈ 1,933,319; education and audience mid +125,000; patron "
                 "traction validation mid +82,050 → as-is composite floor ≈ 2,140,369 dollars. Base "
                 "scenario 4 to 6 million requires the drivers: first patent granted, first B2G/B2B "
                 "contract, store ramp, journal indexing. Upside 10 to 22 million additionally requires "
                 "contracts and validation envelopes. Every step labeled with its source; ranges are "
                 "potential, not realized."),
        "sub": "Every step is a separate lens — the lenses are never summed into one number",
        "tag": "ASRP · VALUATION",
        "steps": [
            ("Repos measured", "$1.73M", TEAL),
            ("+ Web disclosed", "$0.14M", BLUE),
            ("Grand measured", "$1.87M", TEAL),
            ("+ IP mid", "$0.065M", GOLD),
            ("+ Education mid", "$0.125M", GOLD),
            ("+ Traction mid", "$0.082M", GREEN),
            ("As-is floor", "≈$2.14M", GREEN),
            ("Base / Upside", "$4–6 · $10–22M", VIOLET),
        ],
        "drivers_lbl": "Base-scenario drivers: patent granted · B2G/B2B contract · store ramp · journal indexing",
        "foot": "Bridge steps are disclosed mid-points of different lenses; they explain the floor, they do not promise it.",
    },
    "ru": {
        "title": "Мост капитализации — от пола к сценариям",
        "desc": ("Мост от измеренной затратной базы к сводным сценариям. Шаги: репозитории измерено "
                 "1 727 606 долларов; веб раскрыто +140 713 = измеренный итог 1 868 319; середина "
                 "портфеля ИС +65 000 ≈ 1 933 319; середина образования и аудитории +125 000; середина "
                 "валидации меценатами +82 050 → составной пол «как есть» ≈ 2 140 369 долларов. Базовый "
                 "сценарий 4–6 млн требует драйверов: выдан первый патент, заключён первый контракт "
                 "B2G/B2B, разгон магазина, индексация журнала. Верх 10–22 млн дополнительно требует "
                 "контрактов и коридоров подтверждения. Каждый шаг подписан источником; диапазоны — "
                 "потенциал, не реализовано."),
        "sub": "Каждый шаг — отдельная линза; линзы никогда не суммируются в одно число",
        "tag": "ASRP · ОЦЕНКА",
        "steps": [
            ("Репо измерено", "$1,73 млн", TEAL),
            ("+ Веб раскрыто", "$0,14 млн", BLUE),
            ("Измеренный итог", "$1,87 млн", TEAL),
            ("+ ИС середина", "$0,065 млн", GOLD),
            ("+ Образование", "$0,125 млн", GOLD),
            ("+ Тракция", "$0,082 млн", GREEN),
            ("Пол «как есть»", "≈$2,14 млн", GREEN),
            ("База / Верх", "$4–6 · $10–22 млн", VIOLET),
        ],
        "drivers_lbl": "Драйверы базы: выдан патент · контракт B2G/B2B · разгон магазина · индексация журнала",
        "foot": "Шаги моста — раскрытые середины разных линз; они объясняют пол, а не обещают его.",
    },
}

VAL_LENSES = {
    "en": {
        "title": "Four lenses — four different questions, never one number",
        "desc": ("The valuation answers four different questions and keeps them separate. Lens 1 "
                 "project cost: what has been built — grand cost basis about 1.95 million dollars, "
                 "human-team nominal 2.62 million, staffing equivalent 114.7 million per year. Lens 2 research "
                 "programs: measured analysis costs 54 thousand dollars, program envelope 5 to 25 "
                 "million only if contracted, validation envelopes up to 100 million. Lens 3 "
                 "capitalization: modelled scenarios, not a market price — 1.5 to 2.2, 4 to 6, and 10 to 22 million "
                 "(the last only if patents are granted and contracts land). Lens 4 sales forecast: 38,240 dollars "
                 "to date, stated by the owner and not audited, store year-1 model scenarios 61 to 595 thousand "
                 "dollars, plus media, education, licensing lines. The lenses are never summed with each other; "
                 "each names its own method and status."),
        "sub": "Cost ≠ research ≠ capitalization ≠ sales — each lens has its own method and status",
        "tag": "ASRP · VALUATION",
        "cards": [
            ("1 · PROJECT COST", "what has been built", ["Cost basis: ≈$1.95M (repos $1.81M + web $0.14M)",
                                                          "Human-team nominal: $2.62M",
                                                          "Staffing equivalent: $114.7M/yr — reference"],
             "Method: COCOMO II AI-calibrated + pages", "computed", "cost basis, measured"),
            ("2 · RESEARCH PROGRAMS", "what research costs / what contracts would pay",
             ["Measured analysis: $54K (DAAT, agri, emitter)", "Program envelope, only if contracted: $5–25M",
              "Validation envelopes: up to $100M"],
             "Method: program-cost comparables", "cond", "envelopes only if contracted"),
            ("3 · CAPITALIZATION", "what it could be worth", ["Conservative: $1.5–2.2M",
                                                               "Base: $4–6M",
                                                               "Upside: $10–22M (only if patents granted + contracts)"],
             "Method: scorecard + VC + bridge", "model", "modelled scenarios — not a market price"),
            ("4 · SALES FORECAST", "what products earn", ["Stated to date: $38,240 (owner, not audited)",
                                                           "Store yr-1: $61K / $191K / $595K (model)",
                                                           "Media · education · licensing lines"],
             "Method: units ramp × price + lines model", "stated", "stated sales + modelled forecast"),
        ],
        "legend": [("computed", "measured / computed"), ("cond", "only if contracted"), ("model", "modelled range"),
                   ("stated", "stated by the owner, not audited")],
        "foot": "Rule: a lens never borrows another lens's number. Machine-readable dump: docs/valuation/data/ (manifest.json).",
    },
    "ru": {
        "title": "Четыре линзы — четыре вопроса, не одно число",
        "desc": ("Оценка отвечает на четыре разных вопроса и держит их раздельно. Линза 1 стоимость "
                 "проекта: что построено — итоговая затратная база около 1,95 млн долларов, номинал "
                 "человеческой команды 2,62 млн, штатный эквивалент 114,7 млн в год. Линза 2 исследовательские "
                 "программы: измеренные затраты на анализ 54 тыс. долларов, коридор программы 5–25 млн "
                 "только при контракте, коридоры подтверждения до 100 млн. Линза 3 капитализация: модельные "
                 "сценарии, не рыночная цена — 1,5–2,2, 4–6 и 10–22 млн (последний только при выданных патентах и "
                 "контрактах). Линза 4 прогноз продаж: 38 240 долларов на сегодня со слов владельца, без аудита, "
                 "модельные сценарии магазина года 1 — 61–595 тыс. долларов, плюс линии медиа, образования, "
                 "лицензирования. Линзы никогда не суммируются между собой; каждая называет свою методику и "
                 "статус."),
        "sub": "Стоимость ≠ исследования ≠ капитализация ≠ продажи — у каждой линзы своя методика",
        "tag": "ASRP · ОЦЕНКА",
        "cards": [
            ("1 · СТОИМОСТЬ ПРОЕКТА", "что построено", ["Затратная база: ≈$1,95 млн (репо $1,81 млн + веб $0,14 млн)",
                                                         "Номинал команды: $2,62 млн",
                                                         "Штатный эквивалент: $114,7 млн/год — справочно"],
             "Метод: COCOMO II AI-калибровка + страницы", "computed", "затратная база, измерено"),
            ("2 · ИССЛЕДОВАНИЯ", "что стоят исследования / что заплатили бы контракты",
             ["Измеренный анализ: $54 тыс. (DAAT, агро, эмиттер)", "Коридор программы, только при контракте: $5–25 млн",
              "Коридоры подтверждения: до $100 млн"],
             "Метод: компараторы затрат госпрограмм", "cond", "коридоры только при контракте"),
            ("3 · КАПИТАЛИЗАЦИЯ", "чем это может стать", ["Консервативный: $1,5–2,2 млн",
                                                           "Базовый: $4–6 млн",
                                                           "Верхний: $10–22 млн (только при выданных патентах + контрактах)"],
             "Метод: скоринг + VC + мост", "model", "модельные сценарии — не рыночная цена"),
            ("4 · ПРОГНОЗ ПРОДАЖ", "что заработают продукты", ["Заявлено на сегодня: $38 240 (владелец, без аудита)",
                                                               "Магазин год 1: $61 тыс. / $191 тыс. / $595 тыс. (модель)",
                                                               "Линии: медиа · образование · лицензии"],
             "Метод: разгон штук × цена + модель линий", "stated", "заявленные продажи + модельный прогноз"),
        ],
        "legend": [("computed", "измерено / вычислено"), ("cond", "только при контракте"), ("model", "модельный диапазон"),
                   ("stated", "со слов владельца, без аудита")],
        "foot": "Правило: линза никогда не заимствует число другой линзы. Машиночитаемый дамп: docs/valuation/data/ (manifest.json).",
    },
}


def _store_bar(o, x, y, w, h, color, vmax, px_max):
    bw = max(px_max * w / vmax, 6)
    bar3d_h(o, x, y, bw, h, color, depth=7, shimmer=True)

def store_chart(lang):
    c = VAL_STORE[lang]
    W, H = 1200, 620
    o = [svg_open(W, H, c["title"], c["desc"])]
    radial_glow(o, 980, 100, 260, GREEN, 0.12)
    radial_glow(o, 160, 520, 230, GOLD, 0.12)
    starfield(o, W, H, n=80, seed=71)
    o.append(text(24, 46, c["title"], 26, INK, "start", 700, 0, 830))
    o.append(text(24, 72, c["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, 290))

    tx0, tx1, vmax = 440, 1000, 620000
    y = 118
    for i, (label, (lo, hi), col, val) in enumerate(c["bars"]):
        o.append(text(24, y + 16, label, 15, INK, "start", 700, 0, tx0 - 24 - 14))
        _store_bar(o, tx0, y, hi, 22, col, vmax, tx1 - tx0)
        o.append(text("%.1f" % (tx0 + (tx1 - tx0) * hi / vmax + 10), y + 16, val, 15, col, "start", 800, 0,
                      1200 - (tx0 + (tx1 - tx0) * hi / vmax + 10) - 24))
        y += 52

    glass(o, 24, y + 10, W - 48, 128, LINE, 0.55, RADIUS + 2)
    o.append(text(40, y + 40, c["split_lbl"], FS_KICKER, TEAL, "start", 800, 0.6, 600))
    sy = y + 64
    for name, v, col in c["split"]:
        o.append(text(56, sy, name, FS_SMALL, INK, "start", 600, 0, 520))
        o.append(text(600, sy, v, FS_SMALL, col, "start", 800, 0, 200))
        sy += 24
    st_lines = wrap(c["stated"], FS_MIN, 288)
    if any(text_width(ln, FS_MIN, True) > 288 for ln in st_lines[1:]):   # bold lines must fit too
        st_lines = wrap(c["stated"], FS_MIN, 288, True)
    for j, ln in enumerate(st_lines):
        o.append(text(880, y + 64 + j * 18, ln, FS_MIN, GOLD if j else MUTED, "start", 800 if j else 400, 0, 288))

    o.append(text(24, H - 40, c["foot"], FS_MIN, MUTED, "start", 400, 0, W - 48))
    credit(o, W, H, 1)
    o.append("</svg>\n")
    return "\n".join(o)


def bridge(lang):
    c = VAL_BRIDGE[lang]
    W, H = 1200, 640
    o = [svg_open(W, H, c["title"], c["desc"])]
    radial_glow(o, 980, 100, 260, VIOLET, 0.13)
    radial_glow(o, 160, 540, 230, GREEN, 0.12)
    starfield(o, W, H, n=90, seed=83)
    o.append(text(24, 46, c["title"], 26, INK, "start", 700, 0, 830))
    o.append(text(24, 72, c["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, 290))

    n = len(c["steps"])
    bw, gap = 130, 10
    x0 = 40
    base_y, step_h, rise = 430, 70, 26
    for i, (label, val, col) in enumerate(c["steps"]):
        x = x0 + i * (bw + gap)
        top = base_y - i * (rise * 22 / 26) - step_h
        bar3d_h(o, x, top, bw, step_h, col, depth=9, shimmer=(i in (2, 6)))
        lw = bw - 8
        try:
            wrap(label, FS_SMALL, lw, True)
        except SystemExit:   # a glued group ('+ Образование') is wider than the bar: borrow the gap to the next bar
            lw = bw + gap - 6
        for j, ln in enumerate(wrap(label, FS_SMALL, lw, True)[:2]):
            o.append(text(x + 4, top + step_h + 18 + j * 16, ln, FS_MIN, INK, "start", 600, 0, lw))
        o.append(text(x + bw / 2, top - 12, val, 15, col, "middle", 800, 0, bw + gap + 26))
        if i < n - 1:
            o.append("<line x1='%.0f' y1='%.0f' x2='%.0f' y2='%.0f' stroke='%s' stroke-width='2' "
                     "stroke-dasharray='4 6' opacity='0.7'><animate attributeName='stroke-dashoffset' "
                     "from='20' to='0' dur='1.2s' repeatCount='indefinite'/></line>"
                     % (x + bw, top + 10, x + bw + gap, top - rise * 0.5, col))
    o.append(text(24, 560, c["drivers_lbl"], FS_SMALL, TEAL, "start", 700, 0, W - 48))
    o.append(text(24, H - 40, c["foot"], FS_MIN, MUTED, "start", 400, 0, W - 48))
    credit(o, W, H, 1)
    o.append("</svg>\n")
    return "\n".join(o)


def lenses(lang):
    c = VAL_LENSES[lang]
    W = 1200
    o = []
    y0 = vhead(o, c, W) + 10
    cw, gap, pad = 568, 16, 20
    iw = cw - 2 * pad

    def body(card):
        title, sub, lines, method, kind, word = card
        return [wrap(ln, 16, iw) for ln in lines], wrap(method, FS_SMALL, iw)

    lay = [body(cd) for cd in c["cards"]]
    hs = [118 + 24 * sum(len(b) for b in ls) + 21 * len(ml) for ls, ml in lay]
    row_h = [max(hs[0], hs[1]), max(hs[2], hs[3])]
    for i, (title, sub, lines, method, kind, word) in enumerate(c["cards"]):
        row, col_i = divmod(i, 2)
        x = 24 + col_i * (cw + gap)
        y = y0 + (row_h[0] + gap) * row
        ch = row_h[row]
        vpanel(o, x, y, cw, ch, dashed=(kind == "cond"))
        o.append(text(x + pad, y + 32, title, 17, INK, "start", 700, 1.2, iw))
        o.append(text(x + pad, y + 54, sub, FS_SMALL, MUTED, "start", 400, 0, iw))
        vstatus(o, kind, word, x + pad, y + 80, iw)
        ty = y + 110
        for block in lay[i][0]:
            for ln in block:
                o.append(text(x + pad, ty, ln, 16, INK, "start", 400, 0, iw))
                ty += 24
        for ln in lay[i][1]:
            o.append(text(x + pad, ty + 2, ln, FS_SMALL, MUTED, "start", 400, 0, iw))
            ty += 21
    y = y0 + row_h[0] + gap + row_h[1] + 34
    y = vlegend(o, 24, y, c["legend"], W - 48) + 30
    for ln in wrap(c["foot"], FS_SMALL, W - 48):
        o.append(text(24, y, ln, FS_SMALL, MUTED, "start", 400, 0, W - 48))
        y += 21
    H = int(y + 6)
    o.insert(0, svg_open(W, H, c["title"], c["desc"]))
    o.append("</svg>\n")
    return "\n".join(o)



VAL_FUNDING = {
    "en": {
        "title": "Funding participation forecast — tenders & foundations",
        "desc": ("Expected-value model per 12-24 month cycle, calibrated on the due-diligence "
                 "repository's history: 12 submitted, 0 awarded to date ($6,297,500 asked: DARPA "
                 "3 x $1,999,000 rejected; NCI $300,500 pending; IONS line $11,600 pending). "
                 "Programs and expected values: DARPA BAA resubmission p=7% EV $93,750; Templeton "
                 "nature-of-time p=4% EV $96,250; agri grants UA/MD p=30% EV $52,500; FQxI Zenith "
                 "p=15% EV $43,125; NCI pending p=15% EV $45,075; NSF temporal track p=4% EV "
                 "$27,000; Tesla Business Program p=15% EV $8,250; Time Travel Foundation p=10% "
                 "EV $2,750; Temporal Sciences Foundation p=10% EV $1,500; IONS referral p=14% EV "
                 "$1,624; UFOD/Tuttle introduction EV 0 (introduction channel). Portfolio expected "
                 "value $371,824 per cycle; judgement range $90,978 to $823,670. Probabilities are "
                 "disclosed judgements anchored on the 0/12 history; EV is a planning metric, not "
                 "a promise. The Temporal Engineering program budget ($10M/3yr concept) is the "
                 "vehicle these applications would fund."),
        "sub": "EV = probability × envelope midpoint; calibrated on 0/12 DD history; cycle 12–24 months",
        "tag": "ASRP · FORECAST",
        "rows": [
            ("Templeton — nature of time", 96250, GOLD, "p 2–5% · ≤$5M"),
            ("DARPA BAA — resubmission", 93750, BLUE, "p 5–10% · ≤$2M"),
            ("Agri grants UA / MD", 52500, GREEN, "p 20–40% · ≤$300K"),
            ("NCI SBIR — pending", 45075, GOLD, "p 10–20% · $300K"),
            ("FQxI Zenith", 43125, VIOLET, "p 10–20% · ≤$500K"),
            ("NSF — temporal track", 27000, BLUE, "p 3–6% · ≤$1M"),
            ("Tesla Business Program", 8250, GREEN, "p 10–20% · ≤$100K"),
            ("Time Travel + Temporal Sciences Fdtn", 4250, AMBER, "p 5–15% · ≤$75K"),
            ("IONS referral", 1624, AMBER, "p 8–20% · $11.6K"),
        ],
        "total_lbl": "Portfolio expected value (12–24 mo cycle)",
        "total_val": "$371,824",
        "total_range": "range $91K–$824K",
        "cal_lbl": "Calibration: 12 submitted · 0 awarded · $6.3M asked (DD repo ledger)",
        "foot": "Temporal Engineering program concept: $10M/3yr (lab $2.5M · chronometry $2M · staff $2M · modeling $1M · verification $1.5M · patents/prototypes $1M). Probabilities are judgements; EV is planning, not promise.",
    },
    "ru": {
        "title": "Прогноз участия в финансировании — фонды и тендеры",
        "desc": ("Модель ожидаемой ценности на цикл 12–24 месяца, откалиброванная на истории "
                 "due-diligence репозитория: подано 12, выиграно 0 (запрошено $6 297 500: DARPA "
                 "3 × $1 999 000 — отклонено; NCI $300 500 — ожидает; строка IONS $11 600 — "
                 "ожидает). Программы и ожидания: повторная подача DARPA BAA p=7% EV $93 750; "
                 "Templeton «природа времени» p=4% EV $96 250; агрогранты UA/MD p=30% EV $52 500; "
                 "FQxI Zenith p=15% EV $43 125; NCI ожидает p=15% EV $45 075; NSF темпоральный "
                 "трек p=4% EV $27 000; Tesla Business Program p=15% EV $8 250; Time Travel "
                 "Foundation p=10% EV $2 750; Temporal Sciences Foundation p=10% EV $1 500; IONS "
                 "реферал p=14% EV $1 624; UFOD/Tuttle введение EV 0 (канал знакомств). Портфельное "
                 "ожидание $371 824 за цикл; суждение-диапазон $90 978–823 670. Вероятности — "
                 "раскрытые суждения, заякоренные на истории 0/12; EV — плановая метрика, не "
                 "обещание. Бюджет программы Temporal Engineering ($10 млн/3 года) — то, что эти "
                 "заявки могли бы финансировать."),
        "sub": "EV = вероятность × середина коридора; калибровка на истории 0/12; цикл 12–24 мес",
        "tag": "ASRP · ПРОГНОЗ",
        "rows": [
            ("Templeton — природа времени", 96250, GOLD, "p 2–5% · $0,5–5 м"),
            ("DARPA BAA — повторная подача", 93750, BLUE, "p 5–10% · $0,5–2 м"),
            ("Агрогранты UA / MD", 52500, GREEN, "p 20–40% · $50–300 т"),
            ("NCI SBIR — ожидает", 45075, GOLD, "p 10–20% · $300,5 т"),
            ("FQxI Zenith", 43125, VIOLET, "p 10–20% · до $500 т"),
            ("NSF — темпоральный трек", 27000, BLUE, "p 3–6% · $0,2–1 м"),
            ("Tesla Business Program", 8250, GREEN, "p 10–20% · $10–100 т"),
            ("Time Travel + Temporal Sciences Fdtn", 4250, AMBER, "p 5–15% · $5–75 т"),
            ("IONS реферал", 1624, AMBER, "p 8–20% · $11,6 т"),
        ],
        "total_lbl": "Портфельное ожидание (цикл 12–24 мес)",
        "total_val": "$371 824",
        "total_range": "диапазон $91–824 тыс.",
        "cal_lbl": "Калибровка: подано 12 · выиграно 0 · запрошено $6,3 млн (реестр DD-репо)",
        "foot": "Концепт программы Temporal Engineering: $10 млн/3 года (лаборатория $2,5 млн · хронометрия $2 млн · персонал $2 млн · моделирование $1 млн · верификация $1,5 млн · патенты/прототипы $1 млн). Вероятности — суждения; EV — планирование, не обещание.",
    },
}

def funding(lang):
    c = VAL_FUNDING[lang]
    W = 1200
    cal_lines = wrap(c["cal_lbl"], FS_MIN, 500)
    foot_lines = wrap(c["foot"], FS_MIN, 500)
    n_right = len(cal_lines) + len(foot_lines)
    ph = max(118, 17 * n_right + 46)      # glass panel grows with the right-hand text
    H = max(760, 122 + 36 * len(c["rows"]) + 16 + ph + 60)
    o = [svg_open(W, H, c["title"], c["desc"])]
    radial_glow(o, 980, 100, 270, BLUE, 0.13)
    radial_glow(o, 160, H - 120, 240, GOLD, 0.12)
    starfield(o, W, H, n=100, seed=101)
    o.append(text(24, 46, c["title"], 26, INK, "start", 700, 0, 830))
    o.append(text(24, 72, c["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, 290))

    vmax = 100000.0
    tx0, tx1 = 470, 900
    y = 122
    for label, ev, col, note in c["rows"]:
        o.append(text(24, y + 16, label, FS_SMALL, INK, "start", 600, 0, tx0 - 24 - 12))
        bw = max((tx1 - tx0) * ev / vmax, 4)
        bar3d_h(o, tx0, y, bw, 18, col, depth=6, shimmer=(bw > 100))
        o.append(text("%.1f" % (tx0 + bw + 8), y + 15, "$%s" % "{:,}".format(ev).replace(",", " "),
                      FS_SMALL, col, "start", 800, 0, 90))
        o.append(text(1016, y + 15, note, FS_MIN, MUTED, "start", 400, 0, 170))
        y += 36

    glass(o, 24, y + 16, W - 48, ph, GOLD, 0.5, RADIUS + 2, glow_col=GOLD)
    o.append(text(44, y + 48, c["total_lbl"], FS_KICKER, INK, "start", 800, 0.6, 520))
    glow_num(o, 44, y + 92, c["total_val"], 30, GREEN, "start", 800, 260)
    o.append(text(360, y + 92, c["total_range"], FS_SMALL, MUTED, "start", 400, 0, 300))
    ry = y + 48
    for ln in cal_lines:
        o.append(text(660, ry, ln, FS_MIN, MUTED, "start", 400, 0, 500))
        ry += 17
    ry += 6
    for j, ln in enumerate(foot_lines):
        o.append(text(660, ry, ln, FS_MIN, GOLD if j == 0 else MUTED, "start", 400, 0, 500))
        ry += 17
    credit(o, W, H, 1)
    o.append("</svg>\n")
    return "\n".join(o)



VAL_BANCHENKO = {
    "en": {
        "title": "Consciousness economy — Banchenko Market model",
        "desc": ("The Banchenko Market concept (2023) defines the lucid-dreaming and transcendental-states "
                 "market. External signals: research interest grows 5.6%/yr; global sleep economy $400-600B; "
                 "NFT market peaked $25B. ASRP-reachable slices shown as bars: sleep comfort retail $30-100B "
                 "(0.01-0.1% reachable), lucid-dreaming education $100-500M (1-5%), NFT author tokens $0.5-25B "
                 "(0.01-0.5%), consciousness-state tokens $1-10B (0.1-2%), GFS forecasts $5-50B (0.01-0.5%), "
                 "stress correction $10-50B (0.01-0.1%). The banner affiliate loop: media content → banners "
                 "recommend sleep/OS products → affiliate % + store traffic → revenue → funds research → "
                 "publications → more content. Kapusta token + ASRP.exchange launch scenarios: fees $10-250K, "
                 "token sale $50K-1M, NFT publications $5-100K. Nothing launched yet; model, not statements."),
        "sub": "Market defined in the 2023 peer-reviewed paper (МЭЖ, DOI 10.55186/2413046X_2023_8_8_414)",
        "tag": "ASRP · ECONOMY",
        "bars": [
            ("Sleep comfort retail ($30–100B)", [30e9, 100e9], GREEN, "0.01–0.1% ASRP"),
            ("GFS forecast sales ($5–50B)", [5e9, 50e9], BLUE, "0.01–0.5% ASRP"),
            ("Stress correction ($10–50B)", [10e9, 50e9], GOLD, "0.01–0.1% ASRP"),
            ("Consciousness tokens ($1–10B)", [1e9, 10e9], VIOLET, "0.1–2% ASRP"),
            ("NFT author tokens ($0.5–25B)", [5e8, 25e9], AMBER, "0.01–0.5% ASRP"),
            ("LD education ($100–500M)", [1e8, 5e8], TEAL, "1–5% ASRP"),
        ],
        "vmax": 100e9,
        "loop_lbl": "Banner affiliate loop (running today)",
        "loop_steps": ["media content", "banners → sleep/OS products", "affiliate % + store traffic", "revenue → research → publications"],
        "token_lbl": "Kapusta + exchange launch scenarios",
        "token_scen": [("Transaction fees yr-1", "$0 / $10–50K / $50–250K"),
                       ("Kapusta token sale", "$0 / $50–250K / $250K–1M"),
                       ("NFT publication tokens", "$0 / $5–20K / $20–100K")],
        "growth_note": "LD research interest grows 5.6%/yr (Pepe, Leuven)",
        "cocoa_note": "Cocoa stock +90% after Banchenko-Market article",
        "foot": "TAM is whole-market reference, not ASRP revenue. Token/NFT lines: launch scenario only, nothing issued. Model, not statements.",
    },
    "ru": {
        "title": "Экономика сознания — Рынок Банченко",
        "desc": ("Концепция «Рынка-Банченко» (2023) определяет рынок осознанных сновидений и "
                 "трансцендентальных состояний. Внешние сигналы: интерес растёт 5,6%/год; экономика сна "
                 "$400–600 млрд; пик NFT $25 млрд. Достижимые для ASRP сегменты: комфорт сна $30–100 млрд "
                 "(0,01–0,1%), образование ОС $100–500 млн (1–5%), авторские NFT $0,5–25 млрд (0,01–0,5%), "
                 "токены сознания $1–10 млрд (0,1–2%), прогнозы GFS $5–50 млрд (0,01–0,5%), коррекция "
                 "стресса $10–50 млрд (0,01–0,1%). Баннерный контур: медиа-контент → баннеры рекомендуют "
                 "продукты сна/ОС → партнёрский % + трафик в магазин → выручка → исследования → публикации "
                 "→ больше контента. Сценарии запуска Капусты + биржи: комиссии $10–250 тыс., продажа "
                 "токена $50 тыс.–1 млн, NFT публикаций $5–100 тыс. Ничего не запущено; модель, а не утверждения."),
        "sub": "Рынок определён в рецензируемой статье 2023 (МЭЖ, DOI 10.55186/2413046X_2023_8_8_414)",
        "tag": "ASRP · ЭКОНОМИКА",
        "bars": [
            ("Комфорт сна ($30–100 млрд)", [30e9, 100e9], GREEN, "0,01–0,1% ASRP"),
            ("Прогнозы GFS ($5–50 млрд)", [5e9, 50e9], BLUE, "0,01–0,5% ASRP"),
            ("Коррекция стресса ($10–50 млрд)", [10e9, 50e9], GOLD, "0,01–0,1% ASRP"),
            ("Токены сознания ($1–10 млрд)", [1e9, 10e9], VIOLET, "0,1–2% ASRP"),
            ("Авторские NFT ($0,5–25 млрд)", [5e8, 25e9], AMBER, "0,01–0,5% ASRP"),
            ("Образование ОС ($100–500 млн)", [1e8, 5e8], TEAL, "1–5% ASRP"),
        ],
        "vmax": 100e9,
        "loop_lbl": "Баннерный контур (работает сегодня)",
        "loop_steps": ["медиа-контент", "баннеры → товары сна/ОС", "партнёрский % + магазин", "выручка → исследования → публикации"],
        "token_lbl": "Капуста + биржа: сценарии запуска",
        "token_scen": [("Комиссии (год 1)", "$0 / $10–50 т / $50–250 т"),
                       ("Продажа токена", "$0 / $50–250 т / $0,25–1 м"),
                       ("NFT публикаций", "$0 / $5–20 т / $20–100 т")],
        "growth_note": "Интерес к ОС растёт 5,6%/год (Pepe, Лёвен)",
        "cocoa_note": "Какао +90% после статьи Рынок-Банченко",
        "foot": "TAM — весь рынок, не выручка ASRP. Токены/NFT: только сценарий запуска, ничего не эмитировано. Модель, не утверждения.",
    },
}

def _range_label(lo, hi, ru=False):
    """Real range from the bars data: EN in billions ($0.1–0.5B); RU in the unit word of the bar label."""
    if ru and hi < 1e9:
        a, b, u = lo / 1e6, hi / 1e6, " млн"
    else:
        a, b, u = lo / 1e9, hi / 1e9, (" млрд" if ru else "B")
    f = lambda v: ("%g" % round(v, 3)).replace(".", ",") if ru else "%g" % round(v, 3)
    return "$%s–%s%s" % (f(a), f(b), u)


def banchenko(lang):
    c = VAL_BANCHENKO[lang]
    W, H = 1200, 800
    o = [svg_open(W, H, c["title"], c["desc"])]
    radial_glow(o, 1000, 100, 280, GOLD, 0.14)
    radial_glow(o, 140, 680, 240, VIOLET, 0.12)
    starfield(o, W, H, n=110, seed=113)
    o.append(text(24, 46, c["title"], 26, INK, "start", 700, 0, 830))
    o.append(text(24, 72, c["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, 290))

    # market slices as 3D bars
    tx0, tx1 = 460, 980
    vmax = float(c["vmax"])
    y = 118
    for label, (lo, hi), col, note in c["bars"]:
        o.append(text(24, y + 16, label, FS_SMALL, INK, "start", 600, 0, tx0 - 24 - 12))
        bw = max((tx1 - tx0) * hi / vmax, 4)
        bar3d_h(o, tx0, y, bw, 18, col, depth=6, shimmer=(bw > 100))
        m = _re_w.search(r"\(([^()]*)\)\s*$", label)   # bar label repeats the row label's own "($100–500M)" form
        rl = m.group(1) if m else _range_label(lo, hi, lang == "ru")
        if tx0 + bw + 8 + text_width(rl, FS_MIN, True) + 8 <= 996:
            o.append(text("%.1f" % (tx0 + bw + 8), y + 15, rl, FS_MIN, col, "start", 700, 0, 996 - (tx0 + bw + 8)))
        else:   # longest bar: the label would run into the note column, so it sits inside the bar end
            o.append(text("%.1f" % (tx0 + bw - 12), y + 15, rl, FS_MIN, BG0, "end", 700, 0, bw - 24))
        o.append(text(996, y + 15, note, FS_MIN, MUTED, "start", 400, 0, 185))
        y += 36

    # growth + cocoa notes
    glass(o, 24, y + 8, W - 48, 66, LINE, 0.5, RADIUS + 2)
    o.append(text(44, y + 34, c["growth_note"], FS_SMALL, TEAL, "start", 700, 0, 500))
    o.append(text(44, y + 56, c["cocoa_note"], FS_SMALL, GOLD, "start", 700, 0, 500))

    # banner loop panel
    py2 = y + 86
    glass(o, 24, py2, W - 48, 136, TEAL, 0.45, RADIUS + 2, glow_col=TEAL)
    o.append(text(40, py2 + 28, c["loop_lbl"], FS_KICKER, TEAL, "start", 800, 0.6, 500))
    ly = py2 + 54
    for j, st in enumerate(c["loop_steps"]):
        o.append(text(56, ly, "→ " + st, FS_SMALL, INK, "start", 600, 0, 540))
        ly += 20

    # token launch scenarios
    o.append(text(640, py2 + 28, c["token_lbl"], FS_KICKER, GOLD, "start", 800, 0.6, 500))
    ty = py2 + 54
    for name, vals in c["token_scen"]:
        o.append(text(656, ty, name, FS_SMALL, INK, "start", 600, 0, 196))
        o.append(text(856, ty, vals, FS_MIN, GOLD, "start", 700, 0, 320))
        ty += 22

    o.append(text(24, H - 30, c["foot"], FS_MIN, MUTED, "start", 400, 0, W - 48))
    credit(o, W, H, 1)
    o.append("</svg>\n")
    return "\n".join(o)


# --- entry point ------------------------------------------------------------------------------
# Figures shown only in docs/VALUATION*.md (owner's pages, layout not ours): keep the earlier text measurer so
# their geometry does not move (see svgkit.LEGACY_MEASURE). dashboard, map and lenses are measured normally.
VALUATION_ONLY = {"banchenko", "bridge", "crowdfunding", "funding", "scenarios", "store", "subsystems", "tenders"}


def write_all():
    """Write every valuation infographic in both languages, with a geometry acceptance gate."""
    charts = {
        "dashboard": dashboard, "subsystems": subsystems, "scenarios": scenarios,
        "tenders": tenders, "crowdfunding": crowdfunding, "map": comp_map,
        "lenses": lenses, "bridge": bridge, "store": store_chart, "funding": funding, "banchenko": banchenko,
    }
    ok = True
    for lang in ("en", "ru"):
        for name, fn in charts.items():
            _DEFCOUNT[0] = 0  # ids restart per figure: a change in one figure never renumbers another
            _svgkit.LEGACY_MEASURE[0] = name in VALUATION_ONLY
            svg = fn(lang)
            _svgkit.LEGACY_MEASURE[0] = False
            vb = _re.search(r'viewBox="0 0 (\d+) (\d+)"', svg)
            if not acceptance_gate(svg, int(vb.group(1)), int(vb.group(2)), "%s.%s" % (name, lang)):
                ok = False
                continue
            write("docs/assets/infographics/valuation-%s.%s.svg" % (name, lang), svg)
    if not ok:
        raise SystemExit("ACCEPTANCE FAILED: see violations above")



if __name__ == "__main__":
    write_all()

