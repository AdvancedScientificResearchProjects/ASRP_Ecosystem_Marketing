#!/usr/bin/env python3
"""Three pictures drawn from docs/data/project_links.json: all projects by area, the ring of links between the areas, the launches of 2027.
python3 tools/project_maps.py          writes docs/assets/links/{all-projects,links-ring,launches-2027}[-mobile].{ru,en}.{svg,png}
python3 tools/project_maps.py --check  says whether the written pictures are current"""
import collections, json, math, sys, tempfile, pathlib
import sections_art as A
import nav, build_doors  # noqa: F401  (they add their icons to the kit)
from sections_art import T, li, glyph, stars, HV, LANG, L

DATA = json.loads((A.ROOT / "docs/data/project_links.json").read_text(encoding="utf-8"))
AREA = {"research": ("flask", "#34d399"), "school": ("cap", "#fbbf24"), "devices": ("wrench", "#22d3ee"), "rights": ("moon", "#a78bfa"),
        "art": ("brush", "#f472b6"), "goods": ("cart", "#fb923c"), "media": ("page", "#38bdf8"), "base": ("code", "#c7d5ee")}
NAME = {r["id"]: r for r in DATA["regions"]}
STAGE = {"on": ("#34d399", "работает", "running"), "built": ("#38bdf8", "построено", "built"), "dev": ("#a78bfa", "в разработке", "in development"), "plan": ("#94a3b8", "в планах", "planned")}
wid = lambda s, z: HV.getlength(s) / 140 * z
up = lambda s: s if '.' in s.split()[0] else s[0].upper() + s[1:]


def mark(x, y, st, r=7):
    c = STAGE[st][0]
    full = st in ("on", "built")
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c if full else 'none'}' stroke='{c}' stroke-width='2.4' stroke-dasharray='{'2 3.4' if st == 'plan' else ''}'/>" + (f"<circle cx='{x}' cy='{y}' r='{r-4}' fill='#0b1430'/>" if st == "built" else "")


def legend(x, y, w, size, per_row=4):
    g = ""; step = w / per_row
    for i, (k, v) in enumerate(STAGE.items()):
        a, b = x + step * (i % per_row), y + (i // per_row) * size * 1.8
        g += mark(a + 8, b - size * .33, k) + T(a + 24, b, L(*v[1:]), size, "#c7d5ee")
    return g


def lines_of(s, z, w):
    out = [""]
    for word in s.split():
        if out[-1] and wid(out[-1] + " " + word, z) > w: out.append("")
        out[-1] = (out[-1] + " " + word).strip()
    return out


def all_projects(phone):
    W, pad, gap = (420, 14, 12) if phone else (1000, 24, 16)
    cols = 1 if phone else 2; cw = (W - 2 * pad - gap * (cols - 1)) / cols; z, lh = (15.5, 21) if phone else (19, 24)
    y0 = 62 if phone else 84; ys = [y0] * cols; body = T(W / 2, 40 if phone else 52, L("Все проекты ASRP", "All ASRP projects"), 23 if phone else 32, "#fff", 700, "middle")
    for r in DATA["regions"]:
        ps = [p for p in DATA["projects"] if p["region"] == r["id"]]; ic, col = AREA[r["id"]]
        c = 0 if phone or r['id'] in ('research', 'devices', 'goods', 'media') else 1
        x, y = pad + c * (cw + gap), ys[c]; half = (cw - 44) / 2; g, yy = "", y + 78
        for a in range(0, len(ps), 2):
            rows = [lines_of(up(p[LANG[0]]), z * (1.06 if p["stage"] == "on" else 1), half - 40) for p in ps[a:a + 2]]
            for k, (p, t) in enumerate(zip(ps[a:a + 2], rows)):
                px = x + 22 + k * half; g += mark(px + 8, yy - z * .33, p["stage"])
                for n, s in enumerate(t): g += T(px + 26, yy + n * lh, s, z, "#fff", 600 if p["stage"] == "on" else 400)
            yy += lh * max(map(len, rows)) + 11
        h = yy - y - 12
        body += f"<rect x='{x}' y='{y}' width='{cw}' height='{h}' rx='14' fill='#0b1130' fill-opacity='.72' stroke='{col}' stroke-opacity='.75' stroke-width='1.8'/>" + li(ic, x + 34, y + 32, 30, col, 2.6) + T(x + 60, y + 39, up(r[LANG[0]]), 18 if phone else 21, col, 700) + g
        ys[c] = y + h + gap
    y = max(ys) + (22 if phone else 26)
    return W, int(y + (46 if phone else 26)), body + legend(pad + (8 if phone else 90), y, W - 2 * pad - (0 if phone else 100), 15 if phone else 18, 2 if phone else 4), L("Все проекты ASRP по восьми областям, у каждого — стадия", "All ASRP projects in eight areas, each with its stage")


def pairs():
    R = {p["id"]: p["region"] for p in DATA["projects"]}; c = collections.defaultdict(lambda: [0, 0]); n = collections.Counter()
    for l in DATA["links"]:
        a, b = R[l["from"]], R[l["to"]]; k = tuple(sorted((a, b))); c[k][0] += 1; c[k][1] += l["stage"] == "on"
        for q in {a, b}: n[q] += 1
    return c, n


def ring(phone):
    W, H, cx, cy, rx, ry, R = (420, 606, 210, 268, 150, 188, 42) if phone else (1000, 812, 500, 392, 345, 262, 58)
    order = ["school", "goods", "art", "rights", "base", "media", "devices"]; c, n = pairs(); P = {"research": (cx, cy)}
    for i, q in enumerate(order):
        t = -math.pi / 2 + 2 * math.pi * i / 7; P[q] = (cx + rx * math.cos(t), cy + ry * math.sin(t))
    lo = hi = ""; k = .62 if phone else 1
    for (a, b), (al, on) in sorted(c.items(), key=lambda x: x[1][0]):
        if a == b: continue
        (x1, y1), (x2, y2) = P[a], P[b]; dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        bend = 0 if "research" in (a, b) else (30 if phone else 52); s = 1 if (mx - cx) * -dy + (my - cy) * dx > 0 else -1; qx, qy = mx - dy / d * bend * s, my + dx / d * bend * s
        path = f"M{x1:.0f} {y1:.0f}Q{qx:.0f} {qy:.0f} {x2:.0f} {y2:.0f}"; w = (2 + al * 1.15) * k
        lo += f"<path d='{path}' fill='none' stroke='{'#34d399' if on else '#8b9cc7'}' stroke-width='{w:.1f}' opacity='{.8 if on else .55}' stroke-linecap='round' stroke-dasharray='{'' if on else f'0.1 {w*1.9:.1f}'}'/>"
        t = .5; ux, uy = (1-t)**2 * x1 + 2*t*(1-t) * qx + t*t * x2, (1-t)**2 * y1 + 2*t*(1-t) * qy + t*t * y2
        if al >= 3: hi += f"<circle cx='{ux:.0f}' cy='{uy:.0f}' r='{11 if phone else 16}' fill='#0b1130' stroke='{'#34d399' if on else '#8b9cc7'}' stroke-width='1.6'/>" + T(f"{ux:.0f}", f"{uy + (5 if phone else 6):.0f}", al, 14 if phone else 18, "#fff", 700, "middle")
    nodes = ""
    for q, (x, y) in P.items():
        ic, col = AREA[q]; r = R * (1.16 if q == "research" else 1); short = {"devices": ("Приборы и природа", "Devices and nature"), "rights": ("Экономика сознания", "Economy of mind"), "art": ("Искусство", "Art"), "goods": ("Товары", "Goods"), "base": ("Общая основа", "Shared base"), "media": ("Журнал и СМИ", "Journal and media")}.get(q); nm = L(*short) if short else NAME[q][LANG[0]]
        z = 14.5 if phone else 20; ls = lines_of(nm, z, 104 if phone else 170)
        nodes += f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='#141b4a' stroke='{col}' stroke-width='3'/>" + li(ic, round(x), round(y - (8 if phone else 10)), r * .72, "#fff", 2.4) + T(f"{x:.0f}", f"{y + r*.68:.0f}", n[q], 14 if phone else 18, col, 700, "middle")
        wl = max(wid(s, z) for s in ls) * 1.08 + 14; nodes += f"<rect x='{x-wl/2:.0f}' y='{y+r+4:.0f}' width='{wl:.0f}' height='{len(ls)*z*1.2+6:.0f}' rx='7' fill='#0d1638' fill-opacity='.88'/>"
        for i, s in enumerate(ls): nodes += T(f"{x:.0f}", f"{y + r + 4 + z + i*z*1.2:.0f}", s, z, "#fff", 700, "middle")
    title = T(W / 2, 32 if phone else 46, L("Кто с кем связан: 92 связи", "Who is linked with whom: 92 links"), 21 if phone else 30, "#fff", 700, "middle"); y = H - (50 if phone else 26); z = 14 if phone else 18
    A1 = f"<path d='M{16 if phone else 90} {y-5}h{34}' stroke='#34d399' stroke-width='5' stroke-linecap='round'/>" + T((16 if phone else 90) + 44, y, L("есть действующая связь", "some links work today"), z, "#c7d5ee")
    x2, y2 = (16, y + 24) if phone else (430, y); A2 = f"<path d='M{x2} {y2-5}h34' stroke='#8b9cc7' stroke-width='5' stroke-linecap='round' stroke-dasharray='0.1 9'/>" + T(x2 + 44, y2, L("строится или в планах", "being built or planned"), z, "#c7d5ee")
    A3 = T(236 if phone else 730, y2, L("число — сколько связей", "number of links"), z, "#c7d5ee")
    return W, H, title + lo + hi + nodes + A1 + A2 + A3, L("Круг из восьми областей ASRP: исследования в центре, линии показывают связи между областями", "A ring of the eight areas of ASRP: research in the centre, the lines show the links between the areas")


LAUNCH = [("gem", "12 января", "12 January", "Кристалл DAAT", "DAAT crystal"), ("brush", "2 марта", "2 March", "Принты ASRP.art", "ASRP.art prints"), ("wave", "13 апреля", "13 April", "Inspira-X", "Inspira-X"),
          ("star", "июнь", "June", "Карты Таро", "Tarot cards"), ("chip", "сентябрь", "September", "Набор электроники", "Electronics kit")]


def launches(phone):
    W, H = (420, 420) if phone else (1000, 250); g = T(W / 2, 36 if phone else 46, L("Запуски 2027 года (план)", "Launches in 2027 (planned)"), 21 if phone else 28, "#fff", 700, "middle"); cols = ("#38bdf8", "#f472b6", "#34d399", "#a78bfa", "#fbbf24")
    g += f"<path d='{'M48 82V384' if phone else 'M100 116H900'}' stroke='#8b9cc7' stroke-width='3' stroke-linecap='round' stroke-dasharray='1 8'/>"
    for i, (ic, d1, d2, n1, n2) in enumerate(LAUNCH):
        ic = ic if ic in A.G else "box"
        x, y = (48, 88 + i * 70) if phone else (100 + i * 200, 116)
        g += f"<circle cx='{x}' cy='{y}' r='{25 if phone else 34}' fill='#141b4a' stroke='{cols[i]}' stroke-width='2.6'/>" + li(ic, x, y, 30 if phone else 38, "#fff", 2.4)
        g += (T(90, y - 4, L(d1, d2), 18, "#fff", 700) + T(90, y + 18, L(n1, n2), 16, "#c7d5ee")) if phone else (T(x, 182, L(d1, d2), 21, "#fff", 700, "middle") + T(x, 209, L(n1, n2), 18, "#c7d5ee", 400, "middle"))
    return W, H, g, L("Запуски 2027 года по плану: ", "Planned launches in 2027: ") + ", ".join(f"{L(a, b)} — {L(c, d)}" for _, a, b, c, d in LAUNCH)


def draw(out):
    A.OUT = out
    for lang in ("ru", "en"):
        LANG[0] = lang
        for name, f in (("all-projects", all_projects), ("links-ring", ring), ("launches-2027", launches)):
            for phone in (False, True):
                w, h, body, title = f(phone); A.save(name + ("-mobile" if phone else "") + "." + lang, w, h, title, stars(w, h, 40, 7) + body, glow=(.5, .4))


def main():
    out = A.ROOT / "docs/assets/links"
    if "--check" not in sys.argv: draw(out); return print("project maps: written")
    with tempfile.TemporaryDirectory() as t:
        draw(pathlib.Path(t)); bad = [p.name for p in sorted(pathlib.Path(t).glob("*.svg")) if not (out / p.name).exists() or (out / p.name).read_text() != p.read_text()]
    print("stale: " + ", ".join(bad) if bad else "project maps: current"); sys.exit(bool(bad))


main() if __name__ == "__main__" else None
