#!/usr/bin/env python3
"""Draws the ten picture doors of the main page: docs/assets/cards/<id>.<lang>.svg and .png. Usage: build_cards.py [--check]"""
import json, pathlib, random, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
IC = json.loads((R / "docs/data/project_icons.json").read_text(encoding="utf-8"))["icons"]
NAV = json.loads((R / "tools/theme/asrp-nav.json").read_text(encoding="utf-8"))     # one canvas for every door; the colour of a door stays in its icons
F = "font-family='Helvetica Neue, Helvetica, Arial, sans-serif'"
W, H = 800, 400
C = [
 ("research", "#34d399", ["science", "uap", "eco"], "Research and patents", "Исследования и патенты", ["Dreams, the field, UAP, nature;", "seven patent applications"], ["Сны, поле, UAP, природа;", "семь патентных заявок"]),
 ("school", "#fbbf24", ["education"], "The school", "Школа", ["Courses: dreams, Tarot,", "breathing, engineering"], ["Курсы: сны, Таро,", "дыхание, инженерия"]),
 ("gms", "#818cf8", ["gms", "gfs"], "Consciousness economy", "Экономика сознания", ["GMS, GFS, the exchange,", "Kapusta, drift"], ["GMS, GFS, биржа,", "«Капуста», drift"]),
 ("art", "#f472b6", ["daat", "inspira", "art"], "Art, devices, objects", "Искусство, приборы, вещи", ["ASRP.art, Inspira-X, DAAT,", "dance, fashion, food"], ["ASRP.art, Inspira-X, DAAT,", "dance, fashion, питание"]),
 ("media", "#38bdf8", ["media"], "Media", "Медиа", ["ASRP.media, interviews,", "channels and press"], ["ASRP.media, интервью,", "каналы и пресса"]),
 ("tech", "#22d3ee", ["asrp"], "Technology and AI", "Технологии и ИИ", ["One account and payment,", "AION, 915 AI agents"], ["Один аккаунт и оплата,", "AION, 915 ИИ-агентов"]),
 ("money", "#facc15", ["$", "@gold"], "How ASRP earns", "Как мы зарабатываем", ["What is sold, for how much,", "where the money goes"], ["Что продаём, за сколько", "и куда идут деньги"]),
 ("partners", "#fb923c", ["@handshake"], "For partners", "Партнёрам", ["Terms, funding, markets,", "case studies, valuation"], ["Условия, финансирование,", "рынки, кейсы, оценка"]),
 ("company", "#a5b4ce", ["researches"], "About ASRP", "Об ASRP", ["Five minutes, all projects,", "team, plan of work"], ["Пять минут, все проекты,", "команда, план работ"]),
 ("hubs", "#2dd4bf", ["@net"], "Memory and hubs", "Память и хабы", ["Open repositories and graph,", "for people and for AI"], ["Открытые репозитории и граф,", "для людей и для ИИ"]),
]

def glyph(n, x, y, h, col):
    if n == "$":
        r = h / 2
        return ("<g fill='none' stroke='%s' stroke-width='5' stroke-linecap='round'><circle cx='%g' cy='%g' r='%g'/><path d='M%g %gc-6-11-36-13-38 5s38 14 38 33-34 18-40 5M%g %gv78'/></g>" % (col, x, y, r, x + 19, y - 20, x, y - 39)), h
    if n == "@gold":        # three ingots and a glint
        k = h / 118
        return ("<g transform='translate(%g %g) scale(%.4f)' fill='none' stroke='%s' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'>"
                "<path d='M-72 57L-62 17H-14L-4 57ZM4 57L14 17H62L72 57ZM-34 17L-24 -23H24L34 17Z'/><path d='M-64 26H-12M12 26H64M-26 -14H26' stroke-opacity='.6'/>"
                "<path d='M50 -57v20M40 -47h20'/></g>" % (x, y, k, col)), 150 * k
    if n == "@net":
        P = [(0, 0), (-52, -34), (50, -42), (-44, 42), (54, 34), (4, -58)]
        return "<g transform='translate(%g %g)' stroke='%s' stroke-width='4' fill='#0b1220'>%s%s</g>" % (x, y, col, "".join("<path d='M0 0L%g %g'/>" % q for q in P[1:]), "".join("<circle cx='%g' cy='%g' r='%g'/>" % (q[0], q[1], 15 if q == (0, 0) else 10) for q in P)), 128
    if n == "@handshake":   # two rings that share a part
        return "<g fill='none' stroke='%s' stroke-width='5'><circle cx='%g' cy='%g' r='46'/><circle cx='%g' cy='%g' r='46'/><path d='M%g %gv44' stroke-linecap='round'/></g>" % (col, x - 28, y, x + 28, y, x, y - 22), 148
    x0, y0, x1, y1 = IC[n]["box"]; s = h / (y1 - y0); w = (x1 - x0) * s
    t = re.sub(r'stroke-width="([\d.]+)"', lambda m: 'stroke-width="%.3g"' % max(float(m.group(1)), 2 / s), IC[n]["svg"]).replace("{C}", col).replace("{BG}", "#0b1220")
    return "<g fill='none' transform='translate(%.1f %.1f) scale(%.4f)'>%s</g>" % (x - (x0 + x1) / 2 * s, y - (y0 + y1) / 2 * s, s, t), w

def card(c, lang):
    i, col, icons, en, ru, sen, sru = c; k = lang == "ru"; rnd = random.Random(i); hs = 118; col = NAV["icon_on_canvas"].get(col, col)
    ws = [glyph(n, 0, 0, hs, col)[1] for n in icons]; gap = 46; tot = sum(ws) + gap * (len(ws) - 1)
    f = min(1, 700 / tot); hs *= f; x = 48; g = ""
    for n, w in zip(icons, ws):
        g += glyph(n, x + w * f / 2, 118, hs, col)[0]; x += w * f + gap * f
    stars = "".join("<circle cx='%d' cy='%d' r='%.1f' fill='#fff' opacity='%.2f'/>" % (rnd.randint(20, 780), rnd.randint(14, 380), rnd.uniform(.8, 2), rnd.uniform(.15, .5)) for _ in range(34))
    title, sub = (ru, sru) if k else (en, sen)
    return ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img'><title>%s</title><desc>%s</desc><defs><linearGradient id='b' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='%s'/><stop offset='.55' stop-color='%s'/><stop offset='1' stop-color='%s'/></linearGradient><radialGradient id='g' cx='.22' cy='.25' r='.6'><stop offset='0' stop-color='%s' stop-opacity='%s'/><stop offset='1' stop-color='%s' stop-opacity='0'/></radialGradient></defs>"
      "<rect x='2' y='2' width='796' height='396' rx='28' fill='url(#b)'/>%s<rect x='2' y='2' width='796' height='396' rx='28' fill='url(#g)' stroke='%s' stroke-opacity='%s' stroke-width='3'/>%s"
      "<text x='48' y='262' %s font-size='54' font-weight='700' fill='#fff'>%s</text><text x='48' y='314' %s font-size='34' fill='%s'>%s</text><text x='48' y='356' %s font-size='34' fill='%s'>%s</text>"
      "<path d='M706 330h40m-15-15l15 15-15 15' fill='none' stroke='%s' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/></svg>\n") % (W, H, W, H, title, " ".join(sub), *NAV["canvas"], NAV["glow"], NAV["glow_opacity"], NAV["glow"], stars, NAV["frame"], NAV["frame_opacity"], g, F, title, F, NAV["text2"], sub[0], F, NAV["text2"], sub[1], NAV["arrow"])

bad = []
for c in C:
    for lang in ("en", "ru"):
        p = R / ("docs/assets/cards/%s.%s.svg" % (c[0], lang)); s = card(c, lang)
        if not p.exists() or p.read_text(encoding="utf-8") != s:
            bad.append(p.name)
            if "--check" not in sys.argv:
                p.write_text(s, encoding="utf-8"); subprocess.run(["rsvg-convert", str(p), "-o", str(p.with_suffix(".png"))], check=True)
print("cards: %d %s" % (len(bad), "stale" if "--check" in sys.argv else "written")); sys.exit(1 if bad and "--check" in sys.argv else 0)
