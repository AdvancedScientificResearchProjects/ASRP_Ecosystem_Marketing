#!/usr/bin/env python3
"""Comprehensive money-engine diagram: the full financial flow of the ASRP ecosystem.

    python3 tools/money_engine.py    # build EN + RU SVG (animated SMIL) + PNG twins

Shows ALL revenue contours in one living diagram:
  School → data → publication → news → banners → more students (loop)
  UAP → training → certification → defence contracts
  DAAT → censors → certification → store
  Chocolate → lucid dreaming practitioners
  Dreams → GMS → GFS → forecasts → Kapusta reward
  Media → banners → affiliate → store
  Grants → research → more publications
  NFT / Kapusta / ASRP.exchange token layer
"""
import os, sys, math, random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import (BG0, BG1, PANEL, LINE, INK, MUTED, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE,
                    FS_KICKER, FS_BODY, FS_SMALL, FS_MIN, RADIUS,
                    text, fit, wrap, svg_open, write, text_width)

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) 
OUT = os.path.join(OUT, "docs", "assets", "infographics")

def _shade(hexc, f):
    h = hexc.lstrip('#')
    r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    if f <= 1: r, g, b = (int(c*f) for c in (r, g, b))
    else: r, g, b = (min(255, int(c+(255-c)*(f-1))) for c in (r, g, b))
    return '#%02x%02x%02x' % (r, g, b)

_uid_n = [0]
def _uid():
    _uid_n[0] += 1
    return "me%d" % _uid_n[0]

W = 1500
M = 24
CARD_H = 52
CARD_W = 180

# — colours per revenue stream —
C_CRYS = GREEN      # DAAT Crystal
C_CHOC = GREEN      # Chocolate
C_JOUR = TEAL       # Journal/publications
C_MEDIA = BLUE      # Media/ads
C_SCHOOL = GOLD     # Education/courses
C_UAP = BLUE        # UAP/defence
C_GFS = VIOLET      # GFS forecasts
C_GRANT = GOLD      # Grants
C_NFT = AMBER       # NFT/Kapusta
C_BANNER = AMBER    # Banner affiliate
C_NEURO = TEAL      # Neuro-interface dealer

LANG_DATA = {
    "en": {
        "title": "ASRP Money Engine — the full financial flow",
        "sub": "Every revenue contour of the ecosystem, from source to monetisation and back",
        "tag": "MONEY ENGINE",
        "zones": {
            "sources": "SOURCES",
            "process": "PROCESSING (data → products)",
            "monetise": "MONETISATION",
            "feedback": "FEEDBACK"
        },
        "flow_labels": {
            "school_to_data": "students → neuro-data (EEG · GSR)",
            "data_to_pub": "data → scientific paper (APC paid)",
            "pub_to_news": "paper → news in ASRP.media",
            "news_to_banners": "news → banners (affiliate %)",
            "news_to_students": "news → new students (referral loop)",
            "course_to_cert": "course → certification (paid exam)",
            "cert_to_product": "certified censors → verify products",
            "product_to_store": "product → ASRP.shop sale",
            "store_to_revenue": "sale → revenue ($3,500/crystal)",
            "uap_to_training": "UAP study → engineer course",
            "training_to_contract": "certified → defence contract ($5–25M)",
            "dreams_to_gms": "dream data → GMS (QRL states)",
            "gms_to_gfs": "GMS → GFS forecast generation",
            "gfs_to_sale": "forecasts → /stock sale (B2G·B2B)",
            "choco_to_sale": "chocolate → €50/bar (60 sold)",
            "grants_to_research": "grants → fund research ($50K–5M)",
            "kapusta_reward": "accurate dream → Kapusta reward",
            "neuro_dealer": "neuro-interface → dealer commission",
        },
    },
    "ru": {
        "title": "Генератор денег ASRP — полный финансовый поток",
        "sub": "Каждый контур выручки экосистемы — от источника до монетизации и обратно",
        "tag": "ДЕНЬГИ",
        "zones": {
            "sources": "ИСТОЧНИКИ (создание ценности)",
            "process": "ОБРАБОТКА",
            "monetise": "МОНЕТИЗАЦИЯ",
            "feedback": "ОБРАТНАЯ СВЯЗЬ"
        },
        "flow_labels": {
            "school_to_data": "студенты → нейро-данные (ЭЭГ · КГР)",
            "data_to_pub": "данные → научная статья (APC)",
            "pub_to_news": "статья → новость в ASRP.media",
            "news_to_banners": "новость → баннеры (партнёрский %)",
            "news_to_students": "новость → новые студенты (рефералка)",
            "course_to_cert": "курс → сертификация (экзамен)",
            "cert_to_product": "сертиф. цензоры → проверка продуктов",
            "product_to_store": "продукт → ASRP.shop продажа",
            "store_to_revenue": "продажа → выручка ($3,500/кристалл)",
            "uap_to_training": "UAP → курс инженеров",
            "training_to_contract": "сертиф. → оборонный контракт ($5–25 млн)",
            "dreams_to_gms": "данные снов → GMS (QRL состояния)",
            "gms_to_gfs": "GMS → генерация прогнозов GFS",
            "gfs_to_sale": "прогнозы → /stock продажа (B2G·B2B)",
            "choco_to_sale": "шоколад → €50/плитка (60 продано)",
            "grants_to_research": "гранты → финансируют исследования",
            "kapusta_reward": "точный сон → награда Капустой",
            "neuro_dealer": "нейроинтерфейс → дилерская комиссия",
        },
    },
}

# Node layout: 4 columns × multiple rows
# Col 1 (x=24): SOURCES — School, UAP Study, Media, Dreams/BOT, Grants
# Col 2 (x=390): PROCESSING — Data collection, Certification, Publication, Product dev
# Col 3 (x=756): MONETISATION — Journal APC, Media ads, Store, Exchange, Contracts, Grants
# Col 4 (x=1122): PRODUCTS — Crystal, Chocolate, BFS, Inspira-X, NFT/Kapusta

def node_box(o, x, y, w, h, title, lines, col, status=None, icon=""):
    """Glass box with icon, title, body lines and optional status."""
    global _uid_n
    _uid_n[0] += 1
    gid = _uid()
    light = _shade(col, 1.4); dark = _shade(col, 0.5)
    o.append("<defs><linearGradient id='%s' x1='0' y1='0' x2='0' y2='1'>"
             "<stop offset='0' stop-color='%s'/><stop offset='1' stop-color='%s'/></linearGradient></defs>"
             % (gid, light, col))
    o.append("<rect x='%d' y='%d' width='%d' height='%d' rx='10' fill='url(#%s)' fill-opacity='0.18' stroke='%s' stroke-width='1.6'/>"
             % (x, y, w, h, gid, col))
    o.append("<rect x='%d' y='%d' width='%d' height='%d' rx='10' fill='#ffffff' opacity='0.06'/>"
             % (x+1, y+1, w-2, h*0.28))
    ty = y + 22
    icon_txt = (icon + " " + title) if icon else title
    for ln in wrap(icon_txt, FS_SMALL, w - 20, True)[:2]:
        o.append(text(x + 10, ty, ln, FS_SMALL, INK, "start", 700, 0, w - 20))
        ty += 17
    for body in lines:
        for bl in wrap(body, FS_MIN, w - 20):
            o.append(text(x + 10, ty, bl, FS_MIN, MUTED, "start", 400, 0, w - 20))
            ty += 16
    if status:
        o.append(text(x + 10, y + h - 8, status, FS_MIN, col, "start", 800, 0, w - 20))
    return (x, y, w, h)

def arrow_flow(o, x1, y1, x2, y2, col, label=None, dashed=True):
    label = None  # labels don't fit in gaps — nodes are self-descriptive
    mid = _uid()
    o.append("<defs><marker id='%s' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto'>"
             "<path d='M0,0 L10,5 L0,10z' fill='%s'/></marker></defs>" % (mid, col))
    d = " stroke-dasharray='5 5'" if dashed else ""
    o.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'%s marker-end='url(#%s)' opacity='0.7'>"
             "<animate attributeName='stroke-opacity' values='0.4;0.9;0.4' dur='2s' repeatCount='indefinite'/>"
             "</line>" % (x1, y1, x2, y2, col, d, mid))
    if label:
        mx, my = (x1+x2)/2, (y1+y2)/2
        o.append(text("%.1f" % mx, "%.1f" % (my - 6), label, FS_MIN, col, "middle", 600, 0, min(abs(x2-x1)+60, 250)))


def money_engine(lang):
    L = LANG_DATA[lang]
    en = lang == "en"
    H = 1080

    ttl = L["title"]
    dsc = ttl + ". " + L["sub"]
    o = [svg_open(W, H, ttl, dsc)]

    # Atmosphere
    o.append("<defs><radialGradient id='neb1'><stop offset='0' stop-color='%s' stop-opacity='0.1'/><stop offset='1' stop-color='%s' stop-opacity='0'/></radialGradient></defs>" % (GOLD, GOLD))
    o.append("<circle cx='%d' cy='200' r='350' fill='url(#neb1)' data-decor='1'/>" % (W//2))
    rnd = random.Random(42)
    for _ in range(80):
        sx, sy = rnd.uniform(10, W-10), rnd.uniform(60, H-30)
        r = rnd.choice([0.8, 1.0, 1.3, 1.7])
        c = rnd.choice([INK, TEAL, GOLD, VIOLET, BLUE])
        dd = rnd.uniform(2.5, 5.5); bb = rnd.uniform(0, 4)
        o.append("<circle data-decor='1' cx='%.1f' cy='%.1f' r='%.1f' fill='%s' opacity='0.4'>"
                 "<animate attributeName='opacity' values='0.4;0.06;0.4' dur='%.1fs' begin='%.1fs' repeatCount='indefinite'/>"
                 "</circle>" % (sx, sy, r, c, dd, bb))

    o.append(text(24, 44, L["title"], 30, INK, "start", 700, 0, W - 320))
    o.append(text(24, 72, L["sub"], FS_KICKER, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, 44, L["tag"], FS_KICKER, GOLD, "end", 700, 2, 250))

    # Zone headers
    zh_y = 100
    zones = [(M+20, L["zones"]["sources"], GREEN),
             (M+380, L["zones"]["process"], TEAL),
             (M+740, L["zones"]["monetise"], GOLD),
             (M+1100, L["zones"]["feedback"], VIOLET)]
    for zx, zl, zc in zones:
        o.append(text(zx, zh_y, zl, FS_SMALL, zc, "start", 800, 1, 360))
    for zx in (M+360, M+720, M+1080):
        o.append("<line x1='%d' y1='110' x2='%d' y2='%d' stroke='%s' stroke-opacity='0.12' stroke-width='1'/>" % (zx, zx, H-40, LINE))

    # ====== COLUMN 1: SOURCES ======
    col1_x = M + 10
    nw = 340
    y = 120

    fl = L["flow_labels"]

    # School
    school = node_box(o, col1_x, y, nw, 72,
                      "🎓 Arcanum12th School" if en else "🎓 Школа Arcanum12th",
                      ["Extrasensory · Dream art · Bodybuilding · UAP" if en else "Экстрасенсорика · Искусство снов · Бодибилдинг · UAP"],
                      C_SCHOOL, "● LIVE · 8 open articles", "🎓")
    y += 82

    # UAP
    uap = node_box(o, col1_x, y, nw, 58,
                   "📖 UAP Reverse Engineering" if en else "📖 Реверс UAP",
                   ["Public repo · NDA tier"],
                   C_UAP, "● OPEN", "📖")
    y += 68

    # Dreams/BOT
    bot = node_box(o, col1_x, y, nw, 58,
                   "🤖 Arcanum12th_BOT" if en else "🤖 Бот Arcanum12th",
                   ["Dream diaries + biosensor feed"],
                   C_GFS, "● LIVE", "🤖")
    y += 68

    # Grants
    grants = node_box(o, col1_x, y, nw, 58,
                      "🏛 DARPA · Templeton · FQxI · NSF" if en else "🏛 DARPA · Templeton · FQxI · NSF",
                      ["Applications in pipeline"],
                      C_GRANT, "◐ PIPELINE", "🏛")
    y += 68

    # Media
    media = node_box(o, col1_x, y, nw, 58,
                     "📺 ASRP.media · YouTube · TikTok" if en else "📺 ASRP.media · YouTube · TikTok",
                     ["CPM/CPC · affiliate banners"],
                     C_MEDIA, "● LIVE", "📺")

    # ====== COLUMN 2: PROCESSING ======
    col2_x = M + 370
    y2 = 120

    # Neuro-data collection
    neuro = node_box(o, col2_x, y2, nw, 72,
                     "📡 Neuro-data collection" if en else "📡 Сбор нейро-данных",
                     ["EEG · GSR · ANS ·Inspira-X pneumograph" if en else "ЭЭГ · КГР · ВНС · Inspira-X пневмограф",
                      fl["neuro_dealer"]],
                     C_NEURO, "● DURING COURSES", "📡")
    y2 += 82

    # Certification
    cert = node_box(o, col2_x, y2, nw, 58,
                    "✓ Certification (censors, engineers)" if en else "✓ Сертификация (цензоры, инженеры)",
                    ["Paid exam → certified status"],
                    C_SCHOOL, "● ACTIVE", "✓")
    y2 += 68

    # Publication
    pub = node_box(o, col2_x, y2, nw, 58,
                   "📄 Scientific publication" if en else "📄 Научная публикация",
                   ["ASRP.science · ResearchGate · journals"],
                   C_JOUR, "● 8 canonical + ongoing", "📄")
    y2 += 68

    # Product development
    prod_dev = node_box(o, col2_x, y2, nw, 72,
                        "⚙ Product development" if en else "⚙ Разработка продуктов",
                        ["DAAT Crystal · Chocolate 19-ch · BFS · Inspira-X"],
                        C_CRYS, "● ACTIVE", "⚙")
    y2 += 82

    # GMS/GFS
    gms = node_box(o, col2_x, y2, nw, 58,
                   "🧠 GMS → GFS" if en else "🧠 GMS → GFS",
                   ["Dream data → forecasting engine"],
                   C_GFS, "◐ DEV", "🧠")

    # ====== COLUMN 3: MONETISATION ======
    col3_x = M + 730
    y3 = 120

    # ASRP.science revenue
    jour_rev = node_box(o, col3_x, y3, nw, 58,
                        "💰 ASRP.science revenue" if en else "💰 Доход ASRP.science",
                        ["APC · subscriptions · institutional"],
                        C_JOUR, "● LIVE", "💰")
    y3 += 68

    # Media revenue
    media_rev = node_box(o, col3_x, y3, nw, 72,
                         "💰 Media revenue" if en else "💰 Доход медиа",
                         ["CPM/CPC · Amazon affiliate % · partner banners" if en else "CPM/CPC · Amazon % · партнёрские баннеры",
                          "Banners → ASRP.shop + partner products"],
                         C_MEDIA, "● LIVE", "💰")
    y3 += 82

    # Course revenue
    course_rev = node_box(o, col3_x, y3, nw, 58,
                          "💰 Course revenue" if en else "💰 Доход курсов",
                          ["Arcanum12th · certification fees"],
                          C_SCHOOL, "● LIVE", "💰")
    y3 += 68

    # ASRP.shop
    shop = node_box(o, col3_x, y3, nw, 72,
                    "💰 ASRP.shop / ASRP.market" if en else "💰 ASRP.shop / ASRP.market",
                    ["DAAT Crystal $3,500 · chocolate €50 · BFS",
                     "Certified products · artefacts"],
                    C_CRYS, "◐ BUILDING", "💰")
    y3 += 82

    # Defence contracts
    defence = node_box(o, col3_x, y3, nw, 58,
                       "💰 Defence contracts" if en else "💰 Оборонные контракты",
                       ["DARPA · DoD primes · $5–25M envelope"],
                       C_UAP, "🎯 TARGET", "💰")
    y3 += 68

    # GFS forecast sales
    gfs_rev = node_box(o, col3_x, y3, nw, 58,
                       "💰 GFS forecast sales" if en else "💰 Продажа прогнозов GFS",
                       ["/stock · B2G · B2B · Kapusta rewards"],
                       C_GFS, "◐ DEV", "💰")
    y3 += 68

    # NFT / Kapusta
    nft = node_box(o, col3_x, y3, nw, 72,
                   "🪙 Kapusta · NFT · ASRP.exchange" if en else "🪙 Капуста · NFT · ASRP.exchange",
                   ["Token fees · emission · NFT publications",
                     "4 business models (2023 paper)"],
                   C_NFT, "○ CONCEPT", "🪙")

    # ====== COLUMN 4: FEEDBACK ======
    col4_x = M + 1095
    y4 = 120

    feedback = node_box(o, col4_x, y4, nw, 96,
                        "🔄 REINVEST FEEDBACK" if en else "🔄 РЕИНВЕСТ",
                        ["Revenue → new research → publications →\nmore content → more students → more revenue" if en else
                         "Выручка → исследования → публикации →\nбольше контента → больше студентов → больше выручки",
                         "Each loop closes and scales" if en else "Каждый контур замкнут и масштабируется"],
                        GREEN, "● RUNNING", "🔄")
    y4 += 106

    # Stated sales summary
    stated = node_box(o, col4_x, y4, nw, 72,
                      "💰 STATED SALES TO DATE" if en else "💰 ЗАЯВЛЕННЫЕ ПРОДАЖИ",
                      ["DAAT 10 × $3,500 = $35,000 (shipping pending)",
                       "Chocolate 60 × €50 = €3,000 (~$3,240)",
                       "Total: $38,240 (NOT VERIFIED)"],
                      GOLD, "STATED", "💰")
    y4 += 82

    # Measured portfolio
    portfolio = node_box(o, col4_x, y4, nw, 58,
                         "📊 Measured portfolio: $1.81M" if en else "📊 Измеренный портфель: $1,81 млн",
                         ["Human-team nominal: $2.62M · Staffing: $114.7M/yr"],
                         BLUE, "COMPUTED", "📊")
    y4 += 68

    # Forecast
    forecast_ev = node_box(o, col4_x, y4, nw, 58,
                           "🎯 Forecast EV: $372K/cycle" if en else "🎯 Прогноз EV: $372 тыс./цикл",
                           ["11 programs · p×envelope · 12–24mo cycle"],
                           VIOLET, "MODEL", "🎯")

    # ====== ARROWS (money flows) ======
    # School → neuro-data
    arrow_flow(o, col1_x + nw, school[1] + school[3]/2, col2_x, neuro[1] + neuro[3]/2, C_NEURO, fl["school_to_data"])
    # Neuro → certification
    arrow_flow(o, col2_x + nw, neuro[1] + neuro[3]/2, col2_x, cert[1] + cert[3]/2, C_NEURO, fl["course_to_cert"], dashed=False)
    # Certification → product verification
    arrow_flow(o, col2_x + nw, cert[1] + cert[3]/2, col2_x, prod_dev[1] + prod_dev[3]/2, C_SCHOOL, fl["cert_to_product"], dashed=False)
    # Product → store
    arrow_flow(o, col2_x + nw, prod_dev[1] + prod_dev[3]/2, col3_x, shop[1] + shop[3]/2, C_CRYS, fl["product_to_store"], dashed=False)
    # Store → revenue
    o.append(text(col3_x + nw/2, shop[1] + shop[3] + 14, fl["store_to_revenue"], FS_MIN, GREEN, "middle", 700, 0, nw))

    # Journal → news
    arrow_flow(o, col2_x + nw, pub[1] + pub[3]/2, col3_x, jour_rev[1] + jour_rev[3]/2, C_JOUR, fl["pub_to_news"], dashed=False)
    # News → banners
    arrow_flow(o, col3_x, media_rev[1] + media_rev[3]/2, col1_x + nw, media[1] + media[3]/2, C_BANNER, fl["news_to_banners"])
    # News → new students (feedback loop)
    arrow_flow(o, col3_x + nw/2, media_rev[1], col4_x, feedback[1] + feedback[3]/2, GREEN, fl["news_to_students"])
    # UAP → training
    arrow_flow(o, col1_x + nw, uap[1] + uap[3]/2, col2_x, cert[1] + cert[3]/2, C_UAP, fl["uap_to_training"])
    # Training → contract
    arrow_flow(o, col2_x + nw, cert[1] + cert[3]/2, col3_x, defence[1] + defence[3]/2, C_UAP, fl["training_to_contract"])
    # Dreams → GMS
    arrow_flow(o, col1_x + nw, bot[1] + bot[3]/2, col2_x, gms[1] + gms[3]/2, C_GFS, fl["dreams_to_gms"])
    # GMS → GFS
    arrow_flow(o, col2_x + nw, gms[1] + gms[3]/2, col3_x, gfs_rev[1] + gfs_rev[3]/2, C_GFS, fl["gms_to_gfs"], dashed=False)
    # Grants → research
    arrow_flow(o, col1_x + nw, grants[1] + grants[3]/2, col2_x, pub[1] + pub[3]/2, C_GRANT, fl["grants_to_research"])
    # Chocolate → store
    arrow_flow(o, col2_x + nw, prod_dev[1] + prod_dev[3]/2, col3_x, shop[1] + shop[3]/2 - 10, C_CHOC, fl["choco_to_sale"])
    # Kapusta reward (GFS → NFT)
    arrow_flow(o, col3_x + nw, gfs_rev[1] + gfs_rev[3]/2, col3_x + 10, nft[1] + nft[3]/2, C_NFT, fl["kapusta_reward"])

    # Feedback loop (big arrow from col4 back to col1)
    fx = col4_x + nw + 20
    o.append("<path d='M%.1f,%.1f V%.1f H%.1f V%.1f' fill='none' stroke='%s' stroke-width='2.5' "
             "stroke-dasharray='8 6' marker-end='url(#fed)' opacity='0.6'>"
             "<animate attributeName='stroke-dashoffset' from='28' to='0' dur='3s' repeatCount='indefinite'/>"
             "</path>" % (fx, feedback[1] + feedback[3]/2, 80, col1_x + nw/2, school[1] + 6, GREEN))
    o.append("<defs><marker id='fed' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' "
             "orient='auto'><path d='M0,0 L10,5 L0,10z' fill='%s'/></marker></defs>" % GREEN)

    # Footer
    o.append(text(24, H - 28, "● live · ◐ dev · 🎯 target · ○ concept · STATED = owner, NOT VERIFIED. All figures potential." if en else
              "● работает · ◐ разраб. · 🎯 цель · ○ концепция · ЗАЯВЛЕНО = владелец, НЕ ПРОВЕРЕНО. Все цифры потенциальные.",
              FS_MIN, MUTED, "start", 400, 0, W - 48))
    o.append(text(W - 24, H - 6, "design: art-direction · UX/UI · motion agents", FS_MIN, MUTED, "end", 400, 0, 360))
    o.append("</svg>\n")
    return "\n".join(o)


def main():
    import svgkit
    svgkit.LEGACY_MEASURE[0] = True  # VALUATION-only figure: geometry kept as the owner left it
    import xml.etree.ElementTree as ET
    for lang in ("en", "ru"):
        svg = money_engine(lang)
        try:
            ET.fromstring(svg)
        except Exception as e:
            print("XML FAIL (%s): %s" % (lang, str(e)[:60]))
            continue
        write("docs/assets/infographics/money-engine-full.%s.svg" % lang, svg)
    print("money-engine-full: written")

if __name__ == "__main__":
    main()
