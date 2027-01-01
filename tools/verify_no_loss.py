#!/usr/bin/env python3
"""No-loss verification: old root README (archived) vs the new page structure.

Usage (from the repository root):
    python3 tools/verify_no_loss.py [--json out.json] [--md out.md]

What is compared
    OLD  = archive/README_2026-11-17_pre-marketing-update.md (byte-identical to tag
           pre-marketing-update-2026-11:README.md; the script checks that too)
    NEW  = README.md, README.ru.md, docs/*.md  (archive/ is NOT counted, nor is
           docs/OLD_README_LINKS, which repeats old headings by design; otherwise
           everything would trivially "survive")
    Since 2026-12-30 the main page is a short hub, so a thing may live on the main page
    or on a detail page; it must still live on one of them.
    EN corpus = NEW files that are not *.ru.md, RU corpus = NEW *.ru.md files.

Checks (H = hard, fails the run; S = soft, listed for human review)
    H1 archive is byte-identical to the tagged README
    H2 every external/internal URL of OLD is present in NEW
    H3 every number token of OLD is present in NEW
    H4 every date, e-mail, @handle and code span of OLD is present in NEW
    H5 every image of OLD is still shown in NEW (as the PNG or as its redrawn EN/RU SVG pair)
       and the original file still exists
    H6 every heading of OLD has its anchor in README.md or a row on docs/OLD_README_LINKS(.ru).md
       (current with tools/build_legacy_map.py) that names the page holding it now
    H7 no broken relative link / fragment in any tracked Markdown file
    H8 no file deleted relative to the tag
    H9 the long main pages of December 2026 (archive/README_2026-12-30_pre-hub*.md), each against the
       corpus of its own language: URLs, numbers, dates, e-mails, handles, code spans, images, headings
       (row on OLD_README_LINKS) and every text segment (word-trigram coverage >= 0.8)
    H10 the short cautions of tools/must_keep.json stand word for word on their page, in both languages
        (H9 lets a line pass at 0.8 coverage, so one short caution could vanish from a long line)
    H11 every figure the December pages displayed is still displayed, in its language, on a reader page: inside
        <img> or srcset or as ![..](..); a plain link to the file does not count. The same for the figures
        named in must_keep.json, on the page named there, desktop and phone file
    S1 every proper name of OLD is present in NEW
    S2 sentence level: word-trigram coverage of every OLD text segment in the same-language
       corpus (threshold 0.8)
    S3 table rows per language >= table rows in OLD
    S4 URLs / numbers present in one language corpus but missing in the other

Standard library only.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inventory import inventory, github_slug, MDLINK_RE  # noqa: E402

ARCHIVE = "archive/README_2026-11-17_pre-marketing-update.md"
TAG = "pre-marketing-update-2026-11"
THRESHOLD = 0.8
WAIVERS = "tools/waivers.json"
MUST_KEEP = "tools/must_keep.json"
# (label, archived original, English page, Russian page, table-row divisor)
EXTRA_PAIRS = [
    ("whitepaper", "archive/whitepaper_README_2026-11-17.md", "whitepaper/README.md", "whitepaper/README.ru.md", 1),
    ("graph_readme", "archive/graph_README_2026-11-17.md", "graph/README.md", "graph/README.ru.md", 1),
    # the original MONEY_FLOW already held a full English block and a full Russian block: each twin
    # is expected to carry half of its table rows
    ("money_flow", "archive/graph_MONEY_FLOW_2026-11-17.md", "graph/MONEY_FLOW.md", "graph/MONEY_FLOW.ru.md", 2),
]
# The main pages as they were before the hub of 2026-12-30: (language, archived page)
PRE_HUB = [("en", "archive/README_2026-12-30_pre-hub.md"), ("ru", "archive/README_2026-12-30_pre-hub.ru.md")]
WORD_RE = re.compile(r"[^\W_]+", re.UNICODE)


def read(p):
    return open(p, encoding="utf-8").read().replace("\u00ad", "")      # soft hyphens only break long words on a phone


def words(s):
    return [w.lower() for w in WORD_RE.findall(s)]


def trigrams(ws):
    return {tuple(ws[i:i + 3]) for i in range(len(ws) - 2)}


def token_present(tok, text):
    return re.search(r"(?<![\d])" + re.escape(tok) + r"(?![\d])", text) is not None


def new_files(root="."):
    fs = ["README.md", "README.ru.md"] + sorted("docs/" + os.path.basename(f) for f in glob.glob(os.path.join(root, "docs", "*.md")) if "OLD_README_LINKS" not in f)
    fs += sorted("docs/sections/" + os.path.basename(f) for f in glob.glob(os.path.join(root, "docs", "sections", "*.md")))
    return [f for f in fs if os.path.exists(os.path.join(root, f))]


def plain(s):
    """Text as a reader sees it: no comments, tags, link addresses or emphasis, single spaces."""
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"\]\([^)\s]*\)", "]", re.sub(r"<[^>]*>", " ", s))
    return re.sub(r"\s+", " ", re.sub(r"[*\[\]`]", "", s).replace("\u00a0", " "))


def displayed(text):
    """File names of the images a page shows (not of those it only links to)."""
    out = re.findall(r'<img\b[^>]*?\ssrc="([^"]+)"', text) + re.findall(r'\ssrcset="([^"\s]+)', text)
    out += re.findall(r"!\[[^\]]*\]\(([^)\s]+)\)", text)
    return {os.path.basename(x) for x in out if "/icons/" not in x}      # small decorative marks are not figures


def kept(root="."):
    """({"H10...": [...], "H11...": [...]}) for tools/must_keep.json and the figures of the December pages."""
    keep = json.load(open(os.path.join(root, MUST_KEEP), encoding="utf-8"))
    text = lambda p: read(os.path.join(root, p)) if os.path.exists(os.path.join(root, p)) else ""  # noqa: E731
    page = lambda c, lang: c["page"] + (".ru.md" if lang == "ru" else ".md")  # noqa: E731
    lost = ["%s: %s" % (page(c, lang), c[lang]) for c in keep["cautions"] for lang in ("en", "ru")
            if plain(c[lang]) not in plain(text(page(c, lang)))]
    dark = []
    for lang, archive in PRE_HUB:
        pages = [f for f in new_files(root) if f.endswith(".ru.md") == (lang == "ru")]
        shown = set().union(*(displayed(text(f)) for f in pages))
        dark += ["%s (%s) is on no page" % (n, lang) for n in sorted(displayed(text(archive)) - shown)]
    for c in keep["figures"]:
        for lang in ("en", "ru"):
            here = displayed(text(page(c, lang)))
            dark += ["%s: %s.%s.svg" % (page(c, lang), s, lang) for s in (c["figure"], c["figure"] + "-mobile") if "%s.%s.svg" % (s, lang) not in here]
    return {"H10_cautions_missing": lost, "H11_figures_not_displayed": dark}


def tracked_markdown():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "*.md"],
                         capture_output=True, text=True).stdout.split("\n")
    # archive/ holds originals as they were
    return [f for f in out if f and not f.startswith("archive/")]


def anchors_of(path):
    text = read(path)
    seen = {}
    ids = set()
    in_code = False
    for line in text.split("\n"):
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^(#{1,6}) (.*)$", line)
        if m:
            ids.add(github_slug(m.group(2).strip(), seen))
        for a in re.findall(r"<a\s+(?:id|name)=\"([^\"]+)\"", line):
            ids.add(a)
    return ids


def check_links(files):
    broken = []
    cache = {}
    for f in files:
        text = read(f)
        in_code = False
        for n, line in enumerate(text.split("\n"), 1):
            if line.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            targets = [m.group(3) for m in MDLINK_RE.finditer(line)]
            targets += re.findall(r"(?:src|href)=\"([^\"]+)\"", line)
            for t in targets:
                if re.match(r"^[a-z]+:", t):
                    continue
                path, _, frag = t.partition("#")
                target = f if not path else os.path.normpath(os.path.join(os.path.dirname(f), path))
                if not os.path.exists(target):
                    broken.append({"file": f, "line": n, "target": t, "why": "missing file"})
                    continue
                if frag and target.endswith(".md"):
                    if target not in cache:
                        cache[target] = anchors_of(target)
                    from urllib.parse import unquote
                    if unquote(frag) not in cache[target]:
                        broken.append({"file": f, "line": n, "target": t, "why": "missing anchor"})
    return broken


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--md")
    a = ap.parse_args()

    res = {"hard": {}, "soft": {}, "stats": {}}
    old_text = read(ARCHIVE)
    old = inventory(old_text)

    tagged = subprocess.run(["git", "show", "%s:README.md" % TAG], capture_output=True).stdout
    res["hard"]["H1_archive_identical_to_tag"] = (
        [] if hashlib.sha256(tagged).hexdigest() == hashlib.sha256(old_text.encode("utf-8")).hexdigest()
        else ["archive differs from %s:README.md" % TAG])
    res["stats"]["archive_sha256"] = hashlib.sha256(old_text.encode("utf-8")).hexdigest()

    files = new_files()
    en_files = [f for f in files if not f.endswith(".ru.md")]
    ru_files = [f for f in files if f.endswith(".ru.md")]
    en = "\n".join(read(f) for f in en_files)
    ru = "\n".join(read(f) for f in ru_files)
    allt = en + "\n" + ru
    res["stats"]["new_files"] = {f: len(read(f)) for f in files}

    # H2 URLs
    res["hard"]["H2_urls_missing"] = [u for u in old["urls"] if u not in allt]
    res["soft"]["S4_urls_missing_in_en"] = [u for u in old["urls"] if u in allt and u not in en]
    res["soft"]["S4_urls_missing_in_ru"] = [u for u in old["urls"] if u in allt and u not in ru]
    # H3 numbers
    res["hard"]["H3_numbers_missing"] = [x for x in old["numbers"] if not token_present(x, allt)]
    res["soft"]["S4_numbers_missing_in_en"] = [
        x for x in old["numbers"] if token_present(x, allt) and not token_present(x, en)]
    res["soft"]["S4_numbers_missing_in_ru"] = [
        x for x in old["numbers"] if token_present(x, allt) and not token_present(x, ru)]
    # H4 identifiers
    miss = []
    for k in ("dates", "emails", "handles", "code_spans"):
        miss += ["%s: %s" % (k, x) for x in old[k] if x not in allt]
    res["hard"]["H4_identifiers_missing"] = miss
    # H5 images
    img_miss = []
    for im in old["images"]:
        base = os.path.basename(im["target"])
        stem = base.rsplit(".", 1)[0]
        # A legacy PNG counts as kept when the pages show it, or when they show its redrawn pair:
        # STEM.en.svg on the English pages and STEM.ru.svg on the Russian pages.
        redrawn = (stem + ".en.svg") in en and (stem + ".ru.svg") in ru
        if base not in allt and not redrawn:
            img_miss.append(im["target"] + " (not referenced)")
        if not os.path.exists(im["target"]):
            img_miss.append(im["target"] + " (file missing)")
    res["hard"]["H5_images_missing"] = img_miss
    # H6 legacy anchors
    readme_ids = anchors_of("README.md") if os.path.exists("README.md") else set()
    import build_legacy_map
    legacy = {}
    for lang, page in build_legacy_map.OUT.items():
        current = os.path.exists(page) and read(page) == build_legacy_map.build(lang)
        for archive in (build_legacy_map.NOV, build_legacy_map.DEC[lang]):
            legacy[lang, archive] = {r[0] for r in build_legacy_map.rows(archive, lang)} if current else set()
    res["hard"]["H6_legacy_anchors_missing"] = [
        "%s (%s)" % (h["anchor"], lang) for h in old["headings"] for lang in ("en", "ru")
        if h["anchor"] not in readme_ids and h["anchor"] not in legacy[lang, ARCHIVE]]
    # H7 links
    res["hard"]["H7_broken_links"] = check_links(tracked_markdown())
    # H8 deleted files
    deleted = subprocess.run(["git", "diff", "--name-only", "--diff-filter=D", TAG],
                             capture_output=True, text=True).stdout.split()
    res["hard"]["H8_deleted_files"] = deleted

    # S1 names
    res["soft"]["S1_names_missing"] = [n for n in old["names"] if n not in allt]

    # S2 sentence-level coverage.
    # The old README interleaved both languages on one line, so a "segment" can still straddle
    # the seam (e.g. "**Client **/** Клиент:** governments"). Each segment is therefore cut into
    # runs of same-script words; Latin runs are looked up in the EN corpus, Cyrillic runs in the
    # RU corpus (proper nouns and identifiers stay Latin on RU pages, so a Latin run may also be
    # satisfied by the RU corpus and vice versa is not allowed). Coverage = share of the
    # segment's word n-grams (n = 3, or the run length if shorter) found in the corpus.
    def script(w):
        if re.search(r"[А-Яа-яЁё]", w):
            return "ru"
        if re.search(r"[A-Za-z]", w):
            return "en"
        return None

    def runs(ws):
        out, cur, cur_s = [], [], None
        for w in ws:
            s = script(w)
            if s is None or s == cur_s or cur_s is None:
                cur.append(w)
                cur_s = cur_s or s
            else:
                out.append((cur_s, cur))
                cur, cur_s = [w], s
        if cur:
            out.append((cur_s or "en", cur))
        return out

    def grams(ws, n):
        return [tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)]

    def low_segments(segments, en_txt, ru_txt):
        corp = {}
        for key, txt in (("en", en_txt), ("ru", ru_txt)):
            ws = words(txt)
            corp[key] = {n: set(grams(ws, n)) for n in (1, 2, 3)}
        low = []
        counted = {"en": 0, "ru": 0, "mixed": 0}
        for s in segments:
            ws = words(s["text"])
            if not ws:
                continue
            counted[s["lang"] if s["lang"] in counted else "mixed"] += 1
            total = hit = 0
            for sc, run in runs(ws):
                n = min(3, len(run))
                for g in grams(run, n):
                    total += 1
                    if g in corp[sc][n] or (sc == "en" and g in corp["ru"][n]):
                        hit += 1
            cov = hit / total if total else 1.0
            if cov < THRESHOLD:
                low.append({"line": s["line"], "lang": s["lang"], "coverage": round(cov, 2),
                            "text": s["text"][:220]})
        return low, counted

    low, counted = low_segments(old["segments"], en, ru)
    res["soft"]["S2_low_coverage_segments"] = low
    res["stats"]["segments_checked"] = counted
    res["stats"]["segments_low"] = len(low)

    # H9 the December main pages, language by language. Comments, tags and link addresses are not text: images, URLs and
    # anchors have their own checks above, and an address changes when a sentence moves to another folder.
    def prose(s):
        s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
        return re.sub(r"<[^>]*>", " ", re.sub(r"\]\([^)\s]*\)", "]", s))
    clean = {"en": prose(en), "ru": prose(ru)}
    for lang, archive in PRE_HUB:
        o, txt = inventory(read(archive)), {"en": en, "ru": ru}[lang]
        bad = ["url: " + u for u in o["urls"] if u not in txt]
        bad += ["number: " + x for x in o["numbers"] if not token_present(x, txt)]
        for k in ("dates", "emails", "handles", "code_spans"):
            bad += ["%s: %s" % (k, x) for x in o[k] if x not in txt]
        bad += ["image: " + im["target"] for im in o["images"]
                if os.path.basename(im["target"]) not in txt or not os.path.exists(im["target"])]
        bad += ["heading: " + h["anchor"] for h in o["headings"] if h["anchor"] not in legacy[lang, archive]]
        low9, _ = low_segments([dict(s, text=prose(s["text"])) for s in o["segments"]],
                               clean["en"], clean["ru"] if lang == "ru" else clean["en"])
        bad += ["text: line %d, coverage %.2f: %s" % (s["line"], s["coverage"], s["text"]) for s in low9]
        res["hard"]["H9_december_%s_missing" % lang] = bad

    # H10, H11 short cautions and displayed figures
    res["hard"].update(kept())

    # S3 table rows
    def rows(text):
        return len(inventory(text)["table_rows"])
    res["stats"]["table_rows"] = {"old": len(old["table_rows"]), "new_en": rows(en), "new_ru": rows(ru)}
    res["soft"]["S3_table_rows_short"] = [
        k for k in ("new_en", "new_ru") if res["stats"]["table_rows"][k] < len(old["table_rows"])]

    # Other pages that were split into language twins: same hard checks, per page.
    for label, archive, en_page, ru_page, div in EXTRA_PAIRS:
        if not (os.path.exists(archive) and os.path.exists(ru_page)):
            continue
        o = inventory(read(archive))
        e_txt, r_txt = read(en_page), read(ru_page)
        both = e_txt + "\n" + r_txt
        res["hard"]["H2_urls_missing_" + label] = [u for u in o["urls"] if u not in both]
        res["hard"]["H3_numbers_missing_" + label] = [x for x in o["numbers"] if not token_present(x, both)]
        miss = []
        for k in ("dates", "emails", "handles", "code_spans"):
            miss += ["%s: %s" % (k, x) for x in o[k] if x not in both]
        res["hard"]["H4_identifiers_missing_" + label] = miss
        res["soft"]["S1_names_missing_" + label] = [n for n in o["names"] if n not in both]
        res["soft"]["S2_low_coverage_segments_" + label], _ = low_segments(o["segments"], e_txt, r_txt)
        n_old = len(o["table_rows"]) // div
        res["soft"]["S3_table_rows_short_" + label] = [
            "%s: %d < %d" % (pg, len(inventory(tx)["table_rows"]), n_old)
            for pg, tx in ((en_page, e_txt), (ru_page, r_txt)) if len(inventory(tx)["table_rows"]) < n_old]

    res["stats"]["old_counts"] = old["counts"]

    # Waivers: every deliberate deviation is a recorded decision with a reason, never a silent
    # loosening of the check (ASRP quality standard, "no bypass without a recorded decision").
    res["waived"] = []
    if os.path.exists(WAIVERS):
        entries = json.load(open(WAIVERS, encoding="utf-8"))["waivers"]
        # one decision may cover several lines: "matches": [...] shares the reason
        for w in [dict(w, match=m) for w in entries for m in w.get("matches", [w.get("match")])]:
            for kind in ("hard", "soft"):
                items = res[kind].get(w["check"])
                if not items:
                    continue
                keep = [i for i in items if w["match"] not in json.dumps(i, ensure_ascii=False)]
                if len(keep) != len(items):
                    res["waived"].append({"check": w["check"], "match": w["match"], "reason": w["reason"],
                                          "items": len(items) - len(keep)})
                    res[kind][w["check"]] = keep
    hard_fail = {k: v for k, v in res["hard"].items() if v}
    res["result"] = "FAIL" if hard_fail else "PASS"

    if a.json:
        open(a.json, "w", encoding="utf-8").write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    lines = ["# No-loss verification", "",
             "Generated by `tools/verify_no_loss.py`. Result of hard checks: **%s**." % res["result"], "",
             "| Check | Kind | Items in old README | Findings |", "|---|---|---:|---:|"]
    sizes = {"H1": 1, "H2": len(old["urls"]), "H3": len(old["numbers"]),
             "H4": sum(len(old[k]) for k in ("dates", "emails", "handles", "code_spans")),
             "H5": len(old["images"]), "H6": len(old["headings"]), "H7": "-", "H8": "-",
             "S1": len(old["names"]), "S2": sum(counted.values()), "S3": len(old["table_rows"]), "S4": "-"}
    for kind in ("hard", "soft"):
        for k, v in res[kind].items():
            lines.append("| `%s` | %s | %s | %d |" % (k, kind, sizes.get(k[:2], "-") if k.count("_") < 4 and not k.endswith(("whitepaper", "graph_readme", "money_flow")) else "-", len(v)))
    lines += ["", "Table rows: old %(old)d, new EN %(new_en)d, new RU %(new_ru)d." % res["stats"]["table_rows"], ""]
    for kind in ("hard", "soft"):
        for k, v in res[kind].items():
            if v:
                lines += ["## %s" % k, ""]
                for item in v[:400]:
                    lines.append("- `%s`" % (json.dumps(item, ensure_ascii=False) if not isinstance(item, str) else item))
                lines.append("")
    if res["waived"]:
        lines += ["## Waived (recorded decisions)", ""]
        for w in res["waived"]:
            lines.append("- `%s` · `%s` · %d item(s): %s" % (w["check"], w["match"], w["items"], w["reason"]))
        lines.append("")
    if a.md:
        open(a.md, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("RESULT:", res["result"])
    for kind in ("hard", "soft"):
        for k, v in res[kind].items():
            print("  %-32s %d" % (k, len(v)))
    print("  table rows", res["stats"]["table_rows"], "| waived:", sum(w["items"] for w in res["waived"]))
    return 1 if hard_fail else 0


if __name__ == "__main__":
    sys.exit(main())
