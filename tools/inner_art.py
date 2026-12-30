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
