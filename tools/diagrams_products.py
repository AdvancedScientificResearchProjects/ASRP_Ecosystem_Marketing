"""Product and media diagrams, redrawn from assets/diagrams/08, 09, 10, 11 and 17 (PNG, mixed languages).

Every label is transcribed from the source PNG; nothing is added except the legend entries that
explain dashed arrows. English and Russian versions are separate files.
Run through tools/build_diagrams.py.
"""
from svgkit import (Canvas, wrap, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, MUTED, INK, FS_SMALL, FS_KICKER)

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
        "tag": "ASRP · PRODUCTS",
        "desc": ("The user feeds four inputs, each leading to the ASRP.drift AI (interpretation + feedback): "
                 "DAAT Crystal (focusing element, worn on chest), Inspira-X (neuro-breath interface), "
                 "Neurointerface (EEG + GSR) and Cognitive commands (mental commands, attention, focus). "
                 "The ASRP.drift AI leads to three outcomes: Working memory up, Mental noise down, "
                 "Attention control up."),
        "user": ("User", []),
        "inp": [("DAAT Crystal", ["focusing element", "(worn on chest)"], VIOLET),
                ("Inspira-X", ["neuro-breath interface"], TEAL),
                ("Neurointerface", ["EEG + GSR"], BLUE),
                ("Cognitive commands", ["mental commands", "attention · focus"], GREEN)],
        "ai": ("ASRP.drift AI", ["interpretation + feedback"]),
        "out": [("Working memory ↑", []), ("Mental noise ↓", []), ("Attention control ↑", [])],
    },
    "ru": {
        "title": "Стек когнитивного усиления",
        "tag": "ASRP · ПРОДУКТЫ",
        "desc": ("Пользователь использует четыре входа, каждый ведёт к ASRP.drift AI (интерпретация и обратная "
                 "связь): DAAT Crystal (фокусирующий элемент, носится на груди), Inspira-X (интерфейс "
                 "управляемого дыхания), Neurointerface (ЭЭГ + КГР) и когнитивные команды (ментальные команды, "
                 "внимание, фокус). ASRP.drift AI ведёт к трём результатам: рабочая память растёт, ментальный "
                 "шум снижается, контроль внимания растёт."),
        "user": ("Пользователь", []),
        "inp": [("DAAT Crystal", ["фокусирующий элемент", "(носится на груди)"], VIOLET),
                ("Inspira-X", ["интерфейс управляемого дыхания"], TEAL),
                ("Neurointerface", ["ЭЭГ + КГР"], BLUE),
                ("Когнитивные команды", ["ментальные команды", "внимание · фокус"], GREEN)],
        "ai": ("ASRP.drift AI", ["разбор и обратная связь"]),
        "out": [("Рабочая память ↑", []), ("Ментальный шум ↓", []), ("Контроль внимания ↑", [])],
    },
}


def stack(lang):
    c = STACK[lang]
    W, H = 1200, 660
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], {"en": "Outcomes are targets; full study results are pending", "ru": "Результаты целевые; полные итоги исследования ожидаются"}[lang], c["tag"])
    bh, step, y0 = 96, 116, 96
    ys = [y0 + i * step for i in range(4)]
    mid = ys[0] + (ys[3] + bh - ys[0]) / 2
    user = cv.box(24, mid - 40, 160, c["user"][0], c["user"][1], stroke=INK, h=80, center=True, title_size=16)
    ins = []
    for (t, ln, col), y in zip(c["inp"], ys):
        ins.append(cv.box(250, y, 290, t, ln, stroke=col, h=bh, title_size=16))
    ai = cv.box(640, mid - 58, 250, c["ai"][0], c["ai"][1], stroke=VIOLET, h=116, title_size=17, center=True)
    oy = [mid - 130, mid - 40, mid + 50]
    outs = [cv.box(946, y, 230, t, ln, stroke=GREEN, h=80, title_size=15, center=True)
            for (t, ln), y in zip(c["out"], oy)]
    for b in ins:
        cv.arrow([right(user), (217, right(user)[1]), (217, b[1] + b[3] / 2), left(b)])
        cv.arrow([right(b), (590, b[1] + b[3] / 2), (590, ai[1] + ai[3] / 2), left(ai)])
    for b in outs:
        cv.arrow([right(ai), (920, right(ai)[1]), (920, b[1] + b[3] / 2), left(b)])
    cv.save(OUT + "08-cognitive-stack.%s.svg" % lang)


# --- 09 DAAT measurement loop -----------------------------------------------------------------
LOOP = {
    "en": {
        "title": "DAAT Crystal measurement loop",
        "tag": "ASRP · PRODUCTS",
        "desc": ("DAAT Crystal (grown in hyperbolic field) is worn by user. The user is measured by four "
                 "sensors: EEG (gamma / alpha ratio), HRV (heart-brain coherence), GSR (SNS / PNS balance) "
                 "and Inspira-X (respiratory biosensor). All four go into the ASRP.drift AI "
                 "(interpretation), which produces Metrics: plus working memory, minus mental noise, plus "
                 "cognitive load. Metrics lead to Premium B2C + B2B (individuals, executives)."),
        "dc": ("DAAT Crystal", ["grown in hyperbolic field"]),
        "worn": ("Worn by user", []),
        "sens": [("EEG", ["gamma / alpha ratio"], BLUE), ("HRV", ["heart-brain coherence"], BLUE),
                 ("GSR", ["SNS / PNS balance"], BLUE), ("Inspira-X", ["respiratory biosensor"], TEAL)],
        "ai": ("ASRP.drift AI", ["data readout"]),
        "met": ("Metrics", ["+ working memory", "− mental noise", "+ cognitive load"]),
        "prem": ("Premium B2C + B2B", ["individuals · executives"]),
        "met_st": "○ target, not measured", "prem_st": "○ target market",
    },
    "ru": {
        "title": "Измерительная петля DAAT",
        "tag": "ASRP · ПРОДУКТЫ",
        "desc": ("Кристалл DAAT (выращен в гиперболическом поле) носится пользователем. Пользователя измеряют "
                 "четыре датчика: ЭЭГ (гамма / альфа), HRV (когерентность сердце-мозг), КГР (баланс СНС / ПНС) "
                 "и Inspira-X (респираторный биосенсор). Все четыре идут в ASRP.drift AI (интерпретация), "
                 "который выдаёт метрики: плюс рабочая память, минус ментальный шум, плюс когнитивная нагрузка. "
                 "Метрики ведут к премиум B2C + B2B (физлица, топ-менеджмент)."),
        "dc": ("DAAT Crystal", ["выращен в гиперболич. поле"]),
        "worn": ("Носится пользователем", []),
        "sens": [("ЭЭГ", ["гамма / альфа"], BLUE), ("HRV", ["когерентность сердце-мозг"], BLUE),
                 ("КГР", ["баланс СНС / ПНС"], BLUE), ("Inspira-X", ["респираторный биосенсор"], TEAL)],
        "ai": ("ASRP.drift AI", ["разбор данных"]),
        "met": ("Метрики", ["+ рабочая память", "− ментальный шум", "+ когнитивная нагрузка"]),
        "prem": ("Премиум B2C + B2B", ["физлица · C-level"]),
        "met_st": "○ цель, не измерено", "prem_st": "○ целевой рынок",
    },
}


def loop(lang):
    c = LOOP[lang]
    W, H = 1200, 613
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], {"en": "Metrics are target outcomes; full study results are pending", "ru": "Метрики — целевые результаты; полные итоги исследования ожидаются"}[lang], c["tag"])
    sh, sg, y0 = 104, 16, 96
    ys = [y0 + i * (sh + sg) for i in range(4)]
    mid = y0 + (4 * sh + 3 * sg) / 2
    dc = cv.box(24, mid - 70, 142, c["dc"][0], c["dc"][1], stroke=VIOLET, h=140, center=True, title_size=16)
    worn = cv.box(190, mid - 58, 172, c["worn"][0], c["worn"][1], stroke=INK, h=116, center=True, title_size=16)
    sens = [cv.box(392, y, 196, t, ln, stroke=col, h=sh, title_size=16) for (t, ln, col), y in zip(c["sens"], ys)]
    ai = cv.box(622, mid - 58, 140, c["ai"][0], c["ai"][1], stroke=VIOLET, h=116, center=True, title_size=15)
    met = cv.box(790, mid - 100, 196, c["met"][0], c["met"][1], [(c["met_st"], AMBER)], stroke=AMBER, h=200,
                 center=True, title_size=16)
    prem = cv.box(1014, mid - 90, 162, c["prem"][0], c["prem"][1], [(c["prem_st"], AMBER)], stroke=VIOLET, h=180,
                  center=True, title_size=16)
    cv.arrow([right(dc), left(worn)])
    for b in sens:
        yb = b[1] + b[3] / 2
        cv.arrow([right(worn), (376, right(worn)[1]), (376, yb), left(b)])
        cv.arrow([right(b), (606, yb), (606, mid), left(ai)])
    cv.arrow([right(ai), left(met)])
    cv.arrow([right(met), left(prem)])
    cv.save(OUT + "09-daat-loop.%s.svg" % lang)


# --- 10 Banchenko-Market flow -----------------------------------------------------------------
BANCH = {
    "en": {
        "title": "Banchenko-Market flow",
        "tag": "ASRP · GMS",
        "desc": ("A linear eight-step flow. 1: User in Arcanum12th. 2: Consciousness content (dreams, art, "
                 "forecasts). 3: Objectification (EEG / MEG / fMRI patterns). 4: AI classification (stable "
                 "pattern extraction). 5: Mental Object (new asset class). 6: Tokenization (Kapusta.money "
                 "(QRL), quantum-resistant ledger). 7: ASRP.exchange / ASRP Market (marketplace + /stock DB). "
                 "8: Revenue (TX fees, commissions, premium subs)."),
        "n": [("User in Arcanum12th", [], INK),
              ("Consciousness content", ["dreams · art · forecasts"], VIOLET),
              ("Objectification", ["EEG / MEG / fMRI patterns"], BLUE),
              ("AI classification", ["stable pattern extraction"], TEAL),
              ("Mental Object", ["new asset class"], VIOLET),
              ("Tokenization", ["Kapusta.money (QRL)", "quantum-resistant ledger"], VIOLET),
              ("ASRP.exchange / ASRP Market", ["marketplace + /stock DB"], VIOLET),
              ("Revenue", ["TX fees · commissions · premium subs"], GREEN)],
    },
    "ru": {
        "title": "Поток Banchenko-Market",
        "tag": "ASRP · GMS",
        "desc": ("Линейный поток из восьми шагов. 1: пользователь в Arcanum12th. 2: контент сознания (сны, "
                 "искусство, прогнозы). 3: объективизация (нейро-паттерны ЭЭГ / МЭГ / фМРТ). 4: AI-классификация "
                 "(извлечение устойчивого паттерна). 5: Ментальный объект (новый класс активов). 6: токенизация "
                 "(Kapusta.money (QRL), квантово-устойчивый ledger). 7: ASRP.exchange / ASRP Market (биржа + "
                 "база /stock). 8: выручка (комиссии транзакций, комиссии, премиум-подписки)."),
        "n": [("Пользователь в Arcanum12th", [], INK),
              ("Контент сознания", ["сны · искусство · прогнозы"], VIOLET),
              ("Объективизация", ["нейро-паттерны (ЭЭГ / МЭГ / фМРТ)"], BLUE),
              ("AI-классификация + паттерн", ["извлечение устойчивого паттерна"], TEAL),
              ("Ментальный объект", ["новый класс активов"], VIOLET),
              ("Токенизация", ["Kapusta.money (QRL)", "квантово-устойчивый ledger"], VIOLET),
              ("ASRP.exchange / ASRP Market", ["биржа + база /stock"], VIOLET),
              ("Выручка", ["комиссии транзакций · комиссии · премиум-подписки"], GREEN)],
    },
}


def banchenko(lang):
    c = BANCH[lang]
    W, H = 1200, 490
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], None, c["tag"])
    bw, bh, gap = 252, 118, 48
    rows = (100, 286)
    bs = []
    for i, (t, ln, col) in enumerate(c["n"]):
        x, y = 24 + (i % 4) * (bw + gap), rows[i // 4]
        bs.append(cv.box(x, y, bw, t, ln, stroke=col, h=bh, center=True, title_size=16))
    for i in range(7):
        if i == 3:
            a, b = bs[3], bs[4]
            yb = 236
            cv.arrow([bottom(a), (a[0] + a[2] / 2, yb), (b[0] + b[2] / 2, yb), top(b)])
        else:
            cv.arrow([right(bs[i]), left(bs[i + 1])])
    cv.save(OUT + "10-banchenko-market.%s.svg" % lang)


# --- 11 cross-promotion -----------------------------------------------------------------------
PROMO = {
    "en": {
        "title": "Cross-Promotion money path",
        "tag": "ASRP · PRODUCTS",
        "desc": ("Content (article, interview, video, course; ASRP.science, ASRP.media, YouTube, Arcanum12th) "
                 "carries a banner from the Banner layer, which has two kinds. Internal banner: our product "
                 "(direct sale; ASRPshop, Inspira-X, DAAT, courses), leading to Direct purchase and then to "
                 "100% revenue. External affiliate: partner product (% commission; Amazon, protein, "
                 "equipment), leading to Partner purchase and then to a % affiliate fee."),
        "content": ("Content", ["article · interview · video · course",
                                "(ASRP.science · ASRP.media · YouTube · Arcanum12th)"]),
        "layer": "Banner layer (two kinds)",
        "int": ("Internal banner", ["our product (direct sale)", "(ASRPshop · Inspira-X · DAAT · courses)"]),
        "ext": ("External affiliate", ["partner product (% commission)", "(Amazon · protein · equipment)"]),
        "buy": ("Direct purchase", []), "pbuy": ("Partner purchase", []),
        "rev": ("100% revenue", []), "fee": ("% affiliate fee", []),
    },
    "ru": {
        "title": "Кросс-промо: путь денег",
        "tag": "ASRP · ПРОДУКТЫ",
        "desc": ("Контент (статья, интервью, видео, курс; ASRP.science, ASRP.media, YouTube, Arcanum12th) "
                 "несёт баннер из слоя баннеров двух видов. Внутренний баннер: собственный продукт (прямая "
                 "продажа; ASRPshop, Inspira-X, DAAT, курсы) ведёт к прямой покупке, затем к 100% дохода. "
                 "Внешний партнёрский баннер: партнёрский продукт (% комиссии; Amazon, протеин, оборудование) "
                 "ведёт к покупке у партнёра, затем к партнёрскому проценту."),
        "content": ("Контент", ["статья · интервью · видео · курс",
                                "(ASRP.science · ASRP.media · YouTube · Arcanum12th)"]),
        "layer": "Слой баннеров (два вида)",
        "int": ("Внутренний баннер", ["собственный продукт (прямая продажа)",
                                      "(ASRPshop · Inspira-X · DAAT · курсы)"]),
        "ext": ("Внешний партнёрский баннер", ["партнёрский продукт (% комиссии)",
                                               "(Amazon · протеин · оборудование)"]),
        "buy": ("Прямая покупка", []), "pbuy": ("Покупка у партнёра", []),
        "rev": ("100% дохода", ["весь доход наш"]), "fee": ("Партнёрский процент (%)", []),
    },
}


def promo(lang):
    c = PROMO[lang]
    W, H = 1200, 492
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], None, c["tag"])
    cv.panel(350, 96, 340, 364, c["layer"], VIOLET)
    cont = cv.box(24, 200, 290, c["content"][0], c["content"][1], stroke=BLUE, h=160, title_size=16)
    ib = cv.box(366, 138, 308, c["int"][0], c["int"][1], stroke=GREEN, h=140, title_size=16)
    eb = cv.box(366, 290, 308, c["ext"][0], c["ext"][1], stroke=AMBER, h=158, title_size=16)
    yi, ye = ib[1] + ib[3] / 2, eb[1] + eb[3] / 2
    buy = cv.box(740, yi - 40, 200, c["buy"][0], c["buy"][1], stroke=TEAL, h=80, title_size=16, center=True)
    pbuy = cv.box(740, ye - 40, 200, c["pbuy"][0], c["pbuy"][1], stroke=TEAL, h=80, title_size=16, center=True)
    rev = cv.box(980, yi - 40, 196, c["rev"][0], c["rev"][1], stroke=VIOLET, h=80, title_size=16, center=True)
    fee = cv.box(980, ye - 40, 196, c["fee"][0], c["fee"][1], stroke=VIOLET, h=80, title_size=16, center=True)
    cy = cont[1] + cont[3] / 2
    cv.arrow([right(cont), (332, cy), (332, yi), left(ib)])
    cv.arrow([right(cont), (332, cy), (332, ye), left(eb)])
    cv.arrow([right(ib), left(buy)])
    cv.arrow([right(eb), left(pbuy)])
    cv.arrow([right(buy), left(rev)])
    cv.arrow([right(pbuy), left(fee)])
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
                 "Threads, WordPress). A manual long-form track outside the automation takes the same asset: "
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
        "planned": "○ planned: ASRPshop, ASRP\u00a0Market\u00a0/stock",
        "leg": [("solid", TEAL, "pipeline step"), ("dashed", MUTED, "manual track, outside the automation")],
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
                 "Telegram, Threads, WordPress). Ручной трек длинных форматов вне автоматизации берёт тот же "
                 "ассет: YouTube, VK Video, Medium, ASRP.science, X, VK, статьи LinkedIn. Оба питают открытие: "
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
        "planned": "○ планируется: ASRPshop, ASRP\u00a0Market\u00a0/stock",
        "leg": [("solid", TEAL, "шаг конвейера"), ("dashed", MUTED, "ручной трек вне автоматизации")],
    },
}


def media_layout(cv, c, x0, y0, width, cols=4, gap=40, rowgap=56):
    """Two rows: the automated chain 1 → 4, then manual track · discovery · where it leads.
    Returns the bottom y. Shared by the desktop file (cols=4)."""
    bw = (width - (cols - 1) * gap) / cols
    specs = [dict(title=t, lines=l, stroke=TEAL, title_size=16, valign="top") for t, l in c["boxes"]]
    hA = max(mh(bw, sp) for sp in specs)
    row = [cv.box(round(x0 + i * (bw + gap), 1), y0, round(bw, 1), h=hA, **sp) for i, sp in enumerate(specs)]
    for a, b in zip(row, row[1:]):
        cv.arrow([right(a), left(b)])
    yB = y0 + hA + rowgap
    man = dict(title=c["manual"][0], lines=c["manual"][1], stroke=MUTED, title_size=16, valign="top")
    dis = dict(title=c["dis"][0], lines=c["dis"][1], stroke=VIOLET, title_size=16, valign="top")
    lead = dict(title=c["lead"][0], lines=c["lead"][1], status=[(c["planned"], AMBER)], stroke=VIOLET,
                title_size=16, valign="top")
    wd = 2 * bw + gap
    hB = max(mh(bw, man), mh(wd, dis), mh(bw, lead))
    m = cv.box(round(x0, 1), yB, round(bw, 1), h=hB, **man)
    d = cv.box(round(x0 + bw + gap, 1), yB, round(wd, 1), h=hB, **dis)
    l = cv.box(round(x0 + 3 * (bw + gap), 1), yB, round(bw, 1), h=hB, **lead)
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
    cv.legend(24, H - 22, c["leg"])
    cv.save(OUT + "17-media-strategy.%s.svg" % lang)


def build():
    for lang in ("en", "ru"):
        stack(lang)
        loop(lang)
        banchenko(lang)
        promo(lang)
        media(lang)
