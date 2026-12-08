#!/usr/bin/env python3
"""Market-analysis figures (EN + RU, SVG + PNG twins) generated from the market registers.

    python3 tools/gen_market_figures.py

Rules (docs/market/MARKET_METHODOLOGY.md, tools/svgkit.py):
  * every drawn number is read from docs/market/data/*.csv at run time, by register id; this file holds
    layout constants, wording and translations only (SPREAD_RULE is the brief's rule of thumb, not data);
  * a missing id aborts the run; numbers of different basis never share an axis;
  * EN and RU come from one code path (`tt`); Russian uses a decimal comma and "млрд / млн / тыс.";
  * each figure has a title, a one-line subtitle, a source caption, a status in words, <title>/<desc>;
  * figures_manifest.json lists, per figure, the register ids drawn and the caption texts.
Output: docs/assets/market/NAME.{en,ru}.{svg,png}; PNG via rsvg-convert (missing tool: message + exit 1).
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import market_data as md  # noqa: E402
from svgkit import (  # noqa: E402
    ROOT, INK, MUTED, LINE, PANEL, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE,
    FS_KICKER, FS_BODY, FS_SMALL, FS_MIN, Canvas, text, wrap, fit, text_width,
)

W = 1200
OUT = "docs/assets/market"
RSVG = "/opt/homebrew/bin/rsvg-convert"
SPREAD_RULE = 2.0          # brief's rule of thumb: "a spread above about 2x means the definitions differ"
NB = " "
LANGS = ("en", "ru")

# ---------------------------------------------------------------------------------------------------
# registers
FIG = md.figures()
DER = {r["id"]: r for r in md.load("MARKET_DERIVED.csv")}
CLM = {r["id"]: r for r in md.load("MARKET_REPO_CLAIMS.csv")}
ASM = {r["id"]: r for r in md.load("MARKET_SCENARIO_ASSUMPTIONS.csv")}
REG = md.load("MARKET_REGISTRY.csv")
REG_BY = {r["market_id"]: r for r in REG}
PLY = {r["id"]: r for r in md.load("MARKET_PLAYERS.csv")}
GAP = {r["id"]: r for r in md.load("MARKET_GAPS.csv")}
VIEW = {r["id"]: r for r in md.load("MARKET_VIEWS.csv")}
TABLES = {"R": FIG, "D": DER, "S": DER, "C": CLM, "A": ASM}
FIG_ID = re.compile(r"R\d+-\d{3}$")
RID = r"R\d+-\d{3}"                      # a figure-row id inside a formula text


def table_of(i):
    """Register table of an id: figure rows R1-001, players R1-P01, gaps R1-G01, derived D/S, claims C, assumptions A."""
    if re.match(r"R\d+-P\d+$", i):
        return PLY
    if re.match(r"R\d+-G\d+$", i):
        return GAP
    if re.match(r"R\d+-V\d+$", i):
        return VIEW
    return TABLES.get(i[:1])


class Ctx:
    """Per-figure access to the registers; remembers every id that is read (-> manifest)."""

    def __init__(self):
        self.ids = []

    def g(self, i):
        tab = table_of(i)
        if tab is None or i not in tab:
            raise SystemExit("MISSING REGISTER ID %s - the figure cannot be drawn" % i)
        if i not in self.ids:
            self.ids.append(i)
        return tab[i]

    def v(self, i, key="value"):
        s = self.g(i)[key]
        if s == "":
            raise SystemExit("EMPTY %s in register row %s" % (key, i))
        return s


def tt(lang):
    return lambda en, ru: en if lang == "en" else ru


# ---------------------------------------------------------------------------------------------------
# number and name formatting
def places(s):
    s = str(s).replace(",", "")
    return len(s.split(".")[1]) if "." in s else 0


def fnum(x, lang, p=None):
    """Format a register value keeping the register's own precision; RU decimal comma."""
    if isinstance(x, str):
        if p is None:
            p = places(x)
        x = float(x.replace(",", ""))
    p = 0 if p is None else p
    s = "{:,.{}f}".format(x, p)
    return s if lang == "en" else s.replace(",", NB).replace(".", ",")


CUR_SIGN = {"USD": "$", "EUR": "€", "GBP": "£", "RUB": "₽"}      # other currencies are written as their code, never converted
SCALE_EN = {"thousand": "K", "million": "M", "billion": "B", "trillion": "T"}
SCALE_RU = {"thousand": "тыс.", "million": "млн", "billion": "млрд", "trillion": "трлн"}
UNIT_RX = re.compile(r"^([A-Z]{3}) (thousand|million|billion|trillion)$")


def money(s, unit, lang, approx=False):
    """A currency amount with its scale: $59.6 B | 59,6 млрд $; other currencies by code: DKK 2,675 M | 2 675 млн DKK."""
    pre = "~" if approx else ""
    n = fnum(s, lang)
    m = UNIT_RX.match(unit.split(" (")[0])
    if not m:
        raise SystemExit("money(): unit %r is not a currency amount" % unit)
    code, scale = m.groups()
    sign = CUR_SIGN.get(code)
    if lang == "en":
        return "%s%s%s %s" % (pre, sign if sign else code + NB, n, SCALE_EN[scale])
    return "%s%s%s%s%s%s" % (pre, n, NB, SCALE_RU[scale], NB, sign or code)


def money_range(lo, hi, unit, lang):
    """A register range with one currency sign and one scale: $400–600 B | 400–600 млрд $."""
    a, b = money(lo, unit, lang), money(hi, unit, lang)
    n_lo, n_hi = fnum(lo, lang), fnum(hi, lang)
    if not (n_lo in a and n_hi in b):
        raise SystemExit("cannot format range %s-%s %s" % (lo, hi, unit))
    return b.replace(n_hi, "%s–%s" % (n_lo, n_hi), 1)


def plain_money(v, cur, lang):
    n = fnum(v, lang, 0)
    return "%s%s" % (cur, n) if lang == "en" else "%s%s%s" % (n, NB, cur)


def kfmt(v, cur, lang):
    """Compact 3-significant-digit money: $20 K, $1.1 M | 20 тыс. $, 1,1 млн $."""
    if v >= 1e6:
        n, en_u, ru_u = v / 1e6, "M", "млн"
    elif v >= 1e3:
        n, en_u, ru_u = v / 1e3, "K", "тыс."
    else:
        n, en_u, ru_u = v, "", ""
    p = 0 if n >= 100 or n == int(n) else 1 if n >= 10 else 2
    s = fnum(n, lang, p)
    return "%s%s%s" % (cur, s, (" " + en_u) if en_u else "") if lang == "en" else \
        "%s%s\xa0%s" % (s, (NB + ru_u) if ru_u else "", cur)


def pct(s, lang, sign=False):
    n = fnum(s, lang)
    if sign and not n.startswith("-"):
        n = "+" + n
    return n + ("%" if lang == "en" else NB + "%")


def times(s, lang):
    return fnum(s, lang) + "×"


def nice_step(vmax, target=6):
    raw = vmax / target
    mag = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * mag:
            return m * mag
    return 10 * mag


def idspan(ids):
    """Compress R4-051, R4-052, R4-053 ... into 'R4-051…R4-097'."""
    def key(i):
        m = re.match(r"(R\d+-[PGV]|R\d+|[A-Z])-?(\d+)$", i)
        return (m.group(1), int(m.group(2)), len(m.group(2))) if m else (i, 0, 0)
    ks = sorted(set(ids), key=key)
    out, run = [], []

    def flush():
        if len(run) >= 3:
            out.append("%s…%s" % (run[0], run[-1]))
        else:
            out.extend(run)
    for i in ks:
        if run and key(run[-1])[0] == key(i)[0] and key(i)[1] == key(run[-1])[1] + 1:
            run.append(i)
        else:
            flush()
            run = [i]
    flush()
    return ", ".join(out)


# The repository keeps the status vocabulary in Latin capitals on Russian pages too
# (docs/market/MARKET_METHODOLOGY.ru.md), so the RU figures use the same words.
STATUS_WORD = ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE", "REPOSITORY CLAIM", "SCENARIO",
               "PUBLIC BUT OLD", "NOT DISCLOSED", "UNKNOWN")


def sword(status, lang):
    if status not in STATUS_WORD:
        raise SystemExit("unknown status %r" % status)
    return status


MONTHS = {"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
          "ru": ["янв.", "фев.", "мар.", "апр.", "май", "июн.", "июл.", "авг.", "сен.", "окт.", "ноя.", "дек."]}


def mon(period, lang):
    y, m = period.split("-")
    return "%s %s" % (MONTHS[lang][int(m) - 1], y)


RU_MONTH_FULL = {"January": "январь", "February": "февраль", "March": "март", "April": "апрель", "May": "май",
                 "June": "июнь", "July": "июль", "August": "август", "September": "сентябрь",
                 "October": "октябрь", "November": "ноябрь", "December": "декабрь"}
ROMAN = {"1": "I", "2": "II", "3": "III", "4": "IV"}


PERIOD_EXTRA = ((r"\b(\d{3})0s\b", r"\g<1>0-е"), (r"\bprogramme end\b", "конец программы"), (r"\btarget\b", "цель"), (r"\bearly\b", "начало"),
                (r"\benacted\b", "принят"), (r"\bdecision\b", "решение"), (r"\bfiling\b", "подача отчёта"), (r"\bvs a year earlier\b", "к году ранее"), (r"\b(\d+) months to\b", r"\1 мес. по"), (r"\bpage read\b", "страница прочитана"), (r"\bin force\b", "действует"), (r"\bapplies from\b", "применяется с"),
                (r"\bdated\b", "от"), (r"\bletter\b", "письмо"), (r"\bupdated\b", "обновлено"), (r"\breleased\b", "выпущено"),
                (r"\bannual report\b", "годовой отчёт"), (r"\bchallenge programme\b", "программа конкурса"), (r"\bwork programme\b", "рабочая программа"),
                (r"\bround\b", "раунд"), (r"\bfull-scale plant\b", "завод полного масштаба"), (r"\btheoretical facility\b", "теоретический завод"),
                (r"\bbaseline\b", "базовый сценарий"), (r"\bcurrent technology\b", "текущие технологии"), (r"\bprogramme\b", "программа"),
                (r"\bdraft guidance\b", "проект руководства"), (r"\bpage as of\b", "страница на"), (r"\bcurrent page\b", "текущая страница"), (r"\bcurrent guide\b", "текущее руководство"),
                (r"\bto date of report\b", "на дату отчёта"), (r"\bpublished\b", "опубликовано"), (r"\bnine months to\b", "9 мес. по"),
                (r"\b(\d+) months to\b", r"\1 мес. по"), (r"\bsix months ended\b", "6 мес. по"), (r"\bcurrent CFR\b", "действующий CFR"),
                (r"\b(\d{4}) cohort\b", r"когорта \1"), (r"\bCY(\d{4})\b", r"календарный \1 г."), (r"\bfiscal year ended\b", "ф. г. по"), (r"\byear ended\b", "год по"),
                (r"\byear to\b", "год по"), (r"\b12 months ended\b", "12 мес. по"),
                (r"\bas of publication\b", "на момент публикации"), (r"\bend of\b", "конец"),
                (r"\bcumulative\b", "нарастающим итогом"), (r"\bseason\b", "сезон"), (r"\bby\b", "к"),
                (r"\bforecast\b", "прогноз"), (r"\bcalendar\b", "календарный год"), (r"\bguidance\b", "прогноз компании"),
                (r"\blow\b", "нижняя граница"), (r"\bhigh\b", "верхняя граница"), (r"\bsnapshot\b", "срез"),
                (r"\bcurrent retail\b", "текущая розничная цена"), (r"\bcurrent price\b", "текущая цена"),
                (r"\bcurrent\b", "текущая"), (r"\bpage undated\b", "страница без даты"), (r"\blist price\b", "прайс-лист"),
                (r"\bpromo price\b", "акционная цена"), (r"\bannounced\b", "объявлено"), (r"\bvs\b", "к"),
                (r"\bcollected\b", "собраны"), (r"\bcohort\b", "когорта"), (r"\bfiscal\b", "финансовый год"), (r"\brequest\b", "запрос"), (r"\bretrieved\b", "получено"), (r"\bAPCs\b", "APC"), (r"\bas of\b", "на"),
                (r"\bcumulative dataset\b", "накопленный набор"), (r"\bFY\b", "ф. г."), (r"\bto\b", "по"), (r"\bfrom\b", "с"))


RU_PERIOD_EN = set()

# Russian month forms for dates inside register sentences ("16 Nov 2022" -> "16 ноября 2022 г.")
_MON_KEYS = {}
for _k, (_full, _ab) in enumerate(zip(RU_MONTH_FULL, MONTHS["en"])):
    _MON_KEYS[_full] = _MON_KEYS[_ab] = _k
_MON_RX = "(%s)" % "|".join(sorted(_MON_KEYS, key=len, reverse=True))
RU_MON_GEN = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"]
RU_MON_PREP = ["январе", "феврале", "марте", "апреле", "мае", "июне", "июле", "августе", "сентябре", "октябре", "ноябре", "декабре"]
RU_MON_NOM = list(RU_MONTH_FULL.values())
RU_CUR = {"$": "$", "USD": "$", "EUR": "€", "GBP": "£", "CHF": "CHF", "RMB": "RMB", "DKK": "DKK"}
RU_SCALE = {"M": "млн", "m": "млн", "B": "млрд", "bn": "млрд", "K": "тыс.", "million": "млн", "billion": "млрд",
            "млн": "млн", "млрд": "млрд"}


def ru_num(s):
    """'21.622' -> '21,622'; '9,898' -> '9 898' (an English number written the Russian way)."""
    return s.replace(",", NB).replace(".", ",")


def ru_norm(s):
    """English dates, fiscal years, quarters and amounts left inside a Russian register sentence, in Russian form.
    Only the notation changes; every number keeps its digits."""
    mk = lambda m, i: _MON_KEYS[m.group(i)]
    s = re.sub(r"\b(\d{1,2}) %s (\d{4})\b" % _MON_RX, lambda m: "%s%s%s %s%sг." % (m.group(1), NB, RU_MON_GEN[mk(m, 2)], m.group(3), NB), s)
    s = re.sub(r"\b([вВ]) %s (\d{4})( г\.)?" % _MON_RX, lambda m: "%s %s %s%sг." % (m.group(1), RU_MON_PREP[mk(m, 2)], m.group(3), NB), s)
    s = re.sub(r"\b([сС]) %s (\d{4})( г\.)?" % _MON_RX, lambda m: "%s %s %s%sг." % (m.group(1), RU_MON_GEN[mk(m, 2)], m.group(3), NB), s)
    s = re.sub(r"\b%s (\d{4})\b" % _MON_RX, lambda m: "%s %s" % (RU_MON_NOM[mk(m, 1)], m.group(2)), s)
    s = re.sub(r"\bFY(\d{4})[-/](\d{2,4})\b", lambda m: "%s/%s%sф.%sг." % (m.group(1), m.group(2)[-2:], NB, NB), s)
    s = re.sub(r"\bFY(\d{4})\b", lambda m: "%s%sф.%sг." % (m.group(1), NB, NB), s)
    s = re.sub(r"\bfiscal (\d{4})\b", lambda m: "%s%sф.%sг." % (m.group(1), NB, NB), s)
    s = re.sub(r"\bin Q([1-4]) (\d{4})\b", lambda m: "в %s%sкв.%s%s" % (ROMAN[m.group(1)], NB, NB, m.group(2)), s)
    s = re.sub(r"\bQ([1-4]) (\d{4})\b", lambda m: "%s%sкв.%s%s" % (ROMAN[m.group(1)], NB, NB, m.group(2)), s)
    s = re.sub(r"\b(\d{4}) ([1-4]) кв\.", lambda m: "%s%sкв.%s%s" % (ROMAN[m.group(2)], NB, NB, m.group(1)), s)
    s = re.sub(r"(?<![\d,.])([1-4]) кв\.", lambda m: "%s%sкв." % (ROMAN[m.group(1)], NB), s)
    # amounts: $11M, $28.4B, USD 8,451 m, EUR 27,283m, EUR 21.6B, $9,898 млн, CHF 6,551 млн, 1,949 млн евро
    num = r"(\d[\d,]*(?:\.\d+)?)"
    s = re.sub(r"(\$|\b(?:USD|EUR|GBP|CHF|RMB|DKK) ?)%s ?(M|B|K|m|bn|million|billion|млн|млрд)\b" % num,
               lambda m: "%s%s%s %s" % (ru_num(m.group(2)), NB, RU_SCALE[m.group(3)], RU_CUR[m.group(1).strip()]), s)
    s = re.sub(r"%s ?(млн|млрд)(?= евро| руб| \$| €)" % num, lambda m: "%s%s%s" % (ru_num(m.group(1)), NB, m.group(2)), s)
    s = re.sub(r"\$(\d[\d,]*(?:\.\d+)?)", lambda m: "%s%s$" % (ru_num(m.group(1)), NB), s)
    s = re.sub(r"(?<![\d.,])(-?\d+(?:\.\d+)?)%", lambda m: "%s%s%%" % (ru_num(m.group(1)), NB), s)
    s = re.sub(r"(?<![\d.,])(\d{1,3}(?:,\d{3})+)(?![\d.,])(?= [а-яё])", lambda m: m.group(1).replace(",", NB), s)
    return s.replace("г..", "г.")


def period(s, lang):
    """A register period string in the figure language: 2023Q4 - Feb 2024 | IV кв. 2023 - фев. 2024."""
    if lang == "en":
        return s
    orig = s
    s = re.sub(r"\bFY(\d{4})[-/](\d{2,4})\b", lambda m: "%s/%s%sф.%sг." % (m.group(1), m.group(2)[-2:], NB, NB), s)
    s = re.sub(r"\bFY(\d{4}) request\b", lambda m: "запрос на %s%sф.%sг." % (m.group(1), NB, NB), s)
    s = re.sub(r"\bFY(\d{4}) enacted\b", lambda m: "%s%sф.%sг., принят" % (m.group(1), NB, NB), s)
    s = re.sub(r"\bFY(\d{4}) guidance\b", lambda m: "прогноз компании на %s%sф.%sг." % (m.group(1), NB, NB), s)
    s = re.sub(r"^guidance\b", "руководство,", s)
    s = re.sub(r"^fiscal (\d{4})$", lambda m: "%s%sф.%sг." % (m.group(1), NB, NB), s)
    s = re.sub(r"\b(?:CY(\d{4})|(\d{4}) calendar|calendar (\d{4}))\b",
               lambda m: "календарный %s%sг." % (m.group(1) or m.group(2) or m.group(3), NB), s)
    s = re.sub(r"\b(\d{4}-\d{4}) season\b", r"сезон \1", s)
    s = re.sub(r"\bearly (\d{4}) decision, filing (\d{4})\b", r"решение начала \1 г., отчёт \2 г.", s)
    s = re.sub(r"\bQ([1-4]) (\d{4})\b", lambda m: "%s%sкв.%s%s" % (ROMAN[m.group(1)], NB, NB, m.group(2)), s)
    s = re.sub(r"\b(\d{4})Q([1-4])\b", lambda m: "%s%sкв.%s%s" % (ROMAN[m.group(2)], NB, NB, m.group(1)), s)
    s = re.sub(r"\bFY(\d{4})\b", lambda m: "%s%sф.%sг." % (m.group(1), NB, NB), s)
    for en, ru in RU_MONTH_FULL.items():
        s = re.sub(r"\b%s\b" % en, ru, s)
    for k, en in enumerate(MONTHS["en"]):
        s = re.sub(r"\b%s\b" % en, MONTHS["ru"][k], s)
    for a, b in PERIOD_EXTRA:
        s = re.sub(a, b, s)
    if re.search(r"[A-Za-z]", re.sub(r"\b(?:[IV]+|APC|FY|CAGR|CFR|eCFR|NPRM|RPP|AARO|Vol|API|H1)\b", "", s)):
        RU_PERIOD_EN.add(orig)          # free-form qualifier with no Russian wording yet: the register's English period is shown
        return orig
    return s


def lower_name(n):
    """A market name inside a sentence: lower-case first letter unless it is an acronym (БАД)."""
    w = n.split(" ")[0]
    return n if w.isupper() else n[:1].lower() + n[1:]


PUB_RU = ((r"\(citing ", "(со ссылкой на "), (r"\(search-engine summary\)", "(по сводке поисковой системы)"),
          (r"\(via search-result summary\)", "(по сводке результатов поиска)"),
          (r"\(search-result summary\)", "(сводка результатов поиска)"), (r"\(company blog\)", "(блог компании)"),
          (r"\(reporting SFA guidance\)", "(о руководстве SFA)"), (r"\(reprint\)", "(перепечатка)"),
          (r"\(Prospects Group data blog\)", "(блог Prospects Group)"),
          (r"\(institutional APC cost data\)", "(данные о затратах учреждений на APC)"))


def pub_ru(s):
    """Our own notes inside publisher names ("citing ...") in Russian; the names themselves stay as published."""
    for a, b in PUB_RU:
        s = re.sub(a, b, s)
    return s


def short_pub(p):
    if len(p) > 45 and " (" in p:
        return p.split(" (")[0]
    return p


def short_name(name, size, box, bold=False):
    """Registry name, cut at ':' or ',' only when the full name does not fit."""
    for cand in (name, name.split(":")[0], name.split(",")[0]):
        if text_width(cand, size, bold) <= box:
            return cand
    raise SystemExit("name does not fit even short: %r" % name)


def shorten(s, size, box):
    if text_width(s, size) <= box:
        return s
    words = s.split(" ")
    while words and text_width(" ".join(words) + " …", size) > box:
        words.pop()
    return " ".join(words) + " …"


# ---------------------------------------------------------------------------------------------------
# drawing helpers
def put(c, x, y, s, size=FS_SMALL, fill=MUTED, anchor="start", weight=400, box=None, spacing=0):
    if box is None:
        if anchor == "start":
            box = W - 24 - x
        elif anchor == "end":
            box = x - 24
        else:
            box = 2 * min(x - 24, W - 24 - x)
    c.add(text(round(x, 1), round(y, 1), s, size, fill, anchor, weight, spacing, box))


def lines_put(c, x, y, s, width, size=FS_SMALL, fill=MUTED, weight=400, adv=None):
    """Wrapped text block; returns the y after the block."""
    adv = adv or size + 6
    for ln in wrap(s, size, width, weight >= 600):
        put(c, x, y, ln, size, fill, "start", weight, box=width)
        y += adv
    return y


def block_h(s, width, size=FS_SMALL, weight=400, adv=None):
    return len(wrap(s, size, width, weight >= 600)) * (adv or size + 6)


def glyph(kind, cx, cy, col, r=6, hollow=False):
    f = "none" if hollow else col
    if kind == "circle":
        return "<circle cx='%.1f' cy='%.1f' r='%s' fill='%s' stroke='%s' stroke-width='2'/>" % (cx, cy, r, f, col)
    if kind == "square":
        return ("<rect x='%.1f' y='%.1f' width='%s' height='%s' fill='%s' stroke='%s' stroke-width='2'/>"
                % (cx - r, cy - r, 2 * r, 2 * r, f, col))
    if kind == "tri_down":
        return ("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s' stroke='%s' stroke-width='2' "
                "stroke-linejoin='round'/>" % (cx, cy + r + 1, cx + r + 1, cy - r, cx - r - 1, cy - r, f, col))
    if kind == "triangle":
        return ("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s' stroke='%s' stroke-width='2' "
                "stroke-linejoin='round'/>" % (cx, cy - r - 1, cx + r + 1, cy + r, cx - r - 1, cy + r, f, col))
    return ("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='%s' stroke='%s' stroke-width='2'/>"
            % (cx, cy - r - 2, cx + r + 2, cy, cx, cy + r + 2, cx - r - 2, cy, f, col))


def line(c, x1, y1, x2, y2, col=LINE, w=1, op=0.6, dash=None):
    d = " stroke-dasharray='%s'" % dash if dash else ""
    c.add("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='%s' stroke-opacity='%s'%s/>"
          % (x1, y1, x2, y2, col, w, op, d))


def rect(c, x, y, w, h, fill, op=1.0, stroke="none", sw=1.6, rx=3, dash=None):
    d = " stroke-dasharray='%s'" % dash if dash else ""
    c.add("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='%s' fill='%s' fill-opacity='%s' "
          "stroke='%s' stroke-width='%s'%s/>" % (x, y, w, h, rx, fill, op, stroke, sw, d))


HATCH_DEF = ("<defs><pattern id='hatch' width='8' height='8' patternUnits='userSpaceOnUse' "
             "patternTransform='rotate(45)'><rect width='8' height='8' fill='%s' fill-opacity='0.12'/>"
             "<line x1='0' y1='0' x2='0' y2='8' stroke='%s' stroke-width='3'/></pattern></defs>" % (TEAL, TEAL))


def captions(ctx, lang, pubs_override=None, rows_override=None):
    """Source caption + status line from the ids that were read."""
    T = tt(lang)
    r_ids = [i for i in ctx.ids if FIG_ID.match(i)]
    p_ids = [i for i in ctx.ids if re.match(r"R\d+-P\d+$", i)]
    g_ids = [i for i in ctx.ids if re.match(r"R\d+-G\d+$", i)]
    v_ids = [i for i in ctx.ids if re.match(r"R\d+-V\d+$", i)]
    c_ids = [i for i in ctx.ids if i[0] == "C"]
    d_ids = [i for i in ctx.ids if i[0] == "D"]
    s_ids = [i for i in ctx.ids if i[0] == "S"]
    a_ids = [i for i in ctx.ids if i[0] == "A"]
    pubs = []
    for i in r_ids:
        p = short_pub(FIG[i]["publisher"])
        ent = FIG[i]["entity"]
        bare_twin = "(" not in p and any(FIG[j]["publisher"].startswith(p + " (") for j in r_ids)
        if bare_twin and ent.startswith(p + " ("):      # "World Bank" next to "World Bank (Pink Sheet)":
            p = ent                                        # name the outlet of the bare one from its row
        if p not in pubs:
            pubs.append(p)
    dates = sorted({FIG[i]["retrieved_date"] for i in r_ids} | {PLY[i]["retrieved_date"] for i in p_ids} |
                   {VIEW[i]["retrieved_date"] for i in v_ids})
    if not dates:               # a figure of derived / claim rows only: the dates of the figure rows behind its formulas
        dates = sorted({FIG[j]["retrieved_date"] for i in d_ids + s_ids for j in re.findall(RID, DER[i]["formula"])})
    if not dates:
        raise SystemExit("no retrieval date can be derived for this figure")
    parts_en, parts_ru = [], []
    if r_ids:
        p = pubs_override or "; ".join(pubs)
        rows = rows_override or idspan(r_ids)
        parts_en.append("%s (rows %s)" % (p, rows))
        parts_ru.append("%s (строки %s)" % (p, rows))
    if p_ids:
        parts_en.append("company, regulator and press pages named in MARKET_PLAYERS.csv rows %s" % idspan(p_ids))
        parts_ru.append("страницы компаний, регуляторов и прессы, названные в строках MARKET_PLAYERS.csv %s" % idspan(p_ids))
    if g_ids:
        parts_en.append("MARKET_GAPS.csv rows %s" % idspan(g_ids))
        parts_ru.append("строки MARKET_GAPS.csv %s" % idspan(g_ids))
    if v_ids:
        parts_en.append("sourced positions in MARKET_VIEWS.csv rows %s" % idspan(v_ids))
        parts_ru.append("позиции из источников в MARKET_VIEWS.csv, строки %s" % idspan(v_ids))
    if c_ids:
        parts_en.append("repository claims %s" % idspan(c_ids))
        parts_ru.append("заявления репозитория %s" % idspan(c_ids))
    if a_ids:
        parts_en.append("assumptions %s" % idspan(a_ids))
        parts_ru.append("допущения %s" % idspan(a_ids))
    if d_ids or s_ids:
        parts_en.append("derived %s" % idspan(d_ids + s_ids))
        parts_ru.append("расчёт %s" % idspan(d_ids + s_ids))
    # a Cyrillic publisher name (АКАР) is written in Latin letters on an English figure
    cap = {"en": "Source: %s; retrieved %s." % ("; ".join(parts_en).replace("АКАР", "AKAR"), fmt_dates(dates, "en")),
           "ru": "Источник: %s; получено %s." % (pub_ru("; ".join(parts_ru)), fmt_dates(dates, "ru"))}
    by = {}
    for i in r_ids:
        by.setdefault(FIG[i]["status"], []).append(i)
    st = []
    for k in ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE", "PUBLIC BUT OLD", "NOT DISCLOSED"):
        if k in by:
            st.append("%s: %s" % (sword(k, lang), idspan(by[k])))
    if c_ids:
        st.append("%s: %s" % (sword("REPOSITORY CLAIM", lang), idspan(c_ids)))
    if s_ids:
        st.append("%s: %s" % (sword("SCENARIO", lang), idspan(s_ids)))
    status = ("Status - " if lang == "en" else "Статус - ") + "; ".join(st) + "."
    return cap, status


def fmt_dates(dates, lang):
    """The retrieval date(s) of the rows a figure uses: one date, 'a and b', or 'a…b' for three or more."""
    dates = sorted(set(dates))
    if len(dates) == 1:
        return dates[0]
    if len(dates) == 2:
        return "%s %s %s" % (dates[0], "and" if lang == "en" else "и", dates[1])
    return "%s…%s" % (dates[0], dates[-1])


def footer_lines(cap, status, lang):
    out = [(ln, MUTED, 400) for ln in wrap(cap[lang], FS_MIN, W - 48)]
    out += [(ln, GOLD, 700) for ln in wrap(status, FS_MIN, W - 48, True)]
    return out


def foot_h(lines):
    return 14 + 21 * len(lines) + 10


def draw_footer(c, ytop, lines):
    line(c, 24, ytop, W - 24, ytop, LINE, 1, 0.9)
    y = ytop + 24
    for s, col, wgt in lines:
        put(c, 24, y, s, FS_MIN, col, "start", wgt, box=W - 48)
        y += 21


def make_canvas(H, title, sub, tag, desc):
    fit(title, 26, W - 24 - 24 - 360, True)
    c = Canvas(W, H, title, desc, heading=title, sub=sub)
    put(c, W - 24, 46, tag, FS_KICKER, TEAL, "end", 700, box=340)
    return c


def manifest_entry(ctx, cap, extra=None):
    e = {"register_ids": list(ctx.ids), "source_caption": {"en": cap["en"], "ru": cap["ru"]}}
    if extra:
        e.update(extra)
    return e


def banner(c, y, s, col=GOLD):
    """One-line takeaway, possibly wrapped; returns y after it."""
    return lines_put(c, 24, y, s, W - 48, FS_BODY, col, 700, 22)


# ===================================================================================================
# 1. evidence coverage
CAT = [("VERIFIED", "circle", GREEN), ("SECONDARY", "square", AMBER),
       ("THIRD-PARTY ESTIMATE", "triangle", VIOLET), ("other", "diamond", MUTED)]


def fig_coverage(lang):
    T = tt(lang)
    ctx = Ctx()
    for i in FIG:
        ctx.g(i)
    cnt = {r["market_id"]: Counter() for r in REG}
    for f in FIG.values():
        k = f["status"] if f["status"] in ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE") else "other"
        cnt[f["market_id"]][k] += 1
    tot = {m: sum(c.values()) for m, c in cnt.items()}
    nm = lambda m: REG_BY[m]["name_en" if lang == "en" else "name_ru"]
    groups = []
    for g, lab in (("vertical", T("TARGET VERTICALS", "ЦЕЛЕВЫЕ ВЕРТИКАЛИ")),
                   ("ecosystem", T("ECOSYSTEM DIRECTIONS", "НАПРАВЛЕНИЯ ЭКОСИСТЕМЫ"))):
        ms = sorted([r["market_id"] for r in REG if r["group"] == g], key=lambda m: (-tot[m], nm(m)))
        groups.append((lab, ms))
    top = max(tot, key=lambda m: tot[m])
    low = min(tot, key=lambda m: tot[m])
    no_ver = sum(1 for m in tot if cnt[m]["VERIFIED"] == 0)
    n_mk = len(REG)
    maxtot = tot[top]
    take = T("Evidence is thickest for %s (%d figures) and thinnest for %s (%d); %d of %d markets have no VERIFIED figure.",
             "Больше всего данных по рынку «%s» (%d), меньше всего — по рынку «%s» (%d); "
             "у %d из %d рынков нет ни одной цифры со статусом VERIFIED.")
    keep = lambda m: (lower_name(nm(m)) if lang == "en" else nm(m)).replace(" ", NB)   # never split across lines
    take = take % (keep(top), tot[top], keep(low), tot[low], no_ver, n_mk)
    if no_ver == 0:
        take = take.split("; ")[0] + T("; every one of the %d markets has at least one VERIFIED figure.", "; у каждого из %d рынков есть хотя бы одна цифра со статусом VERIFIED.") % n_mk

    RH, GH = 27, 34
    take_h = block_h(take, W - 48, FS_BODY, 700, 22)
    y_leg = 96 + take_h + 14
    y_col = y_leg + 34
    y_rows = y_col + 28
    ch = y_rows + sum(GH + len(ms) * RH for _, ms in groups) + 12
    cap, status = captions(ctx, lang)
    dates = sorted({f["retrieved_date"] for f in FIG.values()})
    cap = {"en": "Source: MARKET_SOURCE_CACHE.csv, all %d rows (the publisher is named in each row) and MARKET_REGISTRY.csv; retrieved %s." % (
               len(FIG), fmt_dates(dates, "en")),
           "ru": "Источник: MARKET_SOURCE_CACHE.csv, все %d строк (издатель указан в каждой строке) и MARKET_REGISTRY.csv; получено %s." % (
               len(FIG), fmt_dates(dates, "ru"))}
    status = T("Status - figures counted by their own status: VERIFIED %d, SECONDARY %d, THIRD-PARTY ESTIMATE %d, other %d.",
               "Статус - цифры сгруппированы по собственному статусу: VERIFIED %d, SECONDARY %d, THIRD-PARTY ESTIMATE %d, прочее %d.") % (
        sum(c["VERIFIED"] for c in cnt.values()), sum(c["SECONDARY"] for c in cnt.values()),
        sum(c["THIRD-PARTY ESTIMATE"] for c in cnt.values()), sum(c["other"] for c in cnt.values()))
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    ver_total = sum(c["VERIFIED"] for c in cnt.values())
    desc = T("Evidence coverage for %d markets: %d register figures in total, of which %d VERIFIED. %s",
             "Покрытие данными по %d рынкам: всего %d цифр в реестре, из них %d со статусом VERIFIED. %s") % (
        n_mk, len(FIG), ver_total, take)
    c = make_canvas(H, T("How much evidence each market has", "Сколько данных собрано по каждому рынку"),
                    T("Register figures per market by status (count)", "Цифры реестра по рынкам и статусам (штук)"),
                    T("SOURCED FIGURES BY STATUS", "ЦИФРЫ ПО СТАТУСАМ"), desc)
    banner(c, 106, take)
    # legend
    x = 24
    for key, shape, col in CAT:
        oth = ", ".join(sorted({f["status"] for f in FIG.values()} - {k for k, _, _ in CAT}))
        lab = (sword(key, lang) if key != "other" else T("other: %s", "прочее: %s") % oth)
        c.add(glyph(shape, x + 8, y_leg - 5, col))
        put(c, x + 24, y_leg, lab, FS_SMALL, INK, box=400)
        x += 24 + text_width(lab, FS_SMALL) + 32
    bx0, bw = 612, 260
    colx = [915, 970, 1025, 1080]
    put(c, 24, y_col + 4, T("market", "рынок"), FS_MIN, MUTED, box=300)
    put(c, 514, y_col + 4, T("tier", "уровень"), FS_MIN, MUTED, box=90)
    put(c, bx0, y_col + 4, T("stacked bar", "столбик"), FS_MIN, MUTED, box=bw)
    for (key, shape, col), cx in zip(CAT, colx):
        c.add(glyph(shape, cx, y_col - 2, col, 5))
    put(c, 1145, y_col + 4, T("total", "всего"), FS_MIN, MUTED, "middle", box=70)
    y = y_rows
    px = bw / maxtot
    for lab, ms in groups:
        put(c, 24, y + 22, "%s (%d)" % (lab, len(ms)), FS_KICKER, TEAL, "start", 800, box=600, spacing=0.6)
        y += GH
        for k, m in enumerate(ms):
            if k % 2 == 0:
                rect(c, 20, y - 2, W - 40, RH, "#ffffff", 0.035, rx=4)
            put(c, 24, y + 17, short_name(nm(m), FS_SMALL, 480), FS_SMALL, INK, box=480)
            tier = REG_BY[m]["tier"]
            tword = {"core": T("core", "ядро"), "context": T("context", "контекст")}[tier]
            put(c, 514, y + 17, tword, FS_SMALL, INK if tier == "core" else MUTED, box=90, weight=600 if tier == "core" else 400)
            xx = bx0
            for key, shape, col in CAT:
                w = cnt[m][key] * px
                if w:
                    rect(c, xx, y + 4, w, 16, col, 0.9, rx=2)
                xx += w
            for (key, shape, col), cx in zip(CAT, colx):
                n_ = cnt[m][key]
                put(c, cx, y + 17, str(n_), FS_SMALL, INK if n_ else MUTED, "middle", 700 if n_ else 400, box=50)
            put(c, 1145, y + 17, str(tot[m]), FS_SMALL, INK, "middle", 700, box=60)
            y += RH
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
# 2. claim checks
REPO_ST = {"NOT VERIFIED": ("not verified by the repository's own evidence table",
                            "не подтверждено собственной таблицей доказательств репозитория"),
           "presented as sourced": ("presented as sourced, but no source row supports it",
                                    "подаётся как подтверждённое источником, но строки-источника нет")}


def repo_status(cid, lang):
    s = CLM[cid]["repo_status"]
    for k, v in REPO_ST.items():
        if s.startswith(k):
            return v[0 if lang == "en" else 1]
    raise SystemExit("unknown repo_status %r for %s" % (s, cid))


def approx(cid, lang):
    row = CLM[cid]
    return bool(re.search(r"[~≈]\s*\$?\s*" + re.escape(row["value"] or "x"), row["claim_quote"]))


def fig_claims(lang):
    T = tt(lang)
    ctx = Ctx()
    g, v = ctx.g, ctx.v
    BW, BX, LX = 290, 700, 410
    panels = []

    # --- art
    unit = g("C01")["unit"]
    panels.append(dict(
        title=T("Art market: repository vs Art Basel & UBS", "Арт-рынок: репозиторий и Art Basel & UBS").replace("Art Basel & UBS", NB.join("Art Basel & UBS".split())),
        ratio=T("%s the source (D44)", "%s от источника (D44)") % times(v("D44"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (
            repo_status("C01", lang), sword(g("R8-001")["status"], lang)),
        bars=[dict(kind="claim", val=float(v("C01")), lab=T("Repository claim", "Заявление репозитория"),
                   lab2="C01", txt=money(v("C01"), unit, lang, approx("C01", lang))),
              dict(kind="src", val=float(v("R8-001")), lab=T("Source", "Источник"),
                   lab2="Art Basel / UBS · R8-001", txt=money(v("R8-001"), g("R8-001")["unit"], lang))],
        note=None))
    # --- NFT
    panels.append(dict(
        title=T("NFT market “now”: repository vs CryptoSlam", "NFT «сейчас»: репозиторий и CryptoSlam"),
        ratio=T("%s the 2025 volume (D54)", "%s от объёма 2025 (D54)") % times(v("D54"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (
            repo_status("C04", lang), sword(g("R9-005")["status"], lang)),
        bars=[dict(kind="claim", val=float(v("C04")), lab=T("Repository claim “now”", "Заявление «сейчас»"),
                   lab2="C04", txt=money(v("C04"), g("C04")["unit"], lang, approx("C04", lang))),
              dict(kind="src", val=float(v("R9-004")), lab=T("Source, %s", "Источник, %s") % g("R9-004")["period"],
                   lab2="CryptoSlam · R9-004", txt=money(v("R9-004"), g("R9-004")["unit"], lang)),
              dict(kind="src", val=float(v("R9-005")), lab=T("Source, %s", "Источник, %s") % g("R9-005")["period"],
                   lab2="CryptoSlam · R9-005", txt=money(v("R9-005"), g("R9-005")["unit"], lang))],
        note=None))
    # --- sleep
    c02 = g("C02")
    lo, hi = float(c02["value_low"]), float(c02["value_high"])
    panels.append(dict(
        title=T("Sleep economy: repository range vs GWI", "Экономика сна: диапазон репозитория и GWI"),
        ratio=T("lower end is %s the source (D50)", "нижняя граница: %s от источника (D50)") % times(v("D50"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (
            repo_status("C02", lang), sword(g("R8-034")["status"], lang)),
        bars=[dict(kind="range", val=hi, lo=lo, lab=T("Repository claim", "Заявление репозитория"), lab2="C02",
                   txt=money_range(c02["value_low"], c02["value_high"], c02["unit"], lang)),
              dict(kind="src", val=float(v("R8-034")), lab=T("Source: GWI segment", "Источник: сегмент GWI"),
                   lab2="Global Wellness Institute · R8-034",
                   txt=money(v("R8-034"), g("R8-034")["unit"], lang))],
        note=T("Second-hand only: Statista figure via Sleep Foundation, %s (%s, R8-035); not drawn.",
               "Только из вторых рук: Statista через Sleep Foundation, %s (%s, R8-035); не нарисовано.") % (
            money(v("R8-035"), g("R8-035")["unit"], lang), sword(g("R8-035")["status"], lang))))
    # --- UAP
    c17 = g("C17")
    r5, r6 = g("R6-005"), g("R6-006")
    panels.append(dict(
        title=T("UAP-type programme: repository vs AAWSAP", "Программа типа UAP: репозиторий и AAWSAP"),
        ratio=T("%s the whole documented funding (D30)", "%s от всего документированного (D30)") % times(v("D30"), lang),
        status=T("Claim: %s. Source: %s.", "Заявление: %s. Источник: %s.") % (
            repo_status("C17", lang), sword(r5["status"], lang)),
        bars=[dict(kind="claim", val=float(v("C17")),
                   lab=T("Repository claim, per year", "Заявление репозитория, в год"), lab2="C17",
                   txt=money(v("C17"), c17["unit"].replace(" per year", ""), lang, approx("C17", lang))),
              dict(kind="stack", val=float(v("D29")),
                   parts=[(float(v("R6-005")), "R6-005", r5["period"], fnum(v("R6-005"), lang)),
                          (float(v("R6-006")), "R6-006", r6["period"], fnum(v("R6-006"), lang))],
                   lab=T("Source: documented, total", "Источник: документы, всего"),
                   lab2="DIA / AAWSAP · D29", txt=money(v("D29"), DER["D29"]["unit"], lang))],
        note=T("Basis differs: the claim is per year; the source is two single-year amounts, summed: %s and %s.",
               "Основа разная: заявление - в год; источник - сумма двух отдельных лет: %s и %s.") % tuple(
            # one non-breaking item per year, so a line never splits a year from its amount
            ("%s: %s" % (period(r["period"], lang), money(r["value"], r["unit"], lang))).replace(" ", NB)
            for r in (r5, r6))))
    # --- cocoa
    wins, wst = [], set()
    for d in ("D21", "D22", "D24"):
        refs = re.findall(RID, DER[d]["formula"])
        end, start = refs[0], refs[1]
        wst.update((ctx.g(end)["status"], ctx.g(start)["status"]))
        wins.append(dict(kind="src", val=float(v(d)), d=d,
                         lab="%s → %s" % (mon(FIG[start]["period"], lang), mon(FIG[end]["period"], lang)),
                         lab2=T("Source: World Bank · %s", "Источник: Всемирный банк · %s") % d, txt=pct(v(d), lang, True)))
    wlo = min(wins, key=lambda b: b["val"])["d"]
    whi = max(wins, key=lambda b: b["val"])["d"]
    panels.append(dict(
        title=T("Cocoa “rose ~90%”: repository vs World Bank", "Какао «выросло на ~90%»: репозиторий и Всемирный банк"),
        ratio=T("depends on the window: from %s to %s", "зависит от окна: от %s до %s") % (
            pct(v(wlo), lang), pct(v(whi), lang)),
        status=T("Claim: %s. Source: %s, computed from monthly prices.", "Заявление: %s. Источник: %s, расчёт по месячным ценам.") % (
            repo_status("C06", lang), ", ".join(sword(x, lang) for x in sorted(wst))),
        bars=[dict(kind="claim", val=float(v("C06")), lab=T("Repository claim", "Заявление репозитория"), lab2="C06",
                   txt=T("~", "~") + pct(v("C06"), lang))] + wins,
        note=None))

    # layout ------------------------------------------------------------------------------------
    LW = 350
    ROW = 44
    ph = []
    for p in panels:
        left = (block_h(p["title"], LW, FS_BODY, 700, 22) + 6 + block_h(p["ratio"], LW, FS_SMALL, 700) + 6 +
                block_h(p["status"], LW, FS_MIN))
        right = len(p["bars"]) * ROW + (block_h(p["note"], W - 68 - LX, FS_MIN) + 14 if p["note"] else 0)
        ph.append(max(left, right) + 34)
    take = T("Each panel has its own scale. The repository figure is shown hollow, the sourced figures solid.",
             "У каждой панели своя шкала. Цифра репозитория - контуром, цифры из источников - заливкой.")
    y0 = 100 + 22 + 12
    ch = y0 + sum(ph) + 12 * len(ph)
    cap, status = captions(ctx, lang)
    status = T("Status - repository claims C01, C02, C04, C06, C17 vs sourced figures; each panel states the source status.",
               "Статус - заявления репозитория C01, C02, C04, C06, C17 против цифр из источников; статус указан в каждой панели.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Repository claims against sourced figures. Art market: repository %s vs Art Basel/UBS %s, %s. "
             "NFT now: %s vs %s in 2025, %s. Sleep economy: lower end %s vs GWI segment %s, %s. "
             "UAP-type funding: %s per year vs %s documented in total, %s. "
             "Cocoa: claim %s vs %s, %s and %s depending on the window.",
             "Заявления репозитория против цифр из источников. Арт-рынок: %s против %s у Art Basel/UBS, %s. "
             "NFT сейчас: %s против %s в 2025 году, %s. Экономика сна: нижняя граница %s против сегмента GWI %s, %s. "
             "Финансирование программ типа UAP: %s в год против %s документированных в сумме, %s. "
             "Какао: заявление %s против %s, %s и %s в зависимости от окна.") % (
        money(v("C01"), g("C01")["unit"], lang), money(v("R8-001"), g("R8-001")["unit"], lang), times(v("D44"), lang),
        money(v("C04"), g("C04")["unit"], lang), money(v("R9-005"), g("R9-005")["unit"], lang), times(v("D54"), lang),
        money(v("D50", "inputs").split(";")[0].split("=")[1], "USD billion", lang),
        money(v("R8-034"), g("R8-034")["unit"], lang), times(v("D50"), lang),
        money(v("C17"), "USD million", lang), money(v("D29"), "USD million", lang), times(v("D30"), lang),
        pct(v("C06"), lang), pct(v("D21"), lang), pct(v("D22"), lang), pct(v("D24"), lang))
    c = make_canvas(H, T("Repository claims against sources", "Заявления репозитория против источников"),
                    T("Five checks: claim bar vs source bars; units differ by panel", "Пять проверок: заявление и источники; единицы разные"),
                    T("CLAIM vs SOURCE", "ЗАЯВЛЕНИЕ И ИСТОЧНИК"), desc)
    c.add(HATCH_DEF)
    banner(c, 106, take, MUTED)
    y = y0
    for p, h in zip(panels, ph):
        c.panel(24, y, W - 48, h)
        ty = y + 28
        ty = lines_put(c, 44, ty, p["title"], LW, FS_BODY, INK, 700, 22) + 0
        ty = lines_put(c, 44, ty, p["ratio"], LW, FS_SMALL, GOLD, 700) + 2
        lines_put(c, 44, ty, p["status"], LW, FS_MIN, MUTED)
        vmax = max(b["val"] for b in p["bars"])
        by = y + 14
        for b in p["bars"]:
            put(c, LX, by + 17, b["lab"], FS_SMALL, INK, "start", 700, box=BX - LX - 14)
            put(c, LX, by + 36, b["lab2"], FS_MIN, MUTED, box=BX - LX - 14)
            wpx = b["val"] / vmax * BW
            if b["kind"] == "claim":
                rect(c, BX, by + 6, wpx, 26, AMBER, 0.14, AMBER, 2, 4, "6 4")
            elif b["kind"] == "range":
                x0 = BX + b["lo"] / vmax * BW
                rect(c, x0, by + 6, wpx - (x0 - BX), 26, AMBER, 0.14, AMBER, 2, 13, "6 4")
            elif b["kind"] == "stack":
                xx = BX
                for k, (pv, pid, per, ptxt) in enumerate(b["parts"]):
                    w = pv / vmax * BW
                    rect(c, xx, by + 6, w, 26, TEAL, 0.65 if k == 0 else 0.9, "none", 1, 4)
                    put(c, xx + w / 2, by + 24, ptxt, FS_SMALL, BG_LINE, "middle", 800, box=w - 4)
                    xx += w
                line(c, BX + b["parts"][0][0] / vmax * BW, by + 6, BX + b["parts"][0][0] / vmax * BW, by + 32, BG_LINE, 2, 1)
            else:
                rect(c, BX, by + 6, wpx, 26, TEAL, 0.9, TEAL, 1, 4)
            put(c, BX + wpx + 10, by + 25, b["txt"], FS_SMALL, AMBER if b["kind"] in ("claim", "range") else TEAL, "start", 800,
                box=W - 40 - (BX + wpx + 10))
            by += ROW
        if p["note"]:
            lines_put(c, LX, by + 14, p["note"], W - 68 - LX, FS_MIN, MUTED)
        y += h + 12
    draw_footer(c, ch, fl)
    return c, ctx, cap


BG_LINE = "#070b18"


# ===================================================================================================
# 3. cocoa price
def fig_cocoa(lang):
    T = tt(lang)
    ctx = Ctx()
    ids = ["R4-%03d" % n for n in range(51, 98)]
    rows = [ctx.g(i) for i in ids]
    for r in rows:
        if r["unit"] != "USD per kg":
            raise SystemExit("unexpected unit in %s: %s" % (r["id"], r["unit"]))
    vals = [float(r["value"]) for r in rows]
    per = [r["period"] for r in rows]
    n = len(vals)
    ipk = max(range(n), key=lambda i: vals[i])
    itr = min(range(ipk, n), key=lambda i: vals[i])
    iaug = per.index(ctx.g("R4-058")["period"])
    ilast = n - 1
    q1, q2 = ctx.g("R4-098"), ctx.g("R4-099")
    c06 = ctx.g("C06")["id"]
    starts = [d for d in ("D21", "D22", "D24")
              if re.findall(RID, ctx.g(d)["formula"])[1] == rows[iaug]["id"]]
    usd = lambda i: T("$%s/kg", "%s $/кг") % fnum(rows[i]["value"], lang)
    x0, x1 = 100, 1130
    ytop, ybot = 150, 520
    step = nice_step(max(vals), 6)
    vmax = (math.ceil(max(vals) / step) + 1) * step
    X = lambda i: x0 + i * (x1 - x0) / (n - 1)
    Y = lambda val: ybot - val / vmax * (ybot - ytop)
    QW = W - 48 - 32
    quote_lead = T("Period: %s (row %s):", "Период: %s (строка %s), цитата в оригинале:")
    qs = []
    for q in (q1, q2):
        body = "“%s”" % q["value_text"].strip().strip('"')
        qs.append((quote_lead % (period(q["period"], lang), q["id"]), shorten(body, FS_SMALL, QW * 2 - 40)))
    qlines = []
    for lead, body in qs:
        qlines.append((lead, wrap(body, FS_SMALL, QW)))
    qh = 46 + sum(22 + 21 * len(b) + 8 for _, b in qlines) + 6
    take = T("From %s in %s to %s in %s, then down to %s in %s.",
             "От %s в %s до %s в %s, затем снижение до %s в %s.") % (
        usd(iaug), mon(per[iaug], lang), usd(ipk), mon(per[ipk], lang), usd(itr), mon(per[itr], lang))
    ch = ybot + 46 + 14 + qh + 14
    cap, status = captions(ctx, lang)
    status = stat_line("Status - World Bank monthly averages and its stated causes, by row status: ",
                       "Статус - месячные средние Всемирного банка и названные им причины, по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Monthly cocoa price, World Bank Pink Sheet, %s to %s: %s in %s, peak %s in %s, low after the peak %s in %s, latest %s in %s.",
             "Месячная цена какао, Pink Sheet Всемирного банка, %s - %s: %s в %s, максимум %s в %s, минимум после пика %s в %s, последнее значение %s в %s.") % (
        mon(per[0], lang), mon(per[-1], lang), usd(iaug), mon(per[iaug], lang), usd(ipk), mon(per[ipk], lang),
        usd(itr), mon(per[itr], lang), usd(ilast), mon(per[ilast], lang))
    c = make_canvas(H, T("Cocoa price, monthly average", "Цена какао, месячное среднее"),
                    T("USD per kg, %s to %s" % (mon(per[0], "en"), mon(per[-1], "en")),
                      "Долл. США за кг, %s - %s" % (mon(per[0], "ru"), mon(per[-1], "ru"))),
                    sword("VERIFIED", lang), desc)
    banner(c, 106, take, GOLD)
    # axes
    k = 0
    while k * step <= vmax + 1e-9:
        val = k * step
        line(c, x0, Y(val), x1, Y(val), LINE, 1, 0.55)
        put(c, x0 - 10, Y(val) + 5, fnum(val, lang, 0), FS_MIN, MUTED, "end", box=60)
        k += 1
    put(c, x0 - 10, ytop - 22, T("USD per kg", "$/кг"), FS_MIN, MUTED, "end", box=140)
    for i, p in enumerate(per):
        if p.endswith("-01"):
            line(c, X(i), ybot, X(i), ybot + 6, MUTED, 1, 0.9)
            put(c, X(i), ybot + 26, p[:4], FS_MIN, MUTED, "middle", box=60)
            line(c, X(i), ytop, X(i), ybot, LINE, 1, 0.25)
    pts = " ".join("%.1f,%.1f" % (X(i), Y(v)) for i, v in enumerate(vals))
    c.add("<polygon points='%.1f,%.1f %s %.1f,%.1f' fill='%s' fill-opacity='0.10'/>" % (x0, ybot, pts, X(n - 1), ybot, TEAL))
    c.add("<polyline points='%s' fill='none' stroke='%s' stroke-width='2.6' stroke-linejoin='round'/>" % (pts, TEAL))
    # labelled points: (index, up/down, anchor, colour, line1, line2)
    labels = [
        (iaug, "down", "start", GOLD, "%s: %s" % (mon(per[iaug], lang), usd(iaug)),
         [T("2023 article (vol. 8 no. 8), claim %s", "статья 2023 г. (т. 8, № 8), заявление %s") % c06,
          T("start of windows %s", "начало окон %s") % ", ".join(starts)]),
        (ipk, "up", "middle", GREEN, "%s: %s" % (mon(per[ipk], lang), usd(ipk)), [T("series peak", "максимум ряда")]),
        (itr, "down", "middle", AMBER, "%s: %s" % (mon(per[itr], lang), usd(itr)), [T("low after the peak", "минимум после пика")]),
        (ilast, "up", "end", TEAL, "%s: %s" % (mon(per[ilast], lang), usd(ilast)), [T("latest month", "последний месяц")]),
    ]
    for i, d, anc, col, l1, l2 in labels:
        px_, py_ = X(i), Y(vals[i])
        if d == "up":
            ly = py_ - 44 if i != ilast else py_ - 52
            line(c, px_, py_ - 6, px_, ly + 6, col, 1.5, 0.9)
            put(c, px_, ly - 18, l1, FS_SMALL, col, anc, 800, box=300)
            put(c, px_, ly, l2[0], FS_MIN, MUTED, anc, 400, box=300)
        else:
            ly = py_ + 30
            line(c, px_, py_ + 6, px_, ly - 14, col, 1.5, 0.9)
            put(c, px_ - (6 if anc == "start" else 0), ly + 4, l1, FS_SMALL, col, anc, 800, box=300)
            for k, ln in enumerate(l2):
                put(c, px_ - (6 if anc == "start" else 0), ly + 22 + 19 * k, ln, FS_MIN, MUTED, anc, 400, box=400)
        c.add("<circle cx='%.1f' cy='%.1f' r='6' fill='%s' stroke='%s' stroke-width='2'/>" % (px_, py_, BG_LINE, col))
    # quote box
    qy = ybot + 46 + 14
    c.panel(24, qy, W - 48, qh, T("WHAT THE WORLD BANK STATES AS THE CAUSE", "ЧТО ВСЕМИРНЫЙ БАНК НАЗЫВАЕТ ПРИЧИНОЙ"), LINE)
    yy = qy + 56
    for lead, body in qlines:
        put(c, 44, yy, lead, FS_SMALL, GOLD, "start", 700, box=QW)
        yy += 22
        for ln in body:
            put(c, 44, yy, ln, FS_SMALL, INK, "start", 400, box=QW)
            yy += 21
        yy += 8
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
# 4. NFT volume by year
def fig_nft(lang):
    T = tt(lang)
    ctx = Ctx()
    cs = {r: ctx.g(r) for r in ("R9-001", "R9-002", "R9-003", "R9-004", "R9-005")}
    da = {r: ctx.g(r) for r in ("R9-006", "R9-007", "R9-009", "R9-010")}
    ctx.g("R9-008")
    c03, c04 = ctx.g("C03"), ctx.g("C04")
    years = sorted({r["period"] for r in cs.values()})
    cs_by = {r["period"]: r for r in cs.values()}
    da_by = {r["period"]: r for r in da.values()}
    allv = [float(r["value"]) for r in list(cs.values()) + list(da.values())] + [float(c03["value"]), float(c04["value"])]
    step = nice_step(max(allv), 6)
    vmax = math.ceil(max(allv) / step) * step
    x0, x1 = 100, 1130
    ytop, ybot = 220, 640
    gw = (x1 - x0) / len(years)
    Y = lambda v: ybot - v / vmax * (ybot - ytop)
    miss = [y for y in years if y not in da_by]
    r8 = FIG["R9-008"]
    note = T("DappRadar later restated %s to %s (R9-008, %s); not drawn: the definition changed.",
             "DappRadar позже пересчитал %s до %s (R9-008, %s); не нарисовано: определение изменилось.") % (
        r8["period"], money(r8["value"], r8["unit"], lang), r8["status"] and sword(r8["status"], lang))
    take = T("Two trackers define “NFT volume” differently and give different totals; the repository’s two figures match neither.",
             "Два трекера по-разному определяют «объём NFT» и дают разные суммы; цифры репозитория не совпадают ни с одной.")
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    ytop = 96 + th + 14 + 34 + 40
    ybot = ytop + 400
    ch = ybot + 34 + 30 + block_h(note, W - 48, FS_MIN) + 6
    cap, status = captions(ctx, lang)
    status = stat_line("Status - tracker figures by row status: ", "Статус - цифры трекеров по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [T("repository claims C03, C04 are not sourced", "заявления репозитория C03, C04 без источника")])
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    fm = lambda r: money(r["value"], r["unit"], lang)
    desc = T("NFT market by year. CryptoSlam sales volume: %s in 2021, %s in 2022, %s in 2023, %s in 2024, %s in 2025. "
             "DappRadar trading volume: %s in 2021, %s in 2022, %s in 2023, %s in 2024. Repository claims: peak %s in 2021 and %s now.",
             "Рынок NFT по годам. Объём продаж CryptoSlam: %s в 2021, %s в 2022, %s в 2023, %s в 2024, %s в 2025. "
             "Торговый объём DappRadar: %s в 2021, %s в 2022, %s в 2023, %s в 2024. Заявления репозитория: пик %s в 2021 и %s сейчас.") % (
        tuple(fm(cs_by[y]) for y in years) + tuple(fm(da_by[y]) for y in years if y in da_by) +
        (money(c03["value"], c03["unit"], lang), money(c04["value"], c04["unit"], lang)))
    c = make_canvas(H, T("NFT market by year", "Рынок NFT по годам"),
                    T("Annual volume, USD billion; two trackers, two definitions", "Годовой объём, млрд $; два трекера, два определения"),
                    sword("SECONDARY", lang), desc)
    banner(c, 106, take, GOLD)
    ly = 96 + th + 14 + 14
    # legend
    lx = 24
    rect(c, lx, ly - 12, 22, 14, TEAL, 0.9, TEAL, 1, 2)
    t1 = T("CryptoSlam: sales volume (bars)", "CryptoSlam: объём продаж (столбцы)")
    put(c, lx + 32, ly, t1, FS_SMALL, INK, box=380)
    lx += 32 + text_width(t1, FS_SMALL) + 34
    c.add(glyph("diamond", lx + 8, ly - 5, VIOLET, 6))
    t2 = T("DappRadar: trading volume (diamonds)", "DappRadar: торговый объём (ромбы)")
    put(c, lx + 26, ly, t2, FS_SMALL, INK, box=400)
    lx += 26 + text_width(t2, FS_SMALL) + 34
    line(c, lx, ly - 5, lx + 34, ly - 5, AMBER, 2.4, 1, "6 4")
    t3 = T("repository claim (dashed)", "заявление репозитория (пунктир)")
    put(c, lx + 44, ly, t3, FS_SMALL, INK, box=W - 24 - lx - 44)
    # axes
    k = 0
    while k * step <= vmax + 1e-9:
        val = k * step
        line(c, x0, Y(val), x1, Y(val), LINE, 1, 0.55)
        put(c, x0 - 10, Y(val) + 5, fnum(val, lang, 0), FS_MIN, MUTED, "end", box=60)
        k += 1
    put(c, x0 - 10, ytop - 26, T("USD billion", "млрд $"), FS_MIN, MUTED, "end", box=140)
    for gi, y in enumerate(years):
        gx = x0 + gi * gw
        put(c, gx + gw / 2, ybot + 26, y, FS_SMALL, INK, "middle", 700, box=100)
        bx = gx + 34
        r = cs_by[y]
        rect(c, bx, Y(float(r["value"])), 72, ybot - Y(float(r["value"])), TEAL, 0.9, TEAL, 1, 3)
        put(c, bx + 36, Y(float(r["value"])) - 8, fnum(r["value"], lang), FS_SMALL, TEAL, "middle", 800, box=72)
        if y in da_by:
            d = da_by[y]
            dx = gx + 150
            c.add(glyph("diamond", dx, Y(float(d["value"])), VIOLET, 7))
            put(c, dx, Y(float(d["value"])) - 20, fnum(d["value"], lang), FS_SMALL, VIOLET, "middle", 800, box=60)
        else:                   # say what is missing, at the top of the column, in the DappRadar colour
            for k, ln in enumerate((T("no DappRadar", "нет цифры"), T("figure for %s", "DappRadar за %s") % y)):
                put(c, gx + gw - 6, ytop + 22 + 20 * k, ln, FS_MIN, VIOLET, "end", 700, box=gw - 12)
    # claim references
    for cr, year, cname in ((c03, years[0], "C03"), (c04, years[-1], "C04")):
        gi = years.index(year)
        gx = x0 + gi * gw
        yv = Y(float(cr["value"]))
        line(c, gx + 4, yv, gx + gw - 4, yv, AMBER, 2.4, 1, "6 4")
        # the legend says "dashed = repository claim"; the label names the row and its value
        wl = ["%s: %s" % (cname, T("peak", "пик") if cname == "C03" else T("“now”", "«сейчас»")),
              money(cr["value"], cr["unit"], lang, approx(cname, lang))]
        if cname == "C03":      # below the line, over the bar column (the DappRadar diamond sits right of it)
            yy = yv + 22
        else:
            yy = yv - 12 - 19 * (len(wl) - 1)
        for ln in wl:
            put(c, gx + 8, yy, ln, FS_MIN, AMBER, "start", 800, box=gw - 76 if cname == "C03" else gw - 12)
            yy += 19
    lines_put(c, 24, ybot + 66, note, W - 48, FS_MIN, MUTED)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
# 5. estimate spread (log axis)
PAIRS = [("sports_nutrition", "R4-015", "R4-018", "D17"), ("dietary_supplements", "R3-010", "R3-012", "D13"),
         ("sleep_dream_economy", "R8-037", "R8-040", "D49"), ("premium_chocolate", "R4-110", "R4-113", "D19"),
         ("blood_plasma_biomed", "R2-052", "R2-054", "D09"), ("gut_health_beverages", "R3-036", "R3-037", "D15"),
         ("pharma", "R3-004", "R3-007", "D14"), ("microalgae", "R2-015", "R2-017", "D07")]
PAIR_NAME = {"sports_nutrition": ("Sports nutrition", "Спортивное питание"),
             "dietary_supplements": ("Dietary supplements", "БАД"),
             "sleep_dream_economy": ("Sleep aids", "Средства для сна"),
             "premium_chocolate": ("Premium chocolate", "Премиальный шоколад"),
             "blood_plasma_biomed": ("Plasma fractionation", "Фракционирование плазмы"),
             "gut_health_beverages": ("Kombucha", "Комбуча"),
             "pharma": ("Scar treatment", "Лечение рубцов"),
             "microalgae": ("Astaxanthin", "Астаксантин")}
TO_B = {"USD billion": 1.0, "USD million": 1e-3}


def fig_spread(lang):
    T = tt(lang)
    ctx = Ctx()
    ents = []
    for mid, a, b, d in PAIRS:
        ra, rb = ctx.g(a), ctx.g(b)
        for r in (ra, rb):
            if r["unit"] not in TO_B:
                raise SystemExit("unexpected unit %r in %s" % (r["unit"], r["id"]))
        va, vb = float(ra["value"]) * TO_B[ra["unit"]], float(rb["value"]) * TO_B[rb["unit"]]
        lo, hi = (ra, rb) if va <= vb else (rb, ra)
        ents.append(dict(mid=mid, lo=lo, hi=hi, vlo=min(va, vb), vhi=max(va, vb), d=d, spread=float(ctx.v(d)),
                         name=PAIR_NAME[mid][0 if lang == "en" else 1]))
    ents.sort(key=lambda e: -e["spread"])
    big = [e for e in ents if e["spread"] > SPREAD_RULE]
    take = T("A spread above about %s× means the definitions differ: %s.",
             "Разброс больше примерно %s× означает разные определения рынка: %s.") % (
        fnum(SPREAD_RULE, lang, 0), ", ".join("%s %s" % (lower_name(e["name"]), times(DER[e["d"]]["value"], lang)) for e in big))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    lo_dec = math.floor(math.log10(min(e["vlo"] for e in ents)))
    hi_dec = math.log10(max(e["vhi"] for e in ents)) + 0.25
    px0, px1 = 260, 880
    X = lambda v: px0 + (math.log10(v) - lo_dec) / (hi_dec - lo_dec) * (px1 - px0)
    EH = 66
    ytop = 96 + th + 16
    ybot = ytop + len(ents) * EH
    ch = ybot + 34 + 40
    cap, status = captions(ctx, lang)
    status = stat_line("Status - research-agency estimates, by row status: ", "Статус - оценки исследовательских агентств, по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [T("definitions not harmonised", "определения не согласованы")])
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Where research agencies disagree, 2025 market size estimates on a logarithmic axis. ",
             "Где расходятся исследовательские агентства: оценки рынка 2025 года на логарифмической шкале. ") + "; ".join(
        "%s: %s %s - %s %s, %s" % (e["name"], e["lo"]["publisher"], money(e["lo"]["value"], e["lo"]["unit"], lang),
                                   e["hi"]["publisher"], money(e["hi"]["value"], e["hi"]["unit"], lang),
                                   times(DER[e["d"]]["value"], lang)) for e in ents) + ". " + take
    c = make_canvas(H, T("Where research agencies disagree", "Где агентства расходятся в оценках"),
                    T("2025 market size, USD billion, log axis; min and max per market", "Размер рынка 2025, млрд $, логарифмическая шкала; мин. и макс."),
                    sword("THIRD-PARTY ESTIMATE", lang), desc)
    banner(c, 106, take, GOLD)
    # decade grid
    d = lo_dec
    while d <= hi_dec:
        gx = X(10 ** d)
        line(c, gx, ytop, gx, ybot, LINE, 1, 0.55)
        put(c, gx, ybot + 24, money(fnum(10 ** d, "en", 0 if d >= 0 else -d), "USD billion", lang), FS_MIN, MUTED, "middle", box=110)
        d += 1
    y = ytop
    for k, e in enumerate(ents):
        if k % 2 == 0:
            rect(c, 20, y + 2, W - 40, EH - 4, "#ffffff", 0.035, rx=6)
        flag = e["spread"] > SPREAD_RULE
        put(c, 36, y + 26, e["name"], FS_BODY, INK, "start", 700, box=520)
        sp = times(DER[e["d"]]["value"], lang) + " " + T("spread", "разброс") + " (%s)" % e["d"]
        if flag:
            sp += " · " + T("definitions differ", "определения различаются")
        put(c, W - 36, y + 26, sp, FS_SMALL, GOLD if flag else MUTED, "end", 800 if flag else 400, box=560)
        cy = y + 48
        xa, xb = X(e["vlo"]), X(e["vhi"])
        line(c, xa, cy, xb, cy, GOLD if flag else VIOLET, 3.5, 0.9)
        c.add(glyph("circle", xa, cy, GOLD if flag else VIOLET, 7, hollow=True))
        c.add(glyph("circle", xb, cy, GOLD if flag else VIOLET, 7))
        la = "%s · %s" % (short_pub(e["lo"]["publisher"]), money(e["lo"]["value"], e["lo"]["unit"], lang))
        lb = "%s · %s" % (short_pub(e["hi"]["publisher"]), money(e["hi"]["value"], e["hi"]["unit"], lang))
        put(c, xa - 14, cy + 5, la, FS_SMALL, INK, "end", 400, box=xa - 14 - 30)
        put(c, xb + 14, cy + 5, lb, FS_SMALL, INK, "start", 400, box=W - 30 - (xb + 14))
        y += EH
    lx = 24
    draw_footer(c, ch, fl)
    # legend for dots (right of axis caption row)
    c.add(glyph("circle", 32, ybot + 50, VIOLET, 6, hollow=True))
    put(c, 46, ybot + 55, T("lower estimate", "нижняя оценка"), FS_MIN, MUTED, box=180)
    c.add(glyph("circle", 250, ybot + 50, VIOLET, 6))
    put(c, 264, ybot + 55, T("higher estimate", "верхняя оценка"), FS_MIN, MUTED, box=180)
    put(c, 470, ybot + 55, T("gold = spread above about %s× (rule of thumb)", "золотой цвет - разброс больше примерно %s× (эмпирическое правило)")
        % fnum(SPREAD_RULE, lang, 0), FS_MIN, GOLD, box=W - 494)
    return c, ctx, cap


# ===================================================================================================
# 6. scenarios
SC_ROWS = ["S01", "S02", "S03", "S08"]
SC_REF = {"S02": ("C15", ("education", "образование")), "S03": ("C14", ("ads + affiliate", "реклама + партнёрки"))}
A_PARAM_RU = {"A01": "платных статей в год", "A02": "платящих участников", "A03": "продажи по партнёрским ссылкам ASRP в год, $"}
UNIT_RU = {"EUR per year": "евро в год", "USD per year": "долл. США в год", "USD": "долл. США"}


def fig_scen(lang):
    T = tt(lang)
    ctx = Ctx()
    rows = []
    for sid in SC_ROWS:
        d = ctx.g(sid)
        vals = [float(x.replace(",", "")) for x in d["value"].split("…")]
        cur = "€" if "EUR" in d["unit"] else "$"
        aid = sorted(set(re.findall(r"A\d\d", d["formula"])))
        if aid:
            a = ctx.g(aid[0])
            par = a["parameter"] if lang == "en" else A_PARAM_RU[aid[0]]
            asm = T("Assumption %s: %s, low / base / high = %s.", "Допущение %s: %s, низкое / базовое / высокое = %s.") % (
                aid[0], par, " / ".join(fnum(a[k], lang, 0) for k in ("value_low", "value_base", "value_high")))
        else:
            c07, f52 = ctx.g("C07"), ctx.g("R9-052")
            asm = T("Inputs: repository goal C07, low / high = %s / %s; platform fee R9-052 = %s.",
                    "Входные данные: цель из репозитория C07, низкая / высокая = %s / %s; комиссия платформы R9-052 = %s.") % (
                fnum(c07["value_low"], lang, 0), fnum(c07["value_high"], lang, 0), pct(f52["value"], lang))
        for rid_ in re.findall(RID, d["formula"]):
            ctx.g(rid_)          # registered inputs of the formula (provenance, named in the caption)
        ref = None
        if sid in SC_REF:
            rid, scope = SC_REF[sid]
            r = ctx.g(rid)
            ref = (rid, float(r["value_low"]), float(r["value_high"]), scope[0 if lang == "en" else 1])
        rows.append(dict(id=sid, d=d, vals=vals, cur=cur, asm=asm, ref=ref,
                         label=d["label_en" if lang == "en" else "label_ru"], formula=d["formula"], unit=d["unit"]))
    LW = 380
    PX0, PX1 = 450, 1010
    heads = []
    ph = []
    for r in rows:
        left = block_h(r["label"], LW, FS_SMALL, 700) + 6 + block_h(r["asm"], LW, FS_MIN)
        right = 134 + (50 if r["ref"] else 0)
        ftxt = "%s %s: %s" % (T("Formula", "Формула"), r["id"], r["formula"])
        r["ftxt"] = ftxt
        fh = block_h(ftxt, W - 88, FS_MIN)
        ph.append(max(left + 24, right) + fh + 14)
    take = T("Illustration only: outputs follow from the assumptions A01–A03 and registered inputs; no revenue is evidenced yet.",
             "Только иллюстрация: результаты следуют из допущений A01–A03 и зарегистрированных входных данных; выручка не подтверждена.")
    y0 = 96 + block_h(take, W - 48, FS_BODY, 700, 22) + 16
    ch = y0 + sum(ph) + 12 * len(ph)
    cap, status = captions(ctx, lang)
    status = T("Status - SCENARIO: S01, S02, S03, S08 are computed from assumptions, not observed; C14, C15 are the repository's own model lines.",
               "Статус - SCENARIO: S01, S02, S03, S08 рассчитаны из допущений, а не наблюдаются; C14, C15 - собственные модельные строки репозитория.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    cs = lambda r, i: plain_money(r["vals"][i], r["cur"], lang)
    desc = T("SCENARIO, not a fact. Low / base / high outputs: ", "SCENARIO, не факт. Низкий / базовый / высокий результат: ") + "; ".join(
        "%s %s" % (r["id"], " / ".join(cs(r, i) for i in range(len(r["vals"])))) for r in rows) + ". " + T(
        "Repository model lines for comparison: C15 %s to %s, C14 %s to %s per year.",
        "Для сравнения модельные строки репозитория: C15 от %s до %s, C14 от %s до %s в год.") % (
        kfmt(float(CLM["C15"]["value_low"]), "$", lang), kfmt(float(CLM["C15"]["value_high"]), "$", lang),
        kfmt(float(CLM["C14"]["value_low"]), "$", lang), kfmt(float(CLM["C14"]["value_high"]), "$", lang))
    c = make_canvas(H, T("SCENARIO — not a fact: ASRP revenue lines", "SCENARIO — не факт: линии выручки ASRP"),
                    T("Low / base / high; each row has its own linear scale from 0", "Низкий / базовый / высокий; у каждой строки своя шкала от 0"),
                    sword("SCENARIO", lang), desc)
    banner(c, 106, take, AMBER)
    y = y0
    for r, h in zip(rows, ph):
        c.panel(24, y, W - 48, h, None, AMBER)
        ty = lines_put(c, 44, y + 28, r["label"], LW, FS_SMALL, INK, 700) + 4
        lines_put(c, 44, ty, r["asm"], LW, FS_MIN, MUTED)
        top = max([r["vals"][-1]] + ([r["ref"][2]] if r["ref"] else [])) * 1.12
        X = lambda v: PX0 + v / top * (PX1 - PX0)
        cy = y + 76
        put(c, W - 40, y + 26, r["unit"] if lang == "en" else UNIT_RU[r["unit"]], FS_MIN, MUTED, "end", box=200)
        line(c, PX0, cy, PX1, cy, LINE, 1.5, 0.9)
        line(c, PX0, cy - 6, PX0, cy + 6, MUTED, 1.5, 0.9)          # the scale starts at 0 here
        line(c, X(r["vals"][0]), cy, X(r["vals"][-1]), cy, AMBER, 4, 0.8)
        names = [T("low", "низкий"), T("base", "базовый"), T("high", "высокий")] if len(r["vals"]) == 3 else [T("low", "низкий"), T("high", "высокий")]
        last_end, tier = -1e9, 0
        for i, v in enumerate(r["vals"]):
            xx = X(v)
            base = len(r["vals"]) == 3 and i == 1
            c.add(glyph("diamond" if base else "circle", xx, cy, AMBER, 7, hollow=not base))
            lab = "%s %s" % (names[i], plain_money(v, r["cur"], lang))
            wd = text_width(lab, FS_SMALL, True)
            if base:                # the base case sits under the line, low and high above it
                put(c, xx, cy + 30, lab, FS_SMALL, INK, "middle", 800, box=wd + 6)
                continue
            tier = 1 if xx - wd / 2 < last_end + 8 and tier == 0 else 0
            ly = cy - 20 - 22 * tier
            if tier:
                line(c, xx, cy - 9, xx, ly + 4, AMBER, 1, 0.7)
            else:
                last_end = xx + wd / 2
            put(c, xx, ly, lab, FS_SMALL, INK, "middle", 800, box=wd + 6)
        if r["ref"]:
            rid, lo, hi, scope = r["ref"]
            rect(c, X(lo), cy + 44, X(hi) - X(lo), 16, VIOLET, 0.25, VIOLET, 1.6, 8)
            rl = T("repository model %s (%s): %s – %s", "модель репозитория %s (%s): %s – %s") % (
                rid, scope, kfmt(lo, r["cur"], lang), kfmt(hi, r["cur"], lang))
            put(c, PX0, cy + 82, rl, FS_MIN, VIOLET, "start", 700, box=W - 40 - PX0)
        lines_put(c, 44, y + h - block_h(r["ftxt"], W - 88, FS_MIN) - 2 + 0, r["ftxt"], W - 88, FS_MIN, MUTED)
        y += h + 12
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
# 7. lucid-dream research
def fig_lucid(lang):
    T = tt(lang)
    ctx = Ctx()
    rows = [ctx.g("R8-%03d" % n) for n in range(51, 75)]
    cnts = [float(r["value"]) for r in rows]
    years = [re.match(r"\d{4}", r["period"]).group(0) for r in rows]
    partial = [("partial" in r["period"]) for r in rows]
    n = len(rows)
    d51, d52, c05, r49 = ctx.g("D51"), ctx.g("D52"), ctx.g("C05"), ctx.g("R8-049")
    refs = re.findall(RID, d51["formula"])        # end, start
    y_end, y_start = ctx.g(refs[0])["period"], ctx.g(refs[1])["period"]
    refs52 = re.findall(RID, d52["formula"])
    y52a, y52b = ctx.g(refs52[0])["period"], ctx.g(refs52[-1])["period"]
    idx = {rows[i]["period"][:4] if not partial[i] else rows[i]["period"][:4]: i for i in range(n)}
    pk = lambda y: idx[y]
    x0, x1 = 80, 1140
    pitch = (x1 - x0) / n
    bw = pitch * 0.62
    note = T("Repository claim C05: %s per year. Probable origin, R8-049 (%s): %s per year for Scopus, %s - a different database and period, not comparable with the PubMed counts below.",
             "Заявление репозитория C05: %s в год. Вероятный источник, R8-049 (%s): %s в год по Scopus, %s - другая база и период, несопоставимо со счётом PubMed ниже.") % (
        pct(c05["value"], lang), sword(r49["status"], lang), pct(r49["value"], lang), r49["period"])
    nh = block_h(note, W - 80, FS_SMALL)
    full = [i for i in range(n) if not partial[i]]
    ipk = max(full, key=lambda i: cnts[i])
    v_at = lambda y: fnum(rows[idx[y[:4]]]["value"], lang, 0)
    # an end-to-end rate over a series that peaked and fell: the takeaway names the peak, not only the rate
    take = T("PubMed records went from %s in %s to %s in %s (D51: %s a year, compound), peaking at %s in %s; %s records in %s–%s.",
             "Записей PubMed: %s в %s и %s в %s (D51: %s в год, сложный процент), максимум - %s в %s; %s записей за %s–%s.") % (
        v_at(y_start), y_start, v_at(y_end), y_end, pct(d51["value"], lang), fnum(rows[ipk]["value"], lang, 0), years[ipk],
        fnum(d52["value"], lang, 0), y52a, y52b)
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    yn = 96 + th + 12
    ytop = yn + nh + 30 + 40
    ybot = ytop + 300
    ch = ybot + 136
    cap, status = captions(ctx, lang)
    status = stat_line("Status - live PubMed counts will drift; by row status: ", "Статус - живой счёт PubMed будет меняться; по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [T("C05 is a repository claim", "C05 - заявление репозитория")])
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("PubMed records for lucid dream* per year. %s Last year %s is partial. Claim C05 %s per year is not comparable.",
             "Записи PubMed по lucid dream* по годам. %s Последний год %s неполный. Заявление C05 %s в год несопоставимо.") % (
        take, rows[-1]["period"][:4], pct(c05["value"], lang))
    c = make_canvas(H, T("Lucid-dream research output", "Научные публикации об осознанных сновидениях"),
                    T("PubMed records per year for “lucid dream*” (count)", "Записи PubMed в год по «lucid dream*» (штук)"),
                    sword("VERIFIED", lang), desc)
    c.add(HATCH_DEF)
    banner(c, 106, take, GOLD)
    c.panel(24, yn, W - 48, nh + 24, None, AMBER)
    lines_put(c, 44, yn + 26, note, W - 80, FS_SMALL, INK)
    step = nice_step(max(cnts), 5)
    vmax = math.ceil(max(cnts) / step) * step
    Y = lambda v: ybot - v / vmax * (ybot - ytop)
    k = 0
    while k * step <= vmax + 1e-9:
        val = k * step
        line(c, x0, Y(val), x1, Y(val), LINE, 1, 0.55)
        put(c, x0 - 10, Y(val) + 5, fnum(val, lang, 0), FS_MIN, MUTED, "end", box=60)
        k += 1
    put(c, x0 - 10, ytop - 26, T("records", "записей"), FS_MIN, MUTED, "end", box=140)
    for i, r in enumerate(rows):
        bx = x0 + i * pitch + (pitch - bw) / 2
        yv = Y(cnts[i])
        if partial[i]:
            rect(c, bx, yv, bw, ybot - yv, "url(#hatch)", 1, TEAL, 1.6, 2, "5 3")
        else:
            rect(c, bx, yv, bw, ybot - yv, TEAL, 0.9, TEAL, 1, 2)
        put(c, bx + bw / 2, yv - 7, fnum(r["value"], lang, 0), FS_MIN, INK, "middle", 700, box=pitch)
        put(c, bx + bw / 2, ybot + 22, years[i], FS_MIN, MUTED, "middle", 400, box=pitch + 6)
    # sampled years separator
    nsamp = sum(1 for y in years if int(y) < int(years[0]) + 20 and years.index(y) < 3)
    sx = x0 + 3 * pitch
    line(c, sx, ytop, sx, ybot + 30, MUTED, 1.2, 0.8, "4 4")
    put(c, x0 + 4, ytop + 20, T("sampled years", "выборочно"), FS_MIN, MUTED, "start", 400, box=3 * pitch - 6)
    put(c, sx + 8, ytop + 20, T("every year from %s", "каждый год с %s") % years[3], FS_MIN, MUTED, "start", 400, box=300)
    # partial label
    put(c, x1, ytop + 20, T("%s: partial year", "%s: неполный год") % years[-1], FS_MIN, TEAL, "end", 700, box=260)
    put(c, x1, ytop + 40, T("(indexing lag)", "(задержка индексации)"), FS_MIN, TEAL, "end", 400, box=260)
    # brackets
    def bracket(ya, yb, yy, label, col):
        xa = x0 + pk(ya) * pitch + (pitch - bw) / 2
        xb = x0 + pk(yb) * pitch + (pitch + bw) / 2
        line(c, xa, yy, xb, yy, col, 2, 1)
        line(c, xa, yy - 6, xa, yy, col, 2, 1)
        line(c, xb, yy - 6, xb, yy, col, 2, 1)
        mid = (xa + xb) / 2
        wd = text_width(label, FS_SMALL, True)
        mx = min(max(mid, 24 + wd / 2), W - 24 - wd / 2)
        put(c, mx, yy + 22, label, FS_SMALL, col, "middle", 700, box=wd + 4)
    bracket(y_start, y_end, ybot + 46, T("D51: %s per year, compound, %s → %s", "D51: %s в год, сложный процент, %s → %s") % (
        pct(d51["value"], lang), y_start, y_end), GOLD)
    bracket(y52a, y52b, ybot + 100, T("D52: %s records, %s–%s", "D52: %s записей, %s–%s") % (
        fnum(d52["value"], lang, 0), y52a, y52b), GREEN)
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
# eight further figures: anchor figures, five market figures, target companies (two parts), gaps + verification
TR = {(r["id"], r["field"]): r["text_ru"] for r in md.load("MARKET_TRANSLATIONS_RU.csv")}
PUBDATE = sorted({f["retrieved_date"] for f in FIG.values()})
PUBDATE = PUBDATE[0] if len(PUBDATE) == 1 else "%s…%s" % (PUBDATE[0], PUBDATE[-1])


RU_FALLBACK = set()          # (id, field) pairs with no Russian text in MARKET_TRANSLATIONS_RU.csv: the English text is used


def reg_text(rid, field, lang):
    """A register text cell (metric / fact / claim) in the figure language; RU from MARKET_TRANSLATIONS_RU.csv,
    falling back to the register's English text (reported at the end of the run) when no translation exists yet."""
    if lang == "en":
        return TABLE_OF_ID(rid)[rid][field]
    if (rid, field) not in TR:
        RU_FALLBACK.add((rid, field))
        return TABLE_OF_ID(rid)[rid][field]
    return ru_norm(TR[(rid, field)])


def value_text(r, lang):
    """A register value_text as printed. In a Russian figure a short numeric text ('+5% in Q1 2026 (...)') gets the
    Russian notation; sentences quoted from a source stay in the original. In an English figure a Russian
    conjunction inside a numeric text ('20% и 6%') is written in English."""
    vt = r["value_text"].strip()
    if lang == "ru":
        return ru_norm(vt) if len(re.findall(r"[A-Za-z]{2,}", vt)) <= 3 else vt
    return re.sub(r"(?<=%) и (?=\d)", " and ", vt)


def TABLE_OF_ID(rid):
    return table_of(rid)


def cap1(s):
    """Capitalise a register phrase only when its first word is plain lower case (keeps 'emWave', 'iPhone')."""
    return s[:1].upper() + s[1:] if s.split(" ")[0].islower() else s


def rname(m, lang):
    return REG_BY[m]["name_en" if lang == "en" else "name_ru"]


STAT_STYLE = {"VERIFIED": ("circle", GREEN), "SECONDARY": ("square", AMBER),
              "THIRD-PARTY ESTIMATE": ("triangle", VIOLET)}


def stat_style(st):
    return STAT_STYLE.get(st, ("diamond", MUTED))


BASIS_WORDS = {
    "market_size_estimate": ("market size", "размер рынка"), "forecast": ("forecast", "прогноз"),
    "growth_rate": ("growth rate", "темп роста"), "company_revenue": ("company revenue", "выручка компании"),
    "segment_revenue": ("segment revenue", "выручка сегмента"), "gmv_or_volume": ("sales volume / GMV", "объём продаж / GMV"),
    "funding_raised": ("funding raised", "привлечённое финансирование"), "investment_flow": ("investment flow", "поток инвестиций"),
    "budget": ("budget / spending", "бюджет / расходы"), "production_volume": ("production volume", "объём производства"),
    "count": ("count", "количество"), "price": ("price", "цена"), "share": ("share", "доля"), "other": ("other", "прочее")}


def lead_flag(r):
    s = r["value_text"].strip().lower()
    if re.match(r"(about|approximately)\b", s):
        return "~"
    if re.match(r"(exceeded|over|more than)\b", s):
        return ">"
    return ""


def rdisp(v):
    """A register value as printed, except that more than two decimals are rounded (1,774.487 -> 1,774)."""
    return v if places(v) < 3 else "%.0f" % float(v) if float(v) >= 100 else "%.1f" % float(v)


def reg_precise(r):
    """The row's value with the precision the source printed: value 1 with value_text '$1.0 million' -> '1.0'."""
    v = rdisp(r["value"])
    fv = float(v)
    for m in re.findall(r"\d[\d,]*(?:\.\d+)?", r.get("value_text", "")):
        t = m.replace(",", "")
        if float(t) == abs(fv) < 10 and places(v) < places(t) == 1:      # '$1.0 million', not '971.0
            return ("-" if fv < 0 else "") + t
    return v


def fmt_row(r, lang, qual=True):
    """A figure row's value with its unit, in the figure language (decimal comma in RU)."""
    u = r["unit"].split(" (")[0]
    v = reg_precise(r)
    pre = lead_flag(r) if qual else ""
    if UNIT_RX.match(u):
        s = money(v, u, lang, pre == "~")
        return (">" + s) if pre == ">" else s
    if u in ("USD", "EUR", "CHF", "GBP"):
        n = fnum(v, lang)                       # the register's own decimals: $249.99, $4,049
        cur = {"USD": "$", "EUR": "€", "GBP": "£", "CHF": "CHF"}[u]
        if cur == "CHF":
            return pre + ("CHF %s" % n if lang == "en" else "%s CHF" % n)
        return pre + (cur + n if lang == "en" else "%s%s%s" % (n, NB, cur))
    if u in ("USD per month", "EUR per month"):
        return pre + fmt_row(dict(r, unit=u.split(" ")[0]), lang, False) + ("/mo" if lang == "en" else NB + "в мес.")
    if u in ("USD per kg", "RMB per kg"):
        cur = {"USD": "$", "RMB": "RMB"}[u.split(" ")[0]]
        n = fnum(v, lang)
        return pre + (("%s%s/kg" % (cur, n) if cur == "$" else "%s %s/kg" % (cur, n)) if lang == "en" else "%s%s%s/кг" % (n, NB, cur))
    if u in ("USD per lb", "USD per pound"):
        n = fnum(v, lang)
        return pre + ("$%s/lb" % n if lang == "en" else "%s%s$/фунт" % (n, NB))
    if u == "tonnes":
        return pre + fnum(v, lang) + NB + ("t" if lang == "en" else "т")
    if u == "kg":
        return pre + fnum(v, lang) + NB + ("kg" if lang == "en" else "кг")
    if u == "%":
        return pre + pct(v, lang)
    if u in ("count", "million units"):
        return pre + fnum(v, lang)
    if u in ("liters", "liters (bioreactor volume)"):
        return pre + fnum(v, lang) + NB + ("L" if lang == "en" else "л")
    raise SystemExit("fmt_row: unhandled unit %r in %s" % (u, r["id"]))


def per_short(s, lang, limit=None, size=FS_MIN):
    """Period in the figure language; the parenthesis is dropped when the whole does not fit."""
    full = period(s, lang)
    if limit is None or text_width(full, size) <= limit:
        return full
    return period(re.sub(r"\s*\(.*?\)", "", s).strip(), lang)


def delta_word(v, lang, up, down):
    return (up if float(v) >= 0 else down)[0 if lang == "en" else 1]


def der_note(dids, lang):
    """'D33, D34: SECONDARY inputs' - the status of the inputs of derived rows, read from MARKET_DERIVED.csv."""
    by = {}
    for d in dids:
        by.setdefault(DER[d]["input_statuses"], []).append(d)
    return "; ".join("%s: %s %s" % (idspan(ids), "; ".join(sword(x.strip(), lang) for x in k.split(";")),
                                    "inputs" if lang == "en" else "исходные данные") for k, ids in by.items())


def stat_line(prefix_en, prefix_ru, ids, lang, extra=None):
    by = {}
    for i in ids:
        by.setdefault(table_of(i)[i]["status"], []).append(i)
    st = ["%s: %s" % (sword(k, lang), idspan(by[k])) for k in
          ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE", "PUBLIC BUT OLD", "NOT DISCLOSED", "UNKNOWN") if k in by]
    return (prefix_en if lang == "en" else prefix_ru) + "; ".join(st + (extra or [])) + "."


# --- panel kit: titled panels holding items; each panel has its own unit and scale ----------------------
PAD = 18
HB_L = 0.5            # share of a panel's inner width taken by the text of a horizontal-bar item


def item_h(it, w):
    inner = w - 2 * PAD
    t = it["t"]
    if t == "bar":
        return block_h(it["label"], inner, FS_SMALL, 700) + block_h(it["sub"], inner, FS_MIN) + 46 + (
            block_h(it["note"], inner, FS_MIN) + 6 if it.get("note") else 0)
    if t == "share":
        return block_h(it["label"], inner, FS_SMALL, 700) + block_h(it["sub"], inner, FS_MIN) + 58 + block_h(it["txt"], inner, FS_SMALL, 700)
    if t == "num":
        return block_h(it["label"], inner, FS_SMALL, 700) + 62 + block_h(it["sub"], inner, FS_MIN)
    if t == "note":
        return block_h(it["s"], inner, FS_MIN) + 14
    if t == "hbar":
        lw = HB_L * inner
        return max(block_h(it["label"], lw, FS_SMALL, 700) + block_h(it["sub"], lw, FS_MIN), 28) + 14
    if t == "fact":
        return (block_h(it["label"], inner, FS_SMALL, 700) + (block_h(it["txt"], inner, FS_SMALL, 600) if it["txt"] else 0) +
                block_h(it["sub"], inner, FS_MIN) + 12)
    raise SystemExit("unknown item %r" % t)


def panel_h(w, title, unit, items):
    inner = w - 2 * PAD
    h = 34 + block_h(title, inner, FS_BODY, 700, 22) + block_h(unit, inner, FS_MIN)
    return h + sum(item_h(it, w) + 8 for it in items) + 8


def draw_item(c, x, y, w, it, vmax, bw=None):
    inner = w - 2 * PAD
    x0 = x + PAD
    t = it["t"]
    if t in ("bar", "share"):
        y = lines_put(c, x0, y + 16, it["label"], inner, FS_SMALL, INK, 700)
        y = lines_put(c, x0, y, it["sub"], inner, FS_MIN, MUTED) - 4
        if t == "share":
            rect(c, x0, y + 4, inner, 24, PANEL, 1, LINE, 1.4, 4)
            rect(c, x0, y + 4, inner * it["part"] / it["total"], 24, TEAL, 0.9, TEAL, 1, 4)
            y += 34
            return lines_put(c, x0, y + 12, it["txt"], inner, FS_SMALL, TEAL, 700)
        if bw is None:
            bw = max(inner - text_width(it["txt"], FS_SMALL, True) - 12, 40)
        kind = it.get("kind", "solid")
        if kind == "solid":
            wpx = max(it["val"] / vmax * bw, 3)
            rect(c, x0, y + 4, wpx, 24, TEAL, 0.9, TEAL, 1, 4)
            col = TEAL
        elif kind == "hollow":
            wpx = max(it["val"] / vmax * bw, 3)
            rect(c, x0, y + 4, wpx, 24, AMBER, 0.14, AMBER, 2, 4, "6 4")
            col = AMBER
        else:                                   # range: low to high
            xa = x0 + it["lo"] / vmax * bw
            wpx = it["val"] / vmax * bw
            # a published range (company guidance, a company's own estimate): teal outline, since violet is
            # the THIRD-PARTY ESTIMATE colour in every other figure
            rect(c, xa, y + 4, wpx - (xa - x0), 24, TEAL, 0.22, TEAL, 1.6, 4)
            col = TEAL
        put(c, x0 + wpx + 10, y + 22, it["txt"], FS_SMALL, col, "start", 700, box=inner - wpx - 10)
        y += 34
        if it.get("note"):
            y = lines_put(c, x0, y + 10, it["note"], inner, FS_MIN, GOLD, 700) - 4
        return y
    if t == "num":
        y = lines_put(c, x0, y + 16, it["label"], inner, FS_SMALL, INK, 700)
        put(c, x0, y + 28, it["txt"], 30, it.get("col", TEAL), "start", 800, box=inner)
        y += 46
        return lines_put(c, x0, y, it["sub"], inner, FS_MIN, MUTED)
    if t == "hbar":
        lw = HB_L * inner
        h = item_h(it, w)
        yy = lines_put(c, x0, y + 16, it["label"], lw, FS_SMALL, INK, 700)
        lines_put(c, x0, yy, it["sub"], lw, FS_MIN, MUTED)
        bx = x0 + lw + 16
        bwid = bw
        by = y + (h - 14 - 24) / 2 + 4
        kind = it.get("kind", "solid")
        wpx = max(it["val"] / vmax * bwid, 3)
        if kind == "hollow":
            rect(c, bx, by, wpx, 24, AMBER, 0.14, AMBER, 2, 4, "6 4")
        else:
            rect(c, bx, by, wpx, 24, TEAL, 0.9, TEAL, 1, 4)
        put(c, bx + wpx + 10, by + 18, it["txt"], FS_SMALL, AMBER if kind == "hollow" else TEAL, "start", 700, box=inner - lw - 16 - wpx - 10)
        return y + h
    if t == "fact":
        y = lines_put(c, x0, y + 16, it["label"], inner, FS_SMALL, INK, 700)
        if it["txt"]:
            y = lines_put(c, x0, y, it["txt"], inner, FS_SMALL, it.get("col", TEAL), 600)
        return lines_put(c, x0, y, it["sub"], inner, FS_MIN, MUTED) - 2
    return lines_put(c, x0, y + 14, it["s"], inner, FS_MIN, it.get("col", MUTED), it.get("w", 400))


def draw_panel(c, x, y, w, h, title, unit, items, vmax, col=LINE):
    inner = w - 2 * PAD
    c.panel(x, y, w, h, None, col)
    ty = lines_put(c, x + PAD, y + 14 + 18, title, inner, FS_BODY, INK, 700, 22)
    ty = lines_put(c, x + PAD, ty - 2, unit, inner, FS_MIN, MUTED) + 4
    bars = [it for it in items if it["t"] == "bar"]
    hbars = [it for it in items if it["t"] == "hbar"]
    bw = max(inner - max(text_width(it["txt"], FS_SMALL, True) + 12 for it in bars), 40) if bars else None
    if hbars:                       # one common scale for all rows of the panel
        bw = max(inner * (1 - HB_L) - 16 - max(text_width(it["txt"], FS_SMALL, True) for it in hbars) - 14, 40)
    for it in items:
        ty = draw_item(c, x, ty, w, it, vmax, bw) + 8


def plan_rows(rows):
    """rows: list of lists of panel dicts (wt, title, unit, items, vmax). Returns [(row_h, [(x, w)])]."""
    out = []
    tot_w = W - 48
    for row in rows:
        wt = sum(p["wt"] for p in row)
        gap = 12
        usable = tot_w - gap * (len(row) - 1)
        xs, x = [], 24
        for p in row:
            w = usable * p["wt"] / wt
            xs.append((x, w))
            x += w + gap
        h = max(panel_h(w, p["title"], p["unit"], p["items"]) for p, (x, w) in zip(row, xs))
        out.append((h, xs))
    return out


def rows_height(plan):
    return sum(h + 12 for h, _ in plan)


def draw_rows(c, y, rows, plan):
    for row, (h, xs) in zip(rows, plan):
        for p, (x, w) in zip(row, xs):
            draw_panel(c, x, y, w, h, p["title"], p["unit"], p["items"], p.get("vmax", 1), p.get("col", LINE))
        y += h + 12
    return y


def figure_frame(lang, title, sub, tag, take, take_col, rows, ctx, status, desc_extra=""):
    """Assemble canvas: banner, panel rows, footer. Returns (canvas, ctx, cap)."""
    plan = plan_rows(rows)
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y0 = 96 + th + 16
    ch = y0 + rows_height(plan)
    cap, st0 = captions(ctx, lang)
    fl = footer_lines(cap, status or st0, lang)
    H = ch + foot_h(fl)
    desc = "%s %s %s" % (title + ".", take, desc_extra)
    c = make_canvas(H, title, sub, tag, desc)
    banner(c, 106, take, take_col)
    draw_rows(c, y0, rows, plan)
    draw_footer(c, ch, fl)
    return c, ctx, cap


def vmax_of(items):
    return max([it.get("val", 0) for it in items if it["t"] in ("bar", "hbar")] + [0]) or 1


def bar_item(ctx, rid, lang, label=None, sub_extra="", kind="solid", txt=None, val=None, subj=None):
    r = ctx.g(rid)
    sub = subj if subj is not None else "%s · %s · %s" % (rid, period(r["period"], lang), sword(r["status"], lang))
    return dict(t="bar", label=label if label is not None else r["entity"], sub=sub + sub_extra,
                val=float(r["value"]) if val is None else val, txt=txt or fmt_row(r, lang), kind=kind)


def sub_of(r, lang, with_metric=False, limit=None):
    """'metric · id · period · STATUS' - the line under an item."""
    parts = ([cap1(reg_text(r["id"], "metric", lang))] if with_metric else []) + [r["id"], per_short(r["period"], lang, limit), sword(r["status"], lang)]
    return " · ".join(parts)


def pw(wts, k, n_gap=12):
    """Inner text width of panel k in a row with the given weights."""
    usable = W - 48 - n_gap * (len(wts) - 1)
    return usable * wts[k] / sum(wts) - 2 * PAD


def fact_item(ctx, rid, lang, max_lines=3, width=470, label=None, show_text=True, col=TEAL):
    """A text fact as the register prints it (value_text, cut at a clause boundary only when it is long)."""
    r = ctx.g(rid)
    vt = value_text(r, lang)
    txt = clip_fact(vt, width, max_lines, FS_SMALL, True) if (show_text and vt) else ""
    return dict(t="fact", label=label or r["entity"], txt=txt, sub=sub_of(r, lang, True), col=col)


def num_item(ctx, rid, lang, label=None, txt=None, col=TEAL, sub=None):
    r = ctx.g(rid)
    return dict(t="num", label=label or cap1(reg_text(rid, "metric", lang)), txt=txt or fmt_row(r, lang), col=col,
                sub=sub or sub_of(r, lang))


# ---------------------------------------------------------------------------------------------------
# 8a. anchor figures: one headline figure per market, as printed
def fig_anchors(lang):
    T = tt(lang)
    ctx = Ctx()
    rows = []
    for r in REG:
        h = r["headline_row"]
        if h:
            f = ctx.g(h)
            rows.append(dict(m=r, f=f, gap=None))
        else:
            gids = [g["id"] for g in GAP.values() if g["market_id"] == r["market_id"]]
            if not gids:
                raise SystemExit("market %s has no headline row and no gap row" % r["market_id"])
            for gi in gids:
                ctx.g(gi)
            rows.append(dict(m=r, f=None, gap=gids))
    n_all = len(rows)
    with_f = [x for x in rows if x["f"]]
    cnt = Counter(x["f"]["status"] for x in with_f)
    kinds = {x["f"]["basis"] for x in with_f}
    nomark = [x for x in rows if not x["f"]]
    nm = lambda r: r["name_en" if lang == "en" else "name_ru"]
    kinds_n = len(kinds)
    order_st = [k for k in ("VERIFIED", "THIRD-PARTY ESTIMATE", "SECONDARY", "PUBLIC BUT OLD", "NOT DISCLOSED") if cnt[k]]
    if set(cnt) - set(order_st):
        raise SystemExit("anchor statuses not handled: %s" % (set(cnt) - set(order_st)))
    split = ", ".join("%d %s" % (cnt[k], k) for k in order_st)
    if nomark:
        none_en = "; %s has no sourced size" % ", ".join(lower_name(nm(x["m"])) for x in nomark)
        none_ru = "; у рынка «%s» нет цифры размера из источника" % ", ".join(nm(x["m"]) for x in nomark)
    else:
        none_en = none_ru = ""
    take = T("%d of %d markets have a headline figure: %s%s. The figures are of %d different kinds, so they are not ranked or summed.",
             "У %d из %d рынков есть заголовочная цифра: %s%s. Цифры бывают %d разных видов, поэтому их не ранжируют и не складывают.") % (
        len(with_f), n_all, split, none_en if lang == "en" else none_ru, kinds_n)
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    GH = 36
    cols = dict(name=24, fig_r=500, kind=518, per=706, stat=926)
    NW, KW, PW = 330, 175, 205
    groups = []
    for g, lab in (("vertical", T("TARGET VERTICALS", "ЦЕЛЕВЫЕ ВЕРТИКАЛИ")), ("ecosystem", T("ECOSYSTEM DIRECTIONS", "НАПРАВЛЕНИЯ ЭКОСИСТЕМЫ"))):
        groups.append((lab, [x for x in rows if x["m"]["group"] == g]))
    for x in rows:                      # cell texts; a long cell wraps, the row grows
        n_ = nm(x["m"])
        one = [cd for cd in (n_, n_.split(":")[0], n_.split(",")[0]) if text_width(cd, FS_SMALL, True) <= NW]
        x["name_l"] = [one[0]] if one else wrap(n_, FS_SMALL, NW, True)
        if x["f"]:
            x["kind_l"] = wrap(BASIS_WORDS[x["f"]["basis"]][0 if lang == "en" else 1], FS_SMALL, KW)
            x["per_l"] = wrap(period(x["f"]["period"], lang), FS_SMALL, PW)
        else:
            x["kind_l"] = wrap(T("gap in the register", "пробел в реестре"), FS_SMALL, KW)
            x["per_l"] = ["—"]
        x["h"] = max(29, 19 * max(len(x["name_l"]), len(x["kind_l"]), len(x["per_l"])) + 10)
    y_leg = 96 + th + 12
    y_col = y_leg + 12
    y_rows = y_col + 30
    ch = y_rows + sum(GH + sum(x["h"] for x in rs) for _, rs in groups) + 10
    cap, status = captions(ctx, lang)
    status = stat_line("Status - headline figure of each market, by its own status: ",
                       "Статус - заголовочная цифра каждого рынка по её собственному статусу: ", [x["f"]["id"] for x in with_f], lang,
                       [T("no figure: gap rows %s", "нет цифры: строки пробелов %s") % idspan(sum((x["gap"] for x in nomark), []))] if nomark else None)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Headline figure of each of %d markets as registered: ", "Заголовочная цифра каждого из %d рынков по реестру: ") % n_all + "; ".join(
        "%s %s (%s, %s)" % (nm(x["m"]), fmt_row(x["f"], lang), BASIS_WORDS[x["f"]["basis"]][0 if lang == "en" else 1],
                            sword(x["f"]["status"], lang)) for x in with_f) + ". " + take
    c = make_canvas(H, T("One headline figure per market", "Одна заголовочная цифра на рынок"),
                    T("As registered; kinds of number differ, no bars", "По реестру; виды цифр разные, столбцов нет"),
                    T("ANCHOR FIGURES", "ОПОРНЫЕ ЦИФРЫ"), desc)
    banner(c, 106, take, GOLD)
    hd = lambda x, s, anc="start": put(c, x, y_col + 12, s, FS_MIN, MUTED, anc, 400, box=230)
    put(c, cols["name"], y_col + 12, T("market (bold = core tier)", "рынок (жирным - уровень «ядро»)"), FS_MIN, MUTED, box=NW)
    hd(cols["fig_r"], T("headline figure", "заголовочная цифра"), "end")
    hd(cols["kind"], T("kind of number", "вид цифры"))
    hd(cols["per"], T("period", "период"))
    hd(cols["stat"], T("status", "статус"))
    y = y_rows
    for lab, rs in groups:
        put(c, 24, y + 24, "%s (%d)" % (lab, len(rs)), FS_KICKER, TEAL, "start", 800, box=600, spacing=0.6)
        y += GH
        for k, x in enumerate(rs):
            RH = x["h"]
            if k % 2 == 0:
                rect(c, 20, y - 3, W - 40, RH, "#ffffff", 0.035, rx=4)
            for j, ln in enumerate(x["name_l"]):
                put(c, cols["name"], y + 17 + 19 * j, ln, FS_SMALL, INK, "start", 600 if x["m"]["tier"] == "core" else 400, box=NW)
            f = x["f"]
            if f:
                put(c, cols["fig_r"], y + 17, fmt_row(f, lang), FS_BODY, TEAL, "end", 800, box=160)
                for j, ln in enumerate(x["kind_l"]):
                    put(c, cols["kind"], y + 17 + 19 * j, ln, FS_SMALL, INK, box=KW)
                for j, ln in enumerate(x["per_l"]):
                    put(c, cols["per"], y + 17 + 19 * j, ln, FS_SMALL, MUTED, box=PW)
                shp, col = stat_style(f["status"])
                c.add(glyph(shp, cols["stat"] + 7, y + 11, col, 6))
                put(c, cols["stat"] + 20, y + 17, sword(f["status"], lang), FS_SMALL, col, "start", 700, box=W - 24 - cols["stat"] - 20)
            else:
                put(c, cols["fig_r"], y + 17, T("no sourced size", "нет размера"), FS_SMALL, GOLD, "end", 800, box=170)
                put(c, cols["kind"], y + 17, x["kind_l"][0], FS_SMALL, GOLD, box=KW)
                put(c, cols["per"], y + 17, "—", FS_SMALL, MUTED, box=PW)
                put(c, cols["stat"] + 20, y + 17, idspan(x["gap"]), FS_SMALL, GOLD, box=200)
            y += RH
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
# 8b. cultured meat (GFI)
def fig_cultured(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    d01 = g("D01")
    inv = [bar_item(ctx, "R1-002", lang, label=period(g("R1-002")["period"], lang), kind="solid"),
           bar_item(ctx, "R1-001", lang, label=period(g("R1-001")["period"], lang), kind="solid")]
    inv[1]["note"] = T("Change 2025 vs 2024: %s (D01)", "Изменение 2025 к 2024: %s (D01)") % pct(d01["value"], lang, True)
    r3 = g("R1-003")
    cum = [dict(t="num", label=cap1(reg_text("R1-003", "metric", lang)), txt=fmt_row(r3, lang),
                sub="R1-003 · %s · %s" % (period(r3["period"], lang), sword(r3["status"], lang)))]
    comp = [bar_item(ctx, "R1-006", lang, label=period(g("R1-006")["period"], lang)),
            bar_item(ctx, "R1-005", lang, label=period(g("R1-005")["period"], lang))]
    clr = [bar_item(ctx, rid, lang, label=cap1(reg_text(rid, "metric", lang))) for rid in ("R1-007", "R1-008")]
    r9 = g("R1-009")
    ban = [dict(t="num", label=cap1(reg_text("R1-009", "metric", lang)), txt=fmt_row(r9, lang),
                sub="R1-009 · %s · %s" % (period(r9["period"], lang), sword(r9["status"], lang)))]
    P = lambda wt, title, unit, items: dict(wt=wt, title=title, unit=unit, items=items, vmax=vmax_of(items))
    # round 2: approvals by jurisdiction (text facts as printed) and modelled production cost (own units, never converted)
    apv = [fact_item(ctx, rid, lang, 3, pw((2, 1), 0)) for rid in ("R10-037", "R10-038", "R10-039", "R10-040", "R10-041", "R10-035")]
    r47, r48 = g("R10-047"), g("R10-048")
    cost = [num_item(ctx, "R10-047", lang, label=T("CE Delft model, lowest scenario", "Модель CE Delft, самый низкий сценарий"),
                     sub=sub_of(r47, lang, False)),
            num_item(ctx, "R10-048", lang, label=T("Pasitka et al., 50,000 L perfusion plant", "Pasitka и др., перфузионный завод на 50 000 л"),
                     sub=sub_of(r48, lang, False)),
            fact_item(ctx, "R10-046", lang, 2, pw((2, 1), 1))]
    rows = [[P(2, T("Private investment in cultivated meat and seafood, per year", "Частные инвестиции в клеточное мясо и морепродукты, за год"),
               T("USD million; linear scale from 0", "млн $; линейная шкала от 0"), inv),
             P(1, T("Cumulative investment", "Накопленные инвестиции"), T("USD billion; a total, not a yearly figure", "млрд $; сумма, а не годовая цифра"), cum)],
            [P(1, T("Companies dedicated to cultivated meat", "Компании в сфере клеточного мяса"),
               T("number of companies; linear scale from 0", "число компаний; линейная шкала от 0"), comp),
             P(1, T("Cleared to sell vs selling consistently", "Разрешение на продажу и устойчивые продажи"),
               T("number of companies; linear scale from 0", "число компаний; линейная шкала от 0"), clr),
             P(1, T("US states with sales bans", "Штаты США с запретом продаж"), T("number of states", "число штатов"), ban)],
            [P(2, T("Approvals and reviews, by jurisdiction", "Одобрения и экспертизы по юрисдикциям"),
               T("text as printed in the source; counts and dates, no common scale", "текст как в источнике; числа и даты, общей шкалы нет"), apv),
             P(1, T("Modelled production cost", "Модельная себестоимость"),
               T("models, not observed prices; USD per kg and USD per lb are not converted", "модели, а не наблюдаемые цены; $/кг и $/фунт не пересчитаны"), cost)]]
    take = T("Private investment %s %s, from %s in %s to %s in %s (D01), and the company count went from %s to %s; "
             "%s companies are cleared to sell and %s sell consistently. Modelled production cost: %s (%s) and %s (%s).",
             "Частные инвестиции %s на %s: с %s в %s до %s в %s (D01); число компаний изменилось с %s до %s; "
             "разрешение на продажу есть у %s компаний, устойчиво продают %s. Модельная себестоимость: %s (%s) и %s (%s).") % (
        (delta_word(d01["value"], lang, ("rose", "выросли"), ("fell", "снизились")),
         pct(str(abs(float(d01["value"]))), lang)) + (
            fmt_row(g("R1-002"), lang), g("R1-002")["period"], fmt_row(g("R1-001"), lang), g("R1-001")["period"],
            fnum(g("R1-006")["value"], lang), fnum(g("R1-005")["value"], lang),
            fnum(g("R1-007")["value"], lang), fnum(g("R1-008")["value"], lang),
            fmt_row(r47, lang), r47["status"], fmt_row(r48, lang), r48["status"]))
    status = stat_line("Status - by row status: ", "Статус - по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang, [der_note(["D01"], lang)])
    c, ctx, cap = figure_frame(lang, T("Cultivated meat: investment, approvals, cost", "Клеточное мясо: инвестиции, допуск, затраты"),
                               T("Each panel has its own unit and its own scale", "У каждой панели своя единица и своя шкала"),
                               T("SOURCED FIGURES", "ЦИФРЫ ИЗ ИСТОЧНИКОВ"), take, GOLD, rows, ctx, status)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
# 8c. wound care
def fig_wound(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    seg = sorted([bar_item(ctx, rid, lang) for rid in ("R6-008", "R6-013", "R6-015")], key=lambda b: -b["val"])
    cmp_ = []
    d33, d34 = g("D33"), g("D34")
    for rev, gd, d in (("R6-018", "R6-019", d33), ("R6-020", "R6-021", d34)):
        a = bar_item(ctx, rev, lang, sub_extra="")
        gr = g(gd)
        b = dict(t="bar", label=T("%s: 2026 guidance", "%s: прогноз на 2026") % gr["entity"],
                 sub="%s · %s · %s" % (gd, period(gr["period"], lang).split(" (")[0], sword(gr["status"], lang)),
                 val=float(gr["value_high"]), lo=float(gr["value_low"]),
                 txt=money_range(gr["value_low"], gr["value_high"], gr["unit"], lang), kind="range",
                 note=T("Guidance midpoint vs 2025: %s (%s)", "Середина прогноза к 2025: %s (%s)") % (pct(d["value"], lang, True), d["id"]))
        cmp_ += [a, b]
    med = g("R6-023")
    medi = [dict(t="num", label=T("Medicare Part B spending on skin substitutes", "Расходы Medicare Part B на кожные заменители"),
                 txt=fmt_row(med, lang), sub="R6-023 · %s · %s" % (period(med["period"], lang), sword(med["status"], lang)))]
    # round 2: Moelnlycke (EUR), Coloplast (DKK), agency estimates (USD billion), Coloplast's own market estimate (DKK billion)
    molnlycke = [bar_item(ctx, "R11-023", lang, label=T("Wound Care business area", "Бизнес-направление Wound Care"), kind="solid"),
                 bar_item(ctx, "R11-024", lang, label=T("Group total", "Группа в целом"), kind="solid")]
    d72 = g("D72")
    molnlycke[0]["note"] = T("Wound Care share of group revenue: %s (%s)", "Доля Wound Care в выручке группы: %s (%s)") % (pct(d72["value"], lang), "D72")
    coloplast = [bar_item(ctx, "R11-028", lang, label=T("Wound & Tissue Repair, total", "Wound & Tissue Repair, всего"), kind="solid"),
                 bar_item(ctx, "R11-026", lang, label=T("Advanced Wound Dressings", "Advanced Wound Dressings"), kind="solid"),
                 bar_item(ctx, "R11-027", lang, label=T("Biologics (incl. Kerecis)", "Biologics (включая Kerecis)"), kind="solid")]
    agency = sorted([bar_item(ctx, rid, lang, label=g(rid)["entity"], kind="solid") for rid in ("R11-015", "R11-018", "R11-021")],
                    key=lambda b: -b["val"])
    r22 = g("R11-022")
    m22 = re.search(r"(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)", r22["value_text"])
    if not m22:
        raise SystemExit("R11-022: cannot read the range from value_text %r" % r22["value_text"])
    lo22, hi22 = m22.groups()
    own_est = [dict(t="bar", label=T("Coloplast: its own estimate of the global market", "Coloplast: собственная оценка мирового рынка"),
                    sub=sub_of(r22, lang), val=float(hi22), lo=float(lo22), txt=money_range(lo22, hi22, r22["unit"], lang), kind="range")]
    note = [dict(t="note", s=T("Company segments are not a market total. The segment figures come from different companies and "
                               "definitions, in three currencies (USD, EUR, DKK) that are not converted; the guidance panel is company revenue; "
                               "Medicare spending is a payer budget; agency figures are estimates for different years. "
                               "No panel adds up to the size of the wound-care market, and none is summed with another.",
                               "Сегменты компаний - не размер рынка. Цифры сегментов относятся к разным компаниям и определениям, "
                               "в трёх валютах (USD, EUR, DKK), которые не пересчитаны; панель прогнозов - выручка компаний; "
                               "расходы Medicare - бюджет плательщика; цифры агентств - оценки на разные годы. "
                               "Ни одна панель не даёт размер рынка ухода за ранами, и панели не суммируются."), col=GOLD, w=700)]
    P = lambda wt, title, unit, items, col=LINE: dict(wt=wt, title=title, unit=unit, items=items, vmax=vmax_of(items), col=col)
    rows = [[P(1, T("Segment revenue of the leaders", "Выручка сегментов лидеров"),
               T("USD million; linear scale from 0; segment of each company", "млн $; линейная шкала от 0; сегмент каждой компании"), seg),
             P(1, T("Company revenue and its own guidance", "Выручка компаний и их собственный прогноз"),
               T("USD million; whole-company revenue; own scale", "млн $; выручка компании целиком; своя шкала"), cmp_)],
            [P(1, T("Mölnlycke: segment and group revenue", "Mölnlycke: сегмент и группа"),
               T("EUR million; own scale; not converted", "млн €; своя шкала; не пересчитано"), molnlycke),
             P(1, T("Coloplast: wound-care segments", "Coloplast: сегменты по уходу за ранами"),
               T("DKK million; own scale; not converted", "млн DKK; своя шкала; не пересчитано"), coloplast),
             P(1, T("Medicare spending on skin substitutes", "Расходы Medicare на кожные заменители"),
               T("USD billion; a payer budget, a different basis", "млрд $; бюджет плательщика, другая основа"), medi)],
            [P(1, T("Agency estimates of the advanced wound-care market", "Оценки агентств: рынок современных перевязочных средств"),
               T("USD billion; estimates for 2024 and 2025; own scale", "млрд $; оценки на 2024 и 2025 год; своя шкала"), agency),
             P(1, T("Coloplast's own market estimate", "Собственная оценка рынка у Coloplast"),
               T("DKK billion; an estimate by a company; own scale", "млрд DKK; оценка компании; своя шкала"), own_est),
             P(1, T("How to read this figure", "Как читать этот рисунок"), T("scope", "границы"), note, GOLD)]]
    ag_lo, ag_hi = min(agency, key=lambda b: b["val"]), max(agency, key=lambda b: b["val"])
    take = T("Segment revenue: %s %s, %s %s, %s %s; the midpoint of Organogenesis's own 2026 guidance is %s below its 2025 revenue, MiMedx's %s (%s, %s); "
             "agencies put the advanced wound-care market at %s to %s - segments and estimates, not a market total.",
             "Выручка сегментов: %s %s, %s %s, %s %s; середина собственного прогноза Organogenesis на 2026 год на %s ниже выручки 2025 года, у MiMedx - на %s (%s, %s); "
             "агентства оценивают рынок современных перевязочных средств от %s до %s - это сегменты и оценки, а не размер рынка.") % (
        seg[0]["label"], seg[0]["txt"], seg[1]["label"], seg[1]["txt"], seg[2]["label"], seg[2]["txt"],
        pct(str(abs(float(d33["value"]))), lang), pct(str(abs(float(d34["value"]))), lang), "D33", "D34", ag_lo["txt"], ag_hi["txt"])
    status = stat_line("Status - by row status: ", "Статус - по статусу строк: ", [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [der_note(["D33", "D34", "D72"], lang)])
    return figure_frame(lang, T("Wound care: leaders' revenue and Medicare spending", "Уход за ранами: выручка лидеров и расходы Medicare"),
                        T("Company segments, estimates and a payer budget; not a market total", "Сегменты, оценки и бюджет плательщика; не размер рынка"),
                        T("NOT A MARKET TOTAL", "НЕ РАЗМЕР РЫНКА"), take, GOLD, rows, ctx, status)


# ---------------------------------------------------------------------------------------------------
# 8d. scholarly publishing
def fig_scholarly(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    d39, d40 = g("D39"), g("D40")
    r55, r56 = g("R7-055"), g("R7-056")
    share = [dict(t="share", label=T("Journals indexed in DOAJ that charge no APC", "Журналы в DOAJ без платы за публикацию (APC)"),
                  sub="R7-056 / R7-055 · %s · %s" % (period(r55["period"], lang), sword(r55["status"], lang)),
                  part=float(r56["value"]), total=float(r55["value"]),
                  txt=T("%s of %s journals = %s (D39)", "%s из %s журналов = %s (D39)") % (
                      fnum(r56["value"], lang, 0), fnum(r55["value"], lang, 0), pct(d39["value"], lang)))]
    usd = sorted([bar_item(ctx, rid, lang, subj=None) for rid in ("R7-057", "R7-058")], key=lambda b: -b["val"])
    for b in usd:                      # label: publisher / journal, sub: what the price is
        r = FIG[b["sub"].split(" · ")[0]]
        b["sub"] = "%s · %s · %s · %s" % (cap1(reg_text(r["id"], "metric", lang)), r["id"], per_short(r["period"], lang), sword(r["status"], lang))
    r59 = g("R7-059")
    chf = [dict(t="num", label=r59["entity"], txt=fmt_row(r59, lang),
                sub="%s · R7-059 · %s · %s" % (cap1(reg_text("R7-059", "metric", lang)), per_short(r59["period"], lang), sword(r59["status"], lang)))]
    r69, r70 = g("R7-069"), g("R7-070")
    eur = [dict(t="num", label=cap1(period_free(d40, lang)), txt=T("€%s", "%s €") % fnum(d40["value"], lang, 0),
                sub=T("D40 = R7-070 / R7-069 · %s payments, %s articles · VERIFIED", "D40 = R7-070 / R7-069 · платежи %s, статей %s · VERIFIED") % (
                    money(fnum(float(r70["value"]) / 1e6, "en", 0).replace(",", ""), "EUR million", lang), fnum(r69["value"], lang, 0)))]
    rev = []
    for rid in ("R7-047", "R7-051", "R7-060"):
        r = g(rid)
        rev.append(dict(t="num", label=cap1(r["entity"]), txt=fmt_row(r, lang),
                        sub="%s · %s · %s · %s" % (cap1(reg_text(rid, "metric", lang)), rid, per_short(r["period"], lang), sword(r["status"], lang))))
    P = lambda wt, title, unit, items, col=LINE: dict(wt=wt, title=title, unit=unit, items=items, vmax=vmax_of(items), col=col)
    note = [dict(t="note", s=T("Prices and revenues are different things, and the currencies differ (USD, CHF, EUR, GBP). "
                               "Nothing here is converted, summed or drawn on a shared scale; the segments are defined differently and "
                               "end in different fiscal years.",
                               "Цены и выручка - разные величины, и валюты разные (USD, CHF, EUR, GBP). "
                               "Ничего не пересчитано, не суммировано и не нарисовано на общей шкале; сегменты определены по-разному "
                               "и заканчиваются в разные финансовые годы."), col=GOLD, w=700)]
    rows = [[P(1, T("Journals with no publication fee", "Журналы без платы за публикацию"), T("share of journals; full bar = all indexed journals", "доля журналов; полный столбец - все журналы в индексе"), share),
             P(1, T("APC price, USD", "Цена APC, долл. США"), T("USD per article; linear scale from 0", "долл. США за статью; линейная шкала от 0"), usd)],
            [P(1, T("APC price, CHF", "Цена APC, швейц. франки"), T("CHF per article; one journal's list price", "CHF за статью; прайс одного журнала"), chf),
             P(1, T("Average APC actually paid, EUR", "Средний фактически уплаченный APC, евро"), T("EUR per article; institutions reporting to OpenAPC", "евро за статью; организации, сообщающие в OpenAPC"), eur),
             P(1, T("Publisher segment revenue, GBP", "Выручка издательского сегмента, фунты"), T("GBP million; one segment, one fiscal year", "млн £; один сегмент, один финансовый год"), rev[:1])],
            [P(1, T("Publisher segment revenue, EUR", "Выручка издательского сегмента, евро"), T("EUR million; one segment, one fiscal year", "млн €; один сегмент, один финансовый год"), rev[1:2]),
             P(1, T("Publisher segment revenue, USD", "Выручка издательского сегмента, долл. США"), T("USD million; one segment, one fiscal year", "млн $; один сегмент, один финансовый год"), rev[2:]),
             P(1, T("How to read this figure", "Как читать этот рисунок"), T("scope", "границы"), note, GOLD)]]
    take = T("%s of DOAJ journals charge no APC (D39); the average APC actually paid in OpenAPC is %s (D40); USD APC prices in the sources run from %s to %s.",
             "%s журналов DOAJ не берут APC (D39); средний фактически уплаченный APC в OpenAPC - %s (D40); цены APC в долларах в источниках - от %s до %s.") % (
        pct(d39["value"], lang), eur[0]["txt"], usd[-1]["txt"], usd[0]["txt"])
    status = stat_line("Status - ", "Статус - ", [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [der_note(["D39", "D40"], lang)])
    return figure_frame(lang, T("Scholarly publishing: fees, prices and publisher revenue", "Научное издательство: APC, цены, выручка"),
                        T("Panels by unit and currency; nothing is converted or summed", "Панели по единицам и валютам; ничего не пересчитано"),
                        sword("VERIFIED", lang), take, GOLD, rows, ctx, status)


def period_free(d, lang):
    return d["label_en" if lang == "en" else "label_ru"]


# ---------------------------------------------------------------------------------------------------
# 8e. defence R&D on a log axis
def fig_defense(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    to_m = {"USD billion": 1000.0, "USD million": 1.0}
    pts = []
    for rid in ("R6-001", "R6-002", "R6-003", "R6-004", "R6-005", "R6-006", "R11-005", "R11-006", "R11-007", "R11-008", "R11-013"):
        r = g(rid)
        pts.append(dict(id=rid, kind="src", m=float(r["value"]) * to_m[r["unit"]], label=r["entity"], txt=fmt_row(r, lang),
                        sub=metric_period(rid, r, lang), st=r["status"]))
    d29, c17 = g("D29"), g("C17")
    pts.append(dict(id="D29", kind="sum", m=float(d29["value"]) * to_m[d29["unit"]], label=T("AAWSAP, sum of two fiscal years", "AAWSAP, сумма двух финансовых лет"),
                    txt=money(d29["value"], d29["unit"], lang), sub=T("R6-005 + R6-006 · a total of two single-year amounts", "R6-005 + R6-006 · сумма двух разовых годовых сумм"),
                    st="SECONDARY"))
    pts.append(dict(id="C17", kind="claim", m=float(c17["value"]) * to_m["USD million"], label=T("Repository claim: DoD reverse-engineering spend", "Заявление репозитория: расходы DoD на реверс-инжиниринг"),
                    txt=money(c17["value"], "USD million", lang, True), sub=T("C17 · per year, per technology line", "C17 · в год, на одну технологическую линию"),
                    st="REPOSITORY CLAIM"))
    r7 = g("R6-007")
    pts.sort(key=lambda p: -p["m"])
    if float(c17["value"]) <= max(float(g(i)["value"]) for i in ("R6-005", "R6-006")) or float(c17["value"]) <= float(d29["value"]):
        raise SystemExit("the takeaway sentence about C17 no longer holds")
    note = T("Not on the axis: NATO DIANA (R6-007), %s: %s companies selected - a count, not a budget.",
             "Не на оси: NATO DIANA (R6-007), %s: отобрано компаний - %s; это количество, а не бюджет.") % (
        period(r7["period"], lang).split(" (")[0], fnum(r7["value"], lang, 0))
    lo_dec = math.log10(min(p["m"] for p in pts)) - 0.35
    hi_dec = math.log10(max(p["m"] for p in pts)) + 0.3
    take = T("Budget lines span %s orders of magnitude on this log axis: from %s (%s) to %s (%s); the %s claim C17 sits above every documented AAWSAP amount.",
             "Бюджетные строки охватывают %s порядка на логарифмической оси: от %s (%s) до %s (%s); заявление C17 (%s) выше любой документированной суммы AAWSAP.") % (
        fnum(math.log10(pts[0]["m"] / pts[-1]["m"]), lang, 1), pts[-1]["txt"], pts[-1]["id"], pts[0]["txt"], pts[0]["id"], c17_txt(lang, c17))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    px0, px1 = 450, 930
    X = lambda m: px0 + (math.log10(m) - lo_dec) / (hi_dec - lo_dec) * (px1 - px0)
    LW = 400
    EH = 24 + 21 + 21 + 14
    hts = [10 + 20 * len(wrap(p["label"], FS_SMALL, LW, True)) + 20 * len(wrap(p["sub"], FS_MIN, LW)) + 8 for p in pts]
    y_leg = 96 + th + 14
    ytop = y_leg + 40
    ybot = ytop + sum(hts)
    nh = block_h(note, W - 48, FS_MIN)
    # round 2: the SBIR/STTR ownership rule (key entry fact), award limits per award, euro lines (never put on the USD axis)
    r3, r4 = g("R11-003"), g("R11-004")
    rule_lines = []
    for rr in (r3, r4):
        rule_lines.append((cap1(reg_text(rr["id"], "metric", lang)) + " · " + sub_of(rr, lang), True))
        rule_lines.append(("“%s”" % rr["value_text"].strip(), False))
    rule_h = 52 + sum(block_h(t_, W - 76, FS_SMALL if b_ else FS_BODY, 700 if b_ else 400, 20 if b_ else 22) + 4 for t_, b_ in rule_lines) + 6
    r1_, r2_ = g("R11-001"), g("R11-002")
    d74 = g("D74")
    limits = [bar_item(ctx, "R11-002", lang, label=T("Phase II", "Фаза II"), kind="solid"),
              bar_item(ctx, "R11-001", lang, label=T("Phase I", "Фаза I"), kind="solid")]
    limits[0]["note"] = T("Phase I + Phase II = %s (D74)", "Фаза I + фаза II = %s (D74)") % money(d74["value"], d74["unit"], lang)
    eur = [num_item(ctx, "R11-011", lang, label=T("European Defence Fund, 2026 earmark", "Европейский оборонный фонд, резерв 2026"), sub=sub_of(g("R11-011"), lang)),
           num_item(ctx, "R11-009", lang, label=T("NATO DIANA, contract per selected innovator", "NATO DIANA, контракт на одного инноватора"), sub=sub_of(g("R11-009"), lang)),
           num_item(ctx, "R11-010", lang, label=T("NATO DIANA, Phase 2, up to", "NATO DIANA, фаза 2, до"), sub=sub_of(g("R11-010"), lang))]
    Pn = lambda title, unit, items: dict(wt=1, title=title, unit=unit, items=items, vmax=vmax_of(items))
    prow = [[Pn(T("SBIR/STTR award limits, per award", "Лимиты грантов SBIR/STTR, на один грант"),
                T("USD; a cap per award, not a budget; own scale from 0", "$; предел на один грант, а не бюджет; своя шкала от 0"), limits),
             Pn(T("European lines, in euro", "Европейские строки, в евро"),
                T("EUR; not converted, not on the USD axis", "€; не пересчитано, не на оси в долларах"), eur)]]
    pplan = plan_rows(prow)
    y_rule = 96 + th + 14
    ytop += rule_h + 28
    ybot += rule_h + 28
    y_leg += rule_h + 28
    y_pan = ybot + 80 + nh + 12
    ch = y_pan + rows_height(pplan)
    cap, status = captions(ctx, lang)
    status = stat_line("Status - per row, the marker shape and the word: ", "Статус - у каждой строки форма маркера и слово: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [der_note(["D29"], lang), T("C17: REPOSITORY CLAIM, hollow dashed", "C17: REPOSITORY CLAIM, пунктирный контур")])
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Defence and related budget lines on a logarithmic axis: ", "Оборонные и смежные бюджетные строки на логарифмической оси: ") + "; ".join(
        "%s %s (%s, %s)" % (p["label"], p["txt"], p["id"], p["st"]) for p in pts) + ". " + take
    c = make_canvas(H, T("Defence R&D: budget lines on a log axis", "Оборонные НИОКР: бюджеты, лог. шкала"),
                    T("USD, logarithmic axis: each gridline is 10 times the previous", "Логарифмическая ось: линия сетки = в 10 раз больше предыдущей"),
                    T("LOG AXIS", "ЛОГ. ШКАЛА"), desc)
    banner(c, 106, take, GOLD)
    # key entry fact: ownership rule
    c.panel(24, y_rule, W - 48, rule_h, None, GOLD)
    put(c, 44, y_rule + 30, T("KEY ENTRY FACT FOR US SMALL-BUSINESS DEFENCE R&D MONEY", "КЛЮЧЕВОЙ ФАКТ О ДОПУСКЕ К ОБОРОННЫМ НИОКР ДЛЯ МАЛОГО БИЗНЕСА США"), FS_KICKER, GOLD, "start", 800, box=W - 88, spacing=0.4)
    yy = y_rule + 56
    for t_, b_ in rule_lines:
        yy = lines_put(c, 44, yy, t_, W - 76, FS_SMALL if b_ else FS_BODY, MUTED if b_ else INK, 700 if b_ else 400, 20 if b_ else 22) + 4
    # legend
    lx = 24
    for shp, col, hol, lab in (("circle", GREEN, False, sword("VERIFIED", lang)), ("square", AMBER, False, sword("SECONDARY", lang)),
                               ("diamond", AMBER, True, T("sum of SECONDARY rows", "сумма строк SECONDARY"))):
        c.add(glyph(shp, lx + 8, y_leg - 5, col, 6, hol))
        put(c, lx + 24, y_leg, lab, FS_SMALL, INK, box=300)
        lx += 24 + text_width(lab, FS_SMALL) + 30
    rect(c, lx, y_leg - 15, 16, 16, AMBER, 0.14, AMBER, 2, 3, "4 3")
    put(c, lx + 24, y_leg, T("repository claim (hollow, dashed)", "заявление репозитория (контур, пунктир)"), FS_SMALL, INK, box=W - 24 - lx - 24)
    d = math.ceil(lo_dec)
    while d <= hi_dec:
        gx = X(10 ** d)
        line(c, gx, ytop - 6, gx, ybot, LINE, 1, 0.6)
        v = 10 ** d
        tl = money(fnum(v / 1000.0, "en", 0), "USD billion", lang) if v >= 1000 else money(fnum(v, "en", 0), "USD million", lang)
        put(c, gx, ybot + 24, tl, FS_MIN, MUTED, "middle", box=110)
        d += 1
    put(c, px0, ybot + 50, T("logarithmic axis, USD", "логарифмическая ось, долл. США"), FS_MIN, MUTED, box=400)
    y = ytop
    for k, (p, h) in enumerate(zip(pts, hts)):
        if k % 2 == 0:
            rect(c, 20, y - 2, W - 40, h, "#ffffff", 0.035, rx=4)
        yy = y + 22
        for ln in wrap(p["label"], FS_SMALL, LW, True):
            put(c, 36, yy, ln, FS_SMALL, INK, "start", 700, box=LW)
            yy += 20
        for ln in wrap(p["sub"], FS_MIN, LW):
            put(c, 36, yy, ln, FS_MIN, MUTED, box=LW)
            yy += 20
        cy = y + h / 2 - 1
        xv = X(p["m"])
        line(c, px0, cy, xv, cy, LINE, 1, 0.5, "2 4")
        col = GREEN if p["st"] == "VERIFIED" else AMBER
        if p["kind"] == "claim":
            rect(c, xv - 8, cy - 8, 16, 16, AMBER, 0.14, AMBER, 2, 3, "4 3")
            lab = "%s · %s" % (p["txt"], p["st"])
            put(c, xv + 16, cy + 5, lab, FS_SMALL, AMBER, "start", 700, box=W - 24 - xv - 16)
        else:
            c.add(glyph("diamond" if p["kind"] == "sum" else "circle" if p["st"] == "VERIFIED" else "square", xv, cy, col, 7, p["kind"] == "sum"))
            put(c, xv + 16, cy + 5, "%s · %s" % (p["txt"], p["st"]), FS_SMALL, col, "start", 700, box=W - 24 - xv - 16)
        y += h
    lines_put(c, 24, ybot + 80, note, W - 48, FS_MIN, MUTED)
    draw_rows(c, y_pan, prow, pplan)
    draw_footer(c, ch, fl)
    return c, ctx, cap


def metric_period(rid, r, lang):
    """'metric · period', the period left out when the metric already names it ('... enacted FY2025 · FY2025')."""
    m, p = cap1(reg_text(rid, "metric", lang)), per_short(r["period"], lang)
    return m if p.replace(NB, " ").lower() in m.replace(NB, " ").lower() else "%s · %s" % (m, p)


def c17_txt(lang, c17):
    return money(c17["value"], "USD million", lang, True)


# ---------------------------------------------------------------------------------------------------
# 8f. wearables: prices vs revenues
def fig_wearables(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    mk = "cognitive_wearables_crystals"
    # rows of the browser round (R17 and later) are not drawn here yet: this figure is rebuilt with the round-3 texts
    prices = [r for r in FIG.values() if r["market_id"] == mk and r["basis"] == "price"
              and int(r["id"].split("-")[0][1:]) <= 16]
    if not prices:
        raise SystemExit("no price rows in %s" % mk)
    monthly = [r for r in prices if r["unit"].endswith(" per month")]
    crystal = [r for r in prices if "crystal" in r["entity"].lower() and r not in monthly]
    devices = [r for r in prices if r not in monthly and r not in crystal]
    for r in devices + crystal:
        if r["unit"] != "USD":
            raise SystemExit("price row %s is in %s, not USD: it needs its own panel" % (r["id"], r["unit"]))
    c09, d28, oura = g("C09"), g("D28"), g("R5-032")
    d66, d67 = g("D66"), g("D67")

    def hb(r, label=None):
        g(r["id"])
        return dict(t="hbar", label=label or r["entity"], sub=sub_of(r, lang, True, 220), val=float(r["value"]), txt=fmt_row(r, lang), kind="solid")
    claim_sub = T("C09 · stated unit price · REPOSITORY CLAIM · %s the Oura Ring 5 price (D28), %s the Sens.ai headset (D66), %s Healy Pro 'From' (D67)",
                  "C09 · заявленная цена единицы · REPOSITORY CLAIM · %s от цены Oura Ring 5 (D28), %s от Sens.ai (D66), %s от Healy Pro «От» (D67)") % (
        times(d28["value"], lang), times(d66["value"], lang), times(d67["value"], lang))
    claim_item = dict(t="hbar", label=T("Repository claim: DAAT Crystal price", "Заявление репозитория: цена DAAT Crystal"),
                      sub=claim_sub, val=float(c09["value"]), txt=plain_money(float(c09["value"]), "$", lang), kind="hollow")
    dev_items = sorted([hb(r) for r in devices] + [claim_item], key=lambda b: -b["val"])
    cry_items = sorted([hb(r) for r in crystal] + [dict(claim_item, sub=T("C09 · stated unit price · REPOSITORY CLAIM", "C09 · заявленная цена единицы · REPOSITORY CLAIM"))],
                       key=lambda b: -b["val"])
    mon_items = [num_item(ctx, r["id"], lang, label=r["entity"], sub=sub_of(r, lang, True)) for r in monthly]
    garmin = []
    for rid in ("R5-027", "R5-028"):
        r = g(rid)
        garmin.append(dict(t="bar", label=cap1(reg_text(rid, "metric", lang)),
                           sub="%s · %s · %s" % (rid, per_short(r["period"], lang), sword(r["status"], lang)),
                           val=float(rdisp(r["value"])), txt=fmt_row(r, lang), kind="solid"))
    garmin = garmin[::-1]
    r29 = g("R5-029")
    garmin[-1]["note"] = T("Growth FY2025 vs FY2024: %s (R5-029)", "Рост 2025 ф. г. к 2024 ф. г.: %s (R5-029)") % pct(r29["value"], lang, True)
    d64, d65 = g("D64"), g("D65")
    o24, o25, o9 = g("R12-015"), g("R12-014"), g("R12-016")
    out = [bar_item(ctx, "R12-015", lang, label=T("Total revenue, fiscal 2024", "Выручка, фискальный 2024")),
           bar_item(ctx, "R12-014", lang, label=T("Total revenue, fiscal 2025", "Выручка, фискальный 2025")),
           bar_item(ctx, "R12-016", lang, label=T("Revenue, nine months only", "Выручка, только девять месяцев")),
           bar_item(ctx, "R12-017", lang, label=T("of which hardware, fiscal 2025", "из неё оборудование, фискальный 2025")),
           bar_item(ctx, "R12-018", lang, label=T("of which membership, fiscal 2025", "из неё подписка, фискальный 2025"))]
    out[1]["note"] = T("Growth fiscal 2025 vs 2024: %s (D64)", "Рост фискального 2025 к 2024: %s (D64)") % pct(d64["value"], lang, True)
    out[4]["note"] = T("Membership share of fiscal 2025 revenue: %s (D65)", "Доля подписки в выручке фискального 2025: %s (D65)") % pct(d65["value"], lang)
    ni = num_item(ctx, "R12-019", lang, label=T("Net income, nine months", "Чистая прибыль, девять месяцев"))
    note = [dict(t="note", s=T("Prices are per product in USD; revenue is a company figure in USD million. They are not drawn on one scale "
                               "and not divided by each other. D28, D66 and D67 compare only price tags; the products are not equivalent. "
                               "A monthly membership is a different unit from a purchase price and has its own panel.",
                               "Цены - за изделие в долларах; выручка - цифра компании в млн долларов. Они не нарисованы на одной шкале "
                               "и не делятся друг на друга. D28, D66 и D67 сравнивают только ценники; продукты не эквивалентны. "
                               "Месячная подписка - другая единица, не цена покупки; у неё своя панель."), col=GOLD, w=700)]
    P = lambda wt, title, unit, items, col=LINE: dict(wt=wt, title=title, unit=unit, items=items, vmax=vmax_of(items), col=col)
    rows = [[P(1, T("Price of a device or product", "Цена устройства или изделия"),
               T("USD per unit; linear scale from 0; hollow dashed = repository's stated price", "долл. США за единицу; линейная шкала от 0; контур с пунктиром - заявленная репозиторием цена"), dev_items)],
            [P(2, T("Oura revenue", "Выручка Oura"), T("USD million; Oura Inc., from its filing; periods differ, see each row; own scale", "млн $; Oura Inc., по её отчётности; периоды разные, см. строки; своя шкала"), out + [ni]),
             P(1, T("Garmin Fitness segment revenue", "Выручка сегмента Fitness у Garmin"), T("USD million; one company segment; own scale", "млн $; сегмент одной компании; своя шкала"), garmin)],
            [P(2, T("Price of a crystal", "Цена кристалла"), T("USD per piece; online dealer list prices; own scale", "долл. США за штуку; прайс онлайн-дилера; своя шкала"), cry_items),
             P(1, T("Monthly membership", "Месячная подписка"), T("USD per month; a different unit from the prices above", "долл. США в месяц; другая единица, чем цены выше"), mon_items),
             P(1, T("How to read this figure", "Как читать этот рисунок"), T("scope", "границы"), note, GOLD)]]
    solid = [b for b in dev_items if b["kind"] == "solid"]
    cheapest, dearest = min(solid, key=lambda b: b["val"]), max(solid, key=lambda b: b["val"])
    take = T("The repository states a DAAT Crystal price of %s: %s the Oura Ring 5 price of %s (D28), %s the Sens.ai headset (D66) and %s Healy Pro's 'From' price (D67); "
             "device price tags run from %s to %s, crystal list prices from %s to %s.",
             "Репозиторий называет цену DAAT Crystal %s: это %s от цены Oura Ring 5, %s (D28), %s от Sens.ai (D66) и %s от цены Healy Pro «От» (D67); "
             "ценники устройств - от %s до %s, прайс кристаллов - от %s до %s.") % (
        plain_money(float(c09["value"]), "$", lang), times(d28["value"], lang), fmt_row(oura, lang), times(d66["value"], lang), times(d67["value"], lang),
        cheapest["txt"], dearest["txt"], min((b for b in cry_items if b["kind"] == "solid"), key=lambda b: b["val"])["txt"],
        max((b for b in cry_items if b["kind"] == "solid"), key=lambda b: b["val"])["txt"])
    status = stat_line("Status - ", "Статус - ", [i for i in ctx.ids if FIG_ID.match(i)], lang,
                       [T("C09: REPOSITORY CLAIM (owner-stated)", "C09: REPOSITORY CLAIM (названо владельцем)"),
                        T("D28, D66, D67: derived from C09 and a price row", "D28, D66, D67: расчёт по C09 и строке цены"), der_note(["D64", "D65"], lang)])
    return figure_frame(lang, T("Wearables: price tags and the DAAT Crystal claim", "Носимые устройства: ценники и цена DAAT Crystal"),
                        T("Prices and revenues in separate panels; never one scale", "Цены и выручка в отдельных панелях; общей шкалы нет"),
                        T("PRICES VS CLAIM", "ЦЕНЫ И ЗАЯВЛЕНИЕ"), take, GOLD, rows, ctx, status)


# ---------------------------------------------------------------------------------------------------
# 8g. target companies (two canvases)
HILITE = {"R1-P18": ("R1-G10", "promyc"), "R1-P01": ("R1-G11", "upside"), "R10-P01": ("R1-G11", "upside"), "R10-P04": ("R10-G05", "mosa"),
          "R2-P03": ("R2-G25", "algatech"), "R3-P01": ("R3-G20", "hansen"), "R5-P01": ("R5-G01", "cortical"), "R11-P13": ("R5-G01", "cortical"),
          "R5-P02": ("R5-G02", "koniku"), "R11-P14": ("R5-G02", "koniku"), "R6-P01": ("R11-G03", "darpa"), "R11-P01": ("R11-G03", "darpa"),
          "R2-P01": (None, None), "R1-P11": (None, None), "R1-P14": (None, None)}
TM_TEXT = open(os.path.join(ROOT, "docs", "TARGET_MARKETS.md"), encoding="utf-8").read().lower()
LEGAL = re.compile(r"\b(group|corporation|inc\.?|ltd|llc|ag|s\.a\.|plc|a/s)\b", re.I)


def in_target_doc(name):
    """The company's name (before a bracket or a slash, legal suffixes dropped) occurs in docs/TARGET_MARKETS.md."""
    for cand in re.split(r" / |, | \(", name):
        cand = LEGAL.sub("", cand).strip(" ,.").lower()
        if len(cand) >= 4 and cand in TM_TEXT:
            return True
    return False


TARGET_ROWS = [p for p in PLY.values() if p["listed_in_target_markets"] == "yes" and in_target_doc(p["player"])]
FACT_W = 520
NAME_W = 270


def sentence_cuts(s, extra_comma=False):
    cuts = []
    for m in re.finditer(r"([;]|(?<=[A-Za-z0-9)])[.])\s+(?=\S)", s):
        before = s[:m.start()].split(" ")[-1]
        if m.group(0).startswith(".") and len(before) < 4 and not re.search(r"[0-9)]", before):
            continue
        cuts.append(m.start() + 1 if m.group(0)[0] == ";" else m.start() + 1)
    if extra_comma:
        cuts += [m.start() + 1 for m in re.finditer(r",\s", s)]
    return sorted(set(cuts))


def cut_end(s):
    """Drop a trailing ; or , and a sentence full stop (kept after an abbreviation such as 'г.'), then add the ellipsis."""
    s = s.rstrip(" ;,")
    if s.endswith("."):
        last = s[:-1].split(" ")[-1]
        if len(last) >= 4 or re.search(r"[0-9)]", last):
            s = s[:-1]
    return s + NB + "…"


def clip_fact(s, width, max_lines, size=FS_MIN, bold=False):
    """The register text whole when it fits, else cut at a sentence or clause boundary (never reworded)."""
    if len(wrap(s, size, width, bold)) <= max_lines:
        return s
    for comma in (False, True):
        ok = [k for k in sentence_cuts(s, comma) if len(wrap(cut_end(s[:k]), size, width, bold)) <= max_lines]
        if ok:
            return cut_end(s[:max(ok)])
    raise SystemExit("cannot cut at a clause boundary: %r" % s[:60])


def target_rows(ctx, lang):
    rows = []
    for p in TARGET_ROWS:
        ctx.g(p["id"])
        hl = HILITE.get(p["id"])
        tag = None
        if hl:
            gid, key = hl
            if gid:
                gp = ctx.g(gid)
                if gp["result"] not in ("CONTRADICTED", "UNCONFIRMED") or key not in gp["sought"].lower():
                    raise SystemExit("gap %s does not concern %s" % (gid, p["id"]))
                tag = "%s · %s" % (gp["result"], gid)
            else:
                tag = T_("state changed", "состояние изменилось", lang)
        fact = reg_text(p["id"], "fact", lang)
        rows.append(dict(p=p, hl=bool(hl), tag=tag, fact=clip_fact(fact, FACT_W, 4 if hl else 3)))
    return rows


def T_(en, ru, lang):
    return en if lang == "en" else ru


def tgt_h(x, lang):
    lines = max(len(wrap(x["fact"], FS_MIN, FACT_W)), len(wrap(x["p"]["player"], FS_SMALL, NAME_W, True)),
                2 + (len(wrap(x["tag"], FS_MIN, 250, True)) if x["tag"] else 0))
    return lines * 20 + 16


_SPLIT = {}


def target_split():
    """Market blocks divided into parts of similar height (the same split in EN and RU)."""
    if "parts" in _SPLIT:
        return _SPLIT["parts"]
    order = [r["market_id"] for r in REG]
    hs = {}
    for lg in LANGS:
        for x in target_rows(Ctx(), lg):
            hs.setdefault(x["p"]["market_id"], {}).setdefault(lg, 0)
            hs[x["p"]["market_id"]][lg] += tgt_h(x, lg)
    mk = [m for m in order if m in hs]
    bh = {m: 38 + max(hs[m].values()) for m in mk}
    n = max(1, math.ceil(sum(bh.values()) / TARGET_PART_MAX))
    parts, cur, tgt = [], [], sum(bh.values()) / n
    for m in mk:
        if cur and sum(bh[x] for x in cur) + bh[m] / 2 > tgt and len(parts) < n - 1:
            parts.append(cur)
            cur = []
        cur.append(m)
    parts.append(cur)
    _SPLIT["parts"] = parts
    return parts


TARGET_PART_MAX = 1700


def fig_targets(lang, part):
    T = tt(lang)
    ctx = Ctx()
    allrows = target_rows(ctx, lang)
    parts = target_split()
    mk = parts[part - 1]
    blocks = []
    for m in mk:
        rs = [x for x in allrows if x["p"]["market_id"] == m]
        blocks.append((m, rs, 38 + sum(tgt_h(x, lang) for x in rs)))
    mine = blocks
    own = [x for _, rs, _ in mine for x in rs]
    n_hl = sum(1 for x in allrows if x["hl"])
    cnt = Counter(x["p"]["status"] for x in allrows)
    n_co = len({x["p"]["player"] for x in allrows})
    take = T("%d register rows on %d companies named in TARGET_MARKETS; %d of the rows show a changed state or a contradicted or unconfirmed claim (gold). "
             "Row status: %s.",
             "%d строк реестра о %d компаниях, названных в TARGET_MARKETS; в %d строках - изменившееся состояние либо опровергнутое или неподтверждённое утверждение (золотом). "
             "Статус строк: %s.") % (len(allrows), n_co, n_hl, ", ".join("%s %d" % (sword(k, lang), cnt[k]) for k in ("VERIFIED", "SECONDARY", "UNKNOWN") if k in cnt))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_hdr = 96 + th + 26
    y_rows = y_hdr + 14
    ch = y_rows + sum(b[2] for b in mine) + 8
    sub_ctx = ctx_sub(ctx, own)
    cap, status = captions(sub_ctx, lang)
    status = stat_line("Status - row status of each company in MARKET_PLAYERS.csv: ", "Статус - статус строки каждой компании в MARKET_PLAYERS.csv: ",
                       [x["p"]["id"] for x in own], lang, [T("gold = state changed, or gap result CONTRADICTED / UNCONFIRMED", "золото = состояние изменилось либо результат пробела CONTRADICTED / UNCONFIRMED")])
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    N = len(parts)
    desc = T("Companies named in TARGET_MARKETS, part %d of %d: ", "Компании, названные в TARGET_MARKETS, часть %d из %d: ") % (part, N) + "; ".join(
        "%s (%s)%s" % (x["p"]["player"], sword(x["p"]["status"], lang), (" - " + x["tag"]) if x["tag"] else "") for x in own) + ". " + take
    c = make_canvas(H, T("Target companies: current state (%d of %d)", "Целевые компании: текущее состояние (%d из %d)") % (part, N),
                    T("Register fact per company; gold = changed or contradicted", "Факт реестра по компании; золото = изменилось или опровергнуто"),
                    T("TARGET COMPANIES", "ЦЕЛЕВЫЕ КОМПАНИИ"), desc)
    banner(c, 106, take, GOLD)
    put(c, 24, y_hdr, T("company", "компания"), FS_MIN, MUTED, box=200)
    put(c, 24 + NAME_W + 26, y_hdr, T("current state, as registered", "текущее состояние по реестру"), FS_MIN, MUTED, box=400)
    put(c, 24 + NAME_W + 26 + FACT_W + 26, y_hdr, T("row status", "статус строки"), FS_MIN, MUTED, box=250)
    y = y_rows
    for m, rs, bh in mine:
        put(c, 24, y + 24, "%s (%d)" % (rname(m, lang), len(rs)), FS_KICKER, TEAL, "start", 800, box=900)
        y += 38
        for k, x in enumerate(rs):
            h = tgt_h(x, lang)
            if x["hl"]:
                rect(c, 20, y - 4, W - 40, h, GOLD, 0.11, GOLD, 1.2, 4)
                rect(c, 20, y - 4, 5, h, GOLD, 1, "none", 1, 2)
            elif k % 2 == 0:
                rect(c, 20, y - 4, W - 40, h, "#ffffff", 0.035, rx=4)
            yy = y + 14
            for ln in wrap(x["p"]["player"], FS_SMALL, NAME_W, True):
                put(c, 36, yy, ln, FS_SMALL, GOLD if x["hl"] else INK, "start", 700, box=NAME_W)
                yy += 20
            yy = y + 14
            for ln in wrap(x["fact"], FS_MIN, FACT_W):
                put(c, 24 + NAME_W + 26, yy, ln, FS_MIN, INK, "start", 400, box=FACT_W)
                yy += 20
            sx = 24 + NAME_W + 26 + FACT_W + 26
            shp, col = stat_style(x["p"]["status"])
            c.add(glyph(shp, sx + 7, y + 8, col, 6))
            put(c, sx + 22, y + 14, sword(x["p"]["status"], lang), FS_MIN, col, "start", 700, box=W - 24 - sx - 22)
            put(c, sx + 22, y + 34, x["p"]["id"], FS_MIN, MUTED, "start", 400, box=W - 24 - sx - 22)
            if x["tag"]:
                yy = y + 54
                for ln in wrap(x["tag"], FS_MIN, W - 24 - sx, True):
                    put(c, sx, yy, ln, FS_MIN, GOLD, "start", 700, box=W - 24 - sx)
                    yy += 20
            y += h
    draw_footer(c, ch, fl)
    return c, sub_ctx, cap


class _SubCtx:
    def __init__(self, ids):
        self.ids = ids


def ctx_sub(ctx, own):
    """Ids actually drawn on this canvas: its companies, and the gap rows its gold rows cite."""
    ids = []
    for x in own:
        ids.append(x["p"]["id"])
        if x["hl"] and HILITE[x["p"]["id"]][0]:
            ids.append(HILITE[x["p"]["id"]][0])
    return _SubCtx(ids)


# ---------------------------------------------------------------------------------------------------
# 8h. gaps per market and verification verdicts
OTHER_COL = "#d9def5"
GAP_CLASSES = [("CONTRADICTED", GOLD), ("UNCONFIRMED", VIOLET), ("SECONDARY only", AMBER), ("NOT DISCLOSED", BLUE),
               ("UNKNOWN", MUTED), ("PARTLY CLOSED", TEAL), ("CLOSED", GREEN), ("other", OTHER_COL)]
VERDICTS = [("CONFIRMED", GREEN), ("CONFIRMED_WITH_CORRECTION", TEAL), ("NOT_PRIMARY", AMBER), ("SOURCE_UNREACHABLE", BLUE),
            ("SCOPE_MISMATCH", GOLD), ("QUOTE_NOT_FOUND", VIOLET)]
VIEW_ID = re.compile(r"R\d+-V\d+")


def gap_word(k, lang):
    """A gap result in the figure language: the status words stay, the English qualifiers are translated."""
    if lang == "en":
        return k
    return k.replace("SECONDARY only", "только SECONDARY").replace(" with caveat", " с оговоркой")


def gap_class(res):
    if res.startswith("CLOSED"):
        return "CLOSED"
    return res if res in [c for c, _ in GAP_CLASSES if c != "other"] else "other"


def fig_gaps(lang):
    T = tt(lang)
    ctx = Ctx()
    for i in GAP:
        ctx.g(i)
    per = {}
    for r in GAP.values():
        per.setdefault(r["market_id"], Counter())[gap_class(r["result"])] += 1
    tot = {m: sum(c.values()) for m, c in per.items()}
    nm = lambda m: T("all markets (cross-cutting claims)", "все рынки (сквозные заявления)") if m == "all" else rname(m, lang)
    order = sorted(tot, key=lambda m: (-tot[m], nm(m)))
    allc = Counter()
    for c_ in per.values():
        allc.update(c_)
    others = sorted({r["result"] for r in GAP.values() if gap_class(r["result"]) == "other"})
    # round-3 verdicts are not drawn here yet: this figure is rebuilt with the round-3 texts
    VL = [r for r in md.load("MARKET_VERIFICATION_LOG.csv") if not r["note"].startswith("[round 3]")]
    for r in VL:
        r["rnd"] = 2 if r["note"].startswith("[round 2]") else 1
        r["kind"] = "view" if VIEW_ID.match(r["id"]) else "fig"
        r["base"] = r["id"].split(" ")[0]
    groups = [(1, "fig"), (2, "fig"), (2, "view")]
    gc = {k: Counter(r["verdict"] for r in VL if (r["rnd"], r["kind"]) == k) for k in groups}
    gn = {k: sum(v.values()) for k, v in gc.items()}
    unknown_v = {r["verdict"] for r in VL} - {k for k, _ in VERDICTS}
    if unknown_v:
        raise SystemExit("new verdict classes: %s" % unknown_v)
    for r in VL:               # every verdict row points at a register row
        if r["base"] not in FIG and r["base"] not in VIEW and r["action"] != "removed from the register":
            raise SystemExit("verification row %s points at no register row" % r["id"])
    corr = Counter()
    for r in VL:
        if r["verdict"] == "CONFIRMED_WITH_CORRECTION" and "corrected:" in r["action"]:
            corr.update(x.strip() for x in r["action"].split("corrected:")[1].split(","))
    down = lambda v: sum(1 for r in VL if r["verdict"] == v and r["action"].startswith("downgraded"))
    removed = lambda v: [r["id"] for r in VL if r["verdict"] == v and r["action"].startswith("removed")]
    expl = {
        "CONFIRMED": T("value and quote found at the cited source; status kept", "значение и цитата найдены в указанном источнике; статус сохранён"),
        "CONFIRMED_WITH_CORRECTION": T("figure kept; a descriptive field was corrected, most often %s", "цифра сохранена; исправлено описательное поле, чаще всего %s") % ", ".join(
            "%s (%d)" % (k, n) for k, n in corr.most_common(3)),
        "NOT_PRIMARY": T("figure present, but the source is not primary: %d rows downgraded to SECONDARY", "цифра есть, но источник не первичный; строк понижено до SECONDARY: %d") % down("NOT_PRIMARY"),
        "SOURCE_UNREACHABLE": T("the source could not be opened or read; %d rows downgraded to SECONDARY, the others kept as they were", "источник не открылся или не читается; понижено до SECONDARY: %d, остальные без изменений") % down("SOURCE_UNREACHABLE"),
        "SCOPE_MISMATCH": T("the row did not match its source text: removed from the register (%s)", "строка не соответствовала тексту источника; исключено из реестра (%s)") % ", ".join(removed("SCOPE_MISMATCH")),
        "QUOTE_NOT_FOUND": T("the quoted sentence was not found in the source: removed from the register (%s)", "цитата в источнике не найдена; исключено из реестра (%s)") % ", ".join(removed("QUOTE_NOT_FOUND"))}
    n_fig = gn[(1, "fig")] + gn[(2, "fig")]
    ok = sum(gc[k]["CONFIRMED"] for k in groups)
    ok_fig = gc[(1, "fig")]["CONFIRMED"] + gc[(2, "fig")]["CONFIRMED"]
    ks = [k for k, _ in GAP_CLASSES if k != "other" and allc[k]]
    take = T("The gap register holds %d rows (%d markets plus cross-cutting claims): %s. Verification ran in two rounds: of %d figure checks %d were CONFIRMED and %d got another verdict; the %d checks of sourced positions are counted apart.",
             "В реестре пробелов %d строк (%d рынков и сквозные заявления): %s. Проверка шла в два раунда: из %d проверок цифр %d CONFIRMED, %d получили другой вердикт; %d проверок позиций из источников посчитаны отдельно.") % (
        len(GAP), len([m for m in per if m != "all"]), ", ".join("%s %d" % (gap_word(k, lang), allc[k]) for k in ks) + ((T(", other %d", ", прочее %d") % allc["other"]) if allc["other"] else ""),
        n_fig, ok_fig, n_fig - ok_fig, gn[(2, "view")])
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    RH = 23
    LX0, LW = 24, 720
    RX0 = 24 + LW + 12
    RW = W - 24 - RX0
    y0 = 96 + th + 16
    leg_lines = 2
    other_txt = T("other = %s", "прочее = %s") % ", ".join(gap_word(o, lang) for o in others) if others else ""
    leg_h = 24 * (leg_lines - 1) + (block_h(other_txt, LW - 36, FS_MIN) + 24 if others else 0) + 4
    left_h = 54 + leg_h + len(order) * RH + 14
    vrows_h = [24 + 3 * 22 + block_h(expl[k], RW - 2 * PAD, FS_MIN) + 14 for k, _ in VERDICTS]
    right_h = 54 + sum(vrows_h) + 10
    ph = max(left_h, right_h)
    ch = y0 + ph + 12
    used = sorted({FIG[r["base"]]["retrieved_date"] for r in VL if r["base"] in FIG} | {VIEW[r["base"]]["retrieved_date"] for r in VL if r["base"] in VIEW})
    cap = {"en": "Source: MARKET_GAPS.csv, rows %s (all %d); MARKET_VERIFICATION_LOG.csv, all %d verdict rows (two rounds); retrieved %s." % (idspan(list(GAP)), len(GAP), len(VL), fmt_dates(used, "en")),
           "ru": "Источник: MARKET_GAPS.csv, строки %s (все %d); MARKET_VERIFICATION_LOG.csv, все %d строк вердиктов (два раунда); получено %s." % (idspan(list(GAP)), len(GAP), len(VL), fmt_dates(used, "ru"))}
    status = T("Status - register bookkeeping, not market figures: gap rows counted by result; verification verdicts counted as logged.",
               "Статус - учёт по реестрам, а не рыночные цифры: пробелы сосчитаны по результату; вердикты проверки - как записаны в журнале.")
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Open gaps per market and verification verdicts. ", "Открытые пробелы по рынкам и вердикты проверки. ") + take + " " + "; ".join(
        "%s: %s" % (k, ", ".join("%s %d" % (v, gc[g_][v]) for v, _ in VERDICTS if gc[g_][v])) for k, g_ in (("round 1 figures", groups[0]), ("round 2 figures", groups[1]), ("round 2 positions", groups[2])))
    c = make_canvas(H, T("What is still unknown, and how figures were checked", "Что неизвестно и как проверялись цифры"),
                    T("Left: gap rows per market by result. Right: verdicts by round", "Слева: пробелы по рынкам. Справа: вердикты по раундам"),
                    T("GAPS AND CHECKS", "ПРОБЕЛЫ И ПРОВЕРКИ"), desc)
    banner(c, 106, take, GOLD)
    c.panel(LX0, y0, LW, ph, T("GAP ROWS PER MARKET, BY RESULT", "СТРОКИ ПРОБЕЛОВ ПО РЫНКАМ И РЕЗУЛЬТАТУ"))
    lx, ly = LX0 + 18, y0 + 54
    for k, col in GAP_CLASSES:
        if k == "other" and not others:
            continue
        lab = gap_word(k, lang) if k != "other" else T("other", "прочее")
        w_ = 22 + text_width(lab, FS_MIN) + 18
        if lx + w_ > LX0 + LW - 12:
            lx, ly = LX0 + 18, ly + 24
        rect(c, lx, ly - 12, 14, 14, col, 0.95, "none", 1, 2)
        put(c, lx + 20, ly, lab, FS_MIN, INK, box=LW)
        lx += w_
    if others:
        lines_put(c, LX0 + 18, ly + 24, other_txt, LW - 36, FS_MIN, MUTED)
    y = y0 + 54 + leg_h
    mx = max(tot.values())
    bx0, bmax = LX0 + 400, 240
    for k, m in enumerate(order):
        if k % 2 == 0:
            rect(c, LX0 + 6, y - 3, LW - 12, RH, "#ffffff", 0.035, rx=4)
        put(c, LX0 + 18, y + 14, short_name(nm(m), FS_MIN, 375), FS_MIN, INK, box=375)
        xx = bx0
        for cl, col in GAP_CLASSES:
            n_ = per[m][cl]
            if n_:
                w_ = n_ / mx * bmax
                rect(c, xx, y + 2, w_, 14, col, 0.95, "none", 1, 2)
                xx += w_
        put(c, xx + 8, y + 14, str(tot[m]), FS_MIN, INK, "start", 700, box=60)
        y += RH
    c.panel(RX0, y0, RW, ph, T("VERIFICATION VERDICTS (ROWS)", "ВЕРДИКТЫ ПРОВЕРКИ (СТРОК)"))
    y = y0 + 54
    glab = {(1, "fig"): T("round 1 · figures", "раунд 1 · цифры"), (2, "fig"): T("round 2 · figures", "раунд 2 · цифры"),
            (2, "view"): T("round 2 · positions", "раунд 2 · позиции")}
    vmx = max(max(v.values()) for v in gc.values())
    for (k, col), vh in zip(VERDICTS, vrows_h):
        put(c, RX0 + 18, y + 14, k, FS_SMALL, INK, "start", 700, box=RW - 36)
        yy = y + 24
        for gk in groups:
            n_ = gc[gk][k]
            put(c, RX0 + 18, yy + 15, glab[gk], FS_MIN, MUTED, box=150)
            bw = n_ / vmx * (RW - 36 - 160 - 50)
            if n_:
                rect(c, RX0 + 172, yy + 3, max(bw, 3), 14, col, 0.95, "none", 1, 3)
            put(c, RX0 + 172 + max(bw, 3 if n_ else 0) + 8, yy + 15, str(n_), FS_MIN, col if n_ else MUTED, "start", 800, box=50)
            yy += 22
        lines_put(c, RX0 + 18, yy + 14, expl[k], RW - 36, FS_MIN, MUTED)
        y += vh
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ---------------------------------------------------------------------------------------------------
# 9. round-2 figures: Russian market, company outcomes, regulatory gates, opposing views
def neg_money(r, lang):
    """A negative register amount as -£14.5 M (never inside the currency sign)."""
    v = float(r["value"])
    if v >= 0:
        return fmt_row(r, lang)
    return "-" + fmt_row(dict(r, value=r["value"].lstrip("-")), lang)


def range_of(r, lang, lo=None, hi=None):
    """A register range as one amount: from value_low / value_high, else from 'a-b' in value_text."""
    if r["value_low"] and r["value_high"]:
        lo, hi = r["value_low"], r["value_high"]
    else:
        m = re.search(r"(\d+(?:[.,]\d+)?)\s*[-–]\s*(\d+(?:[.,]\d+)?)", r["value_text"])
        if not m:
            raise SystemExit("%s: no range in value_text %r" % (r["id"], r["value_text"]))
        lo, hi = (x.replace(",", ".") for x in m.groups())
    return money_range(lo, hi, r["unit"], lang)


def fig_russian(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    d71 = g("D71")
    akar = sorted([dict(bar_item(ctx, rid, lang, label=cap1(reg_text(rid, "metric", lang)), subj=sub_of(g(rid), lang), kind="solid"), t="hbar")
                   for rid in ("R14-001", "R14-002", "R14-003", "R14-009", "R14-005")], key=lambda b: -b["val"])
    for b in akar:
        if b["sub"].startswith("R14-002"):
            b["txt"] = b["txt"]
    part = [num_item(ctx, "R14-007", lang, label=cap1(reg_text("R14-007", "metric", lang)), txt=range_of(g("R14-007"), lang), col=TEAL),
            num_item(ctx, "R14-008", lang, label=cap1(reg_text("R14-008", "metric", lang)), txt=range_of(g("R14-008"), lang), col=TEAL)]
    r4 = g("R14-004")
    over = ">" if re.match(r"(превысил|exceeded|more than|over)\b", r4["value_text"].strip().lower()) else ""
    tri = [num_item(ctx, "R14-004", lang, txt=over + fmt_row(r4, lang, False))]
    grow = [fact_item(ctx, "R14-006", lang, 3, pw((1, 1), 1), label=cap1(reg_text("R14-006", "metric", lang)))]
    sr_pct = [num_item(ctx, "R14-013", lang, label=cap1(reg_text("R14-013", "metric", lang))),
              num_item(ctx, "R14-014", lang, label=cap1(reg_text("R14-014", "metric", lang))),
              fact_item(ctx, "R14-019", lang, 2, pw((1, 1, 1), 2), label=cap1(reg_text("R14-019", "metric", lang)))]
    sr_q = [bar_item(ctx, "R14-010", lang, label=cap1(reg_text("R14-010", "metric", lang))),
            bar_item(ctx, "R14-012", lang, label=cap1(reg_text("R14-012", "metric", lang))),
            num_item(ctx, "R14-011", lang, label=cap1(reg_text("R14-011", "metric", lang)))]
    sr_co = sorted([bar_item(ctx, rid, lang, label=g(rid)["entity"]) for rid in ("R14-015", "R14-016", "R14-017", "R14-018")], key=lambda b: -b["val"])
    P = lambda wt, title, unit, items, col=LINE: dict(wt=wt, title=title, unit=unit, items=items, vmax=vmax_of(items), col=col)
    rows = [[P(3, T("AKAR: advertising volume in 2025", "АКАР: объём рекламы в 2025 году"),
               T("RUB billion; one year; linear scale from 0; the regional figure excludes Moscow", "млрд ₽; один год; линейная шкала от 0; региональная цифра - без Москвы"), akar),
             P(2, T("AKAR: parts of 2026", "АКАР: части 2026 года"),
               T("RUB billion; ranges as published; periods shorter than a year", "млрд ₽; диапазоны как опубликованы; периоды короче года"), part)],
            [P(1, T("AKAR: marketing communications", "АКАР: маркетинговые коммуникации"), T("RUB trillion; 2025", "трлн ₽; 2025 год"), tri),
             P(1, T("AKAR: ad-market growth", "АКАР: рост рекламного рынка"), T("per cent; text as printed", "проценты; текст как в источнике"), grow)],
            [P(1, T("Smart Ranking: top-100 online education", "Smart Ranking: топ-100 онлайн-образования"),
               T("RUB billion; quarter bars on one scale; nine months is a different period", "млрд ₽; столбцы за квартал на одной шкале; девять месяцев - другой период"), sr_q),
             P(1, T("Smart Ranking: shares and growth", "Smart Ranking: доли и рост"), T("per cent; text as printed", "проценты; текст как в источнике"), sr_pct),
             P(1, T("Smart Ranking: top companies, 2025", "Smart Ranking: крупнейшие компании, 2025"),
               T("RUB billion; revenue from the profile product; own scale", "млрд ₽; выручка от профильного продукта; своя шкала"), sr_co)]]
    r1, r2, r10 = g("R14-001"), g("R14-002"), g("R14-010")
    take = T("Internet services are %s of AKAR's 2025 media-advertising volume (D71: %s of %s); the revenue of the top-100 Russian online-education companies was %s in Q3 2026 (Smart Ranking, %s).",
             "Интернет-сервисы - %s объёма медийной рекламы 2025 года по данным АКАР (D71: %s из %s); выручка топ-100 российских компаний онлайн-образования - %s в III кв. 2026 (Smart Ranking, %s).") % (
        pct(d71["value"], lang), fmt_row(r2, lang), fmt_row(r1, lang), fmt_row(r10, lang), r10["status"])
    status = stat_line("Status - AKAR company rows are VERIFIED, Smart Ranking is a rating agency; by row status: ",
                       "Статус - строки АКАР - VERIFIED, Smart Ranking - рейтинговое агентство; по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang, [der_note(["D71"], lang)])
    return figure_frame(lang, T("The Russian market: advertising and online education", "Российский рынок: реклама и онлайн-образование"),
                        T("Rows in roubles from AKAR and Smart Ranking; panels by unit", "Строки в рублях: АКАР и Smart Ranking; панели по единицам"),
                        T("RUB, BY UNIT", "РУБЛИ, ПО ЕДИНИЦАМ"), take, GOLD, rows, ctx, status)


def fig_outcomes(lang):
    T = tt(lang)
    ctx = Ctx()
    g = ctx.g
    P = lambda title, unit, items: dict(wt=1, title=title, unit=unit, items=items, vmax=vmax_of(items))
    d63, d64, d69 = g("D63"), g("D64"), g("D69")
    zoe = [bar_item(ctx, rid, lang, label=T("Revenue", "Выручка")) for rid in ("R12-025", "R12-024", "R12-023")]
    zoe[2]["note"] = T("Change vs prior year: %s (D63)", "Изменение к прошлому году: %s (D63)") % pct(d63["value"], lang, True)
    r26 = g("R12-026")
    zoe.append(num_item(ctx, "R12-026", lang, label=T("Operating loss", "Операционный убыток"), txt=neg_money(r26, lang), col=GOLD))
    zoe.append(fact_item(ctx, "R12-027", lang, 3, pw((1, 1, 1), 0), label=T("Reason stated by ZOE", "Причина по словам ZOE (цитата)")))
    oura = [bar_item(ctx, "R12-015", lang, label=T("Revenue, fiscal 2024", "Выручка, фискальный 2024")),
            bar_item(ctx, "R12-014", lang, label=T("Revenue, fiscal 2025", "Выручка, фискальный 2025")),
            bar_item(ctx, "R12-016", lang, label=T("Revenue, nine months only", "Выручка, только девять месяцев"))]
    oura[1]["note"] = T("Growth fiscal 2025 vs 2024: %s (D64)", "Рост фискального 2025 к 2024: %s (D64)") % pct(d64["value"], lang, True)
    mar = [bar_item(ctx, "R10-053", lang, label=T("Revenue, 2024", "Выручка, 2024")), bar_item(ctx, "R10-052", lang, label=T("Revenue, 2025", "Выручка, 2025"))]
    r54 = g("R10-054")
    mar.append(num_item(ctx, "R10-054", lang, label=T("Operating loss, 2025", "Операционный убыток, 2025"), txt=neg_money(r54, lang), col=GOLD))
    mar.append(dict(t="note", s=T("Operating margin 2025: %s (D69)", "Операционная маржа 2025: %s (D69)") % pct(d69["value"], lang), col=GOLD, w=700))
    bolt = [num_item(ctx, "R15-020", lang, label=T("Accumulated deficit", "Накопленный дефицит")),
            num_item(ctx, "R15-021", lang, label=T("Cash and equivalents", "Денежные средства")),
            num_item(ctx, "R15-022", lang, label=T("Net loss, six months", "Чистый убыток, шесть месяцев"), col=GOLD),
            fact_item(ctx, "R15-023", lang, 3, pw((1, 1, 1), 1), label=T("Mylo leather", "Кожа Mylo (цитата)"))]
    lin = [num_item(ctx, "R12-028", lang, label=T("Group sales, 2025", "Продажи группы, 2025")),
           num_item(ctx, "R12-029", lang, label=T("EBIT, 2025", "EBIT, 2025")),
           num_item(ctx, "R12-030", lang, label=T("Price effect in organic growth", "Ценовой эффект в органическом росте"), txt=pct(g("R12-030")["value"], lang, True)),
           num_item(ctx, "R12-031", lang, label=T("Volume / mix effect", "Эффект объёма и ассортимента"), txt=pct(g("R12-031")["value"], lang, True), col=GOLD)]
    kal = [bar_item(ctx, "R15-043", lang, label=T("Revenue, 2025", "Выручка, 2025")), bar_item(ctx, "R15-044", lang, label=T("Net profit, 2025", "Чистая прибыль, 2025")),
           num_item(ctx, "R15-045", lang, label=T("Caviar share of revenue", "Доля икры в выручке")),
           num_item(ctx, "R15-046", lang, label=T("Caviar sales volume", "Объём продаж икры"))]
    rows = [[P(T("ZOE (personalised nutrition)", "ZOE (персонализированное питание)"), T("GBP thousand, as filed; own scale", "тыс. £, как в отчётности; своя шкала"), zoe),
             P(T("Oura (smart ring)", "Oura (умное кольцо)"), T("USD million; own scale", "млн $; своя шкала"), oura),
             P(T("Marlow Foods (Quorn)", "Marlow Foods (Quorn)"), T("GBP million; own scale", "млн £; своя шкала"), mar)],
            [P(T("Bolt Threads (BSLK)", "Bolt Threads (BSLK)"), T("USD million; a deficit, cash and a half-year loss: no common scale", "млн $; дефицит, деньги и убыток за полгода: общей шкалы нет"), bolt),
             P(T("Lindt & Sprüngli", "Lindt & Sprüngli"), T("CHF billion, CHF million and per cent: no common scale", "млрд CHF, млн CHF и проценты: общей шкалы нет"), lin),
             P(T("Kaluga Queen (caviar)", "Kaluga Queen (икра)"), T("RMB million, per cent and kg; own scale for the bars", "млн RMB, проценты и кг; своя шкала у столбцов"), kal)]]
    take = T("Closest comparables, as filed: ZOE revenue %s in FY2025 vs %s in FY2024 (%s, D63), Oura %s in fiscal 2025 vs %s (%s, D64), Marlow Foods %s operating loss on %s revenue (D69). Each panel has its own currency; no comparison across companies.",
             "Ближайшие аналоги по отчётности: выручка ZOE %s в 2025 ф. г. против %s в 2024 ф. г. (%s, D63), Oura %s в 2025 ф. г. против %s (%s, D64), у Marlow Foods операционный убыток %s при выручке %s (D69). У каждой панели своя валюта; компании между собой не сравниваются.") % (
        fmt_row(g("R12-023"), lang), fmt_row(g("R12-024"), lang), pct(d63["value"], lang, True), fmt_row(g("R12-014"), lang), fmt_row(g("R12-015"), lang),
        pct(d64["value"], lang, True), neg_money(r54, lang)[1:], fmt_row(g("R10-052"), lang))
    status = stat_line("Status - results from company filings, by row status: ", "Статус - результаты из отчётности компаний, по статусу строк: ",
                       [i for i in ctx.ids if FIG_ID.match(i)], lang, [der_note(["D63", "D64", "D69"], lang)])
    return figure_frame(lang, T("Closest comparables: what they reported", "Ближайшие аналоги: что они сообщили"),
                        T("One panel per company, in its own currency and scale", "Одна панель на компанию, своя валюта и шкала"),
                        T("FROM FILINGS", "ИЗ ОТЧЁТНОСТИ"), take, GOLD, rows, ctx, status)


GATES = ["R11-003", "R11-004", "R11-012", "R13-013", "R13-014", "R13-015", "R13-003", "R13-012", "R13-005", "R10-017", "R10-018", "R10-019",
         "R10-037", "R10-038", "R10-039", "R10-041", "R15-009", "R15-006", "R15-007", "R14-034", "R14-035", "R14-036", "R14-037",
         "R11-029", "R11-030", "R11-031"]


def fig_gates(lang):
    T = tt(lang)
    ctx = Ctx()
    rows = []
    order = [r["market_id"] for r in REG]
    for rid in GATES:
        r = ctx.g(rid)
        rows.append(dict(r=r, m=r["market_id"]))
    rows.sort(key=lambda x: (order.index(x["m"]), x["r"]["id"]))
    TW, TX, SX, MW = 840, 44, 950, 240
    for x in rows:
        r = x["r"]
        x["head"] = wrap(cap1(reg_text(r["id"], "metric", lang)), FS_SMALL, TW, True)
        vt = value_text(r, lang)
        x["body"] = wrap(clip_fact(vt, TW, 3), FS_MIN, TW) if vt else []
        x["ent"] = wrap(r["entity"], FS_MIN, TW)
        x["h"] = 20 * (len(x["head"]) + len(x["body"]) + len(x["ent"])) + 18
    mk = [m for m in order if any(x["m"] == m for x in rows)]
    cnt = Counter(x["r"]["status"] for x in rows)
    take = T("%d rules and gate facts across %d markets decide entry; %s. Each is shown as the register prints it, cut only at a clause boundary.",
             "%d правил и фактов о допуске по %d рынкам определяют вход; %s. Каждое показано так, как напечатано в реестре, с обрезкой только по границе фразы.") % (
        len(rows), len(mk), ", ".join("%d %s" % (cnt[k], k) for k in ("VERIFIED", "SECONDARY", "THIRD-PARTY ESTIMATE") if cnt[k]))
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y_hdr = 96 + th + 26
    ch = y_hdr + 14 + sum(38 + sum(x["h"] for x in rows if x["m"] == m) for m in mk) + 8
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - by row status: ", "Статус - по статусу строк: ", [x["r"]["id"] for x in rows], lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Regulatory and eligibility gates: ", "Регуляторные условия и допуск: ") + "; ".join(
        "%s - %s (%s)" % (rname(x["m"], lang), cap1(reg_text(x["r"]["id"], "metric", lang)), x["r"]["id"]) for x in rows) + ". " + take
    c = make_canvas(H, T("Regulatory gates that decide entry", "Регуляторные условия, от которых зависит вход"),
                    T("One row per rule or eligibility fact, as registered", "Одна строка на правило или условие допуска, как в реестре"),
                    T("ENTRY GATES", "УСЛОВИЯ ДОПУСКА"), desc)
    banner(c, 106, take, GOLD)
    put(c, TX, y_hdr, T("market, then the gate: what the rule says", "рынок, затем условие: что говорит правило (цитата на языке источника)"), FS_MIN, MUTED, box=800)
    put(c, SX, y_hdr, T("row and status", "строка и статус"), FS_MIN, MUTED, box=220)
    y = y_hdr + 14
    for m in mk:
        rs = [x for x in rows if x["m"] == m]
        put(c, 24, y + 24, "%s (%d)" % (rname(m, lang), len(rs)), FS_KICKER, TEAL, "start", 800, box=900)
        y += 38
        for k, x in enumerate(rs):
            r = x["r"]
            if k % 2 == 0:
                rect(c, 20, y - 4, W - 40, x["h"], "#ffffff", 0.035, rx=4)
            yy = y + 14
            for ln in x["head"]:
                put(c, TX, yy, ln, FS_SMALL, INK, "start", 700, box=TW)
                yy += 20
            for ln in x["body"]:
                put(c, TX, yy, ln, FS_MIN, TEAL, "start", 400, box=TW)
                yy += 20
            for ln in x["ent"]:
                put(c, TX, yy, ln, FS_MIN, MUTED, "start", 400, box=TW)
                yy += 20
            shp, col = stat_style(r["status"])
            c.add(glyph(shp, SX + 7, y + 8, col, 6))
            put(c, SX + 22, y + 14, sword(r["status"], lang), FS_MIN, col, "start", 700, box=W - 24 - SX - 22)
            put(c, SX, y + 34, r["id"], FS_MIN, MUTED, box=W - 24 - SX)
            y += x["h"]
    draw_footer(c, ch, fl)
    return c, ctx, cap


VIEW_COL = {"bull": GREEN, "mixed": BLUE, "bear": AMBER}
# up / down triangles: the circle and the square already mean VERIFIED / SECONDARY in the other figures
VIEW_SHAPE = {"bull": "triangle", "mixed": "diamond", "bear": "tri_down"}
VIEW_MARKETS = ["cultured_meat", "probiotics", "cognitive_wearables_crystals", "tokens_nft_crypto", "personalized_nutrition",
                "vertical_farming", "defense_rd", "education_online"]


def stance_word(k, lang, one=False):
    """Legend word (plural in RU) or, with one=True, the word for a single position."""
    ru = {"bull": ("бычьи", "бычья"), "mixed": ("смешанные", "смешанная"), "bear": ("медвежьи", "медвежья")}[k][1 if one else 0]
    return k if lang == "en" else ru


def fig_views(lang):
    T = tt(lang)
    ctx = Ctx()
    for i in VIEW:
        ctx.g(i)
    per = {}
    for w in VIEW.values():
        per.setdefault(w["market_id"], Counter())[w["stance"]] += 1
    tot = {m: sum(c.values()) for m, c in per.items()}
    allc = Counter()
    for c_ in per.values():
        allc.update(c_)
    nm = lambda m: rname(m, lang)
    order = sorted(tot, key=lambda m: (-tot[m], nm(m)))
    bear_more = sum(1 for m in per if per[m]["bear"] > per[m]["bull"])
    take = T("%d sourced positions in %d markets: %d bull, %d mixed, %d bear; bear outnumbers bull in %d markets. A market with more positions is not a bigger or better market.",
             "%d позиций из источников по %d рынкам: %d бычьих, %d смешанных, %d медвежьих; медвежьих больше бычьих на %d рынках. Больше позиций не значит, что рынок больше или лучше.") % (
        len(VIEW), len(per), allc["bull"], allc["mixed"], allc["bear"], bear_more)
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    RH = 27
    y_leg = 96 + th + 14
    y_col = y_leg + 30
    y0 = y_col + 24
    ch = y0 + len(order) * RH + 12
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - positions by row status: ", "Статус - позиции по статусу строк: ", list(VIEW), lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("Sourced opposing positions per market: ", "Позиции из источников по рынкам: ") + "; ".join(
        "%s: bull %d, mixed %d, bear %d" % (nm(m), per[m]["bull"], per[m]["mixed"], per[m]["bear"]) for m in order) + ". " + take
    c = make_canvas(H, T("Opposing views: positions per market", "Противоположные взгляды: счёт по рынкам"),
                    T("Bull, mixed and bear positions in MARKET_VIEWS (count)", "Бычьи, смешанные и медвежьи позиции (штук)"),
                    T("OPPOSING VIEWS", "ВЗГЛЯДЫ"), desc)
    banner(c, 106, take, GOLD)
    x = 24
    for k in ("bull", "mixed", "bear"):
        lab = "%s: %d" % (stance_word(k, lang), allc[k])
        c.add(glyph(VIEW_SHAPE[k], x + 8, y_leg - 5, VIEW_COL[k]))
        put(c, x + 24, y_leg, lab, FS_SMALL, INK, box=300)
        x += 24 + text_width(lab, FS_SMALL) + 32
    bx0, bw = 520, 380
    mx = max(tot.values())
    cols = [(960, "bull"), (1020, "mixed"), (1080, "bear")]
    put(c, 24, y_col + 12, T("market", "рынок"), FS_MIN, MUTED, box=300)
    put(c, bx0, y_col + 12, T("stacked bar", "столбик"), FS_MIN, MUTED, box=200)
    for cx, k in cols:
        c.add(glyph(VIEW_SHAPE[k], cx, y_col + 6, VIEW_COL[k], 5))
    put(c, 1145, y_col + 12, T("total", "всего"), FS_MIN, MUTED, "middle", box=70)
    y = y0
    for k, m in enumerate(order):
        if k % 2 == 0:
            rect(c, 20, y - 2, W - 40, RH, "#ffffff", 0.035, rx=4)
        put(c, 24, y + 17, short_name(nm(m), FS_SMALL, 480), FS_SMALL, INK, box=480)
        xx = bx0
        for st in ("bull", "mixed", "bear"):
            w_ = per[m][st] / mx * bw
            if w_:
                rect(c, xx, y + 4, w_, 16, VIEW_COL[st], 0.9, rx=2)
            xx += w_
        for cx, st in cols:
            n_ = per[m][st]
            put(c, cx, y + 17, str(n_), FS_SMALL, INK if n_ else MUTED, "middle", 700 if n_ else 400, box=50)
        put(c, 1145, y + 17, str(tot[m]), FS_SMALL, INK, "middle", 700, box=60)
        y += RH
    draw_footer(c, ch, fl)
    return c, ctx, cap


def pick_view(m, stance):
    """The first VERIFIED position of the stance in the market, by id; the first of any status when none is VERIFIED."""
    cand = sorted([w for w in VIEW.values() if w["market_id"] == m and w["stance"] == stance],
                  key=lambda w: (w["status"] != "VERIFIED", int(re.search(r"V(\d+)", w["id"]).group(1)), w["id"]))
    if not cand:
        raise SystemExit("market %s has no %s position" % (m, stance))
    return cand[0]


def fig_view_pairs(lang):
    T = tt(lang)
    ctx = Ctx()
    CW = 560
    blocks = []
    for m in VIEW_MARKETS:
        pair = []
        for st in ("bull", "bear"):
            w = pick_view(m, st)
            ctx.g(w["id"])
            who = wrap(w["who"], FS_SMALL, CW - 28, True)
            claim = wrap(reg_text(w["id"], "claim", lang), FS_MIN, CW - 28)
            pair.append(dict(w=w, who=who, claim=claim))
        h = max(20 * len(p["who"]) + 20 * len(p["claim"]) + 74 for p in pair)
        blocks.append((m, pair, h))
    take = T("For %d markets that matter to the project, a bull and a bear position side by side: the first VERIFIED one by id, or the only one when none is VERIFIED; markets are not scored, and a position is not an endorsement.",
             "Для %d рынков, важных для проекта, бычья и медвежья позиции стоят рядом: первая по id со статусом VERIFIED, а если такой нет - единственная; рынки не оцениваются, позиция - не одобрение.") % len(VIEW_MARKETS)
    th = block_h(take, W - 48, FS_BODY, 700, 22)
    y0 = 96 + th + 16
    ch = y0 + sum(34 + h + 14 for _, _, h in blocks)
    cap, _ = captions(ctx, lang)
    status = stat_line("Status - positions by row status: ", "Статус - позиции по статусу строк: ", list(ctx.ids), lang)
    fl = footer_lines(cap, status, lang)
    H = ch + foot_h(fl)
    desc = T("One bull and one bear position per market. ", "Одна бычья и одна медвежья позиция по рынку. ") + "; ".join(
        "%s: %s - %s; %s - %s" % (rname(m, lang), p[0]["w"]["who"], p[0]["w"]["id"], p[1]["w"]["who"], p[1]["w"]["id"]) for m, p, _ in blocks) + ". " + take
    c = make_canvas(H, T("Opposing views: one bull, one bear per market", "Бычья и медвежья позиции по рынкам"),
                    T("Who says it, what the claim is, and the register id", "Кто говорит, в чём утверждение, и id строки"),
                    T("BULL AND BEAR", "БЫЧЬИ И МЕДВЕЖЬИ"), desc)
    banner(c, 106, take, GOLD)
    y = y0
    for m, pair, h in blocks:
        put(c, 24, y + 24, rname(m, lang), FS_KICKER, TEAL, "start", 800, box=900)
        y += 34
        for k, p in enumerate(pair):
            w = p["w"]
            x = 24 + k * (CW + 32)
            col = VIEW_COL[w["stance"]]
            rect(c, x, y, CW, h, PANEL, 1, col, 1.6, 8)
            c.add(glyph(VIEW_SHAPE[w["stance"]], x + 18, y + 20, col, 6))
            yy = y + 26
            put(c, x + 34, yy - 6, stance_word(w["stance"], lang, True).upper(), FS_MIN, col, "start", 800, box=200)
            yy += 14
            for ln in p["who"]:
                put(c, x + 14, yy + 6, ln, FS_SMALL, INK, "start", 700, box=CW - 28)
                yy += 20
            for ln in p["claim"]:
                put(c, x + 14, yy + 6, ln, FS_MIN, MUTED, "start", 400, box=CW - 28)
                yy += 20
            # the row status in neutral ink: the frame colour is the stance, not the status
            put(c, x + 14, y + h - 12, "%s · %s" % (w["id"], sword(w["status"], lang)), FS_MIN, INK, "start", 700, box=CW - 28)
        y += h + 14
    draw_footer(c, ch, fl)
    return c, ctx, cap


# ===================================================================================================
FIGURES = [("market-evidence-coverage", fig_coverage), ("market-claim-checks", fig_claims),
           ("market-cocoa-price", fig_cocoa), ("market-nft-volume", fig_nft),
           ("market-estimate-spread", fig_spread), ("market-scenarios", fig_scen),
           ("market-lucid-dream-research", fig_lucid),
           ("market-anchor-figures", fig_anchors), ("market-cultured-meat", fig_cultured),
           ("market-wound-care", fig_wound), ("market-scholarly-publishing", fig_scholarly),
           ("market-defense-rd", fig_defense), ("market-wearable-prices", fig_wearables),
           ] + [("market-target-companies-%d" % k, (lambda k: lambda lang: fig_targets(lang, k))(k))
                for k in range(1, len(target_split()) + 1)] + [
           ("market-gaps-and-verification", fig_gaps),
           ("market-opposing-views", fig_views), ("market-opposing-views-positions", fig_view_pairs),
           ("market-regulatory-gates", fig_gates), ("market-russian-market", fig_russian),
           ("market-company-outcomes", fig_outcomes)]
# the registry market a new figure belongs to (None = cross-market); the first seven figures carry no such key
NEW_MARKET = {"market-anchor-figures": None, "market-cultured-meat": "cultured_meat", "market-wound-care": "wound_care",
              "market-scholarly-publishing": "scholarly_publishing", "market-defense-rd": "defense_rd",
              "market-wearable-prices": "cognitive_wearables_crystals",  "market-gaps-and-verification": None,
              "market-opposing-views": None, "market-opposing-views-positions": None, "market-regulatory-gates": None,
              "market-russian-market": None, "market-company-outcomes": None}


def main():
    man = {"generated_by": "tools/gen_market_figures.py", "figures": {}}
    svgs = []
    for stem, fn in FIGURES:
        entry = None
        for lang in LANGS:
            c, ctx, cap = fn(lang)
            rel = "%s/%s.%s.svg" % (OUT, stem, lang)
            c.save(rel)
            svgs.append(rel)
            if entry is None:
                entry = {"register_ids": list(ctx.ids), "source_caption": {}}
            if entry["register_ids"] != list(ctx.ids):
                raise SystemExit("EN and RU read different ids for %s" % stem)
            entry["source_caption"][lang] = cap[lang]
        entry["files"] = ["%s.%s.%s" % (stem, lg, ext) for lg in LANGS for ext in ("svg", "png")]
        if stem in NEW_MARKET or stem.startswith("market-target-companies"):
            entry["market_id"] = NEW_MARKET.get(stem)
        man["figures"][stem] = entry
    mp = os.path.join(ROOT, OUT, "figures_manifest.json")
    with open(mp, "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("wrote", OUT + "/figures_manifest.json")
    if RU_FALLBACK:
        print("RU texts missing in MARKET_TRANSLATIONS_RU.csv, English shown: %d (%s)" % (
            len(RU_FALLBACK), ", ".join("%s/%s" % k for k in sorted(RU_FALLBACK)[:12]) + (" ..." if len(RU_FALLBACK) > 12 else "")))
    if RU_PERIOD_EN:
        print("RU periods with no Russian wording, English shown: %d: %s" % (len(RU_PERIOD_EN), "; ".join(sorted(RU_PERIOD_EN))))
    tool = RSVG if os.path.exists(RSVG) else shutil.which("rsvg-convert")
    if not tool:
        print("rsvg-convert not found: SVG files written, PNG twins NOT rendered", file=sys.stderr)
        return 1
    bad = 0
    for rel in svgs:
        src = os.path.join(ROOT, rel)
        dst = src[:-4] + ".png"
        r = subprocess.run([tool, "-o", dst, src], capture_output=True, text=True)
        if r.returncode:
            bad += 1
            print("rsvg-convert failed for", rel, r.stderr.strip(), file=sys.stderr)
    print("png twins:", len(svgs) - bad, "of", len(svgs))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
