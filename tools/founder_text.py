#!/usr/bin/env python3
"""The project's own words are still here: all public Markdown pages of origin/main, including nested directories.

  python3 tools/founder_text.py --check    exit 1 if a sentence is neither on a current page nor in docs/data/text_changes.json,
                                           or if docs/qa/TEXT_CHANGES.ru.md is stale
  python3 tools/founder_text.py --write    writes docs/qa/TEXT_CHANGES.ru.md from the json
  python3 tools/founder_text.py --list     only prints the sentences that are missing

A sentence is compared word for word on pages of its own language, outside archive/, the changelogs and this list itself.
Case, emphasis, punctuation, link targets, images, alt texts and HTML tags are ignored: a changed link or picture is not a
changed text. Pieces shorter than three words are compared too, when they stand alone in a table cell. The table cells of a
page and the same cells written as a list ("*Focus:* ...") are the same words, so a label and its value are compared
separately. An entry of the json covers the sentence whose words equal its `was`; there are no other exceptions.

An entry with `since` records a change made before origin/main (the pages of 2 December 2026, commit 284ece3): origin/main no
longer has its `was`, so the entry answers for no sentence of the base. It is kept as long as the `was` is on no current page.
"""
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.environ.get("FOUNDER_BASE", "origin/main")
DATA = os.path.join(ROOT, "docs/data/text_changes.json")
PAGE = os.path.join(ROOT, "docs/qa/TEXT_CHANGES.ru.md")


def clean(t):
    t = re.sub(r"<!--.*?-->", "", t.replace("\u00ad", ""), flags=re.S)      # a soft hyphen only lets a long word break on a phone
    t = re.sub(r"(?:<a [^>]*>)?<picture>.*?</picture>(?:</a>)?", "", t, flags=re.S)
    t = re.sub(r"\[?!\[[^\]]*\]\([^)]*\)(\]\([^)]*\))?", "", t)
    for _ in range(2):
        t = re.sub(r"\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\((?:[^()]|\([^)]*\))*\)", r"\1", t)
    t = re.sub(r"<(https?:[^>]*)>", r"\1", t)
    return re.sub(r"<(?!br\b)/?[A-Za-z][^<>]*>", " ", t)


def norm(t):
    t = clean(t).replace("<br>", " ").replace("&nbsp;", " ").replace("&amp;", "&").lower().replace("ё", "е")
    return " ".join(re.findall(r"\w+", re.sub(r"[_`*]", " ", t)))


def sentences(text):
    blocks, cur, code = [], "", False
    for line in clean(text).split("\n"):
        line = re.sub(r"^\s*>\s?", "", line)
        if line.startswith("```"):
            code = not code
            blocks.append(cur)
            cur = ""
        elif code or not line.strip() or re.match(r"\s*([-*|#]|\d+\.)\s?", line):
            blocks.append(cur)
            cur = line
        else:
            cur += " " + line.strip()
    out = []
    for b in blocks + [cur]:
        for cell in re.split(r"<br\s*/?>|(?<!\\)\|", b):
            for part in re.split(r"(?<!\*)(\*[^*]{2,40}:\*)(?!\*)", cell):
                out += re.split(r"(?<=[.!?;])\s+(?=[A-ZА-ЯЁ*«\"0-9])", part)
    return [s.strip() for s in out if norm(s) and not norm(s).isdigit()]


def git(*a):
    r = subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True)
    if r.returncode:
        sys.exit("founder_text: git %s: %s" % (" ".join(a), r.stderr.strip()))
    return r.stdout


def included(name):
    return name.endswith(".md") and not name.startswith(("archive/", "CHANGELOG", "docs/qa/", ".github/"))


def base_pages():
    names = git("ls-tree", "-r", "--name-only", BASE).splitlines()
    return {n: git("show", "%s:%s" % (BASE, n)) for n in names if included(n)}


def current(lang):
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "**/*.md"), recursive=True)):
        n = os.path.relpath(f, ROOT).replace(os.sep, "/")
        if included(n) and n.endswith(".ru.md") == (lang == "ru"):
            out[n] = " " + norm(open(f, encoding="utf-8").read()) + " "
    return out


def lang_of(name):
    return "ru" if name.endswith(".ru.md") else "en"


def missing(changes, base=None):
    """[(page, sentence)] of the base that no current page has and the list does not name; and the entries nothing needed."""
    pages, used, out, seen = {x: current(x) for x in ("en", "ru")}, set(), [], set()
    # Rare words restrict the full phrase search to a small subset of pages.
    index = {}
    for lang, documents in pages.items():
        words = {}
        for path, text in documents.items():
            for word in set(text.split()):
                words.setdefault(word, []).append(path)
        index[lang] = words

    listed = {(c["lang"], norm(c["was"])): i for i, c in enumerate(changes)}
    for i, c in enumerate(changes):          # a change older than the base: needed while its words are on no current page
        if c.get("since") and not any(" %s " % norm(c["was"]) in p for p in pages[c["lang"]].values()):
            used.add(i)
    for name, text in (base or base_pages()).items():
        lang = lang_of(name)
        for s in sentences(text):
            k = norm(s)
            candidates = min((index[lang].get(w, ()) for w in k.split()), key=len)
            if (lang, k) in seen or any(" %s " % k in pages[lang][p] for p in candidates):
                continue
            seen.add((lang, k))
            if (lang, k) in listed:
                used.add(listed[lang, k])
            else:
                out.append((name, s))
    # entries about files outside README and docs/ (the graph data) have no base sentence to answer for
    return out, [c for i, c in enumerate(changes) if i not in used and not c["page"].startswith("graph/")]


def page(d):
    cell = lambda t: re.sub(r"(?<=\w)([_/])(?=\w)", "\\1\u200b", re.sub(r"\s+", " ", t).replace("\\|", "|").replace("|", "\\|")) or "—"
    place = lambda p: re.sub(r"docs/(\w+)", lambda m: "[%s](../%s.ru.md)" % (m[1].replace("_", " "), m[1]), p)   # spaces: long names do not fit a phone
    out = ["# Что изменено в исходном тексте", "",
           "Сравниваем текст с основной веткой по всем каталогам, включая рынки, граф и научные публикации. Отдельно отмечаем ряд правок с 2 декабря 2026 года. Проверка ищет совпадения слов в пределах одного языка по всему репозиторию. Перенос фразы или изменение её смысла в новом контексте требуют редакторской проверки.", "",
           "Страницу создаёт `tools/founder_text.py` из `docs/data/text_changes.json`; вручную её не правят.", ""]
    if d.get("open"):
        out += ["## Вопросы к автору", "", *["- " + x for x in d["open"]], ""]
    for r in d["reasons"]:
        rows = [c for c in d["changes"] if c["reason"] == r["id"]]
        if rows:
            out += ["## " + r["title"], "", "**Почему.** " + r["why"], ""]
            fold = len(rows) > 30                      # long lists of captions and generated lines open on a click
            out += ["<details><summary>Показать %d строк</summary>" % len(rows), ""] if fold else []
            for lang, title in (("ru", "Русские страницы"), ("en", "Английские страницы")):
                part = [c for c in rows if c["lang"] == lang]
                if part:
                    out += ["**%s**" % title, "", "| Было | Стало |", "|---|---|"]
                    out += ["| %s | %s<br>*%s* |" % (cell(clean(c["was"])), cell(clean(c["is"])), (c["page"] if c["page"].startswith("docs/market/") else place(c["page"]))) for c in part] + [""]
            out += ["</details>", ""] if fold else []
    return "\n".join(out).rstrip("\n") + "\n"


def main(argv):
    d = json.load(open(DATA, encoding="utf-8"))
    ids = {r["id"] for r in d["reasons"]}
    bad = ["text_changes.json: entry without was, is, page or a known reason: %.80s" % c for c in d["changes"]
           if not (c.get("was") and c.get("is") and c.get("page") and c.get("reason") in ids)]
    miss, idle = missing(d["changes"])
    bad += ["MISSING %s | %s" % m for m in miss] + ["NOT NEEDED (the sentence is on a page) %s | %s" % (c["lang"], c["was"]) for c in idle]
    if "--list" not in argv:
        want = page(d)
        have = open(PAGE, encoding="utf-8").read() if os.path.exists(PAGE) else ""
        if want != have:
            if "--write" in argv:
                open(PAGE, "w", encoding="utf-8").write(want)
            else:
                bad.append("stale: docs/qa/TEXT_CHANGES.ru.md, run tools/founder_text.py --write")
    print("\n".join(bad))
    print("founder_text: %d missing, %d listed changes" % (len(miss), len(d["changes"])))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
