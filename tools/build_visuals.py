#!/usr/bin/env python3
"""Generates the showcase visuals (never hand-edit the SVG output; edit this file).

    python3 tools/build_visuals.py

Output
    (the README header is built by tools/build_header.py)
    docs/assets/infographics/maturity-map.{en,ru}.svg component names and statuses copied from
                                                       docs/ECOSYSTEM.md (source dated 2026-Q2)
    docs/assets/infographics/ecosystem-flow.{en,ru}.svg  how the clusters feed each other, with statuses
    docs/assets/icons/*.svg                           navigation icons

Rules followed (ASRP visual standard): every SVG has <title>, <desc> and a viewBox; text is
measured and must fit its container (the build fails otherwise); a status is always written as
text and paired with a shape, never carried by colour alone; palette and fonts come from one
token block below. Palette matches the ASRP study repositories.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import *  # noqa: E402,F401,F403  (tokens, text(), fit(), svg_open(), write())
import diagrams_core as core  # noqa: E402  (shared status glyphs)

# --- hero banner -----------------------------------------------------------------------------
BANNER = {
    "en": {
        "title": "ASRP Ecosystem",
        "desc": ("Generated illustration, not a product screenshot. Six clusters (Education, Science, Media, "
                 "R&D and Deep Tech, Consciousness Tech, Commerce) linked to one ASRP hub; headline; three "
                 "figures taken from the ASRP Research Hub: 11 publications and reports, 6 patent applications "
                 "(KZ, none granted), 14 studies in 8 families."),
        "kicker": "ADVANCED SCIENTIFIC RESEARCH PROJECTS",
        "tag": "MARKETING & MONETIZATION HUB",
        "sub": ["Research, education, media and deep tech", "in one cross-linked system"],
        "nodes": ["Education", "Science", "Media", "R&D · Deep Tech", "Consciousness", "Commerce"],
        "chips": ["11 publications", "6 patent applications", "14 studies"],
    },
    "ru": {
        "title": "Экосистема ASRP",
        "desc": ("Сгенерированная иллюстрация, не скриншот продукта. Шесть кластеров (образование, наука, "
                 "медиа, R&D и deep tech, технологии сознания, коммерция) связаны с одним узлом ASRP; "
                 "заголовок; три числа из Научного хаба ASRP: 11 публикаций и отчётов, 6 патентных заявок "
                 "(KZ, ни одна не выдана), 14 исследований в 8 семействах."),
        "kicker": "ADVANCED SCIENTIFIC RESEARCH PROJECTS",
        "tag": "ХАБ МАРКЕТИНГА И МОНЕТИЗАЦИИ",
        "sub": ["Исследования, образование, медиа и deep tech", "в одной связанной системе"],
        "nodes": ["Образование", "Наука", "Медиа", "R&D · Deep Tech", "Сознание-тех", "Коммерция"],
        "chips": ["11 публикаций", "6 патентных заявок", "14 исследований"],
    },
}
NODE_COLORS = [TEAL, VIOLET, GREEN, TEAL, VIOLET, GREEN]  # identity only (label + icon carry meaning); never gold




# --- maturity map ----------------------------------------------------------------------------
# Component names and stage labels are copied from docs/ECOSYSTEM.md (tables "Live", "Active
# Development", "Planned", "Research Repositories"). Repository visibility was checked through the
# GitHub API on 2026-11-17.
MATURITY = {
    "en": {
        "title": "ASRP ecosystem: what exists and at what stage",
        "desc": ("Four columns with text status labels. Live (4): Arcanum12th_BOT, ASRP.media, ASRP.science, "
                 "asrp.tech. Active development (12): Arcanum12th.education, YouTube @ASRPtech, ASRP.art, "
                 "ASRP.drift (PlayOne), GFS, Global Mental System, Body Food System, Inspira-X, ASRP.dance, "
                 "ASRP.fashion, DAAT Crystal, ASRP.exchange / ASRP Market. Planned (3): ASRPshop, ASRP Market "
                 "/stock subdomain, Inspira-X crowdfunding. Public studies (5 of the 14 in the ASRP Research Hub, "
                 "status as the Research Hub gives it, checked 2026-12-26): UAP reverse engineering (descriptive "
                 "results), Blood plasma (available), Agricultural (planned, no results), Yeast (available), QTDSA "
                 "sensor array (available); the other 9 studies are private and not named."),
        "sub": "ASRP's own status labels (docs/ECOSYSTEM.md, 2026-Q2), not re-verified",
        "tag": "ASRP · ECOSYSTEM",
        "cols": [
            ("LIVE", "4", "●", GOLD, "public services online"),
            ("ACTIVE DEVELOPMENT", "12", "◐", TEAL, "prototype, IP filing or pilot"),
            ("PLANNED", "3", "○", AMBER, "scope defined, launch pending"),
            ("PUBLIC STUDIES", "5", "◆", VIOLET, "of 14 in the Research Hub"),
        ],
        "research": [
            ("UAP reverse engineering", "descriptive results"),
            ("Blood plasma", "available"),
            ("Agricultural", "planned · no results"),
            ("Yeast (S. cerevisiae)", "available"),
            ("QTDSA sensor array", "available"),
            ("+ 9 private studies", "not named"),
        ],
        "planned": ["ASRPshop", "ASRP Market /stock", "Inspira-X crowdfunding"],
        "foot": "Active development is not a shipped product. Studies as in the ASRP Research Hub, checked 2026-12-26.",
    },
    "ru": {
        "title": "Экосистема ASRP: что есть и на какой стадии",
        "desc": ("Четыре колонки с текстовыми статусами. Работает (4): Arcanum12th_BOT, ASRP.media, "
                 "ASRP.science, asrp.tech. В активной разработке (12): Arcanum12th.education, YouTube @ASRPtech, "
                 "ASRP.art, ASRP.drift (PlayOne), GFS, Global Mental System, Body Food System, Inspira-X, "
                 "ASRP.dance, ASRP.fashion, DAAT Crystal, ASRP.exchange / ASRP Market. Планируется (3): ASRPshop, "
                 "субдомен /stock ASRP Market, краудфандинг Inspira-X. Открытые исследования (5 из 14 в Научном "
                 "хабе ASRP, статус по хабу на 2026-12-26): реверс-инжиниринг UAP (описательные результаты), "
                 "плазма крови (доступно), агроисследование (запланировано, результатов нет), дрожжи (доступно), "
                 "сенсорная матрица QTDSA (доступно); остальные 9 исследований закрыты и не называются."),
        "sub": "Статусы как в docs/ECOSYSTEM.ru.md (2 кв. 2026), не перепроверялись",
        "tag": "ASRP · ЭКОСИСТЕМА",
        "cols": [
            ("РАБОТАЕТ", "4", "●", GOLD, "публичные сервисы в сети"),
            ("В РАЗРАБОТКЕ", "12", "◐", TEAL, "прототип · ИС · пилот"),
            ("ПЛАНИРУЕТСЯ", "3", "○", AMBER, "объём готов, запуск позже"),
            ("ОТКРЫТЫЕ ИССЛЕД.", "5", "◆", VIOLET, "из 14 в Научном хабе"),
        ],
        "research": [
            ("Реверс UAP", "описат. результаты"),
            ("Плазма крови", "доступно"),
            ("Агроисследование", "план · без результатов"),
            ("Дрожжи (S. cerevisiae)", "доступно"),
            ("Сенсорная матрица QTDSA", "доступно"),
            ("+ 9 закрытых исследований", "не называются"),
        ],
        "planned": ["ASRPshop", "ASRP Market /stock", "Краудфандинг Inspira-X"],
        "foot": "Разработка — не готовый продукт. Исследования — по Научному хабу ASRP, проверено 2026-12-26.",
    },
}
LIVE = ["Arcanum12th_BOT", "ASRP.media", "ASRP.science", "asrp.tech"]
ACTIVE = ["Arcanum12th.education", "YouTube @ASRPtech", "ASRP.art", "ASRP.drift (PlayOne)",
          "GFS", "GMS", "Body Food System", "Inspira-X",
          "ASRP.dance", "ASRP.fashion", "DAAT Crystal", "ASRP.exchange · Market"]


def maturity(lang):
    c = MATURITY[lang]
    W, H = 1200, 600
    o = [svg_open(W, H, c["title"], c["desc"])]
    o.append(text(24, 46, c["title"], 26, INK, "start", 700, 0, 860))
    o.append(text(24, 72, c["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, 280))
    gap, x0, y0 = 12, 20, 94
    cw = (W - 2 * x0 - 3 * gap) / 4
    ch = H - y0 - 50
    inner = cw - 36
    active = [n.replace("(forecasting system)", "(прогнозирование)") if lang == "ru" else n for n in ACTIVE]
    lists = [[(n, None) for n in LIVE], [(n, None) for n in active],
             [(n, None) for n in c["planned"]], c["research"]]
    for i, (name, count, mark, col, hint) in enumerate(c["cols"]):
        x = x0 + i * (cw + gap)
        o.append("<rect x='%.1f' y='%d' width='%.1f' height='%d' rx='%d' fill='%s' stroke='%s'/>"
                 % (x, y0, cw, ch, RADIUS, PANEL, LINE))
        o.append("<rect x='%.1f' y='%d' width='%.1f' height='5' rx='2.5' fill='%s'/>" % (x + 18, y0 + 14, cw - 36, col))
        o.append(text("%.1f" % (x + 12), y0 + 47, "%s %s · %s" % (mark, name, count), FS_MIN, col, "start", 800, 0, cw - 20))
        o.append(text("%.1f" % (x + 18), y0 + 69, hint, FS_SMALL, MUTED, "start", 400, 0, inner))
        o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s'/>" % (x + 18, y0 + 84, x + cw - 18, y0 + 84, LINE))
        y = y0 + 110
        for item, subline in lists[i]:
            o.append("<circle cx='%.1f' cy='%.1f' r='3' fill='%s'/>" % (x + 20, y - 5, col))
            for k, ln in enumerate(wrap(item, FS_KICKER, cw - 38, True)):
                if k:
                    y += 22
                o.append(text("%.1f" % (x + 28), y, ln, FS_KICKER, INK, "start", 600, 0, cw - 38))
            if subline:
                o.append(text("%.1f" % (x + 28), y + 18, subline, FS_SMALL, MUTED, "start", 400, 0, cw - 38))
                y += 49
            else:
                y += 29
        if y - 20 > y0 + ch:
            raise SystemExit("column %d overflows its card" % i)
    o.append(text(24, H - 20, c["foot"], FS_SMALL, MUTED, "start", 400, 0, W - 48))
    o.append("</svg>\n")
    return "\n".join(o)


# --- ecosystem flow --------------------------------------------------------------------------
# Statuses are the project's own labels (docs/ECOSYSTEM.md, docs/FUNDING.md). Solid arrow = flow
# that runs today, dashed arrow = target; the line style is explained in the legend in words.
FLOW = {
    "en": {
        "title": "How the pieces fit",
        "desc": ("Flow diagram with a text status in every box. Education and audience (Telegram bot: live; "
                 "Arcanum12th courses: pilot) sends data and attention to R&D and deep tech (studies, patent "
                 "applications: in development), which sends results to Science and media (papers, open repos, "
                 "ASRP.media: live). Dashed target arrows: trust and reach from Science and media to Commerce "
                 "(B2B / B2G, products, licensing: planned) and revenue from Commerce back to R&D. Funding "
                 "(patrons: active, stated; grants: targets, none awarded; investors: information only) flows into R&D."),
        "sub": "The project's own model. Every box states its status in words.",
        "tag": "ASRP · ECOSYSTEM",
        # statuses use the shared figure grammar (diagrams_core.GLYPH): glyph + word, dashed card = planned
        "boxes": [
            ("Education and audience", ["Telegram bot · school"], [("live", "live · bot"), ("dev", "pilot · courses")]),
            ("R&D and deep tech", ["studies", "patent applications"], [("dev", "in development")]),
            ("Science and media", ["papers · open repositories", "ASRP.media"], [("live", "live")]),
            ("Commerce", ["B2B / B2G · products", "licensing"], [("plan", "planned")]),
        ],
        "fund": ("Funding", [("live", "active (stated) · patrons"), ("plan", "targets, none awarded · grants"),
                             ("dev", "information only · investors")]),
        "edges": ["data + attention", "results", "trust + reach (target)", "revenue (target)", "funding"],
        "legend": ["solid: runs today", "dashed: target, not closed"],
        "glegend": [("glyph", "live", "live / active (stated)"), ("glyph", "dev", "in development / pilot / open"),
                    ("glyph", "plan", "planned / target (dashed card)")],
    },
    "ru": {
        "title": "Как связаны части",
        "desc": ("Схема потоков, в каждом блоке статус написан словами. Образование и аудитория (Telegram-бот: "
                 "работает; курсы Arcanum12th: пилот) передаёт данные и внимание в R&D и deep tech "
                 "(исследования, патентные заявки: в разработке), оттуда результаты идут в Науку и медиа "
                 "(статьи, открытые репозитории, ASRP.media: работает). Пунктирные целевые стрелки: доверие и "
                 "охват от Науки и медиа к Коммерции (B2B / B2G, продукты, лицензирование: планируется) и "
                 "выручка от Коммерции обратно в R&D. Финансирование (меценаты: активно, заявлено; гранты: цели, не присуждены; "
                 "инвесторы: только информация) поступает в R&D."),
        "sub": "Модель самого проекта. В каждом блоке статус написан словами.",
        "tag": "ASRP · ЭКОСИСТЕМА",
        "boxes": [
            ("Образование и аудитория", ["Telegram-бот · школа"], [("live", "работает · бот"), ("dev", "пилот · курсы")]),
            ("R&D и deep tech", ["исследования", "патентные заявки"], [("dev", "в разработке")]),
            ("Наука и медиа", ["статьи · репозитории", "ASRP.media"], [("live", "работает")]),
            ("Коммерция", ["B2B / B2G · продукты", "лицензирование"], [("plan", "планируется")]),
        ],
        "fund": ("Финансирование", [("live", "активно (заявлено) · меценаты"), ("plan", "цели, не присуждены · гранты"),
                                    ("dev", "только информация · инвесторы")]),
        "edges": ["данные+внимание", "результаты", "доверие+охват (цель)", "выручка (цель)", "финансы"],
        "legend": ["сплошная: работает сегодня", "пунктир: цель, не замкнуто"],
        "glegend": [("glyph", "live", "работает / активно (заявлено)"),
                    ("glyph", "dev", "в разработке / пилот / открыто"), ("glyph", "plan", "план / цель (пунктир)")],
    },
}


class _Sink:
    """Minimal canvas stand-in so diagrams_core.glyph / legend_row can draw into a fragment list."""
    def __init__(self, o=None):
        self.o = [] if o is None else o

    def add(self, frag):
        self.o.append(frag)


def status_rows(x, y, rows, width, size=FS_MIN, lead=24):
    """Shared status grammar: glyph + bold word (wrapped under itself). Returns (fragments, next baseline)."""
    s = _Sink()
    for kind, word in rows:
        col = core.GLYPH[kind][1] if core.GLYPH[kind][0] != "dash" else MUTED
        core.glyph(s, kind, x, y)
        for ln in wrap(word, size, width - core.GW, True):
            s.add(text(x + core.GW, y, ln, size, col, "start", 800))
            y += lead
    return s.o, y


def status_stroke(rows):
    col, dashed = core.stroke_of(rows[0][0])
    return col, (" stroke-dasharray='7 5'" if dashed else "")


def flow(lang):
    c = FLOW[lang]
    W, H = 1200, 490
    o = [svg_open(W, H, c["title"], c["desc"])]
    o.append("<defs><marker id='as' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='8' markerHeight='8' orient='auto'>"
             "<path d='M0,0 L10,5 L0,10z' fill='%s'/></marker><marker id='ad' viewBox='0 0 10 10' refX='9' refY='5' "
             "markerWidth='8' markerHeight='8' orient='auto'><path d='M0,0 L10,5 L0,10z' fill='%s'/></marker></defs>"
             % (TEAL, AMBER))
    o.append(text(24, 46, c["title"], 26, INK, "start", 700, 0, 700))
    o.append(text(24, 72, c["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 46, c["tag"], FS_KICKER, TEAL, "end", 700, 2, 280))
    bw, gap, x0, y0 = 256, 38, 31, 128
    xs = [x0 + i * (bw + gap) for i in range(4)]
    bh = max(136, max(status_rows(0, 60 + 24 * len(body), stat, bw - 32)[1] - 24 + 20 for _, body, stat in c["boxes"]))
    for i, (title, body, stat) in enumerate(c["boxes"]):
        x = xs[i]
        col, dash = status_stroke(stat)
        o.append("<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' stroke='%s' stroke-width='1.6'%s/>"
                 % (x, y0, bw, bh, RADIUS, PANEL, col, dash))
        o.append(text(x + 14, y0 + 34, title, 15, INK, "start", 700, 0, bw - 26))
        y = y0 + 60
        for line in body:
            o.append(text(x + 16, y, line, FS_SMALL, MUTED, "start", 400, 0, bw - 28))
            y += 24
        f, y = status_rows(x + 16, y, stat, bw - 32)
        o += f
    ym = y0 + bh / 2
    for i in range(3):
        xa, xb = xs[i] + bw + 4, xs[i + 1] - 5
        dashed = i == 2
        label = c["edges"][i]
        fit(label, FS_SMALL, 200)
        if dashed:
            o.append("<line x1='%d' y1='%.0f' x2='%d' y2='%.0f' stroke='%s' stroke-width='2.2' stroke-dasharray='7 6' "
                     "marker-end='url(#ad)'><animate attributeName='stroke-dashoffset' from='26' to='0' dur='1.6s' "
                     "repeatCount='indefinite'/></line>" % (xa, ym, xb, ym, AMBER))
        else:
            o.append("<line x1='%d' y1='%.0f' x2='%d' y2='%.0f' stroke='%s' stroke-width='2.2' marker-end='url(#as)'/>"
                     % (xa, ym, xb, ym, TEAL))
        o.append(text("%.0f" % ((xa + xb) / 2), y0 - 14, label, FS_SMALL, AMBER if dashed else INK, "middle", 600))
        o.append("<line x1='%.0f' y1='%d' x2='%.0f' y2='%.0f' stroke='%s' stroke-opacity='0.6'/>"
                 % ((xa + xb) / 2, y0 - 8, (xa + xb) / 2, ym - 6, LINE))
    # funding box under the first column, elbow arrow into R&D
    title, stat = c["fund"]
    fx, fy = xs[0], y0 + bh + 44
    fh = status_rows(0, 58, stat, bw - 32)[1] - 24 + 20
    o.append("<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' stroke='%s' stroke-width='1.6'/>"
             % (fx, fy, bw, fh, RADIUS, PANEL, MUTED))
    o.append(text(fx + 16, fy + 32, title, 15, INK, "start", 700, 0, bw - 28))
    f, y = status_rows(fx + 16, fy + 58, stat, bw - 32)
    o += f
    bx_in = xs[1] + 100
    yf = fy + 46
    o.append("<path d='M%d,%d H%d V%d' fill='none' stroke='%s' stroke-width='2.2' marker-end='url(#as)'/>"
             % (fx + bw + 4, yf, bx_in, y0 + bh + 6, TEAL))
    o.append(text(fx + bw + 12, yf - 10, c["edges"][4], FS_SMALL, INK, "start", 600, 0, bx_in - fx - bw - 8))
    # revenue (target): Commerce back to R&D
    rx_out, rx_in, yr = xs[3] + bw / 2, xs[1] + bw - 70, y0 + bh + 78
    o.append("<path d='M%.0f,%d V%d H%d V%d' fill='none' stroke='%s' stroke-width='2.2' stroke-dasharray='7 6' "
             "marker-end='url(#ad)'><animate attributeName='stroke-dashoffset' from='26' to='0' dur='1.6s' "
             "repeatCount='indefinite'/></path>" % (rx_out, y0 + bh + 4, yr, rx_in, y0 + bh + 6, AMBER))
    o.append(text("%.0f" % ((rx_out + rx_in) / 2), yr - 10, c["edges"][3], FS_SMALL, AMBER, "middle", 600, 0, 300))
    # legend, in words: status glyphs on the last line, arrows above it
    gl = _Sink(o)
    core.legend_row(gl, xs[1] + 40, H - 28, c["glegend"], W - xs[1] - 64)
    lx, ly = xs[1] + 40, H - 60
    o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='2.2' marker-end='url(#as)'/>"
             % (lx, ly - 4, lx + 44, ly - 4, TEAL))
    o.append(text(lx + 54, ly, c["legend"][0], FS_SMALL, MUTED, "start", 400, 0, 300))
    lx2 = lx + 54 + text_width(c["legend"][0], FS_SMALL) + 36
    o.append("<line x1='%.0f' y1='%d' x2='%.0f' y2='%d' stroke='%s' stroke-width='2.2' stroke-dasharray='7 6' "
             "marker-end='url(#ad)'/>" % (lx2, ly - 4, lx2 + 44, ly - 4, AMBER))
    o.append(text("%.0f" % (lx2 + 54), ly, c["legend"][1], FS_SMALL, MUTED, "start", 400, 0, W - lx2 - 80))
    o.append("</svg>\n")
    return "\n".join(o)



# --- icons -----------------------------------------------------------------------------------
def icon(col, body, title):
    return ("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 64 64\" width=\"64\" height=\"64\" role=\"img\">\n"
            "<title>%s</title>\n<desc>Navigation icon: %s.</desc>\n<rect x=\"2\" y=\"2\" width=\"60\" height=\"60\" rx=\"%d\" fill=\"%s\" "
            "stroke=\"%s\" stroke-width=\"3\"/>\n<g fill='none' stroke='%s' stroke-width='2.6' stroke-linecap='round' "
            "stroke-linejoin='round'>%s</g>\n</svg>\n" % (title, title, RADIUS, BG1, col, col, body))


ICONS = {
    "ecosystem": (TEAL, "<circle cx='32' cy='32' r='6'/><circle cx='32' cy='14' r='4'/><circle cx='48' cy='41' r='4'/>"
                        "<circle cx='16' cy='41' r='4'/><path d='M32 26V18M37 35l8 4M27 35l-8 4'/>", "ecosystem"),
    "research": (GREEN, "<path d='M26 14h12M28 14v14L18 46a3 3 0 0 0 3 4h22a3 3 0 0 0 3-4L36 28V14'/><path d='M23 40h18'/>",
                 "research and patent applications"),
    "team": (BLUE, "<circle cx='24' cy='25' r='6'/><circle cx='42' cy='27' r='5'/><path d='M12 48c1-8 6-12 12-12s11 4 12 12"
                   "M38 38c7-1 12 3 13 10'/>", "team"),
    "legal": (TEAL, "<path d='M32 14v36M22 50h20M16 22h32M16 22l-6 14h12zM48 22l-6 14h12z'/>", "legal entities"),
    "money": (TEAL, "<circle cx='32' cy='32' r='17'/><path d='M38 25c-2-3-12-3-12 2s12 3 12 9-10 5-13 2M32 19v26'/>",
              "paths to money"),
    "products": (AMBER, "<path d='M32 12l18 9v22l-18 9-18-9V21z'/><path d='M14 21l18 9 18-9M32 30v22'/>", "products"),
    "track": (GREEN, "<circle cx='32' cy='32' r='18'/><path d='M23 33l6 6 12-14'/>", "track record"),
    "outreach": (VIOLET, "<circle cx='32' cy='36' r='4'/><path d='M22 26a14 14 0 0 1 20 0M15 19a24 24 0 0 1 34 0M32 40v10'/>",
                 "outreach"),
    "funding": (VIOLET, "<path d='M32 49S13 38 13 25a9 9 0 0 1 19-4 9 9 0 0 1 19 4c0 13-19 24-19 24z'/>", "funding"),
    "media": (VIOLET, "<rect x='12' y='17' width='40' height='28' rx='5'/><path d='M28 25v12l10-6z'/><path d='M24 51h16'/>",
              "media and channels"),
    "markets": (TEAL, "<circle cx='32' cy='32' r='18'/><circle cx='32' cy='32' r='10'/><circle cx='32' cy='32' r='2.5'/>",
                "target markets"),
    "roadmap": (AMBER, "<path d='M18 52V12M18 14h26l-6 8 6 8H18'/>", "roadmap"),
    "terms": (BLUE, "<path d='M20 12h18l8 8v32H20z'/><path d='M38 12v8h8M26 30h14M26 37h14M26 44h9'/>", "contacts and terms"),
    "graph": (TEAL, "<circle cx='18' cy='20' r='5'/><circle cx='46' cy='18' r='5'/><circle cx='22' cy='46' r='5'/>"
                    "<circle cx='46' cy='44' r='5'/><path d='M23 20h18M19 25l2 16M27 46h14M46 23v16M22 24l20 17'/>",
              "interactive graph"),
    "whitepaper": (GREEN, "<path d='M16 14h14a6 6 0 0 1 2 4 6 6 0 0 1 2-4h14v34H34a4 4 0 0 0-2 2 4 4 0 0 0-2-2H16z'/>"
                          "<path d='M32 18v30'/>", "whitepapers"),
    "report": (AMBER, "<rect x='16' y='14' width='32' height='38' rx='4'/><path d='M25 14v-3h14v3M23 28l4 4 7-8M23 42h18M38 28h4'/>",
               "verification report"),
    "compass": (TEAL, "<circle cx='32' cy='32' r='18'/><path d='M39 25l-4 10-10 4 4-10z'/>", "first time here"),
    "school": (TEAL, "<path d='M32 17l21 9-21 9-21-9z'/><path d='M20 31v10c0 3 6 6 12 6s12-3 12-6V31M53 26v12'/>", "school"),
    "network": (VIOLET, "<path d='M42 38a14 14 0 1 1-14-20 11 11 0 0 0 14 20z'/><circle cx='44' cy='20' r='3'/><circle cx='51' cy='30' r='2.5'/>"
                        "<path d='M46 22.5l3.5 5.5'/>", "dreams and forecasts"),
    "chip": (GREEN, "<rect x='20' y='20' width='24' height='24' rx='4'/><rect x='28' y='28' width='8' height='8' rx='2'/>"
                    "<path d='M26 20v-7M38 20v-7M26 51v-7M38 51v-7M20 26h-7M20 38h-7M51 26h-7M51 38h-7'/>", "technology and AI"),
    "archive": (MUTED, "<rect x='12' y='14' width='40' height='11' rx='3'/><path d='M16 25v25h32V25M26 34h12'/>", "archive"),
}


def main():
    for lang in ("en", "ru"):
        # the README header (docs/assets/banner/hero-banner*) is built by tools/build_header.py
        write("docs/assets/infographics/maturity-map.%s.svg" % lang, maturity(lang))
        write("docs/assets/infographics/ecosystem-flow.%s.svg" % lang, flow(lang))
    for name, (col, body, title) in ICONS.items():
        write("docs/assets/icons/%s.svg" % name, icon(col, body, title))
    from valuation_visuals import write_all as write_valuation  # noqa: E402  (same tools/ dir)
    write_valuation()
    # static money-engine figures (the interactive app in docs/assets/interactive/ is not rebuilt here)
    import money_engine_v2  # noqa: E402
    import financial_flow_svg  # noqa: E402
    money_engine_v2.write_static_svgs()
    financial_flow_svg.build()


if __name__ == "__main__":
    main()
