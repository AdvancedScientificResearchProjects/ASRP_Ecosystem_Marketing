"""Scenes of the pages behind the doors, one per page, each in a box 400 x 236. Used by build_inner.py; the name stands in docs/data/doors.json."""
from sections_art import *
from sections_art import sc_catalogue, sc_desks, sc_proof
G.update({"cross": "M24 7a17 17 0 1 0 .1 0M18 18l12 12M30 18L18 30", "gem": "M14 8h20l8 11-18 22L6 19zM6 19h36M18 19l6 22 6-22-6-11z", "moon": "M31 8a17 17 0 1 0 9 24A14 14 0 0 1 31 8z", "brush": "M39 7L22 25M39 7l3 3-17 18M22 25q-7 0-8 7-1 6-6 7 14 4 18-6 1-4-1-5z", "star": "M24 6l5 12 13 1-10 8 3 13-11-7-11 7 3-13-10-8 13-1z", "in": "M41 24H17M26 14L16 24l10 10M8 9v30", "out": "M7 24h24M22 14l10 10-10 10M40 9v30",
          "leaf": "M9 40Q8 12 40 8q2 30-24 28M9 40Q18 26 30 18", "drop": "M24 6q14 17 14 24a14 14 0 0 1-28 0Q10 23 24 6z", "tent": "M6 40L24 9l18 31zM24 9v0M18 40l6-13 6 13", "wave": "M5 26q5-14 10 0t10 0 10 0 8-3", "plate": "M24 9a15 15 0 1 0 .1 0M24 17a7 7 0 1 0 .1 0"})
GROUND = "<rect x='-400' y='226' width='1000' height='30' fill='#121e34'/>"
def med(x, y, ic, col, r=20, dash=""): return f"<circle cx='{x}' cy='{y}' r='{r}' fill='#121e34' stroke='{col}' stroke-width='2.4' stroke-dasharray='{dash}'/>" + li(ic, x, y, r * 1.25, "#fff", 2.2)
def dots(d, col, w=2.4): return f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{w}' stroke-dasharray='1 6' stroke-linecap='round'/>"
def line(d, col, w=3, f="none", o=1): return f"<path d='{d}' fill='{f}' stroke='{col}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round' opacity='{o}'/>"

def sc_catalogue(c):
    """A record of a dream with three tags tied to it: author, number, permission. The network is planned, so the tags are dotted."""
    g = GROUND + "<rect x='12' y='30' width='214' height='176' rx='10' fill='#18284a' stroke='#818cf8' stroke-width='3'/><rect x='32' y='48' width='174' height='92' rx='5' fill='#0b1220' stroke='#2a3b5e' stroke-width='2'/>" + li("brush", 119, 94, 62, "#f0abfc", 3) + line("M32 160h150M32 182h104", "#818cf8", 6)
    for y, col in ((46, "#f0abfc"), (120, "#fbbf24"), (194, "#34d399")):
        g += dots(f"M226 {118+(y-120)*.55:.0f}Q256 {118+(y-120)*.6:.0f} 280 {y}", col, 3) + f"<path d='M264 {y}L286 {y-30}H378q8 0 8 8v44q0 8-8 8H286z' fill='#121e34' stroke='{col}' stroke-width='3' stroke-dasharray='1 6.500' stroke-linecap='round' stroke-linejoin='round'/><circle cx='283' cy='{y}' r='5' fill='{col}'/>" + f"<circle cx='226' cy='{118+(y-120)*.55:.0f}' r='5' fill='{col}'/>"
    return g + li("person", 336, 46, 44, "#fff", 3.4) + T(337, 129, L("№ 1", "No. 1"), 26, "#fff", 700, "middle") + li("key", 338, 188, 46, "#fff", 3.4)
def sc_tea(c):
    g = GROUND + "<ellipse cx='200' cy='220' rx='104' ry='11' fill='#4c3fa8'/><path d='M136 150q2 62 42 66h44q40-4 42-66z' fill='#e8eef8'/>" + line("M263 160q34-4 30 20-4 22-42 20", "#e8eef8", 9) + "<ellipse cx='200' cy='150' rx='64' ry='13' fill='#a5b4ce'/><ellipse cx='200' cy='151' rx='55' ry='9' fill='#b4622d'/>"
    for x, y, ic, col, sx in ((66, 78, "flask", "#34d399", 168), (152, 38, "cap", "#fbbf24", 188), (246, 34, "moon", "#818cf8", 210), (334, 74, "coin", "#facc15", 232)):
        g += dots(f"M{sx} 138C{sx} {y+60} {x} {y+66} {x} {y+26}", col) + med(x, y, ic, col, 24)
    return g
def sc_metro(c):
    g = line("M200 118H120L74 60M200 118H282L332 60M74 60V184", "#34d399", 6) + dots("M74 184H200V118M332 60V184H200", "#94a3b8", 4.5)
    for x, y, ic, col in ((74, 60, "cap", "#fbbf24"), (332, 60, "page", "#38bdf8"), (74, 184, "moon", "#818cf8"), (200, 194, "chart", "#94a3b8"), (332, 184, "cart", "#94a3b8")): g += med(x, y, ic, col, 24)
    return g + med(200, 112, "flask", "#34d399", 34)
def sc_street(c):
    roof = lambda x, col: f"<path d='M{x-6} 132l42-34 42 34z' fill='{col}'/>"
    win = lambda x, col: "".join(f"<rect x='{x+a}' y='{b}' width='16' height='18' rx='2' fill='{col}'/>" for a in (12, 44) for b in (144, 176))
    g = GROUND + "<rect x='14' y='130' width='72' height='96' fill='#3b4a94'/>" + roof(14, "#34d399") + win(14, "#fde68a") + "<rect x='112' y='130' width='72' height='96' fill='#2a2f6b'/>" + roof(112, "#38bdf8") + win(112, "#121e34")
    g += line("M212 226V132h72v94M212 162h72M212 194h72M248 132v94M206 132l42-34 42 34", "#818cf8", 3.4) + line("M296 226V34M296 50H196M296 34l-28 16M296 34l22 16h-22", "#fbbf24", 4) + line("M216 50v34", "#fbbf24", 2) + "<rect x='204' y='84' width='24' height='9' fill='#818cf8'/>"
    return g + f"<path d='M318 226V132h72v94M312 132l42-34 42 34' fill='none' stroke='#a5b4ce' stroke-width='3' stroke-dasharray='2 7' stroke-linecap='round'/>" + line("M354 226v-52", "#a5b4ce", 3) + "<path d='M354 174l24 8-24 9z' fill='#ef4a6b'/>"
def sc_tree(c):
    g = "<rect x='-400' y='168' width='1000' height='90' fill='#241c5c'/><path d='M186 170q6-60-2-100h32q-8 40-2 100z' fill='#8a5a34'/>" + line("M188 168Q150 176 118 206M200 168v44M212 168q38 8 70 38", "#a0673f", 7)
    B = ((70, 96, "cap", "#fbbf24"), (112, 38, "play", "#38bdf8"), (196, 26, "brush", "#f472b6"), (284, 40, "code", "#22d3ee"), (330, 98, "cart", "#fb923c"), (200, 84, "moon", "#818cf8"))
    for x, y, ic, col in B: g += line(f"M200 132Q{(x+200)//2} {y+34} {x} {y}", "#8a5a34", 6)
    for x, y, ic, col in B: g += f"<circle cx='{x-9}' cy='{y+8}' r='27' fill='#166534' opacity='.8'/><circle cx='{x+10}' cy='{y-4}' r='28' fill='#15803d' opacity='.8'/>" + med(x, y, ic, col, 20)
    return g + med(110, 208, "flask", "#34d399", 18) + med(200, 212, "flask", "#34d399", 18) + med(290, 208, "flask", "#34d399", 18)
def sc_lands(c):
    doc = lambda x, y, col: f"<g transform='translate({x} {y})'><rect width='58' height='72' rx='5' fill='#e8eef8'/><path d='M10 14h38M10 26h38M10 38h22' stroke='#64748b' stroke-width='4' stroke-linecap='round'/><circle cx='42' cy='56' r='11' fill='{col}'/></g>"
    g = "<path d='M-400 236V206H40q90-22 140 30z' fill='#b98a4a'/><path d='M200 236q70-60 400-34v34z' fill='#3f6b3a'/><path d='M150 236q26-10 60 0z' fill='#0e4a7a'/>" + line("M44 210Q50 150 66 118", "#8a5a34", 9)
    for a, b in ((14, 104), (30, 76), (72, 74), (108, 96), (106, 124)): g += line(f"M66 118Q{(66+a)//2} {min(b, 100)-8} {a} {b}", "#22c55e", 7)
    g += "<path d='M296 212v-32q34-34 78 0v32z' fill='#e9e5ff'/><path d='M296 182q38-40 78 0z' fill='#818cf8'/><path d='M326 212v-24h18v24z' fill='#7c2d12'/>" + line("M296 194h78", "#818cf8", 3)
    return g + dots("M166 58Q216 14 272 52", "#a5b4ce", 3) + doc(132, 62, "#38bdf8") + doc(246, 58, "#fbbf24") + T(161, 158, L("Флорида", "Florida"), 16, "#fff", 700, "middle") + T(277, 154, L("Казахстан", "Kazakhstan"), 16, "#fff", 700, "middle")
def sc_trail(c):
    g = "<path d='M-60 236L120 96 200 150 300 40 460 236z' fill='#18284a'/><path d='M300 40l-26 28 16 10 14-12 14 14 12-10z' fill='#e8eef8'/>" + GROUND + dots("M20 218Q90 214 96 186T176 176T214 132T268 124T300 62", "#fde68a", 4)
    for i, (x, y) in enumerate(((22, 216), (98, 184), (180, 172), (236, 126), (300, 46))):
        g += line(f"M{x} {y}v-40", "#a5b4ce", 3) + (f"<path d='M{x} {y-40}l28 9-28 10z' fill='#34d399'/>" if i == 0 else f"<path d='M{x} {y-40}l28 9-28 10z' fill='#18284a' stroke='#a5b4ce' stroke-width='2' stroke-dasharray='2 4'/>")
    return g + "<path d='M36 220l20-30 20 30z' fill='#fb923c'/><path d='M50 220l6-13 6 13z' fill='#0b1220'/>"
def sc_album(c):
    g = line("M-10 34Q200 74 410 26", "#a5b4ce", 2.4)
    P_ = (line("M12 44l14-16 14 8 20-24", "#5b4bd0", 4), "".join(f"<rect x='{12+i*13}' y='{40-h}' width='9' height='{h}' fill='#0ea5e9'/>" for i, h in enumerate((12, 24, 18, 30))), "<circle cx='36' cy='28' r='17' fill='#f472b6'/><path d='M36 28V11a17 17 0 0 1 16 23z' fill='#7c3aed'/>", line("M14 16h20v24h24M34 28h24", "#16a34a", 4))
    for i, (x, y, r) in enumerate(((14, 44, -5), (112, 58, 3), (210, 54, -3), (306, 40, 5))):
        g += f"<g transform='translate({x} {y}) rotate({r} 40 0)'><rect width='84' height='96' rx='3' fill='#f8fafc'/><rect x='6' y='6' width='72' height='58' fill='#e8eef8'/><g transform='translate(6 6)'>{P_[i]}</g><path d='M16 80h52' stroke='#94a3b8' stroke-width='4' stroke-linecap='round'/><rect x='37' y='-9' width='10' height='20' rx='3' fill='#fbbf24'/></g>"
    return g + GROUND + "<rect x='132' y='182' width='136' height='34' rx='8' fill='#121e34' stroke='#fbbf24' stroke-width='2'/>" + T(200, 205, "Q2 2026", 16.500, "#fde68a", 700, "middle")
def sc_quarters(c):
    """Four sheets of one year: the quarter that has a report is a written sheet, the others are dotted outlines."""
    g = ""
    for i, q in enumerate(("Q1", "Q2", "Q3", "Q4")):
        x = 12 + i * 98
        if q == "Q2":
            g += f"<rect x='{x}' y='36' width='84' height='122' rx='6' fill='#e8eef8' stroke='#fbbf24' stroke-width='3'/>" + line(f"M{x+14} 98h56M{x+14} 114h56M{x+14} 130h36", "#94a3b8", 4) + T(x + 42, 78, q, 26, "#0b1220", 700, "middle")
        else:
            g += f"<rect x='{x}' y='36' width='84' height='122' rx='6' fill='#18284a' fill-opacity='.5' stroke='#94a3b8' stroke-width='2.400' stroke-dasharray='1.5 7' stroke-linecap='round'/>" + T(x + 42, 78, q, 26, "#a5b4ce", 700, "middle")
    return g + GROUND + "<rect x='150' y='182' width='100' height='34' rx='8' fill='#121e34' stroke='#fbbf24' stroke-width='2'/>" + T(200, 205, "2026", 16.500, "#fde68a", 700, "middle")
def sc_markers(c):
    """One time line: the note comes first, then the event, then the news; hits and misses are both counted. No such log exists yet, so it is dotted."""
    g = line("M4 176H388M378 166l11 10-11 10", "#a5b4ce", 3.6) + "".join(f"<circle cx='{x}' cy='176' r='7' fill='{k}' stroke='#0b1220' stroke-width='2'/>" for x, k in ((62, "#818cf8"), (200, "#fbbf24"), (334, "#38bdf8")))
    g += "<rect x='10' y='18' width='106' height='136' rx='9' fill='#18284a' stroke='#818cf8' stroke-width='2.600' stroke-dasharray='1 7' stroke-linecap='round'/>" + li("moon", 62, 52, 44, "#fde68a", 3) + line("M24 88h76M24 104h58M56 120h22", "#818cf8", 5) + line("M62 158v10", "#818cf8", 2.6)
    g += "<path d='M128 74l12 9-36 50-16 7 3-17z' fill='#fbbf24'/><path d='M91 123l-3 17 16-7z' fill='#fff7d6'/><path d='M128 74l12 9 6-8-12-9z' fill='#f472b6'/>" + med(30, 138, "clock", "#818cf8", 19)
    g += dots("M200 130V164", "#fbbf24", 3) + "<circle cx='200' cy='82' r='44' fill='#fbbf24' opacity='.13'/><path d='M200 42l9 23 22-11-11 22 24 8-24 8 11 22-22-11-9 23-9-23-22 11 11-22-24-8 24-8-11-22 22 11z' fill='#fbbf24'/><circle cx='200' cy='84' r='11' fill='#fff7d6'/>"
    g += "<rect x='284' y='18' width='100' height='136' rx='4' fill='#e8eef8'/>" + T(334, 44, L("Новости", "News"), 20, "#0b1220", 700, "middle") + "<path d='M294 54h80' stroke='#0b1220' stroke-width='2'/><rect x='294' y='64' width='36' height='34' fill='#a5b4ce'/><path d='M338 68h36M338 81h36M338 94h26M296 112h78M296 126h78M296 140h46' stroke='#94a3b8' stroke-width='5' stroke-linecap='round'/>" + line("M334 156v12", "#38bdf8", 2.6)
    return g + dots("M62 190Q66 214 110 214H278", "#a5b4ce", 3) + med(308, 212, "check", "#34d399", 21, "2 6") + med(360, 212, "cross", "#fb7185", 21, "2 6")
def sc_stall(c):
    d = "stroke-dasharray='7 6'"; g = GROUND + f"<path d='M48 78v148M352 78v148M48 162h304M48 226h304' stroke='#a5b4ce' stroke-width='3' {d}/>"
    for i in range(8): g += f"<path d='M{40+i*40} 78V38h40v40q0 14-20 14t-20-14z' fill='{'#5b4bd0' if i % 2 else '#18284a'}' fill-opacity='.8' stroke='#a5b4ce' stroke-width='2' stroke-dasharray='4 5'/>"
    jar = lambda x, inner, col: f"<g transform='translate({x} 106)'><ellipse cx='26' cy='30' rx='34' ry='32' fill='{col}' opacity='.16'/><path d='M8 12h36q6 5 6 12v24q0 7-7 7H9q-7 0-7-7V24q0-7 6-12z' fill='#dbeafe' fill-opacity='.16' stroke='#a5b4ce' stroke-width='2.400'/><rect x='6' y='3' width='40' height='9' rx='3' fill='#b98563'/>{inner}</g>"
    return g + jar(66, whale(5, 25, .18), "#818cf8") + jar(140, li("star", 26, 35, 30, "#fde68a", 2.4), "#fde68a") + jar(214, li("brush", 26, 35, 30, "#f472b6", 2.4), "#f472b6") + jar(288, li("bulb", 26, 35, 30, "#38bdf8", 2.4), "#38bdf8") + "<rect x='130' y='178' width='140' height='34' rx='6' fill='#121e34' stroke='#a5b4ce' stroke-width='2' stroke-dasharray='3 5'/>" + T(200, 201, L("в планах", "planned"), 17, "#e8eef8", 700, "middle")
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
    for k, (y, col) in enumerate(((26, "#38bdf8"), (46, "#818cf8"), (66, "#f472b6"), (86, "#fbbf24"))): g += line(f"M44 {y}" + "q13-22 26 0t26 0" * 6, col, 2.6, o=.85)
    g += "<path d='M14 176H386q-22 24-56 24H70q-34 0-56-24z' fill='#e8eef8'/><path d='M14 176H386' stroke='#ef4a6b' stroke-width='5'/>"
    for x, col in ((78, "#38bdf8"), (156, "#818cf8"), (234, "#f472b6"), (312, "#fbbf24")):
        g += line(f"M{x+22} 152L{x-20} 222", "#c98c5a", 5) + f"<path d='M{x-27} 214l12 6-8 16-12-6z' fill='{col}'/><path d='M{x-14} 176q-4-40 14-42 18 2 16 42z' fill='{col}'/><circle cx='{x+4}' cy='122' r='11' fill='#fcd9bd'/><path d='M{x-7} 121q-1-13 11-13 11 0 11 11-9-5-15-2-3 4-7 4z' fill='#18284a'/>" + line(f"M{x+2} 146L{x+22} 153", "#fcd9bd", 7)
    return g + "".join(line(f"M{x} {y}q9-7 18 0t18 0", "#38bdf8", 2.4, o=.7) for x, y in ((-10, 214), (110, 222), (190, 214), (270, 222), (350, 212)))
def sc_spin(c):
    """Two movements: a familiar step and an unfamiliar sequence. Sensors and records are dotted: the experiment has not been done, so both records are the same placeholder."""
    g = GROUND + "<rect x='22' y='150' width='150' height='7' rx='3' fill='#4c3fa8'/><rect x='228' y='150' width='150' height='7' rx='3' fill='#4c3fa8'/>"
    head = lambda x, y, hair, r=0: f"<g transform='translate({x} {y}) rotate({r})'><circle r='13' fill='#fcd9bd'/><path d='M-13 2c-4-18 5-25 14-24 10 0 14 9 12 18-8-3-13-3-17 4z' fill='{hair}'/></g>"
    g += line("M92 96L84 122 80 145h-8M102 96L111 121 117 145h9", "#6d5bd6", 11) + line("M84 58L73 78 78 97M110 58L122 77 118 96", "#fcd9bd", 8) + "<path d='M81 102q-4-32 3-48 13-8 26 0 7 16 3 48z' fill='#38bdf8'/>" + head(97, 32, "#a0673f")
    g += line("M298 96L300 121 296 145h-9", "#6d5bd6", 11) + line("M312 94L346 84 342 118l10 4", "#6d5bd6", 11) + line("M290 58L262 56 256 30", "#fcd9bd", 8) + line("M316 58L344 48 368 60", "#fcd9bd", 8) + "<path d='M289 102q-6-30-3-46 14-10 31-2 6 22 0 48z' fill='#f472b6'/>" + head(292, 31, "#a0673f", -14)
    g += dots("M240 52Q234 28 246 12M382 56Q388 38 376 24M362 122Q380 104 368 80", "#fde68a", 2.8) + line("M238 14l9-3 2 9M374 33l1-10 9 4M365 89l2-10 8 5", "#fde68a", 2.6)
    ring = lambda x, y: f"<circle cx='{x}' cy='{y}' r='8.500' fill='#0b1220' fill-opacity='.75' stroke='#34d399' stroke-width='2.600' stroke-dasharray='1 4.300' stroke-linecap='round'/><circle cx='{x}' cy='{y}' r='2.800' fill='#34d399'/>"
    g += ring(108, 20) + ring(112, 122) + ring(303, 18) + ring(345, 98)
    for x, a, b in ((97, "M117 20Q152 26 150 96T132 166", "M119 127Q128 148 122 166"), (303, "M294 12Q214 4 222 96T256 166", "M340 107Q326 146 322 166")):
        g += dots(a, "#34d399", 2.2) + dots(b, "#34d399", 2.2)
        g += f"<rect x='{x-68}' y='168' width='136' height='50' rx='7' fill='#0b1220' stroke='#a5b4ce' stroke-width='2.400' stroke-dasharray='1 6' stroke-linecap='round'/>" + dots(f"M{x-56} 194h14l7-12 11 24 11-24 11 24 7-12h51", "#34d399", 3.2)
    return g + li("question", 200, 193, 46, "#fff", 4.6)
def sc_plate(c):
    """An idea: a menu, the make-up of a dish and one person's card meet in one choice. Nothing of it exists yet, so it is all dotted."""
    dd = "stroke-dasharray='1 6.500' stroke-linecap='round'"
    g = GROUND + dots("M66 122Q70 164 116 168M200 78V96M334 122Q330 164 284 168", "#a5b4ce", 3.2)
    fish = lambda x, y, k: f"<g transform='translate({x} {y}) scale({k})'><path d='M-24 0q18-19 38-3l13-10q-4 13 0 26L14 3q-20 16-38-3z' fill='#fb923c'/><circle cx='-13' cy='-3' r='2.600' fill='#0b1220'/></g>"
    leaf = lambda x, y, k: f"<g transform='translate({x} {y}) scale({k})'><path d='M-18 16Q-20-14 18-18 20 16-6 16-12 16-18 16z' fill='#4ade80'/><path d='M-18 18Q-6 0 8-8' fill='none' stroke='#166534' stroke-width='3' stroke-linecap='round'/></g>"
    corn = lambda x, y, k: f"<g transform='translate({x} {y}) scale({k})'><path d='M0 22V-12' stroke='#d97706' stroke-width='3.400' stroke-linecap='round'/>" + "".join(f"<ellipse cx='{s*7}' cy='{b}' rx='4.600' ry='8' transform='rotate({s*32} {s*7} {b})' fill='#fbbf24'/>" for s in (-1, 1) for b in (-6, 5)) + "<ellipse cx='0' cy='-17' rx='4.600' ry='8' fill='#fbbf24'/></g>"
    g += f"<rect x='12' y='10' width='108' height='112' rx='7' fill='#121e34' stroke='#818cf8' stroke-width='2.800' {dd}/>" + line("M44 26h44", "#fff", 5)
    for y, f, w in ((49, fish, 46), (75, leaf, 54), (101, corn, 40)): g += f(34, y, .5) + line(f"M54 {y}h{w}", "#8b9ac4", 5)
    g += f"<rect x='280' y='10' width='108' height='112' rx='7' fill='#121e34' stroke='#38bdf8' stroke-width='2.800' {dd}/><circle cx='312' cy='36' r='10' fill='#fcd9bd'/><path d='M301 36q-1-14 11-14t11 14q-10-6-22 0z' fill='#18284a'/><path d='M294 64q0-17 18-17t18 17z' fill='#38bdf8'/>" + line("M342 34h32M342 50h22", "#8b9ac4", 5)
    for y, k in ((80, 318), (94, 350), (108, 330)): g += line(f"M294 {y}h80", "#3b4a94", 4) + f"<circle cx='{k}' cy='{y}' r='5.500' fill='#38bdf8'/>"
    for x, y, f, col in ((152, 48, fish, "#fb923c"), (200, 34, leaf, "#4ade80"), (248, 48, corn, "#fbbf24")): g += dots(f"M{x} {y+24}L200 90", "#a5b4ce", 2.6) + f"<circle cx='{x}' cy='{y}' r='20' fill='#121e34' stroke='{col}' stroke-width='2.600' {dd}/>" + f(x, y - (0 if f is not corn else 1), .56)
    g += f"<ellipse cx='200' cy='166' rx='88' ry='58' fill='#e8eef8' opacity='.96'/><ellipse cx='200' cy='166' rx='94' ry='64' fill='none' stroke='#fff7d6' stroke-width='3' {dd}/><ellipse cx='200' cy='166' rx='64' ry='41' fill='#f8fafc' stroke='#b6c2da' stroke-width='2'/>"
    g += leaf(163, 158, .95) + leaf(181, 145, .7) + corn(238, 160, .95) + corn(222, 154, .75) + fish(200, 180, 1.35)
    return g
def sc_springs(c):
    g = "<path d='M-400 236V150L40 40 118 92 200 26 286 92 372 34 600 150V236z' fill='#241c5c'/><path d='M200 26l-26 21 14 8 12-9 14 11 12-9z' fill='#e8eef8'/>"
    for s, col, a, b in ((1, "#818cf8", "moon", "page"), (-1, "#34d399", "rings", "page")):
        X_ = lambda x: x if s > 0 else 400 - x
        d = f"M{X_(66)} 84C{X_(70)} 120 {X_(40)} 132 {X_(70)} 156S{X_(140)} 176 {X_(152)} 212"
        g += line(d, col, 13, o=.35) + line(d, col, 5) + (med(X_(66), 76, a, col, 24) if s > 0 else f"<circle cx='{X_(66)}' cy='76' r='24' fill='#121e34' stroke='{col}' stroke-width='2.4'/>" + "".join(line(f"M{X_(66)-14} {76+t*13}Q{X_(66)} {76+t*q} {X_(66)+14} {76+t*13}", "#fff", 2.2) for t in (-1, 1) for q in (1, 9))) + med(X_(58), 146, b, col, 18)
    return g + "<ellipse cx='200' cy='214' rx='132' ry='24' fill='#0e4a7a'/><ellipse cx='200' cy='214' rx='132' ry='24' fill='none' stroke='#38bdf8' stroke-width='2' opacity='.7'/><ellipse cx='200' cy='208' rx='46' ry='10' fill='#3f6b3a'/>" + med(200, 172, "cap", "#fbbf24", 30)
def sc_planes(c):
    pl = lambda x, y, r, s, col: f"<g transform='translate({x} {y}) rotate({r}) scale({s})'><path d='M-30 6L34-16 4 20-4 9z' fill='#e8eef8'/><path d='M34-16L-4 9l-2 17 10-6z' fill='{col}'/><path d='M34-16L-4 9' stroke='#94a3b8' stroke-width='1.6'/></g>"
    g = GROUND + "<g transform='translate(18 150)'><path d='M0 62l14-46h70l14 46z' fill='#e8eef8'/><path d='M22 28h54M19 38h60M16 48h44' stroke='#94a3b8' stroke-width='4' stroke-linecap='round'/></g>"
    B = ((130, 170, -8, .8, "moon", "#818cf8"), (158, 112, -14, .95, "coin", "#fbbf24"), (246, 150, -10, 1.0, "graph", "#38bdf8"), (240, 60, -16, 1.1, "wave", "#38bdf8"), (338, 104, -10, 1.2, "star", "#f472b6"))
    g += dots("M92 176C150 190 210 176 250 150S330 126 372 80", "#94a3b8", 2.2) + dots("M80 156C100 110 160 90 240 60S330 20 380 24", "#94a3b8", 2.2)
    for x, y, r, s, ic, col in B: g += pl(x, y, r, s, col) + med(x + 6, y - 30 * s, ic, col, 15)
    return g
def sc_saddle(c):
    """The emitter (solid) and a dummy that looks the same (outlined) stand on two sides of plasma, yeast and a sprout. The answer is a question mark: no effect has been established."""
    g = GROUND + "<rect x='100' y='190' width='200' height='10' rx='4' fill='#8a5a34'/><path d='M116 200v28M284 200v28' stroke='#6b4426' stroke-width='9'/>"
    def dev(real):
        s = f"stroke='{'#e9e5ff' if real else '#a5b4ce'}' stroke-width='3' stroke-linejoin='round' stroke-linecap='round' stroke-dasharray='{'' if real else '1 6'}'"; f = lambda col: col if real else "none"
        turns = "".join(f"<path d='M26 {y}q24 13 48 0' fill='none' {s}/>" for y in (112, 126, 140, 154, 168))
        return f"<path d='M34 100V184H66V100' fill='{f('#b45309')}' {s}/>{turns}<ellipse cx='50' cy='92' rx='28' ry='11' fill='{f('#7c3aed')}' {s}/><rect x='10' y='184' width='80' height='42' rx='6' fill='{f('#3b2f8f')}' {s}/><circle cx='31' cy='205' r='9' fill='{f('#fbbf24')}' {s}/><path d='M54 205h22' fill='none' {s}/>"
    g += dev(True) + "<g transform='translate(400 0) scale(-1 1)'>" + dev(False) + "</g>"
    big = lambda x, x0, inner: f"<g transform='translate({x} 190) scale(1.22) translate({-x0} -189)'>{inner}</g>"
    g += big(139, 142, "<rect x='113' y='183' width='58' height='6' rx='2' fill='#dbeafe'/><path d='M123 183q3-11 19-11t19 11z' fill='#fde68a'/><path d='M142 143q10 12 10 18a10 10 0 0 1-20 0q0-6 10-18z' fill='#fde68a'/><path d='M137 161q0 5 4 6' fill='none' stroke='#fff' stroke-width='2.200' stroke-linecap='round'/>")
    g += big(203, 200, "<path d='M174 168h52v15q0 6-6 6h-40q-6 0-6-6z' fill='#dbeafe' fill-opacity='.25' stroke='#dbeafe' stroke-width='2.400'/><path d='M177 176h46v7q0 4-4 4h-38q-4 0-4-4z' fill='#d6a55c'/><ellipse cx='200' cy='168' rx='26' ry='7' fill='#121e34' stroke='#dbeafe' stroke-width='2.400'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='{q}' fill='#fde7b8'/>" for x, y, q in ((187, 168, 3), (196, 165.5, 2.600), (203, 170.5, 3), (213, 167, 2.600))))
    g += big(265, 259, "<path d='M240 166h38l-5 23h-28z' fill='#b45309'/><rect x='237' y='162' width='44' height='7' rx='2' fill='#d97706'/>" + line("M259 162V140", "#22c55e", 4) + "<path d='M259 150q-20-1-22-17 19-1 22 17zM259 143q1-19 22-20 0 19-22 20z' fill='#4ade80'/>")
    return g + dots("M140 124Q146 100 164 84M201 150V108M258 100Q252 90 238 80", "#fde68a", 3) + "<circle cx='200' cy='58' r='46' fill='#fbbf24' opacity='.12'/><circle cx='200' cy='58' r='39' fill='#121e34' stroke='#fde68a' stroke-width='3' stroke-dasharray='1 7' stroke-linecap='round'/>" + li("question", 200, 58, 60, "#fff", 5.4)
def sc_photons(c):
    """Three records on one time axis: light counts, electrodes, blinks. A blink falls on a burst of light: that is why it has to be recorded. Planned, so the sheet is dotted."""
    g = "<rect x='-600' y='-300' width='1400' height='700' fill='#05081c' opacity='.55'/>"
    g += "<rect x='86' y='8' width='304' height='202' rx='10' fill='#0b1220' stroke='#a5b4ce' stroke-width='2.600' stroke-dasharray='1 7' stroke-linecap='round'/><path d='M92 76H384M92 142H384' stroke='#2a3b5e' stroke-width='1.600'/><rect x='254' y='16' width='34' height='186' rx='6' fill='#fbbf24' opacity='.17'/>"
    r = random.Random(5)
    for i in range(27):
        x = 104 + i * 10.2; n = r.choice((1, 1, 2, 1, 2)) + (3 if 256 < x < 286 else 0)
        for j in range(n): g += f"<circle cx='{x:.0f}' cy='{66 - j * 10}' r='3' fill='#fef9c3'/>"
    g += line("M102 110" + "q5-22 10 0t10 0" * 3 + "q6-32 12 0t12 0" * 4 + "q5-20 10 0t10 0" * 6, "#818cf8", 3) + line("M102 188H256Q262 188 264 172T271 156 278 172 286 188H376", "#38bdf8", 3.4)
    g += line("M88 226H386M377 218l9 8-9 8", "#a5b4ce", 3) + "".join(line(f"M{x} 221v10", "#a5b4ce", 2.4) for x in range(110, 370, 40))
    ring = lambda y, col: f"<circle cx='44' cy='{y}' r='30' fill='#121e34' stroke='{col}' stroke-width='2.600'/>"
    g += ring(42, "#fde68a") + line("M24 46q20-22 40 0-20 22-40 0z", "#fff", 2.6) + "<circle cx='44' cy='46' r='7' fill='#34d399'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='2.600' fill='#fef9c3'/>" for x, y in ((31, 28), (44, 23), (57, 28)))
    g += ring(109, "#818cf8") + "<path d='M32 130v-10q-8-6-7-15 2-15 19-15 17 0 18 15l4 8h-5v7q0 4-9 3v7z' fill='#fcd9bd'/><path d='M25 104q2-15 19-15t18 14z' fill='#4c3fa8'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='3' fill='#38bdf8'/>" for x, y in ((31, 98), (43, 93), (55, 98)))
    return g + ring(176, "#38bdf8") + line("M24 170q20 18 40 0M30 178l-4 7M39 181l-2 8M49 181l2 8M58 178l4 7", "#fff", 2.8)
def urchin(x, y, R):
    """An object that looks like a fossil sea urchin: a low dome with five double rows of knobs."""
    P_ = lambda a, r: (x + R * r * math.cos(a), y + R * (.8 * r * math.sin(a) - .1 * (1 - r)))
    g = f"<ellipse cx='{x}' cy='{y}' rx='{R}' ry='{R*.84:.1f}' fill='#b08d5e'/><ellipse cx='{x-R*.04:.1f}' cy='{y-R*.05:.1f}' rx='{R*.93:.1f}' ry='{R*.76:.1f}' fill='#d8bd8d'/>"
    for k in range(5):
        a = math.radians(-90 + 72 * k); p = [P_(a - .3, .9), P_(a - .24, .5), P_(a, .1), P_(a + .24, .5), P_(a + .3, .9)]
        g += "<path d='M{:.1f} {:.1f}Q{:.1f} {:.1f} {:.1f} {:.1f}Q{:.1f} {:.1f} {:.1f} {:.1f}z' fill='#efdcb6'/>".format(*[v for q in p for v in q])
        for s in (-1, 1):
            for r in (.28, .42, .56, .7, .84) if R > 30 else (.4, .75): u, v = P_(a + s * .17, r); g += f"<circle cx='{u:.1f}' cy='{v:.1f}' r='{R*(.02+.03*r):.1f}' fill='#7a5a34'/>"
        if R > 30:
            for r in (.5, .68, .84): u, v = P_(a + math.pi / 5, r); g += f"<circle cx='{u:.1f}' cy='{v:.1f}' r='{R*.04*r+.8:.1f}' fill='#a07a4a'/>"
    u, v = P_(0, 0); return g + f"<circle cx='{u:.1f}' cy='{v:.1f}' r='{R*.08:.1f}' fill='#7a5a34'/>"
def sc_fossil(c):
    """The object on the bench with a ruler and the label '?'; above it the three kinds of evidence: reports, compared photographs, archives."""
    g = GROUND + "<rect x='30' y='204' width='340' height='13' rx='4' fill='#8a5a34'/><path d='M52 217v20M348 217v20' stroke='#6b4426' stroke-width='10'/>"
    g += dots("M88 82Q110 106 138 120", "#38bdf8", 3) + dots("M200 76V94", c, 3) + dots("M312 86Q290 106 262 120", "#fbbf24", 3)
    g += "<path d='M24 12h72q10 0 10 10v34q0 10-10 10H56l-15 14 1-14H24q-10 0-10-10V22q0-10 10-10z' fill='#121e34' stroke='#38bdf8' stroke-width='2.600' stroke-linejoin='round'/>" + "".join(f"<circle cx='{x}' cy='32' r='7' fill='#fcd9bd'/><path d='M{x-10} 55q0-13 10-13t10 13z' fill='{k}'/>" for x, k in ((34, "#38bdf8"), (60, "#f0abfc"), (86, "#fbbf24")))
    for x, r in ((144, -4), (206, 4)): g += f"<g transform='rotate({r} {x+25} 36)'><rect x='{x}' y='8' width='50' height='58' rx='3' fill='#f8fafc'/><rect x='{x+5}' y='13' width='40' height='38' fill='#18284a'/>" + urchin(x + 25, 32, 15) + "</g>"
    g += "<circle cx='200' cy='60' r='12' fill='#121e34' stroke='#34d399' stroke-width='2.400'/>" + line("M194 57q3-4 6 0t6 0M194 63q3-4 6 0t6 0", "#fff", 2.2)
    g += "<path d='M298 16h28l8 9h48v44h-84z' fill='#b7791f'/><rect x='308' y='20' width='62' height='40' rx='2' fill='#e8eef8'/><path d='M316 29h46M316 37h34' stroke='#64748b' stroke-width='3.500' stroke-linecap='round'/><path d='M294 44h92l-5 32h-82z' fill='#fbbf24'/>"
    g += "<ellipse cx='200' cy='204' rx='70' ry='5' fill='#0b1220' opacity='.45'/>" + urchin(200, 151, 63)
    g += "<rect x='42' y='190' width='82' height='14' rx='2' fill='#fbbf24'/>" + "".join(f"<path d='M{x} 190v{7 if i % 2 else 10}' stroke='#5b3a00' stroke-width='1.800'/>" for i, x in enumerate(range(50, 122, 9)))
    return g + line("M262 146Q276 138 296 148", "#a5b4ce", 2.4) + "<path d='M288 148l14-20h62a6 6 0 0 1 6 6v30a6 6 0 0 1-6 6h-62z' fill='#fde68a'/><circle cx='302' cy='149' r='4' fill='#0b1220'/>" + li("question", 338, 149, 40, "#0b1220", 4)
def sc_border(c):
    g = "<path d='M-400 236V176q240-40 440-14 70 8 160-8 120-20 400 6v76z' fill='#14532d'/><path d='M-60 216Q80 176 160 204T330 190 470 208' fill='none' stroke='#38bdf8' stroke-width='16'/>" + line("M200 128V236", "#fde68a", 3.4).replace("stroke-width", "stroke-dasharray='8 8' stroke-width")
    g += "<path d='M36 166v-44h16v-22h14v22h16v44z' fill='#475a94'/><path d='M42 134h10v10H42zM66 134h10v10H66z' fill='#fde68a'/>"
    for x, y, r in ((66, 86, 11), (88, 74, 15), (116, 80, 17), (148, 70, 19), (184, 78, 20), (222, 68, 20), (258, 78, 17), (290, 70, 13)): g += f"<circle cx='{x}' cy='{y}' r='{r}' fill='#94a3b8' opacity='.5'/>"
    g += "<g transform='translate(330 22) rotate(-24)'><rect x='-9' y='-9' width='18' height='18' rx='3' fill='#e8eef8'/><path d='M-38-7h26v14h-26zM12-7h26v14H12z' fill='#38bdf8'/></g>" + dots("M322 40L262 132", "#38bdf8", 2.6)
    g += line("M352 178v-52", "#a5b4ce", 5) + "<rect x='336' y='106' width='32' height='26' rx='5' fill='#18284a' stroke='#a5b4ce' stroke-width='2.4'/>" + line("M342 122l6-8 6 6 8-8", c, 2.6) + dots("M332 128Q300 134 268 146", c, 2.6)
    g += "<rect x='122' y='132' width='24' height='42' rx='5' fill='#e8eef8'/><rect x='126' y='138' width='16' height='26' fill='#18284a'/>" + li("eye", 134, 151, 13, "#fff", 3) + dots("M150 150Q190 128 232 146", "#fbbf24", 2.6)
    return g + "<path d='M250 186q-26-28-26-44a26 26 0 0 1 52 0q0 16-26 44z' fill='#ef4a6b'/><circle cx='250' cy='141' r='11' fill='#fff'/>"
def sc_backpack(c):
    """From microchips to lucid dreams: every course has its own line to the diploma. Six signs show the range, not the number of courses."""
    g = GROUND; ring = lambda x, y, col: f"<circle cx='{x}' cy='{y}' r='28' fill='#121e34' stroke='{col}' stroke-width='2.800'/>"
    M = ((38, 172, "#2dd4bf"), (62, 92, "#38bdf8"), (138, 36, "#22d3ee"), (262, 36, "#f0abfc"), (338, 92, "#fbbf24"), (362, 172, "#818cf8"))
    for x, y, col in M: d = math.hypot(200 - x, 160 - y); g += line(f"M{x+(200-x)*30/d:.0f} {y+(160-y)*30/d:.0f}L200 160", col, 3.2)
    g += "".join(ring(*m) for m in M)
    chip = lambda x, y: f"<rect x='{x-11}' y='{y-11}' width='22' height='22' rx='3' fill='#2dd4bf'/><rect x='{x-5}' y='{y-5}' width='10' height='10' rx='1' fill='#0b1220'/>" + "".join(line(f"M{x+i} {y-17}v5M{x+i} {y+12}v5M{x-17} {y+i}h5M{x+12} {y+i}h5", "#fff", 2.4) for i in (-7, 0, 7))
    arm = line("M52 107h22M62 106V94L52 82 66 74", "#fff", 4) + line("M66 74l8-4M66 74l7 6M74 70l4 3M73 80l5-1", "#38bdf8", 3) + "<circle cx='62' cy='94' r='4' fill='#38bdf8'/><circle cx='52' cy='82' r='4' fill='#38bdf8'/>"
    tarot = "<g transform='translate(262 36) rotate(9)'><rect x='-12' y='-19' width='24' height='38' rx='3' fill='#5b21b6' stroke='#fde68a' stroke-width='2.400'/>" + li("star", 0, 0, 20, "#fde68a", 2.2) + "</g>"
    g += chip(38, 172) + arm + li("code", 138, 36, 36, "#fff", 3) + tarot + line("M320 87q6-15 12 0t12 0 12 0M320 100q6-13 12 0t12 0 12 0", "#fff", 3) + li("moon", 362, 172, 36, "#fef3c7", 3)
    g += "<rect x='112' y='104' width='176' height='116' rx='6' fill='#fff7d6' stroke='#fbbf24' stroke-width='4'/><rect x='121' y='113' width='158' height='98' rx='3' fill='none' stroke='#d9a441' stroke-width='1.800'/>" + li("cap", 200, 136, 40, "#18284a", 3.2) + line("M148 168h104", "#0b1220", 5) + line("M140 185h70M140 199h48", "#94a3b8", 4.4)
    return g + "<path d='M238 196l-7 34 15-8 15 8-7-34z' fill='#be123c'/><circle cx='246' cy='194' r='19' fill='#e11d48' stroke='#fff7d6' stroke-width='3'/>" + li("star", 246, 194, 22, "#fff", 2.6)
def sc_hats(c):
    g = "<rect x='8' y='34' width='384' height='22' rx='6' fill='#8a5a34'/>" + "<path d='M8 52h384' stroke='#6b4426' stroke-width='4'/>"
    X_ = (46, 124, 202, 280, 356)
    g += "".join(line(f"M{x} 46v14q0 12 12 10", "#fde68a", 5) for x in X_)
    g += "<path d='M8 116q-4-36 40-40 44 2 40 36-8 14-42 14-32 0-38-10z' fill='#db2777'/><path d='M48 78q-2-10 6-14' stroke='#db2777' stroke-width='6' stroke-linecap='round' fill='none'/>"                                       # beret
    g += "<path d='M88 126q0-46 36-48 36 2 36 48z' fill='#fbbf24'/><path d='M116 79h16v46h-16z' fill='#fde68a'/><rect x='80' y='122' width='88' height='11' rx='5' fill='#d97706'/>"                                                    # helmet
    g += "<path d='M202 74l46 20-46 20-46-20z' fill='#1e3a8a' stroke='#93c5fd' stroke-width='2'/><path d='M178 106v22q24 16 48 0v-22l-24 10z' fill='#1e3a8a' stroke='#93c5fd' stroke-width='2'/>" + line("M240 97v32", "#fde68a", 3.4) + "<circle cx='240' cy='133' r='5' fill='#fde68a'/>"   # graduate
    g += "<path d='M254 122q0-48 14-48 12 6 24 0 14 0 14 48z' fill='#64748b'/><path d='M253 108h54v13h-54z' fill='#0b1220'/><ellipse cx='280' cy='124' rx='42' ry='9' fill='#64748b'/><path d='M292 98l22-10 8 18-22 10z' fill='#fff'/>" + line("M299 101l14-6M302 108l10-5", "#64748b", 2.6) # reporter
    g += "<circle cx='360' cy='100' r='26' fill='none' stroke='#a5b4ce' stroke-width='2.6' stroke-dasharray='3 7' stroke-linecap='round'/>" + li("question", 360, 100, 26, "#a5b4ce", 2.6)
    return g + GROUND + "<path d='M168 226h64l-18-12h-28z' fill='#8a5a34'/><ellipse cx='200' cy='186' rx='32' ry='34' fill='#24407a' stroke='#c98c5a' stroke-width='6'/>" + line("M184 184q2-16 16-20", "#fff", 3, o=.7) + dots("M242 188Q330 186 356 134", "#fde68a", 2.6)
def sc_mic(c):
    """2023: a question in an interview. 2024: the same interview is line 27 in the reference list of a paper."""
    g = GROUND + "<ellipse cx='66' cy='225' rx='42' ry='7' fill='#4c3fa8'/>" + line("M66 222V198M40 146v12a26 26 0 0 0 52 0v-12", "#94a3b8", 6) + line("M66 184v14", "#94a3b8", 6)
    g += "<rect x='47' y='100' width='38' height='76' rx='19' fill='#a5b4ce'/><path d='M47 140h38v17a19 19 0 0 1-38 0z' fill='#64748b'/>" + "".join(line(f"M53 {y}h26", "#64748b", 2.6) for y in (113, 122, 131)) + "<rect x='44' y='136' width='44' height='8' rx='3' fill='#fbbf24'/>"
    g = f"<g transform='translate(8 0)'>{g[len(GROUND):]}" + "<path d='M26 8h80q13 0 13 13v42q0 13-13 13H84L68 92 64 76H26q-13 0-13-13V21q0-13 13-13z' fill='#121e34' stroke='#fbbf24' stroke-width='3' stroke-linejoin='round'/>" + li("question", 66, 42, 50, "#fff", 4.6) + "</g>"
    g = GROUND + g + T(156, 104, "2023", 18, "#fde68a", 700, "middle") + T(217, 104, "2024", 18, "#fde68a", 700, "middle") + line("M136 122H236M225 111l11 11-11 11", "#fbbf24", 4)
    g += "<rect x='262' y='8' width='122' height='212' rx='5' fill='#e8eef8'/>" + line("M276 26h62", "#0b1220", 6)
    for y, w in ((48, 66), (68, 54), (88, 70), (156, 60), (176, 70), (196, 48)): g += line(f"M276 {y}h8", "#5b4bd0", 5) + line(f"M297 {y}h{w}", "#94a3b8", 5)
    return g + "<rect x='248' y='102' width='146' height='40' rx='7' fill='#fbbf24' stroke='#0b1220' stroke-width='2.400'/>" + T(258, 130, "27", 23, "#0b1220", 700) + line("M296 115h84M296 129h58", "#5b3a00", 5)
def sc_mailboxes(c):
    """Three open papers: 001 before and after (16.6 and 12.5 breaths a minute), with an empty dotted row where a comparison group would stand; 002 a scheme of ideas; 003 expected (dotted) and measured (solid), not confirmed."""
    book = lambda x: f"<path d='M{x-62} 36V182Q{x-30} 172 {x} 186 {x+30} 172 {x+62} 182V36z' fill='#0f5f7a'/><path d='M{x} 38Q{x-28} 22 {x-57} 30V174Q{x-28} 164 {x} 180z' fill='#e8eef8'/><path d='M{x} 38Q{x+28} 22 {x+57} 30V174Q{x+28} 164 {x} 180z' fill='#f8fafc'/>" + line(f"M{x} 40V178", "#b6c2da", 2.4)
    g = GROUND + "".join(book(x) for x in (68, 200, 332))
    g += line("M20 46h28M88 46h28", "#94a3b8", 4) + "<rect x='26' y='70' width='22' height='50' fill='#38bdf8'/><rect x='88' y='82.400' width='22' height='37.600' fill='#0284c7'/>" + line("M18 121h38M80 121h38", "#0b1220", 2.6) + line("M59 96h17m-6-6l6 6-6 6", "#0b1220", 2.8)
    g += "<g fill='none' stroke='#334155' stroke-width='2.800' stroke-dasharray='1 5.500' stroke-linecap='round'><rect x='22' y='134' width='30' height='24' rx='3'/><rect x='84' y='134' width='30' height='24' rx='3'/></g>"
    g += T(200, 62, L("эссе", "essay"), 20, "#5b21b6", 700, "middle") + line("M172 92L190 104M214 104L232 90M196 126L180 142M212 124L224 138M184 88h34", "#7c3aed", 2.8) + line("M212 83l7 5-7 5M180 134l-1 9 9-2M216 137l9 2 1-9", "#7c3aed", 2.8)
    g += "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' stroke='#5b21b6' stroke-width='2.600'/>" for x, y, r, f in ((163, 88, 12, "#ddd6fe"), (234, 86, 12, "#fde68a"), (201, 113, 14, "#818cf8"), (170, 152, 10, "#a5f3fc"), (232, 148, 11, "#fbcfe8")))
    g += line("M284 46h28M352 46h28", "#94a3b8", 4) + "<rect x='291' y='72' width='24' height='76' fill='none' stroke='#5b4bd0' stroke-width='3' stroke-dasharray='1 6' stroke-linecap='round'/><rect x='352' y='118' width='24' height='30' fill='#5b4bd0'/>" + line("M282 149h42M343 149h42", "#0b1220", 2.6)
    g += "<circle cx='364' cy='92' r='14' fill='#e11d48'/>" + line("M358 86l12 12M370 86l-12 12", "#fff", 3.8)
    for x, n, col in ((68, "001", "#38bdf8"), (200, "002", "#818cf8"), (332, "003", "#34d399")): g += line(f"M{x} 184v12", col, 2.6) + f"<rect x='{x-31}' y='195' width='62' height='27' rx='6' fill='#121e34' stroke='{col}' stroke-width='2.400'/>" + T(x, 215, n, 18, "#fff", 700, "middle")
    return g
def sc_prism(c):
    g = "<g transform='translate(14 76)'><rect width='66' height='84' rx='6' fill='#e8eef8'/><path d='M12 16h42M12 28h42M12 40h26' stroke='#64748b' stroke-width='4.500' stroke-linecap='round'/></g>" + li("flask", 47, 138, 30, "#0f766e", 3)
    g += "<path d='M84 116L174 130' stroke='#fff' stroke-width='7' stroke-linecap='round'/>"
    for x, y, ic, col in ((340, 34, "doc2", "#38bdf8"), (356, 90, "chat", "#34d399"), (356, 148, "eye", "#fbbf24"), (340, 204, "play", "#f472b6")):
        g += f"<path d='M206 122L{x} {y-9}V{y+9}L206 136z' fill='{col}' opacity='.75'/>" + med(x, y, ic, col, 25)
    return g + "<path d='M188 58L250 176H126z' fill='#93c5fd' fill-opacity='.3' stroke='#e8eef8' stroke-width='4' stroke-linejoin='round'/><path d='M188 58l14 14 48 104z' fill='#fff' opacity='.2'/>"
def sc_film(c):
    g = GROUND + "<rect x='186' y='26' width='200' height='140' rx='8' fill='#18284a' stroke='#94a3b8' stroke-width='4'/>" + line("M214 166l-14 60M358 166l14 60", "#94a3b8", 5)
    X_ = [(286 + 72 * math.cos(a), 96 + 46 * math.sin(a), ic, col) for a, ic, col in ((-2.6, "cap", "#fbbf24"), (-.55, "play", "#38bdf8"), (.55, "brush", "#f472b6"), (2.6, "moon", "#818cf8"))]
    g += "".join(dots(f"M286 96L{x:.0f} {y:.0f}", col) for x, y, _, col in X_) + "".join(med(round(x), round(y), ic, col, 16) for x, y, ic, col in X_) + med(286, 96, "flask", "#34d399", 27)
    g += "<g transform='translate(24 92)'><rect y='34' width='132' height='84' rx='7' fill='#0b1220' stroke='#e8eef8' stroke-width='4'/><path d='M0 32h132v-20H0z' fill='#e8eef8' transform='rotate(-14 0 32)'/><g transform='rotate(-14 0 32)' fill='#0b1220'>" + "".join(f"<path d='M{x} 32l12-20h16l-12 20z'/>" for x in (8, 48, 88)) + "</g>" + line("M14 58h104M14 78h104M62 78v30", "#94a3b8", 3) + "</g>"
    return g + "<circle cx='58' cy='190' r='5' fill='#ef4a6b'/>"
def sc_receipt(c):
    g = GROUND + "<rect x='92' y='14' width='216' height='26' rx='13' fill='#64748b'/><rect x='108' y='24' width='184' height='7' rx='3' fill='#0b1220'/>"
    g += "<path d='M118 28h164v164l-12 12-12-12-12 12-12-12-12 12-10-12-12 12-10-12-12 12-12-12-12 12-12-12-12 12-12-12z' fill='#f8f4e6'/>"
    for j, (ic, col, w) in enumerate((("cap", "#16a34a", 72), ("wrench", "#16a34a", 56), ("brush", "#2563eb", 66), ("box", "#d97706", 50), ("shelf", "#64748b", 62))):
        y = 54 + 28 * j; g += li(ic, 140, y, 21, "#18284a", 3.4) + line(f"M160 {y}h{w}", "#94a3b8", 5) + f"<circle cx='262' cy='{y}' r='8' fill='{col}'/>"
    g += "<g transform='translate(26 128)'><path d='M4 24h58l-7 74H11z' fill='#7c3aed'/>" + line("M20 34V18a13 13 0 0 1 26 0v16", "#818cf8", 5) + "</g>" + li("star", 59, 190, 28, "#fde68a", 3)
    return g + "<g transform='translate(318 150) rotate(-12)'><path d='M0 0h40l20 20-20 20H0z' fill='#fbbf24'/><circle cx='44' cy='20' r='5' fill='#0b1220'/></g>" + line("M362 158q22-16 16-44", "#fde68a", 2.6)
def sc_gallery(c):
    g = GROUND
    for x, tx in ((86, 134), (200, 200), (314, 266)): g += f"<path d='M{x} 22L{tx-52} 170h104z' fill='#fde68a' opacity='.1'/><path d='M{x-14} 6h28l6 20h-40z' fill='#94a3b8'/><circle cx='{x}' cy='27' r='7' fill='#fde68a'/>"
    g += "<rect x='110' y='44' width='180' height='126' rx='4' fill='#b45309'/><rect x='110' y='44' width='180' height='126' rx='4' fill='none' stroke='#fbbf24' stroke-width='4'/><rect x='124' y='58' width='152' height='98' fill='#1e1b4b'/><circle cx='236' cy='84' r='13' fill='#fde68a'/><path d='M124 156v-26q26-34 52-10 26-26 56 0 22-14 44 4v32z' fill='#4338ca'/><path d='M124 156v-12q40-18 76-4t76-6v22z' fill='#7dd3fc'/><path d='M170 128v-30l24 24z' fill='#f8f4e6'/>" + line("M156 132h42l-8 11h-26z", "#fb923c", 3, "#fb923c")
    g += "<g transform='translate(312 116) rotate(8)'><rect width='62' height='84' rx='6' fill='#7f1d1d' stroke='#fde68a' stroke-width='3'/><circle cx='31' cy='32' r='15' fill='none' stroke='#fde68a' stroke-width='3'/><path d='M16 60h30M22 70h18' stroke='#fde68a' stroke-width='4' stroke-linecap='round'/></g>" + li("brush", 346, 150, 18, "#fde68a", 3.4)
    return g + "".join(med(x, 196, "check", "#34d399", 17) for x in (156, 200, 244))
def sc_calendar(c):
    g = GROUND + "<rect x='62' y='20' width='276' height='204' rx='12' fill='#2a3b5e' stroke='#a5b4ce' stroke-width='4'/><rect x='62' y='20' width='276' height='26' rx='10' fill='#ef4a6b'/>" + "".join(f"<rect x='{x}' y='10' width='9' height='22' rx='4' fill='#e8eef8'/>" for x in (110, 196, 281))
    on = {1: ("star", "#38bdf8"), 3: ("brush", "#f472b6"), 4: ("wave", "#34d399"), 6: ("star", "#818cf8"), 9: ("box", "#fbbf24")}
    for m in range(1, 13):
        x, y = 74 + (m - 1) % 4 * 65, 55 + (m - 1) // 4 * 55
        if m in on: ic, col = on[m]; g += f"<rect x='{x}' y='{y}' width='57' height='47' rx='6' fill='#fff7d6'/><path d='M{x} {y}l-13 7v35l13 5z' fill='{col}'/>" + (f"<g transform='translate({x+32} {y+27})'><path d='M0-17l15 11-6 21H-9l-6-21z' fill='#2563eb'/><path d='M0-17v32M-15-6L0 1 15-6' stroke='#bfdbfe' stroke-width='2' fill='none'/></g>" if m == 1 else li(ic, x + 32, y + 27, 28, "#18284a", 3)) + T(x + 5, y + 14, str(m), 13, "#475569", 700)
        else: g += f"<rect x='{x}' y='{y}' width='57' height='47' rx='6' fill='#18284a' stroke='#475a94' stroke-width='2'/>" + T(x + 28, y + 30, str(m), 17, "#94a3b8", 700, "middle")
    return g
def sc_crystal(c):
    r = random.Random(7); g = GROUND + "<path d='M112 226q0-12 12-12h152q12 0 12 12z' fill='#8a5a34'/>" + line("M124 214q0-34 16-52M276 214q0-34-16-52M140 162l12 8M260 162l-12 8", "#c98c5a", 9) + "<circle cx='200' cy='104' r='104' fill='#38bdf8' opacity='.1'/><circle cx='200' cy='104' r='80' fill='#1d4ed8' stroke='#93c5fd' stroke-width='3'/>"
    for k in range(46):
        a = r.random() * 6.28; d = 66 * r.random() ** .5; x, y, s, q = 200 + d * math.cos(a), 104 + d * math.sin(a), 8 + 8 * r.random(), r.randrange(60)
        g += f"<g transform='translate({x:.0f} {y:.0f}) rotate({q}) scale({s/10:.2f})'><path d='M0-10L9-3 6 9-6 9-9-3z' fill='{('#2563eb', '#3b82f6', '#60a5fa', '#0ea5e9')[k % 4]}'/><path d='M0-10L9-3 0 1-9-3z' fill='#dbeafe' opacity='.55'/></g>"
    g += "".join(line(f"M{x} {y-9}v18M{x-9} {y}h18", "#fff", 2.4) for x, y in ((150, 44), (262, 70), (240, 156)))
    return g + dots("M270 142Q306 150 318 162", "#fde68a", 2.6) + "<path d='M318 150h62v38h-62l-12-19z' fill='#fde68a'/><circle cx='319' cy='169' r='4' fill='#0b1220'/>" + T(352, 175, "1/32", 18, "#0b1220", 700, "middle")
def sc_belts(c):
    g = GROUND + line("M128 176v50M98 226h60", "#8a5a34", 9) + "<path d='M112 22h32v18q34 6 44 24-16 34-10 60 2 28-4 56H82q-6-28-4-56 6-26-10-60 10-18 44-24z' fill='#a5b4ce'/><ellipse cx='128' cy='22' rx='16' ry='6' fill='#94a3b8'/>"
    g += "<path d='M74 92q54 18 108 0v17q-54 18-108 0z' fill='#0ea5e9'/><path d='M77 138q51 16 102 0v17q-51 16-102 0z' fill='#7c3aed'/><rect x='118' y='99' width='20' height='16' rx='4' fill='#fde68a'/><rect x='118' y='144' width='20' height='16' rx='4' fill='#fde68a'/><circle cx='154' cy='74' r='9' fill='#ef4a6b' stroke='#fff' stroke-width='3'/>"
    g += line("M163 74Q214 60 236 88M180 104Q210 112 236 112M178 150Q214 156 236 138", "#94a3b8", 3)
    g += "<rect x='236' y='56' width='150' height='112' rx='12' fill='#0b1220' stroke='#e8eef8' stroke-width='4'/>" + line("M250 90h22l6-14 8 26 8-20 5 8h72", "#f87171", 3.4) + line("M250 124q14-22 30 0t30 0 30 0 30 0", "#38bdf8", 3.4) + line("M250 148q14-16 30 0t30 0 30 0 30 0", "#818cf8", 3.4)
    return g + line("M311 168v44M276 226q0-14 35-14t35 14", "#94a3b8", 5)
def sc_sprout(c):
    g = GROUND + line("M200 34a10 10 0 1 1 10 10q-10 2-10 14M126 88L200 56l74 32", "#e8eef8", 5)
    g += "<path d='M160 80q40 26 80 0l46 22-18 42-24-10v52H156v-52l-24 10-18-42z' fill='#15803d'/><path d='M160 80q40 26 80 0l-8 20q-32 16-64 0z' fill='#166534'/>"
    g += "".join(f"<g transform='translate({x} {y}) rotate({q})'><path d='M0 0q-14-14 0-34 14 20 0 34z' fill='{col}'/><path d='M0-2v-24' stroke='#14532d' stroke-width='1.600'/></g>" for x, y, q, col in ((176, 134, -30, "#4ade80"), (204, 122, 12, "#86efac"), (228, 140, 40, "#4ade80"), (184, 170, 20, "#86efac"), (216, 176, -14, "#22c55e"), (142, 118, -60, "#22c55e"), (258, 118, 60, "#22c55e")))
    g += "".join(line(f"M{x} 186q{d} 14 0 28", "#a16207", 3.4) for x, d in ((170, -8), (186, 7), (200, -6), (214, 8), (230, -7))) + "<path d='M146 208h108l-10 24h-88z' fill='#b45309'/><rect x='140' y='200' width='120' height='12' rx='4' fill='#d97706'/>"
    for x, y, k in ((66, 226, 1), (98, 226, .65), (322, 226, .8)): g += f"<g transform='translate({x} {y}) scale({k})'><path d='M-8 0q4-26-2-44h20q-6 18-2 44z' fill='#f8f4e6'/><path d='M-34-42q4-36 38-36t36 36z' fill='#fb7185'/><circle cx='-10' cy='-56' r='5' fill='#fff'/><circle cx='16' cy='-62' r='6' fill='#fff'/></g>"
    return g + "".join(f"<g transform='translate({x} {y}) rotate({q})'><rect x='-13' y='-6' width='26' height='12' rx='6' fill='#22d3ee' opacity='.85'/><path d='M13 0q8-6 14 0t12 0' fill='none' stroke='#22d3ee' stroke-width='2'/></g>" for x, y, q in ((344, 66, 20), (318, 116, -30), (366, 130, 10), (52, 76, -20), (72, 122, 24)))

def sc_journey(c):
    """A person dreams and the dream is recorded; the computer has finished its papers, and its own bubble is empty."""
    g = GROUND + "<circle cx='92' cy='132' r='5' fill='#4c3fa8'/><circle cx='88' cy='117' r='8' fill='#4c3fa8'/><ellipse cx='100' cy='60' rx='92' ry='50' fill='#18284a' stroke='#818cf8' stroke-width='2.600'/>" + li("brush", 56, 58, 40, "#f0abfc", 2.8) + li("chart", 102, 58, 40, "#34d399", 2.8) + li("bulb", 148, 58, 40, "#fde68a", 2.8)
    g += f"<g transform='translate(6 149) scale(1.04)'>{sleeper(0, 0)}</g>"
    g += dots("M92 150Q128 124 152 152T206 160", "#34d399", 2.6) + "<circle cx='92' cy='150' r='4.500' fill='none' stroke='#34d399' stroke-width='2' stroke-dasharray='1 4' stroke-linecap='round'/><rect x='198' y='138' width='58' height='48' rx='7' fill='#0b1220' stroke='#34d399' stroke-width='3' stroke-dasharray='1 7' stroke-linecap='round'/>" + dots("M206 163h8l5-11 8 22 7-15 4 4h10", "#34d399", 2.8) + line("M227 187v38M212 225h30", "#94a3b8", 4)
    g += "<rect x='282' y='138' width='98' height='66' rx='6' fill='#0b1220' stroke='#a5b4ce' stroke-width='3.400'/><path d='M272 208h118l8 16H264z' fill='#94a3b8'/>"
    for y in (154, 171, 188): g += line(f"M294 {y}l4 4 7-8", "#38bdf8", 3) + line(f"M314 {y}h52", "#64748b", 4)
    return g + "<g fill='none' stroke='#a5b4ce' stroke-width='2.600' stroke-dasharray='1 7' stroke-linecap='round'><ellipse cx='328' cy='62' rx='62' ry='42'/><circle cx='331' cy='117' r='7'/></g>"
def sc_taps(c):
    g = GROUND + line("M10 40H390", "#94a3b8", 12)
    for j, (x, ic, col, on) in enumerate(((62, "cap", "#34d399", 1), (154, "brush", "#94a3b8", 0), (246, "wrench", "#38bdf8", 1), (338, "key", "#94a3b8", 0))):
        g += f"<path d='M{x-11} 40h22v20h26q8 0 8 8v16h-18v-8h-38z' fill='#a5b4ce' transform='translate(-12 0)'/>" + med(x, 32, ic, col, 21, "" if on else "3 6")
        if on: g += line(f"M{x+16} 90V150", col, 7, o=.85) + f"<circle cx='{x+16}' cy='112' r='8' fill='#facc15' stroke='#a16207' stroke-width='2'/><circle cx='{x+16}' cy='140' r='8' fill='#facc15' stroke='#a16207' stroke-width='2'/>"
        else: g += dots(f"M{x+16} 92V146", "#94a3b8", 3)
    g += "<path d='M50 156h300l-20 70H70z' fill='#8a5a34'/><path d='M54 170h292M62 198h276' stroke='#5f3c20' stroke-width='6'/><ellipse cx='200' cy='156' rx='150' ry='13' fill='#2a1a0e'/>" + "".join(f"<ellipse cx='{x}' cy='{y}' rx='11' ry='5' fill='#facc15' stroke='#a16207' stroke-width='1.500'/>" for x, y in ((74, 158), (96, 162), (118, 158), (242, 162), (264, 158), (286, 161))) + "<ellipse cx='200' cy='156' rx='150' ry='13' fill='none' stroke='#a0673f' stroke-width='5'/>"
    return g + li("flask", 200, 190, 36, "#fff7d6", 3)
def sc_octopus(c):
    g = "<path d='M-400 206q200-20 400-6t600-4v60H-400z' fill='#3b2f63'/>"
    P_ = ((40, 52, "medal", "#38bdf8"), (106, 26, "page", "#34d399"), (294, 26, "moon", "#818cf8"), (360, 52, "eye", "#22d3ee"), (34, 134, "flag", "#fb923c"), (366, 134, "bulb", "#facc15"), (92, 196, "plate", "#f472b6"), (308, 196, "doc2", "#94a3b8"))
    B_ = ((176, 112), (184, 96), (216, 96), (224, 112), (172, 126), (228, 126), (182, 138), (218, 138))
    for (x, y, ic, col), (a, b) in zip(P_, B_): g += line(f"M{a} {b}C{(a*2+x)//3} {b+34} {(a+2*x)//3} {y+(34 if y<150 else -28)} {x} {y}", "#db2777", 13)
    g += "<path d='M152 104q-4-68 48-70 52 2 48 70 0 24-14 42h-68q-14-18-14-42z' fill='#ec4899'/><circle cx='182' cy='98' r='12' fill='#fff'/><circle cx='218' cy='98' r='12' fill='#fff'/><circle cx='185' cy='100' r='6' fill='#0b1220'/><circle cx='215' cy='100' r='6' fill='#0b1220'/>" + line("M188 122q12 10 24 0", "#831843", 4) + "<circle cx='176' cy='58' r='6' fill='#f9a8d4'/><circle cx='192' cy='48' r='4' fill='#f9a8d4'/>"
    return g + "".join(med(x, y, ic, col, 21) for x, y, ic, col in P_)
def sc_garland(c):
    g = "<path d='M-20 226V120h52v106zM368 226V96h60v130z' fill='#2a3b5e'/><path d='M-26 122l32-26 32 26zM360 98l38-30 36 30z' fill='#475a94'/>" + GROUND + line("M20 40Q200 150 384 34", "#94a3b8", 3)
    for j, (ic, col) in enumerate((("moon", "#818cf8"), ("cart", "#fb923c"), ("wave", "#34d399"), ("eye", "#22d3ee"), ("heart", "#f472b6"), ("medal", "#38bdf8"), ("star", "#facc15"))):
        t = .07 + j * .143; x = (1-t)**2*20 + 2*t*(1-t)*200 + t*t*384; y = (1-t)**2*40 + 2*t*(1-t)*150 + t*t*34
        g += f"<circle cx='{x:.0f}' cy='{y+42:.0f}' r='36' fill='{col}' opacity='.16'/>" + line(f"M{x:.0f} {y:.0f}v18", "#94a3b8", 3) + f"<rect x='{x-9:.0f}' y='{y+13:.0f}' width='18' height='7' rx='2' fill='#fde68a'/><rect x='{x-20:.0f}' y='{y+20:.0f}' width='40' height='46' rx='15' fill='{col}'/>" + li(ic, round(x), round(y + 43), 25, "#0b1220", 3.4) + f"<rect x='{x-9:.0f}' y='{y+66:.0f}' width='18' height='6' rx='2' fill='#fde68a'/>"
    return g
def sc_departures(c):
    g = GROUND + line("M96 14V-10M304 14V-10", "#94a3b8", 5) + "<rect x='30' y='14' width='340' height='176' rx='10' fill='#0b1220' stroke='#94a3b8' stroke-width='5'/><rect x='30' y='14' width='340' height='30' rx='8' fill='#facc15'/>" + "<path d='M52 29l22-4 8-9 5 1-3 11 12-1 4-5 4 1-2 12-46 2z' fill='#0b1220'/>" + line("M124 29h96M300 29h48", "#0b1220", 5)
    for j, (ic, col, a, b) in enumerate((("cap", "#34d399", 84, 40), ("brush", "#38bdf8", 66, 56), ("medal", "#fbbf24", 92, 34), ("play", "#34d399", 58, 60), ("moon", "#94a3b8", 78, 44))):
        y = 60 + 28 * j; g += li(ic, 56, y, 20, "#fff", 3) + "".join(f"<rect x='{x}' y='{y-9}' width='12' height='18' rx='2' fill='#2a3b5e'/>" for x in range(82, 82 + a + 34, 15)) + "".join(f"<rect x='{x}' y='{y-9}' width='12' height='18' rx='2' fill='#2a3b5e'/>" for x in range(222, 222 + b + 28, 15)) + f"<circle cx='346' cy='{y}' r='8' fill='{col}'/>"
    return g + "<path d='M66 226v-22q0-8 8-8h24q8 0 8 8v22z' fill='#7c3aed'/>" + line("M78 196v-14h16v14", "#818cf8", 4) + "<path d='M132 226v-14q0-6 6-6h30q6 0 6 6v14z' fill='#0ea5e9'/>" + line("M146 206v-8h14v8", "#7dd3fc", 4)
def sc_rails(c):
    g = "<rect x='-400' y='0' width='1000' height='250' fill='#14532d' opacity='.35'/>"
    for d, col, ic, y in (("M92 122C170 122 190 34 330 34", "#22d3ee", "eye", 34), ("M92 122C170 122 200 92 330 92", "#ef4a6b", "drop", 92), ("M92 122C170 122 200 150 330 150", "#4ade80", "leaf", 150), ("M92 122C170 122 190 208 330 208", "#818cf8", "chart", 208)):
        g += f"<path d='{d}' fill='none' stroke='#8a5a34' stroke-width='17' stroke-dasharray='4 8'/><path d='{d}' fill='none' stroke='#a5b4ce' stroke-width='11'/><path d='{d}' fill='none' stroke='#1b3b3b' stroke-width='6'/>" + med(346, y, ic, col, 23)
    g += "<rect x='24' y='86' width='74' height='80' rx='6' fill='#475a94'/><path d='M14 88l47-34 47 34z' fill='#34d399'/><rect x='34' y='136' width='20' height='30' fill='#fde68a'/>" + li("flask", 61, 110, 34, "#fff", 3)
    return g + "<g transform='translate(168 88) rotate(-22)'><rect x='-20' y='-15' width='46' height='24' rx='6' fill='#facc15'/><rect x='6' y='-10' width='13' height='10' rx='2' fill='#0b1220'/><circle cx='-9' cy='11' r='5' fill='#0b1220'/><circle cx='15' cy='11' r='5' fill='#0b1220'/></g>"
def sc_blueprint(c):
    g = GROUND + "<g transform='rotate(-3 200 120)'><rect x='34' y='22' width='320' height='186' rx='5' fill='#1d4ed8'/>" + "".join(f"<path d='M{x} 22v186' stroke='#60a5fa' stroke-width='.8' opacity='.5'/>" for x in range(54, 350, 20)) + "".join(f"<path d='M34 {y}h320' stroke='#60a5fa' stroke-width='.8' opacity='.5'/>" for y in range(42, 206, 20))
    for k in range(8):
        a = k * math.pi / 4; x, y = 176 + 74 * math.cos(a), 115 + 62 * math.sin(a); g += f"<circle cx='{x:.0f}' cy='{y:.0f}' r='20' fill='none' stroke='#fff' stroke-width='2.4'/>" + T(round(x), round(y + 6), str((k + 2) % 8 + 1), 16, "#fff", 700, "middle") + line(f"M{176+26*math.cos(a):.0f} {115+24*math.sin(a):.0f}L{176+52*math.cos(a):.0f} {115+41*math.sin(a):.0f}", "#bfdbfe", 2)
    g += "<circle cx='176' cy='115' r='22' fill='none' stroke='#fff' stroke-width='3'/>" + li("coin", 176, 115, 28, "#fff", 2.6) + line("M282 172h54M282 184h54M282 196h34", "#bfdbfe", 2.4) + "</g>"
    g += "<circle cx='330' cy='38' r='8' fill='#facc15'/>" + line("M328 44L298 132M332 44L366 128", "#e8eef8", 6) + line("M298 132l-4 14", "#facc15", 4) + line("M366 128l5 14", "#94a3b8", 3) + line("M314 88q18 10 36 0", "#facc15", 4)
    return g + "<g transform='translate(48 206) rotate(-9)'><path d='M0 0h92v11H0z' fill='#fb923c'/><path d='M92 0l17 5.500-17 5.500z' fill='#fde68a'/><rect x='-11' width='12' height='11' rx='3' fill='#f472b6'/></g>"
def sc_puzzle(c):
    piece = lambda x, y, col, q=0: f"<g transform='translate({x} {y}) rotate({q})'><path d='M0 0h32q-8-20 10-20t10 20h32v32q20-8 20 10t-20 10v32H0V52q20 8 20-10T0 32z' fill='{col}' stroke='#0b1220' stroke-width='2'/></g>"
    g = GROUND + piece(42, 40, "#fb923c") + piece(126, 40, "#38bdf8") + piece(42, 124, "#34d399") + piece(126, 124, "#818cf8")
    g += "".join(li(ic, x, y, 32, "#0b1220", 3.2) for ic, x, y in (("cap", 92, 86), ("flask", 176, 86), ("coin", 92, 170), ("play", 176, 170)))
    g += "<g opacity='.95'>" + piece(274, 58, "#facc15", 14) + li("flag", 310, 114, 32, "#0b1220", 3.2) + "</g>" + dots("M268 130Q250 124 238 110", "#fde68a", 3.4)
    return g
def sc_streams(c):
    g = "<path d='M-400 160L-60 60 40 96 120 22 196 80 270 14 356 88 460 40 700 150v100H-400z' fill='#2a3b5e'/><path d='M120 22l-22 21 14 6 12-9 14 12 12-7zM270 14l-26 22 16 6 12-10 12 12 16-8z' fill='#e8eef8'/><path d='M-400 176q300-24 600-10t400-6v90H-400z' fill='#14532d'/>"
    S_ = ((44, 92, "heart", "#38bdf8", 1), (96, 62, "chat", "#94a3b8", 0), (148, 44, "rocket", "#94a3b8", 0), (200, 82, "flag", "#94a3b8", 0), (252, 40, "doc2", "#94a3b8", 0), (304, 50, "seal", "#94a3b8", 0), (356, 92, "chart", "#94a3b8", 0))
    for x, y, ic, col, on in S_: d = f"M{x} {y+18}C{x} {y+70} {200+(x-200)*.75:.0f} 150 {200+(x-200)*.55:.0f} 196"; g += line(d, "#38bdf8", 11) if on else dots(d, "#7dd3fc", 5)
    g += "<ellipse cx='200' cy='206' rx='142' ry='24' fill='#0ea5e9'/>" + line("M116 204q12-6 24 0t24 0M232 212q12-6 24 0t24 0", "#bae6fd", 2.6)
    return g + "".join(med(x, y, ic, "#fb923c" if on else col, 19, "" if on else "3 5") for x, y, ic, col, on in S_) + med(200, 200, "flask", "#34d399", 21)
def sc_board(c):
    g = "<rect x='24' y='10' width='352' height='218' rx='8' fill='#8a5a34'/><rect x='34' y='20' width='332' height='198' rx='4' fill='#c98c5a'/>"
    X_ = [(60 + 112 * (k % 3), 32 + 62 * (k // 3), (-4, 3, -2, 4, -3, 2, -2, 4, -4)[k]) for k in range(9)]
    g += line("M88 50L196 42 308 54 200 108 92 112 200 170 310 172", "#ef4a6b", 2, o=.9)
    for k, (x, y, q) in enumerate(X_):
        ic, col = (("eye", "#0f766e"), ("drop", "#be123c"), ("chart", "#6d28d9"), ("leaf", "#15803d"), ("shelf", "#475569"), ("chat", "#0369a1"), ("medal", "#1d4ed8"), ("cart", "#b45309"), ("doc2", "#334155"))[k]
        g += f"<g transform='rotate({q} {x+30} {y+26})'><rect x='{x}' y='{y}' width='62' height='52' rx='2' fill='#f8f4e6'/><rect x='{x+5}' y='{y+5}' width='52' height='34' fill='{col}'/>" + li(ic, x + 31, y + 22, 24, "#fff", 3) + f"<circle cx='{x+31}' cy='{y+1}' r='4.500' fill='#facc15'/><path d='M{x+12} {y+45}h38' stroke='#94a3b8' stroke-width='2.600'/></g>"
    return g
def sc_bottles(c):
    g = moon(344, 40, 17)
    for y, col, o in ((126, "#1d4ed8", .55), (152, "#0369a1", .8), (184, "#0c4a6e", 1)): g += f"<path d='M-400 {y}" + "".join(f"q25-14 50 0t50 0" for _ in range(10)) + f"V260H-400z' fill='{col}' opacity='{o}'/>"
    for x, y, q, k, ic in ((66, 116, -18, .8, "anchor"), (180, 146, 14, 1.15, "chat"), (314, 134, -12, .9, "cap")):
        g += f"<g transform='translate({x} {y}) rotate({q}) scale({k})'><path d='M-44-20h62q10 0 14 10h20v20H32q-4 10-14 10h-62q-10 0-10-10v-20q0-10 10-10z' fill='#a7f3d0' fill-opacity='.38' stroke='#d1fae5' stroke-width='3'/><rect x='50' y='-12' width='12' height='24' rx='3' fill='#c98c5a'/><rect x='-40' y='-12' width='54' height='24' rx='4' fill='#fff7d6'/><path d='M-32-4h38M-32 4h26' stroke='#94a3b8' stroke-width='3'/><circle cx='4' cy='5' r='5' fill='#ef4a6b'/></g>"
    return g + "".join(line(f"M{x} {y}q10-6 20 0t20 0", "#bae6fd", 2.6, o=.8) for x, y in ((20, 172), (120, 206), (232, 186), (330, 210)))
def sc_compass(c):
    g = "<circle cx='200' cy='118' r='106' fill='#121e34' stroke='#fbbf24' stroke-width='6'/><circle cx='200' cy='118' r='58' fill='#0b1220' stroke='#475a94' stroke-width='2.4'/>"
    for k, (ic, col) in enumerate((("plate", "#f472b6"), ("leaf", "#4ade80"), ("wave", "#2dd4bf"), ("flask", "#38bdf8"), ("bulb", "#facc15"), ("drop", "#22d3ee"), ("flag", "#94a3b8"), ("heart", "#ef4a6b"), ("box", "#fb923c"))):
        a = -math.pi / 2 + k * 2 * math.pi / 9; g += med(round(200 + 82 * math.cos(a)), round(118 + 82 * math.sin(a)), ic, col, 18)
    return g + "<g transform='rotate(38 200 118)'><path d='M200 66l13 52h-26z' fill='#ef4a6b'/><path d='M200 170l13-52h-26z' fill='#e8eef8'/></g><circle cx='200' cy='118' r='7' fill='#fbbf24'/>"
def sc_lenses(c):
    g = GROUND + "<rect x='60' y='190' width='280' height='26' rx='6' fill='#8a5a34'/>"
    for x, y, ic, col in ((62, 92, "box", "#fb923c"), (154, 70, "flask", "#34d399"), (246, 92, "chart", "#818cf8"), (338, 70, "cart", "#facc15")):
        g += line(f"M{x} {y+40}V194", "#94a3b8", 8) + f"<circle cx='{x}' cy='{y}' r='38' fill='{col}' fill-opacity='.2' stroke='{col}' stroke-width='6'/>" + li(ic, x, y, 42, "#fff", 2.4) + line(f"M{x-24} {y-12}q6-14 18-17", "#fff", 3.4, o=.7)
    return g
def sc_maquette(c):
    g = "<rect x='-400' y='196' width='1000' height='60' fill='#5f3c20'/><rect x='38' y='172' width='324' height='26' rx='4' fill='#c98c5a'/><rect x='50' y='164' width='300' height='10' fill='#e8d3b0'/>"
    for x, w, h, ic in ((66, 52, 58, "cap"), (128, 46, 96, "code"), (184, 58, 74, "flask"), (252, 42, 112, "gear"), (304, 38, 48, "page")):
        g += f"<path d='M{x} 164v-{h}h{w}v{h}z' fill='#f8f4e6'/><path d='M{x} {164-h}l12-12h{w}l-12 12z' fill='#fff'/><path d='M{x+w} 164v-{h}l12-12v{h+12}z' fill='#cdbf9f'/>" + li(ic, x + w / 2, 164 - h / 2, min(w, h) * .55, "#8a7a58", 3)
    g += "<g transform='translate(30 206)'><rect width='220' height='20' rx='3' fill='#fbbf24'/>" + "".join(f"<path d='M{x} 0v{10 if (x-8) % 40 else 15}' stroke='#5f3c20' stroke-width='2'/>" for x in range(8, 216, 10)) + "</g>"
    g += line("M44 164V34M34 34h20M34 164h20", "#facc15", 3) + line("M37 42l7-8 7 8M37 156l7 8 7-8", "#facc15", 3)
    return g + "<g transform='translate(276 214) rotate(-7)'><path d='M0 0h84v9H0z' fill='#38bdf8'/><path d='M84 0l14 4.500-14 4.500z' fill='#fde68a'/></g>"
def sc_onekey(c):
    g = GROUND
    for x, h, ic, col in ((196, 96, "cap", "#34d399"), (248, 128, "play", "#fb923c"), (300, 108, "page", "#38bdf8"), (352, 136, "brush", "#f472b6")):
        g += f"<rect x='{x-22}' y='{226-h}' width='44' height='{h}' rx='5' fill='#2a3b5e'/><path d='M{x-27} {228-h}L{x} {204-h}l27 24z' fill='{col}'/>" + li(ic, x, 250 - h, 26, "#fff", 3) + f"<path d='M{x-13} 226v-34q0-13 13-13t13 13v34z' fill='{col}'/><circle cx='{x}' cy='200' r='4.500' fill='#0b1220'/><path d='M{x-2.5} 200h5l2 13h-9z' fill='#0b1220'/>"
    g += "<g transform='rotate(-16 90 128)'><circle cx='52' cy='128' r='36' fill='none' stroke='#fbbf24' stroke-width='15'/><path d='M88 121h86v15H88zM140 134h12v22h-12zM160 134h14v28h-14z' fill='#fbbf24'/></g>" + li("person", 52, 139, 32, "#fff", 3)
    return g
def sc_vase(c):
    g = "<path d='M-400 206H600v50H-400z' fill='#5f3c20'/><path d='M-400 206H600' stroke='#8a5a34' stroke-width='6'/>"
    out = "M170 40h60l-8 26q54 26 54 76 0 40-44 62h-64q-44-22-44-62 0-50 54-76z"
    g += f"<path d='{out}' fill='#22d3ee' fill-opacity='.1' stroke='#a5f3fc' stroke-width='3' stroke-dasharray='5 7'/>"
    g += "<path d='M168 204q-44-22-44-62 0-16 6-30l42 20 12 40-8 32z' fill='#c2703d'/><path d='M176 204l10-34 40-10 12 40-6 4z' fill='#d98a50'/><path d='M132 108q12-28 46-42l16 26-20 38z' fill='#d98a50'/><path d='M170 132l12 40 44-12' fill='none' stroke='#fbbf24' stroke-width='4'/><path d='M132 110l42 20 20-38' fill='none' stroke='#fbbf24' stroke-width='4'/><path d='M136 158q12 8 26 8M148 96l24-12' stroke='#5b2f16' stroke-width='4' fill='none' stroke-linecap='round'/>"
    for x, y, q, p in ((306, 176, 14, "M0 0l34-10 8 30-26 8z"), (346, 104, -20, "M0 0l28 4-6 30-26-8z"), (300, 66, 24, "M0 0l30-8 4 24-26 6z"), (44, 184, -8, "M0 0l32-12 6 26-28 6z")): g += f"<path transform='translate({x} {y}) rotate({q})' d='{p}' fill='#c2703d' stroke='#f0b080' stroke-width='2'/>"
    g += dots("M300 80Q270 78 240 84", "#a5f3fc", 3) + dots("M344 118Q300 116 262 128", "#a5f3fc", 3) + med(66, 60, "page", "#94a3b8", 20) + med(66, 122, "eye", "#22d3ee", 20)
    return g
def sc_telephone(c):
    g = GROUND + "<path d='M58 206q-4-66 34-86h76q38 20 34 86z' fill='#0ea5e9'/><circle cx='130' cy='164' r='34' fill='#0b1220'/><circle cx='130' cy='164' r='11' fill='#e8eef8'/>"
    for k in range(9): a = math.radians(-210 + k * 32); g += f"<circle cx='{130+23*math.cos(a):.1f}' cy='{164+23*math.sin(a):.1f}' r='4.500' fill='#7dd3fc'/>"
    g += "<path d='M46 106q-6-34 26-36 14 0 16 16h84q2-16 16-16 32 2 26 36-4 10-20 10-18 0-20-14H86q-2 14-20 14-16 0-20-10z' fill='#0369a1'/>" + "<path d='M202 190q22 10 24-8t20-8' fill='none' stroke='#7dd3fc' stroke-width='5' stroke-linecap='round'/>"
    g += "<rect x='246' y='84' width='126' height='88' rx='7' fill='#94a3b8'/><rect x='253' y='91' width='112' height='74' rx='3' fill='#0b1220'/><path d='M234 206l12-32h126l12 32z' fill='#a5b4ce'/>" + li("code", 309, 118, 40, "#22d3ee", 3) + line("M276 148h36M320 148h22", "#475a94", 4)
    return g + med(270, 42, "check", "#34d399", 21) + med(340, 42, "check", "#34d399", 21)
def sc_signpost(c):
    g = "<path d='M-400 206q300-30 600-10t400-4v60H-400z' fill='#14532d'/>" + moon(48, 48, 15) + "<path d='M192 226V22h16v204z' fill='#8a5a34'/><path d='M190 22l10-12 10 12z' fill='#a0673f'/>"
    for y, r, col, ic, w in ((30, 1, "#34d399", "flask", 128), (64, 0, "#818cf8", "seal", 136), (98, 1, "#fb923c", "play", 112), (132, 0, "#fbbf24", "shelf", 124), (166, 1, "#22d3ee", "code", 134)):
        d = f"M180 {y}h{w}l18 14-18 14h-{w}z" if r else f"M220 {y}h-{w}l-18 14 18 14h{w}z"; x = 180 + w - 14 if r else 220 - w + 14
        g += f"<path d='{d}' fill='{col}'/>" + li(ic, x, y + 14, 22, "#0b1220", 3.6) + (line(f"M194 {y+14}h{w-52}", "#0b1220", 5, o=.55) if r else line(f"M206 {y+14}h-{w-52}", "#0b1220", 5, o=.55))
    return g
def sc_cobweb(c):
    g = "<path d='M-10-10L110 236M410-10L292 236M-10 70L410 176M-10 190L410 44M200-10V236' stroke='#64748b' stroke-width='2' fill='none'/>"
    for r in (32, 62, 94):
        pts = [(200 + 1.5 * r * math.cos(a), 118 + r * math.sin(a)) for a in [math.radians(x) for x in (14.2, 64, 90, 116, 160.8, 194.2, 244, 270, 296, 340.8)]]
        g += "<path d='M" + "".join(f"{x:.0f} {y:.0f}Q{(x+x2)/2*.9+20:.0f} {(y+y2)/2*.9+11.8:.0f} " for (x, y), (x2, y2) in zip(pts, pts[1:] + pts[:1])) + f"{pts[0][0]:.0f} {pts[0][1]:.0f}' fill='none' stroke='#cbd5e1' stroke-width='2'/>"
    for x, y, ic, col in ((108, 86, "person", "#f472b6"), (290, 82, "flask", "#34d399"), (292, 158, "page", "#38bdf8"), (112, 156, "globe", "#fbbf24"), (200, 40, "play", "#fb923c"), (200, 202, "flag", "#818cf8")): g += med(x, y, ic, col, 20)
    return g + "<path d='M184 112q-18-12-26-4M184 120q-18 0-24 10M216 112q18-12 26-4M216 120q18 0 24 10' stroke='#e8eef8' stroke-width='3' fill='none' stroke-linecap='round'/><ellipse cx='200' cy='120' rx='19' ry='17' fill='#e8eef8'/><circle cx='194' cy='116' r='3.500' fill='#0b1220'/><circle cx='206' cy='116' r='3.500' fill='#0b1220'/>" + line("M193 125q7 5 14 0", "#0b1220", 2.4)
def sc_balloons(c):
    g = GROUND
    for x, y, col, s, ic in ((58, 70, "#38bdf8", "14", "flask"), (142, 50, "#f472b6", "11", "page"), (228, 74, "#34d399", "7", "seal"), (322, 52, "#fbbf24", "5", "code")):
        g += line(f"M{x} {y+40}Q{x+9} {y+80} {x} 190", "#cbd5e1", 2.4) + f"<ellipse cx='{x}' cy='{y}' rx='34' ry='40' fill='{col}'/><path d='M{x-6} {y+46}l6-8 6 8z' fill='{col}'/>" + line(f"M{x-20} {y-12}q3-14 14-18", "#fff", 4, o=.6) + T(x, y + 11, s, 30, "#0b1220", 700, "middle") + f"<path d='M{x-28} 226l5-34q1-6 8-6h30q7 0 8 6l5 34z' fill='#64748b'/>" + li(ic, x, 207, 25, "#fff", 3)
    return g
def sc_van(c):
    g = GROUND + line("M-400 224H600", "#94a3b8", 3) + "<g transform='translate(-34 0)'><rect x='118' y='74' width='158' height='124' rx='6' fill='#0d9488'/><path d='M276 110h46q8 0 12 8l22 38v42h-80z' fill='#14b8a6'/><path d='M290 122h28l16 30h-44z' fill='#bae6fd'/><rect x='118' y='178' width='238' height='14' fill='#0f766e'/>"
    for x in (164, 312): g += f"<circle cx='{x}' cy='200' r='22' fill='#0b1220' stroke='#94a3b8' stroke-width='6'/><circle cx='{x}' cy='200' r='6' fill='#94a3b8'/>"
    g += li("page", 197, 122, 62, "#ccfbf1", 2.6) + "".join(line(f"M{x} {y}h{w}", "#5eead4", 4, o=.6) for x, y, w in ((76, 100, 26), (62, 122, 40), (84, 144, 18)))
    return g + "</g><rect x='2' y='176' width='46' height='42' fill='#c98c5a'/><path d='M2 190h46M25 176v14' stroke='#8a5a34' stroke-width='3'/>" + "<g transform='translate(-16 0)'><path d='M378 226v-74' stroke='#8a5a34' stroke-width='6'/><path d='M352 126h40l16 14-16 14h-40z' fill='#fbbf24'/>" + li("door", 372, 140, 20, "#0b1220", 3.6) + "</g>"
def sc_torch(c):
    g = "<path d='M120 104L420 34V214z' fill='#fde68a' opacity='.16'/>" + GROUND
    g += "<path d='M66 60V40' stroke='#94a3b8' stroke-width='5'/><circle cx='66' cy='36' r='7' fill='#22d3ee'/><rect x='30' y='58' width='72' height='56' rx='14' fill='#a5b4ce'/><rect x='40' y='70' width='52' height='26' rx='11' fill='#0b1220'/><circle cx='55' cy='83' r='6' fill='#22d3ee'/><circle cx='78' cy='83' r='6' fill='#22d3ee'/><rect x='38' y='120' width='56' height='66' rx='12' fill='#94a3b8'/><path d='M50 186v36M82 186v36' stroke='#64748b' stroke-width='13'/><path d='M90 136q18 4 26-16' stroke='#64748b' stroke-width='11' fill='none' stroke-linecap='round'/><rect x='106' y='94' width='28' height='17' rx='4' fill='#fbbf24' transform='rotate(-4 120 102)'/>"
    for x, y, ic, col, on in ((196, 170, "code", "#38bdf8", 1), (258, 170, "gear", "#818cf8", 1), (320, 170, "clock", "#94a3b8", 0), (228, 112, "cap", "#34d399", 1), (290, 112, "play", "#fb923c", 1)):
        g += (f"<rect x='{x}' y='{y}' width='54' height='54' rx='6' fill='{col}'/>" + li(ic, x + 27, y + 28, 32, "#0b1220", 3.2)) if on else (f"<rect x='{x}' y='{y}' width='54' height='54' rx='6' fill='#0b1220' stroke='#fde68a' stroke-width='3' stroke-dasharray='5 6'/>" + li(ic, x + 27, y + 28, 30, "#fde68a", 2.6))
    return g
def sc_clockwork(c):
    def cog(x, y, r, n, col):
        return "".join(f"<rect x='{x-r*.16:.1f}' y='{y-r-r*.17:.1f}' width='{r*.32:.1f}' height='{r*.4:.1f}' rx='2' fill='{col}' transform='rotate({k*360/n:.1f} {x} {y})'/>" for k in range(n)) + f"<circle cx='{x}' cy='{y}' r='{r}' fill='{col}'/><circle cx='{x}' cy='{y}' r='{r*.62:.0f}' fill='#0b1220'/>"
    g = "<g transform='translate(-24 0)'><rect x='34' y='12' width='332' height='206' rx='26' fill='#2a3b5e' stroke='#fbbf24' stroke-width='7'/>"
    for x, y, r, n, col, ic in ((118, 88, 48, 12, "#2dd4bf", "page"), (214, 132, 44, 11, "#fbbf24", "code"), (300, 78, 40, 10, "#f472b6", "globe"), (96, 180, 21, 8, "#94a3b8", ""), (310, 176, 24, 8, "#818cf8", "")): g += cog(x, y, r, n, col) + (li(ic, x, y, r * .75, "#fff", 3) if ic else "")
    return g + "<path d='M366 108h20v14h-20z' fill='#94a3b8'/><path d='M386 92q26 0 26 23t-26 23z' fill='#fbbf24'/></g>"
def sc_honeycomb(c):
    hexa = lambda x, y, r: "M" + "L".join(f"{x+r*math.cos(math.radians(60*k-30)):.1f} {y+r*math.sin(math.radians(60*k-30)):.1f}" for k in range(6)) + "z"
    g = ""
    I = (("shelf", 134, 58), ("flask", 192, 58), ("seal", 250, 58), ("page", 105, 108), ("play", 163, 108), ("doc2", 221, 108), ("cap", 279, 108), ("pencil", 163, 158), ("code", 221, 158))
    for k, (ic, x, y) in enumerate(I): g += f"<path d='{hexa(x, y + 8, 31)}' fill='{'#f59e0b' if k % 2 else '#fbbf24'}' stroke='#92400e' stroke-width='3'/>" + li(ic, x, y + 8, 30, "#451a03", 3.2)
    g += "<path d='M221 196q-3 12 0 20 6-8 0-20z' fill='#fbbf24'/>" + dots("M368 196Q300 214 268 184", "#fde68a", 3)
    return g + "<g transform='translate(344 58)'><ellipse cx='-8' cy='-20' rx='11' ry='19' fill='#bae6fd' opacity='.85' transform='rotate(-24 -8 -20)'/><ellipse cx='12' cy='-20' rx='11' ry='19' fill='#bae6fd' opacity='.85' transform='rotate(18 12 -20)'/><ellipse rx='28' ry='18' fill='#fbbf24'/><path d='M-6-17v34M7-17v34' stroke='#451a03' stroke-width='7'/><circle cx='-26' cy='-2' r='13' fill='#a5b4ce'/><circle cx='-30' cy='-3' r='4' fill='#0e7490'/><path d='M-30-14l-7-11' stroke='#a5b4ce' stroke-width='3'/><circle cx='-38' cy='-27' r='3.500' fill='#22d3ee'/></g>"
