#!/usr/bin/env python3
"""Navigation of the market-analysis pages: one header, one footer, one link checker (standard library only).

Every market-analysis page (hub, pages in docs/market/, pages in docs/market/markets/, docs/market/data/README)
gets its header and footer from `nav_header()` and `nav_footer()`. Generated pages are written whole by
tools/build_market_pages.py; hand-written pages keep their body and only the marker regions are refreshed:

    line 1:   <language switch> <!-- nav:start -->       ... header (breadcrumbs, title, purpose, contents) ...
              <!-- nav:end -->
    last:     <!-- nav-footer:start -->  ... footer (related links, previous / next) ...  <!-- nav-footer:end -->

The language switch stays on line 1 (tests/test_market.py requires it there), so the start marker is the last thing on
that line. Nothing outside the two regions is touched by `refresh_file()`, apart from links rewritten by
tools/build_market_pages.py.

`check_links()` is the link checker used by tools/market_audit.py and tests/test_market_nav.py: every relative link
and `#anchor` must resolve (GitHub slug rules, Cyrillic headings included).
"""
import json
import os
import re
import urllib.parse

START, END = "<!-- nav:start -->", "<!-- nav:end -->"
FSTART, FEND = "<!-- nav-footer:start -->", "<!-- nav-footer:end -->"

HUB = "docs/MARKET_ANALYSIS"
METH = "docs/market/MARKET_METHODOLOGY"
DEB = "docs/market/DIRECTION_DEBATES"
SEG = "docs/market/PRODUCT_SEGMENTS"
VAL = "docs/market/VALUATION_RECONCILIATION"
CLAIMS = "docs/market/CLAIM_CHECKS_AND_SCENARIOS"
FIND = "docs/market/FINDINGS"
BEYOND = "docs/market/BEYOND_MARKET_SIZE"
VERT = "docs/market/VERTICALS"
ECO = "docs/market/ECOSYSTEM_DIRECTIONS"
DATA = "docs/market/data/README"
MAP = "docs/market/README"
MKTS = "docs/market/markets/README"
ROOT_README = "README"
DOCS_README = "docs/README"
SECTION = "docs/sections/PARTNERS_AND_PATRONS"      # the section of docs/data/site_map.json that holds the market pages

SHORT = {
    HUB: ("Market analysis hub", "Хаб анализа рынков"), METH: ("Methodology", "Методология"),
    DEB: ("Direction debates", "Дебаты по направлениям"), SEG: ("Product segments", "Сегменты продуктов"),
    VAL: ("Valuation reconciliation", "Оценка стоимости и реестры"), CLAIMS: ("Claim checks and scenarios", "Проверка утверждений и сценарии"),
    VERT: ("Target verticals", "Целевые вертикали"), ECO: ("Ecosystem directions", "Направления экосистемы"),
    DATA: ("Data registers", "Реестры данных"),
    MAP: ("Folder map", "Карта папки"), MKTS: ("Market pages", "Страницы рынков"),
    FIND: ("Sixteen findings", "Шестнадцать выводов"), BEYOND: ("Beyond market size", "За пределами размера рынка"),
}
S = {
    "en": dict(sw="**English | [Русский](%s)**", root="ASRP ecosystem", docs="For partners and patrons", on="On this page",
               related="Related", prev="Previous", nxt="Next", allm="All markets", allv="All target verticals",
               alle="All ecosystem directions", hub="Market analysis hub", missing="none",
               see="See also", top="Back to top", deb="Direction debates"),
    "ru": dict(sw="**[English](%s) | Русский**", root="Экосистема ASRP", docs="Партнёрам и меценатам", on="На этой странице",
               related="Связанные страницы", prev="Назад", nxt="Дальше", allm="Все рынки", allv="Все целевые вертикали",
               alle="Все направления экосистемы", hub="Хаб анализа рынков", missing="нет",
               see="См. также", top="Наверх", deb="Дебаты по направлениям"),
}


def ext(stem, lang):
    return stem + (".ru.md" if lang == "ru" else ".md")


def lang_of(path):
    return "ru" if path.endswith(".ru.md") else "en"


def twin(path):
    return path[:-6] + ".md" if path.endswith(".ru.md") else path[:-3] + ".ru.md"


def rel(frm, to):
    """Relative link from the file `frm` to the file or folder `to` (both root-relative, posix)."""
    r = os.path.relpath(to, os.path.dirname(frm) or ".").replace(os.sep, "/")
    return r + "/" if to.endswith("/") and not r.endswith("/") else r


def lnk(frm, to, text):
    return "[%s](%s)" % (text, rel(frm, to))


# ---- headings and GitHub slugs ------------------------------------------------------------------------------------
def slug(text):
    """GitHub's heading anchor: lower case, drop everything but letters, digits, `_`, `-` and spaces, spaces to `-`."""
    t = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"<[^>]+>", "", t).replace("`", "").replace("*", "").strip().lower()
    return re.sub(r"[^\w\- ]", "", t, flags=re.U).replace(" ", "-")


def strip_nav(text):
    text = re.sub(r"(?m)^[^\n]*%s.*?%s" % (re.escape(START), re.escape(END)), "", text, flags=re.S)
    return re.sub(r"%s.*?%s" % (re.escape(FSTART), re.escape(FEND)), "", text, flags=re.S)


def headings(text):
    """[(level, text, slug)] of the headings outside code fences, with GitHub's `-1`, `-2` suffix for repeats."""
    out, seen, fence = [], {}, False
    for line in text.split("\n"):
        if re.match(r"^\s*(```|~~~)", line):
            fence = not fence
            continue
        m = None if fence else re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if m:
            s = slug(m.group(2))
            n = seen.get(s, 0)
            seen[s] = n + 1
            out.append((len(m.group(1)), re.sub(r"\s+", " ", m.group(2)), s if n == 0 else "%s-%d" % (s, n)))
    return out


def h2_list(body):
    """[(text, slug)] of the H2 headings; a page with a single H2 (the parts of BEYOND_MARKET_SIZE sit under it) also lists
    its H3 headings, as (text, slug, 1) which the header prints indented."""
    hs = headings(strip_nav(body))
    out = [(t, s) for lv, t, s in hs if lv == 2]
    if len(out) == 1:
        out += [(t, s, 1) for lv, t, s in hs if lv == 3]
    return out


# ---- header and footer --------------------------------------------------------------------------------------------
def prev_next_line(path, lang, parent, prev, nxt):
    """"← previous · all markets · next →"; prev / nxt are (stem, name) or None, parent is the index stem."""
    s = S[lang]
    allt = {VERT: s["allv"], ECO: s["alle"]}.get(parent, s["allm"])
    parts = []
    parts.append(lnk(path, ext(prev[0], lang), "← %s: %s" % (s["prev"], prev[1])) if prev else "← %s: %s" % (s["prev"], s["missing"]))
    parts.append(lnk(path, ext(parent, lang), allt))
    parts.append(lnk(path, ext(nxt[0], lang), "%s: %s →" % (s["nxt"], nxt[1])) if nxt else "%s: %s →" % (s["nxt"], s["missing"]))
    return " · ".join(parts)


MEDIA = "(max-width: 600px)"
_HEADERS = None


def header_picture(path):
    """The lines of the header picture of a page (picture, its description in italics), or [] when the page has none.
    The pictures are listed in docs/data/market_headers.json; the description is plain text, shown unfolded."""
    global _HEADERS
    if _HEADERS is None:
        f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "data", "market_headers.json")
        _HEADERS = json.load(open(f, encoding="utf-8"))["pages"] if os.path.exists(f) else {}
    lang = lang_of(path)
    h = _HEADERS.get(path[:-6] if lang == "ru" else path[:-3])
    if not h:
        return []
    src = rel(path, "docs/assets/sections/%s.%s.svg" % (h["header"], lang))
    mob = rel(path, "docs/assets/sections/%s-mobile.%s.svg" % (h["header"], lang))
    alt = h[lang].replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")
    return ['<picture><source media="%s" srcset="%s"><img src="%s" width="100%%" alt="%s"></picture>' % (MEDIA, mob, src, alt), "",
            "*%s*" % h[lang], ""]


def nav_header(path, title, purpose, h2s, parent=None, prev=None, nxt=None, note=None, crumb_name=None, see_also=None, intro=None):
    """The header region (without a trailing newline). `path` is the root-relative page path in its own language;
    `parent` is the index stem for pages below VERTICALS / ECOSYSTEM_DIRECTIONS; `crumb_name` is the name shown for the page."""
    lang = lang_of(path)
    s = S[lang]
    stem = path[:-6] if lang == "ru" else path[:-3]
    crumbs = [lnk(path, ext(ROOT_README, lang), s["root"]), lnk(path, ext(SECTION, lang), s["docs"])]
    if stem != HUB:
        crumbs.append(lnk(path, ext(HUB, lang), SHORT[HUB][lang == "ru"]))
    if parent:
        crumbs.append(lnk(path, ext(parent, lang), SHORT[parent][lang == "ru"]))
    crumbs.append(crumb_name or SHORT.get(stem, (title, title))[lang == "ru"])
    o = [s["sw"] % os.path.basename(twin(path)) + " " + START, "", " → ".join(crumbs[:-1]) + " → **" + crumbs[-1] + "**", "",
         '<div align="center">', "", "# " + title, "", "</div>", ""]
    if intro:
        o += [intro, ""]
    o += header_picture(path) + [purpose, ""]
    if note:
        o += [note, ""]
    if prev is not None or nxt is not None:
        o += [prev_next_line(path, lang, parent, prev, nxt), ""]
    if see_also:
        o += ["**%s:** %s" % (s["see"], see_also), ""]
    if h2s:
        o += ["**%s**" % s["on"], ""] + ["%s- [%s](#%s)" % ("  " * (len(h) > 2 and h[2]), h[0], h[1]) for h in h2s] + [""]
    o.append(END)
    return "\n".join(o)


UPDATED = "2026-12-30"
ENDING = {"en": ("Last updated", "Back to top", "Support", "if this work is valuable to you"),
          "ru": ("Последнее обновление", "Наверх", "Поддержать", "если эта работа для вас ценна")}


def ending(path, top="#", with_top=True):
    """The two last lines of a page, the same as on README and in the other ASRP hubs."""
    lang = lang_of(path)
    upd, back, sup, why = ENDING[lang]
    name = os.path.basename(path)[:-6 if lang == "ru" else -3]
    line = ["**%s:** %s" % (upd, UPDATED)] + (["[↑ %s](%s)" % (back, top)] if with_top else []) + ["[EN](%s.md)" % name, "[RU](%s.ru.md)" % name]
    return [" · ".join(line), "", "**%s:** %s — [asrp.tech/%s/patrons](https://asrp.tech/%s/patrons)" % (sup, why, lang, lang)]


def nav_footer(path, parent=None, prev=None, nxt=None):
    lang = lang_of(path)
    s = S[lang]
    rel_ = [lnk(path, ext(k, lang), SHORT[k][lang == "ru"]) for k in (HUB, MAP, FIND, BEYOND, METH, DEB, SEG, VAL, DATA)]
    o = [FSTART, "", "---", "", "**%s:** %s" % (s["related"], " · ".join(rel_)), ""]
    if prev is not None or nxt is not None:
        o += [prev_next_line(path, lang, parent, prev, nxt), ""]
    o += ["[↑ %s](#)" % s["top"], ""]
    if not path.startswith(HUB):          # the hub gets its ending from tools/build_nav.py
        o += ending(path, with_top=False) + [""]
    o += [FEND]
    return "\n".join(o)


def assemble(path, header, body, footer):
    """A whole generated page."""
    return header + "\n\n" + body.strip("\n") + "\n\n" + footer + "\n"


def page_title(text):
    """The H1 of a page: the one in its header region, else the first H1 of the body. Lines inside code fences are not
    headings: a shell comment `# ...` in a code block of the body must never become the title."""
    head = re.search(r"%s(.*?)%s" % (re.escape(START), re.escape(END)), text, re.S)
    for part in ([head.group(1)] if head else []) + [strip_nav(text)]:
        h1 = [t for lv, t, _ in headings(part) if lv == 1]
        if h1:
            return h1[0]
    return None


def refresh_file(root, path, header_fn):
    """Refresh the nav regions of a hand-written page; `header_fn(h2s, title)` returns (header, footer).
    The body is left as it is. A file without markers gets them: its old header (everything up to the first `</div>`,
    that is the language switch, breadcrumbs and title block) is replaced by the header region and the footer is appended."""
    p = os.path.join(root, path)
    text = open(p, encoding="utf-8").read()
    title = page_title(text) or os.path.basename(path)
    h2s = h2_list(text)
    header, footer = header_fn(h2s, title)
    hpat = re.compile(r"(?m)^[^\n]*%s.*?%s" % (re.escape(START), re.escape(END)), re.S)
    if hpat.search(text):
        text = hpat.sub(lambda _: header, text, count=1)
    else:
        i = text.find("</div>")
        if i < 0 or i > 2000:
            raise SystemExit("%s: no legacy header to replace" % path)
        text = header + text[i + len("</div>"):]
    fpat = re.compile(r"%s.*?%s" % (re.escape(FSTART), re.escape(FEND)), re.S)
    if fpat.search(text):
        text = fpat.sub(lambda _: footer, text, count=1)
    else:
        text = text.rstrip("\n") + "\n\n" + footer
    text = text.rstrip("\n") + "\n"
    if text != open(p, encoding="utf-8").read():
        open(p, "w", encoding="utf-8").write(text)


# ---- link checker -------------------------------------------------------------------------------------------------
LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)|(?:src|href)=\"([^\"]+)\"")


def _clean(text):
    text = re.sub(r"(?ms)^\s*(```|~~~).*?^\s*(```|~~~)[^\n]*$", "", text)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def anchors_of(path, cache):
    if path not in cache:
        text = open(path, encoding="utf-8").read()
        a = {s for _, _, s in headings(text)}
        a |= set(re.findall(r"""<a\s+(?:name|id)=["']([^"']+)["']""", text))
        cache[path] = a
    return cache[path]


def check_links(root, paths):
    """Errors for every relative link or `#anchor` in `paths` (root-relative) that does not resolve."""
    errs, cache = [], {}
    for rp in paths:
        p = os.path.join(root, rp)
        text = _clean(open(p, encoding="utf-8").read())
        for n, line in enumerate(text.split("\n"), 1):
            for m in LINK.finditer(line):
                tgt = m.group(1) or m.group(2)
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.\-]*:", tgt) or tgt.startswith("//"):
                    continue
                path_part, _, frag = tgt.partition("#")
                path_part = urllib.parse.unquote(path_part)
                dest = p if not path_part else os.path.normpath(os.path.join(os.path.dirname(p), path_part))
                if not os.path.exists(dest):
                    errs.append("%s:%d: link target does not exist: %s" % (rp, n, tgt))
                    continue
                if frag and dest.endswith(".md") and os.path.isfile(dest):
                    if urllib.parse.unquote(frag).lower() not in {a.lower() for a in anchors_of(dest, cache)}:
                        errs.append("%s:%d: anchor not found: %s" % (rp, n, tgt))
    return errs
