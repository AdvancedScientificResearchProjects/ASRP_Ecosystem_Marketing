#!/usr/bin/env python3
"""The frame of the pages behind the ten doors. Usage: build_doors.py [--check [--text-only]] [PAGE ...]

Data: docs/data/doors.json (door, order, icon, scene, stage, facts, next page and the reason, RU and EN).
In every page named there this program writes, in place and nothing else:
  line 1 and 3                                   language and breadcrumb
  <!-- section-nav:start --> ... :end -->        below the title: stage, opening picture with its description, main facts, "On this page"
  <!-- page-nav:start --> ... :end -->           at the foot: "Where next", the pages of the same door, all ten doors, date, support
and the pictures that the pages show from docs/assets/sections. The text between the two blocks belongs to the page; it is edited by hand there.
Running it twice changes nothing. --check writes nothing and exits 1 if a page or a picture is stale, a fact is no longer on its page, or a link is broken."""
import sys, re, html, os, tempfile, shutil, pathlib
from concurrent.futures import ThreadPoolExecutor
import nav
from nav import *
import inner_art
sys.path.append(str(REPO / "tools"))
import market_nav
_ALL = json.loads((ROOT / "docs/data/doors.json").read_text(encoding="utf-8")); DOORS = _ALL["doors"]
NEAR = _ALL["neighbours"]      # pages with a navigation of their own that the list of a door still shows
DATA = {pg: dict(d, door=k) for k, v in DOORS.items() for pg, d in v.items()}
FINAL = OUT; TMP = pathlib.Path(tempfile.mkdtemp())
OWN = ("in-", "stage-", "strip-", "facts-", "go-", "proof-key", "here-", "mini-", "open-")
WORDS = {"ru": {"работает": "works", "построено": "built", "построен": "built", "построены": "built", "построена": "built", "в разработке": "dev", "план": "plan", "в планах": "plan", "работают": "works"},
         "en": {"running": "works", "built": "built", "in development": "dev", "planned": "plan"}}
PROOF = {"question": "#94a3b8", "link": "#38bdf8", "check": "#34d399"}
KEY = {"ru": (("check", "ПРОВЕРЕНО", "есть подтверждение"), ("link", "ЗАЯВЛЕНО", "есть публичная ссылка"), ("question", "НЕ ПРОВЕРЕНО", "подтверждения здесь нет")),
       "en": (("check", "VERIFIED", "evidence was found"), ("link", "STATED", "there is a public link"), ("question", "NOT VERIFIED", "no evidence here"))}
W = {"ru": dict(root="Экосистема ASRP", main="Главное", stage="Стадия", next="Куда дальше", go="Дальше", also="Ещё за этой дверью", back="Вернуться к двери", all="Все десять дверей", home="Главная страница", pages="Все страницы", twin="**[English]({0}.md) | Русский**"),
     "en": dict(root="ASRP ecosystem", main="In short", stage="Stage", next="Where next", go="Next", also="More behind this door", back="Back to the door", all="All ten doors", home="Main page", pages="All pages", twin="**English | [Русский]({0}.ru.md)**")}
esc = html.escape
def kin(k):
    """The pages of a door in reading order, with their signs; a neighbour stands after the page it names."""
    o = []
    for pg, d in DOORS[k].items(): o += [(pg, d["icon"])] + [(q, n["icon"]) for q, n in NEAR.items() if n["door"] == k and n["after"] == pg]
    return o
def low(pg):
    s = pg.lower().replace("_", "-").replace("/", "-"); return "page-" + s if s in ORDER else s   # the page SCHOOL is not the door "school"

# ---------- pictures: drawn into a temporary folder; only changed ones reach docs/assets/sections
def opening(n, d, t, col, X):
    """Use the same illustration for desktop and mobile, with a separate title layout."""
    a, b = t["head"]
    art = inner_art.scene(d["scene"])
    ti = html.escape(f"{a} {b}. {t['sub']}")
    for mobile, w, h in [(False, 766, 262), (True, 358, 318)]:
        x, y, size, step = (20, 41, 27, 31) if mobile else (32, 92, 34, 41)
        limit = 316 if mobile else 314
        fs = min(size, size * limit / max(wid(a, size), wid(b, size)))
        su = min(17, 17 * limit / wid(t["sub"], 17))
        transform = "translate(15 117) scale(.82)" if mobile else "translate(355 14)"
        g = stars(w, h, 72, n) + f"<g transform='{transform}'>{art}</g>"
        g += T(x, y, html.escape(a), round(fs, 1), "#eef3ff", 700)
        g += T(x, y + step, html.escape(b), round(fs, 1), "#b9ccff", 700)
        g += T(x, y + 2 * step, html.escape(t["sub"]), round(su, 1), "#e8eef8")
        if not mobile:
            g += "<path d='M32 49h74' stroke='url(#edge)' stroke-width='3' stroke-linecap='round'/>"
        save(n + ("-mobile" if mobile else "") + "." + X, w, h, ti, g, col=col)

def strip(n, st, col, X, label="", arrows=False, cols=None):
    """Row of signs with two lines each; st: (icon, stage or None, word, line)."""
    wi = 766; w = wi / len(st); t = 26 if label else 0; H = t + (166 if any(x[1] for x in st) else 138); g = stars(wi, H, 26, n) + (T(24, 28, label, 17, col, 700) if label else ""); al = html.escape("; ".join(f"{x[2]}: {x[3]}" for x in st))
    for j, x in enumerate(st):
        cx = w * (j + .5); c = cols[j] if cols else col; f1 = min(17, 17 * (w - 8) / wid(x[2], 17)); f2 = min(15, 15 * (w - 6) / wid(x[3], 15)); assert f2 > 13 and f1 > 13, x
        if arrows and j: g += f"<path d='M{cx-w+36:.0f} {t+46}H{cx-42:.0f}' stroke='{col}' stroke-width='2.5' stroke-dasharray='1 6' stroke-linecap='round'/><path d='M{cx-46:.0f} {t+40}l6 6-6 6' fill='none' stroke='{col}' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'/>"
        g += f"<circle cx='{cx:.0f}' cy='{t+46}' r='30' fill='#121e34' stroke='{c}' stroke-width='2'/>" + li(x[0], cx, t + 46, 35, "#fff", 2.2) + T(round(cx), t + 98, esc(x[2]), round(f1, 1), w=700, a="middle") + T(round(cx), t + 119, esc(x[3]), round(f2, 1), SUB, a="middle")
        if x[1]: pw = pill(0, 0, x[1], k=.93)[1]; g += pill(round(cx - pw / 2), t + 131, x[1], k=.93)[0]
    save(f"{n}.{X}", wi, H, al, g, col=col, glow=(.5, 0))
    rh = 66; H = t + rh * len(st) + 16; g = stars(358, H, 26, n) + (T(18, 28, label, 17, col, 700) if label else "")
    for j, x in enumerate(st):
        cy = t + 8 + rh * (j + .5); c = cols[j] if cols else col
        if arrows and j: g += f"<path d='M42 {cy-rh+26:.0f}V{cy-26:.0f}' stroke='{col}' stroke-width='2.5' stroke-dasharray='1 6' stroke-linecap='round'/>"
        g += f"<circle cx='42' cy='{cy:.0f}' r='24' fill='#121e34' stroke='{c}' stroke-width='2'/>" + li(x[0], 42, cy, 28, "#fff", 2) + T(80, cy - 4, esc(x[2]), round(min(17, 17 * ((344 - pill(0, 0, x[1], k=.93)[1] - 88) if x[1] else 264) / wid(x[2], 17)), 1), w=700) + T(80, cy + 17, esc(x[3]), 15, SUB)
        if x[1]: pw = pill(0, 0, x[1], k=.93)[1]; g += pill(round(344 - pw), cy - 24, x[1], k=.93)[0]
    save(f"{n}-mobile.{X}", 358, H, al, g, col=col, glow=(.1, .3))
def go(n, t, ic, col, X):
    """Large card of the recommended page."""
    fs = min(28, 28 * 520 / wid(t, 28)); ar = lambda x, y: f"<path d='M{x} {y}h26m-10-10l10 10-10 10' fill='none' stroke='{ARROW}' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'/>"
    save(f"{n}.{X}", 766, 112, t, stars(766, 112, 34, n) + icon(ic, 68, 56, 56, nav_icon(col), 80) + T(130, 48, W[X]["go"], 16, SUB2) + T(130, 80, t, round(fs, 1), w=700) + ar(704, 56), col=col, glow=(.1, .5))
    ls = wrap(t, 20, 206); save(f"{n}-mobile.{X}", 358, 104, t, stars(358, 104, 20, n) + icon(ic, 48, 52, 44, nav_icon(col), 62) + T(94, 62 - 12 * len(ls), W[X]["go"], 15, SUB2) + "".join(T(94, 88 - 12 * len(ls) + 24 * j, x, 20, w=700) for j, x in enumerate(ls)) + ar(316, 52), col=col, glow=(.1, .5))
def badge(n, word, X):
    g, w = pill(1, 1, WORDS[X][word], word, .92); w += 2
    (A.OUT / f"{n}.svg").write_text(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w:.0f} 26' width='{w:.0f}' height='26' role='img'><title>{word}</title><rect x='1' y='1' width='{w-2:.0f}' height='24' rx='12' fill='#0b1220'/>{g}</svg>\n", encoding="utf-8")
def sign(n):
    """in-<icon>-<door or "proof">[-<height>]: the sign of a row; the height is a transparent foot that keeps a long text beside it."""
    _, ic, tag, *h = n.split("-"); tile(n, ic if ic in IC else "~" + ic, PROOF[ic] if tag == "proof" else P[tag]["col"])
    if h:
        p = A.OUT / f"{n}.svg"; H_ = round(120 * int(h[0]) / 64)
        p.write_text(p.read_text(encoding="utf-8").replace("viewBox='0 0 120 120' width='120' height='120'", f"viewBox='0 0 120 {H_}' width='120' height='{H_}'", 1), encoding="utf-8")
def draw(texts):
    """Every picture that belongs to this program: those of the frame and those named in the text of the pages."""
    class Off: run = staticmethod(lambda *a, **k: None)
    keep = A.OUT, A.subprocess; A.OUT, A.subprocess = TMP, Off
    for X in ("ru", "en"):
        A.LANG[0] = X; i = X == "en"
        for k, v in DOORS.items():
            col = P[k]["col"]
            for pg, d in v.items():
                s = low(pg); opening("open-" + s, d, d[X], col, X); strip("facts-" + s, [(f["icon"], f["stage"], *f[X][:2]) for f in d["facts"]], col, X, W[X]["main"])
                if "strip" in d: strip("strip-" + s, [(a, b, *(c[i])) for a, b, *c in d["strip"]["items"]], col, X, "", True)
                for here in (0, 1): mini(f"{'here' if here else 'mini'}-{s}.{X}", d["icon"], SHORT[pg][i], col, here, X)
                nx = d["next"]
                if nx[:5] != "door:": go("go-" + low(nx), SHORT[nx][i], DATA[nx]["icon"], P[DATA[nx]["door"]]["col"], X)
        for q, d in NEAR.items(): mini(f"mini-{low(q)}.{X}", d["icon"], SHORT[q][i], P[d["door"]]["col"], 0, X)
        strip("proof-key", [(a, None, b, c) for a, b, c in KEY[X]], P["company"]["col"], X, "", False, [PROOF[x[0]] for x in KEY[X]])
        for j, w in enumerate(WORDS[X]): badge(f"stage-{j}.{X}", w, X)
    for n in set(re.findall(r"assets/sections/(in-[\w\-]+)\.svg", "".join(texts))): sign(n)
    A.OUT, A.subprocess = keep
    new = {p.name: p.read_text(encoding="utf-8") for p in TMP.glob("*.svg")}
    used = {n: s for n, s in new.items() if not n.startswith("stage-") or n in "".join(texts)}
    changed = [n for n, s in used.items() if not (FINAL / n).exists() or (FINAL / n).read_text(encoding="utf-8") != s or not (FINAL / n).with_suffix(".png").exists()]
    doors_ = {f"{a}-{k}" for a in ("mini", "here", "open") for k in ORDER}
    old = [p for p in FINAL.glob("*") if p.name.startswith(OWN) and p.with_suffix(".svg").name not in used and p.name.split(".")[0].removesuffix("-mobile") not in doors_]
    return used, changed, old

# ---------- the frame
def lang_of(f): return "ru" if f.name.endswith(".ru.md") else "en"
def file(pg, X): return ROOT / (("" if "/" in pg else "docs/") + pg + ext(X) + ".md")
def rel(f, target):
    p, _, fr = target.partition("#"); return os.path.relpath(ROOT / p, f.parent) + ("#" + fr if fr else "")
def link_to(pg, X, f): return rel(f, str(file(pg, X).relative_to(ROOT)))
def door(k, X, f): return rel(f, f"docs/sections/{P[k]['file']}{ext(X)}.md")
def block(name, rows): return "\n\n".join([f"<!-- {name}:start -->\n<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->", *rows, f"<!-- {name}:end -->"])
def split(t):
    """The page without its frame: title and text."""
    t = re.sub(r"<!-- (section|page)-nav:start -->.*?<!-- \1-nav:end -->\n*", "", t, flags=re.S)
    m = re.search(r"^# (.+)$", t, re.M); return m[1], t[m.end():].strip()
def page(pg, X, text):
    d = DATA[pg]; t = d[X]; f = file(pg, X); k = d["door"]; i = X == "en"; w = W[X]; s = low(pg); a = rel(f, "docs") + "/"; a = "" if a == "./" else a
    title, body = split(text); short = lambda q: SHORT[q][i]; kids = [q for q, _ in kin(k)]; ST_ = {v: n for n, v in reversed(WORDS[X].items())}
    facts = "; ".join(f"{x[X][0]}: {x[X][1]}" + (f" ({ST_[x['stage']]})" if x["stage"] else "") for x in d["facts"])
    heads = [x for x in re.findall(r"^## (.+)$", re.sub(r"^```.*?^```", "", body, flags=re.S | re.M), re.M)] + [w["next"]]
    top = ([f"**{w['stage']}:** " + f'<img src="{a}assets/sections/stage-{list(WORDS[X]).index(ST_[d["stage"]])}.{X}.svg" height="24" align="absmiddle" alt="{ST_[d["stage"]]}">'] if d["stage"] else []) + ([picture(d["header"], t["hdesc"], X, a), f"*{t['hdesc']}*"] if d.get("header") else [picture("open-" + s, t["desc"], X, a), f"*{t['desc']}*"]) + [picture("facts-" + s, f"{w['main']}. {facts}", X, a), *(deep_contents(body, heads, X) if pg in DEEP else contents(heads, X))]
    nx = d["next"]; q = nx[5:] if nx[:5] == "door:" else None; nt = P[q]["t"][i] if q else short(nx); nu = door(q, X, f) if q else link_to(nx, X, f)
    sis = [(("here-" if p == pg else "mini-") + low(p), short(p), None if p == pg else link_to(p, X, f)) for p in kids]; dn, du = P[k]["t"][i], door(k, X, f)
    foot = ["## " + w["next"], f"{t['reason']} **[{nt} →]({nu})**", picture(("gate-" + q) if q else "go-" + low(nx), nt, X, a, nu), f"**{w['also']}**", tiles(sis, X, a), names(sis)]
    if not q: foot += [f"**{w['back']}:** [{dn}]({du})", picture("gate-" + k, dn, X, a, du)]
    else: foot += [f"**{w['back']}:** [{dn}]({du})"]
    foot += [f"**{w['all']}:** " + " · ".join(f"[{P[x]['t'][i]}]({door(x, X, f)})" for x in ORDER), f"[{w['home']}]({rel(f, 'README' + ext(X) + '.md')}) · [{w['pages']}]({rel(f, 'docs/README' + ext(X) + '.md')})", "---",
             *[x for x in market_nav.ending(str(f.relative_to(ROOT)), "#" + slug(plain(title))) if x]]
    return "\n\n".join([w["twin"].format(f.name.removesuffix(".ru.md").removesuffix(".md")), f"[{w['root']}]({rel(f, 'README' + ext(X) + '.md')}) → [{dn}]({du}) → **{re.sub(r'^(Экосистема ASRP|ASRP Ecosystem) — ', '', plain(title))}**", f"# {title}", block("section-nav", top), body, block("page-nav", foot)]) + "\n"

DEEP = {"PATHS_TO_MONEY_RESEARCH", "TARGET_MARKETS", "OUTREACH", "TRACK_RECORD"}   # their blocks are third-level headings: each gets a direct link
def deep_contents(body, heads, X):
    """Contents of a page whose blocks stand one level down: the line of its sections, then the blocks of every section that has
    three or more of them. A long list is folded, so that it stays short on a phone."""
    en = X == "en"; text = re.sub(r"^```.*?^```", "", body, flags=re.S | re.M); ln = lambda x: f"[{plain(x)}](#{slug(plain(x))})"
    rows = [("**On this page:** " if en else "**На этой странице:** ") + " · ".join(ln(x) for x in heads)]
    for sec in re.split(r"^(?=## )", text, flags=re.M):
        m = re.match(r"## (.+)$", sec, re.M); sub = re.findall(r"^### (.+)$", sec, re.M)
        if not m or len(sub) < 3: continue
        name = ("In “%s”" if en else "В разделе «%s»") % plain(m[1])
        if sum(len(plain(x)) for x in sub) <= 400: rows.append(f"**{name}:** " + " · ".join(ln(x) for x in sub))
        else: rows.append(f"<details><summary><b>{name}</b> ({len(sub)})</summary>\n\n" + "\n".join("- " + ln(x) for x in sub) + "\n\n</details>")
    return rows
def flat(t): return re.sub(r"\s+", " ", re.sub(r'<img [^>]*alt="([^"]*)"[^>]*>', r"\1", re.sub(r"<!--.*?-->", "", t, flags=re.S)))
def problems(pg, X, t):
    f = file(pg, X); say = []; body = flat(split(t)[1]); d = DATA[pg]
    say += [f"the fact is not on the page any more: {x[X][2]}" for x in d["facts"] if flat(x[X][2]) not in body]
    text = set(re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", t)); frame = {door(q, X, f) for q in ORDER} | {link_to(q, X, f) for q, _ in kin(d["door"]) if q != pg}
    say += [f"no way to {u}" for u in frame - text] + [f"only a picture leads to {u}" for u in re.findall(r'<a href="([^"]+)"', t) if u not in text]
    say += ["a picture has no description" for x in re.findall(r"<img [^>]*>", t) if "alt=" not in x]
    for u in text | {y for x in re.findall(r'(?:src|srcset|href)="([^"]+)"', t) for y in [x.split(" ")[0]]}:
        if re.match(r"[a-z]+:", u): continue
        p, _, fr = u.partition("#"); near = (f.parent / p).resolve(); c = [f] if not p else [y for y in (near, REPO / os.path.relpath(near, ROOT.resolve())) if y.exists()]
        if not c: say.append(f"broken: {u}")
        elif fr and c[0].suffix == ".md" and fr not in anchors(c[0]): say.append(f"no such heading: {u}")
    return [f"{f.relative_to(ROOT)}: {x}" for x in say]
def main():
    chk = "--check" in sys.argv; bad = []; new = {}
    text_only = "--text-only" in sys.argv
    if text_only and not chk:
        sys.exit("--text-only requires --check")
    for pg in DATA:
        for X in ("en", "ru"):
            f = file(pg, X)
            if not f.exists(): bad.append(f"missing: {f.relative_to(ROOT)}"); continue
            old = f.read_text(encoding="utf-8"); new[f] = page(pg, X, old)
            if old != new[f]:
                if chk: bad.append(f"stale: {f.relative_to(ROOT)}")
                else: f.write_text(new[f], encoding="utf-8"); print("written:", f.relative_to(ROOT))
    pics, changed, gone = ([], [], []) if text_only else draw(new.values())
    if chk: bad += [f"stale picture: {n}" for n in changed] + [f"picture of no page: {p.name}" for p in gone]
    else:
        for p in gone: p.unlink()
        for n in changed: shutil.copy(TMP / n, FINAL / n)
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda n: small_png(FINAL / n), changed))
        if changed or gone: print(f"pictures: {len(changed)} written, {len(gone)} removed")
    for pg in DATA:
        for X in ("en", "ru"):
            if file(pg, X) in new: bad += problems(pg, X, new[file(pg, X)])
    shutil.rmtree(TMP)
    pictures = "drawing skipped" if text_only else f"{len(pics)} pictures"
    print("\n".join(bad) or f"ok: {len(new)} pages, {pictures}")
    return bool(bad)
if __name__ == "__main__": sys.exit(main())
