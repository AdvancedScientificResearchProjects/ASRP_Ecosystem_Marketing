#!/usr/bin/env python3
"""README header for ASRP_Ecosystem_Marketing: an observatory of research at night, whose light reaches ASRP's projects.

The projects are ASRP's own icons from asrp.tech (tools/header_icons.json). The line under each name, and the colour of the
icon, show how far it is built. No stage is typed here: PROJECTS names a part of docs/data/hub.json, and
tools/build_ecosystem.py reads its stage from the data, as it does for the stage table of the main page; a changed stage
changes the picture, so --check fails until the header is built again. What stands where, and how large, is in DESKTOP and
PHONE; the build stops if an icon, a name, the beam or the dome would touch.

Panel, colours and type follow the headers of the other ASRP repositories (asrp-core), not tools/theme/asrp-dark.json.
The main repository header is static for reliable rendering in GitHub Mobile.

Writes docs/assets/banner/hero-banner.{en,ru}.svg (1200 wide), hero-banner-mobile.{en,ru}.svg (480 wide) and PNG twins
(rsvg-convert, see ZOOM). Stdlib only.

    python3 tools/build_header.py            # write SVG + PNG
    python3 tools/build_header.py --check    # exit 1 if the SVGs on disk differ from what would be written
    python3 tools/build_header.py --no-png   # SVG only
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "docs", "assets", "banner")
sys.path.insert(0, HERE)
from build_ecosystem import Hub  # noqa: E402

ICONS = json.load(open(os.path.join(HERE, "header_icons.json"), encoding="utf-8"))["icons"]
ZOOM = {False: 1.5, True: 2}                # PNG twins: desktop, phone

SANS = "'Segoe UI', Inter, 'Helvetica Neue', Arial, 'DejaVu Sans', sans-serif"
BG0, BG1 = "#030716", "#0b1233"
INK, INK2, LILAC = "#eef3ff", "#c3cde0", "#c4b5fd"
STAGE = {"on": "#34d399", "built": "#38bdf8", "dev": "#a78bfa", "plan": "#94a3b8"}

# ---------------------------------------------------------------- what is shown
# icon: (name on the header, its part in docs/data/hub.json: the `ref`, or the `page` where the ref is a fixed stage)
PROJECTS = {
    "education": ("Arcanum12th", "node:school"),
    "media": ("ASRP.media", "node:media"),
    "science": ("ASRP.science", "node:journal"),
    "art": ("ASRP.art", "node:art"),
    "daat": ("DAAT", "step:contour-1-crystal/crystal"),
    "inspira": ("Inspira-X", "docs/PRODUCT_INSPIRA_X"),
    "gfs": ("GFS", "map:gfs"),
    "gms": ("GMS", "map:database"),
    "uap": ("UAP", "map:uap"),
}


def stages(hub=None):
    """{icon: stage}, each read from the data through docs/data/hub.json."""
    hub, out = hub or Hub(), {}
    for icon, (name, key) in PROJECTS.items():
        found = [p for p in hub.d["parts"] if key in (p["ref"], p.get("page"))]
        if len(found) != 1:
            sys.exit(f"build_header: {name}: {len(found)} parts of docs/data/hub.json match {key}, expected 1")
        out[icon] = hub.stage(found[0]["ref"])
        if out[icon] not in STAGE:
            sys.exit(f"build_header: {name}: the header has no line for the stage '{out[icon]}'")
    return out


T = {
    "en": dict(
        mark="ASRP", sub="ECOSYSTEM MAP", full="Advanced Scientific Research Projects",
        text="Research, a school, media and commerce. A share of sales is planned for research.",
        chips=("One account", "One payment"), key=("running", "built", "in development", "planned"), none="none"),
    "ru": dict(
        mark="ASRP", sub="КАРТА ЭКОСИСТЕМЫ", full="Advanced Scientific Research Projects",
        text="Исследования, школа, медиа и коммерция. Доля с продаж по плану пойдёт на исследования.",
        chips=("Один аккаунт", "Общая оплата"), key=("работает", "построено", "в разработке", "в планах"), none="нет"),
}
META = {
    "ru": ("Карта экосистемы ASRP: обсерватория исследований зажигает проекты ASRP на ночном небе",
           "Баннер. Слева ночь: Млечный Путь, туман между холмами, озеро. На холме обсерватория исследований; в открытом гранёном куполе светится кристалл, "
           "в небо уходит луч, человек на холме смотрит вверх. От купола к каждому проекту идёт свет: собственные иконки ASRP горят созвездиями в цвете своей "
           "стадии, отражаются в воде и вспыхивают, когда проходит луч. Черта под именем показывает стадию. Сплошная, работает: {on}. Двойная, построено: {built}. "
           "Штриховая, в разработке: {dev}. Точечная, в планах: {plan}. GFS связан с GMS, частью которой он является. Величина созвездия означает расстояние, а не "
           "важность. Справа знак ASRP, подпись «Карта экосистемы», полное название Advanced Scientific Research Projects, короткий текст и ключ к линиям."),
    "en": ("ASRP ecosystem map: a research observatory lights ASRP's projects in the night sky",
           "Banner. Left: night, the Milky Way, mist between the hills, a lake. On a hill stands a research observatory; a crystal shines in its open faceted dome, "
           "a beam goes up into the sky and a person on the hill looks up. Light runs from the dome to every project: ASRP's own icons glow as constellations in "
           "the colour of their stage, lie on the water and flare as the beam passes. The line under each name shows its stage. Solid, running: {on}. Double, built: "
           "{built}. Dashed, in development: {dev}. Dotted, planned: {plan}. GFS is joined to GMS, which it is a part of. The size of a constellation means distance, "
           "not importance. Right: the ASRP wordmark, 'Ecosystem map', the full name Advanced Scientific Research Projects, a short text and a key to the lines."),
}


# ---------------------------------------------------------------- layout
# pos: x, y, height of the icon, distance (see DEPTH)
DESKTOP = dict(x=306, y=420, R=75, horizon=484, rad=540, beam=7, rest=-6, spread=66, fs=17.2, man=-1.72,
               pos=dict(education=(106, 302, 65, 1), media=(66, 184, 38, 2), science=(178, 114, 58, 1), art=(56, 56, 62, 2), uap=(214, 236, 33, 3),
                        daat=(356, 66, 66, 2), inspira=(462, 50, 34, 3), gms=(542, 146, 42, 3), gfs=(478, 286, 70, 1)), bond="M541,197 C540,222 500,214 470,244",
               hill=(250, 256), amps=(56, 32), mw3=((-40, 330), (250, 190), (760, -40)), violet=(560, 40), dust=160, far=14, ripples=20, rip_b=548,
               trees=[(-2.3, .13, .62), (-2.62, .2, .85), (-3.0, .3, .62), (2.3, .14, .58), (2.62, .2, .8)],
               shore="M0,560 V528 C40,520 90,536 130,547 C150,553 170,557 184,560Z M600,560 V546 C580,546 550,552 520,560Z M600,560 V544 C760,526 980,534 1200,518 V560Z",
               near=[(18, 534, 88), (50, 538, 58), (84, 544, 40), (588, 550, 58)])
PHONE = dict(DESKTOP, x=240, y=462, R=66, horizon=520, rad=520, fs=17, rest=0, beam=6.6, panel=592, lake_b=612, rip_b=584,
             pos=dict(education=(92, 344, 54, 1), media=(70, 226, 35, 2), science=(134, 134, 50, 1), art=(54, 58, 56, 2), uap=(182, 258, 32, 3),
                      daat=(312, 62, 60, 2), inspira=(408, 54, 32, 3), gms=(422, 164, 40, 3), gfs=(382, 306, 56, 1)), bond="M421,214 C420,240 384,238 366,270",
             hill=(206, 212), amps=(46, 26), mw3=((-40, 360), (200, 200), (520, 10)), violet=(440, 40), dust=130, far=9, ripples=18,
             trees=[(-2.25, .13, .6), (-2.55, .2, .8), (2.3, .14, .58), (2.6, .2, .78)],
             shore="M0,1200 V562 C36,556 70,572 100,582 C126,588 146,590 160,1200Z M480,1200 V570 C450,568 410,580 380,588 L350,1200Z", near=[(18, 568, 70), (46, 574, 46), (464, 576, 50)])
SWEEP = 28                                  # seconds for one sweep of the beam
STARS = dict(education=9, media=6, science=7, art=4, inspira=6, gms=6, gfs=10, uap=4, daat=10)   # stars on each icon
SOLID = {"education": 6, "science": 2}      # how many first layers are solid bodies, drawn as lit glass
TINT = {  # lines of an icon: upper, lower colour
    "on": ("#ffffff", "#86f5c4"), "built": ("#ffffff", "#7cd2ff"), "dev": ("#f6f1ff", "#b197ff"), "plan": ("#eef3fb", "#a9b9d3")}
# distance 1 near .. 3 far (not importance): light around, light in the lines, size of the name
DEPTH = {1: dict(glow=1.0, op=1, fs=1.09), 2: dict(glow=.72, op=.92, fs=1), 3: dict(glow=.6, op=.85, fs=.975)}


# ---------------------------------------------------------------- text and colour
_NARROW = set("il.,:;'|!·()[]/ ")
_WIDE = set("mwMWЖШЩЮМДФЫжшщюмфы@%")


def approx_w(s, size, bold=False):
    """Conservative advance width (Latin and Cyrillic), used for every fit and overlap decision."""
    k = 0.0
    for ch in s:
        if ch in _NARROW:
            k += 0.31
        elif ch in _WIDE:
            k += 0.80
        elif ch.isupper():
            k += 0.68
        elif "Ѐ" <= ch <= "ӿ":
            k += 0.58
        elif ch.isdigit():
            k += 0.56
        else:
            k += 0.54
    return k * size * (1.07 if bold else 1.0)


def wrap(s, size, maxw, bold=False):
    lines, cur = [], ""
    for w in s.split():
        cand = (cur + " " + w).strip()
        if cur and approx_w(cand, size, bold) > maxw:
            lines.append(cur)
            cur = w
        else:
            cur = cand
    return lines + ([cur] if cur else [])


def _hex(c):
    c = c.lstrip("#")
    return [int(c[i:i + 2], 16) for i in (0, 2, 4)]


def mix(a, b, k):
    A, B = _hex(a), _hex(b)
    return "#" + "".join(f"{round(x + (y - x) * k):02x}" for x, y in zip(A, B))


def _rng(seed):
    x = seed & 0xFFFFFFFF
    while True:
        x = (1664525 * x + 1013904223) & 0xFFFFFFFF
        yield x / 2 ** 32


def f1(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def P(pts):
    return " ".join(f"{f1(x)},{f1(y)}" for x, y in pts)


def path(pts, close=False):
    return "M" + " L".join(f"{f1(x)},{f1(y)}" for x, y in pts) + ("Z" if close else "")


def tight(s):
    """Shorter path data, same numbers: no space round a command or before a minus, no zero before a point."""
    def d(q):
        t = re.sub(r"[\s,]*([A-Za-z])[\s,]*", r"\1", q[2].strip())
        t = re.sub(r"[\s,]+-", "-", t)
        return f"{q[1]}'{re.sub(r'(?<![0-9.])0(?=[.][0-9])', '', t)}'"
    s = re.sub(r"(\sd=)'([^']*)'", d, s).replace("#ffffff", "#fff").replace(" stop-opacity='1'", "")
    s = re.sub(r"(?<![\w.])0(?=\.\d)", "", s)
    return re.sub(r"(opacity:\d?\.\d*?)0+(?=})", r"\1", s).replace("opacity:1.}", "opacity:1}").replace("opacity:.}", "opacity:0}")


# ---------------------------------------------------------------- canvas
class Canvas:
    """Canvas: definitions, drawing order, css, text."""

    def __init__(self, w, h, lang, stage):
        self.w, self.h, self.lang, self.L, self.stage = w, h, lang, T[lang], stage
        self.defs, self.body, self.css, self.n = [], [], [], 0
        self._memo = {}

    def add(self, *s):
        self.body.extend(s)

    def _def(self, key, make):
        if key not in self._memo:
            self.n += 1
            gid = f"a{self.n}"
            self._memo[key] = gid
            self.defs.append(make(gid))
        return self._memo[key]

    def lin(self, x1, y1, x2, y2, stops):
        """Linear gradient in user space. stops = (offset, colour, opacity)."""
        s = "".join(f"<stop offset='{o}' stop-color='{c}'" + (f" stop-opacity='{a:g}'" if a != 1 else "") + "/>" for o, c, a in stops)
        q = f"gradientUnits='userSpaceOnUse' x1='{f1(x1)}' y1='{f1(y1)}' x2='{f1(x2)}' y2='{f1(y2)}'"
        return "url(#%s)" % self._def(("l", q, s), lambda g: f"<linearGradient id='{g}' {q}>{s}</linearGradient>")

    def rad(self, stops, extra=""):
        s = "".join(f"<stop offset='{o}' stop-color='{c}' stop-opacity='{a:g}'/>" for o, c, a in stops)
        return "url(#%s)" % self._def(("r", extra, s), lambda g: f"<radialGradient id='{g}'{extra}>{s}</radialGradient>")

    def glow(self, x, y, rx, col, op=0.5, ry=None, cls=""):
        g = self.rad([(0, col, op), (0.2, col, round(op * 0.6, 3)), (0.5, col, round(op * 0.2, 3)), (1, col, 0)])
        c = f" class='{cls}'" if cls else ""
        return f"<ellipse cx='{f1(x)}' cy='{f1(y)}' rx='{f1(rx)}' ry='{f1(ry or rx)}' fill='{g}'{c}/>"

    def text(self, x, y, s, size, fill=INK, wt=400, anchor="start", ls=0, extra=""):
        l = f" letter-spacing='{ls}'" if ls else ""
        return (f"<text x='{f1(x)}' y='{f1(y)}' font-size='{size}' font-weight='{wt}' fill='{fill}' text-anchor='{anchor}'{l}{extra}>"
                f"{escape(s)}</text>")

    def finish(self, meta):
        w, h = self.w, self.h
        css = (".tw{animation:tw 5s ease-in-out infinite}@keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}"
               ".br{animation:br 4.8s ease-in-out infinite}@keyframes br{0%,100%{opacity:1}50%{opacity:.62}}" + "".join(self.css) +
               "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
        return (f"<svg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' viewBox=\"0 0 {w} {h}\" width='{w}' height='{h}' "
                f"role='img' xml:lang='{self.lang}' aria-labelledby='t d' font-family=\"{SANS}\">\n<title id='t'>{escape(meta[0])}</title>\n"
                f"<desc id='d'>{escape(meta[1])}</desc>\n<style>{css}</style>\n"
                f"<defs><linearGradient id='bg' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{BG0}'/><stop offset='1' stop-color='{BG1}'/></linearGradient>"
                f"<radialGradient id='neb1' cx='0.15' cy='0.1' r='0.75'><stop offset='0' stop-color='#7c3aed' stop-opacity='0.2'/><stop offset='0.55' stop-color='#4c1d95' stop-opacity='0.06'/><stop offset='1' stop-color='#000' stop-opacity='0'/></radialGradient>"
                f"<radialGradient id='neb2' cx='0.9' cy='0.92' r='0.7'><stop offset='0' stop-color='#0891b2' stop-opacity='0.18'/><stop offset='0.6' stop-color='#0e7490' stop-opacity='0.05'/><stop offset='1' stop-color='#000' stop-opacity='0'/></radialGradient>"
                f"<pattern id='hex' width='34' height='58.9' patternUnits='userSpaceOnUse'><path d='M17,0 L34,9.8 L34,29.4 L17,39.3 L0,29.4 L0,9.8 Z M17,39.3 L17,58.9' fill='none' stroke='#7dd3fc' stroke-opacity='0.04' stroke-width='0.8'/></pattern>"
                f"<linearGradient id='wm' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#7dd3fc'/><stop offset='0.55' stop-color='#c4b5fd'/><stop offset='1' stop-color='#f0abfc'/></linearGradient>"
                f"<clipPath id='plate'><rect width='{w}' height='{h}' rx='18'/></clipPath>{''.join(self.defs)}</defs>\n"
                f"{backdrop(w, h)}\n<g clip-path='url(#plate)'>{''.join(self.body)}</g>\n"
                f"<rect x='.75' y='.75' width='{w - 1.5}' height='{h - 1.5}' rx='17.5' fill='none' stroke='#7dd3fc' stroke-opacity='.3'/>\n</svg>\n")


def stroke(st, col=None, w=2.0):
    col = col or STAGE[st]
    dash = {"dev": f" stroke-dasharray='{f1(w * 4)} {f1(w * 2.6)}'", "plan": f" stroke-dasharray='.1 {f1(w * 2.6)}' stroke-linecap='round'"}.get(st, "")
    if st == "plan":
        w *= 1.25
    return f"stroke='{col}' stroke-width='{f1(w)}'{dash}"


def stage_line(d, st, w=2.0, bg="#0a1130", col=None, op=1):
    """A line whose form says its stage. Built = double: a wide stroke with a dark core."""
    col = col or STAGE[st]
    o = f" opacity='{op}'" if op != 1 else ""
    if st == "built":
        return (f"<g fill='none' stroke-linejoin='round'{o}><path d='{d}' stroke='{col}' stroke-width='{f1(w * 2.5)}'/>"
                f"<path d='{d}' stroke='{bg}' stroke-width='{f1(w * 1.1)}'/></g>")
    return f"<path d='{d}' fill='none' stroke-linejoin='round' {stroke(st, col, w)}{o}/>"


def backdrop(w, h, seed=11):
    """Deep-space plate. Own background so the figure reads the same on GitHub's light and dark themes."""
    r = _rng(seed + w * 7 + h)
    stars = []
    for i in range(int(w * h / 6500)):
        x, y, z = next(r) * w, next(r) * h, next(r)
        cls = " class='tw'" if i % 7 == 0 else ""
        st = f" style='animation-delay:{next(r) * 6:.1f}s'" if cls else ""
        stars.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{0.35 + z * 0.8:.2f}' fill='#e0f2fe' opacity='{0.2 + z * 0.45:.2f}'{cls}{st}/>")
    return (f"<rect width='{w}' height='{h}' rx='18' fill='url(#bg)'/>"
            f"<rect width='{w}' height='{h}' rx='18' fill='url(#neb1)'/><rect width='{w}' height='{h}' rx='18' fill='url(#neb2)'/>"
            f"<g clip-path='url(#plate)'>{''.join(stars)}<rect width='{w}' height='{h}' fill='url(#hex)'/></g>"
            f"<rect x='0.75' y='0.75' width='{w - 1.5}' height='{h - 1.5}' rx='17.5' fill='none' stroke='#7dd3fc' stroke-opacity='0.3'/>")


# ---------------------------------------------------------------- panel
def key_line(c, x, y, size, maxw):
    """Key to the underlines on one line, or 2 x 2 when the width does not allow it."""
    ws = [approx_w(s, size) * .96 for s in c.L["key"]]
    one = sum(ws) + 4 * 29 + 3 * 14 <= maxw
    o, xx = [], x
    for i, (st, s) in enumerate(zip(("on", "built", "dev", "plan"), c.L["key"])):
        if not one:
            xx, yy = x + (i % 2) * maxw * .5, y + (i // 2) * 26
        else:
            yy = y
        o.append(stage_line(f"M{f1(xx + 1)},{f1(yy - size * .32)} h20", st, 1.9, "#070c24") + c.text(xx + 28, yy, s, size, "#9fb0cf"))
        xx += 29 + ws[i] + 14
    return "".join(o), (0 if one else 26)


def panel(c):
    """Same frame and type sizes as the header of asrp-core."""
    L, px, maxw = c.L, 640, 500
    i = L["text"].index(". ") + 1
    lines = [L["text"][:i], L["text"][i + 1:]]          # one sentence, one line
    ys = [0, 42, 82, 128]
    yc = ys[3] + 29 * (len(lines) - 1) + 58
    yk = yc + 58
    oy = (c.h - (yk + 72)) / 2 + 72
    c.add(f"<rect x='616' y='24' width='558' height='{c.h - 48}' rx='18' fill='#060b22' fill-opacity='.78' stroke='#7dd3fc' stroke-opacity='.3'/>")
    c.add(c.text(px, oy, L["mark"], 96, "url(#wm)", 800, ls=10), c.text(px + 4, oy + 42, L["sub"], 24, INK, 700, ls=5), c.text(px + 4, oy + 82, L["full"], 22, LILAC, 600))
    for i, s in enumerate(lines):
        c.add(c.text(px + 4, oy + ys[3] + 29 * i, s, 21, INK2))
    x = px + 4
    for s in L["chips"]:
        w = approx_w(s, 19.5) * 1.1 + 32
        c.add(f"<rect x='{f1(x)}' y='{f1(oy + yc - 25)}' width='{f1(w)}' height='36' rx='18' fill='#0b1a3d' stroke='#7dd3fc' stroke-opacity='.55'/>", c.text(x + w / 2, oy + yc, s, 19.5, INK, 600, "middle"))
        x += w + 12
    c.add(key_line(c, px + 4, oy + yk, 16.7, maxw)[0])


def panel_mobile(c, top):
    """Phone panel: full width under the scene, same order of parts; returns the height it needs."""
    L, x, y = c.L, 36, top + 84
    c.add(f"<rect x='16' y='{top}' width='{c.w - 32}' height='{c.h - top - 16}' rx='18' fill='#060b22' fill-opacity='.8' stroke='#7dd3fc' stroke-opacity='.3'/>")
    c.add(c.text(x - 3, y, L["mark"], 80, "url(#wm)", 800, ls=8), c.text(x, y + 36, L["sub"], 21, INK, 700, ls=4), c.text(x, y + 69, L["full"], 19, LILAC, 600))
    y += 107
    for s in wrap(L["text"], 19, c.w - 2 * x - 12):
        c.add(c.text(x, y, s, 19, INK2))
        y += 27
    y += 16
    for s in L["chips"]:
        w = approx_w(s, 17.5) * 1.1 + 30
        c.add(f"<rect x='{f1(x)}' y='{f1(y - 22)}' width='{f1(w)}' height='33' rx='16.5' fill='#0b1a3d' stroke='#7dd3fc' stroke-opacity='.55'/>", c.text(x + w / 2, y, s, 17.5, INK, 600, "middle"))
        x += w + 10
    y += 46
    s, extra = key_line(c, 36, y, 16.6, c.w - 72)
    c.add(s)
    return y + extra + 26


# ---------------------------------------------------------------- scene
def star(x, y, r, col="#fff", flare=0, op=1):
    """A star; the four-pointed flare is one shape, defined once per picture and scaled."""
    o = f" opacity='{op}'" if op != 1 else ""
    s = f"<circle cx='{f1(x)}' cy='{f1(y)}' r='{f1(r)}' fill='{col}'{o}/>"
    return s + (f"<use xlink:href='#fl' fill='{col}'{o} transform='translate({f1(x)} {f1(y)}) scale({flare / 10:.2f})'/>" if flare else "")


def spark(x, y, r, flare):
    """The light in the crystal: a disc with long, thin rays."""
    k = r * .32
    return (f"<circle cx='{f1(x)}' cy='{f1(y)}' r='{f1(r)}' fill='#ffffff'/>"
            f"<path d='M{f1(x)},{f1(y - flare)} L{f1(x + k)},{f1(y - k)} L{f1(x + flare)},{f1(y)} L{f1(x + k)},{f1(y + k)} L{f1(x)},{f1(y + flare)} "
            f"L{f1(x - k)},{f1(y + k)} L{f1(x - flare)},{f1(y)} L{f1(x - k)},{f1(y - k)}Z' fill='#ffffff' opacity='0.85'/>")


def dome(c, x, y, R, tilt=16):
    """Faceted observatory dome. Real hemisphere cut into flat panels, each lit on its own; the slit is left open."""
    o = []
    # glow of the open interior, behind the panels
    clip = c._def(("dc", x, y, R), lambda g: f"<clipPath id='{g}'><path d='M{f1(x - R)},{f1(y)} A{f1(R)},{f1(R)} 0 0 1 {f1(x + R)},{f1(y)} L{f1(x + R)},{f1(y + R * .3)} L{f1(x - R)},{f1(y + R * .3)}Z'/></clipPath>")
    o.append(f"<g clip-path='url(#{clip})'><circle cx='{f1(x)}' cy='{f1(y)}' r='{f1(R)}' fill='#06122e'/>" + c.glow(x, y - R * .35, R * 1.0, "#bfe8ff", .95, R * 1.25) + "</g>")
    ti = math.radians(tilt)

    def pt(lat, lon):
        a, b = math.radians(lat), math.radians(lon)
        X, Y, Z = math.cos(a) * math.sin(b), math.sin(a), math.cos(a) * math.cos(b)
        return X, Y * math.cos(ti), Z               # the base line stays flat: orthographic from the side

    lats = [0, 17, 34, 51, 68, 86]
    lons = [-90, -72, -54, -36, -17, 17, 36, 54, 72, 90]
    L = (-.55, .62, .56)
    for i in range(len(lats) - 1):
        for j in range(len(lons) - 1):
            a0, a1, b0, b1 = lats[i], lats[i + 1], lons[j], lons[j + 1]
            if b0 == -17:
                continue
            q = [pt(a0, b0), pt(a0, b1), pt(a1, b1), pt(a1, b0)]
            tris = [(q[0], q[1], q[3]), (q[1], q[2], q[3])] if (i + j) % 2 else [(q[0], q[1], q[2]), (q[0], q[2], q[3])]
            for t_i, tri in enumerate(tris):
                n = [sum(p[k] for p in tri) for k in range(3)]
                m = math.sqrt(sum(v * v for v in n))
                n = [v / m for v in n]
                dif = max(0, sum(u * v for u, v in zip(n, L)))
                near = max(0, 1 - abs((b0 + b1) / 2) / 62) * (.4 + .6 * a1 / 86)      # light spilling from the slit
                k = .10 + .52 * dif ** 1.4 + .30 * near + (.05 if t_i else 0)
                col = mix(mix("#0a1538", "#5b7fd0", min(1, k * 1.25)), "#e6f6ff", max(0, min(1, (k - .42) * 1.25)))
                pts = [(x + p[0] * R, y - p[1] * R) for p in tri]
                o.append(f"<path d='{path(pts, 1)}' fill='{col}' stroke='{mix(col, '#dff4ff', .22)}' stroke-width='.5'/>")
    # shutter edges: two bright rails along the slit
    for sgn in (-1, 1):
        pts = [(x + pt(a, sgn * 17)[0] * R, y - pt(a, sgn * 17)[1] * R) for a in range(0, 87, 8)]
        o.append(f"<path d='{path(pts)}' fill='none' stroke='#f1fbff' stroke-width='{f1(R * .03)}'/>")
    o.append(f"<path d='M{f1(x - R)},{f1(y)} A{f1(R)},{f1(R)} 0 0 1 {f1(x)},{f1(y - R)}' fill='none' stroke='#cfeaff' stroke-opacity='.65' stroke-width='1.2'/>")
    return "".join(o)


def crystal(c, x, y, s, tall=1.45):
    """The house crystal (asrp-core, AION), with gradients on every facet."""
    t, b, l, r = (x, y - s * tall), (x, y + s * tall * .95), (x - s * .66, y), (x + s * .66, y)
    f = (x - s * .12, y + s * .2)
    g = lambda a, z, c1, c2: c.lin(*a, *z, [(0, c1, 1), (1, c2, 1)])
    return (f"<path d='{path((t, l, f), 1)}' fill='{g(t, l, '#ffffff', '#c9edff')}'/><path d='{path((t, f, r), 1)}' fill='{g(t, r, '#d9f3ff', '#6cc4f5')}'/>"
            f"<path d='{path((b, l, f), 1)}' fill='{g(l, b, '#7ccbf5', '#2b6cb0')}'/><path d='{path((b, f, r), 1)}' fill='{g(r, b, '#4a9fdc', '#1b3f7d')}'/>"
            f"<path d='{path((t, f, b))} M{f1(l[0])},{f1(l[1])} L{f1(f[0])},{f1(f[1])} L{f1(r[0])},{f1(r[1])}' fill='none' stroke='#fff' stroke-opacity='.7' stroke-width='.8'/>")


def ridge(w, base, amp, seed, step, x0=-10):
    r, pts, x = _rng(seed), [], x0
    while x < w + step:
        pts.append((x, base - amp * next(r)))
        x += step * (.6 + .8 * next(r))
    return pts


def pine(x, y, h, seed=1):
    """Silhouette of a spruce: uneven tiers."""
    r = _rng(seed)
    n, L, R = 6, [], []
    for i in range(n):
        yy = y - h + h * .9 * (i + 1) / n
        ww = h * .2 * (i + 1) / n * (.85 + .3 * next(r))
        L += [(x - ww, yy), (x - ww * .45, yy - h * .03)]
        R += [(x + ww * (.9 + .2 * next(r)), yy), (x + ww * .45, yy - h * .03)]
    return path([(x, y - h)] + L[:-1] + [(x - 1.2, y - h * .1), (x - 1.2, y), (x + 1.2, y), (x + 1.2, y - h * .1)] + R[:-1][::-1], 1)


def house(c, X, Y, R, top):
    """Drum, gallery, door, windows, a low wing; then the faceted dome of build_cover."""
    dw, dh = R * 1.06, R * .42
    c.add(c.glow(X, top, R * 1.7, "#ffb84d", .20, R * .3), dome(c, X, Y - R * .03, R))
    # light rising from the crystal to the opening: the beam starts inside
    c.add(f"<path d='M{f1(X - R * .1)},{f1(Y - R * .5)} L{f1(X - R * .15)},{f1(Y - R * .93)} Q{f1(X)},{f1(Y - R * 1.04)} {f1(X + R * .15)},{f1(Y - R * .93)} L{f1(X + R * .1)},{f1(Y - R * .5)}Z' fill='{c.lin(0, Y - R, 0, Y - R * .5, [(0, "#ffffff", .85), (1, "#ffffff", .25)])}'/>")
    # low wing on the right
    wx, ww, wh = X + R * .9, R * .82, R * .25
    c.add(f"<path d='M{f1(wx)},{f1(top)} v{f1(-wh)} h{f1(ww)} v{f1(wh)}Z' fill='{c.lin(wx, 0, wx + ww, 0, [(0, '#1f3a72', 1), (1, '#0d1c43', 1)])}'/>",
          f"<path d='M{f1(wx)},{f1(top - wh)} h{f1(ww + R * .04)}' stroke='#9cc8f0' stroke-opacity='.8' stroke-width='1.4'/>",
          "".join(f"<rect x='{f1(wx + R * (.28 + .17 * i))}' y='{f1(top - wh * .68)}' width='{f1(R * .09)}' height='{f1(wh * .36)}' fill='#ffd48a' opacity='{(1, .55, .9)[i]}'/>" for i in range(3)))
    c.add(f"<rect x='{f1(X - dw)}' y='{f1(Y)}' width='{f1(2 * dw)}' height='{f1(dh)}' fill='{c.lin(X - dw, 0, X + dw, 0, [(0, '#4e77bd', 1), (.28, '#26437f', 1), (.75, '#101f49', 1), (1, '#0a1430', 1)])}'/>",
          "".join(f"<path d='M{f1(X + dw * math.sin(math.radians(a)))},{f1(Y)} v{f1(dh)}' stroke='#8fc0f0' stroke-opacity='.32' stroke-width='.8'/>" for a in range(-75, 90, 15)))
    for a in (-52, -32, 32, 52):
        q = X + dw * math.sin(math.radians(a))
        w = R * .12 * math.cos(math.radians(a)) * 1.3
        c.add(c.glow(q, Y + R * .24, R * .24, "#ffb84d", .5), f"<rect x='{f1(q - w / 2)}' y='{f1(Y + R * .14)}' width='{f1(w)}' height='{f1(R * .17)}' rx='1' fill='#ffdc9c'/>")
    c.add(c.glow(X, top, R * .6, "#ffb84d", .55, R * .26),
          f"<path d='M{f1(X - R * .12)},{f1(top)} v{f1(-R * .2)} a{f1(R * .12)},{f1(R * .12)} 0 0 1 {f1(R * .24)},0 v{f1(R * .2)}Z' fill='#ffe3b0'/><path d='M{f1(X)},{f1(top)} v{f1(-R * .31)}' stroke='#7a4a12' stroke-opacity='.6' stroke-width='1'/>")
    # gallery with a railing
    gy = Y - R * .03
    c.add(f"<rect x='{f1(X - R * 1.14)}' y='{f1(Y - R * .04)}' width='{f1(R * 2.28)}' height='{f1(R * .085)}' rx='1.5' fill='{c.lin(X - R, 0, X + R, 0, [(0, '#6f9bd6', 1), (.3, '#dff1ff', 1), (.62, '#6b93d0', 1), (1, '#223d77', 1)])}'/>",
          f"<path d='" + "".join(f"M{f1(X + R * 1.12 * math.sin(math.radians(a)))},{f1(Y - R * .04)} v{f1(-R * .085)}" for a in range(-84, 90, 12)) +
          f" M{f1(X - R * 1.12)},{f1(Y - R * .125)} H{f1(X + R * 1.12)}' stroke='#d3eaff' stroke-opacity='.6' stroke-width='.8' fill='none'/>")
    # the dome is the brightest body in the picture: light from the upper left lies on the panels
    c.add(c.glow(X - R * .42, gy - R * .5, R * .62, '#e4f4ff', .42, R * .5), c.glow(X + R * .45, gy - R * .5, R * .5, '#a9d4ff', .22, R * .5))
    # cold rim light on the left edge, so that the dome stands off the sky
    c.add(f"<path d='M{f1(X - R)},{f1(gy)} A{f1(R)},{f1(R)} 0 0 1 {f1(X)},{f1(gy - R)}' fill='none' stroke='#eaf7ff' stroke-width='1.8' stroke-opacity='.9'/>",
          f"<path d='M{f1(X)},{f1(gy - R)} A{f1(R)},{f1(R)} 0 0 1 {f1(X + R)},{f1(gy)}' fill='none' stroke='#8dbdf2' stroke-width='1' stroke-opacity='.6'/>")


def label(c, k, x, y, st, size, far):
    """The name of a project over a short line whose form and colour are its stage; tests/test_hub.py reads this group."""
    name = PROJECTS[k][0]
    tw = approx_w(name, size, bold=True) * .94
    w, ly, col = min(tw, max(34, tw * .62)) / 2, y + 8, STAGE[st]
    line = lambda yy, sw: f"<path d='M{f1(x - w)},{f1(yy)} H{f1(x + w)}' fill='none' {stroke(st, col, sw)}/>"
    under = line(ly - 1.8, 1.5) + line(ly + 1.8, 1.5) if st == "built" else line(ly, 2.1)
    return f"<g data-project='{k}' data-stage='{st}'>{c.text(x, y, name, size, ('#ffffff', '#e4ecfb', '#c9d6ec')[far - 1], 600, 'middle')}{under}</g>"


def constellation(c, k, x, y, h, far, m):
    """One of ASRP's icons as a constellation: halo and lit body in the colour of its stage, white lines, stars on its corners."""
    st, ic, dp = c.stage[k], ICONS[k], DEPTH[far]
    col, (hi, lo) = STAGE[st], TINT[st]
    x0, y0, x1, y1 = ic["box"]
    s = h / (y1 - y0) / 10
    px, w = 1 / s, h * (x1 - x0) / (y1 - y0)
    ink = c.lin(0, y0 * 10, 0, y1 * 10, [(0, hi, 1), (1, mix(hi, lo, .8), 1)])
    body = c.lin(0, y0 * 10, 0, y1 * 10, [(0, lo, .78), (1, col, .34)])
    o, uses = [], []
    if k == "gfs":                                          # light behind the face of the sun
        o.append(f"<circle cx='320' cy='320' r='205' fill='{c.rad([(0, '#efe6ff', .75), (.55, '#a78bfa', .5), (1, '#7c5cf0', .22)])}'/>")
    if k == "daat":
        o.append(f"<path d='{ic['layers'][0]['d']}' fill='#a78bfa' fill-opacity='.2'/>")
    if k == "uap":
        o.append(f"<circle cx='313' cy='320' r='300' fill='#34d399' fill-opacity='.2'/>")
    for i, l in enumerate(ic["layers"]):
        rule = f" fill-rule='{l['rule']}'" if l.get("rule") else ""
        pid = ""
        if k != "gfs" and (l["kind"] == "fill" or (l["kind"] == "line" and l["w"] >= .5)):
            uses.append(f"<use xlink:href='#{k}{i}'/>")
            pid = f" id='{k}{i}'"
        if l["kind"] == "line":
            at = f"fill='none' stroke='{ink}' stroke-width='{f1(max(l['w'] * 10, (1.05 if l['w'] >= .5 else .45) * px))}'"
        elif l["kind"] == "knock":
            at = f"fill='{'#120f35' if k == 'daat' else '#06182c'}'"
        elif i < SOLID.get(k, 0):
            at = f"fill='{body}' stroke='{ink}' stroke-width='{f1(1.1 * px)}' stroke-linejoin='round'"
        else:
            at = f"fill='{ink}' stroke='{ink}' stroke-width='{f1((1.3 if k == 'art' else .35) * px)}'"
        o.append(f"<g {at}><path{pid} d='{l['d']}'{rule}/></g>")
    a = {"on": 1, "built": 1.1, "dev": 1, "plan": .7}[st] * dp["glow"]
    halo = f"<g fill='none' stroke='{col}' stroke-opacity='{.26 * a:.2f}' stroke-width='{f1(5 * px)}' stroke-linejoin='round'>{''.join(uses)}</g>" if uses else ""
    tr = f"translate({f1(x - (x0 + x1) * 5 * s)} {f1(y - (y0 + y1) * 5 * s)}) scale({s:.4f})"
    dark = c.rad([(0, "#070d28", .42), (.55, "#070d28", .24), (1, "#070d28", 0)])
    out = [f"<ellipse cx='{f1(x)}' cy='{f1(y)}' rx='{f1(w * .5 + 30)}' ry='{f1(h * .5 + 26)}' fill='{dark}'/>",
           c.glow(x, y, w * .5 + 44 * dp["glow"], col, round(.6 * a, 2), h * .5 + 40 * dp["glow"]),
           c.glow(x, y, w * .5 + 62, mix(col, "#ffffff", .25), .8, h * .5 + 54, cls=f"f-{k}").replace("<ellipse", "<ellipse opacity='.1'"),
           f"<g class='i-{k}' opacity='{dp['op']}' data-icon='{k}'><g transform='{tr}'>{halo}{''.join(o)}</g>"]
    r = _rng(len(k) * 131 + ord(k[1]))
    pts = []
    for vx, vy in ic["stars"][:STARS[k]]:
        sx, sy, q = x + (vx - (x0 + x1) / 2) * s * 10, y + (vy - (y0 + y1) / 2) * s * 10, next(r)
        if k == "daat":
            pts.append(star(sx, sy, 1.05, "#ffffff", 3 if q > .6 else 0))
        elif st == "plan":
            pts.append(star(sx, sy, .9 + .5 * q, "#ffffff", 3 if q > .6 else 0, .85))
        else:
            z = (1.15, .95, .8)[far - 1]
            pts.append((c.glow(sx, sy, 7.5 * z, mix(col, "#ffffff", .65), .7) if q > .45 else "") + star(sx, sy, (1.05 + .75 * q) * z, "#ffffff", (3.6 + 5 * q) * z))
    n = ord(k[0]) % 3
    out.append(f"<g>{''.join(pts[::2])}</g><g class='tw{n}'>{''.join(pts[1::2])}</g></g>")
    fs = m["fs"] * dp["fs"]
    out.append(label(c, k, x, y + h * .5 + fs * 1.22, st, round(fs, 1), far))
    return "".join(out)


def passes(a, A, rest):
    """Moments (percent) at which the beam points at angle a: rest to A (0-35), A to -A (35-78), -A to rest (78-100)."""
    u = lambda v: math.acos(1 - 2 * min(1, max(0, v))) / math.pi
    t = [35 + 43 * u((A - a) / (2 * A))]
    if a > rest:
        t.append(35 * u((a - rest) / (A - rest)))
    else:
        t.append(78 + 22 * u((a + A) / (rest + A)))
    return sorted(t)


def flare(ts, lo, hi, start):
    """Keyframes: quick rise as the beam arrives, slow settling after it. The first frame stands at 'start'."""
    def lev(t):
        v = max(0, 1 - t / 7) * start + max(0, 1 - (100 - t) / 5) * start
        for q in ts:
            d = t - q
            v = max(v, 1 + d / 3.5 if -3.5 < d <= 0 else (1 - d / 15) ** 1.6 if 0 < d < 15 else 0)
        return lo + (hi - lo) * min(1, v)
    pts = {0, 7, 95, 100}
    for q in ts:
        pts |= {round(min(100, max(0, q + d)), 1) for d in (-3.5, 0, 6, 15)}
    return "".join(f"{f1(t)}%{{opacity:{lev(t):.2f}}}" for t in sorted(pts))


def sky(c, m):
    X, Y, R, hz, W = m["x"], m["y"], m["R"], m["horizon"], c.w
    r = _rng(5)
    c.add(c.glow(W * .06, 30, W * .34, "#6d3fd6", .42, 260), c.glow(m["violet"][0], m["violet"][1], 240, "#8a3fc9", .26, 170))
    c.add(f"<rect width='{W}' height='{hz + 4}' fill='{c.lin(0, hz * .36, 0, hz, [(0, '#1d4ed8', 0), (.5, '#1d74b8', .22), (.8, '#22a6c4', .36), (1, '#5eead4', .44)])}'/>")
    # milky way: a soft body, a brighter spine, a dark rift, and dust that thickens towards the spine
    (ax, ay), (bx, by), (cx, cy) = m["mw3"]
    at = lambda f: ((1 - f) ** 2 * ax + 2 * f * (1 - f) * bx + f * f * cx, (1 - f) ** 2 * ay + 2 * f * (1 - f) * by + f * f * cy)
    for i in range(11):
        x, y = at(i / 10)
        c.add(c.glow(x + 30 * (next(r) - .5), y + 22 * (next(r) - .5), 104 + 40 * next(r), ("#8f6df2", "#4f9df0", "#c07cf0", "#53c3dc")[i % 4], .27, 62 + 20 * next(r)))
    for i in range(16):
        x, y = at((i + .5) / 16)
        c.add(c.glow(x + 12 * (next(r) - .5), y - 6 + 12 * (next(r) - .5), 40 + 22 * next(r), ("#e6dcff", "#cfe9ff")[i % 2], .19, 20 + 9 * next(r)))
    for i in range(12):
        x, y = at((i + .8) / 13)
        c.add(c.glow(x + 8 * (next(r) - .5), y + 12 + 14 * (next(r) - .5), 34 + 16 * next(r), "#0a0a2c", .42, 8 + 6 * next(r)))
    dust, bright = [], []
    while len(dust) < m["dust"]:
        x, y = at(next(r))
        x, y, q = x + 12 * (next(r) - .5), y + (next(r) + next(r) + next(r) - 1.5) * 74, next(r)
        if 4 < y < hz - 40 and 0 < x < W and math.hypot(x - X, y - Y) > R * 1.4 and not any(abs(x - p[0]) < 62 and 0 < y - p[1] - p[2] / 2 < 40 for p in m["pos"].values()):   # no dust on names and stage lines
            dust.append((int(q * q * 2.99), f"M{x:.0f} {y:.0f}h0"))
    for i in range(m["far"]):
        bright.append(star(16 + (W - 32) * next(r), 12 + hz * .62 * next(r), .8 + .6 * next(r), ("#dbeafe", "#fde9c8", "#ddd6fe")[i % 3], 3 + 4 * next(r), .75))
    specks = "".join("<path stroke-width='%s' d='%s'/>" % (sw, "".join(p for q, p in dust if q == j)) for j, sw in enumerate((.8, 1.3, 2)))
    c.add(f"<g stroke='#e6eeff' stroke-linecap='round' opacity='.7'>{specks}</g><g>{''.join(bright[::2])}</g><g class='tw1'>{''.join(bright[1::2])}</g>")
    c.add(c.glow(X, Y, R * 3.6, "#4fc3ea", .36, R * 2.5))


def scene(c, m):
    """Sky, light, constellations, ranges, lake, hill with the observatory, near shore."""
    X, Y, R, hz, W = m["x"], m["y"], m["R"], m["horizon"], c.w
    ox, oy, top = X, Y - R * .5, Y + R * .42
    lb = m.get("lake_b", c.h)
    c.add("<defs><path id='fl' d='M0-10L.7-.7 10 0 .7.7 0 10-.7.7-10 0-.7-.7Z'/></defs>")
    sky(c, m)
    rad, hw, rest, A = m["rad"], m["beam"], m["rest"], m["spread"]

    def wedge(w0, w1, stops, turn=0, far=rad, op=1):
        g = c._def(("bm", far, stops), lambda g: f"<radialGradient id='{g}' gradientUnits='userSpaceOnUse' cx='{f1(ox)}' cy='{f1(oy)}' r='{f1(far)}'>" +
                   "".join(f"<stop offset='{o}' stop-color='{q}' stop-opacity='{a}'/>" for o, q, a in stops) + "</radialGradient>")
        t = math.radians(w1)
        tr = f" transform='rotate({f1(turn)} {f1(ox)} {f1(oy)})'" if turn else ""
        fade = f" fill-opacity='{op}'" if op != 1 else ""
        return (f"<path{tr} d='M{f1(ox - w0)},{f1(oy)} L{f1(ox - far * math.sin(t))},{f1(oy - far * math.cos(t))} "
                f"A{f1(far)},{f1(far)} 0 0 1 {f1(ox + far * math.sin(t))},{f1(oy - far * math.cos(t))} L{f1(ox + w0)},{f1(oy)}Z' fill='url(#{g})'{fade}/>")
    # ---- the fan: one ray goes to each constellation, in light that takes its colour on the way
    ang = {k: math.degrees(math.atan2(p[0] - ox, oy - p[1])) for k, p in m["pos"].items()}
    c.add("<g class='br'>" + "".join(wedge(R * .1, w, ((0, "#bfe9ff", .06), (.4, "#8fd0ff", .024), (1, "#8fd0ff", 0)), 0, rad * .92) for w in (84, 74, 64, 54, 44)) + "</g>")
    for n, (k, p) in enumerate(m["pos"].items()):
        col, d, far = STAGE[c.stage[k]], math.hypot(p[0] - ox, p[1] - oy), p[3]
        w = math.degrees(math.atan2(p[2] * (.5 if k in ("art", "daat") else .62), d))
        z = (1, .78, .55)[far - 1]
        st = lambda a: ((.1, "#e2f6ff", round(a * z, 3)), (.55, mix("#cfeaff", col, .45), round(a * .5 * z, 3)), (1, col, 0))
        c.add(f"<g class='tw{n % 3}'>" + "".join(wedge(R * .05, w * q, st(.17), ang[k], round(d + 30)) for q in (1, .62, .3)) + "</g>")
    # ---- the main beam
    c.css.append(f".sw{{transform-box:view-box;transform-origin:{f1(ox)}px {f1(oy)}px;animation:sw {SWEEP}s infinite}}"
                 f"@keyframes sw{{0%,100%{{transform:rotate({rest}deg);animation-timing-function:cubic-bezier(.45,.05,.55,.95)}}"
                 f"35%{{transform:rotate({A}deg);animation-timing-function:cubic-bezier(.45,.05,.55,.95)}}78%{{transform:rotate({-A}deg);animation-timing-function:cubic-bezier(.45,.05,.55,.95)}}}}")
    c.add(f"<g class='sw' transform='rotate({rest} {f1(ox)} {f1(oy)})'>" +
          "".join(wedge(R * .16 * k, hw * k, ((.05, "#f2fbff", 1), (.35, "#d3eeff", .68), (.75, "#aedbff", .3), (1, "#a5b4fc", 0)), op=a)
                  for k, a in [(1, .26)] + [(round(1 - .075 * i, 3), round(.09 + .01 * i, 3)) for i in range(1, 12)]) + "</g>")

    # ---- constellations, far ones first
    c.css.append("".join(f".tw{i}{{animation:tw {5 + 1.7 * i:.1f}s ease-in-out {-1.9 * i:.1f}s infinite}}" for i in range(3)) + "@keyframes tw{0%,100%{opacity:1}50%{opacity:.5}}")
    if m.get("bond"):
        c.add(f"<path d='{m['bond']}' fill='none' stroke='#ddd6fe' stroke-opacity='.8' stroke-width='1.5' stroke-linecap='round'/>")
    for k, (x, y, h, far) in sorted(m["pos"].items(), key=lambda q: -q[1][3]):
        c.add(constellation(c, k, x, y, h, far, m))
        ts, op = passes(ang[k], A, rest), DEPTH[far]["op"]
        c.css.append(f".i-{k}{{animation:i{k} {SWEEP}s linear infinite}}@keyframes i{k}{{{flare(ts, op * .8, 1, (op - op * .8) / (1 - op * .8))}}}"
                     f".f-{k}{{animation:f{k} {SWEEP}s linear infinite}}@keyframes f{k}{{{flare(ts, 0, .95, .1)}}}")

    # ---- ranges with mist between them
    c.add(c.glow(X, hz, W * .34, "#7dd3fc", .3, 58))
    c.css.append(".ms{animation:ms 24s ease-in-out infinite alternate}@keyframes ms{from{transform:translateX(-14px)}to{transform:translateX(14px)}}")
    r = _rng(19)
    for n, (amp, sd, step, ct, cb) in enumerate(((m["amps"][0], 3, 58, "#4a5fae", "#23518c"), (m["amps"][1], 8, 42, "#263f80", "#15336a"))):
        pts = ridge(W, hz - 3, amp, sd, step)
        c.add(f"<path d='M-10,{hz + 2} L{P(pts).replace(' ', ' L')} L{W + 20},{hz + 2}Z' fill='{c.lin(0, hz - amp, 0, hz, [(0, ct, 1), (1, cb, 1)])}'/>")
        c.add(("<g class='ms'>" if n else "<g>") + "".join(c.glow(W * (i + .3 + .5 * next(r)) / 6, hz - 7 - 7 * next(r), W * .13, "#b6ecf5", .34, 10 + 5 * next(r)) for i in range(6)) + "</g>")
    c.add(f"<rect y='{hz}' width='{W}' height='{f1(c.h - hz)}' fill='{c.lin(0, hz, 0, lb, [(0, '#2f7f9f', 1), (.16, '#1d4f86', 1), (.5, '#152a63', 1), (1, '#070b26', 1)])}'/>")

    # ---- the lake: the beam, the dome and every constellation lie on the water in their own light
    q_ = _rng(77)
    glint = {0: [], 1: []}
    for n, (k, (x, y, h, far)) in enumerate(m["pos"].items()):
        col, z = mix(STAGE[c.stage[k]], "#ffffff", .15), (1, .7, .45)[far - 1] * (.6 if c.stage[k] == "plan" else 1)
        c.add(c.glow(x, hz + 20, 20 + h * .5, col, round(.42 * z, 2), (lb - hz) * .62))
        fade = c.lin(0, hz, 0, lb, [(0, col, round(.95 * z, 2)), (1, col, round(.25 * z, 2))])
        rows = ["", ""]
        for i in range((9, 6, 5)[far - 1]):
            yy, ww = hz + 6 + i * (lb - hz - 16) / 9.5 + 3 * next(q_), (10 + h * .55 * next(q_)) * (1 + i * .05)
            rows[i % 2] += f"M{f1(x + 10 * (next(q_) - .5) - ww / 2)},{f1(yy)} h{f1(ww)}"
        for i in (0, 1):
            glint[i].append(f"<path d='{rows[i]}' stroke='{fade}' stroke-width='{1.2 + .3 * i}'/>")
    c.add(c.glow(X, hz + 4, R * 2.5, "#b9ecff", .58, (lb - hz) * .98, cls="br"))
    bx = X - (lb - hz) * .3 * (1 if rest < 0 else -1)
    wl = c.lin(0, hz, 0, lb, [(0, '#eaf8ff', .17), (1, '#eaf8ff', 0)])
    c.add("".join(f"<path d='M{f1(X - R * .3 * w)},{hz} L{f1(bx - R * .75 * w)},{f1(lb)} H{f1(bx + R * .75 * w)} L{f1(X + R * .3 * w)},{hz}Z' fill='{wl}'/>" for w in (1.1, .85, .6, .35)))
    n = m["ripples"]
    for i in range(n):
        f = i / (n - 1)
        yy, ww = hz + 8 + (m["rip_b"] - hz - 8) * f ** 1.15, R * (.2 + .8 * next(q_)) * (1 + f * .3)
        xx = X + (bx - X) * f + (next(q_) - .5) * R * .6
        glint[i % 2].append(f"<path d='M{f1(xx - ww / 2)},{f1(yy)} h{f1(ww)}' stroke='#e9f8ff' stroke-width='{f1(1 + i * .07)}' opacity='{.9 - .55 * f:.2f}'/>")
    for i in range(8):                                       # the lamps of the house
        glint[i % 2].append(f"<path d='M{f1(X + (-.75, .75, -.45, .5, 0, 1.35, -.6, .65)[i] * R - 6)},{f1(hz + 12 + i * 3.4)} h{f1(9 + 6 * next(q_))}' stroke='#ffc56b' stroke-width='1.4' opacity='.75'/>")
    c.css.append(".rp{animation:rp 6s ease-in-out infinite}.rq{animation:rp 6s ease-in-out -3s infinite}@keyframes rp{0%,100%{transform:translateX(-3px)}50%{transform:translateX(3px)}}")
    c.add(f"<g stroke-linecap='round'><g class='rp'>{''.join(glint[0])}</g><g class='rq'>{''.join(glint[1])}</g></g><path d='M0,{hz} H{W}' stroke='#c8f5f5' stroke-opacity='.5'/>")

    # ---- the hill, the house, the light
    hl, hr = m["hill"]
    c.add(f"<path d='M{f1(X - hl)},{hz + 6} C{f1(X - hl * .7)},{hz - 2} {f1(X - R * 2.2)},{f1(top + 5)} {f1(X - R * 1.5)},{f1(top)} L{f1(X + R * 1.45)},{f1(top)} "
          f"C{f1(X + R * 2.1)},{f1(top + 3)} {f1(X + hr * .7)},{hz - 3} {f1(X + hr)},{hz + 6} C{f1(X + hr * .5)},{hz + 11} {f1(X - hl * .5)},{hz + 11} {f1(X - hl)},{hz + 6}Z' "
          f"fill='{c.lin(0, top, 0, hz + 8, [(0, '#1b3a6c', 1), (.4, '#0b1a3c', 1), (1, '#050b20', 1)])}'/>",
          f"<path d='M{f1(X - R * 2.2)},{f1(top + 7)} C{f1(X - R * 1.9)},{f1(top + 2)} {f1(X - R * 1.7)},{f1(top)} {f1(X - R * 1.5)},{f1(top)} H{f1(X + R * 1.45)} "
          f"C{f1(X + R * 1.65)},{f1(top)} {f1(X + R * 1.85)},{f1(top + 1)} {f1(X + R * 2.1)},{f1(top + 6)}' fill='none' stroke='#c3ecff' stroke-opacity='.75' stroke-width='1.2'/>")
    c.add("<path d='" + "".join(pine(X + a * R, top + b * R, h * R, i + 3) for i, (a, b, h) in enumerate(m["trees"])) + "' fill='#050d24'/>")
    house(c, X, Y, R, top)
    c.add(c.glow(ox, oy, R * 1.7, "#bfe8ff", .62, cls="br"), crystal(c, ox, oy + R * .06, R * .28), spark(ox, oy - R * .1, R * .04, R * .72))
    # ---- somebody looks up: head thrown back, light on the face
    p, qx = R * .34, X + m["man"] * R
    pt = lambda a, b: f"{f1(qx + a * p)},{f1(top - b * p)}"
    c.add(c.glow(qx, top - p * .5, p * .9, "#9adfff", .4),
          f"<g fill='#050a1e' stroke='#c3ecff' stroke-opacity='.8' stroke-width='.6'><path d='M{pt(-.14, 0)} L{pt(-.12, .4)} L{pt(-.17, .7)} Q{pt(-.1, .84)} {pt(.02, .82)} Q{pt(.13, .8)} {pt(.13, .66)} L{pt(.1, .4)} L{pt(.14, 0)} L{pt(.03, 0)} L{pt(0, .32)} L{pt(-.04, 0)}Z'/>"
          f"<path d='M{pt(-.12, .84)} Q{pt(-.24, 1)} {pt(-.1, 1.09)} Q{pt(.02, 1.14)} {pt(.06, 1.06)} L{pt(.12, 1.03)} L{pt(.09, .98)} L{pt(.1, .92)} L{pt(.02, .82)}Z'/></g>")
    c.add(f"<path d='{m['shore']}' fill='#040919'/><path d='{''.join(pine(a, b, h, i + 11) for i, (a, b, h) in enumerate(m['near']))}' fill='#040919'/>")


def clash(m, W):
    """Icons, names, the resting beam and the dome must not touch."""
    box, bad = {}, []
    for k, (x, y, h, far) in m["pos"].items():
        b, fs = ICONS[k]["box"], m["fs"] * DEPTH[far]["fs"]
        w, tw = h * (b[2] - b[0]) / (b[3] - b[1]), approx_w(PROJECTS[k][0], fs, bold=True) * 1.06
        box[k] = [(x - w / 2, y - h / 2, x + w / 2, y + h / 2), (x - tw / 2, y + h / 2 + fs * .4, x + tw / 2, y + h / 2 + fs * 1.22 + 11)]
        ox, oy = m["x"], m["y"] - m["R"] * .5
        for bx in box[k]:
            if bx[0] < 8 or bx[1] < 8 or bx[2] > W - 8:
                bad.append(f"{k} at the edge {[round(v) for v in bx]}")
            for px in (bx[0], bx[2]):
                for py in (bx[1], bx[3]):
                    if abs(math.degrees(math.atan2(px - ox, oy - py)) - m["rest"]) < m["beam"]:
                        bad.append(f"{k} in the beam")
                    if math.hypot(px - ox, py - m["y"]) < m["R"] * 1.15:
                        bad.append(f"{k} at the dome")
    ks = list(box)
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            if any(p[0] < q[2] + 6 and q[0] < p[2] + 6 and p[1] < q[3] + 6 and q[1] < p[3] + 6 for p in box[a] for q in box[b]):
                bad.append(f"{a} x {b}")
    return sorted(set(bad))


def draw(lang, phone, stage):
    m = PHONE if phone else DESKTOP
    touching = clash(m, 480 if phone else 612)
    if touching:
        sys.exit("build_header: " + ", ".join(touching))
    height = math.ceil(panel_mobile(Canvas(480, 1400, lang, stage), m["panel"])) + 16 if phone else 560
    c = Canvas(480 if phone else 1200, height, lang, stage)
    scene(c, m)
    if phone:
        panel_mobile(c, m["panel"])
    else:
        panel(c)
    names = {st: ", ".join(PROJECTS[k][0] for k in m["pos"] if stage[k] == st) or T[lang]["none"] for st in STAGE}
    title, desc = META[lang]
    return tight(c.finish((title, desc.format(**names))))


# ---------------------------------------------------------------- main
def static_header(svg):
    """Keep the complete still frame while removing CSS animation from the main header."""
    def clean_style(match):
        style = re.sub(r"@keyframes\s+[\w-]+\s*\{(?:[^{}]|\{[^{}]*\})*\}", "", match.group())
        return re.sub(r"animation(?:-[\w-]+)?\s*:[^;{}]+;?", "", style)
    svg = re.sub(r"<style>.*?</style>", clean_style, svg, flags=re.S)
    return re.sub(r"animation(?:-[\w-]+)?\s*:[^;\"\']+;?", "", svg)


def outputs(hub=None):
    """{file name: (SVG, zoom of its PNG twin)}"""
    stage = stages(hub)
    return {f"hero-banner{'-mobile' if phone else ''}.{lang}.svg": (static_header(draw(lang, phone, stage)), ZOOM[phone])
            for lang in ("en", "ru") for phone in (False, True)}


def main(argv):
    files = outputs()
    if "--check" in argv:
        bad = []
        for name, (svg, _) in sorted(files.items()):
            p = os.path.join(OUT, name)
            if not os.path.exists(p) or open(p, encoding="utf-8").read() != svg:
                bad.append(name)
            if not os.path.exists(p[:-4] + ".png"):
                bad.append(name[:-4] + ".png (missing)")
        if bad:
            print("build_header --check: out of date: " + ", ".join(bad))
            return 1
        print("build_header --check: OK (4 SVG + 4 PNG)")
        return 0
    os.makedirs(OUT, exist_ok=True)
    rsvg = shutil.which("rsvg-convert")
    for name, (svg, zoom) in sorted(files.items()):
        p = os.path.join(OUT, name)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
        if "--no-png" not in argv:
            if not rsvg:
                sys.exit("build_header: rsvg-convert not found (use --no-png)")
            subprocess.run([rsvg, "-z", str(zoom), "-o", p[:-4] + ".png", p], check=True)
        print("wrote", os.path.relpath(p, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
