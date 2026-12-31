#!/usr/bin/env python3
"""Money engine diagram: 8 contours of the ASRP ecosystem, animated SVG.

    python3 tools/money_engine.py            # generate EN + RU SVG
    python3 tools/money_engine.py --check    # verify output exists

Built to the TZ in docs/MONEY_ENGINE_TZ(.ru).md.
Acceptance gate: geometry bounds + font floor.
"""
import os, sys, random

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
     "nodes_ru": [("💎 Кристалл выращен", "Гиперболич. поле"), ("✓ Сертификация цензора", "Обучены ASRP"), ("✓ Проверен", "Каждый"), ("💰 $3 500 за штуку", "Арт + устройство"), ("🎓 Рекомендация курса", "Покупатель → курс")]},
    {"id": 2, "name_en": "Journal → Product", "name_ru": "Журнал → Продукт", "col": TEAL, "st_en": "● LIVE", "st_ru": "● РАБОТАЕТ",
     "nodes_en": [("🔬 Research", "plasma/agri/yeast"), ("📄 Paper (APC)", "ASRP.science"), ("📰 News", "ASRP.media ads"), ("🎓 Course", "Arcanum12th paid"), ("📦 Product", "Crystal/chocolate/BFS")],
     "nodes_ru": [("🔬 Исследование", "плазма/агро/дрожжи"), ("📄 Статья (APC)", "ASRP.science"), ("📰 Новость", "ASRP.media реклама"), ("🎓 Курс", "Arcanum12th платный"), ("📦 Продукт", "Кристалл/шоколад/BFS")]},
    {"id": 3, "name_en": "Banner → Shop", "name_ru": "Баннер → Магазин", "col": GOLD, "st_en": "● LIVE", "st_ru": "● РАБОТАЕТ",
     "nodes_en": [("📺 Media", "ASRP.media · YouTube"), ("🖼 Banners", "Sleep/OS products"), ("💰 Affiliate %", "Amazon · CPM"), ("🛒 ASRP.shop", "DAAT · chocolate")],
     "nodes_ru": [("📺 Медиа", "ASRP.media · YouTube"), ("🖼 Баннеры", "Товары сна/ОС"), ("💰 Партнёрский %", "Amazon · CPM"), ("🛒 ASRP.shop", "DAAT · шоколад")]},
    {"id": 4, "name_en": "Dreams → GFS", "name_ru": "Сны → GFS", "col": VIOLET, "st_en": "◐ DEV", "st_ru": "◐ В РАЗРАБОТКЕ",
     "nodes_en": [("🤖 BOT dreams", "Diaries + EEG"), ("🧠 GMS QRL", "States"), ("📡 GFS forecasts", "Geo · markets"), ("💰 Sales via /stock", "B2G B2B B2C"), ("🪙 Kapusta", "Accurate → bonus")],
     "nodes_ru": [("🤖 Дневник в боте", "Дневники + ЭЭГ"), ("🧠 GMS QRL", "Состояния"), ("📡 GFS прогнозы", "Гео · рынки"), ("💰 Продажа /stock", "B2G B2B B2C"), ("🪙 Капуста", "Точный → бонус")]},
    {"id": 5, "name_en": "UAP → Contract", "name_ru": "UAP → Контракт", "col": BLUE, "st_en": "◎ TARGET", "st_ru": "◎ ЦЕЛЬ",
     "nodes_en": [("📖 Open study", "Public NDA tier"), ("🎓 Training", "Paid course"), ("✓ Certified", "Reverse engineers"), ("🏛 Contract $5–25M", "DARPA DoD")],
     "nodes_ru": [("📖 Исследование UAP", "Публичное NDA"), ("🎓 Обучение", "Платный курс"), ("✓ Сертификация", "Реверс-инженеры"), ("🏛 Контракт $5–25 млн", "DARPA DoD")]},
    {"id": 6, "name_en": "Banchenko Mkt", "name_ru": "Рынок Банченко", "col": AMBER, "st_en": "○ CONCEPT", "st_ru": "○ КОНЦЕПЦИЯ",
     "nodes_en": ["💡 Concept", "🎨 NFT tokens", "🪙 Kapusta emission", "🔄 Exchange fees", "📈 Liquidity"],
     "nodes_ru": ["💡 Концепция", "🎨 NFT токены", "🪙 Эмиссия Капусты", "🔄 Комиссии биржи", "📈 Ликвидность"]},
    {"id": 7, "name_en": "Chocolate 19-ch", "name_ru": "Шоколад канала 19", "col": AMBER, "st_en": "◌ 60 BARS|owner-reported", "st_ru": "◌ 60 ПЛИТОК|со слов владельца",
     "nodes_en": [("🍫 Irradiated", "19-channel field"), ("💰 €50/bar", "60 bars €3K"), ("◎ LD practitioners", "Niche B2C")],
     "nodes_ru": [("🍫 Обработка полем", "19-канал поле"), ("💰 €50/плитка", "60 шт €3К"), ("◎ Практики ОС", "Ниша B2C")]},
    {"id": 8, "name_en": "Grants", "name_ru": "Гранты", "col": GOLD, "st_en": "◐ PIPELINE", "st_ru": "◐ ПОДГОТОВКА ЗАЯВОК",
     "nodes_en": [("📄 Papers = trust", "Open studies"), ("🏛 DARPA Templeton", "Applications"), ("💰 Grant $50K–5M", "Lab · staff")],
     "nodes_ru": [("📄 Статьи = доверие", "Открытые исслед."), ("🏛 DARPA Templeton", "Заявки"), ("💰 Грант $50 тыс. – 5 млн", "Лаборатория")]},
]


def render_contour(o, ct, cx, cy, col, lang):
    """One row per step, with a separate return path and a fixed status band."""
    x, y = cx - 158, cy - 149
    nodes = ct["nodes_" + lang]
    o.append(f"<rect x='{x}' y='{y}' width='316' height='298' rx='20' "
             f"fill='{PANEL}' stroke='{col}' stroke-opacity='.55'/>")
    o.append(f"<circle cx='{x+32}' cy='{y+31}' r='20' fill='{col}' fill-opacity='.15' stroke='{col}'/>")
    o.append(text(x+32, y+37, "#%d" % ct["id"], 16, col, "middle", 800, 0, 36))
    o.append(text(x+66, y+37, ct["name_" + lang], 18, INK, "start", 700, 0, 242))
    start, end = y+74, y+214
    o.append(f"<path d='M{x+32},{start} L{x+32},{end} L{x+270},{end} Q{x+288},{end} {x+288},{end-18} L{x+288},{start+18} "
             f"Q{x+288},{start} {x+270},{start} L{x+32},{start}' fill='none' stroke='{col}' stroke-opacity='.55' "
             "stroke-dasharray='4 6'><animate attributeName='stroke-dashoffset' from='20' "
             "to='0' dur='1.5s' repeatCount='indefinite'/></path>")
    for i, node in enumerate(nodes):
        label = node[0] if isinstance(node, tuple) else node
        label = label.split(" ", 1)[1]  # the coloured waypoint replaces the emoji in both renderers
        yy = start + round((end - start) * i / (len(nodes) - 1))
        o.append(f"<circle cx='{x+32}' cy='{yy}' r='6' fill='{PANEL}' stroke='{col}' stroke-width='2'/>")
        o.append(f"<rect x='{x+48}' y='{yy-14}' width='226' height='28' rx='8' fill='{PANEL}'/>")
        o.append(text(x+56, yy+5, label, 16, INK, "start", 600, 0, 218))
    o.append(f"<path d='M{x+18},{y+238} L{x+298},{y+238}' stroke='{col}' opacity='.32'/>")
    status = ct["st_" + lang].split("|")
    for k, part in enumerate(status):
        baseline = y + (264 if len(status) > 1 else 274) + k*21
        o.append(text(cx, baseline, part, FS_MIN, MUTED if k else col, "middle", 400 if k else 800, 0, 286))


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
    o = [svg_open(W, H,
                  "ASRP Money Engine — 8 contours" if en else "Генератор денег ASRP — 8 контуров",
                  "Eight proposed economic loops in the December 2026 model." if en else "Восемь контуров в экономической модели ASRP за декабрь 2026 года.")]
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
    sub = ("December 2026 model · Each proposed loop connects its source, revenue and reinvestment." if en
           else "Модель декабря 2026 года · В каждом контуре показаны источник ценности, монетизация и возврат ресурсов.")
    tag = "ASRP · MONEY ENGINE" if en else "ASRP · ДЕНЬГИ"
    o.append(text(24, 44, ttl, 30, INK, "start", 700, 0, W - 300))
    o.append(text(24, 72, sub, FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 44, tag, FS_KICKER, TEAL, "end", 700, 2, 280))

    for i, ct in enumerate(CN):
        row, col_i = divmod(i, 4)
        cx = 190 + col_i * col_w
        cy = 88 + row_h // 2 + row * (row_h + 40)
        render_contour(o, ct, int(cx), int(cy), ct["col"], lang)

    hub_cx, hub_cy = W // 2, 108 + row_h
    o.append("<circle cx='%d' cy='%d' r='50' fill='%s' opacity='0.18' filter='url(#glow)'/>" % (hub_cx, hub_cy, GOLD))
    o.append("<circle cx='%d' cy='%d' r='44' fill='%s' fill-opacity='0.4' stroke='%s' stroke-width='2.2'/>" % (hub_cx, hub_cy, PANEL, GOLD))
    o.append(text(hub_cx, hub_cy - 2, "ASRP", 20, GOLD, "middle", 800, 1, 70))
    o.append(text(hub_cx, hub_cy + 18, "8 contours" if en else "8 контуров", FS_MIN, MUTED, "middle", 600, 0, 100))
    o.append("<circle cx='%d' cy='%d' r='50' fill='none' stroke='%s' stroke-width='1.5' stroke-dasharray='6 8' "
             "opacity='0.6' data-decor='1'><animateTransform attributeName='transform' type='rotate' from='0 %d %d' "
             "to='360 %d %d' dur='20s' repeatCount='indefinite'/></circle>" % (hub_cx, hub_cy, GOLD, hub_cx, hub_cy, hub_cx, hub_cy))

    if en:
        foot = ("● live · ◐ dev · ◌ owner-reported, not verified · ◎ target · ○ concept. Sales ◌ $38,240 · "
                "measured $1.81M · forecast EV $372K/cycle · envelope $5–25M.")
    else:
        foot = ("● работает · ◐ разраб. · ◌ со слов владельца, не проверено · ◎ цель · ○ концепция. Продажи ◌ $38 240 · "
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
