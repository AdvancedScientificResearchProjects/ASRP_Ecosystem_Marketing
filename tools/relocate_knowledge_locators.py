#!/usr/bin/env python3
"""Move `path:line` locators of the knowledge corner to the line where their quote now is.

    python3 tools/relocate_knowledge_locators.py           # rewrite knowledge/findings/*.yaml in place
    python3 tools/relocate_knowledge_locators.py --check   # exit 1 if a locator would move or a quote is lost

When a page of this repository gains or loses lines, the corner's locators point at the wrong line and
check_knowledge.py reports K4. This script changes only the line number, and only when the quote (whitespace and
case normalised, the same window of five lines the checker uses) is found elsewhere in the same file: the nearest
such line wins. A quote that is no longer in the file is reported and left alone; that needs a new corner run,
not a moved number. Quotes are read with PyYAML; the files are edited line by line so their layout stays.
"""
import argparse
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOC = re.compile(r"^(\s+locator: )(\S+?):(\d+)$")
ANY_LOC = re.compile(r"^\s+locator: ")


def norm(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def window(lines, n):
    return norm(" ".join(lines[max(0, n - 2): n + 3]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    import yaml
    cache, moved, lost = {}, [], []
    for p in sorted(glob.glob(os.path.join(ROOT, "knowledge/findings/*.yaml"))):
        text = open(p, encoding="utf-8").read()
        lines = text.split("\n")
        quotes = [str(e.get("quote", "")) for f in (yaml.safe_load(text) or {}).get("findings") or []
                  for e in f.get("evidence") or [] if "locator" in e]
        at = [i for i, ln in enumerate(lines) if ANY_LOC.match(ln)]
        if len(at) != len(quotes):
            raise SystemExit("%s: cannot pair locator lines with quotes" % p)
        changed = False
        for i, quote in zip(at, quotes):
            m = LOC.match(lines[i])
            if not m or m.group(2).startswith("http"):
                continue
            rel, n = m.group(2), int(m.group(3))
            path = os.path.join(ROOT, rel)
            if not os.path.isfile(path):
                continue
            if rel not in cache:
                cache[rel] = open(path, encoding="utf-8", errors="replace").read().splitlines()
            page, q = cache[rel], norm(quote)
            if q in window(page, n):
                continue
            hits = [k for k in range(1, len(page) + 1) if q in window(page, k)]
            if not hits:
                lost.append("%s:%d %s" % (rel, n, q[:60]))
                continue
            best = min(hits, key=lambda k: (0 if q[:20] in norm(page[k - 1]) else 1, abs(k - n)))
            lines[i] = "%s%s:%d" % (m.group(1), rel, best)
            moved.append("%s:%d -> %d" % (rel, n, best))
            changed = True
        if changed and not a.check:
            with open(p, "w", encoding="utf-8") as fh:
                fh.write("\n".join(lines))
    for x in lost:
        print("quote no longer in its file (needs a corner run):", x)
    print("%s %d locator(s)" % ("would move" if a.check else "moved", len(moved)))
    return 1 if (a.check and moved) or lost else 0


if __name__ == "__main__":
    sys.exit(main())
