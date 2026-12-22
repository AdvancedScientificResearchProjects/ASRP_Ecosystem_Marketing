"""Timelines and stacks, redrawn from assets/diagrams/03, 12, 06 and 07 (PNG, mixed languages).

Every label is transcribed from the source PNG; nothing is added. English and Russian versions
are separate files. Run through tools/build_diagrams.py.

03 and 12 share one small timeline engine (broken time axis, lanes, staggered labels). Events whose
source gives only a year are drawn as a bar over that year on the lane, never as a point with an
invented month; events with a month only sit at mid-month.
"""
from svgkit import (Canvas, text, wrap, text_width, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, MUTED, INK,
                    LINE, PANEL, BG0, BG1, FS_SMALL, RED)
import diagrams_core as core

OUT = "docs/assets/diagrams/"
W = 1200

MONTHS_RU = ["январь", "февраль", "март", "апрель", "май", "июнь", "июль", "август", "сентябрь",
             "октябрь", "ноябрь", "декабрь"]
MONTHS_RU_GEN = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября",
                 "октября", "ноября", "декабря"]
MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def dt(lang, y, m=None, d=None):
    """Date label: (y), (y, m) or (y, m, d) in the given language."""
    if m is None:
        return "%d" % y
    if lang == "en":
        return ("%d %s %d" % (d, MONTHS_EN[m - 1], y)) if d else "%s %d" % (MONTHS_EN[m - 1], y)
    if d:
        return "%d %s %d" % (d, MONTHS_RU_GEN[m - 1], y)
    return "%s %d" % (MONTHS_RU[m - 1].capitalize(), y)


# --- timeline engine --------------------------------------------------------------------------
PLOT_L, PLOT_R = 212, 1176
SEG_A = (6.0, 21.0)      # month index (months since Jan 2017): 1 Jul 2017 .. 1 Oct 2018 (2018 copyrights)
SEG_B = (84.0, 114.0)    # 1 Jan 2024 .. 1 Jul 2026
GAP = 40
SCALE = (PLOT_R - PLOT_L - GAP) / ((SEG_A[1] - SEG_A[0]) + (SEG_B[1] - SEG_B[0]))
XA0 = PLOT_L
XA1 = XA0 + (SEG_A[1] - SEG_A[0]) * SCALE
XB0 = XA1 + GAP
XB1 = PLOT_R


def set_axis(b_end):
    """Moves the end of the second axis segment (month index) and rescales; 03 runs to the end of 2026 so the
    2026 era pill fits on one line, 12 keeps the default."""
    global SEG_B, SCALE, XA1, XB0
    SEG_B = (SEG_B[0], b_end)
    SCALE = (PLOT_R - PLOT_L - GAP) / ((SEG_A[1] - SEG_A[0]) + (SEG_B[1] - SEG_B[0]))
    XA1 = XA0 + (SEG_A[1] - SEG_A[0]) * SCALE
    XB0 = XA1 + GAP


SEG_B_DEFAULT = SEG_B[1]


def mi(y, m, d=15):
    return (y - 2017) * 12 + (m - 1) + (d - 1) / 30.0


def xpos(m_index):
    if SEG_A[0] <= m_index <= SEG_A[1]:
        return XA0 + (m_index - SEG_A[0]) * SCALE
    if SEG_B[0] <= m_index <= SEG_B[1]:
        return XB0 + (m_index - SEG_B[0]) * SCALE
    raise SystemExit("date outside the drawn axis segments: %r" % m_index)


def ev_x(ev):
    y, m, d = ev["date"]
    if m is None:
        return None  # year only, drawn as a bar
    return xpos(mi(y, m, d if d else 15))


def lay_label(ev, lw, pad=8):
    """(title lines, body lines) wrapped to the label width."""
    inner = lw - 2 * pad
    t = wrap(ev["title"], FS_SMALL, inner, True)
    b = []
    for ln in ev["lines"]:
        b += wrap(ln, FS_SMALL, inner)
    return t, b


def label_h(ev, lw, pad=8):
    t, b = lay_label(ev, lw, pad)
    return pad + 22 * len(t) + 22 * len(b) + pad - 4  # = svgkit box rows (FS_SMALL + 7 per line)


def timeline(cv, y0, lanes, lw, bar_note=None, epochs=None, break_note=None, lane_w=196):
    """Draws epoch strip, lanes and axis starting at y0. Returns the y below the axis."""
    y = y0
    lane_layout = []
    # pre-compute label placements per lane
    for lane in lanes:
        evs = sorted(lane["events"], key=lambda e: (e["date"][0], e["date"][1] or 0, e["date"][2] or 0))
        placed = []  # (row, x0, x1, ev, mx)
        for ev in evs:
            x = ev_x(ev)
            if x is None:
                yy = ev["date"][0]
                xa, xb = xpos(mi(yy, 1, 1)), xpos(min(mi(yy, 12, 31), SEG_B[1]))
                mx = (xa + xb) / 2
                ev["_bar"] = (xa, xb)
            else:
                mx = x
            ok = False
            lw0, lw = lw, ev.get("lw", lw)  # a wide card may take fewer lines (round 8: 03 patent lane)
            for row in range(6):
                for side in (1, -1):
                    for off in (-lw / 2 + 14, -lw / 2 + 7, -90, -45, 0, 45, 90, lw / 2 - 14):  # left first: room for later events
                        lx0 = mx - lw / 2 + off
                        lx0 = max(PLOT_L, min(PLOT_R - lw, lx0))
                        if not (lx0 + 6 <= mx <= lx0 + lw - 6):
                            continue
                        clash = False
                        for (r2, a0, a1, e2, m2) in placed:
                            sd2, rw2 = (1, r2) if r2 >= 0 else (-1, -r2 - 1)
                            if sd2 != side:
                                continue
                            if rw2 == row and not (lx0 + lw + 8 <= a0 or lx0 >= a1 + 8):
                                clash = True
                            if rw2 < row and a0 - 4 <= mx <= a1 + 4 and abs(m2 - mx) > 1 and not any(abs(q[4] - mx) <= 1 for q in placed):
                                clash = True
                            if rw2 > row and lx0 - 4 <= m2 <= lx0 + lw + 4 and abs(m2 - mx) > 1:
                                clash = True
                        if not clash:
                            placed.append((row if side == 1 else -row - 1, lx0, lx0 + lw, ev, mx))
                            ok = True
                            break
                    if ok:
                        break
                if ok:
                    break
            lw = lw0
            if not ok:
                raise SystemExit("cannot place label %r" % ev["title"])
        nb = max([p[0] + 1 for p in placed if p[0] >= 0] + [0])
        na = max([-p[0] for p in placed if p[0] < 0] + [0])
        # each label row is as tall as its own tallest label (one tall card no longer inflates every row)
        hb = [max([label_h(p[3], p[2] - p[1]) for p in placed if p[0] == k] + [0]) for k in range(nb)]
        ha = [max([label_h(p[3], p[2] - p[1]) for p in placed if p[0] == -k - 1] + [0]) for k in range(na)]
        rh = (ha, hb)
        lane_h = 24 + sum(ha) + sum(hb) + (na + nb) * 10 + 14
        inner = lane_w - 8 - 20  # the lane's own label box (title + sub lines) must fit too
        lab_rows = len(wrap((lane["glyph"] + "\u00a0" + lane["name"]).strip(), FS_SMALL, inner, True)) * 22
        lab_rows += sum(len(wrap(s, FS_SMALL, inner)) * 22 for s in lane.get("sub", []))
        lane_h = max(lane_h, 10 + lab_rows + 10 - 4)
        lane_layout.append((lane, placed, na, nb, rh, lane_h))

    # epoch strip
    if epochs:
        eh = 84
        for (lab, a, b) in epochs:
            cv.box(round(a, 1), y, round(b - a - 4, 1), lab[0], lab[1:], stroke=MUTED, h=eh, title_size=FS_SMALL,
                   pad=4, center=True)
        y += eh + 14
    body_top = y
    total_h = sum(l[5] for l in lane_layout) + 8 * (len(lanes) - 1)
    # epoch tint bands behind lanes
    if epochs:
        for i, (lab, a, b) in enumerate(epochs):
            if i % 2 == 0:
                cv.add("<rect x='%s' y='%s' width='%s' height='%s' fill='%s' fill-opacity='0.55'/>"
                       % (round(a, 1), body_top, round(b - a, 1), total_h, BG1))
    for lane, placed, na, nb, rh, lane_h in lane_layout:
        col = lane["color"]
        cv.box(24, y, lane_w - 8, (lane["glyph"] + "\u00a0" + lane["name"]).strip(), lane.get("sub", []), stroke=col,
               h=lane_h, title_size=FS_SMALL, pad=10, valign="middle")
        ha, hb = rh
        natural = 24 + sum(ha) + sum(hb) + (na + nb) * 10 + 14
        track = y + 12 + sum(ha) + na * 10 + 8 + (lane_h - natural) / 2
        cv.add("<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='2'/>" % (XA0, track, XA1, track, LINE))
        cv.add("<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='2'/>" % (XB0, track, XB1, track, LINE))
        boxes, marks = [], []
        for (row, a0, a1, ev, mx) in placed:
            eh = label_h(ev, a1 - a0)
            if row >= 0:
                ly = track + 16 + sum(hb[:row]) + row * 10
            else:
                k = -row - 1
                ly = track - 16 - sum(ha[:k]) - k * 10 - eh
            col_e = ev.get("color", col)
            ly_end = (ly - 2) if row >= 0 else (ly + eh + 2)
            cv.add("<line x1='%.1f' y1='%s' x2='%.1f' y2='%s' stroke='%s' stroke-width='1.6' stroke-dasharray='4 4'/>"
                   % (mx, track, mx, ly_end, col_e))
            if "_bar" in ev:
                xa, xb = ev["_bar"]
                cv.add("<rect x='%.1f' y='%s' width='%.1f' height='8' rx='4' fill='%s' fill-opacity='0.7'/>"
                       % (xa, track - 4, xb - xa, col_e))
            same = [q for q in placed if abs(q[4] - mx) <= 1]
            k = same.index((row, a0, a1, ev, mx))
            gx = mx + (k - (len(same) - 1) / 2.0) * 15
            if "marks" in ev:  # one label for several close dates: a glyph at each exact date
                for (my, mm, md), mg, mc in ev["marks"]:
                    marks.append(("%.1f" % xpos(mi(my, mm, md)), mg, mc))
            elif "_bar" not in ev:
                marks.append(("%.1f" % gx, ev["glyph"], col_e))
            boxes.append((a0, ly, ev, col_e, eh, ev.get("lw", lw)))
        # markers last, with a dark halo, so they stay >= 3:1 against a year bar or the track (WCAG 1.4.11)
        for gx_, g_, c_ in marks:
            if g_ == "○":  # the text ring renders too thin: draw it (r 7, stroke 2.4) with the same halo
                cv.add("<circle cx='%s' cy='%s' r='7' fill='%s' stroke='%s' stroke-width='2.4'/>" % (gx_, track, BG0, c_))
                continue
            cv.add(text(gx_, track + 7, g_, 20, c_, "middle", 800).replace(
                "<text ", "<text stroke='%s' stroke-width='4' stroke-linejoin='round' paint-order='stroke' " % BG0, 1))
        for a0, ly, ev, col_e, eh, bw in boxes:
            cv.box(round(a0, 1), ly, bw, ev["title"], ev["lines"], stroke=col_e, h=eh, title_size=FS_SMALL, pad=8,
                   valign="top")
        y += lane_h + 8
    y -= 8
    # axis
    ay = y + 10
    cv.add("<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='2'/>" % (XA0, ay, XA1, ay, MUTED))
    cv.add("<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='2'/>" % (XB0, ay, XB1, ay, MUTED))
    ticks = [(mi(2018, 1, 1), "2018")] + [(mi(yy, 1, 1), str(yy)) for yy in (2024, 2025, 2026)]
    for yy, mm in ((2017, 10), (2018, 4), (2018, 7)):
        pass
    for m_index in [12 + q * 3 for q in range(0, 1)] + [84 + q * 3 for q in range(0, 13)]:
        if m_index >= SEG_B[1] or m_index in (84, 96, 108, 12):  # quarter ticks; none on the axis end
            continue
        cv.add("<line x1='%.1f' y1='%s' x2='%.1f' y2='%s' stroke='%s' stroke-width='1.4'/>"
               % (xpos(m_index), ay, xpos(m_index), ay + 6, MUTED))
    for m_index, lab in ticks:
        x = xpos(m_index)
        cv.add("<line x1='%.1f' y1='%s' x2='%.1f' y2='%s' stroke='%s' stroke-width='2.4'/>" % (x, ay - 3, x, ay + 10, INK))
        cv.add(text("%.1f" % x, ay + 28, lab, 15, INK, "middle", 700))
    gx = (XA1 + XB0) / 2
    cv.add("<path d='M%.1f,%s l-6,12 M%.1f,%s l-6,12' stroke='%s' stroke-width='2' fill='none'/>"
           % (gx + 4, ay - 6, gx + 12, ay - 6, MUTED))
    if break_note:
        for i, ln in enumerate(break_note):
            cv.label(gx, ay + 52 + i * 17, ln, FS_SMALL, MUTED, "middle", box=GAP + 150)
    y = ay + 36 + (len(break_note) * 17 + 16 if break_note else 0) + 12
    if bar_note:
        cv.add("<rect x='%s' y='%s' width='40' height='8' rx='4' fill='%s' fill-opacity='0.7'/>" % (24, y - 8, MUTED))
        cv.label(74, y, bar_note, FS_SMALL, MUTED)
        y += 16
    return y


def words(lang, lanes):
    """Plain-language description of every event, for <desc>."""
    parts = []
    for lane in lanes:
        evs = ["%s, %s" % (e["title"], "; ".join(e["lines"])) for e in lane["events"]]
        parts.append("%s: %s." % (lane["name"], " | ".join(evs)))
    return " ".join(parts)


# --- 03 accreditations timeline ---------------------------------------------------------------
def ev3(lang, date, tr, glyph, en, ru):
    """date = (y, m, d); label = date + wording."""
    return {"date": date, "glyph": glyph, "title": dt(lang, *date), "lines": (en if lang == "en" else ru).split("|")}


def acc_lanes(lang):
    e = lambda date, gl, en, ru, **kw: dict(ev3(lang, date, None, gl, en, ru), **kw)
    L = lang == "en"
    # Patent applications and copyrights: ASRP_Patents_Hub README + metadata.yaml (checked 2026-12-21).
    # Filed by ASRP researchers as individuals, not company events; 7 applications in 6 families, none granted.
    return [
        {"name": "Legal entity" if L else "Юр. лицо", "glyph": "■", "color": BLUE, "events": [
            e((2017, 10, 10), "■", "ASRP LLC filed (FL)", "ASRP LLC зарегистрирована"),
            e((2018, 2, 28), "■", "FL LLC name change", "Смена названия FL"),
            e((2024, 1, 27), "■", "KZ TOO filed (Baikonur)", "ТОО зарегистрирована (Байконур)"),
            e((2025, 6, 10), "■", "FL LLC reinstated", "FL LLC восстановлена"),
            e((2026, 2, 28), "■", "FL LLC 2026 report + address change", "Отчёт FL LLC 2026 + смена адреса"),
        ]},
        {"name": "Patent applications" if L else "Патентные заявки", "glyph": "▲", "color": VIOLET,
         "sub": ["7 in 6\u00a0families · none granted · filed by researchers as individuals" if L else
                 "7 в 6\u00a0семействах · не выданы · поданы исследователями как физлицами"], "events": [
            e((2025, 6, 20), "▲", "ASRP.art|KZ 2025/0592.1", "ASRP.art|KZ 2025/0592.1"),
            e((2025, 9, 20), "▲", "Inspira-X|KZ 2025/0914.1", "Inspira-X|KZ 2025/0914.1"),
            e((2025, 11, 8), "▲", "FBHFS, GFS, Biophotonic|KZ 2025/1095.1–1097.1",
              "FBHFS, GFS, Биофотон.|KZ 2025/1095.1–1097.1", lw=240),
            e((2026, 3, 24), "▲", "ASRP.drift|KZ 2026/0347.1", "ASRP.drift|KZ 2026/0347.1"),
        ]},
        # the 7th application took the international route: its own lane, so March 2026 is two cards, not one
        {"name": "PCT application" if L else "Заявка PCT", "glyph": "▲", "color": VIOLET,
         "sub": ["the 7th application" if L else "7-я заявка"], "events": [
            e((2026, 3, 7), "×", "ASRP.art · PCT/KZ2026/000010|deemed withdrawn 12\u00a0May 2026",
              "ASRP.art · PCT/KZ2026/000010|считается отозванной 12\u00a0мая 2026", color=RED),
        ]},
        {"name": "US copyright (works)" if L else "Авторское право США", "glyph": "©", "color": TEAL,
         "sub": ["works, not patents" if L else "произведения, не патенты"], "events": [
            dict(e((2018, 9, None), "©", "27 Aug · Global Foresight System|8 Sep · Body Food System",
                   "27 авг. · Global Foresight System|8 сент. · Body Food System"),
                 title="Aug–Sep 2018" if L else "Авг.–сент. 2018", marks=[((2018, 9, 1), "©", TEAL)]),
            e((2026, 1, 4), "©", "Bearer of Souls (painting, ASRP.art)", "«Bearer of Souls» (картина, ASRP.art)"),
        ]},
        {"name": "Paper / preprint" if L else "Статьи", "glyph": "●", "color": TEAL, "events": [
            e((2024, 1, None), "●", "Preprint · Dream Sync", "Препринт · Мнемоника"),
            e((2024, None, None), "●", "Peer-review · ASRP.drift", "Публикация · ASRP.drift"),
            e((2024, 10, None), "●", "Whitepaper · GMS/GFS", "Whitepaper · GMS/GFS"),
            e((2025, 1, None), "●", "Journal pub. · JIBF", "Журнал · JIBF"),
        ]},
        {"name": "Accreditation" if L else "Аккредитации", "glyph": "◆", "color": GOLD, "events": [
            e((2025, 8, 22), "◆", "Tesla Business Program", "Бизнес-программа Tesla"),
            e((2025, 9, 16), "◆", "DARPA BAA proposal-portal access", "Доступ к порталу заявок DARPA BAA"),
        ]},
        {"name": "Event" if L else "Событие", "glyph": "★", "color": GREEN, "events": [
            e((2025, 9, 11), "★", "Theta Hackathon · Berlin", "Хакатон Theta · Берлин"),
            e((2025, 11, None), "★", "AstanaHub · Industry 4.0 Pitch", "AstanaHub · питч Industry 4.0"),
        ]},
        {"name": "OSF preregistration" if L else "Предрег. OSF", "glyph": "○", "color": AMBER, "events": [
            e((2026, 4, None), "○", "OSF · Yeast preregistration", "OSF · Предрегистрация: дрожжи"),
        ]},
    ]


ACC = {
    "en": {
        "title": "ASRP credentials timeline",
        "sub": "Legal entities, patent applications (not patents), copyrights, papers, accreditations, events",
        "tag": "ASRP · CREDENTIALS",
        # (label, start, end) as month indices (None: the segment edge); positions come after set_axis
        "epochs": [(["2017–2018 · Foundation"], "A0", "A1"),
                   (["2024 · Science & KZ"], "B0", mi(2025, 1, 1)),
                   (["2025 · Accreditations"], mi(2025, 1, 1), mi(2026, 1, 1)),
                   (["2026 · Filings + OSF"], mi(2026, 1, 1), "B1")],
        "break": ["2019–2023", "(no events)"],
        "bar": "bar over a year: only the year is given in the source",
    },
    "ru": {
        "title": "Хронология аккредитаций ASRP",
        "sub": "Юр. лица, патентные заявки (не патенты), авторские права, статьи, аккредитации, события",
        "tag": "ASRP · АККРЕДИТАЦИИ",
        "epochs": [(["2017–2018 · Основание"], "A0", "A1"),
                   (["2024 · Наука и KZ"], "B0", mi(2025, 1, 1)),
                   (["2025 · Аккредитации"], mi(2025, 1, 1), mi(2026, 1, 1)),
                   (["2026 · Заявки + OSF"], mi(2026, 1, 1), "B1")],
        "break": ["2019–2023", "(событий нет)"],
        "bar": "полоса над годом: в источнике указан только год",
    },
}


def accreditations(lang):
    c = ACC[lang]
    lanes = acc_lanes(lang)
    desc = (c["title"] + ". " + words(lang, lanes))
    probe = Canvas(W, 2000, c["title"], desc, c["title"], c["sub"], c["tag"])
    set_axis(mi(2027, 1, 1))  # the whole of 2026: the 2026 era pill fits on one line
    try:
        edge = lambda v: {"A0": XA0, "A1": XA1, "B0": XB0, "B1": XB1}[v] if isinstance(v, str) else xpos(v)
        ep = [(lab, edge(a), edge(b)) for (lab, a, b) in c["epochs"]]
        end = timeline(probe, 96, lanes, 190, c["bar"], ep, c["break"])
        H = int(end + 20)
        cv = Canvas(W, H, c["title"], desc, c["title"], c["sub"], c["tag"])
        timeline(cv, 96, acc_lanes(lang), 190, c["bar"], ep, c["break"])
    finally:
        set_axis(SEG_B_DEFAULT)
    cv.save(OUT + "03-accreditations-timeline.%s.svg" % lang)


# --- 12 company epochs ------------------------------------------------------------------------
def company_lanes(lang):
    L = lang == "en"
    d = lambda *a: dt(lang, *a)
    kz = [
        {"date": (2024, 1, 27), "glyph": "■", "color": BLUE, "title": d(2024, 1, 27),
         "lines": ["■ " + ("filed · Baikonur" if L else "регистрация · Байконур")]},
    ]
    fl = [
        {"date": (2017, 10, 10), "glyph": "■", "color": BLUE, "title": d(2017, 10, 10),
         "lines": ["■ " + ("filed" if L else "регистрация")]},
        {"date": (2018, 2, 28), "glyph": "◆", "color": TEAL, "title": d(2018, 2, 28),
         "lines": ["◆ " + ("name change" if L else "смена названия")]},
        # one card per date: everything filed on 10 Jun 2025 (and on 28 Feb 2026) shares one label
        {"date": (2025, 6, 10), "glyph": "↺", "color": MUTED, "title": d(2025, 6, 10),
         "lines": ["↺ " + ("reinstatement" if L else "восстановление"),
                   "● " + ("annual reports 2024 + 2025 filed" if L else "поданы годовые отчёты за 2024 и 2025")]},
        {"date": (2026, 2, 28), "glyph": "●", "color": GREEN, "title": d(2026, 2, 28),
         "lines": ["● " + ("annual report 2026 filed" if L else "подан годовой отчёт за 2026"),
                   "◐ " + ("address change · St. Petersburg, FL" if L else "смена адреса · St. Petersburg, FL")]},
    ]
    return [
        {"name": 'TOO "PNIR" (%s)' % ("Kazakhstan" if L else "Казахстан"), "glyph": "", "color": VIOLET,
         "sub": ["BIN 240140033296", "Address for patent correspondence only; the applications were filed by "
                 "researchers as individuals, not by the company" if L else
                 "Только адрес для патентной переписки; заявки поданы исследователями как физлицами, не компанией"],
         "events": kz},
        {"name": "ASRP LLC (Florida)" if L else "ASRP LLC (Флорида)", "glyph": "", "color": BLUE,
         "sub": ["Doc L17000209665"], "events": fl},
    ]


EPOCH12 = {
    "en": {"title": "Legal entities: registration epochs",
           "sub": "Two companies and their registry events by date (patent applications are not company events)",
           "tag": "ASRP · LEGAL", "break": ["axis break", "2019–2023"],
           "legend": [("■", BLUE, "filed"), ("◆", TEAL, "name change"), ("↺", MUTED, "reinstatement"),
                      ("●", GREEN, "annual report filed"), ("◐", GREEN, "address change")]},
    "ru": {"title": "Юр. лица: хронология регистраций",
           "sub": "Две компании и события их реестров по датам (патентные заявки — не события компаний)",
           "tag": "ASRP · ЮР. ЛИЦА", "break": ["разрыв оси", "2019–2023"],
           "legend": [("■", BLUE, "регистрация"), ("◆", TEAL, "смена названия"), ("↺", MUTED, "восстановление"),
                      ("●", GREEN, "подан годовой отчёт"), ("◐", GREEN, "смена адреса")]},
}


def glyph_legend(cv, x, y, items, width, gap=28):
    """One legend line of text glyphs: glyph in its colour, then the word in muted. Returns the last baseline."""
    x0 = x
    for g, col, word in items:
        need = 22 + text_width(word, FS_SMALL)
        if x > x0 and x + need > x0 + width:
            x, y = x0, y + 26
        cv.add(text("%.1f" % (x + 7), y, g, 17, col, "middle", 800))
        cv.add(text("%.1f" % (x + 22), y, word, FS_SMALL, MUTED))
        x += need + gap
    return y


def epochs12(lang):
    c = EPOCH12[lang]
    lanes = company_lanes(lang)
    desc = c["title"] + ". " + words(lang, lanes)
    probe = Canvas(W, 2000, c["title"], desc, c["title"], c["sub"], c["tag"])
    end = timeline(probe, 96, company_lanes(lang), 178, None, None, c["break"])
    end = glyph_legend(probe, 24, end + 8, c["legend"], W - 48)
    cv = Canvas(W, int(end + 22), c["title"], desc, c["title"], c["sub"], c["tag"])
    end = timeline(cv, 96, company_lanes(lang), 178, None, None, c["break"])
    glyph_legend(cv, 24, end + 8, c["legend"], W - 48)
    cv.save(OUT + "12-company-epochs.%s.svg" % lang)


# --- 06 funding stack -------------------------------------------------------------------------
FUND = {
    "en": {
        "title": "Funding stack",
        "sub": "Seven sources and their status as stated by the project (2026-Q2); patron gifts are support, not revenue",
        "tag": "ASRP · FUNDING",
        # (source, detail, (status kind, status word)); statuses from the Funding Sources list in docs/FUNDING.md
        "src": [("Patrons", ["≈$165k gifts, owner-reported, not verified"], ("live", "active (stated)")),
                ("Investors", ["non-equity co-operation"], ("dev", "information only")),
                ("Crowdfunding", ["Inspira-X campaign"], ("plan", "planned")),
                ("Government contracts", ["civilian and defense tenders"], ("plan", "target")),
                ("Research grants", ["agri UA / MD · foundations"], ("dev", "in pipeline, not awarded")),
                ("B2B licensing", ["talks, no agreement"], ("dev", "in pipeline")),
                ("Ads & Affiliate", ["ASRP.media CPM / CPC · Amazon"], ("live", "active (stated)"))],
        "ops": "Operations & R&D", "prod": "Products, studies & patent applications",
        "loop": "results attract new patrons (intended, not measured)",
        "note": ("HOW MONEY IS COUNTED", ["Patron gifts are support, not revenue or payment.",
                                          "Open, pipeline, planned and target sources are not income.",
                                          "Statuses and sums are the project's own, not independently verified."]),
        "legend": [("arrow", MUTED, False, "money flow"), ("arrow", VIOLET, True, "intended loop"),
                   ("glyph", "live", "active (stated)"), ("glyph", "dev", "open / in pipeline"),
                   ("glyph", "plan", "planned / target (dashed)")],
        "desc": ("Seven funding sources with their status as stated by the project (2026-Q2): Patrons (about $165k "
                 "in gifts, owner-reported, not verified; active, stated), Investors (non-equity co-operation; "
                 "information only), Crowdfunding (Inspira-X campaign; planned), Government contracts (civilian and defense "
                 "tenders; target), Research grants (agri UA / MD, foundations; in pipeline, not awarded), B2B "
                 "licensing (talks, no agreement; in pipeline), Ads and Affiliate (ASRP.media CPM / CPC, Amazon; "
                 "active, stated). All seven feed Operations and R&D, which feeds Products, studies and patent "
                 "applications. A dashed arrow back to Patrons is the intended loop: results attract new patrons "
                 "(not measured). Patron gifts are support, not revenue; open, pipeline, planned and target "
                 "sources are not income."),
    },
    "ru": {
        "title": "Стек финансирования",
        "sub": "Семь источников и их статус со слов проекта (2026-Q2); пожертвования меценатов — поддержка, не выручка",
        "tag": "ASRP · ФИН",
        "src": [("Меценаты", ["≈$165 тыс. пожертвований, со слов владельца, не проверено"], ("live", "активно (заявлено)")),
                ("Инвесторы", ["сотрудничество без долей"], ("dev", "только информация")),
                ("Краудфандинг", ["кампания Inspira-X"], ("plan", "планируется")),
                ("Госзаказы", ["гражданские и оборонные тендеры"], ("plan", "цель")),
                ("Научные гранты", ["агро UA / MD · фонды"], ("dev", "в работе, не получены")),
                ("Лицензирование B2B", ["переговоры, соглашения нет"], ("dev", "в работе")),
                ("Реклама и партнёрка", ["ASRP.media CPM / CPC · Amazon"], ("live", "активно (заявлено)"))],
        "ops": "Операции и R&D", "prod": "Продукты, исследования и патентные заявки",
        "loop": "результаты привлекают новых меценатов (замысел, не измерено)",
        "note": ("КАК СЧИТАЮТСЯ ДЕНЬГИ", ["Пожертвования меценатов — поддержка, не выручка и не оплата.",
                                         "Открытые, ожидаемые, планируемые и целевые источники — не доход.",
                                         "Статусы и суммы — со слов проекта, независимо не проверены."]),
        "legend": [("arrow", MUTED, False, "поток денег"), ("arrow", VIOLET, True, "задуманная петля"),
                   ("glyph", "live", "активно (заявлено)"), ("glyph", "dev", "открыто / в работе"),
                   ("glyph", "plan", "планируется / цель (пунктир)")],
        "desc": ("Семь источников финансирования и их статус со слов проекта (2026-Q2): меценаты (около $165 тыс. "
                 "пожертвований, со слов владельца, не проверено; активно, заявлено), инвесторы (сотрудничество без "
                 "долей; только информация), краудфандинг (кампания Inspira-X; планируется), госзаказы (гражданские и "
                 "оборонные тендеры; цель), научные гранты (агро UA / MD, фонды; в работе, не получены), "
                 "лицензирование B2B (переговоры, соглашения нет; в работе), реклама и партнёрка (ASRP.media "
                 "CPM / CPC, Amazon; активно, заявлено). Все семь питают операции и R&D, которые питают продукты, "
                 "исследования и патентные заявки. Пунктирная стрелка обратно к меценатам — задуманная петля: "
                 "результаты привлекают новых меценатов (не измерено). Пожертвования меценатов — поддержка, не выручка; "
                 "открытые, ожидаемые, планируемые и целевые источники — не доход."),
    },
}


def fund_cards(cv, c, x, y, w, gap=10):
    """The seven source cards, equal height, left-aligned text. Returns the rects."""
    specs = [dict(title=t, lines=l, status=[s]) for t, l, s in c["src"]]
    h = max(core.sbox(Canvas(10, 10, "t", "d"), 0, 0, w, title_size=16, **s)[3] for s in specs)
    out = []
    for s in specs:
        out.append(core.sbox(cv, x, y, w, h=h, title_size=16, **s))
        y += h + gap
    return out


def fund_note(cv, c, x, y, w):
    t, lines = c["note"]
    cv.add(text(x, y, t, FS_SMALL, MUTED, "start", 700, 1.2, w))
    y += 28
    for ln in lines:
        for i, part in enumerate(wrap(ln, FS_SMALL, w - 18)):
            if i == 0:
                cv.add("<circle cx='%s' cy='%s' r='3' fill='%s'/>" % (x + 4, y - 5, MUTED))
            cv.add(text(x + 18, y, part, FS_SMALL, INK))
            y += 21
        y += 4
    return y


def funding(lang):
    c = FUND[lang]

    def draw(cv):
        sx, sw, y0, ry = 24, 440, 128, 104
        cards = fund_cards(cv, c, sx, y0, sw)
        bus = 500
        ys = [b[1] + b[3] / 2 for b in cards]
        for b, yy in zip(cards, ys):
            cv.arrow([(sx + sw + 3, yy), (bus - 3, yy)], color=MUTED)
        cv.add("<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='2'/>" % (bus, ys[0], bus, ys[-1], MUTED))
        mid = ys[3]
        ox, ow, oh = 540, 250, 96
        ops = cv.box(ox, mid - oh / 2, ow, c["ops"], [], stroke=TEAL, h=oh, title_size=17, center=True)
        cv.arrow([(bus, mid), (ox - 4, mid)], color=MUTED)
        px = 830
        pw = W - 24 - px
        prod = cv.box(px, mid - oh / 2, pw, c["prod"], [], stroke=TEAL, h=oh, title_size=17, center=True)
        cv.arrow([(ox + ow + 3, mid), (px - 4, mid)], color=MUTED)
        cv.arrow([(px + pw / 2, mid - oh / 2 - 4), (px + pw / 2, ry), (sx + sw / 2, ry), (sx + sw / 2, y0 - 4)],
                 color=VIOLET, dashed=True)
        for i, ln in enumerate(wrap(c["loop"], FS_SMALL, px + pw / 2 - 12 - bus - 20, True)):
            cv.label(px + pw / 2 - 12, ry + 24 + 20 * i, ln, FS_SMALL, VIOLET, "end", 600)
        nb = cards[-1][1] + cards[-1][3]
        nh = fund_note(Canvas(10, 10, "t", "d"), c, 0, 36, W - 24 - ox - 48) + 6  # fit the text, sit on the card baseline
        slot = len(cv.o)
        fund_note(cv, c, ox + 24, nb - nh + 36, W - 24 - ox - 48)
        frag = cv.o[slot:]
        del cv.o[slot:]
        cv.panel(ox, nb - nh, W - 24 - ox, nh, None, LINE)
        cv.o.extend(frag)
        return core.legend_row(cv, 24, nb + 40, c["legend"], W - 48)

    end = draw(Canvas(W, 2000, c["title"], c["desc"]))
    cv = Canvas(W, int(end + 22), c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    draw(cv)
    cv.save(OUT + "06-funding-stack.%s.svg" % lang)


# --- 07 frequency ladder ----------------------------------------------------------------------
LAD = {
    "en": {
        "title": "Frequency ladder of content",
        "sub": "From a journal paper down to short video, bot and course; audience sizes are targets, not measured",
        "tag": "ASRP · LADDER",
        "rungs": [("ASRP.science", ["Self-published paper (peer review not documented)", "target: ~1K readers"], ("live", "live (stated)")),
                  ("ASRP.media", ["Science-popularising article", "target: ~100K readers"], ("live", "live (stated)")),
                  ("YouTube @ASRPtech", ["Explainer video", "target: ~1M viewers"], ("dev", "in development")),
                  ("TikTok / Shorts / Reels", ["30-sec hook", "target: ~10M views"],
                   ("stated", "channels exist (stated)")),
                  ("Arcanum12th_BOT", ["Funnel entry"], ("live", "live (stated)")),
                  ("Arcanum12th.education", ["Course"], ("dev", "in development"))],
        "aff": ("Affiliate sale", [], ("live", "active (stated)")), "aff_lab": ["Amazon affiliate", "banners"],
        "legend": "affiliate banners lead to an affiliate sale", "next": "next rung",
        "sleg": [("glyph", "live", "live / active (stated)"), ("glyph", "dev", "in development"),
                 ("glyph", "stated", "stated, not verified")],
    },
    "ru": {
        "title": "Частотная лестница контента",
        "sub": "От статьи в журнале до короткого видео, бота и курса; размеры аудитории — цели, не замеры",
        "tag": "ASRP · ЛЕСТНИЦА",
        "rungs": [("ASRP.science", ["Самостоятельно изданная статья (рецензирование не задокументировано)", "цель: ~1K читателей"], ("live", "работает (заявлено)")),
                  ("ASRP.media", ["Научпоп-статья", "цель: ~100K читателей"], ("live", "работает (заявлено)")),
                  ("YouTube @ASRPtech", ["Видео-разбор", "цель: ~1M зрителей"], ("dev", "в разработке")),
                  ("TikTok / Shorts / Reels", ["30-сек хук", "цель: ~10M просмотров"],
                   ("stated", "каналы есть (заявлено)")),
                  ("Arcanum12th_BOT", ["Вход в воронку"], ("live", "работает (заявлено)")),
                  ("Arcanum12th.education", ["Курс"], ("dev", "в разработке"))],
        "aff": ("Партнёрская продажа", [], ("live", "активно (заявлено)")), "aff_lab": ["Баннеры партнёров", "Amazon"],
        "legend": "партнёрские баннеры ведут к партнёрской продаже", "next": "следующая ступень",
        "sleg": [("glyph", "live", "работает / активно (заявлено)"), ("glyph", "dev", "в разработке"),
                 ("glyph", "stated", "заявлено, не проверено")],
    },
}


def lad_desc(c):
    return (c["title"] + ". " + "; ".join("%s: %s (%s)" % (n, ", ".join(b), s[1]) for n, b, s in c["rungs"]) + ". "
            + c["aff"][0] + " (" + " ".join(c["aff_lab"]) + "; " + c["aff"][2][1] + ").")


def lad_legend(c):
    return [("arrow", MUTED, False, c["next"]), ("arrow", VIOLET, True, c["legend"])] + c["sleg"]


def ladder(lang):
    c = LAD[lang]
    r = c["rungs"]
    desc = lad_desc(c)
    # a shallower, wider staircase: less empty corner space; card borders follow the status glyph
    bw, step, gap, y0 = 600, 104, 24, 110
    bh = max(core.sbox(Canvas(10, 10, "t", "d"), 0, 0, bw, n, b, [s], title_size=16)[3] for n, b, s in r)
    extra = core.legend_row(Canvas(10, 10, "t", "d"), 24, 0, lad_legend(c), W - 48)  # 26 per extra legend row
    H = y0 + len(r) * bh + (len(r) - 1) * gap + 70 + extra
    cv = Canvas(W, H, c["title"], desc, c["title"], c["sub"], c["tag"])
    boxes = []
    for i, (name, body, st) in enumerate(r):
        x = 40 + i * step
        y = y0 + i * (bh + gap)
        boxes.append(core.sbox(cv, x, y, bw, name, body, [st], h=bh, title_size=16, center=True))
    for i in range(len(r) - 1):
        a, b = boxes[i], boxes[i + 1]
        ax = b[0] + 50
        cv.arrow([(ax, a[1] + a[3] + 3), (ax, b[1] - 4)], color=MUTED)
    m = boxes[1]
    ax_x = W - 40 - 280
    aff = core.sbox(cv, ax_x, m[1], 280, c["aff"][0], c["aff"][1], [c["aff"][2]], h=bh, title_size=16, center=True)
    cv.arrow([(m[0] + m[2] + 3, m[1] + m[3] / 2), (ax_x - 4, m[1] + m[3] / 2)], color=VIOLET, dashed=True)
    gapw = ax_x - (m[0] + m[2]) - 16
    lab = wrap(" ".join(c["aff_lab"]), FS_SMALL, gapw, True)
    for i, ln in enumerate(lab):  # stacked above the arrow, inside the gap between the two cards
        cv.label("%.1f" % ((m[0] + m[2] + ax_x) / 2), "%.1f" % (m[1] + m[3] / 2 - 12 - (len(lab) - 1 - i) * 18),
                 ln, FS_SMALL, INK, "middle", 600)
    core.legend_row(cv, 24, H - 24 - extra, lad_legend(c), W - 48)
    cv.save(OUT + "07-frequency-ladder.%s.svg" % lang)


def build():
    for lang in ("en", "ru"):
        accreditations(lang)
        epochs12(lang)
        funding(lang)
        ladder(lang)
