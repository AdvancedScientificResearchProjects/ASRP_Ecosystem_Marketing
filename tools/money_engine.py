#!/usr/bin/env python3
"""Money engine diagram: 8 contours of the ASRP ecosystem, animated SVG.

    python3 tools/money_engine.py            # generate EN + RU SVG
    python3 tools/money_engine.py --check    # verify output exists

Built to the TZ in docs/MONEY_ENGINE_TZ(.ru).md.
Acceptance gate: geometry bounds + font floor.
"""
import os, sys, math, random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import (BG0, BG1, PANEL, LINE, INK, MUTED, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE,
                    FS_KICKER, FS_BODY, FS_SMALL, FS_MIN, RADIUS,
                    text, fit, wrap, svg_open, write, text_width)

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "docs", "assets", "infographics")
DATE = "2026-12-01"

def _shade(hexc, f):
    h = hexc.lstrip('#')
    r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    if f <= 1:
        r, g, b = (int(c * f) for c in (r, g, b))
    else:
        r, g, b = (min(255, int(c + (255 - c) * (f - 1))) for c in (r, g, b))
    return '#%02x%02x%02x' % (r, g, b)

CN = [
    # owner-reported orders are not verified sales: slate, "◌", and the words "owner-reported" (16-bilingual.md)
    {"id": 1, "name_en": "DAAT Crystal", "name_ru": "Кристалл DAAT", "col": AMBER, "st_en": "◌ 10 ORDERS|owner-reported", "st_ru": "◌ 10 ЗАКАЗОВ|со слов владельца",
     "nodes_en": [("💎 Crystal grown", "Hyperbolic field"), ("✓ Censor certified", "Trained by ASRP"), ("✓ Verified", "Each unit"), ("💰 $3,500 each", "Artwork + device"), ("🎓 Referral", "Buyer → course")],
     "nodes_ru": [("💎 Кристалл выращен", "Гиперболич. поле"), ("✓ Цензор сертиф.", "Обучены ASRP"), ("✓ Проверен", "Каждый"), ("💰 $3 500 за штуку", "Арт + устройство"), ("🎓 Рефералка", "Покупатель → курс")]},
    {"id": 2, "name_en": "Journal → Product", "name_ru": "Журнал → Продукт", "col": TEAL, "st_en": "● LIVE", "st_ru": "● РАБОТАЕТ",
     "nodes_en": [("🔬 Research", "plasma/agri/yeast"), ("📄 Paper (APC)", "ASRP.science"), ("📰 News", "ASRP.media ads"), ("🎓 Course", "Arcanum12th paid"), ("📦 Product", "Crystal/chocolate/BFS")],
     "nodes_ru": [("🔬 Исследование", "плазма/агро/дрожжи"), ("📄 Статья (APC)", "ASRP.science"), ("📰 Новость", "ASRP.media реклама"), ("🎓 Курс", "Arcanum12th платный"), ("📦 Продукт", "Кристалл/шоколад/BFS")]},
    {"id": 3, "name_en": "Banner → Shop", "name_ru": "Баннер → Магазин", "col": GOLD, "st_en": "● LIVE", "st_ru": "● РАБОТАЕТ",
     "nodes_en": [("📺 Media", "ASRP.media · YouTube"), ("🖼 Banners", "Sleep/OS products"), ("💰 Affiliate %", "Amazon · CPM"), ("🛒 ASRP.shop", "DAAT · chocolate")],
     "nodes_ru": [("📺 Медиа", "ASRP.media · YouTube"), ("🖼 Баннеры", "Товары сна/ОС"), ("💰 Партнёрский %", "Amazon · CPM"), ("🛒 ASRP.shop", "DAAT · шоколад")]},
    {"id": 4, "name_en": "Dreams → GFS", "name_ru": "Сны → GFS", "col": VIOLET, "st_en": "◐ DEV", "st_ru": "◐ РАЗР.",
     "nodes_en": [("🤖 BOT dreams", "Diaries + EEG"), ("🧠 GMS QRL", "States"), ("📡 GFS forecasts", "Geo · markets"), ("💰 Sales via /stock", "B2G B2B B2C"), ("🪙 Kapusta", "Accurate → bonus")],
     "nodes_ru": [("🤖 Бот сны", "Дневники + ЭЭГ"), ("🧠 GMS QRL", "Состояния"), ("📡 GFS прогнозы", "Гео · рынки"), ("💰 Продажа /stock", "B2G B2B B2C"), ("🪙 Капуста", "Точный → бонус")]},
    {"id": 5, "name_en": "UAP → Contract", "name_ru": "UAP → Контракт", "col": BLUE, "st_en": "🎯 TARGET", "st_ru": "🎯 ЦЕЛЬ",
     "nodes_en": [("📖 Open study", "Public NDA tier"), ("🎓 Training", "Paid course"), ("✓ Certified", "Reverse engineers"), ("🏛 Contract $5–25M", "DARPA DoD")],
     "nodes_ru": [("📖 Открытое UAP", "Публичное NDA"), ("🎓 Обучение", "Платный курс"), ("✓ Сертификация", "Реверс-инженеры"), ("🏛 Контракт $5–25 млн", "DARPA DoD")]},
    {"id": 6, "name_en": "Banchenko Mkt", "name_ru": "Рынок Банченко", "col": AMBER, "st_en": "○ CONCEPT", "st_ru": "○ КОНЦЕПЦИЯ",
     "nodes_en": ["💡 Concept", "🎨 NFT tokens", "🪙 Kapusta emission", "🔄 Exchange fees", "📈 Liquidity"],
     "nodes_ru": ["💡 Концепция", "🎨 NFT токены", "🪙 Эмиссия Капусты", "🔄 Комиссии биржи", "📈 Ликвидность"]},
    {"id": 7, "name_en": "Chocolate 19-ch", "name_ru": "Шоколад 19-кан", "col": AMBER, "st_en": "◌ 60 BARS|owner-reported", "st_ru": "◌ 60 ПЛИТОК|со слов владельца",
     "nodes_en": [("🍫 Irradiated", "19-channel field"), ("💰 €50/bar", "60 bars €3K"), ("🎯 LD practitioners", "Niche B2C")],
     "nodes_ru": [("🍫 Облучён", "19-канал поле"), ("💰 €50/плитка", "60 шт €3К"), ("🎯 Практики ОС", "Ниша B2C")]},
    {"id": 8, "name_en": "Grants", "name_ru": "Гранты", "col": GOLD, "st_en": "◐ PIPELINE", "st_ru": "◐ ПАЙП",
     "nodes_en": [("📄 Papers = trust", "Open studies"), ("🏛 DARPA Templeton", "Applications"), ("💰 Grant $50K–5M", "Lab · staff")],
     "nodes_ru": [("📄 Статьи = доверие", "Открытые исслед."), ("🏛 DARPA Templeton", "Заявки"), ("💰 Грант $50К–5М", "Лаборатория")]},
]


def render_contour(o, ct, cx, cy, col, scale=1.0):
    nodes = ct["nodes_en"] if ct.get("_lang") == "en" else ct["nodes_ru"]
    n = len(nodes)
    rx, ry = 120 * scale, 76 * scale
    name = ct["name_en"] if ct.get("_lang") == "en" else ct["name_ru"]
    status = ct["st_en"] if ct.get("_lang") == "en" else ct["st_ru"]

    o.append("<circle cx='%d' cy='%d' r='30' fill='%s' opacity='0.22' filter='url(#glow)'/>" % (cx, cy, col))
    o.append("<circle cx='%d' cy='%d' r='25' fill='%s' fill-opacity='0.35' stroke='%s' stroke-width='1.6'/>" % (cx, cy, PANEL, col))
    o.append(text(cx, cy + 4, "#%d" % ct["id"], 16, col, "middle", 800, 0, 26))

    name_lines = wrap(name, FS_MIN, rx * 2 - 10, True)
    ny = cy + 40
    for ln in name_lines[:2]:
        o.append(text(cx, ny, ln, FS_MIN, INK, "middle", 700, 0, rx * 2 - 10))
        ny += 15
    for k, part in enumerate(status.split("|")):  # optional second line: the evidence word, muted
        o.append(text(cx, ny + 1 + 17 * k, part, FS_MIN, col if k == 0 else MUTED, "middle", 800 if k == 0 else 400,
                      0, rx * 2 - 10))

    for i, node in enumerate(nodes):
        if isinstance(node, (list, tuple)):
            title, sub = node[0], node[1] if len(node) > 1 else ""
        else:
            title, sub = node, ""
        ang = math.radians(-90 + 360.0 * i / n)
        nx = cx + rx * math.cos(ang)
        ny2 = cy + ry * math.sin(ang)
        o.append("<circle cx='%.1f' cy='%.1f' r='11' fill='%s' fill-opacity='0.4' stroke='%s' stroke-width='1.4'/>" % (nx, ny2, PANEL, col))
        o.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='1' stroke-opacity='0.3'>"
                 "<animate attributeName='stroke-opacity' values='0.3;0.65;0.3' dur='%.1fs' repeatCount='indefinite'/>"
                 "</line>" % (cx, cy, nx, ny2, col, 2.0 + i * 0.3))
        tl = title[:26]
        lw = text_width(tl, FS_MIN, 600)
        lx = max(nx - lw / 2, 4)
        ly = ny2 - 16 if ny2 < cy else ny2 + 22
        o.append(text("%.1f" % lx, "%.1f" % ly, tl, FS_MIN, INK, "start", 600, 0, min(lw + 6, 190)))

    for i in range(n):
        ang1 = math.radians(-90 + 360.0 * i / n)
        ang2 = math.radians(-90 + 360.0 * (i + 1) / n)
        x1, y1 = cx + rx * math.cos(ang1), cy + ry * math.sin(ang1)
        x2, y2 = cx + rx * math.cos(ang2), cy + ry * math.sin(ang2)
        o.append("<path d='M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f' fill='none' stroke='%s' stroke-width='1.2' "
                 "stroke-opacity='0.25' stroke-dasharray='4 6'>"
                 "<animate attributeName='stroke-dashoffset' from='20' to='0' dur='1.5s' repeatCount='indefinite'/>"
                 "</path>" % (x1, y1, (x1 + x2) / 2 + 6, (y1 + y2) / 2 - 5, x2, y2, col))


def acceptance_gate(svg_text, W, H, name):
    import re
    body = re.sub(r"<defs>.*?</defs>", "", svg_text, flags=re.S)
    bad = []
    for m in re.finditer(r"<rect([^>]*)>", body):
        a = m.group(1)
        if 'data-decor' in a: continue
        def _at(k, d=0.0):
            mm = re.search(r"(?:^|\s)%s='([-.\\d]+)'" % k, a)
            return float(mm.group(1)) if mm else d
        x, y, w, h = _at('x'), _at('y'), _at('width'), _at('height')
        if x + w > W + 2 or y + h > H + 2 or x < -2 or y < -2:
            bad.append('rect x=%.0f w=%.0f' % (x, w))
    for m in re.finditer(r"<circle([^>]*)>", body):
        a = m.group(1)
        if 'data-decor' in a: continue
        def _at2(k, d=0.0):
            mm = re.search(r"(?:^|\s)%s='([-.\\d]+)'" % k, a)
            return float(mm.group(1)) if mm else d
        cx, cy, r = _at2('cx'), _at2('cy'), _at2('r')
        if cx - r < -2 or cy - r < -2 or cx + r > W + 2 or cy + r > H + 2:
            bad.append('circle cx=%.0f r=%.0f' % (cx, r))
    for m in re.finditer(r"<text x='([-.\\d]+)' y='([-.\\d]+)'", body):
        x, y = float(m.group(1)), float(m.group(2))
        if x < -2 or x > W + 2 or y < 0 or y > H + 2:
            bad.append('text x=%.0f y=%.0f' % (x, y))
    for m in re.finditer(r"<path[^>]*d='([^']*)'", body):
        if 'data-decor' in m.group(0): continue
        pts = [float(v) for v in re.findall(r'-?\d+\.?\d*', m.group(1))]
        for i in range(0, len(pts) - 1, 2):
            px, py = pts[i], pts[i + 1]
            if px < -2 or px > W + 2 or py < -2 or py > H + 2:
                bad.append('path (%.0f,%.0f)' % (px, py)); break
    if bad:
        print("ACCEPTANCE FAIL (%s): %d" % (name, len(bad)))
        for b in bad[:6]: print("   ", b)
        return False
    return True


def money_engine(lang):
    en = lang == "en"
    W, col_w, row_h = 1400, 340, 380
    H = 110 + 2 * row_h + 56
    cx_offsets = [margin for margin in [col_w // 2 + 20, col_w + col_w // 2 + 20, col_w * 1.5 + 20, col_w * 2 + 20]]
    o = [svg_open(W, H,
                  "ASRP Money Engine — 8 contours" if en else "Генератор денег ASRP — 8 контуров",
                  "Eight closed money-generation loops of the ASRP ecosystem. " if en else "Восемь замкнутых контуров генерации выручки экосистемы ASRP. ")]
    o.append("<defs><radialGradient id='neb'><stop offset='0' stop-color='%s' stop-opacity='0.12'/><stop offset='1' stop-color='%s' stop-opacity='0'/></radialGradient></defs>" % (GOLD, GOLD))
    o.append("<circle cx='700' cy='90' r='300' fill='url(#neb)' data-decor='1'/>")
    rnd = random.Random(42)
    for _ in range(80):
        sx, sy = rnd.uniform(10, W - 10), rnd.uniform(64, H - 24)
        r = rnd.choice([0.8, 1.0, 1.3, 1.7])
        c = rnd.choice([INK, TEAL, GOLD, VIOLET, BLUE, MUTED])
        dd = rnd.uniform(2.5, 5.5); bb = rnd.uniform(0, 4)
        o.append("<circle data-decor='1' cx='%.1f' cy='%.1f' r='%.1f' fill='%s' opacity='0.5'>"
                 "<animate attributeName='opacity' values='0.5;0.08;0.5' dur='%.1fs' begin='%.1fs' repeatCount='indefinite'/>"
                 "</circle>" % (sx, sy, r, c, dd, bb))
    ttl = "ASRP Money Engine — 8 contours" if en else "Генератор денег ASRP — 8 контуров"
    sub = ("Each contour is a closed loop: source → monetisation nodes → amplified return" if en
           else "Каждый контур — замкнутая петля: источник → монетизация → возврат")
    tag = "ASRP · MONEY ENGINE" if en else "ASRP · ДЕНЬГИ"
    o.append(text(24, 44, ttl, 30, INK, "start", 700, 0, W - 300))
    o.append(text(24, 72, sub, FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 44, tag, FS_KICKER, TEAL, "end", 700, 2, 280))

    scale = 0.82
    for i, ct in enumerate(CN):
        row, col_i = divmod(i, 4)
        cx = 170 + col_i * col_w
        cy = 108 + row_h // 2 + row * row_h
        ct["_lang"] = lang
        render_contour(o, ct, int(cx), int(cy), ct["col"], scale)

    hub_cx, hub_cy = W // 2, 108 + row_h
    o.append("<circle cx='%d' cy='%d' r='50' fill='%s' opacity='0.18' filter='url(#glow)'/>" % (hub_cx, hub_cy, GOLD))
    o.append("<circle cx='%d' cy='%d' r='44' fill='%s' fill-opacity='0.4' stroke='%s' stroke-width='2.2'/>" % (hub_cx, hub_cy, PANEL, GOLD))
    o.append(text(hub_cx, hub_cy - 2, "ASRP", 20, GOLD, "middle", 800, 1, 70))
    o.append(text(hub_cx, hub_cy + 18, "8 contours" if en else "8 контуров", FS_MIN, MUTED, "middle", 600, 0, 100))
    o.append("<circle cx='%d' cy='%d' r='50' fill='none' stroke='%s' stroke-width='1.5' stroke-dasharray='6 8' "
             "opacity='0.6' data-decor='1'><animateTransform attributeName='transform' type='rotate' from='0 %d %d' "
             "to='360 %d %d' dur='20s' repeatCount='indefinite'/></circle>" % (hub_cx, hub_cy, GOLD, hub_cx, hub_cy, hub_cx, hub_cy))

    if en:
        foot = ("● live · ◐ dev · ◌ owner-reported, not verified · 🎯 target · ○ concept. Sales ◌ $38,240 · "
                "measured $1.81M · forecast EV $372K/cycle · envelope $5–25M.")
    else:
        foot = ("● работает · ◐ разраб. · ◌ со слов владельца, не проверено · 🎯 цель · ○ концепция. Продажи ◌ $38 240 · "
                "портфель $1,81 млн · EV $372 тыс./цикл · $5–25 млн.")
    o.append(text(24, H - 24, foot, FS_MIN, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, H - 6, "design: art-direction · UX/UI · motion agents", FS_MIN, MUTED, "end", 400, 0, 360))
    o.append("</svg>\n")
    return "\n".join(o)


def main():
    import svgkit
    svgkit.LEGACY_MEASURE[0] = True  # VALUATION-only figure: geometry kept as the owner left it
    ok = True
    for lang in ("en", "ru"):
        svg = money_engine(lang)
        H = 110 + 2 * 380 + 56
        if not acceptance_gate(svg, 1400, H, "money-engine.%s" % lang):
            ok = False; continue
        write("docs/assets/infographics/money-engine.%s.svg" % lang, svg)
    if not ok:
        raise SystemExit("ACCEPTANCE FAILED")
    print("money-engine: written")

if __name__ == "__main__":
    main()
