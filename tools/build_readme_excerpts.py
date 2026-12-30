#!/usr/bin/env python3
"""Pulls sections of the detail pages into the showcase READMEs, so the front page shows the
ecosystem map, component tables, patents, legal entities, funding and so on without a second
copy of the text that could drift.

    python3 tools/build_readme_excerpts.py

A README marks a slot like this (one line each):

    <!-- excerpt PAGE H2INDEX [stop=REGEX] [mode=headings|images] -->
    ...generated, do not edit by hand...
    <!-- /excerpt -->

PAGE is a docs page stem (ECOSYSTEM), H2INDEX the zero-based index of the `##` section on that
page. README.md reads docs/PAGE.md, README.ru.md reads docs/PAGE.ru.md; both pages have the same
structure. The section is copied verbatim except that the `##` heading line is dropped (the README
supplies its own), relative links are re-based from docs/ to the repository root, and a trailing
rule is removed.

    stop=REGEX     cut the section before the first line matching REGEX
    mode=headings  emit only a bullet list of the section's `###` headings, linked to the page
    mode=images    emit only the section's images (with their alt text), linked to the page
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inventory import github_slug  # noqa: E402

SLOT = re.compile(r"<!-- excerpt (\w+) (\d+)((?: \w+=\S+)*) -->\n.*?<!-- /excerpt -->", re.S)
IMG = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
HTML_IMG = re.compile(r'<img src="([^"]+)"(?: width="100%")? alt="([^"]*)">')  # the form tools/mobile_pictures.py writes inside <picture>
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import mobile_pictures  # noqa: E402


def section(path, index):
    """Lines of the index-th `##` section (heading line excluded) and all heading anchors."""
    lines = open(path, encoding="utf-8").read().split("\n")
    seen, anchors, starts = {}, {}, []
    in_code = False
    for i, ln in enumerate(lines):
        if ln.startswith("```"):
            in_code = not in_code
        if in_code:
            continue
        m = re.match(r"^(#{1,6}) (.*)$", ln)
        if m:
            anchors[i] = github_slug(m.group(2).strip(), seen)
            if len(m.group(1)) == 2:
                starts.append(i)
    a = starts[index]
    b = starts[index + 1] if index + 1 < len(starts) else len(lines)
    return lines, a, b, anchors


def rebase(line, page_file):
    """docs/-relative links -> repository-root-relative links."""
    def fix(target):
        if re.match(r"^[a-z]+:", target):
            return target
        if target.startswith("#"):
            return "docs/" + page_file + target
        if target.startswith("../"):
            return target[3:]
        return "docs/" + target

    line = re.sub(r"\]\(([^)\s]+)\)", lambda m: "](" + fix(m.group(1)) + ")", line)
    return re.sub(r"(srcset|src|href)=\"([^\"]+)\"", lambda m: '%s="%s"' % (m.group(1), fix(m.group(2))), line)


# invisible marks of knowledge/grounds.yaml: they stay in the source page and are not copied
CLAIM_MARK = re.compile(r"<!-- /?claim:[^\s>]+ -->")


def render(page, index, opts, ru):
    page_file = page + (".ru.md" if ru else ".md")
    lines, a, b, anchors = section(os.path.join("docs", page_file), index)
    body = list(range(a + 1, b))
    if "stop" in opts:
        rx = re.compile(opts["stop"])
        for k, i in enumerate(body):
            if rx.search(lines[i]):
                body = body[:k]
                break
    mode = opts.get("mode")
    out = []
    if mode == "headings":
        for i in body:
            m = re.match(r"^### (.*)$", lines[i])
            if m and i in anchors:
                out.append("- [%s](docs/%s#%s)" % (m.group(1).strip(), page_file, anchors[i]))
    elif mode == "images":
        for i in body:
            found = IMG.findall(lines[i]) + [(alt, src) for src, alt in HTML_IMG.findall(lines[i])]
            for alt, src in found:
                head = [j for j in anchors if j <= i]
                frag = "#" + anchors[max(head)] if head else ""
                src = src[3:] if src.startswith("../") else "docs/" + src
                tag = '<a href="docs/%s%s"><img src="%s" width="100%%" alt="%s"></a>' % (page_file, frag, src, alt)
                out.append(mobile_pictures.to_picture(tag, os.path.join(ROOT_DIR, "README.md")))
                out.append("")
    else:
        in_code = False
        for i in body:
            ln = CLAIM_MARK.sub("", lines[i])
            if ln.startswith("```"):
                in_code = not in_code
            out.append(ln if in_code else mobile_pictures.to_picture(rebase(ln, page_file), os.path.join(ROOT_DIR, "README.md")))
        out = narrow_tables(out)
        while out and out[-1].strip() in ("", "---"):
            out.pop()
        while out and not out[0].strip():
            out.pop(0)
    # the copied source may already carry description blocks; add_descriptions drops them and writes its own
    return mobile_pictures.add_descriptions("\n".join(out), os.path.join(ROOT_DIR, "README.md"))


LONG_WORD = 24  # characters; longer unbreakable words do not fit the second column at 390 px


def cells_of(row):
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def stacked(head, c):
    """The cells after the first, one per line. A cell from the fourth column on carries its heading; so does
    every cell of a row that has an empty one, because position alone would then point at the wrong heading."""
    gap = any(not c[k] for k in range(1, len(head)))
    out = []
    for k in range(1, len(head)):
        if c[k]:
            out.append("*%s:* %s" % (head[k], c[k]) if (gap or (k >= 3 and len(head) > 3)) and head[k] else c[k])
    return out


def narrow_tables(lines):
    """Tables of three or more columns become two columns, so the README fits a phone screen.

    The first column stays; the other cells of a row are stacked in the second cell, in their order, each
    after a line break (see `stacked` for which of them carry their column heading). No text is dropped.
    Tables inside code fences are left alone. The source page keeps its own layout.
    """
    out, i, in_code = [], 0, False
    while i < len(lines):
        if lines[i].startswith("```"):
            in_code = not in_code
        if in_code or not (lines[i].startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1])):
            out.append(lines[i])
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].startswith("|"):
            j += 1
        head = cells_of(lines[i])
        rows = [cells_of(r) + [""] * len(head) for r in lines[i + 2:j]]
        longest = max([len(w) for c in rows for cell in c[1:] for w in re.sub(r"\]\([^)]*\)", "]", cell).split()] or [0])
        if len(head) < 3 or not rows:
            out += lines[i:j]
        elif longest > LONG_WORD:
            # a word that cannot wrap (a file name in code, a long id) would still push a two-column table off
            # the screen, so the rows become list items: first cell, then the other cells on their own lines
            out += ["*%s*" % " · ".join(head), ""]
            for c in rows:
                out.append("- " + "<br>".join([c[0]] + stacked(head, c)))
        else:
            out += ["| %s | %s |" % (head[0], " · ".join(head[1:])), "|---|---|"]
            for c in rows:
                out.append("| %s | %s |" % (c[0], "<br>".join(stacked(head, c))))
        i = j
    return out


def main():
    for readme, ru in (("README.md", False), ("README.ru.md", True)):
        text = open(readme, encoding="utf-8").read()

        def repl(m):
            opts = dict(o.split("=", 1) for o in m.group(3).split())
            head = "<!-- excerpt %s %s%s -->" % (m.group(1), m.group(2), m.group(3))
            return head + "\n" + render(m.group(1), int(m.group(2)), opts, ru) + "\n<!-- /excerpt -->"

        new, n = SLOT.subn(repl, text)
        open(readme, "w", encoding="utf-8").write(new)
        print("updated %s: %d excerpt(s), %d bytes" % (readme, n, len(new.encode("utf-8"))))


if __name__ == "__main__":
    main()
