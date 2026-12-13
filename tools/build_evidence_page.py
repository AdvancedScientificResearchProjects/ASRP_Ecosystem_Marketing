#!/usr/bin/env python3
"""The page "How much of this holds up" (docs/HOW_MUCH_HOLDS_UP(.ru).md) and its three figures, computed from knowledge/.

    python3 tools/build_evidence_page.py           # write the figures (SVG + PNG twin) and the two pages
    python3 tools/build_evidence_page.py --check   # exit 1 if a figure or a page is out of date

Figures (docs/assets/hub/, EN/RU, desktop 1200 wide and a 480-wide phone twin):
    evidence-ledger  three ways the statements of this repository have been graded: the pages' own grade
                     (repo_check), the repository's market work against outside registers (check.result),
                     the corner verifier on each record (record_status)
    claim-kinds      the hub claims of knowledge/claims.yaml by kind: filled dot = passed, ring = open
    shelves          the repository as shelves by reader question: pages per shelf and corner findings per shelf

Drawn with this repository's own kit (tools/svgkit.py: dark canvas, token colours, measured text that must fit,
nothing below FS_MIN), the same visual language as tools/build_visuals.py and tools/mobile_visuals.py. Statuses are
words; colour and shape only repeat them. Bar lengths are proportional to the counts they show. Counts come from
tools/hub_numbers.py; nothing is typed by hand. The page markup (phone twin, folded figure description) comes from
tools/mobile_pictures.py, so its --check agrees with this script.
"""
import argparse
import collections
import glob
import os
import re
import shutil
import subprocess
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hub_numbers as hn  # noqa: E402
import mobile_pictures  # noqa: E402
from svgkit import (INK, MUTED, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, PANEL, LINE, RADIUS,  # noqa: E402
                    FS_BODY, FS_KICKER, FS_SMALL, FS_MIN, ROOT, svg_open, text, text_width, wrap)

OUT = "docs/assets/hub"
PAGE = "docs/HOW_MUCH_HOLDS_UP"
DESK_W, PHONE_W = 1200, 480
SOLID = "#0d1530"  # BG1 of the kit: a flat ground under the gradient, so contrast can be measured

# --- texts -------------------------------------------------------------------------------------
TX = {
    "en": {
        "tag": "ASRP · KNOWLEDGE",
        "ledger_title": "Three ways the statements here have been graded",
        "ledger_sub": "Counted from knowledge/ (as of {as_of}); each bar is one row's total, widths are shares of it",
        "row1": "1. How the pages grade their own statements: {n} graded statements",
        "row2": "2. The repository's market work set its figures against outside registers: {n} checks",
        "row3": "3. An independent verifier read each record of the corner: {n} findings",
        "self": ["VERIFIED", "STATED", "NOT VERIFIED", "other grade"],
        "outside": ["consistent", "unconfirmed", "contradicted", "not comparable", "not checked"],
        "record": ["proven", "stated", "open"],
        "ledger_note": ("Row 3 says whether a record is right, not whether a claim is true: proven = the page really "
                        "says it; stated = the record rests on a retelling; open = the verifier rejected the record. "
                        "No finding is above evidence level {emax}. Money statements are kept out of the corner."),
        "kinds_title": "Claims about the repository as a whole",
        "kinds_sub": "Each dot is one claim of knowledge/claims.yaml (as of {as_of}), carried by two or more pages",
        "kinds_legend": [("passed the verifier", True), ("open: a lead, not to be quoted", False)],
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
        "shelves_title": "What is on the shelves, and how much of it the corner has read",
        "shelves_sub": "English pages per shelf (Russian twins not counted); findings of knowledge/ from those pages",
        "col_pages": "pages", "col_findings": "corner findings",
        "shelves": [("What is ASRP?", "front page, ecosystem, team, legal entities, roadmap, graph"),
                    ("How could it earn money?", "paths to money, valuation, funding, partnerships, money engine"),
                    ("Which markets, and how big?", "market analysis, target markets, market pages, registers"),
                    ("What research and IP back it?", "research and IP, track record, whitepapers"),
                    ("Who hears about it?", "media and channels, outreach")],
        "kept_out": "money statements are kept out of the corner",
        "shelf_desc": "{q} {p} pages, {f} findings",
        "foot": "Built by tools/build_evidence_page.py from knowledge/.",
    },
    "ru": {
        "tag": "ASRP · ЗНАНИЯ",
        "ledger_title": "Три проверки утверждений этого репозитория",
        "ledger_sub": "Подсчитано по knowledge/ (на {as_of}); полоса — итог строки, ширины — доли от него",
        "row1": "1. Как страницы сами оценивают свои утверждения: {n} оценённых утверждений",
        "row2": "2. Рыночная работа репозитория сверила его цифры с внешними реестрами: {n} проверок",
        "row3": "3. Независимый проверяющий прочитал каждую запись уголка: {n} выводов",
        "self": ["VERIFIED", "STATED", "NOT VERIFIED", "другая оценка"],
        "outside": ["согласуется", "не подтверждено", "опровергнуто", "несопоставимо", "не проверено"],
        "record": ["proven", "stated", "open"],
        "ledger_note": ("Строка 3 говорит, верна ли запись, а не верно ли утверждение: proven — страница "
                        "действительно это говорит; stated — запись опирается на пересказ; open — проверяющий "
                        "отклонил запись. Ни один вывод не выше уровня доказательности {emax}. Денежные "
                        "утверждения в уголок не вносятся."),
        "kinds_title": "Утверждения о репозитории в целом",
        "kinds_sub": "Каждая точка — утверждение из knowledge/claims.yaml (на {as_of}), его несут две и более страниц",
        "kinds_legend": [("прошло проверку", True), ("open: зацепка, цитировать нельзя", False)],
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
        "shelves_title": "Что лежит на полках и сколько из этого прочитал уголок знаний",
        "shelves_sub": "Английские страницы полки (русские двойники не считаются); выводы knowledge/ с этих страниц",
        "col_pages": "страниц", "col_findings": "выводов уголка",
        "shelves": [("Что такое ASRP?", "главная, экосистема, команда, юрлица, дорожная карта, граф"),
                    ("Как это может зарабатывать?", "пути к деньгам, оценка, финансирование, партнёрства"),
                    ("Какие рынки и насколько велики?", "анализ рынков, целевые рынки, страницы рынков"),
                    ("Что за этим стоит: наука и IP?", "исследования и IP, кейсы, статьи"),
                    ("Кто об этом узнаёт?", "медиа и каналы, аутрич")],
        "kept_out": "денежные утверждения в уголок не вносятся",
        "shelf_desc": "{q} страниц {p}, выводов {f}",
        "foot": "Собрано tools/build_evidence_page.py по knowledge/.",
    },
}
SELF_COL = [GREEN, GOLD, AMBER, MUTED]
OUTSIDE_COL = [GREEN, GOLD, AMBER, VIOLET, MUTED]
RECORD_COL = [TEAL, BLUE, MUTED]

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
NOT_SHELVED = {"docs/README.md", PAGE + ".md"}  # the index and this page itself (a view of the corner, not a shelf)


def shelf(path):
    for prefix, i in SHELF_OF:
        if path == prefix or path.startswith(prefix):
            return i
    raise SystemExit("build_evidence_page: page %s has no shelf; add it to SHELF_OF" % path)


def shelf_counts():
    pages, seen = collections.Counter(), set()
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


def claim_kinds():
    claims = (yaml.safe_load(open(os.path.join(ROOT, "knowledge/claims.yaml"), encoding="utf-8")) or {})["claims"]
    groups = {}
    for cl in claims:
        m = re.match(r"kind:\s*(\S+)", (cl.get("notes_en") or "").split("\n")[0])
        if not m:
            raise SystemExit("claim %s has no 'kind:' line in notes_en" % cl["id"])
        groups.setdefault(m.group(1), []).append((cl.get("verification") or {}).get("semantic") == "pass")
    return [(k, sorted(groups[k], reverse=True)) for k in sorted(groups, key=lambda k: (-len(groups[k]), k))]


# --- drawing (svgkit language) -------------------------------------------------------------------
class Fig:
    """One figure at one width: the kit's dark canvas, a tag, a wrapped heading, panels."""

    def __init__(self, w):
        self.w, self.pad, self.o = w, 24, []
        self.phone = w < 600

    def lines(self, x, y, s, size, fill, weight=400, width=None, lh=None):
        """Wrapped text from baseline y; returns the baseline after the block."""
        lh = lh or round(size * 1.35)
        for ln in wrap(s, size, width or self.w - 2 * self.pad, weight >= 600):
            self.o.append(text(x, y, ln, size, fill, "start", weight))
            y += lh
        return y

    def header(self, tag, title, sub):
        p, w = self.pad, self.w
        if self.phone:
            self.o.append(text(p, 40, tag, FS_MIN, TEAL, "start", 700, 1.5, w - 2 * p))
            y = self.lines(p, 74, title, 24, INK, 700, lh=30)
        else:
            self.o.append(text(w - p, 46, tag, FS_KICKER, TEAL, "end", 700, 2, 280))
            y = self.lines(p, 46, title, 26, INK, 700, w - 2 * p - 320, 32)
        return self.lines(p, y + 2, sub, FS_MIN if self.phone else FS_KICKER, MUTED, lh=21 if self.phone else 23) + 6

    def panel(self, y, h):
        self.o.append("<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' stroke='%s'/>"
                      % (self.pad - 8, y, self.w - 2 * self.pad + 16, h, RADIUS, PANEL, LINE))

    def svg(self, h, title, desc):
        return (svg_open(self.w, h, title, desc)
                + "<rect x='6' y='6' width='%d' height='%d' rx='14' fill='%s' fill-opacity='0.35'/>\n" % (self.w - 12, h - 12, SOLID)
                + "\n".join(self.o) + "\n</svg>\n")


def panels(fig, y, rows):
    """rows: callables drawing at (top) and returning their bottom; each is put on a PANEL card."""
    for draw in rows:
        start = len(fig.o)
        bottom = draw(y + 14)
        fig.o.insert(start, None)  # placeholder for the card, drawn below the content
        fig.o[start] = ("<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' stroke='%s'/>"
                        % (fig.pad - 8, y, fig.w - 2 * fig.pad + 16, bottom - y + 6, RADIUS, PANEL, LINE))
        y = bottom + 20
    return y


def legend_flow(fig, x0, y, items, width):
    """Swatch + 'word n' items flowing onto new lines; returns the baseline after the legend."""
    x = x0
    for label, n, col in items:
        s = "%s %d" % (label, n)
        w = 22 + text_width(s, FS_SMALL, True) + 24
        if x + w > x0 + width:
            x, y = x0, y + 26
        fig.o.append("<rect x='%.1f' y='%d' width='14' height='14' rx='3' fill='%s'/>" % (x, y - 12, col))
        fig.o.append(text("%.1f" % (x + 22), y, s, FS_SMALL, INK, "start", 600))
        x += w
    return y + 10


def stacked(fig, x, y, width, items, h=26):
    total = sum(n for _, n, _ in items)
    fig.o.append("<rect x='%d' y='%d' width='%d' height='%d' rx='6' fill='%s'/>" % (x, y, width, h, LINE))
    cx = float(x)
    for _, n, col in items:
        if n:
            w = width * n / total
            fig.o.append("<rect x='%.2f' y='%d' width='%.2f' height='%d' fill='%s'/>" % (cx, y, w, h, col))
            cx += w


def footer(fig, y, s):
    return fig.lines(fig.pad, y, s, FS_MIN if fig.phone else FS_SMALL, MUTED, lh=21)


def fig_ledger(lang, n, w):
    c, f = TX[lang], Fig(w)
    y = f.header(c["tag"], c["ledger_title"], c["ledger_sub"].format(as_of=n["corner_as_of"]))
    rows = [
        (c["row1"].format(n=n["self_graded"]), list(zip(c["self"], (n["self_verified"], n["self_stated"],
                                                                   n["self_not_verified"], n["self_other"]), SELF_COL))),
        (c["row2"].format(n=n["outside_checks"]), list(zip(c["outside"], (n["outside_consistent"], n["outside_unconfirmed"],
                                                                         n["outside_contradicted"], n["outside_not_comparable"],
                                                                         n["outside_not_checked"]), OUTSIDE_COL))),
        (c["row3"].format(n=n["corner_findings"]), list(zip(c["record"], (n["corner_proven"], n["corner_stated"],
                                                                         n["corner_open"]), RECORD_COL))),
    ]
    inner = w - 2 * f.pad - 16
    x = f.pad + 8

    def row(label, items):
        def draw(top):
            yy = f.lines(x, top + 18, label, FS_BODY, INK, 700, inner, 23)
            stacked(f, x, yy - 8, inner, items)
            return legend_flow(f, x, yy + 44, items, inner)
        return draw

    y = panels(f, y + 4, [row(lbl, it) for lbl, it in rows])
    y = footer(f, y + 8, c["ledger_note"].format(emax=n["evidence_max"]) + " " + c["foot"])
    desc = c["ledger_title"] + ". " + " ".join(
        "%s: %s." % (lbl, ", ".join("%s %d" % (l, k) for l, k, _ in it)) for lbl, it in rows)
    return f.svg(y + 8, c["ledger_title"], desc)


def fig_kinds(lang, n, w):
    c, f = TX[lang], Fig(w)
    y = f.header(c["tag"], c["kinds_title"], c["kinds_sub"].format(as_of=n["corner_as_of"]))
    x = f.pad
    for label, ok in c["kinds_legend"]:  # the legend says in words what a filled dot and a ring mean
        f.o.append(dot(x + 9, y - 5, ok))
        f.o.append(text(x + 26, y, label, FS_SMALL, INK if ok else MUTED, "start", 600))
        x += 26 + text_width(label, FS_SMALL, True) + 30
        if f.phone:
            x, y = f.pad, y + 26
    y += 10 if f.phone else 24
    kinds = claim_kinds()
    inner = w - 2 * f.pad - 16
    desc = []

    def row(k, flags):
        if k not in c["kinds"]:
            raise SystemExit("claim kind %r has no label; add it to TX" % k)
        p, op = sum(flags), len(flags) - sum(flags)
        count = c["passed"].format(p=p, o=op)
        desc.append("%s: %s" % (c["kinds"][k], count))

        def draw(top):
            lx = f.pad + 8
            if f.phone:
                yy = f.lines(lx, top + 18, c["kinds"][k], FS_BODY, INK, 700, inner, 22)
                cy = yy + 2
                f.o.append(text(w - f.pad - 8, cy + 6, count, FS_SMALL, GOLD, "end", 700, 0, 200))
                for j, ok in enumerate(flags):
                    f.o.append(dot(lx + 10 + j * 26, cy, ok))
                return cy + 16
            f.o.append(text(lx, top + 18, c["kinds"][k], FS_BODY, INK, "start", 700, 0, 560))
            f.o.append(text(w - f.pad - 8, top + 18, count, FS_SMALL, GOLD, "end", 700, 0, 220))
            for j, ok in enumerate(flags):
                f.o.append(dot(lx + 600 + j * 26, top + 12, ok))
            return top + 26

        return draw

    y = panels(f, y, [row(k, flags) for k, flags in kinds])
    y = footer(f, y + 8, c["foot"])
    return f.svg(y + 8, c["kinds_title"], c["kinds_title"] + ". " + "; ".join(desc) + ".")


def dot(cx, cy, ok):
    if ok:
        return "<circle cx='%s' cy='%s' r='9' fill='%s'/>" % (cx, cy, TEAL)
    return "<circle cx='%s' cy='%s' r='8' fill='none' stroke='%s' stroke-width='3'/>" % (cx, cy, MUTED)


def fig_shelves(lang, n, w):
    c, f = TX[lang], Fig(w)
    pages, found = shelf_counts()
    y = f.header(c["tag"], c["shelves_title"], c["shelves_sub"])
    pmax, fmax = max(pages.values()), max(found.values()) or 1
    inner = w - 2 * f.pad - 16
    lx = f.pad + 8
    if f.phone:
        bx, bw = lx + 150, inner - 150 - 44
    else:
        lw, px, fx, bw = 470, 520, 840, 240
    desc = []

    def bar(x0, yy, val, vmax, col):
        f.o.append("<rect x='%d' y='%d' width='%d' height='16' rx='4' fill='%s'/>" % (x0, yy, bw, LINE))
        if val:
            f.o.append("<rect x='%d' y='%d' width='%.1f' height='16' rx='4' fill='%s'/>" % (x0, yy, bw * val / vmax, col))
        f.o.append(text(x0 + bw + 8, yy + 14, str(val), FS_SMALL, INK, "start", 700, 0, 40))

    if not f.phone:  # column heads above the cards
        f.o.append(text(px, y + 6, c["col_pages"], FS_SMALL, BLUE, "start", 700, 0, bw))
        f.o.append(text(fx, y + 6, c["col_findings"], FS_SMALL, TEAL, "start", 700, 0, bw))
        y += 20

    def row(i, q, what):
        desc.append(c["shelf_desc"].format(q=q, p=pages[i], f=found[i]))
        kept = found[i] == 0 and i == 1

        def draw(top):
            if f.phone:
                yy = f.lines(lx, top + 18, q, FS_BODY, INK, 700, inner, 22)
                yy = f.lines(lx, yy, what, FS_MIN, MUTED, width=inner, lh=20)
                for label, val, vmax, col in ((c["col_pages"], pages[i], pmax, BLUE),
                                              (c["col_findings"], found[i], fmax, TEAL)):
                    f.o.append(text(lx, yy + 10, label, FS_MIN, col, "start", 700, 0, 140))
                    bar(bx, yy - 3, val, vmax, col)
                    yy += 26
                if kept:
                    yy = f.lines(lx, yy + 4, c["kept_out"], FS_MIN, GOLD, 600, inner, 20)
                return yy - 6
            yy = f.lines(lx, top + 18, q, FS_BODY, INK, 700, lw, 22)
            yy = f.lines(lx, yy, what, FS_SMALL, MUTED, width=lw, lh=21)
            bar(px, top + 4, pages[i], pmax, BLUE)
            bar(fx, top + 4, found[i], fmax, TEAL)
            ky = top + 46
            if kept:
                ky = f.lines(fx, ky, c["kept_out"], FS_MIN, GOLD, 600, w - f.pad - 8 - fx, 20)
            return max(yy, ky) - 6

        return draw

    y = panels(f, y, [row(i, q, what) for i, (q, what) in enumerate(c["shelves"])])
    y = footer(f, y + 8, c["foot"])
    tail = (" " + c["kept_out"][0].upper() + c["kept_out"][1:] + ".") if found[1] == 0 else ""
    return f.svg(y + 8, c["shelves_title"], c["shelves_title"] + ". " + "; ".join(desc) + "." + tail)


FIGURES = {"evidence-ledger": fig_ledger, "claim-kinds": fig_kinds, "shelves": fig_shelves}


# --- the page ------------------------------------------------------------------------------------
P = {
    "en": {
        "switch": "**English | [Русский](HOW_MUCH_HOLDS_UP.ru.md)**",
        "crumb": "[← ASRP Ecosystem](../README.md) · [Documentation index](README.md)",
        "title": "How much of this holds up",
        "gen": "Generated by [`tools/build_evidence_page.py`](../tools/build_evidence_page.py) from [`knowledge/`](../knowledge/README.md); do not edit by hand.",
        "intro": ("This repository grades its own statements, and its knowledge corner ([`knowledge/`](../knowledge/README.md)) checks "
                  "those grades: an agent recorded what each page says, with a quote and a line, and a different agent accepted or "
                  "rejected each record. The figure counts all three layers from the corner's files. It shows what the pages say and "
                  "what they rest on; it does not say whether the ecosystem works."),
        "h_ledger": "Three gradings",
        "alt_ledger": "Three bars: how the pages grade their own statements, what the repository's market work found when it set its figures against outside registers, and what an independent verifier found about each record of the corner; every segment named in words with its count",
        "h_kinds": "Claims about the repository as a whole",
        "kinds": ("Above the single statements sit {c} claims about the repository as a whole, each carried by findings of at least two "
                  "pages; {p} passed the verifier, {o} are open (leads, not to be quoted). Most of the passed ones say where "
                  "pages grade the same thing differently or where a page says more than the study record:"),
        "alt_kinds": "Claims about the repository grouped by kind; filled dots passed the verifier, rings are open",
        "h_shelves": "What the corner has read",
        "shelves": "The repository as shelves by reader question, and how many findings of the corner come from each shelf:",
        "alt_shelves": "The repository as five shelves by reader question, with the number of English pages and of knowledge-corner findings on each shelf",
        "views": ("The full views (evidence map by page, weak supports, contradictions, circular support, gaps, links to the research "
                  "corners, stale records, status feed, public brief) are in [Knowledge views](knowledge/README.md)."),
    },
    "ru": {
        "switch": "**[English](HOW_MUCH_HOLDS_UP.md) | Русский**",
        "crumb": "[← Экосистема ASRP](../README.ru.md) · [Указатель документации](README.ru.md)",
        "title": "Сколько из этого держится",
        "gen": "Собрано [`tools/build_evidence_page.py`](../tools/build_evidence_page.py) по [`knowledge/`](../knowledge/README.md); руками не править.",
        "intro": ("Этот репозиторий сам оценивает свои утверждения, а его уголок знаний ([`knowledge/`](../knowledge/README.md)) проверяет "
                  "эти оценки: один агент записал, что говорит каждая страница, с цитатой и строкой, а другой агент принял или отклонил "
                  "каждую запись. Рисунок считает все три слоя по файлам уголка. Он показывает, что говорят страницы и на что они "
                  "опираются; он не говорит, работает ли экосистема."),
        "h_ledger": "Три проверки",
        "alt_ledger": "Три полосы: как страницы сами оценивают свои утверждения, что нашла рыночная работа репозитория при сверке его цифр с внешними реестрами и что нашёл независимый проверяющий в каждой записи уголка; каждая часть подписана словами и числом",
        "h_kinds": "Утверждения о репозитории в целом",
        "kinds": ("Над отдельными утверждениями стоят {c} утверждений о репозитории в целом; каждое держится на выводах минимум двух "
                  "страниц. {p} прошли проверку, {o} — open (зацепки, цитировать нельзя). Большинство прошедших говорят, где "
                  "страницы по-разному оценивают одно и то же или где страница говорит больше, чем запись исследования:"),
        "alt_kinds": "Утверждения о репозитории по видам; закрашенные точки прошли проверку, кольца — open",
        "h_shelves": "Что прочитал уголок",
        "shelves": "Репозиторий как полки по вопросам читателя и сколько выводов уголка взято с каждой полки:",
        "alt_shelves": "Репозиторий как пять полок по вопросам читателя: число английских страниц и выводов уголка знаний на каждой полке",
        "views": ("Полные виды (карта доказательств по страницам, слабые опоры, противоречия, опора на собственные работы, пробелы, "
                  "связи с уголками исследований, устаревшее, лента статусов, публичный бриф) — в разделе [Виды знаний](knowledge/README.ru.md)."),
    },
}


def page_text(lang, n):
    c = P[lang]
    img = lambda stem, alt: "![%s](assets/hub/%s.%s.svg)" % (alt, stem, lang)
    body = [c["switch"], "", c["crumb"], "", "# " + c["title"], "", c["gen"], "", c["intro"], "",
            "## " + c["h_ledger"], "", img("evidence-ledger", c["alt_ledger"]), "",
            "## " + c["h_kinds"], "", c["kinds"].format(c=n["corner_claims"], p=n["corner_claims_passed"], o=n["corner_claims_open"]),
            "", img("claim-kinds", c["alt_kinds"]), "",
            "## " + c["h_shelves"], "", c["shelves"], "", img("shelves", c["alt_shelves"]), "",
            c["views"], ""]
    # The last sentence before the claim figure names the two kinds with the most passed claims; it is checked, not assumed.
    passed = sorted(((sum(flags), k) for k, flags in claim_kinds()), reverse=True)
    if {k for _, k in passed[:2]} != {"tension", "stronger-than-study"} or passed[1][0] <= passed[2][0]:
        raise SystemExit("the kinds with most passed claims changed (%s); reword P[*]['kinds']" % passed[:3])
    path = os.path.join(ROOT, PAGE + (".ru.md" if lang == "ru" else ".md"))
    return mobile_pictures.add_descriptions(mobile_pictures.to_picture("\n".join(body), path), path)


def figures():
    n = hn.all_numbers()
    out = {}
    for name, fn in FIGURES.items():
        for lang in ("en", "ru"):
            out["%s/%s.%s.svg" % (OUT, name, lang)] = fn(lang, n, DESK_W)
            out["%s/%s-mobile.%s.svg" % (OUT, name, lang)] = fn(lang, n, PHONE_W)
    return n, out


def render_png(rel):
    """PNG twin as the repository makes them: desktop at 1.5x (1800 wide), phone at 960 wide."""
    tool = shutil.which("rsvg-convert") or "/opt/homebrew/bin/rsvg-convert"
    if not os.path.exists(tool):
        raise SystemExit("rsvg-convert not found: PNG twins cannot be rendered")
    src = os.path.join(ROOT, rel)
    width = "960" if "-mobile." in rel else "1800"
    subprocess.run([tool, "-w", width, src, "-o", src[:-4] + ".png"], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    stale = []

    def sync(rel, content):
        p = os.path.join(ROOT, rel)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if old == content and (not rel.endswith(".svg") or os.path.exists(p[:-4] + ".png")):
            return
        stale.append(rel)
        if not a.check:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(content)
            if rel.endswith(".svg"):
                render_png(rel)

    n, figs = figures()
    for rel, content in figs.items():
        sync(rel, content)
    if not a.check or not stale:  # pages read the <desc> of the figures on disk
        for lang in ("en", "ru"):
            sync(PAGE + (".ru.md" if lang == "ru" else ".md"), page_text(lang, n))
    if a.check:
        if stale:
            print("out of date (run python3 tools/build_evidence_page.py):\n  " + "\n  ".join(stale))
            return 1
        print("evidence page and figures up to date")
        return 0
    print("updated %d file(s)%s" % (len(stale), (": " + ", ".join(stale)) if stale else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
