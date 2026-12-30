#!/usr/bin/env python3
"""Audit: every number in the market narrative, hub pages and figures maps to a register row.

    python3 tools/market_audit.py        exit 1 on any error

Checks
  A1  the registers validate (tools/market_data.py)
  A2  MARKET_DERIVED.csv equals a fresh computation (no hand-typed derived value)
  A3  every [id] cited in MARKET_NARRATIVE.json and in docs/MARKET_ANALYSIS(.ru).md exists
  A4  every numeric token in a narrative paragraph / hub line is printed in one of the rows cited in that
      same paragraph or line (digits compared; standalone years and integers up to 12 are not checked)
  A5  a hub or narrative paragraph that carries a checked number cites at least one id
  A6  every id in docs/assets/market/figures_manifest.json exists, every figure has EN + RU SVG and PNG,
      and each SVG contains its source caption
  N1  every relative link and #anchor in the market-analysis pages resolves (GitHub slug rules, Cyrillic headings included);
      no link in docs/ or README*.md still points to a section anchor of the old VERTICALS / ECOSYSTEM_DIRECTIONS pages
  N2  every market-analysis page has an EN / RU twin
  N3  every market-analysis page has the header and footer markers (tools/market_nav.py)
  N4  every market of the registry has an EN and a RU page, linked from its index page in the same language
"""
import csv
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import market_data as md  # noqa: E402
import market_derive  # noqa: E402
import market_nav as nav  # noqa: E402

ID = re.compile(r"\b(R\d{1,2}-\d{3,4}|[DSCA]\d{2,3}|R\d{1,2}-[PGV]\d{2,3})\b")
NUMTOK = re.compile(r"\d[\d.,  ]*\d|\d")


def digits(s):
    return re.sub(r"\D", "", s)


def row_tokens():
    """id -> set of digit strings printed anywhere in that row."""
    out = {}
    for name in ("MARKET_SOURCE_CACHE.csv", "MARKET_DERIVED.csv", "MARKET_REPO_CLAIMS.csv", "MARKET_SCENARIO_ASSUMPTIONS.csv",
                 "MARKET_PLAYERS.csv", "MARKET_GAPS.csv", "MARKET_VIEWS.csv", md.ACCOUNTS):
        if not os.path.exists(os.path.join(md.DATA, name)):
            continue
        for r in md.load(name):
            toks = set()
            for v in r.values():
                for t in NUMTOK.findall(v or ""):
                    d = digits(t)
                    toks.add(d)
                    toks.add(d.rstrip("0") or "0")
                    for part in re.split(r"[.,  ]", t):       # "4.2 million" also matches "4"
                        if part:
                            toks.add(part)
            out[r["id"]] = toks
    return out


def check_text(where, text, toks, errs):
    ids = ID.findall(text)
    for i in ids:
        if i not in toks:
            errs.append("%s: cites unknown id %s" % (where, i))
    body = ID.sub(" ", text)
    body = re.sub(r"\]\([^)]*\)|`[^`]*`|<!--.*?-->|<a (?:id|name)=\"[^\"]*\"></a>|https?://\S+", " ", body)
    allowed = set()
    for i in ids:
        allowed |= toks.get(i, set())
    for t in NUMTOK.findall(body):
        d = digits(t)
        if len(d) == 4 and d[:2] in ("19", "20") and not re.search(r"[.,]", t.strip()):
            continue
        if d.isdigit() and int(d) <= 12 and not re.search(r"[.,]", t):
            continue
        if not ids:
            errs.append("%s: number %r without any register id" % (where, t.strip()))
            continue
        cand = {d, d.rstrip("0") or "0"} | {p for p in re.split(r"[.,  ]", t) if p and len(p) > 2}
        if not (cand & allowed):
            errs.append("%s: number %r is not printed in the cited rows %s" % (where, t.strip(), sorted(set(ids))))


def market_pages():
    """Root-relative paths of every market-analysis page (both languages)."""
    out = [f for f in ("docs/MARKET_ANALYSIS.md", "docs/MARKET_ANALYSIS.ru.md")]
    for d in ("docs/market", "docs/market/markets", "docs/market/data"):
        full = os.path.join(md.ROOT, d)
        if os.path.isdir(full):
            out += [d + "/" + f for f in sorted(os.listdir(full)) if f.endswith(".md")]
    return out


def nav_checks(errs):
    pages = market_pages()
    for f in nav.check_links(md.ROOT, pages):
        errs.append("N1 " + f)
    # links elsewhere that still use the old section anchors of the two index pages
    other = [f for f in os.listdir(md.ROOT) if re.match(r"README.*\.md$", f)]
    for d, _, fs in os.walk(os.path.join(md.ROOT, "docs")):
        other += [os.path.relpath(os.path.join(d, f), md.ROOT) for f in fs if f.endswith(".md")]
    for f in nav.check_links(md.ROOT, sorted(set(other) - set(pages))):
        if re.search(r"(VERTICALS|ECOSYSTEM_DIRECTIONS)|market/markets", f):
            errs.append("N1 " + f)
    have = set(pages)
    for f in pages:
        t = nav.twin(f)
        if t not in have:
            errs.append("N2 %s has no language twin %s" % (f, t))
        text = open(os.path.join(md.ROOT, f), encoding="utf-8").read()
        for mark in (nav.START, nav.END, nav.FSTART, nav.FEND):
            if mark not in text:
                errs.append("N3 %s lacks the marker %s" % (f, mark))
    reg = md.load("MARKET_REGISTRY.csv")
    for m in reg:
        for lang in ("en", "ru"):
            page = nav.ext("docs/market/markets/" + m["market_id"], lang)
            idx = nav.ext(nav.VERT if m["group"] == "vertical" else nav.ECO, lang)
            if page not in have:
                errs.append("N4 market %s has no %s page %s" % (m["market_id"], lang.upper(), page))
                continue
            link = nav.rel(idx, page)
            idx_text = open(os.path.join(md.ROOT, idx), encoding="utf-8").read() if os.path.exists(os.path.join(md.ROOT, idx)) else ""
            if "](%s)" % link not in idx_text:
                errs.append("N4 market %s is not linked from %s" % (m["market_id"], idx))
    return len(pages)


def main():
    errs = []
    errs += ["A1 " + e for e in md.validate(verbose=False)]
    before = open(os.path.join(md.DATA, "MARKET_DERIVED.csv"), encoding="utf-8").read()
    stdout, sys.stdout = sys.stdout, io.StringIO()
    try:
        market_derive.build()
    finally:
        sys.stdout = stdout
    if open(os.path.join(md.DATA, "MARKET_DERIVED.csv"), encoding="utf-8").read() != before:
        errs.append("A2 MARKET_DERIVED.csv differed from a fresh computation (now rewritten)")
    toks = row_tokens()
    np_ = os.path.join(md.DATA, "MARKET_NARRATIVE.json")
    if os.path.exists(np_):
        narr = json.load(open(np_, encoding="utf-8"))
        for m, langs in narr.items():
            for lang, parts in langs.items():
                for key in ("facts", "implications"):
                    for n, para in enumerate(parts.get(key, []), 1):
                        check_text("narrative %s/%s/%s[%d]" % (m, lang, key, n), para, toks, errs)
    else:
        errs.append("A3 MARKET_NARRATIVE.json missing")
    for name in ("MARKET_ANALYSIS.md", "MARKET_ANALYSIS.ru.md",
                 "market/FINDINGS.md", "market/FINDINGS.ru.md",
                 "market/BEYOND_MARKET_SIZE.md", "market/BEYOND_MARKET_SIZE.ru.md",
                 "market/VALUATION_RECONCILIATION.md", "market/VALUATION_RECONCILIATION.ru.md",
                 "market/DIRECTION_DEBATES.md", "market/DIRECTION_DEBATES.ru.md",
                 "market/PRODUCT_SEGMENTS.md", "market/PRODUCT_SEGMENTS.ru.md"):
        p = os.path.join(md.ROOT, "docs", name)
        if not os.path.exists(p):
            errs.append("hub page missing: " + name)
            continue
        s = open(p, encoding="utf-8").read()
        # "Figure description" blocks (tools/mobile_pictures.py) hold the text of the figure's own <desc>, copied verbatim from
        # the SVG; the SVG's numbers are checked where the figure is built (A6, tests/test_mobile.py), so they are left out here
        s = re.sub(r"\n\n<details><summary>(?:Figure description|Описание рисунка)</summary>\n\n.*?\n\n</details>", "", s, flags=re.S)
        s = nav.strip_nav(re.sub(r"<!-- gen:\w+ -->.*?<!-- /gen -->", "", s, flags=re.S))
        s = re.sub(r"<!-- page-nav:start -->.*?<!-- page-nav:end -->", "", s, flags=re.S)      # links and the date at the foot of the hub
        for n, line in enumerate(s.split("\n"), 1):
            if line.strip() and not line.startswith(("#", "![", "<picture", "<details", "</details", "<summary", "[←", "**English", "**[English")):
                check_text("%s:%d" % (name, n), re.sub(r"^(\*\*)?\d+\. ", r"\1", line), toks, errs)
    mp = os.path.join(md.ROOT, "docs", "assets", "market", "figures_manifest.json")
    if os.path.exists(mp):
        man = json.load(open(mp, encoding="utf-8"))
        for stem, f in man["figures"].items():
            for i in f.get("register_ids", []):
                if i not in toks:
                    errs.append("A6 figure %s uses unknown id %s" % (stem, i))
            for lang in ("en", "ru"):
                base = os.path.join(md.ROOT, "docs", "assets", "market", "%s.%s" % (stem, lang))
                for ext in (".svg", ".png"):
                    if not os.path.exists(base + ext):
                        errs.append("A6 missing %s.%s%s" % (stem, lang, ext))
                if os.path.exists(base + ".svg") and not any(d in open(base + ".svg", encoding="utf-8").read() for d in ("2026-12-07", "2026-12-08")) \
                        and "07.12.2026" not in open(base + ".svg", encoding="utf-8").read():
                    errs.append("A6 %s.%s.svg has no source caption with the retrieval date" % (stem, lang))
    else:
        errs.append("A6 figures_manifest.json missing")
    npages = nav_checks(errs)
    for e in errs:
        print("ERROR", e)
    print("market audit: %d errors (navigation checked on %d pages)" % (len(errs), npages))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
