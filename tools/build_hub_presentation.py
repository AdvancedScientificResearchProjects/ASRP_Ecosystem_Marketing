#!/usr/bin/env python3
"""Front-page numbers and the three hub figures, all computed from the files of this repository.

    python3 tools/build_hub_presentation.py           # write figures, fill README slots
    python3 tools/build_hub_presentation.py --check   # exit 1 if a figure or a README slot is out of date

Figures (EN/RU, docs/assets/hub/):
    evidence-ledger  three ways the statements of this repository have been graded: the pages' own grade
                     (repo_check), the repository's market work against outside registers (check.result),
                     the corner verifier on each record (record_status)
    shelves          the repository as shelves by reader question: pages per shelf and corner findings per shelf
    claim-kinds      the hub claims of knowledge/claims.yaml as dots by kind: filled = passed, ring = open

README slots (README.md, README.ru.md, docs/README*.md):
    <!-- hub:KEY -->value<!-- /hub -->              one number or date from tools/hub_numbers.py (new sections)
    <!-- hub-block:NAME -->...<!-- /hub-block -->   a generated block (badge row)
    ANCHORS                                         numbers inside older sentences that the knowledge corner quotes
                                                    verbatim: rewritten in place, no markers

Visual rules (ASRP visual standard): each SVG has <title>, <desc>, viewBox; text is measured with the shared
measurer of tools/svgkit.py and the build stops if a label does not fit; statuses are words, colour is never
the only carrier; one token block below, with a light default and a dark variant (prefers-color-scheme), so
the figures read on GitHub in both themes. Bar lengths are proportional to the counts they show.
"""
import argparse
import collections
import datetime as dt
import os
import re
import shutil
import subprocess
import sys
import urllib.parse

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hub_numbers as hn  # noqa: E402
from svgkit import text_width, esc  # noqa: E402

ROOT = hn.ROOT
OUT = "docs/assets/hub"

# --- tokens ------------------------------------------------------------------------------------
W, M = 960, 36            # canvas width and side margin; phone twins use 480 and 20 (see render())
FS_TITLE, FS_HEAD, FS_BODY, FS_NOTE = 24, 18, 16, 15   # px at 960 wide; FS_NOTE is the floor
FONT = "'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
THEME = """
  .bg{fill:#f7f9fd} .frame{fill:none;stroke:#cfd8ec} .ink{fill:#121a33} .mut{fill:#46557d}
  .rule{stroke:#cfd8ec} .track{fill:#e7ecf7}
  @media (prefers-color-scheme: dark){
    .bg{fill:#0d1530} .frame{stroke:#2a3b78} .ink{fill:#e6ecff} .mut{fill:#a9b6e0}
    .rule{stroke:#2a3b78} .track{fill:#16224a}
  }
  text{font-family:%s}
""" % FONT
# Mid-tone fills, readable on both backgrounds; every one is paired with a word in the legend.
C_GREEN, C_AMBER, C_RED, C_GREY, C_BLUE, C_TEAL, C_SLATE = (
    "#2e9d6b", "#d39a1c", "#cf5a57", "#8b95b0", "#4f7fe0", "#2a9d8f", "#6c7896")


def fit(s, size, box, bold=False):
    w = text_width(s, size, bold)
    if w > box:
        raise SystemExit("TEXT DOES NOT FIT (%.0f > %.0f px): %r" % (w, box, s))
    return w


def t(x, y, s, size=FS_BODY, cls="ink", anchor="start", weight=400, box=None):
    if size < FS_NOTE:
        raise SystemExit("font below the floor: %r" % s)
    if box is not None:
        fit(s, size, box, weight >= 600)
    return ("<text x='%s' y='%s' font-size='%d' font-weight='%d' text-anchor='%s' class='%s'>%s</text>"
            % (x, y, size, weight, anchor, cls, esc(s)))


def wrap(s, size, width, bold=False):
    lines, cur = [], ""
    for word in s.split():
        cand = (cur + " " + word).strip()
        if text_width(cand, size, bold) <= width:
            cur = cand
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def svg(h, title, desc, body):
    return ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' "
            "aria-labelledby='t d'>\n<title id='t'>%s</title>\n<desc id='d'>%s</desc>\n<style>%s</style>\n"
            "<rect class='bg' x='0' y='0' width='%d' height='%d' rx='14'/>\n"
            "<rect class='frame' x='0.5' y='0.5' width='%d' height='%d' rx='14'/>\n%s\n</svg>\n"
            % (W, h, W, h, esc(title), esc(desc), THEME, W, h, W - 1, h - 1, "\n".join(body)))


def header(o, title, sub, y=44):
    for ln in wrap(title, FS_TITLE, W - 2 * M, True):
        o.append(t(M, y, ln, FS_TITLE, "ink", weight=700, box=W - 2 * M))
        y += 30
    for ln in wrap(sub, FS_BODY, W - 2 * M):
        o.append(t(M, y, ln, FS_BODY, "mut", box=W - 2 * M))
        y += 22
    return y + 18


def footer(o, y, s):
    lines = wrap(s, FS_NOTE, W - 2 * M)
    for i, ln in enumerate(lines):
        o.append(t(M, y + 20 * i, ln, FS_NOTE, "mut", box=W - 2 * M))
    return y + 20 * len(lines)


def rule(o, y):
    o.append("<line class='rule' x1='%d' x2='%d' y1='%d' y2='%d'/>" % (M, W - M, y, y))


def legend(o, x0, y, items, width):
    """Swatch + word + count, flowing onto new lines; returns the y below the legend."""
    x = x0
    for label, n, col in items:
        s = "%s %d" % (label, n)
        w = 22 + text_width(s, FS_BODY, True) + 26
        if x + w > x0 + width:
            x, y = x0, y + 28
        o.append("<rect x='%.1f' y='%d' width='14' height='14' rx='3' fill='%s'/>" % (x, y - 12, col))
        o.append(t("%.1f" % (x + 22), y, s, FS_BODY, "ink", weight=600))
        x += w
    return y + 16


def stacked(o, x, y, width, items, h=30):
    total = sum(n for _, n, _ in items)
    o.append("<rect class='track' x='%d' y='%d' width='%d' height='%d' rx='6'/>" % (x, y, width, h))
    cx = float(x)
    for _, n, col in items:
        if not n:
            continue
        w = width * n / total
        o.append("<rect x='%.2f' y='%d' width='%.2f' height='%d' fill='%s'/>" % (cx, y, w, h, col))
        cx += w
    return total


# --- texts -------------------------------------------------------------------------------------
TX = {
    "en": {
        "ledger_title": "Three ways the statements here have been graded",
        "ledger_sub": "Counted from knowledge/ (as of {as_of}). Each bar is one row's total; widths are shares of it.",
        "row1": "1. How the pages grade their own statements: {n} graded statements",
        "row2": "2. The repository's market work set its figures against outside registers: {n} checks",
        "row3": "3. An independent verifier read each record of the corner: {n} findings",
        "self": [("VERIFIED", C_GREEN), ("STATED", C_AMBER), ("NOT VERIFIED", C_RED), ("other grade", C_GREY)],
        "outside": [("consistent", C_GREEN), ("unconfirmed", C_AMBER), ("contradicted", C_RED),
                    ("not comparable", C_SLATE), ("not checked", C_GREY)],
        "record": [("proven", C_TEAL), ("stated", C_BLUE), ("open", C_GREY)],
        "ledger_note": ("Row 3 says whether a record is right, not whether a claim is true: proven = the page "
                        "really says it; stated = the record rests on a retelling; open = the verifier rejected the "
                        "record. No finding is above evidence level {emax}. Money statements are kept out of the corner. "
                        "Built by tools/build_hub_presentation.py."),
        "shelves_title": "What is on the shelves, and how much of it the corner has read",
        "shelves_sub": ("Pages are English Markdown files of each shelf (Russian twins not counted); findings are "
                        "records of the corner (knowledge/) taken from those pages."),
        "col_pages": "pages", "col_findings": "corner findings",
        "shelves": [("What is ASRP?", "front page, ecosystem, team, legal entities, roadmap, graph"),
                    ("How could it earn money?", "paths to money, valuation, funding, partnerships, money engine"),
                    ("Which markets, and how big?", "market analysis, target markets, market pages, registers"),
                    ("What research and IP back it?", "research and IP, track record, whitepapers"),
                    ("Who hears about it?", "media and channels, outreach")],
        "kept_out": "money statements are kept out of the corner",
        "kept_out_desc": "The money shelf has no findings because money statements are kept out of the corner.",
        "shelf_desc": "{q} {p} pages, {f} findings",
        "shelves_note": "Built by tools/build_hub_presentation.py from the file tree and knowledge/documents/*.yaml.",
        "kinds_title": "Claims about the repository as a whole: which passed the verifier",
        "kinds_sub": ("Each dot is one claim of knowledge/claims.yaml, carried by findings of at least two pages. "
                      "Filled dot = passed an independent verifier; ring = open, a lead that is not to be quoted."),
        "passed": "{p} passed, {o} open",
        "kinds": {"tension": "Pages grade the same thing differently",
                  "stronger-than-study": "A page says more than the study record",
                  "basis": "What the pages rest on",
                  "claim-check": "Figures checked against outside sources",
                  "recurring-idea": "One idea repeated across pages",
                  "drift": "Wording drifts (EN/RU, filings vs patents)",
                  "self-limit": "Pages limit their own claims",
                  "internal-inconsistency": "A page contradicts itself",
                  "gap": "A story without a record"},
        "kinds_note": "Built by tools/build_hub_presentation.py from knowledge/claims.yaml (as of {as_of}).",
    },
    "ru": {
        "ledger_title": "Три проверки утверждений этого репозитория",
        "ledger_sub": "Подсчитано по knowledge/ (на {as_of}). Каждая полоса — итог своей строки, ширины — доли от него.",
        "row1": "1. Как страницы сами оценивают свои утверждения: {n} оценённых утверждений",
        "row2": "2. Рыночная работа репозитория сверила его цифры с внешними реестрами: {n} проверок",
        "row3": "3. Независимый проверяющий прочитал каждую запись уголка: {n} выводов",
        "self": [("VERIFIED", C_GREEN), ("STATED", C_AMBER), ("NOT VERIFIED", C_RED), ("другая оценка", C_GREY)],
        "outside": [("согласуется", C_GREEN), ("не подтверждено", C_AMBER), ("опровергнуто", C_RED),
                    ("несопоставимо", C_SLATE), ("не проверено", C_GREY)],
        "record": [("proven", C_TEAL), ("stated", C_BLUE), ("open", C_GREY)],
        "ledger_note": ("Строка 3 говорит, верна ли запись, а не верно ли утверждение: proven — страница "
                        "действительно это говорит; stated — запись опирается на пересказ; open — проверяющий "
                        "отклонил запись. Ни один вывод не выше уровня доказательности {emax}. Денежные "
                        "утверждения в уголок не вносятся. Собрано tools/build_hub_presentation.py."),
        "shelves_title": "Что лежит на полках и сколько из этого прочитал уголок знаний",
        "shelves_sub": ("Страницы — английские Markdown-файлы полки (русские двойники не считаются); выводы — "
                        "записи уголка (knowledge/), взятые с этих страниц."),
        "col_pages": "страниц", "col_findings": "выводов уголка",
        "shelves": [("Что такое ASRP?", "главная, экосистема, команда, юрлица, дорожная карта, граф"),
                    ("Как это может зарабатывать?", "пути к деньгам, оценка, финансирование, партнёрства"),
                    ("Какие рынки и насколько велики?", "анализ рынков, целевые рынки, страницы рынков"),
                    ("Что за этим стоит: наука и IP?", "исследования и IP, кейсы, статьи"),
                    ("Кто об этом узнаёт?", "медиа и каналы, аутрич")],
        "kept_out": "денежные утверждения в уголок не вносятся",
        "kept_out_desc": "На денежной полке выводов нет: денежные утверждения в уголок не вносятся.",
        "shelf_desc": "{q} страниц {p}, выводов {f}",
        "shelves_note": "Собрано tools/build_hub_presentation.py по дереву файлов и knowledge/documents/*.yaml.",
        "kinds_title": "Утверждения о репозитории в целом: какие прошли проверку",
        "kinds_sub": ("Каждая точка — одно утверждение из knowledge/claims.yaml, на которое работают выводы "
                      "минимум двух страниц. Закрашенная — прошло независимую проверку; кольцо — open, "
                      "это зацепка, цитировать нельзя."),
        "passed": "прошло {p}, open {o}",
        "kinds": {"tension": "Страницы по-разному оценивают одно",
                  "stronger-than-study": "Страница сильнее записи исследования",
                  "basis": "На что опираются страницы",
                  "claim-check": "Цифры, сверенные с внешними источниками",
                  "recurring-idea": "Одна идея на нескольких страницах",
                  "drift": "Расходятся слова: EN/RU, заявка или патент",
                  "self-limit": "Страницы сами ограничивают себя",
                  "internal-inconsistency": "Страница противоречит сама себе",
                  "gap": "История без записи"},
        "kinds_note": "Собрано tools/build_hub_presentation.py по knowledge/claims.yaml (на {as_of}).",
    },
}

# Shelf of each English page: first matching prefix wins; a page that matches nothing stops the build.
SHELF_OF = [
    ("docs/PATHS_TO_MONEY", 1), ("docs/VALUATION", 1), ("docs/FUNDING", 1), ("docs/PARTNERSHIPS_AND_TERMS", 1),
    ("docs/MONEY_ENGINE_TZ", 1), ("docs/RECOMMENDATIONS", 1), ("docs/valuation/", 1), ("docs/money-engine/", 1),
    ("docs/MARKET_ANALYSIS", 2), ("docs/TARGET_MARKETS", 2), ("docs/market/", 2),
    ("docs/RESEARCH_AND_IP", 3), ("docs/TRACK_RECORD", 3), ("whitepaper/", 3),
    ("docs/MEDIA_AND_CHANNELS", 4), ("docs/OUTREACH", 4), ("docs/TUTTLE_LETTER_DRAFT", 4),
    ("README.md", 0), ("docs/ECOSYSTEM", 0), ("docs/TEAM", 0), ("docs/LEGAL_ENTITIES", 0), ("docs/ROADMAP", 0),
    ("graph/", 0),
]
SHELF_PAGES_GLOBS = ["README.md", "docs/*.md", "docs/market/**/*.md", "docs/valuation/**/*.md",
                     "docs/money-engine/**/*.md", "whitepaper/*.md", "graph/*.md"]
NOT_SHELVED = {"docs/README.md"}  # the index itself


def shelf(path):
    for prefix, i in SHELF_OF:
        if path == prefix or path.startswith(prefix):
            return i
    raise SystemExit("build_hub_presentation: page %s has no shelf; add it to SHELF_OF" % path)


def shelf_counts():
    import glob
    pages = collections.Counter()
    seen = set()
    for pat in SHELF_PAGES_GLOBS:
        for p in glob.glob(os.path.join(ROOT, pat), recursive=True):
            rel = os.path.relpath(p, ROOT)
            if rel.endswith(".ru.md") or rel in NOT_SHELVED or rel in seen:
                continue
            seen.add(rel)
            pages[shelf(rel)] += 1
    found = collections.Counter()
    by_file = collections.Counter(f["_file"] for f in hn.findings())
    for p in glob.glob(os.path.join(ROOT, "knowledge/documents/*.yaml")):
        doc = (yaml.safe_load(open(p, encoding="utf-8")) or {})["document"]
        found[shelf(doc["path"])] += by_file[os.path.splitext(os.path.basename(p))[0]]
    return pages, found


def kind_of(claim, lang):
    first = (claim.get("notes_en") or "").split("\n")[0]
    m = re.match(r"kind:\s*(\S+)", first)
    if not m:
        raise SystemExit("claim %s has no 'kind:' line in notes_en" % claim["id"])
    return m.group(1)


# --- figures -----------------------------------------------------------------------------------
def fig_ledger(lang, n):
    c = TX[lang]
    o = []
    y = header(o, c["ledger_title"], c["ledger_sub"].format(as_of=n["corner_as_of"]))
    rows = [
        (c["row1"].format(n=n["self_graded"]),
         [(l, n[k], col) for (l, col), k in zip(c["self"], ("self_verified", "self_stated", "self_not_verified", "self_other"))]),
        (c["row2"].format(n=n["outside_checks"]),
         [(l, n[k], col) for (l, col), k in zip(c["outside"], ("outside_consistent", "outside_unconfirmed",
                                                               "outside_contradicted", "outside_not_comparable",
                                                               "outside_not_checked"))]),
        (c["row3"].format(n=n["corner_findings"]),
         [(l, n[k], col) for (l, col), k in zip(c["record"], ("corner_proven", "corner_stated", "corner_open"))]),
    ]
    for label, items in rows:
        lines = wrap(label, FS_HEAD, W - 2 * M, True)
        for i, ln in enumerate(lines):
            o.append(t(M, y + 24 * i, ln, FS_HEAD, "ink", weight=700, box=W - 2 * M))
        y += 24 * (len(lines) - 1)
        stacked(o, M, y + 14, W - 2 * M, items)
        y = legend(o, M, y + 70, items, W - 2 * M) + 26
    rule(o, y - 8)
    y = footer(o, y + 16, c["ledger_note"].format(emax=n["evidence_max"]))
    desc = c["ledger_title"] + ". " + " ".join(
        "%s: %s." % (label, ", ".join("%s %d" % (l, k) for l, k, _ in items)) for label, items in rows)
    return svg(y + 14, c["ledger_title"], desc, o)


def fig_shelves(lang, n):
    c = TX[lang]
    pages, found = shelf_counts()
    o = []
    y = header(o, c["shelves_title"], c["shelves_sub"])
    phone = W < 600
    pmax, fmax = max(pages.values()), max(found.values()) or 1
    if not phone:   # three columns: question | pages | findings
        lw, px, fx, bw_max = 360, 420, 680, 160
        o.append(t(px, y, c["col_pages"], FS_BODY, "mut", weight=700, box=bw_max + 50))
        o.append(t(fx, y, c["col_findings"], FS_BODY, "mut", weight=700, box=W - M - fx))
        y += 18
    else:           # one column: question, then a pages bar and a findings bar under it
        lw, px, fx, bw_max = W - 2 * M, None, None, W - 2 * M - 200
    rows_desc = []

    def bar(x0, yy, val, vmax, col, label=None):
        if label:
            o.append(t(M, yy + 14, label, FS_NOTE, "mut", weight=600, box=140))
        o.append("<rect class='track' x='%d' y='%d' width='%d' height='18' rx='4'/>" % (x0, yy, bw_max))
        if val:
            o.append("<rect x='%d' y='%d' width='%.1f' height='18' rx='4' fill='%s'/>" % (x0, yy, bw_max * val / vmax, col))
        o.append(t(x0 + bw_max + 8, yy + 15, str(val), FS_BODY, "ink", weight=700, box=42))

    for i, (q, what) in enumerate(c["shelves"]):
        rule(o, y)
        q_lines = wrap(q, FS_HEAD, lw, True)
        for j, ln in enumerate(q_lines):
            o.append(t(M, y + 28 + 22 * j, ln, FS_HEAD, "ink", weight=700, box=lw))
        what_lines = wrap(what, FS_NOTE, lw)
        ty = y + 28 + 22 * len(q_lines)
        for j, ln in enumerate(what_lines):
            o.append(t(M, ty + 19 * j, ln, FS_NOTE, "mut", box=lw))
        kept = wrap(c["kept_out"], FS_NOTE, (W - M - fx) if not phone else lw) if (found[i] == 0 and i == 1) else []
        if not phone:
            bar(px, y + 16, pages[i], pmax, C_BLUE)
            bar(fx, y + 16, found[i], fmax, C_TEAL)
            for j, ln in enumerate(kept):
                o.append(t(fx, y + 56 + 19 * j, ln, FS_NOTE, "mut", box=W - M - fx))
            y = max(ty + 19 * len(what_lines), y + 56 + 19 * len(kept)) + 8
        else:
            by = ty + 19 * len(what_lines) + 4
            bar(M + 150, by, pages[i], pmax, C_BLUE, c["col_pages"])
            bar(M + 150, by + 26, found[i], fmax, C_TEAL, c["col_findings"])
            y = by + 52
            for j, ln in enumerate(kept):
                o.append(t(M, y + 12 + 19 * j, ln, FS_NOTE, "mut", box=lw))
            y += 19 * len(kept) + 8
        rows_desc.append(c["shelf_desc"].format(q=q, p=pages[i], f=found[i]))
    rule(o, y)
    y = footer(o, y + 26, c["shelves_note"])
    desc = c["shelves_title"] + ". " + "; ".join(rows_desc) + ". " + c["kept_out_desc"]
    return svg(y + 14, c["shelves_title"], desc, o)


def fig_kinds(lang, n):
    c = TX[lang]
    claims = (yaml.safe_load(open(os.path.join(ROOT, "knowledge/claims.yaml"), encoding="utf-8")) or {})["claims"]
    groups = collections.OrderedDict()
    for cl in claims:
        groups.setdefault(kind_of(cl, lang), []).append((cl.get("verification") or {}).get("semantic") == "pass")
    order = sorted(groups, key=lambda k: (-len(groups[k]), k))
    phone = W < 600
    o = []
    y = header(o, c["kinds_title"], c["kinds_sub"])
    desc = []
    for k in order:
        if k not in c["kinds"]:
            raise SystemExit("claim kind %r has no label; add it to TX" % k)
        flags = sorted(groups[k], reverse=True)
        p, op = sum(flags), len(flags) - sum(flags)
        count = c["passed"].format(p=p, o=op)
        rule(o, y)
        if not phone:
            o.append(t(M, y + 28, c["kinds"][k], FS_HEAD, "ink", weight=700, box=490))
            dx, dy, cy = 546, 0, y + 22
            o.append(t(W - M, y + 28, count, FS_BODY, "mut", "end", 600, box=170))
            step = 42
        else:
            lines = wrap(c["kinds"][k], FS_HEAD, W - 2 * M, True)
            for j, ln in enumerate(lines):
                o.append(t(M, y + 26 + 22 * j, ln, FS_HEAD, "ink", weight=700, box=W - 2 * M))
            cy = y + 26 + 22 * len(lines) + 4
            dx = M + 10
            o.append(t(W - M, cy + 6, count, FS_BODY, "mut", "end", 600, box=170))
            step = cy - y + 22
        if dx + len(flags) * 26 > W - M - 180:
            raise SystemExit("too many claims of kind %s for one row" % k)
        for j, ok in enumerate(flags):
            cx = dx + j * 26
            if ok:
                o.append("<circle cx='%d' cy='%d' r='10' fill='%s'/>" % (cx, cy, C_TEAL))
            else:
                o.append("<circle cx='%d' cy='%d' r='9' fill='none' stroke='%s' stroke-width='3'/>" % (cx, cy, C_GREY))
        desc.append("%s: %s" % (c["kinds"][k], count))
        y += step
    rule(o, y)
    y = footer(o, y + 26, c["kinds_note"].format(as_of=n["corner_as_of"]))
    return svg(y + 14, c["kinds_title"], c["kinds_title"] + ". " + "; ".join(desc) + ".", o)


def render(fn, lang, n, phone=False):
    """Draw one figure at desktop width (960) or as its phone twin (480 wide, the repository's phone rule)."""
    global W, M
    W, M = (480, 20) if phone else (960, 36)
    try:
        return fn(lang, n)
    finally:
        W, M = 960, 36


FIGURES = {"evidence-ledger": fig_ledger, "shelves": fig_shelves, "claim-kinds": fig_kinds}

# --- README slots ------------------------------------------------------------------------------
MONTHS_RU = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября",
             "ноября", "декабря"]


def fmt(key, value, lang):
    if key == "last_updated_long":
        d = dt.date.fromisoformat(value)
        return ("%d %s %d" % (d.day, d.strftime("%B"), d.year)) if lang == "en" else \
            ("%d %s %d" % (d.day, MONTHS_RU[d.month - 1], d.year))
    return str(value)


def badge(label, message, color, link=None, alt=None):
    enc = lambda s: urllib.parse.quote(s.replace("-", "--").replace("_", "__").replace(" ", "_"), safe="_.~·")
    img = "![%s](https://img.shields.io/badge/%s-%s-%s?style=flat-square)" % (
        alt or "%s: %s" % (label, message), enc(label), enc(message), color)
    return "[%s](%s)" % (img, link) if link else img


def blocks(n, lang, readme_dir=""):
    ru = lang == "ru"
    sfx = ".ru.md" if ru else ".md"
    ev = (("%d выводов · прошли %d · open %d" if ru else "%d findings · %d passed · %d open")
          % (n["corner_findings"], n["corner_passed"], n["corner_open"]))
    return {"badges": " ".join([
        badge("Публикации" if ru else "Publications",
              ("%d в списке" if ru else "%d listed") % n["publications"], "34d399"),
        badge("IP", ("%d заявок KZ · %d PCT · %d авторское право США" if ru else
                     "%d KZ applications · %d PCT · %d US copyright") % (n["kz_applications"], n["pct"], n["us_copyright"]),
              "1f6feb"),
        badge("Исследования" if ru else "Studies",
              ("%d в списке · %d со ссылкой на репозиторий" if ru else "%d listed · %d with a repository link")
              % (n["studies"], n["studies_linked"]), "8957e5"),
        badge("Уголок знаний" if ru else "Knowledge corner", ev, "2a9d8f", "docs/knowledge/README%s" % sfx),
    ])}


SLOT = re.compile(r"<!-- hub:(\w+) -->(.*?)<!-- /hub -->")
BLOCK = re.compile(r"(<!-- hub-block:(\w+) -->\n)(.*?)(\n<!-- /hub-block -->)", re.S)
SLOTTED = ["README.md", "README.ru.md", "docs/README.md", "docs/README.ru.md"]


# Numbers inside sentences that existed before the slots: they stay plain text (the knowledge corner quotes these
# sentences verbatim), and the script rewrites the number in place. Each pattern must match exactly `count` times in
# its file, so a reworded sentence stops the build instead of being skipped silently.
ANCHORS = {
    "README.md": [
        ("live", r"\d+(?= public services online)", 1),
        ("development", r"\d+(?= components listed as in active development)", 1),
        ("planned", r"\d+(?=\s+planned, and \d+ research studies)", 1),
        ("studies", r"(?<=planned, and )\d+(?= research studies)", 1),
        ("studies_preregistration_planned", r"\d+(?= at the\s+planned-preregistration stage)", 1),
        ("ip_doc_repos", r"\d+(?= public\s+(?:patent-)?documentation repositories)", 2),
        ("publications", r"\d+(?= publications\s+listed on ResearchGate| canonical publications| rows in the list)", 3),
        ("journal_articles", r"\d+(?= journal articles, \d+ technical report)", 2),
        ("reports", r"\d+(?= technical report[).])", 2),
        ("kz_applications", r"\d+(?= Kazpatent applications \+)", 2),
        ("pct", r"(?<=Kazpatent applications \+ )\d+(?= PCT)", 2),
        ("us_copyright", r"\d+(?= US\s+copyright(?:,| \(TXu))", 2),
        ("graph_entities", r"\d+(?=\s*(?:>\s*)?entities\b)", 3),
        ("graph_connections", r"(?<!said )\b\d+(?= connections)", 2),
        ("last_updated_long", r"(?<=Last updated: )\d{1,2} [A-Z][a-z]+ \d{4}", 1),
    ],
    "README.ru.md": [
        ("live", r"\d+(?= публичн\w+ сервис\w* в сети)", 1),
        ("development", r"\d+(?= компонент\w*, которые проект относит)", 1),
        ("planned", r"\d+(?= в планах и \d+ исследований)", 1),
        ("studies", r"(?<=в планах и )\d+(?= исследований)", 1),
        ("studies_preregistration_planned", r"\d+(?= на стадии запланированной предрегистрации)", 1),
        ("ip_doc_repos", r"\d+(?=\s+публичных репозиториев с (?:патентной )?документацией)", 2),
        ("publications", r"\d+(?= публикаций в списке на ResearchGate| канонических публикаций)|(?<=В списке )\d+(?= строк)", 3),
        ("journal_articles", r"\d+(?= журнальных стат\w+(?:,| и) \d+ технический отчёт)", 2),
        ("reports", r"\d+(?= технический отчёт[).])", 2),
        ("kz_applications", r"\d+(?= заявок в\s+Казпатент \+)", 2),
        ("pct", r"(?:(?<=в Казпатент \+ )|(?<=в\n  Казпатент \+ ))\d+(?= PCT)", 2),
        ("us_copyright", r"\d+(?= регистрация\s+авторского права)", 2),
        ("graph_entities", r"\d+(?=\s*(?:>\s*)?сущност)", 3),
        ("graph_connections", r"(?<!было )\b\d+(?= связ)", 2),
        ("last_updated_long", r"(?<=Последнее обновление: )\d{1,2} [а-я]+ \d{4}", 1),
    ],
}


def fill(text, n, lang, rel=None):
    vals = dict(n, last_updated_long=n["last_updated"])
    for key, rx, count in ANCHORS.get(rel, []):
        found = len(re.findall(rx, text))
        if found != count:
            raise SystemExit("%s: number anchor %s matched %d times, expected %d" % (rel, key, found, count))
        text = re.sub(rx, fmt(key, vals[key], lang), text)

    def one(m):
        if m.group(1) not in vals:
            raise SystemExit("unknown hub slot %r" % m.group(1))
        return "<!-- hub:%s -->%s<!-- /hub -->" % (m.group(1), fmt(m.group(1), vals[m.group(1)], lang))
    text = SLOT.sub(one, text)
    bl = blocks(n, lang)
    return BLOCK.sub(lambda m: m.group(1) + bl[m.group(2)] + m.group(4), text)


def outputs():
    n = hn.all_numbers()
    out = {}
    for name, fn in FIGURES.items():
        for lang in ("en", "ru"):
            out["%s/%s.%s.svg" % (OUT, name, lang)] = render(fn, lang, n)
            out["%s/%s-mobile.%s.svg" % (OUT, name, lang)] = render(fn, lang, n, phone=True)
    for rel in SLOTTED:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            out[rel] = fill(fh.read(), n, "ru" if rel.endswith(".ru.md") else "en", rel)
    return out


def render_png(rels):
    """PNG twin of each new or changed figure at 1.5x (the repository's twin rule; gate0_inventory checks it)."""
    tool = shutil.which("rsvg-convert") or "/opt/homebrew/bin/rsvg-convert"
    if not os.path.exists(tool):
        print("rsvg-convert not found: PNG twins not rendered", file=sys.stderr)
        return
    for rel in rels:
        src = os.path.join(ROOT, rel)
        subprocess.run([tool, "-z", "1.5", src, "-o", src[:-4] + ".png"], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    stale = []
    for rel, content in outputs().items():
        p = os.path.join(ROOT, rel)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if old != content:
            stale.append(rel)
            if not a.check:
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, "w", encoding="utf-8") as fh:
                    fh.write(content)
    if not a.check:
        render_png([r for r in stale if r.endswith(".svg")])
    if a.check:
        if stale:
            print("out of date (run python3 tools/build_hub_presentation.py):\n  " + "\n  ".join(stale))
            return 1
        print("hub presentation up to date")
        return 0
    print("updated %d file(s)%s" % (len(stale), (": " + ", ".join(stale)) if stale else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
