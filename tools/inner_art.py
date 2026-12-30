"""Scenes of the pages behind the doors, one per page, each in a box 400 x 236. Used by build_inner.py; the name stands in docs/data/doors.json."""
from sections_art import *
from sections_art import sc_catalogue, sc_desks, sc_proof
G.update({"moon": "M31 8a17 17 0 1 0 9 24A14 14 0 0 1 31 8z", "brush": "M39 7L22 25M39 7l3 3-17 18M22 25q-7 0-8 7-1 6-6 7 14 4 18-6 1-4-1-5z", "star": "M24 6l5 12 13 1-10 8 3 13-11-7-11 7 3-13-10-8 13-1z", "in": "M41 24H17M26 14L16 24l10 10M8 9v30", "out": "M7 24h24M22 14l10 10-10 10M40 9v30",
          "leaf": "M9 40Q8 12 40 8q2 30-24 28M9 40Q18 26 30 18", "drop": "M24 6q14 17 14 24a14 14 0 0 1-28 0Q10 23 24 6z", "tent": "M6 40L24 9l18 31zM24 9v0M18 40l6-13 6 13", "wave": "M5 26q5-14 10 0t10 0 10 0 8-3", "plate": "M24 9a15 15 0 1 0 .1 0M24 17a7 7 0 1 0 .1 0"})
GROUND = "<rect x='-400' y='226' width='1000' height='30' fill='#1a1445'/>"
def med(x, y, ic, col, r=20, dash=""): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='#141b4a' stroke='{col}' stroke-width='2.4' stroke-dasharray='{dash}'/>" + li(ic, x, y, r * 1.25, "#fff", 2.2)
def dots(d, col, w=2.4): return f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{w}' stroke-dasharray='1 6' stroke-linecap='round'/>"
def line(d, col, w=3, f="none", o=1): return f"<path d='{d}' fill='{f}' stroke='{col}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round' opacity='{o}'/>"

def sc_catalogue(c, draw=sc_catalogue): return draw(c).replace("Dream No. 1", "Dream 1")   # the longer name runs under the hole of the card
def sc_tea(c):
    g = GROUND + "<ellipse cx='200' cy='220' rx='104' ry='11' fill='#4c3fa8'/><path d='M136 150q2 62 42 66h44q40-4 42-66z' fill='#e8edf7'/>" + line("M263 160q34-4 30 20-4 22-42 20", "#e8edf7", 9) + "<ellipse cx='200' cy='150' rx='64' ry='13' fill='#c7d5ee'/><ellipse cx='200' cy='151' rx='55' ry='9' fill='#b4622d'/>"
    for x, y, ic, col, sx in ((66, 78, "flask", "#34d399", 168), (152, 38, "cap", "#fbbf24", 188), (246, 34, "moon", "#a78bfa", 210), (334, 74, "coin", "#facc15", 232)):
        g += dots(f"M{sx} 138C{sx} {y+60} {x} {y+66} {x} {y+26}", col) + med(x, y, ic, col, 24)
    return g
def sc_metro(c):
    g = line("M200 118H120L74 60M200 118H282L332 60M74 60V184", "#34d399", 6) + dots("M74 184H200V118M332 60V184H200", "#94a3b8", 4.5)
    for x, y, ic, col in ((74, 60, "cap", "#fbbf24"), (332, 60, "page", "#38bdf8"), (74, 184, "moon", "#a78bfa"), (200, 194, "chart", "#94a3b8"), (332, 184, "cart", "#94a3b8")): g += med(x, y, ic, col, 24)
    return g + med(200, 112, "flask", "#34d399", 34)
def sc_street(c):
    roof = lambda x, col: f"<path d='M{x-6} 132l42-34 42 34z' fill='{col}'/>"
    win = lambda x, col: "".join(f"<rect x='{x+a}' y='{b}' width='16' height='18' rx='2' fill='{col}'/>" for a in (12, 44) for b in (144, 176))
    g = GROUND + "<rect x='14' y='130' width='72' height='96' fill='#3b4a94'/>" + roof(14, "#34d399") + win(14, "#fde68a") + "<rect x='112' y='130' width='72' height='96' fill='#2a2f6b'/>" + roof(112, "#38bdf8") + win(112, "#141b4a")
    g += line("M212 226V132h72v94M212 162h72M212 194h72M248 132v94M206 132l42-34 42 34", "#c4b5fd", 3.4) + line("M296 226V34M296 50H196M296 34l-28 16M296 34l22 16h-22", "#fbbf24", 4) + line("M216 50v34", "#fbbf24", 2) + "<rect x='204' y='84' width='24' height='9' fill='#c4b5fd'/>"
    return g + f"<path d='M318 226V132h72v94M312 132l42-34 42 34' fill='none' stroke='#a5b4ce' stroke-width='3' stroke-dasharray='2 7' stroke-linecap='round'/>" + line("M354 226v-52", "#c7d5ee", 3) + "<path d='M354 174l24 8-24 9z' fill='#ef4a6b'/>"
def sc_tree(c):
    g = "<rect x='-400' y='168' width='1000' height='90' fill='#241c5c'/><path d='M186 170q6-60-2-100h32q-8 40-2 100z' fill='#8a5a34'/>" + line("M188 168Q150 176 118 206M200 168v44M212 168q38 8 70 38", "#a0673f", 7)
    B = ((70, 96, "cap", "#fbbf24"), (112, 38, "play", "#38bdf8"), (196, 26, "brush", "#f472b6"), (284, 40, "code", "#22d3ee"), (330, 98, "cart", "#fb923c"), (200, 84, "moon", "#a78bfa"))
    for x, y, ic, col in B: g += line(f"M200 132Q{(x+200)//2} {y+34} {x} {y}", "#8a5a34", 6)
    for x, y, ic, col in B: g += f"<circle cx='{x-9}' cy='{y+8}' r='27' fill='#166534' opacity='.8'/><circle cx='{x+10}' cy='{y-4}' r='28' fill='#15803d' opacity='.8'/>" + med(x, y, ic, col, 20)
    return g + med(110, 208, "flask", "#34d399", 18) + med(200, 212, "flask", "#34d399", 18) + med(290, 208, "flask", "#34d399", 18)
def sc_lands(c):
    doc = lambda x, y, col: f"<g transform='translate({x} {y})'><rect width='58' height='72' rx='5' fill='#e8edf7'/><path d='M10 14h38M10 26h38M10 38h22' stroke='#64748b' stroke-width='4' stroke-linecap='round'/><circle cx='42' cy='56' r='11' fill='{col}'/></g>"
    g = "<path d='M-400 236V206H40q90-22 140 30z' fill='#b98a4a'/><path d='M200 236q70-60 400-34v34z' fill='#3f6b3a'/><path d='M150 236q26-10 60 0z' fill='#0e4a7a'/>" + line("M44 210Q50 150 66 118", "#8a5a34", 9)
    for a, b in ((14, 104), (30, 76), (72, 74), (108, 96), (106, 124)): g += line(f"M66 118Q{(66+a)//2} {min(b, 100)-8} {a} {b}", "#22c55e", 7)
    g += "<path d='M296 212v-32q34-34 78 0v32z' fill='#e9e5ff'/><path d='M296 182q38-40 78 0z' fill='#c4b5fd'/><path d='M326 212v-24h18v24z' fill='#7c2d12'/>" + line("M296 194h78", "#a78bfa", 3)
    return g + dots("M166 58Q216 14 272 52", "#c7d5ee", 3) + doc(132, 62, "#38bdf8") + doc(246, 58, "#fbbf24") + T(161, 158, L("Флорида", "Florida"), 16, "#fff", 700, "middle") + T(277, 154, L("Казахстан", "Kazakhstan"), 16, "#fff", 700, "middle")
def sc_trail(c):
    g = "<path d='M-60 236L120 96 200 150 300 40 460 236z' fill='#2a2468'/><path d='M300 40l-26 28 16 10 14-12 14 14 12-10z' fill='#e8edf7'/>" + GROUND + dots("M20 218Q90 214 96 186T176 176T214 132T268 124T300 62", "#fde68a", 4)
    for i, (x, y) in enumerate(((22, 216), (98, 184), (180, 172), (236, 126), (300, 46))):
        g += line(f"M{x} {y}v-40", "#c7d5ee", 3) + (f"<path d='M{x} {y-40}l28 9-28 10z' fill='#34d399'/>" if i == 0 else f"<path d='M{x} {y-40}l28 9-28 10z' fill='#1b1547' stroke='#a5b4ce' stroke-width='2' stroke-dasharray='2 4'/>")
    return g + "<path d='M36 220l20-30 20 30z' fill='#fb923c'/><path d='M50 220l6-13 6 13z' fill='#0b1430'/>"
def sc_album(c):
    g = line("M-10 34Q200 74 410 26", "#c7d5ee", 2.4)
    P_ = (line("M12 44l14-16 14 8 20-24", "#5b4bd0", 4), "".join(f"<rect x='{12+i*13}' y='{40-h}' width='9' height='{h}' fill='#0ea5e9'/>" for i, h in enumerate((12, 24, 18, 30))), "<circle cx='36' cy='28' r='17' fill='#f472b6'/><path d='M36 28V11a17 17 0 0 1 16 23z' fill='#7c3aed'/>", line("M14 16h20v24h24M34 28h24", "#16a34a", 4))
    for i, (x, y, r) in enumerate(((14, 44, -5), (112, 58, 3), (210, 54, -3), (306, 40, 5))):
        g += f"<g transform='translate({x} {y}) rotate({r} 40 0)'><rect width='84' height='96' rx='3' fill='#f8fafc'/><rect x='6' y='6' width='72' height='58' fill='#dbe4f7'/><g transform='translate(6 6)'>{P_[i]}</g><path d='M16 80h52' stroke='#94a3c8' stroke-width='4' stroke-linecap='round'/><rect x='37' y='-9' width='10' height='20' rx='3' fill='#fbbf24'/></g>"
    return g + GROUND + "<rect x='132' y='182' width='136' height='34' rx='8' fill='#141b4a' stroke='#fbbf24' stroke-width='2'/>" + T(200, 205, L("2 квартал 2026", "Q2 2026"), 16.500, "#fde68a", 700, "middle")
def sc_markers(c):
    bars = lambda R, base: "".join(f"<rect x='{x}' y='{y}' width='{w}' height='9' rx='4.500' fill='{f or base}'/>" for x, y, w, f in R)
    g = GROUND + "<g transform='translate(14 24)'><rect width='134' height='188' rx='9' fill='#2a1f66' stroke='#a78bfa' stroke-width='2'/>" + whale(26, 10, .37) + bars(((14, 66, 60, 0), (80, 66, 40, "#fbbf24"), (14, 86, 104, 0), (14, 106, 44, "#34d399"), (64, 106, 52, 0), (14, 126, 92, 0), (14, 146, 30, 0), (50, 146, 60, "#f472b6"), (14, 166, 80, 0)), "#7c6fc4") + "</g>"
    g += "<g transform='translate(252 24)'><rect width='134' height='188' rx='3' fill='#e8edf7'/>" + T(67, 34, L("Новости", "News"), 22, "#0b1430", 700, "middle") + "<path d='M12 46h110' stroke='#0b1430' stroke-width='2'/>" + bars(((14, 62, 106, 0), (14, 82, 50, "#34d399"), (70, 82, 48, 0), (14, 102, 90, 0), (14, 122, 34, 0), (54, 122, 60, "#fbbf24"), (14, 142, 100, 0), (14, 162, 58, "#94a3b8"), (78, 162, 34, 0)), "#a5b4ce") + "</g>"
    return g + dots("M134 94C190 96 230 150 304 150", "#fbbf24", 3) + dots("M58 134C160 150 210 112 264 110", "#34d399", 3) + dots("M124 174C160 184 176 184 190 180", "#f472b6", 3) + med(202, 58, "question", c, 24)
def sc_stall(c):
    d = "stroke-dasharray='7 6'"; g = GROUND + f"<path d='M48 78v148M352 78v148M48 162h304M48 226h304' stroke='#a5b4ce' stroke-width='3' {d}/>"
    for i in range(8): g += f"<path d='M{40+i*40} 78V38h40v40q0 14-20 14t-20-14z' fill='{'#5b4bd0' if i % 2 else '#1b1547'}' fill-opacity='.8' stroke='#a5b4ce' stroke-width='2' stroke-dasharray='4 5'/>"
    jar = lambda x, inner, col: f"<g transform='translate({x} 106)'><ellipse cx='26' cy='30' rx='34' ry='32' fill='{col}' opacity='.16'/><path d='M8 12h36q6 5 6 12v24q0 7-7 7H9q-7 0-7-7V24q0-7 6-12z' fill='#dbeafe' fill-opacity='.16' stroke='#c7d5ee' stroke-width='2.400'/><rect x='6' y='3' width='40' height='9' rx='3' fill='#b98563'/>{inner}</g>"
    return g + jar(66, whale(5, 25, .18), "#a78bfa") + jar(140, li("star", 26, 35, 30, "#fde68a", 2.4), "#fde68a") + jar(214, li("brush", 26, 35, 30, "#f472b6", 2.4), "#f472b6") + jar(288, li("bulb", 26, 35, 30, "#67e8f9", 2.4), "#67e8f9") + "<rect x='130' y='178' width='140' height='34' rx='6' fill='#141b4a' stroke='#a5b4ce' stroke-width='2' stroke-dasharray='3 5'/>" + T(200, 201, L("в планах", "planned"), 17, "#dbe4f7", 700, "middle")
def sc_garden(c):
    def cab(x, y, s, solid):
        lf = "".join(f"<ellipse cx='{a}' cy='{b}' rx='{r}' ry='{q}' transform='rotate({t} {a} {b})' fill='{f if solid else 'none'}' stroke='{'#bbf7d0' if solid else '#a5b4ce'}' stroke-width='{1.6/s:.1f}' stroke-dasharray='{'' if solid else '%.1f %.1f' % (3/s, 5/s)}'/>" for a, b, r, q, t, f in ((-27, -18, 27, 13, 35, 0), (27, -18, 27, 13, -35, 0), (0, -28, 23, 25, 0, 0), (-7, -29, 9, 18, 0, 0), (7, -29, 9, 18, 0, 0)))
        return f"<g transform='translate({x} {y}) scale({s})'>{lf}</g>"
    g = "<rect x='-400' y='196' width='1000' height='60' fill='#4a2f1f'/>" + "".join(f"<ellipse cx='{x}' cy='200' rx='{r}' ry='10' fill='#6b4a30'/>" for x, r in ((112, 40), (212, 50), (326, 64)))
    g += line("M112 196V158", "#22c55e", 5) + "<path d='M112 172q-28 2-30-22 27-2 30 22zM112 162q2-26 30-26 0 26-30 26z' fill='#4ade80'/>" + cab(212, 198, .95, False) + cab(326, 200, 1.45, False)
    can = "<g transform='translate(6 52) rotate(18)'><rect x='0' y='14' width='46' height='38' rx='5' fill='#38bdf8'/><path d='M46 40l30-24' stroke='#38bdf8' stroke-width='8'/><path d='M70 6l14 18' stroke='#7dd3fc' stroke-width='7' stroke-linecap='round'/><path d='M4 14q18-24 38 0' fill='none' stroke='#7dd3fc' stroke-width='5'/></g>"
    return g + can + "".join(line(f"M{x} {y}l5 11", "#7dd3fc", 2.6) for x, y in ((84, 108), (96, 116), (108, 110), (92, 130), (112, 128)))
def sc_boat(c):
    g = "<rect x='-400' y='188' width='1000' height='70' fill='#0e3a66'/>"
    for k, (y, col) in enumerate(((26, "#67e8f9"), (46, "#a78bfa"), (66, "#f472b6"), (86, "#fbbf24"))): g += line(f"M44 {y}" + "q13-22 26 0t26 0" * 6, col, 2.6, o=.85)
    g += "<path d='M14 176H386q-22 24-56 24H70q-34 0-56-24z' fill='#e8edf7'/><path d='M14 176H386' stroke='#ef4a6b' stroke-width='5'/>"
    for x, col in ((78, "#67e8f9"), (156, "#a78bfa"), (234, "#f472b6"), (312, "#fbbf24")):
        g += line(f"M{x+22} 152L{x-20} 222", "#c98c5a", 5) + f"<path d='M{x-27} 214l12 6-8 16-12-6z' fill='{col}'/><path d='M{x-14} 176q-4-40 14-42 18 2 16 42z' fill='{col}'/><circle cx='{x+4}' cy='122' r='11' fill='#fcd9bd'/><path d='M{x-7} 121q-1-13 11-13 11 0 11 11-9-5-15-2-3 4-7 4z' fill='#2a1f5c'/>" + line(f"M{x+2} 146L{x+22} 153", "#fcd9bd", 7)
    return g + "".join(line(f"M{x} {y}q9-7 18 0t18 0", "#38bdf8", 2.4, o=.7) for x, y in ((-10, 214), (110, 222), (190, 214), (270, 222), (350, 212)))
def sc_spin(c):
    g = GROUND
    for i in range(5): g += line(f"M-20 {168-i*13}C70 {196-i*13} 100 {40+i*3} 200 {58+i*6}S330 {150-i*13} 420 {74-i*13}", "#a78bfa", 1.8, o=.75)
    for x, y, col in ((26, 156, "#fbbf24"), (64, 134, "#f472b6"), (98, 96, "#67e8f9"), (300, 88, "#67e8f9"), (338, 80, "#f472b6"), (376, 62, "#fbbf24")): g += f"<ellipse cx='{x}' cy='{y}' rx='9' ry='7' transform='rotate(-20 {x} {y})' fill='{col}'/>" + line(f"M{x+8} {y-2}v-32", col, 3)
    return g + "<ellipse cx='200' cy='220' rx='78' ry='8' fill='#0b1130' opacity='.6'/><path d='M186 116q-10 50-74 84 40 22 88 6 52 18 92-8-66-34-78-82z' fill='#f8fafc'/>" + line("M170 188q14-36 20-66M200 200v-74M232 190q-14-34-20-66", "#c7d5ee", 2.4) + "<path d='M184 118q-4-36 16-38 20 2 16 38z' fill='#db2777'/>" + line("M188 90Q160 84 140 54M212 90q30 6 50 34", "#fcd9bd", 7) + "<circle cx='200' cy='66' r='12' fill='#fcd9bd'/><path d='M189 60l3-24h16l3 24z' fill='#b98563'/>"
def sc_plate(c):
    g = "<rect x='-400' y='0' width='0' height='0'/><circle cx='200' cy='118' r='104' fill='#e8edf7'/><circle cx='200' cy='118' r='82' fill='#f8fafc' stroke='#c7d5ee' stroke-width='2'/>"
    pt = [(138 + i * 124 / 14, i * math.pi / 5.2) for i in range(15)]
    for i, (x, a) in enumerate(pt):
        y1, y2 = 118 + 34 * math.sin(a), 118 - 34 * math.sin(a)
        if abs(y1 - y2) > 16: g += line(f"M{x:.0f} {y1:.0f}V{y2:.0f}", "#fb923c", 3.4)
        g += f"<circle cx='{x:.0f}' cy='{y1:.0f}' r='7' fill='#22c55e'/><circle cx='{x:.0f}' cy='{y2:.0f}' r='7' fill='#ef4a6b'/>"
    return g + line("M62 40v150M46 40v34q0 14 16 14t16-14V40", "#c7d5ee", 6) + line("M342 190V40q24 20 20 78h-20", "#c7d5ee", 6, "#c7d5ee")
def sc_springs(c):
    g = "<path d='M-400 236V150L40 40 118 92 200 26 286 92 372 34 600 150V236z' fill='#241c5c'/><path d='M200 26l-26 21 14 8 12-9 14 11 12-9z' fill='#e8edf7'/>"
    for s, col, a, b in ((1, "#a78bfa", "moon", "page"), (-1, "#34d399", "rings", "page")):
        X_ = lambda x: x if s > 0 else 400 - x
        d = f"M{X_(66)} 84C{X_(70)} 120 {X_(40)} 132 {X_(70)} 156S{X_(140)} 176 {X_(152)} 212"
        g += line(d, col, 13, o=.35) + line(d, col, 5) + (med(X_(66), 76, a, col, 24) if s > 0 else f"<circle cx='{X_(66)}' cy='76' r='24' fill='#141b4a' stroke='{col}' stroke-width='2.4'/>" + "".join(line(f"M{X_(66)-14} {76+t*13}Q{X_(66)} {76+t*q} {X_(66)+14} {76+t*13}", "#fff", 2.2) for t in (-1, 1) for q in (1, 9))) + med(X_(58), 146, b, col, 18)
    return g + "<ellipse cx='200' cy='214' rx='132' ry='24' fill='#0e4a7a'/><ellipse cx='200' cy='214' rx='132' ry='24' fill='none' stroke='#38bdf8' stroke-width='2' opacity='.7'/><ellipse cx='200' cy='208' rx='46' ry='10' fill='#3f6b3a'/>" + med(200, 172, "cap", "#fbbf24", 30)
def sc_planes(c):
    pl = lambda x, y, r, s, col: f"<g transform='translate({x} {y}) rotate({r}) scale({s})'><path d='M-30 6L34-16 4 20-4 9z' fill='#e8edf7'/><path d='M34-16L-4 9l-2 17 10-6z' fill='{col}'/><path d='M34-16L-4 9' stroke='#94a3c8' stroke-width='1.6'/></g>"
    g = GROUND + "<g transform='translate(18 150)'><path d='M0 62l14-46h70l14 46z' fill='#e8edf7'/><path d='M22 28h54M19 38h60M16 48h44' stroke='#94a3c8' stroke-width='4' stroke-linecap='round'/></g>"
    B = ((130, 170, -8, .8, "moon", "#a78bfa"), (158, 112, -14, .95, "coin", "#fbbf24"), (246, 150, -10, 1.0, "graph", "#38bdf8"), (240, 60, -16, 1.1, "wave", "#67e8f9"), (338, 104, -10, 1.2, "star", "#f472b6"))
    g += dots("M92 176C150 190 210 176 250 150S330 126 372 80", "#94a3b8", 2.2) + dots("M80 156C100 110 160 90 240 60S330 20 380 24", "#94a3b8", 2.2)
    for x, y, r, s, ic, col in B: g += pl(x, y, r, s, col) + med(x + 6, y - 30 * s, ic, col, 15)
    return g
def sc_saddle(c):
    g = ""; f = lambda u, v: (200 + 104 * u + 62 * v, 118 + 30 * v - 26 * u + 46 * (u * u - v * v))
    for k in range(9):
        t = -1 + k / 4
        for w in (0, 1): g += line("M" + "L".join("%.1f %.1f" % f(*((t, s / 8) if w else (s / 8, t))) for s in range(-8, 9)), "#5eead4" if w else "#818cf8", 1.8, o=.85)
    box = lambda x, y, t: f"<g transform='translate({x} {y})'><path d='M0 22l32-60 32 60z' fill='#1b2560' stroke='#e8edf7' stroke-width='2.6' stroke-linejoin='round'/><rect x='-4' y='22' width='72' height='30' rx='5' fill='#e8edf7'/>" + T(32, 44, t, 20, "#0b1430", 700, "middle") + f"<circle cx='32' cy='4' r='8' fill='{c}'/>" + "</g>"
    return g + GROUND + box(76, 172, L("А", "A")) + box(258, 172, L("Б", "B")) + med(200, 196, "question", c, 22)
def sc_photons(c):
    g = "<rect x='-600' y='-300' width='1400' height='700' fill='#05081c' opacity='.55'/>" + GROUND
    g += "<path d='M14 116q62-66 128 0-66 62-128 0z' fill='#111a44' stroke='#c7d5ee' stroke-width='3.4' stroke-linejoin='round'/><circle cx='78' cy='114' r='27' fill='#0f766e'/><circle cx='78' cy='114' r='12' fill='#05081c'/><circle cx='86' cy='105' r='4.5' fill='#e8edf7'/>" + "".join(line(f"M{a} {b}l{p} {q}", "#c7d5ee", 3) for a, b, p, q in ((36, 88, -8, -12), (58, 76, -4, -14), (82, 73, 1, -15), (106, 80, 6, -13), (126, 94, 10, -10)))
    for x, y in ((156, 108), (178, 122), (202, 104), (228, 118), (252, 108)): g += f"<circle cx='{x}' cy='{y}' r='9' fill='{c}' opacity='.2'/><circle cx='{x}' cy='{y}' r='3.6' fill='#fef9c3'/>"
    g += "<rect x='206' y='66' width='14' height='96' rx='4' fill='#38bdf8' fill-opacity='.28' stroke='#38bdf8' stroke-width='2'/>" + "<rect x='276' y='62' width='112' height='104' rx='10' fill='#1b2560' stroke='#c7d5ee' stroke-width='2.6'/><path d='M276 100h-12v28h12z' fill='#c7d5ee'/><rect x='290' y='76' width='84' height='44' rx='4' fill='#05081c'/>"
    g += "".join(f"<circle cx='{300+i*13}' cy='{98 + (-6 if i % 2 else 6)}' r='3' fill='#fef9c3'/>" for i in range(6)) + "<circle cx='304' cy='142' r='7' fill='#fbbf24'/><path d='M324 142h44' stroke='#94a3c8' stroke-width='5' stroke-linecap='round'/>" + line("M300 166v58M364 166v58M213 162v62", "#7c8db5", 5)
    return g
def sc_fossil(c):
    g = GROUND + "<rect x='30' y='196' width='340' height='14' rx='4' fill='#8a5a34'/><path d='M52 210v26M348 210v26' stroke='#6b4426' stroke-width='10'/>"
    pt = []
    for i in range(0, 118): a = i * .19; r = 5 + 2.75 * a; pt.append((178 + r * math.cos(a), 124 + r * math.sin(a)))
    g += "<path d='M104 196q-8-86 58-104 86-16 96 60 2 32-14 44z' fill='#6b5a4a'/><path d='M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pt) + "' fill='none' stroke='#e9d5b0' stroke-width='11' stroke-linecap='round'/>"
    g += "".join(line(f"M{178+(5+2.75*a-5)*math.cos(a):.1f} {124+(5+2.75*a-5)*math.sin(a):.1f}L{178+(5+2.75*a+5)*math.cos(a):.1f} {124+(5+2.75*a+5)*math.sin(a):.1f}", "#a07a4a", 1.8) for a in [k * .42 for k in range(16, 53)])
    g += "<circle cx='226' cy='92' r='50' fill='#bae6fd' fill-opacity='.16' stroke='#e8edf7' stroke-width='6'/><path d='M262 128l42 44' stroke='#c98c5a' stroke-width='13' stroke-linecap='round'/>"
    g += "<g transform='translate(18 58)'><path d='M8 0h16v138H8z' fill='#c7d5ee'/><path d='M8 0h58v13H24zM8 54h52v13H8z' fill='#94a3c8'/>" + "".join(f"<path d='M8 {y}h{9 if y % 20 else 14}' stroke='#334155' stroke-width='1.800'/>" for y in range(80, 134, 10)) + "</g>"
    return g + dots("M296 60Q320 70 322 92", "#c7d5ee", 2.4) + "<path d='M300 96h70a6 6 0 0 1 6 6v40a6 6 0 0 1-6 6h-70l-14-26z' fill='#fde68a'/><circle cx='302' cy='122' r='4' fill='#0b1430'/>" + T(342, 134, "?", 34, "#0b1430", 700, "middle")
def sc_border(c):
    g = "<path d='M-400 236V176q240-40 440-14 70 8 160-8 120-20 400 6v76z' fill='#14532d'/><path d='M-60 216Q80 176 160 204T330 190 470 208' fill='none' stroke='#38bdf8' stroke-width='16'/>" + line("M200 128V236", "#fde68a", 3.4).replace("stroke-width", "stroke-dasharray='8 8' stroke-width")
    g += "<path d='M36 166v-44h16v-22h14v22h16v44z' fill='#475a94'/><path d='M42 134h10v10H42zM66 134h10v10H66z' fill='#fde68a'/>"
    for x, y, r in ((66, 86, 11), (88, 74, 15), (116, 80, 17), (148, 70, 19), (184, 78, 20), (222, 68, 20), (258, 78, 17), (290, 70, 13)): g += f"<circle cx='{x}' cy='{y}' r='{r}' fill='#94a3c8' opacity='.5'/>"
    g += "<g transform='translate(330 22) rotate(-24)'><rect x='-9' y='-9' width='18' height='18' rx='3' fill='#e8edf7'/><path d='M-38-7h26v14h-26zM12-7h26v14H12z' fill='#38bdf8'/></g>" + dots("M322 40L262 132", "#38bdf8", 2.6)
    g += line("M352 178v-52", "#c7d5ee", 5) + "<rect x='336' y='106' width='32' height='26' rx='5' fill='#1b2560' stroke='#c7d5ee' stroke-width='2.4'/>" + line("M342 122l6-8 6 6 8-8", c, 2.6) + dots("M332 128Q300 134 268 146", c, 2.6)
    g += "<rect x='122' y='132' width='24' height='42' rx='5' fill='#e8edf7'/><rect x='126' y='138' width='16' height='26' fill='#1b2560'/>" + li("eye", 134, 151, 13, "#fff", 3) + dots("M150 150Q190 128 232 146", "#fbbf24", 2.6)
    return g + "<path d='M250 186q-26-28-26-44a26 26 0 0 1 52 0q0 16-26 44z' fill='#ef4a6b'/><circle cx='250' cy='141' r='11' fill='#fff'/>"
def sc_backpack(c):
    g = GROUND + "<ellipse cx='200' cy='224' rx='108' ry='9' fill='#0b1130' opacity='.6'/>"
    g += "<g transform='translate(112 34) rotate(-16)'><rect width='50' height='78' rx='6' fill='#5b21b6' stroke='#fde68a' stroke-width='3'/>" + li("star", 25, 39, 30, "#fde68a", 2.6) + "</g>"
    g += "<g transform='translate(166 26)'><rect width='58' height='58' rx='6' fill='#0f766e'/><rect x='14' y='14' width='30' height='30' rx='3' fill='#0b1430'/>" + "".join(f"<path d='M{x} -9v9M-9 {x}h9M58 {x}h9' stroke='#fde68a' stroke-width='3.600'/>" for x in (14, 29, 44)) + "</g>"
    g += moon(262, 54, 21) + "<g transform='translate(296 84) rotate(38)'><path d='M-4 6h64' stroke='#c7d5ee' stroke-width='8'/><rect x='-14' y='-14' width='14' height='40' rx='4' fill='#fb923c'/><rect x='46' y='-14' width='14' height='40' rx='4' fill='#fb923c'/></g>"
    g += "<path d='M112 116q-26 24-20 84h18z' fill='#b45309'/><path d='M288 116q26 24 20 84h-18z' fill='#b45309'/><path d='M108 222V122q0-34 34-34h116q34 0 34 34v100z' fill='#d97706'/><path d='M124 102q76 26 152 0-6-12-20-12H144q-14 0-20 12z' fill='#1b1547'/><path d='M140 222v-58q0-10 10-10h100q10 0 10 10v58z' fill='#f59e0b'/><path d='M140 178h120' stroke='#b45309' stroke-width='4'/><rect x='190' y='170' width='20' height='18' rx='3' fill='#fde68a'/>"
    return g + li("cap", 200, 134, 34, "#fff7d6", 2.8)
def sc_hats(c):
    g = "<rect x='8' y='34' width='384' height='22' rx='6' fill='#8a5a34'/>" + "<path d='M8 52h384' stroke='#6b4426' stroke-width='4'/>"
    X_ = (46, 124, 202, 280, 356)
    g += "".join(line(f"M{x} 46v14q0 12 12 10", "#fde68a", 5) for x in X_)
    g += "<path d='M8 116q-4-36 40-40 44 2 40 36-8 14-42 14-32 0-38-10z' fill='#db2777'/><path d='M48 78q-2-10 6-14' stroke='#db2777' stroke-width='6' stroke-linecap='round' fill='none'/>"                                       # beret
    g += "<path d='M88 126q0-46 36-48 36 2 36 48z' fill='#fbbf24'/><path d='M116 79h16v46h-16z' fill='#fde68a'/><rect x='80' y='122' width='88' height='11' rx='5' fill='#d97706'/>"                                                    # helmet
    g += "<path d='M202 74l46 20-46 20-46-20z' fill='#1e3a8a' stroke='#93c5fd' stroke-width='2'/><path d='M178 106v22q24 16 48 0v-22l-24 10z' fill='#1e3a8a' stroke='#93c5fd' stroke-width='2'/>" + line("M240 97v32", "#fde68a", 3.4) + "<circle cx='240' cy='133' r='5' fill='#fde68a'/>"   # graduate
    g += "<path d='M254 122q0-48 14-48 12 6 24 0 14 0 14 48z' fill='#64748b'/><path d='M253 108h54v13h-54z' fill='#0b1430'/><ellipse cx='280' cy='124' rx='42' ry='9' fill='#64748b'/><path d='M292 98l22-10 8 18-22 10z' fill='#fff'/>" + line("M299 101l14-6M302 108l10-5", "#64748b", 2.6) # reporter
    g += "<circle cx='360' cy='100' r='26' fill='none' stroke='#c7d5ee' stroke-width='2.6' stroke-dasharray='3 7' stroke-linecap='round'/>" + li("question", 360, 100, 26, "#c7d5ee", 2.6)
    return g + GROUND + "<path d='M168 226h64l-18-12h-28z' fill='#8a5a34'/><ellipse cx='200' cy='186' rx='32' ry='34' fill='#24407a' stroke='#c98c5a' stroke-width='6'/>" + line("M184 184q2-16 16-20", "#fff", 3, o=.7) + dots("M242 188Q330 186 356 134", "#fde68a", 2.6)
def sc_mic(c):
    g = GROUND + "<ellipse cx='200' cy='224' rx='66' ry='9' fill='#4c3fa8'/>" + line("M200 224V176M162 112v16a38 38 0 0 0 76 0v-16", "#94a3c8", 7)
    g += "<rect x='172' y='40' width='56' height='112' rx='28' fill='#c7d5ee'/><path d='M172 98h56v26a28 28 0 0 1-56 0z' fill='#64748b'/>" + "".join(line(f"M180 {y}h40", "#64748b", 3) for y in (58, 70, 82)) + "<rect x='168' y='92' width='64' height='10' rx='4' fill='#fbbf24'/>"
    for x, y, ic, col, tail in ((62, 58, "moon", "#a78bfa", "M84 84l26 18-40-8z"), (52, 160, "gear", "#38bdf8", "M82 144l34-10-24 26z"), (338, 58, "heart", "#f472b6", "M316 84l-26 18 40-8z"), (348, 160, "flask", "#34d399", "M318 144l-34-10 24 26z")):
        g += f"<path d='{tail}' fill='{col}'/><rect x='{x-40}' y='{y-32}' width='80' height='64' rx='20' fill='#141b4a' stroke='{col}' stroke-width='3'/>" + li(ic, x, y, 38, "#fff", 2.4)
    return g
def sc_mailboxes(c):
    g = "<path d='M-400 236V178q300-34 560-16 160 10 640-12v86z' fill='#14532d'/>" + dots("M-20 212Q180 190 430 214", "#fde68a", 3)
    for j, (x, y, col) in enumerate(((70, 74, "#38bdf8"), (200, 62, "#fbbf24"), (330, 74, "#34d399"))):
        g += line(f"M{x} {y+62}V{y+126}", "#8a5a34", 11) + f"<g transform='translate({x-30} {y-44}) rotate(-7)'><rect width='44' height='56' rx='4' fill='#e8edf7'/><path d='M8 11h28M8 20h28M8 29h18' stroke='#64748b' stroke-width='3.400' stroke-linecap='round'/></g>"
        g += f"<path d='M{x-48} {y+66}V{y+28}a26 26 0 0 1 26-26h44a26 26 0 0 1 26 26v38z' fill='{col}'/><path d='M{x-48} {y+66}V{y+28}a26 26 0 0 1 52 0v38z' fill='#0b1430' opacity='.28'/>" + line(f"M{x+42} {y+28}V{y-12}h-16v13h16", "#ef4a6b", 5) + T(x + 24, y + 54, f"00{j+1}", 17, "#0b1430", 700, "middle")
    return g
def sc_prism(c):
    g = "<g transform='translate(14 76)'><rect width='66' height='84' rx='6' fill='#e8edf7'/><path d='M12 16h42M12 28h42M12 40h26' stroke='#64748b' stroke-width='4.500' stroke-linecap='round'/></g>" + li("flask", 47, 138, 30, "#0f766e", 3)
    g += "<path d='M84 116L174 130' stroke='#fff' stroke-width='7' stroke-linecap='round'/>"
    for x, y, ic, col in ((340, 34, "doc2", "#38bdf8"), (356, 90, "chat", "#34d399"), (356, 148, "eye", "#fbbf24"), (340, 204, "play", "#f472b6")):
        g += f"<path d='M206 122L{x} {y-9}V{y+9}L206 136z' fill='{col}' opacity='.75'/>" + med(x, y, ic, col, 25)
    return g + "<path d='M188 58L250 176H126z' fill='#93c5fd' fill-opacity='.3' stroke='#e8edf7' stroke-width='4' stroke-linejoin='round'/><path d='M188 58l14 14 48 104z' fill='#fff' opacity='.2'/>"
def sc_film(c):
    g = GROUND + "<rect x='186' y='26' width='200' height='140' rx='8' fill='#1b2560' stroke='#94a3c8' stroke-width='4'/>" + line("M214 166l-14 60M358 166l14 60", "#94a3c8", 5)
    X_ = [(286 + 72 * math.cos(a), 96 + 46 * math.sin(a), ic, col) for a, ic, col in ((-2.6, "cap", "#fbbf24"), (-.55, "play", "#38bdf8"), (.55, "brush", "#f472b6"), (2.6, "moon", "#a78bfa"))]
    g += "".join(dots(f"M286 96L{x:.0f} {y:.0f}", col) for x, y, _, col in X_) + "".join(med(round(x), round(y), ic, col, 16) for x, y, ic, col in X_) + med(286, 96, "flask", "#34d399", 27)
    g += "<g transform='translate(24 92)'><rect y='34' width='132' height='84' rx='7' fill='#0b1430' stroke='#e8edf7' stroke-width='4'/><path d='M0 32h132v-20H0z' fill='#e8edf7' transform='rotate(-14 0 32)'/><g transform='rotate(-14 0 32)' fill='#0b1430'>" + "".join(f"<path d='M{x} 32l12-20h16l-12 20z'/>" for x in (8, 48, 88)) + "</g>" + line("M14 58h104M14 78h104M62 78v30", "#94a3c8", 3) + "</g>"
    return g + "<circle cx='58' cy='190' r='5' fill='#ef4a6b'/>"
def sc_receipt(c):
    g = GROUND + "<rect x='92' y='14' width='216' height='26' rx='13' fill='#64748b'/><rect x='108' y='24' width='184' height='7' rx='3' fill='#0b1430'/>"
    g += "<path d='M118 28h164v164l-12 12-12-12-12 12-12-12-12 12-10-12-12 12-10-12-12 12-12-12-12 12-12-12-12 12-12-12z' fill='#f8f4e6'/>"
    for j, (ic, col, w) in enumerate((("cap", "#16a34a", 72), ("wrench", "#16a34a", 56), ("brush", "#2563eb", 66), ("box", "#d97706", 50), ("shelf", "#64748b", 62))):
        y = 54 + 28 * j; g += li(ic, 140, y, 21, "#1b2560", 3.4) + line(f"M160 {y}h{w}", "#94a3b8", 5) + f"<circle cx='262' cy='{y}' r='8' fill='{col}'/>"
    g += "<g transform='translate(26 128)'><path d='M4 24h58l-7 74H11z' fill='#7c3aed'/>" + line("M20 34V18a13 13 0 0 1 26 0v16", "#c4b5fd", 5) + "</g>" + li("star", 59, 190, 28, "#fde68a", 3)
    return g + "<g transform='translate(318 150) rotate(-12)'><path d='M0 0h40l20 20-20 20H0z' fill='#fbbf24'/><circle cx='44' cy='20' r='5' fill='#0b1430'/></g>" + line("M362 158q22-16 16-44", "#fde68a", 2.6)
def sc_gallery(c):
    g = GROUND
    for x, tx in ((86, 134), (200, 200), (314, 266)): g += f"<path d='M{x} 22L{tx-52} 170h104z' fill='#fde68a' opacity='.1'/><path d='M{x-14} 6h28l6 20h-40z' fill='#94a3c8'/><circle cx='{x}' cy='27' r='7' fill='#fde68a'/>"
    g += "<rect x='110' y='44' width='180' height='126' rx='4' fill='#b45309'/><rect x='110' y='44' width='180' height='126' rx='4' fill='none' stroke='#fbbf24' stroke-width='4'/><rect x='124' y='58' width='152' height='98' fill='#1e1b4b'/><circle cx='236' cy='84' r='13' fill='#fde68a'/><path d='M124 156v-26q26-34 52-10 26-26 56 0 22-14 44 4v32z' fill='#4338ca'/><path d='M124 156v-12q40-18 76-4t76-6v22z' fill='#7dd3fc'/><path d='M170 128v-30l24 24z' fill='#f8f4e6'/>" + line("M156 132h42l-8 11h-26z", "#fb923c", 3, "#fb923c")
    g += "<g transform='translate(312 116) rotate(8)'><rect width='62' height='84' rx='6' fill='#7f1d1d' stroke='#fde68a' stroke-width='3'/><circle cx='31' cy='32' r='15' fill='none' stroke='#fde68a' stroke-width='3'/><path d='M16 60h30M22 70h18' stroke='#fde68a' stroke-width='4' stroke-linecap='round'/></g>" + li("brush", 346, 150, 18, "#fde68a", 3.4)
    return g + "".join(med(x, 196, "check", "#34d399", 17) for x in (156, 200, 244))
def sc_calendar(c):
    g = GROUND + "<rect x='62' y='20' width='276' height='204' rx='12' fill='#24306f' stroke='#c7d5ee' stroke-width='4'/><rect x='62' y='20' width='276' height='26' rx='10' fill='#ef4a6b'/>" + "".join(f"<rect x='{x}' y='10' width='9' height='22' rx='4' fill='#e8edf7'/>" for x in (110, 196, 281))
    on = {1: ("star", "#38bdf8"), 3: ("brush", "#f472b6"), 4: ("wave", "#34d399"), 6: ("star", "#a78bfa"), 9: ("box", "#fbbf24")}
    for m in range(1, 13):
        x, y = 74 + (m - 1) % 4 * 65, 55 + (m - 1) // 4 * 55
        if m in on: ic, col = on[m]; g += f"<rect x='{x}' y='{y}' width='57' height='47' rx='6' fill='#fff7d6'/><path d='M{x} {y}l-13 7v35l13 5z' fill='{col}'/>" + (f"<g transform='translate({x+32} {y+27})'><path d='M0-17l15 11-6 21H-9l-6-21z' fill='#2563eb'/><path d='M0-17v32M-15-6L0 1 15-6' stroke='#bfdbfe' stroke-width='2' fill='none'/></g>" if m == 1 else li(ic, x + 32, y + 27, 28, "#1b2560", 3)) + T(x + 5, y + 14, str(m), 13, "#475569", 700)
        else: g += f"<rect x='{x}' y='{y}' width='57' height='47' rx='6' fill='#1b2560' stroke='#475a94' stroke-width='2'/>" + T(x + 28, y + 30, str(m), 17, "#94a3c8", 700, "middle")
    return g
def sc_crystal(c):
    r = random.Random(7); g = GROUND + "<path d='M112 226q0-12 12-12h152q12 0 12 12z' fill='#8a5a34'/>" + line("M124 214q0-34 16-52M276 214q0-34-16-52M140 162l12 8M260 162l-12 8", "#c98c5a", 9) + "<circle cx='200' cy='104' r='104' fill='#38bdf8' opacity='.1'/><circle cx='200' cy='104' r='80' fill='#1d4ed8' stroke='#93c5fd' stroke-width='3'/>"
    for k in range(46):
        a = r.random() * 6.28; d = 66 * r.random() ** .5; x, y, s, q = 200 + d * math.cos(a), 104 + d * math.sin(a), 8 + 8 * r.random(), r.randrange(60)
        g += f"<g transform='translate({x:.0f} {y:.0f}) rotate({q}) scale({s/10:.2f})'><path d='M0-10L9-3 6 9-6 9-9-3z' fill='{('#2563eb', '#3b82f6', '#60a5fa', '#0ea5e9')[k % 4]}'/><path d='M0-10L9-3 0 1-9-3z' fill='#dbeafe' opacity='.55'/></g>"
    g += "".join(line(f"M{x} {y-9}v18M{x-9} {y}h18", "#fff", 2.4) for x, y in ((150, 44), (262, 70), (240, 156)))
    return g + dots("M270 142Q306 150 318 162", "#fde68a", 2.6) + "<path d='M318 150h62v38h-62l-12-19z' fill='#fde68a'/><circle cx='319' cy='169' r='4' fill='#0b1430'/>" + T(352, 175, "1/32", 18, "#0b1430", 700, "middle")
def sc_belts(c):
    g = GROUND + line("M128 176v50M98 226h60", "#8a5a34", 9) + "<path d='M112 22h32v18q34 6 44 24-16 34-10 60 2 28-4 56H82q-6-28-4-56 6-26-10-60 10-18 44-24z' fill='#c7d5ee'/><ellipse cx='128' cy='22' rx='16' ry='6' fill='#94a3c8'/>"
    g += "<path d='M74 92q54 18 108 0v17q-54 18-108 0z' fill='#0ea5e9'/><path d='M77 138q51 16 102 0v17q-51 16-102 0z' fill='#7c3aed'/><rect x='118' y='99' width='20' height='16' rx='4' fill='#fde68a'/><rect x='118' y='144' width='20' height='16' rx='4' fill='#fde68a'/><circle cx='154' cy='74' r='9' fill='#ef4a6b' stroke='#fff' stroke-width='3'/>"
    g += line("M163 74Q214 60 236 88M180 104Q210 112 236 112M178 150Q214 156 236 138", "#94a3c8", 3)
    g += "<rect x='236' y='56' width='150' height='112' rx='12' fill='#0b1430' stroke='#e8edf7' stroke-width='4'/>" + line("M250 90h22l6-14 8 26 8-20 5 8h72", "#f87171", 3.4) + line("M250 124q14-22 30 0t30 0 30 0 30 0", "#38bdf8", 3.4) + line("M250 148q14-16 30 0t30 0 30 0 30 0", "#a78bfa", 3.4)
    return g + line("M311 168v44M276 226q0-14 35-14t35 14", "#94a3c8", 5)
def sc_sprout(c):
    g = GROUND + line("M200 34a10 10 0 1 1 10 10q-10 2-10 14M126 88L200 56l74 32", "#e8edf7", 5)
    g += "<path d='M160 80q40 26 80 0l46 22-18 42-24-10v52H156v-52l-24 10-18-42z' fill='#15803d'/><path d='M160 80q40 26 80 0l-8 20q-32 16-64 0z' fill='#166534'/>"
    g += "".join(f"<g transform='translate({x} {y}) rotate({q})'><path d='M0 0q-14-14 0-34 14 20 0 34z' fill='{col}'/><path d='M0-2v-24' stroke='#14532d' stroke-width='1.600'/></g>" for x, y, q, col in ((176, 134, -30, "#4ade80"), (204, 122, 12, "#86efac"), (228, 140, 40, "#4ade80"), (184, 170, 20, "#86efac"), (216, 176, -14, "#22c55e"), (142, 118, -60, "#22c55e"), (258, 118, 60, "#22c55e")))
    g += "".join(line(f"M{x} 186q{d} 14 0 28", "#a16207", 3.4) for x, d in ((170, -8), (186, 7), (200, -6), (214, 8), (230, -7))) + "<path d='M146 208h108l-10 24h-88z' fill='#b45309'/><rect x='140' y='200' width='120' height='12' rx='4' fill='#d97706'/>"
    for x, y, k in ((66, 226, 1), (98, 226, .65), (322, 226, .8)): g += f"<g transform='translate({x} {y}) scale({k})'><path d='M-8 0q4-26-2-44h20q-6 18-2 44z' fill='#f8f4e6'/><path d='M-34-42q4-36 38-36t36 36z' fill='#fb7185'/><circle cx='-10' cy='-56' r='5' fill='#fff'/><circle cx='16' cy='-62' r='6' fill='#fff'/></g>"
    return g + "".join(f"<g transform='translate({x} {y}) rotate({q})'><rect x='-13' y='-6' width='26' height='12' rx='6' fill='#22d3ee' opacity='.85'/><path d='M13 0q8-6 14 0t12 0' fill='none' stroke='#22d3ee' stroke-width='2'/></g>" for x, y, q in ((344, 66, 20), (318, 116, -30), (366, 130, 10), (52, 76, -20), (72, 122, 24)))
