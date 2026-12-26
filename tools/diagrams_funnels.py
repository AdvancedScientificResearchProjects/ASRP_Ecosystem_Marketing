"""Step-funnel diagrams, redrawn from assets/diagrams/04, 13, 14, 15 and 16 (PNG, mixed languages).

One grammar for all five: numbered stage cards, arrows between them, the final outcome stage with a
gold outline, long chains wrapped onto a second row. Labels are transcribed from the source PNG;
nothing is added. English and Russian are separate files. Run through tools/build_diagrams.py.
"""
from svgkit import (Canvas, text, wrap, TEAL, VIOLET, GOLD, AMBER, GREEN, INK, MUTED, PANEL, BG0, FS_SMALL, FS_KICKER,
                    RADIUS)
import diagrams_core as core

OUT = "docs/assets/diagrams/"
W = 1200
M = 24


def right(b):
    return (b[0] + b[2] + 3, b[1] + b[3] / 2)


def left(b):
    return (b[0] - 4, b[1] + b[3] / 2)


def top(b, dx=0):
    return (b[0] + b[2] / 2 + dx, b[1] - 4)


def bottom(b, dx=0):
    return (b[0] + b[2] / 2 + dx, b[1] + b[3] + 3)


def badge(cv, b, n, color):
    """Small numbered disc sitting on the top-left corner of a stage card."""
    cx, cy = b[0] + 22, b[1]
    cv.add("<circle cx='%s' cy='%s' r='13' fill='%s' stroke='%s' stroke-width='1.6'/>" % (cx, cy, BG0, color))
    cv.add(text(cx, cy + 5, n, FS_SMALL, INK, "middle", 800))


def stage(cv, x, y, w, h, n, title, lines=(), status=(), final=False):
    if status and status[0][0] in core.GLYPH:
        # status kinds (diagrams_core.GLYPH): glyph + word, outline from the first status (dashed = not reached)
        b = core.sbox(cv, x, y, w, title, lines, status, h=h, title_size=15, center=True)
        badge(cv, b, n, core.stroke_of(status[0][0])[0])
        return b
    col = VIOLET if final else TEAL  # an outcome is a goal, not a built thing: never gold
    b = cv.box(x, y, w, title, lines, status, stroke=col, h=h, title_size=15, center=True)
    badge(cv, b, n, col)
    return b


def chain(cv, stages, per_row, y0, h, gap, rowgap):
    """Numbered stage cards, `per_row` per row; the last card is the outcome. Returns the boxes."""
    w = (W - 2 * M - (per_row - 1) * gap) / per_row
    boxes = []
    for i, (n, title, lines, status) in enumerate(stages):
        r, c = divmod(i, per_row)
        boxes.append(stage(cv, round(M + c * (w + gap), 1), y0 + r * (h + rowgap), round(w, 1), h, n, title,
                           lines, status, final=(i == len(stages) - 1)))
    for i in range(len(boxes) - 1):
        a, b = boxes[i], boxes[i + 1]
        if (i + 1) % per_row:
            cv.arrow([right(a), left(b)])
        else:
            ym = a[1] + a[3] + rowgap / 2
            cv.arrow([bottom(a), (a[0] + a[2] / 2, ym), (b[0] + b[2] / 2, ym), top(b)])
    return boxes


def dashed_panel(cv, x, y, w, h, label, color):
    cv.add("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' fill-opacity='1' stroke='%s' "
           "stroke-dasharray='7 6'/>" % (x, y, w, h, RADIUS + 2, PANEL, color))
    cv.add(text(x + 16, y + 28, label, FS_KICKER, color, "start", 800, 0.6, w - 32))


LEG_STEP = {"en": ("next step", "final stage (outcome)"), "ru": ("следующий шаг", "финальная стадия (результат)")}


def legend(cv, lang, y, extra=()):
    a, b = LEG_STEP[lang]
    cv.legend(M, y, [("solid", TEAL, a), ("dot", VIOLET, b)] + list(extra))


# --- 04 UAP ----------------------------------------------------------------------------------
UAP = {
    "en": {
        "title": "UAP Reverse Engineering → Defense Contracts",
        "sub": "A target route to defense R&D money; no contract or grant so far (2026-Q2)",
        "tag": "ASRP · FUNNEL",
        "desc": ("Five-step target funnel; no contract or grant so far (2026-Q2). 1 Open reverse-engineering "
                 "study: public repository on GitHub, descriptive results only. 2 Scientific publication (ASRP.science): "
                 "target. 3 LinkedIn visibility: in use (stated). 4 Prime-contractor inbound: target. "
                 "5 Sub-contract / R&D grant, the final stage: target, no contract; target buyers DoD, VA, "
                 "DARPA-class."),
        "st": [("Open reverse-engineering study", ["on GitHub"], [("check", "repo public"), ("check", "descriptive results only")]),
               ("Scientific publication", ["(ASRP.science)"], [("plan", "target")]),
               ("LinkedIn visibility", [], [("live", "in use (stated)")]),
               ("Prime-contractor inbound", [], [("plan", "target")]),
               ("Sub-contract / R&D grant", ["target buyers: DoD · VA · DARPA-class"], [("plan", "target"), ("plan", "no contract")])],
        "leg": [("arrow", TEAL, False, "next step"), ("glyph", "check", "public repo"),
                ("glyph", "live", "in use (stated)"), ("glyph", "plan", "target / not yet (dashed)")],
    },
    "ru": {
        "title": "Реверс UAP → Оборонные подряды",
        "sub": "Целевой маршрут к оборонным R&D-деньгам; контрактов и грантов пока нет (2026-Q2)",
        "tag": "ASRP · ВОРОНКА",
        "desc": ("Целевая воронка из пяти шагов; контрактов и грантов пока нет (2026-Q2). 1 Открытое "
                 "исследование по реверс-инжинирингу: открытый репозиторий на GitHub, только описательные результаты. "
                 "2 Научная публикация (ASRP.science): цель. 3 Видимость в LinkedIn: используется (заявлено). "
                 "4 Входящие от крупных подрядчиков: цель. 5 Субконтракт / R&D-грант — финальная стадия: цель, "
                 "контракта нет; целевые заказчики DoD, VA, уровня DARPA."),
        "st": [("Открытый реверс-инжиниринг", ["на GitHub"], [("check", "репо открыт"), ("check", "описательные результаты")]),
               ("Научная публикация", ["(ASRP.science)"], [("plan", "цель")]),
               ("Видимость в LinkedIn", [], [("live", "используется")]),
               ("Входящие от крупных подрядчиков", [], [("plan", "цель")]),
               ("Субконтракт / R&D-грант", ["целевые заказчики: DoD · VA · уровня DARPA"],
                [("plan", "цель"), ("plan", "контракта нет")])],
        "leg": [("arrow", TEAL, False, "следующий шаг"), ("glyph", "check", "открытый репозиторий"),
                ("glyph", "live", "используется (заявлено)"), ("glyph", "plan", "цель / ещё нет (пунктир)")],
    },
}


def uap(lang):
    c = UAP[lang]
    H = 354
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    chain(cv, [(str(i + 1), t, l, s) for i, (t, l, s) in enumerate(c["st"])], 5, 114, 182, 22, 0)
    core.legend_row(cv, M, H - 26, c["leg"], W - 2 * M)
    cv.save(OUT + "04-uap-funnel.%s.svg" % lang)


# --- 13 plasma --------------------------------------------------------------------------------
PLASMA = {
    "en": {
        "title": "Blood Plasma / Hyperbolic Biomed → Medical Centers",
        "sub": "Three steps, then three possible outcomes: targets, no agreement signed",
        "tag": "ASRP · FUNNEL",
        "desc": ("Three steps in a row, then three possible outcomes. 1 Blood plasma study, exploratory pilot, "
                 "effect not confirmed (public study). 2 Open repo + analysis (ASRP.science, LinkedIn; repo public). 3 LinkedIn posts "
                 "timed to topic interest (in use, stated). Step 3 leads to three outcomes: 4a Cortical Labs, a contact, not a partnership "
                 "(talks, no agreement); 4b medical centers and pharma (target); 4c biocomputing companies (target)."),
        "st": [("Blood plasma study", ["(exploratory pilot,", "effect not confirmed)"], [("check", "public study")]),
               ("Open repo + analysis", ["(ASRP.science · LinkedIn)"], [("check", "repo public")]),
               ("LinkedIn posts timed to topic interest", [], [("live", "in use (stated)")])],
        "out": [("4a", "Cortical Labs", ["contact, not a partnership"], [("plan", "talks, no agreement")]),
                ("4b", "Medical centers · pharma", [], [("plan", "target")]),
                ("4c", "Biocomputing companies", [], [("plan", "target")])],
        "leg": [("arrow", TEAL, False, "next step"), ("glyph", "check", "public study / repo"),
                ("glyph", "live", "in use (stated)"), ("glyph", "plan", "not reached: target or talks (dashed)")],
    },
    "ru": {
        "title": "Плазма крови / Hyperbolic Biomed → Медцентры",
        "sub": "Три шага, затем три возможных результата: цели, соглашений нет",
        "tag": "ASRP · ВОРОНКА",
        "desc": ("Три шага подряд, затем три возможных результата. 1 Исследование плазмы крови, поисковый пилот, "
                 "эффект не подтверждён (открытое исследование). 2 Открытый репо + анализ (ASRP.science, LinkedIn; репо "
                 "открыт). 3 Посты в LinkedIn на пике интереса к теме (используется, заявлено). Шаг 3 ведёт к трём результатам: 4a Cortical Labs — "
                 "контакт, не партнёрство (переговоры, соглашения нет); 4b медцентры и фарма (цель); "
                 "4c биокомпьютерные компании (цель)."),
        "st": [("Исследование плазмы крови", ["(поисковый пилот,", "эффект не подтверждён)"], [("check", "открытое исследование")]),
               ("Открытый репо + анализ", ["(ASRP.science · LinkedIn)"], [("check", "репо открыт")]),
               ("Посты в LinkedIn на пике интереса к теме", [], [("live", "используется (заявлено)")])],
        "out": [("4a", "Cortical Labs", ["контакт, не партнёрство"], [("plan", "переговоры, соглашения нет")]),
                ("4b", "Медцентры · фарма", [], [("plan", "цель")]),
                ("4c", "Биокомпьютерные компании", [], [("plan", "цель")])],
        "leg": [("arrow", TEAL, False, "следующий шаг"), ("glyph", "check", "открытое исследование / репо"),
                ("glyph", "live", "используется (заявлено)"),
                ("glyph", "plan", "не достигнуто: цель или переговоры (пунктир)")],
    },
}


def plasma(lang):
    c = PLASMA[lang]
    H = 530
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    w, h, gap = 236, 160, 40
    ymid = 290
    boxes = []
    for i, (t, l, st) in enumerate(c["st"]):
        boxes.append(stage(cv, M + i * (w + gap), ymid - h / 2, w, h, str(i + 1), t, l, st))
    for a, b in zip(boxes, boxes[1:]):
        cv.arrow([right(a), left(b)])
    ow, oh, ox = 320, 116, W - M - 320
    last = boxes[-1]
    for k, (n, t, l, s) in enumerate(c["out"]):
        oy = 104 + k * (oh + 16)
        o = stage(cv, ox, oy, ow, oh, n, t, l, s, final=True)
        cy = oy + oh / 2
        sx = last[0] + last[2] + 3
        bus = (sx + ox) / 2
        cv.arrow([(sx, ymid), (bus, ymid), (bus, cy), (ox - 4, cy)] if abs(cy - ymid) > 1 else [(sx, ymid), (ox - 4, ymid)])
    core.legend_row(cv, M, H - 26, c["leg"], W - 2 * M)
    cv.save(OUT + "13-plasma-funnel.%s.svg" % lang)


# --- 14 agri ----------------------------------------------------------------------------------
AGRI = {
    "en": {
        "title": "Agricultural study → agri grants & food security",
        "head": "Agricultural study → agri grants & food security",
        "sub": "A target route: the field trial is designed, with no results yet; every later step is a target (2026-Q2)",
        "tag": "ASRP · FUNNEL",
        "desc": ("Six-step target funnel in two rows (2026-Q2). 1 Agricultural trial: public "
                 "study repository; trial designed, no results yet. 2 Pilot photo reports: preliminary, "
                 "not proof of an effect. 3 Grant proposals (UA / MD post-conflict soil restoration): target. "
                 "4 Pilot with agri-holding: target. 5 Agri-holdings & food-security funds as buyers: target. "
                 "6 Royalty model, the final stage: target."),
        "st": [("Agricultural trial", ["germination and yield"], [("plan", "designed, no results"), ("check", "public repo")]),
               ("Pilot photo reports", ["not proof of an effect"], [("stated", "preliminary")]),
               ("Grant proposals", ["UA / MD post-conflict soil restoration"], [("plan", "target")]),
               ("Pilot with agri-holding", [], [("plan", "target")]),
               ("Agri-holdings & food-security funds", ["as buyers"], [("plan", "target")]),
               ("Royalty model", [], [("plan", "target")])],
        "leg": [("arrow", TEAL, False, "next step"), ("glyph", "check", "public repo"),
                ("glyph", "stated", "stated, not verified"), ("glyph", "plan", "target / no results yet (dashed)")],
    },
    "ru": {
        "title": "Агро-исследование → гранты и продовольственная безопасность",
        "head": "Агро-исследование → гранты и продбезопасность",
        "sub": "Целевой маршрут: полевое испытание спланировано, результатов пока нет; дальше — только цели (2026-Q2)",
        "tag": "ASRP · ВОРОНКА",
        "desc": ("Целевая воронка из шести шагов в два ряда (2026-Q2). 1 Агроиспытание: "
                 "открытый репозиторий исследования; испытание спланировано, результатов пока нет. "
                 "2 Пилотные фотоотчёты: предварительные, эффекта не доказывают. "
                 "3 Грантовые заявки (UA / MD, восстановление почв после конфликта): цель. 4 Пилот с "
                 "агрохолдингом: цель. 5 Агрохолдинги и фонды продовольственной безопасности как покупатели: "
                 "цель. 6 Роялти-модель — финальная стадия: цель."),
        "st": [("Агроиспытание", ["всхожесть и урожайность"],
                [("plan", "спланировано, без результатов"), ("check", "репо открыт")]),
               ("Пилотные фотоотчёты", ["эффекта не доказывают"], [("stated", "предварительные")]),
               ("Грантовые заявки", ["UA / MD: восстановление почв после конфликта"], [("plan", "цель")]),
               ("Пилот с агрохолдингом", [], [("plan", "цель")]),
               ("Агрохолдинги · фонды продбезопасности", ["как покупатели"], [("plan", "цель")]),
               ("Роялти-модель", [], [("plan", "цель")])],
        "leg": [("arrow", TEAL, False, "следующий шаг"), ("glyph", "check", "открытый репозиторий"),
                ("glyph", "stated", "заявлено, не проверено"), ("glyph", "plan", "цель / результатов нет (пунктир)")],
    },
}


def agri(lang):
    c = AGRI[lang]
    H = 484
    cv = Canvas(W, H, c["title"], c["desc"], c["head"], c["sub"], c["tag"])
    chain(cv, [(str(i + 1), t, l, s) for i, (t, l, s) in enumerate(c["st"])], 3, 112, 124, 60, 62)
    core.legend_row(cv, M, H - 26, c["leg"], W - 2 * M)
    cv.save(OUT + "14-agri-funnel.%s.svg" % lang)


# --- 15 GFS with funding ----------------------------------------------------------------------
GFS = {
    "en": {
        "title": "GFS — forecasts + funding inflows",
        "sub": "Forecasts are not deployed and the buyers are targets; funding pays for development (2026-Q2)",
        "tag": "ASRP · FUNNEL",
        "desc": ("Main chain (2026-Q2): Arcanum12th_BOT (dream ingest; live, stated) feeds the geo-tagged biosensor "
                 "dataset (stated, not verified), which feeds the GFS model (in development, code private). The "
                 "model is to produce forecasts (not deployed) for two target buyer groups: government buyers and "
                 "private buyers. Below, the funding that pays for development flows into the model: patrons "
                 "(asrp.tech/ru/patrons, about $165k cumulative, owner-reported, not verified; active, stated), "
                 "investors, non-equity (asrp.tech/ru/investors; information only), grants and foundations (research grants; "
                 "in pipeline, not awarded), occasional donations (asrp.tech/ru/donate/asrp; link live)."),
        "chain": [("1", "Arcanum12th_BOT", ["dream ingest"], [("live", "live (stated)")]),
                  ("2", "Geo-tagged biosensor dataset", [], [("stated", "stated")]),
                  ("3", "GFS model", ["code private"], [("dev", "in development")]),
                  ("4", "Forecasts", [], [("plan", "not deployed")])],
        "buy": [("5a", "Government buyers", [], [("plan", "target")]),
                ("5b", "Private buyers", [], [("plan", "target")])],
        "panel": "FUNDING THAT PAYS FOR DEVELOPMENT",
        "fund": [("Patrons", ["asrp.tech/ru/patrons", "≈$165k, owner-reported, not verified"],
                  [("live", "active (stated)")]),
                 ("Investors (non-equity)", ["asrp.tech/ru/investors"], [("dev", "information only")]),
                 ("Grants & foundations", ["research grants"], [("dev", "in pipeline, not awarded")]),
                 ("Occasional donations", ["asrp.tech/ru/donate/asrp"], [("live", "link live")])],
        "funds": "funds development",
        "leg": [("arrow", TEAL, False, "data / product"), ("arrow", MUTED, False, "money"),
                ("glyph", "live", "live (stated)"), ("glyph", "dev", "in development / open"),
                ("glyph", "stated", "stated, not verified"), ("glyph", "plan", "target (dashed)")],
    },
    "ru": {
        "title": "GFS — прогнозы и приток финансирования",
        "sub": "Прогнозы не запущены, покупатели — цели; финансирование оплачивает разработку (2026-Q2)",
        "tag": "ASRP · ВОРОНКА",
        "desc": ("Основная цепочка (2026-Q2): Arcanum12th_BOT (ингест снов; работает, заявлено) поставляет "
                 "геодатасет биодатчиков (заявлено, не проверено), который питает модель GFS (в разработке, код "
                 "закрыт). Модель должна выдавать прогнозы (не запущены) для двух целевых групп покупателей: "
                 "госзаказчиков и частных покупателей. Ниже — финансирование, которое оплачивает разработку и "
                 "поступает в модель: меценаты (asrp.tech/ru/patrons, накоплено около $165k, со слов владельца, "
                 "не проверено; активно, заявлено), инвесторы без долей (asrp.tech/ru/investors; только информация), гранты "
                 "и фонды (научные гранты; в работе, не получены), разовые донаты (asrp.tech/ru/donate/asrp; "
                 "ссылка работает)."),
        "chain": [("1", "Arcanum12th_BOT", ["ингест снов"], [("live", "работает")]),
                  ("2", "Геодатасет биодатчиков", [], [("stated", "заявлено")]),
                  ("3", "Модель GFS", ["код закрыт"], [("dev", "в разработке")]),
                  ("4", "Прогнозы", [], [("plan", "не запущены")])],
        "buy": [("5a", "Госзаказчики", [], [("plan", "цель")]),
                ("5b", "Частные покупатели", [], [("plan", "цель")])],
        "panel": "ФИНАНСИРОВАНИЕ, КОТОРОЕ ОПЛАЧИВАЕТ РАЗРАБОТКУ",
        "fund": [("Меценаты", ["asrp.tech/ru/patrons", "≈$165k, со слов владельца, не проверено"],
                  [("live", "активно (заявлено)")]),
                 ("Инвесторы (без долей)", ["asrp.tech/ru/investors"], [("dev", "только информация")]),
                 ("Гранты и фонды", ["научные гранты"], [("dev", "в работе, не получены")]),
                 ("Разовые донаты", ["asrp.tech/ru/donate/asrp"], [("live", "ссылка работает")])],
        "funds": "оплачивает разработку",
        "leg": [("arrow", TEAL, False, "данные / продукт"), ("arrow", MUTED, False, "деньги"),
                ("glyph", "live", "работает (заявлено)"), ("glyph", "dev", "в разработке / открыто"),
                ("glyph", "stated", "заявлено, не проверено"), ("glyph", "plan", "цель (пунктир)")],
    },
}


def gfs_panel(cv, x, y, w, c, cols):
    """Funding panel: label + cards in `cols` columns. Returns (panel_rect, card_rects)."""
    gap, pad = 16, 16
    cw = (w - 2 * pad - (cols - 1) * gap) / cols
    specs = [dict(title=t, lines=l, status=s) for t, l, s in c["fund"]]
    rows = [specs[i:i + cols] for i in range(0, len(specs), cols)]
    hs = [max(core.sbox(Canvas(10, 10, "t", "d"), 0, 0, cw, title_size=15, center=True, **s)[3] for s in r) for r in rows]
    lab = wrap(c["panel"], FS_SMALL, w - 2 * pad - 1.2 * len(c["panel"]), True)
    top = 48 + 20 * (len(lab) - 1)
    ph = top + sum(hs) + gap * (len(rows) - 1) + pad
    cv.panel(x, y, w, ph, None, MUTED)
    for i, ln in enumerate(lab):
        cv.add(text(x + pad, y + 30 + 20 * i, ln, FS_SMALL, MUTED, "start", 700, 1.2, w - 2 * pad))
    cards, cy = [], y + top
    for r, rh in zip(rows, hs):
        for k, s in enumerate(r):
            cards.append(core.sbox(cv, round(x + pad + k * (cw + gap), 1), cy, round(cw, 1), h=rh, title_size=15,
                                   center=True, **s))
        cy += rh + gap
    return (x, y, w, ph), cards


def gfs(lang):
    c = GFS[lang]

    def draw(cv):
        y0, ch, gap = 112, 158, 34
        ws = [196, 210, 196, 176]
        boxes, x = [], M
        for (n, t, l, s), w in zip(c["chain"], ws):
            boxes.append(stage(cv, x, y0, w, ch, n, t, l, s))
            x += w + gap
        for a, b in zip(boxes, boxes[1:]):
            cv.arrow([right(a), left(b)])
        fc = boxes[-1]
        bx = x
        bw = W - M - bx
        bh = (ch - 14) / 2
        bus = fc[0] + fc[2] + gap / 2
        for k, (n, t, l, s) in enumerate(c["buy"]):
            by = y0 + k * (bh + 14)
            stage(cv, bx, by, bw, bh, n, t, l, s, final=True)
            cv.arrow([right(fc), (bus, y0 + ch / 2), (bus, by + bh / 2), (bx - 4, by + bh / 2)])
        model = boxes[2]
        pr, _ = gfs_panel(cv, M, y0 + ch + 76, W - 2 * M, c, 4)
        mx = model[0] + model[2] / 2
        cv.arrow([(mx, pr[1] - 3), (mx, model[1] + model[3] + 4)], color=MUTED)
        cv.label(mx + 12, pr[1] - 30, c["funds"], FS_SMALL, MUTED, "start", 600, 300)
        return core.legend_row(cv, M, pr[1] + pr[3] + 36, c["leg"], W - 2 * M)

    end = draw(Canvas(W, 2000, c["title"], c["desc"]))
    cv = Canvas(W, int(end + 22), c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    draw(cv)
    cv.save(OUT + "15-gfs-with-funding.%s.svg" % lang)


# --- 16 engagement ----------------------------------------------------------------------------
ENG = {
    "en": {
        "title": "ASRP engagement strategy — open research → LinkedIn → negotiation",
        "head": "ASRP engagement strategy", "sub": "Open research → LinkedIn → negotiation",
        "tag": "ASRP · FUNNEL",
        "desc": ("Eight-step funnel in two rows; status per step. 1 Reverse engineering (research direction; "
                 "stated, not validated). 2 Open scientific repo (GitHub + ResearchGate; public). 3 Preprint publication (preprint "
                 "/ journal; public on ResearchGate). 4 LinkedIn content wave (timed to topic interest; in use, "
                 "stated). 5 Comment / direct outreach (on target's post; in use, stated). 6 Feedback / inbound "
                 "(visible signal; pending). 7 Bilateral messaging (one case, stated). 8 Negotiation / contract, "
                 "the final stage; not reached, no contract signed. Two logged cases sit at their current stage, shown as dashed "
                 "links; both are contacts, not partnerships. Case NSWC IHD, April 2026, LinkedIn comment, "
                 "feedback pending, at step 6. Case Cortical Labs, 2025-2026, Blood Plasma study, talks, no "
                 "agreement, at step 7."),
        "st": [("Reverse engineering", ["(research direction)"]), ("Open scientific repo", ["(GitHub + ResearchGate)"]),
               ("Preprint publication", ["(preprint / journal)"]),
               ("LinkedIn content wave", ["(timed to topic interest)"]),
               ("Comment / direct outreach", ["(on target's post)"]), ("Feedback / inbound", ["(visible signal)"]),
               ("Bilateral messaging", []), ("Negotiation / contract", [])],
        "sst": [("stated", "stated"), ("check", "public"), ("check", "on ResearchGate"), ("live", "in use (stated)"),
                ("live", "in use (stated)"), ("plan", "pending"), ("stated", "one case, stated"),
                ("plan", "not reached")],
        "cur": "current stage",
        "case6": ("CASE · NSWC IHD", ["Apr 2026 · LinkedIn comment", "contact, not a partnership"],
                  [("plan", "feedback pending")]),
        "case7": ("CASE · Cortical Labs", ["2025–2026 · Blood Plasma study", "contact, not a partnership"],
                  [("plan", "talks, no agreement")]),
        "leg": "logged case at its current stage",
        "sleg": [("glyph", "check", "public"), ("glyph", "live", "in use (stated)"),
                 ("glyph", "stated", "stated, not verified"), ("glyph", "plan", "pending / not reached (dashed)")],
    },
    "ru": {
        "title": "Стратегия аутрича ASRP — открытое исследование → LinkedIn → переговоры",
        "head": "Стратегия аутрича ASRP", "sub": "Открытое исследование → LinkedIn → переговоры",
        "tag": "ASRP · ВОРОНКА",
        "desc": ("Воронка из восьми шагов в два ряда; статус у каждого шага. 1 Реверс-инжиниринг (направление "
                 "исследований; заявлено, не подтверждено). 2 Открытый научный репозиторий (GitHub + ResearchGate; открыт). "
                 "3 Научная публикация (препринт / журнал; открыта на ResearchGate). 4 Волна контента в LinkedIn "
                 "(на пике интереса к теме; используется, заявлено). 5 Комментарий / прямой аутрич (под постом "
                 "цели; используется, заявлено). 6 Отклик / входящее (видимый сигнал; ожидается). "
                 "7 Двусторонняя переписка (один кейс, заявлено). 8 Переговоры / контракт — финальная стадия; не "
                 "достигнута, контракт не подписан. Два зафиксированных кейса показаны на "
                 "текущей стадии пунктирными связями; оба — контакты, не партнёрства. Кейс NSWC IHD, апрель 2026, "
                 "комментарий в LinkedIn, отклик ожидается, на шаге 6. Кейс Cortical Labs, 2025–2026, "
                 "исследование плазмы крови, переговоры, соглашения нет, на шаге 7."),
        "st": [("Реверс-инжиниринг", ["(направление исследований)"]),
               ("Открытый научный репозиторий", ["(GitHub + ResearchGate)"]),
               ("Научная публикация", ["(препринт / журнал)"]),
               ("Волна контента в LinkedIn", ["(на пике интереса к теме)"]),
               ("Комментарий / прямой аутрич", ["(под постом цели)"]), ("Отклик / входящее", ["(видимый сигнал)"]),
               ("Двусторонняя переписка", []), ("Переговоры / контракт", [])],
        "sst": [("stated", "заявлено"), ("check", "открыт"), ("check", "на ResearchGate"),
                ("live", "используется (заявлено)"), ("live", "используется (заявлено)"), ("plan", "ожидается"),
                ("stated", "один кейс, заявлено"), ("plan", "не достигнуто")],
        "cur": "текущая стадия",
        "case6": ("КЕЙС · NSWC IHD", ["Апр 2026 · комментарий в LinkedIn", "контакт, не партнёрство"],
                  [("plan", "отклик ожидается")]),
        "case7": ("КЕЙС · Cortical Labs", ["2025–2026 · исследование плазмы крови", "контакт, не партнёрство"],
                  [("plan", "переговоры, соглашения нет")]),
        "leg": "зафиксированный кейс на текущей стадии",
        "sleg": [("glyph", "check", "открыто"), ("glyph", "live", "используется (заявлено)"),
                 ("glyph", "stated", "заявлено, не проверено"), ("glyph", "plan", "ожидается / не достигнуто (пунктир)")],
    },
}


def engagement(lang):
    c = ENG[lang]
    sh, ch = 140, 160
    H = 112 + 2 * sh + 54 + 62 + ch + 96
    cv = Canvas(W, H, c["title"], c["desc"], c["head"], c["sub"], c["tag"])
    boxes = chain(cv, [(str(i + 1), t, l, [c["sst"][i]]) for i, (t, l) in enumerate(c["st"])], 4, 112, sh, 42, 54)
    for idx, key in ((5, "case6"), (6, "case7")):
        s = boxes[idx]
        t, l, st = c[key]
        cb = core.sbox(cv, s[0], s[1] + s[3] + 62, s[2], t, l, st, stroke=VIOLET, h=ch, title_size=15, center=True)
        x = s[0] + s[2] / 2
        cv.arrow([(x, s[1] + s[3] + 3), (x, cb[1] - 4)], color=VIOLET, dashed=True)
        cv.label(x + 12, s[1] + s[3] + 36, c["cur"], FS_SMALL, INK, "start", 600, 200)
    core.legend_row(cv, M, H - 50, [("arrow", TEAL, False, LEG_STEP[lang][0]),
                                    ("arrow", VIOLET, True, c["leg"])] + c["sleg"], W - 2 * M)
    cv.save(OUT + "16-engagement-funnel.%s.svg" % lang)


def build():
    for lang in ("en", "ru"):
        uap(lang)
        plasma(lang)
        agri(lang)
        gfs(lang)
        engagement(lang)
