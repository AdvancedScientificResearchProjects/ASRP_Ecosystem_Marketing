"""Core ecosystem diagrams, redrawn from assets/diagrams/01, 02 and 18 (PNG, mixed languages).

Every label is transcribed from the source PNG; nothing is added. English and Russian versions
are separate files. Run through tools/build_diagrams.py.
"""
from svgkit import (Canvas, wrap, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, MUTED, INK, FS_SMALL)

OUT = "docs/assets/diagrams/"


def right(b):
    return (b[0] + b[2] + 3, b[1] + b[3] / 2)


def left(b):
    return (b[0] - 4, b[1] + b[3] / 2)


def top(b, dx=0):
    return (b[0] + b[2] / 2 + dx, b[1] - 4)


def bottom(b, dx=0):
    return (b[0] + b[2] / 2 + dx, b[1] + b[3] + 3)


# --- 01 taxonomy ------------------------------------------------------------------------------
TAX = {
    "en": {
        "title": "ASRP ecosystem taxonomy",
        "desc": ("Single Sign-On (asrp.tech, arcanum12th) on top, linked to five clusters. Edu and Audience: "
                 "Arcanum12th (school, bot), YouTube @ASRPtech. Content and Media: ASRP.science (journal), "
                 "ASRP.media (news and ads). R&D and Patents: UAP reverse engineering, ASRP.drift (PlayOne), "
                 "ASRP.dance, Hyperbolic Field Studies (plasma, agri, yeast, crystals), Inspira-X, Biophotonic, "
                 "Body Food System. GMS meta-cluster: GFS, Arcanum12th, ASRP.art, ASRP.exchange / ASRP Market "
                 "(/stock planned), Kapusta.money. Commerce and Lifestyle: ASRP.fashion, DAAT Crystal (product), "
                 "ASRPshop planned B2C storefront."),
        "sub": "Main clusters under one account",
        "tag": "ASRP · ECOSYSTEM",
        "sso": ("Single Sign-On", ["one account · asrp.tech · arcanum12th"]),
        "clusters": [
            ("Edu & Audience", GREEN, ["Arcanum12th (school · bot)", "YouTube @ASRPtech"], []),
            ("Content & Media", BLUE, ["ASRP.science (journal)", "ASRP.media (news + ads)"], []),
            ("R&D & Patents", TEAL, ["UAP reverse engineering", "ASRP.drift (PlayOne) · ASRP.dance",
                                     "Hyperbolic studies: plasma, agri, yeast, crystals",
                                     "Inspira-X · Biophotonic · BFS"], []),
            ("GMS meta-cluster", VIOLET, ["GFS · Arcanum12th · ASRP.art", "ASRP.exchange / ASRP Market",
                                          "Kapusta.money"], [("○ PLANNED · /stock", AMBER)]),
            ("Commerce & Lifestyle", AMBER, ["ASRP.fashion · DAAT Crystal (product)"],
             [("○ PLANNED · ASRPshop, B2C storefront", AMBER)]),
        ],
    },
    "ru": {
        "title": "Таксономия экосистемы ASRP",
        "desc": ("Сверху единая авторизация (asrp.tech, arcanum12th), связанная с пятью кластерами. Образование "
                 "и аудитория: Arcanum12th (школа, бот), YouTube @ASRPtech. Контент и медиа: ASRP.science "
                 "(журнал), ASRP.media (СМИ и реклама). R&D и патенты: реверс-инжиниринг UAP, ASRP.drift "
                 "(PlayOne), ASRP.dance, исследования гиперболического поля (плазма, агро, дрожжи, кристаллы), "
                 "Inspira-X, Biophotonic, BFS. Мета-кластер GMS: GFS, Arcanum12th, ASRP.art, "
                 "ASRP.exchange / ASRP Market (/stock планируется), Kapusta.money. Коммерция и Lifestyle: "
                 "ASRP.fashion, DAAT Crystal (продукт), ASRPshop — планируемая B2C-витрина."),
        "sub": "Основные кластеры под одним аккаунтом",
        "tag": "ASRP · ЭКОСИСТЕМА",
        "sso": ("Единая авторизация", ["один аккаунт · asrp.tech · arcanum12th"]),
        "clusters": [
            ("Образование и аудитория", GREEN, ["Arcanum12th (школа · бот)", "YouTube @ASRPtech"], []),
            ("Контент и медиа", BLUE, ["ASRP.science (журнал)", "ASRP.media (СМИ + реклама)"], []),
            ("R&D и патенты", TEAL, ["Реверс-инжиниринг UAP", "ASRP.drift (PlayOne) · ASRP.dance",
                                     "Исследования гиперболического поля (плазма, агро, дрожжи, кристаллы)",
                                     "Inspira-X · Biophotonic · BFS"], []),
            ("Мета-кластер GMS", VIOLET, ["GFS · Arcanum12th · ASRP.art", "ASRP.exchange / ASRP Market",
                                          "Kapusta.money"], [("○ ПЛАНИРУЕТСЯ · /stock", AMBER)]),
            ("Коммерция и Lifestyle", AMBER, ["ASRP.fashion · DAAT Crystal (продукт)"],
             [("○ ПЛАНИРУЕТСЯ · ASRPshop, B2C-витрина", AMBER)]),
        ],
    },
}


def taxonomy(lang):
    c = TAX[lang]
    W, H = 1200, 562
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    sso = cv.box(430, 96, 340, c["sso"][0], c["sso"][1], stroke=TEAL, center=True, title_size=17)
    gap, x0, y0, bh = 14, 24, 244, 292
    bw = (W - 2 * x0 - 4 * gap) / 5
    for i, (name, col, lines, status) in enumerate(c["clusters"]):
        x = x0 + i * (bw + gap)
        b = cv.box(round(x, 1), y0, round(bw, 1), name, lines, status, stroke=col, h=bh, title_size=16, valign="top")
        sx = sso[0] + sso[2] * (i + 1) / 6
        cv.arrow([(sx, sso[1] + sso[3] + 3), (sx, 196), (x + bw / 2, 196), (x + bw / 2, y0 - 4)], color=col)
    cv.save(OUT + "01-taxonomy.%s.svg" % lang)


# --- 02 money flow ----------------------------------------------------------------------------
MONEY = {
    "en": {
        "title": "Money flow: who pays for what",
        "desc": ("Left: clusters that generate value. Right: who pays. R&D and Patents is paid by B2B "
                 "(licensing, R&D contracts) and B2G / Defense (DoD, VA, government forecasts). GMS meta-cluster "
                 "is paid by B2G / Defense and by transaction fees (Kapusta.money). Content and Media is paid by "
                 "Ads and Affiliate (CPM, CPC, Amazon). Edu and Audience and Commerce and Lifestyle are paid by "
                 "B2C (courses, subscriptions, products). One dashed data flow: Arcanum12th_BOT (dream data) "
                 "feeds biosensor data into GMS. Status: B2B and B2G are targets, transaction fees a concept, ads and "
                 "affiliate active (stated), B2C has some sales (stated)."),
        "sub": "Clusters on the left, intended revenue sources on the right; status per source",
        "tag": "ASRP · MONEY FLOW",
        "cols": ["WHAT CREATES VALUE", "WHO PAYS"],
        "src": [("Arcanum12th_BOT", ["dream data"]), ("Content & Media", []), ("Edu & Audience", []),
                ("Commerce & Lifestyle", [])],
        "mid": [("R&D & Patents", []), ("GMS", ["meta-cluster"])],
        "pay": [("B2B", ["licensing · R&D contracts"]), ("B2G / Defense", ["DoD · VA · gov forecasts"]),
                ("TX fees", ["transaction fees (Kapusta.money)"]), ("Ads & Affiliate", ["CPM · CPC · Amazon"]),
                ("B2C", ["courses · subs · products"])],
        "feed": "biosensor feed",
        "pay_st": [("○ target", AMBER), ("○ target", AMBER), ("○ concept", AMBER), ("● active (stated)", GOLD),
                   ("● some sales (stated)", GOLD)],
        "legend": [("solid", TEAL, "intended payment flow"), ("dashed", VIOLET, "data feed, not a payment")],
    },
    "ru": {
        "title": "Поток денег: кто за что платит",
        "desc": ("Слева кластеры, создающие ценность, справа — кто платит. За R&D и патенты платят B2B "
                 "(лицензии, R&D-контракты) и B2G / оборонка (DoD, VA, госпрогнозы). За мета-кластер GMS платят "
                 "B2G / оборонка и комиссии транзакций (Kapusta.money). За контент и медиа — реклама и "
                 "партнёрка (CPM, CPC, Amazon). За образование и аудиторию и за коммерцию и Lifestyle — B2C "
                 "(курсы, подписки, товары). Один пунктирный поток данных: Arcanum12th_BOT (данные снов) "
                 "передаёт биосенсорные данные в GMS. Статус: B2B и B2G — цели, комиссии транзакций — концепция, "
                 "реклама и партнёрка работают (заявлено), в B2C есть продажи (заявлено)."),
        "sub": "Слева кластеры, справа задуманные источники выручки; статус у каждого",
        "tag": "ASRP · ПОТОК ДЕНЕГ",
        "cols": ["ЧТО СОЗДАЁТ ЦЕННОСТЬ", "КТО ПЛАТИТ"],
        "src": [("Arcanum12th_BOT", ["данные снов"]), ("Контент и медиа", []), ("Образование и аудитория", []),
                ("Коммерция и Lifestyle", [])],
        "mid": [("R&D и патенты", []), ("GMS", ["мета-кластер"])],
        "pay": [("B2B", ["лицензии · R&D-контракты"]), ("B2G / оборонка", ["DoD · VA · госпрогнозы"]),
                ("Комиссии транзакций", ["Kapusta.money"]), ("Реклама и партнёрка", ["CPM · CPC · Amazon"]),
                ("B2C", ["курсы · подписки · товары"])],
        "feed": "биосенсор",
        "pay_st": [("○ цель", AMBER), ("○ цель", AMBER), ("○ концепция", AMBER), ("● работает (заявлено)", GOLD),
                   ("● есть продажи (заявлено)", GOLD)],
        "legend": [("solid", TEAL, "задуманный поток оплаты"), ("dashed", VIOLET, "поток данных, не оплата")],
    },
}


def money(lang):
    c = MONEY[lang]
    W, H = 1200, 688
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    cv.label(40, 108, c["cols"][0], FS_SMALL, MUTED, "start", 800)
    cv.label(W - 40, 108, c["cols"][1], FS_SMALL, TEAL, "end", 800)
    bw, bh = 270, 104
    ys_pay = [124, 234, 344, 454, 564]
    pay = [cv.box(W - 40 - 300, ys_pay[i], 300, t, ln, [c["pay_st"][i]], stroke=TEAL, h=bh, title_size=16)
           for i, (t, ln) in enumerate(c["pay"])]
    rd = cv.box(450, 150, bw, c["mid"][0][0], c["mid"][0][1], stroke=TEAL, h=bh, title_size=16)
    gms = cv.box(450, 262, bw, c["mid"][1][0], c["mid"][1][1], stroke=VIOLET, h=bh, title_size=16)
    bot = cv.box(40, 262, bw, c["src"][0][0], c["src"][0][1], stroke=GREEN, h=bh, title_size=16)
    media = cv.box(40, 380, bw, c["src"][1][0], c["src"][1][1], stroke=TEAL, h=72, title_size=16)
    edu = cv.box(40, 466, bw, c["src"][2][0], c["src"][2][1], stroke=GREEN, h=72, title_size=16)
    com = cv.box(40, 552, bw, c["src"][3][0], c["src"][3][1], stroke=AMBER, h=72, title_size=16)
    for a, b in ((rd, pay[0]), (rd, pay[1]), (gms, pay[1]), (gms, pay[2]), (media, pay[3]), (edu, pay[4]), (com, pay[4])):
        cv.arrow([right(a), left(b)], color=TEAL)
    cv.arrow([right(bot), left(gms)], color=VIOLET, dashed=True, label=c["feed"], label_color=VIOLET)
    cv.legend(40, H - 22, c["legend"])
    cv.save(OUT + "02-money-flow.%s.svg" % lang)


# --- 18 data flow -----------------------------------------------------------------------------
# Statuses: Arcanum12th_BOT live (stated, docs/ECOSYSTEM.md evidence list); GFS proposed and conceptual, not
# deployed (ASRP_Research_Hub); publications: 11 publications and reports (ASRP_Research_Hub); the Kapusta
# mechanism "is described in the GFS patent application" is a project statement (application text not read).
DATA = {
    "en": {
        "title": "ASRP data flow: raw biosignals → analytics → outputs",
        "desc": ("Data design; what runs and what is a concept is marked. Sources: Arcanum12th courses "
                 "(extrasensory and expanded cognitive perception, TORO, bodybuilding; students upload on enrolment "
                 "genetics, EEG, GSR, ANS data and a medical workup; data upload stated, not verified) and "
                 "Arcanum12th_BOT (dream journal, biosensor stream, users worldwide; live, stated). Both feed the "
                 "analytical layer (AI classification and pattern matching, Kapustin Dream Match Search AI Model, "
                 "Banchenko Algorithm Extended; stated, not verified). Outputs: scientific publications (8 on "
                 "ResearchGate; the ASRP Research Hub lists 11 publications and reports), GFS forecasts (geopolitics, markets, "
                 "geophysical events; target buyers B2G, B2B, B2C via ASRP Market; concept, not deployed) and GMS "
                 "tokens (mental objects on QRL, stable EEG / MEG / fMRI patterns; to be traded on ASRP.exchange / "
                 "ASRP Market; concept). Forecast outcomes go to the Kapusta rating (concept): an accurate forecast "
                 "raises a contributor's status and Kapusta, an inaccurate one lowers it; stated to be described "
                 "in the GFS patent application (not granted). The rating feeds back to the sources: it promotes contributors, "
                 "filters forecasts and motivates biosensor use."),
        "head": "ASRP data flow", "sub": "Raw biosignals → analytics → outputs; concepts are marked",
        "tag": "ASRP · DATA FLOW",
        "cols": ["SOURCES", "ANALYSIS", "OUTPUTS", "RATING"],
        "courses": ("Arcanum12th courses", ["perception · TORO · bodybuilding",
                                            "on enrolment: genetics · EEG · GSR · ANS · medical workup"],
                    [("○ data upload: stated", AMBER)]),
        "bot": ("Arcanum12th_BOT", ["dream journal · biosensor stream · users worldwide"], [("● live (stated)", GOLD)]),
        "layer": ("Analytical layer", ["AI classification · pattern matching", "Kapustin Dream Match Search AI Model",
                                       "Banchenko Algorithm Extended"], [("○ stated, not verified", AMBER)]),
        "pubs": ("Scientific publications", ["ResearchGate + journals"],
                 [("● 8 on ResearchGate (Research Hub: 11 publications and reports)", GREEN)]),
        "gfs": ("GFS forecasts", ["geopolitics · markets · geophysical events", "target buyers: B2G, B2B, B2C"],
                [("○ concept, not deployed", AMBER)]),
        "gms": ("GMS tokens", ["mental objects on QRL · stable EEG / MEG / fMRI patterns",
                               "to trade on ASRP.exchange / ASRP Market"], [("○ concept", AMBER)]),
        "kap": ("Kapusta rating", ["accurate forecast → status and Kapusta up", "inaccurate → status down",
                                   "stated: described in the GFS patent application (not granted)"], [("○ concept", AMBER)]),
        "e_out": "forecast outcomes",
        "e_back": "feedback: promotes contributors · filters forecasts · motivates biosensor use",
        "legend": [("solid", TEAL, "data and results"), ("dashed", VIOLET, "rating feedback (concept)")],
    },
    "ru": {
        "title": "Поток данных ASRP: сырые биосигналы → аналитика → результаты",
        "desc": ("Схема данных; отмечено, что работает, а что — концепция. Источники: курсы Arcanum12th "
                 "(экстрасенсорное и расширенное когнитивное восприятие, ТОРО, бодибилдинг; при записи студенты "
                 "загружают генетику, ЭЭГ, КГР, данные ВНС и анализы; загрузка данных заявлена, не проверена) и "
                 "Arcanum12th_BOT (дневник снов, биосенсорный поток, пользователи по всему миру; работает, "
                 "заявлено). Оба питают аналитический слой (AI-классификация и поиск паттернов, Kapustin Dream "
                 "Match Search AI Model, Banchenko Algorithm Extended; заявлено, не проверено). Результаты: "
                 "научные публикации (8 на ResearchGate; в ASRP Research Hub — 11 публикаций и отчётов), прогнозы GFS (геополитика, "
                 "рынки, геофизические события; целевые покупатели B2G, B2B, B2C через ASRP Market; концепция, "
                 "не развёрнута) и GMS-токены (ментальные объекты на QRL, устойчивые паттерны ЭЭГ / МЭГ / фМРТ; "
                 "торговля на ASRP.exchange / ASRP Market; концепция). Итоги прогнозов идут в рейтинг Kapusta "
                 "(концепция): точный прогноз повышает статус контрибьютора и Kapusta, неточный — понижает; "
                 "заявлено, что механизм описан в патентной заявке GFS (патент не выдан). Рейтинг возвращается к источникам: "
                 "продвигает контрибьюторов, фильтрует прогнозы и мотивирует пользоваться биодатчиками."),
        "head": "Поток данных ASRP", "sub": "Сырые биосигналы → аналитика → результаты; концепции отмечены",
        "tag": "ASRP · ПОТОК ДАННЫХ",
        "cols": ["ИСТОЧНИКИ", "АНАЛИЗ", "РЕЗУЛЬТАТЫ", "РЕЙТИНГ"],
        "courses": ("Курсы Arcanum12th", ["восприятие · ТОРО · бодибилдинг",
                                          "при записи: генетика · ЭЭГ · КГР · ВНС · анализы"],
                    [("○ загрузка данных: заявлено", AMBER)]),
        "bot": ("Arcanum12th_BOT", ["дневник снов · биосенсорный поток · пользователи по всему миру"],
                [("● работает (заявлено)", GOLD)]),
        "layer": ("Аналитический слой", ["AI-классификация · поиск паттернов", "Kapustin Dream Match Search AI Model",
                                         "Banchenko Algorithm Extended"], [("○ заявлено, не проверено", AMBER)]),
        "pubs": ("Научные публикации", ["ResearchGate + журналы"],
                 [("● 8 на ResearchGate (Research Hub: 11 публикаций и отчётов)", GREEN)]),
        "gfs": ("Прогнозы GFS", ["геополитика · рынки · геофизические события", "целевые покупатели: B2G, B2B, B2C"],
                [("○ концепция, не развёрнута", AMBER)]),
        "gms": ("GMS-токены", ["ментальные объекты на QRL · устойчивые паттерны ЭЭГ / МЭГ / фМРТ",
                               "торговля на ASRP.exchange / ASRP Market"], [("○ концепция", AMBER)]),
        "kap": ("Рейтинг Kapusta", ["точный прогноз → статус и Kapusta растут", "неточный → статус падает",
                                    "заявлено: описан в патентной заявке GFS (патент не выдан)"], [("○ концепция", AMBER)]),
        "e_out": "итоги прогнозов",
        "e_back": "обратная связь: продвигает контрибьюторов · фильтрует прогнозы · мотивирует биодатчики",
        "legend": [("solid", TEAL, "данные и результаты"), ("dashed", VIOLET, "обратная связь рейтинга (концепция)")],
    },
}


def _bh(w, title, lines, status, ts=16):
    return Canvas(10, 10, "t", "d").box(0, 0, w, title, lines, status, title_size=ts)[3]


def data_flow(lang):
    c = DATA[lang]
    W = 1200
    cols = [(24, 270), (338, 240), (646, 290), (982, 194)]  # (x, w): sources, analysis, outputs, rating
    top = 124
    # heights first, so every column is laid out before drawing
    hs = [_bh(cols[0][1], *c[k]) for k in ("courses", "bot")]
    ho = [_bh(cols[2][1], *c[k]) for k in ("pubs", "gfs", "gms")]
    gap = 20
    out_h = sum(ho) + gap * 2
    src_h = sum(hs) + gap
    body_h = max(out_h, src_h)
    base = top + body_h + 56
    H = base + 76
    cv = Canvas(W, H, c["title"], c["desc"], c["head"], c["sub"], c["tag"])
    for (x, w), lab in zip(cols, c["cols"]):
        cv.label(x, top - 16, lab, FS_SMALL, MUTED, "start", 700, w)
    sy = top + (body_h - src_h) / 2
    courses = cv.box(cols[0][0], sy, cols[0][1], *c["courses"], stroke=GREEN, title_size=16)
    bot = cv.box(cols[0][0], sy + hs[0] + gap, cols[0][1], *c["bot"], stroke=GREEN, title_size=16)
    lh = _bh(cols[1][1], *c["layer"])
    layer = cv.box(cols[1][0], top + (body_h - lh) / 2, cols[1][1], *c["layer"], stroke=TEAL, title_size=16)
    oy = top + (body_h - out_h) / 2
    outs = []
    for k, h in zip(("pubs", "gfs", "gms"), ho):
        outs.append(cv.box(cols[2][0], oy, cols[2][1], *c[k], stroke=VIOLET, title_size=16))
        oy += h + gap
    kh = _bh(cols[3][1], *c["kap"])
    g = outs[1]
    kap = cv.box(cols[3][0], g[1] + g[3] / 2 - kh / 2, cols[3][1], *c["kap"], stroke=VIOLET, title_size=16)
    # sources -> layer: two arrows into a short bus left of the layer
    bus1 = cols[1][0] - 26
    for b in (courses, bot):
        cv.arrow([right(b), (bus1, b[1] + b[3] / 2), (bus1, layer[1] + layer[3] / 2), left(layer)]
                 if abs(b[1] + b[3] / 2 - (layer[1] + layer[3] / 2)) > 1 else [right(b), left(layer)])
    bus2 = cols[2][0] - 28
    for b in outs:
        cv.arrow([right(layer), (bus2, layer[1] + layer[3] / 2), (bus2, b[1] + b[3] / 2), left(b)])
    # GFS -> Kapusta, label above the arrow in the gap
    cv.arrow([right(g), left(kap)], color=VIOLET, dashed=True)
    for i, ln in enumerate(reversed(wrap("→ " + c["e_out"], FS_SMALL, kap[2]))):
        cv.label(kap[0], "%.1f" % (kap[1] - 10 - i * 18), ln, FS_SMALL, VIOLET, "start", 600)
    # one feedback path: Kapusta -> under everything -> back up into the sources
    kx = kap[0] + kap[2] / 2
    sx = cols[0][0] + 60
    cv.arrow([(kx, kap[1] + kap[3] + 3), (kx, base), (sx, base), (sx, bot[1] + bot[3] + 3)], color=VIOLET, dashed=True)
    cv.label(sx + 16, base - 10, c["e_back"], FS_SMALL, VIOLET, "start", 600, kx - sx - 32)
    cv.legend(24, H - 22, c["legend"])
    cv.save(OUT + "18-data-flow.%s.svg" % lang)


def build():
    for lang in ("en", "ru"):
        taxonomy(lang)
        money(lang)
        data_flow(lang)
