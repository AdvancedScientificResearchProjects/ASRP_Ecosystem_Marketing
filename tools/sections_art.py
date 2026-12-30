#!/usr/bin/env python3
"""Drawing kit of the section pages: house colours, whale, people, scenes, line icons. Used by build_sections.py."""
import json, math, pathlib, random, re, subprocess
from PIL import ImageFont
HV = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 140)
ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = ROOT if (ROOT / "docs/data/project_icons.json").exists() else ROOT.parents[1] / "marketing-clean-pr"
OUT = ROOT / "docs/assets/sections"
IC = json.loads((REPO / "docs/data/project_icons.json").read_text(encoding="utf-8"))["icons"]
F = "font-family=\"'Helvetica Neue', Helvetica, Arial, sans-serif\""
LANG = ["ru"]
L = lambda ru, en: ru if LANG[0] == "ru" else en
V, SUB = "#818cf8", "#a5b4ce"
ST = {"works": ("#34d399", "работает", ""), "built": ("#38bdf8", "построено", ""), "dev": ("#818cf8", "в разработке", "6 4"), "plan": ("#94a3b8", "в планах", "1.5 4")}
STEN = {"works": "running", "built": "built", "dev": "in development", "plan": "planned"}

def T(x, y, s, size=16, col="#fff", w=400, a="start"):
    return f"<text x='{x}' y='{y}' {F} font-size='{size}' font-weight='{w}' fill='{col}' text-anchor='{a}'>{s}</text>"

def glyph(n, x, y, h, col, bg="#0b1220"):
    x0, y0, x1, y1 = IC[n]["box"]; s = h / (y1 - y0)
    t = re.sub(r'stroke-width="([\d.]+)"', lambda m: 'stroke-width="%.3g"' % max(float(m.group(1)), 1.3 / s), IC[n]["svg"]).replace("{C}", col).replace("{BG}", bg)
    return f"<g fill='none' transform='translate({x - (x0+x1)/2*s:.1f} {y - (y0+y1)/2*s:.1f}) scale({s:.4f})'>{t}</g>", (x1 - x0) * s

def pill(x, y, st, text=None, k=1):
    c, t, d = ST[st]; t = text or (t if LANG[0]=='ru' else STEN[st]); w = (HV.getlength(t) / 10 * 1.05 + 38) * k
    return (f"<rect x='{x}' y='{y}' width='{w:.0f}' height='{26*k}' rx='{13*k}' fill='{c}' fill-opacity='.12' stroke='{c}' stroke-width='{1.5*k}' stroke-dasharray='{d}' stroke-linecap='round'/>"
            f"<circle cx='{x+14*k}' cy='{y+13*k}' r='{4*k}' fill='{c if st in ('works','built') else 'none'}' stroke='{c}' stroke-width='{1.5*k}'/>" + T(x + 24*k, y + 17.8*k, t, 14*k, c, 500)), w

def whale(x, y, s, flip=False):
    """The dream itself: the same whale goes through every picture. Box 226 x 106."""
    f = f"translate({x + (226*s if flip else 0):.1f} {y}) scale({-s if flip else s} {s})"
    st = "".join(f"<circle cx='{a}' cy='{b}' r='{r}' fill='#fff' opacity='.85'/>" for a, b, r in ((70, 32, 1.6), (92, 42, 1.1), (112, 34, 1.8), (134, 50, 1.2), (152, 46, 1.6), (84, 54, 1.2), (118, 58, 1.3), (60, 44, 1)))
    return (f"<g transform='{f}'><path d='M10 52C14 26 52 14 92 20C126 25 150 40 172 40C181 34 181 22 172 8C187 10 195 21 197 31C204 22 216 19 228 23C222 39 208 48 194 50C176 66 140 84 96 85C50 87 13 79 10 52Z' fill='url(#wh)'/>"
            "<path d='M11 58C36 66 74 62 112 82C60 92 16 82 11 58Z' fill='#e0f2fe' opacity='.75'/><path d='M24 66C44 72 66 72 88 82M36 74C52 77 62 78 74 84M16 60C44 68 74 66 100 80' fill='none' stroke='#4c3fa8' stroke-width='1.2' opacity='.7'/>"
            "<path d='M84 68C84 88 96 102 116 107C117 92 112 80 104 70Z' fill='#6d5bd6'/><circle cx='43' cy='51' r='3.2' fill='#0b1220'/><circle cx='42' cy='50' r='1' fill='#fff'/>" + st + "</g>")

def city(x0, x1, base, hmin, hmax, seed, col="#0a1230", win=True):
    r = random.Random(seed); x = x0; g = ""
    while x < x1:
        w = r.randint(20, 38); h = r.randint(hmin, hmax); w = min(w, x1 - x)
        g += f"<rect x='{x}' y='{base-h}' width='{w+.5}' height='{h}' fill='{col}'/>"
        if win:
            for wx in range(x + 5, x + w - 6, 8):
                for wy in range(base - h + 7, base - 6, 11):
                    if r.random() < .3: g += f"<rect x='{wx}' y='{wy}' width='3.5' height='5' fill='#fde68a' opacity='{r.uniform(.45,.95):.2f}'/>"
        x += w
    return g

def stars(w, h, n, seed):
    r = random.Random(seed)
    return "".join(f"<circle cx='{r.randint(8,w-8)}' cy='{r.randint(6,h-6)}' r='{r.uniform(.5,1.2):.1f}' fill='#fff' opacity='{r.uniform(.15,.5):.2f}'/>" for _ in range(n))

def small_png(p):
    """The PNG twin at the size at which the page shows the picture, with a palette of at most 256 colours."""
    from PIL import Image
    q = p.with_suffix(".png"); subprocess.run(["rsvg-convert", str(p), "-o", str(q)], check=True)
    if not q.exists(): return
    im = Image.open(q).convert("RGBA"); rgb = im.convert("RGB"); al = im.getchannel("A")
    o = rgb.quantize(255, dither=Image.Dither.NONE); o.putpalette((o.getpalette() + [0] * 768)[:768])
    o.paste(255, mask=al.point(lambda a: 255 if a < 128 else 0)); o.save(q, compress_level=9, transparency=255)

def save(name, w, h, title, body, rx=14, col=V, glow=(.8, .4)):
    s = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' role='img'><title>{title}</title><defs>"
         "<linearGradient id='b' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#18284a'/><stop offset='.55' stop-color='#0b1220'/><stop offset='1' stop-color='#0f1a2e'/></linearGradient>"
         f"<radialGradient id='g' cx='{glow[0]}' cy='{glow[1]}' r='.6'><stop offset='0' stop-color='{col}' stop-opacity='.32'/><stop offset='1' stop-color='{col}' stop-opacity='0'/></radialGradient>"
         "<linearGradient id='wh' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#38bdf8'/><stop offset='.5' stop-color='#818cf8'/><stop offset='1' stop-color='#c084fc'/></linearGradient>"
         f"<clipPath id='c'><rect x='1' y='1' width='{w-2}' height='{h-2}' rx='{rx}'/></clipPath></defs><g clip-path='url(#c)'><rect width='{w}' height='{h}' fill='url(#b)'/><rect width='{w}' height='{h}' fill='url(#g)'/>{body}</g>"
         f"<rect x='1' y='1' width='{w-2}' height='{h-2}' rx='{rx}' fill='none' stroke='{col}' stroke-opacity='.55' stroke-width='{1.5 if w < 800 else 3}'/></svg>\n")
    p = OUT / f"{name}.svg"; p.write_text(s, encoding="utf-8")
    small_png(p)

def moon(x, y, r): return f"<circle cx='{x}' cy='{y}' r='{r*2.2}' fill='#fde68a' opacity='.08'/><circle cx='{x}' cy='{y}' r='{r}' fill='#fef3c7'/>"
def sleeper(x, y):
    """A person sitting up in bed, seen from behind the window sill. Origin = left end of the bed."""
    return (f"<g transform='translate({x} {y})'><path d='M0 74V20q0-8 8-8h6q8 0 8 8v54z' fill='#2a3b5e'/><path d='M22 40q26-10 44 2v20H22z' fill='#e9e5ff'/>"
            "<path d='M52 62c-3-24 2-38 18-40 16 0 22 14 24 40z' fill='#f0abfc'/><circle cx='74' cy='8' r='12.5' fill='#fcd9bd'/><path d='M61 12c-4-18 8-24 18-21 8 2 10 8 8 12-8-3-14-2-17 3-1 6-3 9-9 6z' fill='#18284a'/>"
            "<path d='M66 34c10 10 20 14 34 16' stroke='#fcd9bd' stroke-width='7' fill='none' stroke-linecap='round'/>"
            "<path d='M20 74V60c30-10 60-14 90-10 34 4 60 4 74 10v14z' fill='#6d5bd6'/><path d='M60 58c30-8 80-2 122 4' stroke='#818cf8' stroke-width='2' fill='none'/></g>")

def card(x, y, w, h, stroke=V, dash=""): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='#0b1220' fill-opacity='.85' stroke='{stroke}' stroke-width='1.5' stroke-dasharray='{dash}'/>"
def p_bot(h=150):
    return ("<rect x='10' y='4' width='96' height='%d' rx='14' fill='#0b1220' stroke='#94a3b8' stroke-width='2'/><rect x='42' y='11' width='32' height='4' rx='2' fill='#94a3b8'/>" % h +
            "<rect x='20' y='98' width='52' height='9' rx='4.5' fill='#2a3b5e'/><rect x='20' y='113' width='36' height='9' rx='4.5' fill='#2a3b5e'/>"
            "<path d='M50 26h198q12 0 12 12v38q0 12-12 12H66l-16 10 2-14q-10-2-10-10V38q0-12 8-12z' fill='#5b4bd0'/>" + T(58, 52, L("Мне снился кит.", "I dreamt of a whale"), 15.5, w=500) + T(58, 74, L("Он плыл над городом.", "flying over the city."), 15.5, w=500))
def p_gms():
    return card(14, 10, 244, 112) + "<rect x='24' y='20' width='104' height='92' rx='6' fill='#18284a'/>" + whale(31, 36, .4) + city(24, 128, 112, 8, 26, 9, "#0b1220") \
        + T(142, 45, L("Сон № 1", "Dream No. 1"), 17, w=700) + T(142, 70, L("Автор: вы", "Author: you"), 15, SUB) + f"<path d='M142 92h92M142 103h62' stroke='#4a5a94' stroke-width='4' stroke-linecap='round'/>"
def p_gfs():
    n = "".join(f"<path d='M178 {y}h{w}' stroke='#64748b' stroke-width='3.5' stroke-linecap='round'/>" for y, w in ((58, 70), (69, 62), (80, 70), (91, 50), (102, 64)))
    return card(4, 16, 92, 100) + whale(11, 40, .34) + T(50, 104, L("сон", "dream"), 15, SUB, a="middle") + "<rect x='168' y='16' width='92' height='100' rx='4' fill='#e8eef8'/>" + T(214, 42, L("Новости", "News"), 15, "#0b1220", 700, "middle") + n \
        + "<path d='M98 66h14M152 66h14' stroke='#818cf8' stroke-width='2.5' stroke-dasharray='1 5' stroke-linecap='round'/><circle cx='132' cy='66' r='20' fill='#18284a' stroke='#818cf8' stroke-width='1.5'/>" + T(132, 75, "?", 25, w=700, a="middle")
def p_choice():
    g = whale(0, 40, .47)
    for y, t, w in ((6, L("оставить", "keep"), L(92, 66)), (50, L("продать", "sell"), L(86, 60)), (94, L("дать лицензию", "license it"), L(134, 100))):
        g += f"<path d='M110 65C128 65 124 {y+16} 142 {y+16}' fill='none' stroke='{V}' stroke-width='2' stroke-dasharray='1 5' stroke-linecap='round'/><rect x='144' y='{y}' width='{w}' height='32' rx='16' fill='#18284a' stroke='{V}' stroke-width='1.3'/>" + T(144 + w/2, y + 21, t, 15, w=500, a="middle")
    return g
def p_kap():
    def coin(x, y, r, t=""): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='#14532d'/><circle cx='{x}' cy='{y}' r='{r}' fill='none' stroke='#86efac' stroke-width='2'/>" + (T(x, y + 5, t, 15, "#dcfce7", 700, "middle") if t else "")
    return glyph("kapusta", 130, 66, 64, "#a7f3d0")[0] + coin(20, 26, 15, "+1") + coin(246, 30, 15, "+1") + coin(22, 104, 11) + coin(246, 98, 11) + coin(212, 118, 7)


# ---------- people and scenes; every scene is drawn in a box 400 x 236, ground at y = 236
def person(x, y, col="#f0abfc", k=1, hair="#18284a"):
    """Standing person, feet at (x, y)."""
    return (f"<g transform='translate({x} {y}) scale({k})'><path d='M-7 0V-24M7 0V-24' stroke='#2a3b5e' stroke-width='8' stroke-linecap='round'/><path d='M-14-22c-2-22 2-34 14-34s16 12 14 34z' fill='{col}'/>"
            f"<circle cx='0' cy='-66' r='10' fill='#fcd9bd'/><path d='M-10-64c-3-14 4-20 11-19 8 0 11 7 9 14-6-2-10-2-13 3z' fill='{hair}'/></g>")
def house_dome(x, y, k=1, col="#34d399"):
    return (f"<g transform='translate({x} {y}) scale({k})'><path d='M2-62L40-190 78-62z' fill='{col}' opacity='.16'/><path d='M0 0v-34h80V0z' fill='#1f2b66'/><path d='M4-34a36 34 0 0 1 72 0z' fill='#2a3b5e'/><path d='M34-66h12v32H34z' fill='#a7f3d0' opacity='.9'/>"
            "<rect x='10' y='-24' width='11' height='14' fill='#fde68a'/><rect x='34' y='-24' width='12' height='24' fill='#fde68a'/><rect x='58' y='-24' width='11' height='14' fill='#fde68a'/></g>")
def sc_research(c):
    """The end of a study: an open journal. Dotted: what was expected; dots: what was measured, and it did not grow. The page is printed all the same."""
    page = lambda s: f"<path d='M246 74Q{246+s*60} 48 {246+s*140} 66V204Q{246+s*60} 186 246 212z' fill='#e8eef8' stroke='#94a3b8' stroke-width='2'/>"
    g = "<rect x='-400' y='220' width='1000' height='30' fill='#121e34'/><ellipse cx='246' cy='216' rx='150' ry='10' fill='#0b1220' opacity='.5'/><path d='M102 76V214Q186 198 246 220 306 198 390 214V76z' fill='#0f7a5c'/>" + page(-1) + page(1) + "<path d='M246 74V212' stroke='#94a3b8' stroke-width='3'/>"
    g += f"<circle cx='150' cy='98' r='21' fill='#121e34' stroke='{c}' stroke-width='2.500'/>" + li("flask", 150, 98, 27, "#fff", 2.4) + li("question", 206, 96, 42, "#5b4bd0", 4.4) + "<path d='M124 138q50-10 102 6M124 156q50-10 102 6M124 174q36-7 66-3' fill='none' stroke='#94a3b8' stroke-width='5' stroke-linecap='round'/>"
    g += "<path d='M268 84V176H372' fill='none' stroke='#0b1220' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/><path d='M276 164Q326 156 366 84' fill='none' stroke='#5b4bd0' stroke-width='3.400' stroke-dasharray='1 7' stroke-linecap='round'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='5' fill='#0f7a5c'/>" for x, y in ((284, 162), (302, 156), (320, 163), (338, 158), (356, 164)))
    g += f"<path d='M246 68V54' stroke='{c}' stroke-width='3' stroke-dasharray='1 6' stroke-linecap='round'/>" + sign(246, 30, "globe", c, 20, 0)
    return g + "<circle cx='372' cy='204' r='23' fill='#e11d48' stroke='#0b1220' stroke-width='3'/><path d='M363 195l18 18M381 195l-18 18' stroke='#fff' stroke-width='5' stroke-linecap='round'/>"
def sc_school(c):
    """What the courses rest on: a dream diary with a table of observations (the 2023 paper) and an engineering bench (drivers, tracing, injected faults); both lead to a course."""
    ln = lambda d, col, w=4: f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>"
    g = "<rect x='-400' y='226' width='1000' height='30' fill='#121e34'/>"
    g += "<rect x='8' y='30' width='140' height='118' rx='9' fill='#18284a' stroke='#34d399' stroke-width='3'/>" + "<path transform='translate(17 41) scale(.54)' d='M31 8a17 17 0 1 0 9 24A14 14 0 0 1 31 8z' fill='none' stroke='#fde68a' stroke-width='4.4' stroke-linecap='round' stroke-linejoin='round'/>" + ln("M52 48h80M52 62h56", "#a5b4ce")
    g += "<rect x='22' y='80' width='112' height='56' rx='4' fill='#0b1220' stroke='#64748b' stroke-width='2'/>" + ln("M22 98h112M22 117h112M60 80v56M97 80v56", "#64748b", 2)
    g += ln("M34 108l5 5 9-11M72 127l5 5 9-11M109 108l5 5 9-11", "#34d399", 3)
    g += "<rect x='252' y='30' width='140' height='118' rx='9' fill='#18284a' stroke='#38bdf8' stroke-width='3'/><rect x='274' y='46' width='44' height='36' rx='4' fill='#0b1220' stroke='#e8eef8' stroke-width='2.400'/>"
    g += ln("M266 54h8M266 64h8M266 74h8M318 54h8M318 64h8M318 74h8", "#e8eef8", 2.4) + ln("M326 64h22v-14h28", "#38bdf8", 3) + "<circle cx='376' cy='50' r='4' fill='#38bdf8'/>"
    g += ln("M264 122h22v-18h20v18h18", "#34d399", 3) + ln("M324 122l8-26 8 26", "#f87171", 3) + ln("M340 122h20v-18h18", "#34d399", 3)
    g += f"<circle cx='200' cy='88' r='30' fill='#121e34' stroke='{c}' stroke-width='3'/>" + li("cap", 200, 88, 36, "#fff", 2.6)
    g += ln("M154 88h10m-6-6l6 6-6 6", c, 3.4) + ln("M246 88h-10m6-6l-6 6 6 6", c, 3.4)
    for x, a, b in ((78, L("Дневник и таблица", "Diary and table"), L("статья 2023 года", "the 2023 paper")), (200, L("Курс", "A course"), ""), (322, L("Драйверы, отказы", "Drivers, faults"), L("инженерная практика", "engineering practice"))):
        g += T(x, 174, a, 16, "#fff", 700, "middle") + (T(x, 194, b, 14.5, SUB, a="middle") if b else "")
    return g

def sc_art(c):
    """One wave three times: measured on a person (solid); whether a painting or a crystal keeps it and a viewer feels it is an open question (dotted)."""
    wv = lambda x, y, k, col, w, d="": f"<path transform='translate({x} {y}) scale({k})' d='M0 0h10l7-13 11 26 11-32 11 32 8-13h12' fill='none' stroke='{col}' stroke-width='{w/k:.1f}' stroke-dasharray='{d}' stroke-linecap='round' stroke-linejoin='round'/>"
    dt = lambda d, col: f"<path d='{d}' fill='none' stroke='{col}' stroke-width='3' stroke-dasharray='1 7' stroke-linecap='round'/>"
    g = "<rect x='-400' y='226' width='1000' height='30' fill='#121e34'/>"
    g += f"<path d='M128 176H156V98' fill='none' stroke='#94a3b8' stroke-width='3'/><rect x='70' y='28' width='94' height='70' rx='9' fill='#0b1220' stroke='#a5b4ce' stroke-width='3'/>" + wv(82, 63, 1, c, 3.6)
    g += person(128, 227, "#38bdf8", 1.25) + f"<path d='M112 180h32' stroke='{c}' stroke-width='7'/><rect x='123' y='175' width='10' height='10' rx='2' fill='#fff7d6'/>"
    g += dt('M166 62H182', c) + f"<path d='M182 56l6 6-6 6' fill='none' stroke='{c}' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/>"
    g += f"<path d='M222 118l-16 108M262 118l16 108' stroke='#8a5a34' stroke-width='6' stroke-linecap='round'/><rect x='196' y='18' width='94' height='100' rx='3' fill='#18284a' stroke='#fbbf24' stroke-width='5'/>" + whale(203, 28, .35) + wv(208, 92, 1, c, 3.6, "1 6")
    g += "<ellipse cx='242' cy='178' rx='44' ry='40' fill='#38bdf8' opacity='.16'/><g transform='translate(208 142)'><circle cx='34' cy='37' r='35' fill='#1d4ed8' stroke='#7dd3fc' stroke-width='3'/><path d='M34 4L62 24 56 58 34 70 10 57 6 24z' fill='#2563eb'/><path d='M34 4L62 24 38 36z' fill='#7dd3fc'/><path d='M34 4L6 24 38 36z' fill='#3b82f6'/><path d='M38 36L56 58 62 24z' fill='#60a5fa'/><path d='M38 36L10 57 34 70z' fill='#1e40af'/></g><path d='M210 220h64v8h-64z' fill='#8a5a34'/>"
    g += dt("M298 62H314", c) + dt("M284 178Q312 172 326 112", "#7dd3fc")
    g += "<circle cx='352' cy='64' r='38' fill='#121e34' stroke='#a5b4ce' stroke-width='2.6' stroke-dasharray='2 7' stroke-linecap='round'/>" + wv(326, 78, .74, c, 3, "1 7") + li("question", 352, 46, 30, "#fff", 2.6) + dt("M354 108V132", "#a5b4ce")
    return g + person(354, 227, "#fbbf24", 1.25, "#7a4a24")
def sc_media(c):
    """One study, five carriers: the same two breathing lines on a paper page, in an interview, on a video screen, in a short post, in a student's task."""
    st = lambda d, col, w=3: f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>"
    two = lambda x, y, k=1: f"<g transform='translate({x} {y}) scale({k})'><rect width='76' height='40' rx='5' fill='#0b1220' stroke='{c}' stroke-width='1.800'/>" + st("M8 15q7.500-15 15 0t15 0 15 0 15 0", "#38bdf8", 3.2) + st("M8 28q7.500-13 15 0t15 0 15 0 15 0", "#fbbf24", 3.2) + "</g>"
    g = "<rect x='-400' y='226' width='1000' height='30' fill='#0e2d57'/>"
    g += "<rect x='12' y='6' width='96' height='110' rx='4' fill='#e8eef8'/>" + st("M22 17h52", "#64748b", 5) + two(22, 26) + "<path d='M22 76h76v32H22zM22 87h76M22 97.500h76M48 76v32M73 76v32' fill='none' stroke='#64748b' stroke-width='2'/>"
    g += "<path d='M146 4h84q9 0 9 9v38q0 9-9 9h-17l-9 12-4-12h-54q-9 0-9-9V13q0-9 9-9z' fill='#121e34' stroke='#a5b4ce' stroke-width='2.600' stroke-linejoin='round'/>" + two(150, 12)
    bust = lambda x, col, hair: f"<path d='M{x-19} 118q0-24 19-24t19 24z' fill='{col}'/><circle cx='{x}' cy='84' r='10.500' fill='#fcd9bd'/><path d='M{x-11} 85q-1-15 11-15t11 15q-10-6-22 0z' fill='{hair}'/>"
    g += bust(150, "#f0abfc", "#18284a") + bust(222, "#34d399", "#7a4a24") + st("M166 113L184 100", "#fcd9bd", 6) + st("M180 104L190 95", "#94a3b8", 5) + "<circle cx='193' cy='92' r='6.500' fill='#a5b4ce'/>"
    g += f"<rect x='268' y='6' width='122' height='90' rx='8' fill='#121e34' stroke='#a5b4ce' stroke-width='3'/>" + two(284, 14, 1.18) + st("M302 82h76", "#64748b", 4) + st("M302 82h30", "#ef4a6b", 4) + "<circle cx='332' cy='82' r='5' fill='#ef4a6b'/><path d='M281 75l11 7-11 7z' fill='#fff'/>" + st("M329 98v14M306 115h46", "#94a3b8", 5)
    g += "<rect x='92' y='130' width='104' height='90' rx='11' fill='#e8eef8'/><circle cx='109' cy='143' r='7.500' fill='#f472b6'/>" + st("M124 143h38", "#64748b", 5) + two(106, 155) + "<path d='M112 214c-10-7-7-13-3-13 2 0 3 1 3 3 0-2 2-3 4-3 4 0 6 6-4 13z' fill='#ef4a6b'/>" + st("M132 202h13v9h-6l-4 4v-4h-3z", "#64748b", 2.4)
    g += "<rect x='224' y='130' width='98' height='90' rx='4' fill='#e8eef8'/>" + two(235, 138) + "".join(f"<rect x='235' y='{y}' width='11' height='11' rx='2' fill='none' stroke='#5b4bd0' stroke-width='2.400'/>" + st(f"M254 {y+5.5}h{w}", "#64748b", 4) for y, w in ((185, 46), (202, 34))) + st("M238 190l3 4 7-9", "#16a34a", 3.2)
    g += person(362, 227, "#fbbf24", 1.12, "#7a4a24") + st("M350 176L332 187", "#fcd9bd", 7) + "<path d='M338 174l8 7-26 28-11 4 3-11z' fill='#fbbf24'/><path d='M312 202l-3 11 11-4z' fill='#fff7d6'/><path d='M338 174l8 7 5-6-8-7z' fill='#f472b6'/>"
    return g + "<g transform='translate(362 150)'><path d='M-19-6L0-15 19-6 0 3z' fill='#18284a' stroke='#fff7d6' stroke-width='1.800' stroke-linejoin='round'/><path d='M16-5v13' stroke='#fbbf24' stroke-width='2.400'/></g>"
def sc_tech(c):
    r = random.Random(8); P = []
    while len(P) < 58:
        x, y = r.uniform(4, 210), r.uniform(6, 200)
        if ((x - 105) / 108) ** 2 + ((y - 102) / 100) ** 2 < 1 and all((x - a) ** 2 + (y - b) ** 2 > 330 for a, b in P): P.append((x, y))
    ln = "".join(f"<path d='M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}' stroke='{c}' stroke-width='1' opacity='.35'/>" for i, a in enumerate(P) for b in P[i+1:] if (a[0]-b[0])**2 + (a[1]-b[1])**2 < 980)
    dots = "".join(f"<circle cx='{a:.0f}' cy='{b:.0f}' r='{r.choice((3, 3.6, 4.6)):.1f}' fill='{r.choice((c, '#a5f3fc', '#818cf8'))}'/>" for a, b in P)
    doc = f"<path d='M212 104h24m-8-7l8 7-8 7' stroke='{c}' stroke-width='3' fill='none' stroke-linecap='round' stroke-linejoin='round'/><g transform='translate(246 58)'><rect width='70' height='92' rx='6' fill='#e8eef8'/><path d='M12 20h46M12 34h38M12 48h46' stroke='#64748b' stroke-width='4' stroke-linecap='round'/><circle cx='56' cy='78' r='19' fill='#16a34a' stroke='#0b1220' stroke-width='3'/><path d='M47 78l7 7 12-14' fill='none' stroke='#fff' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'/></g>"
    arm = "<path d='M340 176L322 146' stroke='#fcd9bd' stroke-width='8' stroke-linecap='round'/>"
    return "<rect x='-400' y='222' width='1000' height='30' fill='#121e34'/>" + ln + dots + doc + arm + person(352, 223, "#38bdf8", 1.12)
def sc_earn(c):
    """Today's study, four counters (two open), and the next study that their income is meant to pay for: dotted, because that is a plan."""
    def flask(x, y, k, on):
        a = "fill='#121e34' stroke='#34d399' stroke-width='4'" if on else "fill='none' stroke='#a5b4ce' stroke-width='3.400' stroke-dasharray='1 7' stroke-linecap='round'"
        liq = "<path d='M-26-34h52l15 24q3 7-6 7H-35q-9 0-6-7z' fill='#0f7a5c'/><circle cx='-10' cy='-16' r='5' fill='#6ee7b7'/><circle cx='12' cy='-24' r='4' fill='#6ee7b7'/>" if on else ""
        return f"<g transform='translate({x} {y}) scale({k})'><path d='M-13-92v36L-44-12q-6 12 7 12h74q13 0 7-12L13-56v-36M-20-92h40' {a} stroke-linejoin='round'/>{liq}</g>"
    coin = lambda x, y, on=1: f"<circle cx='{x}' cy='{y}' r='10' " + (f"fill='{c}' stroke='#fff3b0' stroke-width='2'/>" if on else f"fill='none' stroke='{c}' stroke-width='2.600' stroke-dasharray='1 5.300' stroke-linecap='round'/>")
    g = "<rect x='-400' y='226' width='1000' height='30' fill='#121e34'/>" + flask(48, 224, .92, 1) + "<path d='M48 126Q50 90 92 86M82 77l11 9-10 10' fill='none' stroke='#34d399' stroke-width='3.400' stroke-linecap='round' stroke-linejoin='round'/>"
    g += "<path d='M112 226V56h156v170z' fill='#18284a'/><path d='M100 60l14-38h152l14 38z' fill='#4c3fa8'/><path d='M145 60l6-38M190 60V22M235 60l-6-38' stroke='#6d5bd6' stroke-width='4'/>"
    for x, y, ic, col, on in ((152, 100, "cap", "#34d399", 1), (228, 100, "code", "#38bdf8", 1), (152, 178, "brush", "#a5b4ce", 0), (228, 178, "key", "#a5b4ce", 0)):
        g += f"<rect x='{x-30}' y='{y-30}' width='60' height='60' rx='7' " + ("fill='#fde68a' stroke='#fff7d6' stroke-width='2.500'/>" + li(ic, x, y - 4, 38, "#18284a", 3.4) + f"<path d='M{x-30} {y+30}h60' stroke='{col}' stroke-width='8' stroke-linecap='round'/>" if on else f"fill='#121e34' stroke='{col}' stroke-width='2.600' stroke-dasharray='1 6' stroke-linecap='round'/>" + li(ic, x, y, 34, "#a5b4ce", 2.4))
    for x, y, on in ((284, 88, 0), (308, 78, 0), (332, 84, 0), (348, 104, 0)): g += coin(x, y, on)
    return g + flask(348, 224, .92, 0) + li("question", 348, 196, 34, "#fff", 2.8)
def sc_partners(c):
    pl = lambda a, b: "".join(f"<path d='M{x} 150v-20' stroke='#a5b4ce' stroke-width='2.500'/>" for x in range(a, b, 18))
    return ("<path d='M-400 236V176H70q14 26 6 80zM500 260V176H336q-14 26-6 84z' fill='#241c5c'/><path d='M60 232h290v30H60z' fill='#0e3a66'/>" + house_dome(-28, 176, .8) + city(372, 460, 176, 24, 70, 4, "#121e34")
            + f"<path d='M62 152H176M344 152H246' stroke='{c}' stroke-width='9' stroke-linecap='round'/><path d='M66 206Q86 156 150 156M340 206Q322 156 262 156' fill='none' stroke='{c}' stroke-width='5'/>" + pl(66, 170) + pl(250, 344)
            + "<path d='M62 130H170M250 130H344' stroke='#a5b4ce' stroke-width='2.500'/>" + f"<path d='M184 152h54' stroke='{c}' stroke-width='5' stroke-dasharray='1 10' stroke-linecap='round'/>"
            + person(152, 148, "#38bdf8", .92) + person(272, 148, "#f0abfc", .92) + "<path d='M164 112l16-9M260 112l-16-9' stroke='#fcd9bd' stroke-width='6.500' stroke-linecap='round'/><circle cx='211' cy='96' r='30' fill='#fde68a' opacity='.16'/><path d='M211 80l4.500 11 11.500 1-9 7.500 3 11.500-10-6.500-10 6.500 3-11.500-9-7.500 11.500-1z' fill='#fde68a'/>")
def sign(x, y, ic, col, r=27, halo=.13): return f"<circle cx='{x}' cy='{y}' r='{r*1.7}' fill='{col}' opacity='{halo}'/><circle cx='{x}' cy='{y}' r='{r}' fill='#121e34' stroke='{col}' stroke-width='2.5'/>" + li(ic, x, y, r * 1.25, "#fff", 2.4)
def sc_company(c):
    """Three people on a roof, each holding up the sign of their work; the light of the signs meets in one star."""
    g = city(-400, 600, 214, 16, 58, 12, "#121e34"); who = ((70, "bulb", "#fde68a", "#38bdf8", "#3a2a20"), (200, "flask", "#34d399", "#f0abfc", "#7a4a24"), (330, "code", "#38bdf8", "#fb923c", "#18284a"))
    for x, ic, col, coat, hair in who: g += f"<path d='M{x} 72L200 14' stroke='{col}' stroke-width='2' stroke-dasharray='1 6' stroke-linecap='round'/>"
    for x, ic, col, coat, hair in who:
        g += f"<circle cx='{x}' cy='90' r='44' fill='{col}' opacity='.14'/><path d='M{x-15} 178L{x-20} 116M{x+15} 178L{x+20} 116' stroke='#fcd9bd' stroke-width='7' stroke-linecap='round'/>" + (f"<path d='M184 146q0-24 16-24t16 24v26h-32z' fill='{hair}'/>" if ic == "flask" else "") + person(x, 220, coat, 1.15, hair) + sign(x, 90, ic, col, halo=0)
    return g + "<circle cx='200' cy='14' r='22' fill='#fff' opacity='.12'/><path d='M200-2l4 12 12 4-12 4-4 12-4-12-12-4 12-4z' fill='#fff'/><rect x='-400' y='218' width='1000' height='40' fill='#18284a'/><path d='M-400 219H600' stroke='#6d5bd6' stroke-width='3'/>"
def sc_repos(c):
    cols = ["#2dd4bf", "#34d399", "#818cf8", "#f472b6", "#38bdf8", "#22d3ee", "#fbbf24", "#fb923c", "#a5b4ce"]; r = random.Random(3); g = ""; x = 92
    for i, k in enumerate(cols):
        h = r.randint(84, 116); g += f"<rect x='{x}' y='{152-h}' width='19' height='{h}' rx='3' fill='{k}'/><path d='M{x+4} {152-h+14}h11M{x+4} {152-h+21}h11' stroke='#0b1220' stroke-width='2.500' opacity='.6'/>"; x += 23
    lamp = f"<ellipse cx='196' cy='90' rx='170' ry='84' fill='{c}' opacity='.09'/>"
    chat = ("<g transform='translate(256 166)'><rect x='-4' y='-6' width='142' height='29' rx='14' fill='#5b4bd0'/>" + T(67, 14, L("Что такое ASRP?", "What is ASRP?"), 15.6, "#fff", 500, "middle")
            + f"<rect x='0' y='30' width='104' height='38' rx='10' fill='#10214d' stroke='{c}' stroke-width='1.500'/><path d='M12 43h78M12 55h54' stroke='{c}' stroke-width='4' stroke-linecap='round'/></g>")
    return lamp + "<path d='M76 156h234' stroke='#5b4a9e' stroke-width='9' stroke-linecap='round'/>" + g + "<rect x='-400' y='234' width='1000' height='20' fill='#121e34'/>" + person(112, 236, "#fbbf24", .92) + "<g transform='translate(110 192)'><path d='M0 4q12-8 24 0v18q-12-7-24 0zM24 4q12-8 24 0v18q-12-7-24 0z' fill='#e8eef8' stroke='#64748b' stroke-width='1.200'/></g>" + chat

# ---------- line icons, box 48 x 48
G = {"code": "M16 14L6 24l10 10M32 14l10 10-10 10M27 10l-6 28", "question": "M16 17a8 8 0 1 1 11 8c-2.500 1-3 3-3 6M24 38v.5", "flask": "M19 8h10M21 8v11L11 37q-2 4 3 4h20q5 0 3-4L27 19V8M15 31h18", "page": "M13 7h15l8 8v26H13zM28 7v8h8M18 23h12M18 30h12", "cap": "M4 19l20-9 20 9-20 9zM12 23v10q12 8 24 0V23M44 19v11",
 "pencil": "M9 39l3-10L33 8l7 7-21 21zM29 12l7 7", "medal": "M24 8a11 11 0 1 0 .1 0M18 28l-4 13 10-5 10 5-4-13M20 19l3 3 6-6", "key": "M15 24a8 8 0 1 0 .1 0M23 28L41 28M34 28v7M40 28v6", "bulb": "M18 32c0-5-6-7-6-14a12 12 0 0 1 24 0c0 7-6 9-6 14zM19 37h10M21 42h6",
 "box": "M7 16l17-8 17 8v17l-17 8-17-8zM7 16l17 8 17-8M24 24v17", "rocket": "M24 5c8 6 9 16 6 25H18C15 21 16 11 24 5zM18 22l-7 8v7l7-6M30 22l7 8v7l-7-6M24 34v8M24 15a3 3 0 1 0 .1 0", "cart": "M5 9h6l5 21h20l5-15H13M19 37a2 2 0 1 0 .1 0M33 37a2 2 0 1 0 .1 0", "person": "M24 7a8 8 0 1 0 .1 0M9 41c0-11 6-15 15-15s15 4 15 15",
 "heart": "M24 40C6 28 6 11 16 10c5 0 7 4 8 6 1-2 3-6 8-6 10 1 10 18-8 30z", "rings": "M18 14a11 11 0 1 0 .1 0M31 14a11 11 0 1 0 .1 0", "coin": "M24 7a17 17 0 1 0 .1 0M29 18c-3-4-11-3-10 1 1 5 11 3 11 8 0 5-9 5-12 1M24 12v24", "chat": "M7 10h34v23H22l-9 8v-8H7zM15 19h18M15 25h12",
 "play": "M7 11h34v26H7zM20 18l10 6-10 6z", "check": "M24 7a17 17 0 1 0 .1 0M16 24l6 6 11-12", "link": "M20 28l8-8M18 20l-6 6a7 7 0 0 0 10 10l6-6M30 28l6-6a7 7 0 0 0-10-10l-6 6", "eye": "M4 24q20-26 40 0-20 26-40 0zM24 18a6 6 0 1 0 .1 0", "flag": "M12 43V7M12 9h25l-6 8 6 8H12",
 "chart": "M8 8v32h33M15 33v-9M23 33V16M31 33V21M38 33V11", "globe": "M24 7a17 17 0 1 0 .1 0M7 24h34M24 7q-15 17 0 34M24 7q15 17 0 34", "doc2": "M9 12h22v29H9zM15 12V7h23v28h-7M15 21h10M15 28h10", "map": "M6 12l12-5 12 5 12-5v29l-12 5-12-5-12 5zM18 7v29M30 12v29", "gear": "M24 17a7 7 0 1 0 .1 0M24 6v6M24 36v6M6 24h6M36 24h6M11 11l5 5M32 32l5 5M37 11l-5 5M16 32l-5 5",
 "clock": "M24 7a17 17 0 1 0 .1 0M24 14v10l7 5", "shelf": "M6 40h36M10 40V13h7v27M20 40V8h7v32M31 40l-2-26 7-1 3 27", "seal": "M9 8h30v22H9zM15 15h18M15 21h10M30 26a6 6 0 1 0 .1 0M27 36v7l3-2 3 2v-7", "door": "M13 42V7h22v35M7 42h34M29 25v1", "wrench": "M30 8a10 10 0 0 0-9 14L8 35l5 5 13-13a10 10 0 0 0 13-13l-6 6-6-6 6-6z", "graph": "M12 8a4 4 0 1 0 .1 0M36 10a4 4 0 1 0 .1 0M24 22a5 5 0 1 0 .1 0M10 34a4 4 0 1 0 .1 0M38 34a4 4 0 1 0 .1 0M14 15l7 9M34 16l-7 8M20 30l-7 6M28 30l7 6", "wheel": "M24 6a18 18 0 1 0 .1 0M24 19a5 5 0 1 0 .1 0M24 6v13M24 29v13M6 24h13M29 24h13"}
def li(n, x, y, s, col, w=2.6): return f"<path transform='translate({x-s/2} {y-s/2}) scale({s/48})' d='{G[n]}' fill='none' stroke='{col}' stroke-width='{w*48/s if s < 48 else w}' stroke-linecap='round' stroke-linejoin='round'/>"
def tile(name, icon, col):
    b = li(icon[1:], 60, 60, 62, col, 2.8) if icon[0] == "~" else None
    if not b:
        x0, y0, x1, y1 = IC[icon]["box"]; h = min(60, 88 * (y1 - y0) / (x1 - x0)); b = glyph(icon, 60, 60, h, col)[0]
    save(name, 120, 120, name, b, rx=20, col=col, glow=(.5, .4))

# ---------- scenes of the pages behind the doors
def sc_catalogue(c):
    g = "<rect x='-400' y='226' width='1000' height='30' fill='#121e34'/><rect x='4' y='58' width='236' height='170' rx='6' fill='#18284a' stroke='#5b4a9e' stroke-width='3'/>"
    for a in range(4):
        for b in range(4):
            x, y = 14 + a * 55, 68 + b * 38
            if (a, b) == (2, 1): continue
            g += f"<rect x='{x}' y='{y}' width='50' height='33' rx='3' fill='#2a3b5e'/><rect x='{x+12}' y='{y+7}' width='26' height='9' rx='1.5' fill='#e9e5ff' opacity='{.35 + .12 * ((a * 3 + b * 5) % 5):.2f}'/><circle cx='{x+25}' cy='{y+24}' r='2.6' fill='#fbbf24'/>"
    g += "<path d='M124 106h50l64-46H168z' fill='#fde68a' opacity='.2'/><rect x='124' y='106' width='50' height='33' rx='3' fill='#0b1220'/><path d='M118 122h62l6 24h-74z' fill='#4c3fa8' stroke='#fde68a' stroke-width='2'/>" + "".join(f"<path d='M{x} 122v-9h11v9' fill='#fff7d6' stroke='#b98563' stroke-width='1'/>" for x in range(122, 172, 9))
    return g + whale(158, 6, .98) + f"<path d='M378 40q14 34-8 62' fill='none' stroke='#fde68a' stroke-width='2'/><g transform='translate(276 102) rotate(4)'><rect width='116' height='56' rx='6' fill='#fff7d6'/><circle cx='100' cy='11' r='4' fill='#18284a'/>" + T(12, 24, L("Сон № 1", "Dream No. 1"), 16, "#18284a", 700) + T(12, 44, L("Автор: вы", "Author: you"), 15, "#4c3fa8") + "</g>"
def sc_gms(c):
    """A record in the centre with its author; two checks lead from it, both still dashed: measure the state, compare the result with what happened. Exchange is dotted: planned."""
    dev = f"fill='none' stroke='{c}' stroke-width='2.600' stroke-dasharray='6 4' stroke-linecap='round'"
    plan = "fill='none' stroke='#94a3b8' stroke-width='2.400' stroke-dasharray='1.5 5' stroke-linecap='round'"
    g = "<rect x='-400' y='226' width='1000' height='30' fill='#121e34'/>"
    g += f"<path d='M160 92Q120 98 96 116' {dev}/><path d='M240 92Q280 98 304 116' {dev}/><path d='M270 44H322M314 37l8 7-8 7' {plan}/>"
    g += "<g transform='rotate(-2 200 50)'><rect x='132' y='10' width='136' height='82' rx='8' fill='#fff7d6'/><circle cx='252' cy='24' r='4' fill='#18284a'/>" + T(146, 38, L("Запись № 1", "Record No. 1"), 16, "#18284a", 700) + T(146, 59, L("Автор: вы", "Author: you"), 15, "#4c3fa8") + "<path d='M146 74h84' stroke='#b98563' stroke-width='4' stroke-linecap='round' opacity='.6'/></g>"
    for x, ic in ((72, None), (328, "check")):
        g += f"<circle cx='{x}' cy='146' r='31' fill='#121e34' stroke='{c}' stroke-width='2.400' stroke-dasharray='6 4'/>"
        g += li(ic, x, 146, 38, "#fff", 2.4) if ic else f"<path d='M{x-20} 146q5-18 10 0t10 0 10 0 10 0' fill='none' stroke='#fff' stroke-width='2.600' stroke-linecap='round'/>"
    g += T(72, 199, L("Измерить", "Measure"), 16, "#fff", 700, "middle") + T(72, 218, L("состояние", "the state"), 15, SUB, a="middle")
    g += T(328, 199, L("Сверить", "Compare"), 16, "#fff", 700, "middle") + T(328, 218, L("с событием", "with the event"), 15, SUB, a="middle")
    g += "<circle cx='352' cy='44' r='23' fill='#121e34' stroke='#94a3b8' stroke-width='2.200' stroke-dasharray='1.5 5' stroke-linecap='round'/>" + li("coin", 352, 44, 28, "#a5b4ce", 2.2) + T(352, 88, L("Обмен: план", "Exchange: plan"), 15, SUB, a="middle")
    return g + pill(140, 132, "dev")[0]
def sc_desks(c):
    g = "<rect x='-400' y='228' width='1000' height='30' fill='#121e34'/>"
    for x, col in ((66, "#fde68a"), (200, "#34d399"), (334, "#38bdf8")):
        g += f"<path d='M{x-14} 3h28M{x} 3V34' stroke='#94a3b8' stroke-width='2.5'/><path d='M{x-15} 48h30L{x+56} 186H{x-56}z' fill='{col}' opacity='.13'/><path d='M{x-19} 50q2-20 19-20t19 20z' fill='{col}'/><rect x='{x-58}' y='186' width='116' height='9' rx='3' fill='#6d5bd6'/><path d='M{x-48} 195v34M{x+48} 195v34' stroke='#4c3fa8' stroke-width='6'/>"
    g += "<g transform='translate(26 104)'><rect width='80' height='66' rx='4' fill='#e8eef8'/><path d='M12 52L28 34 44 42 64 16' fill='none' stroke='#5b4bd0' stroke-width='3.5' stroke-dasharray='1 7' stroke-linecap='round'/><circle cx='12' cy='52' r='5' fill='#5b4bd0'/><path d='M64 20V4l13 5-13 5' fill='#ef4a6b' stroke='#ef4a6b' stroke-width='2'/><path d='M16 66l-6 16M64 66l6 16' stroke='#94a3b8' stroke-width='5'/></g>"
    g += "<g transform='translate(146 112)'><path d='M22 2h18M26 2v24L10 62q-4 11 7 11h28q11 0 7-11L36 26V2' fill='#0f3d3a' stroke='#a5b4ce' stroke-width='3.5' stroke-linejoin='round'/><path d='M18 48h26l6 15q3 8-5 8H17q-8 0-5-8z' fill='#34d399'/><circle cx='27' cy='56' r='3' fill='#d1fae5'/><circle cx='36' cy='62' r='2.2' fill='#d1fae5'/><path d='M74 74h26l4-20H70z' fill='#a0673f'/><path d='M87 54V26' stroke='#34d399' stroke-width='3.5'/><path d='M87 36q-18 0-18-15 17 0 18 15zM87 30q2-17 19-16 0 16-19 16z' fill='#34d399'/></g>"
    return g + "<g transform='translate(286 112)'><rect x='6' width='84' height='58' rx='5' fill='#0b1220' stroke='#a5b4ce' stroke-width='3'/><path d='M0 66h96l6 8H-6z' fill='#94a3b8'/><path d='M18 14h22M26 25h36M26 36h26M18 47h14' stroke='#38bdf8' stroke-width='4' stroke-linecap='round'/><path d='M48 14h16M58 36h16' stroke='#fbbf24' stroke-width='4' stroke-linecap='round'/></g>"
def sc_proof(c):
    g = "<rect x='-400' y='226' width='1000' height='30' fill='#121e34'/>"
    for x, y, r, col, ic in ((262, 40, 5, "#94a3b8", "question"), (142, 26, -2, "#38bdf8", "link"), (18, 40, -6, "#34d399", "check")):
        g += f"<g transform='translate({x} {y}) rotate({r} 55 80)'><rect width='116' height='158' rx='7' fill='#e8eef8' stroke='#94a3b8' stroke-width='1.5'/><path d='M16 24h62M16 40h84M16 56h84M16 72h50' stroke='#64748b' stroke-width='5' stroke-linecap='round'/><circle cx='58' cy='116' r='28' fill='{col}'/>" + li(ic, 58, 116, 40, "#fff", 3.6) + "</g>"
    return g + "<path d='M92 112L128 156' stroke='#a0673f' stroke-width='13' stroke-linecap='round'/><circle cx='66' cy='80' r='41' fill='#a7f3d0' fill-opacity='.22' stroke='#fbbf24' stroke-width='8'/><path d='M42 70q6-16 22-18' fill='none' stroke='#fff' stroke-width='4' stroke-linecap='round' opacity='.8'/>"
