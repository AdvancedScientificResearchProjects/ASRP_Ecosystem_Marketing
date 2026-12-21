#!/usr/bin/env python3
"""Static financial-flow figure of the money engine: one row per financial line, grouped by evidence status.

    python3 tools/financial_flow_svg.py

Reads docs/valuation/data/money_engine_v2.json and money_engine_financial_edges.json (written by
tools/money_engine_v2.py) and writes docs/assets/infographics/money-engine-financial[-mobile].{en,ru}.svg + .png.
Desktop is 1200 units wide (README / GitHub column: text >= 11 px), phone 480 (>= 12 px at 390). Amounts are never
added across statuses; the four tiles only sum lines of one status each. The interactive app is not touched.
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import (Canvas, ROOT, wrap, text, text_width, INK, MUTED, TEAL, VIOLET, GREEN, PLANNED, PANEL,  # noqa: E402
                    LINE, RADIUS, FS_SMALL)

DATA = os.path.join(ROOT, "docs", "valuation", "data")
OUT = "docs/assets/infographics/"

RU_LINES = {'DAAT Crystal stated sales': 'Заявленные продажи кристалла DAAT',
            'Chocolate stated sales': 'Заявленные продажи шоколада', 'Course fees': 'Оплата курсов',
            'Neurointerface dealer commission': 'Дилерская комиссия нейроинтерфейсов',
            'Sleep partner affiliate commission': 'Партнёрская комиссия товаров сна',
            'Media CPM/CPC/video/sponsorship': 'Медиа: CPM/CPC/видео/спонсорство',
            'ASRP.science APC/subscription': 'ASRP.science: APC/подписка',
            'Funding participation expected value': 'Ожидаемая стоимость участия в финансировании',
            'UAP/defence programme target': 'Цель программы UAP/обороны',
            'ASRP.shop year-one scenarios': 'Сценарии ASRP.shop на первый год'}
RU_BASIS = {'10 × $3,500': '10 × $3 500', '60 × €50; conversion used in existing valuation': '60 × €50; курс из текущей оценки',
            'price and paid enrolment count not located': 'цена и число оплативших не найдены',
            'percentage and executed agreement unknown': 'процент и подписанный договор неизвестны',
            'affiliate terms not located': 'партнёрские условия не найдены',
            'model requires traffic, rate cards and platform eligibility': 'модели нужны трафик, тарифы и допуск платформ',
            'official price list and payment records not located': 'официальный прайс-лист и платежи не найдены',
            'probability-weighted model; 12 submissions, 0 awards calibration':
                'вероятностная модель; калибровка: 12 заявок, 0 наград',
            'target envelope per programme': 'целевой диапазон на программу',
            'existing store model scenarios; not realized sales': 'сценарии модели магазина; не реальные продажи'}

# status -> (glyph + word EN, RU, colour); colour never alone: glyph + word + group heading
STATUS = {
    'OWNER_STATED_NOT_VERIFIED': ("◌ owner-stated, not verified", "◌ заявлено владельцем, не проверено", PLANNED),
    'MODELLED_POTENTIAL': ("◇ modelled potential, not cash", "◇ модельный потенциал, не деньги", VIOLET),
    'TARGET': ("○ target, not awarded", "○ цель, не присуждено", TEAL),
    'UNKNOWN': ("? unknown, no rate invented", "? неизвестно, ставка не выдумывается", PLANNED),
}
ORDER = ['OWNER_STATED_NOT_VERIFIED', 'MODELLED_POTENTIAL', 'TARGET', 'UNKNOWN']
T = {
    "en": {"title": "ASRP money engine: financial lines by evidence status",
           "sub": "One row per line. Amounts are not added across statuses. Received cash so far: $0.",
           "tiles": [("RECEIVED CASH", "verified only", GREEN), ("OWNER-STATED", "not verified", PLANNED),
                     ("MODELLED BASE", "potential, not cash", VIOLET), ("TARGET", "not awarded", TEAL)],
           "unknown": "unknown", "received": "received: no",
           "foot": "Owner-stated ≠ verified · modelled ≠ received · target ≠ awarded · unknown = no rate invented. "
                   "Data: docs/valuation/data/money_engine_financial_edges.json"},
    "ru": {"title": "Денежный двигатель ASRP: финансовые линии по статусу доказательств",
           "sub": "Одна строка — одна линия. Суммы разных статусов не складываются. Получено денег: $0.",
           "tiles": [("ПОЛУЧЕНО", "только проверенные", GREEN), ("ЗАЯВЛЕНО ВЛАДЕЛЬЦЕМ", "не проверено", PLANNED),
                     ("МОДЕЛЬ", "потенциал, не деньги", VIOLET), ("ЦЕЛЬ", "не присуждено", TEAL)],
           "unknown": "неизвестно", "received": "получено: нет",
           "foot": "Заявлено ≠ проверено · модель ≠ получено · цель ≠ присуждено · неизвестно = ставка не выдумывается. "
                   "Данные: docs/valuation/data/money_engine_financial_edges.json"},
}


def load():
    graph = json.load(open(os.path.join(DATA, "money_engine_v2.json"), encoding="utf-8"))
    fin = json.load(open(os.path.join(DATA, "money_engine_financial_edges.json"), encoding="utf-8"))["edges"]
    return {n["id"]: n for n in graph["nodes"]}, fin


def money(v):
    return "${:,.0f}".format(v)


def amount(f, lang):
    if f.get("gross_amount_low") is not None and f.get("gross_amount_high") is not None:
        lo, hi = f["gross_amount_low"], f["gross_amount_high"]
        if hi >= 1e6:
            return ("$%g–%gM" if lang == "en" else "$%g–%g млн") % (lo / 1e6, hi / 1e6)
        mid = (" · base " if lang == "en" else " · база ") + money(f["gross_amount_base"]) if f.get("gross_amount_base") else ""
        return "%s–%s%s" % (money(lo), money(hi), mid)
    if f.get("gross_amount") is not None:
        return money(f["gross_amount"])
    return T[lang]["unknown"]


def tiles_values(fin, lang="en"):
    received = sum(f.get("gross_amount") or 0 for f in fin if f.get("received"))
    owner = sum(f.get("gross_amount") or 0 for f in fin if f["status"] == "OWNER_STATED_NOT_VERIFIED")
    model = sum((f.get("gross_amount_base") if f.get("gross_amount_base") is not None else f.get("gross_amount")) or 0
                for f in fin if f["status"] == "MODELLED_POTENTIAL")
    tl = sum(f.get("gross_amount_low") or 0 for f in fin if f["status"] == "TARGET")
    th = sum(f.get("gross_amount_high") or 0 for f in fin if f["status"] == "TARGET")
    return [money(received), money(owner), money(model),
            ("$%g–%gM" if lang == "en" else "$%g–%g млн") % (tl / 1e6, th / 1e6)]


def rows_for(fin, nodes, lang):
    out = []
    for st in ORDER:
        for f in fin:
            if f["status"] != st:
                continue
            src, dst = nodes.get(f["from"], {}), nodes.get(f["to"], {})
            key = "label_en" if lang == "en" else "label_ru"
            dlab = dst.get(key, f["to"])
            if st == "OWNER_STATED_NOT_VERIFIED" and f["to"] == "product_rev":  # reported, not booked revenue
                dlab += " (owner-reported)" if lang == "en" else " (со слов владельца)"
            out.append(dict(
                line=f["line"] if lang == "en" else RU_LINES.get(f["line"], f["line"]),
                route="%s → %s" % (src.get(key, f["from"]), dlab),
                amount=amount(f, lang), status=st,
                basis=f.get("basis", "") if lang == "en" else RU_BASIS.get(f.get("basis", ""), f.get("basis", ""))))
    return out


def draw(cv, lang, fin, nodes, W, phone):
    c = T[lang]
    pad = 16 if phone else 24
    y = 40
    for ln in wrap(c["title"], 22 if phone else 26, W - 2 * pad, True):
        cv.add(text(pad, y, ln, 22 if phone else 26, INK, "start", 700))
        y += 30
    for ln in wrap(c["sub"], FS_SMALL if phone else 17, W - 2 * pad):
        cv.add(text(pad, y, ln, FS_SMALL if phone else 17, MUTED))
        y += 22
    y += 12
    # tiles: one status each, never summed across
    vals = tiles_values(fin, lang)
    cols = 2 if phone else 4
    tw = (W - 2 * pad - (cols - 1) * 12) / cols
    # a long tile heading (RU "ЗАЯВЛЕНО ВЛАДЕЛЬЦЕМ" on the phone) wraps; every tile in the grid gets the same height
    labs = [wrap(lab, FS_SMALL, tw - 28 - 2 * len(lab), True) for lab, _, _ in c["tiles"]]
    extra = 20 * (max(len(ls) for ls in labs) - 1)
    th = 92 + extra
    for i, ((lab, note, col), val) in enumerate(zip(c["tiles"], vals)):
        tx = pad + (i % cols) * (tw + 12)
        ty = y + (i // cols) * (th + 12)
        cv.add("<rect x='%.1f' y='%.1f' width='%.1f' height='%d' rx='%d' fill='%s' stroke='%s'/>"
               % (tx, ty, tw, th, RADIUS, PANEL, LINE))
        cv.add("<rect x='%.1f' y='%.1f' width='%.1f' height='4' rx='2' fill='%s'/>" % (tx + 12, ty + 8, tw - 24, col))
        for k, ln in enumerate(labs[i]):
            cv.add(text("%.1f" % (tx + 14), "%.1f" % (ty + 34 + 20 * k), ln, FS_SMALL, MUTED, "start", 700, 1, tw - 28))
        cv.add(text("%.1f" % (tx + 14), "%.1f" % (ty + 60 + extra), val, 20, col, "start", 800, 0, tw - 28))
        cv.add(text("%.1f" % (tx + 14), "%.1f" % (ty + 82 + extra), note, FS_SMALL, MUTED, "start", 400, 0, tw - 28))
    y += ((len(vals) + cols - 1) // cols) * (th + 12) + 16
    # rows grouped by status
    rows = rows_for(fin, nodes, lang)
    cur = None
    for r in rows:
        word, word_ru, col = STATUS[r["status"]]
        if r["status"] != cur:
            cur = r["status"]
            y += 10
            cv.add(text(pad, y + 4, (word if lang == "en" else word_ru).upper(), FS_SMALL, col, "start", 800, 1,
                        W - 2 * pad))
            y += 16
        if phone:
            inner = W - 2 * pad - 28
            lines = [(ln, 16, INK, 700) for ln in wrap(r["line"], 16, inner, True)]
            lines += [(ln, FS_SMALL, MUTED, 400) for ln in wrap(r["route"], FS_SMALL, inner)]
            lines += [(ln, 17, col, 800) for ln in wrap(r["amount"], 17, inner, True)]
            lines += [(ln, FS_SMALL, MUTED, 400) for ln in wrap(r["basis"], FS_SMALL, inner)]
            h = 16 + sum(s + 7 for _, s, _, _ in lines) + 6
            cv.add("<rect x='%d' y='%.1f' width='%d' height='%.1f' rx='%d' fill='%s' stroke='%s'/>"
                   % (pad, y, W - 2 * pad, h, RADIUS, PANEL, LINE))
            cv.add("<rect x='%d' y='%.1f' width='5' height='%.1f' rx='2' fill='%s'/>" % (pad, y, h, col))
            yy = y + 10
            for ln, s, cl, wt in lines:
                yy += s + 7
                cv.add(text(pad + 16, "%.1f" % (yy - 5), ln, s, cl, "start", wt))
            y += h + 8
        else:
            c1, c2, c3 = pad + 18, pad + 470, pad + 700
            w1, w2, w3 = 440, 216, W - pad - c3 - 14
            l1 = wrap(r["line"], 16, w1, True)
            l1r = wrap(r["route"], FS_SMALL, w1)
            l2 = wrap(r["amount"], 18, w2, True)
            l3 = wrap(r["basis"], FS_SMALL, w3)
            h = 14 + max(23 * len(l1) + 21 * len(l1r), 25 * len(l2), 21 * len(l3) + 21) + 10
            cv.add("<rect x='%d' y='%.1f' width='%d' height='%.1f' rx='%d' fill='%s' stroke='%s'/>"
                   % (pad, y, W - 2 * pad, h, RADIUS, PANEL, LINE))
            cv.add("<rect x='%d' y='%.1f' width='5' height='%.1f' rx='2' fill='%s'/>" % (pad, y, h, col))
            yy = y + 14
            for ln in l1:
                yy += 23
                cv.add(text(c1, "%.1f" % (yy - 5), ln, 16, INK, "start", 700))
            for ln in l1r:
                yy += 21
                cv.add(text(c1, "%.1f" % (yy - 5), ln, FS_SMALL, MUTED))
            yy = y + 14
            for ln in l2:
                yy += 25
                cv.add(text(c2, "%.1f" % (yy - 5), ln, 18, col, "start", 800))
            yy = y + 14
            for ln in l3:
                yy += 21
                cv.add(text(c3, "%.1f" % (yy - 5), ln, FS_SMALL, INK))
            cv.add(text(c3, "%.1f" % (yy + 16), c["received"], FS_SMALL, MUTED))
            y += h + 8
    y += 14
    for ln in wrap(c["foot"], FS_SMALL, W - 2 * pad):
        cv.add(text(pad, y, ln, FS_SMALL, MUTED))
        y += 20
    return y


def desc(lang, fin, nodes):
    c = T[lang]
    vals = tiles_values(fin, lang)
    parts = ["%s %s (%s)" % (lab, v, note) for (lab, note, _), v in zip(c["tiles"], vals)]
    rows = rows_for(fin, nodes, lang)
    items = ["%s: %s, %s; %s" % (r["line"], r["amount"], STATUS[r["status"]][0 if lang == "en" else 1][2:], r["basis"])
             for r in rows]
    return "%s. %s %s. %s." % (c["title"], c["sub"], "; ".join(parts), " | ".join(items))


def build():
    nodes, fin = load()
    out = []
    for lang in ("en", "ru"):
        for phone in (False, True):
            W = 480 if phone else 1200
            d = desc(lang, fin, nodes)
            probe = Canvas(W, 4000, T[lang]["title"], d)
            H = int(draw(probe, lang, fin, nodes, W, phone) + 10)
            cv = Canvas(W, H, T[lang]["title"], d)
            draw(cv, lang, fin, nodes, W, phone)
            rel = OUT + "money-engine-financial%s.%s.svg" % ("-mobile" if phone else "", lang)
            cv.save(rel)
            png = os.path.join(ROOT, rel[:-4] + ".png")
            subprocess.run(["rsvg-convert", "-w", "960" if phone else "1200", os.path.join(ROOT, rel), "-o", png],
                           check=True)
            out += [rel, png]
    return out


if __name__ == "__main__":
    build()
