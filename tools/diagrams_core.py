"""Core ecosystem diagrams, redrawn from assets/diagrams/01, 02 and 18 (PNG, mixed languages).

Every label is transcribed from the source PNG; nothing is added. English and Russian versions
are separate files. Run through tools/build_diagrams.py.
"""
import re

from svgkit import (Canvas, wrap, fit, text, text_width, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, MUTED, INK, FS_SMALL,
                    PANEL, PLANNED, LINE)

OUT = "docs/assets/diagrams/"


def right(b):
    return (b[0] + b[2] + 3, b[1] + b[3] / 2)


def left(b):
    return (b[0] - 4, b[1] + b[3] / 2)


def top(b, dx=0):
    return (b[0] + b[2] / 2 + dx, b[1] - 4)


def bottom(b, dx=0):
    return (b[0] + b[2] / 2 + dx, b[1] + b[3] + 3)


# --- status glyphs (figure system 01-concept.md, item 2): the same shape + word everywhere -----------------
# kind -> (glyph, colour, box stroke dashed?). Live = filled gold, in development = sky outline,
# planned / target / concept = slate dashed outline, public evidence = green check, stated = slate diamond,
# patent application = violet triangle. The word always sits next to the glyph; colour never stands alone.
GLYPH = {
    "live": ("fill", GOLD, False), "dev": ("outline", TEAL, False), "plan": ("dash", PLANNED, True),
    "check": ("check", GREEN, False), "stated": ("diamond", MUTED, False), "app": ("tri", VIOLET, False),
}
GW = 20  # glyph (13) + gap (7)


def glyph(cv, kind, x, y):
    """Draw a 13-unit status glyph with its left edge at x, sitting on text baseline y."""
    g, col, _ = GLYPH[kind]
    t = y - 12
    if g == "fill":
        cv.add("<rect x='%.1f' y='%.1f' width='13' height='13' rx='2' fill='%s'/>" % (x, t, col))
    elif g == "outline":
        cv.add("<rect x='%.1f' y='%.1f' width='12' height='12' rx='2' fill='none' stroke='%s' stroke-width='1.8'/>"
               % (x + .5, t + .5, col))
    elif g == "dash":
        cv.add("<rect x='%.1f' y='%.1f' width='12' height='12' rx='2' fill='none' stroke='%s' stroke-width='1.6' "
               "stroke-dasharray='3 2.4'/>" % (x + .5, t + .5, col))
    elif g == "check":
        cv.add("<path d='M%.1f,%.1f l4.2,4.4 l7.6,-9.4' fill='none' stroke='%s' stroke-width='2.4' "
               "stroke-linecap='round' stroke-linejoin='round'/>" % (x + 1, t + 7.4, col))
    elif g == "diamond":
        cv.add("<path d='M%.1f,%.1f l6.5,6.5 l-6.5,6.5 l-6.5,-6.5z' fill='%s'/>" % (x + 6.5, t, col))
    elif g == "tri":
        cv.add("<path d='M%.1f,%.1f l6.5,-12 l6.5,12z' fill='%s'/>" % (x, t + 13, col))


def glue(s):
    """Keep "·" and "/" with the item before them (no wrapped row starts with a separator) and keep
    "ASRP Market" on one row."""
    return s.replace(" · ", "\u00a0· ").replace(" / ", "\u00a0/ ").replace("ASRP Market", "ASRP\u00a0Market")


def stroke_of(kind):
    g, col, dashed = GLYPH[kind]
    return (MUTED if g == "diamond" else col), dashed


def sbox(cv, x, y, w, title=None, lines=(), status=(), stroke=None, dashed=None, h=None, title_size=16, pad=14,
         center=False, valign="middle"):
    """cv.box plus status rows drawn as glyph + bold word. status = [(kind, word), ...]. The box outline
    follows the first status (dashed for planned / target / concept) unless stroke / dashed are given."""
    if status:
        s_col, s_dash = stroke_of(status[0][0])
        stroke = stroke or s_col
        dashed = s_dash if dashed is None else dashed
    inner = w - 2 * pad - GW
    # a status word too long for the card wraps under itself (glyph on its first row only)
    rows = []
    for kind, word in status:
        for j, ln in enumerate(wrap(word, FS_SMALL, inner, True)):
            fit(ln, FS_SMALL, inner, True)
            rows.append((kind if j == 0 else None, ln, kind))
    lines = [glue(ln) for ln in lines]
    title = glue(title) if title else title
    n = len(cv.o)
    b = cv.box(x, y, w, title, lines, [(word, GLYPH[k][1] if GLYPH[k][0] != "dash" else MUTED) for _, word, k in rows],
               stroke=stroke or TEAL, h=h, title_size=title_size, pad=pad, fill=PANEL, center=center, valign=valign)
    if dashed:
        cv.o[n] = cv.o[n].replace("stroke-width='1.6'", "stroke-width='1.6' stroke-dasharray='7 5'")
    k0 = len(cv.o) - len(rows)
    for i, (kind, word, _) in enumerate(rows):
        frag = cv.o[k0 + i]
        tx = float(re.search(r"x='([\d.]+)'", frag).group(1))
        ty = float(re.search(r"y='([\d.]+)'", frag).group(1))
        if center:
            # anchor at the start so the glyph keeps its 7-unit gap whatever font the reader has
            tw = text_width(word, FS_SMALL, True)
            gx = tx - (tw + GW) / 2
            nx = gx + GW
            frag = frag.replace("text-anchor='middle'", "text-anchor='start'")
        else:
            nx, gx = tx + GW, tx
        cv.o[k0 + i] = re.sub(r"x='[\d.]+'", "x='%.1f'" % nx, frag, count=1)
        if kind:
            glyph(cv, kind, gx, ty)
    return b


def head_w(word, size=16):
    return GW + text_width(word + ":", size, True) + 12


def status_line(cv, x, y, width, kind, word, items, size=16, lead=24, col_w=None):
    """One row: glyph, bold status word in its colour, then the items in text colour, wrapped under
    themselves (from x + col_w when given, so rows line up). Returns the baseline of the next row."""
    col = GLYPH[kind][1] if GLYPH[kind][0] != "dash" else MUTED
    glyph(cv, kind, x, y)
    head = word + ":"
    cv.add(text(x + GW, y, head, size, col, "start", 700, 0, width - GW))
    ix = x + (col_w or head_w(word, size))
    if col_w and items and head_w(word, size) > col_w:  # a long word takes its own row
        y += lead
        ix = x + GW
    if items:
        lines = wrap(glue(items), size, x + width - ix)
        for ln in lines:
            cv.add(text("%.1f" % ix, y, ln, size, INK, "start", 400))
            y += lead
        return y
    return y + lead


def legend_row(cv, x, y, items, width, gap=28):
    """Mixed legend, wrapped to `width`: ('arrow', colour, dashed, word) or ('glyph', kind, word).
    Returns the baseline of the last row."""
    x0 = x
    for it in items:
        if it[0] == "arrow":
            need = 50 + text_width(it[3], FS_SMALL)
        else:
            need = GW + text_width(it[2], FS_SMALL)
        if x > x0 and x + need > x0 + width:
            x, y = x0, y + 26
        if it[0] == "arrow":
            _, col, dashed, s = it
            mid = cv._marker(col)
            dash = " stroke-dasharray='7 6'" if dashed else ""
            cv.add("<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='2'%s marker-end='url(#%s)'/>"
                   % (x, y - 5, x + 38, y - 5, col, dash, mid))
            cv.add(text(x + 50, y, s, FS_SMALL, MUTED))
        else:
            glyph(cv, it[1], x, y)
            cv.add(text(x + GW, y, it[2], FS_SMALL, MUTED))
        x += need + gap
    return y


# --- 01 taxonomy ------------------------------------------------------------------------------
TAX = {
    "en": {
        "title": "ASRP ecosystem taxonomy",
        "desc": ("Single Sign-On (asrp.tech, arcanum12th; one login for every service, stated, not verified) on "
                 "top, linked to five clusters. Every item carries its status as stated by the project (2026-Q2). "
                 "Edu and Audience: Arcanum12th_BOT live; Arcanum12th school and YouTube @ASRPtech in development. "
                 "Content and Media: ASRP.science (journal) and ASRP.media (news and ads) live. R&D and patent "
                 "applications: public studies UAP reverse engineering, blood plasma, agri and yeast; in "
                 "development ASRP.drift (PlayOne), ASRP.dance, Inspira-X and Body Food System; patent "
                 "applications, not granted, for Inspira-X, Biophotonic, ASRP.drift and GFS; the DAAT crystal "
                 "study is private, with no results. GMS meta-cluster: GFS, ASRP.art, ASRP.exchange / ASRP Market "
                 "and Arcanum12th (certification) in development; /stock subdomain planned; Kapusta.money a "
                 "concept. Commerce and Lifestyle: ASRP.fashion and DAAT Crystal (product) in development; "
                 "ASRPshop (B2C storefront) planned."),
        "sub": "Five clusters under one account; every item with its status as stated by the project (2026-Q2)",
        "tag": "ASRP · ECOSYSTEM",
        "sso": ("Single Sign-On: one account", ["asrp.tech · arcanum12th"], "one login for every service"),
        "clusters": [
            ("Edu & Audience", [("live", "live", "Arcanum12th_BOT"),
                                ("dev", "in development", "Arcanum12th school · YouTube @ASRPtech")]),
            ("Content & Media", [("live", "live", "ASRP.science (journal) · ASRP.media (news\u00a0+\u00a0ads)")]),
            ("R&D & patent applications", [
                ("check", "public study", "UAP reverse engineering · blood plasma · agri · yeast"),
                ("dev", "in development", "ASRP.drift (PlayOne) · ASRP.dance · Inspira-X · Body\u00a0Food\u00a0System"),
                ("app", "patent application", "Inspira-X · Biophotonic · ASRP.drift · GFS (none granted)"),
                ("plan", "private, no results", "DAAT crystal study")]),
            ("GMS meta-cluster", [("dev", "in development", "GFS · ASRP.art · ASRP.exchange / ASRP Market · "
                                                            "Arcanum12th\u00a0(certification)"),
                                  ("plan", "planned", "/stock subdomain"),
                                  ("plan", "concept", "Kapusta.money")]),
            ("Commerce & Lifestyle", [("dev", "in development", "ASRP.fashion · DAAT Crystal (product)"),
                                      ("plan", "planned", "ASRPshop (B2C storefront)")]),
        ],
        "legend": [("glyph", "live", "live (stated)"), ("glyph", "dev", "in development"),
                   ("glyph", "plan", "planned / concept (dashed)"), ("glyph", "check", "public study"),
                   ("glyph", "app", "patent application"), ("glyph", "stated", "stated, not verified")],
    },
    "ru": {
        "title": "Таксономия экосистемы ASRP",
        "desc": ("Сверху единая авторизация (asrp.tech, arcanum12th; один вход во все сервисы — заявлено, не "
                 "проверено), связанная с пятью кластерами. У каждого элемента статус со слов проекта (2026-Q2). "
                 "Образование и аудитория: Arcanum12th_BOT работает; школа Arcanum12th и YouTube @ASRPtech в "
                 "разработке. Контент и медиа: ASRP.science (журнал) и ASRP.media (СМИ и реклама) работают. R&D и "
                 "патентные заявки: открытые исследования — реверс-инжиниринг UAP, плазма крови, агро и дрожжи; в "
                 "разработке ASRP.drift (PlayOne), ASRP.dance, Inspira-X и Body Food System; патентные заявки "
                 "(патенты не выданы) по Inspira-X, Biophotonic, ASRP.drift и GFS; исследование кристалла DAAT "
                 "закрыто, результатов нет. Мета-кластер GMS: GFS, ASRP.art, ASRP.exchange / ASRP Market и "
                 "Arcanum12th (сертификация) в разработке; поддомен /stock планируется; Kapusta.money — "
                 "концепция. Коммерция и Lifestyle: ASRP.fashion и DAAT Crystal (продукт) в разработке; ASRPshop "
                 "(B2C-витрина) планируется."),
        "sub": "Пять кластеров под одним аккаунтом; у каждого элемента статус со слов проекта (2026-Q2)",
        "tag": "ASRP · ЭКОСИСТЕМА",
        "sso": ("Единая авторизация: один аккаунт", ["asrp.tech · arcanum12th"], "один вход во все сервисы"),
        "clusters": [
            ("Образование и аудитория", [("live", "работает", "Arcanum12th_BOT"),
                                         ("dev", "в разработке", "школа Arcanum12th · YouTube @ASRPtech")]),
            ("Контент и медиа", [("live", "работает", "ASRP.science (журнал) · ASRP.media (СМИ\u00a0+\u00a0реклама)")]),
            ("R&D и патентные заявки", [
                ("check", "открытое исследование", "реверс-инжиниринг UAP · плазма крови · агро · дрожжи"),
                ("dev", "в разработке", "ASRP.drift (PlayOne) · ASRP.dance · Inspira-X · Body\u00a0Food\u00a0System"),
                ("app", "патентная заявка", "Inspira-X · Biophotonic · ASRP.drift · GFS (патенты не выданы)"),
                ("plan", "закрыто, результатов нет", "исследование кристалла DAAT")]),
            ("Мета-кластер GMS", [("dev", "в разработке", "GFS · ASRP.art · ASRP.exchange / ASRP Market · "
                                                          "Arcanum12th\u00a0(сертификация)"),
                                  ("plan", "планируется", "поддомен /stock"),
                                  ("plan", "концепция", "Kapusta.money")]),
            ("Коммерция и Lifestyle", [("dev", "в разработке", "ASRP.fashion · DAAT Crystal (продукт)"),
                                       ("plan", "планируется", "ASRPshop (B2C-витрина)")]),
        ],
        "legend": [("glyph", "live", "работает (заявлено)"), ("glyph", "dev", "в разработке"),
                   ("glyph", "plan", "план / концепция (пунктир)"), ("glyph", "check", "открытое исследование"),
                   ("glyph", "app", "патентная заявка"), ("glyph", "stated", "заявлено, не проверено")],
    },
}


def tax_band(cv, x, y, w, name, groups, name_w=None, size=16, col_w=None):
    """One cluster as a panel: the cluster name (left column, or on top when name_w is None), then one
    status row per group (glyph, status word, items). Returns the panel rect."""
    slot = len(cv.o)
    pad = 16
    ny = y + pad + 18
    nlines = wrap(name, 17, (name_w or w) - 2 * pad, True)
    for i, ln in enumerate(nlines):
        cv.add(text(x + pad, ny + i * 23, ln, 17, INK, "start", 700))
    if name_w:
        sx, sy = x + name_w, ny
        name_bottom = ny + (len(nlines) - 1) * 23
    else:
        sx, sy = x + pad, ny + len(nlines) * 23 + 6
        name_bottom = sy
    yy = sy
    for kind, word, items in groups:
        yy = status_line(cv, sx, yy, x + w - pad - sx, kind, word, items, size, col_w=col_w)
    bottom = max(yy - 24, name_bottom) + pad
    frag = cv.o[slot:]
    del cv.o[slot:]
    cv.add("<rect x='%s' y='%s' width='%s' height='%.1f' rx='12' fill='%s' stroke='%s' stroke-width='1.2'/>"
           % (x, y, w, bottom - y, PANEL, LINE))
    cv.o.extend(frag)
    return (x, y, w, bottom - y)


def sso_status(lang, c):
    return [("stated", c["sso"][2] + {"en": ", stated", "ru": ", заявлено"}[lang])]


def taxonomy(lang):
    c = TAX[lang]
    W = 1200

    def draw(cv):
        sso = sbox(cv, 24, 96, 420, c["sso"][0], c["sso"][1], sso_status(lang, c), stroke=TEAL, dashed=False,
                   title_size=17)
        y = sso[1] + sso[3] + 22
        bus = 44
        mids = []
        col_w = max(head_w(wd) for _, g in c["clusters"] for _, wd, _ in g)
        for name, groups in c["clusters"]:
            b = tax_band(cv, 72, y, W - 96, name, groups, name_w=236, col_w=col_w)
            mids.append(b[1] + min(b[3] / 2, 34))
            y = b[1] + b[3] + 12
        for m in mids:
            cv.arrow([(bus, sso[1] + sso[3] + 3), (bus, m), (68, m)], color=TEAL)
        return legend_row(cv, 24, y + 26, c["legend"], W - 48)

    end = draw(Canvas(W, 2000, c["title"], c["desc"]))
    cv = Canvas(W, int(end + 22), c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    draw(cv)
    cv.save(OUT + "01-taxonomy.%s.svg" % lang)


# --- 02 money flow ----------------------------------------------------------------------------
MONEY = {
    "en": {
        "title": "Money flow: who pays for what",
        "desc": ("Left: clusters that generate value. Right: who pays. R&D and patent applications are paid by B2B "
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
        "mid": [("R&D & patent applications", []), ("GMS", ["meta-cluster"])],
        "pay": [("B2B", ["licensing · R&D contracts"]), ("B2G / Defense", ["DoD · VA · gov forecasts"]),
                ("TX fees", ["transaction fees (Kapusta.money)"]), ("Ads & Affiliate", ["CPM · CPC · Amazon"]),
                ("B2C", ["courses · subs · products"])],
        "feed": "biosensor feed",
        "pay_st": [("plan", "target"), ("plan", "target"), ("plan", "concept"), ("live", "active (stated)"),
                   ("live", "some sales (stated)")],
        "legend": [("arrow", TEAL, False, "intended payment flow"), ("arrow", VIOLET, True, "data feed, not a payment"),
                   ("glyph", "live", "runs today (stated)"), ("glyph", "plan", "target / concept (dashed card)")],
    },
    "ru": {
        "title": "Поток денег: кто за что платит",
        "desc": ("Слева кластеры, создающие ценность, справа — кто платит. За R&D и патентные заявки платят B2B "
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
        "mid": [("R&D и патентные заявки", []), ("GMS", ["мета-кластер"])],
        "pay": [("B2B", ["лицензии · R&D-контракты"]), ("B2G / оборонка", ["DoD · VA · госпрогнозы"]),
                ("Комиссии транзакций", ["Kapusta.money"]), ("Реклама и партнёрка", ["CPM · CPC · Amazon"]),
                ("B2C", ["курсы · подписки · товары"])],
        "feed": "биосенсор",
        "pay_st": [("plan", "цель"), ("plan", "цель"), ("plan", "концепция"), ("live", "работает (заявлено)"),
                   ("live", "есть продажи (заявлено)")],
        "legend": [("arrow", TEAL, False, "задуманный поток оплаты"), ("arrow", VIOLET, True, "поток данных, не оплата"),
                   ("glyph", "live", "работает (заявлено)"), ("glyph", "plan", "цель / концепция (пунктир)")],
    },
}


def money(lang):
    c = MONEY[lang]
    W, H = 1200, 720
    cv = Canvas(W, H, c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    cv.label(40, 108, c["cols"][0], FS_SMALL, MUTED, "start", 800)
    cv.label(W - 40, 108, c["cols"][1], FS_SMALL, TEAL, "end", 800)
    bw, bh = 270, 104
    ys_pay = [124, 234, 344, 454, 564]
    # payers carry the status (glyph + word, dashed card = target / concept); value boxes share one neutral border
    pay = [sbox(cv, W - 40 - 300, ys_pay[i], 300, t, ln, [c["pay_st"][i]], h=bh, title_size=16)
           for i, (t, ln) in enumerate(c["pay"])]
    rd = cv.box(450, 150, bw, c["mid"][0][0], c["mid"][0][1], stroke=MUTED, h=bh, title_size=16)
    gms = cv.box(450, 262, bw, c["mid"][1][0], c["mid"][1][1], stroke=MUTED, h=bh, title_size=16)
    bot = cv.box(40, 262, bw, c["src"][0][0], c["src"][0][1], stroke=MUTED, h=bh, title_size=16)
    media = cv.box(40, 380, bw, c["src"][1][0], c["src"][1][1], stroke=MUTED, h=72, title_size=16)
    edu = cv.box(40, 466, bw, c["src"][2][0], c["src"][2][1], stroke=MUTED, h=72, title_size=16)
    com = cv.box(40, 552, bw, c["src"][3][0], c["src"][3][1], stroke=MUTED, h=72, title_size=16)
    for a, b in ((rd, pay[0]), (rd, pay[1]), (gms, pay[1]), (gms, pay[2]), (media, pay[3]), (edu, pay[4]), (com, pay[4])):
        cv.arrow([right(a), left(b)], color=TEAL)
    cv.arrow([right(bot), left(gms)], color=VIOLET, dashed=True, label=c["feed"], label_color=VIOLET)
    legend_row(cv, 40, H - 22, c["legend"], W - 80)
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
                    [("stated", "data upload: stated")]),
        "bot": ("Arcanum12th_BOT", ["dream journal · biosensor stream · users worldwide"], [("live", "live (stated)")]),
        "layer": ("Analytical layer", ["AI classification · pattern matching", "Kapustin Dream Match Search AI Model",
                                       "Banchenko Algorithm Extended"], [("stated", "stated, not verified")]),
        "pubs": ("Scientific publications", ["ResearchGate + journals"],
                 [("check", "8 on ResearchGate (Research Hub: 11 publications and reports)")]),
        "gfs": ("GFS forecasts", ["geopolitics · markets · geophysical events", "target buyers: B2G, B2B, B2C"],
                [("plan", "concept, not deployed")]),
        "gms": ("GMS tokens", ["mental objects on QRL · stable EEG / MEG / fMRI patterns",
                               "to trade on ASRP.exchange / ASRP Market"], [("plan", "concept")]),
        "kap": ("Kapusta rating", ["accurate forecast → status and Kapusta up", "inaccurate → status down",
                                   "stated: described in the GFS patent application (not granted)"], [("plan", "concept")]),
        "e_out": "forecast outcomes",
        "e_back": "feedback: promotes contributors · filters forecasts · motivates biosensor use",
        "legend": [("arrow", TEAL, False, "data and results"), ("arrow", VIOLET, True, "rating feedback (concept)"),
                   ("glyph", "live", "live (stated)"), ("glyph", "check", "public record"),
                   ("glyph", "stated", "stated, not verified"), ("glyph", "plan", "concept (dashed card)")],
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
                    [("stated", "загрузка данных: заявлено")]),
        "bot": ("Arcanum12th_BOT", ["дневник снов · биосенсорный поток · пользователи по всему миру"],
                [("live", "работает (заявлено)")]),
        "layer": ("Аналитический слой", ["AI-классификация · поиск паттернов", "Kapustin Dream Match Search AI Model",
                                         "Banchenko Algorithm Extended"], [("stated", "заявлено, не проверено")]),
        "pubs": ("Научные публикации", ["ResearchGate + журналы"],
                 [("check", "8 на ResearchGate (Research Hub: 11 публикаций и отчётов)")]),
        "gfs": ("Прогнозы GFS", ["геополитика · рынки · геофизические события", "целевые покупатели: B2G, B2B, B2C"],
                [("plan", "концепция, не развёрнута")]),
        "gms": ("GMS-токены", ["ментальные объекты на QRL · устойчивые паттерны ЭЭГ / МЭГ / фМРТ",
                               "торговля на ASRP.exchange / ASRP Market"], [("plan", "концепция")]),
        "kap": ("Рейтинг Kapusta", ["точный прогноз → статус и Kapusta растут", "неточный → статус падает",
                                    "заявлено: описан в патентной заявке GFS (патент не выдан)"], [("plan", "концепция")]),
        "e_out": "итоги прогнозов",
        "e_back": "обратная связь: продвигает контрибьюторов · фильтрует прогнозы · мотивирует биодатчики",
        "legend": [("arrow", TEAL, False, "данные и результаты"),
                   ("arrow", VIOLET, True, "обратная связь рейтинга (концепция)"),
                   ("glyph", "live", "работает (заявлено)"), ("glyph", "check", "открытая запись"),
                   ("glyph", "stated", "заявлено, не проверено"), ("glyph", "plan", "концепция (пунктир)")],
    },
}


def _bh(w, title, lines, status, ts=16):
    return sbox(Canvas(10, 10, "t", "d"), 0, 0, w, title, lines, status, title_size=ts)[3]


def data_flow(lang):
    c = DATA[lang]
    W = 1200
    cols = [(24, 280), (348, 220), (612, 280), (936, 240)]  # (x, w): sources, analysis, outputs, rating
    top = 124
    # heights first, so every column is laid out before drawing
    hs = [_bh(cols[0][1], *c[k]) for k in ("courses", "bot")]
    ho = [_bh(cols[2][1], *c[k]) for k in ("pubs", "gfs", "gms")]
    gap = 20
    out_h = sum(ho) + gap * 2
    src_h = sum(hs) + gap
    body_h = max(out_h, src_h)
    base = top + body_h + 56
    H = base + 104
    cv = Canvas(W, H, c["title"], c["desc"], c["head"], c["sub"], c["tag"])
    for (x, w), lab in zip(cols, c["cols"]):
        cv.label(x, top - 16, lab, FS_SMALL, MUTED, "start", 700, w)
    sy = top + (body_h - src_h) / 2
    courses = sbox(cv, cols[0][0], sy, cols[0][1], *c["courses"], title_size=16)
    bot = sbox(cv, cols[0][0], sy + hs[0] + gap, cols[0][1], *c["bot"], title_size=16)
    lh = _bh(cols[1][1], *c["layer"])
    layer = sbox(cv, cols[1][0], top + (body_h - lh) / 2, cols[1][1], *c["layer"], title_size=16)
    oy = top + (body_h - out_h) / 2
    outs = []
    for k, h in zip(("pubs", "gfs", "gms"), ho):
        outs.append(sbox(cv, cols[2][0], oy, cols[2][1], *c[k], title_size=16))
        oy += h + gap
    kh = _bh(cols[3][1], *c["kap"])
    g = outs[1]
    kap = sbox(cv, cols[3][0], g[1] + g[3] / 2 - kh / 2, cols[3][1], *c["kap"], title_size=16)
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
    legend_row(cv, 24, base + 50, c["legend"], W - 48)
    cv.save(OUT + "18-data-flow.%s.svg" % lang)


def build():
    for lang in ("en", "ru"):
        taxonomy(lang)
        money(lang)
        data_flow(lang)
