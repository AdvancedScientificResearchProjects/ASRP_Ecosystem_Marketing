"""Product and media diagrams, redrawn from assets/diagrams/08, 09, 10, 11 and 17 (PNG, mixed languages).

Every label is transcribed from the source PNG; nothing is added except the legend entries that
explain dashed arrows. English and Russian versions are separate files.
Run through tools/build_diagrams.py.
"""
from svgkit import (Canvas, wrap, text, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, MUTED, INK, LINE, FS_SMALL,
                    FS_KICKER)
import diagrams_core as core

OUT = "docs/assets/diagrams/"


def right(b):
    return (b[0] + b[2] + 3, b[1] + b[3] / 2)


def left(b):
    return (b[0] - 4, b[1] + b[3] / 2)


def top(b, dx=0):
    return (b[0] + b[2] / 2 + dx, b[1] - 4)


def bottom(b, dx=0):
    return (b[0] + b[2] / 2 + dx, b[1] + b[3] + 3)


def mh(w, spec):
    """Natural height of a box spec at width w (measured on a scratch canvas)."""
    s = dict(spec)
    s.pop("w", None)
    return Canvas(10, 10, "t", "d").box(0, 0, w, **s)[3]


def pan(cv, x, y, w, title, color, rows, gap=12, pad=12):
    """Titled panel holding rows of boxes. Each box spec is a dict (box kwargs, optional 'w' weight).
    Row height is the tallest box of the row. Returns (panel_rect, [[box_rect, ...], ...])."""
    inner = w - 2 * pad
    tl = wrap(title, FS_KICKER, w - 40, True)
    off = 26 + (len(tl) - 1) * 18 + 14
    plan = []
    for row in rows:
        tot = sum(s.get("w", 1) for s in row)
        avail = inner - gap * (len(row) - 1)
        ws = [avail * s.get("w", 1) / tot for s in row]
        plan.append((ws, max(mh(wi, s) for wi, s in zip(ws, row))))
    h = off + sum(r[1] for r in plan) + gap * (len(rows) - 1) + pad + 2
    cv.panel(x, y, w, h, None, color)
    for i, ln in enumerate(tl):
        cv.label(x + 16, y + 26 + i * 18, ln, FS_KICKER, color, "start", 800, w - 32)
    out, cy = [], y + off
    for row, (ws, rh) in zip(rows, plan):
        cx, rects = x + pad, []
        for wi, s in zip(ws, row):
            s = dict(s)
            s.pop("w", None)
            rects.append(cv.box(round(cx, 1), round(cy, 1), round(wi, 1), h=rh, **s))
            cx += wi + gap
        out.append(rects)
        cy += rh + gap
    return (x, y, w, h), out


# --- 08 cognitive stack -----------------------------------------------------------------------
STACK = {
    "en": {
        "title": "Cognitive Enhancement Stack",
        "sub": "The outcomes are targets, not measured: the DAAT crystal study is private and has no results yet",
        "tag": "ASRP · PRODUCTS",
        "desc": ("The user feeds four inputs, each leading to the ASRP.drift AI (interpretation + feedback; in "
                 "development, patent application, not granted): DAAT Crystal (focusing element, worn on chest; "
                 "in development), Inspira-X (neuro-breath interface; in development), Neurointerface (EEG + GSR; "
                 "stated, not verified) and Cognitive commands (mental commands, attention, focus; a concept). "
                 "Dashed arrows lead to three target outcomes, not measured: Working memory up, Mental noise "
                 "down, Attention control up. The DAAT crystal study is private and has no results yet."),
        "user": ("User", []),
        "inp": [("DAAT Crystal", ["focusing element, worn on chest"], ("dev", "in development")),
                ("Inspira-X", ["neuro-breath interface"], ("dev", "in development")),
                ("Neurointerface", ["EEG + GSR"], ("stated", "stated, not verified")),
                ("Cognitive commands", ["mental commands · attention · focus"], ("plan", "concept"))],
        "ai": ("ASRP.drift AI", ["interpretation + feedback", "patent application, not granted"],
               ("dev", "in development")),
        "out": [("Working memory ↑", [], ("plan", "target, not measured")),
                ("Mental noise ↓", [], ("plan", "target, not measured")),
                ("Attention control ↑", [], ("plan", "target, not measured"))],
        "leg": [("arrow", TEAL, False, "input"), ("arrow", MUTED, True, "intended effect"),
                ("glyph", "dev", "in development"), ("glyph", "stated", "stated, not verified"),
                ("glyph", "plan", "concept / target (dashed)")],
    },
    "ru": {
        "title": "Стек когнитивного усиления",
        "sub": "Результаты — цели, не замеры: исследование кристалла DAAT закрыто, результатов пока нет",
        "tag": "ASRP · ПРОДУКТЫ",
        "desc": ("Пользователь использует четыре входа, каждый ведёт к ASRP.drift AI (интерпретация и обратная "
                 "связь; в разработке, патентная заявка, патент не выдан): DAAT Crystal (фокусирующий элемент, "
                 "носится на груди; в разработке), Inspira-X (интерфейс управляемого дыхания; в разработке), "
                 "Neurointerface (ЭЭГ + КГР; заявлено, не проверено) и когнитивные команды (ментальные команды, "
                 "внимание, фокус; концепция). Пунктирные стрелки ведут к трём целевым результатам, не "
                 "измеренным: рабочая память растёт, ментальный шум снижается, контроль внимания растёт. "
                 "Исследование кристалла DAAT закрыто, результатов пока нет."),
        "user": ("Пользователь", []),
        "inp": [("DAAT Crystal", ["фокусирующий элемент, носится на груди"], ("dev", "в разработке")),
                ("Inspira-X", ["интерфейс управляемого дыхания"], ("dev", "в разработке")),
                ("Neurointerface", ["ЭЭГ + КГР"], ("stated", "заявлено, не проверено")),
                ("Когнитивные команды", ["ментальные команды · внимание · фокус"], ("plan", "концепция"))],
        "ai": ("ASRP.drift AI", ["разбор и обратная связь", "патентная заявка, патент не выдан"],
               ("dev", "в разработке")),
        "out": [("Рабочая память ↑", [], ("plan", "цель, не измерено")),
                ("Ментальный шум ↓", [], ("plan", "цель, не измерено")),
                ("Контроль внимания ↑", [], ("plan", "цель, не измерено"))],
        "leg": [("arrow", TEAL, False, "вход"), ("arrow", MUTED, True, "задуманный эффект"),
                ("glyph", "dev", "в разработке"), ("glyph", "stated", "заявлено, не проверено"),
                ("glyph", "plan", "концепция / цель (пунктир)")],
    },
}


def stack(lang):
    c = STACK[lang]
    W = 1200

    def draw(cv):
        y0, gap = 104, 14
        iw = 320
        specs = [dict(title=t, lines=ln, status=[s]) for t, ln, s in c["inp"]]
        bh = max(core.sbox(Canvas(10, 10, "t", "d"), 0, 0, iw, title_size=16, **s)[3] for s in specs)
        ys = [y0 + i * (bh + gap) for i in range(4)]
        mid = ys[0] + (ys[3] + bh - ys[0]) / 2
        user = cv.box(24, mid - 40, 160, c["user"][0], c["user"][1], stroke=INK, h=80, center=True, title_size=16,
                      pad=10)
        ins = [core.sbox(cv, 236, y, iw, h=bh, title_size=16, **s) for s, y in zip(specs, ys)]
        t, ln, s = c["ai"]
        ai = core.sbox(cv, 618, mid - 72, 278, t, ln, [s], h=144, title_size=17, center=True, pad=10)
        oh = 76
        oy = [mid - oh * 1.5 - 16, mid - oh / 2, mid + oh / 2 + 16]
        outs = [core.sbox(cv, 936, y, 240, t, ln, [s], h=oh, title_size=16, center=True)
                for (t, ln, s), y in zip(c["out"], oy)]
        for b in ins:
            cv.arrow([right(user), (205, right(user)[1]), (205, b[1] + b[3] / 2), left(b)])
            cv.arrow([right(b), (592, b[1] + b[3] / 2), (592, ai[1] + ai[3] / 2), left(ai)])
        for b in outs:
            cv.arrow([right(ai), (910, right(ai)[1]), (910, b[1] + b[3] / 2), left(b)], color=MUTED, dashed=True,
                     animate=False)
        return core.legend_row(cv, 24, ys[3] + bh + 44, c["leg"], W - 48)

    end = draw(Canvas(W, 2000, c["title"], c["desc"]))
    cv = Canvas(W, int(end + 22), c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    draw(cv)
    cv.save(OUT + "08-cognitive-stack.%s.svg" % lang)


# --- 09 DAAT measurement loop -----------------------------------------------------------------
LOOP = {
    "en": {
        "title": "DAAT Crystal measurement loop",
        "tag": "ASRP · PRODUCTS",
        "desc": ("DAAT Crystal (grown in hyperbolic field; in development) is worn by user. The user is measured "
                 "by four sensors: EEG (gamma / alpha ratio), HRV (heart-brain coherence) and GSR (SNS / PNS "
                 "balance), stated, not verified, and Inspira-X (respiratory biosensor; in development). All four "
                 "go into the ASRP.drift AI (interpretation; in development), which is meant to produce Metrics: "
                 "plus working memory, minus mental noise, plus cognitive load (target, not measured). Metrics "
                 "lead to Premium B2C + B2B (individuals, executives; target market). Full study results are "
                 "pending."),
        "dc": ("DAAT Crystal", ["grown in hyperbolic field"], [("dev", "in development")]),
        "worn": ("Worn by user", []),
        "sens": [("EEG", ["gamma / alpha ratio"], "stated", "stated, not verified"),
                 ("HRV", ["heart-brain coherence"], "stated", "stated, not verified"),
                 ("GSR", ["SNS / PNS balance"], "stated", "stated, not verified"),
                 ("Inspira-X", ["respiratory biosensor"], "dev", "in development")],
        "ai": ("ASRP.drift AI", ["data readout"], [("dev", "in development")]),
        "met": ("Metrics", ["+ working memory", "− mental noise", "+ cognitive load"]),
        "prem": ("Premium B2C + B2B", ["individuals · executives"]),
        "met_st": ("plan", "target, not measured"), "prem_st": ("plan", "target market"),
        "leg": [("arrow", TEAL, False, "data path"), ("glyph", "dev", "in development"),
                ("glyph", "stated", "stated, not verified"), ("glyph", "plan", "target (dashed card)")],
    },
    "ru": {
        "title": "Измерительная петля DAAT",
        "tag": "ASRP · ПРОДУКТЫ",
        "desc": ("Кристалл DAAT (выращен в гиперболическом поле; в разработке) носится пользователем. "
                 "Пользователя измеряют четыре датчика: ЭЭГ (гамма / альфа), HRV (когерентность сердце-мозг) и "
                 "КГР (баланс СНС / ПНС) — заявлено, не проверено, — и Inspira-X (респираторный биосенсор; в "
                 "разработке). Все четыре идут в ASRP.drift AI (интерпретация; в разработке), который должен "
                 "выдавать метрики: плюс рабочая память, минус ментальный шум, плюс когнитивная нагрузка (цель, "
                 "не измерено). Метрики ведут к премиум B2C + B2B (физлица, топ-менеджмент; целевой рынок). "
                 "Полные итоги исследования ожидаются."),
        "dc": ("DAAT Crystal", ["выращен в гиперболическом поле"], [("dev", "в разработке")]),
        "worn": ("Носится пользователем", []),
        "sens": [("ЭЭГ", ["гамма / альфа"], "stated", "заявлено, не проверено"),
                 ("HRV", ["когерентность сердце-мозг"], "stated", "заявлено, не проверено"),
                 ("КГР", ["баланс СНС / ПНС"], "stated", "заявлено, не проверено"),
                 ("Inspira-X", ["респираторный биосенсор"], "dev", "в разработке")],
        "ai": ("ASRP.drift AI", ["разбор данных"], [("dev", "в разработке")]),
        "met": ("Метрики", ["+ рабочая память", "− ментальный шум", "+ когнитивная нагрузка"]),
        "prem": ("Премиум B2C + B2B", ["физлица · C-level"]),
        "met_st": ("plan", "цель, не измерено"), "prem_st": ("plan", "целевой рынок"),
        "leg": [("arrow", TEAL, False, "путь данных"), ("glyph", "dev", "в разработке"),
                ("glyph", "stated", "заявлено, не проверено"), ("glyph", "plan", "цель (пунктир)")],
    },
}


def loop(lang):
    c = LOOP[lang]
    W = 1200
    sub = {"en": "Metrics are target outcomes; full study results are pending",
           "ru": "Метрики — целевые результаты; полные итоги исследования ожидаются"}[lang]
    scratch = Canvas(10, 10, "t", "d")
    # columns: crystal | worn | sensors | AI | metrics above premium (the last column stacks, so no card is narrow)
    XD, WD, XW, WW, XS, WS, XA, WA, XM, WM = 24, 184, 228, 172, 430, 214, 682, 178, 900, 276
    sh = max(core.sbox(scratch, 0, 0, WS, t, ln, [(k, s)], title_size=16)[3] for t, ln, k, s in c["sens"])
    sg, y0 = 14, 104
    ys = [y0 + i * (sh + sg) for i in range(4)]
    mid = y0 + (4 * sh + 3 * sg) / 2
    hd = core.sbox(scratch, 0, 0, WD, *c["dc"], center=True, title_size=16)[3]
    ha = core.sbox(scratch, 0, 0, WA, *c["ai"], center=True, title_size=16)[3]
    hm = core.sbox(scratch, 0, 0, WM, c["met"][0], c["met"][1], [c["met_st"]], center=True, title_size=16)[3]
    hp = core.sbox(scratch, 0, 0, WM, c["prem"][0], c["prem"][1], [c["prem_st"]], center=True, title_size=16)[3]
    bottom_y = y0 + 4 * sh + 3 * sg
    H = int(bottom_y + 76)
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], sub, c["tag"])
    dc = core.sbox(cv, XD, mid - hd / 2, WD, *c["dc"], center=True, title_size=16)
    worn = cv.box(XW, mid - 50, WW, c["worn"][0], c["worn"][1], stroke=MUTED, h=100, center=True, title_size=16)
    sens = [core.sbox(cv, XS, y, WS, t, ln, [(k, s)], h=sh, title_size=16) for (t, ln, k, s), y in zip(c["sens"], ys)]
    ai = core.sbox(cv, XA, mid - ha / 2, WA, *c["ai"], center=True, title_size=16)
    gap_mp = 44
    my = mid - (hm + gap_mp + hp) / 2
    met = core.sbox(cv, XM, my, WM, c["met"][0], c["met"][1], [c["met_st"]], center=True, title_size=16)
    prem = core.sbox(cv, XM, my + hm + gap_mp, WM, c["prem"][0], c["prem"][1], [c["prem_st"]], center=True,
                     title_size=16)
    cv.arrow([right(dc), left(worn)])
    for b in sens:
        yb = b[1] + b[3] / 2
        cv.arrow([right(worn), (XS - 16, right(worn)[1]), (XS - 16, yb), left(b)])
        cv.arrow([right(b), (XA - 16, yb), (XA - 16, mid), left(ai)])
    cv.arrow([right(ai), (XM - 18, right(ai)[1]), (XM - 18, met[1] + met[3] / 2), left(met)])
    cv.arrow([bottom(met), top(prem)])
    core.legend_row(cv, 24, H - 26, c["leg"], W - 48)
    cv.save(OUT + "09-daat-loop.%s.svg" % lang)


# --- 10 Banchenko-Market flow -----------------------------------------------------------------
BANCH = {
    "en": {
        "title": "Banchenko-Market flow",
        "sub": "A concept: only the entry (Arcanum12th) runs today; the later steps are concepts or in development (2026-Q2)",
        "tag": "ASRP · GMS",
        "desc": ("A linear eight-step concept flow (2026-Q2); only the entry runs today. 1: User in Arcanum12th "
                 "(bot live, stated). 2: Consciousness content (dreams, art, forecasts; dreams via the bot, "
                 "stated). 3: Objectification (EEG / MEG / fMRI patterns; concept). 4: AI classification (stable "
                 "pattern extraction; concept). 5: Mental Object (a proposed new asset class; concept). "
                 "6: Tokenization (Kapusta.money (QRL), quantum-resistant ledger; concept). 7: ASRP.exchange / "
                 "ASRP Market (marketplace + /stock DB; in development, /stock planned). 8: Intended income (TX "
                 "fees, commissions, premium subs; target). Solid arrow: runs today; dashed arrows: planned."),
        "n": [("User in Arcanum12th", [], [("live", "bot live (stated)")]),
              ("Consciousness content", ["dreams · art · forecasts"], [("stated", "dreams via bot, stated")]),
              ("Objectification", ["EEG / MEG / fMRI patterns"], [("plan", "concept")]),
              ("AI classification", ["stable pattern extraction"], [("plan", "concept")]),
              ("Mental Object", ["a proposed new asset class"], [("plan", "concept")]),
              ("Tokenization", ["Kapusta.money (QRL)", "quantum-resistant ledger"], [("plan", "concept")]),
              ("ASRP.exchange / ASRP Market", ["marketplace + /stock DB"],
               [("dev", "in development"), ("plan", "/stock planned")]),
              ("Intended income", ["TX fees · commissions · premium subs"], [("plan", "target")])],
        "leg": [("arrow", TEAL, False, "runs today"), ("arrow", MUTED, True, "planned step"),
                ("glyph", "live", "live (stated)"), ("glyph", "stated", "stated, not verified"),
                ("glyph", "dev", "in development"), ("glyph", "plan", "concept / target (dashed)")],
    },
    "ru": {
        "title": "Поток Banchenko-Market",
        "sub": "Концепция: сегодня работает только вход (Arcanum12th); дальше — концепции и разработка (2026-Q2)",
        "tag": "ASRP · GMS",
        "desc": ("Линейный концептуальный поток из восьми шагов (2026-Q2); сегодня работает только вход. "
                 "1: пользователь в Arcanum12th (бот работает, заявлено). 2: контент сознания (сны, искусство, "
                 "прогнозы; сны через бота, заявлено). 3: объективизация (нейро-паттерны ЭЭГ / МЭГ / фМРТ; "
                 "концепция). 4: AI-классификация (извлечение устойчивого паттерна; концепция). 5: Ментальный "
                 "объект (предлагаемый новый класс активов; концепция). 6: токенизация (Kapusta.money (QRL), "
                 "квантово-устойчивый ledger; концепция). 7: ASRP.exchange / ASRP Market (биржа + база /stock; в "
                 "разработке, /stock планируется). 8: задуманный доход (комиссии транзакций, комиссии, "
                 "премиум-подписки; цель). Сплошная стрелка — работает сегодня; пунктир — запланировано."),
        "n": [("Пользователь в Arcanum12th", [], [("live", "бот работает")]),
              ("Контент сознания", ["сны · искусство · прогнозы"], [("stated", "сны через бота")]),
              ("Объективизация", ["нейро-паттерны (ЭЭГ / МЭГ / фМРТ)"], [("plan", "концепция")]),
              ("AI-классификация", ["извлечение устойчивого паттерна"], [("plan", "концепция")]),
              ("Ментальный объект", ["предлагаемый новый класс активов"], [("plan", "концепция")]),
              ("Токенизация", ["Kapusta.money (QRL)", "квантово-устойчивый ledger"], [("plan", "концепция")]),
              ("ASRP.exchange / ASRP Market", ["биржа + база /stock"],
               [("dev", "в разработке"), ("plan", "/stock планируется")]),
              ("Задуманный доход", ["комиссии транзакций · комиссии · премиум-подписки"], [("plan", "цель")])],
        "leg": [("arrow", TEAL, False, "работает сегодня"), ("arrow", MUTED, True, "запланированный шаг"),
                ("glyph", "live", "работает (заявлено)"), ("glyph", "stated", "заявлено, не проверено"),
                ("glyph", "dev", "в разработке"), ("glyph", "plan", "концепция / цель (пунктир)")],
    },
}


def banchenko(lang):
    c = BANCH[lang]
    W = 1200

    def draw(cv):
        bw, gap, y0, rowgap = 252, 48, 108, 64
        specs = [dict(title=t, lines=ln, status=s) for t, ln, s in c["n"]]
        bh = max(core.sbox(Canvas(10, 10, "t", "d"), 0, 0, bw, title_size=16, center=True, **s)[3] for s in specs)
        bs = []
        for i, s in enumerate(specs):
            x, y = 24 + (i % 4) * (bw + gap), y0 + (i // 4) * (bh + rowgap)
            bs.append(core.sbox(cv, x, y, bw, h=bh, title_size=16, center=True, **s))
        for i in range(7):
            live = i == 0  # only the entry step runs today
            kw = dict(color=TEAL if live else MUTED, dashed=not live, animate=False)
            if i == 3:
                a, b = bs[3], bs[4]
                yb = a[1] + a[3] + rowgap / 2
                cv.arrow([bottom(a), (a[0] + a[2] / 2, yb), (b[0] + b[2] / 2, yb), top(b)], **kw)
            else:
                cv.arrow([right(bs[i]), left(bs[i + 1])], **kw)
        return core.legend_row(cv, 24, bs[-1][1] + bh + 44, c["leg"], W - 48)

    end = draw(Canvas(W, 2000, c["title"], c["desc"]))
    cv = Canvas(W, int(end + 22), c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    draw(cv)
    cv.save(OUT + "10-banchenko-market.%s.svg" % lang)


# --- 11 cross-promotion -----------------------------------------------------------------------
PROMO = {
    "en": {
        "title": "Cross-Promotion money path",
        "sub": "Every piece of content carries one banner of two kinds; statuses as stated by the project, sums not published",
        "tag": "ASRP · PRODUCTS",
        "desc": ("Content (article, interview, video, course; ASRP.science, ASRP.media, YouTube, Arcanum12th; "
                 "live, stated) carries a banner from the Banner layer, which has two kinds. Internal banner: our "
                 "product (direct sale; Inspira-X, DAAT, courses; ASRPshop planned; some sales, stated), leading "
                 "to Direct purchase and then to the full sale price going to ASRP. External affiliate: partner "
                 "product (% commission; Amazon, protein, equipment; active, stated), leading to Partner purchase "
                 "and then to a % affiliate commission. Sums are not published. Examples from the page: an "
                 "Arcanum12th course on lucid dreaming carries a banner for a DAAT Crystal; an ASRP.media article "
                 "on sleep masks carries an Amazon affiliate link."),
        "content": ("Content", ["article · interview · video · course",
                                "ASRP.science · ASRP.media · YouTube · Arcanum12th"], [("live", "live (stated)")]),
        "layer": "BANNER LAYER: TWO KINDS",
        "int": ("Internal banner", ["our product, direct sale", "Inspira-X · DAAT · courses · ASRPshop (planned)"],
                [("live", "some sales (stated)")]),
        "ext": ("External affiliate", ["partner product, % commission", "Amazon · protein · equipment"],
                [("live", "active (stated)")]),
        "buy": ("Direct purchase", []), "pbuy": ("Partner purchase", []),
        "rev": ("Full sale price to ASRP", ["sums not published"]),
        "fee": ("% affiliate commission", ["sums not published"]),
        "ex": ("EXAMPLES FROM THE PAGE",
               ["Arcanum12th course on lucid dreaming → banner → DAAT Crystal purchase",
                "ASRP.media article on sleep masks → Amazon affiliate link → % commission"]),
        "leg": [("arrow", TEAL, False, "reader's path"), ("glyph", "live", "live / active (stated)")],
    },
    "ru": {
        "title": "Кросс-промо: путь денег",
        "sub": "Каждый материал несёт один баннер одного из двух видов; статусы со слов проекта, суммы не публикуются",
        "tag": "ASRP · ПРОДУКТЫ",
        "desc": ("Контент (статья, интервью, видео, курс; ASRP.science, ASRP.media, YouTube, Arcanum12th; "
                 "работает, заявлено) несёт баннер из слоя баннеров двух видов. Внутренний баннер: собственный "
                 "продукт (прямая продажа; Inspira-X, DAAT, курсы; ASRPshop планируется; есть продажи, заявлено) "
                 "ведёт к прямой покупке, затем вся цена продажи идёт ASRP. Внешний партнёрский баннер: "
                 "партнёрский продукт (% комиссии; Amazon, протеин, оборудование; работает, заявлено) ведёт к "
                 "покупке у партнёра, затем к партнёрской комиссии в %. Суммы не публикуются. Примеры со "
                 "страницы: курс Arcanum12th об осознанных снах несёт баннер кристалла DAAT; статья ASRP.media о "
                 "масках для сна несёт партнёрскую ссылку Amazon."),
        "content": ("Контент", ["статья · интервью · видео · курс",
                                "ASRP.science · ASRP.media · YouTube · Arcanum12th"], [("live", "работает (заявлено)")]),
        "layer": "СЛОЙ БАННЕРОВ: ДВА ВИДА",
        "int": ("Внутренний баннер", ["собственный продукт, прямая продажа",
                                      "Inspira-X · DAAT · курсы · ASRPshop (планируется)"],
                [("live", "есть продажи (заявлено)")]),
        "ext": ("Внешний партнёрский баннер", ["партнёрский продукт, % комиссии",
                                               "Amazon · протеин · оборудование"],
                [("live", "работает (заявлено)")]),
        "buy": ("Прямая покупка", []), "pbuy": ("Покупка у партнёра", []),
        "rev": ("Вся цена — ASRP", ["суммы не публикуются"]),
        "fee": ("Партнёрская комиссия, %", ["суммы не публикуются"]),
        "ex": ("ПРИМЕРЫ СО СТРАНИЦЫ",
               ["курс Arcanum12th об осознанных снах → баннер → покупка кристалла DAAT",
                "статья ASRP.media о масках для сна → партнёрская ссылка Amazon → комиссия %"]),
        "leg": [("arrow", TEAL, False, "путь читателя"), ("glyph", "live", "работает / активно (заявлено)")],
    },
}


def promo(lang):
    c = PROMO[lang]
    W = 1200

    def draw(cv):
        px, pw, py = 346, 352, 104
        bw = pw - 32
        t, ln, s = c["int"]
        h1 = core.sbox(Canvas(10, 10, "t", "d"), 0, 0, bw, t, ln, s, title_size=16)[3]
        t, ln, s = c["ext"]
        h2 = core.sbox(Canvas(10, 10, "t", "d"), 0, 0, bw, t, ln, s, title_size=16)[3]
        bh = max(h1, h2)
        ph = 48 + 2 * bh + 16 + 16
        cv.panel(px, py, pw, ph, None, VIOLET)
        cv.add(text(px + 16, py + 30, c["layer"], FS_SMALL, VIOLET, "start", 700, 1.2, pw - 32))
        ib = core.sbox(cv, px + 16, py + 48, bw, *c["int"], h=bh, title_size=16)
        eb = core.sbox(cv, px + 16, py + 48 + bh + 16, bw, *c["ext"], h=bh, title_size=16)
        t, ln, s = c["content"]
        ch = core.sbox(Canvas(10, 10, "t", "d"), 0, 0, 290, t, ln, s, title_size=16)[3]
        cont = core.sbox(cv, 24, py + ph / 2 - ch / 2, 290, t, ln, s, h=ch, title_size=16)
        yi, ye = ib[1] + ib[3] / 2, eb[1] + eb[3] / 2
        buy = cv.box(738, yi - 40, 190, c["buy"][0], c["buy"][1], stroke=TEAL, h=80, title_size=16, center=True)
        pbuy = cv.box(738, ye - 40, 190, c["pbuy"][0], c["pbuy"][1], stroke=TEAL, h=80, title_size=16, center=True)
        rh = max(mh(210, dict(title=c[k][0], lines=c[k][1], title_size=16, center=True)) for k in ("rev", "fee"))
        rev = cv.box(966, yi - rh / 2, 210, c["rev"][0], c["rev"][1], stroke=TEAL, h=rh, title_size=16, center=True)
        fee = cv.box(966, ye - rh / 2, 210, c["fee"][0], c["fee"][1], stroke=TEAL, h=rh, title_size=16, center=True)
        cy = cont[1] + cont[3] / 2
        cv.arrow([right(cont), (330, cy), (330, yi), left(ib)])
        cv.arrow([right(cont), (330, cy), (330, ye), left(eb)])
        cv.arrow([right(ib), left(buy)])
        cv.arrow([right(eb), left(pbuy)])
        cv.arrow([right(buy), left(rev)])
        cv.arrow([right(pbuy), left(fee)])
        y = py + ph + 28
        t, lines = c["ex"]
        slot = len(cv.o)
        cv.add(text(48, y + 32, t, FS_SMALL, MUTED, "start", 700, 1.2, 600))
        yy = y + 58
        for ln in lines:
            cv.add(text(48, yy, ln, 16, INK, "start", 400, 0, W - 96))
            yy += 24
        frag = cv.o[slot:]
        del cv.o[slot:]
        cv.panel(24, y, W - 48, yy - y - 4, None, LINE)
        cv.o.extend(frag)
        return core.legend_row(cv, 24, yy + 34, c["leg"], W - 48)

    end = draw(Canvas(W, 2000, c["title"], c["desc"]))
    cv = Canvas(W, int(end + 22), c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    draw(cv)
    cv.save(OUT + "11-cross-promo.%s.svg" % lang)


# --- 17 media strategy ------------------------------------------------------------------------
MEDIA = {
    "en": {
        "title": "ASRP media strategy: one asset, many channels",
        "sub": "Target workflow: one source asset becomes about 11 platform posts; reach is not measured",
        "tag": "ASRP · MEDIA",
        "desc": ("Target workflow of the content factory; reach is not measured. 1 One source asset: a research "
                 "event, product release, milestone or shoot. 2 AI production with a Vidrush-class tool: prompt, "
                 "script, footage, voice, edit. 3 A DOHOO-class publisher turns the asset into about 11 platform "
                 "units, automatically. 4 Seven video units (TikTok, YouTube Shorts, Instagram Reels, Facebook "
                 "Reels, LinkedIn video, Threads video, Pinterest video) and four text units (Facebook, Telegram, "
                 "Threads, WordPress). A manual long-form track outside the automation (channels exist, stated) takes the "
                 "same asset: "
                 "YouTube, VK Video, Medium, ASRP.science, X, VK, LinkedIn articles. Both feed discovery: platform "
                 "feeds (TikTok FYP, YouTube recommendations), Pinterest automation, classic SEO (Google, Yandex) "
                 "and the aim of being cited in AI answers (ChatGPT, Perplexity, Gemini, Claude). Discovery leads "
                 "to asrp.tech and project sites, Arcanum12th courses, affiliate banners and B2B / B2G contacts; "
                 "ASRPshop and the ASRP Market /stock subdomain are planned."),
        "boxes": [
            ("1 · One source asset", ["research event · product release · milestone or shoot"]),
            ("2 · AI production", ["Vidrush-class tool", "prompt → script → footage → voice → edit"]),
            ("3 · Publisher: ≈11 units", ["DOHOO-class tool, automated, from one asset"]),
            ("4 · 7 video + 4 text units", ["Video: TikTok · YouTube Shorts · Instagram Reels · Facebook Reels · "
                                            "LinkedIn · Threads · Pinterest", "Text: Facebook · Telegram · Threads · "
                                            "WordPress"]),
        ],
        "manual": ("Manual long-form (outside the automation)", ["YouTube · VK Video · Medium · ASRP.science · X · "
                                                                 "VK · LinkedIn articles"]),
        "dis": ("5 · Discovery", ["platform feeds: TikTok FYP, YouTube recommendations",
                                  "Pinterest automation · classic SEO (Google, Yandex)",
                                  "aim: cited in AI answers (ChatGPT, Perplexity, Gemini, Claude)"]),
        "lead": ("6 · Where it leads", ["asrp.tech + project sites", "Arcanum12th courses", "affiliate banners",
                                        "B2B / B2G contacts"]),
        "planned": "planned: ASRPshop, ASRP\u00a0Market\u00a0/stock",
        "st": {"chain": ("plan", "target workflow"), "manual": ("stated", "channels exist (stated)"),
               "dis": ("plan", "aim, reach not measured")},
        "leg": [("arrow", TEAL, False, "pipeline step"), ("arrow", MUTED, True, "manual track, outside the automation"),
                ("glyph", "stated", "stated, not verified"), ("glyph", "plan", "target / planned (dashed)")],
    },
    "ru": {
        "title": "Медиа-стратегия ASRP: один ассет, много каналов",
        "sub": "Целевой процесс: один исходный ассет даёт около 11 публикаций; охват не измерен",
        "tag": "ASRP · МЕДИА",
        "desc": ("Целевой процесс контент-завода; охват не измерен. 1 Один исходный ассет: исследовательское "
                 "событие, релиз продукта, веха или съёмка. 2 AI-производство инструментом класса Vidrush: промпт, "
                 "сценарий, футаж, голос, монтаж. 3 Паблишер класса DOHOO автоматически превращает ассет примерно "
                 "в 11 платформенных единиц. 4 Семь видеоединиц (TikTok, YouTube Shorts, Instagram Reels, "
                 "Facebook Reels, видео LinkedIn, видео Threads, видео Pinterest) и четыре текстовые (Facebook, "
                 "Telegram, Threads, WordPress). Ручной трек длинных форматов вне автоматизации (каналы есть, "
                 "заявлено) берёт тот же ассет:YouTube, VK Video, Medium, ASRP.science, X, VK, статьи LinkedIn. Оба питают открытие: "
                 "ленты платформ (TikTok FYP, рекомендации YouTube), автоматизация Pinterest, классическое SEO "
                 "(Google, Yandex) и цель — цитирование в ответах ИИ (ChatGPT, Perplexity, Gemini, Claude). "
                 "Открытие ведёт на asrp.tech и сайты проектов, к курсам Arcanum12th, партнёрским баннерам и "
                 "B2B / B2G-контактам; ASRPshop и поддомен ASRP Market /stock планируются."),
        "boxes": [
            ("1 · Один исходный ассет", ["исследовательское событие · релиз продукта · веха или съёмка"]),
            ("2 · AI-производство", ["инструмент класса Vidrush", "промпт → сценарий → футаж → голос → монтаж"]),
            ("3 · Паблишер: ≈11 единиц", ["инструмент класса DOHOO, автоматически, из одного ассета"]),
            ("4 · 7 видео + 4 текста", ["Видео: TikTok · YouTube Shorts · Instagram Reels · Facebook Reels · "
                                        "LinkedIn · Threads · Pinterest", "Текст: Facebook · Telegram · Threads · "
                                        "WordPress"]),
        ],
        "manual": ("Длинные форматы вручную (вне автоматизации)", ["YouTube · VK Video · Medium · ASRP.science · X · "
                                                                   "VK · статьи LinkedIn"]),
        "dis": ("5 · Открытие", ["ленты платформ: TikTok FYP, рекомендации YouTube",
                                 "автоматизация Pinterest · классическое SEO (Google, Yandex)",
                                 "цель: цитирование в ответах ИИ (ChatGPT, Perplexity, Gemini, Claude)"]),
        "lead": ("6 · Куда это ведёт", ["asrp.tech + сайты проектов", "курсы Arcanum12th", "партнёрские баннеры",
                                        "B2B / B2G-контакты"]),
        "planned": "планируется: ASRPshop, ASRP\u00a0Market\u00a0/stock",
        "st": {"chain": ("plan", "целевой процесс"), "manual": ("stated", "каналы есть (заявлено)"),
               "dis": ("plan", "цель, охват не измерен")},
        "leg": [("arrow", TEAL, False, "шаг конвейера"), ("arrow", MUTED, True, "ручной трек вне автоматизации"),
                ("glyph", "stated", "заявлено, не проверено"), ("glyph", "plan", "цель / план (пунктир)")],
    },
}


def media_layout(cv, c, x0, y0, width, cols=4, gap=40, rowgap=56):
    """Two rows: the automated chain 1 → 4, then manual track · discovery · where it leads.
    Returns the bottom y. Shared by the desktop file (cols=4)."""
    bw = (width - (cols - 1) * gap) / cols
    # row A widths follow the text (the 7 + 4 units card is widest), so no card is half empty
    scratch = Canvas(10, 10, "t", "d")
    stc = [c["st"]["chain"]]

    def row_h(wts):
        unit = (width - (cols - 1) * gap) / sum(wts)
        ws = [unit * k for k in wts]
        return max(core.sbox(scratch, 0, 0, w, t, l, stc, title_size=16)[3] for w, (t, l) in zip(ws, c["boxes"])), ws
    hA, ws = min((row_h(wts) for wts in ([1, 1, 1, 1], [0.9, 1, 1, 1.2], [1, 1, 1, 1.2], [0.9, 1, 0.9, 1.3],
                                         [1, 1, 0.9, 1.3], [0.8, 1, 1, 1.4], [1, 0.9, 0.9, 1.3])),
                 key=lambda r: r[0])
    xs = [x0 + sum(ws[:i]) + i * gap for i in range(cols)]
    row = [core.sbox(cv, round(x, 1), y0, round(w, 1), t, l, stc, h=hA, title_size=16, valign="top")
           for x, w, (t, l) in zip(xs, ws, c["boxes"])]
    for a, b in zip(row, row[1:]):
        cv.arrow([right(a), left(b)])
    yB = y0 + hA + rowgap
    man = (c["manual"][0], c["manual"][1], [c["st"]["manual"]])
    dis = (c["dis"][0], c["dis"][1], [c["st"]["dis"]])
    lead = (c["lead"][0], c["lead"][1], [("plan", c["planned"])])
    wd = 2 * bw + gap
    hB = max(core.sbox(scratch, 0, 0, w, *sp, title_size=16)[3] for w, sp in ((bw, man), (wd, dis), (bw, lead)))
    m = core.sbox(cv, round(x0, 1), yB, round(bw, 1), *man, h=hB, title_size=16, valign="top")
    d = core.sbox(cv, round(x0 + bw + gap, 1), yB, round(wd, 1), *dis, h=hB, title_size=16, valign="top")
    # where it leads: mostly live destinations, one planned line, so a solid neutral card
    l = core.sbox(cv, round(x0 + 3 * (bw + gap), 1), yB, round(bw, 1), *lead, h=hB, title_size=16, valign="top",
                  stroke=MUTED, dashed=False)
    # asset -> manual track (dashed), manual -> discovery, fan-out -> discovery, discovery -> leads
    cv.arrow([bottom(row[0]), top(m)], color=MUTED, dashed=True)
    cv.arrow([right(m), left(d)], color=MUTED, dashed=True)
    f = row[3]
    ym = y0 + hA + rowgap / 2
    cv.arrow([bottom(f), (f[0] + f[2] / 2, ym), (d[0] + d[2] * 0.75, ym), (d[0] + d[2] * 0.75, d[1] - 4)])
    cv.arrow([right(d), left(l)])
    return yB + hB


def media(lang):
    c = MEDIA[lang]
    W = 1200
    probe = Canvas(W, 2000, c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    end = media_layout(probe, c, 24, 104, W - 48)
    H = int(end + 64)
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    media_layout(cv, c, 24, 104, W - 48)
    core.legend_row(cv, 24, H - 24, c["leg"], W - 48)
    cv.save(OUT + "17-media-strategy.%s.svg" % lang)


def build():
    for lang in ("en", "ru"):
        stack(lang)
        loop(lang)
        banchenko(lang)
        promo(lang)
        media(lang)
