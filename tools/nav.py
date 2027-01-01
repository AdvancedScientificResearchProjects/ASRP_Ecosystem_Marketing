"""Navigation shared by the section pages and the pages behind them: the tour, the block "Where next", its pictures. Used by build_sections.py and build_inner.py."""
import json, re, html, sys
import sections_art as A
from sections_art import *
from sections_text import P
SMAP = json.loads((REPO / "docs/data/site_map.json").read_text(encoding="utf-8"))
ICONS = dict(research="science", school="education", gms="gms", art="daat", media="media", tech="asrp", earn="~wheel", partners="~rings", company="~person", repos="~shelf")
SUBS = dict(
    research=("Научная программа и заявки", "Research and patent applications"),
    school=("Инженерия, сознание, математика", "Engineering, mind, mathematics"),
    gms=("GMS, прогнозы и права авторов", "GMS, forecasts and rights"),
    art=("Восприятие и движение", "Perception and movement"),
    media=("Интервью и публикации", "Interviews and publications"),
    tech=("AION, агенты и общая память", "AION, agents and shared memory"),
    earn=("Продажи и финансирование", "Sales and funding"),
    partners=("Сотрудничество и поддержка", "Collaboration and support"),
    company=("Команда и проекты", "Team and projects"),
    repos=("Девять открытых хабов", "Nine public hubs"),
)
# The tour: every door recommends the next one, the last returns to the first. The sentence stands on the page named by the key.
TOUR = {
    'company': ('Какие гипотезы исследует ASRP, как устроены эксперименты и где опубликованы результаты?', 'Which hypotheses does ASRP study, how are the experiments designed and where are results published?'),
    'research': ('Как ASRP.media обсуждает исследования с учёными и инженерами и как эти интервью используются в научной работе?', 'How does ASRP.media cover research with scientists and engineers, and how do their interviews inform scientific work?'),
    'media': ('Среди тем ASRP.media — осознанные сновидения. Как устроен курс школы по этой теме?', 'ASRP.media covers lucid dreaming. How does the school teach the subject?'),
    'school': ('Что может сделать автор с записью сна, идеей или произведением, созданным во время обучения?', 'What can a student do with a dream record, an idea or a work created during a course?'),
    'gms': ('Как личный опыт становится основой картины, хореографии или дизайна одежды?', 'How can personal experience inform a painting, a choreography or a garment design?'),
    'art': ('Какие продукты ASRP уже продаёт и как планирует финансировать разработку остальных?', 'Which products does ASRP already sell, and how does it plan to fund the others?'),
    'earn': ('Как предложить совместное исследование, заказать пилотный проект или поддержать работу лаборатории?', 'How can you propose a joint study, commission a pilot project or support laboratory work?'),
    'partners': ('Какие технологии ASRP использует для совместной работы инженеров, исследователей и преподавателей?', 'What technology does ASRP use to bring engineers, researchers and teachers together?'),
    'tech': ('Где команда и ИИ-агенты находят исходные данные, публикации и решения по проектам?', 'Where do team members and AI agents find source data, publications and project decisions?'),
    'repos': ('Кто руководит ASRP и за какие направления отвечает каждый из основателей?', 'Who leads ASRP and which areas does each founder oversee?'),
}
ORDER = list(TOUR)
def after(k): return ORDER[(ORDER.index(k) + 1) % len(ORDER)]
# Pages behind each door, in reading order: page -> icon. A page belongs to one door.
KIDS = {"company": {"ASRP_IN_FIVE_MINUTES": "~clock", "AT_A_GLANCE": "~eye", "TEAM": "~person", "LEGAL_ENTITIES": "~seal", "STATUS_TODAY": "~check", "ROADMAP": "~map", "ECOSYSTEM": "~graph", "QUARTERLY_REPORTS": "~shelf", "HISTORY_2026Q2": "~clock"},
 "gms": {"PRODUCT_GMS": "gms", "PRODUCT_GFS": "gfs", "PRODUCT_EXCHANGE": "exchange", "PRODUCT_KAPUSTA": "kapusta", "PRODUCT_DRIFT": "drift", "PRODUCT_DANCE": "dance", "PRODUCT_BODY_FOOD": "bfs"}}
PICON = {"SCHOOL": "education", "ROLES": "education", **{f"PRODUCT_{a}": b for a, b in dict(GMS="gms", GFS="gfs", EXCHANGE="exchange", KAPUSTA="kapusta", DRIFT="drift", DANCE="dance", BODY_FOOD="bfs", ART="art", FASHION="fashion", INSPIRA_X="inspira", DAAT_CRYSTAL="daat", ECOMONITOR="eco", FBHFS="fbhfs", BIOPHOTONIC="biophotonic", UAP_STUDY="uap", JOURNAL="science", MEDIA="media").items()}}
SHORT = {p["page"].removeprefix("docs/"): (p["short_ru"], p["short_en"]) for s in SMAP["sections"] for p in s["pages"]}

def wid(t, fs): return HV.getlength(t) / 140 * fs * 1.09
def wrap(t, fs, w):
    o = [""]
    for x in re.sub(r" (и|and|в|in|с|из) ", " \\1\u00a0", t).split(" "):
        if o[-1] and wid(o[-1] + " " + x, fs) > w: o.append(x)
        else: o[-1] = (o[-1] + " " + x).strip()
    return o
def icon(ic, x, y, h, col, maxw=999):
    if ic[0] == "~": return li(ic[1:], x, y, h, col, 2.4 if h > 40 else 2)
    x0, y0, x1, y1 = IC[ic]["box"]; return glyph(ic, x, y, min(h, maxw * (y1 - y0) / (x1 - x0)), col)[0]
def header_scene(stem, lang):
    """Extract the illustration from an approved desktop header, without its text panel.

    Keep the header's vector artwork, motion and reduced-motion fallback. A changed
    layout must be reviewed instead of silently reverting to the old illustration.
    """
    import xml.etree.ElementTree as ET

    src = ROOT / "docs/assets/sections" / f"{stem}.{lang}.svg"
    root = ET.parse(src).getroot()
    if root.get("viewBox") != "0 0 1200 560":
        raise ValueError(f"{src}: unexpected header size")
    groups = root.findall("./{*}g[@clip-path='url(#plate)']")
    content = groups[-1]
    panel = next(j for j, n in enumerate(content)
                 if n.tag.endswith("}rect") and n.get("x") == "616" and n.get("width") == "558")
    del content[panel:]
    for parent in list(content.iter()):
        for item in list(parent):
            if item.get("data-project") or item.tag.endswith("}text"):
                parent.remove(item)
    # Keep only paint servers and symbols used by the illustration.
    defs = root.find("{*}defs")
    def refs(node):
        return {m for el in node.iter() for val in el.attrib.values()
                for m in re.findall(r"(?:url\(#|^#)([\w-]+)", val)}
    used = refs(content)
    for _ in range(len(defs)):
        before = len(used)
        for node in defs:
            if node.get("id") in used:
                used.update(refs(node))
        if before == len(used): break
    for node in list(defs):
        if node.get("id") not in used:
            defs.remove(node)
    if {n.get("id") for n in defs}.intersection({"b", "c", "g", "d", "wh"}):
        raise ValueError(f"{src}: duplicate id in gate")
    # Serialize the three self-contained elements with the default SVG namespace.
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    # Match the violet tint of the navigation canvas on the DAAT glyph.
    for section in (content, defs):
        for node in section.iter():
            for key in ("fill", "stroke", "stop-color"):
                if node.get(key) == "#a78bfa":
                    node.set(key, "#c084fc")
    # Feather the edge of the smaller scene where it meets the wider card.
    content.set("mask", "url(#edgeMask)")
    fade = ("<defs><linearGradient id='edgeFade'>"
            "<stop offset='0' stop-color='#fff' stop-opacity='0'/>"
            "<stop offset='.07' stop-color='#fff'/><stop offset='.93' stop-color='#fff'/>"
            "<stop offset='1' stop-color='#fff' stop-opacity='0'/></linearGradient>"
            "<mask id='edgeMask' maskUnits='userSpaceOnUse' x='0' y='0' width='610' height='560'>"
            "<rect width='610' height='560' fill='url(#edgeFade)'/></mask></defs>")
    return fade + "".join(ET.tostring(part, encoding="unicode")
                   for part in (root.find("{*}style"), defs, content))


def scene(k):
    if k == "gms": return moon(330, 40, 15) + city(-400, 600, 236, 26, 84, 5) + whale(40, 60, 1.35)
    return re.sub(r"<text.*?</text>", "", getattr(A, "sc_" + k)(P[k]["col"]))   # lettering would be too small here
def gate(k, lang):
    """Large card of a door: name on the left, its own scene on the right."""
    A.LANG[0] = lang; i = lang == "en"; t = P[k]["t"][i]; c = P[k]["col"]; header = P[k].get("header")
    s = header_scene(header, lang) if header else scene(k)
    g = f"<clipPath id='d'><path d='M{{a}} 0H{{w}}V{{h}}H{{b}}z'/></clipPath><g clip-path='url(#d)'><rect width='{{w}}' height='{{h}}' fill='#0b1220' opacity='.55'/><g transform='translate({{x}} {{y}}) scale({{k}})'>{{scene}}</g></g><path d='M{{a}} 0L{{b}} {{h}}' stroke='{ARROW}' stroke-opacity='.5' stroke-width='2'/>"
    fs = min(30, 30 * 330 / wid(t, 30))
    save(f"gate-{k}.{lang}", 766, 150, t, stars(490, 150, 24, k) + g.format(scene=s, a=506, b=470, w=766, h=150, x=548 if header else 500, y=6 if header else 9, k=.247 if header else .62) + icon(ICONS[k], 66, 75, 58, nav_icon(c), 70) + T(118, 71, t, round(fs, 1), w=700) + T(118, 100, SUBS[k][i], 18, SUB2), col=c, glow=(.1, .5))
    ls = wrap(t, 20, 172); y = 62 - 12 * (len(ls) - 1)
    save(f"gate-{k}-mobile.{lang}", 358, 116, t, stars(200, 116, 14, k) + g.format(scene=s, a=212, b=192, w=358, h=116, x=218 if header else 205, y=4 if header else 22, k=.193 if header else .375) + "".join(T(18, y + 5 + 25 * j, x, 20, w=700) for j, x in enumerate(ls)), col=c, glow=(.1, .5))
def mini(name, ic, t, col, here, lang):
    """Small tile 148 x 96; the present one is filled and says so."""
    ls = wrap(t, 13.5, 136); n = len(ls); assert n < 4, (t, ls)
    hh = (T(74, 15, "вы здесь" if lang == "ru" else "you are here", 11.5, "#fff", 700, "middle") + f"<rect x='3' y='3' width='142' height='90' rx='10' fill='{col}' fill-opacity='.2' stroke='{col}' stroke-width='2'/>") if here else ""
    save(name, 148, 96, t, hh + icon(ic, 74, *((30, 24) if n == 3 else (38, 32)), nav_icon(col), 60) + "".join(T(74, {1: 76, 2: 68, 3: 56}[n] + (15 if n == 3 else 16) * j, x, 13.5, "#fff", 700, "middle") for j, x in enumerate(ls)), rx=12, col=col, glow=(.5, .2))
def doors(lang):
    i = lang == "en"
    for k in ORDER:
        gate(k, lang)
        for here in (0, 1): mini(f"{'here' if here else 'mini'}-{k}.{lang}", ICONS[k], P[k]["t"][i], P[k]["col"], here, lang)

# ---------- markdown; `a` is the way to docs/ from the page: "../" on a section page, "" on a page behind a door
def ext(lang): return "" if lang == "en" else ".ru"
def picture(n, alt, lang, a, href=None):
    x = f'<picture><source media="(max-width: 600px)" srcset="{a}assets/sections/{n}-mobile.{lang}.svg"><img src="{a}assets/sections/{n}.{lang}.svg" width="100%" alt="{html.escape(alt)}"></picture>'
    return f'<a href="{href}">{x}</a>' if href else x
def durl(k, lang, a): return f"{'' if a else 'sections/'}{P[k]['file']}{ext(lang)}.md"
def tiles(items, lang, a):
    """items: (picture, name, address or None for the present page)"""
    im = lambda n, t: f'<img src="{a}assets/sections/{n}.{lang}.svg" width="148" alt="{html.escape(t)}">'
    return " ".join(f'<a href="{u}">{im(n, t)}</a>' if u else im(n, t + (" (you are here)" if lang == "en" else " (вы здесь)")) for n, t, u in items)
def names(items): return " · ".join(f"[{t}]({u})" if u else f"**{t}**" for _, t, u in items)
def ways(lang, a):
    x = ext(lang); return f"[Main page]({a}../README{x}.md) · [All pages]({a}README{x}.md)" if lang == "en" else f"[Главная страница]({a}../README{x}.md) · [Все страницы]({a}README{x}.md)"
def where_next(k, lang):
    i = lang == "en"; n = after(k); question = TOUR[k][i]; u = durl(n, lang, "../")
    d = [(("here-" if q == k else "mini-") + q, P[q]["t"][i], None if q == k else durl(q, lang, "../")) for q in ORDER]
    return ["## " + ("Where next" if i else "Куда дальше"), f"{question} **[{P[n]['t'][i]} →]({u})**", picture("gate-" + n, P[n]["t"][i], lang, "../", u),
            "**All ten doors**" if i else "**Все десять дверей**", tiles(d, lang, "../"), names(d), ways(lang, "../")]
def slug(t): return re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-")
def plain(t): return re.sub(r"\[([^\]]*)\]\([^)]*\)|[*`]", r"\1", re.sub(r"<!--.*?-->|<[^>]+>", "", t)).strip()
def contents(heads, lang, quick=None):
    """The contents of a page. With `quick` (label, heading of this page or an address) the reader gets one line of direct
    links and the full list folded; a short page keeps the plain line."""
    if len(heads) <= 4: return []
    en = lang == "en"; full = " · ".join(f"[{plain(x)}](#{slug(plain(x))})" for x in heads)
    if not quick or len(heads) <= 6: return [("**On this page:** " if en else "**На этой странице:** ") + full]
    known = {plain(x) for x in heads}
    for _, to in quick:
        if not to.startswith(("#", "..", "http")) and to not in known: sys.exit(f"contents: the direct link points to a heading that is not on the page: {to}")
    line = " · ".join(f"[{t}]({to if to.startswith(('#', '..', 'http')) else '#' + slug(to)})" for t, to in quick)
    return [("**Straight to:** " if en else "**Сразу к делу:** ") + line,
            f"<details><summary>{'Contents of the section' if en else 'Содержание раздела'}</summary>", full, "</details>"]
def anchors(p):
    t = re.sub(r"<!--.*?-->", "", p.read_text(encoding="utf-8")); return {slug(plain(x)) for x in re.findall(r"^#+ (.+)$", t, re.M)} | set(re.findall(r'<a (?:name|id)="([^"]+)"', t))
