#!/usr/bin/env python3
"""Builds the section pages docs/sections/*.md and their pictures docs/assets/sections/*. Usage: build_sections.py [--check] [--text]"""
import sys, re, html, pathlib
import sections_art as A
from sections_art import *
from sections_text import P
import os
import nav, inner_art, mobile_pictures
from nav import slug, anchors
SEC = ROOT / "docs/sections"; DATE = "2026-12-30"

def openings(k, d, lang):
    A.LANG[0] = lang; i = lang == "en"; a, b = d["head"][i]; sub = d["sub"][i]; col = d["col"]; ti = f"{a} {b} {sub}"
    s = getattr(A, "sc_" + k)(col); big = stars(766, 150, 46, k) + f"<g transform='translate(356 14)'>{s}</g>"; hm = 318
    small = stars(358, 200, 36, k) + f"<g transform='translate(14 114) scale(.85)'>{s}</g>"
    fs = min(34, 34 * 322 / (max(HV.getlength(a), HV.getlength(b)) / 140 * 34 * 1.09)); fm = min(27, 27 * 316 / (max(HV.getlength(a), HV.getlength(b)) / 140 * 27 * 1.09))
    save(f"open-{k}.{lang}", 766, 262, ti, big + T(32, 74, a, round(fs, 1), w=700) + T(32, 114, b, round(fs, 1), w=700) + T(32, 158, sub, 20, "#e8eef8"), col=col)
    save(f"open-{k}-mobile.{lang}", 358, hm, ti, small + T(20, 42, a, round(fm, 1), w=700) + T(20, 74, b, round(fm, 1), w=700) + T(20, 104, sub, round(min(18, 18 * 318 / (HV.getlength(sub) / 140 * 18)), 1), "#e8eef8"), col=col)

def fan(it, col, lang):
    """One study, several possible results: a question and a study on the left, the results fan out on the right."""
    _, name, d, st = it; A.LANG[0] = lang; i = lang == "en"; tx = lambda x: x[2 if i else 1]; q, f, *res = st; n = len(res)
    dot = f"fill='none' stroke='{col}' stroke-width='2.5' stroke-dasharray='1 6' stroke-linecap='round'"
    node = lambda x, y, r, ic: f"<circle cx='{x}' cy='{y}' r='{r}' fill='#121e34' stroke='{col}' stroke-width='2'/>" + li(ic, x, y, r * 1.15, "#fff", 2.2)
    H = 56 * n + 24; m = H / 2 - 14; g = stars(766, H, 30, name) + f"<path d='M124 {m}H206' {dot}/>"
    for j, x in enumerate(res):
        y = 40 + 56 * j; g += f"<path d='M284 {m}C350 {m} 340 {y} 404 {y}' {dot}/>" + node(434, y, 23, x[0]) + T(470, y - 3, tx(x)[0], 17, w=700) + T(470, y + 17, tx(x)[1], 15, SUB)
    for x0, x in ((86, q), (246, f)): g += node(x0, m, 34, x[0]) + T(x0, m + 58, tx(x)[0], 17, w=700, a="middle") + T(x0, m + 79, tx(x)[1], 15, SUB, a="middle")
    save(f"story-{name}.{lang}", 766, H, d[i], g, col=col, glow=(.3, .5))
    hh = 150 + 60 * n; g = stars(358, hh, 26, name) + f"<path d='M42 66V84M42 134V{150 + 60 * (n - 1) + 24}' {dot}/>"
    for y, x in ((38, q), (108, f)): g += node(42, y, 25, x[0]) + T(80, y - 4, tx(x)[0], 17, w=700) + T(80, y + 17, tx(x)[1], 15, SUB)
    for j, x in enumerate(res):
        y = 174 + 60 * j; g += f"<path d='M42 {y}H66' {dot}/>" + node(92, y, 21, x[0]) + T(124, y - 3, tx(x)[0], 16.5, w=700) + T(124, y + 16, tx(x)[1], 14.5, SUB)
    save(f"story-{name}-mobile.{lang}", 358, hh, d[i], g, col=col, glow=(.1, .3))

def road(it, col, lang):
    """Several entrances on the left meet in one point; a column of steps goes on from there."""
    _, name, d, (ins, hub, outs) = it; A.LANG[0] = lang; i = lang == "en"; tx = lambda x: x[2 if i else 1]
    dot = f"fill='none' stroke='{col}' stroke-width='2.5' stroke-dasharray='1 6' stroke-linecap='round'"
    node = lambda x, y, r, ic, c="#121e34": f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c}' stroke='{col}' stroke-width='2'/>" + li(ic, x, y, r * 1.15, "#fff", 2.2)
    two = lambda x, y, t: T(x, y - 3, t[0], 16.5, w=700) + T(x, y + 16, t[1], 14.5, SUB)
    H = 58 * max(len(ins), len(outs)) + 20; m = H / 2 - 12; g = stars(766, H, 34, name)
    for n, x in enumerate(ins):
        y = 38 + 58 * n + (H - 20 - 58 * len(ins)) / 2; g += f"<path d='M252 {y:.0f}C300 {y:.0f} 290 {m} 326 {m}' {dot}/>" + node(36, round(y), 21, x[0]) + two(68, round(y), tx(x))
    g += node(362, m, 33, hub[0], "#4a3a10") + "".join(T(362, m + 54 + 19 * n, t, 16, w=700, a="middle") for n, t in enumerate(tx(hub)))
    y0 = 38 + (H - 20 - 58 * len(outs)) / 2; g += f"<path d='M398 {m}C450 {m} 424 {y0:.0f} 470 {y0:.0f}M496 {y0+22:.0f}V{y0+58*(len(outs)-1)-22:.0f}' {dot}/>"
    for n, x in enumerate(outs): g += node(496, round(y0 + 58 * n), 21, x[0]) + two(530, round(y0 + 58 * n), tx(x))
    save(f"story-{name}.{lang}", 766, H, d[i], g, col=col, glow=(.47, .5))
    r = 56; hh = r * (len(ins) + len(outs) + 1) + 34; hy = r * len(ins) + 44; g = stars(358, hh, 34, name) + f"<path d='M20 34V{hy}' {dot}/><path d='M42 {hy+26}V{hh-46}' {dot}/>"
    for n, x in enumerate(ins): y = 34 + r * n; g += f"<path d='M20 {y}H40' {dot}/>" + node(62, y, 20, x[0]) + two(94, y, tx(x))
    g += node(42, hy, 26, hub[0], "#4a3a10") + T(80, hy + 5, " ".join(tx(hub)), 17, w=700)
    for n, x in enumerate(outs): y = hy + 8 + r * (n + 1); g += node(42, y, 20, x[0]) + two(80, y, tx(x))
    save(f"story-{name}-mobile.{lang}", 358, hh, d[i], g, col=col, glow=(.2, .5))

def links(it, col, lang):
    """What a section takes from other projects (left) and what it gives them (right). A solid line works today, a dotted one is being built or planned."""
    _, name, d, (ins, hub, outs) = it; A.LANG[0] = lang; i = lang == "en"; tx = lambda x: x[2 if i else 1]
    ln = lambda st: f"fill='none' stroke='{'#34d399' if st else col}' stroke-width='2.5' stroke-linecap='round'" + ("" if st else " stroke-dasharray='1 6'")
    node = lambda x, y, r, ic, c="#121e34", st=0: f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c}' stroke='{'#34d399' if st else col}' stroke-width='2'/>" + li(ic, x, y, r * 1.15, "#fff", 2.2)
    two = lambda x, y, t: T(x, y - 3, t[0], 16.5, w=700) + T(x, y + 16, t[1], 14.5, SUB)
    cap = (("Получает", "Отдаёт"), ("Takes", "Gives"))[i]; leg = (("уже работает", "строится или в планах"), ("works today", "being built or planned"))[i]
    n = max(len(ins), len(outs)); H = 58 * n + 96; m = 44 + 58 * n / 2; g = stars(766, H, 34, name)
    g += T(36, 30, cap[0], 15, SUB, w=700) + T(496, 30, cap[1], 15, SUB, w=700)
    for k, x in enumerate(ins):
        y = round(44 + 29 + 58 * k + (58 * n - 58 * len(ins)) / 2); g += f"<path d='M262 {y}C306 {y} 290 {m:.0f} 328 {m:.0f}' {ln(x[3])}/>" + node(36, y, 21, x[0], st=x[3]) + two(68, y, tx(x))
    for k, x in enumerate(outs):
        y = round(44 + 29 + 58 * k + (58 * n - 58 * len(outs)) / 2); g += f"<path d='M396 {m:.0f}C440 {m:.0f} 430 {y} 472 {y}' {ln(x[3])}/>" + node(496, y, 21, x[0], st=x[3]) + two(530, y, tx(x))
    g += node(362, round(m), 33, hub[0], "#4a3a10") + "".join(T(362, m + 54 + 19 * k, t, 16, w=700, a="middle") for k, t in enumerate(tx(hub)))
    y = H - 20; g += f"<path d='M36 {y-5}H76' {ln(1)}/>" + T(86, y, leg[0], 14.5, SUB) + f"<path d='M250 {y-5}H290' {ln(0)}/>" + T(300, y, leg[1], 14.5, SUB)
    save(f"story-{name}.{lang}", 766, H, d[i], g, col=col, glow=(.47, .5))
    r = 56; hy = 62 + r * len(ins); hh = hy + 78 + r * len(outs) + 62; g = stars(358, hh, 34, name) + T(20, 28, cap[0], 15, SUB, w=700)
    for k, x in enumerate(ins): y = 62 + r * k; g += f"<path d='M42 {y+22}V{y+r-22 if k < len(ins)-1 else hy-28}' {ln(x[3])}/>" + node(42, y, 20, x[0], st=x[3]) + two(76, y, tx(x))
    g += node(42, hy, 26, hub[0], "#4a3a10") + T(82, hy + 5, " ".join(tx(hub)), 17, w=700) + T(20, hy + 54, cap[1], 15, SUB, w=700)
    for k, x in enumerate(outs): y = hy + 88 + r * k; g += (f"<path d='M42 {y+22}V{y+r-22}' {ln(outs[k+1][3])}/>" if k < len(outs) - 1 else "") + node(42, y, 20, x[0], st=x[3]) + two(76, y, tx(x))
    y = hh - 40; g += f"<path d='M20 {y-5}H50' {ln(1)}/>" + T(58, y, leg[0], 14, SUB) + f"<path d='M20 {y+17}H50' {ln(0)}/>" + T(58, y + 22, leg[1], 14, SUB)
    save(f"story-{name}-mobile.{lang}", 358, hh, d[i], g, col=col, glow=(.2, .5))

def story(it, col, lang):
    _, name, d, st = it; A.LANG[0] = lang; i = lang == "en"; n = len(st); linked = name not in ("partners", "program")
    W, H = 766, 168 if any(x[3] for x in st) else 142; w = W / n; g = stars(W, H, 26, name)
    for j, x in enumerate(st):
        cx = w * (j + .5); l1, l2 = x[2 if i else 1]
        if linked and j: g += f"<path d='M{cx-w+38:.0f} 48H{cx-42:.0f}' stroke='{col}' stroke-width='2.5' stroke-dasharray='1 6' stroke-linecap='round'/><path d='M{cx-47:.0f} 42l6 6-6 6' fill='none' stroke='{col}' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'/>"
        g += f"<circle cx='{cx:.0f}' cy='48' r='31' fill='#121e34' stroke='{col}' stroke-width='2'/>" + li(x[0], cx, 48, 36, "#fff", 2.2) + T(round(cx), 101, l1, 17, w=700, a="middle") + T(round(cx), 122, l2, 15, SUB, a="middle")
        if x[3]: pw = pill(0, 0, x[3], k=.93)[1]; g += pill(round(cx - pw / 2), 134, x[3], k=.93)[0]
    save(f"story-{name}.{lang}", W, H, d[i], g, col=col, glow=(.5, 0))
    rh = 66; hh = rh * n + 16; g = stars(358, hh, 26, name)
    for j, x in enumerate(st):
        cy = 8 + rh * (j + .5); l1, l2 = x[2 if i else 1]
        if linked and j: g += f"<path d='M42 {cy-rh+26:.0f}V{cy-26:.0f}' stroke='{col}' stroke-width='2.5' stroke-dasharray='1 6' stroke-linecap='round'/>"
        g += f"<circle cx='42' cy='{cy:.0f}' r='24' fill='#121e34' stroke='{col}' stroke-width='2'/>" + li(x[0], 42, cy, 28, "#fff", 2) + T(80, cy - 4, l1, 17, w=700) + T(80, cy + 17, l2, 15, SUB)
        if x[3]: pw = pill(0, 0, x[3], k=.93)[1]; g += pill(round(344 - pw), cy - 24, x[3], k=.93)[0]
    save(f"story-{name}-mobile.{lang}", 358, hh, d[i], g, col=col, glow=(.1, .3))

S = [("1-bot", p_bot, ("Расскажите сон боту", "Tell the bot your dream"), ("Запишите его в дневник снов", "Write it into the dream diary"), ("в боте школы.", "in the school's bot."), [("works", None)]),
     ("2-gms", p_gms, ("GMS запишет автора", "GMS will name the author"), ("В этой сети у сна появятся", "In this network the dream gets"), ("номер и ваше имя.", "a number and your name."), [("plan", None)]),
     ("3-gfs", p_gfs, ("GFS сравнит с новостями", "GFS will check the news"), ("Система прогнозов сопоставит", "The forecasting system matches"), ("сон с реальными событиями.", "the dream with real events."), [("dev", None)]),
     ("4-exchange", p_choice, ("Вы решите, что дальше", "You decide what is next"), ("Продать сон или дать лицензию", "Sell the dream or license it"), ("можно будет на ASRP.exchange.", "on ASRP.exchange."), [("plan", None)]),
     ("5-kapusta", p_kap, ("«Капуста» отметит вклад", "Kapusta marks your part"), ("Сегодня это баланс в боте,", "Today a balance in the bot,"), ("позже награда и рейтинг.", "later a reward and a rating."), [("built", ("баланс: построен", "balance: built")), ("plan", ("рейтинг: план", "rating: planned"))])]
def steps(lang):
    A.LANG[0] = lang; i = lang == "en"
    for k, (n, pic, t, a, b, ps) in enumerate(S):
        t, a, b = t[i], a[i], b[i]; ps = [(s, x and x[i]) for s, x in ps]
        ln = lambda x, y, r, h: f"<path d='M{x} {0 if k else y}V{y if k == 4 else h}' stroke='{V}' stroke-width='2.5' stroke-dasharray='1 6' stroke-linecap='round'/><circle cx='{x}' cy='{y}' r='{r}' fill='#18284a' stroke='{V}' stroke-width='2'/>" + T(x, y + r*.36, k + 1, r, w=700, a="middle")
        def pl(x, y, q):
            g = ""
            for s, z in ps: r, w = pill(x, y, s, z, q); g += r; x += w + 7
            return g
        ar = f"<path d='M728 71h18m-7-7l7 7-7 7' fill='none' stroke='{V}' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/>"
        save(f"step-{n}.{lang}", 766, 142, f"{k+1}. {t}", stars(766, 142, 26, n) + ln(42, 71, 21, 142) + T(88, 36, t, 23, w=700) + T(88, 62, a, 17, SUB) + T(88, 85, b, 17, SUB) + pl(88, 102, 1) + f"<g transform='translate(442 5)'>{pic()}</g>" + ar)
        save(f"step-{n}-mobile.{lang}", 358, 240, f"{k+1}. {t}", stars(358, 240, 26, n) + f"<g transform='translate(72 8) scale(.9)'>{p_bot(126) if k == 0 else pic()}</g>" + ln(28, 143, 16, 240) + T(58, 150, t, 20, w=700) + T(58, 172, a, 15.5, SUB) + T(58, 191, b, 15.5, SUB) + pl(58, 201, .93), glow=(.6, .2))

# ---------- markdown
def url(t, lang):
    i = lang == "en"; x = "" if i else ".ru"
    if t.startswith("http"): u = t.split("~"); return u[i] if len(u) > 1 else u[0]
    pg, _, fr = t.partition("#"); fr = "#" + fr.split("~")[i] if fr else ""
    if pg[0] == "@": return f"{pg[1:]}{x}.md{fr}"
    if pg[0] == "^": return f"../../{pg[1:]}" + ("" if "." in pg else f"{x}.md") + fr
    return f"../{pg}{x}.md{fr}"
def md(s, lang):
    def f(m): t = m.group(2).split("~"); return f"[{t[(lang == 'en') and len(t) > 1]}]({url(m.group(1), lang)})"
    return re.sub(r"\{([^|{}]+)\|([^}]+)\}", f, s)
def pic(n, alt, lang, href=None):
    x = f'<picture><source media="(max-width: 600px)" srcset="../assets/sections/{n}-mobile.{lang}.svg"><img src="../assets/sections/{n}.{lang}.svg" width="100%" alt="{html.escape(alt)}"></picture>'
    return f'<a href="{href}">{x}</a>' if href else x
def cover(k, d, i, lang):
    """The section's opening picture: the drawn SVG, or one raster picture shared by both languages when the section names a `cover`."""
    c = d.get("cover")
    if d.get("header"): return pic(d["header"], d["desc"][i], lang)      # a drawn header in the style of the main cover, kept as a ready file
    if not c: return pic("open-" + k, d["desc"][i], lang)
    return f'<picture><source media="(max-width: 600px)" srcset="../assets/sections/{c}-mobile.jpg"><img src="../assets/sections/{c}.jpg" width="100%" alt="{html.escape(d["desc"][i])}"></picture>'
def page(k, lang):
    d = P[k]; i = lang == "en"; f = d["file"]; o = []
    o += [f"**English | [Русский]({f}.ru.md)**" if i else f"**[English]({f}.md) | Русский**", f"[{'ASRP ecosystem' if i else 'Экосистема ASRP'}](../../README{'' if i else '.ru'}.md) → **{d['t'][i]}**", f"# {d['t'][i]}", d["lead"][i],
          cover(k, d, i, lang), f"*{d['desc'][i]}*"]
    o += nav.contents([it[1 + i] for it in d["body"] if it[0] == "h"] + ["Where next" if i else "Куда дальше"], lang,
                      [(q[i], q[2][i] if isinstance(q[2], tuple) else q[2]) for q in d.get("quick", [])])
    fl = False
    def flush():
        nonlocal fl
        if fl: o.append('<br clear="left">'); fl = False
    for it in d["body"]:
        flush()
        if it[0] == "h": o.append("## " + it[1 + i])
        elif it[0] == "p": o.append(md(it[1 + i], lang))
        elif it[0] in ("story", "fan", "road", "links"): o.append(pic("story-" + it[1], it[2][i], lang))
        elif it[0] == "diagram":
            stem, alt = it[1], html.escape(it[2][i], quote=True)
            path = "../assets/diagrams/" + stem
            picture = f'<picture><source media="(max-width: 600px)" srcset="{path}-mobile.{lang}.svg"><img src="{path}.{lang}.svg" width="100%" alt="{alt}"></picture>'
            o.append(picture + mobile_pictures.description_block(f"{path}.{lang}.svg", it[2][i], SEC / f"{f}.md"))
        elif it[0] == "step":
            st = next(s for s in S if s[0] == it[1]); h = dict(zip([s[0] for s in S], ["SCHOOL", "PRODUCT_GMS", "PRODUCT_GFS", "PRODUCT_EXCHANGE", "PRODUCT_KAPUSTA"]))[it[1]]
            o += [pic("step-" + it[1], f"{st[2][i]}. {st[3][i]} {st[4][i]}", lang, url(h, lang)), md(it[3][i], lang)]
        elif it[0] == "e":
            _, tl, ic, pg, t, sg, tx = it; u = url(pg, lang); w = f" · {(STEN[sg] if i else ST[sg][1])}" if sg else ""
            o += [f'<a href="{u}"><img align="left" width="84" src="../assets/sections/tile-{tl}.svg" alt="{html.escape(t[i])}"></a>\n**[{t[i]}]({u})**{w}<br>\n{md(tx[i], lang)}<br clear="left">']
    flush()
    o += nav.where_next(k, lang) + ["---", (f"**Last updated:** {DATE} · [↑ Back to top](#{slug(d['t'][1])}) · [EN]({f}.md) · [RU]({f}.ru.md)" if i else f"**Последнее обновление:** {DATE} · [↑ Наверх](#{slug(d['t'][0])}) · [EN]({f}.md) · [RU]({f}.ru.md)"),
          ("**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)" if i else "**Поддержать:** если эта работа для вас ценна — [asrp.tech/ru/patrons](https://asrp.tech/ru/patrons)")]
    return "\n\n".join(o) + "\n"

# ---------- what every section must reach by a text link
MUST = {"research": "RESEARCH_AND_IP ^whitepaper/README PRODUCT_JOURNAL PRODUCT_FBHFS PRODUCT_BIOPHOTONIC PRODUCT_UAP_STUDY PRODUCT_ECOMONITOR", "school": "SCHOOL ROLES", "gms": "PRODUCT_GMS PRODUCT_GFS PRODUCT_EXCHANGE PRODUCT_KAPUSTA PRODUCT_DRIFT PRODUCT_ART HOW_PROJECTS_CONNECT",
 "art": "PRODUCT_ART GOODS_AND_CROWDFUNDING PRODUCT_DAAT_CRYSTAL PRODUCT_INSPIRA_X PRODUCT_DANCE PRODUCT_FASHION PRODUCT_BODY_FOOD", "media": "PRODUCT_MEDIA MEDIA_AND_CHANNELS", "tech": "TECH_BACKBONE AION_AND_AGENTS CONTRACT_ENGINEERING",
 "earn": "MONEY_WHEEL WHAT_ASRP_SELLS PRODUCT_LINES CHAINS PATHS_TO_MONEY_PRODUCTS PATHS_TO_MONEY_RESEARCH MONEY_ENGINE_TZ https://advancedscientificresearchprojects.github.io/ASRP_Ecosystem_Marketing/", "partners": "PARTNERSHIPS_AND_TERMS FUNDING TRACK_RECORD OUTREACH TARGET_MARKETS MARKET_ANALYSIS VALUATION_SUMMARY VALUATION",
 "company": "ASRP_IN_FIVE_MINUTES AT_A_GLANCE ECOSYSTEM STATUS_TODAY HOW_PROJECTS_CONNECT TEAM LEGAL_ENTITIES ROADMAP QUARTERLY_REPORTS HISTORY_2026Q2", "repos": "KNOWLEDGE_LAYER WHERE_THINGS_ARE ^graph/README https://asrp-graph.surge.sh/preview.html MEMORY_FACTS OLD_README_LINKS RECOMMENDATIONS MONEY_ENGINE_TZ MAINTAINERS " + " ".join("https://github.com/AdvancedScientificResearchProjects/" + x for x in "ASRP_All_Memory ASRP_Research_Hub ASRP_Patents_Hub ASRP_ASRP.press_Documents ASRP_ASRP.media_Documents ASRP_ASRP.science_Documents ASRP_Arcanum12th_Documents ASRP_Courses_Catalog asrp-portfolio-public".split())}
def check():
    bad = [f"section {k} missing" for k in MUST if k not in P]
    for k in P:
        for lang in ("ru", "en"):
            f = SEC / f"{P[k]['file']}{'.ru' if lang == 'ru' else ''}.md"; t = f.read_text(encoding="utf-8"); n = f.name
            if t != page(k, lang): bad.append(f"{n}: stale")
            text = set(re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", t))
            bad += [f"{n}: no door {q}" for q in P if q != k and nav.durl(q, lang, "../") not in text]
            bad += [f"{n}: no text link to {m}" for m in MUST[k].split() if url(m, lang) not in {x.split('#')[0] for x in text}]
            bad += [f"{n}: picture only link {u}" for u in re.findall(r'<a href="([^"]+)"', t) if u not in text]
            for u in text | set(re.findall(r'(?:href|src|srcset)="([^"]+)"', t)):
                if u.startswith("http"): continue
                pg, _, fr = u.partition("#"); c = [f] if not pg else [q for q in ((f.parent / pg).resolve(), (REPO / "docs/sections" / pg).resolve()) if q.exists()]
                if not c: bad.append(f"{n}: broken {u}")
                elif fr and fr not in anchors(c[0]): bad.append(f"{n}: no anchor {u}")
            for u in re.findall(r"assets/sections/([\w.\-]+)\.svg", t):
                if not (OUT / f"{u}.png").exists(): bad.append(f"{n}: no png {u}")
                if u.endswith((".ru", ".en")) and not (OUT / (u[:-3] + (".en" if u.endswith(".ru") else ".ru") + ".svg")).exists(): bad.append(f"{n}: no language twin {u}")
            for w in ("клинической валидации", "clinical validation", "Результаты предварительные", "2015", "2016", "2018", "Cortical", "Udemy", "баллы", "points for", "Савельев", "Savelev", "ведущих инженер", "lead engineer", "семь человек", "seven people", "{", "|text"):
                if w in t: bad.append(f"{n}: word {w!r}")
    used = set(re.findall(r"assets/sections/([\w.\-]+?)\.svg", "".join(x.read_text(encoding="utf-8") for x in [*SEC.glob("*.md"), *SEC.parent.glob("*.md"), *SEC.parent.glob("market/**/*.md"), *ROOT.glob("whitepaper/*.md"), *ROOT.glob("graph/*.md")])))
    bad += [f"unused picture {q.name}" for q in OUT.glob("*.svg") if q.stem not in used]
    bad += [f"{k}: no cover file {c}{m}.jpg" for k, d in P.items() if (c := d.get("cover")) for m in ("", "-mobile") if not (OUT / f"{c}{m}.jpg").exists()]
    print("\n".join(bad) or f"ok: {len(P)} sections, {len(used)} pictures"); return bool(bad)
if "--check" in sys.argv: sys.exit(check())
if "--text" not in sys.argv:
    only = os.environ.get("ONLY", "").split() or list(P); done = set()
    for k in only:
        d = P[k]
        for lang in ("ru", "en"):
            if not d.get("cover") and not d.get("header"): openings(k, d, lang)
            for it in d["body"]:
                if it[0] in ("story", "fan", "road", "links"): globals()[it[0]](it, d["col"], lang)
        for it in d["body"]:
            if it[0] == "e": tile("tile-" + it[1], it[2], {"p-art": "#f472b6", "p-dance": "#f472b6", "p-drift": "#38bdf8", "p-food": "#34d399"}.get(it[1], d["col"]))
    for lang in ("ru", "en"): nav.doors(lang)
for k in P:
    for lang in ("ru", "en"): (SEC / f"{P[k]['file']}{'.ru' if lang == 'ru' else ''}.md").write_text(page(k, lang), encoding="utf-8")
