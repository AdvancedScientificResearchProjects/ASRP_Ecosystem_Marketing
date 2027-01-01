#!/usr/bin/env python3
"""One-time step for a page that comes behind a door: hand-written tables and status lists become rows with a sign. Usage: adopt.py PAGE ... (reads REPO/docs, writes docs)
Generated blocks (<!-- name:start --> ... <!-- name:end -->), code and folded parts stay as they are. Every word, comment, link and picture must stay, in the same order;
the only wanted changes are the pairs in adopt_text.py. Afterwards the text is edited in the page itself and this program is not needed."""
import sys, re
from build_doors import *
from adopt_text import EDITS, ICS, KEEP, SHORTROWS
MARK = {"ru": (("НЕ ПРОВЕРЕНО", "question"), ("ЗАЯВЛЕНО", "link"), ("ПРОВЕРЕНО", "check")), "en": (("NOT VERIFIED", "question"), ("STATED", "link"), ("VERIFIED", "check"))}
GIVES = {"Что берёт и что даёт": ["in", "out"], "Что берёт и что отдаёт": ["in", "out"]}
def cells(r): return [c.strip() for c in re.split(r"(?<!\\)\|", r.strip().strip("|"))]
def proof(t, X): return next((ic for w, ic in MARK[X] if f"**{w}" in t), None)
def stages(c, X):
    ls = c.split("<br>"); n = next((j for j, x in enumerate(ls) if x.startswith(("*Стадия", "*Stage"))), 0); ws = WORDS[X]
    rx = r"(?<!are )(?<!is )(?<!not )(?<!подписки )(?<!ключи )\b(" + "|".join(sorted(ws, key=len, reverse=True)) + r")\b"
    ls[n] = re.sub(rx, lambda m: f'<img src="assets/sections/stage-{list(ws).index(m[1])}.{X}.svg" height="24" align="absmiddle" alt="{m[1]}">', ls[n]); return "<br>".join(ls)
def small(ic, tag, text): return f'<img align="left" width="32" src="assets/sections/in-{ic.strip("~")}-{tag}.svg" alt=""> {text}<br clear="left">'
def phases(ls, ics, k):
    """A tree drawn with letters inside a code block: a sign for every phase, its lines as a list."""
    o = []; p = 0
    for x in "\n".join(ls[1:-1]).split("\n"):
        y = re.sub(r"^[├└│─ ]+", "", x).strip()
        if not y: continue
        if x.startswith(("├", "└")): o.append(["-", y])
        elif x[0] not in "│ ": o.append(["#", y])
        elif o[-1][0] == "#" and "<br>" not in o[-1][1]: o[-1][1] = f"**{o[-1][1]}**<br>{y}"
        else: o[-1][1] += " " + y
    r = []
    for q, y in o:
        if q == "#": r += ["", row(ics[p], k, re.sub(r"\s{2,}", " ", y)), ""]; p += 1
        else: r.append("- " + y)
    assert p == len(ics), p
    return r + [""]
def row(ic, tag, text, href=None):
    w = 44 if tag == "proof" else 64; vis = [plain(re.sub(r'<img[^>]*alt="([^"]*)">', r"\1..", x)) for x in text.split("<br>")]; n = sum(max(1, -(-len(x) // 74)) for x in vis)
    need = {4: 92, 5: 116, 6: 140, 7: 164, 8: 188, 9: 212}.get(min(n, 9), 0) if w > 50 else {3: 100, 4: 134, 5: 170, 6: 205, 7: 240}.get(min(n, 7), 0)      # 64ths of the sign's width
    im = f'<img align="left" width="{w}" src="assets/sections/in-{ic.strip("~")}-{tag}{"-%d" % need if need else ""}.svg" alt="">'
    return (f'<a href="{href}">{im}</a>' if href else im) + f' {text}<br clear="left">'
def pick(t, ics, j, k, X):
    pr = proof(t, X)
    if pr: return pr, "proof", None
    m = re.match(r"[*\s]*\[[^\]]+\]\(((\w+)(?:\.ru)?\.md[^)]*)\)", t); href = m and m[1]
    return (ics[j] if ics else PICON[m[2]] if m and m[2] in PICON else ICONS[k]), k, href
def table(rows, ics, k, X, tight=False):
    head = cells(rows[0]); num = head[0] == "#"; bare = any(cells(x)[1 + num:][:1] in (["нет"], ["none"]) for x in rows[2:]); head = head[num:]; o = ["<sub>" + " · ".join(h for h in head if h) + "</sub>"]; st = [bool(re.search("тадия|тадии|tage|отовность|eadiness", h)) for h in head]
    for j, r in enumerate(rows[2:]):
        c = cells(r)
        if num: c = [f"{c[0]}. " + (c[1] if "**" in c[1] else f"**{c[1]}**")] + c[2:]
        a = re.sub(r"(?<=\*\* )\((.*)\)$", lambda m: re.sub(r"\A(?!<img)", "· ", stages(m[1], X)) if "<img" in stages(m[1], X) else m[0], c[0]); ic, tag, href = pick(r if proof(r, X) else a, ics, j, k, X)
        if "**" not in a and not proof(a, X) and len(plain(a)) < 60: a = f"**{a}**"
        if " →<br>" in c[-1]: c[-1] = ("*Куда ведёт:* " if X == "ru" else "*Leads to:* ") + c[-1].replace(" →<br>", " → ")
        if tight: o.append(small(ics[j], k, a + ": " + "; ".join(c[1:]))); continue
        rest = [stages(x, X) if s or (len(c) == 2 and any(st)) else x for x, s in zip(c[1:], st[1:])]
        if len(c) > 2: rest = [f"*{h}:* {x}" if n or bare else x for n, (h, x) in enumerate(zip(head[1:], rest))]
        o.append(row(ic, tag, "<br>".join([a.replace("<br>**", " · **") if proof(a, X) else a] + rest), href))
    return o
def blocks(body):
    L_ = body.split("\n"); i = 0
    while i < len(L_):
        x = L_[i]; j = i + 1; kind = "raw"; m = re.match(r"<!-- ([\w-]+):start -->", x)
        if m:
            kind = "facts" if m[1] == "memory-facts" else "raw"
            while f"<!-- {m[1]}:end" not in L_[j - 1]: j += 1
        elif x.startswith("```"):
            while not L_[j].startswith("```"): j += 1
            j += 1
        elif x.startswith("<details"):
            while "</details>" not in L_[j - 1]: j += 1
        elif x.startswith("|"):
            kind = "table"
            while j < len(L_) and L_[j].startswith("|"): j += 1
        elif x.startswith("- "):
            kind = "list"
            while j < len(L_) and L_[j].startswith(("- ", "  ")): j += 1
        yield kind, L_[i:j]; i = j
def dress(pg, body, X, heads):
    d = DATA[pg]; k = d["door"]; o = []; n = -1; h = ""; seen = False; used = set(); turn = {}; s = low(pg)
    for kind, ls in blocks(body):
        ics = ICS.get(pg, {}).get(h) or GIVES.get(h); two = bool(ics) and isinstance(ics[0], list)      # two tables or lists under one heading
        if two: ics = ics[turn.get(h, 0)] if turn.get(h, 0) < len(ics) else None; turn[h] = turn.get(h, 0) + (kind in ("table", "list"))
        it = [x.replace("\n  ", "\n") for x in re.split(r"^- ", "\n".join(ls), flags=re.M)[1:]] if kind == "list" else []
        proofs = bool(it) and all(proof(x, X) for x in it)
        if (kind == "table" or proofs) and h in KEYED and not seen:
            seen = True; o += ["", picture("proof-key", "; ".join(f"{b}: {c}" for _, b, c in KEY[X]), X, ""), ""]
        if kind == "table" and (pg, h) not in KEEP: used.add(h); o += [""] + sum(([x, ""] for x in table(ls, ics, k, X, h in SHORTROWS)), [])
        elif ls[0].startswith("```text") and ics: used.add(h); o += phases(ls, ics, k)
        elif kind == "facts": o += ["", "<details><summary>" + ("Факты этой страницы и их источники" if X == "ru" else "The facts of this page and their sources") + "</summary>", ""] + ls + ["", "</details>", ""]
        elif it and (ics or proofs):
            used.add(h)
            if ics and len(it) == 1 < len(ics): turn[h] = turn.get(h, 0) + 1; ics = ics[turn[h] - 1:][:1]      # a list with empty lines between its entries
            assert not ics or len(ics) == len(it), (pg, X, h, len(it))
            for j, x in enumerate(it):
                ic, tag, _ = pick(x, ics, j, k, X); x = x.rstrip(); o += [row(ic, tag, x if tag == "proof" else re.sub(r"\A((?:<!--.*?-->)?\*\*[^*]+\*\*)[ ]", r"\1<br>", x)), ""]
        elif ls != ["---"]:
            o += ls
            if len(ls) == 1 and re.match("#{2,4} ", ls[0]):
                n += 1; h = heads[n]
                if ICS.get(pg, {}).get("strip") == h: used.add("strip"); o += ["", picture("strip-" + s, d["strip"][X] + ": " + "; ".join(f"{c[X == 'en'][0]}, {c[X == 'en'][1]}" for _, _, *c in d["strip"]["items"]), X, ""), ""]
    assert not set(ICS.get(pg, {})) - used, (pg, X, "headings not met", set(ICS[pg]) - used)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(o)).strip()
KEYED = ("Статус подтверждений", "Подтверждения")
def source(pg, X):
    t = (REPO / file(pg, X).relative_to(ROOT)).read_text(encoding="utf-8")
    for a, b in EDITS.get(pg, {}).get(X, ()):
        assert t.count(a) == 1 or b in t, (pg, X, "the edit does not fit", a); t = t.replace(a, b)
    if re.search(r"^\| (Семейство|Family) \|", t, re.M):      # catalogue of goods: the product names the row, its family goes last
        b = re.search(r"^\| (?:Семейство|Family) \|.*?\n(?!\|)", t, re.M | re.S); t = t.replace(b[0], "".join("| " + " | ".join(c[1:] + c[:1]) + " |\n" for c in map(cells, b[0].strip().split("\n"))))
    title, body = split(t); return title, re.sub(r"\A\s*</div>", "", body).strip()
def headings(b): return [plain(x) for x in re.findall(r"^#{2,4} (.+)$", "\n".join("\n".join(l) for kd, l in blocks(b) if len(l) == 1), re.M)]
def words(t): return re.findall(r"\w+", re.sub(r"<[^>]+>|\]\([^)]*\)", " ", re.sub(r'<img src="assets/sections/stage-[^>]*alt="([^"]*)">', r"\1", re.sub(r"<!--.*?-->", "", t, flags=re.S))))
def lost(a, b):
    it = iter(b); return next((x for x in a if not any(x == y for y in it)), None)
for pg in sys.argv[1:]:
    ru = headings(source(pg, "ru")[1])
    for X in ("ru", "en"):
        title, body = source(pg, X); assert len(headings(body)) == len(ru), (pg, "RU and EN have different headings", len(ru), len(headings(body))); t = dress(pg, body, X, ru)
        for what, rx in (("comment", r"<!--.*?-->"), ("link", r"\]\([^)]*\)"), ("picture", r"<picture>.*?</picture>")):
            x = lost(re.findall(rx, body, re.S), re.findall(rx, t, re.S)); assert not x, (pg, X, "lost", what, x)
        x = lost(words(body.replace("```text", "")), words(t)); assert not x, (pg, X, "lost word", x)
        if "/" in pg: t = re.sub(r'(?<=["\s])assets/sections/', "../docs/assets/sections/", t); file(pg, X).parent.mkdir(exist_ok=True)
        file(pg, X).write_text(page(pg, X, f"# {title}\n\n{t}\n"), encoding="utf-8")
    print(pg, len(words(body)), "words kept")
