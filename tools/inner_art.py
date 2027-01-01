"""Editorial illustrations for the bilingual pages. Design grid: 400 × 236.
The static SVG is the complete illustration. CSS only emphasises a trajectory."""

from math import pi, sin, cos
from sections_art import G, li, T

CY, ICE, VI, RO, SK, INK, BLUE = "#61e8ff", "#e5f4ff", "#b9a5ff", "#f1a7ff", "#89aeff", "#0a122a", "#426cbd"
GL, GLASS, HALO = "url(#edge)", "url(#glass)", "url(#light)"

G.update(
    {
        "cross": "M24 7a17 17 0 1 0 .1 0M18 18l12 12M30 18L18 30",
        "gem": "M14 8h20l8 11-18 22L6 19zM6 19h36M18 19l6 22 6-22-6-11z",
        "moon": "M31 8a17 17 0 1 0 9 24A14 14 0 0 1 31 8z",
        "brush": "M39 7L22 25M39 7l3 3-17 18M22 25q-7 0-8 7-1 6-6 7 14 4 18-6 1-4-1-5z",
        "star": "M24 6l5 12 13 1-10 8 3 13-11-7-11 7 3-13-10-8 13-1z",
        "in": "M41 24H17M26 14L16 24l10 10M8 9v30",
        "out": "M7 24h24M22 14l10 10-10 10M40 9v30",
        "leaf": "M9 40Q8 12 40 8q2 30-24 28M9 40Q18 26 30 18",
        "drop": "M24 6q14 17 14 24a14 14 0 0 1-28 0Q10 23 24 6z",
        "tent": "M6 40L24 9l18 31zM24 9v0M18 40l6-13 6 13",
        "wave": "M5 26q5-14 10 0t10 0 10 0 8-3",
        "plate": "M24 9a15 15 0 1 0 .1 0M24 17a7 7 0 1 0 .1 0",
    }
)


def wrap(g, x=0, y=0, s=1, a=0):
    return f"<g transform='translate({x:g} {y:g}) rotate({a:g}) scale({s:g})'>{g}</g>"


def path(d, c=CY, w=1.4, f="none", o=1, dash=""):
    at = f" stroke-dasharray='{dash}'" if dash else ""
    return f"<path d='{d}' stroke='{c}' stroke-width='{w}' opacity='{o}' fill='{f}'{at}/>"


def box(x, y, w, h, c=SK, f=GLASS, r=5, o=1):
    return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' rx='{r}' stroke='{c}' stroke-width='1.25' fill='{f}' opacity='{o}'/>"


def oval(x, y, r, h=None, c=SK, f="none", o=1, w=1):
    return f"<ellipse cx='{x:g}' cy='{y:g}' rx='{r:g}' ry='{h or r:g}' stroke='{c}' fill='{f}' opacity='{o}' stroke-width='{w}'/>"


def flare(x, y, r=4, c=CY):
    return oval(x, y, r * 5, c="none", f=HALO) + oval(x, y, r, c=c, f=ICE, w=1.5)


def glowline(d, c=CY, w=1.6):
    return (
        path(d, c, w * 4, o=0.09)
        + path(d, c, w)
        + f"<path class='beam' d='{d}' stroke='#fff' stroke-width='{w+1}' stroke-dasharray='3 310' fill='none'/>"
    )


def stroke(points, *a, **kw):
    return path("M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in points), *a, **kw)


def orbit(x, y, r, h, t):
    return (x + r * cos(t), y + h * sin(t))


def radial(n, x=200, y=118, r=84, h=None, start=-pi / 2):
    return [orbit(x, y, r, h or r, start + j * 2 * pi / n) for j in range(n)]


def scale_ticks(x, y, r, qty=60):
    return "".join(
        stroke(
            [orbit(x, y, r, r, t), orbit(x, y, r - (9 if i % 5 == 0 else 4), r - (9 if i % 5 == 0 else 4), t)],
            ICE,
            1,
            o=0.56,
        )
        for i in range(qty)
        for t in [2 * pi * i / qty]
    )


def icon(ic, x, y, r=19, c=CY):
    return oval(x, y, r + 4, c=c, o=0.25) + oval(x, y, r, c=c, f=INK, w=1.4) + li(ic, x, y, 1.2 * r, ICE, 1.6)


def sheet(x, y, w, h, a=0, mark="", c=CY):
    g = box(-w / 2, -h / 2, w, h, c, INK) + box(-w / 2 + 4, -h / 2 + 4, w - 8, h - 8, c, GLASS, 2, 0.8)
    if mark:
        g += li(mark, 0, -h * 0.21, min(w * 0.53, h * 0.36), c, 1.6)
    for i in range(4):
        g += path(f"M{-w*.31:g} {h*(.06+.081*i):g}h{w*(.6,.43,.56,.32)[i]:g}", ICE, 1.65, o=0.8)
    return wrap(g, x, y, 1, a)


def dial(x, y, r, c=CY):
    return (
        oval(x, y, r, c=c, f=GLASS)
        + scale_ticks(x, y, r - 4)
        + oval(x, y, r * 0.78, c=c, o=0.5)
        + oval(x, y, r * 0.64, c=c, f=HALO, o=0.7)
    )


def mesh(x, y, r, h, theta=0):
    g = oval(0, 0, r, h, CY, GLASS, w=1.5)
    for i in range(1, 7):
        g += oval(0, 0, i * r / 7, h, SK, o=0.58)
    for i in range(-5, 6):
        g += oval(0, h * i / 6, r * (1 - (i / 6) ** 2) ** 0.5, h * 0.103, VI, o=0.6)
    return wrap(g, x, y, 1, theta)


def crystal(x, y, s=1):
    g = ""
    pts = [(0, -94), (44, -37), (40, 55), (0, 90), (-44, 37), (-36, -43)]
    for i, v in enumerate(pts):
        g += stroke([v, pts[(i + 1) % 6], (12, -11), v], ICE, 1.3, [SK, VI, BLUE, SK, RO, CY][i], 0.62)
    g += path("M-36 -43L28 -20L40 55L-13 26Z M-13 26L0 90M28 -20L0 -94M-13 26L-44 37", ICE, 1)
    return wrap(g + flare(12, -11, 5), x, y, s)


def platform(x, y, w, h, ic="", c=CY):
    d = f"M{-w} 0L0 {-h}L{w} 0L0 {h}Z"
    g = path(d, c, 1.5, GLASS) + path(f"M{-w} 0v9L0 {h+9}L{w} 9v-9M0 {h}v9", SK, 1.4, INK)
    if ic:
        g += li(ic, 0, -5, min(h * 1.35, 40), ICE, 2)
    return wrap(g, x, y)


def wave(x, y, w, h, n=3, phase=0, c=CY):
    return stroke(
        [(x + w * j / 96, y + h * sin(j * pi * n / 48 + phase) * sin(j * pi / 96)) for j in range(97)], c, 1.8
    )


def trace(x, y, w, h, c=CY):
    return glowline(
        f"M{x} {y}h{w*.26}l{w*.1} {-h/3}l{w*.09} {h*.6}l{w*.08} {-h*1.25}l{w*.08} {h*1.45}l{w*.09} {-h*.47}h{w*.3}",
        c,
    )


def stages(icons):
    return "".join(icon(ic, x, y, 17, (CY, VI, RO)[j % 3]) for j, (ic, x, y) in enumerate(icons))


def brass(x, y, r, t):
    return wrap(
        path(f"M0 {-r}L{r*.23} 0L0 {r*.75}L{-r*.23} 0Z", ICE, 1.3, GL)
        + path(f"M0 {-r}V{r*.75}L{-r*.23} 0Z", CY, 1, INK, 0.85)
        + flare(0, 0, 3),
        x,
        y,
        1,
        t,
    )


def base():
    return """<defs>
 <linearGradient id='glass' x1='0' y1='0' x2='1' y2='1'><stop stop-color='#406aad' stop-opacity='.78'/><stop offset='.52' stop-color='#141e44' stop-opacity='.96'/><stop offset='1' stop-color='#674e9b' stop-opacity='.69'/></linearGradient>
 <linearGradient id='edge' x1='0' y1='0' x2='1' y2='1'><stop stop-color='#66edff'/><stop offset='.55' stop-color='#9eb5ff'/><stop offset='1' stop-color='#e992ff'/></linearGradient>
 <radialGradient id='light'><stop stop-color='#e7fdff'/><stop offset='.17' stop-color='#6eeaff' stop-opacity='.85'/><stop offset='.5' stop-color='#48adff' stop-opacity='.32'/><stop offset='1' stop-color='#437aff' stop-opacity='0'/></radialGradient>
 </defs><style>.beam{stroke-linecap:round;animation:run 7s linear infinite}@keyframes run{to{stroke-dashoffset:-313}}@media(prefers-reduced-motion:reduce){.beam{animation:none;opacity:0}}</style>"""


def draw_outreach():
    g = ""
    # Three modes of contact, each terminating before a possible agreement.
    g = mesh(115, 118, 83, 83, -17) + scale_ticks(115, 118, 96, 72)
    for angle in [-31, 32]:
        g += wrap(oval(0, 0, 112, 38, VI, o=0.63), 115, 118, 1, angle)
    for x, y in [(46, 73), (154, 168), (101, 39), (65, 173), (173, 72)]:
        g += path(f"M117 114L{x} {y}", CY, 0.8, o=0.54) + flare(x, y, 2)
    for y, ic, c in [(47, "chat", CY), (118, "link", VI), (189, "page", RO)]:
        d = f"M117 114C179 18 204 {y} 285 {y}"
        if y > 100:
            d = f"M117 114C191 {y+16} 228 {y} 285 {y}"
        g += (
            glowline(d, c)
            + icon(ic, 300, y, 21, c)
            + path(f"M326 {y}h39", SK, 1.5, dash="2 6")
            + oval(368, y, 5, c=VI)
        )
    g += flare(117, 114, 6) + oval(117, 114, 14, c=ICE) + oval(117, 114, 22, c=CY, o=0.45)
    return g


def draw_perception():
    g = ""
    g = dial(200, 118, 97) + path("M31 118Q197 -32 369 118Q197 268 31 118Z", CY, 2, GLASS)
    for i in range(48):
        t = i * pi / 24
        g += stroke(
            [orbit(200, 118, 26, 26, t), orbit(200, 118, 66, 66, t + 0.3)], (CY, VI, SK)[i % 3], 1.6, o=0.72
        )
    g += oval(200, 118, 26, c=RO, f=INK) + glowline("M14 118H386") + flare(200, 118, 7)
    return g


def draw_evidence():
    g = ""
    g = (
        sheet(119, 99, 101, 143, -14, "page")
        + sheet(225, 119, 109, 156, 7, "link", VI)
        + dial(267, 128, 64)
        + path("M308 172L352 213", SK, 15)
        + glowline("M308 172L352 213")
        + li("link", 267, 128, 61, ICE)
    )
    return g


def draw_readiness():
    g = ""
    for j, x in enumerate([67, 153, 239, 325]):
        y = 183 - 17 * j
        g += platform(x, y, 43, 20, c=(CY, SK, VI, RO)[j])
        for h in range(4):
            g += path(
                f"M{x-31} {y-h*22}l31 -14l31 14l-31 14Z",
                CY if j == 0 else VI,
                1.4,
                GLASS if 3 - h >= j else "none",
                0.93,
                "" if 3 - h >= j else "3 5",
            )
        if j == 0:
            g += flare(x, y - 67, 5)
    g += glowline("M64 218L328 168", SK)
    return g


def draw_junction():
    g = ""
    for j, d in enumerate(
        ["M23 194H101L255 40H370", "M22 65H138L257 184H377", "M35 119H367", "M81 19L270 208"]
    ):
        g += glowline(d, [CY, VI, RO, SK][j], 2.4) if j < 2 else path(d, SK, 2, dash="4 6")
    g += stages(
        [("flask", 78, 65), ("person", 223, 184), ("cap", 295, 40), ("brush", 327, 119), ("globe", 76, 194)]
    ) + flare(191, 119, 6)
    return g


def draw_architecture():
    g = ""
    g = platform(200, 161, 161, 59) + platform(200, 131, 161, 59, c=VI)
    for i, (x, y) in enumerate([(64, 109), (130, 76), (203, 43), (274, 76), (337, 109), (205, 133)]):
        g += glowline(f"M200 174L{x} {y+46}V{y}", [CY, VI][i % 2]) + icon(
            ["flask", "cap", "code", "play", "cart", "graph"][i], x, y
        )
    g += flare(200, 174, 6)
    return g


def draw_rollout():
    g = ""
    for j in range(5):
        x = 53 + j * 73
        y = 189 - j * 36
        g += (
            path(f"M{x-27} {y}v{213-y}h54V{y}", SK, 1, GLASS, 0.65)
            + platform(x, y, 33, 14, c=VI)
            + li(["flask", "coin", "plate", "wave", "gear"][j], x, y - 25, 25, ICE, 1.8)
        )
    g += glowline("M31 215L370 50", CY)
    return g


def draw_leadership():
    g = ""
    g = path("M200 43L72 187H328Z", SK, 1.7, GLASS) + path("M200 43V140L72 187M200 140L328 187", VI, 2)
    for x, y, ic in [(200, 50, "flask"), (74, 177, "code"), (326, 177, "graph")]:
        g += dial(x, y, 43) + li(ic, x, y, 41, ICE, 2)
    g += flare(200, 140, 7)
    return g


def draw_jurisdictions():
    g = ""
    g = (
        mesh(203, 119, 96, 96, 18)
        + glowline("M46 135Q126 -30 350 114")
        + glowline("M46 135Q192 274 350 114", VI)
    )
    for x, y, txt in [(59, 147, "US"), (338, 87, "KZ")]:
        g += (
            box(x - 32, y - 24, 64, 48, ICE, INK)
            + T(x, y + 7, txt, 21, CY, 700, "middle")
            + flare(x, y - 24, 3)
        )
    return g


def draw_reporting():
    g = ""
    for i in range(4):
        x = 35 + 84 * i
        g += box(x, 44, 74, 137, VI, GLASS if i == 1 else INK, 5, 1 if i == 1 else 0.55) + T(
            x + 37, 78, "Q" + str(i + 1), 22, ICE, 700, "middle"
        )
        if i == 1:
            g += sheet(x + 37, 122, 54, 68, -6, "graph") + flare(x + 37, 181)
    g += glowline("M24 198H376")
    return g


def draw_archive():
    g = ""
    for j in range(9):
        x = 65 + 122 * (j % 3)
        y = 40 + 76 * (j // 3)
        g += box(x - 48, y - 29, 96, 58, SK, GLASS) + li(
            ["graph", "link", "chart", "flask", "cap", "gear", "page", "coin", "map"][j],
            x,
            y,
            35,
            CY if j % 2 == 0 else VI,
            1.6,
        )
    g += glowline("M7 9H369V224H7V9")
    return g


def draw_research_ip():
    g = ""
    g = (
        sheet(118, 108, 128, 167, -10, "flask")
        + sheet(273, 125, 124, 165, 12, "pencil", VI)
        + glowline("M113 109L279 124", VI)
        + icon("link", 200, 117, 29)
    )
    return g


def draw_bibliography():
    g = ""
    for j in range(8):
        g += sheet(
            64 + j * 38,
            114 - 22 * sin(j * pi / 7),
            67,
            104,
            (j - 3.5) * 7,
            ["moon", "graph", "page", "wave"][j % 4],
            (CY, VI)[j % 2],
        )
    g += glowline("M25 165Q196 231 374 165") + flare(200, 198)
    return g


def draw_papers():
    g = ""
    for j, x in enumerate((74, 200, 326)):
        g += sheet(x, 113, 104, 154, 0, ("wave", "graph", "leaf")[j], (CY, VI, RO)[j]) + T(
            x, 216, "00" + str(j + 1), 17, ICE, 700, "middle"
        )
    g += glowline("M24 170H376")
    return g


def draw_field():
    g = ""
    for side in (1, -1):
        for j in range(-9, 10):
            g += stroke(
                [
                    (195 + 7 * i + 3 * side * j, 84 + (i * i - j * j) * 0.19 + side * i * j * 0.31)
                    for i in range(-18, 19)
                ],
                (VI, CY)[side == 1],
                1,
                o=0.6,
            )
    for i, x in enumerate((78, 197, 316)):
        g += icon(["drop", "rings", "leaf"][i], x, 190, 23) + flare(x, 156, 2)
    return g


def draw_detector():
    g = ""
    g = (
        path("M23 117Q100 12 197 117Q103 222 23 117Z", ICE, 2, GLASS)
        + dial(112, 117, 45)
        + oval(112, 117, 20, c=CY, f=INK)
        + flare(104, 107)
    )
    for j in range(8):
        g += (
            path(f"M186 117L327 {42+21*j}", SK, 1, dash="2 6")
            + box(327, 35 + 21 * j, 26, 14, CY, GLASS, 2)
            + flare(220 + 9 * j, 117 + (j - 3.5) * (34 + 9 * j) / 7, 2)
        )
    g += path("M321 27H364V206H321", VI, 2)
    return g


def draw_sightings():
    g = ""
    g = (
        dial(198, 118, 102)
        + path("M196 18V218M98 118H300", SK, 1)
        + path("M40 192L226 83L358 194", VI, 1.6, "none", 1, "4 5")
    )
    g += (
        glowline("M40 192L198 118L358 194")
        + icon("eye", 40, 192)
        + icon("eye", 358, 194)
        + flare(198, 118)
        + oval(226, 83, 9, c=RO)
    )
    return g


def draw_river():
    g = ""
    for i in range(12):
        g += path(f"M20 {18+i*17} Q100 {52+i*18} 166 {24+i*17}T375 {26+i*16}", SK, 1, o=0.54)
    g += path("M212 5L190 65L226 108L176 158L212 228", VI, 2, dash="4 5") + glowline(
        "M24 158C102 -9 252 243 374 81", CY, 6
    )
    for x, y, ic in [(73, 57, "drop"), (178, 169, "leaf"), (289, 54, "wave")]:
        g += icon(ic, x, y, 19)
    return g


def draw_interview():
    g = ""
    g = box(58, 23, 66, 117, ICE, GLASS, 32) + path(
        "M45 93V110A46 46 0 0 0 137 110V93M91 156V200M58 200H124", CY, 4
    )
    for i in range(8):
        g += path(f"M66 {47+i*9}h22m7 0h21", SK, 2)
    for j in range(26):
        x = 144 + j * 5
        h = 6 + abs(38 * sin(j * 0.6) * sin(j * 0.23))
        g += path(f"M{x} {109-h}v{2*h}", [CY, SK, VI][j // 9], 2)
    g += sheet(326, 110, 94, 132, 6, "chat", VI) + glowline("M155 179H321V162")
    return g


def draw_distribution():
    g = ""
    for j, c in enumerate([CY, SK, VI, RO]):
        g += glowline(f"M180 117L333 {34+j*55}", c, 2) + icon(
            ["page", "chat", "play", "cap"][j], 346, 34 + j * 55, 16, c
        )
    g += (
        path("M114 176L181 38L254 176Z M181 38L190 150L114 176M190 150L254 176", ICE, 2, GLASS, 0.82)
        + glowline("M58 117H180")
        + sheet(48, 117, 58, 87, -8, "graph")
        + flare(178, 117, 6)
    )
    return g


def draw_storyboard():
    g = ""
    for j in range(3):
        x = 22 + 119 * j
        y = 40 + 23 * (j - 1) ** 2
        g += (
            box(x, y, 113, 131, VI, INK)
            + box(x + 7, y + 19, 99, 94, SK)
            + li(["flask", "play", "eye"][j], x + 57, y + 65, 52, ICE, 2)
        )
        for t in [6, 119]:
            for i in range(7):
                g += box(x + 6 + i * 15, y + t, 10, 6, SK, SK, 1)
    g += glowline("M18 208Q200 173 380 208", RO)
    return g


def draw_courses():
    g = ""
    for i in range(14):
        x = 27 + i * 25
        h = 127 + 22 * sin(i * 0.67)
        g += box(x, 189 - h, 19, h, CY if i < 4 else VI, GLASS if i < 4 else INK, 3) + path(
            f"M{x+4} 167h11m-11 6h11M{x+5} {199-h}v31", SK, 2
        )
    g += path("M17 194H381", CY, 2) + icon("cap", 269, 106, 48) + flare(125, 188)
    return g


def draw_roles():
    g = ""
    g = dial(200, 117, 75) + li("person", 200, 117, 58, ICE)
    for j, (x, y) in enumerate(radial(16, 200, 118, 163, 99)):
        g += oval(x, y, 8, c=CY if j % 2 else VI, f=GLASS, w=2)
    for x, y, ic in [(86, 70, "cap"), (305, 71, "flask"), (85, 166, "code"), (307, 166, "brush")]:
        g += glowline(f"M200 117L{x} {y}", VI) + icon(ic, x, y)
    g += icon("person", 200, 117, 36)
    return g


def draw_record():
    g = ""
    for j in range(3):
        x = 130 + j * 63
        y = 68 + j * 43
        g += platform(x, y, 113, 44, c=[CY, VI, RO][j]) + li(
            ["moon", "pencil", "person"][j], x, y - 4, 38, ICE, 2
        )
    g += glowline("M18 69L130 113L193 157L256 198L369 154") + flare(256, 198)
    return g


def draw_forecast():
    g = ""
    g = sheet(105, 106, 138, 162, -5, "moon") + sheet(300, 106, 133, 162, 4, "globe", VI)
    g += (
        glowline("M18 202H379l-13 -8M379 202l-13 8")
        + path("M200 9V215", VI, 1, dash="2 4")
        + dial(200, 111, 44)
        + path("M200 90V110L220 120", ICE, 3)
        + flare(200, 111)
    )
    for i in range(28):
        g += path(f"M{22+i*12} 202v{10 if i%4==0 else 5}", CY, 1)
    return g


def draw_licence():
    g = ""
    g = sheet(76, 118, 99, 143, -7, "brush")
    for j, ic in enumerate(["key", "doc2", "link"]):
        y = 40 + j * 78
        g += glowline(f"M140 118C222 118 205 {y} 290 {y}", [CY, VI, RO][j]) + icon(ic, 310, y, 26)
    g += icon("person", 141, 118, 25) + flare(203, 118, 3)
    return g


def draw_contribution():
    g = ""
    g = icon("person", 62, 116, 35) + glowline("M94 116H155")
    for j, ic in enumerate(["moon", "pencil", "wave"]):
        y = 51 + j * 65
        g += (
            box(151, y - 25, 209, 52, SK, GLASS, 9)
            + li(ic, 182, y, 34, ICE)
            + path(f"M210 {y-7}h90m-90 14h62", VI, 2)
            + path(f"M323 {y}h18m-9 -9v18", CY, 2)
        )
    g += flare(151, 116)
    return g


def draw_synchrony():
    g = ""
    for j, x in enumerate((69, 200, 331)):
        g += dial(x, 58, 38) + li("person", x, 58, 38, ICE, 1.8) + path(f"M{x} 96V210", VI, 1, dash="2 5")
    for j, c in enumerate((CY, VI, RO)):
        g += wave(26, 125 + 32 * j, 350, 17, 4, 0.4 * j, c)
    g += box(181, 101, 38, 116, ICE, "none", 3) + flare(200, 125, 3)
    return g


def draw_assessors():
    g = ""
    g = box(28, 42, 182, 145, VI, INK) + box(37, 51, 164, 127, SK)
    for j in range(7):
        g += oval(116, 111, 69 - j * 9, 34 - j * 4, [CY, VI][j % 2], o=0.85)
    g += oval(116, 111, 28, c=CY, f=GLASS) + flare(116, 111, 6)
    for j, y in enumerate((44, 118, 192)):
        g += (
            path(f"M204 115L288 {y}", VI, 1.6)
            + icon("person", 291, y, 21, [CY, SK, RO][j])
            + path(f"M318 {y}H365", CY, 1, dash="3 3")
        )
    return g


def draw_campaigns():
    g = ""
    g = path("M46 194H362M46 204H362", SK, 2)
    for j, ic in enumerate(["gem", "brush", "wave", "star", "code"]):
        x = 58 + 70 * j
        y = [74, 131, 57, 116, 69][j]
        g += (
            path(f"M{x} {y}V194", SK, 1.5, dash="3 5")
            + oval(x, 194, 5, c=CY)
            + icon(ic, x, y, 25, [CY, VI, RO][j % 3])
        )
    g += T(200, 226, "2027", 16, ICE, 700, "middle")
    return g


def draw_paired_crystals():
    g = ""
    for x, c in [(107, CY), (293, VI)]:
        g += oval(x, 186, 79, 22, c, GLASS) + crystal(x, 106, 0.89)
        for j in range(3):
            g += oval(x, 171 - j * 14, 72 - j * 6, 18, c, o=0.6)
    g += path("M200 19V218", ICE, 1, dash="3 6") + icon("question", 200, 105, 17)
    return g


def draw_breathing():
    g = ""
    g = path(
        "M82 15Q95 38 53 47L24 63L44 136L60 154L51 214H173L164 154L180 136L201 63L169 47Q128 38 143 15",
        SK,
        1.6,
        GLASS,
    )
    for x in [94, 130]:
        g += oval(x, 97, 15, 35, VI, GLASS)
    for j, y in enumerate((93, 154)):
        c = [CY, RO][j]
        g += (
            box(45 + j * 9, y - 7, 136 - j * 18, 16, c, INK)
            + flare(161 - j * 5, y)
            + path(f"M169 {y}H229", c)
            + wave(225, y, 155, 25, 2, j * 0.4, c)
        )
    g += path("M228 42V194H380", SK, 1)
    return g


def draw_gesture():
    g = ""
    # Schematic opposition of thumb and fingertips.
    g = path(
        "M86 212L81 177Q34 131 28 98Q31 84 46 93L76 125L60 49Q61 34 73 41L101 108L92 23Q95 10 107 17L124 101L128 30Q137 17 144 30L147 107L163 58Q174 47 181 60L174 147Q177 168 151 191L149 213Z",
        CY,
        2,
        GLASS,
    )
    for j, (x, y) in enumerate([(35, 98), (68, 46), (101, 23), (136, 34), (173, 62)]):
        g += path(f"M{x} {y}Q117 139 118 159", SK, 1) + flare(x, y, 3)
    g += (
        path("M35 98Q-3 8 101 23", RO, 1.5, dash="4 5")
        + mesh(288, 87, 69, 64, 10)
        + wave(208, 181, 164, 24, 3, 0, CY)
        + wave(208, 195, 164, 13, 5, 0.2, VI)
        + icon("question", 202, 100, 16)
    )
    return g


def draw_fibres():
    g = ""
    for j in range(20):
        y = 34 + j * 8
        g += path(f"M24 {y}C116 {y-53} 198 {y+47} 374 {y}", [CY, SK, VI, RO][j % 4], 1.4, o=0.75)
    for j in range(20):
        x = 173 + j * 10
        g += path(f"M{x} 32q-22 41 0 81t0 81", ICE, 1, o=0.6)
    g += path("M15 191Q76 186 88 108T158 12M74 151L23 105M86 123L133 87M104 57L53 32", CY, 2.4)
    for x, y in [(23, 105), (133, 87), (53, 32), (158, 12)]:
        g += flare(x, y, 4)
    return g


def draw_nutrition():
    g = ""
    for j in range(30):
        y = 19 + j * 6.8
        r = 32 * cos(j * 0.4)
        g += path(f"M{67-r} {y}h{r*2}", VI, 1) + oval(67 + r, y, 3, c=CY, f=CY) + oval(67 - r, y, 3, c=RO, f=RO)
    g += dial(280, 118, 98) + oval(280, 118, 63, c=SK, f=INK)
    for x, y, ic in [(261, 97, "leaf"), (304, 107, "drop"), (273, 145, "rings")]:
        g += icon(ic, x, y, 18)
    g += path("M109 118H177", SK, 1.3, dash="2 4") + icon("question", 145, 118, 14)
    return g


def draw_payment():
    g = ""
    for j, ic in enumerate(["cart", "code", "brush", "key"]):
        y = 35 + j * 55
        d = f"M58 {y}H126L212 118H299"
        g += (glowline(d, CY) if j < 2 else path(d, VI, 1.6, dash="3 6")) + icon(ic, 54, y, 19)
    g += dial(305, 118, 65) + li("coin", 305, 118, 54, ICE, 2) + flare(212, 118)
    return g


def draw_catalogue_status():
    g = ""
    for j, (n, c) in enumerate(zip([4, 3, 11, 20], [CY, SK, VI, RO])):
        x = 57 + 95 * j
        for i in range(n):
            g += box(x - 29, 179 - i * 8, 58, 5, c, c if j < 2 else INK, 2, 0.92)
        g += T(x, 212, str(n), 21, ICE, 700, "middle")
    g += path("M17 191H382", SK, 1.5)
    return g


def draw_loops():
    g = ""
    for j, (x, y) in enumerate(radial(8, 200, 118, 154, 90)):
        c = [CY, SK, VI, RO][j % 4]
        g += path(
            f"M200 118Q{200+(y-118)*.9} {118-(x-200)*.57} {x:g} {y:g}L200 118", c, 1.4, "none", 0.8, "4 4"
        )
    g += (
        stages(
            [
                (n, x, y)
                for n, (x, y) in zip(
                    ["gem", "page", "play", "wave", "gear", "eye", "cart", "pencil"],
                    radial(8, 200, 118, 154, 90),
                )
            ]
        )
        + dial(200, 118, 44)
        + li("flask", 200, 118, 39, ICE)
    )
    return g


def draw_chains():
    g = ""
    for j in range(7):
        y = 87 + 55 * sin(j * 0.68)
        x = 50 + j * 50
        u = wrap(
            box(-37, -15, 74, 30, CY if j < 5 else VI, INK, 15) + box(-32, -10, 64, 20, VI, GLASS, 10),
            x,
            y,
            1,
            38 * cos(j * 0.68),
        )
        g += u
    g += glowline("M39 180Q212 258 368 116", VI) + li("link", 180, 62, 59, ICE)
    return g


def draw_products():
    g = ""
    for j, (x, y) in enumerate(radial(9, 200, 117, 158, 91)):
        g += path(f"M200 117L{x:g} {y:g}", VI, 1.4, dash="2 4") + icon(
            ["cap", "play", "page", "brush", "gem", "wave", "leaf", "person", "key"][j], x, y, 17
        )
    g += platform(200, 115, 87, 48, "cart") + flare(200, 163)
    return g


def draw_research_paths():
    g = ""
    for j, ic in enumerate(["gear", "drop", "leaf", "wave"]):
        y = 32 + 56 * j
        c = [CY, SK, VI, RO][j]
        g += (
            icon(ic, 40, y, 17, c)
            + glowline(f"M61 {y}H211L281 {118+(y-118)*.45}", c)
            + path(f"M282 {118+(y-118)*.45}L351 118", c, dash="3 5")
        )
    for x in [123, 206, 280]:
        g += path(f"M{x} 20V215", SK, 1, dash="2 6")
    g += icon("question", 353, 118, 22)
    return g


def draw_collaboration():
    g = ""
    pts = radial(5, 200, 120, 142, 90)
    for i, (x, y) in enumerate(pts):
        g += stroke([(200, 120), (x, y), pts[(i + 1) % 5]], VI, 1.4, GLASS, 0.62)
    g += stages([(n, x, y) for n, (x, y) in zip(["cap", "flask", "gear", "play", "globe"], pts)]) + icon(
        "link", 200, 120, 32
    )
    return g


def draw_funding():
    g = ""
    for j, ic in enumerate(["heart", "person", "globe", "gear", "flask", "key", "play"]):
        x = 34 + 55 * j
        y = 36 + 17 * abs(j - 3)
        c = [CY, SK, VI, RO][j % 4]
        d = f"M{x} {y+20}C{x} 154 199 109 199 183"
        g += (glowline(d, c, 2.6) if not j else path(d, c, 1.7, dash="3 5")) + icon(ic, x, y, 16, c)
    g += platform(200, 183, 88, 34, "flask") + flare(200, 151)
    return g


def draw_history():
    g = ""
    for i in range(9):
        x = 38 + i * 40
        y = 74 + 86 * (i % 2)
        g += (
            path(f"M{x} {y}V117", SK, 1.5)
            + icon(["gear", "drop", "chat", "leaf", "page", "link", "brush", "globe", "play"][i], x, y, 17)
            + flare(x, 117, 2)
        )
    g += glowline("M18 117H380") + T(22, 208, "2017", 16, SK, 700) + T(330, 208, "2026", 16, VI, 700)
    return g


def draw_markets():
    g = ""
    g = dial(188, 118, 91) + brass(188, 118, 76, 34)
    for i, (x, y) in enumerate(radial(9, 188, 118, 163, 99, 0)):
        g += icon(["leaf", "flask", "rings", "drop", "wave", "code", "heart", "plate", "gear"][i], x, y, 14)
    return g


def draw_valuation():
    g = ""
    for j, ic in enumerate(["code", "flask", "gear", "cart"]):
        x = 53 + j * 97
        g += (
            oval(x, 110, 43, 78, SK, GLASS)
            + oval(x + 4, 110, 34, 73, CY, o=0.55)
            + li(ic, x, 110, 40, ICE, 1.7)
            + path(f"M{x-23} 203h46", VI, 2)
        )
    g += path("M8 110H392", CY, 1, o=0.38, dash="3 6")
    return g


def draw_scenarios():
    g = ""
    g = platform(201, 162, 158, 55, "chart")
    for j, (x, y) in enumerate([(91, 143), (160, 116), (235, 99), (310, 74)]):
        g += platform(x, y, 49, 20, ["code", "page", "flask", "gear"][j], CY if j == 0 else VI) + path(
            f"M{x} {y+30}V188", SK, 1.4, dash="3 5"
        )
    g += glowline("M61 98L318 17", RO)
    return g


def draw_identity():
    g = ""
    for j, ic in enumerate(["cap", "brush", "page", "cart", "flask"]):
        x = 58 + j * 71
        g += glowline(f"M{x} 54V83L200 119", SK) + icon(ic, x, 39, 18)
    g += (
        oval(145, 153, 41, c=CY, f=GLASS, w=4)
        + oval(145, 153, 21, c=VI, w=2)
        + path("M184 144H336V184H311V165H287V179H268V163H184Z", CY, 2, GLASS)
        + flare(200, 144)
    )
    return g


def draw_mission():
    g = ""
    # Exploded prototype view: alternative build plans open to review.
    for j in range(3):
        y = 53 + j * 58
        g += platform(177, y, 123, 43, ["gear", "code", "graph"][j], [CY, SK, VI][j]) + path(
            f"M54 {y}V181M300 {y}V181", VI, 1, dash="3 6"
        )
    g += glowline("M300 111H353V162") + icon("person", 353, 173, 22) + icon("eye", 353, 59, 22)
    return g


def draw_contracts():
    g = ""
    g = box(29, 47, 150, 141, SK) + box(222, 47, 150, 141, VI)
    for i in range(29):
        a = 6 + abs(sin(i * 0.45) * sin(i * 0.24) * 39)
        g += path(f"M{48+i*4} {118-a}v{a*2}", CY, 2.4)
    pts = radial(5, 296, 119, 49)
    for j, (x, y) in enumerate(pts):
        g += stroke([pts[(j + 2) % 5], (x, y)], SK, 1.6) + flare(x, y, 3)
    g += icon("code", 296, 119, 16) + glowline("M104 188V208H296V188")
    return g


def draw_archives():
    g = ""
    g = platform(200, 165, 162, 52, "shelf")
    for j, x in enumerate(range(72, 350, 65)):
        y = 33 + 18 * abs(j - 2)
        g += sheet(
            x, y + 37, 55, 82, 6 * (j - 2), ["flask", "page", "cap", "gear", "graph"][j], CY if j % 2 else VI
        ) + path(f"M{x} {y+85}V156", SK, 1, dash="2 5")
    return g


def draw_clusters():
    g = ""
    # Component clusters are illustrative; the adjacent fact strip carries actual counts.
    for j, (x, y) in enumerate(radial(6, 200, 118, 135, 71, 0)):
        g += path(f"M{x:g} {y:g}L200 118", VI, 2)
        for i, (a, b) in enumerate(radial(7 + j, x, y, 45, 31)):
            g += stroke([(x, y), (a, b)], SK, 1.1) + oval(a, b, 3, c=CY, f=SK)
        g += flare(x, y, 4)
    g += icon("graph", 200, 118, 30)
    return g


def draw_provenance():
    g = ""
    g = sheet(91, 115, 121, 161, -4, "chart") + sheet(307, 115, 121, 161, 4, "page", VI)
    for j in range(3):
        g += glowline(f"M120 {124+14*j}H195L230 {105+20*j}H280", [SK, CY, RO][j])
    g += dial(198, 134, 42) + li("link", 198, 134, 39, ICE)
    return g


def draw_redirect():
    g = ""
    for j, (x, h) in enumerate([(73, 112), (320, 154)]):
        g += sheet(x, 118, 96, h, 0, "doc2", CY if not j else VI)
    g += (
        glowline("M70 134C135 134 132 57 202 57S258 146 319 146L304 131M319 146L303 157")
        + icon("link", 197, 57, 18)
        + flare(70, 134)
    )
    return g


def draw_priorities():
    g = ""
    for j in range(17):
        x = 27 + 10 * j
        g += path(f"M{x} 52L{x+25} 28V163L{x} 187Z", SK, 1.1, GLASS)
    g += glowline("M165 87Q223 87 242 111") + dial(274, 110, 57) + li("eye", 274, 110, 55, ICE)
    for i, n in enumerate((6, 5, 3)):
        for j in range(n):
            g += oval(252 + 23 * i, 192 - j * 8, 4, c=[CY, VI, RO][i], f=GLASS)
    return g


def draw_specification():
    g = ""
    for i in range(8):
        g += wrap(oval(0, -41, 24, 53, VI, GLASS, 0.7), 200, 117, 1, 45 * i)
    g += dial(200, 117, 39) + li("flask", 200, 117, 40, ICE)
    for x in (52, 348):
        for i in range(14):
            g += path(f"M{x} {44+11*i}h{16 if i%3==0 else 6}", SK, 1)
    return g


def draw_build():
    g = ""
    for j, y in enumerate((47, 110, 173)):
        g += (
            box(32, y - 22, 190, 48, [CY, SK, VI][j])
            + li(["code", "graph", "page"][j], 63, y + 2, 30, ICE)
            + path(f"M91 {y-5}h109m-109 13h78", SK, 2)
        )
        g += glowline(f"M222 {y}Q261 {y} 293 110", VI)
    g += dial(312, 110, 52) + li("check", 312, 110, 53, ICE)
    return g


def draw_memory():
    g = ""
    for i, (x, y) in enumerate(radial(9, 201, 117, 145, 95)):
        g += stroke([(61, 117), (x, y), (342, 117)], SK, 1, o=0.62) + flare(x, y, 4)
    g += (
        icon("person", 61, 117, 24)
        + icon("code", 342, 117, 24)
        + dial(200, 117, 51)
        + li("shelf", 200, 117, 47, ICE)
    )
    return g


DRAW = {
    "outreach": draw_outreach,
    "perception": draw_perception,
    "evidence": draw_evidence,
    "readiness": draw_readiness,
    "junction": draw_junction,
    "architecture": draw_architecture,
    "rollout": draw_rollout,
    "leadership": draw_leadership,
    "jurisdictions": draw_jurisdictions,
    "reporting": draw_reporting,
    "archive": draw_archive,
    "research_ip": draw_research_ip,
    "bibliography": draw_bibliography,
    "papers": draw_papers,
    "field": draw_field,
    "detector": draw_detector,
    "sightings": draw_sightings,
    "river": draw_river,
    "interview": draw_interview,
    "distribution": draw_distribution,
    "storyboard": draw_storyboard,
    "courses": draw_courses,
    "roles": draw_roles,
    "record": draw_record,
    "forecast": draw_forecast,
    "licence": draw_licence,
    "contribution": draw_contribution,
    "synchrony": draw_synchrony,
    "assessors": draw_assessors,
    "campaigns": draw_campaigns,
    "paired_crystals": draw_paired_crystals,
    "breathing": draw_breathing,
    "gesture": draw_gesture,
    "fibres": draw_fibres,
    "nutrition": draw_nutrition,
    "payment": draw_payment,
    "catalogue_status": draw_catalogue_status,
    "loops": draw_loops,
    "chains": draw_chains,
    "products": draw_products,
    "research_paths": draw_research_paths,
    "collaboration": draw_collaboration,
    "funding": draw_funding,
    "history": draw_history,
    "markets": draw_markets,
    "valuation": draw_valuation,
    "scenarios": draw_scenarios,
    "identity": draw_identity,
    "mission": draw_mission,
    "contracts": draw_contracts,
    "archives": draw_archives,
    "clusters": draw_clusters,
    "provenance": draw_provenance,
    "redirect": draw_redirect,
    "priorities": draw_priorities,
    "specification": draw_specification,
    "build": draw_build,
    "memory": draw_memory,
}


def scene(k):
    return base() + "<g stroke-linecap='round' stroke-linejoin='round'>" + DRAW[k]() + "</g>"
